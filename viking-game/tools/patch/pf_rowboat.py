# The little rowboat at the village pier can be boarded and rowed around the main island.
# oars on pivots so they can row
rep("""  for(const s of[-1,1]){const o=mesh(new T.CylinderGeometry(.03,.03,2.6,5),'#8a6a42',s*.9,.15,0);o.rotation.set(.1,0,s*1.25);boat.add(o);}""",
"""  boat.userData.oars=[-1,1].map(s=>{const p=new T.Group(),q=new T.Group();p.position.set(s*.62,.15,-.25);q.rotation.z=s*1.25;p.add(q);
    q.add(mesh(new T.CylinderGeometry(.03,.03,2.6,5),'#8a6a42',0,-.3,0));q.add(mesh(new T.BoxGeometry(.03,.55,.17),'#8a6a42',0,-1.45,0));
    for(const z of[-.06,.06])boat.add(mesh(new T.CylinderGeometry(.02,.02,.14,4),'#5a3d24',s*.64,.2,-.25+z));
    p.rotation.x=.1;boat.add(p);return {p,s};});""")
# the rowboat is an obstacle for the longship wherever it lies
rep("SEA_OBST.push({x:boat.position.x,z:boat.position.z,r:1.5});}","SEA_OBST.push({get x(){return boat.position.x},get z(){return boat.position.z},r:1.5,row:true});}")
rep("""function seaBad(x,z){""","""/* ---------------- rowboat ---------------- */
const ROW={on:false,spd:0,turn:0,head:0,ph:0,land:null,edgeT:-99,bumpT:-99,stroke:0};
const BOAT_HOME={x:boat.position.x,z:boat.position.z,h:0};
const ROW_HULL=[[2.05,0],[1.2,.62],[1.2,-.62],[0,.8],[0,-.8],[-1.2,.62],[-1.2,-.62],[-2.05,0]];
function rowSpotBad(x,z){let b=Math.max(0,groundH(x,z)+.5);if(onPier(x,z,.2))b+=3;
  for(const o of SEA_OBST){if(o.row)continue;const d=Math.hypot(x-o.x,z-o.z);if(d<o.r)b+=1+o.r-d;}
  if(launched||SAIL.on){const h=ship.rotation.y,fx=Math.sin(h),fz=Math.cos(h);for(const u of[-3.4,0,3.4]){const d=Math.hypot(x-ship.position.x-fx*u,z-ship.position.z-fz*u);if(d<2.1)b+=1+2.1-d;}}
  return b;}
function rowHullBad(x,z,h){const fx=Math.sin(h),fz=Math.cos(h);return ROW_HULL.map(([u,v])=>rowSpotBad(x+fx*u+fz*v,z+fz*u-fx*v));}
function rowOK(x0,z0,h0,x1,z1,h1){const a=rowHullBad(x0,z0,h0),b=rowHullBad(x1,z1,h1);for(let i=0;i<a.length;i++)if(b[i]>0&&b[i]>a[i]+1e-4)return false;return true;}
// the nearest dry ground or pier plank next to the boat, or null
function rowLanding(){const bp=boat.position;let best=null,bd=1e9;
  for(let r=1.4;r<=6.2;r+=.4)for(let i=0;i<24;i++){const a=i/24*Math.PI*2,x=bp.x+Math.sin(a)*r,z=bp.z+Math.cos(a)*r;
    const pier=onPier(x,z,-.15);if(!pier&&!(groundH(x,z)>.08&&slopeAt(x,z)<.9))continue;if(!freeOfSolids(x,z,.35))continue;
    if(r<bd){bd=r;best={x,z};}}
  return best;}
function placeBoat(x,z,h){boat.position.x=x;boat.position.z=z;boat.rotation.y=h;ROW.head=h;rowNPC.pos.set(x,.5,z);}
function setOars(a,dip){for(const {p,s} of boat.userData.oars){p.rotation.y=s*a;p.rotation.x=.1;p.rotation.z=s*dip;}}
function boardRow(){
  if(mode!=='play'||!P.alive)return;
  ROW.on=true;ROW.spd=0;ROW.turn=0;ROW.head=boat.rotation.y;ROW.land=null;mode='row';nearNPC=null;$('prompt').hidden=true;
  cam.yaw=ROW.head+Math.PI;cam.pitch=Math.max(cam.pitch,.35);cam.dist=Math.max(cam.dist,10);sfx('splash');
  toast('Im Ruderboot',coarse?'Rudere mit dem Joystick. Am Ufer oder Steg tippst du auf Aussteigen.':'W und S: rudern · A und D: drehen · E: am Ufer oder Steg aussteigen');
}
function rowLand(){const p=ROW.land||rowLanding();if(!p)return;
  ROW.on=false;ROW.spd=0;mode='play';setOars(0,0);
  P.pos.set(p.x,walkH(p.x,p.z),p.z);P.face=Math.atan2(p.x-boat.position.x,p.z-boat.position.z);P.m.g.rotation.y=P.face;
  P.m.legL.rotation.x=P.m.legR.rotation.x=0;P.m.armL.rotation.x=P.m.armR.rotation.x=0;P.m.body.position.y=0;if(P.m.wpn)P.m.wpn.visible=true;
  rowNPC.pos.set(boat.position.x,.5,boat.position.z);sfx('step');save();}
function updateRow(dt,t){
  const bp=boat.position;
  if(mode==='row'){
    let f=0,r=0;
    if(keys.KeyW||keys.ArrowUp)f+=1;if(keys.KeyS||keys.ArrowDown)f-=1;if(keys.KeyA||keys.ArrowLeft)r-=1;if(keys.KeyD||keys.ArrowRight)r+=1;
    f=clamp(f+joy.y,-1,1);r=clamp(r+joy.x,-1,1);
    if(f>0)ROW.spd+=f*3.2*dt;else if(f<0)ROW.spd+=f*4*dt;else ROW.spd*=Math.exp(-.9*dt);
    ROW.spd=clamp(ROW.spd,-2.4,5.5);
    ROW.turn=lerp(ROW.turn,-r*(1.1+.1*Math.abs(ROW.spd))*(ROW.spd<-.3?-1:1),1-Math.exp(-5*dt));
    const nh=ROW.head+ROW.turn*dt;if(rowOK(bp.x,bp.z,ROW.head,bp.x,bp.z,nh))ROW.head=nh;else ROW.turn*=.3;
    const nx=bp.x+Math.sin(ROW.head)*ROW.spd*dt,nz=bp.z+Math.cos(ROW.head)*ROW.spd*dt;
    if(rowOK(bp.x,bp.z,ROW.head,nx,nz,ROW.head)){bp.x=nx;bp.z=nz;}
    else{if(Math.abs(ROW.spd)>1.5&&t-ROW.bumpT>1){ROW.bumpT=t;sfx('hit');}ROW.spd=0;}
    const rad=Math.hypot(bp.x,bp.z);
    if(rad>112){bp.x*=112/rad;bp.z*=112/rad;ROW.spd*=.9;if(t-ROW.edgeT>8){ROW.edgeT=t;toast('Zu weit draußen für ein Ruderboot','Für die Fahrt zu den anderen Inseln brauchst du das Drachenboot.');}}
    // pull harder while rowing, rest when idle
    const pulling=Math.abs(f)>.05||Math.abs(r)>.05;ROW.ph+=dt*(pulling?5.2:0);
    if(!pulling)ROW.ph=lerp(ROW.ph,Math.round(ROW.ph/(Math.PI*2))*Math.PI*2,1-Math.exp(-3*dt));
    const st=Math.sin(ROW.ph);setOars(st*.5*(f<-.05?-1:1),-.12+Math.max(0,Math.cos(ROW.ph))*.22);
    if(pulling&&Math.floor(ROW.ph/(Math.PI*2))!==ROW.stroke){ROW.stroke=Math.floor(ROW.ph/(Math.PI*2));sfx('splash');
      for(const s of[-1,1]){const fx=Math.sin(ROW.head),fz=Math.cos(ROW.head);fxSplash(bp.x+fz*s*1.9-fx*.3,.25,bp.z-fx*s*1.9-fz*.3,5);}}
    ROW.land=rowLanding();
    // a little wake
    ROW.stroke2=(ROW.stroke2||0)+dt*Math.abs(ROW.spd);while(ROW.stroke2>.9){ROW.stroke2-=.9;const fx=Math.sin(ROW.head),fz=Math.cos(ROW.head);
      smoke.emit(bp.x-fx*2.2,.12,bp.z-fz*2.2,0,.15,0,1.4,.35,1.1,.35,COL.foam,0,.5);}
  }
  boat.rotation.y=ROW.head;rowNPC.pos.set(bp.x,.5,bp.z);
  // Eira sits on the rear thwart and pulls the oars
  boat.updateMatrixWorld();P.pos.copy(tmpV2.set(0,-.72,-.8).applyMatrix4(boat.matrixWorld));
  P.face=ROW.head;P.m.g.rotation.y=P.face;P.m.legL.rotation.x=P.m.legR.rotation.x=-1.45;P.m.body.position.y=0;
  const a=-1.15+Math.cos(ROW.ph)*.35;P.m.armL.rotation.x=a;P.m.armR.rotation.x=a;if(P.m.wpn)P.m.wpn.visible=false;
}
function seaBad(x,z){""")
# a talk spot on the boat
rep("const shipNPC=addStatic(","const rowNPC=addStatic({key:'rowboat',name:'Ruderboot',pos:new T.Vector3(boat.position.x,.5,boat.position.z),yOff:1.4,talkR:6.5,ptxt:'Ins Ruderboot steigen',off:()=>ROW.on,act(){boardRow();}});\nconst shipNPC=addStatic(")
# input and modes
rep("  if(mode==='sail'){\n    if(e.code==='KeyE'||e.code==='Enter')interact();","  if(mode==='sail'||mode==='row'){\n    if(e.code==='KeyE'||e.code==='Enter')interact();")
rep("function interact(){if(mode==='sail'){","function interact(){if(mode==='row'){rowLand();return;}if(mode==='sail'){")
rep("canvas.addEventListener('pointerdown',e=>{if(mode!=='play'&&mode!=='sail')return;","canvas.addEventListener('pointerdown',e=>{if(mode!=='play'&&mode!=='sail'&&mode!=='row')return;")
rep("function openGear(shopKey){\n  if(mode!=='play'&&mode!=='sail')return;","function openGear(shopKey){\n  if(mode!=='play'&&mode!=='sail'&&mode!=='row')return;")
rep("if(mode==='play'||mode==='sail')menuFrom=mode;","if(mode==='play'||mode==='sail'||mode==='row')menuFrom=mode;")
rep("if(mode==='play'||mode==='sail'){playTime+=dt;","if(mode==='play'||mode==='sail'||mode==='row'){playTime+=dt;")
rep("    if(SAIL.on)updateSail(dt,t);else updatePlayer(dt);","    if(SAIL.on)updateSail(dt,t);else if(ROW.on)updateRow(dt,t);else updatePlayer(dt);")
rep("if(Q.fire.s===2){if(mode==='play'||mode==='sail'){","if(Q.fire.s===2){if(mode==='play'||mode==='sail'||mode==='row'){")
# prompt and touch button
rep("  else if(mode==='sail'&&SAIL.near&&!SAIL.anim)txt='Anlegen: '+SAIL.near.name;","  else if(mode==='sail'&&SAIL.near&&!SAIL.anim)txt='Anlegen: '+SAIL.near.name;\n  else if(mode==='row'&&ROW.land)txt='Aussteigen';")
rep("pr.append(coarse?(SAIL.on?'Tippe auf Anlegen: '+SAIL.near.name:'Tippe auf Reden: '+(best.ptxt||best.name)):txt);","pr.append(coarse?(SAIL.on?'Tippe auf Anlegen: '+SAIL.near.name:ROW.on?'Tippe auf Aussteigen':'Tippe auf Reden: '+(best.ptxt||best.name)):txt);")
rep("setText('bTalk',SAIL.on?'Anlegen':'Reden');","setText('bTalk',SAIL.on?'Anlegen':ROW.on?'Aussteigen':'Reden');")
# save: the boat stays where it was left; saved while rowing resumes on the nearest shore
rep("  if(SAIL.on){const [d]=nearestDock(ship.position.x,ship.position.z);x=d.px;z=d.pz;face=d.pf;at=d.id;} // saved at sea: resume at the nearest pier",
"""  if(SAIL.on){const [d]=nearestDock(ship.position.x,ship.position.z);x=d.px;z=d.pz;face=d.pf;at=d.id;} // saved at sea: resume at the nearest pier
  let rb={x:+boat.position.x.toFixed(2),z:+boat.position.z.toFixed(2),h:+boat.rotation.y.toFixed(2)};
  if(ROW.on){const l=rowLanding();if(l){x=l.x;z=l.z;}else{rb={x:BOAT_HOME.x,z:BOAT_HOME.z,h:BOAT_HOME.h};x=PIER.x1-.6;z=BOAT_HOME.z;}}""")
