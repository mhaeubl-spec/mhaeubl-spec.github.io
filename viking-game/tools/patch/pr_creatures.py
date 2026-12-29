# v18: more detailed animals and monsters, longship and props.

# ---------- wolf ----------
region("function wolfModel(","function animWolf(",r"""function wolfModel(c='#716c67',d='#4a4643',l='#b8b1a6',eye='#ffd34a'){
  const mat=new T.MeshLambertMaterial({vertexColors:true});
  const g=new T.Group(),body=new T.Group();g.add(body);
  const b=new Parts().add(new T.CapsuleGeometry(.27,.62,4,12),c,0,.72,0,Math.PI/2).add(new T.CapsuleGeometry(.2,.5,4,10),l,0,.62,.03,Math.PI/2)
    .add(new T.SphereGeometry(.31,12,10),c,0,.8,.42,0,0,0,1,1.05,.9).add(new T.SphereGeometry(.26,10,8),l,0,.72,.52,0,0,0,.9,.9,.7)
    .add(new T.SphereGeometry(.24,10,8),d,0,.92,-.05,0,0,0,1,.45,1.7).add(new T.SphereGeometry(.22,10,8),c,0,.74,-.38,0,0,0,1.05,1,1);
  // shaggy ruff round the neck, tufts along the back and the flanks
  for(let i=0;i<12;i++){const a=i/12*Math.PI*2;b.add(new T.ConeGeometry(.085,.26,5),i%2?c:l,Math.sin(a)*.26,.82+Math.cos(a)*.26,.47,0,0,-a);}
  for(let i=0;i<7;i++)b.add(new T.ConeGeometry(.07,.24,5),i%2?d:c,0,.99-Math.abs(i-3)*.01,.32-i*.14,-1.2,0,0);
  for(const s of[-1,1])for(let i=0;i<5;i++)b.add(new T.ConeGeometry(.06,.2,5),l,s*.24,.55,.3-i*.17,.3,0,s*2.6);
  body.add(b.mesh(mat));
  const head=new T.Group();head.position.set(0,1.0,.66);body.add(head);
  const h=new Parts().add(new T.SphereGeometry(.2,14,10),c,0,0,0,0,0,0,1,.95,1.05).add(new T.CylinderGeometry(.065,.11,.3,10),c,0,-.05,.26,Math.PI/2)
    .add(new T.CylinderGeometry(.06,.09,.26,10),l,0,-.09,.25,Math.PI/2).add(new T.SphereGeometry(.05,8,6),'#151515',0,-.02,.42).add(new T.BoxGeometry(.13,.04,.2),l,0,-.13,.24)
    .add(new T.BoxGeometry(.06,.02,.05),'#7a3a3a',0,-.115,.33);
  for(const s of[-1,1]){h.add(new T.ConeGeometry(.07,.2,6),d,.1*s,.19,-.03,0,0,-s*.25).add(new T.ConeGeometry(.04,.12,5),'#c9a99a',.1*s,.18,-.01,0,0,-s*.25).add(new T.SphereGeometry(.09,8,6),l,.14*s,-.06,.06,0,0,0,.6,.7,.8)
    .add(new T.BoxGeometry(.09,.025,.06),d,.085*s,.105,.16,0,0,s*.35).add(new T.ConeGeometry(.018,.065,5),'#f2ecd8',.05*s,-.115,.37,Math.PI)
    .add(new T.ConeGeometry(.05,.16,5),l,.18*s,-.07,0,0,0,s*1.9).add(new T.SphereGeometry(.012,5,4),'#151515',.022*s,0,.445);
    for(let k=0;k<3;k++)h.add(new T.ConeGeometry(.01,.03,4),'#f2ecd8',(.02+k*.014)*s,-.11,.3-k*.03,Math.PI);}
  head.add(h.mesh(mat));
  const eyes=new Parts();for(const s of[-1,1])eyes.add(new T.SphereGeometry(.03,6,5),eye,.085*s,.06,.17);head.add(eyes.mesh(eyeMat,false));
  const tail=new T.Group();tail.position.set(0,.9,-.6);tail.rotation.x=-2.2;body.add(tail);
  const tp=new Parts().add(new T.SphereGeometry(.11,10,8),c,0,.14,0,0,0,0,1,1.4,1).add(new T.SphereGeometry(.13,10,8),c,0,.36,0,0,0,0,1,1.5,1).add(new T.SphereGeometry(.11,10,8),d,0,.56,0,0,0,0,1,1.3,1).add(new T.ConeGeometry(.08,.22,8),l,0,.74,0);
  for(let i=0;i<6;i++){const a=i/6*Math.PI*2;tp.add(new T.ConeGeometry(.05,.18,5),i%2?c:d,Math.sin(a)*.1,.45,Math.cos(a)*.1,Math.cos(a)*.6,0,-Math.sin(a)*.6);}
  tail.add(tp.mesh(mat));
  const legs=[[-1,1],[1,1],[-1,-1],[1,-1]].map(([sx,sz])=>{const p=new T.Group();p.position.set(.16*sx,.58,.36*sz);
    const q=new Parts().add(new T.SphereGeometry(.12,8,6),c,0,-.04,0,0,0,0,1,1.3,1.1).add(new T.CylinderGeometry(.07,.05,.5,8),d,0,-.27,0).add(new T.SphereGeometry(.065,8,6),d,0,-.53,.03,0,0,0,1,.6,1.3)
      .add(new T.SphereGeometry(.055,6,5),d,0,-.36,sz>0?-.02:.03,0,0,0,1,1.4,1);
    for(let k=-1;k<=1;k++)q.add(new T.SphereGeometry(.028,6,5),d,k*.035,-.55,.095).add(new T.ConeGeometry(.009,.03,4),'#1a1a1a',k*.035,-.56,.125,Math.PI/2);
    p.add(q.mesh(mat));body.add(p);return p;});
  return {g,body,head,legs,tail,mat,headZ:.66};
}
""")

