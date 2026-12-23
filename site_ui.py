"""網站的 HTML / CSS / JS（純靜態，不依賴外部資源）。"""
from __future__ import annotations

import html
import json
from datetime import datetime

WEEK = "一二三四五六日"

CSS = """
:root{
  --bg:#f6f7fb;--surface:#fff;--surface2:#f1f3f9;--fg:#1b1f2a;--muted:#667085;--line:#e4e7ee;
  --accent:#4f46e5;--accent-soft:#eef0ff;--accent-fg:#fff;--ok:#059669;--ok-soft:#e7f8f1;--warn-soft:#fff6e0;
  --shadow:0 1px 2px rgba(16,24,40,.06),0 4px 14px rgba(16,24,40,.05);--r:16px
}
@media (prefers-color-scheme:dark){:root{
  --bg:#0e1017;--surface:#171a24;--surface2:#1e2230;--fg:#e8eaf0;--muted:#9aa3b5;--line:#2a2f3f;
  --accent:#8b8dff;--accent-soft:#232648;--accent-fg:#0e1017;--ok:#34d399;--ok-soft:#14302a;--warn-soft:#2d2716;
  --shadow:0 1px 2px rgba(0,0,0,.4),0 4px 14px rgba(0,0,0,.25)}}
*{box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth;scroll-padding-top:84px}
body{margin:0;background:var(--bg);color:var(--fg);
  font:16px/1.7 -apple-system,BlinkMacSystemFont,"Segoe UI","PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1080px;margin:0 auto;padding:0 16px 80px}
svg.i{width:1em;height:1em;fill:currentColor;vertical-align:-.125em}

/* header */
.top{display:flex;align-items:center;justify-content:space-between;padding:18px 0 6px;gap:12px;flex-wrap:wrap}
.brand{font-weight:800;letter-spacing:-.01em;color:var(--fg)}
.brand small{display:block;font-weight:500;color:var(--muted);font-size:.78rem;letter-spacing:0}
.hero{padding:10px 0 4px}
.hero h1{font-size:clamp(1.7rem,5vw,2.3rem);line-height:1.2;margin:.2rem 0;letter-spacing:-.02em}
.hero .sub{color:var(--muted);margin:0}
.daynav{display:flex;gap:8px;flex-wrap:wrap}
.pill{display:inline-flex;white-space:nowrap;align-items:center;gap:6px;border:1px solid var(--line);background:var(--surface);color:var(--fg);
  border-radius:999px;padding:6px 14px;font-size:.88rem;cursor:pointer;font-family:inherit;line-height:1.4}
.pill:hover{text-decoration:none;border-color:var(--accent)}
.pill[aria-disabled=true]{opacity:.4;pointer-events:none}

/* toolbar */
.bar{position:sticky;top:0;z-index:20;margin:14px -16px 0;padding:10px 16px;background:color-mix(in srgb,var(--bg) 88%,transparent);
  backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.bar-in{max-width:1080px;margin:0 auto;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.toggle{display:inline-flex;align-items:center;gap:8px;border:1px solid var(--line);background:var(--surface);border-radius:999px;
  padding:5px 12px 5px 8px;font-size:.88rem;cursor:pointer;user-select:none}
.toggle input{appearance:none;width:30px;height:18px;border-radius:99px;background:var(--line);position:relative;margin:0;cursor:pointer;transition:.2s}
.toggle input::after{content:"";position:absolute;left:2px;top:2px;width:14px;height:14px;border-radius:50%;background:#fff;transition:.2s}
.toggle input:checked{background:var(--accent)}.toggle input:checked::after{left:14px}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:999px;overflow:hidden;background:var(--surface)}
.seg button{border:0;background:none;color:var(--muted);padding:5px 11px;font-size:.84rem;cursor:pointer;font-family:inherit}
.seg button.on{background:var(--accent);color:var(--accent-fg)}
.spacer{flex:1}
.chips{display:flex;gap:8px;overflow-x:auto;padding:12px 0 2px;scrollbar-width:none}
.chips::-webkit-scrollbar{display:none}
.chip{flex:none;display:inline-flex;align-items:center;gap:8px;max-width:230px;border:1px solid var(--line);background:var(--surface);
  border-radius:12px;padding:6px 12px;font-size:.84rem;color:var(--fg)}
.chip b{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:50%;background:var(--accent-soft);color:var(--accent);font-size:.75rem}
.chip span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}

/* article card */
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--shadow);margin:18px 0;overflow:hidden}
.card-h{padding:20px 20px 4px;display:flex;gap:14px}
.num{flex:none;width:34px;height:34px;border-radius:10px;background:var(--accent);color:var(--accent-fg);display:grid;place-items:center;font-weight:800}
.card-h h2{font-size:1.22rem;line-height:1.35;margin:0;letter-spacing:-.01em}
.src{display:inline-flex;align-items:center;gap:6px;margin-top:8px;font-size:.8rem;color:var(--muted)}
.src a{background:var(--surface2);border-radius:6px;padding:1px 8px;color:var(--muted)}
.zh{color:var(--muted)}
.sec{padding:14px 20px}
.sec+.sec{border-top:1px dashed var(--line)}
.lbl{display:flex;align-items:center;gap:10px;font-size:.76rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin:0 0 8px}
.read{font-size:1.06rem;line-height:1.8}
.read-zh{margin:.4rem 0 0;font-size:.95rem}
.why{background:var(--warn-soft);border-radius:12px;padding:12px 14px}
.why p{margin:.15rem 0}

/* play buttons */
.play{flex:none;display:inline-grid;place-items:center;border:0;cursor:pointer;color:var(--accent);background:var(--accent-soft);
  width:34px;height:34px;border-radius:50%;font-size:15px;transition:transform .1s,background .2s}
.play:hover{transform:scale(1.07)}.play:active{transform:scale(.94)}
.play .pause{display:none}
.play.playing{background:var(--accent);color:var(--accent-fg)}
.play.playing .tri{display:none}.play.playing .pause{display:inline}
.play.sm{width:28px;height:28px;font-size:12px}
.playlbl{display:inline-flex;align-items:center;gap:8px;border:0;background:var(--accent-soft);color:var(--accent);font-weight:600;
  border-radius:999px;padding:5px 14px 5px 6px;cursor:pointer;font-size:.88rem;font-family:inherit;text-transform:none;letter-spacing:0}
.playlbl .play{width:26px;height:26px;font-size:11px;background:var(--accent);color:var(--accent-fg);pointer-events:none}
.playlbl.playing .play .tri{display:none}.playlbl.playing .play .pause{display:inline}

/* vocabulary */
.vgrid{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,330px),1fr))}
.v{background:var(--surface2);border-radius:14px;padding:14px 16px 16px;display:flex;flex-direction:column;gap:12px}
.v-head{display:flex;align-items:center;justify-content:space-between;gap:10px}
.v-title{display:flex;align-items:center;gap:8px;min-width:0}
.v-title .word{overflow-wrap:anywhere}
.v-meta{display:flex;align-items:center;gap:6px;flex-wrap:wrap;margin-top:-8px}
.word{font-size:1.3rem;font-weight:800;letter-spacing:-.01em;line-height:1.25}
.kk{color:var(--muted);font-size:.9rem}
.tag{font-size:.7rem;font-weight:700;border-radius:6px;padding:1px 7px;background:var(--surface);color:var(--muted);border:1px solid var(--line)}
.tag.toeic{background:var(--ok-soft);color:var(--ok);border-color:transparent}
.v-mean{display:grid;gap:2px}
.v-mean .meaning{font-size:1.06rem;font-weight:700;line-height:1.5;color:var(--fg)}
.v-def{margin:0;color:var(--muted);font-size:.92rem;line-height:1.55}
body.en-only .v-def{color:var(--fg);font-size:.98rem}
.meaning{display:inline-block;font-weight:600}
.ex{padding:10px 12px;background:var(--surface);border-radius:10px;border-left:3px solid var(--accent);display:flex;gap:10px;align-items:flex-start}
.ex p{margin:0}.ex .en{font-size:.96rem;line-height:1.55}.ex .tr{font-size:.85rem;margin-top:3px;line-height:1.5}
.ex .play{margin-top:1px}
.rel{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 10px;font-size:.78rem;align-items:center}
.rel dt{color:var(--muted)}
.rel dd{margin:0;display:flex;flex-wrap:wrap;gap:6px}
.rel em{font-style:normal;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:1px 8px;color:var(--fg)}

/* modes */
body.en-only .zh{display:none}
body.quiz .hide-q{filter:blur(7px);cursor:pointer;transition:filter .2s;user-select:none}
body.quiz .hide-q.reveal{filter:none}
.hint{display:none;margin:10px 0 0;padding:8px 12px;border-radius:10px;background:var(--accent-soft);color:var(--accent);font-size:.88rem;align-items:center;gap:10px}
body.quiz .hint{display:flex}
.hint button{margin-left:auto;flex:none}

/* index */
.days{display:grid;gap:14px;margin-top:18px}
.day{display:block;background:var(--surface);border:1px solid var(--line);border-radius:var(--r);padding:18px 20px;box-shadow:var(--shadow);color:var(--fg)}
.day:hover{text-decoration:none;border-color:var(--accent)}
.day-h{display:flex;align-items:center;gap:4px 10px;margin-bottom:6px;flex-wrap:wrap}
.day-h>*{white-space:nowrap}
.day-h b{font-size:1.25rem;letter-spacing:-.01em}.day-h span{color:var(--muted);font-size:.88rem}
.badge{background:var(--accent);color:var(--accent-fg);border-radius:999px;font-size:.72rem;font-weight:700;padding:1px 9px}
.day ol{margin:0;padding-left:1.2rem;color:var(--muted);font-size:.92rem}
.day li{margin:2px 0;display:list-item}
.foot{margin-top:36px;text-align:center;color:var(--muted);font-size:.82rem}
.runbox{display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-top:18px;padding:14px 18px;border:1px solid var(--line);
  border-radius:var(--r);background:var(--surface);box-shadow:var(--shadow)}
.runbox[data-s=run]{border-color:var(--accent);background:var(--accent-soft)}
.runbox[data-s=fail]{background:var(--warn-soft)}
.runinfo{flex:1;min-width:240px;display:grid;gap:2px}
.runinfo span{font-size:.92rem}
.runinfo small{color:var(--muted);font-size:.78rem}
.runbtn{background:var(--accent);color:var(--accent-fg);border-color:var(--accent);font-weight:600}
.runbtn:hover{text-decoration:none;filter:brightness(1.08)}
/* learned / new */
.st{flex:none}
.st button{padding:5px 9px;font-size:1.1rem;line-height:1;display:inline-grid;place-items:center}
.st button[data-s=new].on{background:var(--accent);color:var(--accent-fg)}
.st button[data-s=learned].on{background:var(--ok);color:#fff}
.v.learned{opacity:.6}
.v.learned .word::after{content:" ✓";color:var(--ok);font-size:.9rem}
.tabs button svg{vertical-align:-.15em;margin-right:4px}
.rd{font-size:.74rem;font-weight:700;border-radius:999px;padding:1px 9px}
.rd.unread{background:var(--accent-soft);color:var(--accent)}
.rd.read{color:var(--muted);border:1px solid var(--line)}
.day.is-read ol{opacity:.7}
.tabs{display:flex;gap:8px;margin:18px 0 6px;flex-wrap:wrap;align-items:center}
.tabs button{border:1px solid var(--line);background:var(--surface);color:var(--fg);border-radius:999px;padding:7px 16px;font:inherit;font-size:.92rem;cursor:pointer}
.tabs button.on{background:var(--accent);color:var(--accent-fg);border-color:var(--accent)}
.tabs button b{margin-left:6px;font-size:.8rem;opacity:.85}
.wlist{display:grid;gap:8px;margin-top:12px;grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}
@media (max-width:640px){.wlist{grid-template-columns:1fr}}
.wrow{background:var(--surface);border:1px solid var(--line);padding:10px 12px;gap:8px;border-radius:12px}
.wrow .meta{font-size:.78rem;color:var(--muted);margin-top:-2px}
.wrow.learned{opacity:1}
.wrow{transition:opacity .4s ease,transform .4s ease}.wrow.leaving{opacity:0;transform:scale(.94) translateY(-6px);pointer-events:none}
.wrow .word{font-size:1.1rem}
.wrow .w-sum{display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;margin-top:-4px;font-size:.92rem}
.wrow .w-sum .meaning{font-weight:700}
.wrow .w-sum .kk{font-size:.82rem}
.wrow .v-def{margin:0}
body.no-def .wrow .v-def,body.no-ex .wrow .ex,body.no-ex .wrow .meta{display:none}
.wtools{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-top:8px}
.wtools input{flex:1;min-width:180px;font:inherit;font-size:.92rem;padding:7px 12px;border-radius:999px;border:1px solid var(--line);background:var(--surface);color:var(--fg)}
.wmore{display:flex;justify-content:center;align-items:center;gap:10px;margin-top:14px;color:var(--muted);font-size:.85rem}
.empty{color:var(--muted);text-align:center;padding:30px 0}
.gsbox{margin-top:22px;padding:12px 16px;border-radius:14px;background:var(--surface);border:1px solid var(--line);font-size:.88rem}
.gsbox summary{cursor:pointer;font-weight:700;display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.gsst{font-weight:500;font-size:.8rem;color:var(--muted)}
.gsst[data-s=ok]{color:var(--ok)}.gsst[data-s=err]{color:#e5484d}.gsst[data-s=warn]{color:#d97706}
.gsbox label{display:grid;gap:4px;margin-top:10px;color:var(--muted);font-size:.8rem}
.gsbox input{font:inherit;font-size:.9rem;padding:8px 10px;border-radius:10px;border:1px solid var(--line);background:var(--surface2);color:var(--fg)}
.gsbtns{display:flex;gap:8px;flex-wrap:wrap;margin-top:12px}
.gshelp{color:var(--muted);font-size:.8rem;margin:10px 0 0}
.gsnew{margin:10px 0 0;padding:10px 12px;border-radius:10px;background:var(--ok-soft);font-size:.85rem}
@media (max-width:640px){.bar-in{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}.bar-in::-webkit-scrollbar{display:none}
  .bar-in>*{flex:none}.bar-in .spacer{display:none}.bar{padding:8px 16px}html{scroll-padding-top:64px}}
@media (max-width:520px){.card-h{padding:16px 16px 2px}.sec{padding:12px 16px}.chip{max-width:170px}}
"""

