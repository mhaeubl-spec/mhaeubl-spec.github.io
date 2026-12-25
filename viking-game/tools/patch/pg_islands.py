# Five more islands: two pirate islands, a castle, a gem cove island and a second viking village.
rep("""peaks:[[-17,1,17,210],[-2,16,4,120]],silver:180}];""",r"""peaks:[[-17,1,17,210],[-2,16,4,120]],silver:180},
  {id:'saebel',name:'Säbelbucht',x:-212,z:6,r:40,biome:'pirate',seed:6.1,base:2.2,flat:1.9,peaks:[[-12,-10,6,220],[-2,14,3,120]],silver:200},
  {id:'schaedel',name:'Schädelinsel',x:-98,z:-212,r:40,biome:'skull',seed:7.3,base:2.6,flat:2.3,peaks:[[-14,5,12,200],[-1,-15,5,120]],silver:240},
  {id:'burg',name:'Sturmwacht',x:218,z:10,r:46,biome:'meadow',seed:8.2,base:3,flat:2.6,fl:[-3,17,1],peaks:[[-26,-13,5,140],[6,-24,3,110],[-6,26,4,130]],silver:220},
  {id:'funkel',name:'Funkelbucht',x:126,z:-192,r:44,biome:'crystal',seed:9.4,base:2.5,flat:2.2,peaks:[[-14,-4,9,260],[-2,16,6,150]],silver:260},
  {id:'ulfsvik',name:'Ulfsvik',x:4,z:205,r:48,biome:'meadow',seed:10.6,base:2.4,flat:2.2,fl:[4,18,0],peaks:[[-22,12,9,200],[-6,-26,4,140]],silver:160}];""")
rep("  for(const [px,pz,ph,pw] of I.pk)h+=ph*Math.exp(-((x-px)**2+(z-pz)**2)/pw)*m;\n",
    "  for(const [px,pz,ph,pw] of I.pk)h+=ph*Math.exp(-((x-px)**2+(z-pz)**2)/pw)*m;\n  if(I.flc)h=lerp(h,I.flc.h,sstep(I.flc.r+7,I.flc.r,Math.hypot(x-I.flc.x,z-I.flc.z))*m);\n")
rep("  I.pk=I.peaks.map(","  if(I.fl)I.flc={x:I.x+I.dx*I.fl[0],z:I.z+I.dz*I.fl[0],r:I.fl[1],h:I.flat+I.fl[2]};\n  I.pk=I.peaks.map(")
# a wider fjord: mountains further out, longer sight, larger sailing area and map
rep("R=340+rnd()*130,H=50+rnd()*70,W=45+rnd()*50","R=440+rnd()*110,H=65+rnd()*85,W=60+rnd()*60")
rep("scene.fog=new T.Fog(FOG,100,520);","scene.fog=new T.Fog(FOG,110,640);")
rep("new T.PerspectiveCamera(55,1,.1,900)","new T.PerspectiveCamera(55,1,.1,1000)")
rep("if(rad>236){sp.x*=236/rad;sp.z*=236/rad;","if(rad>285){sp.x*=285/rad;sp.z*=285/rad;")
rep("MW=160,WB=400,WR=250","MW=160,WB=440,WR=300")
rep("c=b==='sand'?[160-k*30,178-k*25,92-k*10]:b==='rock'?","c=b==='sand'||b==='pirate'?[160-k*30,178-k*25,92-k*10]:b==='crystal'?[150-k*20,150-k*20,182-k*20]:b==='skull'?[96-k*20,100-k*20,80-k*15]:b==='rock'?")
rep("if(h<1)c=b==='lava'?[80,74,70]:[220,200,145];","if(h<1)c=b==='lava'?[80,74,70]:b==='skull'?[130,124,112]:b==='crystal'?[214,208,230]:[220,200,145];")
rep("    if(onPier(wx,wz,0)||","    {const cI=h>0?isleOf(wx,wz):null;if(cI&&cI.castle&&Math.max(Math.abs(wx-cI.castle.x),Math.abs(wz-cI.castle.z))<12)c=[146,142,136];if(cI&&cI.vil&&Math.hypot(wx-cI.vil.x,wz-cI.vil.z)<15)c=[150,120,80];}\n    if(onPier(wx,wz,0)||")
# palettes and vegetation
rep("    snow:{wet:'#8f8a80'",r"""    pirate:{wet:'#b49a6c',sand:'#f0dca8',g1:'#9fba58',g2:'#7fa044',dry:'#d2c47e',rock:'#a39682',dirt:'#b89a6a',s0:.6,s1:1,h0:6,hk:.5,top:1.8},
    skull:{wet:'#5a5650',sand:'#7a756c',g1:'#5f6b4a',g2:'#4d573c',dry:'#6d6a55',rock:'#3e3b38',dirt:'#5a4c3c',s0:.4,s1:.8,h0:7,hk:.9,top:1.2},
    meadow:{wet:'#8a8070',sand:'#c9bf9c',g1:'#78a84a',g2:'#5f9038',dry:'#9fae5c',rock:'#7a766e',dirt:'#8a7052',s0:.55,s1:.95,h0:9,hk:.5,top:1.3},
    crystal:{wet:'#8a8aa0',sand:'#d9d4e8',g1:'#7fa88a',g2:'#5f8a76',dry:'#a8b4a0',rock:'#6e6a86',dirt:'#8a7a8a',s0:.5,s1:.9,h0:7,hk:.8,top:1.2},
    snow:{wet:'#8f8a80'""")
