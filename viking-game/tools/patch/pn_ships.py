# Ships must not sit inside hills: measure the ground along the whole hull when placing the wrecks.
region("for(const I of ISLANDS){if(!I.wreck)continue;let best=null;","reserved.push({x:best.x,z:best.z,r:7});I.ship=best;}",r"""// beached wrecks: test many beach spots and headings, measure the ground under the whole hull,
// and rest the keel on the highest point so no hill pokes through the planks
function hullFit(x,z,h){let need=-9,hiBow=-9;const sh=Math.sin(h),ch=Math.cos(h);
  for(let u=-5.4;u<=5.41;u+=.6)for(let v=-1.6;v<=1.61;v+=.8){const k=1-(v/1.8)**2-(u/5.4)**2;if(k<0)continue;
    const g=groundH(x+sh*u+ch*v,z+ch*u-sh*v),depth=1.25*Math.sqrt(k)*.9;need=Math.max(need,g+depth);if(u>3.5)hiBow=Math.max(hiBow,g);}
  return {y:need-.35,bow:hiBow};}
for(const I of ISLANDS){if(!I.wreck)continue;let best=null;
  for(let k=0;k<4000;k++){const a=rnd()*6.28,r=I.r*(.55+rnd()*.6),x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);
    if(h<-1.4||h>.5||Math.hypot(x-I.yard.x,z-I.yard.z)<24||onPier(x,z,10)||Math.hypot(x-I.chest.x,z-I.chest.z)<13||!freeOfSolids(x,z,5))continue;
    const up0=Math.atan2(I.x-x,I.z-z);
    for(const dh of[0,.35,-.35,.7,-.7]){const hd=up0+dh,f=hullFit(x,z,hd);if(f.bow<.05||f.y>.75)continue;
      const sc=f.y+Math.abs(dh)*.3;if(!best||sc<best.sc)best={x,z,hd,y:Math.max(f.y,-.25),sc};}
    if(best&&best.sc<.25)break;}
  if(!best)continue;const ghost=I.wreck==='ghost',s=ghost?longship('#8a8d91','#5a5f66',['#3a3d42','#5a5f66'],'#7a7a78'):longship('#15151a','#a33a2a',['#15151a','#a33a2a'],'#6a5a50');
  const up=best.hd;s.position.set(best.x,best.y,best.z);s.rotation.set(ghost?-.05:-.04,up,ghost?.14:.1);
  for(const u of[-3.8,-1.3,1.3,3.8])addSolid(best.x+Math.sin(up)*u,best.z+Math.cos(up)*u,1.6);reserved.push({x:best.x,z:best.z,r:7});I.ship=best;I.shipObj=s;}""",keep_b=False)
rep("window.__fj={NEU,","window.__fj={raiderShip,gH:groundH,NEU,")
