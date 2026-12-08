"""More DraftTrail pages: three teacher guides about AI and writing, and two writing tools
(thesis statement builder, essay outline maker). No AI: the tools build text from what the student types."""
from writing_tools import ENGINE

GUIDES_MORE = [
dict(slug='student-used-chatgpt-what-to-do', updated='2026-12-09', short='Talking to a student about AI use',
 title='You Think a Student Used ChatGPT. What Now? A Fair, Step-by-Step Approach',
 desc='What to do when you suspect a student used AI on an essay: gather fair evidence, talk to the student without accusing, and decide on a response that helps them learn.',
 body='''<p class="lead">A suspicion is not proof, and how you handle it matters as much as what you decide. Here is a calm, fair way to go from “this doesn’t sound like them” to a decision you can explain to the student, their parents and your school.</p>

<h2>Step 1: Pause before you decide anything</h2>
<p>Writing that is suddenly more polished can have many causes: a parent or tutor helped, the student used a grammar tool, they finally understood the topic, or they copied from a website. AI is only one possibility. Write down what made you suspicious, with examples, before you talk to anyone. “Uses words like <i>multifaceted</i> and <i>delve</i>” is weaker evidence than “the essay discusses a book chapter we haven’t read yet”.</p>

<h2>Step 2: Gather better evidence than a detector score</h2>
<p>AI detectors give a probability, not proof, and they wrongly flag honest writing, especially from students still learning English. Look instead at:</p>
<ul><li><b>The writing process.</b> Google Docs version history or a <a href="/">DraftTrail</a> file shows whether the text was typed and revised over time or arrived in large pasted blocks. See <a href="/guides/google-docs-version-history-student-writing/">how to read version history</a>.</li>
<li><b>Earlier work.</b> Compare with pieces the student wrote in class, by hand or on a monitored task.</li>
<li><b>The content.</b> Made-up quotes, sources that don’t exist, or facts from outside what you taught are stronger signs than style.</li></ul>
<p>Our guide <a href="/guides/check-student-writing-without-ai-detector/">How to check if a student used AI, without an AI detector</a> goes through each of these in detail.</p>

<h2>Step 3: Talk with the student, don’t accuse</h2>
<p>Ask to talk about the essay, not about cheating. Open questions let a student who wrote it show you, and give a student who didn’t a chance to tell the truth:</p>
<ul><li>“Walk me through how you wrote this. Where did you start?”</li>
<li>“What did you mean by this sentence? Can you say it in your own words?”</li>
<li>“Which part was hardest to write? What did you change?”</li>
<li>“Where did you find this idea or quote?”</li></ul>
<p>A student who wrote the essay can usually explain their choices, even if not perfectly. If a student can’t explain the main argument of their own essay, that is meaningful evidence, and much fairer than a percentage from a detector.</p>

<h2>Step 4: Decide on a response that teaches</h2>
<p>Follow your school’s academic integrity policy first. Within it, responses that help students learn usually work better than a zero alone:</p>
<ul><li><b>Rewrite in class</b>, on paper or in a recorded writing tool, so you see the student’s real level.</li>
<li><b>An oral follow-up:</b> a five-minute conversation about the topic, graded as part of the task.</li>
<li><b>A clear note</b> of what happened, kept with the work, in case it happens again.</li></ul>
<p>Be consistent. Students compare notes, and a fair process applied to everyone is what makes a policy work.</p>

<h2>Step 5: Prevent the next one</h2>
<ul><li><b>Say what is allowed.</b> Students often don’t know whether using AI to brainstorm, check grammar or translate counts as cheating. A short classroom AI policy removes the guessing. See <a href="/guides/classroom-ai-policy-template/">our free classroom AI policy template</a>.</li>
<li><b>Grade the process, not only the product:</b> outlines, drafts and short reflections on how the essay changed.</li>
<li><b>Write some of it in class.</b> Even 20 minutes of in-class drafting gives you a sample of each student’s writing. See <a href="/guides/ai-resistant-writing-assignments/">how to design writing tasks AI can’t easily do</a>.</li>
<li><b>Record the writing.</b> When students write in <a href="/">DraftTrail</a>, you can replay how the essay was built, and honest students have an easy way to show their work.</li></ul>

<h2>Questions</h2>
<h3>Should I tell parents?</h3><p>Follow your school’s policy. If you do, share what you observed and what the student said, not guesses about AI. “Lucas couldn’t explain the main points of his essay, so he will rewrite it in class” is factual and fair.</p>
<h3>What if the student admits it?</h3><p>Thank them for being honest, apply your policy, and talk about what they could do next time instead, like asking for an extension or help. Many students use AI because they are stuck or out of time, not because they don’t care.</p>
<h3>What if I’m still not sure?</h3><p>Then don’t punish. Have the student write a similar piece in class, and use that as the grade. A fair process sometimes means letting a doubt go.</p>'''),

dict(slug='classroom-ai-policy-template', updated='2026-12-09', short='Classroom AI policy template',
 title='Classroom AI Policy Template: What Students May and May Not Use AI For (Free, Editable)',
 desc='A free classroom AI policy template for teachers, with three levels (no AI, AI to support, AI as a tool), wording you can copy, and tips for explaining it to students and parents.',
 body='''<p class="lead">Students use AI whether or not we talk about it. A short, clear policy tells them exactly what is allowed in your class, so honest students don’t have to guess and you have something fair to point to. Copy the template below and change it to fit your subject and your school’s rules.</p>

<h2>Choose a level for each task</h2>
<p>Many teachers find one policy for the whole year too rigid. Instead, mark each assignment with one of three levels:</p>
<table class="ptable"><thead><tr><th>Level</th><th>What it means</th><th>Good for</th></tr></thead><tbody>
<tr><td><b>🔴 No AI</b></td><td>All the work is your own. No chatbots, AI writing tools, AI paraphrasers or AI translation.</td><td>In-class writing, tests, personal reflections, tasks that check a skill</td></tr>
<tr><td><b>🟡 AI to support</b></td><td>You may use AI to brainstorm ideas, explain a topic, or check spelling and grammar. The writing itself must be yours. Say how you used it.</td><td>Research projects, early drafts, practice tasks</td></tr>
<tr><td><b>🟢 AI as a tool</b></td><td>You may use AI as part of the task, as long as you check its work, edit it and explain your choices.</td><td>Media literacy, comparing AI answers with sources, coding, design projects</td></tr>
</tbody></table>

<h2>Template: copy and edit</h2>
<div class="tpl"><p><b>Using AI in [Class name]</b></p>
<p>AI tools like ChatGPT, Gemini and Copilot can help you learn, but they can also do the thinking for you. In this class, the goal is for <i>you</i> to learn to think, research and write. Each assignment will show one of these levels:</p>
<p>🔴 <b>No AI:</b> all the work must be your own.<br>🟡 <b>AI to support:</b> you may use AI to brainstorm, to explain something you don’t understand, or to check spelling and grammar. The ideas and sentences you hand in must be your own.<br>🟢 <b>AI as a tool:</b> you may use AI as part of the work. Check everything it says, and explain how you used it.</p>
<p><b>Always:</b></p>
<ul><li>If you use AI, write one or two sentences at the end saying which tool you used and how.</li>
<li>Never hand in AI-written text as if you wrote it.</li>
<li>Check facts and sources. AI tools sometimes make things up, including quotes and book titles.</li>
<li>Don’t put personal information about yourself or others into an AI tool.</li></ul>
<p><b>If I’m not sure your work is your own,</b> I will ask you to talk me through it or to write a similar piece in class. This isn’t a punishment: it’s how we make sure grades are fair for everyone.</p>
<p><b>Not sure if something is allowed? Ask before you hand it in.</b></p></div>

<h2>How to introduce it</h2>
<ul><li><b>Talk about why.</b> Students accept rules better when they understand the reason: practice is how skills grow, and a grade should show what they can do.</li>
<li><b>Try it together.</b> Ask an AI tool a question about your subject and check its answer as a class. Finding a mistake together teaches more than any rule.</li>
<li><b>Post the levels</b> on assignment sheets and in your learning platform, so they are visible every time.</li>
<li><b>Share it with parents</b> at the start of the term, so they know what kind of help is fine at home.</li></ul>

<h2>Making the policy easy to follow</h2>
<p>A policy works best when honest work is easy to show. Ask students to write in a tool that records the process, like <a href="/">DraftTrail</a>, or in Google Docs with version history on. Grade some of the process: an outline, a draft and a short reflection. And keep some writing in class, where students can show you what they can do. See <a href="/guides/ai-resistant-writing-assignments/">how to design writing tasks AI can’t easily do</a>.</p>

<h2>Questions</h2>
<h3>Is using Grammarly or a spell checker “using AI”?</h3><p>Decide and say so. Many teachers allow spelling and grammar checks at the 🟡 level, but not tools that rewrite whole sentences or paragraphs.</p>
<h3>What about translation tools for students learning English?</h3><p>Translating single words or checking meaning is usually a fair support. Writing in another language and translating the whole essay is not, because the task is to write in English. Say which you allow.</p>
<h3>What if a student breaks the policy?</h3><p>Follow your school’s integrity policy. Our guide on <a href="/guides/student-used-chatgpt-what-to-do/">what to do when you think a student used ChatGPT</a> covers a fair process.</p>'''),

dict(slug='ai-resistant-writing-assignments', updated='2026-12-09', short='Writing tasks AI can’t easily do',
 title='How to Design Writing Assignments AI Can’t Easily Do: 10 Ideas for Teachers',
 desc='Ten practical ways to design essays and writing tasks that students can’t simply hand to ChatGPT: personal and local topics, in-class drafting, process grading, and more.',
 body='''<p class="lead">No assignment is completely AI-proof, but some are much harder to hand off to a chatbot, and they are usually better assignments anyway. These ten ideas make the student’s own thinking the heart of the task.</p>

<h2>1. Make it personal</h2>
<p>Ask students to connect the topic to their own experience: “Describe a time you changed your mind about something, and explain what changed it.” AI can invent a story, but it can’t know the student’s life, and invented stories tend to sound generic.</p>

<h2>2. Make it local</h2>
<p>Tie the task to your class, school or town: a discussion you had in class, an interview with a family member, a problem in your neighborhood, a place students visited on a field trip. A chatbot has no access to any of these.</p>

<h2>3. Use your own materials</h2>
<p>Base the task on a specific handout, a class experiment, a short text you wrote, or a recent event after the AI’s training data. Ask students to quote and discuss it directly.</p>

<h2>4. Write part of it in class</h2>
<p>Even 15 to 20 minutes of in-class drafting gives you a sample of each student’s real writing, and gets the hardest part, starting, done where you can help. Students can finish at home. With <a href="/">DraftTrail</a>, in-class writing is recorded, so you can replay how each piece was built.</p>

<h2>5. Grade the process</h2>
<p>Ask for an outline, a first draft and a final draft, and give marks for each. Add a short reflection: “What did you change between drafts, and why?” Process work is slow and personal, which is exactly what AI shortcuts skip.</p>

<h2>6. Add a short conversation</h2>
<p>A three-minute talk about the essay, in class or during group work, shows whether the student understands their own argument. Tell students in advance; it encourages them to write something they can explain.</p>

<h2>7. Ask for choices and justifications</h2>
<p>“Which of the three sources we read is most convincing, and why?” or “Rank these solutions and defend your ranking.” Tasks that require a judgment based on specific class materials are harder to outsource than tasks that ask for a summary.</p>

<h2>8. Change the format</h2>
<p>Try an annotated diagram, a letter to a specific person, a script, a podcast outline, or a speech delivered in class. A different format pushes students to think about audience and purpose.</p>

<h2>9. Critique an AI answer</h2>
<p>Turn AI into the subject: give students an AI-generated answer to a question from your unit, and ask them to find mistakes, missing points and weak reasoning, using class sources. It teaches critical reading and shows students why AI answers can’t be trusted blindly.</p>

<h2>10. Be clear about what is allowed</h2>
<p>Many students use AI because the rules are unclear. Label every task with what kind of AI use is allowed, from “No AI” to “AI as a tool”. Our <a href="/guides/classroom-ai-policy-template/">classroom AI policy template</a> gives you wording to copy.</p>

<h2>Putting it together: a sample task</h2>
<div class="tpl"><p><b>Opinion essay: should our school have a longer lunch break?</b> (🟡 AI to support)</p>
<ol><li><b>In class (20 min):</b> interview two classmates and write down their reasons.</li>
<li><b>In class (20 min):</b> plan your essay with the <a href="/tools/essay-outline-maker/">essay outline maker</a> and write your thesis with the <a href="/tools/thesis-statement-builder/">thesis statement builder</a>.</li>
<li><b>At home:</b> write your draft in DraftTrail and hand in the file.</li>
<li><b>In class:</b> swap drafts with a partner, give feedback, then revise.</li>
<li><b>Hand in:</b> final draft plus three sentences about what you changed after feedback.</li></ol></div>

<h2>Questions</h2>
<h3>Isn’t it easier to ban AI completely?</h3><p>A ban is fine for some tasks, like in-class writing and tests. For homework, it is hard to enforce and easy to break, so designing tasks around the student’s own thinking is more reliable.</p>
<h3>Do these ideas take more time to grade?</h3><p>Some do at first. Process checks can be quick: a glance at an outline, a two-line comment on a draft. And reading writing that is really the student’s own makes feedback more useful.</p>'''),
]

