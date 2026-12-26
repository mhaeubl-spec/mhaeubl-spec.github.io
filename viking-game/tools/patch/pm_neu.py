# Neu-Fjordheim: a new settlement of Fjordheim's people, with a palisade, an unfinished hall,
# fields, fish racks, sheep and a quest to finish the village and defend it from sea raiders.
rep("""peaks:[[-15,0,16,230],[-6,-17,7,130],[-6,17,7,130]],silver:280}];""",r"""peaks:[[-15,0,16,230],[-6,-17,7,130],[-6,17,7,130]],silver:280},
  {id:'neu',name:'Neu-Fjordheim',x:152,z:196,r:46,biome:'meadow',seed:12.4,base:2.4,flat:2.2,fl:[-4,20,0],peaks:[[-28,-20,8,180],[-26,22,6,160],[8,-30,3,100]],silver:240}];""")
rep("""Hinter dem Berg schläft Goldschuppe, ein Drache auf einem Berg aus Gold.'}};""",r"""Hinter dem Berg schläft Goldschuppe, ein Drache auf einem Berg aus Gold.'},
  neu:{stall:['#8c2f25','#e0b13a'],metal:'#a9b0b6',flag:['#8c2f25','#e0b13a'],sub:'Die neue Siedlung',
    intro:'Solveig und eine Gruppe Siedler aus Fjordheim haben hier ein neues Dorf gegründet, mit Palisade, Feldern und Schafen. Nur die große Halle ist noch nicht fertig. Und hinter den Hügeln lagern Seeräuber.'}};""")