JS = """
const A=new Audio();let cur=null,speed=1,queue=[];
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
function setCur(b){if(cur)cur.classList.remove('playing');cur=b;if(b)b.classList.add('playing')}
function stopAll(){queue=[];A.pause();speechSynthesis.cancel();setCur(null)}
function done(b){if(cur===b)setCur(null);if(queue.length){const n=queue.shift();start(n)}}
function speak(b){const u=new SpeechSynthesisUtterance(b.dataset.text);u.lang='en-US';u.rate=speed;u.onend=()=>done(b);u.onerror=()=>done(b);speechSynthesis.speak(u)}
function start(b){A.pause();speechSynthesis.cancel();setCur(b);const s=b.dataset.src;
  if(s){A.src=s;A.playbackRate=speed;A.onended=()=>done(b);A.onerror=()=>speak(b);A.play().catch(()=>speak(b))}else speak(b)}
function play(b){if(cur===b){stopAll();return}queue=[];start(b)}
function playAll(){if(queue.length||cur){stopAll();return}
  const l=$$('.sumbtn');if(!l.length)return;queue=l.slice(1);start(l[0]);$('#all').classList.add('on')}
function setSpeed(v,btn){speed=v;A.playbackRate=v;$$('.seg:not(.st) button').forEach(x=>x.classList.toggle('on',x===btn));try{localStorage.sp=v}catch(e){}}
function revealAll(){$$('.hide-q').forEach(x=>x.classList.add('reveal'))}
function mode(){const zh=$('#zh').checked,qe=$('#quiz'),q=!!(qe&&qe.checked);
  document.body.classList.toggle('en-only',!zh);document.body.classList.toggle('quiz',q);
  if(!q)$$('.reveal').forEach(x=>x.classList.remove('reveal'));
  try{localStorage.zh=zh?1:0;if(qe)localStorage.quiz=q?1:0}catch(e){}}
document.addEventListener('click',e=>{const h=e.target.closest('.hide-q');if(h&&document.body.classList.contains('quiz'))h.classList.toggle('reveal')});
window.addEventListener('DOMContentLoaded',()=>{
  if($('#zh')){try{if(localStorage.zh==='0')$('#zh').checked=false;if(localStorage.quiz==='1'&&$('#quiz'))$('#quiz').checked=true;
    const sp=parseFloat(localStorage.sp||1);const b=$$('.seg:not(.st) button').find(x=>parseFloat(x.dataset.v)===sp);if(b)setSpeed(sp,b)}catch(e){}
    mode()}});

/* 單字分類：熟悉 / 陌生（存在瀏覽器 localStorage，可同步到 GitHub 給下次產生單字參考） */
const VK='vocabState';let VS;try{VS=JSON.parse(localStorage[VK]||'{}')}catch(e){VS={}}
if(!VS.words)VS={words:{},synced:0};
function vsave(){try{localStorage[VK]=JSON.stringify(VS)}catch(e){}}
function vkey(w){return String(w).trim().toLowerCase()}
function vstate(w){const x=VS.words[vkey(w)];return x&&x.s==='learned'?'learned':'new'}
function vset(w,s){VS.words[vkey(w)]={s,t:Date.now()};vsave();gsQueue();
  const row=window.renderWords&&typeof tab!=='undefined'&&s!==tab?$$('.wrow').find(r=>vkey(r.dataset.w)===vkey(w)):null;
  if(!row){vrender();return}
  vmark();setTimeout(()=>row.classList.add('leaving'),450);setTimeout(vrender,900)}
function vmark(){$$('[data-w]').forEach(el=>{const s=vstate(el.dataset.w);el.classList.toggle('learned',s==='learned');
  el.querySelectorAll('.st button').forEach(b=>b.classList.toggle('on',b.dataset.s===s))})}
function vrender(){if(window.renderWords)renderWords();else vmark()}
function learnedList(){return Object.keys(VS.words).filter(w=>VS.words[w].s==='learned').sort()}
async function vsync(){try{const r=await fetch('data/learned.json',{cache:'no-cache'});if(!r.ok)return;const d=await r.json();
  if(!(d.updated>(VS.synced||0)))return;const set=new Set(d.words.map(vkey));
  for(const w of set){const x=VS.words[w];if(!x||x.t<d.updated)VS.words[w]={s:'learned',t:d.updated}}
  for(const w in VS.words){const x=VS.words[w];if(x.s==='learned'&&!set.has(w)&&x.t<d.updated)VS.words[w]={s:'new',t:d.updated}}
  VS.synced=d.updated;vsave();vrender()}catch(e){}}
function ghSync(){const now=Date.now(),ws=learnedList();
  const name='docs/learned/'+new Date(now).toISOString().replace(/[-:]/g,'').slice(0,15)+'Z.txt';
  const body='# updated '+now+'\\n'+ws.join('\\n')+'\\n';
  window.open('https://github.com/qsceszwdvrdx/en_news/new/main?filename='+encodeURIComponent(name)+'&value='+encodeURIComponent(body),'_blank','noopener')}
function copyLearned(btn){const t=learnedList().join('\\n');(navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(
  ()=>{btn.textContent='已複製 ✓';setTimeout(()=>btn.textContent='複製清單',1500)},()=>prompt('複製以下清單',t))}
document.addEventListener('click',e=>{const b=e.target.closest('.st button');if(!b)return;
  const h=b.closest('[data-w]');if(h)vset(h.dataset.w,b.dataset.s)});
window.addEventListener('DOMContentLoaded',()=>{vrender();vsync();readMark();runStatus();gsInit();gistSync()});

/* 跨裝置同步：所有標記（含時間戳）存在一個私人 GitHub Gist。
   讀取不需 Token；寫入需要「只有 Gist 讀寫權限」的 Token（只存在該裝置的瀏覽器）。
   合併規則：同一個單字以最後修改時間較新的為準。 */
const GFILE='learned.json';
function gistId(){try{return localStorage.gistId||GIST}catch(e){return GIST}}
function ghTok(){try{return localStorage.ghToken||''}catch(e){return ''}}
function ghHeaders(json){const h={Accept:'application/vnd.github+json'},t=ghTok();if(t)h.Authorization='Bearer '+t;
  if(json)h['Content-Type']='application/json';return h}
let gsT=null,gsBusy=false,gsDirty=false;
function gsStatus(msg,s){const el=$('#gsst');if(el){el.textContent=msg;el.dataset.s=s||''}}
async function gistSync(){const id=gistId();if(!id){gsStatus('尚未設定','warn');return}if(gsBusy){gsDirty=true;return}
  gsBusy=true;gsDirty=false;
  try{gsStatus('同步中…');
    const r=await fetch('https://api.github.com/gists/'+encodeURIComponent(id),{headers:{Accept:'application/vnd.github+json'},cache:'no-store'});
    if(!r.ok)throw new Error(r.status===404?'找不到這個 Gist':r.status===403?'GitHub 讀取次數暫時用完，稍後再試':'讀取失敗（'+r.status+'）');
    const f=((await r.json()).files||{})[GFILE];let remote={};
    if(f&&f.content){try{remote=JSON.parse(f.content).words||{}}catch(e){}}
    let changed=false,push=false;
    for(const w in remote){const x=remote[w],l=VS.words[w];if(x&&x.t&&(!l||x.t>l.t)){VS.words[w]={s:x.s,t:x.t};changed=true}}
    for(const w in VS.words){const x=remote[w];if(!x||VS.words[w].t>x.t)push=true}
    if(changed){vsave();vrender()}
    if(push&&!ghTok()){gsStatus('已取得雲端紀錄；這台裝置沒有 Token，標記不會上傳','warn');return}
    if(push){const p=await fetch('https://api.github.com/gists/'+encodeURIComponent(id),{method:'PATCH',headers:ghHeaders(1),
        body:JSON.stringify({files:{[GFILE]:{content:JSON.stringify({updated:Date.now(),words:VS.words})}}})});
      if(!p.ok)throw new Error(p.status===401||p.status===403||p.status===404?'Token 無效或沒有 Gist 寫入權限':'上傳失敗（'+p.status+'）')}
    gsStatus('✓ 已同步 '+new Date().toLocaleTimeString('zh-TW',{hour:'2-digit',minute:'2-digit'}),'ok')
  }catch(e){gsStatus('✗ '+(e.message||'同步失敗'),'err')}
  finally{gsBusy=false;if(gsDirty)gsQueue()}}
function gsQueue(){if(!gistId())return;gsDirty=true;clearTimeout(gsT);gsT=setTimeout(gistSync,2500)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden)gistSync()});
function gsInit(){const i=$('#gsid'),t=$('#gstok');if(!i)return;i.value=gistId();
  t.placeholder=ghTok()?'已設定（留空表示不變）':'github_pat_…'}
function gsSave(){const id=$('#gsid').value.trim(),tok=$('#gstok').value.trim();
  try{if(id&&id!==GIST)localStorage.gistId=id;else localStorage.removeItem('gistId');if(tok)localStorage.ghToken=tok}catch(e){}
  $('#gstok').value='';gsInit();gistSync()}
function gsForget(){try{localStorage.removeItem('ghToken')}catch(e){}gsInit();gsStatus('已清除這台裝置的 Token','warn')}
async function gsCreate(){const tok=$('#gstok').value.trim()||ghTok();if(!tok){gsStatus('請先貼上 Token','err');return}
  try{localStorage.ghToken=tok}catch(e){}
  try{gsStatus('建立中…');
    const r=await fetch('https://api.github.com/gists',{method:'POST',headers:ghHeaders(1),body:JSON.stringify({description:'en_news 單字同步（陌生／熟悉）',
      public:false,files:{[GFILE]:{content:JSON.stringify({updated:Date.now(),words:VS.words})}}})});
    if(!r.ok)throw new Error(r.status===401||r.status===403||r.status===404?'Token 無效或沒有 Gist 寫入權限':'建立失敗（'+r.status+'）');
    const g=await r.json();try{localStorage.gistId=g.id}catch(e){}
    $('#gstok').value='';gsInit();$('#gsnew').hidden=false;$('#gsnewid').textContent=g.id;gsStatus('✓ 已建立並同步','ok')
  }catch(e){gsStatus('✗ '+e.message,'err')}}

/* 立即更新：讀 GitHub Actions 公開 API 顯示執行進度（不需金鑰） */
const RUNS='https://api.github.com/repos/qsceszwdvrdx/en_news/actions/workflows/daily-news.yml/runs?per_page=1';
let runT=null,runWatch=0;try{runWatch=+sessionStorage.runWatch||0}catch(e){}
function ago(t){const m=Math.round((Date.now()-new Date(t))/60000);
  return m<1?'剛剛':m<60?m+' 分鐘前':m<1440?Math.round(m/60)+' 小時前':Math.round(m/1440)+' 天前'}
async function runStatus(){const el=$('#runst'),box=$('#runbox');if(!el)return;clearTimeout(runT);
  try{const r=await fetch(RUNS,{cache:'no-store'});if(!r.ok)throw 0;const x=((await r.json()).workflow_runs||[])[0];
    if(!x){el.textContent='還沒有執行紀錄';return}
    const watching=runWatch&&Date.now()-runWatch<10*60000,mine=new Date(x.created_at)>=runWatch-60000;
    if(x.status!=='completed'){box.dataset.s='run';el.textContent='⏳ 正在產生今天的新聞…（'+ago(x.created_at)+'開始）';runT=setTimeout(runStatus,20000);return}
    if(x.conclusion==='success'){box.dataset.s='ok';
      el.innerHTML=watching&&mine?'✓ 產生完成！網站約 1 分鐘後更新，<a href="javascript:location.reload()">重新整理</a>'
                                 :'✓ 最近一次更新：'+ago(x.updated_at)}
    else{box.dataset.s='fail';el.innerHTML='✗ 最近一次執行失敗（'+ago(x.updated_at)+'）<a href="'+x.html_url+'" target="_blank" rel="noopener">看紀錄</a>'}
    if(watching&&!mine){el.textContent='等待 GitHub 開始執行…（在 GitHub 按下 Run workflow 後會出現）';runT=setTimeout(runStatus,15000)}
  }catch(e){el.textContent='暫時無法取得執行狀態'}}
function runClicked(){runWatch=Date.now();try{sessionStorage.runWatch=runWatch}catch(e){}runT=setTimeout(runStatus,8000)}
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&$('#runst'))runStatus()});

/* 每一天的已讀 / 未讀（打開過該日頁面即算已讀，記在瀏覽器） */
function readMap(){try{return JSON.parse(localStorage.readDays||'{}')}catch(e){return {}}}
function readMark(){const m=readMap(),cur=$('#dayid');
  if(cur&&!m[cur.dataset.day]){m[cur.dataset.day]=Date.now();try{localStorage.readDays=JSON.stringify(m)}catch(e){}}
  $$('.day[data-day]').forEach(a=>{const r=!!m[a.dataset.day],el=a.querySelector('.rd');a.classList.toggle('is-read',r);
    el.className='rd '+(r?'read':'unread');el.textContent=r?'✓ 已讀':'● 未讀';el.title=r?'已打開過':'還沒打開過'})}
"""