rep("lava:{pine:[.07,14],birch:[0,0],bush:[.14,22],tuft:140,rock:90}};","lava:{pine:[.07,14],birch:[0,0],bush:[.14,22],tuft:140,rock:90},\n    pirate:{pine:[.03,6],birch:[.06,12],bush:[.45,80],tuft:650,rock:35},skull:{pine:[.12,22],birch:[0,0],bush:[.2,30],tuft:300,rock:85},meadow:{pine:[.12,26],birch:[.2,40],bush:[.35,60],tuft:900,rock:30},crystal:{pine:[.08,14],birch:[.06,10],bush:[.25,40],tuft:400,rock:70}};")
rep("const burnt=I.biome==='lava',tv=","const burnt=I.biome==='lava'||I.biome==='skull',tv=")
rep("I.biome==='sand'?c.setHSL(","(I.biome==='sand'||I.biome==='pirate')?c.setHSL(",2)
rep("I.biome==='rock'?c.setHSL(.08,.03,.32+rnd()*.15):","I.biome==='crystal'?c.setHSL(.7,.14,.48+rnd()*.2):I.biome==='rock'?c.setHSL(.08,.03,.32+rnd()*.15):")
# only the first five islands have Gunnhild's sister stones
rep("  {const p=landSpot(I,(x,z,h)=>h>1.5&&h<9&&slopeAt(x,z)<.35&&Math.hypot(x-Y.x,z-Y.z)>14","  if(RUNE_IDS.includes(I.id)){const p=landSpot(I,(x,z,h)=>h>1.5&&h<9&&slopeAt(x,z)<.35&&Math.hypot(x-Y.x,z-Y.z)>14")
rep("const RIDDLES2={","const RUNE_ISLES=ISLANDS.filter(I=>I.rune);\nconst RIDDLES2={")
rep("function syncQuests(){for(const I of ISLANDS)I.rune","function syncQuests(){for(const I of RUNE_ISLES)I.rune")
rep("if(n>=ISLANDS.length){Q.runes.s=2;","if(n>=RUNE_ISLES.length){Q.runes.s=2;")
rep("n+' von '+ISLANDS.length+' Steinen","n+' von '+RUNE_ISLES.length+' Steinen")
rep("for(const I of ISLANDS){const r=I.rune;addStatic(","for(const I of RUNE_ISLES){const r=I.rune;addStatic(")
rep("${r.lit.length} von ${ISLANDS.length} Steinen","${r.lit.length} von ${RUNE_ISLES.length} Steinen")
rep("const un=ISLANDS.filter(I=>!ru.lit.includes(I.id));","const un=RUNE_ISLES.filter(I=>!ru.lit.includes(I.id));")
rep("(${ru.lit.length}/${ISLANDS.length})","(${ru.lit.length}/${RUNE_ISLES.length})")
rep("steps:()=>[...ISLANDS.map(I=>['Schwesterstein auf '","steps:()=>[...RUNE_ISLES.map(I=>['Schwesterstein auf '")

