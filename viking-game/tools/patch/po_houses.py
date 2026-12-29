# v15: walk-in longhouses. Open door, walls as colliders, a wooden floor, furniture,
# one or two chests with silver or gear, and a roof that turns see-through while Eira is inside.
rep("function walkH(x,z){const h=groundH(x,z);return onPier(x,z)?Math.max(h,PIER.y):h;}",
"""const HOUSES=[],HCHESTS=[],walls=[];
// floor height inside a house (and on its door step), or null outside
function houseFloor(x,z){for(const h of HOUSES){const dx=x-h.x,dz=z-h.z;if(dx*dx+dz*dz>h.br2)continue;const lx=h.c*dx-h.s*dz,lz=h.s*dx+h.c*dz;
    if(Math.abs(lx)<h.len/2+.3&&Math.abs(lz)<h.wid/2+.3)return h.fy;
    if(Math.abs(lx)<.95&&lz>0&&lz<h.wid/2+1.15)return Math.max(groundH(x,z),h.fy-.18);}
  return null;}
function houseAt(x,z,m=0){for(const h of HOUSES){const dx=x-h.x,dz=z-h.z;if(dx*dx+dz*dz>h.br2)continue;const lx=h.c*dx-h.s*dz,lz=h.s*dx+h.c*dz;
    if(Math.abs(lx)<h.len/2+m&&Math.abs(lz)<h.wid/2+m)return h;}return null;}
function walkH(x,z){const h=groundH(x,z),f=houseFloor(x,z);if(f!==null)return f;return onPier(x,z)?Math.max(h,PIER.y):h;}""")
# walls are capsules; the old circles around each house only keep other scenery from being placed there
rep("""function collide(p,r){
  for(const s of solids){""","""function addWall(ax,az,bx,bz,w){const dx=bx-ax,dz=bz-az,l2=dx*dx+dz*dz,cx=(ax+bx)/2,cz=(az+bz)/2,R=Math.sqrt(l2)/2+w+1.5;walls.push({ax,az,dx,dz,l2,w,cx,cz,R2:R*R});}
function collide(p,r){
  for(const w of walls){const ex=p.x-w.cx,ez=p.z-w.cz;if(ex*ex+ez*ez>w.R2)continue;
    const t=Math.max(0,Math.min(1,((p.x-w.ax)*w.dx+(p.z-w.az)*w.dz)/w.l2)),qx=w.ax+w.dx*t,qz=w.az+w.dz*t,dx=p.x-qx,dz=p.z-qz,d2=dx*dx+dz*dz,rr=r+w.w;
    if(d2<rr*rr&&d2>1e-8){const d=Math.sqrt(d2),k=(rr-d)/d;p.x+=dx*k;p.z+=dz*k;}}
  for(const s of solids){if(s.tag==='house')continue;""")