WORDS_JS = """
const PAGE=24;let tab='new',shown=PAGE,q='';
function esc(s){return String(s||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function setTab(t){tab=t;shown=PAGE;renderWords()}
function setQ(v){q=v.trim().toLowerCase();shown=PAGE;renderWords()}
function more(){shown+=PAGE;renderWords()}
function row(x){
  /* 精簡列：單字＋發音｜陌生/熟悉 → 中文意思＋音標詞性 → 英文解釋、例句、出現日期（可用上方按鈕開關） */
  return '<div class="v wrow" data-w="'+esc(x.w)+'">'
   +'<div class="v-head"><div class="v-title"><span class="word">'+esc(x.w)+'</span>'
   +'<button class="play sm" onclick="play(this)" data-text="'+esc(x.w)+'" data-src="'+esc(x.a)+'" aria-label="pronounce">'+ICON+'</button></div>'+ST+'</div>'
   +'<div class="w-sum">'+(x.zh?'<span class="zh meaning">'+esc(x.zh)+'</span>':'')
      +(x.kk?'<span class="kk">'+esc(x.kk)+'</span>':'')+(x.pos?'<span class="tag">'+esc(x.pos)+'</span>':'')+'</div>'
   +(x.def?'<p class="v-def">'+esc(x.def)+'</p>':'')
   +(x.ex?'<div class="ex"><button class="play sm" onclick="play(this)" data-text="'+esc(x.ex)+'" data-src="" aria-label="play example">'+PLAYI+'</button>'
      +'<div><p class="en">'+esc(x.ex)+'</p>'+(x.exzh?'<p class="tr zh">'+esc(x.exzh)+'</p>':'')+'</div></div>':'')
   +'<div class="meta">'+(x.d.length?x.d.map(d=>DAYS.has(d[0])?'<a href="'+d[0]+'.html#n'+d[1]+'">'+d[0]+'</a>':'<span title="原新聞已刪除">'+d[0]+'</span>').join('、')
      +(x.d.some(d=>DAYS.has(d[0]))?'':' · 原新聞已刪除'):'舊紀錄（原新聞已刪除）')+'</div></div>'}
function match(x){return !q||x.w.toLowerCase().includes(q)||String(x.zh||'').includes(q)}
function renderWords(){const L={new:[],learned:[]};WORDS.forEach(x=>L[vstate(x.w)].push(x));
  const known=new Set(WORDS.map(x=>vkey(x.w)));
  learnedList().filter(w=>!known.has(w)).forEach(w=>L.learned.push({w,kk:'',pos:'',zh:'',def:'',a:'',d:[]}));
  $('#cnt-new').textContent=L.new.length;$('#cnt-learned').textContent=L.learned.length;
  $$('.tabs button[data-t]').forEach(b=>b.classList.toggle('on',b.dataset.t===tab));
  const list=L[tab].filter(match),vis=list.slice(0,shown);
  $('#wlist').innerHTML=vis.length?vis.map(row).join('')
    :'<p class="empty">'+(q?'找不到符合的單字':tab==='new'?'沒有陌生的單字了 🎉':'還沒有標記熟悉的單字')+'</p>';
  $('#wmore').innerHTML=list.length>shown?'<span>顯示 '+vis.length+' / '+list.length+'</span><button class="pill" onclick="more()">再顯示 '+Math.min(PAGE,list.length-shown)+' 個</button>'
    :list.length>PAGE?'<span>已顯示全部 '+list.length+' 個</span>':'';
  vmark()}
function opt(){const d=$('#opt-def').checked,x=$('#opt-ex').checked;
  document.body.classList.toggle('no-def',!d);document.body.classList.toggle('no-ex',!x);
  try{localStorage.wdef=d?1:0;localStorage.wex=x?1:0}catch(e){}}
window.addEventListener('DOMContentLoaded',()=>{try{$('#opt-def').checked=localStorage.wdef==='1';$('#opt-ex').checked=localStorage.wex!=='0'}catch(e){}opt()});
"""

