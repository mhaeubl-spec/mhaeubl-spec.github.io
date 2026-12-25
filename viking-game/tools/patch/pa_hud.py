rep("""  if(Q.raid.s===2)L.push(['Die grauen Segel','Kehre zu Häuptling Bjarke zurück',npcs.chief.pos]);""","""  if(Q.raid.s===2)L.push(['Die grauen Segel','Kehre zu Häuptling Bjarke zurück',npcs.chief.pos]);
  if(launched){const nv=ISLANDS.filter(I=>!Q.sea.v.includes(I.id));
    if(nv.length){let b=nv[0];for(const I of nv)if(Math.hypot(I.x-P.pos.x,I.z-P.pos.z)<Math.hypot(b.x-P.pos.x,b.z-P.pos.z))b=I;
      L.push(['Die Inseln im Fjord',SAIL.on?`Segle nach ${b.name} (${ISLANDS.length-nv.length}/${ISLANDS.length} besucht)`:`Geh am Steg an Bord und segle zu den Inseln (${ISLANDS.length-nv.length}/${ISLANDS.length})`,{x:b.dock.bx,z:b.dock.bz}]);}
    const I=isleOf(P.pos.x,P.pos.z);
    if(Q.sea.v.length&&Q.sea.c.length<ISLANDS.length)L.push(['Schätze der Inseln',`Öffne die Schatztruhen (${Q.sea.c.length}/${ISLANDS.length})`,I&&!Q.sea.c.includes(I.id)?I.chest:null]);}""")
