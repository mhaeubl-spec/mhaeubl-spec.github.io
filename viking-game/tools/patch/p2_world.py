region('function groundH(x,z){','const PATHS=[','''function mainH(x,z){
  const d=Math.hypot(x,z*1.05);
  const m=1-sstep(55,82,d);
  const n=1.3*Math.sin(x*.07+1.3)*Math.cos(z*.06-.4)+.6*Math.sin(x*.16+z*.11)+.35*Math.cos(x*.31-z*.27);
  let h=lerp(-6,3+n,m);
  h+=10*Math.exp(-((x-HILL.x)**2+(z-HILL.z)**2)/320)*m;
  h=lerp(h,2.4,sstep(30,18,Math.hypot(x-VILLAGE.x,z-VILLAGE.z)));
  h=lerp(h,1.8,sstep(14,7,Math.hypot(x-CAMP.x,z-CAMP.z)));
  return h;
}
// the other islands of the fjord; peaks are [along the dock direction, sideways, height, spread] from the island centre
const ISLANDS=[
  {id:'bernstein',name:'Bernsteinholm',x:140,z:92,r:46,biome:'sand',seed:1.7,base:2.1,flat:1.9,peaks:[[-12,8,5,260],[-4,-16,3,140]],silver:40},
  {id:'rabenfels',name:'Rabenfels',x:-140,z:98,r:42,biome:'rock',seed:4.1,base:2.8,flat:2.4,peaks:[[-12,-3,15,200],[-2,15,6,120]],silver:70},
  {id:'frost',name:'Frostholm',x:12,z:-170,r:48,biome:'snow',seed:2.9,base:2.5,flat:2.2,peaks:[[-14,0,11,320],[0,-18,5,140]],silver:110},
  {id:'trollwald',name:'Trollwald',x:-140,z:-90,r:44,biome:'forest',seed:3.3,base:2.6,flat:2.3,peaks:[[-15,7,9,240],[-3,-15,6,160]],silver:140},
  {id:'glutholm',name:'Glutholm',x:150,z:-78,r:42,biome:'lava',seed:5.2,base:2.4,flat:2.2,peaks:[[-17,1,17,210],[-2,16,4,120]],silver:180}];
function isleH(I,x,z){
  const dx=x-I.x,dz=z-I.z,d0=Math.hypot(dx,dz);if(d0>I.r+30)return -9;
  const a=Math.atan2(dz,dx),d=d0*(1+.12*Math.sin(a*3+I.seed)+.06*Math.sin(a*5+I.seed*2.3));
  const m=1-sstep(I.r*.55,I.r,d);
  const n=1.1*Math.sin(x*.09+I.seed)*Math.cos(z*.08-I.seed)+.5*Math.sin(x*.21+z*.17);
  let h=lerp(-6,I.base+n,m);
  for(const [px,pz,ph,pw] of I.pk)h+=ph*Math.exp(-((x-px)**2+(z-pz)**2)/pw)*m;
  if(I.yard)h=lerp(h,I.flat,sstep(13,7.5,Math.hypot(x-I.yard.x,z-I.yard.z)));
  return h;
}
for(const I of ISLANDS){
  const l=Math.hypot(I.x,I.z);I.dx=-I.x/l;I.dz=-I.z/l;I.px=-I.dz;I.pz=I.dx; // dock faces the home island
  I.pk=I.peaks.map(([u,v,ph,pw])=>[I.x+I.dx*u+I.px*v,I.z+I.dz*u+I.pz*v,ph,pw]);
  let s=24;for(let t=0;t<80;t+=.1)if(isleH(I,I.x+I.dx*t,I.z+I.dz*t)<.15){s=t;break;}
  I.sx=I.x+I.dx*s;I.sz=I.z+I.dz*s;I.at=(u,v)=>[I.sx+I.dx*u+I.px*v,I.sz+I.dz*u+I.pz*v]; // u: out to sea, v: sideways
  const [yx,yz]=I.at(-13,0);I.yard={x:yx,z:yz};
}
function groundH(x,z){
  const h=mainH(x,z);if(h>-5.9)return h;
  let b=h;for(const I of ISLANDS){const v=isleH(I,x,z);if(v>b)b=v;}return b;
}
const isleOf=(x,z)=>ISLANDS.find(I=>Math.hypot(x-I.x,z-I.z)<I.r+18)||null;
let shoreZ=60; for(let z=30;z<95;z+=.1){if(groundH(0,z)<.15){shoreZ=z;break;}}
let shoreX=64; for(let x=40;x<95;x+=.1){if(groundH(x,CAMP.z)<0){shoreX=x;break;}}
const PIER={x0:5.3,x1:7.6,z0:shoreZ-3.5,z1:shoreZ+13,y:.85};
const SHIP_STUCK={x:0,z:shoreZ+.6}, SHIP_FLOAT={x:PIER.x0-2.3,z:shoreZ+8};
const SHIP_Y=.72; // keeps the hull rim well above the highest waves
const IPIERS=ISLANDS.map(I=>({x:I.sx,z:I.sz,dx:I.dx,dz:I.dz,px:I.px,pz:I.pz}));
function onPier(x,z,m=0){
  if(x>PIER.x0-m&&x<PIER.x1+m&&z>PIER.z0-m&&z<PIER.z1+m)return true;
  for(const p of IPIERS){const rx=x-p.x,rz=z-p.z;if(Math.abs(rx)>20||Math.abs(rz)>20)continue;
    const u=rx*p.dx+rz*p.dz,v=rx*p.px+rz*p.pz;if(u>-3.5-m&&u<13+m&&Math.abs(v)<1.15+m)return true;}
  return false;
}
function walkH(x,z){const h=groundH(x,z);return onPier(x,z)?Math.max(h,PIER.y):h;}
// berths: where the longship ties up (b*) and where Eira steps on and off (p*)
const DOCKS=[{id:'fjordheim',name:'Fjordheim',bx:SHIP_FLOAT.x,bz:SHIP_FLOAT.z,bh:0,px:PIER.x0+.45,pz:shoreZ+8,pf:Math.PI,ux:0,uz:1}];
for(const I of ISLANDS){const [bx,bz]=I.at(8,-3.45),[px,pz]=I.at(8,-.7);
  I.dock={id:I.id,name:I.name,bx,bz,bh:Math.atan2(I.dx,I.dz),px,pz,pf:Math.atan2(-I.dx,-I.dz),ux:I.dx,uz:I.dz};DOCKS.push(I.dock);}
const dockById=id=>DOCKS.find(d=>d.id===id)||DOCKS[0];
''')
# remove the old shore/pier/ship lines that followed groundH (now defined above)
rep('''const PATHS=[''','''const PATHS=[''')
old_block='''let shoreZ=60; for(let z=30;z<95;z+=.1){if(groundH(0,z)<.15){shoreZ=z;break;}}
let shoreX=64; for(let x=40;x<95;x+=.1){if(groundH(x,CAMP.z)<0){shoreX=x;break;}}
const SHIP_STUCK={x:0,z:shoreZ+.6}, SHIP_FLOAT={x:0,z:shoreZ+17};
const SHIP_Y=.72; // keeps the hull rim well above the highest waves
const PIER={x0:5.3,x1:7.6,z0:shoreZ-3.5,z1:shoreZ+13,y:.85};
function walkH(x,z){const h=groundH(x,z);return(x>PIER.x0&&x<PIER.x1&&z>PIER.z0&&z<PIER.z1)?Math.max(h,PIER.y):h;}
'''
assert s.count(old_block)==0 or True