# sheep can belong to another pen than the home village's
rep("s.tx=PEN.x+Math.cos(a)*r;s.tz=PEN.z+Math.sin(a)*r;","const pn=s.pen||PEN,rr=s.pen?r*.55:r;s.tx=pn.x+Math.cos(a)*rr;s.tz=pn.z+Math.sin(a)*rr;")
# builders
rep("const amberMat=M('#f2a531'",r"""// a ring of sharpened stakes with a gate gap facing `gate` (an angle)
function palisade(cx,cz,R,gate,gw,skip){const pts=[],step=.44,n=Math.round(2*Math.PI*R/step),half=gw/2/R;
  for(let i=0;i<n;i++){const a=i/n*Math.PI*2;let d=Math.atan2(Math.sin(a-gate),Math.cos(a-gate));if(Math.abs(d)<half)continue;
    const x=cx+Math.sin(a)*R,z=cz+Math.cos(a)*R;if(skip(x,z))continue;pts.push([x,z,3+rnd()*.5]);}
  const wm=TM(texRep('planks',.5,1.2),'#a07a50'),post=new T.InstancedMesh(new T.CylinderGeometry(.21,.23,1,7),wm,pts.length),tip=new T.InstancedMesh(new T.ConeGeometry(.21,.55,7),M('#8a6a44'),pts.length),mx=new T.Matrix4();
  pts.forEach(([x,z,h],i)=>{const y=groundH(x,z)-.3;mx.makeScale(1,h,1).setPosition(x,y+h/2,z);post.setMatrixAt(i,mx);mx.makeTranslation(x,y+h+.27,z);tip.setMatrixAt(i,mx);});
  for(const im of[post,tip]){im.castShadow=im.receiveShadow=true;scene.add(im);} // instanced meshes stay out of the baked scenery
  for(let i=0;i<pts.length;i+=3)addSolid(pts[i][0],pts[i][1],.55);
  // inner walkway beam and the gate
  const gx=cx+Math.sin(gate)*R,gz=cz+Math.cos(gate)*R,g=new T.Group();
  for(const s of[-1,1]){g.add(mesh(new T.CylinderGeometry(.32,.36,4.6,8),wm,s*(gw/2+.15),2.3,0));const h=mesh(new T.ConeGeometry(.2,.7,4),'#8c2f25',s*(gw/2+.15),4.9,0);g.add(h);
    const door=mesh(new T.BoxGeometry(gw/2-.1,3,.18),TM(texRep('planks',.8,1.2)),0,1.6,0);door.position.set(s*(gw/2+.1)+s*0,1.6,s*0);door.geometry.translate(-s*(gw/4-.05),0,0);door.position.set(s*(gw/2+.1),1.6,.2);door.rotation.y=s*1.35;g.add(door);}
  g.add(mesh(new T.BoxGeometry(gw+1.1,.4,.45),wm,0,4.1,0));
  {const c=canvasTex(64,32,(x,w,h)=>{x.fillStyle='#8c2f25';x.fillRect(0,0,w,h);x.fillStyle='#e0b13a';x.font='bold 13px serif';x.textAlign='center';x.fillText('ᚾᚠ',w/2,21);});g.add(mesh(new T.PlaneGeometry(1.6,.8),M('#ffffff',{map:c,side:T.DoubleSide}),0,3.5,.25));}
  put(g,gx,gz,gate);for(const s of[-1,1])addSolid(gx+Math.cos(gate)*s*(gw/2+.15),gz-Math.sin(gate)*s*(gw/2+.15),.5);
  return {gx,gz};}
function watchtower(x,z,rot){const g=new T.Group(),wm=WOOD2;
  for(const [px,pz] of[[-1.1,-1.1],[1.1,-1.1],[-1.1,1.1],[1.1,1.1]])g.add(mesh(new T.CylinderGeometry(.13,.15,5.6,6),wm,px,2.8,pz));
  g.add(mesh(new T.BoxGeometry(2.9,.18,2.9),TM(texRep('planks',1.2,1.2)),0,4.3,0));
  for(const [w,d,px,pz] of[[2.9,.08,0,1.4],[2.9,.08,0,-1.4],[.08,2.9,1.4,0],[.08,2.9,-1.4,0]])g.add(mesh(new T.BoxGeometry(w,.9,d),TM(texRep('planks',1,.4)),px,4.85,pz));
  const roof=mesh(new T.ConeGeometry(2.3,1.6,4),TM(texRep('thatch',1.5,1)),0,6.5,0);roof.rotation.y=Math.PI/4;g.add(roof);
  for(let k=0;k<6;k++)g.add(mesh(new T.BoxGeometry(.7,.06,.12),wm,1.25,.5+k*.65,0));
  put(g,x,z,rot);addSolid(x,z,1.5);}
function fishRack(x,z,rot){const g=new T.Group(),wm=WOOD2,fm=S('#a9b4bc');
  for(const s of[-1.3,1.3])for(const k of[-1,1]){const p=mesh(new T.CylinderGeometry(.05,.06,2.2,5),wm,s,1,k*.35);p.rotation.x=k*.33;g.add(p);}
  const bar=mesh(new T.CylinderGeometry(.05,.05,2.9,5),wm,0,2,0);bar.rotation.z=Math.PI/2;g.add(bar);
  for(let i=0;i<9;i++){const f=new T.Group(),b=mesh(new T.SphereGeometry(.09,6,5),fm,0,0,0);b.scale.set(.6,2.6,1.3);f.add(b);const t=mesh(new T.ConeGeometry(.08,.14,3),fm,0,-.28,0);t.rotation.x=Math.PI;f.add(t);
    f.position.set(-1.15+i*.29,1.68,(i%2)*.06-.03);f.rotation.z=(rnd()-.5)*.2;g.add(f);}
  put(g,x,z,rot);addSolid(x,z,.9);}
function cropField(x,z,rot,w,d,col){const g=new T.Group();g.add(mesh(new T.BoxGeometry(w,.08,d),'#6b4a2e',0,.04,0));
  const rows=Math.floor(d/.8),per=Math.floor(w/.45),im=new T.InstancedMesh(new T.ConeGeometry(.16,.6,5),M(col),rows*per),mx=new T.Matrix4();let k=0;
  for(let r=0;r<rows;r++){g.add(mesh(new T.BoxGeometry(w-.2,.12,.32),'#5a3d24',0,.1,-d/2+.4+r*.8));
    for(let i=0;i<per;i++){const s=.8+rnd()*.5;mx.makeScale(s,s,s).setPosition(-w/2+.25+i*.45,.38*s,-d/2+.4+r*.8);im.setMatrixAt(k++,mx);}}
  for(const s of[-1,1]){const fe=mesh(new T.BoxGeometry(w+.4,.08,.08),WOOD2,0,.6,s*(d/2+.2));g.add(fe);}
  for(const [px,pz] of[[-w/2-.2,-d/2-.2],[w/2+.2,-d/2-.2],[-w/2-.2,d/2+.2],[w/2+.2,d/2+.2]])g.add(mesh(new T.CylinderGeometry(.06,.07,.9,5),WOOD2,px,.45,pz));
  put(g,x,z,rot);g.updateMatrixWorld(true);for(let i=0;i<k;i++){im.getMatrixAt(i,mx);mx.premultiply(g.matrixWorld);im.setMatrixAt(i,mx);}im.castShadow=true;scene.add(im);}
function hallFrame(x,z,rot,len,wid){const g=new T.Group(),wm=WOOD2,bm=TM(texRep('planks',.4,1.5),'#c8a070');
  g.add(mesh(new T.BoxGeometry(len+.6,.5,wid+.6),TM(texRep('stone',(len+.6)/2.5,.35)),0,.08,0));
  const H=3.3,A=6.2;
  for(let i=0;i<5;i++){const px=-len/2+i*len/4;for(const s of[-1,1])g.add(mesh(new T.BoxGeometry(.28,H,.28),bm,px,H/2+.3,s*wid/2));}
  for(const s of[-1,1])g.add(mesh(new T.BoxGeometry(len,.26,.3),bm,0,H+.35,s*wid/2));
  for(let i=0;i<3;i++){const px=-len/2+i*len/4,rl=Math.hypot(wid/2,A-H);for(const s of[-1,1]){const r=mesh(new T.BoxGeometry(.18,rl,.18),bm,px,(H+A)/2+.3,s*wid/4);r.rotation.x=s*Math.atan2(wid/2,A-H);g.add(r);}}
  g.add(mesh(new T.BoxGeometry(len/2+.4,.24,.24),bm,-len/4,A+.3,0));
  {const sl=Math.hypot(wid/2,A-H),th=mesh(new T.BoxGeometry(len/2-.6,.25,sl),TM(texRep('thatch',2,1.2)),-len/4-.3,(H+A)/2+.42,-wid/4-.05);th.rotation.x=-Math.atan2(wid/2,A-H);g.add(th);}
  for(let i=0;i<3;i++){const px=len/2-1-i*1.6;g.add(mesh(new T.BoxGeometry(.5,.1,wid+.4),wm,px,1.8,0));}
  for(const [px,pz] of[[len/2+1,-wid/2-1],[len/2+1,wid/2+1],[len/2-2,wid/2+1]]){g.add(mesh(new T.CylinderGeometry(.07,.08,4.2,5),wm,px,2.1,pz));}
  g.add(mesh(new T.BoxGeometry(.25,.1,wid+2.2),wm,len/2+1,2.6,0));g.add(mesh(new T.BoxGeometry(3.2,.08,.6),TM(texRep('planks',1,.3)),len/2-.6,2.65,wid/2+1));
  for(let k=0;k<5;k++){const lg=mesh(new T.CylinderGeometry(.2,.2,3.2,8),TM(texRep('planks',.3,1.2),'#9a7550'),-len/2-1.6,.25+Math.floor(k/3)*.38,-1+(k%3)*.42+(k>2?.2:0));lg.rotation.z=Math.PI/2;lg.rotation.y=Math.PI/2;g.add(lg);}
  put(g,x,z,rot,scene);return g;} // kept out of the baked scenery so it can disappear when the hall is finished
const amberMat=M('#f2a531'""")
rep("  }\n  // the island's rune stone",r"""  }else if(I.id==='neu'){
    // sea raiders camp behind the hills, guarding the island's chest
    const VC=I.flc,outV=(x,z,d)=>Math.hypot(x-VC.x,z-VC.z)>d;
    for(let k=0,m=0;k<200&&m<3;k++){const a=rnd()*6.28,r=4+rnd()*6,x=C.x+Math.cos(a)*r,z=C.z+Math.sin(a)*r;if(groundH(x,z)<1||slopeAt(x,z)>.6||!freeOfSolids(x,z,1)||!outV(x,z,21))continue;sp.push({type:'seeraeuber',x,z});m++;}
    sp.push({type:'sturmfaust',x:bx,z:bz});
    for(const a of [toC+1.7,toC-1.7]){const x=C.x+Math.sin(a)*5.6,z=C.z+Math.cos(a)*5.6;if(groundH(x,z)>.8&&freeOfSolids(x,z,1.8)&&outV(x,z,20))tent(x,z,faceTo(x,z,C.x,C.z),'#1c2a3a');}
    {const x=C.x+Math.sin(toC)*6.5,z=C.z+Math.cos(toC)*6.5;if(outV(x,z,19))campfire(x,z,.45);}
    {const a=toC+Math.PI*.7,x=C.x+Math.sin(a)*4.2,z=C.z+Math.cos(a)*4.2;if(outV(x,z,18))flag(x,z,'#1c2a3a','#c9ced2',4.5);}
    // the village inside a palisade, its gate facing the harbour
    const c=I.flc,face=faceTo(c.x,c.z,Y.x,Y.z),dx=Math.sin(face),dz=Math.cos(face),L2=(u,v)=>[c.x+dx*u+dz*v,c.z+dz*u-dx*v];
    I.vil={x:c.x,z:c.z};I.L2=L2;I.palR=16;reserved.push({x:c.x,z:c.z,r:18});
    const gate=palisade(c.x,c.z,16,face,4,(x,z)=>Math.hypot(x-C.x,z-C.z)<5||!freeOfSolids(x,z,.2));I.gate=gate;
    campfire(c.x,c.z,.8);REST.push({x:c.x,z:c.z,r:10});
    const hx0=L2(-7.5,0),hrot=faceTo(hx0[0],hx0[1],c.x,c.z);
    I.hallFrame=hallFrame(hx0[0],hx0[1],hrot,11,6);
    I.hall=longhouse(hx0[0],hx0[1],11,6,3.2,hrot,{seed:31,wood:false});stat.remove(I.hall);scene.add(I.hall);I.hall.visible=false;I.hallEm=emitters.pop();
    {const g=new T.Group();g.add(mesh(new T.CylinderGeometry(.08,.1,7,6),WOOD,0,3.5,0));
      const cl=canvasTex(96,128,(x,w,h)=>{x.fillStyle='#8c2f25';x.fillRect(0,0,w,h);x.fillStyle='#e0b13a';x.fillRect(0,h*.42,w,h*.16);x.fillRect(w*.42,0,w*.16,h);x.strokeStyle='#e0b13a';x.lineWidth=4;x.strokeRect(4,4,w-8,h-8);});
      g.add(mesh(new T.PlaneGeometry(1.5,2),M('#ffffff',{map:cl,side:T.DoubleSide}),.8,5.8,0));const [bx2,bz2]=L2(-3.6,-4.4);put(g,bx2,bz2,face,scene);I.banner=g;g.visible=false;}
    for(const [u,v,s] of [[-2.5,-10.5,32],[-2.5,10.5,33],[5.5,-10,34],[5.5,10,35]]){const [x,z]=L2(u,v);longhouse(x,z,6.4,4.2,2.3,faceTo(x,z,c.x,c.z),{seed:s});}
    for(const [u,v] of [[-3.4,-4.2],[2.6,-4.4],[2.6,4.4],[10.8,-2.6],[10.8,2.6]]){const [tx,tz]=L2(u,v);torch(tx,tz);}
    {const [x,z]=L2(12.4,4.6);watchtower(x,z,face);}
    for(const s of[-1,1]){const [x,z]=L2(-10,s*8.6);fishRack(x,z,face+Math.PI/2);}
    {const [px,pz]=L2(10.2,-6.4);I.pen={x:px,z:pz};const g=new T.Group();
      for(let k=0;k<14;k++){const a=k/14*Math.PI*2;g.add(mesh(new T.CylinderGeometry(.05,.06,.9,5),WOOD2,Math.cos(a)*2.3,.45,Math.sin(a)*2.3));
        const a2=(k+.5)/14*Math.PI*2,rl=mesh(new T.BoxGeometry(1.06,.07,.06),WOOD2,Math.cos(a2)*2.28,.62,Math.sin(a2)*2.28);rl.rotation.y=-a2+Math.PI/2;g.add(rl);
        if(k%2===0)addSolid(px+Math.cos(a)*2.3,pz+Math.sin(a)*2.3,.2);}
      put(g,px,pz,0);}
    {const [ax,az]=L2(1.6,7.4);barrel(ax,az);const [bx3,bz3]=L2(2.6,8.2);crate(bx3,bz3,.8);const [sx,sz]=L2(-1,-7.4);sack(sx,sz);}
    // fields outside the palisade
    I.fields=[];
    for(let k=0;k<2;k++){const p=landSpot(I,(x,z,h)=>h>1.2&&slopeAt(x,z)<.14&&Math.hypot(x-c.x,z-c.z)>22&&away(x,z,14)&&Math.hypot(x-C.x,z-C.z)>14&&freeOfSolids(x,z,4.6)&&I.fields.every(f=>Math.hypot(f.x-x,f.z-z)>10));
      if(p){cropField(p.x,p.z,faceTo(p.x,p.z,c.x,c.z),6,6,k?'#c9a840':'#6f9a3a');reserved.push({x:p.x,z:p.z,r:5});I.fields.push(p);}}
    // spots for the quest's roof beams, in the woods outside
    I.beams=[];for(let k=0;k<400&&I.beams.length<4;k++){const p=landSpot(I,(x,z,h)=>h>1.4&&h<8&&slopeAt(x,z)<.45&&Math.hypot(x-c.x,z-c.z)>20&&away(x,z,14)&&Math.hypot(x-C.x,z-C.z)>16&&freeOfSolids(x,z,1)&&I.beams.every(b=>Math.hypot(b.x-x,b.z-z)>8));if(p)I.beams.push(p);}
    while(I.beams.length<4){const a=I.beams.length*1.6;I.beams.push({x:c.x+Math.sin(a)*22,z:c.z+Math.cos(a)*22});}
  }
  // the island's rune stone""")