region('function updateHUD(){','/* ---------------- projections','''function updateHUD(){
  setText('lvl','Eira · Stufe '+P.lvl);
  const mh=maxHP();setWidth('hpf',P.hp/mh);setText('hpt',Math.ceil(P.hp)+' / '+mh);
  setWidth('xpf',P.xp/xpNeed());setText('xpt',P.xp+' / '+xpNeed()+' EP');
  setText('coins',String(P.coins));setText('cakes',String(P.cakes));
  const it=!P.rune?'keine Idee':P.ideaCd>0?Math.ceil(P.ideaCd)+'s':'bereit';setText('ideaT',it);
  const off=!P.rune||P.ideaCd>0;if(hudCache.ideaOff!==off){hudCache.ideaOff=off;$('ideaBox').classList.toggle('off',off);}
  setText('bTalk',SAIL.on?'Anlegen':'Reden');
  const qs=questEntries();const key=qs.map(q=>q[0]+q[1]).join('|');
  if(hudCache.q!==key){hudCache.q=key;const box=$('qlist');box.textContent='';
    for(const [n,o] of qs){const d=document.createElement('div');d.className='q';const b=document.createElement('b');b.textContent=n;const s=document.createElement('span');s.textContent=o;d.append(b,s);box.appendChild(d);}}
  return qs;
}
// minimap: one map of the whole fjord, drawn around Eira (zoomed out while sailing)
const mm=$('mm'),mctx=mm.getContext('2d'),MW=160,WB=400,WR=250;let MR=95;
const mmBase=document.createElement('canvas');mmBase.width=mmBase.height=WB;
{
  const x=mmBase.getContext('2d'),img=x.createImageData(WB,WB);
  for(let j=0;j<WB;j++)for(let i=0;i<WB;i++){const wx=i/WB*WR*2-WR,wz=j/WB*WR*2-WR,h=groundH(wx,wz);let c;
    if(h<-4)c=[26,78,108];else if(h<-1.5)c=[31,90,122];else if(h<0)c=[48,126,160];
    else{const I=h<1?null:isleOf(wx,wz),b=I&&I.biome;
      if(h<1)c=b==='lava'?[80,74,70]:[220,200,145];else if(b==='lava')c=I.lava.some(l=>Math.hypot(wx-l.x,wz-l.z)<l.r+.5)?[255,110,30]:h>9?[52,46,44]:[110,98,88];else if(b==='forest')c=h>9?[110,112,100]:[62-clamp((h-1)/8,0,1)*12,104-clamp((h-1)/8,0,1)*20,48];else if(b==='snow')c=h>9?[170,178,190]:[232,238,243];else if(h>9)c=[150,146,132];
      else{const k=clamp((h-1)/8,0,1);c=b==='sand'?[160-k*30,178-k*25,92-k*10]:b==='rock'?[100-k*10,124-k*20,72-k*10]:[96-k*20,150-k*20,66-k*10];}}
    if(h>0&&(Math.hypot(wx-VILLAGE.x,wz-VILLAGE.z)<14||ISLANDS.some(I=>Math.hypot(wx-I.yard.x,wz-I.yard.z)<7)))c=[150,120,80];
    if(onPier(wx,wz,0)||(wx>PIER.x0&&wx<PIER.x1&&wz>PIER.z0&&wz<PIER.z1))c=[120,84,50];
    const o=(j*WB+i)*4;img.data[o]=c[0];img.data[o+1]=c[1];img.data[o+2]=c[2];img.data[o+3]=255;}
  x.putImageData(img,0,0);
}
let mmC={x:0,z:0};
const toMap=(x,z)=>[(x-mmC.x)/(MR*2)*MW+MW/2,(z-mmC.z)/(MR*2)*MW+MW/2];
const onMap=([x,y],m=0)=>x>=m&&y>=m&&x<=MW-m&&y<=MW-m;
function edgeArrow(x,y,col){const cx=MW/2,cy=MW/2,a=Math.atan2(y-cy,x-cx),r=MW/2-7,k=Math.min(Math.abs(r/Math.cos(a)),Math.abs(r/Math.sin(a)));
  mctx.save();mctx.translate(cx+Math.cos(a)*k,cy+Math.sin(a)*k);mctx.rotate(a);mctx.fillStyle=col;mctx.strokeStyle='#000';mctx.lineWidth=1.2;
  mctx.beginPath();mctx.moveTo(6,0);mctx.lineTo(-4,-5);mctx.lineTo(-4,5);mctx.closePath();mctx.fill();mctx.stroke();mctx.restore();}
function drawMinimap(qs,t){
  const R=SAIL.on?200:95;MR=lerp(MR,R,.12);const ce=SAIL.on?ship.position:P.pos;mmC={x:ce.x,z:ce.z};
  const s=WB/(WR*2),sx=(ce.x-MR+WR)*s,sy=(ce.z-MR+WR)*s;
  mctx.fillStyle='#1a4e6c';mctx.fillRect(0,0,MW,MW);mctx.drawImage(mmBase,sx,sy,MR*2*s,MR*2*s,0,0,MW,MW);
  for(const e of enemies){if(e.dead)continue;const p=toMap(e.m.g.position.x,e.m.g.position.z);if(!onMap(p))continue;const z=e.d.boss||e.type==='boss'?3:2;mctx.fillStyle=e.d.boss||e.type==='boss'?'#ff3b2f':'#e0483a';mctx.fillRect(p[0]-z,p[1]-z,z*2,z*2);}
  for(const n of npcList){if(n.static)continue;const [x,y]=toMap(n.pos.x,n.pos.z);mctx.fillStyle='#fff';mctx.fillRect(x-1.5,y-1.5,3,3);}
  if(SAIL.on||MR>120){mctx.font='bold 11px sans-serif';mctx.textAlign='center';mctx.lineWidth=3;mctx.strokeStyle='rgba(0,0,0,.6)';mctx.fillStyle='#fff';
    for(const L of ISLE_LABELS){const p=toMap(L.x,L.z-14);if(!onMap(p,10))continue;mctx.strokeText(L.name,p[0],p[1]);mctx.fillText(L.name,p[0],p[1]);}}
  if(launched){for(const d of DOCKS){const p=toMap(d.px,d.pz);if(!onMap(p,2))continue;mctx.fillStyle=SAIL.near===d?'#ffe066':'#c9a36a';mctx.beginPath();mctx.arc(p[0],p[1],SAIL.near===d?3.5:2.5,0,6.3);mctx.fill();}}
  const pulse=4+Math.sin(t*5)*1.5;
  for(const q of qs){if(!q[2])continue;const p=toMap(q[2].x,q[2].z);if(!onMap(p,4)){edgeArrow(p[0],p[1],'#f3c24f');continue;}mctx.strokeStyle='#f3c24f';mctx.lineWidth=2.5;mctx.beginPath();mctx.arc(p[0],p[1],pulse+2,0,6.3);mctx.stroke();}
  for(const n of npcList){const m=n.marker();if(!m)continue;const [x,y]=toMap(n.pos.x,n.pos.z);mctx.fillStyle='#f3c24f';mctx.font='bold 14px sans-serif';mctx.textAlign='center';mctx.fillText(m,x,y-3);}
  if(launched&&!SAIL.on){const p=toMap(ship.position.x,ship.position.z);if(onMap(p)){mctx.save();mctx.translate(p[0],p[1]);mctx.rotate(-ship.rotation.y);mctx.fillStyle='#8a5a32';mctx.fillRect(-1.5,-4.5,3,9);mctx.restore();}}
  const [px,py]=toMap(ce.x,ce.z);mctx.save();mctx.translate(px,py);mctx.rotate(-(SAIL.on?SAIL.head:P.face));
  mctx.fillStyle='#fff';mctx.strokeStyle='#000';mctx.lineWidth=1.5;mctx.beginPath();
  if(SAIL.on){mctx.moveTo(0,9);mctx.quadraticCurveTo(5,1,3.5,-7);mctx.lineTo(-3.5,-7);mctx.quadraticCurveTo(-5,1,0,9);}else{mctx.moveTo(0,7);mctx.lineTo(-5,-5);mctx.lineTo(5,-5);}
  mctx.closePath();mctx.fill();mctx.stroke();mctx.restore();
}

''')
rep("""  let speed=(keys.ShiftLeft||keys.ShiftRight?9.5:6.2)*(P.alive?1:0);""","""  let speed=(keys.ShiftLeft||keys.ShiftRight?9.5:6.2)*(P.alive?1:0)*(1+gearStat('spd')/100);""")
rep("""  P.pos.x=clamp(P.pos.x,-100,100);P.pos.z=clamp(P.pos.z,-100,100);P.pos.y=walkH(P.pos.x,P.pos.z);""","""  P.pos.y=walkH(P.pos.x,P.pos.z);""")
rep("""  if(P.alive&&Math.hypot(P.pos.x-VILLAGE.x,P.pos.z-VILLAGE.z)<26&&playTime-P.lastHurt>3)P.hp=Math.min(P.maxHp,P.hp+8*dt);""","""  const mh=maxHP();
  if(P.alive&&playTime-P.lastHurt>3&&REST.some(r=>Math.hypot(P.pos.x-r.x,P.pos.z-r.z)<r.r))P.hp=Math.min(mh,P.hp+8*dt);
  if(P.alive&&mode==='play'&&gearStat('regen'))P.hp=Math.min(mh,P.hp+gearStat('regen')*dt);
  if(P.glow&&P.m.wpn&&Math.random()<dt*6){P.m.wpn.updateMatrixWorld();const q=tmpV.set(0,0,.5+Math.random()*.6).applyMatrix4(P.m.wpn.matrixWorld);fxSparkle(q.x,q.y,q.z,1,P.glow,.6);}""")