GAMES_CSS = """
.gtabs{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0 10px;align-items:center}
.gtabs button{border:1px solid var(--line);background:var(--surface);color:var(--fg);border-radius:999px;padding:8px 16px;font:inherit;font-size:.92rem;cursor:pointer}
.gtabs button.on{background:var(--accent);color:var(--accent-fg);border-color:var(--accent)}
.gbox{background:var(--surface);border:1px solid var(--line);border-radius:var(--r);box-shadow:var(--shadow);padding:22px;max-width:640px;margin:0 auto}
.gstat{display:flex;justify-content:space-between;color:var(--muted);font-size:.88rem;margin-bottom:12px}
.gq{text-align:center;margin:10px 0 18px}
.gq .big{font-size:clamp(1.8rem,7vw,2.5rem);font-weight:800;letter-spacing:-.01em}
.gq .sm{color:var(--muted);font-size:.9rem}
.gopts{display:grid;gap:10px}
.gopt{border:1px solid var(--line);background:var(--surface2);color:var(--fg);border-radius:12px;padding:12px 14px;font:inherit;cursor:pointer;text-align:left}
.gopt:hover{border-color:var(--accent)}
.gopt.ok,.mc.ok{background:var(--ok-soft);border-color:var(--ok);color:var(--ok)}
.gopt.bad,.mc.bad{background:#fde8e8;border-color:#e11d48;color:#e11d48}
@media (prefers-color-scheme:dark){.gopt.bad,.mc.bad{background:#3a1820}}
.gfb{min-height:1.6em;text-align:center;margin-top:12px;font-weight:600}
.gin{display:flex;gap:8px;justify-content:center;margin-top:6px}
.gin input{font:inherit;font-size:1.2rem;letter-spacing:.08em;text-align:center;padding:8px 12px;border-radius:12px;border:1px solid var(--line);background:var(--surface2);color:var(--fg);width:min(100%,280px)}
.gbtns{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:14px}
.gend{text-align:center;padding:10px 0}
.gend .big{font-size:2.4rem;font-weight:800}
.mcols{display:grid;grid-template-columns:1fr 1.7fr;gap:10px}.mcols>div{display:grid;gap:10px;align-content:start}
.gdef{font-size:1.15rem;font-weight:600;line-height:1.5}
.mc.df{font-size:.85rem;text-align:left}
.mc{border:1px solid var(--line);background:var(--surface2);color:var(--fg);border-radius:12px;padding:14px 8px;min-height:64px;font:inherit;cursor:pointer;word-break:break-word}
.mc.sel{border-color:var(--accent);background:var(--accent-soft)}
.mc.gone{visibility:hidden}
"""