# looks and builders
rep("""    intro:'Hallgerd Funkenhand schmiedet am Fuß des Feuerbergs.""",r"""    intro:'Hallgerd Funkenhand schmiedet am Fuß des Feuerbergs.""")
rep("""und vor dem Glutwurm, der in der Hitze schläft.'}};""",r"""und vor dem Glutwurm, der in der Hitze schläft.'},
  saebel:{stall:['#a33a2a','#f2ead6'],metal:'#3a3530',flag:['#15151a','#f2ead6'],sub:'Piraten und Goldschätze',
    intro:'Einauge Olaf handelt hier mit Diebesgut und stellt keine Fragen. Am anderen Ende der Bucht lagert Käpt\'n Rotbart, und seine Piraten bewachen einen Berg aus Gold.'},
  schaedel:{stall:['#2a2d33','#d8d0b8'],metal:'#5a5f66',flag:['#15151a','#d8d0b8'],sub:'Knochenpiraten und ein Totenkopf aus Stein',
    intro:'Papagei-Pia verkauft hier unheimliche Ausrüstung. Hinter dem großen Totenkopffelsen hausen die Knochenpiraten von Käpt\'n Knochenhand.'},
  burg:{stall:['#2f5b9b','#e8c45a'],metal:'#cfd5da',flag:['#2f5b9b','#e8c45a'],sub:'Die Burg der Königin',
    intro:'Hinter den Mauern von Sturmwacht herrscht Königin Sigrun. Ritter Gunnar verkauft die beste Rüstung des Nordens. Hinter der Burg lagert ein Schwarzer Ritter mit seinen Söldnern.'},
  funkel:{stall:['#6b4a9b','#e8f4ff'],metal:'#bfe9ff',flag:['#6b4a9b','#8ff4ff'],sub:'Kristall-, Rubin- und Diamantbucht',
    intro:'Edda Edelstein schleift hier Edelsteine. In drei Buchten wachsen Kristalle, Rubine und Diamanten. In der Diamantbucht schläft ein Kristalldrache.'},
  ulfsvik:{stall:['#2f6a9b','#e8c45a'],metal:'#a9b0b6',flag:['#2f6a9b','#e8c45a'],sub:'Das Nachbardorf',
    intro:'Ulfsvik ist das Dorf von Jarl Ulfgar. Seit hundert Jahren streiten Ulfsvik und Fjordheim darüber, wer die stärkeren Wikinger hat.'}};""")
