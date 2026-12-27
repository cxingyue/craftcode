# Remote Web UI (Codex-style visualization console).

INDEX_HTML = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>CraftCode — 可视化调试控制台</title>
<link rel="icon" type="image/webp" href="data:image/webp;base64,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">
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
  .side-resizer{flex:0 0 6px;margin:0 -3px;cursor:col-resize;position:relative;z-index:12}
  .side-resizer::after{content:"";position:absolute;left:2px;top:0;bottom:0;width:2px;background:transparent;transition:background .12s}
  .side-resizer:hover::after,.side-resizer.drag::after{background:rgba(193,68,14,.35)}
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
  .conn-pill{display:inline-flex;align-items:center;gap:6px;font-size:11.5px;padding:3px 9px;border-radius:999px;margin:6px 10px 10px}
  .conn-pill.on{background:#e7f4ea;color:#237a35}
  .conn-pill.off{background:#f6e7e5;color:#b0392b}
  .conn-pill .dot{width:7px;height:7px;border-radius:50%;background:currentColor}
  .main{flex:1;display:flex;flex-direction:row;min-width:0;position:relative;background:#fff}
  .main-top{height:52px;display:flex;align-items:center;justify-content:space-between;padding:0 18px;flex:0 0 52px;border-bottom:1px solid #f0f0ed}
  .main-top .left{display:flex;align-items:center;gap:10px;min-width:0;flex:1;font-size:13px;color:#6a6a66}
  .chat-title{font-size:13.5px;font-weight:600;color:#1c1c1a;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%}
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
  .turn.assistant .seg{margin-top:8px}
  .turn.assistant .seg:first-of-type{margin-top:0}
  .turn-foot{display:flex;align-items:center;gap:2px;margin-top:10px;padding-left:0;color:#9a9a95}
  .tf-btn{width:26px;height:26px;border:0;background:transparent;border-radius:7px;color:#9a9a95;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;font-size:15px;line-height:1;padding:0;font-family:inherit}
  .tf-btn:hover{background:var(--hover);color:#3a3a37}
  .tf-btn.ok{color:var(--green)}
  .tf-time{font-size:12px;color:#9a9a95;margin-left:6px;font-variant-numeric:tabular-nums}
  .tf-meta{margin-left:auto;font-size:11.5px;color:#b8b8b3;font-variant-numeric:tabular-nums}
  /* 已编辑文件卡片 */
  .fc-card{border:1px solid var(--line);border-radius:12px;background:#fff;margin:12px 0 0;overflow:hidden}
  .fc-head{display:flex;align-items:center;gap:10px;padding:10px 12px}
  .fc-ic{width:30px;height:30px;flex:0 0 30px;border-radius:8px;background:#f2f2ef;display:flex;align-items:center;justify-content:center;color:#5f5f5b}
  .fc-title{min-width:0}
  .fc-name{font-size:13px;font-weight:600;color:#1c1c1a;line-height:1.35}
  .fc-stat{font-size:12px;line-height:1.4;font-variant-numeric:tabular-nums}
  .fc-stat .add,.fc-num .add{color:#1a8a3c}
  .fc-stat .del,.fc-num .del{color:#c0392b}
  .fc-btn{margin-left:auto;flex:0 0 auto;border:1px solid var(--line);background:#fff;border-radius:8px;padding:5px 12px;font-size:12.5px;color:#2b2b28;cursor:pointer;font-family:inherit}
  .fc-btn:hover{background:var(--hover)}
  .fc-list{border-top:1px solid var(--line)}
  .fc-row{display:flex;align-items:center;gap:12px;padding:8px 12px;font-size:12.5px;cursor:pointer;border-top:1px solid #f4f4f1}
  .fc-row:first-child{border-top:0}
  .fc-row:hover{background:#f7f7f4}
  .fc-card:not(.expanded) .fc-row.extra{display:none}
  .fc-path{font-family:"SF Mono",Consolas,monospace;color:#3a3a37;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;min-width:0}
  .fc-num{margin-left:auto;font-family:"SF Mono",Consolas,monospace;font-size:12px;white-space:nowrap;font-variant-numeric:tabular-nums}
  .fc-more{display:flex;align-items:center;gap:4px;padding:8px 12px;font-size:12.5px;color:#3a3a37;cursor:pointer;border-top:1px solid #f4f4f1;user-select:none}
  .fc-more:hover{background:#f7f7f4}
  .fc-more .caret{color:#9a9a95;font-size:11px;margin-left:2px}
  /* 变更侧栏 */
  .main-col{flex:1;display:flex;flex-direction:column;min-width:0;position:relative}
  .diff-panel{display:none;flex-direction:column;flex:0 0 auto;width:460px;min-width:300px;max-width:72%;border-left:1px solid var(--line);background:#fff;position:relative}
  .diff-panel.open{display:flex}
  .diff-panel.overlay{position:absolute;right:0;top:0;bottom:0;z-index:9;box-shadow:-10px 0 30px rgba(0,0,0,.10);max-width:calc(100% - 70px)}
  .dp-resizer{position:absolute;left:-4px;top:0;bottom:0;width:9px;cursor:col-resize;z-index:6}
  .dp-resizer:hover,.dp-resizer.drag{background:rgba(193,68,14,.22)}
  .dp-head{display:flex;align-items:center;gap:8px;height:46px;flex:0 0 46px;padding:0 10px 0 14px;border-bottom:1px solid #f0f0ed}
  .dp-title{font-size:13px;font-weight:600;color:#1c1c1a}
  .dp-stat{font-size:12px;color:#5f5f5b;font-variant-numeric:tabular-nums}
  .dp-stat .add{color:#1a8a3c}
  .dp-stat .del{color:#c0392b}
  .dp-close{margin-left:auto;width:26px;height:26px;border:0;background:transparent;border-radius:7px;color:#8a8a85;cursor:pointer;font-size:17px;line-height:1;display:flex;align-items:center;justify-content:center;font-family:inherit}
  .dp-close:hover{background:var(--hover);color:#2b2b28}
  .dp-files{flex:0 0 auto;max-height:38%;overflow-y:auto;border-bottom:1px solid var(--line);padding:4px 0}
  .dp-frow{display:flex;align-items:center;gap:10px;padding:7px 14px;font-size:12.5px;cursor:pointer}
  .dp-frow:hover{background:#f7f7f4}
  .dp-frow.sel{background:#f2f2ef}
  .dp-frow .fc-path{flex:1}
  .dp-badge{font-size:10.5px;color:#1a8a3c;background:#e7f4ea;border-radius:5px;padding:1px 5px;flex:0 0 auto}
  .dp-body{flex:1;min-height:0;display:flex;flex-direction:column}
  .dp-fhead{display:flex;align-items:center;gap:10px;padding:9px 14px;border-bottom:1px solid #f4f4f1;font-size:12px;color:#5f5f5b;flex:0 0 auto}
  .dp-fhead .fc-path{font-size:12px;color:#2b2b28}
  .dp-code{flex:1;overflow:auto;font-family:"SF Mono",Consolas,monospace;font-size:12px;line-height:1.65;padding:6px 0 14px;background:#fff}
  .dl{display:flex;white-space:pre;min-width:max-content}
  .dl-no{flex:0 0 46px;text-align:right;padding-right:10px;color:#b0b0aa;user-select:none;position:sticky;left:0;background:#fff;font-variant-numeric:tabular-nums}
  .dl-sign{flex:0 0 16px;text-align:center;user-select:none}
  .dl-txt{padding-right:16px;color:#2b2b28}
  .dl.add{background:#eaf6ec}
  .dl.add .dl-no{background:#eaf6ec;color:#7fb08c}
  .dl.add .dl-sign{color:#1a8a3c}
  .dl.del{background:#fbecea}
  .dl.del .dl-no{background:#fbecea;color:#c99992}
  .dl.del .dl-sign{color:#c0392b}
  .dl-gap{padding:5px 14px 5px 56px;color:#9a9a95;font-family:-apple-system,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;font-size:11.5px;background:#fafaf8;border-top:1px solid #f0f0ed;border-bottom:1px solid #f0f0ed;margin:4px 0}
  .dp-note{padding:8px 14px;font-size:11.5px;color:#9a9a95}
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
  .ev{border:1px solid var(--line);border-radius:12px;margin:8px 0;background:#fff;overflow:hidden;transition:border-color .15s,box-shadow .15s}
  .ev:hover{border-color:#deded9;box-shadow:0 2px 10px rgba(0,0,0,.03)}
  .ev-head{display:flex;align-items:center;gap:9px;padding:9px 12px;font-size:12.5px;cursor:pointer;user-select:none;min-height:42px}
  .ev-head:hover{background:#fafaf8}
  .ev-head .ic{width:24px;height:24px;border-radius:7px;display:flex;align-items:center;justify-content:center;font-size:11px;color:#5f5f5b;background:#f2f2ef;border:1px solid #e9e9e5;flex:0 0 24px}
  .ev-head .ic svg{display:block}
  .ev-head .name{font-family:"SF Mono",Consolas,monospace;font-weight:600;color:#1c1c1a;font-size:12px;flex:0 0 auto}
  .ev-head .preview{color:#8a8a85;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:1;min-width:0;font-family:"SF Mono",Consolas,monospace;font-size:11.5px}
  .ev-head .status{margin-left:auto;font-size:11px;white-space:nowrap;font-variant-numeric:tabular-nums;display:inline-flex;align-items:center;gap:5px;padding:2px 8px;border-radius:999px;flex:0 0 auto;font-weight:600}
  .ev-head .status::before{content:"";width:6px;height:6px;border-radius:50%;background:currentColor}
  .st-ok{color:#237a35;background:#e7f4ea}
  .st-err{color:#b0392b;background:#fbecea}
  .st-run{color:#9a6b0a;background:#fbf3df}
  .st-info{color:#3a6ea5;background:#eaf1f8}
  .st-run::before{animation:ccPulse 1.1s ease-in-out infinite}
  @keyframes ccPulse{0%,100%{opacity:.35}50%{opacity:1}}
  .ev-head .chev{color:#c0c0bb;transition:transform .15s;font-size:10px;flex:0 0 auto}
  .ev.open .ev-head .chev{transform:rotate(90deg)}
  .ev-body{display:none;padding:2px 12px 12px;border-top:1px solid #f2f2ef;font-size:12px}
  .ev.open .ev-body{display:block}
  .ev-body .lbl{font-size:10.5px;color:#9a9a95;text-transform:uppercase;letter-spacing:.6px;margin:10px 0 5px}
  .ev-body pre{font-family:"SF Mono",Consolas,monospace;white-space:pre-wrap;word-break:break-word;color:#3a3a37;background:#f7f7f4;border:1px solid #eeeeea;border-radius:8px;padding:9px 11px;max-height:240px;overflow:auto;line-height:1.55;font-size:11.5px;margin:0}
  .ev-body pre.result{max-height:320px}
  .ic-think{color:#7a5aa8;background:#f4effa;border-color:#e9dff5}
  .ic-loop{color:#237a35;background:#e7f4ea;border-color:#d6ebda}
  .ic-sys{color:#5f5f5b;background:#f2f2ef}
  .ic-err{color:#b0392b;background:#fbecea;border-color:#f3d8d4}
  /* 思考与执行过程（可折叠时间线，对齐 Codex 风格：状态头 + 分隔线 + 步骤 + 回答） */
  .proc{margin:4px 0 12px;border:0;border-radius:0;background:transparent;overflow:visible}
  .proc-head{display:flex;align-items:center;gap:6px;padding:2px 0 8px;font-size:12.5px;color:#8a8a85;cursor:pointer;user-select:none;border-bottom:1px solid var(--line)}
  .proc-head:hover{color:#5f5f5b}
  .proc-dot{width:6px;height:6px;border-radius:50%;background:#b8b8b3;flex:0 0 6px}
  .proc.running .proc-dot{background:#9a6b0a;animation:ccPulse 1.1s ease-in-out infinite}
  .proc.done .proc-dot{display:none}
  .proc.halted .proc-dot{background:#b0392b}
  .proc-title{font-weight:500;color:#6f6f6a}
  .proc-meta{color:#a0a09b;font-size:12px;font-variant-numeric:tabular-nums}
  .proc-chev{margin-left:2px;color:#b0b0ab;font-size:10px;transition:transform .15s;display:inline-block}
  .proc:not(.open) .proc-chev{transform:rotate(180deg)}
  .proc.open .proc-chev{transform:none}
  .proc-body{display:none;padding:8px 0 2px}
  .proc.open .proc-body{display:block}
  .pgroup{display:flex;align-items:center;gap:6px;padding:6px 2px 2px;font-size:12.5px;color:#8a8a85}
  .pgroup-chev{font-size:9px;color:#b0b0ab;display:inline-block;transform:rotate(180deg)}
  .pgroup-label{font-weight:500}
  .pstep{margin-top:2px}
  .pstep-head{display:flex;align-items:center;gap:8px;padding:6px 2px;border-radius:8px;cursor:pointer;font-size:12.5px;color:#5f5f5b;user-select:none}
  .pstep-head:hover{background:#f7f7f4}
  .pstep-ic{width:18px;height:18px;flex:0 0 18px;border-radius:5px;display:flex;align-items:center;justify-content:center;color:#8a8a85;background:transparent}
  .pstep-ic svg{display:block}
  .pstep-title{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#5f5f5b}
  .pstep-status{font-size:11px;white-space:nowrap;font-variant-numeric:tabular-nums;display:inline-flex;align-items:center;gap:4px;flex:0 0 auto}
  .pstep-status::before{content:"";width:5px;height:5px;border-radius:50%;background:currentColor}
  .pstep-status.p-run{color:#9a6b0a}
  .pstep-status.p-run::before{animation:ccPulse 1.1s ease-in-out infinite}
  .pstep-status.p-ok{color:#237a35}
  .pstep-status.p-err{color:#b0392b}
  .pstep-chev{color:#c0c0bb;font-size:9px;flex:0 0 auto;transition:transform .15s}
  .pstep.open .pstep-chev{transform:rotate(90deg)}
  .pstep-body{display:none;padding:2px 8px 8px 34px}
  .pstep.open .pstep-body{display:block}
  .pstep-body .lbl{font-size:10.5px;color:#9a9a95;text-transform:uppercase;letter-spacing:.6px;margin:6px 0 4px}
  .pstep-body pre{font-family:"SF Mono",Consolas,monospace;white-space:pre-wrap;word-break:break-word;color:#3a3a37;background:#fff;border:1px solid #eeeeea;border-radius:8px;padding:8px 10px;max-height:200px;overflow:auto;line-height:1.55;font-size:11.5px;margin:0}
  .pthink{margin-top:2px}
  .pthink-head{display:flex;align-items:center;gap:8px;padding:6px 2px;border-radius:8px;cursor:pointer;font-size:12.5px;color:#8a8a85;user-select:none}
  .pthink-head:hover{background:#f7f7f4}
  .pthink-ic{width:18px;height:18px;flex:0 0 18px;border-radius:5px;display:flex;align-items:center;justify-content:center;color:#7a5aa8;background:transparent;font-size:11px}
  .pthink-label{font-weight:500;color:#8a8a85;flex:0 0 auto}
  .pthink-preview{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;color:#b0b0ab}
  .pthink-chev{color:#c0c0bb;font-size:9px;flex:0 0 auto;transition:transform .15s}
  .pthink.open .pthink-chev{transform:rotate(90deg)}
  .pthink-body{display:none;padding:0 8px 6px 34px}
  .pthink.open .pthink-body{display:block}
  .pthink-body pre{font-family:inherit;font-size:12px;line-height:1.7;color:#6a6a66;white-space:pre-wrap;word-break:break-word;margin:0;max-height:260px;overflow:auto}
  .done-indicator{text-align:center;font-size:11.5px;color:#aaa;padding:8px 0 18px;font-variant-numeric:tabular-nums}
  /* 输入框上方的权限确认条 */
  .approval-dock{display:none;flex-direction:column;gap:8px;max-width:820px;margin:0 auto 10px;max-height:42vh;overflow-y:auto;padding:1px}
  .approval-dock.open{display:flex}
  .ap-card{display:flex;align-items:flex-start;gap:12px;background:#fff;border:1px solid #ecd9b4;border-radius:14px;padding:12px 14px;box-shadow:0 6px 22px rgba(0,0,0,.07);animation:apIn .18s ease-out}
  @keyframes apIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
  .ap-ic{width:30px;height:30px;flex:0 0 30px;border-radius:9px;background:#fbf3df;color:#9a6b0a;display:flex;align-items:center;justify-content:center;border:1px solid #f1e3c2}
  .ap-main{flex:1;min-width:0}
  .ap-title{font-size:13px;font-weight:650;color:#1c1c1a;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .ap-tool{font-family:"SF Mono",Consolas,monospace;font-size:11px;font-weight:600;color:#8a6d1f;background:#fbf3df;border-radius:6px;padding:1px 7px}
  .ap-desc{font-size:12.5px;color:#5f5f5b;line-height:1.6;margin-top:4px;word-break:break-all;white-space:pre-wrap;font-family:"SF Mono",Consolas,monospace}
  .ap-acts{display:flex;gap:8px;flex-shrink:0;align-items:center;padding-top:2px}
  .ap-btn{height:32px;padding:0 14px;border-radius:9px;border:1px solid #dcdcd7;background:#fff;color:#2b2b28;font-size:12.5px;font-family:inherit;cursor:pointer;white-space:nowrap}
  .ap-btn:hover{background:var(--hover)}
  .ap-btn.primary{background:var(--dark);border-color:var(--dark);color:#fff}
  .ap-btn.primary:hover{opacity:.88;background:var(--dark)}
  .ap-btn.ghost{color:#5f5f5b}
  .ap-btn.ghost:hover{color:#b0392b;border-color:#efd3cf;background:#fbeeec}
  .ap-state{display:none;align-items:center;gap:6px;font-size:12px;color:#237a35;font-weight:600;white-space:nowrap}
  .ap-card.resolved{border-color:var(--line);box-shadow:none;opacity:.9}
  .ap-card.resolved .ap-btn{display:none}
  .ap-card.resolved .ap-state{display:inline-flex}
  .ap-card.resolved.deny .ap-state{color:#b0392b}
  .ap-card.resolved .ap-ic{background:#f2f2ef;color:#8a8a85;border-color:#e9e9e5}
  .ap-q{width:100%;margin-top:6px}
  .ap-q-title{font-size:12.5px;color:#2b2b28;margin-bottom:6px;line-height:1.5}
  .ap-opts{display:flex;flex-wrap:wrap;gap:6px}
  .ap-opt{height:28px;padding:0 11px;border-radius:8px;border:1px solid #dcdcd7;background:#fff;color:#3a3a37;font-size:12px;cursor:pointer;font-family:inherit}
  .ap-opt:hover{background:var(--hover)}
  .ap-opt.picked{background:var(--sel);border-color:#c9c9c3;color:#1c1c1a;font-weight:600}
  @media (max-width:780px){
    .ap-card{flex-wrap:wrap}
    .ap-acts{width:100%;justify-content:flex-end}
  }
  /* 新对话：输入框上方的工作目录选择组件（chip + 下拉面板） */
  .nc-bar{display:none;position:relative;margin:0 0 8px 2px;z-index:50}
  .nc-bar.show{display:flex;align-items:center}
  .nc-chip{display:inline-flex;align-items:center;gap:6px;height:30px;padding:0 10px;border:1px solid var(--line);background:#fff;border-radius:9px;font-size:12.5px;color:#2b2b28;cursor:pointer;font-family:inherit;font-weight:500;box-shadow:0 1px 2px rgba(0,0,0,.03)}
  .nc-chip:hover{background:var(--hover)}
  .nc-chip svg{color:#8a8a85;flex:0 0 15px}
  .nc-chip .nc-name{max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .nc-chip .nc-caret{font-size:9px;color:#b0b0ab;transition:transform .15s}
  .nc-bar.open .nc-caret{transform:rotate(180deg)}
  .nc-menu{display:none;position:absolute;left:0;top:calc(100% + 6px);width:300px;max-width:calc(100vw - 32px);background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 14px 40px rgba(0,0,0,.14);padding:6px;z-index:55;animation:apIn .14s ease-out}
  .nc-bar.open .nc-menu{display:block}
  .nc-bar.up .nc-menu{top:auto;bottom:calc(100% + 6px)}
  .nc-search{display:flex;align-items:center;gap:8px;padding:6px 8px 8px;border-bottom:1px solid #f0f0ed;margin-bottom:4px}
  .nc-search svg{color:#9a9a95;flex:0 0 14px}
  .nc-search input{flex:1;min-width:0;border:0;outline:0;font-size:12.5px;font-family:inherit;color:#1c1c1a;background:transparent}
  .nc-search input::placeholder{color:#b0b0ab}
  .nc-list{max-height:210px;overflow-y:auto}
  .nc-item{display:flex;align-items:center;gap:9px;padding:8px 9px;border-radius:8px;cursor:pointer;font-size:12.5px;color:#2b2b28}
  .nc-item:hover{background:var(--hover)}
  .nc-item svg{color:#8a8a85;flex:0 0 15px}
  .nc-item .nc-iname{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-weight:500}
  .nc-item .nc-check{flex:0 0 14px;color:var(--accent);font-size:12px;text-align:center;font-weight:700}
  .nc-sep{height:1px;background:var(--line);margin:5px 4px}
  .nc-item.add{color:var(--accent)}
  .nc-item.add svg{color:var(--accent)}
  .nc-empty{padding:10px 9px;font-size:12px;color:#9a9a95}
  .empty{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 24px 40px}
  .empty .logo-img{width:76px;height:76px;object-fit:contain;margin-bottom:20px;user-select:none;-webkit-user-drag:none}
  .empty h1{font-size:24px;font-weight:600;color:#1c1c1a;text-align:center;letter-spacing:-.2px}
  .empty .sub{font-size:13px;color:#9a9a95;margin-top:10px;text-align:center;line-height:1.8}
  .empty .empty-hint{font-size:11.5px;color:#b8b8b3;margin-top:16px}
  .empty .empty-hint kbd{font-family:"SF Mono",Consolas,monospace;font-size:11px;background:#f2f2ef;border:1px solid #e6e6e1;border-radius:5px;padding:1px 6px;color:#6a6a66;margin:0 2px}
  .logview{flex:1;overflow-y:auto;padding:16px 0}
  .logview-inner{max-width:900px;margin:0 auto;padding:0 26px}
  .log-toolbar{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:14px}
  .filter{font-size:11.5px;padding:5px 11px;border:1px solid var(--line);border-radius:999px;color:#7a7a75;cursor:pointer;background:#fff}
  .filter.active{background:var(--dark);color:#fff;border-color:var(--dark)}
  .log-meta{font-size:12px;color:#8a8a85;margin:0 0 10px;padding:0 2px;line-height:1.7}
  .log-meta code{font-family:"SF Mono",Consolas,monospace;color:#5f5f5b}
  .run-head{display:flex;align-items:center;gap:10px;margin:16px 0 4px;padding:6px 10px;background:#f6f6f3;border-radius:8px;font-size:12px;color:#5f5f5b;cursor:pointer;user-select:none}
  .run-head:hover{background:#efefec}
  .run-chev{flex:0 0 10px;font-size:10px;color:#9a9a95;transition:transform .12s;transform-origin:center}
  .run.collapsed .run-chev{transform:rotate(-90deg)}
  .run.collapsed .run-body{display:none}
  .run-head .run-no{font-weight:600;color:#2b2b28;flex:0 0 auto}
  .run-head .run-ts{color:#9a9a95;font-variant-numeric:tabular-nums;font-family:"SF Mono",Consolas,monospace;flex:0 0 auto}
  .run-head .run-user{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:1;min-width:0}
  .run-head .run-cnt{margin-left:auto;color:#9a9a95;font-size:11px;flex:0 0 auto}
  .logrow{border-bottom:1px solid #f0f0ed;padding:7px 4px;font-size:12px;cursor:pointer}
  .logrow-main{display:flex;gap:10px;align-items:baseline}
  .logrow .ts{color:#b0b0ab;font-variant-numeric:tabular-nums;flex:0 0 64px;font-family:"SF Mono",Consolas,monospace}
  .logrow .dir{flex:0 0 12px;font-weight:700;text-align:center}
  .logrow .dir.out{color:var(--accent)}
  .logrow .dir.in{color:#9a9a95}
  .logrow .ty{font-family:"SF Mono",Consolas,monospace;font-weight:600;flex:0 0 132px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .logrow .sum{color:#6a6a66;flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-family:"SF Mono",Consolas,monospace}
  .logrow .logjson{display:none;margin:8px 0 2px 86px;background:#f6f6f3;border-radius:8px;padding:9px 11px;font-family:"SF Mono",Consolas,monospace;font-size:11.5px;line-height:1.6;white-space:pre-wrap;word-break:break-word;color:#5f5f5b;max-height:260px;overflow:auto}
  .logrow.open .logjson{display:block}
  .log-empty{color:#9a9a95;font-size:12.5px;text-align:center;padding:48px 12px;line-height:2}
  /* 轨迹视图：工具栏 + 甘特时间线 + 结构化行 + 详情面板 */
  .trajview{flex:1;display:flex;overflow:hidden}
  .traj-main{flex:1;min-width:0;overflow-y:auto;padding:12px 0 24px}
  .traj-inner{max-width:900px;margin:0 auto;padding:0 26px}
  .traj-toolbar{display:flex;align-items:center;gap:8px;margin:2px 0 10px;flex-wrap:nowrap}
  .traj-tg{flex:0 0 auto;white-space:nowrap;font-size:11.5px;color:#7a7a75;border:1px solid var(--line);background:#fff;border-radius:7px;padding:4px 10px;cursor:pointer;user-select:none;transition:background .12s,color .12s}
  .traj-tg:hover{background:var(--hover)}
  .traj-tg.on{background:#f1f1ee;color:#2b2b28;border-color:#dcdcd7;font-weight:600}
  .traj-search{margin-left:auto;display:flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:8px;padding:4px 9px;width:190px;min-width:110px;flex:0 1 190px;background:#fff}
  .traj-search svg{color:#b0b0ab;flex:0 0 13px}
  .traj-search input{border:0;outline:0;font-size:12px;font-family:inherit;width:100%;color:#2b2b28;background:transparent}
  .traj-search input::placeholder{color:#b8b8b3}
  .traj-timeline{border:1px solid var(--line);border-radius:10px;background:#fbfbfa;padding:8px 12px 7px;margin-bottom:10px}
  .tl-wrap{display:flex;flex-direction:column;gap:4px}
  .tl-lane{display:flex;align-items:center;gap:8px;height:12px}
  .tl-name{flex:0 0 28px;font-size:10.5px;color:#a0a09b;text-align:right;user-select:none}
  .tl-track{position:relative;flex:1;height:8px;border-radius:4px;background:#f0f0ed;overflow:hidden}
  .tl-seg{position:absolute;top:0;height:8px;border-radius:3px;opacity:.9;cursor:pointer;transition:opacity .12s}
  .tl-seg:hover{opacity:1}
  .tl-input{background:#5b8def}
  .tl-model{background:#9b7be0}
  .tl-tool{background:#e0a23c}
  .traj-meta{font-size:12px;color:#8a8a85;margin:0 0 6px;padding:0 2px;line-height:1.7}
  .traj-meta code{font-family:"SF Mono",Consolas,monospace;color:#5f5f5b}
  .traj-empty{color:#9a9a95;font-size:12.5px;text-align:center;padding:48px 12px;line-height:2}
  .tj-turn{display:flex;align-items:center;gap:10px;margin:16px 0 4px;padding:0 2px;font-size:12px;color:#8a8a85}
  .tj-turn:before{content:"";width:3px;height:12px;border-radius:2px;background:#5b8def}
  .tj-turn-no{font-weight:600;color:#3a3a37}
  .tj-turn-ts{color:#b0b0ab;font-variant-numeric:tabular-nums;font-family:"SF Mono",Consolas,monospace}
  .tj-row{display:flex;align-items:center;gap:10px;padding:5px 8px;border-radius:8px;font-size:12.5px;color:#3a3a37;line-height:1.55;cursor:pointer;transition:background .1s}
  .tj-row:hover{background:#f7f7f4}
  .tj-row.sel{background:#eef1f6}
  .tj-tag{flex:0 0 46px;display:inline-flex;align-items:center;justify-content:center;height:20px;border-radius:5px;font-size:11px;font-weight:600;line-height:1;letter-spacing:.2px}
  .tj-tag.user{color:#3a6ea5;background:#eaf1f8}
  .tj-tag.assistant{color:#6a5a9a;background:#f1eef8}
  .tj-tag.tool{color:#b8740a;background:#fbf3e2}
  .tj-tag.context{color:#237a35;background:#e7f4ea}
  .tj-tag.system{color:#7a7a75;background:#f0f0ed}
  .tj-body{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
  .tj-body .tj-dim{color:#a0a09b}
  .tj-body .tj-arrow{color:#b0b0ab;margin:0 6px}
  .tj-body code{font-family:"SF Mono",Consolas,monospace;font-size:11.5px;color:#5f5f5b;background:#f4f4f1;border-radius:4px;padding:1px 4px}
  .tj-detail{display:none;flex:0 0 430px;width:430px;max-width:46%;border-left:1px solid var(--line);background:#fff;overflow-y:auto}
  .tj-detail.show{display:block}
  .tjd-head{display:flex;align-items:center;gap:8px;padding:12px 14px;border-bottom:1px solid var(--line);position:sticky;top:0;background:#fff;z-index:2}
  .tjd-tag{display:inline-flex;align-items:center;justify-content:center;height:20px;padding:0 7px;border-radius:5px;font-size:11px;font-weight:600;white-space:nowrap;flex:0 0 auto}
  .tjd-tag.user{color:#3a6ea5;background:#eaf1f8}
  .tjd-tag.assistant{color:#6a5a9a;background:#f1eef8}
  .tjd-tag.tool{color:#b8740a;background:#fbf3e2}
  .tjd-tag.context{color:#237a35;background:#e7f4ea}
  .tjd-tag.system{color:#7a7a75;background:#f0f0ed}
  .tjd-sub{font-size:12px;color:#9a9a95;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
  .tjd-close{margin-left:auto;width:26px;height:26px;border:0;background:transparent;border-radius:7px;color:#8a8a85;cursor:pointer;font-size:17px;line-height:1;font-family:inherit}
  .tjd-close:hover{background:var(--hover);color:#2b2b28}
  .tjd-tabs{display:flex;gap:16px;padding:0 14px;border-bottom:1px solid var(--line);font-size:12.5px;color:#8a8a85;position:sticky;top:49px;background:#fff;z-index:2}
  .tjd-tab{padding:9px 0;cursor:pointer;border-bottom:2px solid transparent}
  .tjd-tab:hover{color:#3a3a37}
  .tjd-tab.on{color:#1c1c1a;border-bottom-color:var(--accent);font-weight:600}
  .tjd-body{padding:10px 14px 24px;font-size:12.5px;color:#3a3a37}
  .tjd-sec{font-size:11.5px;color:#9a9a95;margin:16px 0 4px;font-weight:600;letter-spacing:.2px}
  .tjd-kv{display:flex;gap:10px;padding:6px 0;line-height:1.6;border-bottom:1px solid #f5f5f2}
  .tjd-kv:last-child{border-bottom:0}
  .tjd-k{flex:0 0 84px;color:#9a9a95}
  .tjd-v{flex:1;min-width:0;word-break:break-word;color:#2b2b28}
  .tjd-v.mono{font-family:"SF Mono",Consolas,monospace;font-size:11.5px}
  .tjd-preview{color:#5f5f5b;white-space:normal;word-break:break-word;line-height:1.65}
  .tjd-body pre{font-family:"SF Mono",Consolas,monospace;font-size:11.5px;line-height:1.6;white-space:pre-wrap;word-break:break-word;background:#f7f7f4;border:1px solid #eeeeea;border-radius:8px;padding:9px 11px;margin:6px 0 0;max-height:360px;overflow:auto;color:#3a3a37}
  .composer-wrap{padding:0 24px 18px;background:#fff;flex:0 0 auto}
  .composer{max-width:820px;margin:0 auto}
  .box{border:1px solid #e2e2de;border-radius:var(--radius);background:#fff;box-shadow:0 1px 2px rgba(0,0,0,.03),0 6px 20px rgba(0,0,0,.035);overflow:hidden}
  .box:focus-within{border-color:#c9c9c3;box-shadow:0 1px 2px rgba(0,0,0,.03),0 8px 26px rgba(0,0,0,.06)}
  textarea{width:100%;border:0;outline:0;resize:none;font-family:inherit;font-size:14px;color:#2b2b28;padding:15px 17px 6px;line-height:1.5;background:transparent;min-height:52px;max-height:140px}
  textarea::placeholder{color:#b0b0ab}
  .box-foot{display:flex;align-items:center;padding:6px 11px 10px 15px;gap:10px}
  .plus{width:26px;height:26px;border:1px solid #dcdcd7;border-radius:7px;background:#fff;color:#777;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:17px;line-height:1}
  .plus:hover{background:#f4f4f1}
  .mode-btn{display:inline-flex;align-items:center;gap:5px;height:28px;padding:0 8px;border:0;border-radius:8px;background:transparent;font-size:12.5px;color:#3a3a37;cursor:pointer;font-family:inherit;font-weight:500;white-space:nowrap}
  .mode-btn:hover{background:var(--hover)}
  .mode-btn .mode-ic{display:inline-flex;align-items:center;color:#8a8a85}
  .mode-btn .mode-caret{font-size:9px;color:#b0b0ab;transition:transform .15s}
  .mode-btn.open .mode-caret{transform:rotate(180deg)}
  .mode-btn.warn{color:#b0392b}
  .mode-btn.warn .mode-ic{color:#b0392b}
  .mode-menu{display:none;position:fixed;z-index:45;min-width:238px;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 12px 36px rgba(0,0,0,.14);padding:6px}
  .mmode-item{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:9px;cursor:pointer}
  .mmode-item:hover{background:var(--hover)}
  .mmode-ic{width:24px;height:24px;flex:0 0 24px;display:flex;align-items:center;justify-content:center;color:#6a6a66}
  .mmode-txt{flex:1;min-width:0;display:flex;flex-direction:column;gap:1px}
  .mmode-name{font-size:13px;color:#2b2b28;line-height:1.35}
  .mmode-item.on .mmode-name{font-weight:600;color:#1c1c1a}
  .mmode-desc{font-size:11px;color:#9a9a95;line-height:1.35}
  .mmode-check{width:16px;flex:0 0 16px;text-align:center;color:var(--accent);font-size:12px;font-weight:700}
  .mmode-item.warn .mmode-name,.mmode-item.warn .mmode-ic{color:#b0392b}
  .model{margin-left:auto;font-size:12px;color:#9a9a95;display:flex;align-items:center;gap:5px;user-select:none}
  .model .hi{color:#b03c0a;font-weight:600}
  /* 历史会话 */
  .sess-head{display:flex;align-items:center;justify-content:space-between;padding:8px 10px 4px;font-size:12px;color:#333330;font-weight:600}
  .sess-list{padding:0 4px}
  .grp{margin-top:4px}
  .grp-head{display:flex;align-items:center;gap:5px;height:28px;padding:0 8px 0 10px;font-size:12px;font-weight:600;color:#333330;cursor:pointer;user-select:none}
  .grp-head:hover .grp-name{color:#1c1c1a}
  .grp-head .chev{flex:0 0 10px;font-size:10px;color:#9a9a95;transition:transform .12s;transform-origin:center}
  .grp.collapsed .grp-head .chev{transform:rotate(-90deg)}
  .grp-head svg{color:#9a9a95;flex:0 0 13px}
  .grp-head .grp-name{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .grp-head .grp-pin{font-size:9px;opacity:.75;flex:0 0 auto}
  .grp-acts{display:none;gap:2px;margin-left:auto;align-items:center;flex:0 0 auto}
  .grp-head:hover .grp-acts{display:inline-flex}
  .grp-act{width:22px;height:22px;border:0;background:transparent;border-radius:6px;color:#8a8a85;cursor:pointer;font-size:14px;line-height:1;display:inline-flex;align-items:center;justify-content:center;padding:0;font-family:inherit}
  .grp-act:hover{background:var(--hover);color:#2b2b28}
  .cm-menu{display:none;position:fixed;z-index:70;background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:0 10px 34px rgba(0,0,0,.14);padding:6px;max-height:340px;overflow-y:auto}
  .cm-head{display:flex;align-items:center;justify-content:space-between;padding:5px 10px 6px;font-size:11.5px;color:#9a9a95}
  .cm-head .cm-count{color:#b0b0ab}
  .cm-hint{font-size:11px;color:#c0c0bb}
  .cm-item{display:flex;align-items:center;gap:10px;padding:8px 10px;border-radius:9px;cursor:pointer}
  .cm-item.on{background:#f1f1ee}
  .cm-ic{width:20px;height:20px;display:inline-flex;align-items:center;justify-content:center;font-size:13px;color:#a3a39e;flex:0 0 20px}
  .cm-item.on .cm-ic{color:#5f5f5b}
  .cm-name{font-family:"SF Mono",Consolas,monospace;font-size:12.5px;font-weight:600;color:#2b2b28;flex:0 0 auto}
  .cm-desc{font-size:12.5px;color:#6a6a66;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:1;min-width:0}
  .cm-usage{font-family:"SF Mono",Consolas,monospace;font-size:11px;color:#b0b0ab;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:38%;flex:0 1 auto}
  .cm-empty{padding:16px 10px;font-size:12.5px;color:#9a9a95;text-align:center}
  .float-menu{display:none;position:fixed;z-index:60;min-width:150px;background:#fff;border:1px solid var(--line);border-radius:10px;box-shadow:0 8px 28px rgba(0,0,0,.14);padding:5px}
  .fm-item{display:flex;align-items:center;gap:8px;padding:7px 10px;border-radius:7px;font-size:12.5px;color:#3a3a37;cursor:pointer;white-space:nowrap}
  .fm-item:hover{background:var(--hover)}
  .fm-item.danger{color:#c0392b}
  .fm-sep{height:1px;background:var(--line);margin:4px 4px}
  .grp-items{margin-top:2px}
  .grp.collapsed .grp-items{display:none}
  .grp .sess-item{padding-left:28px}
  .grp-empty{font-size:11.5px;color:#b0b0ab;padding:3px 10px 4px 32px}
  .sess-item{display:flex;align-items:center;gap:6px;height:30px;padding:0 8px;border-radius:7px;font-size:12px;color:#5f5f5b;cursor:pointer;margin-bottom:2px}
  .sess-item:hover{background:var(--hover)}
  .sess-item.active{background:var(--sel);color:#1c1c1a;font-weight:600}
  .sess-item .st{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .sess-item .sess-time{font-size:10.5px;color:#b0b0ab;flex:0 0 auto;white-space:nowrap;font-variant-numeric:tabular-nums;margin-left:2px}
  .sess-item:hover .sess-time{display:none}
  .sess-item .ren{color:#aaa;font-size:12px;padding:0 2px;flex:0 0 auto;display:none}
  .sess-item:hover .ren{display:inline-flex}
  .sess-item .ren:hover{color:var(--accent)}
  .sess-item .exp{color:#aaa;font-size:12px;padding:0 2px;flex:0 0 auto;display:none}
  .sess-item:hover .exp{display:inline-flex}
  .sess-item .exp:hover{color:var(--accent)}
  .sess-item .del{color:#aaa;font-size:13px;padding:0 2px;flex:0 0 auto;display:none}
  .sess-item:hover .del{display:inline-flex}
  .sess-item .del:hover{color:#b0392b}
  .sess-item .rename-input{flex:1;min-width:0;font-size:12px;padding:2px 5px;border:1px solid var(--accent);border-radius:5px;outline:none;background:#fff;color:#1c1c1a}
  .sess-empty{font-size:11.5px;color:#aaa;padding:6px 10px}
  .send{width:30px;height:30px;border:0;border-radius:50%;background:var(--dark);color:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:opacity .15s}
  .send:hover{opacity:.85}
  .send:disabled{background:#d8d8d3;cursor:default}
  .stop{width:30px;height:30px;border:0;border-radius:50%;background:#c0392b;color:#fff;cursor:pointer;display:none;align-items:center;justify-content:center;transition:opacity .15s}
  .stop:hover{opacity:.85}
  /* 模型切换菜单 & 设置弹窗 */
  .model{cursor:pointer;padding:3px 7px;border-radius:7px;max-width:260px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .model:hover{background:var(--hover);color:#3a3a37}
  .model::after{content:"▾";font-size:9px;color:#b0b0ab;margin-left:2px}
  .model-menu{display:none;position:fixed;z-index:40;min-width:250px;max-width:340px;max-height:60vh;overflow-y:auto;background:#fff;border:1px solid var(--line);border-radius:12px;box-shadow:0 10px 34px rgba(0,0,0,.12);padding:6px}
  .mm-title{font-size:11px;color:#9a9a95;padding:5px 8px 4px}
  .mm-item{display:flex;align-items:center;gap:8px;padding:7px 8px;border-radius:8px;cursor:pointer}
  .mm-item:hover{background:var(--hover)}
  .mm-check{width:14px;flex:0 0 14px;color:var(--accent);font-size:12px;text-align:center}
  .mm-main{min-width:0;flex:1}
  .mm-name{font-size:12.5px;color:#2b2b28;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .mm-sub{font-size:11px;color:#9a9a95;font-family:"SF Mono",Consolas,monospace;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .mm-sep{height:1px;background:var(--line);margin:5px 4px}
  .mm-item.manage{color:var(--accent);font-size:12.5px;gap:6px}
  .mm-group{padding:2px 0}
  .mm-gname{font-size:11px;color:#9a9a95;padding:4px 8px 2px;display:flex;align-items:center;gap:6px}
  .mm-gproto{font-size:9.5px;background:#efefec;border-radius:4px;padding:0 4px;color:#7a7a75}
  .mm-nokey{color:#b0392b;font-size:10px}
  .mm-item .mm-main{min-width:0;flex:1}
  .modal-mask{position:fixed;inset:0;z-index:60;background:rgba(28,28,26,.32);display:flex;align-items:center;justify-content:center;padding:24px}
  .settings-modal{width:min(880px,100%);height:min(640px,88vh);background:#fff;border-radius:16px;box-shadow:0 24px 70px rgba(0,0,0,.25);display:flex;overflow:hidden;border:1px solid var(--line)}
  .sm-side{width:172px;flex:0 0 172px;background:var(--side);border-right:1px solid var(--line);padding:14px 10px}
  .sm-side-title{font-size:12px;color:#9a9a95;padding:4px 8px 8px;font-weight:600}
  .sm-tab{display:flex;align-items:center;gap:8px;padding:8px 10px;border-radius:8px;font-size:13px;color:#3a3a37;cursor:pointer;font-weight:600;margin-bottom:2px}
  .sm-tab:hover{background:var(--hover)}
  .sm-tab.active,.sm-tab.active:hover{background:var(--sel)}
  .sm-pane{flex:1;min-height:0;display:flex;flex-direction:column;gap:10px}
  .sm-main{flex:1;min-width:0;display:flex;flex-direction:column}
  .sm-head{height:52px;flex:0 0 52px;display:flex;align-items:center;padding:0 12px 0 20px;border-bottom:1px solid #f0f0ed}
  .sm-head-title{font-size:14px;font-weight:650;color:#1c1c1a}
  .sm-close{margin-left:auto;width:30px;height:30px;border:0;background:transparent;border-radius:8px;color:#8a8a85;font-size:19px;line-height:1;cursor:pointer;font-family:inherit;display:flex;align-items:center;justify-content:center}
  .sm-close:hover{background:var(--hover);color:#2b2b28}
  .sm-body{flex:1;min-height:0;display:flex;flex-direction:column;padding:14px 20px 16px;gap:10px}
  .sm-hint{font-size:11.5px;color:#9a9a95;line-height:1.6}
  .sm-hint code{font-family:"SF Mono",Consolas,monospace;color:#7a7a75;background:#f4f4f1;padding:1px 5px;border-radius:4px}
  .sm-cols{flex:1;min-height:0;display:flex;gap:16px}
  .sm-list{width:236px;flex:0 0 236px;min-height:0;overflow-y:auto;border:1px solid var(--line);border-radius:10px;padding:5px;background:#fcfcfb}
  .pl-row{display:flex;align-items:center;gap:8px;padding:8px 9px;border-radius:8px;cursor:pointer}
  .pl-row:hover{background:var(--hover)}
  .pl-row.sel{background:var(--sel)}
  .pl-dot{width:7px;height:7px;border-radius:50%;background:#d5d5d0;flex:0 0 7px}
  .pl-row.active .pl-dot{background:#2c8a3f}
  .pl-main{min-width:0;flex:1}
  .pl-name{font-size:12.5px;font-weight:600;color:#1c1c1a;display:flex;align-items:center;gap:5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .pl-badge{font-size:10px;font-weight:500;color:#7a7a75;background:#efefec;border-radius:4px;padding:1px 4px;flex:0 0 auto}
  .pl-sub{font-size:11px;color:#9a9a95;font-family:"SF Mono",Consolas,monospace;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .pl-cur{font-size:10.5px;color:#2c8a3f;flex:0 0 auto}
  .pl-add{margin-top:4px;padding:8px 9px;border-top:1px solid var(--line);color:var(--accent);font-size:12.5px;cursor:pointer;border-radius:0 0 8px 8px}
  .pl-add:hover{background:#f7f7f4}
  .sm-form{flex:1;min-width:0;min-height:0;overflow-y:auto;padding-right:4px}
  .pf-title{font-size:13px;font-weight:650;color:#1c1c1a;margin-bottom:10px}
  .pf-row{display:flex;align-items:center;gap:10px;margin-bottom:9px}
  .pf-row>span{width:82px;flex:0 0 82px;font-size:12px;color:#5f5f5b;text-align:right}
  .pf-row input,.pf-row select{flex:1;min-width:0;height:32px;border:1px solid #dcdcd7;border-radius:8px;padding:0 10px;font-size:12.5px;color:#1c1c1a;font-family:inherit;background:#fff;outline:none}
  .pf-row input:focus,.pf-row select:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .pf-row input::placeholder{color:#b8b8b3}
  .pf-keyhint{font-size:11px;color:#9a9a95;margin:-5px 0 9px 92px;line-height:1.5}
  .pf-grid2{display:flex;gap:10px}
  .pf-grid2 .pf-row{flex:1;margin-bottom:9px}
  .pf-grid2 .pf-row>span{width:72px;flex:0 0 72px}
  .pf-grid2 .pf-row input{padding:0 6px}
  .pf-check{display:flex;align-items:center;gap:7px;font-size:12.5px;color:#3a3a37;margin:2px 0 12px 92px;cursor:pointer}
  .pf-check input{width:14px;height:14px;accent-color:var(--accent)}
  .pf-actions{display:flex;flex-wrap:wrap;gap:8px;margin-left:92px}
  .pf-fetch{flex:0 0 auto;height:32px;padding:0 10px;font-size:12px;white-space:nowrap}
  .pf-chips{display:flex;flex-wrap:wrap;gap:6px;margin:-3px 0 9px 92px}
  .pf-chip{display:inline-flex;align-items:center;gap:4px;font-size:11.5px;font-family:"SF Mono",Consolas,monospace;background:#f4f4f1;border:1px solid #e6e6e1;border-radius:6px;padding:2px 6px;cursor:pointer;color:#3a3a37}
  .pf-chip.cur{background:#eef3fb;border-color:#c9d8ef;color:#1f4e8c}
  .pf-chip b{font-weight:400;color:#9a9a95;font-size:12px;line-height:1;padding:0 1px}
  .pf-chip b:hover{color:#b0392b}
  .mp-box{width:min(460px,100%);max-height:82vh;background:#fff;border-radius:16px;box-shadow:0 24px 70px rgba(0,0,0,.25);display:flex;flex-direction:column;overflow:hidden;border:1px solid var(--line)}
  .mp-head{display:flex;align-items:center;padding:16px 20px 6px;font-size:14px;font-weight:650;color:#1c1c1a}
  .mp-close{margin-left:auto;width:28px;height:28px;border:0;background:transparent;border-radius:8px;color:#8a8a85;font-size:18px;line-height:1;cursor:pointer;font-family:inherit;display:flex;align-items:center;justify-content:center}
  .mp-close:hover{background:var(--hover);color:#2b2b28}
  .mp-body{padding:4px 20px 10px;display:flex;flex-direction:column;min-height:0;flex:1}
  .mp-hint{font-size:12px;color:#5f5f5b;line-height:1.6;margin-bottom:10px}
  .mp-tools{display:flex;align-items:center;gap:12px;margin-bottom:8px}
  .mp-tools input{flex:1;min-width:0;height:32px;border:1px solid #dcdcd7;border-radius:8px;padding:0 10px;font-size:12.5px;outline:none;font-family:inherit;color:#1c1c1a}
  .mp-tools input:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .mp-toggle{font-size:12px;color:#3a3a37;cursor:pointer;white-space:nowrap;user-select:none}
  .mp-toggle:hover{color:var(--accent)}
  .mp-list{flex:1;min-height:120px;max-height:300px;overflow-y:auto;border-top:1px solid #f0f0ed;padding-top:6px}
  .mp-row{display:flex;align-items:center;gap:9px;padding:7px 4px;border-radius:7px;cursor:pointer;font-size:12.5px;color:#1c1c1a}
  .mp-row:hover{background:var(--hover)}
  .mp-row input{width:14px;height:14px;accent-color:#2563eb;flex:0 0 14px}
  .mp-name{font-family:"SF Mono",Consolas,monospace;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .mp-empty{font-size:12px;color:#9a9a95;padding:14px 4px;text-align:center}
  .mp-foot{display:flex;justify-content:flex-end;gap:8px;padding:12px 20px 16px;border-top:1px solid #f0f0ed}
  /* 权限与安全面板 */
  .perm-side{padding:10px 10px 12px;display:flex;flex-direction:column;gap:6px}
  .pg-title{font-size:12px;font-weight:650;color:#1c1c1a;margin-top:2px}
  .pg-select{width:100%;height:32px;border:1px solid #dcdcd7;border-radius:8px;padding:0 8px;font-size:12px;font-family:inherit;color:#1c1c1a;background:#fff;outline:none}
  .pg-select:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .pg-note{font-size:11px;color:#9a9a95;line-height:1.5}
  .pg-note.warn{color:#b0392b}
  .pg-sep{height:1px;background:var(--line);margin:8px 0 4px}
  .pg-check{display:flex;align-items:flex-start;gap:7px;font-size:12px;color:#3a3a37;cursor:pointer;line-height:1.5}
  .pg-check input{width:14px;height:14px;accent-color:var(--accent);flex:0 0 14px;margin-top:2px}
  .pg-check.disabled{opacity:.55;cursor:default}
  .pg-rules{display:flex;flex-direction:column;gap:2px}
  .pg-scope{font-size:11.5px;color:#5f5f5b;font-weight:600;display:flex;align-items:baseline;gap:6px;flex-wrap:wrap;margin-top:8px}
  .pg-scope code{font-family:"SF Mono",Consolas,monospace;font-size:10.5px;font-weight:400;color:#9a9a95;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;max-width:100%}
  .pg-rule{display:flex;align-items:center;gap:8px;padding:6px 8px;border:1px solid var(--line);border-radius:8px;background:#fcfcfb;margin-top:4px}
  .pg-eff{font-size:10.5px;font-weight:600;border-radius:5px;padding:1px 6px;flex:0 0 auto}
  .pg-eff.allow{background:#e7f4ea;color:#237a35}
  .pg-eff.ask{background:#fbf3df;color:#9a6b0a}
  .pg-eff.deny{background:#fbecea;color:#b0392b}
  .pg-rule code{flex:1;min-width:0;font-family:"SF Mono",Consolas,monospace;font-size:11.5px;color:#2b2b28;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .pg-del{width:22px;height:22px;border:0;background:transparent;border-radius:6px;color:#9a9a95;cursor:pointer;font-size:14px;line-height:1;flex:0 0 22px;font-family:inherit;display:flex;align-items:center;justify-content:center}
  .pg-del:hover{background:#fbeeec;color:#b0392b}
  .pg-empty{font-size:11.5px;color:#b0b0ab;padding:4px 2px}
  .pr-grid{display:flex;gap:8px;margin-bottom:8px}
  .pr-grid select,.pr-grid input{flex:1;min-width:0;height:32px;border:1px solid #dcdcd7;border-radius:8px;padding:0 8px;font-size:12px;font-family:inherit;color:#1c1c1a;background:#fff;outline:none}
  .pr-grid input{font-family:"SF Mono",Consolas,monospace;padding:0 10px}
  .pr-grid select:focus,.pr-grid input:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .pr-grid .btn{flex:0 0 auto;height:32px}
  /* MCP 服务器表单 */
  .pl-row.err .pl-dot{background:#c0392b}
  .pl-sub.err{color:#b0392b}
  .pf-row.ta{align-items:flex-start}
  .pf-row.ta>span{padding-top:6px}
  .pf-row textarea{flex:1;min-width:0;border:1px solid #dcdcd7;border-radius:8px;padding:6px 10px;font-size:12px;font-family:"SF Mono",Consolas,monospace;color:#1c1c1a;background:#fff;outline:none;resize:vertical;min-height:58px;line-height:1.5}
  .pf-row textarea:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .pf-row textarea::placeholder{color:#b8b8b3}
  /* 数据管理 */
  .dm-row{display:flex;flex-direction:column;gap:2px;padding:8px 9px;border-radius:8px;cursor:pointer}
  .dm-row:hover{background:var(--hover)}
  .dm-row.sel{background:var(--sel)}
  .dm-name{font-size:12.5px;font-weight:600;color:#1c1c1a;display:flex;align-items:center;gap:6px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .dm-cur{font-size:10px;font-weight:500;color:#2c8a3f;background:#e7f4ea;border-radius:4px;padding:1px 5px;flex:0 0 auto}
  .dm-sub{font-size:11px;color:#9a9a95;line-height:1.5;font-variant-numeric:tabular-nums}
  .dm-path{font-family:"SF Mono",Consolas,monospace;font-size:11px;color:#9a9a95;word-break:break-all;line-height:1.5}
  .dm-stat-box{border:1px solid var(--line);border-radius:10px;background:#fcfcfb;padding:10px 12px;font-size:12px;color:#3a3a37;line-height:1.9}
  .dm-stat-box b{color:#1c1c1a}
  .dm-actions{display:flex;flex-direction:column;gap:9px;margin-top:12px}
  .dm-act-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap}
  .dm-act-row input[type=number]{width:64px;height:32px;border:1px solid #dcdcd7;border-radius:8px;padding:0 8px;font-size:12px;outline:none;font-family:inherit;color:#1c1c1a}
  .dm-act-row input[type=number]:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  /* 技能管理 */
  .sk-row{display:flex;flex-direction:column;gap:3px;padding:8px 9px;border-radius:8px;cursor:pointer}
  .sk-row:hover{background:var(--hover)}
  .sk-row.sel{background:var(--sel)}
  .sk-row.disabled .sk-name{color:#9a9a95}
  .sk-top{display:flex;align-items:center;gap:6px;min-width:0}
  .sk-name{font-size:12.5px;font-weight:600;color:#1c1c1a;overflow:hidden;text-overflow:ellipsis;white-space:nowrap;flex:0 1 auto}
  .sk-badge{font-size:9.5px;font-weight:500;border-radius:4px;padding:1px 5px;flex:0 0 auto;background:#efefec;color:#7a7a75}
  .sk-badge.proj{background:#eef3fb;color:#1f4e8c}
  .sk-badge.fork{background:#f4effa;color:#6a4a9a}
  .sk-badge.off{background:#fbecea;color:#b0392b}
  .sk-desc{font-size:11.5px;color:#9a9a95;line-height:1.45;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .sk-empty{font-size:11.5px;color:#b0b0ab;padding:6px 4px;line-height:1.6}
  .sk-err{font-size:11px;color:#b0392b;line-height:1.5;padding:6px 8px;border:1px solid #f3d8d4;background:#fdf6f5;border-radius:8px;margin:4px 4px 0;word-break:break-all}
  .sk-actions{display:flex;gap:6px;padding:8px 4px 2px;flex-wrap:wrap;border-top:1px solid var(--line);margin-top:6px}
  .sk-actions .btn{height:28px;padding:0 10px;font-size:12px}
  .sk-meta-line{font-size:11.5px;color:#9a9a95;line-height:1.7;word-break:break-all;margin-bottom:8px}
  .sk-meta-line code{font-family:"SF Mono",Consolas,monospace;font-size:11px;color:#7a7a75}
  .sk-row2{display:flex;gap:8px;margin-bottom:8px}
  .sk-row2 .pf-row{flex:1;margin-bottom:0;min-width:0}
  .sk-row2 .pf-row>span{width:64px;flex:0 0 64px}
  .sk-row2 .pf-row select,.sk-row2 .pf-row input{flex:1;min-width:0;height:32px;border:1px solid #dcdcd7;border-radius:8px;padding:0 8px;font-size:12px;font-family:inherit;color:#1c1c1a;background:#fff;outline:none}
  .sk-body{width:100%;min-height:200px;border:1px solid #dcdcd7;border-radius:8px;padding:9px 11px;font-family:"SF Mono",Consolas,monospace;font-size:12px;line-height:1.6;color:#1c1c1a;resize:vertical;outline:none;background:#fff}
  .sk-body:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .sk-url{width:100%;height:34px;border:1px solid #dcdcd7;border-radius:8px;padding:0 10px;font-size:12px;font-family:"SF Mono",Consolas,monospace;color:#1c1c1a;outline:none;margin-bottom:8px}
  .sk-url:focus{border-color:#c9a18e;box-shadow:0 0 0 3px rgba(193,68,14,.08)}
  .btn{height:32px;padding:0 14px;border-radius:8px;font-size:12.5px;font-family:inherit;cursor:pointer;border:1px solid var(--line);background:#fff;color:#2b2b28}
  .btn:hover{background:var(--hover)}
  .btn.primary{background:var(--dark);border-color:var(--dark);color:#fff}
  .btn.primary:hover{opacity:.88}
  .btn.danger{color:#b0392b;border-color:#efd3cf}
  .btn.danger:hover{background:#fbeeec}
  .btn:disabled{opacity:.5;cursor:default}
  .pf-msg{font-size:12px;margin:10px 0 0 92px;line-height:1.5;min-height:18px;color:#9a9a95}
  .pf-msg.ok{color:#237a35}
  .pf-msg.err{color:#b0392b}
  .sm-foot{font-size:12px;color:#9a9a95;min-height:18px}
  .sm-foot.ok{color:#237a35}
  .sm-foot.err{color:#b0392b}
  @media (max-width:820px){
    .modal-mask{padding:10px}
    .settings-modal{height:94vh;flex-direction:column}
    .sm-side{display:flex;flex:0 0 auto;width:auto;flex-direction:row;align-items:center;gap:6px;padding:8px 10px;border-right:0;border-bottom:1px solid var(--line)}
    .sm-side-title{display:none}
    .sm-side{flex-wrap:wrap}
    .sm-tab{margin-bottom:0;padding:6px 10px;font-size:12.5px}
    .sk-row2{flex-direction:column;gap:0}
    .sm-main{flex:1;min-height:0}
    .sm-body{padding:12px 14px 12px}
    .sm-cols{flex-direction:column;gap:10px}
    .sm-list{width:auto;flex:0 0 auto;max-height:126px}
    .perm-side{max-height:150px}
    .pf-row>span{width:70px;flex:0 0 70px}
    .pf-keyhint,.pf-check,.pf-actions,.pf-msg,.pf-chips{margin-left:0}
  }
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
    <aside class="sidebar" id="sidebar">
      <div class="side-head">
        <div class="brand">CraftCode</div>
        <div class="head-icons">
          <button class="iconbtn" title="通知"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><path d="M18 8a6 6 0 0 0-12 0c0 7-3 7-3 9h18c0-2-3-2-3-9M10 21h4"/></svg></button>
          <button class="iconbtn" id="btn-settings" title="设置 · 模型与 API"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.6 1.6 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.6 1.6 0 0 0-1.8-.3 1.6 1.6 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.6 1.6 0 0 0-1-1.5 1.6 1.6 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.6 1.6 0 0 0 .3-1.8 1.6 1.6 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.6 1.6 0 0 0 1.5-1 1.6 1.6 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.6 1.6 0 0 0 1.8.3H9a1.6 1.6 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.6 1.6 0 0 0 1 1.5 1.6 1.6 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.6 1.6 0 0 0-.3 1.8V9a1.6 1.6 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.6 1.6 0 0 0-1.5 1z"/></svg></button>
        </div>
      </div>
      <div class="nav-list">
        <div class="nav-item" id="nav-new"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 5v14M5 12h14"/></svg>新对话</div>
      </div>
      <div class="side-body">
        <div id="conn-pill" class="conn-pill off"><span class="dot"></span><span id="conn-text">未连接</span></div>
        <div class="sess-head"><span>工作目录分组</span></div>
        <div class="sess-list" id="sess-list"><div class="sess-empty">连接后加载…</div></div>
      </div>
    </aside>
    <div class="side-resizer" id="side-resizer" title="拖动调整侧栏宽度，双击恢复默认"></div>
    <main class="main">
      <div class="main-col">
      <div class="main-top">
        <div class="left"><span class="chat-title" id="chat-title">新对话</span></div>
        <div class="tabs">
          <div class="tab active" data-tab="chat">对话</div>
          <div class="tab" data-tab="traj">轨迹</div>
          <div class="tab" data-tab="log">原始事件流</div>
        </div>
      </div>
      <div class="stage">
        <div class="chat" id="chat"><div class="chat-inner" id="chat-inner"></div></div>
        <div class="trajview" id="trajview" style="display:none">
          <div class="traj-main">
            <div class="traj-inner">
              <div class="traj-toolbar">
                <div class="traj-tg on" id="traj-tg-dur" title="显示 / 隐藏时长时间线">时长</div>
                <div class="traj-tg" id="traj-tg-tools" title="只看工具调用">仅工具</div>
                <div class="traj-search"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg><input id="traj-q" placeholder="搜索轨迹" autocomplete="off"></div>
              </div>
              <div class="traj-timeline" id="traj-timeline"></div>
              <div class="traj-meta" id="traj-meta"></div>
              <div id="traj-list"></div>
            </div>
          </div>
          <aside class="tj-detail" id="tj-detail"></aside>
        </div>
        <div class="logview" id="logview" style="display:none">
          <div class="logview-inner">
            <div class="log-toolbar" id="filters"></div>
            <div class="log-meta" id="log-meta"></div>
            <div id="logrows"></div>
          </div>
        </div>
      </div>
      <div class="composer-wrap">
        <div class="approval-dock" id="approval-dock"></div>
        <div class="composer">
          <div class="nc-bar" id="nc-bar">
            <button class="nc-chip" id="nc-chip" type="button" title="选择工作目录">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>
              <span class="nc-name" id="nc-chip-label">工作目录</span>
              <span class="nc-caret">▾</span>
            </button>
            <div class="nc-menu" id="nc-menu">
              <div class="nc-search"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg><input id="nc-search-input" placeholder="搜索工作区" autocomplete="off"></div>
              <div class="nc-list" id="nc-list"></div>
              <div class="nc-sep"></div>
              <div class="nc-item add" id="nc-add"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M12 5v14M5 12h14"/></svg><span>添加工作区…</span></div>
            </div>
          </div>
          <div class="box">
            <textarea id="input" rows="1" placeholder="随心输入（输入 / 查看命令）"></textarea>
            <div class="box-foot">
              <button class="plus" title="添加">+</button>
              <button class="mode-btn" id="mode-btn" type="button" title="切换访问模式">
                <span class="mode-ic" id="mode-ic"></span>
                <span id="mode-label">默认</span>
                <span class="mode-caret">▾</span>
              </button>
              <span class="model" id="model-label" title="点击切换模型 / 管理 API">—</span>
              <button class="send" id="send" disabled><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>
              <button class="stop" id="stop" title="停止当前任务"><svg width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><rect x="5" y="5" width="14" height="14" rx="2"/></svg></button>
            </div>
          </div>
          <div class="cm-menu" id="cmd-menu"></div>
        </div>
      </div>
      </div>
      <aside class="diff-panel" id="diff-panel"></aside>
    </main>
  </div>
</div>

<div class="modal-mask" id="settings-mask" style="display:none">
  <div class="settings-modal" role="dialog" aria-label="设置">
    <div class="sm-side">
      <div class="sm-side-title">设置</div>
      <div class="sm-tab active" data-tab="models"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12v9M12 12L4 7.5"/></svg>模型与 API</div>
      <div class="sm-tab" data-tab="permissions"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9 12l2 2 4-4"/></svg>权限与安全</div>
      <div class="sm-tab" data-tab="mcp"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M9 3v5M15 3v5M6 8h12v4a6 6 0 0 1-12 0z"/><path d="M12 18v3"/></svg>MCP 服务器</div>
      <div class="sm-tab" data-tab="data"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><ellipse cx="12" cy="5.5" rx="7" ry="2.5"/><path d="M5 5.5v6c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-6"/><path d="M5 11.5v6c0 1.4 3.1 2.5 7 2.5s7-1.1 7-2.5v-6"/></svg>数据管理</div>
      <div class="sm-tab" data-tab="skills"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l2.2 5.3L20 9.2l-4 3.9.9 5.6L12 16l-4.9 2.7.9-5.6-4-3.9 5.8-.9z"/></svg>技能</div>
    </div>
    <div class="sm-main">
      <div class="sm-head"><span class="sm-head-title" id="sm-head-title">模型与 API</span><button class="sm-close" id="settings-close" type="button" title="关闭">×</button></div>
      <div class="sm-body">
        <div class="sm-pane" id="sm-pane-models">
          <div class="sm-hint">这里保存的配置写入 <code>~/.craftcode/providers.yaml</code>（权限 600），并覆盖 <code>config.yaml</code> 中的 providers。API Key 只写不回显，留空表示保持原值。</div>
          <div class="sm-cols">
            <div class="sm-list" id="provider-list"></div>
            <div class="sm-form" id="provider-form"></div>
          </div>
          <div class="sm-foot" id="settings-status"></div>
        </div>
        <div class="sm-pane" id="sm-pane-permissions" style="display:none">
          <div class="sm-hint">权限规则按 用户级 → 项目级 → 本地自动 合并生效（deny &gt; ask &gt; allow）；「始终允许」会自动追加到本地规则文件，可在这里查看或删除。修改后立即生效，无需重启。</div>
          <div class="sm-cols">
            <div class="sm-list perm-side" id="perm-side"></div>
            <div class="sm-form" id="perm-main"></div>
          </div>
          <div class="sm-foot" id="permissions-status"></div>
        </div>
        <div class="sm-pane" id="sm-pane-mcp" style="display:none">
          <div class="sm-hint">在这里保存的 MCP 服务器写入 <code>~/.craftcode/mcp_servers.yaml</code>（文件存在即覆盖 <code>config.yaml</code> 的 <code>mcp_servers</code>）。保存后立即重连并重新注册工具，无需重启。</div>
          <div class="sm-cols">
            <div class="sm-list" id="mcp-list"></div>
            <div class="sm-form" id="mcp-form"></div>
          </div>
          <div class="sm-foot" id="mcp-status"></div>
        </div>
        <div class="sm-pane" id="sm-pane-data" style="display:none">
          <div class="sm-hint">会话保存在各工作区的 <code>.craftcode/sessions</code>，文件历史备份在 <code>.craftcode/file-history</code>。清理操作不可恢复，当前打开的会话会被跳过。</div>
          <div class="sm-cols">
            <div class="sm-list" id="data-list"></div>
            <div class="sm-form" id="data-form"></div>
          </div>
          <div class="sm-foot" id="data-status"></div>
        </div>
        <div class="sm-pane" id="sm-pane-skills" style="display:none">
          <div class="sm-hint">技能保存在 <code>~/.craftcode/skills</code>（用户级）和 <code>&lt;工作区&gt;/.craftcode/skills</code>（项目级，同名时覆盖用户级）。也可以直接在对话里把 GitHub / skills.sh 链接发给 Agent 让它安装。</div>
          <div class="sm-cols">
            <div class="sm-list" id="skill-list"></div>
            <div class="sm-form" id="skill-form"></div>
          </div>
          <div class="sm-foot" id="skills-status"></div>
        </div>
      </div>
    </div>
  </div>
</div>
<div class="modal-mask" id="mp-mask" style="display:none">
  <div class="mp-box" role="dialog" aria-label="选择模型">
    <div class="mp-head"><span>选择模型</span><button class="mp-close" id="mp-close" type="button" title="关闭">×</button></div>
    <div class="mp-body">
      <div class="mp-hint">以下是模型提供商的可用模型，勾选的模型即为该配置的模型列表；当前模型可在保存后用右下角模型菜单切换。</div>
      <div class="mp-tools"><input id="mp-search" placeholder="搜索模型" autocomplete="off"><span class="mp-toggle" id="mp-toggle">全选</span></div>
      <div class="mp-list" id="mp-list"></div>
    </div>
    <div class="mp-foot"><button class="btn" id="mp-cancel" type="button">取消</button><button class="btn primary" id="mp-ok" type="button">确定</button></div>
  </div>
</div>
<div class="model-menu" id="model-menu"></div>
<div class="mode-menu" id="mode-menu"></div>

<script>
/* ================= 状态 ================= */
let ws=null, pingTimer=null, streaming=false, autoScroll=true;
let connectedOnce=false, sessionId="", cwd="";
let resumeAfterTurn=false;   // 刷新页面时任务仍在跑：先接管当前轮，结束后再整体回放历史
let allCommands=[];
let logFilter="ALL";
const collapsedRuns=new Set();           // 折叠的轮次：key = sessionId + '#' + turn
const MAX_RAW=600;                       // 每个会话最多保留的原始事件条数
const rawBySession=new Map();            // sessionId -> {runs:[{turn,ts,user,events:[]}], open}
const toolEls={};
let workdirs=[];                         // [{path,name}] 已知工作目录（侧栏分组）
let newChat=false;                       // 是否处于「新对话」空白态

const $=id=>document.getElementById(id);
const chatInner=$('chat-inner');
const chat=$('chat');
const diffPanel=$('diff-panel');
const diffState={changes:null, sel:0};   // 变更侧栏当前展示的文件变更集与选中文件
try{ const w=parseInt(localStorage.getItem('cc_diff_w')||'',10); if(w>=300) diffPanel.style.width=w+'px'; }catch(err){}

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
const MODE_ICONS={
  shield:'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/></svg>',
  edit:'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9.2 12.2l1.9 1.9 3.7-3.9"/></svg>',
  eye:'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 12S6 6 12 6s9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"/><circle cx="12" cy="12" r="2.4"/></svg>',
  alert:'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4.5l8.5 14.5h-17z"/><path d="M12 10v4.2"/><circle cx="12" cy="16.8" r=".7" fill="currentColor" stroke="none"/></svg>',
};
const MODE_META={
  default:{label:'默认', desc:'写文件 / 执行命令需确认', icon:'shield'},
  acceptEdits:{label:'接受编辑', desc:'写文件免确认，命令仍需确认', icon:'edit'},
  plan:{label:'计划模式', desc:'只读分析，先出方案', icon:'eye'},
  bypassPermissions:{label:'完全访问', desc:'全部放行，请谨慎使用', icon:'alert'},
};
let modeMenuOpenedAt=0;
function applyState(d){
  if(!d) return;
  sessionId=d.session||''; cwd=d.cwd||'';
  if(d.workdirs) workdirs=d.workdirs;
  if(d.mode){
    const meta=MODE_META[d.mode]||MODE_META.default;
    const lab=$('mode-label'); lab.textContent=meta.label; lab.dataset.mode=d.mode;
    $('mode-ic').innerHTML=MODE_ICONS[meta.icon];
    const btn=$('mode-btn');
    btn.classList.toggle('warn',d.mode==='bypassPermissions');
    btn.title='访问模式：'+meta.label+' — '+meta.desc;
  }
  if(d.providers){ applyProviders(d.providers, d.provider||''); }
  else if(d.model){ $('model-label').textContent=d.model+(d.thinking?' · 思考':''); }
  if(d.pendingPermissions) syncPendingPerms(d.pendingPermissions);
  if(d.sessions){ renderSessions(d.sessions); updateHeaderTitleFromState(d.sessions); }
  if(ncVisible){ const lab=$('nc-chip-label'); if(lab) lab.textContent=groupName(cwd); const chip=$('nc-chip'); if(chip) chip.title=cwd||''; if(ncMenuOpen) renderNcList(); }
}
function setHeaderTitle(t){
  const el=$('chat-title'); if(!el) return;
  const title=(t||'').trim()||'新对话';
  el.textContent=title; el.title=title;
}
function updateHeaderTitleFromState(sessions){
  if(newChat){ setHeaderTitle('新对话'); return; }
  const list=sessions||lastSessions||[];
  const cur=list.find(s=>s.id===sessionId);
  setHeaderTitle(cur&&(cur.messageCount||0)>0?cur.title:'新对话');
}
function renderModeMenu(){
  const menu=$('mode-menu');
  const cur=$('mode-label').dataset.mode||'default';
  let html='';
  Object.keys(MODE_META).forEach(k=>{
    const m=MODE_META[k]; const on=(k===cur);
    html+='<div class="mmode-item'+(on?' on':'')+(k==='bypassPermissions'?' warn':'')+'" data-mode="'+k+'">'+
      '<span class="mmode-ic">'+MODE_ICONS[m.icon]+'</span>'+
      '<span class="mmode-txt"><span class="mmode-name">'+esc(m.label)+'</span><span class="mmode-desc">'+esc(m.desc)+'</span></span>'+
      '<span class="mmode-check">'+(on?'✓':'')+'</span></div>';
  });
  menu.innerHTML=html;
  menu.querySelectorAll('.mmode-item').forEach(el=>{
    el.onclick=(e)=>{
      e.stopPropagation();
      toggleModeMenu(false);
      const mode=el.getAttribute('data-mode');
      if(mode===cur) return;
      if(mode==='bypassPermissions'&&!confirm('完全访问会让 Agent 无需确认即可写文件和执行命令。\n确定要开启吗？')) return;
      send({type:'set_mode',data:{mode}});
    };
  });
}
function toggleModeMenu(force){
  const menu=$('mode-menu'), btn=$('mode-btn');
  const show=(force===undefined)?(menu.style.display!=='block'):!!force;
  if(!show){ menu.style.display='none'; btn.classList.remove('open'); return; }
  modeMenuOpenedAt=Date.now();
  renderModeMenu();
  menu.style.display='block';
  btn.classList.add('open');
  const r=btn.getBoundingClientRect();
  const mw=menu.offsetWidth, mh=menu.offsetHeight;
  let left=r.left; if(left+mw>window.innerWidth-8) left=window.innerWidth-8-mw; if(left<8) left=8;
  let top=r.top-mh-8; if(top<8) top=r.bottom+6;
  menu.style.left=Math.round(left)+'px'; menu.style.top=Math.round(top)+'px';
}
function groupName(wd){
  if(groupAlias[wd]) return groupAlias[wd];
  const hit=(workdirs||[]).find(w=>w.path===wd);
  if(hit) return hit.name;
  return (wd||'').split(/[\\/]/).filter(Boolean).pop()||'默认工作区';
}
function relTime(iso){
  if(!iso) return '';
  const t=new Date(iso).getTime();
  if(isNaN(t)) return '';
  const diff=Date.now()-t;
  if(diff<60000) return '刚刚';
  if(diff<3600000) return Math.floor(diff/60000)+'分钟前';
  if(diff<86400000) return Math.floor(diff/3600000)+'小时前';
  if(diff<30*86400000) return Math.floor(diff/86400000)+'天前';
  if(diff<365*86400000) return Math.floor(diff/(30*86400000))+'个月前';
  return Math.floor(diff/(365*86400000))+'年前';
}
const collapsedGroups=new Set(JSON.parse(localStorage.getItem('cc_groups_collapsed')||'[]'));
const pinnedGroups=new Set(JSON.parse(localStorage.getItem('cc_groups_pinned')||'[]'));
let groupAlias={}; try{groupAlias=JSON.parse(localStorage.getItem('cc_group_alias')||'{}')||{};}catch(e){groupAlias={};}
let lastSessions=[];
function savePinned(){ try{localStorage.setItem('cc_groups_pinned',JSON.stringify(Array.from(pinnedGroups)));}catch(e){} }
function saveAlias(){ try{localStorage.setItem('cc_group_alias',JSON.stringify(groupAlias));}catch(e){} }
function saveCollapsed(){ try{localStorage.setItem('cc_groups_collapsed',JSON.stringify(Array.from(collapsedGroups)));}catch(e){} }
function renderSessions(sessions){
  lastSessions=sessions||[];
  const box=$('sess-list');
  const groups=new Map();
  (workdirs||[]).forEach(w=>groups.set(w.path,{name:w.name,items:[]}));
  (sessions||[]).forEach(s=>{
    if((s.messageCount||0)<=0) return;               // 还没发过消息的空会话不进侧栏
    const wd=s.workdir||cwd||'';
    if(!groups.has(wd)) groups.set(wd,{name:groupName(wd),items:[]});
    groups.get(wd).items.push(s);
  });
  if(!groups.size){ box.innerHTML='<div class="sess-empty">暂无历史会话</div>'; return; }
  let html='';
  const entries=Array.from(groups.entries());
  entries.sort((a,b)=>{ const pa=pinnedGroups.has(a[0])?0:1, pb=pinnedGroups.has(b[0])?0:1; return pa-pb; });
  entries.forEach(([wd,g])=>{
    const items=g.items.slice().sort((a,b)=>String(b.lastActive||'').localeCompare(String(a.lastActive||'')));
    const col=collapsedGroups.has(wd);
    html+='<div class="grp'+(col?' collapsed':'')+'" data-grp="'+esc(wd)+'">'+
      '<div class="grp-head" title="'+esc(wd)+'（点击折叠/展开）">'+
      '<span class="chev">▾</span>'+
      '<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>'+
      '<span class="grp-name">'+esc(g.name)+'</span>'+
      (pinnedGroups.has(wd)?'<span class="grp-pin" title="已置顶">📌</span>':'')+
      '<span class="grp-acts">'+
        '<button class="grp-act" data-act="new" title="新建对话">＋</button>'+
        '<button class="grp-act" data-act="more" title="更多操作">⋯</button>'+
      '</span></div>'+
      '<div class="grp-items">';
    if(!items.length){ html+='<div class="grp-empty">暂无对话</div>'; }
    items.forEach(s=>{
      const title=s.title||'未命名对话';
      const active=s.active?' active':'';
      const rt=relTime(s.lastActive);
      const fullTime=s.lastActive?new Date(s.lastActive).toLocaleString('zh-CN',{hour12:false}):'';
      html+='<div class="sess-item'+active+'" data-id="'+esc(s.id)+'" data-wd="'+esc(wd)+'">'+
        '<span class="st" title="'+esc(title)+' — 双击可重命名">'+esc(title)+'</span>'+
        (rt?'<span class="sess-time" title="'+esc(fullTime)+'">'+esc(rt)+'</span>':'')+
        '<span class="ren" title="重命名" data-ren="'+esc(s.id)+'">✎</span>'+
        '<span class="exp" title="导出 Markdown" data-exp="1">⤓</span>'+
        '<span class="del" title="删除会话" data-del="'+esc(s.id)+'">×</span></div>';
    });
    html+='</div></div>';
  });
  box.innerHTML=html;
  box.querySelectorAll('.grp-head').forEach(el=>el.onclick=()=>{
    const wd=el.parentNode.getAttribute('data-grp');
    if(collapsedGroups.has(wd)) collapsedGroups.delete(wd); else collapsedGroups.add(wd);
    saveCollapsed();
    renderSessions(lastSessions);
  });
  box.querySelectorAll('.grp-act').forEach(btn=>btn.onclick=(e)=>{
    e.stopPropagation();
    const wd=btn.closest('.grp').getAttribute('data-grp');
    const act=btn.getAttribute('data-act');
    if(act==='new'){ startNewChat(wd); }
    else if(act==='more'){ openGroupMenu(btn, wd); }
  });
  box.querySelectorAll('.sess-item').forEach(el=>{
    el.onclick=(e)=>{
      const sid=el.getAttribute('data-id'), wd=el.getAttribute('data-wd');
      if(e.target.getAttribute('data-del')){
        e.stopPropagation();
        if(confirm('删除该会话？此操作不可恢复。')) send({type:'delete_session',data:{id:sid,workdir:wd}});
        return;
      }
      if(e.target.getAttribute('data-ren')){
        e.stopPropagation(); startRename(el); return;
      }
      if(e.target.getAttribute('data-exp')){
        e.stopPropagation(); exportSession(sid, wd); return;
      }
      hideNewChatBar();
      newChat=false;
      send({type:'resume_session',data:{id:sid,workdir:wd}});
    };
    el.ondblclick=(e)=>{ if(e.target.getAttribute('data-del'))return; e.preventDefault(); startRename(el); };
  });
}
function startRename(el){
  const sid=el.getAttribute('data-id'), wd=el.getAttribute('data-wd')||'';
  const st=el.querySelector('.st');
  const old=st.textContent;
  el.innerHTML='<input class="rename-input" value="'+esc(old)+'" maxlength="60"/>';
  const inp=el.querySelector('.rename-input');
  inp.focus(); inp.select();
  const commit=()=>{
    const val=inp.value.trim();
    if(val&&val!==old) send({type:'rename_session',data:{id:sid,title:val,workdir:wd}});
    else send({type:'list_sessions',data:{}});
  };
  inp.onkeydown=(e)=>{
    if(e.key==='Enter'){ e.preventDefault(); commit(); }
    else if(e.key==='Escape'){ e.preventDefault(); send({type:'list_sessions',data:{}}); }
  };
  inp.onblur=()=>{ if(inp.parentNode) commit(); };
}
/* ================= 工作目录分组 ================= */
function closeFloatMenus(){
  const m=$('grp-menu');
  if(m) m.style.display='none';
  const tm=$('turn-menu');
  if(tm) tm.style.display='none';
}
function openGroupMenu(btn, wd){
  let m=$('grp-menu');
  if(!m){ m=document.createElement('div'); m.id='grp-menu'; m.className='float-menu'; document.body.appendChild(m); }
  const pinned=pinnedGroups.has(wd);
  m.innerHTML=
    '<div class="fm-item" data-a="pin">'+(pinned?'取消置顶':'置顶')+'</div>'+
    '<div class="fm-item" data-a="open">打开文件夹</div>'+
    '<div class="fm-item" data-a="rename">编辑分组</div>'+
    '<div class="fm-sep"></div>'+
    '<div class="fm-item danger" data-a="remove">移除分组</div>';
  m.style.display='block';
  const r=btn.getBoundingClientRect();
  const mw=m.offsetWidth, mh=m.offsetHeight;
  let left=r.right-mw; if(left<8) left=8;
  let top=r.bottom+4; if(top+mh>window.innerHeight-8) top=r.top-mh-4;
  m.style.left=left+'px'; m.style.top=top+'px';
  m.querySelectorAll('.fm-item').forEach(el=>el.onclick=(e)=>{
    e.stopPropagation();
    const a=el.getAttribute('data-a');
    closeFloatMenus();
    if(a==='pin'){ if(pinnedGroups.has(wd)) pinnedGroups.delete(wd); else pinnedGroups.add(wd); savePinned(); renderSessions(lastSessions); }
    else if(a==='open'){ send({type:'open_workspace',data:{path:wd}}); }
    else if(a==='rename'){ editGroupName(wd); }
    else if(a==='remove'){ removeGroup(wd); }
  });
}
function editGroupName(wd){
  const cur=groupName(wd);
  const v=prompt('设置分组显示名称（留空恢复为文件夹名）：',cur);
  if(v===null) return;
  const name=v.trim();
  const real=(workdirs||[]).find(w=>w.path===wd);
  if(name && name!==((real&&real.name)||'')) groupAlias[wd]=name; else delete groupAlias[wd];
  saveAlias(); renderSessions(lastSessions);
}
function removeGroup(wd){
  if((workdirs||[]).length<=1){ alert('至少保留一个工作目录分组'); return; }
  if(!confirm('从侧栏移除分组「'+groupName(wd)+'」？\n只从列表里移除，不会删除文件夹和里面的对话文件。')) return;
  send({type:'remove_workspace',data:{path:wd}});
}
function startNewChat(wd, keepBar){
  if(!connected()){addSystem('✖ 后端未连接，请先启动 craftcode --remote',true);return;}
  newChat=true;
  setHeaderTitle('新对话');
  switchTab('chat');
  closeDiffPanel();
  chatInner.innerHTML=''; showEmpty(); renderLog();
  currentAssistant=null; currentStream=''; turnWrap=null; visibleCount=0; streaming=false; updateUI();
  send({type:'new_session',data:wd?{workdir:wd}:{}});
  if(keepBar) showNewChatBar(false); else hideNewChatBar();
}
/* ================= 新对话：输入框上方的工作目录选择（chip + 下拉面板） ================= */
let ncVisible=false, ncMenuOpen=false;
const NC_FOLDER_IC='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>';
function renderNcList(){
  const list=$('nc-list'); if(!list) return;
  const inp=$('nc-search-input');
  const q=(inp?(inp.value||'').trim().toLowerCase():'');
  const items=(workdirs||[]).filter(w=>!q || ((w.name||'')+' '+(w.path||'')).toLowerCase().indexOf(q)>=0);
  let html='';
  items.forEach(w=>{
    const cur=(w.path===cwd);
    html+='<div class="nc-item" data-wd="'+esc(w.path)+'" title="'+esc(w.path)+'">'+NC_FOLDER_IC+
      '<span class="nc-iname">'+esc(w.name||w.path)+'</span>'+
      '<span class="nc-check">'+(cur?'✓':'')+'</span></div>';
  });
  if(!items.length) html='<div class="nc-empty">没有匹配的工作目录</div>';
  list.innerHTML=html;
  list.querySelectorAll('.nc-item[data-wd]').forEach(it=>{
    it.onclick=(e)=>{ e.stopPropagation(); selectNcWorkdir(it.getAttribute('data-wd')); };
  });
}
function setNcMenu(open){
  const bar=$('nc-bar'); if(!bar) return;
  ncMenuOpen=!!open;
  bar.classList.remove('up');
  bar.classList.toggle('open', ncMenuOpen);
  if(ncMenuOpen){
    const inp=$('nc-search-input'); if(inp) inp.value='';
    renderNcList();
    // 靠近窗口底部时改为向上展开，避免菜单被视口截断
    const menu=$('nc-menu');
    if(menu){
      const r=bar.getBoundingClientRect();
      const spaceBelow=window.innerHeight-r.bottom-12;
      const spaceAbove=r.top-12;
      if(menu.offsetHeight>spaceBelow && spaceAbove>spaceBelow) bar.classList.add('up');
    }
    setTimeout(()=>{ try{ $('nc-search-input').focus(); }catch(e){} }, 0);
  }
}
function showNewChatBar(openMenu){
  const bar=$('nc-bar'); if(!bar) return;
  ncVisible=true;
  const lab=$('nc-chip-label'); if(lab) lab.textContent=groupName(cwd);
  const chip=$('nc-chip'); if(chip) chip.title=cwd||'';
  bar.classList.add('show');
  renderNcList();
  setNcMenu(!!openMenu);
}
function hideNewChatBar(){
  ncVisible=false; ncMenuOpen=false;
  const bar=$('nc-bar'); if(bar) bar.classList.remove('show','open');
}
function selectNcWorkdir(wd){
  if(!wd) return;
  setNcMenu(false);
  if(wd===cwd){ showNewChatBar(false); return; }
  startNewChat(wd, true);
}
function pickNewWorkdir(prefill){
  const p=prompt('输入要新建 / 添加的工作目录路径（需已存在）：', prefill||'');
  if(p===null) return;
  const v=p.trim(); if(!v) return;
  setNcMenu(false);
  send({type:'add_workspace',data:{path:v}});
  startNewChat(v, true);
}

/* ================= 事件处理 ================= */
function handle(m){
  if(m.type==='session_new'||m.type==='session_resumed'){ sessionId=(m.data&&m.data.session)||sessionId; }
  rawIncoming(m);
  switch(m.type){
    case 'connected': {
      applyState(m.data);
      const pending=(m.data.pendingPermissions||[]).length>0;
      const cur=(m.data.sessions||[]).find(s=>s.id===sessionId);
      if(m.data.streaming || pending){
        // 页面刷新/重连时任务还在跑（或正等权限确认）：不要立刻 resume（那会中断任务），
        // 先接管当前轮的剩余事件和确认条，等 loop_complete 后再回放完整历史。
        newChat=false; resumeAfterTurn=true;
        if(!chatInner.children.length) showEmpty();
      } else if(cur&&(cur.messageCount||0)>0){
        newChat=false;
        send({type:'resume_session',data:{id:sessionId,workdir:cwd}});
      } else { newChat=true; }
      break;
    }
    case 'state_changed':
      applyState(m.data); break;
    case 'session_list':
      renderSessions(m.data.sessions||[]); break;
    case 'session_new':
      if(!streaming){ newChat=true; resumeAfterTurn=false; setHeaderTitle('新对话'); chatInner.innerHTML=''; showEmpty(); turnWrap=null; currentAssistant=null; currentStream=''; visibleCount=0; closeDiffPanel(); clearApprovalDock(); }
      renderLog();
      trajSel=null; trajDetailKey=null; $('tj-detail').classList.remove('show'); if(trajTabOpen()) renderTraj();
      break;
    case 'session_resumed': {
      newChat=false; resumeAfterTurn=false; hideNewChatBar();
      chatInner.innerHTML=''; turnWrap=null; currentAssistant=null; currentStream=''; visibleCount=0;
      closeDiffPanel(); clearApprovalDock();
      const evs=Array.isArray(m.data.events)?m.data.events:[];
      if(evs.length) restoreRawEvents(m.data.session, evs);
      renderLog();
      trajSel=null; trajDetailKey=null; $('tj-detail').classList.remove('show');
      if(trajTabOpen()) renderTraj();
      // 回放：每轮 = 1 个用户气泡 + 1 个助手回答块；过程步骤/思考/文件卡片从持久化事件流还原
      const runs=collectRuns(evs);
      const hist=m.data.history||[];
      const rounds=[]; let cur=null;
      hist.forEach(h=>{
        if(h.role==='user'){ cur={user:h, asst:[]}; rounds.push(cur); }
        else if(cur){ cur.asst.push(h); }
      });
      let rp=0;
      rounds.forEach(r=>{
        addUser(r.user.content);
        const answer=r.asst.length?r.asst[r.asst.length-1]:null;
        // 事件流可能被截断（只保留最近 N 条），所以按用户消息内容顺序匹配，而不是按序号硬对
        let run=null;
        const ukey=String(r.user.content||'').trim();
        for(let k=rp;k<runs.length;k++){
          if(String(runs[k].user||'').trim()===ukey){ run=runs[k]; rp=k+1; break; }
        }
        const items=(run&&run.items)||[];
        const changes=(run&&run.changes)||[];
        let answerText='', leadThink='', notes=[];
        if(run && run.hasAnswer){
          // 新格式：loop_complete 里已由后端分类好 思考 / 过程说明 / 回答
          answerText=String(run.answer||'');
          leadThink=String(run.thinking||'');
          notes=run.notes||[];
        }else{
          // 旧会话兼容：用清洗后的 history 回答 + 前端启发式拆分
          answerText=answer?String(answer.content||''):'';
          if(answer && answer.reasoning) leadThink=String(answer.reasoning||'');
          if(answerText){
            const sp=splitLeadingReasoning(answerText);
            if(sp.thinking){ leadThink=leadThink?(leadThink+'\n\n'+sp.thinking):sp.thinking; answerText=sp.answer; }
          }
        }
        answerText=answerText.trim();
        if(!answer && !run && !items.length) return;
        turnWrap=null;
        const wrap=assistantRoot();
        if(items.length || leadThink || notes.length || run) mountProcFromItems(wrap, items, run?run.elapsed:0, run?run.cancelled:false, leadThink, notes);
        if(answerText){
          const d=addAssistantSeg();
          updateAssistant(d, answerText, false);
        }
        attachFooter(wrap, {time: (answer&&answer.ts)?hhmm(answer.ts):''});
        changes.forEach(ch=>mountFileCard(wrap, ch));
      });
      updateHeaderTitleFromState(lastSessions);
      addSystem(m.data.forked?'⑂ 已分支到新对话':'已恢复会话'); break;
    }
    case 'session_deleted':
      addSystem('会话已删除'); break;
    case 'title_changed': {
      const item=$('sess-list').querySelector('.sess-item[data-id="'+CSS.escape(m.data.id)+'"]');
      if(item){ const st=item.querySelector('.st'); if(st){ st.textContent=m.data.title; st.title=m.data.title+' — 双击可重命名'; } }
      if(m.data.id===sessionId) setHeaderTitle(m.data.title);
      break;
    }
    case 'commands': allCommands=m.data||[]; break;
    case 'providers': applyProviders(m.data.providers||[], m.data.active||''); break;
    case 'provider_result': onProviderResult(m.data||{}); break;
    case 'permissions': applyPermissions(m.data||{}); break;
    case 'permissions_result': onPermissionsResult(m.data||{}); break;
    case 'mcp': applyMcp(m.data||{}); break;
    case 'mcp_result': onMcpResult(m.data||{}); break;
    case 'data_stats': applyDataStats(m.data||{}); break;
    case 'data_result': onDataResult(m.data||{}); break;
    case 'session_export': onSessionExport(m.data||{}); break;
    case 'skills': applySkills(m.data||{}); break;
    case 'skill_detail': onSkillDetail(m.data||{}); break;
    case 'skill_result': onSkillResult(m.data||{}); break;
    case 'system': addSystem(m.data.message); break;
    case 'clear': chatInner.innerHTML=''; turnWrap=null; currentAssistant=null; currentStream=''; visibleCount=0; closeDiffPanel(); clearApprovalDock(); hideNewChatBar(); addSystem('会话已清空'); break;
    case 'replay_user': addUser(m.data.content); break;
    case 'replay_assistant': addAssistant(m.data.content||''); break;
    case 'stream_text': {
      if(!currentAssistant){ currentAssistant=addAssistantSeg(); currentStream=''; }
      currentStream+=m.data.text;
      const parsed=parseThink(currentStream);
      if(parsed.think){
        setThink(turnWrap, parsed.think, parsed.inThink);
      }else if(turnWrap && turnWrap._proc){
        turnWrap._proc.curThinkEl=null;   // 正文开始，后续思考另起一块
      }
      updateAssistantBody(currentAssistant, parsed.body, true);
      break;
    }
    case 'stream_end':
      // 流式文本结束：只去掉光标，不提前定稿——loop_complete 会带着后端分类好的
      // 思考 / 过程说明 / 最终回答统一落定
      if(currentAssistant && currentStream){
        const parsed=parseThink(currentStream);
        if(parsed.think && turnWrap) setThink(turnWrap, parsed.think, false);
        updateAssistantBody(currentAssistant, (parsed.body||'').trim(), false);
      }
      break;
    case 'thinking_text':
      appendThink(turnWrap, m.data.text||'');
      break;
    case 'tool_use': promoteStreamingTextToProcess(); addToolUse(m.data); break;
    case 'tool_result': updateToolResult(m.data); break;
    case 'permission_request': showPermDock(m.data,false); break;
    case 'ask_user': showPermDock(m.data,true); break;
    case 'loop_complete':
      finalizeStreaming(!!m.data.cancelled, m.data);
      if(m.data.cancelled){addSystem('⏹ 任务已停止'); markInterrupted();}
      finishTurn(m.data);
      streaming=false; updateUI(); scroll();
      if(resumeAfterTurn){
        resumeAfterTurn=false;
        send({type:'resume_session',data:{id:sessionId,workdir:cwd}});
      }
      break;
    case 'file_changes': {
      const ch=(m.data&&m.data.changes)||[];
      if(ch.length && turnWrap) mountFileCard(turnWrap, ch);
      break;
    }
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

let visibleCount=0;   // 当前对话区已渲染的可见消息条数（用户/助手各算一条，用于「分支到第 N 条」）
function addUser(text){
  const emp=chatInner.querySelector('.empty'); if(emp) emp.remove();
  const d=document.createElement('div');d.className='turn user';
  d.innerHTML='<div class="bubble">'+esc(text)+'</div>';chatInner.appendChild(d);visibleCount++;scroll();
}
let currentAssistant=null,currentStream='',turnWrap=null;
/* 一轮回答（用户发消息 → loop_complete）共用同一个 CraftCode 容器：
   文字分段 / 工具卡 / 权限卡都挂在里面，只显示一次头像和名字 */
function assistantRoot(){
  if(!turnWrap){
    turnWrap=document.createElement('div');turnWrap.className='turn assistant';
    chatInner.appendChild(turnWrap);
    visibleCount++; turnWrap._upto=visibleCount;
  }
  return turnWrap;
}
function addAssistantSeg(){
  const d=document.createElement('div');d.className='seg';
  d.innerHTML='<div class="answer"></div>';
  assistantRoot().appendChild(d);
  return d;
}
function addAssistant(text, ts){
  turnWrap=null;                       // 回放/恢复历史：每条助手消息各自一块
  const d=addAssistantSeg();
  updateAssistant(d,text||'',false);
  attachFooter(turnWrap, {time: ts?hhmm(ts):''});
  return d;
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
/* 实时流：把 <think>…</think> 拆出来交给过程时间线，回答区只放正文 */
function parseThink(raw){
  const s=(raw||'').replace(/^\s+/,'');
  if(!s.startsWith('<think>')) return {think:'', body:raw||'', inThink:false};
  const rest=s.slice(7);
  const end=rest.indexOf('</think>');
  if(end<0) return {think:rest, body:'', inThink:true};
  return {think:rest.slice(0,end), body:rest.slice(end+8).replace(/^\s+/,''), inThink:false};
}
function updateAssistantBody(el, body, isStreaming){
  const a=el&&el.querySelector('.answer'); if(!a) return;
  a.innerHTML=renderMd(body||'')+(isStreaming?'<span style="color:#bbb">▎</span>':'');
  scroll();
}
const _REASON_EN=/\b(the user|let me|let's|let us|i need|i should|i will|i'll|i have|i can|i think|i want|i'm|wait|actually|hmm|okay|so i|but i|now i|first i|next i)\b/i;
const _REASON_ZH=/(用户想|用户希望|用户要求|用户说|用户问|用户需要|让我先|让我看|让我检查|让我想|让我再|我需要先|我需要确认|我应该|我先看|我先确认|我先检查|我来看看|我来确认|我想想|好的，?用户|好的,?用户)/;
function looksLikeReasoning(para){
  const t=String(para||'').trim();
  if(!t) return false;
  if(/^#{1,6}\s/.test(t)) return false;
  const en=(t.match(/[A-Za-z]/g)||[]).length;
  const zh=(t.match(/[\u4e00-\u9fff]/g)||[]).length;
  if(en>zh*2 && _REASON_EN.test(t)) return true;
  if(zh>=en && _REASON_ZH.test(t)) return true;
  return false;
}
/* 有些模型（非推理通道）会把内部独白直接写进正文开头，例如
   "The user wants ... Let me summarize it in Chinese.\n\n## 项目简介..."。
   把开头这些「元思考」段落拆出来放进过程块，只把后面的正文当回答。 */
function splitLeadingReasoning(text){
  const raw=String(text||'');
  if(!raw.trim()) return {thinking:'', answer:raw};
  const paras=raw.split(/\n{2,}/);
  const lead=[];
  let i=0;
  while(i<paras.length-1 && looksLikeReasoning(paras[i])){ lead.push(paras[i]); i++; }
  if(!lead.length) return {thinking:'', answer:raw};
  return {thinking:lead.join('\n\n'), answer:paras.slice(i).join('\n\n')};
}
function finalizeStreaming(cancelled, data){
  const hasClassified=!!(data && Object.prototype.hasOwnProperty.call(data,'answer'));
  const parsed=parseThink(currentStream||'');
  if(parsed.think && turnWrap) setThink(turnWrap, parsed.think, false);
  const body=(parsed.body||'').trim();
  if(cancelled){
    // 任务被中断：已输出的文字是未完成的中间内容，移进过程块，不当最终回答
    if(body && turnWrap){
      const p=ensureProc(turnWrap);
      if(p && !procHasText(p, body)){ addProcTextEl(p, '思考过程', body); p.count++; updateProcMeta(p); }
    }
    if(currentAssistant){ try{ currentAssistant.remove(); }catch(e){} }
    currentAssistant=null; currentStream='';
    return;
  }
  if(!currentAssistant && !hasClassified) return;
  let answerBody=body;
  if(hasClassified){
    // 后端已按「思考 / 过程说明 / 最终回答」分类，直接采用（实时流与回放一致）
    const p=turnWrap?ensureProc(turnWrap):null;
    const addNote=(txt)=>{
      const t=String(txt||'').trim();
      if(!t || !p || procHasText(p, t)) return;
      addProcTextEl(p, '思考过程', t); p.count++; updateProcMeta(p);
    };
    addNote(data.thinking);
    (Array.isArray(data.processNotes)?data.processNotes:[]).forEach(addNote);
    answerBody=String(data.answer||'').trim();
  }else if(body && turnWrap && turnWrap._proc){
    const sp=splitLeadingReasoning(body);
    if(sp.thinking){
      const p=ensureProc(turnWrap);
      if(p && !procHasText(p, sp.thinking)){ addProcTextEl(p, '思考过程', sp.thinking); p.count++; updateProcMeta(p); }
    }
    answerBody=sp.answer;
  }
  if(answerBody && !currentAssistant) currentAssistant=addAssistantSeg();
  if(currentAssistant){
    if(answerBody) updateAssistantBody(currentAssistant, answerBody, false);
    else { try{ currentAssistant.remove(); }catch(e){} }
  }
  currentAssistant=null; currentStream='';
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
function hhmm(ts){ return new Date(ts).toLocaleTimeString('zh-CN',{hour12:false,hour:'2-digit',minute:'2-digit'}); }
function attachFooter(wrap, opts){
  opts=opts||{};
  const foot=document.createElement('div'); foot.className='turn-foot';
  foot.innerHTML='<button class="tf-btn" data-act="copy" title="复制回答"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="9" y="9" width="11" height="11" rx="2"/><path d="M5 15V6a2 2 0 0 1 2-2h9"/></svg></button>'+
    '<button class="tf-btn" data-act="more" title="更多">⋯</button>'+
    (opts.time?'<span class="tf-time">'+opts.time+'</span>':'')+
    (opts.meta||'');
  wrap.appendChild(foot);
  const copyBtn=foot.querySelector('[data-act="copy"]');
  copyBtn.onclick=(e)=>{ e.stopPropagation(); copyTurn(wrap,copyBtn); };
  foot.querySelector('[data-act="more"]').onclick=(e)=>{ e.stopPropagation(); openTurnMenu(e.currentTarget, wrap); };
  return foot;
}
function fmtDur(sec){
  const s=Number(sec)||0;
  if(s<60) return s.toFixed(1)+'s';
  const m=Math.floor(s/60), r=Math.round(s-m*60);
  return m+'m'+(r?r+'s':'');
}
function fmtDurZh(sec){
  const s=Number(sec)||0;
  if(s<=0) return '';
  if(s<60){
    const v=s<10?(Math.round(s*10)/10):Math.round(s);
    return (v||Math.round(s))+' 秒';
  }
  const m=Math.floor(s/60), r=Math.round(s-m*60);
  return m+' 分'+(r?r+' 秒':'');
}
function ensureProc(wrap){
  if(!wrap) return null;
  if(wrap._proc) return wrap._proc;
  const el=document.createElement('div');
  el.className='proc running open';
  el.innerHTML='<div class="proc-head"><span class="proc-dot"></span><span class="proc-title">执行中…</span><span class="proc-meta"></span><span class="proc-chev">⌃</span></div><div class="proc-body"></div>';
  const first=wrap.querySelector('.seg, .fc-card, .turn-foot');
  if(first) wrap.insertBefore(el, first); else wrap.appendChild(el);
  const p={
    el:el,
    head:el.querySelector('.proc-head'),
    body:el.querySelector('.proc-body'),
    titleEl:el.querySelector('.proc-title'),
    metaEl:el.querySelector('.proc-meta'),
    count:0, touched:false, curThinkEl:null, curThinkText:'', curGroup:null,
  };
  p.head.onclick=()=>{ el.classList.toggle('open'); p.touched=true; };
  wrap._proc=p;
  return p;
}
function updateProcMeta(p){
  if(!p) return;
  p.metaEl.textContent=p.count?('· '+p.count+' 步'):'';
}
function renderThinkEl(p, streaming){
  const d=p&&p.curThinkEl; if(!d) return;
  const t=(p.curThinkText||'').trim();
  const pre=d.querySelector('.pthink-body pre');
  const prev=d.querySelector('.pthink-preview');
  if(pre) pre.textContent=t;
  if(prev) prev.textContent=t.replace(/\s+/g,' ').slice(0,90);
  d.classList.toggle('streaming', !!streaming);
}
function addProcTextEl(p, label, text){
  if(!p) return null;
  p.curGroup=null;
  const d=document.createElement('div');
  d.className='pthink';
  d.innerHTML='<div class="pthink-head"><span class="pthink-ic">✦</span><span class="pthink-label"></span><span class="pthink-preview"></span><span class="pthink-chev">▶</span></div><div class="pthink-body"><pre></pre></div>';
  d.querySelector('.pthink-label').textContent=label||'思考过程';
  d.querySelector('.pthink-preview').textContent=String(text||'').replace(/\s+/g,' ').slice(0,90);
  d.querySelector('.pthink-body pre').textContent=text||'';
  d.querySelector('.pthink-head').onclick=(e)=>{ e.stopPropagation(); d.classList.toggle('open'); };
  p.body.appendChild(d);
  return d;
}
/* 过程块里是否已经有同样内容的文字块（避免实时提升与后端最终分类重复） */
function procHasText(p, text){
  if(!p) return false;
  const t=String(text||'').trim(); if(!t) return false;
  return Array.from(p.body.querySelectorAll('.pthink-body pre')).some(pre=>String(pre.textContent||'').trim()===t);
}
function setThink(wrap, text, streaming){
  const p=ensureProc(wrap); if(!p) return;
  if(!p.curThinkEl){
    p.curThinkEl=addProcTextEl(p, '深度思考', text||'');
    p.count++; updateProcMeta(p);
  }
  p.curThinkText=text||'';
  renderThinkEl(p, streaming);
  scroll();
}
function appendThink(wrap, delta){
  const p=ensureProc(wrap); if(!p) return;
  if(!p.curThinkEl){ p.curThinkText=''; }
  p.curThinkText=(p.curThinkText||'')+(delta||'');
  if(!p.curThinkEl) setThink(wrap, p.curThinkText, true);
  else { renderThinkEl(p, true); scroll(); }
}
function updateProcChev(p){
  if(!p) return;
  const chev=p.el.querySelector('.proc-chev');
  if(chev) chev.style.visibility=p.body.children.length?'':'hidden';
}
function finalizeProc(wrap, data){
  const p=wrap&&wrap._proc; if(!p) return;
  const cancelled=!!(data&&data.cancelled);
  const elapsed=Number((data&&data.elapsed)||0);
  p.el.classList.remove('running');
  p.el.classList.add(cancelled?'halted':'done');
  p.titleEl.textContent=cancelled?'已停止':'已完成';
  const dur=fmtDurZh(elapsed);
  p.metaEl.textContent=dur?('，用时 '+dur):'';
  updateProcChev(p);
  if(!p.touched) p.el.classList.remove('open');
}
function finishTurn(data){
  const wrap=turnWrap; turnWrap=null;
  if(!wrap) return;
  if(!wrap._proc && !(data&&data.cancelled)) ensureProc(wrap);   // 纯聊天轮次也显示「已完成，用时 X 秒」状态头
  finalizeProc(wrap, data);
  const cancelled=!!(data&&data.cancelled);
  const meta=cancelled?'':('<span class="tf-meta">✻ '+(data.totalTurns||0)+' 轮 · '+Number(data.elapsed||0).toFixed(1)+'s</span>');
  attachFooter(wrap, {time:hhmm(Date.now()), meta:meta});
  scroll();
}
function turnText(wrap){
  const out=[];
  wrap.querySelectorAll('.answer').forEach(a=>{
    const c=a.cloneNode(true);
    c.querySelectorAll('.ev').forEach(x=>x.remove());   // 复制时去掉 thinking 折叠块
    const s=(c.innerText||c.textContent||'').trim();
    if(s) out.push(s);
  });
  return out.join('\n\n');
}
function fallbackCopy(text){
  const ta=document.createElement('textarea'); ta.value=text; ta.style.position='fixed'; ta.style.left='-9999px';
  document.body.appendChild(ta); ta.select();
  try{ document.execCommand('copy'); }catch(e){}
  document.body.removeChild(ta);
}
function copyTurn(wrap,btn){
  const text=turnText(wrap);
  const ok=()=>{ btn.classList.add('ok'); btn.title='已复制'; setTimeout(()=>{ btn.classList.remove('ok'); btn.title='复制回答'; },1200); };
  if(navigator.clipboard&&navigator.clipboard.writeText){
    navigator.clipboard.writeText(text).then(ok).catch(()=>{ fallbackCopy(text); ok(); });
  }else{ fallbackCopy(text); ok(); }
}
function openTurnMenu(btn, wrap){
  let m=$('turn-menu');
  if(!m){ m=document.createElement('div'); m.id='turn-menu'; m.className='float-menu'; document.body.appendChild(m); }
  m.innerHTML='<div class="fm-item" data-a="fork">⑂ 分支到新聊天</div>';
  m.style.display='block';
  const r=btn.getBoundingClientRect(), mw=m.offsetWidth, mh=m.offsetHeight;
  let left=r.left; if(left+mw>window.innerWidth-8) left=window.innerWidth-8-mw;
  let top=r.bottom+4; if(top+mh>window.innerHeight-8) top=r.top-mh-4;
  m.style.left=Math.max(8,left)+'px'; m.style.top=Math.max(8,top)+'px';
  const upto=(wrap&&wrap._upto)||0;    // 只分支到这一条回答为止
  m.querySelector('.fm-item').onclick=(e)=>{ e.stopPropagation(); m.style.display='none'; forkChat(upto); };
}
function forkChat(upto){
  if(!connected()){ addSystem('✖ 后端未连接，请先启动 craftcode --remote',true); return; }
  send({type:'fork_session',data: upto?{upto:upto}:{}});
}

/* ================= 已编辑文件卡片 & 变更侧栏 ================= */
function deltaHtml(add,del){
  return '<span class="add">+'+(add||0)+'</span> <span class="del">-'+(del||0)+'</span>';
}
function collectFileChanges(evts){
  const byRound={}; let round=0;
  (evts||[]).forEach(e=>{
    if(!e||typeof e!=='object') return;
    if(e.dir==='out'&&e.type==='user_message'){
      const c=String((e.data&&e.data.content)||'').trim();
      if(!c.startsWith('/')) round++;
      return;
    }
    if(e.type==='file_changes'){
      const ch=(e.data&&e.data.changes)||[];
      if(!ch.length||round<1) return;
      byRound[round]=(byRound[round]||[]).concat(ch);
    }
  });
  return byRound;
}
function mountFileCard(wrap, changes){
  if(!wrap || !Array.isArray(changes) || !changes.length) return null;
  const totalAdd=changes.reduce((n,c)=>n+(c.additions||0),0);
  const totalDel=changes.reduce((n,c)=>n+(c.removals||0),0);
  const card=document.createElement('div');
  card.className='fc-card';
  let rows='';
  changes.forEach((c,i)=>{
    rows+='<div class="fc-row'+(i>=3?' extra':'')+'" data-i="'+i+'">'+
      '<span class="fc-path" title="'+esc(c.absPath||c.path)+'">'+esc(c.path)+'</span>'+
      '<span class="fc-num">'+deltaHtml(c.additions,c.removals)+'</span></div>';
  });
  const hidden=Math.max(0,changes.length-3);
  card.innerHTML=
    '<div class="fc-head">'+
      '<span class="fc-ic"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/></svg></span>'+
      '<div class="fc-title"><div class="fc-name">已编辑 '+changes.length+' 个文件</div><div class="fc-stat">'+deltaHtml(totalAdd,totalDel)+'</div></div>'+
      '<button class="fc-btn" type="button">查看变更</button>'+
    '</div>'+
    '<div class="fc-list">'+rows+'</div>'+
    (hidden>0?'<div class="fc-more"><span class="txt">再显示 '+hidden+' 个文件</span><span class="caret">›</span></div>':'');
  card._changes=changes;
  card.querySelector('.fc-btn').onclick=(e)=>{ e.stopPropagation(); openDiffPanel(changes,0); };
  card.querySelectorAll('.fc-row').forEach(r=>{
    r.onclick=(e)=>{ e.stopPropagation(); openDiffPanel(changes, Number(r.getAttribute('data-i'))||0); };
  });
  const more=card.querySelector('.fc-more');
  if(more){
    more.onclick=(e)=>{
      e.stopPropagation();
      const exp=card.classList.toggle('expanded');
      more.querySelector('.txt').textContent=exp?'收起文件':('再显示 '+hidden+' 个文件');
      more.querySelector('.caret').textContent=exp?'⌄':'›';
    };
  }
  const foot=wrap.querySelector('.turn-foot');
  if(foot) wrap.insertBefore(card, foot); else wrap.appendChild(card);
  scroll();
  return card;
}
function openDiffPanel(changes, sel){
  if(!changes||!changes.length) return;
  diffState.changes=changes;
  diffState.sel=Math.min(Math.max(sel||0,0), changes.length-1);
  diffPanel.classList.add('open');
  layoutDiffPanel();
  renderDiffPanel();
}
/* 窗口较窄时侧栏改为浮层，避免把对话列挤成一条 */
function layoutDiffPanel(){
  const mainEl=document.querySelector('.main');
  if(!mainEl) return;
  const overlay=mainEl.clientWidth<900;
  diffPanel.classList.toggle('overlay', overlay);
  const maxW=diffPanelMaxWidth();
  const cur=parseInt(diffPanel.style.width||'0',10)||diffPanel.getBoundingClientRect().width||460;
  if(cur>maxW) diffPanel.style.width=maxW+'px';
}
function diffPanelMaxWidth(){
  const mainEl=document.querySelector('.main');
  const w=mainEl?mainEl.clientWidth:window.innerWidth;
  const overlay=w<900;
  return Math.max(300, overlay ? w-70 : w-360);
}
window.addEventListener('resize',()=>{ if(diffPanel.classList.contains('open')) layoutDiffPanel(); });
function closeDiffPanel(){
  diffPanel.classList.remove('open');
  diffState.changes=null;
}
function renderDiffPanel(){
  const changes=diffState.changes;
  if(!changes||!changes.length) return;
  const totalAdd=changes.reduce((n,c)=>n+(c.additions||0),0);
  const totalDel=changes.reduce((n,c)=>n+(c.removals||0),0);
  let files='';
  changes.forEach((c,i)=>{
    files+='<div class="dp-frow'+(i===diffState.sel?' sel':'')+'" data-i="'+i+'">'+
      '<span class="fc-path" title="'+esc(c.absPath||c.path)+'">'+esc(c.path)+'</span>'+
      (c.isNew?'<span class="dp-badge">新建</span>':'')+
      '<span class="fc-num">'+deltaHtml(c.additions,c.removals)+'</span></div>';
  });
  const cur=changes[diffState.sel]||changes[0];
  let code='';
  if(cur && Array.isArray(cur.hunks)){
    let prevOldEnd=null;
    cur.hunks.forEach(h=>{
      if(prevOldEnd!==null){
        const gap=(h.oldStart||1)-prevOldEnd-1;
        if(gap>0) code+='<div class="dl-gap">'+gap+' 行未修改</div>';
      }
      let lastOld=null;
      (h.lines||[]).forEach(l=>{
        const tag=l[0], oldNo=l[1], newNo=l[2], txt=(l[3]==null?'':String(l[3]));
        if(oldNo!=null) lastOld=oldNo;
        const cls=tag==='+'?'add':(tag==='-'?'del':'ctx');
        const no=tag==='-'?(oldNo==null?'':oldNo):(newNo!=null?newNo:(oldNo==null?'':oldNo));
        const sign=tag==='+'?'+':(tag==='-'?'-':' ');
        code+='<div class="dl '+cls+'"><span class="dl-no">'+no+'</span><span class="dl-sign">'+sign+'</span><span class="dl-txt">'+esc(txt)+'</span></div>';
      });
      if(lastOld!==null) prevOldEnd=lastOld;
    });
  }
  if(!code) code='<div class="dp-note">没有可显示的差异内容</div>';
  if(cur && cur.truncated) code+='<div class="dp-note">差异内容过长，仅显示前一部分。</div>';
  diffPanel.innerHTML=
    '<div class="dp-resizer" id="dp-resizer" title="拖动调整宽度，双击恢复默认"></div>'+
    '<div class="dp-head"><span class="dp-title">变更</span><span class="dp-stat">'+deltaHtml(totalAdd,totalDel)+'</span><button class="dp-close" type="button" title="收起">×</button></div>'+
    '<div class="dp-files">'+files+'</div>'+
    '<div class="dp-body">'+
      '<div class="dp-fhead"><span class="fc-path">'+esc(cur?cur.path:'')+'</span>'+(cur&&cur.isNew?'<span class="dp-badge">新建文件</span>':'')+'<span class="fc-num">'+(cur?deltaHtml(cur.additions,cur.removals):'')+'</span></div>'+
      '<div class="dp-code">'+code+'</div>'+
    '</div>';
  diffPanel.querySelector('.dp-close').onclick=closeDiffPanel;
  diffPanel.querySelectorAll('.dp-frow').forEach(r=>{
    r.onclick=()=>{ diffState.sel=Number(r.getAttribute('data-i'))||0; renderDiffPanel(); };
  });
  bindDiffResizer();
}
function bindDiffResizer(){
  const rz=$('dp-resizer'); if(!rz) return;
  rz.onmousedown=(e)=>{
    e.preventDefault();
    const startX=e.clientX, startW=diffPanel.getBoundingClientRect().width;
    rz.classList.add('drag');
    document.body.style.userSelect='none'; document.body.style.cursor='col-resize';
    const move=(ev)=>{
      const maxW=diffPanelMaxWidth();
      const w=Math.min(Math.max(startW-(ev.clientX-startX), 300), maxW);
      diffPanel.style.width=w+'px';
    };
    const up=()=>{
      document.removeEventListener('mousemove',move);
      document.removeEventListener('mouseup',up);
      rz.classList.remove('drag');
      document.body.style.userSelect=''; document.body.style.cursor='';
      try{ localStorage.setItem('cc_diff_w', String(Math.round(diffPanel.getBoundingClientRect().width))); }catch(err){}
    };
    document.addEventListener('mousemove',move);
    document.addEventListener('mouseup',up);
  };
  rz.ondblclick=()=>{
    diffPanel.style.width='460px';
    try{ localStorage.setItem('cc_diff_w','460'); }catch(err){}
  };
}

function previewArgs(args){
  if(!args) return '';
  return args.command||args.file_path||args.path||args.pattern||args.query||JSON.stringify(args);
}
const TOOL_IC='<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 7l5 5-5 5"/><path d="M12 17h7"/></svg>';
function toolStepTitle(toolName,args){
  args=args||{};
  const t=toolName||'工具';
  const cut=(s,n)=>String(s||'').replace(/\s+/g,' ').slice(0,n||90);
  if(t==='Bash') return '运行命令 · '+cut(args.description||args.command);
  if(t==='ReadFile') return '读取文件 · '+cut(args.file_path||args.path);
  if(t==='WriteFile') return '写入文件 · '+cut(args.file_path||args.path);
  if(t==='EditFile') return '编辑文件 · '+cut(args.file_path||args.path);
  if(t==='Glob') return '查找文件 · '+cut(args.pattern);
  if(t==='Grep') return '搜索内容 · '+cut(args.pattern);
  if(t==='LoadSkill') return '加载技能 · '+cut(args.name,60);
  if(t==='InstallSkill') return '安装技能 · '+cut(args.name||args.url||args.source,60);
  if(t==='ToolSearch') return '查找工具 · '+cut(args.query,60);
  if(t==='mcp_call') return '调用 MCP · '+cut(args.server?args.server+'__'+(args.tool||''):(args.tool||''),80);
  if(t==='Agent') return '子任务 · '+cut(args.description,80);
  const pv=previewArgs(args);
  return t+(pv?' · '+cut(pv):'');
}
function toolGroupLabel(toolName){
  if(toolName==='Bash') return '执行了命令';
  if(toolName==='ReadFile'||toolName==='Glob'||toolName==='Grep') return '查看与搜索';
  if(toolName==='EditFile'||toolName==='WriteFile') return '编辑文件';
  if(toolName==='LoadSkill'||toolName==='InstallSkill') return '加载技能';
  return '调用工具';
}
function ensureToolGroup(p, toolName){
  if(!p) return;
  const label=toolGroupLabel(toolName);
  if(p.curGroup===label) return;
  p.curGroup=label;
  const g=document.createElement('div');
  g.className='pgroup';
  g.innerHTML='<span class="pgroup-chev">⌃</span><span class="pgroup-label"></span>';
  g.querySelector('.pgroup-label').textContent=label;
  p.body.appendChild(g);
}
function makeToolStepEl(data){
  const args=data.args||{};
  const step=document.createElement('div');
  step.className='pstep';
  step.innerHTML='<div class="pstep-head"><span class="pstep-ic">'+TOOL_IC+'</span><span class="pstep-title"></span>'+
    '<span class="pstep-status p-run">运行中</span><span class="pstep-chev">▶</span></div>'+
    '<div class="pstep-body"><div class="lbl">参数</div><pre class="pstep-args"></pre>'+
    '<div class="lbl">结果</div><pre class="result pstep-result">等待中…</pre></div>';
  const titleEl=step.querySelector('.pstep-title');
  titleEl.textContent=toolStepTitle(data.toolName,args);
  titleEl.title=titleEl.textContent;
  step.querySelector('.pstep-args').textContent=JSON.stringify(args,null,2);
  step.querySelector('.pstep-head').onclick=(e)=>{ e.stopPropagation(); step.classList.toggle('open'); };
  return step;
}
function addToolUse(data){
  const wrap=assistantRoot();
  const p=ensureProc(wrap);
  p.curThinkEl=null; p.curThinkText='';   // 工具调用开启新的行动步骤
  ensureToolGroup(p, data.toolName);
  const step=makeToolStepEl(data);
  p.body.appendChild(step);
  p.count++; updateProcMeta(p);
  if(data.toolId) toolEls[data.toolId]=step;
  scroll();
}
/* 实时流里，模型在调用工具前输出的文字是「思考/说明」，不能留在回答区：
   遇到 tool_use 时把它从回答区移进过程时间线（折叠显示） */
function promoteStreamingTextToProcess(){
  if(!currentAssistant || !turnWrap) return;
  const parsed=parseThink(currentStream);
  if(parsed.think) setThink(turnWrap, parsed.think, false);
  const body=(parsed.body||'').trim();
  if(body){
    const p=ensureProc(turnWrap);
    if(p){
      addProcTextEl(p, '思考过程', body);
      p.count++; updateProcMeta(p);
    }
  }
  try{ currentAssistant.remove(); }catch(e){}
  currentAssistant=null; currentStream='';
}
/* 从持久化事件流还原每一轮的「思考与执行过程」+ 文件变更，按用户消息分轮 */
function collectRuns(evts){
  const runs=[]; let cur=null; let textBuf='', thinkBuf='';
  const flushText=()=>{
    if(cur && textBuf.trim()) cur.items.push({kind:'text', text:textBuf.trim()});
    textBuf='';
  };
  const flushThink=()=>{
    if(cur && thinkBuf.trim()) cur.items.push({kind:'think', text:thinkBuf.trim()});
    thinkBuf='';
  };
  (evts||[]).forEach(e=>{
    if(!e||typeof e!=='object') return;
    if(e.dir==='out' && e.type==='user_message'){
      const c=String((e.data&&e.data.content)||'').trim();
      if(!c.startsWith('/')){
        cur={user:c, items:[], changes:[], elapsed:0, cancelled:false, hasAnswer:false, answer:'', thinking:'', notes:[]};
        runs.push(cur); textBuf=''; thinkBuf='';
      }
      return;
    }
    if(!cur) return;
    switch(e.type){
      case 'stream_text': textBuf+=String((e.data&&e.data.text)||''); break;
      case 'thinking_text': thinkBuf+=String((e.data&&e.data.text)||''); break;
      case 'tool_use': {
        flushText(); flushThink();
        const d=e.data||{};
        cur.items.push({kind:'tool', toolId:d.toolId||'', toolName:d.toolName||'工具', args:d.args||{}, output:null, isError:false, elapsed:0});
        break;
      }
      case 'tool_result': {
        const d=e.data||{};
        const st=cur.items.find(x=>x.kind==='tool' && x.toolId && x.toolId===d.toolId && x.output===null);
        if(st){ st.output=String(d.output||''); st.isError=!!d.isError; st.elapsed=Number(d.elapsed||0); }
        break;
      }
      case 'file_changes': {
        const cs=(e.data&&e.data.changes)||[];
        if(cs.length) cur.changes=cur.changes.concat(cs);
        break;
      }
      case 'loop_complete': {
        const d=e.data||{};
        cur.elapsed=Number(d.elapsed||0);
        cur.cancelled=!!d.cancelled;
        if(Object.prototype.hasOwnProperty.call(d,'answer')){
          cur.hasAnswer=true;
          cur.answer=String(d.answer||'');
          cur.thinking=String(d.thinking||'');
          cur.notes=Array.isArray(d.processNotes)?d.processNotes:[];
        }
        textBuf=''; thinkBuf='';
        break;
      }
    }
  });
  return runs;
}
function mountProcFromItems(wrap, items, elapsed, cancelled, leadThink, notes){
  if(!wrap) return null;
  items=items||[];
  notes=notes||[];
  if(!items.length && !leadThink && !notes.length && !elapsed) return null;
  const p=ensureProc(wrap);
  items.forEach(it=>{
    if(it.kind==='tool'){
      ensureToolGroup(p, it.toolName);
      const step=makeToolStepEl(it);
      const st=step.querySelector('.pstep-status');
      const r=step.querySelector('.result');
      if(it.output===null || it.output===undefined){
        st.className='pstep-status p-err';
        st.textContent='未完成';
        if(r) r.textContent='(没有结果)';
      }else{
        st.className='pstep-status '+(it.isError?'p-err':'p-ok');
        st.textContent=(it.isError?'失败':'成功')+' · '+Number(it.elapsed||0).toFixed(2)+'s';
        let out=String(it.output||''); if(out.length>6000) out=out.slice(0,6000)+'\n… (已截断)';
        if(r) r.textContent=out||'(无输出)';
      }
      p.body.appendChild(step);
      p.count++;
    }else{
      addProcTextEl(p, it.kind==='think'?'深度思考':'思考过程', it.text||'');
      p.count++;
    }
  });
  const addNote=(txt)=>{
    const t=String(txt||'').trim();
    if(!t || procHasText(p, t)) return;
    addProcTextEl(p, '思考过程', t);
    p.count++;
  };
  if(leadThink) addNote(leadThink);
  notes.forEach(addNote);
  p.el.classList.remove('running');
  p.el.classList.add(cancelled?'halted':'done');
  p.titleEl.textContent=cancelled?'已停止':'已完成';
  const dur=fmtDurZh(elapsed);
  p.metaEl.textContent=dur?('，用时 '+dur):'';
  updateProcChev(p);
  p.el.classList.remove('open');
  p.touched=false;
  return p;
}
function updateToolResult(data){
  let d=toolEls[data.toolId];
  if(!d){
    addToolUse({toolId:data.toolId, toolName:data.toolName, args:{}});
    d=toolEls[data.toolId];
  }
  if(!d) return;
  const st=d.querySelector('.pstep-status');
  if(st){
    st.className='pstep-status '+(data.isError?'p-err':'p-ok');
    st.textContent=(data.isError?'失败':'成功')+' · '+(data.elapsed||0).toFixed(2)+'s';
  }
  const r=d.querySelector('.result');
  let out=data.output||''; if(out.length>6000) out=out.slice(0,6000)+'\n… (已截断)';
  if(r) r.textContent=out||'(无输出)';
  scroll();
}
function markInterrupted(){
  chatInner.querySelectorAll('.pstep-status.p-run').forEach(st=>{ st.className='pstep-status p-err'; st.textContent='已中断'; });
  Array.from(approvalDock.children).forEach(el=>{
    if(!el.classList.contains('resolved')) finishPermCard(el.id.replace(/^perm-/,''), 'cancelled');
  });
}
/* ================= 输入框上方：权限确认条 / 提问 ================= */
const approvalDock=$('approval-dock');
const pendingPerms=new Map();
function updateApprovalDock(){ approvalDock.classList.toggle('open', approvalDock.children.length>0); }
function clearApprovalDock(){
  Array.from(approvalDock.children).forEach(el=>el.remove());
  pendingPerms.clear();
  updateApprovalDock();
}
const PERM_LOCK_IC='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>';
const PERM_ASK_IC='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M9.5 9a2.5 2.5 0 1 1 3.6 2.2c-.7.4-1.1 1-1.1 1.8"/><circle cx="12" cy="17" r=".8" fill="currentColor" stroke="none"/></svg>';
function showPermDock(data,isAsk){
  if(!data||!data.id) return;
  if(document.getElementById('perm-'+data.id)) return;
  pendingPerms.set(data.id, {isAsk:!!isAsk, toolName:data.toolName||data.title||''});
  const card=document.createElement('div');
  card.className='ap-card'; card.id='perm-'+data.id;
  if(isAsk){
    const qs=data.questions||[];
    let qhtml='';
    qs.forEach((q,i)=>{
      const opts=(q.options||q.Options||[]);
      const text=q.message||q.question||q.Text||'';
      qhtml+='<div class="ap-q"><div class="ap-q-title">'+esc(text)+'</div><div class="ap-opts">'+
        opts.map(o=>{ const label=(typeof o==='string')?o:(o.label||o.Label||''); return '<button class="ap-opt" type="button" data-q="'+i+'" data-opt="'+esc(label)+'">'+esc(label)+'</button>'; }).join('')+
        '</div></div>';
    });
    card.innerHTML=
      '<div class="ap-ic">'+PERM_ASK_IC+'</div>'+
      '<div class="ap-main"><div class="ap-title"><span>需要你回答</span></div>'+qhtml+'</div>'+
      '<div class="ap-acts"><button class="ap-btn primary" type="button" data-submit="1">提交</button><span class="ap-state"></span></div>';
    card.querySelectorAll('.ap-opt').forEach(btn=>{
      btn.onclick=()=>{
        const qi=btn.getAttribute('data-q');
        card.querySelectorAll('.ap-opt[data-q="'+qi+'"]').forEach(b=>b.classList.remove('picked'));
        btn.classList.add('picked');
      };
    });
    card.querySelector('[data-submit]').onclick=()=>submitAsk(data.id, qs.length, card);
  }else{
    card.innerHTML=
      '<div class="ap-ic">'+PERM_LOCK_IC+'</div>'+
      '<div class="ap-main"><div class="ap-title"><span>需要权限确认</span><span class="ap-tool">'+esc(data.toolName||'工具')+'</span></div>'+
      '<div class="ap-desc">'+esc(data.description||'')+'</div></div>'+
      '<div class="ap-acts">'+
        '<button class="ap-btn primary" type="button" data-resp="allow">允许</button>'+
        '<button class="ap-btn" type="button" data-resp="allowAlways">始终允许</button>'+
        '<button class="ap-btn ghost" type="button" data-resp="deny">拒绝</button>'+
        '<span class="ap-state"></span>'+
      '</div>';
    card.querySelectorAll('.ap-btn[data-resp]').forEach(b=>{
      b.onclick=()=>respondPerm(data.id, b.getAttribute('data-resp'));
    });
  }
  approvalDock.appendChild(card);
  updateApprovalDock();
  autoScroll=true; scroll();
}
function respondPerm(id,response){
  send({type:'permission_response',data:{id,response}});
  finishPermCard(id, response);
}
function finishPermCard(id, response){
  const el=document.getElementById('perm-'+id);
  pendingPerms.delete(id);
  if(!el){ updateApprovalDock(); return; }
  if(el.classList.contains('resolved')) return;
  el.classList.add('resolved');
  if(response==='deny') el.classList.add('deny');
  const st=el.querySelector('.ap-state');
  if(st){
    st.textContent = response==='allow' ? '已允许'
      : (response==='allowAlways' ? '已始终允许（已写入本地规则）'
      : (response==='deny' ? '已拒绝'
      : (response==='cancelled' ? '已取消' : '已提交')));
  }
  setTimeout(()=>{
    if(el.parentNode){ el.parentNode.removeChild(el); updateApprovalDock(); }
  }, 1000);
}
function submitAsk(id, qCount, card){
  const answers={};
  for(let i=0;i<qCount;i++){
    const el=card.querySelector('.ap-opt[data-q="'+i+'"].picked');
    answers['question_'+i]=el?el.getAttribute('data-opt'):'';
  }
  send({type:'ask_user_response',data:{id,answers}});
  finishPermCard(id, 'submitted');
}
function syncPendingPerms(list){
  if(!Array.isArray(list)) return;
  const ids=new Set(list.map(p=>p&&p.id));
  Array.from(approvalDock.children).forEach(el=>{
    const id=el.id.replace(/^perm-/,'');
    if(!ids.has(id) && !el.classList.contains('resolved')){ el.remove(); pendingPerms.delete(id); }
  });
  list.forEach(p=>{ if(p && p.id && !document.getElementById('perm-'+p.id)) showPermDock(p, false); });
  updateApprovalDock();
}
function send(msg){
  if(!(ws&&ws.readyState===WebSocket.OPEN)) return;
  ws.send(JSON.stringify(msg));
  rawOutgoing(msg);
}

/* ================= 原始事件流（按会话隔离 · 按轮次分组） ================= */
const RAW_IGNORE=new Set(['pong','ping','commands','connected','state_changed','session_list','session_new','session_resumed','session_deleted','title_changed','replay_user','replay_assistant','providers','provider_result','permissions','permissions_result','mcp','mcp_result','data_stats','data_result','session_export','skills','skill_detail','skill_result']);
const RAW_SENT=new Set(['user_message','permission_response','ask_user_response','cancel']);
function rawBucket(sid){
  let b=rawBySession.get(sid);
  if(!b){ b={runs:[],open:null}; rawBySession.set(sid,b); }
  return b;
}
function rawRecord(dir,type,data){
  if(!sessionId) return;
  const b=rawBucket(sessionId);
  if(dir==='out'&&type==='user_message'){
    const run={turn:b.runs.length+1,ts:Date.now(),user:(data&&data.content)||'',events:[]};
    b.runs.push(run); b.open=run;
  }
  if(!b.open){
    if(b.runs.length && type!=='user_message'){ b.open=b.runs[b.runs.length-1]; }
    else { b.open={turn:b.runs.length+1,ts:Date.now(),user:'',events:[]}; b.runs.push(b.open); }
  }
  b.open.events.push({t:Date.now(),dir,type,data});
  if(type==='loop_complete'||type==='command_done'){ b.open=null; }
  let total=b.runs.reduce((n,r)=>n+r.events.length,0);
  while(total>MAX_RAW&&b.runs.length>1){ total-=b.runs[0].events.length; b.runs.shift(); }
  if(logTabOpen()) renderLog();
  if(trajTabOpen()) renderTraj();
}
function rawIncoming(m){
  if(!m||RAW_IGNORE.has(m.type)) return;
  rawRecord('in',m.type,m.data);
}
function rawOutgoing(msg){
  if(!msg||!RAW_SENT.has(msg.type)) return;
  rawRecord('out',msg.type,msg.data);
}
function restoreRawEvents(sid, evts){
  if(!sid) return;
  const runs=[]; let open=null;
  evts.forEach(e=>{
    const t0=e.ts||Date.now();
    if(e.dir==='out'&&e.type==='user_message'){
      open={turn:runs.length+1,ts:t0,user:(e.data&&e.data.content)||'',events:[]};
      runs.push(open);
    }
    if(!open){
      if(runs.length && e.type!=='user_message'){ open=runs[runs.length-1]; }
      else { open={turn:runs.length+1,ts:t0,user:'',events:[]}; runs.push(open); }
    }
    open.events.push({t:t0,dir:e.dir==='out'?'out':'in',type:e.type,data:e.data});
    if(e.type==='loop_complete'||e.type==='command_done'){ open=null; }
  });
  rawBySession.set(sid,{runs:runs,open:null});
}
function logTabOpen(){ return $('logview').style.display==='block'; }
function hhmmss(ts){ return new Date(ts).toLocaleTimeString('zh-CN',{hour12:false}); }
function colorOf(t){
  if(t.indexOf('tool')>=0)return '#3a6ea5';if(t.indexOf('permission')>=0||t.indexOf('ask')>=0)return '#b8860b';
  if(t.indexOf('error')>=0)return '#c0392b';if(t.indexOf('loop')>=0||t.indexOf('complete')>=0)return '#2c8a3f';
  if(t.indexOf('thinking')>=0)return '#7a5aa8';return '#8a8a85';
}
const FILTERS=['ALL','user_message','context','stream_text','tool_use','tool_result','permission_request','permission_response','turn_complete','loop_complete','usage','error','system'];
function renderFilters(){
  $('filters').innerHTML=FILTERS.map(f=>'<div class="filter '+(logFilter===f?'active':'')+'" data-f="'+f+'">'+f+'</div>').join('');
  $('filters').querySelectorAll('.filter').forEach(el=>el.onclick=()=>{logFilter=el.getAttribute('data-f');renderFilters();renderLog();});
}
function rawSummary(e){
  const d=e.data||{};
  switch(e.type){
    case 'stream_text': case 'thinking_text': case 'stream_end': return '"'+String(d.text||'').slice(0,90)+'"';
    case 'user_message': return String(d.content||'');
    case 'tool_use': return (d.toolName||'tool')+' '+previewArgs(d.args||{});
    case 'tool_result': return (d.toolName||'tool')+(d.isError?' · 失败':' · 成功')+' · '+String(d.output||'').replace(/\n/g,' ').slice(0,80);
    case 'permission_request': return (d.toolName||'')+' — '+(d.description||'');
    case 'permission_response': return '选择 '+d.response;
    case 'ask_user_response': return JSON.stringify(d.answers||{});
    case 'usage': return '输入 '+(d.inputTokens||0)+' · 输出 '+(d.outputTokens||0);
    case 'turn_complete': return '第 '+d.turn+' 轮结束';
    case 'loop_complete': return '共 '+d.totalTurns+' 轮 · '+Number(d.elapsed||0).toFixed(1)+'s'+(d.cancelled?' · 已取消':'');
    case 'file_changes': {
      const cs=(d.changes||[]);
      return cs.length+' 个文件 · +'+cs.reduce((n,c)=>n+(c.additions||0),0)+' -'+cs.reduce((n,c)=>n+(c.removals||0),0);
    }
    case 'error': return String(d.message||'');
    case 'compact': case 'system': case 'retry': return String(d.message||d.reason||'');
    default: try{return JSON.stringify(d);}catch(err){return String(d);}
  }
}
function groupEvents(evs){
  const out=[];
  evs.forEach(e=>{
    const last=out[out.length-1];
    if(last&&last.group&&last.type===e.type&&(e.type==='stream_text'||e.type==='thinking_text')){
      last.group.push(e);
    }else{
      out.push({t:e.t,dir:e.dir,type:e.type,data:e.data,group:(e.type==='stream_text'||e.type==='thinking_text')?[e]:null});
    }
  });
  return out;
}
function renderLog(){
  const b=rawBySession.get(sessionId);
  const total=b?b.runs.reduce((n,r)=>n+r.events.length,0):0;
  $('log-meta').innerHTML=sessionId
    ? '当前会话 <code>'+esc(sessionId)+'</code> · '+(b?b.runs.length:0)+' 轮 · '+total+' 条事件'
    : '未连接';
  if(!b||!b.runs.length){
    $('logrows').innerHTML='<div class="log-empty">当前会话在本次打开页面后还没有事件。<br>在「对话 / 事件」里发一条消息，这里会按轮次记录收发的原始事件。</div>';
    return;
  }
  let html='';
  b.runs.forEach(run=>{
    const evs=run.events.filter(e=>logFilter==='ALL'||e.type===logFilter);
    if(!evs.length) return;
    const rk=sessionId+'#'+run.turn;
    const col=collapsedRuns.has(rk);
    html+='<div class="run'+(col?' collapsed':'')+'" data-rk="'+esc(rk)+'">'+
      '<div class="run-head"><span class="run-chev">▾</span><span class="run-no">第 '+run.turn+' 轮</span><span class="run-ts">'+hhmmss(run.ts)+'</span>'+(run.user?'<span class="run-user">'+esc(run.user.slice(0,80))+'</span>':'')+'<span class="run-cnt">'+evs.length+' 条</span></div>'+
      '<div class="run-body">';
    groupEvents(evs).forEach(it=>{
      let sum=rawSummary(it), pretty='';
      if(it.group&&it.group.length>1){
        const text=it.group.map(x=>String((x.data&&x.data.text)||'')).join('');
        sum='"'+text.slice(0,90)+'" · 合并 '+it.group.length+' 个分片';
        try{pretty=JSON.stringify(it.group.map(x=>x.data),null,2);}catch(err){pretty=String(text);}
      }else{
        try{pretty=JSON.stringify(it.data,null,2);}catch(err){pretty=String(it.data);}
      }
      const badge=it.group&&it.group.length>1?' ×'+it.group.length:'';
      html+='<div class="logrow"><div class="logrow-main"><span class="ts">'+hhmmss(it.t)+'</span>'+
        '<span class="dir '+it.dir+'">'+(it.dir==='out'?'↑':'↓')+'</span>'+
        '<span class="ty" style="color:'+colorOf(it.type)+'">'+esc(it.type)+badge+'</span>'+
        '<span class="sum">'+esc(sum)+'</span></div><pre class="logjson">'+esc(pretty)+'</pre></div>';
    });
    html+='</div></div>';
  });
  const lv=$('logview');
  const atBottom=lv.scrollHeight-lv.scrollTop-lv.clientHeight<60;
  $('logrows').innerHTML=html;
  $('logrows').querySelectorAll('.logrow').forEach(el=>el.onclick=()=>el.classList.toggle('open'));
  $('logrows').querySelectorAll('.run-head').forEach(el=>el.onclick=()=>{
    const rk=el.parentNode.getAttribute('data-rk');
    if(collapsedRuns.has(rk)) collapsedRuns.delete(rk); else collapsedRuns.add(rk);
    const keep=lv.scrollTop;
    renderLog();
    lv.scrollTop=keep;
  });
  // 只有用户本来就在底部时才跟随新事件滚动；往上翻看历史时不要被拽回底部
  if(logTabOpen()&&atBottom){ lv.scrollTop=lv.scrollHeight; }
}

/* ================= 轨迹视图（时间线 + 结构化行 + 通用详情面板） ================= */
let trajSel=null, trajDetailKey=null, trajTab='overview', trajShowTimeline=true, trajOnlyTools=false, trajQuery='';
function trajTabOpen(){ return $('trajview') && $('trajview').style.display==='flex'; }
function shortJson(v,n){
  let s=''; try{ s=typeof v==='string'?v:JSON.stringify(v); }catch(e){ s=String(v); }
  s=String(s||'').replace(/\s+/g,' ');
  return s.length>(n||90)?s.slice(0,n||90)+'…':s;
}
function trajKindLabel(k){ return k==='user'?'用户':k==='assistant'?'助手':k==='tool'?'工具':k==='context'?'上下文':'系统'; }
function trajRowText(r){
  if(r.kind==='tool') return (r.toolName||'')+' '+shortJson(r.args,300)+' '+(r.result?String(r.result.output||''):'');
  if(r.kind==='assistant') return r.text||'（仅工具调用）';
  return r.text||'';
}
function trajFmtDur(sec){
  const s=Number(sec)||0;
  if(s<1) return Math.round(s*1000)+' 毫秒';
  if(s<60) return (s<10?(Math.round(s*100)/100):(Math.round(s*10)/10))+' 秒';
  const m=Math.floor(s/60), r=Math.round((s-m*60)*10)/10;
  return m+' 分'+(r?r+' 秒':'');
}
function trajFmtTime(ts){
  if(!ts) return '—';
  const d=new Date(ts), p=n=>String(n).padStart(2,'0');
  return d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+' '+p(d.getHours())+':'+p(d.getMinutes())+':'+p(d.getSeconds())+'.'+String(d.getMilliseconds()).padStart(3,'0');
}
/* 把整个会话的原始事件整理成结构化模型：每轮的行 + 时间线分段 + 每轮请求耗时/Token */
function buildTrajModel(){
  const b=rawBySession.get(sessionId);
  const model={runs:[], segs:{input:[],model:[],tool:[]}, tMin:0, tMax:0};
  if(!b||!b.runs.length) return model;
  let prevIn=0, prevOut=0, reqNo=0;
  let tMin=Infinity, tMax=-Infinity;
  const addT=t=>{ if(!t) return; if(t<tMin)tMin=t; if(t>tMax)tMax=t; };
  b.runs.forEach((run,ri)=>{
    const rows=[]; const toolById={}; let toolOrd=0;
    const ts0=Number(run.ts)||0; addT(ts0);
    rows.push({kind:'user', key:ri+':u', text:String(run.user||''), t:ts0});
    let lastBoundary=ts0||Date.now();
    let cur={text:'', t0:null, t1:null, reqStart:lastBoundary, usage:null};
    let activeRow=null;   // 当前这次请求对应的助手行（usage 事件可能出现在 tool_use 之后）
    const newCur=()=>({text:'', t0:null, t1:null, reqStart:lastBoundary, usage:null});
    const takeTokens=(u)=>{
      if(!u) return null;
      const di=Math.max(0,u.in-prevIn), dout=Math.max(0,u.out-prevOut);
      prevIn=Math.max(prevIn,u.in); prevOut=Math.max(prevOut,u.out);
      return {in:di, out:dout};
    };
    const pushAssistant=(text, toolOnly, endTs, extra)=>{
      reqNo++;
      const tok=cur.usage?takeTokens(cur.usage):null;
      cur.usage=null;
      const tEnd=endTs||cur.t1||lastBoundary;
      const firstTok=cur.t0?Math.max(0,(cur.t0-cur.reqStart)/1000):0;
      const row={kind:'assistant', key:ri+':'+rows.length, text:String(text||'').trim(), toolOnly:!!toolOnly,
        reqNo:reqNo, t0:cur.reqStart, t1:tEnd, firstTok:firstTok, tokens:tok};
      if(extra) Object.assign(row, extra);
      rows.push(row);
      activeRow=tok?null:row;
      if(tEnd) addT(tEnd);
    };
    (run.events||[]).forEach(e=>{
      const d=e.data||{};
      const t=Number(e.t)||0;
      switch(e.type){
        case 'stream_text':
          addT(t);
          if(cur.t0===null){ cur.t0=t; activeRow=null; }
          cur.text+=String(d.text||'');
          break;
        case 'stream_end':
          addT(t); if(cur.t1===null) cur.t1=t;
          break;
        case 'usage': {
          const u={in:Number(d.inputTokens||0), out:Number(d.outputTokens||0)};
          if(activeRow){ activeRow.tokens=takeTokens(u); activeRow=null; }
          else { cur.usage=u; }
          break;
        }
        case 'tool_use': {
          addT(t);
          const tEnd=cur.t1||t;
          pushAssistant(cur.text, true, tEnd);
          lastBoundary=tEnd||t;
          const step={toolId:d.toolId||'', toolName:d.toolName||'工具', args:d.args||{}, t:t, result:null, stepNo:++toolOrd, reqNo:reqNo};
          if(step.toolId) toolById[step.toolId]=step;
          rows.push({kind:'tool', key:ri+':'+rows.length, step:step, toolName:step.toolName, args:step.args, t:t});
          cur=newCur();
          break;
        }
        case 'tool_result': {
          const st=toolById[d.toolId];
          if(st){ st.result={output:String(d.output||''), isError:!!d.isError, elapsed:Number(d.elapsed||0), t:t}; addT(t); }
          break;
        }
        case 'context': {
          addT(t);
          rows.push({kind:'context', key:ri+':'+rows.length, text:String(d.text||''), t:t});
          break;
        }
        case 'loop_complete': {
          addT(t);
          const raw=cur.text.trim();
          let ans=raw;
          if(Object.prototype.hasOwnProperty.call(d,'answer')){
            ans=String(d.answer||'').trim();
            if(!ans && raw && !(Array.isArray(d.processNotes)&&d.processNotes.length)) ans=raw;
          }
          if(ans || cur.t0!==null){
            pushAssistant(ans, false, cur.t1||t, {elapsed:Number(d.elapsed||0), cancelled:!!d.cancelled});
          }else{
            reqNo++;
            const tok=takeTokens(cur.usage);
            rows.push({kind:'assistant', key:ri+':'+rows.length, text:'', toolOnly:false, empty:true, reqNo:reqNo, t0:cur.reqStart, t1:t, firstTok:0, tokens:tok, cancelled:!!d.cancelled});
          }
          lastBoundary=t;
          cur=newCur();
          break;
        }
        case 'error': {
          addT(t);
          rows.push({kind:'system', key:ri+':'+rows.length, text:String(d.message||''), t:t});
          break;
        }
      }
    });
    const segs=model.segs;
    if(ts0) segs.input.push({t0:ts0, t1:ts0+20, title:'用户输入', key:null});
    rows.forEach(r=>{
      if(r.kind==='assistant' && r.t0 && r.t1){
        segs.model.push({t0:r.t0, t1:Math.max(r.t1, r.t0+20), key:r.key, title:'模型 · 请求 #'+r.reqNo});
      }else if(r.kind==='tool' && r.step){
        const st=r.step, end=st.result?st.result.t:(st.t+40);
        segs.tool.push({t0:st.t, t1:Math.max(end, st.t+20), key:r.key, title:st.toolName+' · 第 '+(ri+1)+' 轮 · 第 '+st.stepNo+' 步'});
      }
    });
    model.runs.push({ri:ri, no:ri+1, ts:ts0, rows:rows});
  });
  model.tMin=isFinite(tMin)?tMin:0;
  model.tMax=isFinite(tMax)?Math.max(tMax, model.tMin+1):model.tMin+1;
  return model;
}
function findTrajRow(key){
  const model=buildTrajModel();
  for(const run of model.runs){ for(const r of run.rows){ if(r.key===key) return {row:r, run:run}; } }
  return null;
}
function renderTrajTimeline(model){
  const box=$('traj-timeline');
  if(!box) return;
  if(!trajShowTimeline || !model.runs.length){ box.style.display='none'; box.innerHTML=''; return; }
  box.style.display='block';
  const span=Math.max(1, model.tMax-model.tMin);
  const pct=t=>Math.max(0,Math.min(100,(t-model.tMin)/span*100));
  const lane=(cls,name,segs)=>{
    let h='<div class="tl-lane"><span class="tl-name">'+name+'</span><div class="tl-track">';
    segs.forEach(s=>{
      const l=pct(s.t0), w=Math.max(0.4, pct(Math.max(s.t1,s.t0+1))-l);
      h+='<div class="tl-seg tl-'+cls+'" style="left:'+l.toFixed(2)+'%;width:'+w.toFixed(2)+'%" title="'+esc(s.title||'')+'"'+(s.key?' data-tl="'+s.key+'"':'')+'></div>';
    });
    return h+'</div></div>';
  };
  box.innerHTML='<div class="tl-wrap">'+lane('input','输入',model.segs.input)+lane('model','模型',model.segs.model)+lane('tool','工具',model.segs.tool)+'</div>';
  box.querySelectorAll('.tl-seg[data-tl]').forEach(el=>el.onclick=()=>openTrajDetail(el.getAttribute('data-tl')));
}
function renderTraj(){
  const b=rawBySession.get(sessionId);
  const total=b?b.runs.reduce((n,r)=>n+r.events.length,0):0;
  $('traj-meta').innerHTML=sessionId
    ? '当前会话 <code>'+esc(sessionId)+'</code> · '+(b?b.runs.length:0)+' 轮 · '+total+' 条记录'
    : '未连接';
  const model=buildTrajModel();
  renderTrajTimeline(model);
  const list=$('traj-list');
  if(!model.runs.length){
    list.innerHTML='<div class="traj-empty">当前会话还没有轨迹记录。<br>在「对话」里发一条消息，这里会按轮展示用户、上下文、助手与工具调用。</div>';
    $('tj-detail').classList.remove('show'); trajDetailKey=null; trajSel=null;
    return;
  }
  const q=(trajQuery||'').trim().toLowerCase();
  let html='', shown=0;
  model.runs.forEach(run=>{
    let rows=run.rows;
    if(trajOnlyTools) rows=rows.filter(r=>r.kind==='tool'||r.kind==='user');
    if(q) rows=rows.filter(r=>trajRowText(r).toLowerCase().indexOf(q)>=0);
    if(!rows.length) return;
    shown++;
    html+='<div class="tj-turn"><span class="tj-turn-no">第 '+run.no+' 轮</span><span class="tj-turn-ts">'+(run.ts?hhmmss(run.ts):'')+'</span></div>';
    rows.forEach(r=>{
      const sel=trajSel===r.key?' sel':'';
      const tag='<span class="tj-tag '+r.kind+'">'+trajKindLabel(r.kind)+'</span>';
      let body='';
      if(r.kind==='user'){
        body=esc(String(r.text||''));
      }else if(r.kind==='context'){
        const t=String(r.text||'').replace(/\s+/g,' ').trim();
        body=esc(t);
      }else if(r.kind==='assistant'){
        if(r.toolOnly) body=r.text?esc(r.text):'<span class="tj-dim">（仅工具调用）</span>';
        else body=r.text?esc(r.text):'<span class="tj-dim">（无最终回答）</span>';
      }else if(r.kind==='tool'){
        const st=r.step, res=st.result;
        const tail=res?('<span class="tj-arrow">→</span>'+esc(String(res.output||'').replace(/\s+/g,' ').slice(0,80)||'(无输出)')):'<span class="tj-arrow">→</span><span class="tj-dim">未完成</span>';
        body='<code>'+esc(st.toolName)+'</code> '+esc(shortJson(st.args,90))+tail;
      }else{
        body=esc(r.text||'');
      }
      html+='<div class="tj-row'+sel+'" data-tj="'+r.key+'">'+tag+'<span class="tj-body">'+body+'</span></div>';
    });
  });
  if(!shown) html='<div class="traj-empty">没有匹配「'+esc(q)+'」的记录</div>';
  list.innerHTML=html;
  list.querySelectorAll('.tj-row[data-tj]').forEach(el=>el.onclick=()=>openTrajDetail(el.getAttribute('data-tj')));
  if(trajDetailKey) renderTrajDetail();
}
function openTrajDetail(key){
  const found=findTrajRow(key); if(!found) return;
  trajSel=key; trajDetailKey=key; trajTab='overview';
  document.querySelectorAll('#traj-list .tj-row[data-tj]').forEach(el=>el.classList.toggle('sel', el.getAttribute('data-tj')===key));
  renderTrajDetail();
  $('tj-detail').classList.add('show');
}
function trajTabsFor(kind){
  if(kind==='tool') return [['overview','概述'],['args','参数'],['result','结果'],['timing','计时']];
  if(kind==='assistant') return [['overview','概述'],['text','正文'],['timing','计时']];
  return [['overview','概述'],['text','正文']];
}
function trajKv(k,v,mono){ return '<div class="tjd-kv"><span class="tjd-k">'+k+'</span><span class="tjd-v'+(mono?' mono':'')+'">'+v+'</span></div>'; }
function renderTrajDetail(){
  if(!trajDetailKey) return;
  const found=findTrajRow(trajDetailKey); if(!found){ $('tj-detail').classList.remove('show'); return; }
  const r=found.row, run=found.run;
  const tabs=trajTabsFor(r.kind);
  if(!tabs.some(t=>t[0]===trajTab)) trajTab='overview';
  let sub='第 '+run.no+' 轮';
  if(r.kind==='tool' && r.step) sub+=' · 第 '+r.step.stepNo+' 步';
  else if(r.kind==='assistant' && r.reqNo) sub+=' · 请求 #'+r.reqNo;
  else if(r.kind==='context') sub+=' · 上下文';
  const status=r.kind==='tool'?(r.step&&r.step.result?(r.step.result.isError?'失败':'已完成'):'未完成'):(r.cancelled?'已停止':'已完成');
  const fullText=String(r.text||'');
  let body='';
  if(trajTab==='overview'){
    if(r.kind==='tool'){
      const st=r.step; let ap=''; try{ ap=JSON.stringify(st.args||{},null,2); }catch(e){ ap=String(st.args); }
      body=trajKv('来源','助手消息')+trajKv('状态',status)+trajKv('工具','<code>'+esc(st.toolName)+'</code>')+
        trajKv('参数','<pre>'+esc(ap)+'</pre>');
    }else if(r.kind==='assistant'){
      const tok=r.tokens?((r.tokens.in+r.tokens.out)+' tok'):'—';
      const total=Math.max(0,(r.t1-r.t0)/1000);
      const gen=Math.max(0,total-r.firstTok);
      const tput=r.tokens&&gen>0?(r.tokens.out/gen).toFixed(1)+' tok/s':'—';
      const preview=r.text?esc(r.text.slice(0,160)):'<span class="tj-dim">（仅工具调用）</span>';
      body=trajKv('来源','请求 #'+r.reqNo)+trajKv('状态',status)+trajKv('Token',tok)+
        trajKv('预览','<span class="tjd-preview">'+preview+'</span>')+
        '<div class="tjd-sec">请求计时</div>'+
        trajKv('开始时间',trajFmtTime(r.t0))+
        trajKv('总时长',trajFmtDur(total))+
        trajKv('首 token 延迟',trajFmtDur(r.firstTok))+
        trajKv('生成',trajFmtDur(gen))+
        trajKv('吞吐',tput);
    }else{
      const src=r.kind==='user'?'用户':(r.kind==='context'?'上下文':'系统');
      body=trajKv('来源',src)+trajKv('状态',status)+trajKv('时长','0 毫秒')+
        trajKv('预览','<span class="tjd-preview">'+esc(fullText.slice(0,200))+'</span>');
    }
  }else if(trajTab==='text'){
    body='<pre>'+esc(fullText||'（无内容）')+'</pre>';
  }else if(trajTab==='args'){
    let ap=''; try{ ap=JSON.stringify(r.step.args||{},null,2); }catch(e){ ap=String(r.step.args); }
    body='<pre>'+esc(ap)+'</pre>';
  }else if(trajTab==='result'){
    const out=r.step.result?String(r.step.result.output||''):'';
    body='<pre>'+esc(out||(r.step.result?'(无输出)':'(没有结果)'))+'</pre>';
  }else if(trajTab==='timing'){
    if(r.kind==='tool'){
      const st=r.step, res=st.result;
      const elapsed=res?(res.elapsed||Math.max(0,(res.t-st.t)/1000)):0;
      body=trajKv('开始时间',trajFmtTime(st.t))+trajKv('耗时',elapsed?trajFmtDur(elapsed):'—');
    }else{
      const total=Math.max(0,(r.t1-r.t0)/1000);
      const gen=Math.max(0,total-r.firstTok);
      const tput=r.tokens&&gen>0?(r.tokens.out/gen).toFixed(1)+' tok/s':'—';
      body=trajKv('开始时间',trajFmtTime(r.t0))+trajKv('总时长',trajFmtDur(total))+
        trajKv('首 token 延迟',trajFmtDur(r.firstTok))+trajKv('生成',trajFmtDur(gen))+trajKv('吞吐',tput);
    }
  }
  $('tj-detail').innerHTML='<div class="tjd-head"><span class="tjd-tag '+r.kind+'">'+trajKindLabel(r.kind)+'</span><span class="tjd-sub">'+esc(sub)+'</span><button class="tjd-close" type="button" title="关闭">×</button></div>'+
    '<div class="tjd-tabs">'+tabs.map(t=>'<div class="tjd-tab'+(trajTab===t[0]?' on':'')+'" data-tt="'+t[0]+'">'+t[1]+'</div>').join('')+'</div>'+
    '<div class="tjd-body">'+body+'</div>';
  $('tj-detail').querySelector('.tjd-close').onclick=()=>{
    $('tj-detail').classList.remove('show'); trajSel=null; trajDetailKey=null;
    document.querySelectorAll('#traj-list .tj-row.sel').forEach(el=>el.classList.remove('sel'));
  };
  $('tj-detail').querySelectorAll('.tjd-tab').forEach(el=>el.onclick=()=>{ trajTab=el.getAttribute('data-tt'); renderTrajDetail(); });
}

/* ================= 斜杠命令补全菜单 ================= */
const CMD_META={
  help:{i:'?'}, compact:{i:'⇲'}, clear:{i:'⌫'}, plan:{i:'◈'}, session:{i:'☰'},
  mcp:{i:'⇄'}, memory:{i:'✦'}, sandbox:{i:'▣'}, rewind:{i:'↺'}, status:{i:'●'}, skill:{i:'✧'}
};
let cmdMatches=[], cmdMenuIdx=0;
function cmdMeta(name){ return CMD_META[name]||{i:'/'}; }
function cmdMenuOpen(){ const m=$('cmd-menu'); return m&&m.style.display==='block'; }
function closeCmdMenu(){ const m=$('cmd-menu'); if(m) m.style.display='none'; cmdMatches=[]; cmdMenuIdx=0; }
function markCmdSel(){
  const m=$('cmd-menu'); if(!m) return;
  m.querySelectorAll('.cm-item').forEach((el,i)=>el.classList.toggle('on', i===cmdMenuIdx));
  const on=m.querySelector('.cm-item.on'); if(on&&on.scrollIntoView) on.scrollIntoView({block:'nearest'});
}
function applyCmd(i){
  const c=cmdMatches[i]; if(!c) return;
  input.value='/'+c.name+' ';
  closeCmdMenu();
  input.focus(); syncSend();
  input.style.height='auto'; input.style.height=Math.min(input.scrollHeight,140)+'px';
}
function updateCmdMenu(){
  const v=input.value, m=$('cmd-menu');
  // 只有整个输入以 / 开头且还没敲空格时才弹（空格后是参数，不再提示）
  if(!(v.startsWith('/')&&v.indexOf(' ')<0&&v.indexOf('\n')<0)){ closeCmdMenu(); return; }
  const q=v.slice(1).toLowerCase();
  cmdMatches=(allCommands||[]).filter(c=>!q||String(c.name).toLowerCase().startsWith(q));
  if(cmdMenuIdx>=cmdMatches.length) cmdMenuIdx=Math.max(0,cmdMatches.length-1);
  const box=document.querySelector('.box');
  const r=box.getBoundingClientRect();
  m.style.left=r.left+'px'; m.style.width=r.width+'px';
  m.style.bottom=(window.innerHeight-r.top+8)+'px';
  let html='<div class="cm-head"><span>指令 <span class="cm-count">('+cmdMatches.length+')</span></span><span class="cm-hint">↑↓ 选择 · Enter 填入 · Esc 关闭</span></div>';
  if(!cmdMatches.length){ html+='<div class="cm-empty">无匹配命令</div>'; }
  cmdMatches.forEach((c,i)=>{
    const meta=cmdMeta(c.name);
    html+='<div class="cm-item'+(i===cmdMenuIdx?' on':'')+'" data-i="'+i+'">'+
      '<span class="cm-ic">'+meta.i+'</span>'+
      '<span class="cm-name">/'+esc(c.name)+'</span>'+
      '<span class="cm-desc">'+esc(c.description||'')+'</span>'+
      (c.usage?'<span class="cm-usage">'+esc(c.usage)+'</span>':'')+
      '</div>';
  });
  m.innerHTML=html;
  m.style.display='block';
  m.querySelectorAll('.cm-item').forEach(el=>{
    const i=+el.getAttribute('data-i');
    el.onmouseenter=()=>{ cmdMenuIdx=i; markCmdSel(); };
    el.onmousedown=(e)=>{ e.preventDefault(); applyCmd(i); };
  });
}

/* ================= 输入 ================= */
const input=$('input'),sendBtn=$('send'),stopBtn=$('stop');
function syncSend(){
  sendBtn.disabled=input.value.trim()===''||streaming;
  sendBtn.style.display=streaming?'none':'flex';
  stopBtn.style.display=streaming?'flex':'none';
}
input.addEventListener('input',()=>{syncSend();input.style.height='auto';input.style.height=Math.min(input.scrollHeight,140)+'px';updateCmdMenu();});
input.addEventListener('keydown',e=>{
  if(cmdMenuOpen()){
    if(e.key==='ArrowDown'){ e.preventDefault(); if(cmdMatches.length){ cmdMenuIdx=(cmdMenuIdx+1)%cmdMatches.length; markCmdSel(); } return; }
    if(e.key==='ArrowUp'){ e.preventDefault(); if(cmdMatches.length){ cmdMenuIdx=(cmdMenuIdx-1+cmdMatches.length)%cmdMatches.length; markCmdSel(); } return; }
    if(e.key==='Tab'||(e.key==='Enter'&&!e.shiftKey)){ e.preventDefault(); if(cmdMatches.length) applyCmd(cmdMenuIdx); else closeCmdMenu(); return; }
    if(e.key==='Escape'){ e.preventDefault(); closeCmdMenu(); return; }
  }
  if(e.key==='Enter'&&!e.shiftKey){e.preventDefault();
    if(!connected()){addSystem('✖ 后端未连接，请先启动 craftcode --remote',true);return;}
    const t=input.value.trim();if(!t||streaming)return;
    newChat=false; turnWrap=null; autoScroll=true; hideNewChatBar();
    addUser(t);send({type:'user_message',data:{content:t}});
    input.value='';input.style.height='auto';streaming=true;syncSend(); closeCmdMenu();
  }
});
window.addEventListener('resize',()=>{ if(cmdMenuOpen()) updateCmdMenu(); });
function connected(){return ws&&ws.readyState===WebSocket.OPEN;}
sendBtn.onclick=()=>{ if(!connected()){addSystem('✖ 后端未连接，请先启动 craftcode --remote',true);return;} const t=input.value.trim();if(!t||streaming)return; newChat=false; turnWrap=null; autoScroll=true; hideNewChatBar(); addUser(t);send({type:'user_message',data:{content:t}});input.value='';input.style.height='auto';streaming=true;syncSend(); closeCmdMenu(); };
stopBtn.onclick=()=>{
  if(!streaming)return;
  send({type:'cancel',data:{}});
  addSystem('⏹ 已发送停止信号，正在中断当前任务…');
  finalizeStreaming(true);
  streaming=false; updateUI();
};
function updateUI(){syncSend();}

/* tabs */
function switchTab(name){
  document.querySelectorAll('.tab').forEach(x=>x.classList.toggle('active', x.getAttribute('data-tab')===name));
  const isChat=name==='chat';
  $('chat').style.display=isChat?'block':'none';
  $('logview').style.display=name==='log'?'block':'none';
  $('trajview').style.display=name==='traj'?'flex':'none';
  document.querySelector('.composer-wrap').style.display=isChat?'block':'none';
  if(name==='log') renderLog();
  if(name==='traj') renderTraj();
}
document.querySelectorAll('.tab').forEach(t=>t.onclick=()=>switchTab(t.getAttribute('data-tab')));
$('nav-new').onclick=(e)=>{ e.stopPropagation(); if(!connected()){ addSystem('✖ 后端未连接，请先启动 craftcode --remote', true); return; } startNewChat(cwd, true); setNcMenu(true); };
$('nc-chip').onclick=(e)=>{ e.stopPropagation(); if(!ncVisible) return; setNcMenu(!ncMenuOpen); };
$('nc-search-input').oninput=renderNcList;
$('nc-search-input').onkeydown=(e)=>{
  if(e.key!=='Enter') return;
  e.preventDefault();
  const v=($('nc-search-input').value||'').trim();
  if(!v) return;
  const exact=(workdirs||[]).find(w=>w.name===v||w.path===v);
  if(exact){ selectNcWorkdir(exact.path); return; }
  const first=$('nc-list').querySelector('.nc-item[data-wd]');
  if(first){ selectNcWorkdir(first.getAttribute('data-wd')); return; }
  if(v.indexOf('\\')>=0||v.indexOf('/')>=0) pickNewWorkdir(v);
};
$('nc-add').onclick=(e)=>{ e.stopPropagation(); pickNewWorkdir(); };
document.addEventListener('click',(e)=>{
  if(ncVisible && ncMenuOpen && e.target && e.target.closest && !e.target.closest('#nc-bar')) setNcMenu(false);
  closeFloatMenus(); closeCmdMenu(); toggleModelMenu(false); toggleModeMenu(false);
});
$('mode-btn').onclick=(e)=>{
  e.stopPropagation();
  // 打开后极短时间内的重复 click（双击 / 合成事件）不再当成「再次点击关闭」
  if(Date.now()-modeMenuOpenedAt<350 && $('mode-menu').style.display==='block') return;
  toggleModeMenu();
};
/* 侧栏宽度可拖动（最小 180，最大 420，双击恢复默认 236） */
const SIDEBAR_MIN=180, SIDEBAR_MAX=420, SIDEBAR_DEFAULT=236;
const sidebarEl=$('sidebar');
function sidebarMaxWidth(){ return Math.max(SIDEBAR_MIN, Math.min(SIDEBAR_MAX, window.innerWidth-440)); }
function applySidebarWidth(w){
  const width=Math.min(Math.max(Math.round(w),SIDEBAR_MIN),sidebarMaxWidth());
  sidebarEl.style.width=width+'px'; sidebarEl.style.flexBasis=width+'px';
  return width;
}
try{ const sw=parseInt(localStorage.getItem('cc_sidebar_w')||'',10); if(sw>=SIDEBAR_MIN) applySidebarWidth(sw); }catch(e){}
(function bindSideResizer(){
  const rz=$('side-resizer'); if(!rz) return;
  rz.onmousedown=(e)=>{
    e.preventDefault();
    const startX=e.clientX, startW=sidebarEl.getBoundingClientRect().width;
    rz.classList.add('drag');
    document.body.style.userSelect='none'; document.body.style.cursor='col-resize';
    const move=(ev)=>{ applySidebarWidth(startW+(ev.clientX-startX)); };
    const up=()=>{
      document.removeEventListener('mousemove',move);
      document.removeEventListener('mouseup',up);
      rz.classList.remove('drag');
      document.body.style.userSelect=''; document.body.style.cursor='';
      try{ localStorage.setItem('cc_sidebar_w', String(Math.round(sidebarEl.getBoundingClientRect().width))); }catch(err){}
    };
    document.addEventListener('mousemove',move);
    document.addEventListener('mouseup',up);
  };
  rz.ondblclick=()=>{ applySidebarWidth(SIDEBAR_DEFAULT); try{ localStorage.removeItem('cc_sidebar_w'); }catch(err){} };
})();
window.addEventListener('resize',()=>{ if(sidebarEl.style.width) applySidebarWidth(sidebarEl.getBoundingClientRect().width); });
const LOGO_URI='data:image/webp;base64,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';
function showEmpty(){
  chatInner.innerHTML='<div class="empty">'+
    '<img class="logo-img" src="'+LOGO_URI+'" alt="CraftCode" draggable="false">'+
    '<h1>今天想构建什么？</h1>'+
    '<div class="sub">描述你的任务，CraftCode 会阅读代码、修改文件并执行命令</div>'+
    '<div class="empty-hint">输入 <kbd>/</kbd> 查看可用命令</div></div>';
}
/* ================= 模型与 API（模型切换菜单 + 设置弹窗） ================= */
let providers=[], activeProvider='', settingsOpen=false, settingsEditing=null, settingsPending=null, settingsSeq=0, modelMenuOpenedAt=0;
let formModels=[];   // 设置表单里当前配置勾选的模型列表（未保存前的编辑态）
let modelPicker={all:[], sel:new Set(), filter:''};   // 「选择模型」弹窗状态

function applyProviders(list, activeName){
  if(Array.isArray(list)) providers=list;
  if(activeName) activeProvider=activeName;
  const cur=providers.find(p=>p.name===activeProvider)||providers.find(p=>p.active)||providers[0];
  if(cur){
    $('model-label').textContent=cur.model+(cur.thinking?' · 思考':'');
    $('model-label').title='当前模型：'+cur.name+' · '+cur.model+'（点击切换模型 / 管理 API）';
  }
  if(settingsOpen){
    renderProviderList();
    const act=$('pf-activate');
    if(act && settingsEditing){
      const p=providers.find(x=>x.name===settingsEditing);
      if(p) act.disabled=!!(p.active||p.name===activeProvider);
    }
  }
  if($('model-menu').style.display==='block') renderModelMenu();
}

function renderModelMenu(){
  const m=$('model-menu');
  let html='<div class="mm-title">切换模型</div>';
  if(!providers.length) html+='<div class="mm-title">暂无配置</div>';
  const curP=providers.find(p=>p.name===activeProvider)||providers.find(p=>p.active)||providers[0];
  providers.forEach(p=>{
    const actP=!!curP && curP.name===p.name;
    const list=(p.models&&p.models.length)?p.models:[p.model];
    html+='<div class="mm-group"><div class="mm-gname"><span>'+esc(p.name)+'</span><span class="mm-gproto">'+esc(p.protocol)+'</span>'+(p.hasKey?'':'<span class="mm-nokey">未配置 Key</span>')+'</div>';
    list.forEach(mdl=>{
      const cur=actP && mdl===p.model;
      html+='<div class="mm-item" data-name="'+esc(p.name)+'" data-model="'+esc(mdl)+'">'+
        '<span class="mm-check">'+(cur?'✓':'')+'</span>'+
        '<div class="mm-main"><div class="mm-name">'+esc(mdl)+'</div></div></div>';
    });
    html+='</div>';
  });
  html+='<div class="mm-sep"></div><div class="mm-item manage" id="mm-manage"><span>⚙</span><span>管理模型与 API…</span></div>';
  m.innerHTML=html;
  m.querySelectorAll('.mm-item[data-name]').forEach(el=>{
    el.onclick=(e)=>{
      e.stopPropagation();
      toggleModelMenu(false);
      const n=el.getAttribute('data-name'), mdl=el.getAttribute('data-model')||'';
      const same=(curP && curP.name===n && curP.model===mdl);
      if(!same) send({type:'set_provider',data: mdl?{name:n, model:mdl}:{name:n}});
    };
  });
  const mg=$('mm-manage'); if(mg) mg.onclick=(e)=>{ e.stopPropagation(); toggleModelMenu(false); openSettings(); };
}
function toggleModelMenu(force){
  const m=$('model-menu');
  const show=(force===undefined)? (m.style.display!=='block') : !!force;
  if(!show){ m.style.display='none'; return; }
  modelMenuOpenedAt=Date.now();
  renderModelMenu();
  m.style.display='block';
  const r=$('model-label').getBoundingClientRect();
  const mw=m.offsetWidth, mh=m.offsetHeight;
  let left=r.right-mw; if(left<8) left=8; if(left+mw>window.innerWidth-8) left=window.innerWidth-8-mw;
  let top=r.top-mh-8; if(top<8) top=r.bottom+6;
  m.style.left=Math.round(left)+'px'; m.style.top=Math.round(top)+'px';
}

function openSettings(){
  settingsOpen=true;
  $('settings-mask').style.display='flex';
  setSettingsStatus('');
  if(!settingsEditing && providers.length){
    const cur=providers.find(p=>p.name===activeProvider)||providers[0];
    settingsEditing=cur?cur.name:null;
  }
  renderProviderList();
  renderProviderForm();
  switchSettingsTab(settingsTab);
  send({type:'list_providers',data:{}});
}
function closeSettings(){ closeModelPicker(); settingsOpen=false; $('settings-mask').style.display='none'; }
function setSettingsStatus(msg, cls){ const el=$('settings-status'); if(!el) return; el.textContent=msg||''; el.className='sm-foot'+(cls?' '+cls:''); }
function setFormMsg(msg, cls){ const el=$('pf-msg'); if(!el) return; el.textContent=msg||''; el.className='pf-msg'+(cls?' '+cls:''); }

function renderProviderList(){
  const box=$('provider-list'); if(!box) return;
  let html='';
  providers.forEach(p=>{
    const act=(p.name===activeProvider)||!!p.active;
    const sel=(settingsEditing===p.name);
    const mcount=(p.models&&p.models.length)?p.models.length:1;
    html+='<div class="pl-row'+(sel?' sel':'')+(act?' active':'')+'" data-name="'+esc(p.name)+'">'+
      '<span class="pl-dot"></span>'+
      '<div class="pl-main"><div class="pl-name">'+esc(p.name)+'<span class="pl-badge">'+esc(p.protocol)+'</span></div>'+
      '<div class="pl-sub">'+esc(p.model)+(mcount>1?' · '+mcount+' 个模型':'')+(p.hasKey?'':' · 未配置 Key')+'</div></div>'+
      (act?'<span class="pl-cur">当前</span>':'')+'</div>';
  });
  html+='<div class="pl-add" id="pl-add">＋ 添加模型配置</div>';
  box.innerHTML=html;
  box.querySelectorAll('.pl-row').forEach(r=>{
    r.onclick=()=>{ settingsEditing=r.getAttribute('data-name'); setSettingsStatus(''); renderProviderList(); renderProviderForm(); };
  });
  const add=box.querySelector('#pl-add');
  if(add) add.onclick=()=>{ settingsEditing=null; setSettingsStatus(''); renderProviderList(); renderProviderForm(); };
}

function renderProviderForm(){
  const box=$('provider-form'); if(!box) return;
  let p=null;
  if(settingsEditing){ p=providers.find(x=>x.name===settingsEditing)||null; if(!p) settingsEditing=null; }
  const isNew=!p;
  const proto=p?p.protocol:'openai-compat';
  formModels = p ? ((p.models&&p.models.length)?p.models.slice():[p.model]) : [];
  const keyHint=p
    ? (p.keyHint?('当前：'+p.keyHint+'。留空表示不修改已保存的 Key'):'尚未配置 Key；留空则读取协议默认环境变量')
    : '留空则读取协议默认环境变量（anthropic → ANTHROPIC_API_KEY，openai / openai-compat → OPENAI_API_KEY）';
  box.innerHTML=
    '<div class="pf-title">'+(isNew?'新增模型配置':'编辑：'+esc(p.name))+'</div>'+
    '<label class="pf-row"><span>名称</span><input id="pf-name" value="'+esc(p?p.name:'')+'" placeholder="例如 deepseek-flash" autocomplete="off"></label>'+
    '<label class="pf-row"><span>协议</span><select id="pf-protocol">'+
      '<option value="openai-compat">openai-compat（OpenAI 兼容 Chat Completions）</option>'+
      '<option value="openai">openai（OpenAI Responses API）</option>'+
      '<option value="anthropic">anthropic（Claude / Messages API）</option>'+
    '</select></label>'+
    '<label class="pf-row"><span>Base URL</span><input id="pf-base" value="'+esc(p?p.baseUrl:'')+'" placeholder="例如 https://api.deepseek.com/v1" autocomplete="off"></label>'+
    '<label class="pf-row"><span>API Key</span><input id="pf-key" type="password" value="" placeholder="'+(p&&p.hasKey?'••••••••（留空不修改）':'sk-...')+'" autocomplete="new-password"></label>'+
    '<div class="pf-keyhint">'+esc(keyHint)+'</div>'+
    '<label class="pf-row"><span>模型</span><input id="pf-model" value="'+esc(p?p.model:'')+'" placeholder="例如 deepseek-chat" autocomplete="off"><button class="btn pf-fetch" id="pf-fetch" type="button" title="从该 API 拉取可用模型列表">获取可用模型</button></label>'+
    '<div class="pf-chips" id="pf-chips"></div>'+
    '<div class="pf-grid2">'+
      '<label class="pf-row"><span>上下文窗口</span><input id="pf-ctx" type="number" min="0" value="'+(p&&p.contextWindow?p.contextWindow:'')+'" placeholder="自动"></label>'+
      '<label class="pf-row"><span>最大输出</span><input id="pf-maxout" type="number" min="0" value="'+(p&&p.maxOutputTokens?p.maxOutputTokens:'')+'" placeholder="自动"></label>'+
    '</div>'+
    '<label class="pf-check"><input type="checkbox" id="pf-thinking"'+(p&&p.thinking?' checked':'')+'> 开启思考模式（thinking）</label>'+
    '<div class="pf-actions">'+
      '<button class="btn" id="pf-test" type="button">测试连接</button>'+
      '<button class="btn primary" id="pf-save" type="button">保存</button>'+
      (p?'<button class="btn" id="pf-activate" type="button"'+(p.active||p.name===activeProvider?' disabled':'')+'>设为当前</button>':'')+
      (p?'<button class="btn danger" id="pf-del" type="button">删除</button>':'')+
    '</div>'+
    '<div class="pf-msg" id="pf-msg"></div>';
  $('pf-protocol').value=proto;
  $('pf-test').onclick=testProviderForm;
  $('pf-save').onclick=saveProviderForm;
  $('pf-fetch').onclick=fetchModelsForm;
  $('pf-model').oninput=()=>{ if(formModels.length) renderFormChips(); };
  renderFormChips();
  const act=$('pf-activate');
  if(act) act.onclick=()=>{ send({type:'set_provider',data:{name:settingsEditing}}); setFormMsg('已切换为当前模型','ok'); };
  const del=$('pf-del');
  if(del) del.onclick=()=>deleteProvider(settingsEditing);
}

function gatherProviderForm(){
  const p=settingsEditing?(providers.find(x=>x.name===settingsEditing)||null):null;
  return {
    originalName: p?p.name:'',
    name: ($('pf-name').value||'').trim(),
    protocol: $('pf-protocol').value,
    baseUrl: ($('pf-base').value||'').trim(),
    apiKey: $('pf-key').value||'',
    model: ($('pf-model').value||'').trim(),
    contextWindow: parseInt($('pf-ctx').value||'0',10)||0,
    maxOutputTokens: parseInt($('pf-maxout').value||'0',10)||0,
    thinking: !!$('pf-thinking').checked,
    models: formModels.slice(),
  };
}
function renderFormChips(){
  const box=$('pf-chips'); if(!box) return;
  if(!formModels.length){ box.innerHTML=''; return; }
  const cur=($('pf-model')?($('pf-model').value||'').trim():'');
  box.innerHTML=formModels.map(m=>'<span class="pf-chip'+(m===cur?' cur':'')+'" data-m="'+esc(m)+'" title="点击设为当前模型">'+esc(m)+'<b data-x="1" title="移除">×</b></span>').join('');
  box.querySelectorAll('.pf-chip').forEach(ch=>{
    const m=ch.getAttribute('data-m');
    ch.onclick=(e)=>{
      if(e.target && e.target.hasAttribute && e.target.hasAttribute('data-x')){
        formModels=formModels.filter(x=>x!==m);
        if(($('pf-model').value||'').trim()===m) $('pf-model').value=formModels[0]||'';
        renderFormChips(); return;
      }
      $('pf-model').value=m; renderFormChips();
    };
  });
}
function fetchModelsForm(){
  const f=gatherProviderForm();
  if(!f.baseUrl){ setFormMsg('请先填好 Base URL','err'); return; }
  const reqId='m'+(++settingsSeq);
  settingsPending={reqId, action:'models'};
  const btn=$('pf-fetch'); if(btn){ btn.disabled=true; btn.textContent='获取中…'; }
  setFormMsg('正在获取可用模型…','');
  send({type:'list_models',data:{reqId, name:f.originalName||f.name, protocol:f.protocol, baseUrl:f.baseUrl, apiKey:f.apiKey}});
}
function restoreFetchBtn(){
  const btn=$('pf-fetch'); if(btn){ btn.disabled=false; btn.textContent='获取可用模型'; }
}
function openModelPicker(models){
  const cur=($('pf-model')?($('pf-model').value||'').trim():'');
  const all=(models||[]).slice();
  formModels.forEach(m=>{ if(all.indexOf(m)<0) all.push(m); });
  if(cur && all.indexOf(cur)<0) all.push(cur);
  const sel=new Set(formModels);
  if(cur) sel.add(cur);
  modelPicker={all:all, sel:sel, filter:''};
  $('mp-search').value='';
  $('mp-mask').style.display='flex';
  renderModelPicker();
  setTimeout(()=>{ try{$('mp-search').focus();}catch(e){} },0);
}
function closeModelPicker(){ $('mp-mask').style.display='none'; }
function pickerVisibleModels(){
  const q=(modelPicker.filter||'').toLowerCase();
  return modelPicker.all.filter(m=>!q||m.toLowerCase().indexOf(q)>=0);
}
function renderModelPicker(){
  const list=pickerVisibleModels();
  const box=$('mp-list');
  box.innerHTML=list.length?list.map(m=>{
    const chk=modelPicker.sel.has(m);
    return '<label class="mp-row"><input type="checkbox" data-m="'+esc(m)+'"'+(chk?' checked':'')+'><span class="mp-name">'+esc(m)+'</span></label>';
  }).join(''):'<div class="mp-empty">没有匹配的模型</div>';
  box.querySelectorAll('input[type=checkbox]').forEach(cb=>{
    cb.onchange=()=>{
      const m=cb.getAttribute('data-m');
      if(cb.checked) modelPicker.sel.add(m); else modelPicker.sel.delete(m);
      updatePickerToggle();
    };
  });
  updatePickerToggle();
}
function updatePickerToggle(){
  const list=pickerVisibleModels();
  const allChecked=list.length>0 && list.every(m=>modelPicker.sel.has(m));
  const tg=$('mp-toggle');
  if(tg){ tg.textContent=allChecked?'取消全选':'全选'; tg._allChecked=allChecked; }
}
function testProviderForm(){
  const f=gatherProviderForm();
  if(!f.baseUrl||!f.model){ setFormMsg('请先填好 Base URL 和模型名','err'); return; }
  const reqId='t'+(++settingsSeq);
  settingsPending={reqId, action:'test'};
  setFormMsg('正在测试连接…','');
  send({type:'test_provider',data:{reqId, name:f.originalName||f.name, protocol:f.protocol, baseUrl:f.baseUrl, model:f.model, apiKey:f.apiKey, thinking:f.thinking}});
}
function saveProviderForm(){
  const f=gatherProviderForm();
  if(!f.name){ setFormMsg('名称不能为空','err'); return; }
  const reqId='s'+(++settingsSeq);
  settingsPending={reqId, action:'save'};
  setFormMsg('正在保存…','');
  send({type:'save_provider',data:Object.assign({reqId}, f)});
}
function deleteProvider(name){
  if(!name) return;
  if(!confirm('删除模型配置「'+name+'」？\n只删除界面保存的配置，不会影响 config.yaml 原文件。')) return;
  const reqId='d'+(++settingsSeq);
  settingsPending={reqId, action:'delete'};
  setSettingsStatus('正在删除…','');
  send({type:'delete_provider',data:{reqId, name}});
}
function onProviderResult(d){
  if(d.action==='test'){
    if(!settingsPending || d.reqId!==settingsPending.reqId) return;
    settingsPending=null;
    setFormMsg((d.ok?'✓ ':'✗ ')+(d.message||'')+(d.ok&&d.latencyMs?('（'+d.latencyMs+' ms）'):''), d.ok?'ok':'err');
    return;
  }
  if(d.action==='models'){
    if(!settingsPending || d.reqId!==settingsPending.reqId) return;
    settingsPending=null;
    restoreFetchBtn();
    if(d.ok){
      setFormMsg('✓ '+(d.message||'已获取模型列表'),'ok');
      openModelPicker(d.models||[]);
    } else {
      setFormMsg('✗ '+(d.message||'获取可用模型失败'),'err');
    }
    return;
  }
  if(d.action==='save'){
    const mine=settingsPending && d.reqId===settingsPending.reqId;
    if(mine) settingsPending=null;
    if(d.ok){
      if(mine){
        settingsEditing=d.name||settingsEditing;
        setSettingsStatus('✓ '+(d.message||'已保存'),'ok');
        renderProviderList(); renderProviderForm();
      }
    } else {
      setSettingsStatus('✗ '+(d.message||'保存失败'),'err');
      setFormMsg('✗ '+(d.message||'保存失败'),'err');
    }
    return;
  }
  if(d.action==='delete'){
    const mine=settingsPending && d.reqId===settingsPending.reqId;
    if(mine) settingsPending=null;
    if(d.ok){
      const cur=providers.find(p=>p.name===activeProvider)||providers[0];
      settingsEditing=cur?cur.name:null;
      setSettingsStatus('✓ '+(d.message||'已删除'),'ok');
      renderProviderList(); renderProviderForm();
    } else {
      setSettingsStatus('✗ '+(d.message||'删除失败'),'err');
    }
    return;
  }
}

/* ================= 设置 · 权限与安全 ================= */
let settingsTab='models', permState=null, permPending=null, permSeq=0;
function switchSettingsTab(tab){
  settingsTab=(tab==='permissions'||tab==='mcp'||tab==='data'||tab==='skills')?tab:'models';
  document.querySelectorAll('.sm-tab').forEach(el=>el.classList.toggle('active', el.getAttribute('data-tab')===settingsTab));
  $('sm-pane-models').style.display=settingsTab==='models'?'flex':'none';
  $('sm-pane-permissions').style.display=settingsTab==='permissions'?'flex':'none';
  $('sm-pane-mcp').style.display=settingsTab==='mcp'?'flex':'none';
  $('sm-pane-data').style.display=settingsTab==='data'?'flex':'none';
  $('sm-pane-skills').style.display=settingsTab==='skills'?'flex':'none';
  const titles={permissions:'权限与安全',mcp:'MCP 服务器',data:'数据管理',skills:'技能'};
  $('sm-head-title').textContent=titles[settingsTab]||'模型与 API';
  if(settingsTab==='permissions'){ setPermStatus(''); send({type:'list_permissions',data:{}}); }
  if(settingsTab==='mcp'){ setMcpStatus(''); send({type:'list_mcp',data:{}}); }
  if(settingsTab==='data'){ setDataStatus(''); send({type:'get_data_stats',data:{}}); }
  if(settingsTab==='skills'){ setSkillsStatus(''); send({type:'list_skills',data:{}}); }
}
function setPermStatus(msg, cls){ const el=$('permissions-status'); if(!el) return; el.textContent=msg||''; el.className='sm-foot'+(cls?' '+cls:''); }
function setPermMsg(msg, cls){ const el=$('perm-msg'); if(!el) return; el.textContent=msg||''; el.className='pf-msg'+(cls?' '+cls:''); el.style.marginLeft='0'; }
function initPermissionsPane(){
  const side=$('perm-side'), main=$('perm-main');
  if(!side||!main) return;
  side.innerHTML=
    '<div class="pg-title">默认访问模式</div>'+
    '<select class="pg-select" id="perm-mode">'+
      '<option value="default">默认（写文件 / 命令需确认）</option>'+
      '<option value="acceptEdits">接受编辑（写文件免确认）</option>'+
      '<option value="plan">计划模式（只读，出方案）</option>'+
      '<option value="bypassPermissions">完全访问（全部放行，慎用）</option>'+
    '</select>'+
    '<div class="pg-note" id="perm-mode-note">保存为启动默认值，并立即应用到当前会话。</div>'+
    '<div class="pg-sep"></div>'+
    '<div class="pg-title">OS 级沙箱</div>'+
    '<label class="pg-check" id="perm-sb-enabled-wrap"><input type="checkbox" id="perm-sb-enabled"> 启用沙箱（限制命令写文件与网络）</label>'+
    '<label class="pg-check" id="perm-sb-auto-wrap"><input type="checkbox" id="perm-sb-auto"> 沙箱开启时自动放行命令</label>'+
    '<label class="pg-check" id="perm-sb-net-wrap"><input type="checkbox" id="perm-sb-net"> 沙箱内允许网络访问</label>'+
    '<div class="pg-note" id="perm-sb-note"></div>';
  main.innerHTML=
    '<div class="pf-title">权限规则</div>'+
    '<div class="pg-rules" id="perm-rules"></div>'+
    '<div class="pf-title" style="margin-top:16px">添加规则</div>'+
    '<div class="pr-grid"><select id="pr-scope"><option value="user">用户级 · ~/.craftcode/permissions.yaml</option><option value="project">项目级 · 工作区 .craftcode/permissions.yaml</option></select></div>'+
    '<div class="pr-grid"><select id="pr-tool">'+['Bash','ReadFile','WriteFile','EditFile','Glob','Grep','mcp_call'].map(t=>'<option value="'+t+'">'+t+'</option>').join('')+'</select>'+
      '<select id="pr-effect"><option value="allow">allow（放行）</option><option value="ask">ask（每次确认）</option><option value="deny">deny（禁止）</option></select></div>'+
    '<div class="pr-grid"><input id="pr-pattern" placeholder="匹配模式，如 git status* 或 *.py" autocomplete="off"><button class="btn primary" id="pr-add" type="button">添加</button></div>'+
    '<div class="pf-msg" id="perm-msg" style="margin-left:0"></div>';
  $('perm-mode').onchange=()=>{
    send({type:'set_permission_default',data:{reqId:'pm'+(++permSeq), mode:$('perm-mode').value}});
  };
  const pushSandbox=()=>{
    send({type:'set_sandbox',data:{reqId:'ps'+(++permSeq), enabled:$('perm-sb-enabled').checked, autoAllow:$('perm-sb-auto').checked, networkEnabled:$('perm-sb-net').checked}});
  };
  ['perm-sb-enabled','perm-sb-auto','perm-sb-net'].forEach(id=>{ $(id).onchange=pushSandbox; });
  $('pr-add').onclick=()=>{
    const tool=$('pr-tool').value, pat=($('pr-pattern').value||'').trim(), effect=$('pr-effect').value;
    if(!pat){ setPermMsg('请填写匹配模式，例如 git status* 或 *.py','err'); return; }
    const reqId='pr'+(++permSeq);
    permPending={reqId, action:'save_rule'};
    send({type:'save_rule',data:{reqId, scope:$('pr-scope').value, rule:tool+'('+pat+')', effect:effect}});
  };
}
function applyPermissions(d){
  permState=d;
  if(!$('perm-mode')) return;
  const def=d.defaultMode||d.mode||'default';
  $('perm-mode').value=def;
  const sb=d.sandbox||{};
  const avail=!!sb.available;
  $('perm-sb-enabled').checked=!!sb.enabled;
  $('perm-sb-auto').checked=!!sb.autoAllow;
  $('perm-sb-net').checked=!!sb.networkEnabled;
  $('perm-sb-enabled').disabled=!avail;
  $('perm-sb-auto').disabled=!avail || !sb.enabled;
  $('perm-sb-net').disabled=!avail || !sb.enabled;
  $('perm-sb-enabled-wrap').classList.toggle('disabled', !avail);
  $('perm-sb-auto-wrap').classList.toggle('disabled', !avail || !sb.enabled);
  $('perm-sb-net-wrap').classList.toggle('disabled', !avail || !sb.enabled);
  const note=$('perm-sb-note');
  if(!avail){ note.textContent=sb.note||'当前系统不支持 OS 级沙箱'; note.className='pg-note warn'; }
  else if(sb.enabled && !sb.autoAllow){ note.textContent='沙箱已启用：Bash 命令在沙箱内执行，但仍按访问模式逐条确认（勾选「自动放行」可免确认）。'; note.className='pg-note'; }
  else if(sb.enabled){ note.textContent='沙箱已启用且自动放行：命令经危险命令检查后直接执行，deny / ask 规则仍然生效。'; note.className='pg-note'; }
  else { note.textContent='沙箱未启用。启用后 Bash 命令会在系统沙箱内执行（仅 Linux / macOS 生效）。'; note.className='pg-note'; }
  const mn=$('perm-mode-note');
  if(mn) mn.textContent='当前会话模式：'+(d.mode||def)+'。修改后保存为默认值并立即生效。';
  renderPermissionRules();
}
function renderPermissionRules(){
  const box=$('perm-rules'); if(!box||!permState) return;
  let html='';
  (permState.rules||[]).forEach(sc=>{
    const label = sc.scope==='user'?'用户级':(sc.scope==='project'?'项目级':'本地自动（「始终允许」写入）');
    html+='<div class="pg-scope"><span>'+label+'</span><code title="'+esc(sc.path)+'">'+esc(sc.path)+'</code></div>';
    if(!sc.rules || !sc.rules.length){ html+='<div class="pg-empty">暂无规则</div>'; }
    (sc.rules||[]).forEach((r,i)=>{
      html+='<div class="pg-rule"><span class="pg-eff '+esc(r.effect)+'">'+esc(r.effect)+'</span><code title="'+esc(r.rule)+'">'+esc(r.rule)+'</code>'+
        '<button class="pg-del" type="button" data-scope="'+esc(sc.scope)+'" data-index="'+i+'" title="删除规则">×</button></div>';
    });
  });
  box.innerHTML=html;
  box.querySelectorAll('.pg-del').forEach(b=>{
    b.onclick=()=>{
      const reqId='pd'+(++permSeq);
      permPending={reqId, action:'delete_rule'};
      send({type:'delete_rule',data:{reqId, scope:b.getAttribute('data-scope'), index:Number(b.getAttribute('data-index'))||0}});
    };
  });
}
function onPermissionsResult(d){
  const msg=(d.ok?'✓ ':'✗ ')+(d.message||'');
  if(d.action==='save_rule'){
    if(d.ok && permPending && permPending.reqId===d.reqId){ const p=$('pr-pattern'); if(p) p.value=''; }
    setPermMsg(msg, d.ok?'ok':'err');
  } else if(d.action==='delete_rule'){
    setPermMsg(msg, d.ok?'ok':'err');
  } else {
    setPermStatus(msg, d.ok?'ok':'err');
  }
  if(permPending && permPending.reqId===d.reqId) permPending=null;
}

/* ================= 设置 · MCP 服务器 ================= */
let mcpState={servers:[], storePath:''}, mcpEditing=null, mcpPending=null, mcpSeq=0;
function setMcpStatus(msg, cls){ const el=$('mcp-status'); if(!el) return; el.textContent=msg||''; el.className='sm-foot'+(cls?' '+cls:''); }
function setMcpMsg(msg, cls){ const el=$('mcp-msg'); if(!el) return; el.textContent=msg||''; el.className='pf-msg'+(cls?' '+cls:''); el.style.marginLeft='0'; }
function applyMcp(d){
  mcpState={servers:Array.isArray(d.servers)?d.servers:[], storePath:d.storePath||''};
  if(!$('mcp-list')) return;
  if(mcpEditing && !mcpState.servers.some(s=>s.name===mcpEditing)) mcpEditing=null;
  renderMcpList();
  if(!$('mcp-name')) renderMcpForm();
}
function renderMcpList(){
  const box=$('mcp-list'); if(!box) return;
  let html='';
  if(!mcpState.servers.length) html+='<div class="sess-empty">暂无 MCP 服务器</div>';
  mcpState.servers.forEach(s=>{
    const sel=(mcpEditing===s.name);
    let sub='', cls='';
    if(s.connected) sub='已连接 · '+s.toolCount+' 个工具';
    else if(s.error){ sub='连接失败：'+s.error; cls='err'; }
    else sub='未连接';
    html+='<div class="pl-row'+(sel?' sel':'')+(s.connected?' active':'')+(cls?' '+cls:'')+'" data-name="'+esc(s.name)+'" title="'+esc(s.error||s.url||s.command||'')+'">'+
      '<span class="pl-dot"></span>'+
      '<div class="pl-main"><div class="pl-name">'+esc(s.name)+'<span class="pl-badge">'+esc(s.type)+'</span></div>'+
      '<div class="pl-sub'+cls+'">'+esc(sub)+'</div></div></div>';
  });
  html+='<div class="pl-add" id="mcp-add">＋ 添加 MCP 服务器</div>';
  box.innerHTML=html;
  box.querySelectorAll('.pl-row').forEach(r=>{ r.onclick=()=>{ mcpEditing=r.getAttribute('data-name'); setMcpStatus(''); renderMcpList(); renderMcpForm(); }; });
  const add=box.querySelector('#mcp-add');
  if(add) add.onclick=()=>{ mcpEditing=null; setMcpStatus(''); renderMcpList(); renderMcpForm(); };
}
function renderMcpForm(){
  const box=$('mcp-form'); if(!box) return;
  let p=null;
  if(mcpEditing){ p=mcpState.servers.find(x=>x.name===mcpEditing)||null; if(!p) mcpEditing=null; }
  const isNew=!p;
  const type=p?p.type:'stdio';
  const argsText=p?(p.args||[]).join('\n'):'';
  const headersText=p?Object.keys(p.headers||{}).map(k=>k+': '+p.headers[k]).join('\n'):'';
  const envText=p?Object.keys(p.env||{}).map(k=>k+'='+p.env[k]).join('\n'):'';
  box.innerHTML=
    '<div class="pf-title">'+(isNew?'添加 MCP 服务器':'编辑：'+esc(p.name))+'</div>'+
    '<label class="pf-row"><span>名称</span><input id="mcp-name" value="'+esc(p?p.name:'')+'" placeholder="例如 filesystem" autocomplete="off"></label>'+
    '<label class="pf-row"><span>类型</span><select id="mcp-type">'+
      '<option value="stdio">stdio（本地命令，npx / uvx / python 等）</option>'+
      '<option value="http">http（远程 Streamable HTTP URL）</option>'+
    '</select></label>'+
    '<div id="mcp-stdio-fields">'+
      '<label class="pf-row"><span>命令</span><input id="mcp-command" value="'+esc(p?p.command:'')+'" placeholder="例如 npx" autocomplete="off"></label>'+
      '<label class="pf-row ta"><span>参数</span><textarea id="mcp-args" placeholder="每行一个参数，例如：&#10;-y&#10;@modelcontextprotocol/server-filesystem&#10;E:\\project_cxy\\craftcode-workspace">'+esc(argsText)+'</textarea></label>'+
    '</div>'+
    '<div id="mcp-http-fields" style="display:none">'+
      '<label class="pf-row"><span>URL</span><input id="mcp-url" value="'+esc(p?p.url:'')+'" placeholder="https://example.com/mcp" autocomplete="off"></label>'+
      '<label class="pf-row ta"><span>请求头</span><textarea id="mcp-headers" placeholder="每行一个 Key: Value，例如：&#10;Authorization: Bearer ${MY_TOKEN}">'+esc(headersText)+'</textarea></label>'+
    '</div>'+
    '<label class="pf-row ta"><span>环境变量</span><textarea id="mcp-env" placeholder="每行一个 KEY=VALUE（可选），支持 ${VAR} 引用系统环境变量">'+esc(envText)+'</textarea></label>'+
    '<div class="pf-actions">'+
      '<button class="btn" id="mcp-test" type="button">测试连接</button>'+
      '<button class="btn primary" id="mcp-save" type="button">保存并重载</button>'+
      (p?'<button class="btn danger" id="mcp-del" type="button">删除</button>':'')+
    '</div>'+
    '<div class="pf-msg" id="mcp-msg" style="margin-left:0"></div>';
  $('mcp-type').value=type;
  const syncType=()=>{
    const t=$('mcp-type').value;
    $('mcp-stdio-fields').style.display=t==='stdio'?'block':'none';
    $('mcp-http-fields').style.display=t==='http'?'block':'none';
  };
  $('mcp-type').onchange=syncType;
  syncType();
  $('mcp-test').onclick=testMcpForm;
  $('mcp-save').onclick=saveMcpForm;
  const del=$('mcp-del'); if(del) del.onclick=()=>deleteMcp(mcpEditing);
}
function parseKeyValues(text, sep){
  const out={};
  (text||'').split(/\r?\n/).forEach(line=>{
    const s=line.trim();
    if(!s) return;
    const i=s.indexOf(sep);
    if(i<=0) return;
    const k=s.slice(0,i).trim(), v=s.slice(i+1).trim();
    if(k) out[k]=v;
  });
  return out;
}
function gatherMcpForm(){
  const p=mcpEditing?(mcpState.servers.find(x=>x.name===mcpEditing)||null):null;
  const type=$('mcp-type').value;
  const args=($('mcp-args')?($('mcp-args').value||''):'').split(/\r?\n/).map(x=>x.trim()).filter(Boolean);
  return {
    originalName: p?p.name:'',
    name: ($('mcp-name').value||'').trim(),
    type: type,
    command: type==='stdio'?($('mcp-command').value||'').trim():'',
    args: type==='stdio'?args:[],
    url: type==='http'?($('mcp-url').value||'').trim():'',
    headers: type==='http'?parseKeyValues($('mcp-headers')?$('mcp-headers').value:'', ':'):{},
    env: parseKeyValues($('mcp-env')?$('mcp-env').value:'', '='),
  };
}
function testMcpForm(){
  const f=gatherMcpForm();
  if(!f.name){ setMcpMsg('请先填写名称','err'); return; }
  const reqId='mt'+(++mcpSeq);
  mcpPending={reqId, action:'test'};
  setMcpMsg('正在连接测试…','');
  send({type:'test_mcp_server',data:Object.assign({reqId}, f)});
}
function saveMcpForm(){
  const f=gatherMcpForm();
  if(!f.name){ setMcpMsg('请先填写名称','err'); return; }
  const reqId='ms'+(++mcpSeq);
  mcpPending={reqId, action:'save'};
  setMcpMsg('正在保存并重载…','');
  send({type:'save_mcp_server',data:Object.assign({reqId}, f)});
}
function deleteMcp(name){
  if(!name) return;
  if(!confirm('删除 MCP 服务器「'+name+'」？\n会立即断开连接并移除它的工具。')) return;
  const reqId='md'+(++mcpSeq);
  mcpPending={reqId, action:'delete'};
  setMcpStatus('正在删除…','');
  send({type:'delete_mcp_server',data:{reqId, name}});
}
function onMcpResult(d){
  if(d.action==='test'){
    if(!mcpPending || d.reqId!==mcpPending.reqId) return;
    mcpPending=null;
    let msg=(d.ok?'✓ ':'✗ ')+(d.message||'')+(d.ok&&d.latencyMs?('（'+d.latencyMs+' ms）'):'');
    if(d.ok && Array.isArray(d.tools) && d.tools.length) msg+='：'+d.tools.join(', ');
    setMcpMsg(msg, d.ok?'ok':'err');
    return;
  }
  const mine=mcpPending && d.reqId===mcpPending.reqId;
  if(mine) mcpPending=null;
  if(d.action==='save'){
    if(d.ok){
      if(mine){
        mcpEditing=d.name||mcpEditing;
        setMcpStatus((d.connected===false?'⚠ ':'✓ ')+(d.message||'已保存'), d.connected===false?'err':'ok');
        renderMcpList(); renderMcpForm();
      }
    } else {
      setMcpStatus('✗ '+(d.message||'保存失败'),'err');
      setMcpMsg('✗ '+(d.message||'保存失败'),'err');
    }
    return;
  }
  if(d.action==='delete'){
    if(d.ok){
      if(mine){
        const cur=mcpState.servers[0]||null;
        mcpEditing=cur?cur.name:null;
        setMcpStatus('✓ '+(d.message||'已删除'),'ok');
        renderMcpList(); renderMcpForm();
      }
    } else {
      setMcpStatus('✗ '+(d.message||'删除失败'),'err');
    }
    return;
  }
}

/* ================= 设置 · 数据管理 / 会话导出 ================= */
let dataState={workspaces:[], currentWorkdir:''}, dataSel=null, dataPending=null, dataSeq=0, exportSeq=0;
function setDataStatus(msg, cls){ const el=$('data-status'); if(!el) return; el.textContent=msg||''; el.className='sm-foot'+(cls?' '+cls:''); }
function setDataMsg(msg, cls){ const el=$('data-msg'); if(!el) return; el.textContent=msg||''; el.className='pf-msg'+(cls?' '+cls:''); el.style.marginLeft='0'; }
function fmtBytes(n){
  n=Number(n)||0;
  if(n<1024) return n+' B';
  if(n<1024*1024) return (n/1024).toFixed(1)+' KB';
  if(n<1024*1024*1024) return (n/1024/1024).toFixed(1)+' MB';
  return (n/1024/1024/1024).toFixed(2)+' GB';
}
function applyDataStats(d){
  dataState={workspaces:Array.isArray(d.workspaces)?d.workspaces:[], currentWorkdir:d.currentWorkdir||''};
  if(!$('data-list')) return;
  if(!dataSel || !dataState.workspaces.some(w=>w.path===dataSel)){
    const cur=dataState.workspaces.find(w=>w.current)||dataState.workspaces[0]||null;
    dataSel=cur?cur.path:null;
  }
  renderDataList();
  renderDataForm();
}
function renderDataList(){
  const box=$('data-list'); if(!box) return;
  let html='';
  if(!dataState.workspaces.length) html+='<div class="sess-empty">暂无工作目录</div>';
  dataState.workspaces.forEach(w=>{
    const sel=(dataSel===w.path);
    html+='<div class="dm-row'+(sel?' sel':'')+'" data-path="'+esc(w.path)+'">'+
      '<div class="dm-name"><span style="overflow:hidden;text-overflow:ellipsis">'+esc(w.name)+'</span>'+(w.current?'<span class="dm-cur">当前</span>':'')+'</div>'+
      '<div class="dm-sub">'+w.sessionCount+' 个会话 · '+w.messageCount+' 条消息 · '+fmtBytes(w.sessionBytes)+'</div>'+
      '<div class="dm-sub">文件历史：'+w.fileHistoryFiles+' 个文件 · '+fmtBytes(w.fileHistoryBytes)+'</div></div>';
  });
  box.innerHTML=html;
  box.querySelectorAll('.dm-row').forEach(r=>{
    r.onclick=()=>{ dataSel=r.getAttribute('data-path'); setDataStatus(''); renderDataList(); renderDataForm(); };
  });
}
function renderDataForm(){
  const box=$('data-form'); if(!box) return;
  const w=dataState.workspaces.find(x=>x.path===dataSel)||null;
  if(!w){
    box.innerHTML='<div class="pg-empty">选择左侧的工作目录查看统计</div>';
    return;
  }
  box.innerHTML=
    '<div class="pf-title">'+esc(w.name)+'</div>'+
    '<div class="dm-path" style="margin-bottom:10px">'+esc(w.path)+'</div>'+
    '<div class="dm-stat-box">会话：<b>'+w.sessionCount+'</b> 个 · 消息 <b>'+w.messageCount+'</b> 条 · 占用 <b>'+fmtBytes(w.sessionBytes)+'</b><br>'+
      '文件历史备份：<b>'+w.fileHistoryFiles+'</b> 个文件 · 占用 <b>'+fmtBytes(w.fileHistoryBytes)+'</b></div>'+
    '<div class="dm-actions">'+
      '<div class="dm-act-row"><button class="btn" id="dm-clean-empty" type="button">清理空会话</button><span class="pg-note">删除消息数为 0 的会话（当前打开的会话会跳过）</span></div>'+
      '<div class="dm-act-row"><span class="pg-note">清理</span><input id="dm-days" type="number" min="1" value="30"><span class="pg-note">天前未活跃的会话</span><button class="btn" id="dm-clean-old" type="button">清理旧会话</button></div>'+
      '<div class="dm-act-row"><button class="btn danger" id="dm-clear-fh" type="button">清空文件历史备份</button><span class="pg-note">删除 .craftcode/file-history 下所有备份（不可恢复）</span></div>'+
    '</div>'+
    '<div class="pf-msg" id="data-msg" style="margin-left:0"></div>';
  $('dm-clean-empty').onclick=()=>{
    if(!confirm('清理「'+w.name+'」下所有空会话（0 条消息）？')) return;
    const reqId='de'+(++dataSeq);
    dataPending={reqId, action:'cleanup'};
    send({type:'cleanup_sessions',data:{reqId, workdir:w.path, mode:'empty'}});
  };
  $('dm-clean-old').onclick=()=>{
    const days=parseInt($('dm-days').value||'30',10)||30;
    if(!confirm('清理「'+w.name+'」下 '+days+' 天前未活跃的会话？')) return;
    const reqId='do'+(++dataSeq);
    dataPending={reqId, action:'cleanup'};
    send({type:'cleanup_sessions',data:{reqId, workdir:w.path, mode:'old', days:days}});
  };
  $('dm-clear-fh').onclick=()=>{
    if(!confirm('清空「'+w.name+'」的文件历史备份？此操作不可恢复。')) return;
    const reqId='df'+(++dataSeq);
    dataPending={reqId, action:'clear_file_history'};
    send({type:'clear_file_history',data:{reqId, workdir:w.path}});
  };
}
function onDataResult(d){
  const msg=(d.ok?'✓ ':'✗ ')+(d.message||'');
  if($('data-msg')) setDataMsg(msg, d.ok?'ok':'err'); else setDataStatus(msg, d.ok?'ok':'err');
  if(dataPending && d.reqId===dataPending.reqId) dataPending=null;
}
function exportSession(id, wd){
  if(!id) return;
  const reqId='ex'+(++exportSeq);
  send({type:'export_session',data:{reqId, id:id, workdir:wd||''}});
}
function onSessionExport(d){
  if(!d.ok){ addSystem('✖ 导出失败：'+(d.message||''), true); return; }
  try{
    const blob=new Blob([d.content||''],{type:'text/markdown;charset=utf-8'});
    const url=URL.createObjectURL(blob);
    const a=document.createElement('a');
    a.href=url; a.download=d.filename||((d.id||'session')+'.md');
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(()=>URL.revokeObjectURL(url), 3000);
    addSystem('⤓ 已导出 Markdown：'+(d.filename||'session.md'));
  }catch(err){
    addSystem('✖ 导出失败：'+err, true);
  }
}

/* ================= 设置 · 技能（Skills） ================= */
let skillState={skills:[], errors:[], projectDir:'', userDir:''};
let skillEditing=null, skillDetail=null, skillPending=null, skillPendingDetail=null, skillSeq=0;
function setSkillsStatus(msg, cls){ const el=$('skills-status'); if(!el) return; el.textContent=msg||''; el.className='sm-foot'+(cls?' '+cls:''); }
function setSkillMsg(msg, cls){ const el=$('sk-msg'); if(!el) return; el.textContent=msg||''; el.className='pf-msg'+(cls?' '+cls:''); el.style.marginLeft='0'; }
function applySkills(d){
  skillState={skills:Array.isArray(d.skills)?d.skills:[], errors:Array.isArray(d.errors)?d.errors:[], projectDir:d.projectDir||'', userDir:d.userDir||''};
  if(!$('skill-list')) return;
  if(skillEditing && skillEditing!=='__new__' && skillEditing!=='__install__'){
    const hit=skillState.skills.find(s=>s.name===skillEditing);
    if(!hit){ skillEditing=null; skillDetail=null; renderSkillList(); renderSkillForm(); return; }
    if(skillDetail && skillDetail.name===skillEditing){
      skillDetail.enabled=hit.enabled;
      const tg=$('sk-toggle'); if(tg) tg.textContent=hit.enabled?'禁用':'启用';
    }
  }
  renderSkillList();
  if(!$('skill-form').children.length) renderSkillForm();
}
function renderSkillList(){
  const box=$('skill-list'); if(!box) return;
  let html='<div class="wdp-search" style="padding:6px 8px 8px;border-bottom:1px solid #f0f0ed;margin-bottom:4px">'+
    '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>'+
    '<input id="sk-search" placeholder="搜索技能" autocomplete="off"></div><div id="sk-rows"></div>';
  box.innerHTML=html;
  const rowsBox=$('sk-rows');
  let rows='';
  let lastSource=null;
  if(!skillState.skills.length){
    rows+='<div class="sk-empty">还没有技能。点下方「新建技能」，或把 GitHub / skills.sh 链接发给 Agent 安装。</div>';
  }
  skillState.skills.forEach(sk=>{
    if(sk.source!==lastSource){
      lastSource=sk.source;
      const label=sk.source==='project'?('项目级 · '+skillState.projectDir):(sk.source==='user'?('用户级 · '+skillState.userDir):'内置');
      rows+='<div class="pg-scope" style="margin-top:6px"><span>'+esc(label)+'</span></div>';
    }
    const q=((sk.name||'')+' '+(sk.description||'')).toLowerCase();
    const sel=(skillEditing===sk.name);
    rows+='<div class="sk-row'+(sel?' sel':'')+(!sk.enabled?' disabled':'')+'" data-name="'+esc(sk.name)+'" data-q="'+esc(q)+'" title="'+esc(sk.path||'')+'">'+
      '<div class="sk-top"><span class="sk-name">'+esc(sk.name)+'</span>'+
      '<span class="sk-badge '+(sk.source==='project'?'proj':'')+'">'+(sk.source==='project'?'项目':'用户')+'</span>'+
      (sk.mode==='fork'?'<span class="sk-badge fork">fork</span>':'')+
      (!sk.enabled?'<span class="sk-badge off">已禁用</span>':'')+
      (sk.shadowed?'<span class="sk-badge">被项目级覆盖</span>':'')+'</div>'+
      '<div class="sk-desc">'+esc(sk.description||'')+'</div></div>';
  });
  (skillState.errors||[]).forEach(e=>{
    rows+='<div class="sk-err">⚠ 解析失败：'+esc(e.path||e.name)+'<br>'+esc(e.error||'')+'</div>';
  });
  rows+='<div class="sk-actions">'+
    '<button class="btn" id="sk-new" type="button">＋ 新建技能</button>'+
    '<button class="btn" id="sk-install-open" type="button">从 URL 安装…</button>'+
    '<button class="btn" id="sk-reload" type="button">重载</button></div>';
  rowsBox.innerHTML=rows;
  rowsBox.querySelectorAll('.sk-row').forEach(r=>{
    r.onclick=()=>selectSkill(r.getAttribute('data-name'));
  });
  $('sk-new').onclick=()=>{ skillEditing='__new__'; skillDetail=null; setSkillsStatus(''); renderSkillList(); renderSkillForm(); };
  $('sk-install-open').onclick=()=>{ skillEditing='__install__'; skillDetail=null; setSkillsStatus(''); renderSkillList(); renderSkillForm(); };
  $('sk-reload').onclick=()=>{
    const reqId='sr'+(++skillSeq);
    skillPending={reqId, action:'reload'};
    send({type:'reload_skills',data:{reqId}});
  };
  const inp=$('sk-search');
  if(inp){
    inp.oninput=()=>{
      const q=(inp.value||'').trim().toLowerCase();
      rowsBox.querySelectorAll('.sk-row').forEach(r=>{
        const hit=!q||(r.getAttribute('data-q')||'').indexOf(q)>=0;
        r.style.display=hit?'':'none';
      });
    };
  }
}
function selectSkill(name){
  if(!name) return;
  skillEditing=name; skillDetail=null; setSkillsStatus('');
  renderSkillList(); renderSkillForm();
  const reqId='sg'+(++skillSeq);
  skillPendingDetail=reqId;
  send({type:'get_skill',data:{reqId, name:name}});
}
function onSkillDetail(d){
  if(!d || !d.ok){ setSkillsStatus('✗ '+(d&&d.message||'读取技能失败'),'err'); return; }
  if(skillEditing!==d.name) return;
  skillDetail=d;
  renderSkillForm();
}
function skillTemplateBody(){
  return '# 技能名称\n\n在这里写这个技能的执行步骤（SOP），模型加载后会严格按此执行。\n\n## 使用说明\n- 用户传入的参数：$ARGUMENTS\n';
}
function renderSkillForm(){
  const box=$('skill-form'); if(!box) return;
  if(skillEditing==='__install__'){
    box.innerHTML=
      '<div class="pf-title">从 URL 安装技能</div>'+
      '<div class="pg-note" style="margin-bottom:8px;line-height:1.7">支持：skills.sh（<code>https://www.skills.sh/&lt;owner&gt;/&lt;repo&gt;/&lt;skill&gt;</code>）、GitHub tree（<code>https://github.com/&lt;owner&gt;/&lt;repo&gt;/tree/&lt;ref&gt;/&lt;path&gt;</code>）、raw.githubusercontent.com 的 SKILL.md 链接。</div>'+
      '<input class="sk-url" id="sk-url" placeholder="粘贴技能链接，例如 https://github.com/anthropics/skills/tree/main/skills/pdf" autocomplete="off">'+
      '<div class="sk-row2"><label class="pf-row"><span>安装到</span><select id="sk-install-scope"><option value="user">用户级（~/.craftcode/skills）</option><option value="project">项目级（当前工作区 .craftcode/skills）</option></select></label></div>'+
      '<div class="pf-actions" style="margin-left:0"><button class="btn primary" id="sk-install-btn" type="button">安装</button><button class="btn" id="sk-install-cancel" type="button">取消</button></div>'+
      '<div class="pf-msg" id="sk-msg" style="margin-left:0"></div>';
    $('sk-install-btn').onclick=()=>{
      const url=($('sk-url').value||'').trim();
      if(!url){ setSkillMsg('请先粘贴技能链接','err'); return; }
      const reqId='si'+(++skillSeq);
      skillPending={reqId, action:'install'};
      setSkillMsg('正在下载并安装…（可能需要几十秒）','');
      send({type:'install_skill',data:{reqId, url:url, scope:$('sk-install-scope').value}});
    };
    $('sk-install-cancel').onclick=()=>{ skillEditing=null; renderSkillList(); renderSkillForm(); };
    return;
  }
  if(skillEditing==='__new__'){
    box.innerHTML=
      '<div class="pf-title">新建技能</div>'+
      '<label class="pf-row"><span>名称</span><input id="sk-name" value="" placeholder="小写字母/数字/连字符，如 code-review" autocomplete="off"></label>'+
      '<label class="pf-row"><span>描述</span><input id="sk-desc" value="" placeholder="一句话说明技能做什么、何时使用（模型据此判断）" autocomplete="off"></label>'+
      '<div class="sk-row2">'+
        '<label class="pf-row"><span>作用域</span><select id="sk-scope"><option value="project">项目级（当前工作区）</option><option value="user">用户级（全局）</option></select></label>'+
        '<label class="pf-row"><span>mode</span><select id="sk-mode"><option value="inline">inline（注入当前对话）</option><option value="fork">fork（隔离子 Agent 执行）</option></select></label>'+
      '</div>'+
      '<div class="sk-row2">'+
        '<label class="pf-row"><span>context</span><select id="sk-context"><option value="full">full</option><option value="recent">recent</option><option value="none">none</option></select></label>'+
        '<label class="pf-row"><span>model</span><input id="sk-model" value="" placeholder="可选，fork 时指定模型别名"></label>'+
      '</div>'+
      '<div class="pf-title" style="font-size:12px;margin:4px 0 6px">SKILL.md 正文</div>'+
      '<textarea class="sk-body" id="sk-body"></textarea>'+
      '<div class="pf-actions" style="margin:10px 0 0 0"><button class="btn primary" id="sk-save" type="button">保存</button><button class="btn" id="sk-cancel" type="button">取消</button></div>'+
      '<div class="pf-msg" id="sk-msg" style="margin-left:0"></div>';
    $('sk-body').value=skillTemplateBody();
    $('sk-save').onclick=()=>saveSkillForm('');
    $('sk-cancel').onclick=()=>{ skillEditing=null; renderSkillList(); renderSkillForm(); };
    return;
  }
  if(skillEditing && !skillDetail){
    box.innerHTML='<div class="pg-empty">正在读取技能…</div>';
    return;
  }
  if(skillEditing && skillDetail){
    const d=skillDetail;
    const srcLabel=d.source==='project'?'项目级':'用户级';
    box.innerHTML=
      '<div class="pf-title">编辑：'+esc(d.name)+'</div>'+
      '<div class="sk-meta-line">作用域：<b>'+srcLabel+'</b> · <code>'+esc(d.path||'')+'</code></div>'+
      '<label class="pf-row"><span>名称</span><input id="sk-name" value="'+esc(d.name)+'" autocomplete="off"></label>'+
      '<label class="pf-row"><span>描述</span><input id="sk-desc" value="'+esc(d.description||'')+'" autocomplete="off"></label>'+
      '<div class="sk-row2">'+
        '<label class="pf-row"><span>作用域</span><select id="sk-scope" disabled><option value="project">项目级</option><option value="user">用户级</option></select></label>'+
        '<label class="pf-row"><span>mode</span><select id="sk-mode"><option value="inline">inline（注入当前对话）</option><option value="fork">fork（隔离子 Agent 执行）</option></select></label>'+
      '</div>'+
      '<div class="sk-row2">'+
        '<label class="pf-row"><span>context</span><select id="sk-context"><option value="full">full</option><option value="recent">recent</option><option value="none">none</option></select></label>'+
        '<label class="pf-row"><span>model</span><input id="sk-model" value="'+esc(d.model||'')+'" placeholder="可选"></label>'+
      '</div>'+
      '<div class="pf-title" style="font-size:12px;margin:4px 0 6px">SKILL.md 正文</div>'+
      '<textarea class="sk-body" id="sk-body"></textarea>'+
      '<div class="pf-actions" style="margin:10px 0 0 0">'+
        '<button class="btn primary" id="sk-save" type="button">保存</button>'+
        '<button class="btn" id="sk-toggle" type="button">'+(d.enabled?'禁用':'启用')+'</button>'+
        '<button class="btn" id="sk-open" type="button">打开文件夹</button>'+
        '<button class="btn danger" id="sk-del" type="button">删除</button>'+
      '</div>'+
      '<div class="pf-msg" id="sk-msg" style="margin-left:0"></div>';
    $('sk-scope').value=d.source==='project'?'project':'user';
    $('sk-mode').value=d.mode||'inline';
    $('sk-context').value=d.context||'full';
    $('sk-body').value=d.body||'';
    $('sk-save').onclick=()=>saveSkillForm(d.name);
    $('sk-toggle').onclick=()=>{
      const reqId='st'+(++skillSeq);
      skillPending={reqId, action:'toggle'};
      send({type:'set_skill_enabled',data:{reqId, name:d.name, enabled:!d.enabled}});
    };
    $('sk-open').onclick=()=>{ send({type:'open_skill_dir',data:{scope:d.source, name:d.name}}); };
    $('sk-del').onclick=()=>{
      if(!confirm('删除技能「'+d.name+'」？\n将删除文件：'+(d.dir||d.path||''))) return;
      const reqId='sd'+(++skillSeq);
      skillPending={reqId, action:'delete'};
      send({type:'delete_skill',data:{reqId, name:d.name, scope:d.source}});
    };
    return;
  }
  // 默认：未选中任何技能
  box.innerHTML=
    '<div class="pf-title">技能 Skills</div>'+
    '<div class="pg-note" style="line-height:1.9">左侧选择一个技能可查看 / 编辑正文、启用或禁用、删除；也可以新建技能或从链接安装。<br>项目级目录：<code>'+esc(skillState.projectDir)+'</code><br>用户级目录：<code>'+esc(skillState.userDir)+'</code></div>'+
    '<div class="sk-actions" style="border-top:0;padding-left:0">'+
      '<button class="btn primary" id="sk-new2" type="button">＋ 新建技能</button>'+
      '<button class="btn" id="sk-install2" type="button">从 URL 安装…</button>'+
    '</div>';
  $('sk-new2').onclick=()=>{ skillEditing='__new__'; skillDetail=null; renderSkillList(); renderSkillForm(); };
  $('sk-install2').onclick=()=>{ skillEditing='__install__'; skillDetail=null; renderSkillList(); renderSkillForm(); };
}
function saveSkillForm(originalName){
  const name=($('sk-name').value||'').trim();
  const description=($('sk-desc').value||'').trim();
  if(!name){ setSkillMsg('名称不能为空','err'); return; }
  if(!/^[a-z][a-z0-9\-]*$/.test(name)){ setSkillMsg('名称只能是小写字母、数字和连字符，且以字母开头（如 code-review）','err'); return; }
  if(!description){ setSkillMsg('描述不能为空','err'); return; }
  const reqId='ss'+(++skillSeq);
  skillPending={reqId, action:'save'};
  setSkillMsg('正在保存…','');
  send({type:'save_skill',data:{
    reqId:reqId, originalName:originalName||'', name:name, description:description,
    scope:$('sk-scope').value, mode:$('sk-mode').value, context:$('sk-context').value,
    model:($('sk-model')?$('sk-model').value:'').trim(), body:$('sk-body').value||'',
  }});
}
function onSkillResult(d){
  const msg=(d.ok?'✓ ':'✗ ')+(d.message||'');
  const mine=skillPending && d.reqId===skillPending.reqId;
  if(d.action==='save'){
    if(d.ok){
      if(mine){
        skillPending=null;
        skillEditing=d.name||skillEditing;
        setSkillsStatus(msg,'ok');
        const reqId='sg'+(++skillSeq);
        skillPendingDetail=reqId;
        send({type:'get_skill',data:{reqId, name:d.name}});
      }
    } else {
      if(mine) skillPending=null;
      setSkillMsg(msg,'err'); setSkillsStatus(msg,'err');
    }
    return;
  }
  if(d.action==='delete'){
    if(mine) skillPending=null;
    if(d.ok){
      setSkillsStatus(msg,'ok');
      if(skillEditing===d.name){ skillEditing=null; skillDetail=null; }
      renderSkillList(); renderSkillForm();
    } else { setSkillsStatus(msg,'err'); }
    return;
  }
  if(d.action==='toggle'){
    if(mine) skillPending=null;
    setSkillsStatus(msg, d.ok?'ok':'err');
    if(d.ok && skillDetail && d.name===skillDetail.name){
      skillDetail.enabled=!skillDetail.enabled;
      const b=$('sk-toggle'); if(b) b.textContent=skillDetail.enabled?'禁用':'启用';
    }
    return;
  }
  if(d.action==='install'){
    if(mine) skillPending=null;
    setSkillsStatus(msg, d.ok?'ok':'err');
    if(d.ok && d.name){
      skillEditing=d.name; skillDetail=null;
      renderSkillList(); renderSkillForm();
      const reqId='sg'+(++skillSeq);
      skillPendingDetail=reqId;
      send({type:'get_skill',data:{reqId, name:d.name}});
    } else {
      setSkillMsg(msg,'err');
    }
    return;
  }
  if(d.action==='reload'){
    if(mine) skillPending=null;
    setSkillsStatus(msg, d.ok?'ok':'err');
    return;
  }
}

$('btn-settings').onclick=openSettings;
$('settings-close').onclick=closeSettings;
$('settings-mask').onclick=(e)=>{ if(e.target===$('settings-mask')) closeSettings(); };
document.querySelectorAll('.sm-tab').forEach(t=>{ t.onclick=()=>switchSettingsTab(t.getAttribute('data-tab')); });
initPermissionsPane();
$('mp-close').onclick=closeModelPicker;
$('mp-cancel').onclick=closeModelPicker;
$('mp-mask').onclick=(e)=>{ if(e.target===$('mp-mask')) closeModelPicker(); };
$('mp-search').oninput=(e)=>{ modelPicker.filter=(e.target.value||'').trim(); renderModelPicker(); };
$('mp-toggle').onclick=()=>{
  const list=pickerVisibleModels();
  if($('mp-toggle')._allChecked){ list.forEach(m=>modelPicker.sel.delete(m)); }
  else { list.forEach(m=>modelPicker.sel.add(m)); }
  renderModelPicker();
};
$('mp-ok').onclick=()=>{
  const sel=modelPicker.all.filter(m=>modelPicker.sel.has(m));
  if(!sel.length){ setFormMsg('请至少勾选一个模型','err'); return; }
  formModels=sel;
  const cur=($('pf-model').value||'').trim();
  if(!cur || sel.indexOf(cur)<0) $('pf-model').value=sel[0];
  renderFormChips();
  closeModelPicker();
  setFormMsg('已选择 '+sel.length+' 个模型，点击保存后生效','ok');
};
$('model-label').onclick=(e)=>{
  e.stopPropagation();
  // 打开后极短时间内的重复 click（双击 / 合成事件）不再当成「再次点击关闭」
  if(Date.now()-modelMenuOpenedAt<350 && $('model-menu').style.display==='block') return;
  toggleModelMenu();
};
document.addEventListener('keydown',(e)=>{
  if(e.key!=='Escape') return;
  if(ncMenuOpen){ setNcMenu(false); return; }
  if($('mp-mask').style.display==='flex'){ closeModelPicker(); return; }
  if($('model-menu').style.display==='block'){ toggleModelMenu(false); return; }
  if($('mode-menu').style.display==='block'){ toggleModeMenu(false); return; }
  if(settingsOpen) closeSettings();
});

$('traj-tg-dur').onclick=()=>{ trajShowTimeline=!trajShowTimeline; $('traj-tg-dur').classList.toggle('on', trajShowTimeline); renderTraj(); };
$('traj-tg-tools').onclick=()=>{ trajOnlyTools=!trajOnlyTools; $('traj-tg-tools').classList.toggle('on', trajOnlyTools); renderTraj(); };
$('traj-q').oninput=()=>{ trajQuery=$('traj-q').value||''; renderTraj(); };
renderFilters();showEmpty();renderLog();connect();
</script>
</body>
</html>
"""
