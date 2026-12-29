rep("gl_PointSize=size*scale/max(0.1,-mv.z);gl_Position=projectionMatrix*mv;vA=alpha;","gl_PointSize=min(size*scale/max(0.1,-mv.z),260.0);gl_Position=projectionMatrix*mv;vA=alpha*smoothstep(1.0,4.0,-mv.z);")
rep("""    for(const s of[-1,1]){smoke.emit(sp.x+fx*u+fz*s*.8,.2,sp.z+fz*u-fx*s*.8,fz*s*1.6,.7+rnd()*.5,-fx*s*1.6,1.1,.5,1.7,.6,COL.foam,1.6,.8);
      smoke.emit(sp.x+fz*s*1.85,.12,sp.z-fx*s*1.85,fz*s*.8,.25,-fx*s*.8,1.5,.6,2.1,.4,COL.foam,.4,.6);}
    smoke.emit(sp.x-fx*u*1.12,.12,sp.z-fz*u*1.12,0,.2,0,2.2,.8,2.8,.45,COL.foam,0,.5);}""","""    for(const s of[-1,1]){smoke.emit(sp.x+fx*u+fz*s*.8,.2,sp.z+fz*u-fx*s*.8,fz*s*1.6,.7+rnd()*.5,-fx*s*1.6,1.1,.4,1.2,.6,COL.foam,1.6,.8);
      smoke.emit(sp.x+fz*s*1.85,.12,sp.z-fx*s*1.85,fz*s*.8,.25,-fx*s*.8,1.4,.5,1.4,.4,COL.foam,.4,.6);}
    smoke.emit(sp.x-fx*u*1.12,.12,sp.z-fz*u*1.12,0,.2,0,1.8,.6,1.6,.4,COL.foam,0,.5);}""")
rep("""  for(const s of[-1,1])for(let i=0;i<5;i++){const z=-3+i*1.5,o=mesh(new T.CylinderGeometry(.04,.04,3.4,5),'#8a6a42',s*2.4,-.1,z);o.rotation.set(0,0,s*1.2);tmp.add(o);tmp.add(mesh(new T.BoxGeometry(.05,.5,.2),'#8a6a42',s*3.85,-.75,z).rotateZ(s*1.2));}""",
"""  // oars: out for rowing, or pulled in and laid along the benches while moored at a pier
  const oT=new T.Group(),iT=new T.Group(),oarsOut=new T.Group(),oarsIn=new T.Group();
  for(const s of[-1,1])for(let i=0;i<5;i++){const z=-3+i*1.5,o=mesh(new T.CylinderGeometry(.04,.04,3.4,5),'#8a6a42',s*2.4,-.1,z);o.rotation.set(0,0,s*1.2);oT.add(o);oT.add(mesh(new T.BoxGeometry(.05,.5,.2),'#8a6a42',s*3.85,-.75,z).rotateZ(s*1.2));}
  for(const s of[-1,1])for(let i=0;i<2;i++){const x=s*(.55+i*.16),o=mesh(new T.CylinderGeometry(.04,.04,3.4,5),'#8a6a42',x,.02+i*.05,-.2+s*.4);o.rotation.x=Math.PI/2;iT.add(o);iT.add(mesh(new T.BoxGeometry(.05,.2,.5),'#8a6a42',x,.02+i*.05,1.5+s*.4).rotateZ(Math.PI/2));}
  bake(oT,oarsOut);bake(iT,oarsIn);oarsIn.visible=false;g.add(oarsOut,oarsIn);g.userData.oars=[oarsOut,oarsIn];""")
rep("function placeShipAt(id){const d=dockById(id);","function stowOars(on){const [o,i]=ship.userData.oars;o.visible=!on;i.visible=on;}\nfunction placeShipAt(id){const d=dockById(id);stowOars(true);")
rep("  SAIL.on=true;SAIL.spd=0;SAIL.turn=0;SAIL.head=ship.rotation.y;","  SAIL.on=true;stowOars(false);SAIL.spd=0;SAIL.turn=0;SAIL.head=ship.rotation.y;")
rep("  placeStuckShip();\n","  placeStuckShip();stowOars(false);\n")
rep("window.__fj={launch:","window.__fj={hit:(e,n)=>damageEnemy(e,n),save,launch:")
rep(".hbtns button{flex:1;min-height:34px;padding:4px 8px;font-size:14px;text-align:center}",".hbtns button{flex:1 1 auto;min-width:0;min-height:34px;padding:4px 8px;font-size:14px;text-align:center;white-space:nowrap}\n@media (max-width:520px){.hbtns button{font-size:12.5px;padding:4px 5px}}")
rep("pr.append(coarse?'Tippe auf '+(SAIL.on?'Anlegen':'Reden')+' · '+txt:txt);","pr.append(coarse?(SAIL.on?'Tippe auf Anlegen: '+SAIL.near.name:'Tippe auf Reden: '+(best.ptxt||best.name)):txt);")