# roof shader: fragments of the roof above the walls of the house Eira stands in are dithered away
rep("// a faded copy of a material, for merged scenery (fades per vertex)",
"""const roofU={a:{value:new T.Vector4()},b:{value:new T.Vector4()}},roofMats={};
function roofMat(m){if(roofMats[m.uuid])return roofMats[m.uuid];const f=m.clone();f.customProgramCacheKey=()=>'roof';
  f.onBeforeCompile=sh=>{sh.uniforms.uRfA=roofU.a;sh.uniforms.uRfB=roofU.b;
    sh.vertexShader='varying vec3 vRfW;\\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\nvRfW=(modelMatrix*vec4(transformed,1.0)).xyz;');
    sh.fragmentShader='uniform vec4 uRfA;uniform vec4 uRfB;varying vec3 vRfW;\\n'+sh.fragmentShader.replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
{if(uRfB.w>.01){vec2 d=vRfW.xz-uRfA.xy;float lx=uRfA.z*d.x-uRfA.w*d.y,lz=uRfA.w*d.x+uRfA.z*d.y;
 if(abs(lx)<uRfB.x&&abs(lz)<uRfB.y&&vRfW.y>uRfB.z){ivec2 q=ivec2(mod(gl_FragCoord.xy,4.0));
  const float bm[16]=float[16](0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.);
  if((bm[q.x+q.y*4]+.5)/16.>1.0-uRfB.w*.95)discard;}}}`);};
  f.userData.roof=true;return roofMats[m.uuid]=f;}
// shadow pass for roofs: the roof of the house Eira stands in casts no shadow into the room
function roofDepth(){const roofDepthMat=new T.MeshDepthMaterial({depthPacking:T.RGBADepthPacking});
roofDepthMat.onBeforeCompile=sh=>{sh.uniforms.uRfA=roofU.a;sh.uniforms.uRfB=roofU.b;
  sh.vertexShader='varying vec3 vRfW;\\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\nvRfW=(modelMatrix*vec4(transformed,1.0)).xyz;');
  sh.fragmentShader='uniform vec4 uRfA;uniform vec4 uRfB;varying vec3 vRfW;\\n'+sh.fragmentShader.replace('#include <clipping_planes_fragment>',`#include <clipping_planes_fragment>
{if(uRfB.w>.5){vec2 d=vRfW.xz-uRfA.xy;float lx=uRfA.z*d.x-uRfA.w*d.y,lz=uRfA.w*d.x+uRfA.z*d.y;if(abs(lx)<uRfB.x&&abs(lz)<uRfB.y&&vRfW.y>uRfB.z)discard;}}`);};return roofDepthMat;}
// textured and plain roof parts need separate shadow materials: one shared material would switch shader variants within the shadow pass
const roofDepthTex=roofDepth(),roofDepthPlain=roofDepth();
// a faded copy of a material, for merged scenery (fades per vertex)""")

