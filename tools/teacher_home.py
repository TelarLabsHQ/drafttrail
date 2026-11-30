"""DraftTrail teacher home (/my-tasks/) and the daily 5-minute write (/daily-write/).
Everything is kept in this browser only (localStorage keys starting with "drafttrail-")."""
import json

MYTASKS = r'''<div class="mt" id="mt">
 <div class="mt-head"><a class="btn btn-big" href="/set-up/">+ New writing task</a><a class="btn btn-ghost" href="/review/">Review files</a>
  <label class="mt-f">Class <select id="mtCls"><option value="">All classes</option></select></label>
  <label class="mt-f"><input type="checkbox" id="mtOld"> Show finished</label></div>
 <div id="mtList"></div>
 <details class="mt-bk"><summary>💾 Backup or move to another computer</summary>
  <p class="note">Your tasks, review marks and daily writes are saved in this browser only. Download a backup to keep them safe or open them on another computer.</p>
  <div class="mt-btns"><button type="button" class="btn" id="mtBackup">⬇ Download backup</button><label class="btn btn-ghost">⬆ Restore from a backup file<input type="file" id="mtRestore" accept=".json,application/json" hidden></label><span class="note" id="mtBInfo"></span></div>
 </details>
</div>
<style>
.mt-head{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:8px 0 16px}
.mt-f{display:flex;gap:6px;align-items:center;font-weight:600;font-size:15px}
.mt-f select{min-height:42px;border-radius:10px;border:1px solid var(--line);padding:0 10px;font:inherit}
.mt-card{border:1px solid var(--line);border-radius:14px;padding:16px;margin:0 0 12px;background:var(--card)}
.mt-card.old{opacity:.65}
.mt-top{display:flex;flex-wrap:wrap;gap:8px;align-items:baseline}
.mt-top h3{margin:0;font-size:19px;flex:1 1 300px}
.mt-pill{font-size:13px;font-weight:700;border-radius:999px;padding:3px 10px;background:var(--bg);white-space:nowrap}
.mt-pill.due{background:#FFF3D6;color:#8A5A00}.mt-pill.late{background:#FDE7E9;color:var(--badge)}.mt-pill.ok{background:#E3F4EA;color:#1D6B40}
.mt-meta{font-size:14px;color:var(--muted);margin:6px 0 10px}
.mt-prog{height:8px;border-radius:9px;background:var(--line);overflow:hidden;margin:4px 0 12px;max-width:420px}.mt-prog i{display:block;height:100%;background:var(--brand)}
.mt-btns{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.mt-btns .btn,.mt-btns button{font-size:15px}
.mt-card button.x{background:none;border:0;color:var(--muted);cursor:pointer;font:inherit;font-size:14px;margin-left:auto}
.mt-empty{border:2px dashed var(--line);border-radius:14px;padding:26px;text-align:center}
.mt-bk{margin-top:22px}.mt-bk summary{cursor:pointer;font-weight:700}
</style>
<script>(function(){
var $=function(i){return document.getElementById(i)};
function get(k,d){try{var v=JSON.parse(localStorage.getItem(k)||'null');return v==null?d:v}catch(e){return d}}
function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function days(d){if(!d)return null;var a=new Date(d+'T00:00:00'),b=new Date();b.setHours(0,0,0,0);return Math.round((a-b)/864e5)}
function dueTxt(d){var n=days(d);if(n==null)return'';var f=new Date(d+'T00:00:00').toLocaleDateString([], {weekday:'short',month:'short',day:'numeric'});
 return n<0?['late','Was due '+f]:n===0?['due','Due today']:n===1?['due','Due tomorrow']:n<7?['due','Due '+f]:['','Due '+f]}
function render(){
 var L=get('drafttrail-tasks',[]),R=get('drafttrail-review',{}),cls=$('mtCls').value,old=$('mtOld').checked;
 var C=[];L.forEach(function(t){if(t.cls&&C.indexOf(t.cls)<0)C.push(t.cls)});
 $('mtCls').innerHTML='<option value="">All classes</option>'+C.map(function(c){return'<option'+(c===cls?' selected':'')+'>'+esc(c)+'</option>'}).join('');
 var V=L.filter(function(t){return(!cls||t.cls===cls)&&(old||!t.done)});
 V.sort(function(a,b){var x=days(a.due),y=days(b.due);if(x==null&&y==null)return b.created-a.created;if(x==null)return 1;if(y==null)return-1;return x-y});
 if(!L.length){$('mtList').innerHTML='<div class="mt-empty"><p><b>No tasks yet.</b></p><p class="note">Each writing task you create on <a href="/set-up/">Set up a task</a> is saved here, with its link, class and due date, so you can share it again, reuse it for another class, and see how many files you’ve checked.</p><a class="btn" href="/set-up/">Create your first task</a></div>';return}
 if(!V.length){$('mtList').innerHTML='<p class="note">No open tasks'+(cls?' for '+esc(cls):'')+'. Tick “Show finished” to see older ones.</p>';return}
 $('mtList').innerHTML=V.map(function(t){
  var r=R[(t.title||'').trim()]||{},names=Object.keys(r),seen=names.length,chk=names.filter(function(n){return r[n].checked}).length,d=dueTxt(t.due);
  var prog=seen?'<div class="mt-meta">'+chk+' of '+seen+' file'+(seen===1?'':'s')+' checked'+(chk===seen?' ✓':'')+'</div><div class="mt-prog"><i style="width:'+Math.round(chk/seen*100)+'%"></i></div>':'<div class="mt-meta">No files opened yet.</div>';
  return'<div class="mt-card'+(t.done?' old':'')+'"><div class="mt-top"><h3>'+esc(t.title)+'</h3>'+(t.cls?'<span class="mt-pill">'+esc(t.cls)+'</span>':'')+(d?'<span class="mt-pill '+d[0]+'">'+esc(d[1])+'</span>':'')+(t.done?'<span class="mt-pill ok">Finished</span>':'')+'</div>'
  +prog+'<div class="mt-btns"><button type="button" class="btn" data-copy="'+t.id+'">Copy student link</button><a class="btn btn-ghost" href="/review/?task='+encodeURIComponent(t.title)+'">Review files</a><a class="btn btn-ghost" href="/set-up/?from='+t.id+'">Reuse for another class</a><button type="button" class="btn btn-ghost" data-done="'+t.id+'">'+(t.done?'Reopen':'Mark finished')+'</button><button type="button" class="x" data-del="'+t.id+'">Delete</button></div></div>'}).join('');
}
$('mtList').addEventListener('click',function(e){
 var b=e.target,L=get('drafttrail-tasks',[]),id=b.dataset.copy||b.dataset.done||b.dataset.del,t=L.filter(function(x){return x.id===id})[0];if(!t)return;
 if(b.dataset.copy){var done=function(){b.textContent='Copied ✓';setTimeout(function(){b.textContent='Copy student link'},2000)};if(navigator.clipboard)navigator.clipboard.writeText(t.link).then(done,function(){prompt('Copy this link:',t.link)});else prompt('Copy this link:',t.link);return}
 if(b.dataset.done){t.done=!t.done;put('drafttrail-tasks',L);render();return}
 if(b.dataset.del){if(b.dataset.sure){put('drafttrail-tasks',L.filter(function(x){return x.id!==id}));render()}else{b.dataset.sure=1;b.textContent='Delete? Tap again';setTimeout(function(){if(b.isConnected){b.textContent='Delete';delete b.dataset.sure}},3000)}}
});
$('mtCls').onchange=render;$('mtOld').onchange=render;
$('mtBackup').onclick=function(){var o={app:'DraftTrail',saved:new Date().toISOString(),data:{}};try{for(var i=0;i<localStorage.length;i++){var k=localStorage.key(i);if(/^drafttrail-/.test(k))o.data[k]=localStorage.getItem(k)}}catch(e){}
 var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([JSON.stringify(o)],{type:'application/json'}));a.download='drafttrail-teacher-backup-'+new Date().toISOString().slice(0,10)+'.json';document.body.appendChild(a);a.click();a.remove();$('mtBInfo').textContent='Backup saved.'};
$('mtRestore').onchange=function(){var f=this.files[0];if(!f)return;var r=new FileReader();r.onload=function(){try{var o=JSON.parse(r.result);if(o.app!=='DraftTrail'||!o.data)throw 0;var n=0;for(var k in o.data)if(/^drafttrail-/.test(k)){localStorage.setItem(k,o.data[k]);n++}$('mtBInfo').textContent='Restored '+n+' items.';render()}catch(e){$('mtBInfo').textContent='That file isn’t a DraftTrail backup.'}};r.readAsText(f);this.value=''};
render();
})();</script>'''