rep("const amberMat=M('#f2a531'",r"""const RUNE_IDS=['bernstein','rabenfels','frost','trollwald','glutholm'];
const goldM=M('#f0c040',{emissive:'#6a4a00'});
const SKULL_TEX=canvasTex(128,100,(x,w,h)=>{x.fillStyle='#141416';x.fillRect(0,0,w,h);x.fillStyle='#f2efe6';x.strokeStyle='#f2efe6';x.lineWidth=9;x.lineCap='round';
  x.beginPath();x.moveTo(34,72);x.lineTo(94,88);x.moveTo(94,72);x.lineTo(34,88);x.stroke();x.beginPath();x.arc(64,40,23,0,7);x.fill();x.fillRect(52,52,24,14);
  x.fillStyle='#141416';for(const ex of[55,73]){x.beginPath();x.arc(ex,40,6,0,7);x.fill();}x.beginPath();x.moveTo(64,46);x.lineTo(60,54);x.lineTo(68,54);x.fill();for(let i=0;i<3;i++)x.fillRect(57+i*6,60,2,6);});
function pirateFlag(x,z,h){flag(x,z,'#141416','#141416',h);const f=flags[flags.length-1].m;f.material.map=SKULL_TEX;f.material.needsUpdate=true;}
function goldPile(x,z,s){const g=new T.Group();g.add(mesh(new T.ConeGeometry(.6*s,.5*s,10),goldM,0,.25*s,0));
  for(let i=0;i<9;i++){const a=rnd()*6.28,r=(.4+rnd()*.5)*s,c=mesh(new T.CylinderGeometry(.12,.12,.03,10),goldM,Math.cos(a)*r,.03+rnd()*.05,Math.sin(a)*r);c.rotation.set(rnd()*.5,0,rnd()*.5);g.add(c);}
  for(let i=0;i<2;i++)g.add(mesh(new T.OctahedronGeometry(.08,0),M('#ff3050',{emissive:'#600010'}),(rnd()-.5)*.5*s,.4*s,(rnd()-.5)*.5*s));put(g,x,z,rnd()*6);addSolid(x,z,.5*s);}
function skullRock(x,z,face){const g=new T.Group(),rk=S('#cfc8b4'),dk=M('#15130f');
  const head=mesh(new T.SphereGeometry(3.6,18,14),rk,0,3.5,0);head.scale.set(1,1.05,.95);g.add(head);g.add(mesh(new T.BoxGeometry(4.6,1.6,3.4),rk,0,1.1,1.1));
  for(const s of[-1,1]){const e=mesh(new T.SphereGeometry(1.05,14,10),dk,s*1.35,3.9,2.85);e.scale.z=.5;g.add(e);}
  const n=mesh(new T.ConeGeometry(.55,1.1,3),dk,0,2.7,3.2);n.rotation.x=Math.PI;g.add(n);
  g.add(mesh(new T.BoxGeometry(3.4,.5,.2),dk,0,1.25,2.82));for(let i=0;i<6;i++)g.add(mesh(new T.BoxGeometry(.45,.55,.3),S('#efe9d8'),-1.4+i*.56,1.72,2.76));
  put(g,x,z,face);addSolid(x,z,3.7);}
// a stone castle with a gate facing local +z; returns a local-to-world mapper
function castle(cx,cz,rot){
  const g=new T.Group(),H=5.2,T2=1.3,hs=11,gw=3.4,stoneT=l=>TM(texRep('stone',Math.max(.4,l/2.4),H/2.4)),roofM=S('#8a2f2a');
  const cs=Math.cos(rot),sn=Math.sin(rot),W=(lx,lz)=>[cx+lx*cs+lz*sn,cz-lx*sn+lz*cs];
  const wall=(x0,z0,x1,z1)=>{const l=Math.hypot(x1-x0,z1-z0),ry=-Math.atan2(z1-z0,x1-x0),m=mesh(new T.BoxGeometry(l,H,T2),stoneT(l),(x0+x1)/2,H/2,(z0+z1)/2);m.rotation.y=ry;g.add(m);
    for(let s=.6;s<l-.3;s+=1.25){const k=s/l,b=mesh(new T.BoxGeometry(.7,.7,T2+.1),stoneT(1),x0+(x1-x0)*k,H+.35,z0+(z1-z0)*k);b.rotation.y=ry;g.add(b);}
    for(let s=0;s<=l;s+=1){const k=s/l,[wx,wz]=W(x0+(x1-x0)*k,z0+(z1-z0)*k);addSolid(wx,wz,.85);}};
  wall(-hs,-hs,hs,-hs);wall(-hs,-hs,-hs,hs);wall(hs,-hs,hs,hs);wall(-hs,hs,-gw/2,hs);wall(gw/2,hs,hs,hs);
  g.add(mesh(new T.BoxGeometry(gw+.4,1.4,T2+.2),stoneT(gw),0,H-.7,hs));
  for(let i=0;i<6;i++)g.add(mesh(new T.BoxGeometry(.08,1.1,.08),IRON,-gw/2+.35+i*(gw-.7)/5,H-1.95,hs+.5));g.add(mesh(new T.BoxGeometry(gw,.08,.08),IRON,0,H-2.45,hs+.5));
  const tower=(x,z,r,h)=>{g.add(mesh(new T.CylinderGeometry(r,r*1.08,h,14),TM(texRep('stone',r*2.4,h/2.4)),x,h/2,z));
    for(let i=0;i<10;i++){const a=i/10*Math.PI*2;g.add(mesh(new T.BoxGeometry(.5,.6,.5),stoneT(1),x+Math.cos(a)*(r-.15),h+.3,z+Math.sin(a)*(r-.15)));}
    g.add(mesh(new T.ConeGeometry(r*1.25,r*1.6,14),roofM,x,h+.6+r*.8,z));const [wx,wz]=W(x,z);addSolid(wx,wz,r+.2);};
  for(const sx of[-1,1])for(const sz of[-1,1])tower(sx*hs,sz*hs,2.2,8);
  for(const s of[-1,1])tower(s*(gw/2+1),hs+.3,1.3,6.6);
  {const k=6.5,kh=10,kz=-3.5;g.add(mesh(new T.BoxGeometry(k,kh,k),TM(texRep('stone',k/2.4,kh/2.4)),0,kh/2,kz));
   for(const [sx,sz] of [[-1,0],[1,0],[0,-1],[0,1]])for(let i=0;i<5;i++){const t=(i-2)*1.35;g.add(mesh(new T.BoxGeometry(.6,.6,.6),stoneT(1),sx?sx*k/2:t,kh+.3,(sz?sz*k/2:t)+kz));}
   g.add(mesh(new T.BoxGeometry(1.6,2.4,.1),'#3a2616',0,1.2,kz+k/2+.03));
   for(const s of[-1,1])g.add(mesh(new T.BoxGeometry(.35,.9,.1),'#15130f',s*1.9,6.5,kz+k/2+.03));
   g.add(mesh(new T.PlaneGeometry(1.6,3),M('#2f5b9b',{side:T.DoubleSide}),0,7.6,kz+k/2+.05));
   const [wx,wz]=W(0,kz);addSolid(wx,wz,3.9);}
  for(const x of[-6,6]){g.add(mesh(new T.PlaneGeometry(1.2,2.4),M('#2f5b9b',{side:T.DoubleSide}),x,H-1.6,hs+T2/2+.03));g.add(mesh(new T.CircleGeometry(.3,12),M('#e8c45a',{side:T.DoubleSide}),x,H-1.4,hs+T2/2+.05));}
  {g.add(mesh(new T.CylinderGeometry(.9,.95,.8,12,1,true),TM(texRep('stone',2,.4),'#ffffff',{side:T.DoubleSide}),5.5,.4,4));const [wx,wz]=W(5.5,4);addSolid(wx,wz,1);}
  put(g,cx,cz,rot);return W;}
// a cove of rocks with glowing gems inside, open towards `face`
const GEM={kristall:{c:'#8ff4ff',e:'#2aa8c8',n:'Kristall'},rubin:{c:'#ff3050',e:'#8a0018',n:'Rubin'},diamant:{c:'#f4fbff',e:'#7fa8ff',n:'Diamant'}};
function gemCove(x,z,kind,face,big){
  const G=GEM[kind],gm=new T.MeshBasicMaterial({color:G.c,toneMapped:false}),gm2=M(G.c,{emissive:G.e}),rk=M('#7d7890'),rr=big?6.4:4.8;
  for(let i=0;i<14;i++){const a=face+Math.PI*.3+i/13*Math.PI*1.4,s=1+rnd()*.7,px=x+Math.sin(a)*rr,pz=z+Math.cos(a)*rr;
    const m=mesh(jitter(new T.DodecahedronGeometry(1.1*s,0),.2,i+Math.round(x*3)),rk,px,groundH(px,pz)+.6*s,pz);m.scale.y=1.4+rnd()*.6;m.rotation.set(rnd(),rnd()*3,rnd());stat.add(m);addSolid(px,pz,1.05*s);}
  for(let i=0,n=0;i<40&&n<(big?8:6);i++){const a=rnd()*6.28,r=1.6+rnd()*(rr-2.8),px=x+Math.sin(a)*r,pz=z+Math.cos(a)*r;if(big&&r<2.8)continue;if(!freeOfSolids(px,pz,.6))continue;n++;
    const g=new T.Group();for(let j=0;j<4;j++){const hh=.5+rnd()*.9,c=new T.Mesh(new T.OctahedronGeometry(.22+rnd()*.12,0),j%2?gm:gm2);c.scale.set(1,hh/.3,1);c.position.set((rnd()-.5)*.5,hh*.45,(rnd()-.5)*.5);c.rotation.set((rnd()-.5)*.6,rnd()*3,(rnd()-.5)*.6);c.castShadow=true;g.add(c);}
    put(g,px,pz,rnd()*6);addSolid(px,pz,.45);emitters.push({k:'gem',x:px,y:groundH(px,pz)+.6,z:pz,a:rnd(),c:new T.Color(G.c)});}
  const spots=[];
  for(let k=0;k<300&&spots.length<(kind==='diamant'?2:3);k++){const a=rnd()*6.28,r=1.3+rnd()*(rr-2.5),px=x+Math.sin(a)*r,pz=z+Math.cos(a)*r;if(big&&r<2.4)continue;
    if(freeOfSolids(px,pz,.55)&&groundH(px,pz)>.3&&spots.every(s=>Math.hypot(s.x-px,s.z-pz)>1.4))spots.push({x:px,z:pz});}
  while(spots.length<(kind==='diamant'?2:3))spots.push({x:x+Math.sin(face)*(rr+1.5)+spots.length,z:z+Math.cos(face)*(rr+1.5)});
  reserved.push({x,z,r:rr+1.5});return {x,z,kind,spots,r:rr};}
const amberMat=M('#f2a531'""")
rep("""      put(g,p.x,p.z,rnd()*6);addSolid(p.x,p.z,.45);}
  }
  // the island's rune stone""",r"""      put(g,p.x,p.z,rnd()*6);addSolid(p.x,p.z,.45);}
  }else if(I.id==='saebel'){
    around(4,'pirat',4,9);sp.push({type:'rotbart',x:bx,z:bz});
    for(const a of [toC+1.7,toC-1.7]){const x=C.x+Math.sin(a)*5.8,z=C.z+Math.cos(a)*5.8;if(groundH(x,z)>.8&&freeOfSolids(x,z,1.8))tent(x,z,faceTo(x,z,C.x,C.z),'#a33a2a');}
    campfire(C.x+Math.sin(toC)*6.8,C.z+Math.cos(toC)*6.8,.45);
    {const a=toC+Math.PI*.75;pirateFlag(C.x+Math.sin(a)*4,C.z+Math.cos(a)*4,5.5);}
    for(let k=0;k<3;k++){const a=toC+Math.PI+(k-1)*.8;goldPile(C.x+Math.sin(a)*2.4,C.z+Math.cos(a)*2.4,.8+rnd()*.5);}
    for(let k=0;k<5;k++){const a=toC+2.4+k*.35,x=C.x+Math.sin(a)*7.2,z=C.z+Math.cos(a)*7.2;if(freeOfSolids(x,z,.8)&&groundH(x,z)>.6){if(k%2)barrel(x,z);else crate(x,z,.8);}}
    {const [ax,az]=at(-9.5,7.5);pirateFlag(ax,az,4.5);}
    I.wreck='pirate';
  }else if(I.id==='schaedel'){
    around(4,'knochenpirat',4,9);sp.push({type:'knochenhand',x:bx,z:bz});
    {const a=toC+Math.PI,x=C.x+Math.sin(a)*7,z=C.z+Math.cos(a)*7;skullRock(x,z,faceTo(x,z,C.x,C.z));I.skull={x,z};}
    {const a=toC+Math.PI*.6;pirateFlag(C.x+Math.sin(a)*4.5,C.z+Math.cos(a)*4.5,5);}
    for(const s of[-1,1]){const a=toC+Math.PI+s*.95;goldPile(C.x+Math.sin(a)*2.6,C.z+Math.cos(a)*2.6,1);}
    const boneM=S('#e8e2cf');
    for(let k=0;k<14;k++){const p=landSpot(I,(x,z,h)=>h>.5&&h<6&&away(x,z,10)&&freeOfSolids(x,z,.6));if(!p)continue;const g=new T.Group();
      const b=mesh(new T.CylinderGeometry(.05,.05,.7,5),boneM,0,.06,0);b.rotation.z=Math.PI/2;g.add(b);
      for(const s of[-1,1])g.add(mesh(new T.SphereGeometry(.08,6,5),boneM,s*.36,.06,.05),mesh(new T.SphereGeometry(.08,6,5),boneM,s*.36,.06,-.05));
      if(k%3===0)g.add(mesh(new T.SphereGeometry(.17,8,6),boneM,.1,.15,.25));put(g,p.x,p.z,rnd()*6);}
    {const [ax,az]=at(-9.5,7.5);pirateFlag(ax,az,4.5);}
    I.wreck='ghost';
  }else if(I.id==='burg'){
    const c=I.flc,face=faceTo(c.x,c.z,Y.x,Y.z),W=castle(c.x,c.z,face);I.castle={x:c.x,z:c.z,face,W};reserved.push({x:c.x,z:c.z,r:18});
    around(3,'soeldner',4,9);sp.push({type:'schwarzritter',x:bx,z:bz});
    for(const a of [toC+1.8,toC-1.8]){const x=C.x+Math.sin(a)*5.5,z=C.z+Math.cos(a)*5.5;if(groundH(x,z)>1&&freeOfSolids(x,z,1.8))tent(x,z,faceTo(x,z,C.x,C.z),'#26262c');}
    {const a=toC+Math.PI*.7;flag(C.x+Math.sin(a)*4.2,C.z+Math.cos(a)*4.2,'#1c1c22','#5a2a6b',4.5);}
    for(const s of[-1,1]){const [ax,az]=W(s*4,16.5);torch(ax,az);}
  }else if(I.id==='funkel'){
    sp.push({type:'kristalldrache',x:bx,z:bz});around(2,'kristallechse',5,9);
    for(let k=0;k<3;k++){const p=landSpot(I,(x,z,h)=>h>.8&&h<3&&away(x,z,20)&&Math.hypot(x-C.x,z-C.z)>16&&freeOfSolids(x,z,1));if(p)sp.push({type:'kristallechse',x:p.x,z:p.z});}
    I.coves=[];
    for(const kind of ['kristall','rubin']){const ok=(x,z,h,d)=>h>1.1&&h<6&&slopeAt(x,z)<.5&&away(x,z,d)&&Math.hypot(x-C.x,z-C.z)>17&&I.coves.every(c=>Math.hypot(x-c.x,z-c.z)>17)&&freeOfSolids(x,z,4.6);
      const p=landSpot(I,(x,z,h)=>ok(x,z,h,16))||landSpot(I,(x,z,h)=>ok(x,z,h,11));if(p)I.coves.push(gemCove(p.x,p.z,kind,faceTo(p.x,p.z,Y.x,Y.z)));}
    I.coves.push(gemCove(C.x,C.z,'diamant',toC,true));
  }else if(I.id==='ulfsvik'){
    around(4,'grauwolf',4,9);sp.push({type:'graufell',x:bx,z:bz});
    const c=I.flc,face=faceTo(c.x,c.z,Y.x,Y.z),dx=Math.sin(face),dz=Math.cos(face),L2=(u,v)=>[c.x+dx*u+dz*v,c.z+dz*u-dx*v];
    I.vil={x:c.x,z:c.z};I.L2=L2;reserved.push({x:c.x,z:c.z,r:18});
    campfire(c.x,c.z,.8);REST.push({x:c.x,z:c.z,r:12});SAFE.push({x:c.x,z:c.z,r:18});
    {const [hx,hz]=L2(-11,0);longhouse(hx,hz,11,6,3,faceTo(hx,hz,c.x,c.z),{seed:21});}
    for(const [u,v,s] of [[-4,-12.5,22],[-4,12.5,23],[6.5,-11.5,24],[6.5,11.5,25]]){const [hx,hz]=L2(u,v);longhouse(hx,hz,7,4.4,2.3,faceTo(hx,hz,c.x,c.z),{seed:s});}
    for(const [u,v] of [[-4,-4.5],[-4,4.5],[3,-5],[3,5]]){const [tx,tz]=L2(u,v);torch(tx,tz);}
    {const [ax,az]=L2(-6,-7.5);flag(ax,az,'#2f6a9b','#e8c45a',5);}
    {const [ax,az]=L2(2,8.2);barrel(ax,az);const [bx2,bz2]=L2(3,9.4);crate(bx2,bz2,.8);const [cx2,cz2]=L2(-1,-8.5);sack(cx2,cz2);}
    {let tx=I.pk[0][0],tz=I.pk[0][1],th=-9;for(let a=0;a<6.28;a+=.4)for(let r=0;r<5;r+=1){const x=I.pk[0][0]+Math.cos(a)*r,z=I.pk[0][1]+Math.sin(a)*r,h=groundH(x,z);if(h>th){th=h;tx=x;tz=z;}}
     const g=new T.Group();for(let k=0;k<8;k++){const lg=mesh(new T.CylinderGeometry(.12,.14,1.6,6),WOOD2,Math.cos(k*.8)*.35,.75,Math.sin(k*.8)*.35);lg.rotation.set(Math.sin(k*.8)*.35,0,-Math.cos(k*.8)*.35);g.add(lg);}
     g.add(mesh(new T.CylinderGeometry(.9,1,.3,10),TM(texRep('stone',1,.3)),0,.1,0));put(g,tx,tz,0);addSolid(tx,tz,.9);I.beacon={x:tx,z:tz,y:th};reserved.push({x:tx,z:tz,r:3});}
  }
  // the island's rune stone""")