# ---------- crab ----------
region("function crabModel(","function lizardModel(",r"""function crabModel(c='#d0552f',d='#8f3418',l='#f2a679'){
  const mat=new T.MeshLambertMaterial({vertexColors:true}),g=new T.Group(),body=new T.Group();g.add(body);
  const b=new Parts().add(new T.SphereGeometry(.55,18,10),c,0,.55,0,0,0,0,1,.42,.78).add(new T.SphereGeometry(.5,14,8),l,0,.49,0,0,0,0,.95,.3,.72)
    .add(new T.TorusGeometry(.53,.025,5,28),d,0,.53,0,Math.PI/2,0,0,1,.76,1);
  // bumps and spots on the shell, a ridge down the middle, eye stalks and mouth plates
  {const r=mulberry32(91);for(let i=0;i<16;i++){const a=r()*Math.PI*2,rad=.15+r()*.3,x=Math.cos(a)*rad,z=Math.sin(a)*rad*.78,y=.55+.42*.55*Math.sqrt(Math.max(0,1-(rad/.55)**2));
    b.add(new T.SphereGeometry(.035+r()*.025,6,5),i%3?d:l,x,y-.005,z,0,0,0,1,.5,1);}}
  for(let i=0;i<5;i++)b.add(new T.SphereGeometry(.05,6,5),d,0,.775-Math.abs(i-2)*.012,-.22+i*.11,0,0,0,1,.4,1.3);
  for(const s of[-1,1]){b.add(new T.CylinderGeometry(.022,.03,.26,6),d,.13*s,.8,.3,-.3).add(new T.SphereGeometry(.058,8,6),'#151515',.14*s,.93,.34).add(new T.SphereGeometry(.016,5,4),'#ffffff',.14*s+.02,.955,.385)
     .add(new T.BoxGeometry(.09,.07,.03),l,.05*s,.5,.43,.3,s*.2,0);
     for(let k=0;k<3;k++)b.add(new T.ConeGeometry(.035,.1,4),d,s*(.42+k*.04),.6,.2-k*.16,0,0,-s*1.3);}
  body.add(b.mesh(mat));
  const head=new T.Group();head.position.set(0,.55,.38);body.add(head);const h=new Parts();
  for(const s of[-1,1]){h.add(new T.CylinderGeometry(.06,.07,.4,7),c,s*.36,0,.1,Math.PI/2-.3,0,s*.5).add(new T.SphereGeometry(.075,8,6),d,s*.44,.05,.24)
    .add(new T.SphereGeometry(.18,12,8),c,s*.48,.02,.38,0,0,0,1,.72,1.3).add(new T.SphereGeometry(.035,6,5),l,s*.53,.13,.34).add(new T.SphereGeometry(.03,6,5),l,s*.43,.12,.42)
    .add(new T.ConeGeometry(.075,.34,7),d,s*.42,.07,.66,Math.PI/2).add(new T.ConeGeometry(.06,.28,7),d,s*.56,-.04,.6,Math.PI/2-.2);
    for(let k=0;k<3;k++)h.add(new T.ConeGeometry(.018,.05,4),'#f2d0b0',s*(.47-k*.005),.0,.6+k*.06,0,0,s*1.57);}
  head.add(h.mesh(mat));
  const legs=[[-1,1],[1,1],[-1,-1],[1,-1]].map(([sx,sz])=>{const p=new T.Group();p.position.set(.4*sx,.5,.14*sz);const q=new Parts();
    const up=-sx*(Math.PI/2-.35),dn=Math.atan2(-sx*.35,-.94);
    for(const k of[0,1]){const z=(k-.5)*.22;q.add(new T.CylinderGeometry(.04,.035,.36,6),c,sx*.16,.06,z,0,0,up).add(new T.SphereGeometry(.042,6,5),d,sx*.32,.12,z)
      .add(new T.CylinderGeometry(.034,.014,.56,6),d,sx*.42,-.14,z,0,0,dn).add(new T.SphereGeometry(.02,5,4),l,sx*.51,-.4,z);}
    p.add(q.mesh(mat));body.add(p);return p;});
  const tail=new T.Group();body.add(tail);
  return {g,body,head,legs,tail,mat,headZ:.38};
}
""")