GAMES_JS = r"""
function esc(s){return String(s||'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function shuf(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
function pool(){return WORDS.filter(x=>x.def&&/^[A-Za-z][A-Za-z '-]*$/.test(x.w)&&vstate(x.w)==='new')}
let game='quiz',G=null;
function setGame(g){game=g;$$('.gtabs button[data-g]').forEach(b=>b.classList.toggle('on',b.dataset.g===g));startGame()}
function startGame(){stopAll();const P=pool();$('#gpool').textContent=P.length+' words';
  if(P.length<6){$('#gbox').innerHTML='<p class="empty">Not enough unfamiliar words left to play. Come back after the next news update!</p>';return}
  if(game==='quiz')qzStart(P);else if(game==='spell')spStart(P);else mtStart(P)}
function endBox(score,total,extra){return '<div class="gend"><div class="big">'+score+' / '+total+'</div><p>'+(extra||'')+'</p>'
  +'<div class="gbtns"><button class="pill runbtn" onclick="startGame()">Play again</button></div></div>'}
function say(w){const b=document.createElement('button');b.dataset.text=w;b.dataset.src='';start(b)}
function blank(x){const r=new RegExp('\\b'+x.w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+'\\w*','ig');return esc(x.ex||'').replace(r,'_____')}
/* Game 1: meaning -> word */
function qzStart(P){G={q:shuf(P).slice(0,10),i:0,s:0,P};qzNext()}
function qzNext(){if(G.i>=G.q.length){$('#gbox').innerHTML=endBox(G.s,G.q.length,G.s>=8?'Excellent!':'Nice try, play again!');return}
  const x=G.q[G.i],same=shuf(G.P.filter(y=>y.w!==x.w&&y.pos===x.pos)),rest=shuf(G.P.filter(y=>y.w!==x.w&&y.pos!==x.pos)),
    opts=shuf([x].concat(same.concat(rest).slice(0,3)));G.cur=x;
  $('#gbox').innerHTML='<div class="gstat"><span>Question '+(G.i+1)+' / '+G.q.length+'</span><span>Score '+G.s+'</span></div>'
   +'<div class="gq"><div class="sm">Which word matches this meaning?'+(x.pos?' ('+esc(x.pos)+')':'')+'</div><div class="gdef">'+esc(x.def)+'</div></div>'
   +'<div class="gopts">'+opts.map(o=>'<button class="gopt" data-w="'+esc(o.w)+'" onclick="qzPick(this)">'+esc(o.w)+'</button>').join('')+'</div><div class="gfb" id="gfb"></div>'}
function qzPick(b){if(G.lock)return;G.lock=1;const ok=b.dataset.w===G.cur.w;if(ok)G.s++;
  $$('.gopt').forEach(o=>{if(o.dataset.w===G.cur.w)o.classList.add('ok')});if(!ok)b.classList.add('bad');
  $('#gfb').textContent=ok?'Correct!':'The answer is "'+G.cur.w+'"';say(G.cur.w);
  setTimeout(()=>{if(game!=='quiz')return;G.lock=0;G.i++;qzNext()},ok?900:1800)}
/* Game 2: spelling (hear the word, read the meaning) */
function spStart(P){G={q:shuf(P).slice(0,10),i:0,s:0};spNext()}
function spNext(){if(G.i>=G.q.length){$('#gbox').innerHTML=endBox(G.s,G.q.length,'Spelling pro!');return}
  const x=G.q[G.i];G.cur=x;G.hint=1;G.tries=0;G.pen=0;
  $('#gbox').innerHTML='<div class="gstat"><span>Question '+(G.i+1)+' / '+G.q.length+'</span><span>Score '+G.s+'</span></div>'
   +'<div class="gq"><div class="sm">Listen and spell the word ('+esc(x.pos)+', '+x.w.length+' letters)</div><div class="gdef">'+esc(x.def)+'</div>'
   +(x.ex?'<div class="sm" style="margin-top:8px;font-style:italic">'+blank(x)+'</div>':'')
   +'<div class="big" id="sphint" style="letter-spacing:.2em;margin-top:10px">'+hintStr()+'</div>'
   +'<button class="pill" onclick="say(G.cur.w)">🔊 Listen again</button></div>'
   +'<div class="gin"><input id="spin" autocomplete="off" autocapitalize="off" spellcheck="false" onkeydown="if(event.key===\'Enter\')spCheck()"></div>'
   +'<div class="gbtns"><button class="pill runbtn" onclick="spCheck()">Check</button><button class="pill" onclick="spHint()">💡 Hint</button><button class="pill" onclick="spSkip()">Skip</button></div><div class="gfb" id="gfb"></div>';
  $('#spin').focus();say(x.w)}
function hintStr(){const w=G.cur.w;return w.split('').map((c,i)=>i<G.hint||c===' '||c==='-'?c:'_').join('')}
function spHint(){if(G.hint<G.cur.w.length-1){G.hint++;G.pen=1;$('#sphint').textContent=hintStr()}$('#spin').focus()}
function spCheck(){const v=$('#spin').value.trim().toLowerCase();if(!v)return;
  if(v===G.cur.w.toLowerCase()){if(!G.pen&&!G.tries)G.s++;$('#gfb').textContent='Correct! '+G.cur.w;setTimeout(()=>{if(game!=='spell')return;G.i++;spNext()},900)}
  else{G.tries++;$('#gfb').textContent='Not quite, try again';$('#spin').select()}}
function spSkip(){$('#gfb').textContent='Answer: '+G.cur.w;setTimeout(()=>{if(game!=='spell')return;G.i++;spNext()},1400)}
/* Game 3: match word <-> meaning */
function mtStart(P){G={P:shuf(P),round:0,time:Date.now(),miss:0};mtRound()}
function mtRound(){const set=G.P.slice(G.round*5,G.round*5+5);
  if(set.length<4){const t=Math.round((Date.now()-G.time)/1000);$('#gbox').innerHTML=endBox(G.round*5,G.round*5,'Time: '+t+'s · Mistakes: '+G.miss);return}
  G.set=set;G.left=set.length;G.sel=null;
  const card=(k,t,e)=>'<button class="mc'+(e?'':' df')+'" data-k="'+esc(k)+'" data-e="'+e+'" onclick="mtPick(this)">'+esc(t)+'</button>';
  $('#gbox').innerHTML='<div class="gstat"><span>Set '+(G.round+1)+' · match each word with its meaning</span><span id="mmiss">Mistakes '+G.miss+'</span></div>'
   +'<div class="mcols"><div>'+shuf(set).map(x=>card(x.w,x.w,1)).join('')+'</div><div>'+shuf(set).map(x=>card(x.w,x.def,0)).join('')+'</div></div><div class="gfb" id="gfb"></div>'}
function mtPick(b){if(G.lock||b.classList.contains('gone'))return;
  if(b.dataset.e==='1')say(b.dataset.k);
  if(G.sel&&G.sel!==b&&G.sel.dataset.e===b.dataset.e){G.sel.classList.remove('sel');G.sel=null}
  if(!G.sel){G.sel=b;b.classList.add('sel');return}
  if(G.sel===b){b.classList.remove('sel');G.sel=null;return}
  const a=G.sel;G.sel=null;a.classList.remove('sel');
  if(a.dataset.k===b.dataset.k){a.classList.add('ok');b.classList.add('ok');G.lock=1;
    setTimeout(()=>{if(game!=='match')return;a.classList.add('gone');b.classList.add('gone');G.lock=0;if(--G.left===0){G.round++;mtRound()}},400)}
  else{G.miss++;a.classList.add('bad');b.classList.add('bad');G.lock=1;
    setTimeout(()=>{a.classList.remove('bad');b.classList.remove('bad');G.lock=0;const s=$('#mmiss');if(s)s.textContent='Mistakes '+G.miss},500)}}
window.addEventListener('DOMContentLoaded',startGame);
"""