# enemies
rep("  else if(d.model==='clizard')",r"""  else if(d.model==='searaider')m=viking({tunic:'#3a4a5a',pants:'#2a2622',trim:'#8a8d91',helmet:'horn',helmetC:'#4a4f55',beard:'#5a3a22',hair:'#3a2a1a',cape:'#1c2a3a',fur:'#4a4440',shield:['#1c2a3a','#c9ced2'],weapon:'axe',girth:1.3});
  else if(d.model==='raidchief')m=viking({tunic:'#1c2a3a',pants:'#15151a',armor:'#5a6068',armorT:'#c9ced2',helmet:'wing',helmetC:'#5a6068',wingC:'#c9ced2',beard:'#2a1a10',hair:'#2a1a10',cape:'#3a1a1a',fur:'#2a2622',shield:['#1c2a3a','#c9ced2'],weapon:'sword',girth:1.5,scale:d.scale>1?1:1.25});
  else if(d.model==='clizard')""")
rep("""title:'Goldschuppe der Hortdrache',starY:1.1,barY:3.4}};""",r"""title:'Goldschuppe der Hortdrache',starY:1.1,barY:3.4},
  seeraeuber:{hp:240,dmg:28,speed:3.9,walk:1.2,reach:1.9,rate:1.2,aggro:13,leash:24,xp:115,coin:1,silver:[9,14],r:.55,respawn:90,model:'searaider',starY:2.35,barY:2.6},
  angreifer:{hp:240,dmg:26,speed:4,walk:1.4,reach:1.9,rate:1.2,aggro:42,leash:80,xp:115,coin:1,silver:[9,14],r:.55,model:'searaider',starY:2.35,barY:2.6},
  raidfuehrer:{hp:650,dmg:34,speed:3.7,walk:1.3,reach:2.2,rate:1.3,aggro:42,leash:80,xp:300,coin:1,silver:[50,50],r:.8,heavy:true,armor:true,model:'raidchief',starY:2.35,barY:3.2},
  sturmfaust:{hp:1250,dmg:40,speed:3.4,walk:1.1,reach:2.4,rate:1.35,aggro:14,leash:26,xp:600,coin:1,silver:[150,150],r:.9,heavy:true,armor:true,boss:true,scale:1.15,model:'raidchief',title:'Hrafn Sturmfaust',starY:2.35,barY:3.5}};""")
