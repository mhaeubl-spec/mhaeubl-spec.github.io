rep("function interact(){if(mode==='sail'){","""/* ---------------- equipment screen (also the traders' shop) ---------------- */
const EQ=[['weapon','Waffe'],['helm','Helm'],['chest','Brustpanzer'],['boots','Stiefel'],['ring1','Ring'],['ring2','Ring'],['amulet','Amulett']];
const SLOTN={weapon:'Waffe',helm:'Helm',chest:'Brustpanzer',boots:'Stiefel',ring:'Ring',amulet:'Amulett'};
const ICONS={weapon:'<path d="M19.5 2.5h2v2L10 16l-2-2z"/><path d="M5.2 12.8l6 6-1.4 1.4-1.6-1.6-3 3-1.4-1.4 3-3-1.6-1.6z"/>',
  helm:'<path d="M3.5 16a8.5 8.5 0 0117 0v2.5h-17z"/><path d="M11 15h2v6.5h-2z"/>',
  chest:'<path d="M7 3l5 2 5-2 4.5 3.5-2.2 5.2H17V21H7v-9.3H4.7L2.5 6.5z"/>',
  boots:'<path d="M6.5 2.5h7v10.5l6.5 3.2v4.8H4.5v-4.5h2z"/>',
  ring:'<circle cx="12" cy="14.5" r="5.8" fill="none" stroke="currentColor" stroke-width="2.6"/><path d="M8.8 6.2L12 2l3.2 4.2L12 8.8z"/>',
  amulet:'<path d="M5 2c.6 6.2 3.3 9 7 9s6.4-2.8 7-9" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 10.5l5 5.5-5 6-5-6z"/>',
  cake:'<path d="M4 11h16v8.5a1.5 1.5 0 01-1.5 1.5h-13A1.5 1.5 0 014 19.5z"/><path d="M5 11c0-4 14-4 14 0z"/>'};
const STATN=[['atk','Angriff',''],['def','Rüstung',''],['hp','Leben',''],['spd','Tempo',' %'],['crit','Krit',' %'],['regen','Heilung','/s']];
const statText=it=>STATN.filter(([k])=>it[k]).map(([k,n,u])=>n+' +'+it[k]+u).join(' · ')||'Keine Werte';
let gearFrom=null,gearShop=null,gearNote='';
function openGear(shopKey){
  if(mode!=='play'&&mode!=='sail')return;
  gearFrom=mode;mode='gear';gearShop=shopKey||null;gearNote='';
  $('prompt').hidden=true;renderGear();$('gear').hidden=false;$('gear').querySelector('.invbox').scrollTop=0;$('bGearClose').focus();
}
function closeGear(){$('gear').hidden=true;if(mode==='gear')mode=gearFrom||'play';gearShop=null;canvas.focus();}
function gearRow(slot,it,label,btns,extra){
  const row=document.createElement('div');row.className='item'+(it?'':' empty');
  const ic=document.createElement('div');ic.className='ic';ic.style.color=it?it.c:'#6b5a44';ic.innerHTML='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'+ICONS[slot]+'</svg>';row.appendChild(ic);
  const tx=document.createElement('div');tx.className='tx';
  const sl=document.createElement('span');sl.className='sl';sl.textContent=label;const b=document.createElement('b');b.textContent=it?it.name:'leer';tx.append(sl,b);
  if(it){const st=document.createElement('small');st.className='st';st.textContent=it.st||statText(it);tx.appendChild(st);}
  for(const x of extra||[])if(x)tx.appendChild(x);
  row.appendChild(tx);
  if(btns&&btns.length){const bt=document.createElement('div');bt.className='bt';
    for(const [t,f,off] of btns){const bb=document.createElement('button');bb.type='button';bb.textContent=t;if(off)bb.disabled=true;else bb.addEventListener('click',()=>{ac();f();renderGear();});bt.appendChild(bb);}
    row.appendChild(bt);}
  return row;
}
const small=(t,cls)=>{const s=document.createElement('small');if(cls)s.className=cls;s.textContent=t;return s;};
// how an item compares with what it would replace
function compareNode(it){
  const sl=it.slot==='ring'?(P.gear.ring1&&P.gear.ring2?'ring1':null):it.slot,cur=sl?ITEMS[P.gear[sl]]:null;
  if(!cur)return small(it.slot==='ring'&&!sl?'Freier Ringplatz':'Platz ist frei','up');
  if(cur===it)return null;
  const s=document.createElement('small');s.append('Statt '+cur.name+': ');let any=false;
  for(const [k,n,u] of STATN){const d=(it[k]||0)-(cur[k]||0);if(!d)continue;if(any)s.append(', ');any=true;const sp=document.createElement('span');sp.className=d>0?'up':'dn';sp.textContent=n+' '+(d>0?'+':'')+d+u;s.appendChild(sp);}
  if(!any)s.append('gleich gut');return s;
}
function gearHead(t){const h=document.createElement('h3');h.textContent=t;return h;}
function renderGear(){
  const tr=gearShop&&TRADERS[gearShop],L=$('gearL'),R=$('gearR');L.textContent='';R.textContent='';
  $('gearT').textContent=tr?tr.name:'Ausrüstung';$('gearCoins').textContent=P.coins;
  const sub=$('gearSub');sub.textContent=gearNote||(tr?'Kaufe neue Ausrüstung oder verkaufe, was du nicht mehr brauchst. Händler zahlen die Hälfte des Preises.':'Lege Waffen und Rüstung an. Neue Ausrüstung gibt es bei den Händlern auf jeder Insel.');sub.classList.toggle('note',!!gearNote);
  const st=$('gearStats');st.textContent='';
  for(const [k,v] of [['Angriff',playerDmg()],['Rüstung',gearStat('def')],['Leben',maxHP()],['Tempo','+'+gearStat('spd')+' %'],['Krit',(12+gearStat('crit'))+' %'],['Heilung',gearStat('regen')+'/s']]){
    const s=document.createElement('span');s.append(k+' ');const b=document.createElement('b');b.textContent=v;s.appendChild(b);st.appendChild(s);}
  const cake={name:'Honigkuchen',c:'#e2a53a',st:'Leben +60 · Essen mit R'};
  const bagRows=(box,sell)=>{
    if(!P.bag.length)box.appendChild(Object.assign(document.createElement('div'),{className:'empty-note',textContent:'Der Rucksack ist leer. Abgelegte und gekaufte Ausrüstung landet hier.'}));
    for(const id of P.bag){const it=ITEMS[id],btns=[['Anlegen',()=>{equip(id);gearNote=it.name+' angelegt.';}]];
      if(sell)btns.push(['Verkaufen · '+sellPrice(id),()=>{P.bag.splice(P.bag.indexOf(id),1);P.coins+=sellPrice(id);sfx('coin');gearNote=it.name+' verkauft für '+sellPrice(id)+' Silber.';save();}]);
      box.appendChild(gearRow(it.slot,it,SLOTN[it.slot],btns,[compareNode(it)]));}
  };
  if(tr){
    $('gearLT').textContent='Waren';$('gearRT').textContent='Dein Rucksack';
    L.appendChild(gearRow('cake',cake,'Proviant · du hast '+P.cakes,[['Kaufen · 3',()=>{P.coins-=3;P.cakes++;sfx('coin');gearNote='Ein Honigkuchen mehr im Beutel.';save();},P.coins<3]]));
    for(const id of tr.wares){const it=ITEMS[id],own=owns(id);
      L.appendChild(gearRow(it.slot,it,SLOTN[it.slot]+' · '+it.price+' Silber',[own?['Im Besitz',null,true]:['Kaufen · '+it.price,()=>buy(id),P.coins<it.price]],[small(it.d),own?null:compareNode(it)]));}
    bagRows(R,true);
    R.appendChild(gearHead('Angelegt'));
    for(const [sk,label] of EQ){const it=ITEMS[P.gear[sk]];if(it)R.appendChild(gearRow(sk.replace(/\\d/,''),it,label,sk!=='weapon'?[['Ablegen',()=>{unequip(sk);gearNote=it.name+' liegt jetzt im Rucksack.';}]]:null));}
  }else{
    $('gearLT').textContent='Angelegt';$('gearRT').textContent='Rucksack';
    for(const [sk,label] of EQ){const it=ITEMS[P.gear[sk]];L.appendChild(gearRow(sk.replace(/\\d/,''),it,label,it&&sk!=='weapon'?[['Ablegen',()=>{unequip(sk);gearNote=it.name+' liegt jetzt im Rucksack.';}]]:null));}
    R.appendChild(gearRow('cake',cake,'Proviant · '+P.cakes+' Stück',[['Essen',()=>{const m=mode;mode='play';eat();mode=m;gearNote='Mmh, Honigkuchen.';},P.cakes<=0||P.hp>=maxHP()]]));
    bagRows(R,false);
  }
  setText('coins',String(P.coins));setText('cakes',String(P.cakes));
}
function buy(id){const it=ITEMS[id];if(P.coins<it.price||owns(id))return;P.coins-=it.price;P.bag.push(id);
  const free=it.slot==='ring'?(!P.gear.ring1||!P.gear.ring2):!P.gear[it.slot];if(free)equip(id);
  sfx('coin');gearNote='Gekauft: '+it.name+'. '+(free?'Eira hat es gleich angelegt.':'Es liegt jetzt im Rucksack.');save();}
$('bGear').addEventListener('click',()=>{ac();openGear();});
$('bGearClose').addEventListener('click',closeGear);
function interact(){if(mode==='sail'){""")
# menu works from the ship too
rep("""  if(mode==='play')menuFrom='play';else if(mode==='title')menuFrom='title';else return;
  if(menuFrom==='play')mode='menu';""","""  if(mode==='play'||mode==='sail')menuFrom=mode;else if(mode==='title')menuFrom='title';else return;
  if(menuFrom!=='title')mode='menu';""")
