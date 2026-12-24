# Erzholm: the gold and silver mining island, with two mines, rails, a dwarf forge, a hoard dragon and a quest.
rep("""peaks:[[-22,12,9,200],[-6,-26,4,140]],silver:160}];""",r"""peaks:[[-22,12,9,200],[-6,-26,4,140]],silver:160},
  {id:'erz',name:'Erzholm',x:-158,z:198,r:42,biome:'mine',seed:11.8,base:2.6,flat:2.3,peaks:[[-15,0,16,230],[-6,-17,7,130],[-6,17,7,130]],silver:280}];""")
rep("    snow:{wet:'#8f8a80'","    mine:{wet:'#6a6258',sand:'#b0a084',g1:'#7f9055',g2:'#677a40',dry:'#9c9064',rock:'#6f655a',dirt:'#7a6248',s0:.5,s1:.9,h0:7,hk:.8,top:1.2},\n    snow:{wet:'#8f8a80'")
rep("crystal:{pine:[.08,14],birch:[.06,10],bush:[.25,40],tuft:400,rock:70}};","crystal:{pine:[.08,14],birch:[.06,10],bush:[.25,40],tuft:400,rock:70},mine:{pine:[.1,20],birch:[.05,8],bush:[.2,30],tuft:350,rock:95}};")
rep("I.biome==='crystal'?c.setHSL(.7,.14,.48+rnd()*.2):","I.biome==='crystal'?c.setHSL(.7,.14,.48+rnd()*.2):I.biome==='mine'?c.setHSL(.07,.12,.36+rnd()*.16):")
rep("b==='skull'?[96-k*20,100-k*20,80-k*15]:","b==='skull'?[96-k*20,100-k*20,80-k*15]:b==='mine'?[128-k*25,118-k*22,96-k*18]:")
rep("""wer die stärkeren Wikinger hat.'}};""",r"""wer die stärkeren Wikinger hat.'},
  erz:{stall:['#8a6a2a','#e8e2cf'],metal:'#d8dde2',flag:['#3a3530','#f0c040'],sub:'Gold- und Silberminen',
    intro:'Im Berg von Erzholm liegen eine Goldmine und eine Silbermine. Der Zwergenschmied Brokk verkauft hier Waffen aus Gold und Silber. Hinter dem Berg schläft Goldschuppe, ein Drache auf einem Berg aus Gold.'}};""")
# the hammer model takes colours now
rep("q.add(new T.CylinderGeometry(.032,.036,.7,7),'#5b3b1f',0,0,.24,Math.PI/2).add(new T.BoxGeometry(.18,.18,.3),'#55595e',0,0,.6);",
    "q.add(new T.CylinderGeometry(.032,.036,.7,7),c.haft||'#5b3b1f',0,0,.24,Math.PI/2).add(new T.BoxGeometry(.18,.18,.3),c.head||'#55595e',0,0,.6);if(c.band)q.add(new T.BoxGeometry(.19,.19,.07),c.band,0,0,.6);")