GUIDE_CSS = '<style>.tpl{border:2px dashed var(--line);border-radius:14px;padding:14px 18px;background:#FBFCFE;margin:12px 0}.tpl p{margin:8px 0}.ptable{width:100%;border-collapse:collapse;margin:12px 0;font-size:15px}.ptable th,.ptable td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}.ptable th{background:var(--bg)}</style>'
for g in GUIDES_MORE:
    g['body'] = GUIDE_CSS + g['body']

# ------------------------------------------------------------------ thesis statement builder
THESIS = '''<div class="wt" id="th">
 <div class="row" style="margin-top:0" id="thType"><button type="button" class="pri" data-t="arg">Argument / persuasive</button><button type="button" data-t="exp">Informative / explanatory</button><button type="button" data-t="ana">Analysis of a text</button><button type="button" data-t="cmp">Compare and contrast</button></div>
 <div class="thf">
  <label><span id="thL1">Your topic</span><input id="th1" placeholder="school uniforms"></label>
  <label><span id="thL2">Your position (what you believe about it)</span><input id="th2" placeholder="should be optional in high schools"></label>
  <label><span id="thL3">Reason 1</span><input id="th3" placeholder="they let students express themselves"></label>
  <label><span id="thL4">Reason 2</span><input id="th4" placeholder="they cost families money"></label>
  <label><span id="thL5">Reason 3 (optional)</span><input id="th5" placeholder="they don’t improve grades or behavior"></label>
  <label><span>A point the other side would make (optional)</span><input id="th6" placeholder="uniforms reduce bullying about clothes"></label>
 </div>
 <p style="margin:14px 0 6px;font-weight:700">Your thesis statement</p>
 <div class="hl" id="thOut" style="min-height:70px"></div>
 <div class="row"><button type="button" class="pri" id="thCopy">Copy</button><button type="button" id="thNext">Try another wording</button><a class="btn-l" id="thWrite" href="/write/">Start writing in DraftTrail →</a></div>
 <div class="lvl" id="thCheck"></div>
</div>
<style>
.thf{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:14px}.thf label{display:flex;flex-direction:column;gap:5px;font-weight:600;font-size:15px}
.thf input{min-height:44px;border:1px solid var(--line);border-radius:10px;padding:8px 12px;font:16px var(--body);background:var(--bg);color:var(--fg)}
.btn-l{font-weight:700;margin-left:auto}#th .lvl ul{margin:6px 0 0;padding-left:20px}
@media(max-width:640px){.thf{grid-template-columns:1fr}}
</style>
<script>(()=>{''' + ENGINE + '''
const $=i=>document.getElementById(i);let T=store.get('dt-th-type','arg'),v=0;
const L={arg:['Your topic','Your position (what you believe about it)','Reason 1','Reason 2','Reason 3 (optional)',['school uniforms','should be optional in high schools','they let students express themselves','they cost families money','they don’t improve grades or behavior']],
 exp:['Your topic','What the reader will learn (main idea)','Key point 1','Key point 2','Key point 3 (optional)',['recycling plastic','is more complicated than most people think','many plastics can’t be recycled','recycling depends on clean sorting','only a small share is actually reused']],
 ana:['Title and author of the text','What the text shows or argues (your interpretation)','How it does it: technique or evidence 1','Technique or evidence 2','Technique or evidence 3 (optional)',['“The Gift of the Magi” by O. Henry','shows that love is measured by sacrifice, not money','the couple’s secret sacrifices','the ironic ending','the narrator’s warm comments']],
 cmp:['Thing A and thing B','Your main finding (alike, different, or which is better for what)','Similarity or difference 1','Similarity or difference 2','Similarity or difference 3 (optional)',['online classes and in-person classes','both teach well, but suit different students','online classes offer more flexibility','in-person classes give more support','both need self-discipline']]};
const clean=s=>s.trim().replace(/[.\\s]+$/,'');
const list=a=>a.length<2?a.join(''):a.length===2?a[0]+' and '+a[1]:a.slice(0,-1).join(', ')+', and '+a[a.length-1];
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
function build(){const t=clean($('th1').value),p=clean($('th2').value),R=[3,4,5].map(i=>clean($('th'+i).value)).filter(Boolean),o=clean($('th6').value);
 if(!t||!p){$('thOut').textContent='Fill in the first two boxes to see your thesis.';$('thCheck').innerHTML='';return ''}
 const r=list(R);let opts;
 if(T==='arg')opts=[(o?'Although some argue that '+o+', ':'')+t+' '+p+(r?' because '+r:'')+'.',cap(t)+' '+p+(r?': '+r+'.':'.')+(o?' While '+o+', the costs outweigh this benefit.':''),(r?'Because '+r+', ':'')+t+' '+p+'.'];
 else if(T==='exp')opts=[cap(t)+' '+p+(r?', because '+r:'')+'.',(r?'Because '+r+', ':'')+t+' '+p+'.',cap(t)+' '+p+(r?'. This essay explains how '+r+'.':'.')];
 else if(T==='ana')opts=['In '+t+', the author '+p+(r?', through '+r:'')+'.',(r?'Through '+r+', ':'')+t+' '+p+'.','By using '+(r||'careful choices')+', '+t+' '+p+'.'];
 else {opts=[(R.length?'While '+list(R)+', ':'')+t+' '+p+'.',cap(t)+' '+p+(r?': '+r+'.':'.'),'A close look at '+t+' shows that they '+p.replace(/^both /,'both ')+(r?', since '+r:'')+'.']}
 const s=opts[v%opts.length].replace(/\\s+/g,' ').replace(/ ,/g,',');$('thOut').textContent=cap(s);check(s);return s}
function check(s){const w=TA.words(s).length,tips=[];
 if(w>45)tips.push('It’s long ('+w+' words). Try fewer reasons, or shorter ones.');else if(w<12)tips.push('It’s short. Add your reasons so the reader knows what each paragraph will prove.');
 if(/\\b(I think|I believe|in my opinion)\\b/i.test(s))tips.push('Leave out “I think”: the thesis is your claim, stated with confidence.');
 if(T==='arg'&&!/should|must|need|better|worse|best|more|less|not|ought/i.test($('th2').value))tips.push('An argument needs a position someone could disagree with. Try words like “should”, “better” or “more”.');
 const R=[3,4,5].map(i=>clean($('th'+i).value)).filter(Boolean);if(R.length<2)tips.push('Most essays need two or three reasons, one for each body paragraph.');
 $('thCheck').innerHTML='<b>'+(tips.length?'Ways to make it stronger':'✓ Looks like a clear thesis')+'</b>'+(tips.length?'<ul>'+tips.map(x=>'<li>'+x+'</li>').join('')+'</ul>':'<p style="margin:6px 0 0">It states your topic, your position and your reasons. Each reason can be one body paragraph.</p>');
 $('thWrite').href='/write/?task='+encodeURIComponent('Thesis: '+cap(s))}
function setType(){document.querySelectorAll('#thType button').forEach(b=>b.classList.toggle('pri',b.dataset.t===T));const l=L[T];
 for(let i=1;i<=5;i++){$('thL'+i).textContent=l[i-1];$('th'+i).placeholder=l[5][i-1]}build()}
document.querySelectorAll('#thType button').forEach(b=>b.onclick=()=>{T=b.dataset.t;store.set('dt-th-type',T);v=0;setType()});
for(let i=1;i<=6;i++){$('th'+i).value=store.get('dt-th'+i,'');$('th'+i).oninput=()=>{store.set('dt-th'+i,$('th'+i).value);build()}}
$('thNext').onclick=()=>{v++;build()};$('thCopy').onclick=async()=>{const s=$('thOut').textContent;try{await navigator.clipboard.writeText(s);$('thCopy').textContent='Copied ✓'}catch(e){prompt('Copy:',s)}setTimeout(()=>$('thCopy').textContent='Copy',1800)};
setType()})();</script>'''

