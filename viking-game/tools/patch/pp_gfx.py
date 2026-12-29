# v16: better graphics. Water with ripples, sky reflection and sun glitter; drifting clouds in the sky;
# on desktops an HDR post-process with bloom, colour grading and a vignette.

# ---- water: smooth analytic normals plus small ripples, fresnel reflection of the sky
rep("const water=new T.Mesh(waterGeo,new T.MeshPhongMaterial({color:'#1b678f',transparent:true,opacity:.9,flatShading:true,shininess:90,specular:'#d2f0ff'}));",
r"""const waterU={t:{value:0},sky:{value:new T.Color('#7fb2d8')}};
const waterMat=new T.MeshPhongMaterial({color:'#17628a',transparent:true,opacity:.9,shininess:220,specular:'#fff4dc'});
waterMat.onBeforeCompile=sh=>{sh.uniforms.uT=waterU.t;sh.uniforms.uSky=waterU.sky;
  sh.vertexShader='varying vec3 vWW;\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvWW=(modelMatrix*vec4(transformed,1.0)).xyz;');
  sh.fragmentShader='uniform float uT;uniform vec3 uSky;varying vec3 vWW;\n'+sh.fragmentShader
   .replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
{vec2 p=vWW.xz;float t=uT;
 // slope of the big swell (same formula as waveY in the game code)
 float cs=cos((p.x+p.y)*.31+t*2.1)*.0124;
 float gx=cos(p.x*.15+t*1.3)*.018+cs, gz=-sin(p.y*.13+t*1.1)*.0156+cs;
 // small ripples, faded out in the distance so they do not flicker
 float fd=smoothstep(220.0,30.0,length(vViewPosition));
 vec2 d1=vec2(.8,.6),d2=vec2(-.5,.86),d3=vec2(.2,-.98),d4=vec2(-.9,-.42);
 vec2 g=d1*(.05*.9*cos(dot(d1,p)*.9+t*1.7))+d2*(.025*1.7*cos(dot(d2,p)*1.7+t*2.3))+d3*(.012*3.1*cos(dot(d3,p)*3.1+t*3.1))+d4*(.006*5.3*cos(dot(d4,p)*5.3+t*4.0));
 gx+=g.x*fd;gz+=g.y*fd;
 normal=normalize((viewMatrix*vec4(normalize(vec3(-gx,1.0,-gz)),0.0)).xyz);}`)
   .replace('#include <opaque_fragment>',`{float fr=pow(1.0-clamp(dot(normalize(vViewPosition),normal),0.0,1.0),4.0);outgoingLight=mix(outgoingLight,uSky,fr*.45);}
#include <opaque_fragment>`);};
const water=new T.Mesh(waterGeo,waterMat);""")
rep("function updateWater(t){","function updateWater(t){waterU.t.value=t;")

# ---- sky: soft drifting clouds painted into the dome
rep("uniforms:{top:{value:new T.Color('#3d7fc4')},","uniforms:{uT:{value:0},top:{value:new T.Color('#3d7fc4')},")
rep("""  fragmentShader:`uniform vec3 top,mid,bot,sunDir;varying vec3 vP;
  void main(){float h=vP.y;vec3 c=mix(mid,top,smoothstep(0.05,0.65,h));c=mix(bot,c,smoothstep(-0.02,0.16,h));""",
"""  fragmentShader:`uniform vec3 top,mid,bot,sunDir;uniform float uT;varying vec3 vP;
  float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}
  float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.0-2.0*f);return mix(mix(hs(i),hs(i+vec2(1,0)),f.x),mix(hs(i+vec2(0,1)),hs(i+vec2(1,1)),f.x),f.y);}
  float fbm(vec2 p){float v=0.0,a=.5;for(int i=0;i<5;i++){v+=a*vn(p);p=p*2.03+vec2(1.7,9.2);a*=.5;}return v;}
  void main(){float h=vP.y;vec3 c=mix(mid,top,smoothstep(0.05,0.65,h));c=mix(bot,c,smoothstep(-0.02,0.16,h));
  if(h>0.0){vec2 q=vP.xz/(h+.18)*1.6+vec2(uT*.012,uT*.004);float n=fbm(q),cl=smoothstep(.52,.78,n)*smoothstep(0.0,0.22,h);
    float sh=smoothstep(.5,.9,fbm(q+vec2(.06,.04)));vec3 cc=mix(vec3(1.0,.99,.97),vec3(.78,.83,.9),sh*.8);c=mix(c,cc,cl*.85);}""")
rep("windU.value=t;sky.position.copy(camera.position);","windU.value=t;sky.position.copy(camera.position);sky.material.uniforms.uT.value=t;")