# ---------- lizard ----------
region("function lizardModel(","function sheepModel(",r"""function lizardModel(c='#7a2418',d='#3a120c',l='#ff8a3a',eye='#ffd34a'){
  const mat=new T.MeshLambertMaterial({vertexColors:true}),g=new T.Group(),body=new T.Group();g.add(body);
  const b=new Parts().add(new T.SphereGeometry(.5,18,12),c,0,.5,0,0,0,0,.9,.6,1.7).add(new T.SphereGeometry(.42,14,8),l,0,.38,0,0,0,0,.8,.4,1.5)
    .add(new T.SphereGeometry(.3,12,8),c,0,.56,.68,0,0,0,1,.95,1.1);
  for(let i=0;i<9;i++)b.add(new T.ConeGeometry(.085-Math.abs(i-3)*.007,.3-Math.abs(i-3)*.025,4),i%2?l:d,0,.84-Math.abs(i-3)*.035,.78-i*.2,-.25,0,0);
  // rows of scales along the flanks and stripes across the belly
  {const r=mulberry32(33);for(const s of[-1,1])for(let row=0;row<2;row++)for(let i=0;i<7;i++){const z=-.65+i*.21+row*.1,y=.6-row*.14,ax=.43*Math.sqrt(Math.max(0,1-(z/.85)**2))*(1-row*.08);
    b.add(new T.OctahedronGeometry(.05+r()*.015,0),(i+row)%2?d:l,s*ax,y,z,0,0,0,.5,1,1.3);}}
  for(let i=0;i<6;i++)b.add(new T.TorusGeometry(.3-Math.abs(i-2.5)*.025,.02,4,16,Math.PI),d,0,.38,-.6+i*.24,Math.PI/2,0,Math.PI,1.2,1,.8);
  body.add(b.mesh(mat));
  const head=new T.Group();head.position.set(0,.55,.95);body.add(head);
  const h=new Parts().add(new T.BoxGeometry(.42,.24,.55),c,0,.02,.18).add(new T.BoxGeometry(.38,.11,.48),l,0,-.13,.2)
    .add(new T.BoxGeometry(.3,.12,.2),c,0,.02,.5).add(new T.BoxGeometry(.26,.06,.18),l,0,-.1,.5);
  for(const s of[-1,1]){h.add(new T.SphereGeometry(.075,10,8),eye,.17*s,.12,.18).add(new T.BoxGeometry(.018,.09,.02),'#141010',.17*s+.055*s,.12,.2,0,s*1.2,0)
     .add(new T.BoxGeometry(.12,.04,.1),d,.17*s,.2,.17,0,0,-s*.25).add(new T.ConeGeometry(.06,.26,5),d,.12*s,.2,-.04,-.6,0,-s*.25).add(new T.ConeGeometry(.04,.16,5),d,.19*s,.12,-.08,-.9,0,-s*.6)
     .add(new T.SphereGeometry(.018,5,4),'#141010',.06*s,.06,.6);
    for(let k=0;k<4;k++)h.add(new T.ConeGeometry(.016,.06,4),'#f2ecd8',s*(.08+k*.025),-.08,.56-k*.1,Math.PI);}
  for(let i=0;i<4;i++)h.add(new T.ConeGeometry(.04,.12,4),l,0,.15,.02-i*.1,-.6,0,0);
  head.add(h.mesh(mat));
  const legs=[[-1,1],[1,1],[-1,-1],[1,-1]].map(([sx,sz])=>{const p=new T.Group();p.position.set(.36*sx,.45,.48*sz);
    const q=new Parts().add(new T.SphereGeometry(.12,8,6),c,sx*.02,0,0).add(new T.CylinderGeometry(.09,.07,.5,7),c,sx*.12,-.2,0,0,0,sx*.6).add(new T.BoxGeometry(.2,.06,.26),d,sx*.25,-.42,.05);
    for(let k=-1;k<=1;k++)q.add(new T.ConeGeometry(.025,.12,4),'#f2ecd8',sx*.25+k*.07,-.43,.2,Math.PI/2);
    p.add(q.mesh(mat));body.add(p);return p;});
  const tail=new T.Group();tail.position.set(0,.45,-.8);body.add(tail);
  const tq=new Parts().add(new T.ConeGeometry(.28,1.3,10),c,0,0,-.6,-Math.PI/2).add(new T.ConeGeometry(.12,.55,4),l,0,.2,-.52,-Math.PI/2);
  for(let i=0;i<5;i++)tq.add(new T.TorusGeometry(.24-i*.04,.018,4,14),d,0,0,-.12-i*.24,0,0,0);
  for(let i=0;i<4;i++)tq.add(new T.ConeGeometry(.05-i*.008,.18-i*.02,4),i%2?l:d,0,.24-i*.05,-.2-i*.26,-.4,0,0);
  tail.add(tq.mesh(mat));
  return {g,body,head,legs,tail,mat,headZ:.95};
}
""")