THESIS_TEXT = GUIDE_CSS + '''<h2>How to use the thesis statement builder</h2>
<ol><li><b>Choose the kind of essay:</b> argument, informative, analysis of a text, or compare and contrast.</li>
<li><b>Fill in your topic and your position</b>: what you believe or want to show about the topic.</li>
<li><b>Add two or three reasons.</b> Each reason becomes one body paragraph of your essay.</li>
<li><b>Read your thesis</b> and the tips under it. Press <i>Try another wording</i> to see the same ideas arranged differently, then edit it into your own words.</li></ol>
<p>This tool doesn’t use AI and doesn’t write your essay. It puts <i>your</i> ideas into a clear sentence pattern, the same patterns writing teachers use, so you can see the shape of a strong thesis.</p>

<h2>What makes a good thesis statement?</h2>
<ul><li><b>It makes a claim.</b> “Social media affects teenagers” is a fact. “Schools should teach students how social media algorithms work” is a claim someone could argue against.</li>
<li><b>It is specific.</b> Name exactly what you are arguing about, not a huge topic like “technology” or “the environment”.</li>
<li><b>It gives a roadmap.</b> Listing your reasons tells the reader what each paragraph will prove.</li>
<li><b>It fits in one or two sentences</b>, usually at the end of your introduction.</li></ul>

<h2>Examples</h2>
<table class="ptable"><thead><tr><th>Weak</th><th>Stronger</th></tr></thead><tbody>
<tr><td>Homework is a big topic in schools.</td><td>Elementary schools should limit homework to 20 minutes a night because young children need time to play, rest and read for fun.</td></tr>
<tr><td>I think recycling is good.</td><td>Cities should make recycling free and collect it weekly, because convenience, not awareness, is what changes people’s habits.</td></tr>
<tr><td>This story is about love.</td><td>In “The Gift of the Magi”, O. Henry shows that love is measured by sacrifice, through the couple’s secret gifts and the ironic ending.</td></tr>
</tbody></table>

<h2>Next steps</h2>
<p>Plan your paragraphs with the <a href="/tools/essay-outline-maker/">essay outline maker</a>, then write your draft in <a href="/write/">DraftTrail</a>, which records how your essay was written so you can show your work. Check the length with the <a href="/tools/word-counter/">word counter</a>.</p>

<h2>For teachers</h2>
<p>Use the builder as a mini-lesson: project it, fill it in with the class for one topic, and compare the wordings. Then ask students to write their own thesis without the tool. Many teachers have students hand in a thesis and outline before the draft, which makes the writing process visible. See <a href="/guides/ai-resistant-writing-assignments/">10 ways to design writing tasks AI can’t easily do</a>.</p>

<h2>Questions</h2>
<h3>Is my text saved or uploaded?</h3><p>It is saved only in this browser so you don’t lose it. Nothing is sent to us.</p>
<h3>Can I copy the thesis straight into my essay?</h3><p>You can, since the ideas are yours, but your teacher will be happier if you adjust the wording so it sounds like you.</p>'''

