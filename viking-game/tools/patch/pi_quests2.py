# Quests of the outer islands: the pirate map, Edda's gems and the contest of Ulfsvik
rep("runes:{s:0,lit:[]}}","runes:{s:0,lit:[]},karte:{s:0,maps:[]},gems:{s:0,got:[]},wett:{s:0,done:[],race:0,t:0,rid:0}}",2)
rep("Q.runes.lit=Q.runes.lit||[];","Q.runes.lit=Q.runes.lit||[];Q.karte.maps=Q.karte.maps||[];Q.gems.got=Q.gems.got||[];Q.wett.done=Q.wett.done||[];Q.wett.race=0;Q.wett.t=0;Q.wett.rid=0;")
rep("syncTrollNPC();}","syncTrollNPC();syncQuests3();}")
rep("function updateQuests(dt,t){","function updateQuests(dt,t){updateQuests3(dt,t);")
rep("""  if(ru.s===2)L.push(['Die fünf Schwestersteine','Kehre zu Gunnhild nach Fjordheim zurück',tgt('fjordheim',npcs.gunnhild.pos)]);
}""","""  if(ru.s===2)L.push(['Die fünf Schwestersteine','Kehre zu Gunnhild nach Fjordheim zurück',tgt('fjordheim',npcs.gunnhild.pos)]);
  questEntries3(L);
}""")
rep("['Kehre zu Gunnhild zurück',Q.runes.s>=3]]}];",r"""['Kehre zu Gunnhild zurück',Q.runes.s>=3]]},
  {n:'Die Piratenkarte',w:'Sturmwacht und die Pirateninseln',st:()=>Q.karte.s===0?0:Q.karte.s>=4?2:1,steps:()=>[["Besiege Käpt'n Rotbart auf der Säbelbucht",Q.karte.maps.includes('rotbart')||Q.karte.s>=2],["Besiege Käpt'n Knochenhand auf der Schädelinsel",Q.karte.maps.includes('knochenhand')||Q.karte.s>=2],['Bring die Kartenhälften zu Königin Sigrun',Q.karte.s>=3],['Grab den Schatz der Meere in der Diamantbucht aus',Q.karte.s>=4]]},
  {n:'Funkelsteine',w:'Funkelbucht und Sturmwacht',st:()=>Q.gems.s===0?0:Q.gems.s>=5?2:1,steps:()=>[[`Kristalle aus der Kristallbucht (${gemCount('k')}/3)`,gemCount('k')>=3||Q.gems.s>=2],[`Rubine aus der Rubinbucht (${gemCount('r')}/3)`,gemCount('r')>=3||Q.gems.s>=2],[`Ein Diamant aus der Diamantbucht (${gemCount('d')}/1)`,gemCount('d')>=1||Q.gems.s>=2],['Bring die Edelsteine zu Edda',Q.gems.s>=4],['Bring die Königskrone zu Königin Sigrun',Q.gems.s>=5]]},
  {n:'Der Wettstreit von Ulfsvik',w:'Ulfsvik',st:()=>Q.wett.s===0?0:Q.wett.s>=3?2:1,steps:()=>[['Prüfung des Kopfes: die Rätsel von Skalde Bragi',Q.wett.done.includes('kopf')],['Prüfung der Beine: der Wettlauf zum Leuchtfeuer',Q.wett.done.includes('lauf')],['Prüfung des Mutes: Graufell der Riesenwolf',Q.wett.done.includes('mut')],['Kehre zu Jarl Ulfgar zurück',Q.wett.s>=3]]}];""")
