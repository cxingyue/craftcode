# Remote Web UI (Codex-style visualization console).

INDEX_HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CraftCode — 可视化调试控制台</title>
<style>
  :root{
    --bg:#ffffff; --chrome:#f6f6f4; --side:#f7f7f5; --line:#e8e8e5;
    --ink:#1c1c1a; --ink2:#5f5f5b; --ink3:#9a9a95; --sel:#e9e9e5;
    --hover:#efefec; --accent:#c1440e; --accent2:#b03c0a; --dark:#2b2b28;
    --chip:#f2f2ef; --radius:14px;
    --blue:#3a6ea5; --green:#2c8a3f; --red:#c0392b; --amber:#b8860b; --purple:#7a5aa8;
  }
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{height:100%}
  body{
    font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;
    background:#dcdcd8;color:var(--ink);-webkit-font-smoothing:antialiased;
  }
  .window{width:100%;height:100vh;background:var(--bg);display:flex;flex-direction:column;overflow:hidden}
  .titlebar{height:44px;flex:0 0 44px;background:var(--chrome);border-bottom:1px solid var(--line);display:flex;align-items:center;padding:0 14px;gap:6px;user-select:none}
  .nav-arrows{display:flex;gap:2px;margin-right:10px}
  .nav-arrows button{width:28px;height:28px;border:0;background:transparent;border-radius:7px;color:var(--ink3);cursor:pointer;display:flex;align-items:center;justify-content:center}
  .nav-arrows button:hover{background:var(--hover)}
  .menu{display:flex;gap:4px}
  .menu span{font-size:13px;color:#6c6c68;padding:5px 9px;border-radius:7px;cursor:default}
  .menu span:hover{background:var(--hover)}
  .win-ctrl{margin-left:auto;display:flex;align-items:center}
  .win-ctrl button{width:44px;height:44px;border:0;background:transparent;color:#777;cursor:default;display:flex;align-items:center;justify-content:center}
  .win-ctrl button:hover{background:var(--hover)}
  .win-ctrl .close:hover{background:#e81123;color:#fff}
  .shell{flex:1;display:flex;min-height:0}
  .sidebar{width:236px;flex:0 0 236px;background:var(--side);border-right:1px solid var(--line);display:flex;flex-direction:column;overflow-y:auto;overflow-x:hidden}
  .side-head{height:52px;display:flex;align-items:center;padding:0 14px;gap:8px;flex:0 0 52px}
  .brand{font-size:14px;font-weight:650;letter-spacing:.2px;display:flex;align-items:center;gap:5px}
  .brand .caret{color:var(--ink3)}
  .head-icons{margin-left:auto;display:flex;gap:2px}
  .iconbtn{width:28px;height:28px;border:0;background:transparent;border-radius:7px;color:#8a8a85;cursor:pointer;display:flex;align-items:center;justify-content:center}
  .iconbtn:hover{background:var(--hover)}
  .nav-list{padding:2px 8px 8px}
  .nav-item{display:flex;align-items:center;gap:10px;height:34px;padding:0 10px;border-radius:8px;font-size:13.5px;color:#3a3a37;cursor:pointer}
  .nav-item:hover{background:var(--hover)}
  .nav-item svg{color:#7a7a75;flex:0 0 16px}
  .side-body{padding:0 8px;flex:1;overflow-y:auto}
  .side-group{font-size:12px;color:#333330;font-weight:600;padding:8px 10px 4px}
  .kv{display:flex;justify-content:space-between;align-items:center;padding:5px 10px;font-size:12px;color:#6a6a66}
  .kv b{font-weight:600;color:#3a3a37;font-variant-numeric:tabular-nums}
  .conn-pill{display:inline-flex;align-items:center;gap:6px;font-size:11.5px;padding:3px 9px;border-radius:999px;margin:6px 10px 10px}
  .conn-pill.on{background:#e7f4ea;color:#237a35}
  .conn-pill.off{background:#f6e7e5;color:#b0392b}
  .conn-pill .dot{width:7px;height:7px;border-radius:50%;background:currentColor}
  .log-list{padding:0 8px 8px}
  .log-item{display:flex;align-items:center;gap:8px;height:28px;padding:0 9px;border-radius:7px;font-size:12px;color:#5f5f5b;cursor:pointer}
  .log-item:hover{background:var(--hover)}
  .log-item .bullet{width:6px;height:6px;border-radius:50%;background:#c9c9c4;flex:0 0 6px}
  .log-item .tag{font-family:"SF Mono",Consolas,monospace;font-size:11px;color:#8a8a85;margin-left:auto}
  .side-foot{border-top:1px solid var(--line);padding:8px 12px 10px;flex:0 0 auto;font-size:11.5px;color:#9a9a95;line-height:1.7}
  .side-foot code{font-family:"SF Mono",Consolas,monospace;color:#7a7a75}
  .main{flex:1;display:flex;flex-direction:column;min-width:0;position:relative;background:#fff}
  .main-top{height:52px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;flex:0 0 52px;border-bottom:1px solid #f0f0ed}
  .main-top .left{display:flex;align-items:center;gap:10px;font-size:13px;color:#6a6a66}
  .tabs{display:flex;gap:4px}
  .tab{font-size:12.5px;padding:6px 12px;border-radius:8px;color:#8a8a85;cursor:pointer}
  .tab:hover{background:var(--hover)}
  .tab.active{background:var(--sel);color:#1c1c1a;font-weight:600}
  .stage{flex:1;display:flex;flex-direction:column;min-height:0;overflow:hidden}
  .chat{flex:1;overflow-y:auto;padding:22px 0 12px}
  .chat-inner{max-width:820px;margin:0 auto;padding:0 26px}
  .turn{margin-bottom:22px}
  .turn.user{display:flex;justify-content:flex-end}
  .turn.user .bubble{background:#f2f2ef;border-radius:16px 16px 4px 16px;padding:11px 16px;font-size:14px;max-width:78%;line-height:1.6;color:#2b2b28;white-space:pre-wrap}
  .turn.assistant .who{display:flex;align-items:center;gap:8px;font-size:12px;color:#8a8a85;margin-bottom:10px;font-weight:600}
  .turn.assistant .who .dot{width:18px;height:18px;background:var(--dark);border-radius:6px;display:flex;align-items:center;justify-content:center;color:#fff;font-size:11px}
  .answer{font-size:14px;line-height:1.85;color:#333330;word-break:break-word}
  .answer p{margin:0 0 10px}
  .answer p:last-child{margin-bottom:0}
  .answer h1,.answer h2,.answer h3,.answer h4{font-weight:700;color:#1f1f1d;line-height:1.4;margin:16px 0 8px}
  .answer h1{font-size:1.5em;border-bottom:1px solid var(--line);padding-bottom:6px}
  .answer h2{font-size:1.28em;border-bottom:1px solid var(--line);padding-bottom:5px}
  .answer h3{font-size:1.12em}
  .answer h4{font-size:1.02em}
  .answer strong{font-weight:700;color:#1f1f1d}
  .answer em{font-style:italic}
  .answer ul,.answer ol{margin:6px 0 10px;padding-left:24px}
  .answer li{margin:3px 0}
  .answer code{font-family:"SF Mono",Consolas,monospace;font-size:.9em;background:#f2f2ef;border-radius:4px;padding:1px 5px;color:#b0392f}
  .answer pre{font-family:"SF Mono",Consolas,monospace;white-space:pre-wrap;word-break:break-word;background:#f6f6f3;border:1px solid var(--line);border-radius:8px;padding:11px 13px;margin:10px 0;line-height:1.55;overflow:auto}
  .answer pre code{background:none;padding:0;color:#3a3a37;font-size:12.5px}
  .answer blockquote{border-left:3px solid #cfcfc9;padding:2px 0 2px 13px;margin:10px 0;color:#6a6a65}
  .answer a{color:var(--blue);text-decoration:none}
  .answer a:hover{text-decoration:underline}
  .answer hr{border:0;border-top:1px solid var(--line);margin:14px 0}
  .answer table{border-collapse:collapse;margin:10px 0;font-size:13px;max-width:100%;display:block;overflow:auto}
  .answer th,.answer td{border:1px solid var(--line);padding:6px 11px;text-align:left}
  .answer th{background:#f6f6f3;font-weight:600}
  .ev{border:1px solid var(--line);border-radius:11px;margin:9px 0;background:#fcfcfb;overflow:hidden}
  .ev-head{display:flex;align-items:center;gap:9px;padding:9px 13px;font-size:12.5px;cursor:pointer;user-select:none}
  .ev-head:hover{background:#f6f6f3}
  .ev-head .ic{width:18px;height:18px;border-radius:5px;display:flex;align-items:center;justify-content:center;font-size:10px;color:#fff;flex:0 0 18px}
  .ev-head .name{font-family:"SF Mono",Consolas,monospace;font-weight:600;color:#2b2b28}
  .ev-head .preview{color:#9a9a95;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:430px}
  .ev-head .status{margin-left:auto;font-size:11.5px;white-space:nowrap;font-variant-numeric:tabular-nums}
  .ev-head .chev{color:#bbb;transition:transform .15s;font-size:10px}
  .ev.open .ev-head .chev{transform:rotate(90deg)}
  .ev-body{display:none;padding:11px 13px;border-top:1px solid var(--line);font-size:12px}
  .ev.open .ev-body{display:block}
  .ev-body .lbl{font-size:10.5px;color:#9a9a95;text-transform:uppercase;letter-spacing:.5px;margin-bottom:4px;margin-top:8px}
  .ev-body .lbl:first-child{margin-top:0}
  .ev-body pre{font-family:"SF Mono",Consolas,monospace;white-space:pre-wrap;word-break:break-word;color:#5f5f5b;background:#f6f6f3;border-radius:7px;padding:9px 11px;max-height:260px;overflow:auto;line-height:1.55}
  .st-ok{color:var(--green)} .st-err{color:var(--red)} .st-run{color:var(--amber)} .st-info{color:var(--blue)}
  .ic-tool{background:var(--blue)} .ic-perm{background:var(--amber)} .ic-think{background:var(--purple)} .ic-loop{background:var(--green)} .ic-sys{background:#8a8a85} .ic-err{background:var(--red)}
  .done-indicator{text-align:center;font-size:11.5px;color:#aaa;padding:8px 0 18px;font-variant-numeric:tabular-nums}
  .perm{border:1px solid #e6d9b8;background:#fffdf6;border-radius:12px;padding:14px 16px;margin:10px 0;font-size:13px}
  .perm .pt{font-weight:600;color:#8a6d1f;margin-bottom:6px;display:flex;align-items:center;gap:7px}
  .perm .pd{color:#5f5f5b;line-height:1.6;margin-bottom:11px;white-space:pre-wrap;font-size:12.5px}
  .perm .acts{display:flex;gap:8px;flex-wrap:wrap}
  .perm button{border:1px solid #d9d9d4;background:#fff;border-radius:8px;padding:6px 13px;font-size:12px;cursor:pointer;color:#3a3a37}
  .perm button:hover{background:#f4f4f1}
  .perm .allow{background:var(--dark);color:#fff;border-color:var(--dark)}
  .perm .allow:hover{opacity:.85}
  .perm.resolved{opacity:.6;pointer-events:none}
  .empty{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 24px 40px}
  .empty h1{font-size:26px;font-weight:500;color:#2b2b28;text-align:center}
  .empty h1 u{text-decoration:underline;text-decoration-style:dotted;text-underline-offset:5px;text-decoration-color:#b5b5b0}
  .empty .sub{font-size:13px;color:#9a9a95;margin-top:12px;text-align:center;line-height:1.8}
  .empty .logo{width:56px;height:56px;margin-bottom:24px;color:#c9c9c4}
  .logview{flex:1;overflow-y:auto;padding:16px 0}
  .logview-inner{max-width:900px;margin:0 auto;padding:0 26px}
  .log-toolbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
  .filter{font-size:11.5px;padding:5px 11px;border:1px solid var(--line);border-radius:999px;color:#7a7a75;cursor:pointer;background:#fff}
  .filter.active{background:var(--dark);color:#fff;border-color:var(--dark)}
  .logrow{display:flex;gap:12px;align-items:flex-start;border-bottom:1px solid #f0f0ed;padding:9px 4px;font-size:12px}
  .logrow .ts{color:#b0b0ab;font-variant-numeric:tabular-nums;flex:0 0 74px;font-family:"SF Mono",Consolas,monospace}
  .logrow .ty{font-family:"SF Mono",Consolas,monospace;font-weight:600;flex:0 0 130px}
  .logrow .pay{color:#6a6a66;font-family:"SF Mono",Consolas,monospace;white-space:pre-wrap;word-break:break-word;flex:1}
  .composer-wrap{padding:0 24px 18px;background:#fff;flex:0 0 auto}
  .composer{max-width:820px;margin:0 auto}
  .chips{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px}
  .chip{border:1px solid var(--line);background:var(--chip);border-radius:999px;padding:6px 13px;font-size:12px;color:#6a6a66;cursor:pointer;white-space:nowrap}
  .chip:hover{background:#e9e9e5;color:#3a3a37}
  .crumb{display:flex;align-items:center;gap:7px;font-size:12px;color:#8a8a85;padding:0 4px 8px}
  .crumb .sep{color:#c4c4bf}
  .box{border:1px solid #e2e2de;border-radius:var(--radius);background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.03),0 6px 20px rgba(0,0,0,.035);overflow:hidden}
  .box:focus-within{border-color:#c9c9c3;box-shadow:0 1px 2px rgba(0,0,0,.03),0 8px 26px rgba(0,0,0,.06)}
  textarea{width:100%;border:0;outline:0;resize:none;font-family:inherit;font-size:14px;color:#2b2b28;padding:15px 17px 6px;line-height:1.5;background:transparent;min-height:52px;max-height:140px}
  textarea::placeholder{color:#b0b0ab}
  .box-foot{display:flex;align-items:center;padding:6px 11px 10px 15px;gap:10px}
  .plus{width:26px;height:26px;border:1px solid #dcdcd7;border-radius:7px;background:#fff;color:#777;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:17px;line-height:1}
  .plus:hover{background:#f4f4f1}
  .access{position:relative;font-size:12.5px;color:var(--accent);font-weight:600;cursor:pointer;display:flex;align-items:center;gap:4px}
  .access select{position:absolute;inset:0;opacity:0;cursor:pointer;width:100%;font-size:inherit}
  .access.warn{color:#b0392b}
  .model{margin-left:auto;font-size:12px;color:#9a9a95;display:flex;align-items:center;gap:5px;user-select:none}
  .model .hi{color:#b03c0a;font-weight:600}
  /* 历史会话 */
  .sess-head{display:flex;align-items:center;justify-content:space-between;padding:8px 10px 4px;font-size:12px;color:#333330;font-weight:600}
  .sess-head .add{font-weight:400;color:var(--accent);cursor:pointer;font-size:15px;line-height:1}
  .sess-list{padding:0 4px}
  .sess-item{display:flex;align-items:center;gap:6px;padding:7px 8px;border-radius:7px;font-size:12px;color:#5f5f5b;cursor:pointer;margin-bottom:2px}
  .sess-item:hover{background:var(--hover)}
  .sess-item.active{background:var(--sel);color:#1c1c1a;font-weight:600}
  .sess-item .st{flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .sess-item .ren{color:#aaa;font-size:12px;padding:0 2px;flex:0 0 auto;opacity:0;transition:opacity .12s}
  .sess-item:hover .ren{opacity:1}
  .sess-item .ren:hover{color:var(--accent)}
  .sess-item .del{color:#aaa;font-size:13px;padding:0 2px;flex:0 0 auto;opacity:0;transition:opacity .12s}
  .sess-item:hover .del{opacity:1}
  .sess-item .del:hover{color:#b0392b}
  .sess-item .rename-input{flex:1;min-width:0;font-size:12px;padding:2px 5px;border:1px solid var(--accent);border-radius:5px;outline:none;background:#fff;color:#1c1c1a}
  .sess-empty{font-size:11.5px;color:#aaa;padding:6px 10px}
  /* 工作目录按钮 */
  .kv .cwd-btn{max-width:140px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;text-align:right;background:none;border:0;color:var(--accent);font-weight:600;font-size:12px;cursor:pointer;font-variant-numeric:tabular-nums;padding:0}
  .kv .cwd-btn:hover{text-decoration:underline}
  .hint-tip{font-size:11px;color:#9a9a95;padding:4px 10px 2px;line-height:1.5}
  .send{width:30px;height:30px;border:0;border-radius:50%;background:var(--dark);color:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:opacity .15s}
  .send:hover{opacity:.85}
  .send:disabled{background:#d8d8d3;cursor:default}
  .stop{width:30px;height:30px;border:0;border-radius:50%;background:#c0392b;color:#fff;cursor:pointer;display:none;align-items:center;justify-content:center;transition:opacity .15s}
  .stop:hover{opacity:.85}
  .hint{text-align:center;font-size:11px;color:#b8b8b3;margin-top:9px}
  ::-webkit-scrollbar{width:9px;height:9px}
  ::-webkit-scrollbar-thumb{background:#dcdcd7;border-radius:6px;border:2px solid transparent;background-clip:padding-box}
  ::-webkit-scrollbar-thumb:hover{background:#c9c9c4;background-clip:padding-box}
</style>
</head>
<body>
<div class="window">
  <div class="titlebar">
    <div class="nav-arrows">
      <button><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M15 18l-6-6 6-6"/></svg></button>
      <button><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18l6-6-6-6"/></svg></button>
    </div>
    <div class="menu"><span>文件</span><span>编辑</span><span>视图</span><span>帮助</span></div>
    <div class="win-ctrl">
      <button><svg width="12" height="12" viewBox="0 0 12 12"><path d="M2 6h8" stroke="currentColor" stroke-width="1"/></svg></button>
      <button><svg width="12" height="12" viewBox="0 0 12 12"><rect x="2" y="2" width="8" height="8" fill="none" stroke="currentColor" stroke-width="1"/></svg></button>
      <button class="close"><svg width="12" height="12" viewBox="0 0 12 12"><path d="M2 2l8 8M10 2l-8 8" stroke="currentColor" stroke-width="1"/></svg></button>
    </div>
  </div>
  <div class="shell">
    <aside class="sidebar">
      <div class="side-head">
        <div class="brand">CraftCode <span class="caret">⌄</span></div>
        <div class="head-icons">
          <button class="iconbtn" title="通知"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M10 21h4"/></svg></button>
          <button class="iconbtn" title="设置"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/></svg></button>
        </div>
      </div>
      <div class="nav-list">
        <div class="nav-item" id="nav-new"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 5v14M5 12h14"/></svg>新对话</div>
      </div>
      <div class="side-body">
        <div id="conn-pill" class="conn-pill off"><span class="dot"></span><span id="conn-text">未连接</span></div>
        <div class="sess-head"><span>历史会话</span><span class="add" id="sess-add" title="新建会话">＋</span></div>
        <div class="sess-list" id="sess-list"><div class="sess-empty">连接后加载…</div></div>
        <div class="side-group">会话状态</div>
        <div class="kv"><span>Session</span><b id="s-session">—</b></div>
        <div class="kv"><span>工作目录</span><button class="cwd-btn" id="s-cwd" title="点击切换工作目录">—</button></div>
        <div class="hint-tip">点击工作目录可切换 Agent 工作区</div>
        <div class="side-group">实时指标</div>
        <div class="kv"><span>轮次 Turn</span><b id="s-turn">0</b></div>
        <div class="kv"><span>工具调用</span><b id="s-tools">0</b></div>
        <div class="kv"><span>权限请求</span><b id="s-perms">0</b></div>
        <div class="kv"><span>输入 Token</span><b id="s-tin">0</b></div>
        <div class="kv"><span>输出 Token</span><b id="s-tout">0</b></div>
        <div class="kv"><span>耗时</span><b id="s-elapsed">0.0s</b></div>
        <div class="side-group">事件流 <span id="s-evcount" style="color:#aaa;font-weight:400">(0)</span></div>
        <div class="log-list" id="side-log"></div>
      </div>
      <div class="side-foot">
        后端：<code>craftcode --remote</code><br>
        <code>ws://localhost:18888/ws</code>
      </div>
    </aside>
    <main class="main">
      <div class="main-top">
        <div class="left"><span class="iconbtn" style="pointer-events:none"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M15 4v16"/></svg></span> Agent 对话 · 可视化调试</div>
        <div class="tabs">
          <div class="tab active" data-tab="chat">对话 / 事件</div>
          <div class="tab" data-tab="log">原始事件流</div>
        </div>
      </div>
      <div class="stage">
        <div class="chat" id="chat"><div class="chat-inner" id="chat-inner"></div></div>
        <div class="logview" id="logview" style="display:none">
          <div class="logview-inner">
            <div class="log-toolbar" id="filters"></div>
            <div id="logrows"></div>
          </div>
        </div>
      </div>
      <div class="composer-wrap">
        <div class="composer">
          <div class="chips" id="chips"></div>
          <div class="crumb">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><rect x="2" y="4" width="20" height="14" rx="2"/><path d="M8 21h8"/></svg>此计算机<span class="sep">/</span>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg><span id="cwd-crumb">craftcode</span>
          </div>
          <div class="box">
            <textarea id="input" rows="1" placeholder="随心输入（输入 / 查看命令）"></textarea>
            <div class="box-foot">
              <button class="plus" title="添加">+</button>
              <span class="access" id="mode-wrap" title="切换访问模式"><span id="mode-label">默认</span> ▾<select id="mode-select" title="访问模式">
                <option value="default">默认（写/执行命令需确认）</option>
                <option value="acceptEdits">接受编辑（写文件免确认）</option>
                <option value="plan">计划模式（只读出方案）</option>
                <option value="bypassPermissions">完全访问（全部放行，慎用）</option>
              </select></span>
              <span class="model" title="模型由本地配置决定，界面不可切换">qwen4-35b-a3b · <span class="hi">高</span></span>
              <button class="send" id="send" disabled><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>
              <button class="stop" id="stop" title="停止当前任务"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><rect x="5" y="5" width="14" height="14" rx="2"/></svg></button>
            </div>
          </div>
          <div class="hint" id="hint">连接到 craftcode --remote · 所有内部事件实时可视化</div>
        </div>
      </div>
    </main>
  </div>
</div>

<script>
/* ================= 状态 ================= */
let ws=null, pingTimer=null, streaming=false, autoScroll=true;
let connectedOnce=false, sessionId="", cwd="";
let allCommands=[];
let stats={turn:0,tools:0,perms:0,tin:0,tout:0};
let events=[];
let logFilter="ALL";
const MAX_LOG=400;
const toolEls={};

const $=id=>document.getElementById(id);
const chatInner=$('chat-inner');
const chat=$('chat');

/* ================= 连接 ================= */
function connect(){
  if(pingTimer){clearInterval(pingTimer);pingTimer=null;}
  if(ws){try{ws.onclose=null;ws.close();}catch(e){}ws=null;}
  setConn(false,"连接中...");
  const proto=location.protocol==='https:'?'wss:':'ws:';
  const override=new URLSearchParams(location.search).get('ws');
  // 若页面本身由后端 18888 提供则同源直连；否则固定连 127.0.0.1:18888（避开 localhost 解析差异）
  const host=(location.port==='18888')?location.host:'127.0.0.1:18888';
  const url=override || (proto+'//'+host+'/ws');
  try{ ws=new WebSocket(url); }catch(e){ setConn(false,"地址错误"); return; }
  ws.onopen=()=>{
    setConn(true,"已连接 · "+host);
    send({type:'list_sessions',data:{}});
    pingTimer=setInterval(()=>{ if(ws&&ws.readyState===WebSocket.OPEN) ws.send(JSON.stringify({type:'ping',data:{}})); },10000);
  };
  ws.onclose=()=>{ setConn(false,"已断开 · 3 秒后重连"); if(pingTimer){clearInterval(pingTimer);pingTimer=null;} setTimeout(connect,3000); };
  ws.onerror=()=>{};
  ws.onmessage=e=>{ let m; try{m=JSON.parse(e.data);}catch(err){return;} handle(m); };
}
function setConn(on,text){
  const p=$('conn-pill'); p.className='conn-pill '+(on?'on':'off'); $('conn-text').textContent=text;
}

/* ================= 状态 / 会话 / 工作区 / 模式 ================= */
const MODE_LABELS={default:'默认',acceptEdits:'接受编辑',plan:'计划模式',bypassPermissions:'完全访问'};
function applyState(d){
  if(!d) return;
  sessionId=d.session||''; cwd=d.cwd||'';
  $('s-session').textContent=sessionId?sessionId.slice(0,8):'—';
  const base=(cwd||'').split(/[\\/]/).filter(Boolean).pop()||'—';
  $('s-cwd').textContent=base; $('s-cwd').title=cwd; $('cwd-crumb').textContent=base;
  if(d.mode){
    $('mode-label').textContent=MODE_LABELS[d.mode]||d.mode;
    $('mode-select').value=d.mode;
    $('mode-wrap').classList.toggle('warn',d.mode==='bypassPermissions');
  }
  if(d.sessions) renderSessions(d.sessions);
}
function renderSessions(sessions){
  const box=$('sess-list');
  if(!sessions.length){ box.innerHTML='<div class="sess-empty">暂无历史会话</div>'; return; }
  box.innerHTML=sessions.map(s=>{
    const title=s.title&&s.title!=='未命名会话'?s.title:(s.id.slice(0,12));
    const active=s.active?' active':'';
    return '<div class="sess-item'+active+'" data-id="'+esc(s.id)+'">'+
      '<span class="st" title="'+esc(title)+' — 双击可重命名">'+esc(title)+'</span>'+
      '<span class="ren" title="重命名" data-ren="'+esc(s.id)+'">✎</span>'+
      '<span class="del" title="删除会话" data-del="'+esc(s.id)+'">×</span></div>';
  }).join('');
  box.querySelectorAll('.sess-item').forEach(el=>{
    el.onclick=(e)=>{
      if(e.target.getAttribute('data-del')){
        e.stopPropagation();
        if(confirm('删除该会话？此操作不可恢复。')) send({type:'delete_session',data:{id:el.getAttribute('data-id')}});
        return;
      }
      if(e.target.getAttribute('data-ren')){
        e.stopPropagation(); startRename(el); return;
      }
      send({type:'resume_session',data:{id:el.getAttribute('data-id')}});
    };
    el.ondblclick=(e)=>{ if(e.target.getAttribute('data-del'))return; e.preventDefault(); startRename(el); };
  });
}
function startRename(el){
  const sid=el.getAttribute('data-id');
  const st=el.querySelector('.st');
  const old=st.textContent;
  el.innerHTML='<input class="rename-input" value="'+esc(old)+'" maxlength="60"/>';
  const inp=el.querySelector('.rename-input');
  inp.focus(); inp.select();
  const commit=()=>{
    const val=inp.value.trim();
    if(val&&val!==old) send({type:'rename_session',data:{id:sid,title:val}});
    else renderSessions(Array.from(el.parentNode.querySelectorAll('.sess-item')).map(x=>({id:x.getAttribute('data-id')})));
  };
  inp.onkeydown=(e)=>{
    if(e.key==='Enter'){ e.preventDefault(); commit(); }
    else if(e.key==='Escape'){ e.preventDefault(); send({type:'list_sessions',data:{}}); }
  };
  inp.onblur=()=>{ if(inp.parentNode) commit(); };
}
function requestWorkdir(){
  const cur=cwd||'';
  const path=prompt('输入新的工作目录（Agent 只能在该目录内读写文件）：',cur);
  if(path===null) return;
  const p=path.trim();
  if(!p){ alert('工作目录不能为空'); return; }
  if(!confirm('将 Agent 工作区切换到：\n'+p+'\n\n切换后当前任务会中断，并新建会话。继续？')) return;
  send({type:'set_workdir',data:{path:p}});
}

/* ================= 事件处理 ================= */
function handle(m){
  if(m.type!=='pong' && m.type!=='ping'){
    events.push({t:Date.now(),type:m.type,data:m.data});
    if(events.length>MAX_LOG) events.shift();
    renderSideLog(); renderLog();
  }
  switch(m.type){
    case 'connected':
      applyState(m.data); break;
    case 'state_changed':
      applyState(m.data); break;
    case 'session_list':
      renderSessions(m.data.sessions||[]); break;
    case 'session_new':
      chatInner.innerHTML=''; resetStats(); events=[]; renderSideLog(); renderLog(); showEmpty();
      addSystem('已新建会话'); break;
    case 'session_resumed':
      chatInner.innerHTML=''; resetStats(); events=[]; renderSideLog(); renderLog();
      (m.data.history||[]).forEach(h=>{ if(h.role==='user')addUser(h.content); else addAssistant(h.content||''); });
      addSystem('已恢复会话'); break;
    case 'session_deleted':
      addSystem('会话已删除'); break;
    case 'title_changed': {
      const item=$('sess-list').querySelector('.sess-item[data-id="'+CSS.escape(m.data.id)+'"]');
      if(item){ const st=item.querySelector('.st'); if(st){ st.textContent=m.data.title; st.title=m.data.title+' — 双击可重命名'; } }
      break;
    }
    case 'commands': allCommands=m.data||[]; break;
    case 'system': addSystem(m.data.message); break;
    case 'clear': chatInner.innerHTML=''; addSystem('会话已清空'); resetStats(); break;
    case 'replay_user': addUser(m.data.content); break;
    case 'replay_assistant': addAssistant(m.data.content||''); break;
    case 'stream_text':
      if(!currentAssistant){ currentAssistant=addAssistant(''); currentStream=''; }
      currentStream+=m.data.text; updateAssistant(currentAssistant,currentStream,true);
      break;
    case 'stream_end':
      if(currentAssistant){updateAssistant(currentAssistant,currentStream,false);currentAssistant=null;currentStream='';}
      break;
    case 'thinking_text': break;
    case 'tool_use': stats.tools++; updateStats(); addToolUse(m.data); break;
    case 'tool_result': updateToolResult(m.data); break;
    case 'permission_request': stats.perms++; updateStats(); addPerm(m.data,false); break;
    case 'ask_user': stats.perms++; updateStats(); addPerm(m.data,true); break;
    case 'turn_complete': stats.turn=Math.max(stats.turn,m.data.turn||0); updateStats(); break;
    case 'loop_complete':
      if(currentAssistant){updateAssistant(currentAssistant,currentStream,false);currentAssistant=null;currentStream='';}
      $('s-elapsed').textContent=(m.data.elapsed||0).toFixed(1)+'s';
      if(m.data.cancelled){addSystem('⏹ 任务已停止');}
      else{addDone(m.data.totalTurns,m.data.elapsed);}
      streaming=false; updateUI(); scroll();
      break;
    case 'usage':
      stats.tin=m.data.inputTokens||0; stats.tout=m.data.outputTokens||0; updateStats(); break;
    case 'error': addSystem('✖ '+m.data.message,true); streaming=false; updateUI(); break;
    case 'compact': addSystem('⟳ 上下文压缩：'+m.data.message); break;
    case 'retry': addSystem('↻ 重试：'+m.data.reason); break;
    case 'command_done': streaming=false; updateUI(); break;
    case 'pong': break;
  }
}

/* ================= 渲染 ================= */
function esc(s){return String(s==null?'':s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
/* 轻量 Markdown 渲染：先转义，再逐行解析。流式未闭合的标记会安全降级为纯文本。 */
function renderMd(src){
  let s=esc(src==null?'':src);
  const blocks=[];
  // 代码块（```lang ... ```），未闭合的 ``` 保留为普通文本
  s=s.replace(/```([\w+-]*)\n([\s\S]*?)```/g,(m,lang,code)=>{
    blocks.push('<pre><code>'+code.replace(/\n$/,'')+'</code></pre>');
    return '\u0000B'+ (blocks.length-1) +'\u0000';
  });
  // 行内元素
  const inline=(t)=>t
    .replace(/`([^`\n]+)`/g,'<code>$1</code>')
    .replace(/\*\*([^*\n]+)\*\*/g,'<strong>$1</strong>')
    .replace(/(^|[^*])\*([^*\n]+)\*/g,'$1<em>$2</em>')
    .replace(/~~([^~\n]+)~~/g,'<del>$1</del>')
    .replace(/\[([^\]\n]+)\]\((https?:\/\/[^\s)]+)\)/g,'<a href="$2" target="_blank" rel="noopener">$1</a>');
  const lines=s.split('\n');
  let html='',i=0,listType=null;
  const closeList=()=>{ if(listType){html+='</'+listType+'>';listType=null;} };
  while(i<lines.length){
    const ln=lines[i];
    // 占位代码块
    if(/^\u0000B\d+\u0000$/.test(ln.trim())){closeList();html+=blocks[+ln.trim().slice(2,-1)];i++;continue;}
    // 表格：表头行 + 分隔行 + 数据行
    if(/\|/.test(ln)&&i+1<lines.length&&/^\s*\|?[\s:|-]+\|[\s:|-]*$/.test(lines[i+1])){
      closeList();
      const cells=(r)=>r.replace(/^\s*\|/,'').replace(/\|\s*$/,'').split('|').map(c=>'<td>'+inline(c.trim())+'</td>').join('');
      let t='<table><thead><tr>';
      t+=ln.replace(/^\s*\|/,'').replace(/\|\s*$/,'').split('|').map(c=>'<th>'+inline(c.trim())+'</th>').join('');
      t+='</tr></thead><tbody>';i+=2;
      while(i<lines.length&&/\|/.test(lines[i])&&lines[i].trim()!==''){t+='<tr>'+cells(lines[i])+'</tr>';i++;}
      html+=t+'</tbody></table>';continue;
    }
    // 标题
    let m=ln.match(/^(#{1,6})\s+(.*)$/);
    if(m){closeList();const lv=m[1].length;html+='<h'+lv+'>'+inline(m[2])+'</h'+lv+'>';i++;continue;}
    // 水平线
    if(/^\s*(---+|\*\*\*+|___+)\s*$/.test(ln)){closeList();html+='<hr>';i++;continue;}
    // 引用
    if(/^\s*&gt;\s?/.test(ln)){closeList();html+='<blockquote>'+inline(ln.replace(/^\s*&gt;\s?/,''))+'</blockquote>';i++;continue;}
    // 无序列表
    m=ln.match(/^\s*[-*+]\s+(.*)$/);
    if(m){if(listType!=='ul'){closeList();html+='<ul>';listType='ul';}html+='<li>'+inline(m[1])+'</li>';i++;continue;}
    // 有序列表
    m=ln.match(/^\s*\d+\.\s+(.*)$/);
    if(m){if(listType!=='ol'){closeList();html+='<ol>';listType='ol';}html+='<li>'+inline(m[1])+'</li>';i++;continue;}
    // 空行
    if(ln.trim()===''){closeList();i++;continue;}
    // 普通段落（合并连续非空行）
    closeList();
    let para=ln;
    i++;
    while(i<lines.length&&lines[i].trim()!==''&&!/^(#{1,6}\s|\s*[-*+]\s|\s*\d+\.\s|\s*&gt;|```|\u0000B\d+\u0000)/.test(lines[i])){
      para+='\n'+lines[i];i++;
    }
    html+='<p>'+inline(para).replace(/\n/g,'<br>')+'</p>';
  }
  closeList();
  return html;
}
function scroll(){ if(autoScroll) requestAnimationFrame(()=>{chat.scrollTop=chat.scrollHeight;}); }
chat.addEventListener('scroll',()=>{ autoScroll = chat.scrollHeight-chat.scrollTop-chat.clientHeight<70; });

function addUser(text){
  const d=document.createElement('div');d.className='turn user';
  d.innerHTML='<div class="bubble">'+esc(text)+'</div>';chatInner.appendChild(d);scroll();
}
let currentAssistant=null,currentStream='';
function addAssistant(text){
  const d=document.createElement('div');d.className='turn assistant';
  d.innerHTML='<div class="who"><span class="dot">A</span> CraftCode</div><div class="answer"></div>';
  chatInner.appendChild(d);d.querySelector('.answer').textContent=text;scroll();return d;
}
function updateAssistant(el,text,isStreaming){
  const a=el.querySelector('.answer');
  let body=text, think='';
  const tm=text.match(/^<think>([\s\S]*?)<\/think>\s*([\s\S]*)$/);
  if(tm){think=tm[1].trim();body=tm[2].trim();}
  else if(text.indexOf('<think>')===0&&isStreaming){think=text.replace(/^<think>\s*/,'');body='';}
  let html='';
  if(think){
    html+='<div class="ev"><div class="ev-head" onclick="this.parentNode.classList.toggle(\'open\')">'+
      '<span class="ic ic-think">✦</span><span class="name">thinking</span>'+
      '<span class="preview">'+esc(think.slice(0,80))+'</span><span class="chev">▶</span></div>'+
      '<div class="ev-body"><pre>'+esc(think)+'</pre></div></div>';
  }
  html+=renderMd(body)+(isStreaming?'<span style="color:#bbb">▎</span>':'');
  a.innerHTML=html;scroll();
}
function addSystem(text,err){
  const d=document.createElement('div');
  d.style.cssText='text-align:center;font-size:11.5px;color:'+(err?'var(--red)':'#aaa')+';padding:6px 0;font-variant-numeric:tabular-nums';
  d.textContent=text;chatInner.appendChild(d);scroll();
}
function addDone(turns,elapsed){
  const d=document.createElement('div');d.className='done-indicator';
  d.textContent='✻ 完成 · '+(turns||0)+' 轮 · '+(elapsed||0).toFixed(1)+'s';
  chatInner.appendChild(d);scroll();
}

function previewArgs(args){
  if(!args) return '';
  return args.command||args.file_path||args.path||args.pattern||args.query||JSON.stringify(args);
}
function addToolUse(data){
  const d=document.createElement('div');d.className='ev';
  const args=data.args||{};
  d.innerHTML='<div class="ev-head" onclick="this.parentNode.classList.toggle(\'open\')">'+
    '<span class="ic ic-tool">⚙</span><span class="name">'+esc(data.toolName)+'</span>'+
    '<span class="preview">'+esc(previewArgs(args))+'</span>'+
    '<span class="status st-run">⏳ 运行中</span><span class="chev">▶</span></div>'+
    '<div class="ev-body"><div class="lbl">参数 Args</div><pre>'+esc(JSON.stringify(args,null,2))+'</pre>'+
    '<div class="lbl">结果 Result</div><pre class="result">等待中…</pre></div>';
  chatInner.appendChild(d);
  if(data.toolId) toolEls[data.toolId]=d;
  scroll();
}
function updateToolResult(data){
  let d=toolEls[data.toolId];
  if(!d){
    d=document.createElement('div');d.className='ev';
    d.innerHTML='<div class="ev-head" onclick="this.parentNode.classList.toggle(\'open\')">'+
      '<span class="ic ic-tool">⚙</span><span class="name">'+esc(data.toolName)+'</span>'+
      '<span class="status"></span><span class="chev">▶</span></div>'+
      '<div class="ev-body"><div class="lbl">结果 Result</div><pre class="result"></pre></div>';
    chatInner.appendChild(d);
  }
  const st=d.querySelector('.status');
  st.className='status '+(data.isError?'st-err':'st-ok');
  st.textContent=(data.isError?'✗ 失败':'✓ 成功')+' · '+(data.elapsed||0).toFixed(2)+'s';
  const r=d.querySelector('.result');
  let out=data.output||''; if(out.length>6000) out=out.slice(0,6000)+'\n… (已截断)';
  r.textContent=out||'(无输出)';
  scroll();
}
function addPerm(data,isAsk){
  const d=document.createElement('div');d.className='perm';d.id='perm-'+data.id;
  const title=isAsk?'❓ 需要你回答':'🔒 需要权限确认';
  const desc=data.description||'';
  let html='<div class="pt">'+title+' · '+esc(data.toolName||data.title||'AskUser')+'</div>'+
    '<div class="pd">'+esc(desc)+'</div><div class="acts">';
  if(isAsk){
    const qs=data.questions||[];
    qs.forEach((q,i)=>{
      html+='<div style="width:100%;margin-bottom:6px;color:#3a3a37">'+esc(q.question||q.Text||'')+'</div>';
      (q.options||q.Options||[]).forEach(opt=>{
        const label=opt.label||opt.Label||'';
        html+='<button data-opt="'+esc(label)+'" data-q="'+i+'" onclick="pickAsk(this)">'+esc(label)+'</button>';
      });
    });
    html+='<button class="allow" onclick="submitAsk(\''+data.id+'\','+qs.length+')">提交</button>';
  }else{
    html+='<button class="allow" onclick="respondPerm(\''+data.id+'\',\'allow\')">允许</button>'+
      '<button onclick="respondPerm(\''+data.id+'\',\'allowAlways\')">始终允许</button>'+
      '<button onclick="respondPerm(\''+data.id+'\',\'deny\')">拒绝</button>';
  }
  html+='</div>';d.innerHTML=html;chatInner.appendChild(d);scroll();
}
function respondPerm(id,response){
  send({type:'permission_response',data:{id,response}});
  const el=$('perm-'+id);if(el){el.classList.add('resolved');el.querySelector('.pd').textContent='已选择：'+response;}
}
function pickAsk(btn){
  const q=btn.getAttribute('data-q');
  btn.parentNode.querySelectorAll('button[data-q="'+q+'"]').forEach(b=>b.style.background='#fff');
  btn.style.background='var(--sel)';btn.setAttribute('data-picked','1');
}
function submitAsk(id,qCount){
  const answers={};
  for(let i=0;i<qCount;i++){
    const el=document.querySelector('.perm button[data-q="'+i+'"][data-picked="1"]');
    answers['question_'+i]=el?el.getAttribute('data-opt'):'';
  }
  send({type:'ask_user_response',data:{id,answers}});
  const el=$('perm-'+id);if(el){el.classList.add('resolved');el.querySelector('.pd').textContent='已提交回答';}
}
function send(msg){ if(ws&&ws.readyState===WebSocket.OPEN) ws.send(JSON.stringify(msg)); }

/* ================= 侧栏指标/事件流 ================= */
function updateStats(){
  $('s-turn').textContent=stats.turn;$('s-tools').textContent=stats.tools;
  $('s-perms').textContent=stats.perms;$('s-tin').textContent=fmt(stats.tin);$('s-tout').textContent=fmt(stats.tout);
}
function fmt(n){return n>1000000?(n/1000000).toFixed(1)+'M':n>1000?(n/1000).toFixed(1)+'K':''+n;}
function renderSideLog(){
  const box=$('side-log');
  box.innerHTML=events.slice(-40).reverse().map(e=>
    '<div class="log-item"><span class="bullet" style="background:'+colorOf(e.type)+'"></span>'+
    '<span>'+esc(e.type)+'</span><span class="tag">'+new Date(e.t).toLocaleTimeString('zh-CN',{hour12:false})+'</span></div>').join('');
  $('s-evcount').textContent='('+events.length+')';
}
function colorOf(t){
  if(t.indexOf('tool')>=0)return '#3a6ea5';if(t.indexOf('permission')>=0||t.indexOf('ask')>=0)return '#b8860b';
  if(t.indexOf('error')>=0)return '#c0392b';if(t.indexOf('loop')>=0||t.indexOf('complete')>=0)return '#2c8a3f';
  if(t.indexOf('thinking')>=0)return '#7a5aa8';return '#c9c9c4';
}
const FILTERS=['ALL','stream_text','tool_use','tool_result','permission_request','thinking_text','loop_complete','usage','error','system'];
function renderFilters(){
  $('filters').innerHTML=FILTERS.map(f=>'<div class="filter '+(logFilter===f?'active':'')+'" data-f="'+f+'">'+f+'</div>').join('');
  $('filters').querySelectorAll('.filter').forEach(el=>el.onclick=()=>{logFilter=el.getAttribute('data-f');renderFilters();renderLog();});
}
function renderLog(){
  const rows=events.filter(e=>logFilter==='ALL'||e.type===logFilter);
  $('logrows').innerHTML=rows.slice().reverse().map(e=>{
    let pay='';
    try{pay=JSON.stringify(e.data);}catch(err){pay=String(e.data);}
    if(pay.length>400)pay=pay.slice(0,400)+'…';
    return '<div class="logrow"><span class="ts">'+new Date(e.t).toLocaleTimeString('zh-CN',{hour12:false})+'</span>'+
      '<span class="ty" style="color:'+colorOf(e.type)+'">'+esc(e.type)+'</span><span class="pay">'+esc(pay)+'</span></div>';
  }).join('');
}
function resetStats(){stats={turn:0,tools:0,perms:0,tin:0,tout:0};updateStats();$('s-elapsed').textContent='0.0s';}

/* ================= 输入 ================= */
const input=$('input'),sendBtn=$('send'),stopBtn=$('stop');
function syncSend(){
  sendBtn.disabled=input.value.trim()===''||streaming;
  sendBtn.style.display=streaming?'none':'flex';
  stopBtn.style.display=streaming?'flex':'none';
}
input.addEventListener('input',()=>{syncSend();input.style.height='auto';input.style.height=Math.min(input.scrollHeight,140)+'px';});
input.addEventListener('keydown',e=>{
  if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();
    if(!connected()){addSystem('✖ 后端未连接，请先启动 craftcode --remote',true);return;}
    const t=input.value.trim();if(!t||streaming)return;
    addUser(t);send({type:'user_message',data:{content:t}});
    input.value='';input.style.height='auto';streaming=true;syncSend();
  }
});
function connected(){return ws&&ws.readyState===WebSocket.OPEN;}
sendBtn.onclick=()=>{ if(!connected()){addSystem('✖ 后端未连接，请先启动 craftcode --remote',true);return;} const t=input.value.trim();if(!t||streaming)return; addUser(t);send({type:'user_message',data:{content:t}});input.value='';input.style.height='auto';streaming=true;syncSend(); };
stopBtn.onclick=()=>{
  if(!streaming)return;
  send({type:'cancel',data:{}});
  addSystem('⏹ 已发送停止信号，正在中断当前任务…');
  if(currentAssistant){updateAssistant(currentAssistant,currentStream,false);currentAssistant=null;currentStream='';}
  streaming=false; updateUI();
};
function updateUI(){syncSend();}

/* tabs */
document.querySelectorAll('.tab').forEach(t=>t.onclick=()=>{
  document.querySelectorAll('.tab').forEach(x=>x.classList.remove('active'));t.classList.add('active');
  const isChat=t.getAttribute('data-tab')==='chat';
  $('chat').style.display=isChat?'block':'none';$('logview').style.display=isChat?'none':'block';
  document.querySelector('.composer-wrap').style.display=isChat?'block':'none';
  if(!isChat){renderLog();}
});
$('nav-new').onclick=()=>{
  if(!connected()){addSystem('✖ 后端未连接，请先启动 craftcode --remote',true);return;}
  send({type:'new_session',data:{}});
};
$('sess-add').onclick=()=>$('nav-new').onclick();
$('s-cwd').onclick=requestWorkdir;
$('mode-select').onchange=(e)=>{
  const mode=e.target.value;
  if(mode==='bypassPermissions'&&!confirm('完全访问会让 Agent 无需确认即可写文件和执行命令。\n确定要开启吗？')){
    location.reload(); return;
  }
  send({type:'set_mode',data:{mode}});
};
function showEmpty(){
  chatInner.innerHTML='<div class="empty">'+
    '<svg class="logo" viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14h24l-2 10H22z"/><path d="M30 24v8"/><path d="M18 32h28l-3 6H21z"/><path d="M24 38v10h16V38"/><path d="M14 50h36v4H14z"/></svg>'+
    '<h1>我们应该在 <u>craftcode</u> 中做些什么?</h1>'+
    '<div class="sub">对话、工具调用、权限审批、思考与循环统计全部实时可视化<br>输入 <code>/</code> 查看可用命令</div></div>';
}
const CHIPS=['解释这个项目的架构','列出当前目录的文件','五层权限防御是怎么做的','MCP 是怎么接入的'];
$('chips').innerHTML=CHIPS.map(c=>'<span class="chip">'+esc(c)+'</span>').join('');
$('chips').querySelectorAll('.chip').forEach(el=>el.onclick=()=>{input.value=el.textContent;syncSend();input.focus();});

renderFilters();showEmpty();updateStats();connect();
</script>
</body>
</html>
"""
