window.COROS_DASHBOARD_DATA = {
  updatedAt: "2026-11-30 09:19",
  refreshLog: {
    dataCutoff: "2026-11-30",
    scheduleLabel: "每小时整点自动刷新",
    coros: { time: "09:19", status: "success", text: "高驰 09:19 已刷新" },
    xunji: { time: "09:19", status: "success", text: "训记 09:19 已刷新" }
  },
  weeks: [
    {
      id: "2026-11-24_2026-11-30",
      label: "2026.11.24 — 11.30（近 7 天）",
      prevLabel: "2026.11.17 — 11.23",
      syncMeta: {
        latestDate: "2026-11-30",
        watchSyncedToday: true,
        missingTodayFields: []
      },
      statusLevel: "good",
      statusBadge: "全面回升 · 凑齐 3 练 · 睡眠创近 30 天新高",
      summary: {
        updatedAt: "11-30 09:19 · Mac",
        verdictLines: [
          { label: "最近睡眠", text: "强势反弹——昨晚 00:32 入睡拿到 74 分（近 30 天最高），主睡拉回 6h 29m、REM 飙至 33%。" },
          { label: "最近锻炼", text: "完美达标——昨晚补上第 3 次 1 小时爬坡，近 7 天总消耗 2,140 kcal（+268%），负荷比升至 0.67。" },
          { label: "整体状态", text: "满血回正——今日恢复度 96%、静息心率骤降至 62 bpm（近月最低）、压力大降至 24。" },
          {
            label: "关键建议",
            items: [
              "睡眠作息：保住昨晚 00:30 前入睡的好节奏，连续 3 晚就能彻底稳住深睡与精力。",
              "运动减脂：本周已达标 3 练，明天再安排一次「力量 + 爬坡」把负荷比推上 0.80。",
              "体重管理：体重已三连降至 71.1 kg，今早记得在体重小本补记一次盯住下探趋势。"
            ]
          }
        ],
        bullets: [
          {
            tag: "整体定调",
            tone: "good",
            lead: "昨天这波执行力直接拉满，睡眠、运动、压力三条线全部转好！",
            text: "不仅昨晚补齐了第 3 次 1 小时爬坡，还卡着 00:32 上床睡出了近 30 天最高的 74 分，今早压力直接从 71 掉到 24，静息心率降到 62 bpm。"
          },
          {
            tag: "核心亮点",
            tone: "good",
            lead: "早睡一次效果立竿见影，体能也正式走出低谷期。",
            text: "近 7 天训练负荷冲到 264 TL（较上周 +147%），负荷比从 0.28 拉升到 0.67（Performance）；昨晚一早睡，REM 立马回血到 33% 且零长醒。"
          }
        ],
        kpis: [
          { label: "7日平均主睡眠", value: "4h 52m", unit: "", delta: "较上周 +23m", tone: "good", sparkline: [6.68, 3.88, 4.53, 1.65, 5.78, null, 6.48], sparkColor: "#E62334" },
          { label: "7日平均睡眠评分", value: "50.8", unit: "分", delta: "较上周 48.0 (+2.8)", tone: "good", sparkline: [68, 37, 24, null, 51, null, 74], sparkColor: "#E62334" },
          { label: "7日运动时长", value: "5h 04m", unit: "", delta: "较上周 1h 12m (+322%)", tone: "good", sparkline: [115, 0, 0, 129, 0, 60, 0], sparkColor: "#E62334" },
          { label: "7日运动卡路里", value: "2,140", unit: "kcal", delta: "较上周 582 (+268%)", tone: "good", sparkline: [697, 0, 0, 920, 0, 523, 0], sparkColor: "#E62334" }
        ]
      },
      dates: ["11/24", "11/25", "11/26", "11/27", "11/28", "11/29", "11/30"],
      sleep: {
        title: "睡眠评估",
        updatedAt: "11-30 09:19 · Mac",
        subtitle: "总睡眠与深睡时长走势 · 按醒来日归属",
        wowBadge: { text: "昨晚 00:32 入睡创 74 分新高 → 继续守住 00:30 睡前线", tone: "good" },
        takeaways: [
          "整体反弹：近 7 天均分升至 50.8（+2.8），主睡眠均长 4h 52m（+23m）。",
          "昨晚高光：00:32 入睡拿到近 30 天最高 74 分，REM 回血至 33% 且零长醒。",
          "下周重点：别让前几天熬夜返潮，连续守住 00:30 前入睡拉高深睡占比。"
        ],
        chart: {
          primary: {
            label: "总睡眠时长 (h)",
            unit: "h",
            color: "#6C7BFF",
            values: [6.68, 3.88, 4.53, 1.65, 5.78, null, 6.48],
            minY: 0,
            maxY: 8.5,
            ignorePeakValleyIndices: [3]
          },
          secondary: {
            label: "深度睡眠时长 (h)",
            unit: "h",
            color: "#2CC5C5",
            values: [1.01, 0.35, 0.25, null, 0.72, null, 0.61],
            minY: 0,
            maxY: 2.0,
            baseline: 1.0,
            baselineLabel: "深睡参考 1.0h"
          },
          details: [
            "评分 68 · 主睡 5h37m (01:46–07:41) + 小睡 1h04m · 深睡 17% / REM 14%",
            "评分 37 · 主睡 3h53m (02:29–06:50) · 深睡 8% / REM 0%",
            "评分 24 · 主睡 2h36m (04:49–08:27) + 小睡 1h56m · 深睡 7% / REM 0% / 清醒 28%",
            "仅记录早晨小睡 1h39m (06:54–08:58)，无主睡眠",
            "评分 51 · 主睡 5h47m (01:07–08:20) · 深睡 10% / REM 6% / 清醒 1h26m",
            "夜间未佩戴手表，无睡眠记录",
            "评分 74（近30天最高）· 主睡 6h29m (00:32–07:22) · 深睡 9% / REM 33% / 零长醒"
          ]
        },
        metrics: [
          { label: "平均睡眠评分", value: "50.8 分", delta: "较上周 48.0 (+2.8)", tone: "good", ref: "近30天均 52.5 (-1.7)" },
          { label: "平均深睡比例", value: "10.2%", delta: "较上周 9.8% (+0.4%)", tone: "good", ref: "近30天均 11.3% (-1.1%)" },
          { label: "平均 REM 比例", value: "10.6%", delta: "较上周 9.3% (+1.3%)", tone: "good", ref: "近30天均 11.0% (-0.4%)" },
          { label: "平均主睡眠时长", value: "4h 52m", delta: "较上周 4h 29m (+23m)", tone: "good", ref: "近30天均 5h 19m (-27m)" },
          { label: "平均入睡时间", value: "02:09", delta: "较上周 02:28 (早 19m)", tone: "good", ref: "近30天均 01:48 (晚 21m)" },
          { label: "平均起床时间", value: "07:44", delta: "较上周 07:40 (晚 4m)", tone: "neutral", ref: "近30天均 07:46 (早 2m)" }
        ],
        steps: {
          analysisLead: "昨晚早睡直接打了个翻身仗，各项睡眠指标全线超过上周。",
          analysisDetail: "昨晚 00:32 上床一口气睡了 6h 29m，直接拿到近 30 天最高 74 分，REM 飙升到 33% 且整晚零长醒，把周平均入睡提前了 19 分钟、主睡眠拉长了 23 分钟；唯一美中不足是深睡（9%）还需要连续早睡来慢慢补足。",
          adviceLead: "趁手感正好，接下来 3 晚继续死守 00:30 前入睡。",
          adviceDetail: "只要把连续早睡保持住，深睡比例很快就会回到 15% 以上，白天精力和训练恢复都会明显上一个台阶。"
        }
      },
      sport: {
        title: "运动表现",
        updatedAt: "11-30 09:19 · Mac",
        subtitle: "7 天训练日历 · 体重 BMI · 力量与负荷",
        wowBadge: { text: "近 7 天 3 练消耗 2,140 kcal + 负荷 264 → 稳住一周 3 练", tone: "good" },
        takeaways: [
          "达标三练：昨晚补上 1 小时爬坡，7 天累计 2,140 kcal（+268%）、负荷 264 TL。",
          "体重趋势：体重三连降至 71.1 kg（较上周 -0.45 kg），减脂窗口已打开。",
          "下步节奏：保持「力量 + 爬坡」节奏，明天开练把负荷比推上 0.80 黄金区。"
        ],
        calendar: [
          { date: "11/24", weekday: "周二", active: true, label: "力量 + 爬坡", calories: 697, note: "爬坡 501 + 力量 196 kcal · 6,282 kg" },
          { date: "11/25", weekday: "周三", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/26", weekday: "周四", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/27", weekday: "周五", active: true, label: "力量 + 爬坡", calories: 920, note: "爬坡 502 + 力量 418 kcal · 4,116 kg" },
          { date: "11/28", weekday: "周六", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/29", weekday: "周日", active: true, label: "室内爬坡", calories: 523, note: "1h 00m · 均心率 142 · 负荷 84" },
          { date: "11/30", weekday: "周一", active: false, label: "休息", calories: 0, note: "今日暂未训练" }
        ],
        chart: {
          primary: {
            label: "体重 (kg)",
            unit: "kg",
            color: "#2CC5C5",
            values: [null, 71.25, null, null, 71.15, 71.1, null],
            minY: 69,
            maxY: 73
          },
          secondary: {
            label: "BMI",
            unit: "",
            color: "#E62334",
            values: [null, 27.15, null, null, 27.11, 27.09, null],
            minY: 23.5,
            maxY: 28.0,
            baseline: 24.0,
            baselineLabel: "正常上限 BMI 24.0 (63.0kg)"
          },
          details: [
            "当日无体重记录（11/21 体重 71.55 kg）",
            "体重 71.25 kg（较 11/21 -0.30 kg）· BMI 27.15",
            "当日无体重记录",
            "当日无体重记录",
            "体重 71.15 kg（较 11/25 -0.10 kg）· BMI 27.11",
            "体重 71.1 kg（三连降 · 较上周 -0.45 kg）· BMI 27.09",
            "今日暂未在体重小本记录"
          ]
        },
        metrics: [
          { label: "当前体重", value: "71.1 kg", delta: "较上周 71.55 (-0.45 kg)", tone: "good", ref: "近30天均 71.36 (-0.26) · BMI 27.1" },
          { label: "周总运动时长", value: "5h 04m", delta: "较上周 1h 12m (+322%)", tone: "good", ref: "有氧 3h 04m + 力量 2h 00m（已去重）" },
          { label: "本周消耗卡路里", value: "2,140 kcal", delta: "较上周 582 (+268%)", tone: "good", ref: "有氧 1,526 + 力量 614 kcal" },
          { label: "本周力量总负重", value: "10,398 kg", delta: "较上周 0 kg (新增 44 组)", tone: "good", ref: "11/24 6,282 kg · 11/27 4,116 kg" },
          { label: "周总训练负荷", value: "264 TL", delta: "较上周 107 TL (+147%)", tone: "good", ref: "近30天周均 123 TL (+115%)" },
          { label: "当前负荷比", value: "0.67", delta: "较上周日 0.28 (+0.39)", tone: "good", ref: "近30天均 0.35 (+0.32)" }
        ],
        steps: {
          analysisLead: "昨晚果断补上第 3 次爬坡，整周运动量直接跨上新台阶。",
          analysisDetail: "近 7 天 3 练累计消耗 2,140 kcal（较上周暴涨 268%），有氧训练负荷冲到 264 TL（已达到上周建议的 240–270 目标区间），负荷比昨天一度摸到 0.80，今天稳定在 0.67（Performance 状态），体能正式进入上升通道。",
          adviceLead: "这周稳住「每周 3 练」节奏，顺手把晨起体重记上。",
          adviceDetail: "今天正常歇一天，周二/周四/周日继续「力量 + 爬坡」循环，同时今早在体重小本补记一次体重，看看昨晚 523 kcal 爬坡后有没有再创新低。"
        }
      },
      status: {
        title: "综合状态",
        updatedAt: "11-30 09:19 · Mac",
        subtitle: "日间压力与静息心率走势 · 体能基线",
        wowBadge: { text: "今日压力大降至 24 + 静息心率 62 → 状态极佳可正常推进", tone: "good" },
        takeaways: [
          "高压解除：昨晚爬坡泄压 + 早睡，今日压力从 71 直接掉到 24（超放松）。",
          "心率新低：今早静息心率降到 62 bpm（近月最低），身体恢复极快。",
          "节奏建议：当前恢复度 96% 状态满格，今天轻休养蓄力，明天放开练。"
        ],
        chart: {
          primary: {
            label: "日间平均压力",
            unit: "",
            color: "#F5C438",
            values: [62, 64, 54, 54, 36, 71, 24],
            minY: 0,
            maxY: 90,
            baseline: 52.1,
            baselineLabel: "7天压力均值 52.1"
          },
          secondary: {
            label: "静息心率 (bpm)",
            unit: "bpm",
            color: "#E62334",
            values: [71, 71, 69, null, 66, null, 62],
            minY: 58,
            maxY: 76
          },
          details: [
            "压力 62 · 静息心率 71 bpm（本周最高）",
            "压力 64 · 静息心率 71 bpm（本周最高）",
            "压力 54 · 静息心率 69 bpm（开始回落）",
            "压力 54 · 静息心率无记录",
            "压力 36 · 静息心率 66 bpm",
            "压力 71（偏高）· 晚间 1 小时爬坡泄压",
            "压力 24（近30天最低）· 静息心率 62 bpm（近月最低）· 恢复度 96%"
          ]
        },
        metrics: [
          { label: "当前恢复度", value: "96%", delta: "Fresh · 完全恢复 10h", tone: "good", ref: "近30天长期负荷 CTL 38–40" },
          { label: "平均静息心率", value: "67.8 bpm", delta: "较上周 68.3 (-0.5)", tone: "good", ref: "近30天均 67.5 bpm (+0.3)" },
          { label: "日均压力指数", value: "52.1", delta: "较上周 61.6 (-9.5)", tone: "good", ref: "近30天均 55.4 (-3.3)" },
          { label: "体能评估基线", value: "VO2max 44", delta: "跑力 73 · 阈值 5:15/km", tone: "neutral", ref: "半马 1:59:29 · 全马 4:14:21" }
        ],
        steps: {
          analysisLead: "昨晚「爬坡出汗 + 00:32 早睡」这套组合拳，直接把身体调回巅峰状态。",
          analysisDetail: "昨天压力还冲在 71，今天一觉醒来直接暴降到 24（近 30 天最低），静息心率也一路从 71 bpm 降到 62 bpm，7 天平均压力比上周大降 9.5 分；就算昨晚刚爬了 1 小时坡，今早恢复度依然高达 96%。",
          adviceLead: "这套「有氧泄压 + 00:30 早睡」就是最适合你的满血公式，照着复用就行。",
          adviceDetail: "今天正常休息、晚上继续早睡，明天恢复度回到 100% 后正好高质量完成本周第一练。"
        }
      },
      advice: {
        training: [
          "近 7 天已达标 3 练（负荷 264 TL），今天正常休整，明天（周二）开启新一轮「力量 + 爬坡」。",
          "稳住每周 3 练节奏，推动负荷比站稳 0.80 黄金区，带动长期体能（CTL）向上突破。"
        ],
        recovery: [
          "继续守住 00:30 前入睡，把昨晚 74 分的优质睡眠变成常态，逐步拉高深睡占比。",
          "晨起在体重小本记录体重，持续跟踪三连降后的减脂进度。"
        ]
      }
    },
    {
      id: "2026-11-23_2026-11-29",
      label: "2026.11.23 — 11.29（近 7 天）",
      prevLabel: "2026.11.16 — 11.22",
      syncMeta: {
        latestDate: "2026-11-29",
        watchSyncedToday: true,
        missingTodayFields: []
      },
      statusLevel: "warning",
      statusBadge: "运动回升 · 睡眠偏弱 · 今日压力偏高",
      summary: {
        updatedAt: "11-29 20:38 · Mac",
        verdictLines: [
          { label: "最近睡眠", text: "偏弱且较上周略有下滑——主睡眠均长 4h 28m（-21m），凌晨 1–4 点入睡导致两晚 REM 归零。" },
          { label: "最近锻炼", text: "显著好转——完成 2 次 1 小时室内爬坡，周总负荷 180（较上周 +68%），心率稳在有氧区。" },
          { label: "整体状态", text: "体能满电但压力冲高——今日恢复度 100%、周中静息心率降至 66 bpm，但今日压力升至 70。" },
          {
            label: "关键建议",
            items: [
              "睡眠作息：下周先把入睡前移到 00:30 前，拉回 7 小时完整主睡眠。",
              "运动减脂：下周凑够一周 3 练，体重已三连降（71.1 kg），继续稳步下探。",
              "压力管理：高压日优先 45 分钟轻松有氧或散步泄压，不上高强度间歇。"
            ]
          }
        ],
        bullets: [
          {
            tag: "整体定调",
            tone: "neutral",
            lead: "这周练得比上周好，但睡得还是太晚，今天压力也有点大。",
            text: "运动时长比上周多了七成，体能正在往上走；但有 3 晚没完整记到睡眠，熬夜已经明显拖慢了恢复。"
          },
          {
            tag: "核心亮点",
            tone: "good",
            lead: "两次爬坡练得很扎实，身体恢复底子也不错。",
            text: "本周训练量涨了 68% 到 180；11/28 只要稍微睡好一点，HRV 就冲到 56 ms、静息心率降到 66 bpm、压力降到 36，说明身体缓得很快。"
          }
        ],
        kpis: [
          { label: "7日平均主睡眠", value: "4h 28m", unit: "", delta: "较上周 -21m", tone: "danger", sparkline: [0.37, 6.68, 3.88, 4.53, 1.65, 5.78, null], sparkColor: "#00A870" },
          { label: "7日平均睡眠评分", value: "45.0", unit: "分", delta: "较上周 46.9 (-1.9)", tone: "danger", sparkline: [null, 68, 37, 24, null, 51, null], sparkColor: "#00A870" },
          { label: "7日运动时长", value: "4h 04m", unit: "", delta: "较上周 1h 12m (+240%)", tone: "good", sparkline: [0, 115, 0, 0, 129, 0, 0], sparkColor: "#E62334" },
          { label: "7日运动卡路里", value: "1,617", unit: "kcal", delta: "较上周 582 (+178%)", tone: "good", sparkline: [0, 697, 0, 0, 920, 0, 0], sparkColor: "#E62334" }
        ]
      },
      dates: ["11/23", "11/24", "11/25", "11/26", "11/27", "11/28", "11/29"],
      sleep: {
        title: "睡眠评估",
        updatedAt: "11-29 20:38 · Mac",
        subtitle: "总睡眠与深睡时长走势 · 按醒来日归属",
        wowBadge: { text: "本周晚睡拖累时长与 REM → 下周前移至 00:30 前入睡", tone: "danger" },
        takeaways: [
          "整体表现：主睡眠均长 4h 28m（较上周 -21m），均分 45.0 分偏弱。",
          "核心原因：平均入睡延后至 02:33，导致两晚 REM 归零、深睡不足。",
          "下周重点：先把入睡前移至 00:30 前，拉回 7 小时完整主睡眠。"
        ],
        chart: {
          primary: {
            label: "总睡眠时长 (h)",
            unit: "h",
            color: "#6C7BFF",
            values: [0.37, 6.68, 3.88, 4.53, 1.65, 5.78, null],
            minY: 0,
            maxY: 8.5,
            ignorePeakValleyIndices: [0, 4]
          },
          secondary: {
            label: "深度睡眠时长 (h)",
            unit: "h",
            color: "#2CC5C5",
            values: [null, 1.01, 0.35, 0.25, null, 0.72, null],
            minY: 0,
            maxY: 2.0,
            baseline: 1.0,
            baselineLabel: "深睡参考 1.0h"
          },
          details: [
            "仅记录晚间小睡 22m（20:50–21:16），无主睡眠",
            "评分 68 · 主睡 5h37m (01:46–07:41) + 小睡 1h04m · 深睡 17% / REM 14%",
            "评分 37 · 主睡 3h53m (02:29–06:50) · 深睡 8% / REM 0%",
            "评分 24 · 主睡 2h36m (04:49–08:27) + 小睡 1h56m · 深睡 7% / REM 0% / 清醒 28%",
            "仅记录早晨小睡 1h39m (06:54–08:58)，无主睡眠",
            "评分 51 · 主睡 5h47m (01:07–08:20) · 深睡 10% / REM 6% / 清醒 1h26m",
            "今日睡眠数据尚未同步或未佩戴"
          ]
        },
        metrics: [
          { label: "平均睡眠评分", value: "45.0 分", delta: "较上周 46.9 (-1.9)", tone: "danger", ref: "近30天均 51.7 (-6.7)" },
          { label: "平均深睡比例", value: "10.5%", delta: "较上周 9.1% (+1.4%)", tone: "good", ref: "近30天均 11.5% (-1.0%)" },
          { label: "平均 REM 比例", value: "5.0%", delta: "较上周 8.3% (-3.3%)", tone: "danger", ref: "近30天均 10.6% (-5.6%)" },
          { label: "平均主睡眠时长", value: "4h 28m", delta: "较上周 4h 49m (-21m)", tone: "danger", ref: "近30天均 5h 14m (-46m)" },
          { label: "平均入睡时间", value: "02:33", delta: "较上周 02:20 (晚 13m)", tone: "danger", ref: "近30天均 01:53 (晚 40m)" },
          { label: "平均起床时间", value: "07:50", delta: "较上周 08:00 (早 10m)", tone: "neutral", ref: "近30天均 07:46 (晚 4m)" }
        ],
        steps: {
          analysisLead: "这周睡得比上周还差，主要就是熬夜太晚，好在身体底子还扛得住。",
          analysisDetail: "平均主睡眠又少了 21 分钟，凌晨 1–4 点才睡导致 11/25–26 连续两晚没有 REM 睡眠、评分最低掉到 24 分；好在有记录的 4 晚 HRV 都在 45–56 ms（高于 41 ms 基线），11/28 已经反弹到 56 ms。",
          adviceLead: "下周就抓一件事：尽量在 00:30 前上床睡觉。",
          adviceDetail: "先把每晚连续睡眠拉回 7 小时以上，把缺掉的深度修复补回来；晚上睡觉记得扣紧手表，别漏记数据。"
        }
      },
      sport: {
        title: "运动表现",
        updatedAt: "11-29 20:38 · Mac",
        subtitle: "7 天训练日历 · 体重 BMI · 力量与负荷",
        wowBadge: { text: "本周消耗 1,617 kcal + 力量 10.4 吨 → 下周凑够一周 3 练", tone: "good" },
        takeaways: [
          "训练回升：本周 2 练消耗 1,617 kcal（+178%），力量累计 10.4 吨。",
          "体重趋势：体重已三连降至 71.1 kg（较上周 -0.45 kg），稳步下探。",
          "下周重点：保持「力量 + 爬坡」节奏，把频次从 2 练加到一周 3 练。"
        ],
        calendar: [
          { date: "11/23", weekday: "周一", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/24", weekday: "周二", active: true, label: "力量 + 爬坡", calories: 697, note: "爬坡 501 + 力量 196 kcal · 6,282 kg" },
          { date: "11/25", weekday: "周三", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/26", weekday: "周四", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/27", weekday: "周五", active: true, label: "力量 + 爬坡", calories: 920, note: "爬坡 502 + 力量 418 kcal · 4,116 kg" },
          { date: "11/28", weekday: "周六", active: false, label: "休息", calories: 0, note: "无训练记录" },
          { date: "11/29", weekday: "周日", active: false, label: "休息", calories: 0, note: "无训练记录" }
        ],
        chart: {
          primary: {
            label: "体重 (kg)",
            unit: "kg",
            color: "#2CC5C5",
            values: [null, null, 71.25, null, null, 71.15, 71.1],
            minY: 69,
            maxY: 73
          },
          secondary: {
            label: "BMI",
            unit: "",
            color: "#E62334",
            values: [null, null, 27.15, null, null, 27.11, 27.09],
            minY: 23.5,
            maxY: 28.0,
            baseline: 24.0,
            baselineLabel: "正常上限 BMI 24.0 (63.0kg)"
          },
          details: [
            "当日无体重记录",
            "当日无体重记录（11/21 体重 71.55 kg）",
            "体重 71.25 kg（较 11/21 -0.30 kg）· BMI 27.15",
            "当日无体重记录",
            "当日无体重记录",
            "体重 71.15 kg（较 11/25 -0.10 kg）· BMI 27.11",
            "体重 71.1 kg（三连降 · 较上周 -0.45 kg）· BMI 27.09"
          ]
        },
        metrics: [
          { label: "当前体重", value: "71.1 kg", delta: "较上周 71.55 (-0.45 kg)", tone: "good", ref: "近30天均 71.36 (-0.26) · BMI 27.1" },
          { label: "周总运动时长", value: "4h 04m", delta: "较上周 1h 12m (+240%)", tone: "good", ref: "有氧 2h 04m + 力量 2h 00m（已去重）" },
          { label: "本周消耗卡路里", value: "1,617 kcal", delta: "较上周 582 (+178%)", tone: "good", ref: "有氧 1,003 + 力量 614 kcal" },
          { label: "本周力量总负重", value: "10,398 kg", delta: "较上周 0 kg (新增 44 组)", tone: "good", ref: "11/24 6,282 kg · 11/27 4,116 kg" },
          { label: "周总训练负荷", value: "180 TL", delta: "较上周 107 TL (+68%)", tone: "good", ref: "近30天周均 104 TL (+73%)" },
          { label: "当前负荷比", value: "0.52", delta: "较上周日 0.31 (+0.21)", tone: "good", ref: "近30天均 0.33 (+0.19)" }
        ],
        steps: {
          analysisLead: "这周锻炼进步很明显，每次都是「力量 + 爬坡」练到位了，就是一周只练两次有点少。",
          analysisDetail: "总消耗冲到 1,617 kcal（较上周大涨 178%），新增 2 次全身力量训练共推起 10.4 吨；有氧负荷也比上周涨了 68%，但因为只练了两次，负荷比 0.52 仍偏低，体能暂时还停在原地。",
          adviceLead: "保持「力量 + 有氧」的扎实节奏，下周多加一次，凑够一周 3 练。",
          adviceDetail: "把周总负荷拉到 240–270（比如周二、周四、周日各练一次），配合每天早晨在训记记录体重，下周就能看出减脂和力量同步变化。"
        }
      },
      status: {
        title: "综合状态",
        updatedAt: "11-29 20:38 · Mac",
        subtitle: "日间压力与静息心率走势 · 体能基线",
        wowBadge: { text: "体能满电但今日压力冲至 70 → 先轻松有氧泄压再早睡", tone: "warning" },
        takeaways: [
          "恢复底子：今日恢复度 100%、周中静息心率降至 66 bpm，体能满电。",
          "压力波动：昨日压力刚回落至 36，今日骤升至 70，明显偏高。",
          "应对建议：高压日做 45 分钟轻松有氧或散步泄压，今晚早睡观察回落。"
        ],
        chart: {
          primary: {
            label: "日间平均压力",
            unit: "",
            color: "#F5C438",
            values: [70, 62, 64, 54, 54, 36, 70],
            minY: 0,
            maxY: 90,
            baseline: 58.6,
            baselineLabel: "7天压力均值 58.6"
          },
          secondary: {
            label: "静息心率 (bpm)",
            unit: "bpm",
            color: "#E62334",
            values: [null, 71, 71, 69, null, 66, null],
            minY: 58,
            maxY: 76
          },
          details: [
            "压力 70（偏高）· 静息心率无记录",
            "压力 62 · 静息心率 71 bpm（本周最高）",
            "压力 64 · 静息心率 71 bpm（本周最高）",
            "压力 54 · 静息心率 69 bpm（开始回落）",
            "压力 54 · 静息心率无记录",
            "压力 36（本周最低）· 静息心率 66 bpm（本周最低）",
            "压力 70（偏高）· 恢复度 100% · 静息心率无记录"
          ]
        },
        metrics: [
          { label: "当前恢复度", value: "100%", delta: "Fresh · 完全恢复 0h", tone: "good", ref: "近30天长期负荷 CTL 38–40" },
          { label: "平均静息心率", value: "69.3 bpm", delta: "较上周 68.1 (+1.2)", tone: "neutral", ref: "近30天均 67.7 bpm (+1.6)" },
          { label: "日均压力指数", value: "58.6", delta: "较上周 59.4 (-0.8)", tone: "warning", ref: "近30天均 56.4 (+2.2)" },
          { label: "体能评估基线", value: "VO2max 44", delta: "跑力 73 · 阈值 5:15/km", tone: "neutral", ref: "半马 1:59:29 · 全马 4:14:21" }
        ],
        steps: {
          analysisLead: "身体已经完全歇过来了，但今天压力突然飙高，大概率不是练累的。",
          analysisDetail: "今天恢复度 100%，静息心率周中也一路降到 66 bpm，说明没有练过头；反常的是压力大起大落——昨天刚降到 36，今天直接冲到 70（偏高），更像是生活工作或没睡好导致的。",
          adviceLead: "今天别上高强度，去轻松动一动出出汗、把压力散掉就行。",
          adviceDetail: "做个 45 分钟轻松有氧（心率 135–145 bpm）或者散步拉伸最合适，今晚早点睡，明天看看压力能不能回落到 55 以下。"
        }
      },
      advice: {
        training: [
          "今日（11/29）恢复度 100%，可安排 45–60 分钟中低强度有氧（室内爬坡或 6–8 km 轻松跑，心率 135–145 bpm），兼顾提升负荷比与释放压力。",
          "下周将训练频次从 2 次稳步提至 3 次，保持 2 次 1 小时有氧底座 + 1 次节奏跑刺激，推动长期体能（CTL）向上突破。"
        ],
        recovery: [
          "将入睡时间从凌晨 2–4 点前移至 00:30 前，保证完整主睡眠 7 小时以上，优先修复归零的 REM 睡眠。",
          "保持夜间连续佩戴手表（本周缺失 3 晚），下周即可获得连续 7 天完整的睡眠与静息心率对比曲线。"
        ]
      }
    }
  ]
};