# 陌生＝月亮（夜晚、看不清楚）；熟悉＝太陽（白天、看得清楚）
ICON_NEW = '<svg class="i" viewBox="0 0 24 24"><path d="M20.5 14.8A8.8 8.8 0 0 1 9.2 3.5a8.8 8.8 0 1 0 11.3 11.3z"/></svg>'
ICON_DONE = ('<svg class="i" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4.6"/>'
             '<path d="M12 1.8v2.6M12 19.6v2.6M1.8 12h2.6M19.6 12h2.6M4.8 4.8l1.8 1.8M17.4 17.4l1.8 1.8M4.8 19.2l1.8-1.8M17.4 6.6l1.8-1.8" '
             'stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg>')
# 陌生 / 熟悉 的切換按鈕（icon；滑鼠移上去有文字提示）
ST = (f'<span class="seg st"><button data-s="new" title="陌生" aria-label="陌生">{ICON_NEW}</button>'
      f'<button data-s="learned" title="熟悉" aria-label="熟悉">{ICON_DONE}</button></span>')

ICON_PLAY = '<svg class="i tri" viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg><svg class="i pause" viewBox="0 0 24 24"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'
ICON_SPK = '<svg class="i tri" viewBox="0 0 24 24"><path d="M3 10v4h4l5 4V6L7 10H3zm13.5 2A4.5 4.5 0 0 0 14 8v8a4.5 4.5 0 0 0 2.5-4zM14 3.2v2.1a7 7 0 0 1 0 13.4v2.1a9 9 0 0 0 0-17.6z"/></svg><svg class="i pause" viewBox="0 0 24 24"><path d="M6 5h4v14H6zm8 0h4v14h-4z"/></svg>'