# ------------------------------------------------------------------ essay outline maker
OUTLINE = '''<div class="wt" id="ol">
 <div class="row" style="margin-top:0"><label style="font-weight:700">Body paragraphs <select id="olN"><option>2</option><option selected>3</option><option>4</option><option>5</option></select></label>
  <label style="font-weight:700">Essay length goal <select id="olW"><option value="300">300 words</option><option value="500" selected>500 words</option><option value="800">800 words</option><option value="1200">1,200 words</option><option value="2000">2,000 words</option></select></label></div>
 <div id="olF"></div>
 <div class="row"><button type="button" class="pri" id="olCopy">Copy outline</button><button type="button" id="olPrint">Print</button><a class="btn-l" id="olWrite" href="/write/">Write this essay in DraftTrail →</a><button type="button" id="olClr">Clear</button></div>
 <div class="hl" id="olOut"></div>
</div>
<style>
#ol select{font:inherit;border:1px solid var(--line);border-radius:10px;padding:6px 8px;margin-left:6px}
.olp{border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin-top:12px;background:#fff}.olp h3{margin:0 0 8px;font-size:17px}.olp h3 small{font-weight:400;color:var(--muted);font-size:13px;margin-left:6px}
.olp label{display:block;font-size:14px;font-weight:600;margin:6px 0 3px}.olp textarea{min-height:54px!important;font-size:16px!important;padding:8px 10px!important}
.btn-l{font-weight:700;margin-left:auto}
@media print{body *{visibility:hidden}#olOut,#olOut *{visibility:visible}#olOut{position:absolute;left:0;top:0;border:0}}
</style>
<script>(()=>{''' + ENGINE + '''
const $=i=>document.getElementById(i);let D=JSON.parse(store.get('dt-outline','null')||'null')||{};
const F=n=>{const P=[['intro','Introduction',[['hook','Hook: a question, fact or short story to catch the reader'],['bg','Background the reader needs'],['thesis','Thesis statement']]]];
 for(let i=1;i<=n;i++)P.push(['b'+i,'Body paragraph '+i,[['ts','Topic sentence: the point of this paragraph'],['ev','Evidence or example'],['ex','Explain: how does this support your thesis?']]]);
 P.push(['conc','Conclusion',[['re','Restate your thesis in new words'],['sum','Sum up your main points'],['end','Final thought: why it matters, or a call to action']]]);return P};
const esc=s=>String(s||'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function words(n,w){const intro=Math.round(w*.12),conc=Math.round(w*.12),body=Math.round((w-intro-conc)/n);return{intro,conc,body}}
function form(){const n=+$('olN').value,w=+$('olW').value,W=words(n,w);
 $('olF').innerHTML=F(n).map(([k,t,f])=>'<div class="olp"><h3>'+t+'<small>about '+(k==='intro'?W.intro:k==='conc'?W.conc:W.body)+' words</small></h3>'+f.map(([fk,fl])=>'<label for="ol-'+k+fk+'">'+fl+'</label><textarea id="ol-'+k+fk+'" data-k="'+k+fk+'">'+esc(D[k+fk])+'</textarea>').join('')+'</div>').join('');
 $('olF').querySelectorAll('textarea').forEach(e=>e.oninput=()=>{D[e.dataset.k]=e.value;store.set('dt-outline',JSON.stringify(D));out()});out()}
function text(){const n=+$('olN').value;let s='',num=['I','II','III','IV','V','VI','VII','VIII'];
 F(n).forEach(([k,t,f],i)=>{s+=num[i]+'. '+t+'\\n';f.forEach(([fk,fl],j)=>{const v=(D[k+fk]||'').trim();s+='   '+'ABC'[j]+'. '+(v||'['+fl.split(':')[0]+']')+'\\n'});s+='\\n'});return s.trim()}
function out(){$('olOut').textContent=text();const th=(D.introthesis||'').trim();$('olWrite').href='/write/?task='+encodeURIComponent(th?'Essay: '+th:'Essay')}
$('olN').value=store.get('dt-ol-n','3');$('olW').value=store.get('dt-ol-w','500');
$('olN').onchange=()=>{store.set('dt-ol-n',$('olN').value);form()};$('olW').onchange=()=>{store.set('dt-ol-w',$('olW').value);form()};
$('olCopy').onclick=async()=>{const s=text();try{await navigator.clipboard.writeText(s);$('olCopy').textContent='Copied ✓'}catch(e){prompt('Copy:',s)}setTimeout(()=>$('olCopy').textContent='Copy outline',1800)};
$('olPrint').onclick=()=>window.print();$('olClr').onclick=()=>{if(!confirm('Clear the whole outline?'))return;D={};store.set('dt-outline','{}');form()};
form()})();</script>'''

