# v17: more detailed models: characters, pines, birches, bushes, rocks and longhouse roofs.

# ---------- characters ----------
# hands with fingers and thumb, leather bracer with lacing, trimmed sleeve cuff
rep(".add(new T.CylinderGeometry(.079,.079,.16,10),'#5a3b20',0,-.47,0).add(new T.SphereGeometry(.085,10,8),o.skin,0,-.63,0,0,0,0,1,1.1,1).mesh(mat));",
    """.add(new T.TorusGeometry(.083,.018,5,14),o.trim,0,-.385,0,Math.PI/2)
      .add(new T.CylinderGeometry(.08,.084,.17,10),'#5a3b20',0,-.48,0).add(new T.TorusGeometry(.083,.008,4,12),'#2e1d10',0,-.44,0,Math.PI/2).add(new T.TorusGeometry(.085,.008,4,12),'#2e1d10',0,-.52,0,Math.PI/2)
      .add(new T.SphereGeometry(.078,10,8),o.skin,0,-.61,0,0,0,0,1,.95,.82).add(new T.SphereGeometry(.068,10,8),o.skin,0,-.68,.012,0,0,0,1.02,.85,.9)
      .add(new T.CapsuleGeometry(.024,.05,3,6),o.skin,-s*.055,-.62,.045,-.5,0,s*.5).mesh(mat));""")
# boots with soles and extra leg wraps
rep(".add(new T.CylinderGeometry(.11,.12,.2,10),o.boots,0,-.72,.01).add(new T.SphereGeometry(.11,10,8),o.boots,0,-.8,.08,0,0,0,1,.55,1.45)",
    """.add(new T.CylinderGeometry(.092,.092,.04,10),o.wrap,0,-.2,0,0,0,.22).add(new T.CylinderGeometry(.088,.088,.04,10),o.wrap,0,-.13,0,0,0,-.22)
      .add(new T.CylinderGeometry(.11,.12,.2,10),o.boots,0,-.72,.01).add(new T.SphereGeometry(.11,10,8),o.boots,0,-.8,.08,0,0,0,1,.55,1.45)
      .add(new T.SphereGeometry(.113,10,6),'#22170e',0,-.842,.08,0,0,0,1.03,.18,1.5).add(new T.BoxGeometry(.05,.012,.012),'#22170e',0,-.68,.118).add(new T.BoxGeometry(.05,.012,.012),'#22170e',0,-.74,.122)""")
# belt buckle, pouch, knife, woven hem pattern, V-neck trim, cloak brooch
rep(".add(new T.BoxGeometry(.13,.11,.05),'#d9b44a',0,1.02,.335*G)",
    """.add(new T.TorusGeometry(.058,.014,4,4),'#d9b44a',0,1.02,.34*G,0,0,Math.PI/4).add(new T.BoxGeometry(.012,.07,.02),'#b8923a',0,1.02,.345*G)
   .add(new T.BoxGeometry(.05,.045,.012),'#3a2616',0,1.02,.347*G+.004)""")
rep("  if(o.apron)q.add(new T.BoxGeometry(.46*G,.78,.04),o.apron,0,1.08,.32*G,-.06);",
"""  {const pat=o.pattern||'#efe3c2';for(let i=0;i<16;i++){const a=i/16*Math.PI*2;q.add(new T.OctahedronGeometry(.028,0),pat,Math.sin(a)*.4*G,.775,Math.cos(a)*.4*G,0,a,0,1,1.25,.45);}
   for(const sd of[-1,1])q.add(new T.BoxGeometry(.03,.2,.02),o.trim,sd*.055,1.55,.27*G+.012,-.18,0,sd*.42);
   q.add(new T.SphereGeometry(.075,8,6),'#5c3a1e',-.3*G,.93,.13*G,0,0,0,1,1.15,.6).add(new T.BoxGeometry(.13,.05,.1),'#4a2e17',-.3*G,.99,.13*G,0,-.4,0)
    .add(new T.SphereGeometry(.016,6,4),'#d9b44a',-.3*G+.02,.97,.13*G+.05)
    .add(new T.CylinderGeometry(.032,.014,.24,6),'#3a2616',.2*G,.86,.27*G,.1,0,.15).add(new T.CylinderGeometry(.02,.02,.09,6),'#6b4a2c',.21*G,1.02,.27*G,.1,0,.15)
    .add(new T.BoxGeometry(.07,.016,.03),'#9aa1a6',.21*G,.975,.27*G,0,0,.15);}
  if(o.cape)q.add(new T.CylinderGeometry(.05,.05,.025,12),'#d9b44a',.17*G,1.63,.23*G,Math.PI/2-.3).add(new T.SphereGeometry(.022,6,5),'#b8402e',.17*G,1.63,.25*G);
  if(o.apron)q.add(new T.BoxGeometry(.46*G,.78,.04),o.apron,0,1.08,.32*G,-.06);""")
