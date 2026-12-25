# ---------- new quest state
rep("sea:{v:[],c:[],b:[]}}","sea:{v:[],c:[],b:[]},floats:{s:0,got:[]},raven:{s:0,got:[]},fire:{s:0,t:0},troll:{s:0,fish:false},runes:{s:0,lit:[]}}",2)
rep("  Q=Object.assign(Q,s.Q);Q.sea=Object.assign({v:[],c:[],b:[]},Q.sea);","  Q=Object.assign(Q,s.Q);Q.sea=Object.assign({v:[],c:[],b:[]},Q.sea);Q.raven.got=Q.raven.got||[];Q.floats.got=Q.floats.got||[];Q.runes.lit=Q.runes.lit||[];")
rep("if(!opt.wander)addSolid(x,z,","if(!opt.wander&&opt.solid!==false)addSolid(x,z,")
rep("if(ET[s.type].boss&&Q.sea.b.includes(s.type))continue;","if(ET[s.type].boss&&Q.sea.b.includes(s.type))continue;if(s.type==='grumbold'&&trollPeace())continue;")
rep("  for(const e of enemies)if(e.d.boss&&Q.sea.b.includes(e.type))removeEnemy(e);\n  enemies=enemies.filter(e=>!e.gone);\n}","  for(const e of enemies)if(e.d.boss&&Q.sea.b.includes(e.type))removeEnemy(e);\n  enemies=enemies.filter(e=>!e.gone);syncQuests();\n}")
rep("  for(const f of fxList)f.el.remove();fxList.length=0;\n}","  for(const f of fxList)f.el.remove();fxList.length=0;syncQuests();\n}")
# stronger idea after the rune quest
rep("P.ideaCd=12;","P.ideaCd=Q.runes.s>=3?7:12;")
rep("if(d<9){e.stun=3.6;if(e.state==='idle')e.state='chase';damageEnemy(e,6+P.lvl*3,true);}","if(d<(Q.runes.s>=3?12:9)){e.stun=3.6;if(e.state==='idle')e.state='chase';damageEnemy(e,(6+P.lvl*3)*(Q.runes.s>=3?2:1),true);}")
# lava and volcano particles
rep("""COL.steam,-.05,.2);}}}""","""COL.steam,-.05,.2);}}
    else if(e.k==='lava'){while(e.a>.1){e.a-=.1;const a=rnd()*6.28,r=Math.sqrt(rnd())*e.s;glow.emit(e.x+Math.cos(a)*r,e.y+.05,e.z+Math.sin(a)*r,R()*.3,.8+rnd()*1.6,R()*.3,.6+rnd()*.6,.15,.04,1,COL.ember,-.4,.5);}}
    else if(e.k==='volcano'){while(e.a>.22){e.a-=.22;smoke.emit(e.x+R()*1.6,e.y,e.z+R()*1.6,.5+R()*.4,1.8+rnd(),R()*.4,7+rnd()*3,2,9,.32,COL.smoke,-.03,.03);glow.emit(e.x+R()*1.2,e.y,e.z+R()*1.2,R()*1.5,3+rnd()*3,R()*1.5,1+rnd(),.25,.06,1,COL.ember,3,.2);}}}""")
# keys: J opens the journal
rep("    else if(e.code==='KeyI')openGear();","    else if(e.code==='KeyI')openGear();\n    else if(e.code==='KeyJ')openGear('journal');")
rep("\n  else if(e.code==='KeyI')openGear();","\n  else if(e.code==='KeyI')openGear();\n  else if(e.code==='KeyJ')openGear('journal');")
rep("if(e.code==='Escape'||e.code==='KeyI'){closeGear()","if(e.code==='Escape'||e.code==='KeyI'||e.code==='KeyJ'){closeGear()")
rep("<span><kbd>I</kbd>Ausrüstung</span>","<span><kbd>I</kbd>Ausrüstung</span><span><kbd>J</kbd>Tagebuch</span>")
rep('<button id="bGearClose" type="button">Schließen</button>','<button id="bJournal" type="button">Tagebuch</button><button id="bGearClose" type="button">Schließen</button>')
rep(".invhead button{text-align:center;min-width:110px}",""".invhead button{text-align:center;min-width:110px}
.jq{padding:10px 4px 12px;border-bottom:1px solid rgba(201,163,106,.22)}
.jq .sl{display:block;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold);font-weight:700}
.jq b{display:block;font-size:17px;color:#fff3d6;margin:1px 0 4px}
.jq ul{margin:0;padding:0;list-style:none}
.jq li{font-size:14px;line-height:1.35;color:#eadfc6;padding:2px 0 2px 22px;position:relative}
.jq li::before{content:'•';position:absolute;left:7px;color:var(--gold)}
.jq li.ok{color:#9fb48f}.jq li.ok::before{content:'✓';left:4px;color:#9cf09c}
.jq.done b{font-size:15px;color:#cbbf9f}.jq.done{padding:7px 4px}""")
rep("function renderGear(){\n","function renderGear(){\n  $('bJournal').textContent=gearShop==='journal'?'Ausrüstung':'Tagebuch';\n  if(gearShop==='journal')return renderJournal();\n")
rep("$('bGearClose').addEventListener('click',closeGear);","$('bGearClose').addEventListener('click',closeGear);\n$('bJournal').addEventListener('click',()=>{ac();gearShop=gearShop==='journal'?null:'journal';gearNote='';renderGear();$('gear').querySelector('.invbox').scrollTop=0;});")
rep("    if(SAIL.on)updateSail(dt,t);else updatePlayer(dt);","    if(SAIL.on)updateSail(dt,t);else updatePlayer(dt);\n    updateQuests(dt,t);")
# HUD entries for the new quests, nearest first, at most four
rep("""  if(!L.length){
    if(won)L.push(['Freies Erkunden',""","""  questEntries2(L);
  if(!L.length){
    if(won)L.push(['Freies Erkunden',""")