rep("if(menuFrom==='play'&&mode==='menu')mode='play';","if((menuFrom==='play'||menuFrom==='sail')&&mode==='menu')mode=menuFrom;")
rep("const inGame=menuFrom==='play',box=$('slots');","const inGame=menuFrom==='play'||menuFrom==='sail',box=$('slots');")
rep("  closeMenu();save();sfx('quest');toast('Spiel geladen',describe(st));","  menuFrom='play';closeMenu();save();sfx('quest');toast('Spiel geladen',describe(st));")
# save / load
region('function snapshot(){','function save(){','''function snapshot(){
  let x=P.pos.x,z=P.pos.z,face=P.face,at=shipAt;
  if(SAIL.on){const [d]=nearestDock(ship.position.x,ship.position.z);x=d.px;z=d.pz;face=d.pf;at=d.id;} // saved at sea: resume at the nearest pier
  return {v:1,P:{x:+x.toFixed(2),z:+z.toFixed(2),hp:Math.round(P.hp),maxHp:P.maxHp,lvl:P.lvl,xp:P.xp,coins:P.coins,cakes:P.cakes,gear:Object.assign({},P.gear),bag:P.bag.slice(),rune:P.rune,face:+face.toFixed(2)},
    Q:JSON.parse(JSON.stringify(Q)),coins:coinMeshes.filter(c=>c.taken).map(c=>c.id),logs:logItems.filter(l=>l.taken).map(l=>l.id),launched,ship:at,time:Math.round(playTime),won,at:Date.now()};
}
''')
region('function applyState(s){','function loadSaved(hot){','''function applyState(s){
  Object.assign(P,{hp:s.P.hp,maxHp:s.P.maxHp,lvl:s.P.lvl,xp:s.P.xp,coins:s.P.coins,cakes:s.P.cakes,rune:!!s.P.rune,face:s.P.face||0});
  const g=defaultGear();
  if(s.P.gear){for(const k in g){const id=s.P.gear[k];g[k]=id&&ITEMS[id]?id:null;}}else if(s.P.sword==='iron')g.weapon='eisenschwert'; // saves from before the inventory
  if(!g.weapon)g.weapon='holzschwert';
  P.gear=g;P.bag=(s.P.bag||[]).filter((id,i,a)=>ITEMS[id]&&a.indexOf(id)===i&&!Object.values(g).includes(id));dressPlayer();
  P.pos.set(s.P.x,walkH(s.P.x,s.P.z),s.P.z);if(P.hp<=0)P.hp=maxHP();P.hp=Math.min(P.hp,maxHP());
  Q=Object.assign(Q,s.Q);Q.sea=Object.assign({v:[],c:[],b:[]},Q.sea);playTime=s.time||0;won=!!s.won;
  for(const c of coinMeshes)if((s.coins||[]).includes(c.id)){c.taken=true;c.g.visible=false;}
  if(Q.mud.s===2)spawnLogs(s.logs||[]);
  if(Q.mud.s===3)spawnLogs([0,1,2]);
  if(s.launched||Q.mud.s>=4){launched=true;Q.mud.s=4;removeShipSolids();placeShipAt(s.ship||'fjordheim');
    for(const key of ['torvald','knut','sten']){const n=npcs[key];n.pose='cheer';n.pos.z=Math.min(n.pos.z+4,shoreZ-3);n.pos.y=groundH(n.pos.x,n.pos.z);addSolid(n.pos.x,n.pos.z,.6,'cheer');n.face0=Math.PI;}}
  if(Q.riddle.s>=2)runeGlow.color.set('#8ff0ff');
  if(Q.raid.s===1){Q.raid.k=0;Q.raid.boss=false;spawnRaiders();}
  for(const c of CHESTS)if(Q.sea.c.includes(c.id)){c.open=true;c.lid.rotation.x=-1.9;}
  for(const e of enemies)if(e.d.boss&&Q.sea.b.includes(e.type))removeEnemy(e);
  enemies=enemies.filter(e=>!e.gone);
}
''')
region('function resetWorld(){','let menuFrom=null;','''function resetWorld(){
  Q={mud:{s:0,logs:0},wolves:{s:0,k:0},riddle:{s:0,step:0},raid:{s:0,k:0,boss:false},sea:{v:[],c:[],b:[]}};
  launched=false;won=false;playTime=0;
  Object.assign(P,{hp:100,maxHp:100,lvl:1,xp:0,coins:0,cakes:1,rune:false,atkCd:0,swing:0,ideaCd:0,alive:true,lastHurt:-99});
  P.gear=defaultGear();P.bag=[];dressPlayer();
  SAIL.on=false;SAIL.anim=null;SAIL.spd=0;SAIL.turn=0;shipAt='fjordheim';shipNPC.pos.set(0,-50,0);
  for(const c of CHESTS){c.open=false;c.lid.rotation.x=0;}
  for(const c of coinMeshes){c.taken=false;c.g.visible=true;}
  for(const l of logItems)scene.remove(l.g);logItems=[];
  for(const r of rollers)scene.remove(r);rollers=[];
  removeShipSolids();for(let i=solids.length-1;i>=0;i--)if(solids[i].tag==='cheer')solids.splice(i,1);
  placeStuckShip();
  for(const [key,x,dz] of PUSHERS){const n=npcs[key];n.pose='push';n.pos.set(x,0,SHIP_STUCK.z+dz);n.pos.y=groundH(n.pos.x,n.pos.z);n.face0=0;n.h.body.position.y=0;}
  runeGlow.color.set('#3fa9d8');
  for(const e of enemies){scene.remove(e.m.g);e.bar.remove();}enemies=[];respawns=[];spawnWolves();spawnIslandEnemies();
  for(const f of fxList)f.el.remove();fxList.length=0;
}
''')