# items, trader, islanders
rep("""Jeder Schlag klingt wie eine Glocke.'}};""",r"""Jeder Schlag klingt wie eine Glocke.'},
  siedlerschwert:{slot:'weapon',name:'Siedlerschwert',price:560,atk:54,crit:8,w:['sword',{blade:'#dfe5ea',fuller:'#9aa3aa',guard:'#e0b13a',grip:'#8c2f25',len:1.15}],c:'#dfe5ea',d:'Geschmiedet nach Astas altem Muster, mit einem roten Griff wie zu Hause.'},
  siedlerhelm:{slot:'helm',name:'Siedlerhelm',price:480,def:32,hp:40,look:{helmet:'horn',helmetC:'#a9b0b6'},c:'#a9b0b6',d:'Die Hörner sind etwas kürzer, damit man unter niedrigen Dächern arbeiten kann.'},
  wollmantel:{slot:'chest',name:'Wollmantel mit Kettenhemd',price:600,def:46,hp:90,look:{armor:'#8c2f25',armorT:'#e0b13a'},c:'#8c2f25',d:'Außen Wolle von den eigenen Schafen, innen Eisenringe.'},
  wanderstiefel:{slot:'boots',name:'Wanderstiefel',price:460,def:22,spd:24,look:{boots:'#5a3d2a',cuff:'#e0b13a'},c:'#5a3d2a',d:'Mit diesen Stiefeln sind die Siedler von Fjordheim bis hierher gelaufen. Fast.'},
  pionierring:{slot:'ring',name:'Pionierring',price:500,atk:18,crit:11,c:'#c9a33f',d:'Jeder Siedler bekam einen, als das Schiff ablegte.'},
  hammeramulett:{slot:'amulet',name:'Hammeramulett',price:560,hp:110,regen:4,look:{amulet:'#c9a33f'},c:'#c9a33f',d:'Ein kleiner Hammer aus Bronze. Soll vor Stürmen schützen.'},
  herzamulett:{slot:'amulet',name:'Herz von Neu-Fjordheim',price:700,hp:160,regen:5,crit:6,look:{amulet:'#e0b13a'},c:'#e0b13a',d:'Solveigs Dank: ein Bernsteinherz mit den Runen beider Dörfer.'}};""")