rep("""    else L.push(['Hilf den Dorfbewohnern','Suche Dorfbewohner mit einem goldenen ! über dem Kopf',null]);
  }
  return L;""","""    else L.push(['Hilf den Dorfbewohnern','Suche Dorfbewohner mit einem goldenen ! über dem Kopf',null]);
  }
  const near=q=>q[2]&&Math.hypot(q[2].x-P.pos.x,q[2].z-P.pos.z)<60?0:1;
  return L.map((q,i)=>[q,i]).sort((a,b)=>near(a[0])-near(b[0])||a[1]-b[1]).slice(0,4).map(a=>a[0]);""")

rep("/* ---------------- player actions ---------------- */",r"""/* ---------------- island quests ---------------- */
const ISL=id=>ISLANDS.find(I=>I.id===id);
const fmtT=t=>{t=Math.max(0,Math.ceil(t));return Math.floor(t/60)+':'+String(t%60).padStart(2,'0');};
const trollPeace=()=>Q.troll.s>=1&&Q.troll.s<=3;
const pick=a=>a[Math.floor(Math.random()*a.length)];
// where Eira is: an island id, 'fjordheim', or null at sea
function hereId(){if(SAIL.on)return null;const I=isleOf(P.pos.x,P.pos.z);return I?I.id:Math.hypot(P.pos.x,P.pos.z)<110?'fjordheim':null;}
// a quest target: the spot itself when Eira is on that island, otherwise its pier
function tgt(isle,pos){if(hereId()===isle&&pos)return pos;const d=dockById(isle);return {x:d.bx,z:d.bz};}
const spotOr=(I,p,k=8)=>p||{x:I.yard.x+I.px*k,z:I.yard.z+I.pz*k};
const RAVEN_WANTS=[{id:'amber',n:'Bernstein',isle:'bernstein'},{id:'ice',n:'Eiskristall',isle:'frost'},{id:'glut',n:'Glutstein',isle:'glutholm'}];
RAVEN_WANTS[0].pos=spotOr(ISL('bernstein'),ISL('bernstein').amber);RAVEN_WANTS[1].pos=spotOr(ISL('frost'),ISL('frost').ice);RAVEN_WANTS[2].pos=spotOr(ISL('glutholm'),ISL('glutholm').obsidian);

// things to pick up for quests; each only shows while its quest needs it
const QPICK=[];
function pickRing(g){const ring=new T.Mesh(new T.RingGeometry(.8,1,28),new T.MeshBasicMaterial({color:'#ffd34a',transparent:true,opacity:.6,side:T.DoubleSide,depthWrite:false}));ring.rotation.x=-Math.PI/2;ring.position.y=.06;g.add(ring);return ring;}
function addPick(x,z,model,cond,take,bob=true){const g=new T.Group();g.add(model);const ring=pickRing(g);g.position.set(x,groundH(x,z),z);g.visible=false;scene.add(g);
  const p={x,z,g,model,ring,cond,take,bob,y0:model.position.y};QPICK.push(p);return p;}
const glassM=new T.MeshPhongMaterial({color:'#5fd0a0',emissive:'#1a5a40',transparent:true,opacity:.8,shininess:120});
function floatModel(){const g=new T.Group();g.add(new T.Mesh(new T.SphereGeometry(.3,16,12),glassM));for(const r of[0,1.57]){const t=mesh(new T.TorusGeometry(.31,.02,5,20),'#c9b58a');t.rotation.y=r;g.add(t);}g.position.y=.45;return g;}
function shinyModel(kind){const g=new T.Group();
  if(kind==='amber'){const m=mesh(new T.OctahedronGeometry(.32,0),amberMat);m.scale.y=1.3;g.add(m);}
  else if(kind==='ice'){for(let j=0;j<3;j++){const c=mesh(new T.ConeGeometry(.12,.6+j*.12,5),iceMat,(j-1)*.14,0,(j%2)*.1);c.rotation.z=(j-1)*.3;g.add(c);}}
  else{const m=mesh(new T.DodecahedronGeometry(.3,0),M('#3a1a12',{emissive:'#b8420e'}));g.add(m);}
  g.position.y=.55;return g;}
{const I=ISL('bernstein');(I.floats||[]).forEach((p,i)=>addPick(p.x,p.z,floatModel(),()=>Q.floats.s===1&&!Q.floats.got.includes(i),()=>{
  Q.floats.got.push(i);sfx('coin');floatText(p.x,groundH(p.x,p.z)+1.4,p.z,'Glaskugel!','big');const n=Q.floats.got.length;
  if(n>=3){Q.floats.s=2;toast('Alle Glaskugeln gefunden','Bring sie zu Arne dem Fischer.');}else toast('Glaskugel '+n+' von 3','Arne wird sich freuen.');save();}));}
for(const w of RAVEN_WANTS)addPick(w.pos.x,w.pos.z,shinyModel(w.id),()=>Q.raven.s===1&&!Q.raven.got.includes(w.id),()=>{
  Q.raven.got.push(w.id);sfx('coin');floatText(w.pos.x,groundH(w.pos.x,w.pos.z)+1.4,w.pos.z,w.n+'!','big');
  const m=RAVEN_WANTS.filter(r=>!Q.raven.got.includes(r.id));
  if(!m.length){Q.raven.s=2;toast('Drei glänzende Schätze','Bring sie zum Raben auf Rabenfels.');}else toast(w.n+' gefunden','Der Rabe will noch: '+m.map(r=>r.n).join(', ')+'.');save();});
{const I=ISL('rabenfels'),p=spotOr(I,I.dig,10),g=new T.Group();
  const mound=mesh(new T.SphereGeometry(.7,12,8),'#6b5236',0,0,0);mound.scale.y=.3;g.add(mound);
  for(const s of[-1,1]){const st=mesh(new T.CylinderGeometry(.04,.04,1.3,5),'#5a3d24',0,.2,0);st.rotation.set(Math.PI/2,0,s*.8);st.rotation.order='YXZ';st.rotation.y=s*.8;g.add(st);}
  addPick(p.x,p.z,g,()=>Q.raven.s===3,()=>{Q.raven.s=4;fxDust(p.x,groundH(p.x,p.z),p.z,20);sfx('level');floatText(p.x,groundH(p.x,p.z)+1.6,p.z,'Krähenbarts Schatz!','big');
    giveItem('rabenmantel');P.coins+=60;questDone('Schätze für den Raben','Eira gräbt Krähenbarts Rabenmantel und 60 Silber aus. Der Mantel liegt im Rucksack.',140);},false);}
{const I=ISL('glutholm'),p=spotOr(I,I.ember,6),g=new T.Group();
  const bowl=mesh(new T.SphereGeometry(.32,12,6,0,Math.PI*2,Math.PI/2,Math.PI/2),'#5a5a60');g.add(bowl);
  const coal=new T.Mesh(new T.SphereGeometry(.22,10,8),new T.MeshBasicMaterial({color:'#ffa040'}));coal.scale.y=.5;g.add(coal);g.position.y=.35;
  addPick(p.x,p.z,g,()=>Q.fire.s===1,()=>{Q.fire.s=2;Q.fire.t=180;sfx('quest');fxSparkle(p.x,groundH(p.x,p.z)+1,p.z,30,COL.ember,3);
    toast('Die Glut glüht!','Schnell zu Hrolf nach Frostholm! In 3 Minuten ist sie erloschen.');save();},false);}
const emberOrb=new T.Mesh(new T.SphereGeometry(.15,12,8),new T.MeshBasicMaterial({color:'#ffb060'}));emberOrb.visible=false;scene.add(emberOrb);
const lavaC=new T.Color();
function updateQuests(dt,t){
  for(const p of QPICK){const v=p.cond();if(p.g.visible!==v)p.g.visible=v;if(!v)continue;
    if(p.bob){p.model.rotation.y+=dt*1.6;p.model.position.y=p.y0+Math.sin(t*2.2+p.x)*.1;}p.ring.material.opacity=.4+Math.sin(t*4)*.25;
    if(mode==='play'&&P.alive&&Math.hypot(P.pos.x-p.x,P.pos.z-p.z)<1.5)p.take();}
  if(Q.fire.s===2){if(mode==='play'||mode==='sail'){Q.fire.t-=dt;if(Q.fire.t<=0){Q.fire.s=1;Q.fire.t=0;sfx('hurt');toast('Die Glut ist erloschen','Hol neue Glut am Lavasee auf Glutholm, und dann schnell zu Hrolf.');save();}}
    const a=P.face+Math.PI/2;emberOrb.position.set(P.pos.x+Math.sin(a)*.42,P.pos.y+.95+Math.sin(t*5)*.03,P.pos.z+Math.cos(a)*.42);
    if(Math.random()<dt*10)glow.emit(emberOrb.position.x,emberOrb.position.y,emberOrb.position.z,R()*.3,.6+rnd(),R()*.3,.5,.1,.03,1,COL.ember,-.3,.5);}
  emberOrb.visible=Q.fire.s===2&&mode!=='title';
  lavaMat.color.copy(lavaC.setHSL(.045+Math.sin(t*1.7)*.012,1,.47+Math.sin(t*2.3)*.05));
  if(mode==='play'&&P.alive){let hot=false;for(const l of LAVA)if(Math.hypot(P.pos.x-l.x,P.pos.z-l.z)<l.r-.15)hot=true;
    P.lavaT=(P.lavaT||0)-dt;if(hot&&P.lavaT<=0){P.lavaT=.5;hurtPlayer(9);if(!P.lavaWarn){P.lavaWarn=1;toast('Autsch, heiß!','Lava verbrennt die Füße. Bleib am Rand der Lavaseen.');}}}
}

// Arne's glass floats (Bernsteinholm)
const arneOld=npcs.arne.act;
npcs.arne.marker=()=>Q.floats.s===0?'!':Q.floats.s===2||(Q.troll.s===1&&!Q.troll.fish&&Q.floats.s===3)?'?':'';
npcs.arne.act=()=>{const f=Q.floats;
  if(f.s===0)return say('Arne der Fischer','Oh je, oh je! Der Sturm letzte Nacht hat drei Glaskugeln von meinem Netz gerissen. Ohne Schwimmer sinkt das Netz wie ein Stein! Zwei sind bestimmt irgendwo am Strand angespült. Aber die dritte... die hat die Königskrabbe in ihr Nest geschleppt. Sie sammelt alles, was glänzt.',[
    {t:'Ich finde deine Glaskugeln.',f:()=>{f.s=1;f.got=[];questStart('Arnes Glaskugeln','Finde 3 grüne Glaskugeln auf Bernsteinholm. Eine liegt im Nest der Königskrabbe.');}},{t:'Später vielleicht.'}]);
  if(f.s===1)return say('Arne der Fischer',`Hast du sie? Das sind ${f.got.length} von 3. Zwei am Strand, eine bei der Königskrabbe. Pass auf ihre Scheren auf!`+(Q.troll.s===1?' Und ein Fisch für einen Troll? Erst meine Glaskugeln, dann reden wir über Fisch!':''));
  if(f.s===2)return say('Arne der Fischer','Meine Glaskugeln! Alle drei! Jetzt fange ich wieder Fische statt nasser Füße. Hier, nimm diesen Ring. Ich habe ihn in einem Fisch gefunden. Ehrlich! Und wenn du mal einen richtig großen Fisch brauchst, sag Bescheid.',[
    {t:'Danke, Arne!',f:()=>{f.s=3;P.coins+=20;giveItem('perlenring');questDone('Arnes Glaskugeln','Du erhältst einen Perlenring und 20 Silber.',90);}}]);
  if(Q.troll.s===1&&!Q.troll.fish)return say('Arne der Fischer','Einen großen Fisch? Für einen hungrigen Troll? Für meine Retterin mache ich alles! Nimm meinen Räucherlachs. Der größte, den ich je gefangen habe. Fast so groß wie Torvald.',[
    {t:'Danke! Grumbold wird sich freuen.',f:()=>{Q.troll.fish=true;sfx('coin');toast('Räucherlachs erhalten','Bring ihn zusammen mit 5 Honigkuchen zu Grumbold in den Trollwald.');save();}}]);
  return arneOld();
};

// the raven of Rabenfels wants shiny things from three islands
npcs.rabe.marker=()=>Q.raven.s===0?'!':Q.raven.s===2?'?':'';
npcs.rabe.act=()=>{const r=Q.raven;
  if(r.s===0)return say('Der Rabe','Krah! Du! Du siehst klug aus. Krah! Ich mag Glänzendes. Bring mir drei glänzende Schätze: einen Bernstein von Bernsteinholm, einen Eiskristall von Frostholm und einen Glutstein von Glutholm. Dafür verrate ich dir ein Geheimnis. Krähenbarts Geheimnis! Krah!',[
    {t:'Abgemacht, Rabe.',f:()=>{r.s=1;r.got=[];questStart('Schätze für den Raben','Bring dem Raben einen Bernstein (Bernsteinholm), einen Eiskristall (Frostholm) und einen Glutstein (Glutholm).');}},{t:'Ich rede nicht mit Vögeln.'}]);
  if(r.s===1){const m=RAVEN_WANTS.filter(w=>!r.got.includes(w.id)).map(w=>w.n+' von '+ISL(w.isle).name);return say('Der Rabe','Krah! Noch nicht alles! Mir fehlt noch: '+m.join(', ')+'. Krah!');}
  if(r.s===2)return say('Der Rabe','Krah! Glänzend! Glänzend! GLÄNZEND! Ein guter Handel. Hör zu, Geheimnis: Krähenbart hat seine beste Beute vergraben. Oben zwischen den Felsen, wo ein Kreuz aus Stöcken liegt. Grab da! Krah!',[
    {t:'Danke, Rabe!',f:()=>{r.s=3;toast('Das Geheimnis des Raben','Suche das Kreuz aus Stöcken auf Rabenfels und grab dort.');save();}}]);
  if(r.s===3)return say('Der Rabe','Krah! Zwischen den Felsen! Kreuz aus Stöcken! Grab! Krah!');
  return say('Der Rabe',pick(['Krah! Mein Bernstein glänzt am schönsten. Krah!','Krah! Yrsa ist neidisch auf meinen Schatz. Krah!','Krah! Keine Geheimnisse mehr. Na gut, eins: Torvald hat Angst vor Schafen. Krah!']));
};

// Hrolf's frost fire needs embers from Glutholm, fast
npcs.hrolf.marker=()=>Q.fire.s===0?'!':Q.fire.s===2?'?':'';
TRADERS.hrolf.quest=()=>{
  if(Q.fire.s===0)return [{t:'Warum ist deine Esse so kalt?',f:()=>say('Hrolf Frostbart','Ach, Kleine. Das Frostfeuer ist erloschen, zum ersten Mal seit hundert Jahren. Mein Großvater hat es mit Glut aus dem Feuerberg von Glutholm entzündet. Ohne Frostfeuer kann ich keine Meisterstücke schmieden. Hol mir frische Glut vom Lavasee, aber sei schnell: Glut hält nur ein paar Minuten, dann ist sie kalt wie mein Bart.',[
    {t:'Ich hole dir die Glut!',f:()=>{Q.fire.s=1;questStart('Das Frostfeuer','Hol Glut vom Lavasee auf Glutholm und bring sie schnell zu Hrolf nach Frostholm.');}},{t:'Vielleicht später.'}])}];
  if(Q.fire.s===1)return [{t:'Wo finde ich die Glut?',f:()=>say('Hrolf Frostbart','Auf Glutholm, am Lavasee nicht weit vom Handelsplatz. Da steht meine alte Glutschale. Nimm sie und dann nichts wie zurück! Wenn die Glut erlischt, musst du neue holen.')}];
  if(Q.fire.s===2)return [{t:'Hier ist die Glut!',f:()=>{Q.fire.s=3;Q.fire.t=0;sfx('level');fxSparkle(P.pos.x,P.pos.y+1.5,P.pos.z,50,COL.frost,4);
    say('Hrolf Frostbart','Sie glüht noch! Bei meinem Bart, du bist schneller als ein Eiswolf! *FUMP* Das Frostfeuer brennt wieder, blau und heiß. Und weil du es warst, schmiede ich dir als Erstes etwas ganz Besonderes: die Frostglutklinge!',[
      {t:'Danke, Hrolf!',f:()=>{giveItem('frostglutklinge','better');questDone('Das Frostfeuer','Hrolf schmiedet dir die Frostglutklinge.',170);}}]);}}];
  return [];
};

// Grumbold's hunger: feed the troll, or fight him
function syncTrollNPC(){const n=grumNPC;if(!n)return;const on=trollPeace();n.h.g.visible=on;
  if(on&&!n.sol)n.sol=addSolid(n.pos.x,n.pos.z,1.2);if(!on&&n.sol){const i=solids.indexOf(n.sol);if(i>=0)solids.splice(i,1);n.sol=null;}
  if(on){for(const e of enemies)if(e.type==='grumbold')removeEnemy(e);enemies=enemies.filter(e=>!e.gone);}}
function syncQuests(){for(const I of ISLANDS)I.rune.mat.color.set(Q.runes.lit.includes(I.id)?'#8ff0ff':'#47525c');syncTrollNPC();}
let grumNPC=null;
{const I=ISL('trollwald'),yd=I.yard;
  addNPC('knurz','Knurz der Trollbub',I.kp.x,I.kp.z,{skin:'#9ab36a',hair:'#3e4a26',tunic:'#6b4a2e',pants:'#4a3a28',fur:'#5a4a36',cheeks:true,scale:.72,girth:1.35,bald:true},{face:faceTo(I.kp.x,I.kp.z,yd.x,yd.z),
    marker:()=>Q.troll.s===0&&!beaten('grumbold')?'!':'',act:knurzTalk});
  grumNPC=addNPC('grumbold','Grumbold der Bergtroll',I.grum.x,I.grum.z,Object.assign({},TROLL_LOOK,{skin:'#7d9450',cape:'#4a3a28',girth:2.1,scale:1.9,weapon:null}),{face:I.grum.face,solid:false,talkR:3.6,
    off:()=>!trollPeace(),marker:()=>Q.troll.s===1&&P.cakes>=5&&Q.troll.fish?'?':'',act:grumboldTalk});
  grumNPC.h.g.visible=false;}
function knurzTalk(){const tr=Q.troll,feed=()=>{tr.s=1;syncQuests();sfx('idea');flash('idea');questStart('Grumbolds Hunger','Bring Grumbold 5 Honigkuchen und einen großen Fisch. Vielleicht hat Arne auf Bernsteinholm einen.');};
  if(beaten('grumbold')&&tr.s!==3)return say('Knurz der Trollbub','Papa ist weg... Er war grummelig, aber er war mein Papa. *schnief* Vielleicht kommt er wieder, wenn er nicht mehr so grummelig ist.');
  if(tr.s===0)return say('Knurz der Trollbub','Hallo, kleine Menschin! Ich bin Knurz. Mein Papa ist Grumbold, der Bergtroll. Alle haben Angst vor ihm, weil er so grummelig ist. Aber eigentlich hat er nur Hunger! Seit der Lachsbach ausgetrocknet ist, knurrt sein Bauch lauter als er selbst. Er mag Honigkuchen. Und Fisch. Ganz viel Fisch.',[
    {t:'Ich bringe deinem Papa etwas zu essen.',f:feed},
    {t:'Ein Troll ist ein Troll. Ich verjage ihn.',f:()=>{tr.s=9;save();say('Knurz der Trollbub','Nein! Bitte nicht! Papa ist nicht böse, nur hungrig! *Knurz versteckt sich schniefend hinter einem Fass*');}},
    {t:'Ich denke darüber nach.'}]);
  if(tr.s===1)return say('Knurz der Trollbub',`Fünf Honigkuchen und ein großer Fisch! Du hast ${Math.min(5,P.cakes)} von 5 Honigkuchen${tr.fish?' und einen Fisch':''}. Papa sitzt vor seinem Steinbogen und wartet. Er tut dir nichts, versprochen.`);
  if(tr.s===3)return say('Knurz der Trollbub','Papa ist so glücklich! Heute Morgen hat er gesummt. Es klang wie ein Erdrutsch, aber wie ein fröhlicher. Danke, Eira!');
  return say('Knurz der Trollbub','Bitte tu Papa nicht weh... Er hat doch nur Hunger.',[{t:'Na gut. Ich bringe ihm doch etwas zu essen.',f:feed},{t:'Tut mir leid, Knurz.'}]);
}
function grumboldTalk(){const tr=Q.troll;
  if(tr.s===3)return say('Grumbold der Bergtroll',pick(['GRUMBOLD SATT. GRUMBOLD GLÜCKLICH. Grumbold macht vielleicht Mittagsschlaf. Drei Wochen.','Kleine Menschin klug. Klüger als Troll. Fast so klug wie Knurz.','Truhe? Truhe gehört dir. Grumbold braucht nur Honigkuchen.']));
  if(P.cakes>=5&&tr.fish)return say('Grumbold der Bergtroll','GRRR... Was riecht da so gut? Honigkuchen? FISCH?',[{t:'Das ist alles für dich, Grumbold!',f:()=>{P.cakes-=5;tr.fish=false;tr.s=3;sfx('quest');const p=grumNPC.pos;fxSparkle(p.x,p.y+3,p.z,40,COL.coin,3);
    say('Grumbold der Bergtroll','*MAMPF* *SCHMATZ* *MAMPF* ... MMMH! Grumbold nicht mehr grummelig! Kleine Menschin gut! Hier, nimm Grumbolds Glückszahn. Und die Truhe hinter Grumbold gehört jetzt dir.',[
      {t:'Guten Appetit, Grumbold!',f:()=>{giveItem('trollzahn');P.coins+=30;questDone('Grumbolds Hunger','Grumbold schenkt dir seinen Glückszahn (Amulett im Rucksack) und 30 Silber.',220);}}]);}}]);
  return say('Grumbold der Bergtroll',`GRRRUMMMBL... Grumbold hat HUNGER. Bring Essen. Fünf Honigkuchen (du hast ${P.cakes}) und einen großen Fisch${tr.fish?' (den hast du schon)':''}. Dann Grumbold nicht mehr grummelig.`);
}

// Gunnhild's five sister stones, one on every island
const RIDDLES2={
  bernstein:['Ich habe Zähne, aber ich beiße nie. Was bin ich?',['Ein Kamm','Ein Wolf','Ein Troll'],0],
  rabenfels:['Was wird nasser, je mehr es trocknet?',['Ein Segel','Ein Handtuch','Ein Fisch'],1],
  frost:['Ich habe Wälder ohne Bäume, Flüsse ohne Wasser und Städte ohne Häuser. Was bin ich?',['Ein Traum','Ein Nebel','Eine Landkarte'],2],
  trollwald:['Je mehr man von mir wegnimmt, desto größer werde ich. Was bin ich?',['Ein Loch','Ein Berg','Ein Bart'],0],
  glutholm:['Ich spreche ohne Mund und antworte dir in den Bergen. Was bin ich?',['Der Wind','Das Echo','Ein Rabe'],1]};
function runeStone(I){
  if(Q.runes.lit.includes(I.id))return say('Schwesterstein','Der Stein leuchtet hell und summt zufrieden. Irgendwo weit weg summt ein anderer Stein mit.');
  if(Q.runes.s!==1)return say('Schwesterstein','Ein alter Runenstein. Er sieht aus wie der auf Gunnhilds Hügel, nur kleiner. Die Runen sind dunkel, als würde der Stein schlafen.');
  const [q,opts,ok]=RIDDLES2[I.id];
  say('Schwesterstein auf '+I.name,q,opts.map((t,i)=>({t,f:()=>{
    if(i!==ok)return say('Schwesterstein','Die Runen bleiben dunkel. Das ist es nicht. Denk noch einmal nach.',[{t:'Noch einmal versuchen',f:()=>runeStone(I)},{t:'Weggehen'}]);
    Q.runes.lit.push(I.id);I.rune.mat.color.set('#8ff0ff');sfx('quest');const r=I.rune,y=groundH(r.x,r.z);fxSparkle(r.x,y+2,r.z,40,COL.idea,4);floatText(r.x,y+3,r.z,'Der Stein erwacht!','big');
    const n=Q.runes.lit.length;if(n>=ISLANDS.length){Q.runes.s=2;toast('Alle Schwestersteine leuchten!','Kehre zu Gunnhild nach Fjordheim zurück.');}else toast('Ein Schwesterstein erwacht',n+' von '+ISLANDS.length+' Steinen leuchten.');save();}})));
}
for(const I of ISLANDS){const r=I.rune;addStatic({key:'rs_'+I.id,name:'Schwesterstein',pos:new T.Vector3(r.x,groundH(r.x,r.z),r.z),yOff:3,talkR:2.8,ptxt:'Schwesterstein berühren',
  marker:()=>Q.runes.s===1&&!Q.runes.lit.includes(I.id)?'?':'',act(){runeStone(I);}});}
{const g=npcs.gunnhild,gAct=g.act,gMk=g.marker,ready=()=>Q.riddle.s===3&&Q.sea.v.length>0;
  g.marker=()=>gMk()||(ready()&&Q.runes.s===0?'!':Q.runes.s===2?'?':'');
  g.act=()=>{const r=Q.runes;
    if(Q.riddle.s!==3)return gAct();
    if(r.s===0&&!ready())return launched?say('Gunnhild die Seherin','Die Knochen flüstern von fernen Inseln, Kind. Segle hinaus und sieh sie dir an. Dann komm wieder zu mir.'):gAct();
    if(r.s===0)return say('Gunnhild die Seherin','Eira, mein Kind! Du warst auf den anderen Inseln? Dann hör gut zu. Auf jeder der fünf Inseln steht ein Schwesterstein meines Runensteins. Sie schlafen seit hundert Jahren. Wecke sie alle mit deinem klugen Kopf, und ich zeige dir, was die Rune der Einsicht wirklich kann.',[
      {t:'Fünf Steine, fünf Rätsel. Ich mache es!',f:()=>{r.s=1;r.lit=[];questStart('Die fünf Schwestersteine','Wecke die Schwestersteine auf allen fünf Inseln, indem du ihre Rätsel löst.');}},{t:'Später.'}]);
    if(r.s===1)return say('Gunnhild die Seherin',`Die Knochen sagen: ${r.lit.length} von ${ISLANDS.length} Steinen leuchten schon. Die Steine stehen meist ein Stück hinter den Handelsplätzen, auf einer Anhöhe.`);
    if(r.s===2)return say('Gunnhild die Seherin','Ich spüre es bis hier oben! Alle fünf Steine leuchten und singen zusammen. Nimm diese Klinge, in die ich die Runen aller Inseln geritzt habe. Und deine Rune der Einsicht ist jetzt stärker: Dein Geistesblitz lädt schneller, reicht weiter und trifft doppelt so hart.',[
      {t:'Danke, Gunnhild!',f:()=>{r.s=3;giveItem('runenklinge','better');questDone('Die fünf Schwestersteine','Du erhältst die Runenklinge. Dein Geistesblitz ist jetzt viel stärker.',300);}}]);
    return say('Gunnhild die Seherin','Hörst du das Summen? Fünf Steine, die zusammen singen. Ich habe es nie gehört, bevor du kamst.');
  };}

// HUD lines for the island quests
function questEntries2(L){
  const f=Q.floats,r=Q.raven,fi=Q.fire,tr=Q.troll,ru=Q.runes,B=ISL('bernstein');
  if(f.s===1){const rem=(B.floats||[]).filter((p,i)=>!f.got.includes(i));let b=rem[0];for(const p of rem)if(Math.hypot(p.x-P.pos.x,p.z-P.pos.z)<Math.hypot(b.x-P.pos.x,b.z-P.pos.z))b=p;
    L.push(['Arnes Glaskugeln',`Finde Arnes Glaskugeln auf Bernsteinholm (${f.got.length}/3)`,b?tgt('bernstein',b):null]);}
  if(f.s===2)L.push(['Arnes Glaskugeln','Bring die Glaskugeln zu Arne auf Bernsteinholm',tgt('bernstein',npcs.arne.pos)]);
  if(r.s===1){const m=RAVEN_WANTS.filter(w=>!r.got.includes(w.id)),w=m.find(w=>w.isle===hereId())||m[0];
    L.push(['Schätze für den Raben','Bring dem Raben: '+m.map(w=>w.n).join(', '),tgt(w.isle,w.pos)]);}
  if(r.s===2)L.push(['Schätze für den Raben','Bring die Schätze zum Raben auf Rabenfels',tgt('rabenfels',npcs.rabe.pos)]);
  if(r.s===3)L.push(['Schätze für den Raben','Grab Krähenbarts Beute auf Rabenfels aus',tgt('rabenfels',spotOr(ISL('rabenfels'),ISL('rabenfels').dig,10))]);
  if(fi.s===1)L.push(['Das Frostfeuer','Hol Glut vom Lavasee auf Glutholm',tgt('glutholm',spotOr(ISL('glutholm'),ISL('glutholm').ember,6))]);
  if(fi.s===2)L.push(['Das Frostfeuer',`Schnell! Bring die Glut zu Hrolf nach Frostholm (${fmtT(fi.t)})`,tgt('frost',npcs.hrolf.pos)]);
  if(tr.s===1)L.push(['Grumbolds Hunger',`Bring Grumbold 5 Honigkuchen (${Math.min(5,P.cakes)}/5) und einen großen Fisch${tr.fish?' ✓':' (Arne)'}`,!tr.fish?tgt('bernstein',npcs.arne.pos):P.cakes>=5?tgt('trollwald',grumNPC.pos):null]);
  if(tr.s===9&&!beaten('grumbold'))L.push(['Grumbold der Bergtroll','Besiege Grumbold im Trollwald',tgt('trollwald',ISL('trollwald').grum)]);
  if(ru.s===1){const un=ISLANDS.filter(I=>!ru.lit.includes(I.id));let I=un.find(I=>I.id===hereId());
    if(!I){I=un[0];for(const J of un)if(Math.hypot(J.x-P.pos.x,J.z-P.pos.z)<Math.hypot(I.x-P.pos.x,I.z-P.pos.z))I=J;}
    L.push(['Die fünf Schwestersteine',`Wecke die Schwestersteine (${ru.lit.length}/${ISLANDS.length})`,tgt(I.id,I.rune)]);}
  if(ru.s===2)L.push(['Die fünf Schwestersteine','Kehre zu Gunnhild nach Fjordheim zurück',tgt('fjordheim',npcs.gunnhild.pos)]);
}

// the journal lists every quest with its steps
const QUESTS=[
  {n:'Fest im Schlamm',w:'Fjordheim',st:()=>Q.mud.s===0?0:Q.mud.s>=4?2:1,steps:()=>[['Sprich mit Torvald am Strand',Q.mud.s>=2],[`Finde 3 Kiefernstämme (${Math.min(3,Q.mud.logs)}/3)`,Q.mud.s>=3],['Leg die Stämme unter das Schiff',Q.mud.s>=4]]},
  {n:'Die Wölfe im Kiefernwald',w:'Fjordheim',st:()=>Q.wolves.s===0?0:Q.wolves.s>=3?2:1,steps:()=>[[`Verjage 4 Wölfe (${Math.min(4,Q.wolves.k)}/4)`,Q.wolves.s>=2],['Kehre zu Asta zurück',Q.wolves.s>=3]]},
  {n:'Die Rätsel des Runensteins',w:'Fjordheim',st:()=>Q.riddle.s===0?0:Q.riddle.s>=3?2:1,steps:()=>[[`Löse die Rätsel des Runensteins (${Q.riddle.step}/3)`,Q.riddle.s>=2],['Kehre zu Gunnhild zurück',Q.riddle.s>=3]]},
  {n:'Die grauen Segel',w:'Fjordheim',st:()=>Q.raid.s===0?0:Q.raid.s>=3?2:1,steps:()=>[[`Besiege die Plünderer (${Math.min(3,Q.raid.k)}/3)`,Q.raid.k>=3||Q.raid.s>=2],['Besiege Grimkel Eisenbart',Q.raid.boss||Q.raid.s>=2],['Kehre zu Häuptling Bjarke zurück',Q.raid.s>=3]]},
  {n:'Die Inseln im Fjord',w:'Auf See',st:()=>!launched?0:ISLANDS.every(I=>Q.sea.v.includes(I.id))?2:1,steps:()=>ISLANDS.map(I=>['Segle nach '+I.name,Q.sea.v.includes(I.id)])},
  {n:'Schätze der Inseln',w:'Alle Inseln',st:()=>!Q.sea.v.length?0:Q.sea.c.length>=ISLANDS.length?2:1,steps:()=>ISLANDS.map(I=>['Schatztruhe auf '+(Q.sea.v.includes(I.id)?I.name:'einer unbekannten Insel'),Q.sea.c.includes(I.id)])},
  {n:'Arnes Glaskugeln',w:'Bernsteinholm',st:()=>Q.floats.s===0?0:Q.floats.s>=3?2:1,steps:()=>[[`Finde Arnes Glaskugeln (${Q.floats.got.length}/3)`,Q.floats.s>=2],['Bring sie zu Arne',Q.floats.s>=3]]},
  {n:'Schätze für den Raben',w:'Rabenfels',st:()=>Q.raven.s===0?0:Q.raven.s>=4?2:1,steps:()=>[...RAVEN_WANTS.map(w=>[w.n+' von '+ISL(w.isle).name,Q.raven.got.includes(w.id)||Q.raven.s>=2]),['Bring alles zum Raben',Q.raven.s>=3],['Grab Krähenbarts Beute aus',Q.raven.s>=4]]},
  {n:'Das Frostfeuer',w:'Frostholm und Glutholm',st:()=>Q.fire.s===0?0:Q.fire.s>=3?2:1,steps:()=>[['Hol Glut vom Lavasee auf Glutholm',Q.fire.s>=2],['Bring sie zu Hrolf, bevor sie erlischt'+(Q.fire.s===2?' ('+fmtT(Q.fire.t)+')':''),Q.fire.s>=3]]},
  {n:()=>Q.troll.s===3||(!beaten('grumbold')&&Q.troll.s!==9)?'Grumbolds Hunger':'Grumbold der Bergtroll',w:'Trollwald',st:()=>Q.troll.s===0&&!beaten('grumbold')?0:Q.troll.s===3||beaten('grumbold')?2:1,
    steps:()=>Q.troll.s===9||(beaten('grumbold')&&Q.troll.s!==3)?[['Besiege Grumbold den Bergtroll',beaten('grumbold')]]:[['Sprich mit Knurz',true],[`Sammle 5 Honigkuchen (${Math.min(5,P.cakes)}/5)`,Q.troll.s>=3||P.cakes>=5],['Hol einen großen Fisch von Arne',Q.troll.fish||Q.troll.s>=3],['Bring Grumbold das Essen',Q.troll.s>=3]]},
  {n:'Die fünf Schwestersteine',w:'Alle Inseln',st:()=>Q.runes.s===0?0:Q.runes.s>=3?2:1,steps:()=>[...ISLANDS.map(I=>['Schwesterstein auf '+I.name,Q.runes.lit.includes(I.id)]),['Kehre zu Gunnhild zurück',Q.runes.s>=3]]}];
function renderJournal(){
  const L=$('gearL'),R=$('gearR');L.textContent='';R.textContent='';
  $('gearT').textContent='Tagebuch';$('gearCoins').textContent=P.coins;
  const sub=$('gearSub');sub.textContent='Alle Aufgaben, die Eira angenommen hat. Ein goldenes ! über einem Kopf heißt: Hier gibt es eine neue Aufgabe.';sub.classList.remove('note');
  $('gearStats').textContent='';$('gearLT').textContent='Aktive Aufgaben';$('gearRT').textContent='Erledigt';
  const nm=q=>typeof q.n==='function'?q.n():q.n;let na=0,nd=0;
  for(const q of QUESTS){const s=q.st();if(!s)continue;const d=document.createElement('div');d.className='jq'+(s===2?' done':'');
    const w=document.createElement('span');w.className='sl';w.textContent=q.w;const b=document.createElement('b');b.textContent=nm(q);d.append(w,b);
    if(s===1){const ul=document.createElement('ul');for(const [t,ok] of q.steps()){const li=document.createElement('li');if(ok)li.className='ok';li.textContent=t;ul.appendChild(li);}d.appendChild(ul);L.appendChild(d);na++;}
    else{R.appendChild(d);nd++;}}
  if(!na)L.appendChild(Object.assign(document.createElement('div'),{className:'empty-note',textContent:'Gerade keine offenen Aufgaben. Halte Ausschau nach einem goldenen ! über einem Kopf.'}));
  if(!nd)R.appendChild(Object.assign(document.createElement('div'),{className:'empty-note',textContent:'Noch keine Aufgabe erledigt.'}));
}

/* ---------------- player actions ---------------- */""")
rep("window.__fj={hit:","window.__fj={QPICK,syncQuests,get grum(){return grumNPC},LAVA,hit:")
