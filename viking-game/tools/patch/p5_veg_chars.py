rep('''  const cv=(p,c)=>c.setHSL(0,0,.85+rnd()*.3);
  instanced(pine.geometry(),swayMat(2.4,.035),pines,true,cv);
  instanced(birch.geometry(),swayMat(3,.04),birches,true,cv);
  instanced(bush.geometry(),swayMat(0,.06),bushes,true,cv);''','''  const cv=(p,c)=>c.setHSL(0,0,.85+rnd()*.3);
  const geoPine=pine.geometry(),geoBirch=birch.geometry(),geoBush=bush.geometry(),mPine=swayMat(2.4,.035),mBirch=swayMat(3,.04),mBush=swayMat(0,.06);
  instanced(geoPine,mPine,pines,true,cv);
  instanced(geoBirch,mBirch,birches,true,cv);
  instanced(geoBush,mBush,bushes,true,cv);''')
rep('''  instanced(fern.geometry(),swayMat(0,.18),fs,false);
}''','''  instanced(fern.geometry(),swayMat(0,.18),fs,false);
  // the other islands get their own instanced meshes, so a whole island is culled when out of view
  const snowPine=new Parts().add(new T.CylinderGeometry(.18,.32,2.4,7),'#5a3d24',0,1.2,0);
  [[1.85,2.6,2.6,'#2f5a2c'],[1.5,2.3,3.7,'#36662f'],[1.1,2,4.7,'#3d7034'],[.65,1.5,5.6,'#457a39']].forEach(([r,h,y,c])=>snowPine.add(new T.ConeGeometry(r,h,9),c,0,y,0).add(new T.ConeGeometry(r*.78,h*.5,9),'#f4f8fb',0,y+h*.3,0));
  const geoSnow=snowPine.geometry(),mTuft=swayMat(0,.35);
  const VEG={sand:{pine:[.03,8],birch:[.1,24],bush:[.4,70],tuft:700,rock:28},rock:{pine:[.25,45],birch:[.04,8],bush:[.25,45],tuft:500,rock:70},snow:{pine:[.42,85],birch:[0,0],bush:[0,0],tuft:0,rock:40},
    forest:{pine:[.55,125],birch:[.08,16],bush:[.4,70],tuft:600,rock:55},lava:{pine:[.07,14],birch:[0,0],bush:[.14,22],tuft:140,rock:90}};
  for(const I of ISLANDS){const k=VEG[I.biome],pl=[],bl=[],ul=[],rl=[[],[],[]],tl=[],snow=I.biome==='snow';
    for(let tries=0;tries<3500;tries++){const a=rnd()*6.28,r=Math.sqrt(rnd())*(I.r+4),x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);
      if(h<1.25||h>15||!isFree(x,z))continue;
      if(pl.length<k.pine[1]&&rnd()<k.pine[0]){const s=.8+rnd()*.7;if(!freeOfSolids(x,z,.5*s))continue;pl.push({x,y:h-.1,z,ry:rnd()*6,s,sy:s*(.9+rnd()*.35)});addSolid(x,z,.42*s);continue;}
      if(bl.length<k.birch[1]&&rnd()<k.birch[0]){const s=.8+rnd()*.5;if(!freeOfSolids(x,z,.4))continue;bl.push({x,y:h-.1,z,ry:rnd()*6,s});addSolid(x,z,.3*s);continue;}
      if(ul.length<k.bush[1]&&rnd()<k.bush[0]){const s=.6+rnd()*.8;if(!freeOfSolids(x,z,.3))continue;ul.push({x,y:h-.05,z,ry:rnd()*6,s});}}
    for(let tries=0;tries<4000&&rl[0].length+rl[1].length+rl[2].length<k.rock;tries++){const a=rnd()*6.28,r=I.r*.35+Math.sqrt(rnd())*I.r*.8,x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);
      const coast=h>-.8&&h<.9,inland=h>1&&h<16&&rnd()<.3;if(!coast&&!inland)continue;if(!isFree(x,z)||!freeOfSolids(x,z,1.5))continue;
      const s=coast?.6+rnd()*1.4:.5+rnd()*1.1;rl[tries%3].push({x,y:h+s*.15,z,rx:rnd()*3,ry:rnd()*3,rz:rnd()*3,s,sx:s*1.25,sy:s*.75,sz:s});addSolid(x,z,s*1.05);}
    const nt=Math.round(k.tuft*(LITE?.6:1));
    for(let tries=0;tries<nt*8&&tl.length<nt;tries++){const a=rnd()*6.28,r=Math.sqrt(rnd())*I.r,x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);
      if(h<1.15||h>11||pathDist(x,z)<1.6||Math.hypot(x-I.yard.x,z-I.yard.z)<9||!freeOfSolids(x,z,.15))continue;tl.push({x,y:h-.03,z,ry:rnd()*6,s:.6+rnd()*.5});}
    const burnt=I.biome==='lava',tv=burnt?(p,c)=>c.setHSL(.05,.15,.22+rnd()*.12):I.biome==='forest'?(p,c)=>c.setHSL(0,0,.62+rnd()*.2):cv;
    if(pl.length)instanced(snow?geoSnow:geoPine,mPine,pl,true,tv);
    if(bl.length)instanced(geoBirch,mBirch,bl,true,cv);
    if(ul.length)instanced(geoBush,mBush,ul,true,(p,c)=>burnt?c.setHSL(.07,.25,.3+rnd()*.1):I.biome==='sand'?c.setHSL(.16,.35,.72+rnd()*.2):c.setHSL(0,0,.75+rnd()*.25));
    rockGeos.forEach((g,i)=>{if(rl[i].length)instanced(g,M('#8f8b82'),rl[i],true,(p,c)=>snow?c.setHSL(.58,.1,.62+rnd()*.2):burnt?c.setHSL(.03,.08,.17+rnd()*.08):I.biome==='forest'?c.setHSL(.22,.14,.36+rnd()*.12):I.biome==='rock'?c.setHSL(.08,.03,.32+rnd()*.15):c.setHSL(.1,.06,.5+rnd()*.2));});
    if(tl.length)instanced(gg,mTuft,tl,false,(p,c)=>burnt?c.setHSL(.09,.3,.33+rnd()*.1):I.biome==='sand'?c.setHSL(.13+rnd()*.04,.4+rnd()*.2,.6+rnd()*.2):c.setHSL(.22+rnd()*.05,.25+rnd()*.2,.45+rnd()*.2));
  }
}''')
# ravens over Rabenfels
rep('''    g.scale.setScalar(1.4);scene.add(g);gulls.push(g);}''','''    g.scale.setScalar(1.4);scene.add(g);gulls.push(g);}
  {const I=ISLANDS.find(I=>I.biome==='rock'),pk=I.pk[0];
   for(let i=0;i<4;i++){const g=new T.Group();
    g.add(new Parts().add(new T.SphereGeometry(.18,10,8),'#1f1f24',0,0,0,0,0,0,1,.8,2.2).add(new T.SphereGeometry(.12,8,6),'#1f1f24',0,.08,.4).add(new T.ConeGeometry(.04,.16,5),'#3a3a3a',0,.06,.56,Math.PI/2).add(new T.ConeGeometry(.12,.3,5),'#151518',0,0,-.46,-Math.PI/2).mesh(gm,false));
    const wings=[-1,1].map(s=>{const p=new T.Group();p.add(new Parts().add(new T.BoxGeometry(.7,.03,.32),'#1c1c22',s*.35,0,0).add(new T.BoxGeometry(.45,.031,.25),'#121216',s*.92,0,-.02).mesh(gm,false));g.add(p);return p;});
    g.userData={cx:pk[0],cz:pk[1],r:6+rnd()*8,h:24+rnd()*8,sp:(.3+rnd()*.25)*(rnd()<.5?-1:1),a:rnd()*6.28,ph:rnd()*6,wings};
    g.scale.setScalar(1.3);scene.add(g);gulls.push(g);}}''')