# ---------- sheep ----------
rep("""  q.add(new T.BoxGeometry(.24,.28,.32),'#2a2522',0,.8,.66).add(new T.SphereGeometry(.12,8,6),'#f2efe6',0,.95,.6);
  for(const s of[-1,1])q.add(new T.BoxGeometry(.14,.05,.08),'#2a2522',.16*s,.86,.6).add(new T.SphereGeometry(.025,5,4),'#111',.08*s,.86,.78);""",
"""  for(const [x,y,z,r] of [[.32,.66,.15,.26],[-.32,.66,.15,.26],[.3,.66,-.25,.26],[-.3,.66,-.25,.26],[0,.62,-.6,.22],[.15,.95,-.2,.22],[-.15,.95,.25,.22],[0,.55,.0,.34]])q.add(new T.IcosahedronGeometry(r,1),'#ece8de',x,y,z);
  q.add(new T.BoxGeometry(.24,.28,.32),'#2a2522',0,.8,.66).add(new T.SphereGeometry(.15,10,8),'#2a2522',0,.74,.76,0,0,0,.8,.75,1).add(new T.SphereGeometry(.12,8,6),'#f2efe6',0,.95,.6)
   .add(new T.SphereGeometry(.07,8,6),'#f2efe6',.06,1.0,.68).add(new T.SphereGeometry(.07,8,6),'#f2efe6',-.06,1.0,.68).add(new T.SphereGeometry(.1,8,6),'#f2efe6',0,.75,-.72)
   .add(new T.SphereGeometry(.035,6,5),'#c98a86',0,.72,.88,0,0,0,1.4,.8,.6);
  for(const s of[-1,1])q.add(new T.SphereGeometry(.07,8,6),'#2a2522',.17*s,.86,.6,0,0,s*.5,1.5,.45,.8).add(new T.SphereGeometry(.04,8,6),'#c98a86',.19*s,.855,.62,0,0,s*.5,1.2,.3,.6)
    .add(new T.SphereGeometry(.032,8,6),'#f4efe0',.09*s,.86,.775).add(new T.SphereGeometry(.018,6,5),'#111',.095*s,.86,.8).add(new T.SphereGeometry(.012,5,4),'#111',.03*s,.75,.9);""")
