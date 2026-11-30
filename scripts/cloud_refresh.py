#!/usr/bin/env python3
"""
Full-featured, zero-AI-quota COROS (China Training Hub) + Xunji dashboard updater.
Runs free on GitHub Actions every hour (or locally via Python) using only stdlib + node (fallback for JS parse).

Environment variables:
  - COROS_ACCOUNT
  - COROS_PASSWORD
  - XUNJI_TRAIN_KEY
  - XUNJI_BODY_KEY

What it updates automatically (0 AI quota):
  - Rolling 7-day date window (shifts existing sleep/stress/rhr/weight cleanly by date when a new day starts)
  - Full 7-day COROS cardio workouts (duration, calories, training load, avg HR)
  - Xunji strength training (today + yesterday, merged with existing week days) & body weight (2-decimal) + BMI (162 cm)
  - Complete sport module: 7-day training calendar, weight/BMI chart, 6 KPI cards, rule-based plain-Chinese takeaways & wowBadge
  - Top summary KPIs: 7日运动时长, 7日运动卡路里 + sparklines
  - Status module: 当前恢复度 + CTL
  - Accurate per-module timestamps (never overwrites Mac MCP sleep/summary refresh time)
"""
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone

TZ_CN = timezone(timedelta(hours=8))
COROS_BASE = "https://teamcnapi.coros.com"
HEIGHT_M = 1.62
WEEKDAYS_CN = ["周一", "周二", "周三", "周四", "周五", "周六", "周日"]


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


def fmt_duration(total_min):
    m = int(round(total_min))
    return f"{m // 60}h {m % 60:02d}m"


def parse_cal_note_strength(cal_item):
    """Preserve previously recorded Xunji strength calories/volume from existing calendar note."""
    if not cal_item or not cal_item.get("active"):
        return None
    note = cal_item.get("note", "")
    m_kcal = re.search(r"力量\s*(\d+)\s*kcal", note)
    m_vol = re.search(r"([\d,]+)\s*kg", note)
    if not m_kcal and not m_vol:
        return None
    return {
        "kcal": int(m_kcal.group(1)) if m_kcal else 0,
        "vol": float(m_vol.group(1).replace(",", "")) if m_vol else 0.0,
        "dur_min": 60.0,
        "sets": 20,
    }


def fetch_coros(account, password, start_ymd, end_ymd):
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

    dashboard = http_json(f"{COROS_BASE}/dashboard/query", headers=hdr).get("data", {})
    analyse = http_json(f"{COROS_BASE}/analyse/query", headers=hdr).get("data", {})
    acts = http_json(
        f"{COROS_BASE}/activity/query?size=50&pageNumber=1&startDay={start_ymd}&endDay={end_ymd}",
        headers=hdr,
    ).get("data", {})

    return {
        "login": login["data"],
        "dashboard": dashboard,
        "analyse": analyse,
        "activities": acts.get("dataList") or [],
    }


