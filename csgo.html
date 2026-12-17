<!doctype html>
<html lang="zh">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>CS 联机 · 一键联机</title>
<link rel="icon" href="data:,">
<style>
:root{--bg:#0a111c;--card:#111e2e;--card2:#16263a;--ink:#e8f1fb;--sub:#8fa6bd;--line:#24384f;
 --ok:#4ade9b;--warn:#fbbf24;--red:#f87171;--brand:#57b7ff;--gold:#ffd166}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background:radial-gradient(900px 560px at 50% -10%,#16304c 0%,transparent 65%),
 linear-gradient(160deg,#0a111c,#0d1826 55%,#091320);color:var(--ink);
 font:14px/1.7 -apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif}
.wrap{max-width:660px;margin:0 auto;padding:28px 18px 60px}
.top{display:flex;align-items:center;gap:10px;justify-content:space-between;flex-wrap:wrap;margin-bottom:20px}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;font-size:16px;letter-spacing:.6px}
.logo{width:34px;height:34px;border-radius:9px;display:grid;place-items:center;font-size:18px;
 background:linear-gradient(145deg,#57b7ff,#1d6fd0);box-shadow:0 6px 18px rgba(50,150,240,.35)}
.tag{font-size:11px;color:var(--brand);background:#152a40;border:1px solid #2b4a68;border-radius:20px;padding:3px 10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:22px;margin-bottom:14px;
 box-shadow:0 16px 42px rgba(0,0,0,.35)}
h1{margin:0 0 6px;font-size:24px;letter-spacing:1px}
.sub{color:var(--sub);font-size:12.5px;margin:0 0 18px}
.badge{display:inline-flex;align-items:center;gap:7px;padding:5px 12px;border-radius:20px;font-size:12px;
 background:#1b2b3d;border:1px solid var(--line);color:var(--sub)}
.badge.on{background:rgba(74,222,155,.12);border-color:rgba(74,222,155,.45);color:var(--ok)}
.badge.off{background:rgba(248,113,113,.1);border-color:rgba(248,113,113,.4);color:var(--red)}
.badge.wait{background:rgba(251,191,36,.1);border-color:rgba(251,191,36,.4);color:var(--warn)}
.dot{width:7px;height:7px;border-radius:50%;background:currentColor;box-shadow:0 0 8px currentColor}
.urlbox{margin:16px 0 6px;padding:12px 14px;background:#0b1725;border:1px solid var(--line);border-radius:9px;
 font:12.5px/1.6 Consolas,Monaco,monospace;word-break:break-all;color:var(--brand)}
.lbl{font-size:11.5px;color:var(--sub);margin-top:10px}
.big{width:100%;margin-top:18px;padding:15px;border:none;border-radius:11px;cursor:pointer;
 font-size:17px;font-weight:800;letter-spacing:1.5px;color:#06131f;
 background:linear-gradient(135deg,#6fe3ff,#3b9bff);box-shadow:0 10px 26px rgba(59,155,255,.3);
 transition:.16s}
.big:hover{filter:brightness(1.08);transform:translateY(-1px)}
.big:active{transform:none}
.big:disabled{background:#23364b;color:#7c94ad;box-shadow:none;cursor:not-allowed;transform:none}
.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
button.sm{padding:8px 13px;font-size:12.5px;border-radius:8px;border:1px solid var(--line);
 background:var(--card2);color:var(--ink);cursor:pointer}
button.sm:hover{border-color:var(--brand)}
input{flex:1;min-width:210px;padding:9px 12px;border:1px solid var(--line);border-radius:8px;
 background:#0b1725;color:var(--ink);outline:none;font-size:12.5px}
input:focus{border-color:var(--brand)}
#msg{margin-top:12px;min-height:20px;font-size:12.5px;color:var(--warn)}
.note{font-size:11.5px;color:var(--sub);line-height:1.9}
.note b{color:var(--gold)}
.kv{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px;margin-top:12px}
.kv div{background:var(--card2);border:1px solid var(--line);border-radius:9px;padding:9px 11px}
.kv .k{font-size:11px;color:var(--sub)}.kv .v{font-size:13px;font-weight:700;margin-top:2px}
footer{text-align:center;color:#5d7590;font-size:11px;margin-top:22px;letter-spacing:.3px}
.hidden{display:none!important}
</style>
</head>
<body>
<div class="wrap">
  <div class="top">
    <div class="brand"><span class="logo">🎮</span> CS 联机 · 一键联机</div>
    <span class="tag" id="ver">固定入口 · 无需记域名</span>
  </div>

  <div class="card">
    <h1>一键进战场</h1>
    <p class="sub">房主开启「一键联机」后，本页会自动拿到当前有效的联机地址并测通，
      点一下（或等倒计时）直接进游戏。域名换了也不用重新发链接。</p>

    <div id="state" class="badge wait"><span class="dot"></span><span id="stateTxt">正在启动…</span></div>
    <div class="urlbox" id="curUrl">—</div>
    <div class="lbl" id="srcLine">地址来源：正在探测…</div>

    <button class="big" id="go" disabled>🎮 一键联机</button>
    <div id="msg"></div>
    <div class="row">
      <button class="sm" id="retest">🔄 重新测试</button>
      <button class="sm" id="copyTarget">📋 复制战场地址</button>
      <button class="sm" id="copyPage">🔗 复制本页网址（发给朋友）</button>
    </div>
    <div class="kv">
      <div><div class="k">本页固定网址</div><div class="v">code-pythoner.github.io/weary/csgo.html</div></div>
      <div><div class="k">最近测通</div><div class="v" id="lastOk">—</div></div>
      <div><div class="k">自动跳转</div><div class="v" id="autoFlag">开（3 秒）</div></div>
    </div>
  </div>

  <div class="card">
    <div class="lbl" style="margin:0 0 8px">地址不对 / 房主给了新域名？手动填一次：</div>
    <div class="row" style="margin-top:0">
      <input id="manual" placeholder="https://xxxx.app.lhr.life/  或  http://192.168.x.x:8080/">
      <button class="sm" id="useManual">使用此地址</button>
      <button class="sm" id="clearManual">清除</button>
    </div>
    <p class="note" style="margin:14px 0 0">
      <b>房主端</b>：双击 <code>一键开启服务器.bat</code>（或
      <code>python 晨鸣联机.py start</code>），设环境变量 <code>GITHUB_TOKEN</code>。
      拿到新域名时会自动把 <b>index.html 与 csgo.html</b> 两页里的地址一起更新、必要时自动创建本页，
      所以朋友只要收藏这个固定网址。<br>
      <b>连不上</b>：先点「重新测试」；仍不行说明房主窗口关了或隧道被回收，<b>no tunnel</b> 就是旧域名已失效，
      等房主重跑一键联机，本页会自动换成新地址。
    </p>
  </div>
  <footer>单端口同源服务 · /health 探测 · 与加载页 AUTO-UPDATE-LINE 同口径 · 加 ?auto=0 关自动跳转</footer>
</div>

<script>
(function(){
  /* 唯一一处：房主端的 --sync-target 只改这一行，其余内容一字不动 */
  const TARGET_URL = ""; // AUTO-UPDATE-LINE

  var $=function(id){return document.getElementById(id)};
  var AUTO = new URLSearchParams(location.search).get('auto') !== '0';
  var TICK = 3, timer = 0, target = '', abort = null;
  $('autoFlag').textContent = AUTO ? '开（'+TICK+' 秒）' : '关（?auto=0）';

  function safeUrl(raw){
    try{ var u=new URL(String(raw||'').trim());
      return (u.protocol==='http:'||u.protocol==='https:') && u.hostname ? u.href : ''; }
    catch(e){ return ''; }
  }
  function say(t){ $('msg').textContent = t||''; }
  function setState(cls,txt){ $('state').className='badge '+cls; $('stateTxt').textContent=txt; }
  function show(u,src){
    target = safeUrl(u);
    $('curUrl').textContent = target || '—（房主还没开启一键联机）';
    $('srcLine').textContent = '地址来源：' + (src||'内嵌同步行');
  }
  function stopTick(){ clearInterval(timer); timer=0; }

  /* 与 index.html 加载页同口径：同源读它的 AUTO-UPDATE-LINE 行作为兜底 */
  function fromIndex(){
    return fetch('./index.html',{cache:'no-store'}).then(function(r){return r.text()}).then(function(t){
      var m=t.match(/^\s*const\s+TARGET_URL\s*=\s*["']([^"']*)["']\s*;\s*\/\/\s*AUTO-UPDATE-LINE\s*$/m);
      return m ? safeUrl(m[1]) : '';
    }).catch(function(){return ''});
  }
  function pickUrl(){
    /* 手动填过就一直用它（有「清除」可退出），比网址参数更强势：
       房主给了新域名时，朋友不必改链接里的 ?url= */
    var m=''; try{ m=safeUrl(localStorage.getItem('csgo_manual_url')); }catch(e){}
    if(m) return Promise.resolve([m,'本机手动地址']);
    var q=safeUrl(new URLSearchParams(location.search).get('url'));
    if(q) return Promise.resolve([q,'网址参数 ?url=']);
    var t=safeUrl(TARGET_URL);
    if(t) return Promise.resolve([t,'csgo.html 同步行']);
    return fromIndex().then(function(u){return [u,'index.html 同步行']});
  }

  function test(){
    stopTick(); abort && abort.abort();
    $('go').disabled = true; setState('wait','正在测通…'); say('');
    return pickUrl().then(function(p){
      show(p[0],p[1]);
      if(!target){
        setState('off','房主暂未开启联机');
        say('还没有可用地址。房主跑一次一键联机（带 --sync-target），本页会自动更新；也可在下方手动填。');
        return false;
      }
      var ctl = new AbortController(); abort = ctl;
      var to = setTimeout(function(){ctl.abort()}, 4000);
      return fetch(target.replace(/\/$/,'') + '/health',
                   {mode:'no-cors',cache:'no-store',signal:ctl.signal})
        .then(function(){ clearTimeout(to); return true; })
        .catch(function(){ clearTimeout(to); return false; });
    }).then(function(ok){
      if(ok){
        setState('on','✅ 已测通，正在打开…');
        $('go').disabled = false; $('go').textContent='🎮 一键联机（'+target.replace(/^https?:\/\//,'').replace(/\/$/,'')+'）';
        $('lastOk').textContent = new Date().toLocaleTimeString('zh-CN',{hour12:false});
        say('联机服务在线。' + (AUTO ? TICK+' 秒后自动进入，点按钮可立即进入。' : '点上方按钮进入。'));
        if(AUTO){
          var left=TICK; $('go').textContent='🎮 一键联机（'+left+'s）';
          timer=setInterval(function(){
            left--;
            if(left<=0){ stopTick(); location.replace(target); }
            else $('go').textContent='🎮 一键联机（'+left+'s）';
          },1000);
        }
      }else if(target){
        setState('off','❌ 暂时连不上');
        say('测通失败：房主窗口可能关了 / 隧道被回收（页面显示 no tunnel）。点「重新测试」重试，或等房主重开一键联机。');
      }
      return ok;
    });
  }

  $('go').onclick=function(){ stopTick(); if(target) location.replace(target); };
  $('retest').onclick=test;
  $('copyTarget').onclick=function(){
    if(!target){ say('当前没有战场地址'); return; }
    navigator.clipboard.writeText(target).then(function(){say('✅ 战场地址已复制')},function(){say('复制失败，请手动选中上面那行')});
  };
  $('copyPage').onclick=function(){
    var u=location.href.split('?')[0];
    navigator.clipboard.writeText(u).then(function(){say('✅ 固定网址已复制：'+u)},function(){say('复制失败，请从地址栏复制')});
  };
  $('useManual').onclick=function(){
    var u=safeUrl($('manual').value);
    if(!u){ say('请填 http:// 或 https:// 开头、带域名的完整地址'); return; }
    try{ localStorage.setItem('csgo_manual_url',u); }catch(e){}
    show(u,'本机手动地址'); say('已使用手动地址，正在测通…'); test();
  };
  $('clearManual').onclick=function(){
    try{ localStorage.removeItem('csgo_manual_url'); }catch(e){}
    $('manual').value=''; say('已清除手动地址，正在重新探测…'); test();
  };
  test();
})();
</script>
</body>
</html>