MYTASKS_TEXT = '''<h2>How My tasks works</h2>
<ol><li><b>Create a task</b> on <a href="/set-up/">Set up a task</a>. Add the class and due date if you like. It’s saved here automatically.</li>
<li><b>Share the link</b> with your class, for example in Google Classroom, Messenger or your school LMS. Tap <b>Copy student link</b> to share it again any time.</li>
<li><b>Review the files:</b> tap <b>Review files</b>, open all the students’ .drafttrail files at once and see the whole class in one table. Tick each file as checked, and this page shows how many are left.</li>
<li><b>Reuse it next time:</b> teaching the same lesson to another section? <b>Reuse for another class</b> copies the task with its settings, ready for a new class name and due date.</li></ol>
<h2>Private by design</h2>
<p>Your tasks and review marks are saved only in this browser. Nothing is uploaded and there’s no account. Students’ writing stays in the files they hand in. To move to another computer, use <b>Download backup</b> and <b>Restore</b>.</p>'''

DAILY_HEAD = '<h1>Today’s 5-minute write</h1><p class="lead">A new writing prompt every day. Set the timer, write without stopping, and build a writing streak. Great as a bell-ringer at the start of class.</p>'

DAILY = r'''<div class="dw" id="dw">
 <div class="dw-stage" id="dwStage"><button type="button" class="dw-fs" id="dwFs">⛶ Show on projector</button>
  <div class="dw-date" id="dwDate"></div>
  <div class="dw-q" id="dwQ"></div>
  <div class="dw-timer" id="dwTime">5:00</div>
  <button type="button" class="dw-start" id="dwStart">▶ Start timer</button>
 </div>
 <div class="dw-ctl">
  <div class="dw-seg" id="dwBand"><button type="button" data-v="Elementary">Elementary</button><button type="button" data-v="Middle school">Middle school</button><button type="button" data-v="High school">High school</button></div>
  <div class="dw-seg" id="dwMin"><button type="button" data-v="3">3 min</button><button type="button" data-v="5">5 min</button><button type="button" data-v="10">10 min</button></div>
  <button type="button" class="dw-o" id="dwOther">🔀 Another prompt</button>
 </div>
 <textarea id="dwText" placeholder="Start typing (or tap Start timer). Don’t stop to fix mistakes, just keep writing!" spellcheck="true"></textarea>
 <div class="dw-bar"><span id="dwWords">0 words</span><span class="dw-streak" id="dwStreak"></span><button type="button" class="dw-go" id="dwSave">✓ Save to my journal</button></div>
 <p class="dw-msg" id="dwMsg" hidden></p>
 <details class="dw-j" id="dwJ"><summary id="dwJSum">📓 My writing journal</summary><div id="dwJList"></div><button type="button" class="dw-o" id="dwJDl">⬇ Download my journal</button></details>
</div>
<style>
.dw{margin:8px 0 34px}
.dw-stage{position:relative;background:var(--brand);color:#fff;border-radius:18px;padding:46px 22px 24px;text-align:center}
.dw-stage:fullscreen{display:flex;flex-direction:column;justify-content:center;padding:6vh 7vw;border-radius:0}
.dw-fs{position:absolute;top:12px;right:12px;background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,.5);border-radius:999px;padding:6px 12px;font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.dw-date{font-size:14px;letter-spacing:.06em;text-transform:uppercase;opacity:.8}
.dw-q{font-family:var(--head);font-weight:800;font-size:clamp(22px,3.4vw,34px);line-height:1.25;margin:12px auto 14px;max-width:860px}
.dw-stage:fullscreen .dw-q{font-size:clamp(32px,5vw,64px)}
.dw-timer{font-family:var(--head);font-weight:800;font-size:clamp(36px,6vw,56px);font-variant-numeric:tabular-nums}
.dw-stage:fullscreen .dw-timer{font-size:clamp(56px,10vw,120px);margin-top:3vh}
.dw-timer.end{color:#FFD27A}
.dw-start{margin-top:10px;font:inherit;font-weight:700;font-size:16px;background:#fff;color:var(--brand);border:0;border-radius:999px;padding:9px 20px;cursor:pointer}.dw-start[hidden]{display:none}
.dw-stage:fullscreen .dw-start{font-size:22px;padding:12px 28px;align-self:center}
.dw-ctl{display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:center;margin:14px 0}
.dw-seg{display:flex;gap:4px;background:var(--bg);border:1px solid var(--line);border-radius:999px;padding:3px;flex-wrap:wrap}
.dw-seg button{border:0;background:none;border-radius:999px;padding:7px 12px;font:inherit;font-weight:700;font-size:14px;color:var(--muted);cursor:pointer}.dw-seg button.on{background:var(--brand);color:#fff}
.dw-o{font:inherit;font-weight:700;font-size:14px;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 14px;cursor:pointer}
.dw textarea{width:100%;min-height:220px;border:2px solid var(--line);border-radius:14px;padding:14px 16px;font:18px/1.6 var(--body);box-sizing:border-box;background:#fff}
.dw textarea:focus{outline:none;border-color:var(--brand)}
.dw-bar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-top:10px;font-weight:700}
.dw-streak{color:#B45309}
.dw-go{margin-left:auto;font:inherit;font-weight:700;border:0;background:var(--brand);color:#fff;border-radius:999px;padding:10px 18px;cursor:pointer}
.dw-msg{background:#E3F4EA;color:#1D6B40;border-radius:12px;padding:12px 14px;font-weight:600}
.dw-j{margin-top:16px;border:1px solid var(--line);border-radius:14px;padding:12px 16px;background:var(--card)}
.dw-j summary{cursor:pointer;font-weight:700}
.dw-e{border-top:1px solid var(--line);padding:10px 0}.dw-e b{display:block;font-size:14px}.dw-e p{margin:4px 0 0;white-space:pre-wrap;font-size:15px}.dw-e small{color:var(--muted)}
</style>
<script>(function(){
var P=__PROMPTS__,$=function(i){return document.getElementById(i)};
function get(k,d){try{var v=JSON.parse(localStorage.getItem(k)||'null');return v==null?d:v}catch(e){return d}}
function put(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function ymd(d){d=d||new Date();return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
var S=get('drafttrail-daily',{band:'Middle school',min:5,journal:[],draft:{}});S.journal=S.journal||[];S.draft=S.draft||{};
var today=ymd(),dayN=Math.floor(new Date(today+'T00:00:00').getTime()/864e5),shift=0;
function prompt(){var L=P[S.band]||P['Middle school'];return L[((dayN*7+shift*3)%L.length+L.length)%L.length]}
var start=0,timer=0,left=S.min*60;
function fmt(s){return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function words(){var t=$('dwText').value.trim();return t?t.split(/\s+/).length:0}
function streak(){var d=S.journal.map(function(x){return x.d}),n=0,c=new Date();if(d.indexOf(ymd(c))<0)c.setDate(c.getDate()-1);while(d.indexOf(ymd(c))>-1){n++;c.setDate(c.getDate()-1)}return n}
function ui(){
 [].forEach.call($('dwBand').children,function(b){b.classList.toggle('on',b.dataset.v===S.band)});
 [].forEach.call($('dwMin').children,function(b){b.classList.toggle('on',+b.dataset.v===S.min)});
 $('dwDate').textContent=(shift?'Bonus prompt · ':'Prompt of the day · ')+new Date().toLocaleDateString([], {weekday:'long',month:'long',day:'numeric'});
 $('dwQ').textContent=prompt();
 if(!start){left=S.min*60;$('dwTime').textContent=fmt(left);$('dwTime').classList.remove('end');$('dwStart').hidden=false}
 var k=streak();$('dwStreak').textContent=k?'🔥 '+k+'-day streak':'';
 $('dwWords').textContent=words()+' words';
 var J=S.journal.slice().reverse();$('dwJSum').textContent='📓 My writing journal ('+J.length+')';
 $('dwJList').innerHTML=J.length?J.slice(0,60).map(function(x){return'<div class="dw-e"><b>'+esc(x.q)+'</b><small>'+new Date(x.d+'T00:00:00').toLocaleDateString([], {month:'short',day:'numeric',year:'numeric'})+' · '+x.w+' words</small><p>'+esc(x.t)+'</p></div>'}).join(''):'<p class="note">Your saved writes will appear here. They stay on this device.</p>';
}
function tick(){left=Math.max(0,S.min*60-Math.floor((Date.now()-start)/1000));$('dwTime').textContent=left?fmt(left):'Time’s up!';if(!left){clearInterval(timer);$('dwTime').classList.add('end');try{var A=new(window.AudioContext||window.webkitAudioContext)(),o=A.createOscillator(),g=A.createGain();o.frequency.value=660;o.connect(g);g.connect(A.destination);g.gain.setValueAtTime(.2,A.currentTime);g.gain.exponentialRampToValueAtTime(.001,A.currentTime+1.2);o.start();o.stop(A.currentTime+1.2)}catch(e){}}}
function go(){if(start)return;start=Date.now();timer=setInterval(tick,250);$('dwStart').hidden=true}
$('dwStart').onclick=go;
$('dwText').addEventListener('input',function(){if(!start&&this.value.trim())go();$('dwWords').textContent=words()+' words';S.draft={d:today,q:prompt(),t:this.value};put('drafttrail-daily',S)});
$('dwBand').onclick=function(e){var v=e.target.dataset.v;if(!v||start)return;S.band=v;shift=0;put('drafttrail-daily',S);ui()};
$('dwMin').onclick=function(e){var v=+e.target.dataset.v;if(!v||start)return;S.min=v;put('drafttrail-daily',S);ui()};
$('dwOther').onclick=function(){if(start&&!confirmReset())return;shift++;ui()};
function confirmReset(){clearInterval(timer);start=0;return true}
$('dwSave').onclick=function(){var t=$('dwText').value.trim();if(!t){$('dwText').focus();return}
 S.journal.push({d:today,q:prompt(),t:t,w:words(),m:start?Math.round((Date.now()-start)/60000):0});S.draft={};put('drafttrail-daily',S);
 clearInterval(timer);start=0;$('dwText').value='';var k=streak();
 $('dwMsg').hidden=false;$('dwMsg').innerHTML='Saved! '+(k>1?'🔥 That’s '+k+' days in a row. ':'')+'Come back tomorrow for a new prompt. Want to turn it into a full piece? <a href="/write/?task='+encodeURIComponent(S.journal[S.journal.length-1].q.slice(0,140))+'">Keep writing in DraftTrail →</a>';ui()};
$('dwJDl').onclick=function(){var txt=S.journal.map(function(x){return x.d+'\n'+x.q+'\n\n'+x.t+'\n\n----------\n'}).join('\n');var a=document.createElement('a');a.href=URL.createObjectURL(new Blob([txt],{type:'text/plain'}));a.download='my-writing-journal.txt';document.body.appendChild(a);a.click();a.remove()};
$('dwFs').onclick=function(){var t=$('dwStage');if(document.fullscreenElement)document.exitFullscreen();else if(t.requestFullscreen)t.requestFullscreen();else if(t.webkitRequestFullscreen)t.webkitRequestFullscreen()};
document.addEventListener('fullscreenchange',function(){$('dwFs').textContent=document.fullscreenElement?'✕ Exit':'⛶ Show on projector'});
if(S.draft&&S.draft.d===today&&S.draft.t){$('dwText').value=S.draft.t}
ui();
})();</script>'''