# ---- post-processing (desktop only): HDR scene target, bloom, ACES, grading, vignette
rep("/* ---------------- boot ---------------- */",r"""/* ---------------- post-processing ---------------- */
const POST=(()=>{if(LITE||!renderer.capabilities.isWebGL2||/[?&#]nopost/.test(location.href))return null;
  const mk=(s,ms)=>new T.WebGLRenderTarget(1,1,{type:T.HalfFloatType,samples:ms||0,depthBuffer:!!ms});
  const rt={main:mk(1,4),a:mk(),b:mk(),c:mk(),d:mk()};
  const pc=new T.OrthographicCamera(-1,1,1,-1,0,1),ps=new T.Scene(),quad=new T.Mesh(new T.PlaneGeometry(2,2));quad.frustumCulled=false;ps.add(quad);
  const vs='varying vec2 vUv;void main(){vUv=uv;gl_Position=vec4(position.xy,0.0,1.0);}';
  const SM=(u,fs)=>new T.ShaderMaterial({uniforms:u,vertexShader:vs,fragmentShader:fs,depthTest:false,depthWrite:false,toneMapped:false});
  const bright=SM({tS:{value:null},th:{value:2.1}},`uniform sampler2D tS;uniform float th;varying vec2 vUv;
    void main(){vec3 c=texture2D(tS,vUv).rgb;float l=max(c.r,max(c.g,c.b));float k=clamp((l-th+.5)/1.0,0.0,1.0);k=k*k*(l>th?1.0:.5);gl_FragColor=vec4(c*k*min(1.0,(l-th*.6)/max(l,1e-3)),1.0);}`);
  const blur=SM({tS:{value:null},dir:{value:new T.Vector2()}},`uniform sampler2D tS;uniform vec2 dir;varying vec2 vUv;
    void main(){vec3 c=texture2D(tS,vUv).rgb*.2270;c+=(texture2D(tS,vUv+dir*1.3846).rgb+texture2D(tS,vUv-dir*1.3846).rgb)*.3162;c+=(texture2D(tS,vUv+dir*3.2308).rgb+texture2D(tS,vUv-dir*3.2308).rgb)*.0703;gl_FragColor=vec4(c,1.0);}`);
  const comp=SM({tS:{value:null},tB1:{value:null},tB2:{value:null},uExp:{value:1},uBloom:{value:.45}},`uniform sampler2D tS,tB1,tB2;uniform float uExp,uBloom;varying vec2 vUv;
    vec3 rrt(vec3 v){vec3 a=v*(v+0.0245786)-0.000090537;vec3 b=v*(0.983729*v+0.4329510)+0.238081;return a/b;}
    vec3 aces(vec3 c){const mat3 I=mat3(vec3(0.59719,0.07600,0.02840),vec3(0.35458,0.90834,0.13383),vec3(0.04823,0.01566,0.83777));
      const mat3 O=mat3(vec3(1.60475,-0.10208,-0.00327),vec3(-0.53108,1.10813,-0.07276),vec3(-0.07367,-0.00605,1.07602));
      c*=uExp/0.6;c=I*c;c=rrt(c);c=O*c;return clamp(c,0.0,1.0);}
    vec3 srgb(vec3 c){return mix(pow(c,vec3(0.41666))*1.055-vec3(0.055),c*12.92,vec3(lessThanEqual(c,vec3(0.0031308))));}
    void main(){vec3 c=texture2D(tS,vUv).rgb;vec3 b=texture2D(tB1,vUv).rgb*.55+texture2D(tB2,vUv).rgb*.85;c+=b*uBloom;
      c=aces(c);
      float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,1.12);              // a little more colour
      c*=mix(vec3(.97,.99,1.04),vec3(1.03,1.0,.95),smoothstep(.15,.75,l));        // cool shadows, warm light
      c=clamp(c,0.0,1.0);c=mix(c,c*c*(3.0-2.0*c),.18);                            // gentle contrast curve
      vec2 d=vUv-.5;c*=1.0-dot(d,d)*.42;                                           // soft vignette
      vec3 o=srgb(c);o+=(fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5)/255.0; // dither against banding
      gl_FragColor=vec4(o,1.0);}`);
  const sz=new T.Vector2();
  function size(){renderer.getDrawingBufferSize(sz);const w=Math.max(1,sz.x),h=Math.max(1,sz.y);rt.main.setSize(w,h);
    rt.a.setSize(w>>1,h>>1);rt.b.setSize(w>>1,h>>1);rt.c.setSize(w>>2,h>>2);rt.d.setSize(w>>2,h>>2);}
  addEventListener('resize',size);size();
  const pass=(m,to)=>{quad.material=m;renderer.setRenderTarget(to);renderer.render(ps,pc);};
  // glowing things get brighter than white in the HDR target, so they bloom
  const boosted=new Set();
  // the strongest colour channel is raised most, so tone mapping keeps orange orange instead of turning it yellow
  const hot=(m,top,low)=>{if(boosted.has(m))return;boosted.add(m);const c=m.color,mx=Math.max(c.r,c.g,c.b,1e-4),k=v=>low+(top-low)*(v/mx)**2;c.setRGB(c.r*k(c.r),c.g*k(c.g),c.b*k(c.b));};
  // materials that skip tone mapping (lava, gems, ore): find the input that the ACES curve turns back into their own colour
  const acesJS=(x,e)=>{const c=x.map(v=>v*e/.6),I=[[.59719,.07600,.02840],[.35458,.90834,.13383],[.04823,.01566,.83777]],O=[[1.60475,-.10208,-.00327],[-.53108,1.10813,-.07276],[-.07367,-.00605,1.07602]];
    const mul=(M,v)=>[0,1,2].map(k=>M[0][k]*v[0]+M[1][k]*v[1]+M[2][k]*v[2]),rrt=v=>(v*(v+.0245786)-.000090537)/(v*(.983729*v+.432951)+.238081);
    return mul(O,mul(I,c).map(rrt)).map(v=>Math.min(1,Math.max(0,v)));};
  const untone=m=>{if(boosted.has(m))return;boosted.add(m);const c=m.color,t=[c.r,c.g,c.b].map(v=>Math.min(v,.96)),e=renderer.toneMappingExposure;let x=t.slice();
    for(let i=0;i<60;i++){const y=acesJS(x,e);x=x.map((v,k)=>Math.max(0,Math.min(7,v+(t[k]-y[k])*(1+v)*.8)));}c.setRGB(x[0],x[1],x[2]);};
  function boost(){scene.traverse(o=>{const m=o.material;if(!m||boosted.has(m))return;
    if(m.isMeshBasicMaterial&&m.toneMapped===false)untone(m);else if(m.isSpriteMaterial&&m.blending===T.AdditiveBlending)hot(m,1.2,1.05);});
    for(const f of fires)for(const m of [f.f1.material,f.f2.material])if(m&&m.isMeshBasicMaterial)hot(m,2.5,1.3);}
  let bt=0;
  return {render(){if(bt--<=0){boost();bt=120;}
    renderer.setRenderTarget(rt.main);renderer.render(scene,camera);
    bright.uniforms.tS.value=rt.main.texture;pass(bright,rt.a);
    const w=rt.a.width,h=rt.a.height;
    blur.uniforms.tS.value=rt.a.texture;blur.uniforms.dir.value.set(1/w,0);pass(blur,rt.b);
    blur.uniforms.tS.value=rt.b.texture;blur.uniforms.dir.value.set(0,1/h);pass(blur,rt.a);
    blur.uniforms.tS.value=rt.a.texture;blur.uniforms.dir.value.set(2/w,0);pass(blur,rt.c);
    blur.uniforms.tS.value=rt.c.texture;blur.uniforms.dir.value.set(0,2/h*2);pass(blur,rt.d);
    comp.uniforms.tS.value=rt.main.texture;comp.uniforms.tB1.value=rt.a.texture;comp.uniforms.tB2.value=rt.d.texture;comp.uniforms.uExp.value=renderer.toneMappingExposure;
    pass(comp,null);},rt,comp,bright};
})();
function renderFrame(){if(POST)POST.render();else renderer.render(scene,camera);}

/* ---------------- boot ---------------- */""")
rep("  updateLabels(qs);updateFX(dt);updateToast();\n  renderer.render(scene,camera);","  updateLabels(qs);updateFX(dt);updateToast();\n  renderFrame();")
rep("window.__fj={","window.__fj={POST,waterU,")