# builders: mine portal, rails, cart and forge
rep("const amberMat=M('#f2a531'",r"""const ORE={gold:{c:'#ffd23a',e:'#8a5a00',n:'Golderz'},silber:{c:'#eef4ff',e:'#6a7a90',n:'Silbererz'}};
function oreCluster(kind,s=1){const O=ORE[kind],g=new T.Group(),m1=new T.MeshBasicMaterial({color:O.c,toneMapped:false}),m2=M(O.c,{emissive:O.e});
  for(let j=0;j<5;j++){const c=new T.Mesh(new T.OctahedronGeometry((.09+rnd()*.07)*s,0),j%2?m1:m2);c.position.set((rnd()-.5)*.35*s,(.05+rnd()*.15)*s,(rnd()-.5)*.35*s);c.rotation.set(rnd()*3,rnd()*3,rnd()*3);g.add(c);}return g;}
function minePortal(x,z,face){const g=new T.Group(),wd=WOOD2;
  g.add(mesh(new T.BoxGeometry(2.6,3,2.4),'#120f0c',0,1.5,-1.1));
  for(const s of[-1,1]){const p=mesh(new T.BoxGeometry(.32,3,.32),wd,s*1.35,1.5,0);p.rotation.z=s*.05;g.add(p);}
  g.add(mesh(new T.BoxGeometry(3.4,.36,.4),wd,0,3.05,0));g.add(mesh(new T.BoxGeometry(3.1,.22,.3),wd,0,2.7,.1));
  for(let i=0;i<9;i++){const a=-.2+i/8*(Math.PI+.4),r=2.3+rnd()*.4,rk=mesh(jitter(new T.DodecahedronGeometry(.8+rnd()*.5,0),.2,i+7),S('#6f655a'),Math.cos(a)*r,Math.sin(a)*r*1.1+.2,-.6-rnd()*.5);g.add(rk);}
  put(g,x,z,face);for(const s of[-1,1])addSolid(x+Math.cos(face)*s*1.6-Math.sin(face)*.6,z-Math.sin(face)*s*1.6-Math.cos(face)*.6,.6);}
function rails(pts){const rail=M('#5a5f66'),sl=WOOD2;
  for(let i=0;i<pts.length-1;i++){const [x0,z0]=pts[i],[x1,z1]=pts[i+1],y0=groundH(x0,z0)+.12,y1=groundH(x1,z1)+.12,l=Math.hypot(x1-x0,z1-z0),a=Math.atan2(x1-x0,z1-z0),px=Math.cos(a),pz=-Math.sin(a);
    const s=mesh(new T.BoxGeometry(1.4,.1,.26),sl,(x0+x1)/2,(y0+y1)/2-.06,(z0+z1)/2);s.rotation.y=a;stat.add(s);
    for(const k of[-.45,.45]){const r=mesh(new T.BoxGeometry(.07,.08,Math.hypot(l,y1-y0)+.02),rail,(x0+x1)/2+px*k,(y0+y1)/2+.02,(z0+z1)/2+pz*k);r.rotation.order='YXZ';r.rotation.y=a;r.rotation.x=-Math.atan2(y1-y0,l);stat.add(r);}}}
function mineCart(x,z,face,kind){const g=new T.Group(),wd=TM(texRep('planks',.6,.4)),ir=IRON;
  const tub=new T.Group();tub.add(mesh(new T.BoxGeometry(1.1,.12,1.5),wd,0,.45,0));
  for(const [w,d,px,pz] of [[1.1,.08,0,.73],[1.1,.08,0,-.73],[.08,1.5,.53,0],[.08,1.5,-.53,0]]){tub.add(mesh(new T.BoxGeometry(w,.6,d),wd,px,.78,pz));}
  for(const pz of[-.6,.6])tub.add(mesh(new T.BoxGeometry(1.16,.08,.06),ir,0,1.05,pz));g.add(tub);
  for(const sx of[-.5,.5])for(const sz of[-.5,.5]){const w=mesh(new T.CylinderGeometry(.2,.2,.08,12),ir,sx,.22,sz);w.rotation.z=Math.PI/2;g.add(w);}
  const ore=oreCluster(kind,2.2);ore.position.y=.95;g.add(ore);const heap=mesh(new T.SphereGeometry(.5,10,6),S('#5a5048'),0,.95,0);heap.scale.set(1,.45,1.3);g.add(heap);
  put(g,x,z,face);addSolid(x,z,.9);}
function forge(x,z,face){const g=new T.Group(),st=TM(texRep('stone',1.2,1));
  g.add(mesh(new T.BoxGeometry(2.4,1.6,2),st,0,.8,0));g.add(mesh(new T.CylinderGeometry(.45,.6,2.6,10),st,.5,2.8,-.4));
  const mouth=mesh(new T.PlaneGeometry(.9,.6),new T.MeshBasicMaterial({color:'#ff7a20',toneMapped:false}),0,.75,1.01);g.add(mouth);
  for(const [px,pz] of[[-1.6,1.4],[1.6,1.4],[-1.6,-1.4],[1.6,-1.4]])g.add(mesh(new T.CylinderGeometry(.09,.1,3.1,6),WOOD2,px,1.55,pz));
  const roof=mesh(new T.BoxGeometry(3.8,.14,3.4),TM(texRep('planks',1.5,1.3)),0,3.15,0);roof.rotation.x=.12;g.add(roof);
  {const a=new T.Group();a.add(mesh(new T.BoxGeometry(.4,.55,.4),'#3a3530',0,.28,0));a.add(mesh(new T.BoxGeometry(.75,.22,.32),IRON,0,.66,0));const h=mesh(new T.ConeGeometry(.12,.35,8),IRON,.5,.66,0);h.rotation.z=-Math.PI/2;a.add(h);a.position.set(-.4,0,2.3);g.add(a);}
  {const b=mesh(new T.CylinderGeometry(.35,.32,.6,12),TM(texRep('planks',1,.4)),1.3,.3,2.1);g.add(b);g.add(mesh(new T.CircleGeometry(.3,12),M('#2a4a5a'),1.3,.61,2.1).rotateX(-Math.PI/2));}
  put(g,x,z,face);addSolid(x,z,1.6);
  const cs=Math.cos(face),sn=Math.sin(face),W=(lx,lz)=>[x+lx*cs+lz*sn,z-lx*sn+lz*cs];
  {const [ax,az]=W(-.4,2.3);addSolid(ax,az,.4);const [bx,bz]=W(1.3,2.1);addSolid(bx,bz,.4);}
  {const [fx,fz]=W(0,1.1);emitters.push({k:'forge',x:fx,y:groundH(fx,fz)-.3,z:fz,a:0});const [sx,sz]=W(.5,-.4);emitters.push({k:'chimney',x:sx,y:groundH(sx,sz)+4.2,z:sz,a:rnd()});}
  return W;}
const amberMat=M('#f2a531'""")
rep("  }\n  // the island's rune stone",r"""  }else if(I.id==='erz'){
    sp.push({type:'hortdrache',x:bx,z:bz});around(2,'goldechse',5,9);
    for(let k=0;k<3;k++){const p=landSpot(I,(x,z,h)=>h>1&&h<7&&away(x,z,16)&&Math.hypot(x-C.x,z-C.z)>14&&freeOfSolids(x,z,1));if(p)sp.push({type:'grubentroll',x:p.x,z:p.z});}
    // the dwarves' forge beside the yard
    let F=landSpot(I,(x,z,h)=>h>1.5&&slopeAt(x,z)<.22&&Math.hypot(x-Y.x,z-Y.z)>10&&Math.hypot(x-Y.x,z-Y.z)<18&&!onPier(x,z,5)&&freeOfSolids(x,z,3.2))||landSpot(I,(x,z,h)=>h>1.2&&slopeAt(x,z)<.35&&away(x,z,9)&&freeOfSolids(x,z,3));
    F=F||{x:Y.x-I.dx*8,z:Y.z-I.dz*8};const fface=faceTo(F.x,F.z,Y.x,Y.z),FW=forge(F.x,F.z,fface);I.forge={x:F.x,z:F.z,W:FW};reserved.push({x:F.x,z:F.z,r:5});
    // two mines in the mountain's flanks, each with ore veins, rails and a cart
    const pk=I.pk[0],toY=Math.atan2(Y.x-pk[0],Y.z-pk[1]);I.mines=[];
    for(const [kind,side] of [['gold',1],['silber',-1]]){let best=null;
      for(const da of [.95,.8,1.1,.65,1.25,.5,1.4])for(let d=5;d<24&&!best;d+=.5){const a=toY+side*da,x=pk[0]+Math.sin(a)*d,z=pk[1]+Math.cos(a)*d,h=groundH(x,z);
        if(h<2||h>9||slopeAt(x,z)<.2||!freeOfSolids(x,z,2.5)||Math.hypot(x-C.x,z-C.z)<17||Math.hypot(x-Y.x,z-Y.z)<9)continue;best={x,z};}
      if(!best){const a=toY+side*.9;best={x:pk[0]+Math.sin(a)*12,z:pk[1]+Math.cos(a)*12};}
      const mf=Math.atan2(best.x-pk[0],best.z-pk[1]),fx=Math.sin(mf),fz=Math.cos(mf);minePortal(best.x,best.z,mf);
      const mine={kind,x:best.x,z:best.z,face:mf,spots:[]};I.mines.push(mine);reserved.push({x:best.x+fx*3,z:best.z+fz*3,r:5});
      // ore veins: rocks studded with glowing ore beside the entrance
      for(const s of[-1,1]){const vx=best.x+fx*1.2+Math.cos(mf)*s*2.6,vz=best.z+fz*1.2-Math.sin(mf)*s*2.6;
        const g=new T.Group();g.add(mesh(jitter(new T.DodecahedronGeometry(1,0),.25,s+5),S('#6f655a'),0,.5,0));
        for(let j=0;j<4;j++){const o=oreCluster(kind,1.3),a=rnd()*6.28;o.position.set(Math.cos(a)*.75,.4+rnd()*.6,Math.sin(a)*.75);g.add(o);}
        put(g,vx,vz,rnd()*6);addSolid(vx,vz,1);emitters.push({k:'gem',x:vx,y:groundH(vx,vz)+.8,z:vz,a:rnd(),c:new T.Color(ORE[kind].c)});}
      // spots for the quest's ore, in front of the mine
      for(let k=0;k<300&&mine.spots.length<3;k++){const a=mf+(rnd()-.5)*2.2,r=2.6+rnd()*3.4,x=best.x+Math.sin(a)*r,z=best.z+Math.cos(a)*r;
        if(groundH(x,z)>.6&&freeOfSolids(x,z,.6)&&mine.spots.every(p=>Math.hypot(p.x-x,p.z-z)>1.5))mine.spots.push({x,z});}
      while(mine.spots.length<3)mine.spots.push({x:best.x+fx*(3+mine.spots.length*1.6),z:best.z+fz*(3+mine.spots.length*1.6)});
      // rails from the mine towards the forge, with a cart full of ore
      const pts=[];let x=best.x+fx*1.4,z=best.z+fz*1.4;const tx=F.x,tz=F.z;
      for(let i=0;i<26;i++){pts.push([x,z]);const dx=tx-x,dz=tz-z,dd=Math.hypot(dx,dz);if(dd<5)break;const k=i<3?0:Math.min(1,(i-2)/4),ux=(fx*(1-k)+dx/dd*k),uz=(fz*(1-k)+dz/dd*k),ul=Math.hypot(ux,uz);x+=ux/ul*1.2;z+=uz/ul*1.2;}
      rails(pts);mine.rails=pts;
      if(pts.length>5){const [cx,cz]=pts[4],[nx,nz]=pts[5];mineCart(cx,cz,Math.atan2(nx-cx,nz-cz),kind);}
      {const [lx,lz]=[best.x+fx*1.6+Math.cos(mf)*1.9,best.z+fz*1.6-Math.sin(mf)*1.9];torch(lx,lz);}}
    {const a=toC+Math.PI;for(let k=0;k<4;k++){const b=a+(k-1.5)*.55;goldPile(C.x+Math.sin(b)*2.6,C.z+Math.cos(b)*2.6,.9+rnd()*.5);}}
  }
  // the island's rune stone""")
