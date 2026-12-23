# Trees near Eira, or between the camera and her, fade to see-through (dithered, so no sorting artefacts).
rep("const windU={value:0};","""const windU={value:0};
const fadeU={p:{value:new T.Vector3(0,-999,0)},c:{value:new T.Vector3()},r:{value:7},on:{value:0}};
const FADE_V=`
#if defined(FADE_VTX)
vec2 trXZ=(modelMatrix*vec4(transformed,1.0)).xz;
#elif defined(USE_INSTANCING)
vec2 trXZ=(modelMatrix*vec4(instanceMatrix[3].xyz,1.0)).xz;
#else
vec2 trXZ=(modelMatrix*vec4(0.0,0.0,0.0,1.0)).xz;
#endif
{vec2 pp=uFadeP.xz,cc=uFadeC.xz,sg=pp-cc;float dp=length(trXZ-pp);
 float f=1.0-smoothstep(uFadeR*.6,uFadeR,dp);
 float sl=max(dot(sg,sg),1e-4),st=dot(trXZ-cc,sg)/sl;
 float ds=length(trXZ-(cc+sg*clamp(st,0.0,1.0)));
 f=max(f,(1.0-smoothstep(1.8,3.2,ds))*step(0.0,st)*step(st,1.0));
 vFade=f*uFadeOn;}
`;
const FADE_F=`
{if(vFade>.01){ivec2 q=ivec2(mod(gl_FragCoord.xy,4.0));
 const float bm[16]=float[16](0.,8.,2.,10.,12.,4.,14.,6.,3.,11.,1.,9.,15.,7.,13.,5.);
 if((bm[q.x+q.y*4]+.5)/16.>1.0-vFade*.78)discard;}}
`;
function addFade(sh){Object.assign(sh.uniforms,{uFadeP:fadeU.p,uFadeC:fadeU.c,uFadeR:fadeU.r,uFadeOn:fadeU.on});
  sh.vertexShader='uniform vec3 uFadeP;uniform vec3 uFadeC;uniform float uFadeR;uniform float uFadeOn;varying float vFade;\\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\\n'+FADE_V);
  sh.fragmentShader='varying float vFade;\\n'+sh.fragmentShader.replace('#include <clipping_planes_fragment>','#include <clipping_planes_fragment>\\n'+FADE_F);}
// a faded copy of a material, for merged scenery (fades per vertex)
function fadeMat(m){const f=m.clone();f.defines=Object.assign({},f.defines,{FADE_VTX:''});f.onBeforeCompile=addFade;f.customProgramCacheKey=()=>'fadev';return f;}""")
rep("function swayMat(h,k,opts){","function swayMat(h,k,opts,fade){")
rep("""transformed.x+=swA*swK;transformed.z+=swA*swK*.6;`);};
  m.customProgramCacheKey=()=>'sway'+h+'_'+k;return m;}""","""transformed.x+=swA*swK;transformed.z+=swA*swK*.6;`);if(fade)addFade(sh);};
  m.customProgramCacheKey=()=>'sway'+h+'_'+k+(fade?'f':'');return m;}""")
rep("mPine=swayMat(2.4,.035),mBirch=swayMat(3,.04),mBush=swayMat(0,.06);","mPine=swayMat(2.4,.035,null,true),mBirch=swayMat(3,.04,null,true),mBush=swayMat(0,.06,null,true);")
rep("  updateWorldFX(dt,t,mode==='title'?VILLAGE:P.pos);","""  fadeU.on.value=mode==='title'||mode==='win'||SAIL.on?0:1;fadeU.p.value.copy(P.pos);if(!__nofade)fadeU.c.value.copy(camera.position);
  updateWorldFX(dt,t,mode==='title'?VILLAGE:P.pos);""")
rep("window.__fj={QPICK,","window.__fj={fadeU,set __nofade(v){__nofade=v},QPICK,")
rep("const windU={value:0};","const windU={value:0};let __nofade=0;")
rep("const capM=S('#c83a2a'),dotM=S('#f4efe0'),stemM=S('#efe6cf');","const capM=fadeMat(S('#c83a2a')),dotM=fadeMat(S('#f4efe0')),stemM=fadeMat(S('#efe6cf'));")