# eyes with iris, pupil, shine and lids; smiling mouth; inner ears
rep(".add(new T.SphereGeometry(.046,10,8),'#ffffff',.085*s,.04,.21).add(new T.SphereGeometry(.028,8,6),'#2a2420',.087*s,.04,.248)",
    """.add(new T.SphereGeometry(.046,10,8),'#ffffff',.085*s,.04,.21).add(new T.SphereGeometry(.03,10,8),o.eye||'#4a6b8f',.087*s,.04,.243)
      .add(new T.SphereGeometry(.017,8,6),'#141210',.087*s,.04,.262).add(new T.SphereGeometry(.007,6,4),'#ffffff',.087*s+.011,.053,.272)
      .add(new T.SphereGeometry(.05,10,6,0,Math.PI*2,0,Math.PI*.36),o.skin,.085*s,.04,.21,-.35,0,0)
      .add(new T.SphereGeometry(.03,8,6),new T.Color(o.skin).multiplyScalar(.8).getStyle(),.262*s,0,.012,0,0,0,.35,.75,.6)""")
rep(".add(new T.BoxGeometry(.085,.018,.02),'#8a3f33',0,-.11,.226);",".add(new T.TorusGeometry(.038,.011,4,10,Math.PI),'#8a3f33',0,-.092,.228,0,0,Math.PI);")
# fringe of hair (not under helmets) and beard braids with beads
rep("  if(o.braids)for(const s of[-1,1]){","""  if(!o.bald&&!o.helmet)for(let i=0;i<5;i++){const x=(i-2)*.075;h.add(new T.SphereGeometry(.075,8,6),o.hair,x,.165-Math.abs(i-2)*.018,.2-Math.abs(i-2)*.02,-.5,0,-x*1.8,1,.6,.75);}
  if(o.beard)for(const s of[-1,1]){for(let k=0;k<3;k++)h.add(new T.SphereGeometry(.03-k*.003,6,5),o.beard,.075*s,-.42-k*.06,.2);h.add(new T.CylinderGeometry(.022,.022,.035,8),'#d9b44a',.075*s,-.6,.2);}
  if(o.braids)for(const s of[-1,1]){""")
# helmet rivets
rep("    if(o.helmet!=='wing')h.add(new T.BoxGeometry(.045,.17,.03),hc,0,-.03,.292);",
    "    for(let i=0;i<10;i++){const a=i/10*Math.PI*2;h.add(new T.SphereGeometry(.014,5,4),'#c9a24e',Math.sin(a)*.315,.04,Math.cos(a)*.315);}\n    if(o.helmet!=='wing')h.add(new T.BoxGeometry(.045,.17,.03),hc,0,-.03,.292);")

# ---------- vegetation ----------
rep("  // pines\n  const pine=new Parts()",r"""  // jagged branch tiers: alternate points of a cone's lower rim reach out and droop, like branch tips
  function spiky(geo,seed,out,down){const r=mulberry32(seed),p=geo.attributes.position;let ymin=1e9;for(let i=0;i<p.count;i++)ymin=Math.min(ymin,p.getY(i));
    const seg=geo.parameters.radialSegments,jit=[];for(let k=0;k<=seg;k++)jit.push(r());jit[seg]=jit[0];
    for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),rad=Math.hypot(x,z);if(rad<1e-3||p.getY(i)>ymin+1e-3)continue;
      let a=Math.atan2(z,x);if(a<0)a+=Math.PI*2;const k=Math.round(a/(Math.PI*2)*seg)%seg,odd=k%2===1,j=jit[k];
      const f=odd?1-out*.45:1+out*(.6+.4*j);p.setX(i,x*f);p.setZ(i,z*f);p.setY(i,p.getY(i)-(odd?0:down*(.5+.5*j)));}
    geo.computeVertexNormals();return geo;}
  const DET=LITE?0:1;
  function detailedPine(snow,seed){const P=new Parts(),r=mulberry32(seed);
    P.add(new T.CylinderGeometry(.15,.34,2.6,8),'#5a3d24',0,1.3,0);
    for(let i=0;i<4;i++){const a=i/4*Math.PI*2+.4;P.add(new T.ConeGeometry(.17,.8,5),'#4e3420',Math.cos(a)*.26,.22,Math.sin(a)*.26,Math.sin(a)*1.15,0,-Math.cos(a)*1.15);}
    const tiers=DET?7:5,greens=['#2b5429','#30602d','#376a31','#3c7234','#437a38','#4a8240','#528a45'];
    for(let i=0;i<tiers;i++){const t=i/(tiers-1),rad=2.0-t*1.6,hh=1.75-t*.65,y=1.95+t*4.0,seg=DET?12:9;
      const c=greens[Math.round(t*6)];
      P.add(spiky(new T.ConeGeometry(rad,hh,seg,1),seed*31+i,.22,.32),c,(r()-.5)*.08,y,(r()-.5)*.08,0,r()*6,0);
      if(snow)P.add(spiky(new T.ConeGeometry(rad*.8,hh*.45,seg,1),seed*31+i,.12,.12),'#f2f6fa',0,y+hh*.32,0,0,r()*6,0);}
    P.add(new T.ConeGeometry(.22,.9,7),snow?'#f2f6fa':'#558d47',0,6.55,0);
    return P;}
  // pines
  const pine=detailedPine(false,7);if(0)new Parts()""")