# weapons with colour options, spears
region('function weapon(kind,mat){','  }else if(kind===\'hammer\'){','''function weapon(kind,mat,c){
  c=c||{};const g=new T.Group();g.position.set(0,-.64,.02);const q=new Parts();
  if(kind==='sword'||kind==='iron'){const bl=c.blade||(kind==='iron'?'#dfe5ea':'#b88a52'),fu=c.fuller||(kind==='iron'?'#9aa3aa':'#9a7044'),gd=c.guard||'#c9a33f',L=c.len||1;
    q.add(new T.CylinderGeometry(.032,.032,.2,8),c.grip||'#4a2c15',0,0,.03,Math.PI/2).add(new T.SphereGeometry(.05,8,6),gd,0,0,-.09)
     .add(new T.BoxGeometry(.3,.05,.06),gd,0,0,.15).add(new T.BoxGeometry(.08,.024,.72*L),bl,0,0,.17+.36*L)
     .add(new T.BoxGeometry(.02,.03,.6*L),fu,0,0,.2+.3*L).add(new T.ConeGeometry(.057,.14,4),bl,0,0,.24+.72*L,Math.PI/2,0,0,1,1,.35);
  }else if(kind==='axe'){const sk=c.socket||'#7f878d';
    q.add(new T.CylinderGeometry(.032,.038,1.05,7),c.haft||'#5b3b1f',0,0,.34,Math.PI/2).add(new T.BoxGeometry(.05,.22,.16),sk,0,.08,.78)
     .add(new T.CylinderGeometry(.2,.2,.05,12,1,false,0,Math.PI),c.head||'#a9b0b6',0,.2,.78,0,0,Math.PI/2).add(new T.ConeGeometry(.04,.16,4),sk,0,-.1,.78,Math.PI);
  }else if(kind==='spear'){
    q.add(new T.CylinderGeometry(.03,.034,1.9,7),c.haft||'#7a5a36',0,0,.5,Math.PI/2).add(new T.ConeGeometry(.075,.36,6),c.head||'#c9ced2',0,0,1.62,Math.PI/2)
     .add(new T.TorusGeometry(.042,.016,5,10),'#c9a33f',0,0,1.43);
''')
rep('''  if(o.cape)q.add(new T.CylinderGeometry(.34*G,.52*G,1.1,14,1,true,Math.PI*.6,Math.PI*.8),o.cape,0,1.12,0);''','''  if(o.cape)q.add(new T.CylinderGeometry(.34*G,.52*G,1.1,14,1,true,Math.PI*.6,Math.PI*.8),o.cape,0,1.12,0);
  if(o.armor){const A=o.armor,AT=o.armorT||o.trim;
    q.add(new T.CylinderGeometry(.29*G,.34*G,.58,16),A,0,1.31,0).add(new T.SphereGeometry(.315*G,16,8,0,Math.PI*2,0,Math.PI/2),A,0,1.58,0,0,0,0,1,.5,.9)
     .add(new T.TorusGeometry(.336*G,.022,5,20),AT,0,1.04,0,Math.PI/2).add(new T.TorusGeometry(.3*G,.02,5,20),AT,0,1.58,0,Math.PI/2).add(new T.BoxGeometry(.05,.42,.04),AT,0,1.31,.325*G);
    for(const s of[-1,1])q.add(new T.SphereGeometry(.15,10,8),A,s*(.33*G+.06),1.6,0,0,0,0,1,.6,1.05);}
  if(o.amulet){const z=(o.armor?.33:.3)*G+.03;q.add(new T.SphereGeometry(.025,6,5),'#c9a33f',0,1.5,z-.01).add(new T.OctahedronGeometry(.075,0),o.amulet,0,1.41,z,0,0,0,1,1.3,.6);}''')