rep("p.add(new Parts().add(new T.CylinderGeometry(.05,.045,.38,6),'#2a2522',0,-.19,0).mesh(mat));body.add(p);return p;});\n  return {g,body,legs};",
    "p.add(new Parts().add(new T.CylinderGeometry(.05,.045,.38,6),'#2a2522',0,-.19,0).add(new T.CylinderGeometry(.055,.06,.07,7),'#15110e',0,-.345,0).add(new T.SphereGeometry(.09,8,6),'#ece8de',0,.0,0).mesh(mat));body.add(p);return p;});\n  return {g,body,legs};")

# ---------- trolls and skeletons: extra head features ----------
rep("const TROLL_LOOK={skin:'#8fa35e',","const TROLL_LOOK={troll:true,skin:'#8fa35e',")
rep("  if(o.helmet){const hc=o.helmetC||'#9aa1a6';",r"""  if(o.troll){const dk=new T.Color(o.skin).multiplyScalar(.72).getStyle();
    h.add(new T.SphereGeometry(.075,10,8),o.skin,0,-.03,.29,0,0,0,1.05,1.15,1.6).add(new T.SphereGeometry(.03,6,5),dk,.04,-.07,.37).add(new T.SphereGeometry(.03,6,5),dk,-.04,-.07,.37)
     .add(new T.BoxGeometry(.3,.05,.08),dk,0,.12,.21,.2,0,0);
    for(const s of[-1,1])h.add(new T.ConeGeometry(.07,.26,6),o.skin,.3*s,.05,-.02,0,0,-s*1.2).add(new T.ConeGeometry(.035,.18,6),'#c98a7a',.29*s,.05,0,0,0,-s*1.2)
      .add(new T.ConeGeometry(.026,.1,6),'#efe6c8',.085*s,-.115,.215,-.15,0,s*.15).add(new T.SphereGeometry(.022,6,5),dk,.16*s,-.06,.19).add(new T.SphereGeometry(.017,6,5),dk,-.12*s,.17,.18);}
  if(o.bones){h.add(new T.BoxGeometry(.15,.075,.024),'#1a1612',0,-.106,.238);for(let i=0;i<6;i++)h.add(new T.BoxGeometry(.017,.032,.012),'#f4f0e4',-.0425+i*.017,-.1,.25);
    h.add(new T.SphereGeometry(.035,6,5),'#1a1612',0,-.03,.3,0,0,0,.8,1,.5);
    for(const s of[-1,1])h.add(new T.SphereGeometry(.068,10,8),'#1a1612',.087*s,.045,.255,0,0,0,1,1,.45).add(new T.SphereGeometry(.016,6,5),'#ff4a20',.087*s,.045,.287);}
  if(o.helmet){const hc=o.helmetC||'#9aa1a6';""")
rep("model==='skeleton')m=viking({skin:'#e8e4d8',bald:true,","model==='skeleton')m=viking({bones:true,hair:'#d8d4c8',brow:'#d8d4c8',skin:'#e8e4d8',bald:true,")
rep("model==='knochenhand')m=viking({skin:'#e8e4d8',bald:true,","model==='knochenhand')m=viking({bones:true,hair:'#d8d4c8',brow:'#d8d4c8',skin:'#e8e4d8',bald:true,")