OUTLINE_TEXT = '''<h2>How to outline an essay</h2>
<ol><li><b>Choose how many body paragraphs</b> you need. Most school essays have three; short ones have two, longer research essays four or five.</li>
<li><b>Set your length goal.</b> The tool suggests how many words each part should have, so your essay stays balanced.</li>
<li><b>Fill in each box</b> with a few words or a full sentence. An outline is a plan, so notes are fine.</li>
<li><b>Copy or print</b> the finished outline, or press <i>Write this essay in DraftTrail</i> to start your draft with your thesis at the top.</li></ol>
<p>Your outline is saved in this browser as you type. Nothing is uploaded, and no AI is used.</p>

<h2>The parts of a five-paragraph essay</h2>
<ul><li><b>Introduction:</b> a hook to catch the reader, the background they need, and your thesis statement. Need help with the thesis? Use the <a href="/tools/thesis-statement-builder/">thesis statement builder</a>.</li>
<li><b>Body paragraphs:</b> each starts with a topic sentence that makes one point, gives evidence (an example, quote, fact or statistic), then explains how that evidence supports the thesis.</li>
<li><b>Conclusion:</b> restate the thesis in new words, sum up the main points, and end with a final thought, such as why the topic matters or what the reader should do.</li></ul>

<h2>Tips for a strong outline</h2>
<ul><li><b>One idea per paragraph.</b> If a body paragraph has two points, split it or cut one.</li>
<li><b>Order your points</b> from strongest to weakest, or save your strongest for last, whichever makes your argument build.</li>
<li><b>Check every paragraph against the thesis.</b> If a paragraph doesn’t support it, change the paragraph or change the thesis.</li>
<li><b>Write the evidence down now.</b> Finding quotes and examples while outlining saves time when you draft.</li></ul>

<h2>For teachers</h2>
<p>Ask students to hand in an outline before the draft. It takes a minute to check, catches weak arguments early, and gives you a record of each student’s thinking. Combined with drafts written in <a href="/">DraftTrail</a>, it makes the whole writing process visible. More ideas in <a href="/guides/ai-resistant-writing-assignments/">10 ways to design writing tasks AI can’t easily do</a>.</p>

<h2>Questions</h2>
<h3>Is this a five-paragraph essay template?</h3><p>Yes, with 3 body paragraphs. Change the number to 2, 4 or 5 for shorter or longer essays.</p>
<h3>Can I print it as a worksheet?</h3><p>Yes. Leave the boxes empty and press Print for a blank outline, or print the filled-in version to check before writing.</p>'''

TOOLS_MORE = [
 ('/tools/thesis-statement-builder/', 'Thesis Statement Builder: Free Thesis Statement Maker (No AI)', 'Thesis statement builder',
  'A free thesis statement builder for students: choose argument, informative, analysis or compare and contrast, add your topic, position and reasons, and get a clear thesis with tips. No AI, nothing uploaded.', THESIS, THESIS_TEXT),
 ('/tools/essay-outline-maker/', 'Essay Outline Maker: Free Five-Paragraph Essay Outline Template', 'Essay outline maker',
  'A free essay outline maker: plan your introduction, body paragraphs and conclusion, with word counts for each part. Copy, print, or start writing in DraftTrail. Saved in your browser, no AI.', OUTLINE, OUTLINE_TEXT),
]
TILES_MORE = [('🎯', 'Thesis statement builder', '/tools/thesis-statement-builder/', 'Turn your topic, position and reasons into a clear thesis, with tips to make it stronger.', 'New'),
              ('🗒', 'Essay outline maker', '/tools/essay-outline-maker/', 'Plan your introduction, body paragraphs and conclusion, with word counts for each part.', 'New')]