rep("""  const birch=new Parts().add(new T.CylinderGeometry(.12,.17,4.4,8),'#ece8de',0,2.2,0);
  for(let i=0;i<6;i++)birch.add(new T.CylinderGeometry(.165-i*.008,.165-i*.008,.06,8,1,true),'#2a2a2a',0,.5+i*.6+(i%2)*.2,0,0,0,.2);
  birch.add(jitter(new T.IcosahedronGeometry(1.2,1),.25,1),'#8fbf4f',0,4.4,0).add(jitter(new T.IcosahedronGeometry(.95,1),.2,2),'#9ccc58',.6,3.8,.3)
    .add(jitter(new T.IcosahedronGeometry(.9,1),.2,3),'#83b347',-.55,3.6,-.25).add(jitter(new T.IcosahedronGeometry(.7,1),.15,4),'#a3d160',.1,5.2,.1);""",
r"""  const birch=new Parts().add(new T.CylinderGeometry(.1,.18,4.6,9),'#ece8de',0,2.3,0);
  {const r=mulberry32(77);
   // bark: short dark dashes all round the trunk
   for(let i=0;i<(DET?18:9);i++){const y=.3+r()*3.9,a=r()*Math.PI*2,rad=.175-y*.016;birch.add(new T.BoxGeometry(.09+r()*.08,.025+r()*.03,.02),'#2a2a2a',Math.sin(a)*rad,y,Math.cos(a)*rad,0,a,(r()-.5)*.3);}
   birch.add(new T.CylinderGeometry(.181,.181,.06,9,1,true),'#3a3a36',0,.12,0);
   // branches reaching into the crown
   for(let i=0;i<4;i++){const a=i/4*Math.PI*2+.7,y=3+i*.25;birch.add(new T.CylinderGeometry(.025,.05,1.1,5),'#d9d4c8',Math.cos(a)*.35,y+.35,Math.sin(a)*.35,Math.sin(a)*.8,0,-Math.cos(a)*.8);}
   const leaf=['#83b347','#8fbf4f','#9ccc58','#a3d160','#7aa842','#96c454'];
   const blobs=[[0,4.6,0,1.15],[.7,4,.35,.9],[-.65,3.85,-.3,.88],[.1,5.35,.1,.72],[-.3,4.4,.7,.8],[.45,4.6,-.65,.78],[-.75,4.75,.2,.62],[.8,4.95,.1,.6]];
   blobs.slice(0,DET?8:4).forEach(([x,y,z,s],i)=>birch.add(jitter(new T.IcosahedronGeometry(s,1),s*.22,11+i),leaf[i%6],x,y,z));}""")
rep("  const bush=new Parts().add(jitter(new T.IcosahedronGeometry(.7,1),.18,5),'#4c7d33',0,.45,0).add(jitter(new T.IcosahedronGeometry(.55,0),.12,6),'#5a8f3b',.5,.35,.2).add(jitter(new T.IcosahedronGeometry(.5,0),.12,7),'#44722d',-.45,.32,-.15);",
r"""  const bush=new Parts().add(jitter(new T.IcosahedronGeometry(.7,1),.18,5),'#4c7d33',0,.45,0).add(jitter(new T.IcosahedronGeometry(.55,1),.12,6),'#5a8f3b',.5,.35,.2).add(jitter(new T.IcosahedronGeometry(.5,1),.12,7),'#44722d',-.45,.32,-.15)
    .add(jitter(new T.IcosahedronGeometry(.42,1),.1,8),'#558a37',.05,.3,.55).add(jitter(new T.IcosahedronGeometry(.38,0),.1,9),'#3f6a2a',-.1,.75,-.3);
  {const r=mulberry32(55);for(let i=0;i<(DET?9:4);i++){const a=r()*Math.PI*2,e=.2+r()*.9,rad=.68;bush.add(new T.SphereGeometry(.045,6,4),i%3?'#b8282e':'#d94a3a',Math.cos(a)*Math.cos(e)*rad,.45+Math.sin(e)*rad*.8,Math.sin(a)*Math.cos(e)*rad);}}""")