region("function longhouse(x,z,len,wid,hgt,rot,opt={}){","  return g;\n}\n",r"""function longhouse(x,z,len,wid,hgt,rot,opt={}){
  const g=new T.Group(),H=hgt+.3,open=!opt.closed,c=Math.cos(rot),s=Math.sin(rot),Lw=(lx,lz)=>[x+c*lx+s*lz,z-s*lx+c*lz];
  // the floor sits above the highest ground inside, so no hill pokes through it; the stone base reaches down to the ground
  let yb=groundH(x,z);if(open){for(let u=-len/2-.3;u<=len/2+.31;u+=.5)for(let v=-wid/2-.3;v<=wid/2+.31;v+=.5){const [wx,wz]=Lw(u,v);yb=Math.max(yb,groundH(wx,wz)-.3);}}
  const WT=.2,wallM=TM(texRep('planks',len/2.6,hgt/2.6)),fz=wid/2,DW=.86;
  g.add(mesh(new T.BoxGeometry(len+.6,open?2.2:.5,wid+.6),TM(texRep('stone',(len+.6)/2.5,.35)),0,open?-.77:.08,0));
  if(!open)g.add(mesh(new T.BoxGeometry(len,hgt,wid),wallM,0,hgt/2+.3,0));
  else{
    const wy=hgt/2+.3;
    g.add(mesh(new T.BoxGeometry(len,hgt,WT),wallM,0,wy,-fz+WT/2));
    for(const sx of[-1,1])g.add(mesh(new T.BoxGeometry(WT,hgt,wid),wallM,sx*(len/2-WT/2),wy,0));
    const seg=len/2-DW;for(const sx of[-1,1])g.add(mesh(new T.BoxGeometry(seg,hgt,WT),wallM,sx*(DW+seg/2),wy,fz-WT/2));
    if(H>2.65)g.add(mesh(new T.BoxGeometry(DW*2,H-2.6,WT),wallM,0,(H+2.6)/2,fz-WT/2));
    // stone step in front of the door
    g.add(mesh(new T.BoxGeometry(1.8,1.6,.85),TM(texRep('stone',.8,.5)),0,-.62,fz+.72));
  }
  for(const sx of[-1,1])for(const sz of[-1,1])g.add(mesh(new T.CylinderGeometry(.17,.2,hgt+.2,8),WOOD,sx*len/2,hgt/2+.3,sz*wid/2));
  for(const sz of[-1,1])g.add(mesh(new T.BoxGeometry(len+.5,.22,.22),WOOD,0,H,sz*(wid/2+.06)));
  // roof: its own materials, so it can turn see-through
  const RM=m=>open?roofMat(m):m,rW=RM(M(WOOD)),rW2=RM(M(WOOD2)),rB=RM(M('#e9e0c9'));
  const r=(wid+1.8)/Math.sqrt(3),rg=new T.CylinderGeometry(r,r,len+1.5,3,1);rg.rotateZ(Math.PI/2);rg.rotateX(-Math.PI/2);
  const ry=H+r/2-.2,apex=ry+r;g.add(mesh(rg,RM(TM(texRep('thatch',3,(len+1.5)/3))),0,ry,0));
  g.add(mesh(new T.CylinderGeometry(.14,.14,len+1.8,6),rW,0,apex-.05,0).rotateZ(Math.PI/2));
  for(const sx of[-1,1]){
    for(const sr of[-1,1]){const b=mesh(new T.BoxGeometry(.16,2.2,.22),rW2,sx*(len/2+.78),apex-.2,sr*.38);b.rotation.x=sr*.6;g.add(b);}
    for(const sr of[-1,1]){const hd=new T.Group();hd.position.set(sx*(len/2+.78),apex+.62,sr*1.02);hd.rotation.x=sr*.6;
      hd.add(mesh(new T.BoxGeometry(.18,.22,.42),rW2,0,0,sr*.12),mesh(new T.ConeGeometry(.05,.18,4),rB,0,.15,sr*.05));g.add(hd);}
  }
  if(!open){g.add(mesh(new T.BoxGeometry(1.5,2.3,.12),TM(texRep('planks',.6,1)),0,1.45,fz+.04));for(const y of[.9,1.9])g.add(mesh(new T.BoxGeometry(1.4,.08,.05),IRON,0,y,fz+.11));}
  else{const hinge=new T.Group();hinge.position.set(-DW+.06,0,fz-.1);hinge.rotation.y=1.75;g.add(hinge);
    hinge.add(mesh(new T.BoxGeometry(1.6,2.25,.09),TM(texRep('planks',.6,1)),.8,1.45,0));for(const y of[.9,1.9])hinge.add(mesh(new T.BoxGeometry(1.5,.08,.13),IRON,.8,y,0));}
  const fp=open?DW+.12:.85;
  for(const sd of[-1,1])g.add(mesh(new T.BoxGeometry(.18,2.6,.2),WOOD,sd*fp,1.6,fz+.1));
  g.add(mesh(new T.BoxGeometry(fp*2+.3,.2,.22),WOOD,0,2.85,fz+.1));
  for(const sd of[-1,1]){const wx=sd*len*.33;g.add(mesh(new T.BoxGeometry(.8,.55,.06),'#1e140c',wx,2,fz+.03),mesh(new T.BoxGeometry(.4,.6,.05),WOOD2,wx-.62,2,fz+.06),mesh(new T.BoxGeometry(.4,.6,.05),WOOD2,wx+.62,2,fz+.06));}
  const shieldC=['#b3412e','#e0b13a','#2f6a9b','#e9e0c9'];
  for(let i=0;i<4;i++){const sx=(i<2?-1:1)*(1.8+(i%2)*1.35);if(Math.abs(Math.abs(sx)-len*.33)<.6||Math.abs(sx)>len/2-.3)continue;
    const s1=mesh(new T.CylinderGeometry(.42,.42,.06,16),shieldC[(i+(opt.seed||0))%4],sx,1.55,fz+.06);s1.rotation.x=Math.PI/2;g.add(s1);
    const s2=mesh(new T.CylinderGeometry(.421,.421,.065,16,1,false,0,Math.PI),shieldC[(i+1+(opt.seed||0))%4],sx,1.55,fz+.065);s2.rotation.x=Math.PI/2;g.add(s2);
    g.add(mesh(new T.SphereGeometry(.1,8,6),S('#c8c8c8'),sx,1.55,fz+.11));}
  const fur=open?furnish(g,len,wid,(opt.seed||0)+HOUSES.length*7,len>=9):null;
  put(g,x,z,rot);g.position.y=yb;
  const n=Math.max(1,Math.ceil(len/wid)),rr=wid/2+.35;
  for(let i=0;i<n;i++){const lx=(n===1?0:-len/2+rr+(len-2*rr)*i/(n-1));addSolid(x+c*lx,z-s*lx,rr,open?'house':undefined);}
  emitters.push({k:'chimney',x:x+c*len*.22,y:yb+apex+.3,z:z-s*len*.22,a:rnd()});
  if(opt.wood!==false){const lx=len/2+1.1,lz=-wid*.15;firewood(x+c*lx+s*lz,z-s*lx+c*lz,rot+Math.PI/2);}
  if(open){
    const h={x,z,c,s,len,wid,hgt,yb,fy:yb+.36,br2:(Math.hypot(len,wid)/2+2.5)**2,chests:[]};HOUSES.push(h);g.userData.house=h;
    const W=(a,b,cc,d)=>{const [ax,az]=Lw(a,b),[bx,bz]=Lw(cc,d);addWall(ax,az,bx,bz,.12);};
    const iw=WT/2;W(-len/2,-fz+iw,len/2,-fz+iw);W(-len/2+iw,-fz,-len/2+iw,fz);W(len/2-iw,-fz,len/2-iw,fz);
    W(-len/2,fz-iw,-DW-.02,fz-iw);W(DW+.02,fz-iw,len/2,fz-iw);
    for(const [u,v,rad] of fur.solids){const [wx,wz]=Lw(u,v);addSolid(wx,wz,rad);}
    {const [wx,wz]=Lw(fur.fire[0],fur.fire[1]),y=h.fy+.02,fl=new T.Group();fl.position.set(wx,y,wz);scene.add(fl);
      const f1=new T.Mesh(new T.ConeGeometry(.24,.62,7),new T.MeshBasicMaterial({color:'#ff6a1a'}));f1.position.y=.32;
      const f2=new T.Mesh(new T.ConeGeometry(.14,.42,6),new T.MeshBasicMaterial({color:'#ffc23a'}));f2.position.y=.24;
      const gl=new T.Sprite(glowMat('#ff8a2a'));gl.scale.set(2.2,2.2,1);gl.position.y=.4;fl.add(f1,f2,gl);
      fires.push({f1,f2,L:null,base:1,ph:rnd()*6,gl});emitters.push({k:'fire',x:wx,y:y+.5,z:wz,a:0,s:.35});}
    for(const [u,v,cr] of fur.chests){const [wx,wz]=Lw(u,v),ch=chestModel(wx,wz,rot+cr);solids.pop();addSolid(wx,wz,.5);ch.g.position.y=h.fy;
      const hc={id:HCHESTS.length,g:ch.g,lid:ch.lid,open:false,big:len>=9,house:h};HCHESTS.push(hc);h.chests.push(hc);}
  }
  return g;
}
// furniture inside a walk-in longhouse (local coordinates; the door is at +z)
function furnish(g,len,wid,seed,big){
  const r=mulberry32(seed*97+5),F=.36,L2=len/2,W2=wid/2,o={solids:[],chests:[]},A=m=>{g.add(m);return m;},pk=a=>a[Math.floor(r()*a.length)];
  A(mesh(new T.BoxGeometry(len-.3,.05,wid-.3),TM(texRep('planks',len/1.6,wid/1.6),'#e6cda6'),0,F-.02,0));
  // hearth in the middle of the room
  const hl=big?1.6:1.05,hw=big?.8:.62,hz=-.15;
  for(let i=0;i<14;i++){const a=i/14*6.28;A(mesh(jitter(new T.IcosahedronGeometry(.16,0),.05,seed+i),'#77736c',Math.cos(a)*hl*.56,F+.07,hz+Math.sin(a)*hw*.56));}
  A(mesh(new T.BoxGeometry(hl*.9,.03,hw*.9),'#2b221c',0,F+.01,hz));
  for(const ry of[.4,-.5,1.3]){const l=mesh(new T.CylinderGeometry(.07,.07,.7,6),'#3a2414',0,F+.08,hz);l.rotation.z=Math.PI/2;l.rotation.y=ry;A(l);}
  o.fire=[0,hz];o.solids.push([0,hz,big?.7:.5]);
  if(big)for(const sx of[-1,1]){A(mesh(new T.CylinderGeometry(.04,.04,1.5,5),IRON,sx*.55,F+.75,hz));}
  if(big){const bar=mesh(new T.CylinderGeometry(.03,.03,1.2,5),IRON,0,F+1.48,hz);bar.rotation.z=Math.PI/2;A(bar);
    A(mesh(new T.SphereGeometry(.26,10,8,0,6.29,0,1.9),'#2a2a2c',0,F+1.05,hz));}
  // bed with fur, blanket and pillow against the back wall
  const bed=(bx,bz,flip)=>{A(mesh(new T.BoxGeometry(2.1,.36,1.05),WOOD2,bx,F+.18,bz));A(mesh(new T.BoxGeometry(1.95,.1,.92),pk(['#8a7458','#d9cdb8','#5a4a3a']),bx,F+.41,bz));
    A(mesh(new T.BoxGeometry(.45,.12,.62),'#e9e0c9',bx-flip*.72,F+.52,bz));A(mesh(new T.BoxGeometry(1,.07,.97),pk(['#8c2f25','#2f6a9b','#5c7a3a','#c9762a']),bx+flip*.42,F+.49,bz));
    A(mesh(new T.BoxGeometry(.1,.75,1.05),WOOD,bx-flip*1.05,F+.37,bz));o.solids.push([bx-.5,bz,.5],[bx+.5,bz,.5]);};
  bed(-L2+1.3,-W2+.72,1);
  if(big)bed(L2-3.05,-W2+.72,-1);
  // table with stools, bowl, mug and bread
  const tx=L2-1.55,tz=.35;
  A(mesh(new T.BoxGeometry(1.3,.08,.75),WOOD2,tx,F+.74,tz));
  for(const a of[-1,1])for(const b of[-1,1])A(mesh(new T.BoxGeometry(.08,.7,.08),WOOD,tx+a*.55,F+.37,tz+b*.28));
  for(const b of[-1,1])A(mesh(new T.CylinderGeometry(.19,.21,.45,8),WOOD2,tx+b*.2,F+.22,tz+b*.68));
  A(mesh(new T.CylinderGeometry(.17,.1,.08,10),'#8a6a42',tx-.3,F+.82,tz));A(mesh(new T.SphereGeometry(.12,8,6),'#c9904a',tx-.3,F+.88,tz)).scale.set(1.3,.7,1);
  A(mesh(new T.CylinderGeometry(.07,.06,.17,8),'#6b4a2c',tx+.25,F+.87,tz+.15));A(mesh(new T.CylinderGeometry(.09,.12,.3,8),'#a08a6a',tx+.4,F+.93,tz-.18));
  o.solids.push([tx,tz,.7]);
  // barrels by the door, a shelf with pots and a shield on the back wall
  for(const [u,v] of big?[[L2-.5,W2-.5],[L2-1.2,W2-.48]]:[[L2-.5,W2-.5]]){A(mesh(new T.CylinderGeometry(.3,.3,.78,10),'#7a5232',u,F+.39,v));for(const y of[.14,.64])A(mesh(new T.CylinderGeometry(.315,.315,.05,10),IRON,u,F+y,v));o.solids.push([u,v,.38]);}
  A(mesh(new T.BoxGeometry(.3,.06,1.3),WOOD2,L2-.36,F+1.45,-.45));
  for(let i=0;i<3;i++)A(mesh(new T.CylinderGeometry(.1,.08,.22,8),pk(['#a0522d','#8a7a6a','#c9a36a','#5a6a7a']),L2-.36,F+1.59,-.9+i*.45));
  {const sh=mesh(new T.CylinderGeometry(.38,.38,.06,16),pk(['#b3412e','#e0b13a','#2f6a9b']),.9,F+1.55,-W2+.25);sh.rotation.x=Math.PI/2;A(sh);A(mesh(new T.SphereGeometry(.09,8,6),'#c8c8c8',.9,F+1.55,-W2+.3));}
  // big halls: benches along both sides of the hearth
  if(len>=14)for(const sz of[-1,1])for(const [a,b] of[[-L2+2.7,-1.4],[1.4,L2-2.9]]){const l=b-a,cx=(a+b)/2,bz=hz+sz*1.5;A(mesh(new T.BoxGeometry(l,.12,.42),WOOD2,cx,F+.42,bz));
    for(const e of[-1,1])A(mesh(new T.BoxGeometry(.1,.4,.36),WOOD,cx+e*(l/2-.15),F+.2,bz));for(let q=a+.3;q<b;q+=.7)o.solids.push([q,bz,.28]);}
  // chests: one in the back corner, a second one in big houses (and sometimes in small ones)
  o.chests.push([L2-.85,-W2+.58,0]);
  if(big||r()<.45)o.chests.push([-L2+.62,W2-.92,Math.PI/2]);
  return o;
}
""",keep_b=False)
rep("I.hall=longhouse(hx0[0],hx0[1],11,6,3.2,hrot,{seed:31,wood:false});","I.hall=longhouse(hx0[0],hx0[1],11,6,3.2,hrot,{seed:31,wood:false,closed:true});")