rep("  else if(d.model==='clizard')",r"""  else if(d.model==='glizard')m=lizardModel('#e8b830','#9a6a10','#fff0a0','#ff4020');
  else if(d.model==='minetroll')m=viking(Object.assign({},TROLL_LOOK,{skin:'#8a8f86',hair:'#4a4a44',beard:'#4a4a44',tunic:'#5a4a3a',helmet:'plain',helmetC:'#6a6a62'}));
  else if(d.model==='clizard')""")
rep("""title:'Der Kristalldrache',starY:1.1,barY:3.2}};""",r"""title:'Der Kristalldrache',starY:1.1,barY:3.2},
  grubentroll:{hp:300,dmg:30,speed:3.3,walk:1,reach:2.3,rate:1.45,aggro:12,leash:22,xp:130,coin:1,silver:[10,16],r:.9,heavy:true,respawn:100,model:'minetroll',starY:3.2,barY:3.4},
  goldechse:{hp:240,dmg:28,speed:4.3,walk:1.3,reach:1.8,rate:1.1,aggro:12,leash:20,xp:120,coin:1,silver:[12,18],r:.7,beast:true,respawn:90,model:'glizard',starY:1.1,barY:1.3},
  hortdrache:{hp:1450,dmg:44,speed:3.7,walk:1.1,reach:3.1,rate:1.4,aggro:14,leash:22,xp:680,coin:1,silver:[180,180],r:1.7,beast:true,heavy:true,boss:true,scale:2.8,model:'glizard',title:'Goldschuppe der Hortdrache',starY:1.1,barY:3.4}};""")