rep("""  ulfsvik:{key:'brynja',""",r"""  neu:{key:'tove',name:'Tove die Händlerin',look:{skin:'#efc6a8',hair:'#d8a050',tunic:'#2f5b86',apron:'#e6dcc2',braids:true,ribbon:'#8c2f25',cheeks:true},
    extra:{key:'gisli',name:'Gisli der Zimmermann',look:{tunic:'#6b4a2e',hair:'#8b4a1f',beard:'#8b4a1f',apron:'#4a3a28',girth:1.3,weapon:'axe'},
      lines:['Ich habe jedes Haus hier gebaut. Nur die große Halle nicht. Dafür fehlen mir die langen Balken.','Torvald wollte mitkommen und beim Bauen helfen. Wir haben ihm gesagt, das Schiff ist voll. Mit ihm allein.','Ein Dach ist wie ein Hut für ein Haus. Ohne Hut wird es nass. Das ist Zimmermannsweisheit.']}},
  ulfsvik:{key:'brynja',""")
rep("""  brokk:{name:'Brokk der Zwergenschmied',""",r"""  tove:{name:'Tove die Händlerin',wares:['siedlerschwert','siedlerhelm','wollmantel','wanderstiefel','pionierring','hammeramulett'],
    hello:()=>'Willkommen in Neu-Fjordheim! Ich bin Tove. Wir sind erst seit einem Sommer hier, aber mein Stand ist schon voll. Alles mitgebracht oder selbst gemacht.',
    news:()=>Q.neu.s>=7?'Die große Halle steht, das Banner weht! Neu-Fjordheim ist jetzt ein richtiges Dorf. Bald ist es größer als das alte. Sag das aber nicht Bjarke.':beaten('sturmfaust')?'Hrafn Sturmfaust ist besiegt! Jetzt können wir endlich wieder ruhig schlafen.':'Hinter den Hügeln lagern Seeräuber. Ihr Anführer heißt Hrafn Sturmfaust. Solveig sagt, sie warten nur auf einen Grund, uns anzugreifen.'},
  brokk:{name:'Brokk der Zwergenschmied',""")