rep("""function updateCamera(dt){
  const tx=P.pos.x,ty=P.pos.y+1.3,tz=P.pos.z;
  const cp=Math.cos(cam.pitch),hx=tx+Math.sin(cam.yaw)*cp*cam.dist,hz=tz+Math.cos(cam.yaw)*cp*cam.dist;""","""function updateCamera(dt){
  const sail=SAIL.on,tx=sail?ship.position.x:P.pos.x,ty=sail?2.6:P.pos.y+1.3,tz=sail?ship.position.z:P.pos.z,dist=sail?cam.sd:cam.dist;
  // behind the ship, unless the player has just turned the camera by dragging
  if(sail&&performance.now()-SAIL.dragT>2500)cam.yaw=angLerp(cam.yaw,SAIL.head+Math.PI,1-Math.exp(-1.6*dt));
  const cp=Math.cos(cam.pitch),hx=tx+Math.sin(cam.yaw)*cp*dist,hz=tz+Math.cos(cam.yaw)*cp*dist;""")
rep("""  let hy=ty+Math.sin(cam.pitch)*cam.dist;""","""  let hy=ty+Math.sin(cam.pitch)*dist;""")
# labels
rep("""    const show=mode!=='title'&&(dp<15||(m&&dp<45));
    if(show)place(n.lab,n.pos.x,n.pos.y+n.yOff,n.pos.z);else if(!n.lab.hidden)n.lab.hidden=true;
    if(mode==='play'&&dp<n.talkR&&dp<bd){bd=dp;best=n;}
  }
  nearNPC=best;const pr=$('prompt');
  if(best&&mode==='play'){const txt=(best.static?'Lesen: ':'Reden: ')+best.name;if(hudCache.pr!==txt){hudCache.pr=txt;pr.innerHTML=coarse?'':'<kbd>E</kbd>';pr.append(coarse?'Tippe auf Reden: '+best.name:txt);}pr.hidden=false;}
  else pr.hidden=true;""","""    const off=n.off&&n.off(),show=!off&&mode!=='title'&&!SAIL.on&&(dp<15||(m&&dp<45));
    if(show)place(n.lab,n.pos.x,n.pos.y+n.yOff,n.pos.z);else if(!n.lab.hidden)n.lab.hidden=true;
    if(!off&&mode==='play'&&dp<n.talkR&&dp<bd){bd=dp;best=n;}
  }
  for(const L of ISLE_LABELS){const d=Math.hypot(camera.position.x-L.x,camera.position.z-L.z);
    if(SAIL.on&&mode!=='title'&&d>45&&d<260)place(L.el,L.x,L.y,L.z);else if(!L.el.hidden)L.el.hidden=true;}
  nearNPC=best;const pr=$('prompt');
  let txt=null;
  if(best&&mode==='play')txt=best.ptxt||(best.static?'Lesen: ':'Reden: ')+best.name;
  else if(mode==='sail'&&SAIL.near&&!SAIL.anim)txt='Anlegen: '+SAIL.near.name;
  if(txt){if(hudCache.pr!==txt){hudCache.pr=txt;pr.innerHTML=coarse?'':'<kbd>E</kbd>';pr.append(coarse?'Tippe auf '+(SAIL.on?'Anlegen':'Reden')+' · '+txt:txt);}pr.hidden=false;}
  else pr.hidden=true;""")