rep("""d:'Jarl Ulfgars Helm. Ein Zeichen der Freundschaft zwischen Ulfsvik und Fjordheim.'}};""",r"""d:'Jarl Ulfgars Helm. Ein Zeichen der Freundschaft zwischen Ulfsvik und Fjordheim.'},
  goldklinge:{slot:'weapon',name:'Goldklinge',price:640,atk:58,crit:10,w:['sword',{blade:'#ffd23a',fuller:'#c89a20',guard:'#eef4ff',grip:'#3a3530',len:1.2}],c:'#ffd23a',d:'Gold ist eigentlich zu weich für Schwerter. Brokk sagt, das ist ein Zwergengeheimnis.'},
  silberaxt:{slot:'weapon',name:'Silberaxt',price:600,atk:60,crit:7,w:['axe',{head:'#eef4ff',haft:'#3a2a22',socket:'#ffd23a'}],c:'#eef4ff',d:'Glänzt wie der Mond über dem Fjord.'},
  silberhelm:{slot:'helm',name:'Silberhelm',price:520,def:34,hp:50,look:{helmet:'wing',helmetC:'#e0e6ee',wingC:'#ffffff'},c:'#e0e6ee',d:'Mit Flügeln aus getriebenem Silber.'},
  goldpanzer:{slot:'chest',name:'Goldpanzer',price:680,def:52,hp:100,look:{armor:'#e8b830',armorT:'#eef4ff'},c:'#e8b830',d:'Man sieht dich schon von der Nachbarinsel aus.'},
  silberstiefel:{slot:'boots',name:'Silberstiefel',price:500,def:24,spd:22,look:{boots:'#c9d0d8',cuff:'#ffd23a'},c:'#c9d0d8',d:'Leicht wie Federn, hart wie Silber.'},
  goldring:{slot:'ring',name:'Zwergengoldring',price:540,atk:20,crit:12,c:'#ffd23a',d:'In der Innenseite steht etwas auf Zwergisch. Vermutlich der Preis.'},
  silberamulett:{slot:'amulet',name:'Silbermond-Amulett',price:600,hp:120,regen:4,look:{amulet:'#eef4ff'},c:'#eef4ff',d:'Eine silberne Mondsichel, die im Dunkeln leuchtet.'},
  zwergenhammer:{slot:'weapon',name:'Zwergenhammer',price:750,atk:68,crit:10,glow:true,w:['hammer',{head:'#ffd23a',haft:'#3a2a22',band:'#eef4ff'}],c:'#ffd23a',d:'Von Eitri aus Gold, Silber und Drachenglut geschmiedet. Jeder Schlag klingt wie eine Glocke.'}};""")