rep('''      .add(new T.CylinderGeometry(.13,.13,.07,10),o.fur,0,-.6,0).mesh(mat));''','''      .add(new T.CylinderGeometry(.13,.13,.07,10),o.cuff||o.fur,0,-.6,0).mesh(mat));''')
rep('''h.add(new T.BoxGeometry(.03,.26-i*.04,.1),'#f4f1e6',''','''h.add(new T.BoxGeometry(.03,.26-i*.04,.1),o.wingC||'#f4f1e6',''')
rep('''let wpn=null;if(o.weapon){wpn=weapon(o.weapon,mat);arms[0].add(wpn);}''','''let wpn=null;if(o.weapon){wpn=weapon(o.weapon,mat,o.wc);arms[0].add(wpn);}''')
rep('''function wolfModel(){
  const mat=new T.MeshLambertMaterial({vertexColors:true}),c='#716c67',d='#4a4643',l='#b8b1a6';''','''function wolfModel(c='#716c67',d='#4a4643',l='#b8b1a6',eye='#ffd34a'){
  const mat=new T.MeshLambertMaterial({vertexColors:true});''')
rep('''for(const s of[-1,1])eyes.add(new T.SphereGeometry(.03,6,5),'#ffd34a',.085*s,.06,.17);''','''for(const s of[-1,1])eyes.add(new T.SphereGeometry(.03,6,5),eye,.085*s,.06,.17);''')
rep('''function sheepModel(){''','''function crabModel(c='#d0552f',d='#8f3418',l='#f2a679'){
  const mat=new T.MeshLambertMaterial({vertexColors:true}),g=new T.Group(),body=new T.Group();g.add(body);
  body.add(new Parts().add(new T.SphereGeometry(.55,16,10),c,0,.55,0,0,0,0,1,.42,.78).add(new T.SphereGeometry(.5,14,8),l,0,.49,0,0,0,0,.95,.3,.72)
    .add(new T.CylinderGeometry(.025,.03,.24,5),d,.13,.8,.3,-.3).add(new T.CylinderGeometry(.025,.03,.24,5),d,-.13,.8,.3,-.3)
    .add(new T.SphereGeometry(.055,8,6),'#151515',.14,.92,.34).add(new T.SphereGeometry(.055,8,6),'#151515',-.14,.92,.34).mesh(mat));
  const head=new T.Group();head.position.set(0,.55,.38);body.add(head);const h=new Parts();
  for(const s of[-1,1])h.add(new T.CylinderGeometry(.06,.07,.4,7),c,s*.36,0,.1,Math.PI/2-.3,0,s*.5).add(new T.SphereGeometry(.17,10,8),c,s*.48,.02,.36,0,0,0,1,.7,1.3)
    .add(new T.ConeGeometry(.07,.3,6),d,s*.42,.07,.6,Math.PI/2).add(new T.ConeGeometry(.06,.26,6),d,s*.54,-.04,.57,Math.PI/2-.2);
  head.add(h.mesh(mat));
  const legs=[[-1,1],[1,1],[-1,-1],[1,-1]].map(([sx,sz])=>{const p=new T.Group();p.position.set(.4*sx,.5,.14*sz);const q=new Parts();
    for(const k of[0,1])q.add(new T.CylinderGeometry(.035,.025,.62,5),d,sx*.2,-.2,(k-.5)*.22,0,0,sx*1.0);p.add(q.mesh(mat));body.add(p);return p;});
  const tail=new T.Group();body.add(tail);
  return {g,body,head,legs,tail,mat,headZ:.38};
}
function lizardModel(c='#7a2418',d='#3a120c',l='#ff8a3a',eye='#ffd34a'){
  const mat=new T.MeshLambertMaterial({vertexColors:true}),g=new T.Group(),body=new T.Group();g.add(body);
  const b=new Parts().add(new T.SphereGeometry(.5,16,10),c,0,.5,0,0,0,0,.9,.6,1.7).add(new T.SphereGeometry(.42,14,8),l,0,.38,0,0,0,0,.8,.4,1.5);
  for(let i=0;i<6;i++)b.add(new T.ConeGeometry(.08,.26,4),i%2?l:d,0,.82-Math.abs(i-2.5)*.03,.6-i*.24);
  body.add(b.mesh(mat));
  const head=new T.Group();head.position.set(0,.55,.95);body.add(head);
  head.add(new Parts().add(new T.BoxGeometry(.42,.28,.55),c,0,0,.18).add(new T.BoxGeometry(.36,.1,.42),l,0,-.13,.22).add(new T.SphereGeometry(.07,8,6),eye,.17,.1,.18).add(new T.SphereGeometry(.07,8,6),eye,-.17,.1,.18)
    .add(new T.ConeGeometry(.06,.22,4),d,.12,.18,-.02,-.5).add(new T.ConeGeometry(.06,.22,4),d,-.12,.18,-.02,-.5).mesh(mat));
  const legs=[[-1,1],[1,1],[-1,-1],[1,-1]].map(([sx,sz])=>{const p=new T.Group();p.position.set(.36*sx,.45,.48*sz);
    p.add(new Parts().add(new T.CylinderGeometry(.09,.07,.5,6),c,sx*.12,-.2,0,0,0,sx*.6).add(new T.BoxGeometry(.2,.06,.26),d,sx*.25,-.42,.05).mesh(mat));body.add(p);return p;});
  const tail=new T.Group();tail.position.set(0,.45,-.8);body.add(tail);
  tail.add(new Parts().add(new T.ConeGeometry(.28,1.3,8),c,0,0,-.6,-Math.PI/2).add(new T.ConeGeometry(.1,.4,4),l,0,.15,-.5,-Math.PI/2).mesh(mat));
  return {g,body,head,legs,tail,mat,headZ:.95};
}
function sheepModel(){''')