rep("if(dp<24&&(e.hp<e.max||e.state==='chase'||e.type==='boss'))","if(dp<24&&(e.hp<e.max||e.state==='chase'||e.d.title))")
# frame
rep("  if(launched){ship.position.y=SHIP_Y+Math.sin(t*1.2)*.1;","  if(launched&&!SAIL.on){ship.position.y=SHIP_Y+Math.sin(t*1.2)*.1;")
rep("""    if(mode==='play'){playTime+=dt;saveT+=dt;if(saveT>6){saveT=0;save();}}
    updatePlayer(dt);
    if(mode==='play'||mode==='dead'){""","""    if(mode==='play'||mode==='sail'){playTime+=dt;saveT+=dt;if(saveT>6){saveT=0;save();}}
    if(SAIL.on)updateSail(dt,t);else updatePlayer(dt);
    for(const c of CHESTS)if(c.open&&c.lid.rotation.x>-1.9)c.lid.rotation.x=Math.max(-1.9,c.lid.rotation.x-dt*3);
    if(mode==='play'||mode==='dead'||mode==='sail'){""")
rep("window.__fj={scene,renderer,cam,raiderShip,shoreX,P,","window.__fj={ISLANDS,DOCKS,SAIL,ITEMS,TRADERS,CHESTS,board:boardShip,dock:dockAt,openGear,closeGear,giveItem,equip,dressPlayer,get shipAt(){return shipAt},shipTo:(x,z,h)=>{ship.position.x=x;ship.position.z=z;if(h!=null)SAIL.head=h;},scene,renderer,cam,raiderShip,shoreX,P,")
rep("function start(hotData){\n  spawnWolves();","function start(hotData){\n  spawnWolves();spawnIslandEnemies();")
rep("window.__fj={ISLANDS,","window.__fj={launch:()=>{if(launched)return;launched=true;Q.mud.s=4;removeShipSolids();placeShipAt('fjordheim');},get near(){return nearNPC&&nearNPC.key},ISLANDS,")