def e(s: str) -> str:
    return html.escape(s or "", quote=True)


def pbtn(text: str, src: str | None, icon: str = ICON_PLAY, cls: str = "play", label: str = "play") -> str:
    return (f'<button class="{cls}" onclick="play(this)" data-text="{e(text)}" data-src="{e(src or "")}" '
            f'aria-label="{label}">{icon}</button>')


GIST_ID = ""  # 由 site_gen 依 config.yaml 的 vocab_sync.gist_id 設定


def page(title: str, body: str, desc: str = "") -> str:
    return f"""<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="color-scheme" content="light dark">
<meta name="description" content="{e(desc)}"><title>{e(title)}</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Crect width='100' height='100' rx='22' fill='%234f46e5'/%3E%3Ctext x='50' y='68' font-size='56' text-anchor='middle' fill='white' font-family='sans-serif' font-weight='700'%3EN%3C/text%3E%3C/svg%3E">
<style>{CSS}</style></head><body><div class="wrap">{body}</div><script>const GIST={json.dumps(GIST_ID)};{JS}</script></body></html>"""


def date_label(d: str) -> tuple[str, str]:
    dt = datetime.strptime(d, "%Y-%m-%d")
    return f"{dt.month}月{dt.day}日", f"{dt.year} · 週{WEEK[dt.weekday()]}"


def render_day(data: dict, audio: dict, prev: str | None, nxt: str | None) -> str:
    d = data["date"]
    big, small = date_label(d)
    nav = (f'<a class="pill" href="{prev or "#"}{".html" if prev else ""}" aria-disabled="{"false" if prev else "true"}">← 前一天</a>'
           f'<a class="pill" href="{nxt or "#"}{".html" if nxt else ""}" aria-disabled="{"false" if nxt else "true"}">後一天 →</a>')
    p = [
        '<div class="top"><a class="brand" href="index.html">每日新聞 × 單字<small>Daily News &amp; Vocabulary</small></a>'
        f'<div class="daynav"><a class="pill" href="games.html">🎮 小遊戲</a><a class="pill" href="words.html">📚 我的單字</a>{nav}</div></div>',
        f'<div class="hero"><h1>{e(big)}</h1><p class="sub">{e(small)} · {len(data["items"])} 則新聞 · '
        f'{sum(len(i["vocab"]) for i in data["items"])} 個單字</p></div>',
        '<div class="bar"><div class="bar-in">'
        '<button class="pill" id="all" onclick="playAll()">▶ 連播全部摘要</button>'
        '<label class="toggle"><input type="checkbox" id="zh" checked onchange="mode()">顯示中文</label>'
        '<label class="toggle"><input type="checkbox" id="quiz" onchange="mode()">單字自測</label>'
        '<span class="spacer"></span>'
        '<span class="seg" aria-label="speed"><button data-v="0.8" onclick="setSpeed(0.8,this)">0.8×</button>'
        '<button class="on" data-v="1" onclick="setSpeed(1,this)">1×</button>'
        '<button data-v="1.2" onclick="setSpeed(1.2,this)">1.2×</button></span>'
        '</div></div>',
        '<div class="hint"><span>🧠 自測中：中文意思與例句翻譯已模糊，點一下顯示答案（需開啟「顯示中文」）</span>'
        '<button class="pill" onclick="revealAll()">全部顯示</button></div>',
        '<nav class="chips">' + "".join(
            f'<a class="chip" href="#n{i}"><b>{i}</b><span>{e(it["title_en"])}</span></a>'
            for i, it in enumerate(data["items"], 1)) + "</nav>",
    ]
    for i, it in enumerate(data["items"], 1):
        src = data["news"][i - 1] if i - 1 < len(data["news"]) else {}
        source = (f'<div class="src">來源 <a href="{e(src["link"])}" target="_blank" rel="noopener">{e(src["source"])} ↗</a></div>'
                  if src else "")
        s_audio = audio.get(f"n{i}-summary")
        p.append(f'<article class="card" id="n{i}"><div class="card-h"><div class="num">{i}</div><div>'
                 f'<h2>{e(it["title_en"])}</h2><div class="zh">{e(it["title_zh"])}</div>{source}</div></div>')
        p.append('<div class="sec"><div class="lbl">Summary '
                 f'<button class="playlbl sumbtn" onclick="play(this)" data-text="{e(it["summary_en"])}" data-src="{e(s_audio or "")}">'
                 f'<span class="play">{ICON_PLAY}</span>聽摘要</button></div>'
                 f'<div class="read">{e(it["summary_en"])}</div><div class="read-zh zh">{e(it["summary_zh"])}</div></div>')
        p.append('<div class="sec"><div class="why"><div class="lbl" style="margin:0">💡 Why it matters</div>'
                 f'<p>{e(it["why_important_en"])}</p><p class="zh">{e(it["why_important_zh"])}</p></div></div>')
        p.append('<div class="sec"><div class="lbl">Vocabulary</div><div class="vgrid">')
        for j, v in enumerate(it["vocab"], 1):
            toeic = '<span class="tag toeic">TOEIC</span>' if v["toeic_common"] else ""
            syn = "".join(f"<em>{e(x)}</em>" for x in v["synonyms"][:2])
            col = "".join(f"<em>{e(x)}</em>" for x in v["collocations"][:2])
            rel = ""
            if syn:
                rel += f"<dt>同義</dt><dd>{syn}</dd>"
            if col:
                rel += f"<dt>搭配</dt><dd>{col}</dd>"
            # 版面：標題列（單字＋發音｜陌生/熟悉）→ 音標詞性 → 中文意思（主）＋英文解釋（次）→ 例句 → 同義/搭配
            p.append(
                f'<div class="v" data-w="{e(v["word"])}">'
                f'<div class="v-head"><div class="v-title"><span class="word">{e(v["word"])}</span>'
                f'{pbtn(v["word"], audio.get(f"n{i}-w{j}"), ICON_SPK, "play sm", "pronounce")}</div>{ST}</div>'
                f'<div class="v-meta"><span class="kk">{e(v["kk"])}</span><span class="tag">{e(v["pos"])}</span>{toeic}</div>'
                f'<div class="v-mean"><div class="zh"><span class="meaning hide-q">{e(v["meaning_zh"])}</span></div>'
                f'<p class="v-def">{e(v["definition_en"])}</p></div>'
                f'<div class="ex">{pbtn(v["sentence_en"], audio.get(f"n{i}-w{j}-ex"), ICON_PLAY, "play sm", "play example")}'
                f'<div><p class="en">{e(v["sentence_en"])}</p><p class="tr zh hide-q">{e(v["sentence_zh"])}</p></div></div>'
                + (f'<dl class="rel">{rel}</dl>' if rel else "") + '</div>')
        p.append("</div></div></article>")
    p.append(f'<i id="dayid" data-day="{e(d)}" hidden></i>')
    p.append('<div class="foot">語音由 edge-tts 產生 ·<a href="https://github.com/qsceszwdvrdx/en_news">GitHub</a></div>')
    return page(f"{big} 每日新聞 × 單字", "".join(p), "每日英文新聞摘要、語音與多益單字")


