rep("heal:PC('#9cf09c')};","heal:PC('#9cf09c'),frost:PC('#a9e4ff')};")
rep("raid:{s:0,k:0,boss:false}};","raid:{s:0,k:0,boss:false},sea:{v:[],c:[],b:[]}};",2)
rep("Q.wolves.s=3;setSword('iron');","Q.wolves.s=3;giveItem('eisenschwert','better');")
rep("act(){shop();}});","act(){trader('ulf');}});")
region('function shop(){','const RIDDLES=[','''// traders: every island has one; wares open the equipment screen in shop mode
const beaten=k=>Q.sea.b.includes(k);
const TRADERS={
  ulf:{name:'Ulf der Händler',wares:['bartaxt','lederkappe','lederwams','lederstiefel','kupferring','knochenamulett'],
    hello:()=>'Ulfs Waren! Honigkuchen, Äxte und Lederzeug, alles ziemlich frisch. Auf den anderen Inseln gibt es feinere Sachen, sagt man. Aber teurer. Viel teurer.',
    news:()=>Q.mud.s<4?'Man sagt, das Langschiff steckt schon so lange fest, dass eine Krabbenfamilie eingezogen ist.':Q.wolves.s<3?'Wölfe im Kiefernwald. Schlecht für die Schafe, schlecht fürs Geschäft. Gut für Asta, sie liebt einen guten Vorwand.':Q.riddle.s<3?'Die alte Gunnhild sucht einen klugen Kopf. Ich habe ihr meinen angeboten. Sie hat sehr lange gelacht.':Q.raid.s<3?'Es heißt, Grimkel kann man nicht verletzen, solange er aufpasst. Also... dafür sorgen, dass er nicht mehr aufpasst?':'Seit die Plünderer weg sind, läuft das Geschäft prächtig. Alle wollen Honigkuchen zum Feiern.'},
  solveig:{name:'Solveig Bernsteinhand',wares:['walbeinspeer','bronzehelm','krabbenpanzer','sandlaeufer','bernsteinring','bernsteinamulett'],
    hello:()=>'Willkommen auf Bernsteinholm! Hier spült das Meer Bernstein an den Strand, und manchmal auch Krabben, so groß wie Schweine. Ich mache aus beidem Ausrüstung.',
    news:()=>beaten('kingcrab')?'Seit die Königskrabbe weg ist, trauen sich sogar die Möwen wieder an den Strand. Gut gemacht, Kleine!':'Die Königskrabbe hockt am anderen Ende der Insel auf einer alten Truhe. Wer sie vertreibt, wird reich. Wer es versucht und scheitert, wird flach.'},
  yrsa:{name:'Yrsa Rabenfeder',wares:['rabenklinge','rabenhelm','kettenhemd','seestiefel','rabenring','rabenauge'],
    hello:()=>'Ein Gast auf Rabenfels? Selten. Die meisten fürchten die Seeräuber hinter den Felsen. Ich fürchte nur schlechte Geschäfte. Sieh dir meine Waren an.',
    news:()=>beaten('captain')?'Krähenbart ist besiegt? Dann schlafe ich heute Nacht zum ersten Mal seit Jahren gut. Mein Rabe auch.':'Hauptmann Krähenbart bewacht seine Beute oben zwischen den Felsen. Er ist laut, eitel und hat eine Axt so groß wie ein Ruder.'},
  hrolf:{name:'Hrolf Frostbart',wares:['frostklinge','nordhelm','nordlichtpanzer','baerenstiefel','nordlichtring','frostherz'],
    hello:()=>'Brrr! Komm näher ans Feuer, Kleine, sonst friert dir die Nase ab. Meine Waren sind die besten im ganzen Fjord, geschmiedet im Nordlicht. Billig sind sie nicht.',
    news:()=>beaten('alpha')?'Frostzahn ist besiegt? Bei meinem Bart, das erzähle ich noch meinen Enkeln! Und deren Enkeln.':'Frostzahn der Leitwolf streift mit seinem Rudel durch den Schnee. Sie bewachen eine Truhe, die schon mein Großvater nicht öffnen konnte.'},
  eldrid:{name:'Eldrid Wurzelhand',wares:['trollkeule','trollhelm','moospanzer','wurzelstiefel','trollring','eichenherz'],
    hello:()=>'Psst, nicht so laut! Im Trollwald haben die Bäume Ohren, und die Trolle auch, ziemlich große sogar. Ich handle mit allem, was der Wald hergibt. Und mit dem, was Trolle verlieren.',
    news:()=>Q.troll.s===3?'Grumbold summt! Ein summender Troll! Der Wald hat so etwas seit hundert Jahren nicht gehört.':beaten('grumbold')?'Grumbold ist fort. Es ist sehr still im Wald. Fast zu still.':'Grumbold der Bergtroll wohnt hinter dem alten Steinbogen. Sein Junge Knurz treibt sich oft hier bei uns herum. Ein netter Kerl, für einen Troll.'},
  hallgerd:{name:'Hallgerd Funkenhand',wares:['glutaxt','glutkrone','drachenschuppen','glutsohlen','feuerring','glutherz'],
    hello:()=>'Willkommen am Feuerberg! Hier ist es so heiß, dass meine Esse von alleine brennt. Was ich schmiede, hält jeder Hitze stand. Auch der deines Geldbeutels, hoffe ich.',
    news:()=>beaten('glutwurm')?'Der Glutwurm ist besiegt! Jetzt kann ich endlich in Ruhe am Lavasee Würstchen braten.':'Der Glutwurm schläft auf einer alten Truhe am Hang des Feuerbergs. Wenn er aufwacht, wird es heiß. Noch heißer, meine ich.'}};
function trader(k){const tr=TRADERS[k],shop={t:'Waren ansehen',f:()=>openGear(k)};
  say(tr.name,tr.hello(),[...(tr.quest?tr.quest():[]),shop,{t:'Gibt es Neuigkeiten?',f:()=>say(tr.name,tr.news(),[shop,{t:'Auf Wiedersehen'}])},{t:'Auf Wiedersehen'}]);}
''')
rep('''npcList.push(stoneNPC);npcs.stone=stoneNPC;''','''npcList.push(stoneNPC);npcs.stone=stoneNPC;
// interactables without a body: the longship, treasure chests, Yrsa's raven
function addStatic(o){const lab=document.createElement('div');lab.className='lbl';lab.innerHTML='<em></em><span></span>';lab.querySelector('span').textContent=o.name;labelsLayer.appendChild(lab);
  const n=Object.assign({static:true,talkR:2.6,yOff:1.6,marker:()=>'',lab,mk:lab.querySelector('em')},o);npcList.push(n);npcs[n.key]=n;return n;}
const shipNPC=addStatic({key:'longship',name:'Langschiff',pos:new T.Vector3(0,-50,0),yOff:2.6,talkR:2.4,ptxt:'An Bord gehen',off:()=>!launched||SAIL.on,act(){boardShip();}});
for(const c of CHESTS){const p=c.g.position;addStatic({key:'chest_'+c.id,name:'Schatztruhe',pos:new T.Vector3(p.x,p.y,p.z),yOff:1.4,talkR:2.3,ptxt:'Schatztruhe öffnen',off:()=>c.open,act(){openChest(c);}});}
const ISLE_NPC={
  bernstein:{key:'solveig',name:'Solveig Bernsteinhand',look:{skin:'#f2c9a0',hair:'#f0c060',tunic:'#c9762a',apron:'#efe0b8',braids:true,ribbon:'#f0a030',cheeks:true},
    extra:{key:'arne',name:'Arne der Fischer',look:{tunic:'#4a6b7a',hair:'#9a9a9a',beard:'#c9c9c9',girth:1.2,helmet:'plain',helmetC:'#6b5a3a'},
      lines:['Ich fische hier seit vierzig Jahren. Gefangen habe ich hauptsächlich nasse Füße.','Siehst du die Krabben am Strand? Ich sage ihnen jeden Morgen, dass ich keine Angst vor ihnen habe. Sie glauben mir nicht.','Bernstein ist versteinertes Baumharz. Sagt Solveig. Ich glaube, es sind Tränen von Seeungeheuern. Klingt besser.']}},
  rabenfels:{key:'yrsa',name:'Yrsa Rabenfeder',look:{skin:'#e8c4a4',hair:'#1c1c22',tunic:'#3a3d44',cape:'#15151a',fur:'#5a5f66',braids:true,ribbon:'#a33a2a'}},
  trollwald:{key:'eldrid',name:'Eldrid Wurzelhand',look:{skin:'#e8c4a4',hair:'#8a5a2a',tunic:'#4f6b34',cape:'#3c6328',fur:'#8a7a5a',braids:true,ribbon:'#c83a2a',cheeks:true}},
  glutholm:{key:'hallgerd',name:'Hallgerd Funkenhand',look:{skin:'#e0a880',hair:'#2a1a10',tunic:'#5a2420',apron:'#2f2b2a',braids:true,ribbon:'#ff7a2a',weapon:'hammer',girth:1.2}},
  frost:{key:'hrolf',name:'Hrolf Frostbart',look:{skin:'#efc6a8',hair:'#e9eef2',beard:'#f2f6f8',tunic:'#2f5b86',cape:'#e9eef2',fur:'#ffffff',collar:true,girth:1.5,helmet:'horn',helmetC:'#cfe3f0'},
    extra:{key:'tove',name:'Tove die Eisfischerin',look:{tunic:'#7a3d5a',hair:'#d8a24a',braids:true,cheeks:true,cape:'#e9eef2',fur:'#ffffff'},
      lines:['Hier ist es so kalt, dass die Fische schon gefroren aus dem Eisloch springen. Praktisch.','Hrolf behauptet, er hat einmal einen Eiswolf mit einem einzigen Blick verjagt. Ich glaube, es war ein Schneehase.','Der Schneemann da drüben heißt Torvald. Er ist genauso stark wie der echte, und ungefähr genauso gesprächig.']}}};
for(const I of ISLANDS){const c=ISLE_NPC[I.id];
  addNPC(c.key,c.name,I.tp[0],I.tp[1],c.look,{face:I.tf,act(){trader(c.key);}});
  if(c.extra)addNPC(c.extra.key,c.extra.name,I.wc.x,I.wc.z,c.extra.look,{wander:5,act(){say(c.extra.name,c.extra.lines[Math.floor(Math.random()*c.extra.lines.length)]);}});
  if(I.totem)addStatic({key:'rabe',name:'Der Rabe',pos:new T.Vector3(I.totem[0],groundH(I.totem[0],I.totem[1]),I.totem[1]),yOff:4.2,talkR:2.8,ptxt:'Reden: Der Rabe',
    act(){say('Der Rabe',['Krah! Silber! Krah! Glänzend! Krah! Ich mag glänzende Sachen.','Krah! Krähenbart? Schlechter Name! Krähen sind dumm. Ich bin ein Rabe. Krah!','Krah! Yrsa sagt, ich darf nicht über die Preise reden. Krah! Viel zu teuer! Krah!'][Math.floor(Math.random()*3)]);}});
}
const ISLE_LABELS=[{name:'Fjordheim',sub:'Heimat',x:0,z:2,y:24},...ISLANDS.map(I=>({name:I.name,sub:I.sub,x:I.x,z:I.z,y:24}))];
for(const L of ISLE_LABELS){const el=document.createElement('div');el.className='lbl isle';el.innerHTML='<em></em><span></span>';el.querySelector('em').textContent=L.name;el.querySelector('span').textContent=L.sub;el.hidden=true;labelsLayer.appendChild(el);L.el=el;}
function openChest(c){if(c.open)return;c.open=true;if(!Q.sea.c.includes(c.id))Q.sea.c.push(c.id);P.coins+=c.silver;sfx('level');sfx('coin');
  const p=c.g.position;fxSparkle(p.x,p.y+.8,p.z,50,COL.coin,3);floatText(p.x,p.y+1.6,p.z,'+'+c.silver+' Silber','big');
  toast('Schatz gefunden!',c.silver+' Silber wandern in Eiras Beutel. Bei den Händlern gibt es dafür gute Ausrüstung.');save();}''')