rep("// HUD lines for the island quests\nfunction questEntries2(L){",r"""/* ---------------- quests of the outer islands ---------------- */
const BURG=ISL('burg'),FUNK=ISL('funkel'),ULF=ISL('ulfsvik');
// Queen Sigrun and her guards in the castle
let sigrunNPC,ulfgarNPC;
{const c=BURG.castle,W=c.W,[qx,qz]=W(0,2.6);
 sigrunNPC=addNPC('sigrun','Königin Sigrun',qx,qz,{skin:'#f2d2b0',hair:'#f0d080',tunic:'#2f5b9b',cape:'#7a1f2a',fur:'#f4efe6',collar:true,braids:true,ribbon:'#e8c45a',helmet:'wing',helmetC:'#e8c45a',wingC:'#ffffff'},
   {face:c.face,marker:()=>Q.karte.s===0?'!':Q.karte.s===2||Q.gems.s===4?'?':'',act:sigrunTalk});
 for(const s of[-1,1]){const [gx,gz]=W(s*2.9,13.6);addNPC('wache'+(s>0?'R':'L'),'Burgwache',gx,gz,{tunic:'#2f5b9b',armor:'#cfd5da',armorT:'#e8c45a',helmet:'plain',helmetC:'#cfd5da',beard:'#6b4a2e',weapon:'spear',girth:1.2},
   {face:c.face,act(){say('Burgwache',pick(['Halt! Wer da? Ach, du bist es, die kleine Heldin. Die Königin ist im Burghof.','Ich stehe hier seit sechs Stunden. Meine Füße sind eingeschlafen. Der Rest von mir auch fast.','Die Piraten wagen sich nicht an unsere Mauern. Aber unsere Schiffe überfallen sie ständig.']));}});}}
function sigrunTalk(){const k=Q.karte,g=Q.gems;
  if(g.s===4)return say('Königin Sigrun','Eine Krone aus Kristall, Rubin und Diamant? Von Edda Edelstein? Sie ist wunderschön! Damit sehe ich endlich aus wie eine richtige Königin und nicht wie meine Großmutter. Nimm diesen Ring als Dank, kleine Heldin.',[
    {t:'Sehr gern, Majestät!',f:()=>{g.s=5;giveItem('koeniginnenring');P.coins+=150;questDone('Funkelsteine','Königin Sigrun schenkt dir ihren Ring und 150 Silber. Der Ring liegt im Rucksack.',260);}}]);
  if(k.s===0)return say('Königin Sigrun','Willkommen auf Sturmwacht, Eira aus Fjordheim. Man erzählt sich von dir. Ich habe ein Problem: Zwei Piratenkapitäne überfallen meine Schiffe, Käpt\'n Rotbart von der Säbelbucht und Käpt\'n Knochenhand von der Schädelinsel. Jeder von ihnen trägt eine Hälfte einer alten Schatzkarte bei sich. Besiege beide und bring mir die zwei Hälften.',[
    {t:'Ich hole mir die Karte!',f:()=>{k.s=1;k.maps=[];checkMaps(true);questStart('Die Piratenkarte','Besiege Käpt\'n Rotbart (Säbelbucht) und Käpt\'n Knochenhand (Schädelinsel) und bring ihre Kartenhälften zu Königin Sigrun.');}},{t:'Vielleicht später.'}]);
  if(k.s===1)return say('Königin Sigrun',`Du hast ${k.maps.length} von 2 Kartenhälften. Rotbart lagert auf der Säbelbucht, Knochenhand hinter dem Totenkopffelsen der Schädelinsel. Gib auf dich acht.`);
  if(k.s===2)return say('Königin Sigrun','Beide Hälften! Lass sehen... Hier eine Bucht voller Diamanten, und hier ein großes Kreuz. Das ist die Funkelbucht! Der Schatz der Meere liegt in der Diamantbucht, gleich neben dem Kristalldrachen. Grab ihn aus, Eira. Was du findest, gehört dir.',[
    {t:'Auf zur Funkelbucht!',f:()=>{k.s=3;sfx('quest');toast('Die Karte ist vollständig','Grab den Schatz der Meere in der Diamantbucht auf der Funkelbucht aus.');save();}}]);
  if(k.s===3)return say('Königin Sigrun','Die Diamantbucht auf der Funkelbucht. Und vergiss nicht: Der Kristalldrache schläft dort nicht besonders tief.');
  return say('Königin Sigrun',pick(['Seit Rotbart und Knochenhand besiegt sind, segeln meine Schiffe wieder sicher. Der ganze Norden spricht von dir.','Wenn du einmal eine Burg brauchst: Ich habe eine übrig. Na gut, nur einen Turm. Einen kleinen.','Mein Waffenmeister Gunnar sagt, du schlägst zu wie ein Ritter. Er meint das als Kompliment.']));
}
function checkMaps(quiet){const k=Q.karte;if(k.s!==1)return;let ch=false;
  for(const b of ['rotbart','knochenhand'])if(beaten(b)&&!k.maps.includes(b)){k.maps.push(b);ch=true;}
  if(k.maps.length>=2)k.s=2;
  if(ch&&!quiet){sfx('quest');toast('Eine Kartenhälfte!',k.s===2?'Beide Hälften! Bring sie zu Königin Sigrun auf Sturmwacht.':'Die andere Hälfte hat der zweite Piratenkapitän.');}
  if(ch)save();}
// the treasure of the seas, buried in the diamond cove
const DCOVE=FUNK.coves.find(c=>c.kind==='diamant'),MAPX=DCOVE.spots[1];
{const g=new T.Group(),mound=mesh(new T.SphereGeometry(.7,12,8),'#8a7a8a');mound.scale.y=.3;g.add(mound);
  for(const s of[-1,1]){const st=mesh(new T.BoxGeometry(.12,.05,1.3),'#c8401a',0,.22,0);st.rotation.y=s*.8;g.add(st);}
  addPick(MAPX.x,MAPX.z,g,()=>Q.karte.s===3,()=>{Q.karte.s=4;fxDust(MAPX.x,groundH(MAPX.x,MAPX.z),MAPX.z,24);sfx('level');floatText(MAPX.x,groundH(MAPX.x,MAPX.z)+1.6,MAPX.z,'Der Schatz der Meere!','big');
    giveItem('sturmklinge','better');P.coins+=350;questDone('Die Piratenkarte','Eira gräbt die Sturmklinge und 350 Silber aus.',420);},false);}
// Edda's gems: three crystals, three rubies, one diamond
const GEMP=[];
function gemModel(kind){const G=GEM[kind],g=new T.Group(),m=new T.MeshBasicMaterial({color:G.c,toneMapped:false});
  for(let j=0;j<3;j++){const c=new T.Mesh(new T.OctahedronGeometry(.16,0),m);c.scale.y=2;c.position.set((j-1)*.15,.1+j%2*.08,0);c.rotation.z=(j-1)*.3;g.add(c);}g.position.y=.5;return g;}
for(const c of FUNK.coves){const pre=c.kind[0],n=c.kind==='diamant'?1:3;
  for(let i=0;i<n;i++){const p=c.spots[i],id=pre+i;GEMP.push({id,x:p.x,z:p.z,kind:c.kind});
    addPick(p.x,p.z,gemModel(c.kind),()=>Q.gems.s===1&&!Q.gems.got.includes(id),()=>{Q.gems.got.push(id);sfx('coin');fxSparkle(p.x,groundH(p.x,p.z)+1,p.z,20,new T.Color(GEM[c.kind].c),2);
      floatText(p.x,groundH(p.x,p.z)+1.4,p.z,GEM[c.kind].n+'!','big');
      if(!gemsMissing().length){Q.gems.s=2;toast('Alle Edelsteine gesammelt','Bring sie zu Edda Edelstein.');}else toast(GEM[c.kind].n+' gefunden','Es fehlen noch: '+gemsMissing().join(', ')+'.');save();});}}
const gemCount=pre=>Q.gems.got.filter(id=>id[0]===pre).length;
function gemsMissing(){const m=[],k=3-gemCount('k'),r=3-gemCount('r'),d=1-gemCount('d');
  if(k>0)m.push(k+(k>1?' Kristalle':' Kristall'));if(r>0)m.push(r+(r>1?' Rubine':' Rubin'));if(d>0)m.push('1 Diamant');return m;}
npcs.edda.marker=()=>Q.gems.s===0?'!':Q.gems.s===2?'?':'';
TRADERS.edda.quest=()=>{const g=Q.gems;
  if(g.s===0)return [{t:'Kann ich dir helfen?',f:()=>say('Edda Edelstein','Oh, wie lieb! Königin Sigrun hat bei mir eine Krone bestellt, aber ich traue mich nicht in die Buchten. Dort wimmelt es von Kristallechsen. Ich brauche drei Kristalle aus der Kristallbucht, drei Rubine aus der Rubinbucht und einen Diamanten aus der Diamantbucht. Den bewacht leider der Kristalldrache.',[
    {t:'Ich hole dir die Edelsteine!',f:()=>{g.s=1;g.got=[];questStart('Funkelsteine','Sammle 3 Kristalle, 3 Rubine und 1 Diamanten in den drei Buchten der Funkelbucht.');}},{t:'Vielleicht später.'}])}];
  if(g.s===1)return [{t:'Welche Steine fehlen noch?',f:()=>say('Edda Edelstein','Dir fehlen noch: '+gemsMissing().join(', ')+'. Sie glitzern am Boden der Buchten, du kannst sie gar nicht übersehen.')}];
  if(g.s===2)return [{t:'Hier sind die Edelsteine!',f:()=>say('Edda Edelstein','Wunderbar! *schleif* *klopf* *polier* ... Fertig! Zwei Kronen: eine kleine für dich, weil du so tapfer warst, und eine große für Königin Sigrun. Bringst du sie ihr nach Sturmwacht?',[
    {t:'Mache ich!',f:()=>{g.s=4;giveItem('funkelkrone');sfx('level');toast('Funkelkrone erhalten','Sie liegt im Rucksack. Bring die Königskrone zu Königin Sigrun auf Sturmwacht.');save();}}])}];
  return [];};
// Ulfsvik: Jarl Ulfgar's three trials
{const L2=ULF.L2,face=faceTo(...L2(-6.6,0),ULF.vil.x,ULF.vil.z);
  {const [x,z]=L2(-6.6,0);ulfgarNPC=addNPC('ulfgar','Jarl Ulfgar',x,z,{skin:'#e8b890',hair:'#c9c2b8',beard:'#e9e4da',tunic:'#2f6a9b',cape:'#8a2f2a',fur:'#8a8580',collar:true,helmet:'horn',helmetC:'#e8c45a',girth:1.8,scale:1.1,weapon:'axe'},
    {face,marker:()=>Q.wett.s===0?'!':Q.wett.s===2?'?':'',act:ulfgarTalk});}
  {const [x,z]=L2(-3.5,-6.5);addNPC('bragi','Skalde Bragi',x,z,{tunic:'#6b4a9b',hair:'#8a5a2a',beard:'#8a5a2a',cape:'#3a2a4a',fur:'#c9b48a'},
    {face:faceTo(x,z,ULF.vil.x,ULF.vil.z),marker:()=>Q.wett.s===1&&!Q.wett.done.includes('kopf')?'?':'',act:bragiTalk});}
  {const [x,z]=L2(3,-3);addNPC('ragna','Ragna',x,z,{tunic:'#c9762a',hair:'#f0c060',braids:true,cheeks:true,ribbon:'#2f6a9b',scale:.85},{wander:6,act(){say('Ragna',pick(['Bist du wirklich aus Fjordheim? Da sollen die Männer so stark sein, dass sie Bäume ausreißen. Und sie dann nicht wieder einpflanzen können.','Graufell hat letzte Woche mein Lieblingsschaf geholt. Es hieß Wolke.','Unser Jarl ist der stärkste Mann im ganzen Fjord! Sagt er jedenfalls.']));}});}
  {const [x,z]=L2(3,4);addNPC('halvar','Halvar der Hornbläser',x,z,{tunic:'#4a6b3a',hair:'#2a1a10',beard:'#2a1a10',girth:1.4,helmet:'plain',helmetC:'#8a8d91'},{wander:6,act(){say('Halvar der Hornbläser',pick(['Ich blase das Horn, wenn Feinde kommen. Oder wenn das Essen fertig ist. Meistens wegen dem Essen.','Siehst du das Leuchtfeuer oben auf dem Hügel? Wer es schnell anzünden kann, ist ein echter Läufer.','Bjarke und Ulfgar haben sich als Kinder um einen Honigkuchen gestritten. Seitdem reden sie nicht miteinander.']));}});}}
const RIDDLES3=[
  ['Was hat einen Hals, aber keinen Kopf?',['Eine Flasche','Ein Troll','Ein Schaf'],0],
  ['Was kann man fangen, aber nicht werfen?',['Einen Fisch','Eine Erkältung','Einen Ball'],1],
  ['Je mehr davon da ist, desto weniger siehst du. Was ist das?',['Ein Schild','Ein Berg','Die Dunkelheit'],2],
  ['Was gehört dir, wird aber von anderen viel öfter benutzt als von dir?',['Dein Name','Dein Schwert','Dein Boot'],0]];
function bragiTalk(){const w=Q.wett;
  if(w.s!==1||w.done.includes('kopf'))return say('Skalde Bragi',pick(['Ich bin Bragi, der Skalde. Ich dichte Lieder über Helden. Über dich habe ich schon drei Strophen. Und einen Reim auf Fjordheim: Ordheim. Daran arbeite ich noch.','Ein gutes Rätsel ist wie ein guter Met: Es steigt einem langsam in den Kopf.','Weißt du, was das Schwerste an meinem Beruf ist? Reime auf Wikinger. Es gibt keine.']));
  if(w.rid===0)return say('Skalde Bragi','Die Prüfung des Kopfes! Ich stelle dir vier Rätsel. Aber Vorsicht: Bei einer falschen Antwort fangen wir wieder von vorne an.',[{t:'Ich bin bereit.',f:bragiRiddle},{t:'Gleich.'}]);
  bragiRiddle();}
function bragiRiddle(){const w=Q.wett,[q,opts,ok]=RIDDLES3[w.rid];
  say('Skalde Bragi, Rätsel '+(w.rid+1)+' von '+RIDDLES3.length,q,opts.map((t,i)=>({t,f:()=>{
    if(i!==ok){w.rid=0;return say('Skalde Bragi','Ha! Falsch! Wie gesagt: zurück zum Anfang.',[{t:'Noch einmal von vorn',f:bragiRiddle},{t:'Später'}]);}
    w.rid++;sfx('quest');if(w.rid<RIDDLES3.length)return bragiRiddle();
    w.rid=0;w.done.push('kopf');checkWett();say('Skalde Bragi','Alle vier! Bei Odins Augenklappe, du hast einen schnellen Kopf. Die Prüfung des Kopfes ist bestanden. Darüber dichte ich ein Lied!');save();}})));}
function wettMissing(){const w=Q.wett,m=[];if(!w.done.includes('kopf'))m.push('Kopf (Skalde Bragi)');if(!w.done.includes('lauf'))m.push('Beine (Wettlauf)');if(!w.done.includes('mut'))m.push('Mut (Graufell)');return m;}
function checkWett(){const w=Q.wett;if(w.s!==1)return;
  if(beaten('graufell')&&!w.done.includes('mut')){w.done.push('mut');toast('Prüfung des Mutes bestanden','Graufell der Riesenwolf ist besiegt.');save();}
  if(['kopf','lauf','mut'].every(k=>w.done.includes(k))){w.s=2;sfx('level');toast('Alle drei Prüfungen bestanden!','Kehre zu Jarl Ulfgar zurück.');save();}}
function startRace(){const w=Q.wett,b=ULF.beacon,d=Math.hypot(b.x-ulfgarNPC.pos.x,b.z-ulfgarNPC.pos.z);w.race=1;w.t=Math.round(d*2/5.2)+8;
  say('Jarl Ulfgar',`Lauf zum Leuchtfeuer oben auf dem Hügel, zünde es an und komm zurück zu mir. Du hast ${w.t} Atemzüge! Los!`);sfx('quest');}
function ulfgarTalk(){const w=Q.wett;
  if(w.s===0)return say('Jarl Ulfgar','Ha! Eine Wikingerin aus Fjordheim! Seit hundert Jahren streiten unsere Dörfer, wer die stärkeren Wikinger hat. Bjarke sagt Fjordheim, ich sage Ulfsvik. Du bist zwar klein, aber beweise es mir: Besteh drei Prüfungen. Die Prüfung des Kopfes bei meinem Skalden Bragi. Die Prüfung der Beine, einen Wettlauf zum Leuchtfeuer auf dem Hügel. Und die Prüfung des Mutes: Besiege Graufell, den Riesenwolf, der unsere Schafe frisst.',[
    {t:'Ich nehme die Herausforderung an!',f:()=>{w.s=1;w.done=[];questStart('Der Wettstreit von Ulfsvik','Besteh die drei Prüfungen von Jarl Ulfgar: Kopf (Skalde Bragi), Beine (Wettlauf zum Leuchtfeuer) und Mut (Graufell der Riesenwolf).');checkWett();}},{t:'Später vielleicht.'}]);
  if(w.s===1){if(w.race)return say('Jarl Ulfgar','Was stehst du hier herum? Lauf! Das Leuchtfeuer auf dem Hügel!');
    const o=[];if(!w.done.includes('lauf'))o.push({t:'Ich bin bereit für den Wettlauf!',f:startRace});o.push({t:'Auf Wiedersehen'});
    return say('Jarl Ulfgar',`Du hast ${w.done.length} von 3 Prüfungen bestanden. Noch offen: ${wettMissing().join(', ')}.`+(w.done.includes('lauf')?'':' Für den Wettlauf sag mir Bescheid, dann drehe ich die Sanduhr um.'),o);}
  if(w.s===2)return say('Jarl Ulfgar','Kopf, Beine und Mut! Ich gebe es zu: Fjordheim hat starke Wikinger. Oder wenigstens eine sehr starke kleine Wikingerin. Von heute an sind Ulfsvik und Fjordheim Freunde. Nimm meinen Jarlshelm, und richte Bjarke aus, dass sein Bart trotzdem schief ist.',[
    {t:'Freunde! Danke, Jarl Ulfgar.',f:()=>{w.s=3;giveItem('jarlshelm');P.coins+=120;questDone('Der Wettstreit von Ulfsvik','Jarl Ulfgar schenkt dir seinen Jarlshelm und 120 Silber. Ulfsvik und Fjordheim sind jetzt Freunde.',320);}}]);
  return say('Jarl Ulfgar',pick(['Freundin aus Fjordheim! Setz dich ans Feuer. Wir haben Met, Fisch und noch mehr Fisch.','Bjarke hat mir einen Brief geschickt. Er schreibt, sein Bart ist nicht schief. Ha!','Seit Graufell fort ist, grasen unsere Schafe wieder friedlich. Na ja, so friedlich Schafe eben sind.']));
}
let beaconEm=null;
function beaconFire(on){const b=ULF.beacon;if(on&&!beaconEm){beaconEm={k:'fire',x:b.x,y:b.y+1.3,z:b.z,a:0,s:1.3};emitters.push(beaconEm);}
  else if(!on&&beaconEm){const i=emitters.indexOf(beaconEm);if(i>=0)emitters.splice(i,1);beaconEm=null;}}
function syncQuests3(){beaconFire(Q.wett.done.includes('lauf')||Q.wett.race===2);}
function updateQuests3(dt,t){
  if(Q.karte.s===1)checkMaps();
  const w=Q.wett;if(w.s===1)checkWett();
  if(w.race&&mode==='play'){w.t-=dt;
    if(w.race===1&&Math.hypot(P.pos.x-ULF.beacon.x,P.pos.z-ULF.beacon.z)<2.8){w.race=2;beaconFire(true);sfx('quest');toast('Das Leuchtfeuer brennt!','Jetzt schnell zurück zu Jarl Ulfgar!');}
    else if(w.race===2&&Math.hypot(P.pos.x-ulfgarNPC.pos.x,P.pos.z-ulfgarNPC.pos.z)<3.4){w.race=0;w.done.push('lauf');sfx('level');floatText(P.pos.x,P.pos.y+2.2,P.pos.z,'Geschafft!','big');
      toast('Prüfung der Beine bestanden',`Noch ${fmtT(w.t)} übrig. Jarl Ulfgar staunt mit offenem Mund.`);checkWett();save();}
    else if(w.t<=0){w.race=0;w.t=0;beaconFire(false);sfx('hurt');toast('Zu langsam!','Sprich noch einmal mit Jarl Ulfgar, um es erneut zu versuchen.');}}
}
function questEntries3(L){const k=Q.karte,g=Q.gems,w=Q.wett;
  if(k.s===1){const need=[['rotbart','saebel'],['knochenhand','schaedel']].filter(([b])=>!k.maps.includes(b));const n=need.find(([,i])=>i===hereId())||need[0];
    L.push(['Die Piratenkarte',`Besiege die Piratenkapitäne (${k.maps.length}/2 Kartenhälften)`,n?tgt(n[1],ISL(n[1]).chest):null]);}
  if(k.s===2)L.push(['Die Piratenkarte','Bring die Kartenhälften zu Königin Sigrun',tgt('burg',sigrunNPC.pos)]);
  if(k.s===3)L.push(['Die Piratenkarte','Grab den Schatz der Meere in der Diamantbucht aus',tgt('funkel',MAPX)]);
  if(g.s===1){const m=GEMP.filter(p=>!g.got.includes(p.id));let b=m[0];for(const p of m)if(Math.hypot(p.x-P.pos.x,p.z-P.pos.z)<Math.hypot(b.x-P.pos.x,b.z-P.pos.z))b=p;
    L.push(['Funkelsteine','Sammle Edelsteine: '+gemsMissing().join(', '),b?tgt('funkel',b):null]);}
  if(g.s===2)L.push(['Funkelsteine','Bring die Edelsteine zu Edda Edelstein',tgt('funkel',npcs.edda.pos)]);
  if(g.s===4)L.push(['Funkelsteine','Bring die Königskrone zu Königin Sigrun',tgt('burg',sigrunNPC.pos)]);
  if(w.s===1){if(w.race===1)L.push(['Der Wettstreit von Ulfsvik',`Lauf zum Leuchtfeuer! (${fmtT(w.t)})`,ULF.beacon]);
    else if(w.race===2)L.push(['Der Wettstreit von Ulfsvik',`Schnell zurück zu Jarl Ulfgar! (${fmtT(w.t)})`,ulfgarNPC.pos]);
    else L.push(['Der Wettstreit von Ulfsvik','Prüfungen: '+wettMissing().join(', '),tgt('ulfsvik',!w.done.includes('kopf')?npcs.bragi.pos:!w.done.includes('lauf')?ulfgarNPC.pos:ULF.chest)]);}
  if(w.s===2)L.push(['Der Wettstreit von Ulfsvik','Kehre zu Jarl Ulfgar zurück',tgt('ulfsvik',ulfgarNPC.pos)]);
}

// HUD lines for the island quests
function questEntries2(L){""")
rep("window.__fj={ROW,","window.__fj={GEMP,MAPX,get sigrun(){return sigrunNPC},get ulfgar(){return ulfgarNPC},beaconFire,ROW,")