rep("""  ulfsvik:{key:'brynja',""",r"""  erz:{key:'brokk',name:'Brokk der Zwergenschmied',look:{skin:'#e0a880',hair:'#8a3a1a',beard:'#c8501a',tunic:'#5a4a3a',apron:'#2f2b2a',helmet:'plain',helmetC:'#ffd23a',girth:1.7,scale:.72,weapon:'hammer'}},
  ulfsvik:{key:'brynja',""")
rep("""jemanden, der mutig genug ist.'}};""",r"""jemanden, der mutig genug ist.'},
  brokk:{name:'Brokk der Zwergenschmied',wares:['goldklinge','silberaxt','silberhelm','goldpanzer','silberstiefel','goldring','silberamulett'],
    hello:()=>'Willkommen auf Erzholm, Großgewachsene! Na gut, für eine Wikingerin bist du klein. Ich bin Brokk. Mein Bruder Eitri und ich schmieden aus dem Gold und Silber dieses Berges die schönsten Waffen der Welt.',
    news:()=>beaten('hortdrache')?'Goldschuppe ist besiegt? Dann gehört der Goldberg hinter dem Berg wieder uns Zwergen! Und ein bisschen dir. Ein ganz kleines bisschen.':'Hinter dem Berg schläft Goldschuppe, der Hortdrache, auf einem Haufen Gold. Er hat es uns gestohlen, Münze für Münze. Und in den Minen hausen Grubentrolle.'}};""")
# music: hammer-like taps on the mining island
rep("lava:{mode:'phrygian',sd:.32,drum:[.48,0,0,.24,.38,0,0,0]}};","lava:{mode:'phrygian',sd:.32,drum:[.48,0,0,.24,.38,0,0,0]},mine:{mode:'dorian',sd:.32,tap:[0,0,.09,0,0,0,.09,0]}};")

