rep("  ship.position.z=lerp(SHIP_STUCK.z,SHIP_FLOAT.z,k);","  ship.position.z=lerp(SHIP_STUCK.z,SHIP_FLOAT.z,k);ship.position.x=lerp(SHIP_STUCK.x,SHIP_FLOAT.x,k);")
rep("    mode='play';cut=null;launched=true;removeShipSolids();","    mode='play';cut=null;launched=true;removeShipSolids();placeShipAt('fjordheim');")
rep("Q.mud.s=4;P.coins+=5;questDone('Fest im Schlamm','Das Langschiff schwimmt! Häuptling Bjarke schickt dir 5 Silber.',60);",
    "Q.mud.s=4;P.coins+=5;questDone('Fest im Schlamm','Das Langschiff schwimmt! Häuptling Bjarke schickt dir 5 Silber.',60);\n    toast('Das Langschiff ist bereit','Am Steg kannst du an Bord gehen und zu den anderen Inseln segeln.');")
rep('/* ---------------- input ---------------- */','''/* ---------------- sailing ---------------- */
let shipAt='fjordheim';
const SAIL={on:false,spd:0,turn:0,head:0,near:null,anim:null,dragT:-1e9,wake:0,edgeT:-99,bumpT:-99};
const tmpV2=new T.Vector3();
// things the hull must not cross besides land: the raiders' ship and the rowboat
const SEA_OBST=[];
{const a=raiderShip.rotation.y,fx=Math.sin(a),fz=Math.cos(a);for(const u of[-3.6,0,3.6])SEA_OBST.push({x:raiderShip.position.x+fx*u,z:raiderShip.position.z+fz*u,r:2.4});
 SEA_OBST.push({x:boat.position.x,z:boat.position.z,r:1.5});}
function seaBad(x,z){let b=Math.max(0,groundH(x,z)+1.25);if(onPier(x,z,.35))b+=3;for(const o of SEA_OBST){const d=Math.hypot(x-o.x,z-o.z);if(d<o.r)b+=1+o.r-d;}return b;}
const HULL=[[5.1,0],[3,1.45],[3,-1.45],[0,1.75],[0,-1.75],[-3,1.45],[-3,-1.45],[-5,0]];
function hullBad(x,z,h){const fx=Math.sin(h),fz=Math.cos(h);return HULL.map(([u,v])=>seaBad(x+fx*u+fz*v,z+fz*u-fx*v));}
// a move is fine unless it pushes some part of the hull further into shallow water or an obstacle
function hullOK(x0,z0,h0,x1,z1,h1){const a=hullBad(x0,z0,h0),b=hullBad(x1,z1,h1);for(let i=0;i<a.length;i++)if(b[i]>0&&b[i]>a[i]+1e-4)return false;return true;}
function placeShipAt(id){const d=dockById(id);shipAt=d.id;ship.position.set(d.bx,SHIP_Y,d.bz);ship.rotation.set(0,d.bh,0);SAIL.head=d.bh;shipNPC.pos.set(d.px,PIER.y,d.pz);}
function nearestDock(x,z){let best=DOCKS[0],bd=1e9;for(const d of DOCKS){const dd=Math.hypot(d.bx-x,d.bz-z);if(dd<bd){bd=dd;best=d;}}return [best,bd];}
function boardShip(){
  if(!launched||mode!=='play')return;
  SAIL.on=true;SAIL.spd=0;SAIL.turn=0;SAIL.head=ship.rotation.y;SAIL.anim=null;SAIL.near=null;mode='sail';nearNPC=null;$('prompt').hidden=true;
  cam.yaw=SAIL.head+Math.PI;cam.pitch=Math.max(cam.pitch,.3);SAIL.dragT=-1e9;sfx('quest');
  toast('Leinen los!',coarse?'Steuere mit dem Joystick. Nahe an einem Steg tippst du auf Anlegen.':'W und S: Fahrt · A und D: steuern · E: an einem Steg anlegen');save();
}
function dockAt(d){if(SAIL.anim)return;SAIL.anim={t:0,dur:2.8,d,x0:ship.position.x,z0:ship.position.z,cx:d.bx+d.ux*13,cz:d.bz+d.uz*13,h0:SAIL.head};SAIL.spd=0;SAIL.turn=0;}
function finishDock(d){
  SAIL.anim=null;SAIL.on=false;SAIL.spd=0;placeShipAt(d.id);mode='play';
  P.pos.set(d.px,walkH(d.px,d.pz),d.pz);P.face=d.pf;cam.yaw=P.face+Math.PI;
  const I=ISLANDS.find(I=>I.id===d.id),first=!!I&&!Q.sea.v.includes(d.id);if(first)Q.sea.v.push(d.id);
  sfx('quest');toast(first?'Land in Sicht: '+d.name:d.name,I?(first?I.intro:'Willkommen zurück auf '+d.name+'.'):'Willkommen zu Hause in Fjordheim.');
  if(first)gainXP(25,P.pos);
  save();
}
function updateSail(dt,t){
  const sp=ship.position,live=mode==='sail';
  if(live&&SAIL.anim){const a=SAIL.anim,d=a.d;a.t+=dt;const k=ease(clamp(a.t/a.dur,0,1)),u=1-k;
    // glide along a curve through a point off the pier, swinging round so the bow ends up facing the sea
    sp.x=u*u*a.x0+2*u*k*a.cx+k*k*d.bx;sp.z=u*u*a.z0+2*u*k*a.cz+k*k*d.bz;SAIL.head=angLerp(a.h0,d.bh,k);
    if(a.t>=a.dur){finishDock(d);return;}
  }else if(live){
    let f=0,r=0;
    if(keys.KeyW||keys.ArrowUp)f+=1;if(keys.KeyS||keys.ArrowDown)f-=1;if(keys.KeyA||keys.ArrowLeft)r-=1;if(keys.KeyD||keys.ArrowRight)r+=1;
    f=clamp(f+joy.y,-1,1);r=clamp(r+joy.x,-1,1);
    if(f>0)SAIL.spd+=f*5*dt;else if(f<0)SAIL.spd+=f*7*dt;else SAIL.spd*=Math.exp(-.45*dt);
    SAIL.spd=clamp(SAIL.spd,-3.5,14);
    const steer=.55*(.3+.7*Math.min(1,Math.abs(SAIL.spd)/5))*(SAIL.spd<-.2?-1:1);
    SAIL.turn=lerp(SAIL.turn,-r*steer,1-Math.exp(-4*dt));
    const nh=SAIL.head+SAIL.turn*dt;
    if(hullOK(sp.x,sp.z,SAIL.head,sp.x,sp.z,nh))SAIL.head=nh;else SAIL.turn*=.3;
    const nx=sp.x+Math.sin(SAIL.head)*SAIL.spd*dt,nz=sp.z+Math.cos(SAIL.head)*SAIL.spd*dt;
    if(hullOK(sp.x,sp.z,SAIL.head,nx,nz,SAIL.head)){sp.x=nx;sp.z=nz;}
    else{if(Math.abs(SAIL.spd)>2.5&&t-SAIL.bumpT>1){SAIL.bumpT=t;sfx('hit');const s=Math.sign(SAIL.spd);fxSplash(sp.x+Math.sin(SAIL.head)*5*s,.2,sp.z+Math.cos(SAIL.head)*5*s,12);}SAIL.spd*=-.2;}
    const rad=Math.hypot(sp.x,sp.z);
    if(rad>236){sp.x*=236/rad;sp.z*=236/rad;SAIL.spd*=.95;if(t-SAIL.edgeT>8){SAIL.edgeT=t;toast('Hier enden die Gewässer des Fjords','Hinter den Bergen wartet nur kaltes, endloses Meer. Kehr lieber um.');}}
    const [d,dd]=nearestDock(sp.x,sp.z);SAIL.near=dd<24?d:null;
  }
  ship.rotation.set(Math.sin(t*.7)*.015,SAIL.head,-SAIL.turn*.35*Math.min(1,Math.abs(SAIL.spd)/6)+Math.sin(t*.9)*.03);
  sp.y=SHIP_Y+Math.sin(t*1.2)*.1;
  // Eira stands at the stern and steers
  ship.updateMatrixWorld();P.pos.copy(tmpV2.set(0,-.3,-3.3).applyMatrix4(ship.matrixWorld));
  P.face=SAIL.head;P.m.g.rotation.y=P.face;animHuman(P.m,0,0);P.m.armR.rotation.x=lerp(P.m.armR.rotation.x,-.5,.1);
  // bow wave and wake
  const as=Math.abs(SAIL.spd);SAIL.wake+=dt*as;
  while(SAIL.wake>1.2){SAIL.wake-=1.2;const fx=Math.sin(SAIL.head),fz=Math.cos(SAIL.head),u=SAIL.spd>0?4.7:-4.7;
    for(const s of[-1,1]){smoke.emit(sp.x+fx*u+fz*s*.8,.2,sp.z+fz*u-fx*s*.8,fz*s*1.6,.7+rnd()*.5,-fx*s*1.6,1.1,.5,1.7,.6,COL.foam,1.6,.8);
      smoke.emit(sp.x+fz*s*1.85,.12,sp.z-fx*s*1.85,fz*s*.8,.25,-fx*s*.8,1.5,.6,2.1,.4,COL.foam,.4,.6);}
    smoke.emit(sp.x-fx*u*1.12,.12,sp.z-fz*u*1.12,0,.2,0,2.2,.8,2.8,.45,COL.foam,0,.5);}
}

/* ---------------- input ---------------- */''')
# input
rep("const cam={yaw:0,pitch:.42,dist:9};","const cam={yaw:0,pitch:.42,dist:9,sd:20};")
rep("""  if(!$('menu').hidden){if(e.code==='Escape'||e.code==='KeyP'){closeMenu();e.preventDefault();}return;}""","""  if(!$('menu').hidden){if(e.code==='Escape'||e.code==='KeyP'){closeMenu();e.preventDefault();}return;}
  if(!$('gear').hidden){if(e.code==='Escape'||e.code==='KeyI'){closeGear();e.preventDefault();}return;}""")