rep("""  const snowPine=new Parts().add(new T.CylinderGeometry(.18,.32,2.4,7),'#5a3d24',0,1.2,0);
  [[1.85,2.6,2.6,'#2f5a2c'],[1.5,2.3,3.7,'#36662f'],[1.1,2,4.7,'#3d7034'],[.65,1.5,5.6,'#457a39']].forEach(([r,h,y,c])=>snowPine.add(new T.ConeGeometry(r,h,9),c,0,y,0).add(new T.ConeGeometry(r*.78,h*.5,9),'#f4f8fb',0,y+h*.3,0));""",
"  const snowPine=detailedPine(true,9);")
# rocks: finer, more irregular, flat underneath
rep("const rockGeos=[0,1,2].map(i=>jitter(new T.IcosahedronGeometry(1,1),.45,10+i));",
"""const rockGeos=[0,1,2].map(i=>{const g=jitter(jitter(new T.IcosahedronGeometry(1,LITE?1:2),.42,10+i),.14,40+i),p=g.attributes.position;
    for(let k=0;k<p.count;k++){const y=p.getY(k);if(y<-.35)p.setY(k,-.35+(y+.35)*.25);p.setX(k,p.getX(k)*(1+.15*i));}g.computeVertexNormals();return g;});""")

# ---------- longhouses: sill beam, ridge cap and binding ropes over the thatch ----------
rep("  for(const sz of[-1,1])g.add(mesh(new T.BoxGeometry(len+.5,.22,.22),WOOD,0,H,sz*(wid/2+.06)));",
"""  for(const sz of[-1,1])g.add(mesh(new T.BoxGeometry(len+.5,.22,.22),WOOD,0,H,sz*(wid/2+.06)));
  for(const sz of[-1,1])g.add(mesh(new T.BoxGeometry(len+.1,.16,.12),WOOD,0,.42,sz*(wid/2+.03)));
  for(const sx of[-1,1])g.add(mesh(new T.BoxGeometry(.12,.16,wid+.1),WOOD,sx*(len/2+.03),.42,0));""")
rep("  g.add(mesh(new T.CylinderGeometry(.14,.14,len+1.8,6),rW,0,apex-.05,0).rotateZ(Math.PI/2));",
"""  g.add(mesh(new T.CylinderGeometry(.14,.14,len+1.8,6),rW,0,apex-.05,0).rotateZ(Math.PI/2));
  {const side=wid+1.8,rope=RM(M('#5e4a30')),cap=RM(TM(texRep('thatch',3,1),'#b89a5a'));
   g.add(mesh(new T.CylinderGeometry(.42,.42,len+1.55,8,1,false,0,Math.PI),cap,0,apex-.32,0).rotateZ(Math.PI/2));
   const n=Math.max(3,Math.round(len/2.6));
   for(let i=0;i<n;i++){const x=-len/2+(i+.5)*len/n;for(const sz of[-1,1]){const b=mesh(new T.BoxGeometry(.07,.05,side*.98),rope,x,(apex+ry-r/2)/2+.045,sz*side/4+sz*.03);b.rotation.x=sz*Math.PI/3;g.add(b);}}}""")
rep("window.__fj={","window.__fj={viking,spawnEnemy,ship,PEN,")
# helmets sit a little higher, so the rim no longer hides the eyes
_i=s.index("  if(o.helmet){const hc=");_j=s.index("  head.add(h.mesh(mat));",_i);_b=s[_i:_j]
for _a,_c in [(",0,.04,0",",0,.095,0"),("Math.sin(a)*.315,.04,","Math.sin(a)*.315,.095,"),("hc,0,-.03,.292","hc,0,.015,.292"),(".31*s,.16,0",".31*s,.21,0"),(".45*s,.32,0",".45*s,.37,0"),(".29*s,.14+i*.05",".29*s,.19+i*.05")]:
    assert _a in _b,_a
    _b=_b.replace(_a,_c)
s=s[:_i]+_b+s[_j:]