# quest: Gold und Silber
rep("wett:{s:0,done:[],race:0,t:0,rid:0}}","wett:{s:0,done:[],race:0,t:0,rid:0},erz:{s:0,got:[]}}",2)
rep("Q.wett.race=0;","Q.erz=Q.erz||{s:0,got:[]};Q.erz.got=Q.erz.got||[];Q.wett.race=0;")
rep("function updateQuests(dt,t){updateQuests3(dt,t);","function updateQuests(dt,t){updateQuests3(dt,t);updateQuests4();")
rep("  questEntries3(L);\n","  questEntries3(L);questEntries4(L);\n")
rep("['Kehre zu Jarl Ulfgar zurück',Q.wett.s>=3]]}];",r"""['Kehre zu Jarl Ulfgar zurück',Q.wett.s>=3]]},
  {n:'Gold und Silber',w:'Erzholm',st:()=>Q.erz.s===0?0:Q.erz.s>=5?2:1,steps:()=>[[`Golderz aus der Goldmine (${oreCount('g')}/3)`,oreCount('g')>=3||Q.erz.s>=2],[`Silbererz aus der Silbermine (${oreCount('s')}/3)`,oreCount('s')>=3||Q.erz.s>=2],['Bring das Erz zu Eitri',Q.erz.s>=3],['Besiege Goldschuppe den Hortdrachen',beaten('hortdrache')&&Q.erz.s>=3],['Hol dir den Zwergenhammer bei Eitri',Q.erz.s>=5]]}];""")
