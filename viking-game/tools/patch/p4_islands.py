rep('/* ---------------- longships ---------------- */','''/* ---------------- the other islands ---------------- */
const CHESTS=[],SAFE=[{x:VILLAGE.x,z:VILLAGE.z,r:30}],REST=[{x:VILLAGE.x,z:VILLAGE.z,r:26}];
const inSafe=(x,z,m=0)=>SAFE.some(s=>Math.hypot(x-s.x,z-s.z)<s.r-m);
function tent(x,z,rot,col){const g=new T.Group();
  g.add(mesh(new T.ConeGeometry(2,2.8,4,1,true),TM(texRep('cloth',2,1),col,{side:T.DoubleSide}),0,1.4,0).rotateY(.785));
  g.add(mesh(new T.CylinderGeometry(.05,.05,3.2,5),WOOD,0,1.6,0),mesh(new T.BoxGeometry(.9,1.4,.05),'#2b2420',0,.7,1.0).rotateX(-.42));
  put(g,x,z,rot);addSolid(x,z,1.7);}
function stall(x,z,rot,a,b,k){const g=new T.Group();
  g.add(mesh(new T.BoxGeometry(3.4,1,1.3),TM(texRep('planks',2,.6)),0,.5,0));
  for(const [px,pz] of [[-1.6,-.6],[1.6,-.6],[-1.6,.6],[1.6,.6]])g.add(mesh(new T.CylinderGeometry(.08,.08,2.4,5),WOOD,px,1.2,pz));
  const aw=new T.Mesh(new T.PlaneGeometry(3.8,1.9),new T.MeshLambertMaterial({map:stripeTex(a,b,8),side:T.DoubleSide}));aw.position.set(0,2.45,.1);aw.rotation.x=-Math.PI/2+.3;aw.castShadow=true;g.add(aw);
  // wares on the counter: helmets, a blade and shields hanging in front
  for(let i=0;i<3;i++){g.add(mesh(new T.SphereGeometry(.2,12,6,0,Math.PI*2,0,Math.PI/2),S(k.metal),-1.15+i*.55,1.0,-.2),mesh(new T.TorusGeometry(.2,.025,5,14),'#8a6f35',-1.15+i*.55,1.01,-.2).rotateX(Math.PI/2));}
  const bl=mesh(new T.BoxGeometry(.08,.03,.9),k.metal,.75,1.03,.25);bl.rotation.y=1.2;g.add(bl);g.add(mesh(new T.BoxGeometry(.28,.05,.06),'#c9a33f',.4,1.04,.1).rotateY(1.2));
  for(const s of[-1,1]){const sh=mesh(new T.CylinderGeometry(.32,.32,.05,16),s<0?a:b,s*.9,.55,.68);sh.rotation.x=Math.PI/2;g.add(sh);g.add(mesh(new T.SphereGeometry(.07,8,6),S('#c8c8c8'),s*.9,.55,.72));}
  put(g,x,z,rot);addSolid(x,z,1.9);}
function chestModel(x,z,rot){
  const g=new T.Group(),wood=TM(texRep('planks',1,.5));
  g.add(mesh(new T.BoxGeometry(1.1,.6,.7),wood,0,.3,0));
  for(const s of[-1,1])g.add(mesh(new T.BoxGeometry(.07,.64,.74),'#c9a33f',s*.42,.31,0));
  g.add(mesh(new T.BoxGeometry(.16,.2,.05),'#c9a33f',0,.5,.37));
  const gold=new T.Mesh(new T.BoxGeometry(.95,.05,.55),new T.MeshBasicMaterial({color:'#ffd95a'}));gold.position.y=.58;g.add(gold);
  const lid=new T.Group();lid.position.set(0,.6,-.35);g.add(lid);
  const top=mesh(new T.CylinderGeometry(.35,.35,1.1,12,1,false,0,Math.PI),wood,0,0,.35);top.rotation.z=Math.PI/2;lid.add(top);
  for(const s of[-1,1]){const band=mesh(new T.CylinderGeometry(.36,.36,.07,12,1,false,0,Math.PI),'#c9a33f',s*.42,0,.35);band.rotation.z=Math.PI/2;lid.add(band);}
  g.position.set(x,groundH(x,z),z);g.rotation.y=rot;scene.add(g);addSolid(x,z,.75);return {g,lid};
}
function landSpot(I,ok){for(let k=0;k<800;k++){const a=rnd()*6.28,r=Math.sqrt(rnd())*I.r,x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);if(ok(x,z,h))return {x,z,h};}return null;}
const ISLE_LOOK={
  bernstein:{stall:['#f0a030','#f6ecd2'],metal:'#c99a4c',flag:['#f0a030','#f6ecd2'],sub:'Bernstein und Riesenkrabben',
    intro:'Solveig Bernsteinhand verkauft hier Waffen und Rüstungen. Am anderen Ende der Insel sitzt die Königskrabbe auf einer alten Truhe.'},
  rabenfels:{stall:['#2a2d33','#a33a2a'],metal:'#6b7078',flag:['#2a2d33','#8a8d91'],sub:'Raben und Seeräuber',
    intro:'Yrsa Rabenfeder handelt hier mit feinen Waffen. Hinter den Felsen lagern die Seeräuber von Hauptmann Krähenbart.'},
  frost:{stall:['#2f6a9b','#f4f8fb'],metal:'#cfe3f0',flag:['#2f6a9b','#f4f8fb'],sub:'Schnee und Eiswölfe',
    intro:'Hrolf Frostbart verkauft die beste Ausrüstung im Fjord. Frostzahn der Leitwolf bewacht mit seinem Rudel eine alte Truhe.'},
  trollwald:{stall:['#4f7a34','#e9dcb8'],metal:'#7d8a5a',flag:['#3c6328','#e9dcb8'],sub:'Trolle und Riesenpilze',
    intro:'Eldrid Wurzelhand handelt hier mit Trollausrüstung. Tief im Wald wohnt Grumbold der Bergtroll, und der ist sehr schlecht gelaunt.'},
  glutholm:{stall:['#2f2b2a','#ff7a2a'],metal:'#3a3030',flag:['#2f2b2a','#ff7a2a'],sub:'Feuerberg und Lavaseen',
    intro:'Hallgerd Funkenhand schmiedet am Fuß des Feuerbergs. Vorsicht vor den Lavaseen, und vor dem Glutwurm, der in der Hitze schläft.'}};
const LAVA=[];
const lavaMat=new T.MeshBasicMaterial({color:'#ff5a12',toneMapped:false}),crustMat=M('#241f1e');
// a rune stone that can be woken up; each island has one for Gunnhild's rune quest
function runeStoneModel(x,z,face){
  const g=new T.Group(),mat=new T.MeshBasicMaterial({color:'#47525c'});
  const s=mesh(jitter(new T.CylinderGeometry(.5,.75,2.7,7,3),.08,Math.round(x*7+z)),'#8b8a83',0,1.3,0);s.scale.z=.55;g.add(s);
  for(let i=0;i<4;i++){const m=mesh(new T.SphereGeometry(.18+rnd()*.12,8,6),S('#6b8a3e'),(rnd()-.5)*.7,.4+rnd()*1.5,-.28);m.scale.set(1,.6,.5);g.add(m);}
  for(const [lx,ly,w,h] of [[0,2.1,.45,.06],[-.13,1.85,.06,.45],[.13,1.65,.06,.45],[0,1.35,.45,.06],[0,1.05,.06,.5],[-.1,.75,.28,.06],[.1,.6,.28,.06]]){const r=new T.Mesh(new T.BoxGeometry(w,h,.05),mat);r.position.set(lx,ly,.4);g.add(r);}
  put(g,x,z,face);addSolid(x,z,.8);return mat;
}
const amberMat=M('#f2a531',{emissive:'#7a3a00'}),iceMat=M('#bfe9ff',{emissive:'#2f6f98'});
for(const I of ISLANDS){
  const L=ISLE_LOOK[I.id],at=I.at,Y=I.yard;I.sub=L.sub;I.intro=L.intro;
  // pier with mooring posts on the berth side
  {const g=new T.Group(),len=16.5,w=2.3,cu=4.75;
   g.add(mesh(new T.BoxGeometry(w,.16,len),TM(texRep('planks',len/2.2,1,Math.PI/2)),0,PIER.y-.08,cu));
   for(let u=-3.1;u<13;u+=2.6)for(const s of[-1,1]){g.add(mesh(new T.CylinderGeometry(.13,.15,3.2,7),WOOD,s*(w/2-.1),PIER.y-1.3,u));const [px,pz]=at(u,-s*(w/2+.05));addSolid(px,pz,.15);}
   for(const s of[-1,1])g.add(mesh(new T.BoxGeometry(.12,.12,len),WOOD,s*w/2,PIER.y+.06,cu));
   for(const u of[4,11])g.add(mesh(new T.CylinderGeometry(.11,.13,.75,7),WOOD2,w/2-.18,PIER.y+.3,u));
   g.position.set(I.sx,0,I.sz);g.rotation.y=Math.atan2(I.dx,I.dz);stat.add(g);}
  // the trading yard
  const [fx,fz]=at(-12,-1.5);campfire(fx,fz,.5);REST.push({x:fx,z:fz,r:9});SAFE.push({x:Y.x,z:Y.z,r:14});
  const [sx,sz]=at(-15.5,3.6);stall(sx,sz,faceTo(sx,sz,fx,fz),L.stall[0],L.stall[1],L);
  const [tx,tz]=at(-13.4,2.4);I.tp=[tx,tz];I.tf=faceTo(tx,tz,I.sx,I.sz);
  const [hx,hz]=at(-17.5,-5);longhouse(hx,hz,7,4.6,2.3,faceTo(hx,hz,fx,fz),{seed:Math.round(I.seed*3)});
  for(const s of[-1,1]){const [ax,az]=at(-4.2,s*2);torch(ax,az);}
  {const [ax,az]=at(-9.5,-7.5);flag(ax,az,L.flag[0],L.flag[1],4.5);}
  {const [ax,az]=at(-17,6.4);barrel(ax,az);const [bx,bz]=at(-15.6,6.9);crate(bx,bz,.8);const [cx,cz]=at(-12.6,6.6);sack(cx,cz);}
  reserved.push({x:Y.x,z:Y.z,r:13});
  // the treasure chest sits at the far end of the island, guarded
  let C=null,bs=-1e9;
  for(let k=0;k<700;k++){const a=rnd()*6.28,r=6+rnd()*I.r*.6,x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);
    if(h<1.5||h>9||slopeAt(x,z)>.4)continue;const sc=-((x-I.x)*I.dx+(z-I.z)*I.dz);if(sc>bs){bs=sc;C={x,z};}}
  C=C||{x:I.x,z:I.z};I.chest=C;reserved.push({x:C.x,z:C.z,r:7});
  const toC=Math.atan2(I.x-C.x,I.z-C.z),ch=chestModel(C.x,C.z,toC);
  CHESTS.push({id:I.id,g:ch.g,lid:ch.lid,silver:I.silver,open:false});
  const sp=I.spawns=[],bx=C.x+Math.sin(toC)*3.2,bz=C.z+Math.cos(toC)*3.2;
  const around=(n,type,r0,r1)=>{for(let k=0,m=0;k<80&&m<n;k++){const a=rnd()*6.28,r=r0+rnd()*(r1-r0),x=C.x+Math.cos(a)*r,z=C.z+Math.sin(a)*r;
    if(groundH(x,z)<1||slopeAt(x,z)>.6||!freeOfSolids(x,z,1))continue;sp.push({type,x,z});m++;}};
  const away=(x,z,d)=>Math.hypot(x-Y.x,z-Y.z)>d&&!onPier(x,z,4);
  if(I.biome==='sand'){
    sp.push({type:'kingcrab',x:bx,z:bz});
    for(let k=0;k<5;k++){const p=landSpot(I,(x,z,h)=>h>.6&&h<2.2&&away(x,z,20)&&freeOfSolids(x,z,1));if(p)sp.push({type:'crab',x:p.x,z:p.z});}
    for(let k=0;k<18;k++){const p=landSpot(I,(x,z,h)=>h>.25&&h<1.3&&away(x,z,8));if(!p)continue;const m=mesh(new T.OctahedronGeometry(.16+rnd()*.12,0),amberMat,p.x,p.h+.08,p.z);m.rotation.set(rnd()*3,rnd()*3,0);m.castShadow=false;stat.add(m);}
    for(let k=0;k<4;k++){const p=landSpot(I,(x,z,h)=>h>.6&&h<1.6&&away(x,z,14)&&freeOfSolids(x,z,2.2));if(p)fallenLog(p.x,p.z,rnd()*6);}
  }else if(I.biome==='rock'){
    for(const a of [toC+1.9,toC-1.9]){const x=C.x+Math.sin(a)*5.5,z=C.z+Math.cos(a)*5.5;if(groundH(x,z)>1&&freeOfSolids(x,z,1.8))tent(x,z,faceTo(x,z,C.x,C.z),'#5a5f66');}
    campfire(C.x+Math.sin(toC)*6.5,C.z+Math.cos(toC)*6.5,.45);
    around(3,'robber',4,8);sp.push({type:'captain',x:bx,z:bz});
    // a carved raven pole by the yard, with a talkative raven on top
    const [rx,rz]=at(-9,7.2),g=new T.Group();g.add(mesh(new T.CylinderGeometry(.16,.2,3.2,8),WOOD2,0,1.6,0));
    for(let k=0;k<3;k++)g.add(mesh(new T.CylinderGeometry(.22,.22,.18,8),k%2?'#a33a2a':'#2a2d33',0,.8+k*.8,0));
    const body=mesh(new T.SphereGeometry(.22,10,8),'#1b1b20',0,3.4,0);body.scale.set(.85,.8,1.35);g.add(body);
    g.add(mesh(new T.SphereGeometry(.14,10,8),'#1b1b20',0,3.62,.24),mesh(new T.ConeGeometry(.05,.2,5),'#3a3a3a',0,3.6,.43).rotateX(Math.PI/2),mesh(new T.ConeGeometry(.12,.35,4),'#121216',0,3.36,-.36).rotateX(-Math.PI/2-.3));
    for(const s of[-1,1]){const wg=mesh(new T.BoxGeometry(.04,.22,.42),'#121216',s*.18,3.42,-.02);wg.rotation.z=s*.25;g.add(wg);g.add(mesh(new T.SphereGeometry(.025,6,5),'#e8d24a',s*.06,3.66,.34));}
    put(g,rx,rz,faceTo(rx,rz,Y.x,Y.z));addSolid(rx,rz,.35);I.totem=[rx,rz];
  }else if(I.biome==='snow'){
    around(4,'icewolf',4,9);sp.push({type:'alpha',x:bx,z:bz});
    for(let k=0;k<16;k++){const p=landSpot(I,(x,z,h)=>h>1.4&&h<11&&away(x,z,11)&&freeOfSolids(x,z,1.2));if(!p)continue;const g=new T.Group();
      for(let j=0;j<3;j++){const hh=1.1+rnd()*1.5,c=mesh(new T.ConeGeometry(.22+rnd()*.18,hh,5),iceMat,(rnd()-.5)*.7,hh/2-.1,(rnd()-.5)*.7);c.rotation.set((rnd()-.5)*.6,rnd()*3,(rnd()-.5)*.6);g.add(c);}
      put(g,p.x,p.z,rnd()*6);addSolid(p.x,p.z,.6);}
    const [mx,mz]=at(-10,8.6),g=new T.Group(),snowM=S('#f6f9fb');
    g.add(mesh(new T.SphereGeometry(.6,14,10),snowM,0,.5,0),mesh(new T.SphereGeometry(.42,14,10),snowM,0,1.3,0),mesh(new T.SphereGeometry(.3,12,8),snowM,0,1.92,0));
    g.add(mesh(new T.ConeGeometry(.06,.35,8),'#e3763f',0,1.92,.45).rotateX(Math.PI/2),mesh(new T.CylinderGeometry(.24,.27,.3,12),'#7a5232',0,2.25,0),mesh(new T.CylinderGeometry(.33,.33,.04,14),'#7a5232',0,2.1,0));
    for(const s of[-1,1]){g.add(mesh(new T.SphereGeometry(.04,6,5),'#222',s*.1,2.0,.27));const arm=mesh(new T.CylinderGeometry(.03,.02,.8,5),'#5a3d24',s*.62,1.45,0);arm.rotation.z=-s*1.0;g.add(arm);}
    for(let k=0;k<3;k++)g.add(mesh(new T.SphereGeometry(.045,6,5),'#222',0,1.15+k*.18,.41));
    put(g,mx,mz,faceTo(mx,mz,Y.x,Y.z));addSolid(mx,mz,.6);
  }else if(I.biome==='forest'){
    around(3,'troll',5,10);sp.push({type:'grumbold',x:bx,z:bz});I.grum={x:bx,z:bz,face:faceTo(bx,bz,I.x,I.z)};
    // an old stone arch behind the chest: Grumbold's front door
    {const a=toC+Math.PI,cx=C.x+Math.sin(a)*2.6,cz=C.z+Math.cos(a)*2.6,g=new T.Group(),rk='#6d6f66';
     for(const s of[-1,1]){g.add(mesh(jitter(new T.BoxGeometry(.9,3.4,.9,1,3,1),.12,s+7),rk,s*1.6,1.6,0));}
     g.add(mesh(jitter(new T.BoxGeometry(4.4,.9,1.1,3,1,1),.12,9),rk,0,3.55,0));for(let i=0;i<5;i++){const m=mesh(new T.SphereGeometry(.3,8,6),S('#5a7a36'),(rnd()-.5)*4,3.9,(rnd()-.5)*.8);m.scale.y=.5;g.add(m);}
     g.add(mesh(new T.PlaneGeometry(2.3,3),'#15130f',0,1.5,-.2));
     put(g,cx,cz,a);for(const s of[-1,1])addSolid(cx+Math.cos(a)*s*1.6,cz-Math.sin(a)*s*1.6,.6);}
    const capM=S('#c83a2a'),dotM=S('#f4efe0'),stemM=S('#efe6cf');
    for(let k=0;k<14;k++){const p=landSpot(I,(x,z,h)=>h>1.4&&h<10&&away(x,z,11)&&freeOfSolids(x,z,1.2));if(!p)continue;const s=.7+rnd()*1.3,g=new T.Group();
      g.add(mesh(new T.CylinderGeometry(.16*s,.22*s,1.1*s,8),stemM,0,.55*s,0));const cap=mesh(new T.SphereGeometry(.65*s,14,8,0,Math.PI*2,0,Math.PI/2),capM,0,1.05*s,0);cap.scale.y=.6;g.add(cap);
      for(let j=0;j<5;j++){const a=j*1.3+rnd(),r=.35*s;g.add(mesh(new T.SphereGeometry(.07*s,6,5),dotM,Math.cos(a)*r,1.05*s+.25*s,Math.sin(a)*r));}
      put(g,p.x,p.z,rnd()*6);addSolid(p.x,p.z,.3*s);}
    const [kx,kz]=at(-10.5,-6.4);I.kp={x:kx,z:kz};reserved.push({x:kx,z:kz,r:2});
  }else if(I.biome==='lava'){
    sp.push({type:'glutwurm',x:bx,z:bz});around(2,'salamander',5,9);
    for(let k=0;k<4;k++){const p=landSpot(I,(x,z,h)=>h>.7&&h<2.6&&away(x,z,20)&&Math.hypot(x-C.x,z-C.z)>14&&freeOfSolids(x,z,1));if(p)sp.push({type:'salamander',x:p.x,z:p.z});}
    // lava lakes on flat ground, hot enough to hurt
    for(let k=0,n=0;k<600&&n<4;k++){const p=landSpot(I,(x,z,h)=>h>1.3&&h<8&&slopeAt(x,z)<.3&&away(x,z,15)&&Math.hypot(x-C.x,z-C.z)>9&&freeOfSolids(x,z,3.5)&&!LAVA.some(l=>Math.hypot(x-l.x,z-l.z)<10));if(!p)break;
      const r=1.8+rnd()*1.4,y=p.h+.06;const d=new T.Mesh(new T.CircleGeometry(r,28),lavaMat);d.rotation.x=-Math.PI/2;d.position.set(p.x,y,p.z);scene.add(d);
      const rim=mesh(new T.TorusGeometry(r+.1,.22,6,28),crustMat,p.x,y,p.z);rim.rotation.x=Math.PI/2;rim.scale.z=.5;stat.add(rim);
      for(let j=0;j<5;j++){const a=rnd()*6.28,m=mesh(new T.DodecahedronGeometry(.25+rnd()*.3,0),crustMat,p.x+Math.cos(a)*(r+.4),y,p.z+Math.sin(a)*(r+.4));stat.add(m);}
      LAVA.push({x:p.x,z:p.z,r,y});emitters.push({k:'lava',x:p.x,y,z:p.z,a:0,s:r});reserved.push({x:p.x,z:p.z,r:r+2});n++;}
    I.lava=LAVA.filter(l=>Math.hypot(l.x-I.x,l.z-I.z)<I.r+10);
    // the crater glows and smokes
    {const [kx,kz]=[I.pk[0][0],I.pk[0][1]];let tx=kx,tz=kz,th=-9;for(let a=0;a<6.28;a+=.3)for(let r=0;r<4;r+=.5){const x=kx+Math.cos(a)*r,z=kz+Math.sin(a)*r,h=groundH(x,z);if(h>th){th=h;tx=x;tz=z;}}
     const d=new T.Mesh(new T.CircleGeometry(2.2,24),lavaMat);d.rotation.x=-Math.PI/2;d.position.set(tx,th+.25,tz);scene.add(d);
     const rim=mesh(new T.TorusGeometry(2.4,.5,6,24),crustMat,tx,th+.2,tz);rim.rotation.x=Math.PI/2;rim.scale.z=.6;stat.add(rim);
     emitters.push({k:'volcano',x:tx,y:th+.6,z:tz,a:0});I.crater={x:tx,z:tz,y:th};}
    const obsM=M('#1d1a24',{emissive:'#140a1e'});
    for(let k=0;k<16;k++){const p=landSpot(I,(x,z,h)=>h>1.2&&h<12&&away(x,z,10)&&freeOfSolids(x,z,1));if(!p)continue;const g=new T.Group();
      for(let j=0;j<3;j++){const hh=.6+rnd()*1.1,c=mesh(new T.ConeGeometry(.18+rnd()*.15,hh,4),obsM,(rnd()-.5)*.6,hh/2-.1,(rnd()-.5)*.6);c.rotation.set((rnd()-.5)*.7,rnd()*3,(rnd()-.5)*.7);g.add(c);}
      put(g,p.x,p.z,rnd()*6);addSolid(p.x,p.z,.45);}
  }
  // the island's rune stone (Gunnhild's rune quest)
  {const p=landSpot(I,(x,z,h)=>h>1.5&&h<9&&slopeAt(x,z)<.35&&Math.hypot(x-Y.x,z-Y.z)>14&&Math.hypot(x-Y.x,z-Y.z)<28&&Math.hypot(x-C.x,z-C.z)>12&&!onPier(x,z,5)&&freeOfSolids(x,z,2.2)&&isFree(x,z))||{x:Y.x+I.px*12,z:Y.z+I.pz*12};
   I.rune={x:p.x,z:p.z,mat:runeStoneModel(p.x,p.z,faceTo(p.x,p.z,Y.x,Y.z))};reserved.push({x:p.x,z:p.z,r:3});}
  // spots for quest items
  const qspot=(ok)=>{let p=landSpot(I,(x,z,h)=>ok(x,z,h)&&!onPier(x,z,4)&&freeOfSolids(x,z,1)&&isFree(x,z))||landSpot(I,(x,z,h)=>ok(x,z,h)&&!onPier(x,z,4)&&freeOfSolids(x,z,.6))||landSpot(I,(x,z,h)=>h>.4&&away(x,z,12)&&freeOfSolids(x,z,.6));
    if(p)reserved.push({x:p.x,z:p.z,r:2});return p;};
  if(I.biome==='sand'){I.floats=[qspot((x,z,h)=>h>.25&&h<1.1&&away(x,z,14)),qspot((x,z,h)=>h>.25&&h<1.1&&away(x,z,22)),qspot((x,z,h)=>h>.6&&h<3&&Math.hypot(x-C.x,z-C.z)<7&&Math.hypot(x-C.x,z-C.z)>2.5)].filter(Boolean);
    I.amber=qspot((x,z,h)=>h>.3&&h<1.3&&away(x,z,16));}
  if(I.biome==='snow')I.ice=qspot((x,z,h)=>h>3&&h<9&&away(x,z,15));
  if(I.biome==='lava'){I.obsidian=qspot((x,z,h)=>h>2&&h<9&&away(x,z,14));const l=I.lava[0];if(l){const a=Math.atan2(Y.z-l.z,Y.x-l.x);I.ember={x:l.x+Math.cos(a)*(l.r+.9),z:l.z+Math.sin(a)*(l.r+.9)};}}
  if(I.biome==='rock')I.dig=qspot((x,z,h)=>h>1.8&&h<8&&slopeAt(x,z)<.3&&away(x,z,18)&&Math.hypot(x-C.x,z-C.z)>10);
  // loose silver, and a spot for an islander to wander
  for(let k=0;k<5;k++){const p=landSpot(I,(x,z,h)=>h>1.2&&h<9&&away(x,z,11)&&Math.hypot(x-C.x,z-C.z)>9&&freeOfSolids(x,z,1));if(p){COINS.push({x:p.x,z:p.z});reserved.push({x:p.x,z:p.z,r:2.5});}}
  I.wc=landSpot(I,(x,z,h)=>h>1.2&&h<5&&Math.hypot(x-Y.x,z-Y.z)>5&&Math.hypot(x-Y.x,z-Y.z)<10&&freeOfSolids(x,z,1.5))||{x:Y.x,z:Y.z};
}

/* ---------------- longships ---------------- */''')
