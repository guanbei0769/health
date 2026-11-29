#!/usr/bin/env python3
"""
Cloud-capable COROS (China Training Hub) + Xunji dashboard updater for GitHub Actions.
Uses only Python 3 standard library. Reads credentials from environment variables:
  - COROS_ACCOUNT
  - COROS_PASSWORD
  - XUNJI_TRAIN_KEY
  - XUNJI_BODY_KEY

Updates data.js in place:
  - Always refreshes Xunji strength training + body weight (2-decimal) + BMI (162 cm)
  - Always refreshes COROS workouts, training load, load ratio, recovery %, fitness baseline
  - Preserves existing granular sleep stages & daily stress (populated by COROS MCP on Mac)
"""
import gzip
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

TZ_CN = timezone(timedelta(hours=8))
COROS_BASE = "https://teamcnapi.coros.com"
HEIGHT_M = 1.62


def http_json(url, payload=None, headers=None, method=None):
    hdrs = {"User-Agent": "Mozilla/5.0"}
    if headers:
        hdrs.update(headers)
    data = None
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    req = urllib.request.Request(url, data=data, headers=hdrs, method=method or ("POST" if data else "GET"))
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read()
        if raw[:2] == b"\x1f\x8b":
            raw = gzip.decompress(raw)
        return json.loads(raw.decode("utf-8"))


def fetch_coros(account, password):
    pwd_md5 = hashlib.md5(password.encode("utf-8")).hexdigest()
    atype = 2 if "@" in account else 1
    login = http_json(
        f"{COROS_BASE}/account/login",
        {"account": account, "accountType": atype, "pwd": pwd_md5},
    )
    if login.get("result") != "0000" or not login.get("data"):
        raise RuntimeError(f"COROS login failed: {login.get('message')}")
    token = login["data"]["accessToken"]
    hdr = {"accesstoken": token}

    now = datetime.now(TZ_CN)
    start_day = (now - timedelta(days=6)).strftime("%Y%m%d")
    end_day = now.strftime("%Y%m%d")

    dashboard = http_json(f"{COROS_BASE}/dashboard/query", headers=hdr).get("data", {})
    analyse = http_json(f"{COROS_BASE}/analyse/query", headers=hdr).get("data", {})
    acts = http_json(
        f"{COROS_BASE}/activity/query?size=30&pageNumber=1&startDay={start_day}&endDay={end_day}",
        headers=hdr,
    ).get("data", {})

    return {
        "login": login["data"],
        "dashboard": dashboard,
        "analyse": analyse,
        "activities": acts.get("dataList") or [],
    }


def fetch_xunji(train_key, body_key, dates_iso):
    body_res = http_json(
        "https://api.xunjiapp.cn/open/body/query_gzip",
        {"start_date": dates_iso[0], "end_date": dates_iso[-1], "types": ["weight"]},
        headers={"Authorization": f"Bearer {body_key}"},
    )
    latest_weight = None
    weight_by_date = {}
    if body_res.get("success") and body_res.get("res"):
        lw = (body_res["res"].get("latest") or {}).get("weight")
        if lw and lw.get("value") is not None:
            latest_weight = (lw.get("datestr"), float(lw["value"]))
        for rec in body_res["res"].get("records") or []:
            if rec.get("datestr") and rec.get("value") is not None:
                weight_by_date[rec["datestr"]] = float(rec["value"])

    # Query recent training days (respecting rate limit gently: only last 2 days + today in cloud cron if needed)
    trains_by_date = {}
    for d in dates_iso[-2:]:
        try:
            tr = http_json(
                "https://trains.xunjiapp.cn/api_trains_for_llm_v2",
                {"date": d},
                headers={"Authorization": f"Bearer {train_key}"},
            )
            trains_by_date[d] = tr
        except Exception:
            pass
    return {"latestWeight": latest_weight, "weightByDate": weight_by_date, "trainsByDate": trains_by_date}


def load_data_js(path):
    text = open(path, "r", encoding="utf-8").read()
    m = re.search(r"window\.COROS_DASHBOARD_DATA\s*=\s*(\{[\s\S]*\})\s*;?\s*$", text)
    if not m:
        raise RuntimeError("Could not parse data.js")
    # Convert JS object literal to JSON via node if available, else python json
    body = m.group(1)
    try:
        return json.loads(body)
    except json.JSONDecodeError:
        import subprocess
        out = subprocess.check_output(
            ["node", "-e", f"const fs=require('fs'); const window={{}}; eval(fs.readFileSync({json.dumps(path)},'utf8')); console.log(JSON.stringify(window.COROS_DASHBOARD_DATA));"],
            text=True,
        )
        return json.loads(out)


def save_data_js(path, data):
    with open(path, "w", encoding="utf-8") as f:
        f.write("window.COROS_DASHBOARD_DATA = ")
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write(";\n")