DAILY_TEXT = '''<h2>How the 5-minute write works</h2>
<ol><li><b>Read today’s prompt.</b> There’s a new one every day for elementary, middle and high school. Tap <b>Another prompt</b> if you’d like a different one.</li>
<li><b>Start typing.</b> The timer starts with your first word, or tap <b>Start timer</b>. Don’t stop to fix spelling or find the perfect word. Just keep going until time’s up.</li>
<li><b>Save it to your journal.</b> Your writes stay on this device, and your streak grows each day you write. Download your journal any time.</li></ol>
<h2>Why quick daily writing works</h2>
<p>Short, regular writing builds fluency the way daily reading builds reading skill. When the goal is to keep the pen moving rather than to be perfect, students write more, worry less, and find their ideas as they go. Five minutes is short enough to fit any lesson and long enough to fill half a page.</p>
<h2>For teachers: a ready-made bell-ringer</h2>
<ul><li>Tap <b>Show on projector</b> as students come in. The prompt and a big timer fill the screen.</li>
<li>Students write in their notebooks, or on this page on their own devices.</li>
<li>Invite two or three volunteers to read a favorite sentence aloud.</li>
<li>Want to grade it, or see how it was written? Make it a task with <a href="/set-up/">Set up a task</a>, and students hand in a DraftTrail file you can replay.</li></ul>
<p>Looking for more ideas? Browse over 100 <a href="/prompts/">writing prompts by type and grade</a>.</p>'''

def prompts_json(types):
    bands = {}
    for t in types:
        for b, ps in t['P'].items():
            bands.setdefault(b, []).extend(ps)
    return json.dumps(bands, ensure_ascii=False)