# enemies
region('const ET={','function spawnWolves(){','''const ET={
  wolf:{hp:30,dmg:5,speed:4.6,walk:1.5,reach:1.5,rate:1.1,aggro:11,leash:22,xp:20,coin:.5,silver:[1,1],r:.55,beast:true,respawn:40,starY:1.4,barY:1.5},
  raider:{hp:60,dmg:9,speed:3.7,walk:1.2,reach:1.8,rate:1.25,aggro:13,leash:26,xp:40,coin:1,silver:[2,2],r:.5,starY:2.35,barY:2.5},
  boss:{hp:260,dmg:13,speed:3.3,walk:1.1,reach:2.2,rate:1.5,aggro:14,leash:28,xp:150,coin:1,silver:[10,10],r:.8,heavy:true,armor:true,title:'Grimkel Eisenbart',starY:2.35,barY:3.4},
  crab:{hp:42,dmg:7,speed:3.2,walk:1,reach:1.5,rate:1.2,aggro:9,leash:16,xp:28,coin:.8,silver:[1,3],r:.6,beast:true,respawn:60,model:'crab',starY:1.25,barY:1.35},
  kingcrab:{hp:240,dmg:14,speed:3,walk:.9,reach:2.5,rate:1.5,aggro:11,leash:18,xp:130,coin:1,silver:[25,25],r:1.15,beast:true,heavy:true,boss:true,scale:2,model:'crab',title:'Die Königskrabbe',starY:1.25,barY:2.7},
  robber:{hp:85,dmg:12,speed:3.8,walk:1.2,reach:1.8,rate:1.2,aggro:13,leash:24,xp:50,coin:1,silver:[3,5],r:.5,respawn:75,model:'robber',starY:2.35,barY:2.5},
  captain:{hp:320,dmg:17,speed:3.4,walk:1.1,reach:2.2,rate:1.4,aggro:14,leash:26,xp:190,coin:1,silver:[40,40],r:.8,heavy:true,boss:true,model:'captain',title:'Hauptmann Krähenbart',starY:2.35,barY:3.3},
  icewolf:{hp:80,dmg:13,speed:5,walk:1.5,reach:1.6,rate:1.05,aggro:12,leash:22,xp:55,coin:1,silver:[3,6],r:.6,beast:true,respawn:75,model:'icewolf',starY:1.4,barY:1.6},
  alpha:{hp:400,dmg:21,speed:4.6,walk:1.4,reach:2.3,rate:1.2,aggro:14,leash:24,xp:270,coin:1,silver:[60,60],r:1,beast:true,heavy:true,boss:true,scale:1.6,model:'icewolf',title:'Frostzahn der Leitwolf',starY:1.4,barY:2.6},
  troll:{hp:150,dmg:18,speed:3,walk:1,reach:2.1,rate:1.5,aggro:12,leash:22,xp:75,coin:1,silver:[5,8],r:.8,heavy:true,respawn:90,model:'troll',starY:3,barY:3.3},
  grumbold:{hp:650,dmg:27,speed:2.9,walk:.9,reach:2.6,rate:1.6,aggro:13,leash:22,xp:330,coin:1,silver:[70,70],r:1.2,heavy:true,boss:true,model:'grumbold',title:'Grumbold der Bergtroll',starY:4,barY:4.6},
  salamander:{hp:115,dmg:16,speed:4.2,walk:1.3,reach:1.7,rate:1.1,aggro:12,leash:20,xp:70,coin:1,silver:[4,7],r:.7,beast:true,respawn:80,model:'lizard',starY:1.1,barY:1.3},
  glutwurm:{hp:800,dmg:31,speed:3.6,walk:1.1,reach:2.8,rate:1.4,aggro:14,leash:22,xp:400,coin:1,silver:[90,90],r:1.5,beast:true,heavy:true,boss:true,scale:2.4,model:'lizard',title:'Der Glutwurm',starY:1.1,barY:3}};
const TROLL_LOOK={skin:'#8fa35e',hair:'#3e4a26',beard:'#3e4a26',tunic:'#6b4a2e',pants:'#4a3a28',fur:'#5a4a36',trim:'#3e4a26',weapon:'hammer',girth:1.8,scale:1.4,bald:true};
let enemies=[],respawns=[];
function spawnEnemy(type,x,z){
  const d=ET[type];let m;
  if(type==='wolf')m=wolfModel();
  else if(d.model==='icewolf')m=wolfModel('#dfe7ee','#a3b3c2','#ffffff','#7fdcff');
  else if(d.model==='crab')m=crabModel();
  else if(type==='raider')m=viking({tunic:'#4b4f55',pants:'#2f2f33',trim:'#7a7f86',helmet:'horn',helmetC:'#6e7378',beard:'#3b2a1e',hair:'#2b1d14',cape:'#2a2d33',fur:'#5d544b',shield:['#3a3d42','#8a8d91'],weapon:'axe',girth:1.2});
  else if(d.model==='robber')m=viking({tunic:'#2d3b33',pants:'#2a2622',trim:'#6b6e73',helmet:'plain',helmetC:'#55595e',beard:'#1c1612',hair:'#1c1612',cape:'#1c1c22',fur:'#3a3430',shield:['#1c1c22','#6b6e73'],weapon:'axe',girth:1.2});
  else if(d.model==='troll')m=viking(TROLL_LOOK);
  else if(d.model==='grumbold')m=viking(Object.assign({},TROLL_LOOK,{skin:'#7d9450',cape:'#4a3a28',girth:2.1,scale:1.9}));
  else if(d.model==='lizard')m=lizardModel();
  else if(d.model==='captain')m=viking({tunic:'#1f2a24',pants:'#1c1c22',trim:'#a33a2a',helmet:'wing',helmetC:'#2a2d33',wingC:'#15151a',beard:'#15151a',hair:'#15151a',cape:'#15151a',fur:'#2a2622',shield:['#15151a','#a33a2a'],weapon:'axe',girth:1.5,scale:1.3});
  else m=viking({tunic:'#3a3f46',pants:'#26262a',trim:'#a33a2a',helmet:'horn',helmetC:'#4d5156',beard:'#9aa0a6',hair:'#5a5f66',cape:'#5b1f1f',fur:'#3a3430',shield:['#5b1f1f','#26262a'],weapon:'axe',girth:1.5,scale:1.35});
  if(d.scale)m.g.scale.setScalar(d.scale);
  m.g.position.set(x,groundH(x,z),z);scene.add(m.g);
  const stars=new T.Group();for(let i=0;i<3;i++){const s=new T.Mesh(new T.OctahedronGeometry(.13),new T.MeshBasicMaterial({color:'#ffe066'}));s.position.set(Math.cos(i*2.1)*.45,0,Math.sin(i*2.1)*.45);stars.add(s);}
  stars.position.y=d.starY;stars.visible=false;m.g.add(stars);
  const bar=document.createElement('div');bar.className='eb'+(d.title?' boss':'');bar.innerHTML=(d.title?'<b></b>':'')+'<i></i>';if(d.title)bar.querySelector('b').textContent=d.title;bar.hidden=true;labelsLayer.appendChild(bar);
  const e={type,d,m,hp:d.hp,max:d.hp,home:{x,z},state:'idle',atk:0,anim:0,stun:0,ph:rnd()*6,wt:rnd()*3,tx:x,tz:z,dead:0,hit:0,face:rnd()*6,stars,bar,fill:bar.querySelector('i'),base:m.g.scale.x,barY:d.barY};
  enemies.push(e);return e;
}
function removeEnemy(e){scene.remove(e.m.g);e.bar.remove();e.gone=true;}
function spawnIslandEnemies(){for(const I of ISLANDS)for(const s of I.spawns){if(ET[s.type].boss&&Q.sea.b.includes(s.type))continue;spawnEnemy(s.type,s.x,s.z);}}
''')
rep('''  for(const e of enemies)if(e.type!=='wolf'){scene.remove(e.m.g);e.bar.remove();}
  enemies=enemies.filter(e=>e.type==='wolf');''','''  const isRaid=e=>e.type==='raider'||e.type==='boss';
  for(const e of enemies)if(isRaid(e)){scene.remove(e.m.g);e.bar.remove();}
  enemies=enemies.filter(e=>!isRaid(e));''')