rep("// HUD lines for the island quests\nfunction questEntries2(L){",r"""/* ---------------- Erzholm: gold and silver ---------------- */
const ERZ=ISL('erz'),OREP=[];
let eitriNPC;
{const [x,z]=ERZ.forge.W(-1.9,2.2);eitriNPC=addNPC('eitri','Eitri der Erzzwerg',x,z,{skin:'#e8b890',hair:'#d8d0c0',beard:'#efe9dc',tunic:'#3a4a5a',apron:'#4a3a2a',helmet:'plain',helmetC:'#c9d0d8',girth:1.6,scale:.7,weapon:'hammer'},
  {face:faceTo(x,z,ERZ.forge.x,ERZ.forge.z)+Math.PI,marker:()=>Q.erz.s===0?'!':Q.erz.s===2||Q.erz.s===4?'?':'',act:eitriTalk});}
for(const mn of ERZ.mines){const pre=mn.kind==='gold'?'g':'s';
  mn.spots.forEach((p,i)=>{const id=pre+i;OREP.push({id,x:p.x,z:p.z,kind:mn.kind});const g=oreCluster(mn.kind,1.8);g.position.y=.35;
    addPick(p.x,p.z,g,()=>Q.erz.s===1&&!Q.erz.got.includes(id),()=>{Q.erz.got.push(id);sfx('coin');fxSparkle(p.x,groundH(p.x,p.z)+1,p.z,20,new T.Color(ORE[mn.kind].c),2);
      floatText(p.x,groundH(p.x,p.z)+1.4,p.z,ORE[mn.kind].n+'!','big');
      if(!oreMissing().length){Q.erz.s=2;toast('Genug Erz gesammelt','Bring das Gold- und Silbererz zu Eitri an der Schmiede.');}else toast(ORE[mn.kind].n+' gefunden','Es fehlen noch: '+oreMissing().join(', ')+'.');save();});});}
const oreCount=pre=>Q.erz.got.filter(id=>id[0]===pre).length;
function oreMissing(){const m=[],g=3-oreCount('g'),s=3-oreCount('s');if(g>0)m.push(g+' Golderz');if(s>0)m.push(s+' Silbererz');return m;}
function eitriTalk(){const e=Q.erz;
  if(e.s===0)return say('Eitri der Erzzwerg','Ah, eine Besucherin! Ich bin Eitri. Ich möchte den besten Hammer schmieden, den die Welt je gesehen hat: halb Gold, halb Silber. Aber in unseren Minen hausen jetzt Grubentrolle, und ich bin zu alt für Trolle. Bringst du mir drei Brocken Golderz aus der Goldmine und drei Brocken Silbererz aus der Silbermine?',[
    {t:'Ich hole dir das Erz!',f:()=>{e.s=1;e.got=[];questStart('Gold und Silber','Sammle 3 Golderz vor der Goldmine und 3 Silbererz vor der Silbermine auf Erzholm und bring sie zu Eitri.');}},{t:'Vielleicht später.'}]);
  if(e.s===1)return say('Eitri der Erzzwerg','Dir fehlen noch: '+oreMissing().join(', ')+'. Die Goldmine ist auf der einen Seite des Berges, die Silbermine auf der anderen. Folge einfach den Schienen.');
  if(e.s===2){const next=beaten('hortdrache')?4:3;return say('Eitri der Erzzwerg','Wunderbares Erz! *klopf* *klopf* Aber Gold und Silber wollen sich nicht verbinden. Dafür braucht man Drachenglut, das heißeste Feuer der Welt. '+(next===4?'Und du hast Goldschuppe schon besiegt? Dann klebt seine Glut noch an deinem Schwert! Perfekt, ich fange sofort an.':'Goldschuppe der Hortdrache schläft hinter dem Berg auf unserem Gold. Besiege ihn, dann hast du seine Glut.'),[
    {t:next===4?'Schmiede den Hammer!':'Ich besiege den Drachen!',f:()=>{e.s=next;sfx('quest');if(next===3)toast('Drachenglut gesucht','Besiege Goldschuppe den Hortdrachen hinter dem Berg von Erzholm.');save();if(next===4)eitriTalk();}}]);}
  if(e.s===3)return say('Eitri der Erzzwerg','Goldschuppe liegt hinter dem Berg, auf dem großen Goldhaufen. Pass auf seinen Schwanz auf. Und auf seine Zähne. Und auf seine Krallen. Eigentlich auf alles.');
  if(e.s===4)return say('Eitri der Erzzwerg','Drachenglut! *zisch* *hämmer* *hämmer* *KLONG* Hier ist er: der Zwergenhammer, aus Gold, Silber und Drachenglut. Er gehört dir. Und nimm ein bisschen von dem Gold mit, das der Drache uns gestohlen hatte.',[
    {t:'Danke, Eitri!',f:()=>{e.s=5;giveItem('zwergenhammer','better');P.coins+=300;questDone('Gold und Silber','Eitri schenkt dir den Zwergenhammer und 300 Silber.',400);}}]);
  return say('Eitri der Erzzwerg',pick(['Brokk sagt, sein Schwert ist besser als mein Hammer. Brokk irrt sich. Das tut er oft.','Ohne Trolle in den Minen schürfen wir doppelt so viel Erz. Und ohne Drachen behalten wir es sogar.','Wenn der Hammer mal stumpf wird, komm vorbei. Ich mache ihn wieder glänzend.']));}
function updateQuests4(){if(Q.erz.s===3&&beaten('hortdrache')){Q.erz.s=4;sfx('quest');toast('Goldschuppe ist besiegt!','Bring die Drachenglut zu Eitri an der Schmiede von Erzholm.');save();}}
function questEntries4(L){const e=Q.erz;
  if(e.s===1){const m=OREP.filter(p=>!e.got.includes(p.id));let b=m[0];for(const p of m)if(Math.hypot(p.x-P.pos.x,p.z-P.pos.z)<Math.hypot(b.x-P.pos.x,b.z-P.pos.z))b=p;
    L.push(['Gold und Silber','Sammle Erz: '+oreMissing().join(', '),b?tgt('erz',b):null]);}
  if(e.s===2)L.push(['Gold und Silber','Bring das Erz zu Eitri',tgt('erz',eitriNPC.pos)]);
  if(e.s===3)L.push(['Gold und Silber','Besiege Goldschuppe den Hortdrachen',tgt('erz',ERZ.chest)]);
  if(e.s===4)L.push(['Gold und Silber','Hol dir den Zwergenhammer bei Eitri',tgt('erz',eitriNPC.pos)]);}

// HUD lines for the island quests
function questEntries2(L){""")
rep("window.__fj={makeMusic,","window.__fj={OREP,get eitri(){return eitriNPC},makeMusic,")
rep("eine Piratenschatzkarte und die Prüfungen von Ulfsvik.","eine Piratenschatzkarte, die Prüfungen von Ulfsvik und die Gold- und Silberminen von Erzholm.")
rep("zu zehn Inseln mit","zu elf Inseln mit")
