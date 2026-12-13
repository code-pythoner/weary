<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Cache-Control" content="no-store, no-cache, must-revalidate">
<meta http-equiv="Pragma" content="no-cache">
<meta http-equiv="Expires" content="0">
<title>正在启动</title>
<style>
  :root { --ink:#8a9099; --line:#c9cdd3; --core:#aeb4bd; }
  * { box-sizing:border-box; }
  html,body { height:100%; margin:0; background:#fff; color:var(--ink);
              font:400 14px/1.6 ui-sans-serif,system-ui,"Microsoft YaHei",sans-serif; }
  body { display:flex; flex-direction:column; align-items:center; justify-content:center; gap:8px; }

  /* ===== 加载图形：每个虚线圆各自绕自己的圆心顺时针自转 ===== */
  .art { width:min(600px,86vw); height:auto; }
  .dash { fill:none; stroke:var(--line); stroke-width:1; stroke-dasharray:3 4; }
  .core { fill:none; stroke:var(--core); stroke-width:1.2; }
  .ring { fill:none; stroke:var(--line); stroke-width:1; stroke-dasharray:3 4;
          transform-box:view-box; transform-origin:var(--x) var(--y);
          animation:spin var(--d,18s) linear infinite; }
  @keyframes spin { to { transform:rotate(360deg); } }

  .status { margin-top:18px; letter-spacing:.06em; }
  /* 无倒计时：进度条只做不确定态流动，不表示剩余时间 */
  .bar { width:min(220px,60vw); height:2px; background:#e8ebef; margin-top:14px; overflow:hidden; }
  .bar > i { display:block; height:100%; width:38%; background:#a8b0ba;
             animation:barflow 1.25s ease-in-out infinite; }
  @keyframes barflow { 0% { transform:translateX(-110%); } 100% { transform:translateX(300%); } }
  .launch { margin-top:20px; color:#7dd3fc; font-size:15px; font-weight:600;
            text-decoration:underline; text-underline-offset:6px; word-break:break-all;
            text-align:center; padding:0 24px; opacity:.4; transition:opacity .3s; }
  .launch.ready { opacity:1; }
  .probe { margin-top:8px; font-size:12px; color:#9aa1aa; min-height:18px; text-align:center; }
  .probe.ok { color:#4b9e77; }
  .probe.bad { color:#b45353; }
  .err { margin-top:6px; color:#b45353; font-size:12px; }
  .btn { margin-top:10px; display:none; border:1px solid var(--line); background:#fff;
         color:var(--ink); border-radius:4px; padding:4px 14px; cursor:pointer; font:inherit; }
  .btn.show { display:inline-block; }

  /* ===== 右下角金属齿轮组（两层，轴心固定，齿轮各自反向转）===== */
  .gearbox { position:fixed; right:10px; bottom:8px; width:270px; height:205px;
             opacity:.85; pointer-events:none; }
  .gear { transform-box:view-box; }
  .link { stroke:#b9c0c8; stroke-width:1.2; stroke-dasharray:3 5; fill:none;
          opacity:.7; animation:flow 1.4s linear infinite; }
  @keyframes flow { to { stroke-dashoffset:-16; } }
  @keyframes cw  { to { transform:rotate(360deg); } }
  @keyframes ccw { to { transform:rotate(-360deg); } }
</style>
</head>
<body>

<svg class="art" viewBox="0 0 600 360" aria-hidden="true">
  <!-- 两条虚线轴静止做参照 -->
  <g class="dash">
    <line x1="80" y1="180" x2="540" y2="180"/>
    <line x1="465" y1="18" x2="370" y2="342"/>
  </g>
  <!-- 5 个圆，各自顺时针自转，周期不同 -->
  <circle class="ring" cx="250" cy="150" r="42"  style="--x:250px;--y:150px;--d:11s"/>
  <circle class="ring" cx="350" cy="120" r="78"  style="--x:350px;--y:120px;--d:19s"/>
  <circle class="ring" cx="240" cy="215" r="62"  style="--x:240px;--y:215px;--d:15s"/>
  <circle class="ring" cx="425" cy="195" r="62"  style="--x:425px;--y:195px;--d:15s"/>
  <circle class="ring" cx="300" cy="180" r="120" style="--x:300px;--y:180px;--d:28s"/>
  <g class="core">
    <path d="M270 178 H378 M270 180 H378 M270 182 H378"/>
    <path d="M430 132 Q446 166 482 180 Q446 194 430 228 Q414 194 378 180 Q414 166 430 132 Z"/>
  </g>
</svg>

<div class="status"><span id="txt">正在加载仪表板..</span></div>
<div class="bar"><i id="fill"></i></div>
<a class="launch" id="launch" href="#" rel="noopener">立即打开</a>
<div class="probe" id="probe">正在准备测试…</div>
<button class="btn" id="retry">重新测试</button>
<div class="err" id="err"></div>

<svg class="gearbox" id="gearbox" viewBox="0 0 270 205" aria-hidden="true"></svg>

<script>
  // ===== 程序每 24h 只改这一行（AUTO-UPDATE-LINE）=====
  const TARGET_URL = "https://7d90c9081373a2.app.lhr.life"; // AUTO-UPDATE-LINE
  // ===================================================

  const MIN_MS = 7000;               // 最短展示 7s（即使秒测通也等满）
  const MAX_MS = 30000;              // 最长找 30s，仍没测通才提示"未找到"
  const REFRESH_EVERY = 1200;        // 每轮测试间隔
  const DEFAULT_URL = "https://github.com/cloudflare/workers-sdk";
  const CACHE_BUST_TARGET = true;    // 跳转时给目标加时间戳参数，避开浏览器缓存
  const RAW_HTML = "https://raw.githubusercontent.com/code-pythoner/weary/main/index.html";
  const LINE_RE = /const\s+TARGET_URL\s*=\s*["']([^"']+)["']\s*;\s*\/\/\s*AUTO-UPDATE-LINE/;

  const $ = id => document.getElementById(id);
  const params = new URLSearchParams(location.search);
  const auto = params.get("go") !== "0";

  function safeUrl(raw) {
    try { const u = new URL(raw); return (u.protocol === "https:" || u.protocol === "http:") ? u.toString() : null; }
    catch { return null; }
  }
  function timed(p, ms) {
    return new Promise((res, rej) => {
      const t = setTimeout(() => rej(new Error("timeout")), ms);
      p.then(v => { clearTimeout(t); res(v); }, e => { clearTimeout(t); rej(e); });
    });
  }
  function bust(u) {
    if (!CACHE_BUST_TARGET) return u;
    return u + (u.includes("?") ? "&" : "?") + "_launch=" + Date.now();
  }
  function setLink(u) {
    const a = $("launch");
    a.href = u; a.textContent = u; a.title = u;
    a.rel = "noopener noreferrer";
    a.classList.add("ready");
  }
  function setProbe(msg, cls) { $("probe").textContent = msg; $("probe").className = "probe" + (cls ? " " + cls : ""); }

  // ---- 1. 破缓存：三源并发（不再串行，避免单轮耗掉整个窗口），谁先给出有效地址用谁 ----
  async function fetchLatest() {
    const t = Date.now();
    const self = location.origin + location.pathname;
    const txtUrl = new URL("target.txt", location.href).href;   // 相对当前页面，兼容 /weary/ 与 /weary/index.html
    const sources = [
      self + "?_=" + t,                       // 自身 HTML，带唯一参数 + no-store
      RAW_HTML + "?_=" + t,                   // raw 源，缓存更短
      txtUrl + "?_=" + t                      // 可选：程序侧额外写的一行纯地址
    ];
    const one = s => timed(
      fetch(s, { cache: "no-store" }).then(r => r.ok ? r.text() : Promise.reject(new Error("HTTP " + r.status))),
      2200
    ).then(txt => {
      const m = txt.match(LINE_RE);
      return safeUrl(m && m[1]) || safeUrl(txt.trim());
    }).catch(() => null);

    return new Promise(res => {
      let done = false, left = sources.length;
      sources.forEach(s => one(s).then(u => {
        if (!done && u) { done = true; res(u); }
        if (--left === 0 && !done) res(null);
      }));
    });
  }

  // ---- 2. 加载期间测试：优先用 /ws 握手判定目标真活着（WebSocket 不受 CORS 限制）----
  function probe(url) {
    return (async () => {
      const base = url.replace(/\/+$/, "");
      try {
        const ok = await new Promise(res => {
          let w, done = false, timer;
          const fin = v => { if (done) return; done = true; clearTimeout(timer); try { w && w.close(); } catch {} res(v); };
          try { w = new WebSocket(base.replace(/^http/, "ws") + "/ws"); } catch { return fin(false); }
          timer = setTimeout(() => fin(false), 1500);
          w.onopen = () => fin(true);
          w.onerror = () => fin(false);
        });
        if (ok) return "ok";
      } catch {}
      // 弱兜底：只判断网络层有没有响应（跨域 no-cors 读不到内容，但能区分连不上）
      try {
        await timed(fetch(base + "/health?_=" + Date.now(), { mode: "no-cors", cache: "no-store" }), 900);
        return "weak";
      } catch { return false; }
    })();
  }

  const target = safeUrl(TARGET_URL) || safeUrl(DEFAULT_URL);
  const override = safeUrl(params.get("url"));   // ?url= 临时预览，优先级最高
  let latest = null, confirmed = null;
  const t0 = Date.now();
  let jumped = false, ended = false, rounds = 0;

  // ---- 自动跳转：测通且已过最短展示时间，立刻跳；带兜底防 replace 被忽略 ----
  function go(url) {
    if (jumped || !auto || !url) return;
    jumped = true;
    const dest = bust(url);
    $("txt").textContent = "已测通，正在打开…";
    setProbe("已测通：" + url, "ok");
    try { location.replace(dest); } catch { location.href = dest; }
    setTimeout(() => { if (!jumped) return; try { location.href = dest; } catch {} }, 1200);
  }
  function maybeGo() {
    if (!auto || jumped || ended) return;
    if (confirmed && Date.now() - t0 >= MIN_MS) go(confirmed);
  }

  // ---- 只有 30s 真的没测通，才说"未找到"；此时 <a> 仍指向最新拿到的地址 ----
  function notFound() {
    if (ended || jumped) return;
    ended = true;
    $("txt").textContent = "未找到可用网址（已尝试 30 秒）";
    setProbe("没有测通任何地址，可手动打开或点「重新测试」", "bad");
    setLink(override || latest || target);
    $("retry").classList.add("show");
  }

  // ---- 3. 每轮：拉最新 → 并发测候选 → 立刻换 <a> → 测通就准备跳 ----
  async function cycle() {
    rounds++;
    const got = await fetchLatest();
    if (got) {
      latest = got;
      setLink(got);                     // 拿到新地址就更新超链接，不等测通
    }
    const cands = [...new Set([override, latest, confirmed, target].filter(Boolean))].slice(0, 3);
    const rs = await Promise.all(cands.map(async u => [u, await probe(u)]));
    const hit = rs.find(x => x[1] === "ok") || rs.find(x => x[1] === "weak");
    if (hit) {
      confirmed = hit[0];
      setLink(confirmed);
      setProbe(hit[1] === "ok" ? "已测通（第 " + rounds + " 轮）：" + confirmed
                               : "弱连通（跨域受限）：" + confirmed, "ok");
      if (!auto) $("txt").textContent = "已测通，点击打开";
      maybeGo();
      return true;
    }
    setLink(override || latest || target);
    setProbe("第 " + rounds + " 轮未测通，继续测试…", "bad");
    maybeGo();                           // 之前轮次已测通过的话，7s 一满就跳
    return false;
  }

  // ---- 4. 无倒计时：最短 7s、最长 30s，测通即跳，没测通到 30s 才提示 ----
  (async function loop() {
    while (!jumped && !ended && Date.now() - t0 < MAX_MS) {
      await cycle();
      if (jumped || ended) return;
      await new Promise(r => setTimeout(r, REFRESH_EVERY));
    }
    if (!jumped && !ended) notFound();
  })();
  setTimeout(() => { maybeGo(); }, Math.max(0, MIN_MS - (Date.now() - t0)));   // 7s 到点即检查
  setTimeout(notFound, MAX_MS + 60);                                          // 30s 硬兜底

  $("retry").onclick = async () => {
    if (jumped) return;
    ended = false;
    setProbe("正在重新测试…", "");
    $("retry").classList.remove("show");
    await cycle();
    if (!jumped && !confirmed) { $("retry").classList.add("show"); }
  };

  // ---- 5. 右下角 6 个金属 3D 齿轮：两层、大小不一、相邻反向、交叉传动 ----
  (function buildGears() {
    const box = $("gearbox");

    // defs：金属渐变 + 轮毂径向渐变 + 投影 + 顶部高光
    const defs = `<defs>
      <linearGradient id="metal" x1="0" y1="0" x2="0.85" y2="1">
        <stop offset="0%"   stop-color="#f4f6f8"/>
        <stop offset="22%"  stop-color="#c3c9d1"/>
        <stop offset="48%"  stop-color="#8c949e"/>
        <stop offset="68%"  stop-color="#e8ebef"/>
        <stop offset="100%" stop-color="#727a85"/>
      </linearGradient>
      <linearGradient id="side" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#6b7280"/><stop offset="100%" stop-color="#3e444d"/>
      </linearGradient>
      <radialGradient id="hub" cx="35%" cy="30%" r="75%">
        <stop offset="0%" stop-color="#fbfcfd"/>
        <stop offset="55%" stop-color="#b7bec7"/>
        <stop offset="100%" stop-color="#737b86"/>
      </radialGradient>
      <filter id="gshadow" x="-60%" y="-60%" width="220%" height="220%">
        <feDropShadow dx="2" dy="5" stdDeviation="3.5" flood-color="#59616c" flood-opacity=".45"/>
      </filter>
    </defs>`;

    // 带梯形齿的整块轮廓 path（比拼接 rect 更像一体成型的金属件）
    function gearPath(cx, cy, R, teeth) {
      const root = R * 0.78, step = 2 * Math.PI / teeth, pts = [];
      const P = (r, a) => [(cx + r * Math.cos(a)).toFixed(1), (cy + r * Math.sin(a)).toFixed(1)].join(",");
      for (let i = 0; i < teeth; i++) {
        const a = i * step;
        pts.push(P(root, a), P(R, a + step * 0.16), P(R, a + step * 0.40), P(root, a + step * 0.58));
      }
      return "M" + pts.join(" L") + " Z";
    }

    // 上层 3 个、下层 3 个；半径刻意不一，齿数随半径变化；相邻反向
    const up = [[42,54,30,12],[112,50,21,10],[182,56,27,11]];
    const dn = [[76,142,24,10],[148,148,34,14],[220,140,19,9]];
    const D = 4;   // 侧面厚度（向下偏移），制造 3D 立体感

    function gear(cx, cy, R, teeth, cwTurn) {
      const d = gearPath(cx, cy, R, teeth);
      const side = gearPath(cx, cy + D, R, teeth);
      const dur = (R / 26 * 6).toFixed(2) + "s";   // 大轮转得慢，线速度接近，像真咬合
      return `<g class="gear" style="transform-origin:${cx}px ${cy}px;animation:${cwTurn ? "cw" : "ccw"} ${dur} linear infinite">
        <path d="${side}" fill="url(#side)" opacity=".9"/>
        <path d="${d}" fill="url(#metal)" stroke="#69717c" stroke-width=".8" filter="url(#gshadow)"/>
        <circle cx="${cx}" cy="${cy}" r="${(R*0.70).toFixed(1)}" fill="none" stroke="rgba(255,255,255,.72)" stroke-width="2"/>
        <circle cx="${cx}" cy="${cy}" r="${(R*0.60).toFixed(1)}" fill="url(#hub)" stroke="#7a828d" stroke-width="1"/>
        <circle cx="${cx}" cy="${cy}" r="${(R*0.48).toFixed(1)}" fill="none" stroke="rgba(45,50,58,.28)" stroke-width="3"/>
        <path d="M ${cx-R*0.52} ${cy-R*0.18} A ${R*0.55} ${R*0.55} 0 0 1 ${cx+R*0.10} ${cy-R*0.54}"
              fill="none" stroke="rgba(255,255,255,.85)" stroke-width="2.2" stroke-linecap="round"/>
        <circle cx="${cx}" cy="${cy}" r="${(R*0.21).toFixed(1)}" fill="#40464f" stroke="#d7dbe0" stroke-width="1.2"/>
        <circle cx="${cx-1}" cy="${cy-1}" r="${(R*0.09).toFixed(1)}" fill="#aeb5be" opacity=".8"/>
      </g>`;
    }

    // 交叉传动支架：轴心固定，所以连杆不跟着转，用虚线流动表现"传动中"
    let links = "";
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++)
      if (Math.abs(up[i][0] - dn[j][0]) <= 72)
        links += `<path class="link" d="M${up[i][0]},${up[i][1]} L${dn[j][0]},${dn[j][1]}"/>`;
    for (let i = 0; i < 2; i++)
      links += `<path class="link" d="M${up[i][0]},${up[i][1]} L${up[i+1][0]},${up[i+1][1]}"/>`;
    for (let j = 0; j < 2; j++)
      links += `<path class="link" d="M${dn[j][0]},${dn[j][1]} L${dn[j+1][0]},${dn[j+1][1]}"/>`;

    let gears = "";
    for (let i = 0; i < 3; i++) gears += gear(up[i][0], up[i][1], up[i][2], up[i][3], i % 2 === 0);
    for (let j = 0; j < 3; j++) gears += gear(dn[j][0], dn[j][1], dn[j][2], dn[j][3], j % 2 !== 0);

    box.innerHTML = defs + links + gears;
  })();
</script>
</body>
</html>