rep("if(!fromIdea&&Math.random()<.12){","if(!fromIdea&&Math.random()<.12+gearStat('crit')/100){")
rep("if(e.type==='boss'&&e.stun<=0&&!fromIdea){","if(e.d.armor&&e.stun<=0&&!fromIdea){")
rep("if(e.type!=='boss'){const dx=p.x-P.pos.x","if(!e.d.heavy){const dx=p.x-P.pos.x")
rep("floatText(p.x,p.y+(e.type==='wolf'?1.4:2.4)*e.base,p.z,","floatText(p.x,p.y+e.barY-.1,p.z,")
rep("fxSparks(p.x,p.y+(e.type==='wolf'?.8:1.3)*e.base,p.z,crit?20:10);","fxSparks(p.x,p.y+e.barY*.5,p.z,crit?20:10);")
rep("if(Math.random()<e.d.coin){const n=e.type==='boss'?10:e.type==='raider'?2:1;","if(Math.random()<e.d.coin){const n=e.d.silver[0]+Math.floor(Math.random()*(e.d.silver[1]-e.d.silver[0]+1));")
rep("if(e.type!=='wolf'&&Q.raid.s===1){","if(e.d.boss&&!Q.sea.b.includes(e.type)){Q.sea.b.push(e.type);floatText(p.x,p.y+e.barY,p.z,'Besiegt!','big');toast(e.d.title+' ist besiegt!','Die Schatztruhe ganz in der Nähe gehört jetzt dir.');save();}\n  if((e.type==='raider'||e.type==='boss')&&Q.raid.s===1){")
rep("if(e.type==='wolf')respawns.push({t:40,x:e.home.x,z:e.home.z});","if(e.d.respawn)respawns.push({t:e.d.respawn,x:e.home.x,z:e.home.z,type:e.type});")
rep("if(e.type==='wolf')animWolf(e.m,0,0);else animHuman(e.m,0,0);","if(e.d.beast)animWolf(e.m,0,0);else animHuman(e.m,0,0);")
rep("dp<d.aggro&&pv>30&&dh<d.leash","dp<d.aggro&&!inSafe(P.pos.x,P.pos.z)&&dh<d.leash")
rep("(dh>d.leash+6||!P.alive||pv<28)","(dh>d.leash+6||!P.alive||inSafe(P.pos.x,P.pos.z,2))")
rep("  if(e.type==='wolf'){animWolf(e.m,amt,e.ph);","  if(e.d.beast){animWolf(e.m,amt,e.ph);")
rep("spawnEnemy('wolf',respawns[i].x,respawns[i].z)","spawnEnemy(respawns[i].type||'wolf',respawns[i].x,respawns[i].z)")
# player stats
rep("P.lvl++;P.maxHp+=20;P.hp=P.maxHp;","P.lvl++;P.maxHp+=20;P.hp=maxHP();")
rep("if(P.hp>=P.maxHp){floatText","if(P.hp>=maxHP()){floatText")
rep("const h=Math.min(60,P.maxHp-P.hp);","const h=Math.min(60,maxHP()-P.hp);")
region('function hurtPlayer(n){','function attack(){','''function hurtPlayer(n){
  if(!P.alive||mode!=='play')return;
  n=Math.max(1,Math.round(n*30/(30+gearStat('def'))));
  P.hp-=n;P.lastHurt=playTime;P.hurtT=.25;flash('hurt');sfx('hurt');floatText(P.pos.x,P.pos.y+1.9,P.pos.z,'-'+n,'bad');
  if(P.hp<=0){P.hp=0;P.alive=false;mode='dead';
    const I=isleOf(P.pos.x,P.pos.z),aboard=I&&shipAt===I.id;
    $('deadP').textContent=aboard?'Die Mannschaft trägt Eira zurück zum Langschiff. Nach einer Mütze Schlaf an Deck steht sie wieder auf den Beinen.':'Torvald trägt Eira nach Hause ins Langhaus. Eine Nacht guter Schlaf, und sie steht wieder auf den Beinen.';
    $('dead').hidden=false;$('prompt').hidden=true;
    setTimeout(()=>{$('dead').hidden=true;P.alive=true;P.hp=maxHP();
      if(aboard){const d=I.dock;P.pos.set(d.px,walkH(d.px,d.pz),d.pz);P.face=d.pf;}else{P.pos.set(0,groundH(0,19),19);P.face=Math.PI;}
      for(const e of enemies)if(!e.dead&&e.state!=='idle')e.state='return';mode='play';save();},3200);}
}
''')