rep("launched,ship:at,time:Math.round(playTime),won,at:Date.now()};","launched,ship:at,row:rb,time:Math.round(playTime),won,at:Date.now()};")
rep("  Q=Object.assign(Q,s.Q);Q.sea=","  if(s.row&&isFinite(s.row.x))placeBoat(s.row.x,s.row.z,s.row.h||0);\n  Q=Object.assign(Q,s.Q);Q.sea=")
rep("  SAIL.on=false;SAIL.anim=null;SAIL.spd=0;SAIL.turn=0;shipAt='fjordheim';shipNPC.pos.set(0,-50,0);","  SAIL.on=false;SAIL.anim=null;SAIL.spd=0;SAIL.turn=0;shipAt='fjordheim';shipNPC.pos.set(0,-50,0);\n  if(ROW.on){ROW.on=false;P.m.legL.rotation.x=P.m.legR.rotation.x=0;if(P.m.wpn)P.m.wpn.visible=true;}ROW.spd=0;setOars(0,0);placeBoat(BOAT_HOME.x,BOAT_HOME.z,BOAT_HOME.h);")
rep("window.__fj={fadeU,","window.__fj={ROW,boat,rowLanding,boardRow,rowLand,fadeU,")
rep("eat:()=>{tone(300,.1,'triangle',.08);tone(420,.15,'triangle',.08,0,.1);}};","eat:()=>{tone(300,.1,'triangle',.08);tone(420,.15,'triangle',.08,0,.1);},splash:()=>noise(.3,.07,520),step:()=>noise(.07,.1,320)};")