# quest state, hooks, journal
rep("erz:{s:0,got:[]}}","erz:{s:0,got:[]},neu:{s:0,got:[]}}",2)
rep("Q.erz=Q.erz||{s:0,got:[]};","Q.erz=Q.erz||{s:0,got:[]};Q.neu=Q.neu||{s:0,got:[]};Q.neu.got=Q.neu.got||[];")
rep("function updateQuests(dt,t){updateQuests3(dt,t);updateQuests4();","function updateQuests(dt,t){updateQuests3(dt,t);updateQuests4();updateQuests5();")
rep("questEntries3(L);questEntries4(L);","questEntries3(L);questEntries4(L);questEntries5(L);")
rep("syncTrollNPC();syncQuests3();}","syncTrollNPC();syncQuests3();syncQuests5();}")
rep("for(const e of enemies){scene.remove(e.m.g);e.bar.remove();}enemies=[];respawns=[];","for(const e of enemies){scene.remove(e.m.g);e.bar.remove();}enemies=[];respawns=[];neuWave=null;")
rep("['Hol dir den Zwergenhammer bei Eitri',Q.erz.s>=5]]}];",r"""['Hol dir den Zwergenhammer bei Eitri',Q.erz.s>=5]]},
  {n:'Neu-Fjordheim',w:'Neu-Fjordheim und Fjordheim',st:()=>Q.neu.s===0?0:Q.neu.s>=7?2:1,steps:()=>[[`Dachbalken für die große Halle (${Math.min(4,Q.neu.got.length)}/4)`,Q.neu.s>=2],['Bring die Balken zu Solveig',Q.neu.s>=3],['Hol das alte Banner von Häuptling Bjarke in Fjordheim',Q.neu.s>=4],['Bring das Banner zu Solveig',Q.neu.s>=5],['Verteidige Neu-Fjordheim gegen die Seeräuber',Q.neu.s>=6],['Feiere mit Solveig die neue Halle',Q.neu.s>=7]]}];""")
