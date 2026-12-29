rep('''function pathDist(x,z){let d=1e9;for(const p of PATHS)for(let i=0;i<p.length-1;i++)d=Math.min(d,segDist(x,z,p[i][0],p[i][1],p[i+1][0],p[i+1][1]));return d;}''',
'''function pathDist(x,z){let d=1e9;for(const p of PATHS)for(let i=0;i<p.length-1;i++)d=Math.min(d,segDist(x,z,p[i][0],p[i][1],p[i+1][0],p[i+1][1]));return d;}
for(const I of ISLANDS){const [ax,az]=I.at(-3.5,0);PATHS.push([[I.yard.x,I.yard.z],[ax,az]]);}''')
region('/* ---------------- terrain ---------------- */','/* ---------------- water ---------------- */','''/* ---------------- terrain ---------------- */
function noise2(x,z){return Math.sin(x*.05+Math.cos(z*.04)*2)*.5+Math.sin(z*.07+x*.03)*.3+Math.sin((x-z)*.13)*.2;}
function forestness(x,z){return sstep(6,-8,z)*sstep(30,40,Math.hypot(x-VILLAGE.x,z-VILLAGE.z));}
const slopeAt=(x,z)=>Math.hypot(groundH(x+.5,z)-groundH(x-.5,z),groundH(x,z+.5)-groundH(x,z-.5));
const terrMat=new T.MeshLambertMaterial({vertexColors:true,map:TX.grass});
function buildTerrain(cx,cz,size,segs,paint){
  const geo=new T.PlaneGeometry(size,size,segs,segs);geo.rotateX(-Math.PI/2);geo.translate(cx,0,cz);
  const pos=geo.attributes.position,col=new Float32Array(pos.count*3),c=new T.Color();
  for(let i=0;i<pos.count;i++){const x=pos.getX(i),z=pos.getZ(i),h=groundH(x,z);pos.setY(i,h);paint(x,z,h,c);c.multiplyScalar(1.12);col[i*3]=c.r;col[i*3+1]=c.g;col[i*3+2]=c.b;}
  geo.setAttribute('color',new T.BufferAttribute(col,3));geo.computeVertexNormals();
  const t=new T.Mesh(geo,terrMat);t.receiveShadow=true;scene.add(t);return t;
}
{
  const C=s=>new T.Color(s);
  const deep=C('#4d6a6a'),under=C('#8c7a58'),wet=C('#a48d66'),sand=C('#e3cf98'),g1=C('#79ad4b'),g2=C('#5b8f37'),dry=C('#a2b45c'),ff=C('#47692c'),rock=C('#8a857a'),dirt=C('#8d6c45'),flowerTint=C('#8fae56');
  buildTerrain(0,0,240,180,(x,z,h,c)=>{
    if(h<-2)c.copy(deep);else if(h<-.2)c.copy(under).lerp(deep,sstep(-.2,-2,h));else if(h<.3)c.copy(wet);
    else if(h<1.05)c.copy(sand).lerp(wet,sstep(.6,.3,h));
    else{
      const n=noise2(x,z);c.copy(g1).lerp(g2,.5+.5*n);
      if(n>.55)c.lerp(dry,sstep(.55,.85,n)*.7);
      c.lerp(ff,forestness(x,z)*.75);
      if(h<1.4)c.lerp(sand,sstep(1.4,1.05,h));
      c.lerp(rock,Math.max(sstep(.55,.95,slopeAt(x,z)),sstep(10,12.5,h)*.8));
      if(Math.sin(x*.4)*Math.sin(z*.37)>.85)c.lerp(flowerTint,.4);
    }
    const dv=Math.hypot(x-VILLAGE.x,z-VILLAGE.z); if(dv<17&&h>.3)c.lerp(dirt,sstep(17,9,dv)*.5);
    const pd=pathDist(x,z); if(h>.3&&pd<2.4)c.lerp(dirt,sstep(2.4,1.1,pd)*.8);
    if(Math.hypot(x-CAMP.x,z-CAMP.z)<10)c.lerp(sand,.6);
  });
  const PAL={
    sand:{wet:'#b49a6c',sand:'#ecd9a2',g1:'#a3b85c',g2:'#86a046',dry:'#cfc27c',rock:'#a39682',dirt:'#b89a6a',s0:.6,s1:1,h0:6,hk:.5,top:1.7},
    rock:{wet:'#8a8070',sand:'#b9b2a0',g1:'#6f8d48',g2:'#557236',dry:'#8d9660',rock:'#6e6b67',dirt:'#7d6a52',s0:.45,s1:.8,h0:7,hk:.9,top:1.1},
    forest:{wet:'#7d7560',sand:'#a99f80',g1:'#4f7a34',g2:'#3c6328',dry:'#6b7f3c',rock:'#5d6157',dirt:'#6b5236',s0:.5,s1:.9,h0:8,hk:.6,top:1.2},
    lava:{wet:'#3a3634',sand:'#4d4846',g1:'#6b6157',g2:'#574d46',dry:'#7d6a4f',rock:'#2f2b2a',dirt:'#6e5a44',s0:.35,s1:.7,h0:7,hk:1,top:1.2},
    snow:{wet:'#8f8a80',sand:'#a8a49b',g1:'#eef3f6',g2:'#dde7ee',dry:'#cad6de',rock:'#7f8792',dirt:'#b9c1c7',s0:.7,s1:1.1,h0:99,hk:0,top:1.1}};
  for(const I of ISLANDS){const p={};for(const [k,v] of Object.entries(PAL[I.biome]))p[k]=typeof v==='string'?C(v):v;
    buildTerrain(I.x,I.z,2*(I.r+12),Math.round((I.r+12)*1.3),(x,z,h,c)=>{
      if(h<-2)c.copy(deep);else if(h<-.2)c.copy(under).lerp(deep,sstep(-.2,-2,h));else if(h<.3)c.copy(p.wet);
      else if(h<p.top)c.copy(p.sand).lerp(p.wet,sstep(.6,.3,h));
      else{const n=noise2(x,z);c.copy(p.g1).lerp(p.g2,.5+.5*n);if(n>.45)c.lerp(p.dry,sstep(.45,.85,n)*.7);
        if(h<p.top+.4)c.lerp(p.sand,sstep(p.top+.4,p.top,h));
        c.lerp(p.rock,Math.max(sstep(p.s0,p.s1,slopeAt(x,z)),sstep(p.h0,p.h0+2.5,h)*p.hk));}
      const dy=Math.hypot(x-I.yard.x,z-I.yard.z);if(dy<10&&h>.3)c.lerp(p.dirt,sstep(10,6,dy)*.55);
      const pd=pathDist(x,z);if(h>.3&&pd<2.2)c.lerp(p.dirt,sstep(2.2,1,pd)*.7);
    });}
}

''')
region('const shallowGeo=new T.PlaneGeometry(240,240,80,80);','/* ---------------- distant fjord mountains','''const shallowGeos=[],foamMats=[];
function makeShallows(cx,cz,size,segs,N){
  const geo=new T.PlaneGeometry(size,size,segs,segs);geo.rotateX(-Math.PI/2);geo.translate(cx,0,cz);
  const sc=document.createElement('canvas'),fc=document.createElement('canvas');sc.width=sc.height=fc.width=fc.height=N;
  const sx=sc.getContext('2d'),fx=fc.getContext('2d'),si=sx.createImageData(N,N),fi=fx.createImageData(N,N);
  for(let j=0;j<N;j++)for(let i=0;i<N;i++){const x=cx-size/2+(i+.5)/N*size,z=cz-size/2+(j+.5)/N*size,h=groundH(x,z),o=(j*N+i)*4;
    if(h<.3){const a=clamp((4.5+h)/4.5,0,1);si.data[o]=70;si.data[o+1]=205;si.data[o+2]=195;si.data[o+3]=a*a*150|0;}
    const nz=.6+.4*Math.sin(x*2.3+z*1.7)*Math.sin(x*1.1-z*2.9);
    let fa=0;if(h>-.4&&h<.25)fa=sstep(-.4,-.1,h)*sstep(.25,.05,h)*nz;else if(h>-1.3&&h<-.7)fa=sstep(-1.3,-1,h)*sstep(-.7,-.9,h)*.55*nz;
    fi.data[o]=fi.data[o+1]=fi.data[o+2]=255;fi.data[o+3]=fa*230|0;}
  sx.putImageData(si,0,0);fx.putImageData(fi,0,0);
  const st=new T.CanvasTexture(sc),ft=new T.CanvasTexture(fc);st.colorSpace=ft.colorSpace=T.SRGBColorSpace;
  const sh=new T.Mesh(geo,new T.MeshBasicMaterial({map:st,transparent:true,depthWrite:false}));sh.renderOrder=2;scene.add(sh);
  const fm=new T.MeshBasicMaterial({map:ft,transparent:true,depthWrite:false});foamMats.push(fm);const f=new T.Mesh(geo,fm);f.position.y=.015;f.renderOrder=3;scene.add(f);
  shallowGeos.push({p:geo.attributes.position,b:Float32Array.from(geo.attributes.position.array),cx,cz,size});
}
makeShallows(0,0,240,80,512);
for(const I of ISLANDS)makeShallows(I.x,I.z,2*(I.r+12),44,256);
const wpos=waterGeo.attributes.position, wbase=Float32Array.from(wpos.array);
function updateWater(t){
  for(let i=0;i<wpos.count;i++){const x=wbase[i*3],z=wbase[i*3+2];wpos.array[i*3+1]=waveY(x,z,t);}
  wpos.needsUpdate=true;
  for(const s of shallowGeos){if(Math.hypot(s.cx-camera.position.x,s.cz-camera.position.z)>s.size*.7+250)continue;
    for(let i=0;i<s.p.count;i++){const x=s.b[i*3],z=s.b[i*3+2];s.p.array[i*3+1]=waveY(x,z,t)+.03;}s.p.needsUpdate=true;}
  const fo=.65+.35*Math.sin(t*1.3);for(const m of foamMats)m.opacity=fo;
}

''')
rep('''  if(x>PIER.x0-3&&x<PIER.x1+5&&z>PIER.z0-8&&z<PIER.z1)return false;''','''  if(x>PIER.x0-3&&x<PIER.x1+5&&z>PIER.z0-8&&z<PIER.z1)return false;
  if(onPier(x,z,3))return false;''')