def render_index(days: list[tuple[str, list[str], int]]) -> str:
    cards = []
    for k, (d, titles, nvocab) in enumerate(days):
        big, small = date_label(d)
        badge = '<span class="badge">最新</span>' if k == 0 else ""
        lis = "".join(f"<li>{e(t)}</li>" for t in titles[:5])
        cards.append(f'<a class="day" href="{d}.html" data-day="{d}"><div class="day-h"><b>{e(big)}</b><span>{e(small)}</span>{badge}'
                     '<span class="rd unread">● 未讀</span>'
                     f'<span class="spacer"></span><span>{nvocab} 個單字</span></div><ol>{lis}</ol></a>')
    body = ('<div class="top"><span class="brand">每日新聞 × 單字<small>Daily News &amp; Vocabulary</small></span>'
            '<div class="daynav"><a class="pill" href="games.html">🎮 小遊戲</a><a class="pill" href="words.html">📚 我的單字</a></div></div>'
            '<div class="hero"><h1>每天 5 則英文新聞<br>邊讀邊學多益單字</h1>'
            '<p class="sub">每天台灣時間 04:07 自動更新 · 英文語音 · 中英對照 · 單字自測</p></div>'
            '<div class="runbox" id="runbox"><div class="runinfo"><b>想現在就看今天的新聞？</b>'
            '<span id="runst">讀取執行狀態中…</span>'
            '<small>按下後會開啟 GitHub，點右側 <b>Run workflow</b> → <b>Run workflow</b>；約 3 分鐘完成，這裡會自動顯示進度。'
            '同一天重跑會覆蓋當天內容。</small></div>'
            '<a class="pill runbtn" href="https://github.com/qsceszwdvrdx/en_news/actions/workflows/daily-news.yml" '
            'target="_blank" rel="noopener" onclick="runClicked()">⟳ 立即更新今天新聞</a></div>'
            f'<div class="days">{"".join(cards)}</div>'
            '<div class="foot"><a href="https://github.com/qsceszwdvrdx/en_news">GitHub</a></div>')
    return page("每日新聞 × 單字學習", body, "每天 5 則英文新聞、語音、多益單字")


def render_words(words: list[dict], days: list[str]) -> str:
    """我的單字：永久單字庫的所有單字，分成「陌生 / 熟悉」兩個分頁。days＝目前仍存在的日期（可連結）。"""
    import json
    data = json.dumps(words, ensure_ascii=False).replace("</", "<\\/")
    days_js = json.dumps(days)
    icon = json.dumps(ICON_SPK)
    body = ('<div class="top"><a class="brand" href="index.html">每日新聞 × 單字<small>Daily News &amp; Vocabulary</small></a>'
            '<div class="daynav"><a class="pill" href="games.html">🎮 小遊戲</a><a class="pill" href="index.html">← 回首頁</a></div></div>'
            '<div class="hero"><h1>我的單字</h1><p class="sub">標記為「熟悉」的單字，之後產生單字時會盡量避開，多選陌生的單字</p></div>'
            f'<div class="tabs"><button data-t="new" onclick="setTab(\'new\')" title="陌生">{ICON_NEW}陌生<b id="cnt-new">0</b></button>'
            f'<button data-t="learned" onclick="setTab(\'learned\')" title="熟悉">{ICON_DONE}熟悉<b id="cnt-learned">0</b></button><span class="spacer"></span>'
            '<label class="toggle"><input type="checkbox" id="opt-def" onchange="opt()">英文解釋</label>'
            '<label class="toggle"><input type="checkbox" id="opt-ex" checked onchange="opt()">例句</label>'
            '<label class="toggle"><input type="checkbox" id="zh" checked onchange="mode()">顯示中文</label></div>'
            '<div class="wtools"><input type="search" id="wq" placeholder="搜尋單字或中文…" oninput="setQ(this.value)" autocomplete="off"></div>'
            '<div class="wlist" id="wlist"></div><div class="wmore" id="wmore"></div>'
            '<details class="gsbox"><summary>☁️ 跨裝置同步 <span id="gsst" class="gsst"></span></summary>'
            '<p class="gshelp">每次點月亮／太陽，幾秒內會自動存到你的私人 Gist；其他裝置打開網站就會套用，每天產生單字時也會避開「熟悉」的字。'
            '每台裝置貼一次 Token 就能上傳標記；沒貼 Token 的裝置仍可讀取、但標記不會上傳。</p>'
            '<label>Gist ID<input id="gsid" placeholder="例如 3f1c…（32 個英數字）" autocomplete="off" spellcheck="false"></label>'
            '<label>GitHub Token（只存在這台裝置，不會上傳）<input id="gstok" type="password" autocomplete="off" spellcheck="false"></label>'
            '<div class="gsbtns"><button class="pill runbtn" onclick="gsSave()">儲存並同步</button>'
            '<button class="pill" onclick="gsCreate()">還沒有 Gist？建立一個</button>'
            '<button class="pill" onclick="gsForget()">清除這台裝置的 Token</button></div>'
            '<p id="gsnew" class="gsnew" hidden>已建立 Gist，ID：<code id="gsnewid"></code><br>請把這個 ID 告訴 Claude（或填入 config.yaml 的 '
            '<code>vocab_sync.gist_id</code>），其他裝置和每天產生單字才會用同一份紀錄。</p>'
            '<p class="gshelp">手動備份：<button class="pill" onclick="ghSync()">⇪ 存一份到 GitHub repo</button> '
            '<button class="pill" onclick="copyLearned(this)">複製熟悉清單</button></p></details>'
            f'<script>const WORDS={data};const DAYS=new Set({days_js});const ICON={icon};const PLAYI={json.dumps(ICON_PLAY)};const ST={json.dumps(ST)};{WORDS_JS}</script>')
    return page("我的單字 · 每日新聞 × 單字", body, "陌生與熟悉的單字清單")


def render_games(words: list[dict]) -> str:
    """單字小遊戲：選擇題、拼字、配對。題庫＝永久單字庫（可只玩「陌生」單字）。"""
    data = json.dumps(words, ensure_ascii=False).replace("</", "<\\/")
    body = ('<div class="top"><a class="brand" href="index.html">每日新聞 × 單字<small>Daily News &amp; Vocabulary</small></a>'
            '<div class="daynav"><a class="pill" href="words.html">📚 My words</a><a class="pill" href="index.html">← Home</a></div></div>'
            '<div class="hero"><h1>Word Games</h1><p class="sub">Practice your words in English: quiz, spelling and matching</p></div>'
            '<div class="gtabs"><button data-g="quiz" onclick="setGame(\'quiz\')">🎯 Meaning Quiz</button>'
            '<button data-g="spell" onclick="setGame(\'spell\')">⌨️ Spelling</button>'
            '<button data-g="match" onclick="setGame(\'match\')">🃏 Matching</button><span class="spacer"></span>'
            ''
            '<span class="sub" id="gpool" style="font-size:.85rem"></span></div>'
            '<div class="gbox" id="gbox"></div>'
            f'<script>const WORDS={data};const ST="";function renderWords(){{}}{GAMES_JS}'
            "document.querySelector('.gtabs button[data-g=quiz]').classList.add('on');</script>")
    return page("Word Games", body, "English word games").replace("</style>", GAMES_CSS + "</style>", 1)