# camera: a house between the camera and Eira pulls the camera in front of it instead of cutting a faded stripe through it
rep("const h={x,z,c,s,len,wid,hgt,yb,fy:yb+.36,","const h={x,z,c,s,len,wid,hgt,yb,top:yb+apex+.3,fy:yb+.36,")
rep("""  let hy=ty+Math.sin(pitch)*dist;hy=Math.max(hy,groundH(hx,hz)+.8,.9);
  camera.position.lerp(tmpV.set(hx,hy,hz),1-Math.exp(-14*dt));""","""  let hy=ty+Math.sin(pitch)*dist;hy=Math.max(hy,groundH(hx,hz)+.8,.9);
  let cx2=hx,cz2=hz;
  if(!sail){const me=houseAt(tx,tz,.3);for(let i=1;i<=16;i++){const k=i/16,x=tx+(hx-tx)*k,z=tz+(hz-tz)*k,y=ty+(hy-ty)*k,h=houseAt(x,z,.9);
    if(h&&h!==me&&y<h.top){const k2=Math.max(.12,(i-1.6)/16);cx2=tx+(hx-tx)*k2;cz2=tz+(hz-tz)*k2;hy=Math.max(ty+(hy-ty)*k2,walkH(cx2,cz2)+.8);break;}}}
  camera.position.lerp(tmpV.set(cx2,hy,cz2),1-Math.exp(-14*dt));""")