# beached pirate ship and a ghostly wreck
rep("raiderShip.position.set(shoreX+9,0,CAMP.z+3);raiderShip.rotation.y=Math.PI*.55;",r"""raiderShip.position.set(shoreX+9,0,CAMP.z+3);raiderShip.rotation.y=Math.PI*.55;
for(const I of ISLANDS){if(!I.wreck)continue;let best=null;
  for(let k=0;k<3000&&!best;k++){const a=rnd()*6.28,r=I.r*(.6+rnd()*.5),x=I.x+Math.cos(a)*r,z=I.z+Math.sin(a)*r,h=groundH(x,z);
    if(h<.2||h>1||Math.hypot(x-I.yard.x,z-I.yard.z)<24||onPier(x,z,10)||Math.hypot(x-I.chest.x,z-I.chest.z)<13||!freeOfSolids(x,z,5))continue;best={x,z};}
  if(!best)continue;const ghost=I.wreck==='ghost',s=ghost?longship('#8a8d91','#5a5f66',['#3a3d42','#5a5f66'],'#7a7a78'):longship('#15151a','#a33a2a',['#15151a','#a33a2a'],'#6a5a50');
  const up=Math.atan2(I.x-best.x,I.z-best.z);s.position.set(best.x,groundH(best.x,best.z)-.4,best.z);s.rotation.set(ghost?.1:-.04,up,ghost?.3:.12);
  for(const u of[-3.8,-1.3,1.3,3.8])addSolid(best.x+Math.sin(up)*u,best.z+Math.cos(up)*u,1.6);reserved.push({x:best.x,z:best.z,r:7});I.ship=best;}""")
# glowing gem particles
rep("    else if(e.k==='volcano'){","    else if(e.k==='gem'){while(e.a>.5){e.a-=.5;glow.emit(e.x+R()*.5,e.y+rnd()*.6,e.z+R()*.5,R()*.1,.3+rnd()*.3,R()*.1,.9+rnd()*.5,.12,.02,1,e.c,0,.5);}}\n    else if(e.k==='volcano'){")