# chests become interactable once the static NPC helpers exist
rep("for(const c of CHESTS){const p=c.g.position;addStatic({","""for(const c of HCHESTS){const p=c.g.position;addStatic({key:'hchest_'+c.id,name:'Truhe',pos:new T.Vector3(p.x,p.y,p.z),yOff:1.2,talkR:1.9,lr:5,ptxt:'Truhe öffnen',off:()=>c.open,act(){openHouseChest(c);}});}
for(const c of CHESTS){const p=c.g.position;addStatic({""")
rep("function openChest(c){","""function openHouseChest(c){if(c.open)return;c.open=true;Q.house=Q.house||[];if(!Q.house.includes(c.id))Q.house.push(c.id);
  const r=mulberry32(7001+c.id*131),p=c.g.position;let item=null;
  if(r()<.42){const pool=Object.keys(ITEMS).filter(id=>ITEMS[id].price>=10&&ITEMS[id].price<=(c.big?110:75)&&!owns(id)&&Object.values(TRADERS).some(t=>t.wares.includes(id)));
    if(pool.length)item=pool[Math.floor(r()*pool.length)];}
  sfx('level');
  if(item){giveItem(item);fxSparkle(p.x,p.y+.8,p.z,40,'#9fd8ff',2.5);floatText(p.x,p.y+1.4,p.z,ITEMS[item].name,'big');
    toast('Truhe geöffnet!','Darin liegt: '+ITEMS[item].name+'. Eira steckt es ein. Unter „Ausrüstung“ kann sie es anlegen.');}
  else{const sv=(c.big?18:8)+Math.floor(r()*(c.big?40:26));P.coins+=sv;sfx('coin');fxSparkle(p.x,p.y+.8,p.z,40,COL.coin,2.5);floatText(p.x,p.y+1.4,p.z,'+'+sv+' Silber','big');
    toast('Truhe geöffnet!',sv+' Silber lagen unter alten Decken versteckt.');}
  save();}
function openChest(c){""")
rep("neu:{s:0,got:[]}","neu:{s:0,got:[]},house:[]",2)
rep("for(const c of CHESTS)if(Q.sea.c.includes(c.id)){c.open=true;c.lid.rotation.x=-1.9;}",
    "for(const c of CHESTS)if(Q.sea.c.includes(c.id)){c.open=true;c.lid.rotation.x=-1.9;}\n  Q.house=Q.house||[];for(const c of HCHESTS)if(Q.house.includes(c.id)){c.open=true;c.lid.rotation.x=-1.9;}")