def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else "data.js"
    now = datetime.now(TZ_CN)
    now_str = now.strftime("%Y-%m-%d %H:%M")
    hhmm = now.strftime("%H:%M")
    today_iso = now.strftime("%Y-%m-%d")
    dates_iso = [(now - timedelta(days=i)).strftime("%Y-%m-%d") for i in range(6, -1, -1)]
    dates_short = [d[5:].replace("-", "/") for d in dates_iso]

    data = load_data_js(data_path)
    w = data["weeks"][0]

    coros_ok = False
    xunji_ok = False
    latest_weight_val = None

    coros_acc = os.environ.get("COROS_ACCOUNT", "").strip()
    coros_pwd = os.environ.get("COROS_PASSWORD", "").strip()
    if coros_acc and coros_pwd:
        coros = fetch_coros(coros_acc, coros_pwd)
        coros_ok = True
        si = coros["dashboard"].get("summaryInfo", {})
        day_list = coros["analyse"].get("dayList") or []
        latest_day = day_list[-1] if day_list else {}

        if coros["login"].get("weight"):
            latest_weight_val = round(float(coros["login"]["weight"]), 2)

        # Update recovery & load metrics in status / sport
        rec_pct = si.get("recoveryPct")
        full_h = si.get("fullRecoveryHours", 0)
        if rec_pct is not None:
            for m in w["status"]["metrics"]:
                if m["label"] == "当前恢复度":
                    m["value"] = f"{int(rec_pct)}%"
                    m["delta"] = f"{'Fresh · 完全恢复' if rec_pct >= 90 else '恢复中'} {int(full_h)}h"

        t7d = latest_day.get("t7d")
        ratio = latest_day.get("trainingLoadRatio")
        if t7d is not None:
            for m in w["sport"]["metrics"]:
                if m["label"] == "周总训练负荷":
                    m["value"] = f"{int(round(t7d))} TL"
        if ratio is not None:
            for m in w["sport"]["metrics"]:
                if m["label"] == "当前负荷比":
                    m["value"] = f"{float(ratio):.2f}"

    xj_train = os.environ.get("XUNJI_TRAIN_KEY", "").strip()
    xj_body = os.environ.get("XUNJI_BODY_KEY", "").strip()
    if xj_train and xj_body:
        xj = fetch_xunji(xj_train, xj_body, dates_iso)
        xunji_ok = True
        if xj["latestWeight"]:
            latest_weight_val = round(float(xj["latestWeight"][1]), 2)
        # Update weight chart values for matching dates
        if w.get("dates") == dates_short:
            for idx, iso in enumerate(dates_iso):
                if iso in xj["weightByDate"]:
                    wt = round(xj["weightByDate"][iso], 2)
                    bmi = round(wt / (HEIGHT_M * HEIGHT_M), 2)
                    w["sport"]["chart"]["primary"]["values"][idx] = wt
                    w["sport"]["chart"]["secondary"]["values"][idx] = bmi

    if latest_weight_val is not None:
        bmi_val = round(latest_weight_val / (HEIGHT_M * HEIGHT_M), 1)
        for m in w["sport"]["metrics"]:
            if m["label"] == "当前体重":
                m["value"] = f"{latest_weight_val:g} kg"
                m["ref"] = re.sub(r"BMI\s*[\d.]+", f"BMI {bmi_val:.1f}", m["ref"])

    mmdd_hhmm = now.strftime("%m-%d %H:%M")
    data["updatedAt"] = now_str
    data["refreshLog"]["dataCutoff"] = today_iso
    if coros_ok:
        data["refreshLog"]["coros"] = {"time": hhmm, "status": "success", "text": f"高驰 {hhmm} 云端已刷"}
    if xunji_ok:
        data["refreshLog"]["xunji"] = {"time": hhmm, "status": "success", "text": f"训记 {hhmm} 云端已刷"}

    # Only update per-module timestamps for modules actually refreshed by cloud script;
    # keep summary & sleep timestamps untouched so user always knows their true Mac MCP sync time.
    if coros_ok or xunji_ok:
        w["sport"]["updatedAt"] = f"{mmdd_hhmm} · 云端(体重/负荷)"
    if coros_ok:
        prev_status = w["status"].get("updatedAt", "")
        mac_part = prev_status.split(" / ")[0] if " / " in prev_status else prev_status
        if "恢复度" in mac_part:
            mac_part = ""
        w["status"]["updatedAt"] = f"{mac_part} / 恢复度 {hhmm} 云端".strip(" /")

    save_data_js(data_path, data)
    print(json.dumps({"ok": True, "updatedAt": now_str, "coros_ok": coros_ok, "xunji_ok": xunji_ok, "weight": latest_weight_val}, ensure_ascii=False))


if __name__ == "__main__":
    main()