rep("""  if(mode!=='play')return;
  if(e.code==='Space'||e.code==='KeyF'){attack();e.preventDefault();}
  else if(e.code==='KeyE'||e.code==='Enter')interact();""","""  if(mode==='sail'){
    if(e.code==='KeyE'||e.code==='Enter')interact();
    else if(e.code==='KeyI')openGear();
    else if(e.code==='KeyM'){muted=!muted;toast(muted?'Ton aus':'Ton an');}
    else if(e.code==='Escape'||e.code==='KeyP'){openMenu();e.preventDefault();}
    if(e.code.startsWith('Arrow')||e.code==='Space')e.preventDefault();
    return;
  }
  if(mode!=='play')return;
  if(e.code==='Space'||e.code==='KeyF'){attack();e.preventDefault();}
  else if(e.code==='KeyE'||e.code==='Enter')interact();
  else if(e.code==='KeyI')openGear();""")
rep("canvas.addEventListener('pointerdown',e=>{if(mode!=='play')return;","canvas.addEventListener('pointerdown',e=>{if(mode!=='play'&&mode!=='sail')return;")
rep("  cam.yaw-=dx*.006;cam.pitch=clamp(cam.pitch+dy*.004,.08,1.25);});","  cam.yaw-=dx*.006;cam.pitch=clamp(cam.pitch+dy*.004,.08,1.25);if(SAIL.on)SAIL.dragT=performance.now();});")
rep("canvas.addEventListener('wheel',e=>{cam.dist=clamp(cam.dist+e.deltaY*.01,4.5,18);e.preventDefault();},{passive:false});",
    "canvas.addEventListener('wheel',e=>{if(SAIL.on)cam.sd=clamp(cam.sd+e.deltaY*.02,10,34);else cam.dist=clamp(cam.dist+e.deltaY*.01,4.5,18);e.preventDefault();},{passive:false});")
rep("function interact(){if(mode==='play'&&nearNPC){nearNPC.act();}}","function interact(){if(mode==='sail'){if(SAIL.near&&!SAIL.anim)dockAt(SAIL.near);return;}if(mode==='play'&&nearNPC){nearNPC.act();}}")