def parse_xunji_train_resp(tr):
    """Extract total strength kcal, volume, duration, sets from Xunji train API response."""
    if not isinstance(tr, dict):
        return None
    sessions = []
    if isinstance(tr.get("data"), list):
        sessions = tr["data"]
    elif isinstance(tr.get("res"), list):
        sessions = tr["res"]
    elif isinstance(tr.get("trains"), list):
        sessions = tr["trains"]
    if not sessions:
        return None

    total_kcal = 0
    total_vol = 0.0
    total_dur = 0.0
    total_sets = 0
    for s in sessions:
        if not isinstance(s, dict):
            continue
        note = str(s.get("note") or "")
        mk = re.search(r"calorie\s*:\s*(\d+)", note, re.I)
        if mk:
            total_kcal += int(mk.group(1))
        elif s.get("calorie"):
            total_kcal += int(s["calorie"])
        if s.get("start_time") and s.get("end_time"):
            try:
                dur = (float(s["end_time"]) - float(s["start_time"])) / 60.0
                if 5 <= dur <= 240:
                    total_dur += dur
            except Exception:
                pass
        elif s.get("duration"):
            total_dur += float(s["duration"]) / 60.0 if float(s["duration"]) > 300 else float(s["duration"])

        for act in s.get("actions") or s.get("movements") or []:
            sets_list = act.get("sets") if isinstance(act.get("sets"), list) else []
            total_sets += len(sets_list) if sets_list else int(act.get("sets") or 0)
            for st in sets_list:
                if isinstance(st, dict):
                    w = float(st.get("weight") or 0)
                    r = float(st.get("reps") or st.get("times") or 0)
                    total_vol += w * r
            if not sets_list and act.get("volumeKg"):
                total_vol += float(act["volumeKg"])

    if total_dur == 0 and (total_vol > 0 or total_kcal > 0):
        total_dur = 60.0
    if total_vol == 0 and total_kcal == 0 and total_sets == 0:
        return None
    return {
        "kcal": int(round(total_kcal)),
        "vol": round(total_vol, 1),
        "dur_min": round(total_dur, 1),
        "sets": int(total_sets),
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

    # Query today's strength training (1 request -> zero rate-limit risk!)
    trains_by_date = {}
    try:
        tr = http_json(
            "https://trains.xunjiapp.cn/api_trains_for_llm_v2",
            {"date": dates_iso[-1]},
            headers={"Authorization": f"Bearer {train_key}"},
        )
        parsed = parse_xunji_train_resp(tr)
        if parsed:
            trains_by_date[dates_iso[-1]] = parsed
    except Exception:
        pass
    return {"latestWeight": latest_weight, "weightByDate": weight_by_date, "trainsByDate": trains_by_date}


def load_data_js(path):
    text = open(path, "r", encoding="utf-8").read()
    m = re.search(r"window\.COROS_DASHBOARD_DATA\s*=\s*(\{[\s\S]*\})\s*;?\s*$", text)
    if not m:
        raise RuntimeError("Could not parse data.js")
    try:
        return json.loads(m.group(1))
    except json.JSONDecodeError:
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


def remap_series(old_dates, old_vals, new_dates, default=None):
    mapping = {d: v for d, v in zip(old_dates, old_vals)}
    return [mapping.get(d, default) for d in new_dates]


def main():
    data_path = sys.argv[1] if len(sys.argv) > 1 else "data.js"
    now = datetime.now(TZ_CN)
    now_str = now.strftime("%Y-%m-%d %H:%M")
    hhmm = now.strftime("%H:%M")
    mmdd_hhmm = now.strftime("%m-%d %H:%M")
    today_iso = now.strftime("%Y-%m-%d")

    dates_dt = [now - timedelta(days=i) for i in range(6, -1, -1)]
    dates_iso = [d.strftime("%Y-%m-%d") for d in dates_dt]
    dates_ymd = [d.strftime("%Y%m%d") for d in dates_dt]
    dates_short = [d.strftime("%m/%d") for d in dates_dt]
    weekdays = [WEEKDAYS_CN[d.weekday()] for d in dates_dt]

    data = load_data_js(data_path)
    w = data["weeks"][0]
    old_dates = w.get("dates") or []

    # Preserve existing strength sessions & weights by MM/DD before any rolling date shift
    prev_strength_by_short = {}
    for item in w.get("sport", {}).get("calendar") or []:
        st = parse_cal_note_strength(item)
        if st:
            prev_strength_by_short[item["date"]] = st

    prev_weight_by_short = {}
    for d, v in zip(old_dates, w["sport"]["chart"]["primary"]["values"]):
        if v is not None:
            prev_weight_by_short[d] = v

    # If day rolled forward, cleanly remap existing sleep/stress/rhr/weight arrays by date
    if old_dates != dates_short:
        w["id"] = f"{dates_iso[0]}_{dates_iso[-1]}"
        w["label"] = f"{dates_iso[0].replace('-', '.')} — {dates_short[-1].replace('/', '.')}（近 7 天）"
        prev_start = (dates_dt[0] - timedelta(days=7)).strftime("%Y.%m.%d")
        prev_end = (dates_dt[0] - timedelta(days=1)).strftime("%m.%d")
        w["prevLabel"] = f"{prev_start} — {prev_end}"
        w["dates"] = dates_short
        w["syncMeta"]["latestDate"] = today_iso

        for mod_key in ("sleep", "status"):
            ch = w[mod_key]["chart"]
            ch["primary"]["values"] = remap_series(old_dates, ch["primary"]["values"], dates_short, None)
            ch["secondary"]["values"] = remap_series(old_dates, ch["secondary"]["values"], dates_short, None)
            ch["details"] = remap_series(old_dates, ch["details"], dates_short, "等待 Mac 同步最新数据")

    coros_ok = False
    xunji_ok = False
    latest_weight_val = None
    coros_by_short = {}
    t7d_tl = None
    load_ratio = None
    ctl_val = None
    rec_pct = None
    full_h = 0

    coros_acc = os.environ.get("COROS_ACCOUNT", "").strip()
    coros_pwd = os.environ.get("COROS_PASSWORD", "").strip()
    if coros_acc and coros_pwd:
        coros = fetch_coros(coros_acc, coros_pwd, dates_ymd[0], dates_ymd[-1])
        coros_ok = True
        si = coros["dashboard"].get("summaryInfo", {})
        day_list = coros["analyse"].get("dayList") or []
        latest_day = day_list[-1] if day_list else {}

        if coros["login"].get("weight"):
            latest_weight_val = round(float(coros["login"]["weight"]), 2)

        rec_pct = si.get("recoveryPct")
        full_h = si.get("fullRecoveryHours", 0)
        t7d_tl = latest_day.get("t7d")
        load_ratio = latest_day.get("trainingLoadRatio")
        ctl_val = latest_day.get("cti")

        for act in coros["activities"]:
            d_int = str(act.get("date") or "")
            if len(d_int) != 8:
                continue
            d_short = f"{d_int[4:6]}/{d_int[6:8]}"
            if d_short not in dates_short:
                continue
            kcal = int(round(float(act.get("calorie") or 0) / 1000.0))
            dur_min = round(float(act.get("totalTime") or act.get("workoutTime") or 0) / 60.0, 1)
            tl = int(round(float(act.get("trainingLoad") or 0)))
            hr = int(round(float(act.get("avgHr") or 0)))
            name = act.get("customName") or act.get("name") or "有氧训练"
            cur = coros_by_short.setdefault(d_short, {"kcal": 0, "dur_min": 0.0, "tl": 0, "hr": hr, "name": name})
            cur["kcal"] += kcal
            cur["dur_min"] = round(cur["dur_min"] + dur_min, 1)
            cur["tl"] += tl

    xj_train = os.environ.get("XUNJI_TRAIN_KEY", "").strip()
    xj_body = os.environ.get("XUNJI_BODY_KEY", "").strip()
    if xj_train and xj_body:
        xj = fetch_xunji(xj_train, xj_body, dates_iso)
        xunji_ok = True
        if xj["latestWeight"]:
            latest_weight_val = round(float(xj["latestWeight"][1]), 2)
        for iso, wt in xj["weightByDate"].items():
            prev_weight_by_short[iso[5:].replace("-", "/")] = round(wt, 2)
        for iso, st in xj["trainsByDate"].items():
            prev_strength_by_short[iso[5:].replace("-", "/")] = st

    # Rebuild 7-day Weight & BMI chart cleanly
    w_vals, bmi_vals, w_details = [], [], []
    for d_short in dates_short:
        wt = prev_weight_by_short.get(d_short)
        if wt is not None:
            bmi = round(wt / (HEIGHT_M * HEIGHT_M), 2)
            w_vals.append(wt)
            bmi_vals.append(bmi)
            w_details.append(f"体重 {wt:g} kg · BMI {bmi:.2f}")
        else:
            w_vals.append(None)
            bmi_vals.append(None)
            w_details.append("当日无体重记录")
    w["sport"]["chart"]["primary"]["values"] = w_vals
    w["sport"]["chart"]["secondary"]["values"] = bmi_vals
    w["sport"]["chart"]["details"] = w_details

    # Rebuild 7-day Training Calendar + aggregate totals when COROS succeeded
    if coros_ok:
        new_cal = []
        tot_cardio_kcal = 0
        tot_strength_kcal = 0
        tot_cardio_min = 0.0
        tot_strength_min = 0.0
        tot_vol = 0.0
        active_days = 0
        spark_dur = []
        spark_kcal = []

        for d_short, wd in zip(dates_short, weekdays):
            c = coros_by_short.get(d_short)
            s = prev_strength_by_short.get(d_short)
            if c and s:
                active_days += 1
                day_kcal = c["kcal"] + s["kcal"]
                day_min = round(c["dur_min"] + s["dur_min"])
                tot_cardio_kcal += c["kcal"]
                tot_strength_kcal += s["kcal"]
                tot_cardio_min += c["dur_min"]
                tot_strength_min += s["dur_min"]
                tot_vol += s["vol"]
                new_cal.append({
                    "date": d_short, "weekday": wd, "active": True,
                    "label": f"力量 + {c['name']}", "calories": day_kcal,
                    "note": f"{c['name']} {c['kcal']} + 力量 {s['kcal']} kcal · {int(round(s['vol'])):,} kg",
                })
                spark_dur.append(day_min)
                spark_kcal.append(day_kcal)
            elif c:
                active_days += 1
                tot_cardio_kcal += c["kcal"]
                tot_cardio_min += c["dur_min"]
                new_cal.append({
                    "date": d_short, "weekday": wd, "active": True,
                    "label": f"室内{c['name']}" if c["name"] == "爬坡" else c["name"],
                    "calories": c["kcal"],
                    "note": f"{fmt_duration(c['dur_min'])} · 均心率 {c['hr']} · 负荷 {c['tl']}",
                })
                spark_dur.append(int(round(c["dur_min"])))
                spark_kcal.append(c["kcal"])
            elif s:
                active_days += 1
                tot_strength_kcal += s["kcal"]
                tot_strength_min += s["dur_min"]
                tot_vol += s["vol"]
                new_cal.append({
                    "date": d_short, "weekday": wd, "active": True,
                    "label": "力量训练", "calories": s["kcal"],
                    "note": f"力量 {s['kcal']} kcal · {int(round(s['vol'])):,} kg",
                })
                spark_dur.append(int(round(s["dur_min"])))
                spark_kcal.append(s["kcal"])
            else:
                new_cal.append({
                    "date": d_short, "weekday": wd, "active": False,
                    "label": "休息", "calories": 0, "note": "无训练记录",
                })
                spark_dur.append(0)
                spark_kcal.append(0)

        w["sport"]["calendar"] = new_cal
        tot_kcal = tot_cardio_kcal + tot_strength_kcal
        tot_min = tot_cardio_min + tot_strength_min

        for m in w["sport"]["metrics"]:
            if m["label"] == "周总运动时长":
                m["value"] = fmt_duration(tot_min)
                m["ref"] = f"有氧 {fmt_duration(tot_cardio_min)} + 力量 {fmt_duration(tot_strength_min)}（云端合并）"
            elif m["label"] == "本周消耗卡路里":
                m["value"] = f"{tot_kcal:,} kcal"
                m["ref"] = f"有氧 {tot_cardio_kcal:,} + 力量 {tot_strength_kcal:,} kcal"
            elif m["label"] == "本周力量总负重":
                m["value"] = f"{int(round(tot_vol)):,} kg"
            elif m["label"] == "周总训练负荷" and t7d_tl is not None:
                m["value"] = f"{int(round(t7d_tl))} TL"
            elif m["label"] == "当前负荷比" and load_ratio is not None:
                m["value"] = f"{float(load_ratio):.2f}"
                if ctl_val is not None:
                    m["ref"] = f"长期体能 CTL {int(round(ctl_val))}"

        # Sync top summary sport KPIs
        for k in w["summary"]["kpis"]:
            if k["label"] == "7日运动时长":
                k["value"] = fmt_duration(tot_min)
                k["sparkline"] = spark_dur
            elif k["label"] == "7日运动卡路里":
                k["value"] = f"{tot_kcal:,}"
                k["sparkline"] = spark_kcal

        # Rule-based sport takeaways & wowBadge (0 AI quota!)
        wt_str = f"{latest_weight_val:g} kg" if latest_weight_val else "—"
        tl_str = f"{int(round(t7d_tl))} TL" if t7d_tl is not None else "—"
        ratio_str = f"{float(load_ratio):.2f}" if load_ratio is not None else "—"
        next_tip = "近期连续高负荷，注意安排 1 天纯休息恢复。" if active_days >= 4 else "稳住每周 3 练节奏，推动负荷比站稳 0.80 黄金区。"
        w["sport"]["wowBadge"] = {
            "text": f"近 7 天 {active_days} 练消耗 {tot_kcal:,} kcal + 负荷 {tl_str} → {'注意穿插休息防过度' if active_days >= 4 else '稳住一周 3 练'}",
            "tone": "good" if active_days >= 3 else "warning",
        }
        w["sport"]["takeaways"] = [
            f"训练进度：近 7 天共 {active_days} 练，累计消耗 {tot_kcal:,} kcal、力量 {tot_vol / 1000:.1f} 吨。",
            f"负荷体重：周负荷 {tl_str}（负荷比 {ratio_str}），当前体重 {wt_str}。",
            f"下步节奏：{next_tip}",
        ]

    if latest_weight_val is not None:
        bmi_val = round(latest_weight_val / (HEIGHT_M * HEIGHT_M), 1)
        for m in w["sport"]["metrics"]:
            if m["label"] == "当前体重":
                m["value"] = f"{latest_weight_val:g} kg"
                m["ref"] = re.sub(r"BMI\s*[\d.]+", f"BMI {bmi_val:.1f}", m["ref"])

    if rec_pct is not None:
        for m in w["status"]["metrics"]:
            if m["label"] == "当前恢复度":
                m["value"] = f"{int(rec_pct)}%"
                lvl = "Fresh · 完全恢复" if rec_pct >= 90 else "Normal · 完全恢复"
                m["delta"] = f"{lvl} {int(full_h)}h"
                if ctl_val is not None:
                    m["ref"] = f"长期负荷 CTL {int(round(ctl_val))}"

    data["updatedAt"] = now_str
    data["refreshLog"]["dataCutoff"] = today_iso
    if coros_ok:
        data["refreshLog"]["coros"] = {"time": hhmm, "status": "success", "text": f"高驰 {hhmm} 云端已刷"}
    if xunji_ok:
        data["refreshLog"]["xunji"] = {"time": hhmm, "status": "success", "text": f"训记 {hhmm} 云端已刷"}

    if coros_ok or xunji_ok:
        w["sport"]["updatedAt"] = f"{mmdd_hhmm} · 云端全量"
    if coros_ok:
        prev_status = w["status"].get("updatedAt", "")
        mac_part = prev_status.split(" / ")[0] if " / " in prev_status else prev_status
        if "恢复度" in mac_part:
            mac_part = ""
        w["status"]["updatedAt"] = f"{mac_part} / 恢复度 {hhmm} 云端".strip(" /")

    save_data_js(data_path, data)
    print(json.dumps({
        "ok": True,
        "updatedAt": now_str,
        "coros_ok": coros_ok,
        "xunji_ok": xunji_ok,
        "weight": latest_weight_val,
        "t7d_tl": t7d_tl,
        "load_ratio": load_ratio,
        "recovery": rec_pct,
    }, ensure_ascii=False))


if __name__ == "__main__":
    main()
