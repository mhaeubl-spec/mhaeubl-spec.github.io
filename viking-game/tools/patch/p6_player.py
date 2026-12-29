region('/* ---------------- player ---------------- */','/* ---------------- DOM layers ---------------- */','''/* ---------------- items ---------------- */
// stats: atk = damage, def = armour, hp = extra life, spd = % faster, crit = % crit chance, regen = life per second
const ITEMS={
  holzschwert:{slot:'weapon',name:'Übungsschwert',price:2,atk:0,w:['sword'],c:'#b88a52',d:'Aus Eichenholz. Gut zum Üben, schlecht gegen Wölfe.'},
  eisenschwert:{slot:'weapon',name:'Eisenschwert',price:30,atk:7,w:['iron'],c:'#dfe5ea',d:'Von Asta geschmiedet. Klein, leicht und scharf.'},
  bartaxt:{slot:'weapon',name:'Bartaxt',price:40,atk:11,w:['axe'],c:'#a9b0b6',d:'Eine echte Wikingeraxt. Torvald benutzt so eine als Zahnstocher.'},
  walbeinspeer:{slot:'weapon',name:'Walbeinspeer',price:75,atk:15,crit:3,w:['spear',{head:'#f2ecd8',haft:'#7a5a36'}],c:'#f2ecd8',d:'Lang genug, um Krabben auf Abstand zu halten.'},
  rabenklinge:{slot:'weapon',name:'Rabenklinge',price:140,atk:20,crit:5,w:['sword',{blade:'#5d636c',fuller:'#2a2d33',guard:'#1c1c22',grip:'#2a1a10',len:1.1}],c:'#8a909a',d:'Dunkler Stahl, so scharf wie Yrsas Zunge.'},
  frostklinge:{slot:'weapon',name:'Frostklinge',price:220,atk:28,crit:8,w:['sword',{blade:'#bfe9ff',fuller:'#6cc4f2',guard:'#e9f4ff',grip:'#2f4a6b',len:1.2}],c:'#9fdcff',glow:true,d:'Im Nordlicht geschmiedet. Die Klinge glitzert vor Kälte.'},
  fluegelhelm:{slot:'helm',name:'Flügelhelm',price:6,def:2,look:{helmet:'wing',helmetC:'#b8bec2'},c:'#c8ced2',d:'Eiras Lieblingshelm. Die Flügel sind nur zur Zierde.'},
  lederkappe:{slot:'helm',name:'Lederkappe',price:14,def:4,look:{helmet:'plain',helmetC:'#7a5232'},c:'#a87444',d:'Weich, warm und riecht ein bisschen nach Ziege.'},
  bronzehelm:{slot:'helm',name:'Bronzehelm',price:45,def:7,look:{helmet:'horn',helmetC:'#b98a3c'},c:'#d9a54c',d:'Mit Hörnern. Sieht gefährlich aus, ist aber vor allem schwer.'},
  rabenhelm:{slot:'helm',name:'Rabenhelm',price:85,def:10,crit:3,look:{helmet:'wing',helmetC:'#3a3d44',wingC:'#1c1c22'},c:'#6b7078',d:'Schwarze Flügel, scharfer Blick.'},
  nordhelm:{slot:'helm',name:'Helm des Nordens',price:150,def:15,hp:20,look:{helmet:'horn',helmetC:'#cfe3f0'},c:'#cfe3f0',d:'Hält Hiebe und Schneestürme ab.'},
  lederwams:{slot:'chest',name:'Lederwams',price:20,def:6,hp:10,look:{armor:'#7a5232',armorT:'#c9a36a'},c:'#a87444',d:'Gutes Leder mit doppelten Nähten.'},
  krabbenpanzer:{slot:'chest',name:'Krabbenpanzer',price:60,def:11,hp:15,look:{armor:'#d0552f',armorT:'#f2a679'},c:'#e8683c',d:'Aus dem Panzer einer Riesenkrabbe. Riecht nur noch ein bisschen nach Meer.'},
  kettenhemd:{slot:'chest',name:'Kettenhemd',price:120,def:16,hp:20,look:{armor:'#8a9096',armorT:'#4d5258'},c:'#b4bac0',d:'Tausende kleine Ringe. Klirrt beim Gehen.'},
  nordlichtpanzer:{slot:'chest',name:'Nordlichtpanzer',price:190,def:24,hp:40,look:{armor:'#d9e6ee',armorT:'#4fc9a8'},c:'#bfe9ff',d:'Schimmert grün und blau wie der Himmel über Frostholm.'},
  lederstiefel:{slot:'boots',name:'Lederstiefel',price:12,def:2,spd:6,look:{boots:'#6b4a2e',cuff:'#c9a36a'},c:'#a87444',d:'Bequem auf Wegen und Planken.'},
  sandlaeufer:{slot:'boots',name:'Sandläufer',price:40,def:3,spd:12,look:{boots:'#c9a46a',cuff:'#f0d9a8'},c:'#e0bd80',d:'Leichte Stiefel für weiche Strände.'},
  seestiefel:{slot:'boots',name:'Seefahrerstiefel',price:65,def:6,spd:10,look:{boots:'#2a2d33',cuff:'#5a5f66'},c:'#6b7078',d:'Rutschfest auf nassen Decks.'},
  baerenstiefel:{slot:'boots',name:'Bärenfellstiefel',price:110,def:9,spd:14,look:{boots:'#5a3b20',cuff:'#efe6d8'},c:'#efe6d8',d:'Warm und schnell, sogar im Tiefschnee.'},
  kupferring:{slot:'ring',name:'Kupferring',price:12,crit:4,c:'#d08a4a',d:'Bringt Glück. Sagt jedenfalls Ulf.'},
  bernsteinring:{slot:'ring',name:'Bernsteinring',price:45,crit:5,atk:2,c:'#f0a030',d:'Ein Tropfen Sonnenlicht, in Harz gefangen.'},
  rabenring:{slot:'ring',name:'Rabenring',price:70,atk:5,c:'#8a909a',d:'Ein Rabenkopf aus Eisen. Er scheint dich anzusehen.'},
  nordlichtring:{slot:'ring',name:'Nordlichtring',price:130,crit:8,atk:5,c:'#7cf0c8',d:'Leuchtet leise im Dunkeln.'},
  knochenamulett:{slot:'amulet',name:'Knochenamulett',price:15,hp:15,look:{amulet:'#efe6cf'},c:'#efe6cf',d:'Ein geschnitzter Walzahn an einer Lederschnur.'},
  bernsteinamulett:{slot:'amulet',name:'Bernsteinamulett',price:60,hp:30,regen:1,look:{amulet:'#f0a030'},c:'#f0a030',d:'Warm auf der Haut. Wunden heilen schneller.'},
  rabenauge:{slot:'amulet',name:'Rabenauge',price:90,crit:8,hp:10,look:{amulet:'#2a2d33'},c:'#8a909a',d:'Ein schwarzer Stein, der Schwachstellen findet.'},
  frostherz:{slot:'amulet',name:'Frostherz',price:170,hp:60,regen:2,look:{amulet:'#9fdcff'},c:'#9fdcff',d:'Ein Kristall, der nie schmilzt. Er stärkt Herz und Körper.'},
  trollkeule:{slot:'weapon',name:'Trollkeule',price:300,atk:34,w:['hammer'],c:'#8a6a42',d:'Ein Baumstamm mit Eisenkopf. Trolle benutzen so etwas als Löffel.'},
  glutaxt:{slot:'weapon',name:'Glutaxt',price:430,atk:42,crit:6,w:['axe',{head:'#ff7a2a',socket:'#2f2b2a',haft:'#2a1a10'}],c:'#ff7a2a',glow:'ember',d:'In Lava gehärtet. Die Schneide glimmt immer ein bisschen.'},
  frostglutklinge:{slot:'weapon',name:'Frostglutklinge',price:380,atk:38,crit:8,w:['sword',{blade:'#d6eeff',fuller:'#ff8a3a',guard:'#e9f4ff',grip:'#5a2420',len:1.15}],c:'#ffb07a',glow:'ember',d:'Hrolfs Meisterstück: Frost und Feuer in einer Klinge.'},
  runenklinge:{slot:'weapon',name:'Runenklinge',price:400,atk:40,crit:10,w:['sword',{blade:'#9fe6ff',fuller:'#3fa9d8',guard:'#c9a33f',grip:'#2f3a5a',len:1.2}],c:'#8ff0ff',glow:true,d:'Gunnhild hat die Runen aller fünf Inseln hineingeritzt.'},
  trollhelm:{slot:'helm',name:'Trollhelm',price:230,def:18,hp:25,look:{helmet:'plain',helmetC:'#5d6b3a'},c:'#7d8a5a',d:'Riesig und moosig. Eldrid hat ihn auf Mädchengröße gestopft.'},
  glutkrone:{slot:'helm',name:'Glutkrone',price:330,def:22,hp:30,crit:4,look:{helmet:'horn',helmetC:'#3a2a26'},c:'#ff7a2a',d:'Schwarzes Eisen mit glühenden Hörnern.'},
  moospanzer:{slot:'chest',name:'Moospanzer',price:290,def:28,hp:50,regen:1,look:{armor:'#4f6b34',armorT:'#8a6a3a'},c:'#6b8f3a',d:'Rinde und Moos, zäh wie ein alter Baum. Heilt kleine Kratzer.'},
  drachenschuppen:{slot:'chest',name:'Drachenschuppen',price:420,def:34,hp:60,look:{armor:'#5a2420',armorT:'#ff8a3a'},c:'#c8502a',d:'Schuppen eines alten Glutwurms. Hält fast alles ab.'},
  rabenmantel:{slot:'chest',name:'Rabenmantel',price:220,def:20,hp:30,spd:8,look:{armor:'#1f1f26',armorT:'#a33a2a'},c:'#5a5f66',d:'Krähenbarts bester Mantel, mit echten Rabenfedern.'},
  wurzelstiefel:{slot:'boots',name:'Wurzelstiefel',price:170,def:11,spd:16,look:{boots:'#4a3a22',cuff:'#5a7a36'},c:'#7d8a5a',d:'Leise wie ein Fuchs auf dem Waldboden.'},
  glutsohlen:{slot:'boots',name:'Glutsohlen',price:270,def:13,spd:20,look:{boots:'#2f2b2a',cuff:'#ff7a2a'},c:'#ff7a2a',d:'Man läuft schneller, wenn der Boden heiß ist.'},
  trollring:{slot:'ring',name:'Trollring',price:190,atk:8,hp:20,c:'#7d8a5a',d:'Für einen Troll ein Ohrring, für Eira ein Armreif. Er passt aber.'},
  feuerring:{slot:'ring',name:'Feuerring',price:270,atk:10,crit:6,c:'#ff7a2a',d:'Warm am Finger, heiß im Kampf.'},
  perlenring:{slot:'ring',name:'Perlenring',price:90,crit:6,hp:10,c:'#e8f0f4',d:'Arne hat ihn in einem Fisch gefunden. Sagt er.'},
  eichenherz:{slot:'amulet',name:'Eichenherz',price:230,hp:80,regen:2,look:{amulet:'#7a5a36'},c:'#a87444',d:'Ein Stück aus dem ältesten Baum im Trollwald.'},
  glutherz:{slot:'amulet',name:'Glutherz',price:340,hp:70,crit:10,regen:2,look:{amulet:'#ff6a1a'},c:'#ff6a1a',d:'Ein Stein, der wie ein Herz pocht.'},
  trollzahn:{slot:'amulet',name:'Grumbolds Glückszahn',price:200,hp:50,atk:6,look:{amulet:'#efe6cf'},c:'#efe6cf',d:'Grumbold hat ihn selbst verloren. Beim Lachen.'}};
const sellPrice=id=>Math.max(1,Math.floor(ITEMS[id].price/2));

/* ---------------- player ---------------- */
const EIRA={skin:'#f6d2ad',hair:'#e0702a',tunic:'#3f7d4a',trim:'#e8c45a',pants:'#6b4a2e',cape:'#b3412e',fur:'#efe3c8',braids:true,cheeks:true,ribbon:'#2f6a9b',scale:.8};
const P={m:viking(Object.assign({helmet:'wing',helmetC:'#b8bec2',weapon:'sword'},EIRA)),
  hp:100,maxHp:100,lvl:1,xp:0,coins:0,cakes:1,rune:false,atkCd:0,swing:0,ideaCd:0,ph:0,face:Math.PI,lastHurt:-99,alive:true,bag:[]};
P.pos=P.m.g.position; scene.add(P.m.g);
const defaultGear=()=>({weapon:'holzschwert',helm:'fluegelhelm',chest:null,boots:null,ring1:null,ring2:null,amulet:null});
P.gear=defaultGear();
function gearStat(k){let s=0;for(const sl in P.gear){const it=ITEMS[P.gear[sl]];if(it&&it[k])s+=it[k];}return s;}
const playerDmg=()=>8+3*(P.lvl-1)+gearStat('atk');
const maxHP=()=>P.maxHp+gearStat('hp');
const xpNeed=()=>50*P.lvl;
// rebuild Eira's body with what she wears; the outer group (and P.pos) stays the same object
function dressPlayer(){
  const look=Object.assign({},EIRA);
  for(const sl in P.gear){const it=ITEMS[P.gear[sl]];if(it&&it.look)Object.assign(look,it.look);}
  const w=ITEMS[P.gear.weapon]||ITEMS.holzschwert;look.weapon=w.w[0];look.wc=w.w[1];
  const nm=viking(look),g=P.m.g;
  g.remove(P.m.body);P.m.body.traverse(o=>{if(o.geometry)o.geometry.dispose();});P.m.mat.dispose();
  g.add(nm.body);Object.assign(P.m,{body:nm.body,legL:nm.legL,legR:nm.legR,armL:nm.armL,armR:nm.armR,head:nm.head,wpn:nm.wpn,mat:nm.mat});
  P.glow=w.glow?(w.glow===true?COL.frost:COL[w.glow]):null;
}
const owns=id=>P.bag.includes(id)||Object.values(P.gear).includes(id);
function slotFor(it){return it.slot!=='ring'?it.slot:!P.gear.ring1?'ring1':!P.gear.ring2?'ring2':'ring1';}
function equip(id){const it=ITEMS[id],i=P.bag.indexOf(id);if(!it||i<0)return;P.bag.splice(i,1);
  const sl=slotFor(it),old=P.gear[sl];if(old)P.bag.push(old);P.gear[sl]=id;dressPlayer();P.hp=Math.min(P.hp,maxHP());}
function unequip(sl){if(sl==='weapon'||!P.gear[sl])return;P.bag.push(P.gear[sl]);P.gear[sl]=null;dressPlayer();P.hp=Math.min(P.hp,maxHP());}
function giveItem(id,wear){if(!owns(id))P.bag.push(id);
  if(wear==='better'){const cur=ITEMS[P.gear.weapon];if((cur.atk||0)<(ITEMS[id].atk||0))equip(id);}else if(wear)equip(id);}

''')