rep("for(const c of CHESTS){c.open=false;c.lid.rotation.x=0;}","for(const c of CHESTS){c.open=false;c.lid.rotation.x=0;}for(const c of HCHESTS){c.open=false;c.lid.rotation.x=0;}")
rep("for(const c of CHESTS)if(c.open&&c.lid.rotation.x>-1.9)c.lid.rotation.x=Math.max(-1.9,c.lid.rotation.x-dt*3);",
    "for(const c of CHESTS)if(c.open&&c.lid.rotation.x>-1.9)c.lid.rotation.x=Math.max(-1.9,c.lid.rotation.x-dt*3);\n    for(const c of HCHESTS)if(c.open&&c.lid.rotation.x>-1.9)c.lid.rotation.x=Math.max(-1.9,c.lid.rotation.x-dt*3);")
rep("show=!off&&mode!=='title'&&!SAIL.on&&(dp<15||(m&&dp<45));","show=!off&&mode!=='title'&&!SAIL.on&&(dp<(n.lr||15)||(m&&dp<45));")

# camera: inside a house it looks down from above, and the roof fades
rep("""function updateCamera(dt){
  const sail=SAIL.on,tx=sail?ship.position.x:P.pos.x,ty=sail?2.6:P.pos.y+1.3,tz=sail?ship.position.z:P.pos.z,dist=sail?cam.sd:cam.dist;""",
"""const HIN={h:null,k:0};
function updateCamera(dt){
  const hin=SAIL.on||ROW.on||mode==='title'?null:houseAt(P.pos.x,P.pos.z,.05);
  if(hin&&hin!==HIN.h)HIN.k=HIN.h?0:HIN.k;if(hin)HIN.h=hin;HIN.k=clamp(HIN.k+(hin?dt*3.5:-dt*3.5),0,1);
  if(HIN.h){const h=HIN.h;roofU.a.value.set(h.x,h.z,h.c,h.s);roofU.b.value.set(h.len/2+1.15,h.wid/2+1.25,h.yb+h.hgt+.02,HIN.k);if(!HIN.k&&!hin)HIN.h=null;}else roofU.b.value.w=0;
  const ik=SAIL.on?0:HIN.k*HIN.k*(3-2*HIN.k);
  const sail=SAIL.on,tx=sail?ship.position.x:P.pos.x,ty=sail?2.6:P.pos.y+1.3,tz=sail?ship.position.z:P.pos.z,dist0=sail?cam.sd:cam.dist,dist=dist0+(Math.min(dist0,8.5)-dist0)*ik,pitch=cam.pitch+(Math.max(cam.pitch,1.05)-cam.pitch)*ik;""")