# ---------- longship ----------
rep("  for(let i=0;i<5;i++)tmp.add(mesh(new T.BoxGeometry(3,.08,.3),WOOD2,0,-.05,-3+i*1.5));",
r"""  for(let i=0;i<5;i++)tmp.add(mesh(new T.BoxGeometry(3,.08,.3),WOOD2,0,-.05,-3+i*1.5));
  // overlapping clinker planks, a keel along the bottom and a steering oar at the stern
  for(const t of[.18,.36,.54,.72]){const r=Math.sqrt(1-t*t),st=mesh(new T.TorusGeometry(1,.032,4,48),'#4a2c14');st.rotation.x=Math.PI/2;st.scale.set(1.8*r+.025,5.4*r+.03,1);st.position.y=-1.25*t;tmp.add(st);}
  {const kg=new T.TorusGeometry(1,.07,5,40,Math.PI);kg.rotateZ(Math.PI);kg.rotateY(Math.PI/2);kg.scale(1,1.26,5.42);tmp.add(mesh(kg,'#3d2410'));}
  {const so=new T.Group();so.add(mesh(new T.CylinderGeometry(.06,.06,3,6),'#6e4a2a',0,0,0),mesh(new T.BoxGeometry(.06,1.1,.42),'#6e4a2a',0,-1.4,.05));
   so.position.set(1.62,-.3,-4.2);so.rotation.set(.35,0,-.2);tmp.add(so);tmp.add(mesh(new T.CylinderGeometry(.03,.03,.8,5),'#5b3b1f',1.45,.8,-4.55).rotateZ(1.2));}""")
rep("  tmp.add(mesh(new T.BoxGeometry(.34,.3,.62),hc,0,2.72,6.05),mesh(new T.BoxGeometry(.3,.1,.55),hc,0,2.5,6.12));",
r"""  tmp.add(mesh(new T.BoxGeometry(.34,.3,.62),hc,0,2.72,6.05),mesh(new T.BoxGeometry(.3,.1,.55),hc,0,2.5,6.12));
  for(const s of[-1,1])tmp.add(mesh(new T.SphereGeometry(.055,8,6),'#e0b13a',s*.17,2.8,6.18),mesh(new T.SphereGeometry(.028,6,5),'#151515',s*.2,2.8,6.2),mesh(new T.SphereGeometry(.03,6,5),'#151515',s*.08,2.66,6.36));
  for(let i=0;i<5;i++){const [y,z]=[[2.75,5.75],[2.3,5.95],[1.75,5.92],[1.15,5.72],[.6,5.36]][i];tmp.add(mesh(new T.ConeGeometry(.07,.32,4),i%2?'#b3412e':hc,0,y+.08,z-.18).rotateX(-1.9));}""")
rep("    tmp.add(mesh(new T.SphereGeometry(.09,8,6),S('#bdbdbd'),xx+s*.04,.12,z));}",
r"""    tmp.add(mesh(new T.SphereGeometry(.09,8,6),S('#bdbdbd'),xx+s*.04,.12,z));
    tmp.add(mesh(new T.TorusGeometry(.35,.03,4,18),'#6b4a2a',xx+s*.025,.12,z).rotateY(Math.PI/2));
    tmp.add(mesh(new T.BoxGeometry(.02,.66,.06),'#e9e0c9',xx+s*.035,.12,z));}
  for(const s of[-1,1]){const l=Math.hypot(1.7,6.5),rg=new T.CylinderGeometry(.016,.016,l,4);rg.rotateX(Math.PI/2);const rope=mesh(rg,'#2a1d10',s*.85,3.35,.2);rope.lookAt(0,6.6,0);tmp.add(rope);
    tmp.add(mesh(new T.CylinderGeometry(.045,.045,.06,8),'#2a1d10',s*1.7,.1,.2).rotateZ(Math.PI/2));}
  tmp.add(mesh(new T.CylinderGeometry(.16,.12,.25,8),'#5b3b1f',0,6.75,0),mesh(new T.ConeGeometry(.12,.3,8),'#d9b44a',0,7.02,0));""")