rep("/* ---------------- Erzholm: gold and silver ---------------- */",r"""/* ---------------- Neu-Fjordheim ---------------- */
const NEU=ISL('neu');let neuWave=null,solveigNPC;
{const L2=NEU.L2;
  {const [x,z]=L2(-3.2,2.8);solveigNPC=addNPC('solveig','Solveig die Gründerin',x,z,{skin:'#efc6a8',hair:'#e8c86a',tunic:'#8c2f25',cape:'#2f5b86',fur:'#e6dcc2',collar:true,braids:true,ribbon:'#e0b13a',helmet:'plain',helmetC:'#a9b0b6',weapon:'axe'},
    {face:faceTo(x,z,NEU.vil.x,NEU.vil.z),marker:()=>[0,2,4,6].includes(Q.neu.s)?(Q.neu.s?'?':'!'):'',act:solveigTalk});}
  {const [x,z]=L2(2,-3);addNPC('ylva','Klein-Ylva',x,z,{tunic:'#c9762a',hair:'#f0c060',braids:true,cheeks:true,ribbon:'#2f5b86',scale:.62},{wander:6,act(){say('Klein-Ylva',pick(['Ich bin die Erste, die in Neu-Fjordheim geboren wurde! Na gut, ich bin auf dem Schiff geboren. Aber kurz vor der Ankunft!','Unsere Schafe heißen Wolke, Flocke und Bjarke. Bjarke ist das dickste.','Wenn ich groß bin, gründe ich Neu-Neu-Fjordheim.']));}});}
  for(let i=0;i<3;i++){const s=sheepModel(),a=i*2.1,x=NEU.pen.x+Math.cos(a)*1,z=NEU.pen.z+Math.sin(a)*1;s.g.position.set(x,groundH(x,z),z);scene.add(s.g);sheep.push({s,tx:x,tz:z,t:rnd()*4,ph:rnd()*6,pen:NEU.pen});}
  NEU.beams.forEach((p,i)=>{const g=new T.Group(),lg=mesh(new T.CylinderGeometry(.2,.22,3,8),TM(texRep('planks',.3,1.2),'#9a7550'),0,.22,0);lg.rotation.z=Math.PI/2;g.add(lg);
    for(const s of[-1,1])g.add(mesh(new T.CircleGeometry(.2,8),M('#d8b88a'),s*1.51,.22,0).rotateY(s*Math.PI/2));
    addPick(p.x,p.z,g,()=>Q.neu.s===1&&!Q.neu.got.includes(i),()=>{Q.neu.got.push(i);sfx('quest');fxDust(p.x,groundH(p.x,p.z),p.z,12);floatText(p.x,groundH(p.x,p.z)+1.4,p.z,'Dachbalken!','big');
      if(Q.neu.got.length>=4){Q.neu.s=2;toast('Alle Dachbalken gefunden','Bring sie zu Solveig nach Neu-Fjordheim.');}else toast('Dachbalken gefunden',`Noch ${4-Q.neu.got.length} Balken.`);save();},false);});}
// Bjarke at home gives the old banner
{const ch=npcs.chief,act0=ch.act,mk0=ch.marker;
  ch.marker=()=>Q.neu.s===3?'?':mk0();
  ch.act=function(){if(Q.neu.s!==3)return act0.call(this);
    say('Häuptling Bjarke','Solveig schickt dich? Neu-Fjordheim, ha! Ich habe ja gesagt, das klappt nie. Und jetzt bauen sie eine große Halle? Größer als unsere? ...Na gut. Ein neues Dorf braucht den Segen des alten. Nimm unser altes Banner. Es hat schon über meinem Großvater geweht. Und sag Solveig: Unsere Halle ist trotzdem schöner.',[
      {t:'Ich bringe es ihr!',f:()=>{Q.neu.s=4;sfx('quest');toast('Das alte Banner von Fjordheim','Bring es zu Solveig nach Neu-Fjordheim.');save();}}]);};}
function syncQuests5(){const done=Q.neu.s>=7;NEU.hall.visible=done;NEU.hallFrame.visible=!done;NEU.banner.visible=done;
  const i=emitters.indexOf(NEU.hallEm);if(done&&i<0)emitters.push(NEU.hallEm);else if(!done&&i>=0)emitters.splice(i,1);}
function spawnNeuWave(){const g=NEU.gate,c=NEU.vil,ox=(g.gx-c.x)/NEU.palR,oz=(g.gz-c.z)/NEU.palR;neuWave=[];
  for(let k=0;k<5;k++){const d=8+rnd()*5,s=(k-2)*2.4;let x=g.gx+ox*d+oz*s,z=g.gz+oz*d-ox*s;if(groundH(x,z)<.4){x=g.gx+ox*5+oz*s*.5;z=g.gz+oz*5-ox*s*.5;}neuWave.push(spawnEnemy('angreifer',x,z));}
  neuWave.push(spawnEnemy('raidfuehrer',g.gx+ox*12,g.gz+oz*12));sfx('howl');}
function solveigTalk(){const n=Q.neu;
  if(n.s===0)return say('Solveig die Gründerin','Eira! Aus dem alten Fjordheim! Willkommen in Neu-Fjordheim. Wir sind letzten Sommer hergesegelt und haben alles selbst gebaut: die Palisade, die Häuser, die Felder. Nur unsere große Halle ist nicht fertig. Gisli braucht noch vier lange Dachbalken. Wir haben sie im Wald geschlagen, aber dort lagern jetzt Seeräuber, und keiner traut sich hin. Holst du sie?',[
    {t:'Ich hole die Balken!',f:()=>{n.s=1;n.got=[];questStart('Neu-Fjordheim','Hol die vier Dachbalken aus dem Wald vor der Palisade von Neu-Fjordheim.');}},{t:'Vielleicht später.'}]);
  if(n.s===1)return say('Solveig die Gründerin',`Du hast ${n.got.length} von 4 Balken. Sie liegen im Wald draußen vor der Palisade. Und pass auf die Seeräuber auf.`);
  if(n.s===2)return say('Solveig die Gründerin','Alle vier Balken! Gisli hämmert schon. Aber eine Sache fehlt noch: Ein neues Dorf braucht den Segen des alten. Häuptling Bjarke hat das alte Banner von Fjordheim. Wenn es über unserer Halle weht, ist Neu-Fjordheim ein richtiges Dorf. Segelst du nach Hause und fragst ihn? Er ist ein bisschen beleidigt, dass wir weggezogen sind.',[
    {t:'Ich frage Bjarke!',f:()=>{n.s=3;sfx('quest');toast('Zurück nach Fjordheim','Hol das alte Banner von Häuptling Bjarke.');save();}}]);
  if(n.s===3)return say('Solveig die Gründerin','Bjarke ist in Fjordheim, bei seinem Haus in der Dorfmitte. Er murrt bestimmt ein bisschen, aber er gibt es dir. Er hat ein weiches Herz unter dem großen Bart.');
  if(n.s===4)return say('Solveig die Gründerin','Das alte Banner! Bjarke hat es wirklich hergegeben! Komm, wir hängen es sofort ... Hörst du das? Ein Horn! Die Seeräuber! Sie haben gesehen, dass wir feiern, und greifen das Tor an! Eira, hilf uns!',[
    {t:'Zum Tor!',f:()=>{n.s=5;save();spawnNeuWave();toast('Angriff auf Neu-Fjordheim!','Besiege die Seeräuber vor dem Tor der Palisade.');}}]);
  if(n.s===5)return say('Solveig die Gründerin','Die Seeräuber sind am Tor! Schnell!');
  if(n.s===6)return say('Solveig die Gründerin','Sie sind geflohen! Du hast Neu-Fjordheim gerettet. Und schau: Während du gekämpft hast, haben Gisli und die anderen das Dach fertig gedeckt. Das Banner hängt über der Halle. Heute Abend feiern wir! Nimm dieses Bernsteinherz. Es trägt die Runen beider Dörfer, des alten und des neuen.',[
    {t:'Auf Neu-Fjordheim!',f:()=>{n.s=7;syncQuests5();fxSparkle(NEU.vil.x,groundH(NEU.vil.x,NEU.vil.z)+2,NEU.vil.z,40,new T.Color('#e0b13a'),4);giveItem('herzamulett');P.coins+=250;questDone('Neu-Fjordheim','Die große Halle steht und das Banner weht. Solveig schenkt dir das Herz von Neu-Fjordheim und 250 Silber.',420);}}]);
  return say('Solveig die Gründerin',pick(['Seit die Halle steht, kommen jede Woche neue Siedler. Bald brauchen wir eine zweite Palisade.','Bjarke hat einen Brief geschickt. Er will zu Besuch kommen. Mit seinem eigenen Stuhl.','Ohne dich wäre Neu-Fjordheim nur ein Haufen Holz mit Zaun drumherum.']));}
function updateQuests5(){const n=Q.neu;if(n.s!==5)return;
  if(!neuWave&&mode==='play'&&Math.hypot(P.pos.x-NEU.vil.x,P.pos.z-NEU.vil.z)<48)spawnNeuWave();
  if(neuWave&&neuWave.every(e=>e.dead)){n.s=6;neuWave=null;sfx('level');toast('Die Seeräuber fliehen!','Neu-Fjordheim ist gerettet. Sprich mit Solveig.');save();}}
function questEntries5(L){const n=Q.neu;
  if(n.s===1){const m=NEU.beams.map((b,i)=>({...b,i})).filter(b=>!n.got.includes(b.i));let b=m[0];for(const p of m)if(Math.hypot(p.x-P.pos.x,p.z-P.pos.z)<Math.hypot(b.x-P.pos.x,b.z-P.pos.z))b=p;
    L.push(['Neu-Fjordheim',`Hol die Dachbalken aus dem Wald (${n.got.length}/4)`,b?tgt('neu',b):null]);}
  if(n.s===2)L.push(['Neu-Fjordheim','Bring die Balken zu Solveig',tgt('neu',solveigNPC.pos)]);
  if(n.s===3)L.push(['Neu-Fjordheim','Hol das alte Banner von Häuptling Bjarke in Fjordheim',tgt('fjordheim',npcs.chief.pos)]);
  if(n.s===4)L.push(['Neu-Fjordheim','Bring das Banner zu Solveig',tgt('neu',solveigNPC.pos)]);
  if(n.s===5){const left=neuWave?neuWave.filter(e=>!e.dead):[];L.push(['Neu-Fjordheim',neuWave?`Besiege die Seeräuber am Tor (${left.length} übrig)`:'Eile nach Neu-Fjordheim, die Seeräuber greifen an!',left[0]?left[0].m.g.position:tgt('neu',NEU.gate.gx!==undefined?{x:NEU.gate.gx,z:NEU.gate.gz}:NEU.vil)]);}
  if(n.s===6)L.push(['Neu-Fjordheim','Feiere mit Solveig die neue Halle',tgt('neu',solveigNPC.pos)]);}

/* ---------------- Erzholm: gold and silver ---------------- */""")
rep("window.__fj={OREP,","window.__fj={NEU,get neuWave(){return neuWave},get solveig(){return solveigNPC},OREP,")
rep("die Gold- und Silberminen von Erzholm.","die Gold- und Silberminen von Erzholm und der Aufbau von Neu-Fjordheim.")
rep("zu elf Inseln mit","zu zwölf Inseln mit")