rep("""  const cp=Math.cos(cam.pitch),hx=tx+Math.sin(cam.yaw)*cp*dist,hz=tz+Math.cos(cam.yaw)*cp*dist;
  let hy=ty+Math.sin(cam.pitch)*dist;""","""  const cp=Math.cos(pitch),hx=tx+Math.sin(cam.yaw)*cp*dist,hz=tz+Math.cos(cam.yaw)*cp*dist;
  let hy=ty+Math.sin(pitch)*dist;""")
rep("window.__fj={raiderShip,","window.__fj={HOUSES,HCHESTS,HIN,roofU,moveEntity,walkH,houseAt,raiderShip,")
rep("bake(stat,scene);","bake(stat,scene);scene.traverse(o=>{if(o.isMesh&&o.material&&o.material.userData&&o.material.userData.roof)o.customDepthMaterial=o.material.map?roofDepthTex:roofDepthPlain;});")
# Bjarke used to stand right in front of his hall's door; he now stands beside it
rep("addNPC('chief','Häuptling Bjarke',0,.8,","addNPC('chief','Häuptling Bjarke',2.4,.5,")
# wandering villagers can walk into houses too, so they stand on the floor
rep("      else animHuman(h,0,0);\n      n.pos.y=groundH(n.pos.x,n.pos.z);","      else animHuman(h,0,0);\n      n.pos.y=walkH(n.pos.x,n.pos.z);")