# ---------- props ----------
rep("  for(const y of [.2,.7])g.add(mesh(new T.TorusGeometry(.37*s,.025*s,5,18),IRON,0,y*s,0).rotateX(Math.PI/2));",
r"""  for(const [y,r] of [[.1,.335],[.28,.372],[.62,.372],[.8,.335]])g.add(mesh(new T.TorusGeometry(r*s,.022*s,5,18),IRON,0,y*s,0).rotateX(Math.PI/2));
  g.add(mesh(new T.CylinderGeometry(.292*s,.292*s,.02*s,14),TM(texRep('planks',.6,.6)),0,.89*s,0),mesh(new T.TorusGeometry(.29*s,.02*s,4,16),'#5a3a20',0,.9*s,0).rotateX(Math.PI/2));
  for(let i=0;i<14;i++){const a=i/14*Math.PI*2;g.add(mesh(new T.BoxGeometry(.008*s,.78*s,.012*s),'#3a2414',Math.cos(a)*.385*s,.45*s,Math.sin(a)*.385*s).rotateY(-a));}""")
rep("  for(const sx of[-1,1])g.add(mesh(new T.BoxGeometry(.08*s,.92*s,.92*s),WOOD,sx*.43*s,.45*s,0));put(g,x,z,rnd()*6);addSolid(x,z,.6*s);return g;}",
r"""  for(const sx of[-1,1])g.add(mesh(new T.BoxGeometry(.08*s,.92*s,.92*s),WOOD,sx*.43*s,.45*s,0));
  for(const sz of[-1,1]){for(const y of[.06,.84])g.add(mesh(new T.BoxGeometry(.8*s,.1*s,.04*s),WOOD,0,y*s,sz*.46*s));
    g.add(mesh(new T.BoxGeometry(1.0*s,.09*s,.035*s),WOOD,0,.45*s,sz*.465*s).rotateZ(sz*.78));
    for(const [nx,ny] of[[-.36,.06],[.36,.06],[-.36,.84],[.36,.84]])g.add(mesh(new T.SphereGeometry(.018*s,4,3),IRON,nx*s,ny*s,sz*.485*s));}
  put(g,x,z,rnd()*6);addSolid(x,z,.6*s);return g;}""")
# market stalls: front planks, cross beams, a fringe on the awning; trader stalls also get fruit baskets
rep("function stall(x,z,rot,a,b,k){const g=new T.Group();",r"""function stallFrame(g,a,b){
  g.add(mesh(new T.BoxGeometry(3.5,.08,.06),WOOD,0,1.0,.66),mesh(new T.BoxGeometry(3.5,.1,.08),WOOD,0,.06,.66));
  for(let i=0;i<7;i++)g.add(mesh(new T.BoxGeometry(.02,.86,.02),'#3a2414',-1.5+i*.5,.52,.66));
  for(const pz of[-.6,.6])g.add(mesh(new T.BoxGeometry(3.3,.09,.09),WOOD,0,2.15,pz));
  for(let i=0;i<17;i++)g.add(mesh(new T.ConeGeometry(.11,.24,3),i%2?a:b,-1.82+i*.2275,2.06,1.0).rotateX(Math.PI));}
function stall(x,z,rot,a,b,k){const g=new T.Group();stallFrame(g,a,b);
  for(const s of[-1,1]){g.add(mesh(new T.CylinderGeometry(.24,.2,.16,10),'#8a6a42',s*1.45,1.08,.3));for(let q=0;q<4;q++)g.add(mesh(new T.SphereGeometry(.07,6,5),q%2?'#c43b2e':'#8fbf4f',s*1.45+(q%2-.5)*.12,1.17+(q>1?.06:0),.3+(q>1?.05:-.05)));}""")
rep("  const x=-12,z=18,g=new T.Group();","  const x=-12,z=18,g=new T.Group();stallFrame(g,'#e9e0c9','#b3412e');")
rep("    stat.add(mesh(new T.CylinderGeometry(.09,.1,1.15,6),WOOD2,x,y+.57,z));addSolid(x,z,.55);",
    "    stat.add(mesh(new T.CylinderGeometry(.09,.1,1.15,6),WOOD2,x,y+.57,z),mesh(new T.ConeGeometry(.1,.16,6),WOOD2,x,y+1.22,z),mesh(new T.TorusGeometry(.1,.018,4,8),'#8a7a5a',x,y+.9,z).rotateX(Math.PI/2),mesh(new T.TorusGeometry(.1,.018,4,8),'#8a7a5a',x,y+.45,z).rotateX(Math.PI/2));addSolid(x,z,.55);")
