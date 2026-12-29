# Nordic folk music, generated live with Web Audio: drone, plucked lyre, bone flute, frame drum,
# bowed fiddle and a soft choir. The mood follows the game: title, village (key by island), sea, battle.
rep("const sfx=n=>SFX[n]&&SFX[n]();",r"""const sfx=n=>SFX[n]&&SFX[n]();

/* ---------------- music ---------------- */
const MODES={dorian:[0,2,3,5,7,9,10],aeolian:[0,2,3,5,7,8,10],mixolydian:[0,2,4,5,7,9,10],phrygian:[0,1,3,5,7,8,10]};
const MREST=-99,_r=MREST;
// melodies as [scale degree, length in steps]; degree 0 is the tonic D
const TUNES={
  v1:[[4,2],[7,2],[6,1],[7,1],[4,2],[6,3],[5,1],[4,2],[1,2],[2,2],[4,2],[3,1],[2,1],[1,2],[0,6],[_r,2]],
  v2:[[7,2],[9,2],[8,2],[7,2],[6,2],[4,2],[6,2],[8,2],[8,3],[7,1],[6,2],[4,2],[7,6],[_r,2]],
  v3:[[0,1],[2,1],[4,1],[2,1],[4,2],[7,2],[6,1],[4,1],[6,1],[7,1],[8,2],[6,2],[7,1],[6,1],[4,1],[2,1],[3,2],[1,2],[0,4],[4,2],[0,2]],
  t1:[[4,4],[7,4],[5,6],[4,2],[6,4],[4,2],[3,2],[2,4],[0,4]],
  t2:[[7,3],[8,1],[7,2],[4,2],[5,4],[2,4],[6,3],[5,1],[4,4],[0,6],[_r,2]],
  s1:[[0,3],[2,2],[4,1],[5,3],[4,2],[2,1],[6,3],[4,2],[1,1],[0,6]],
  s2:[[7,2],[6,1],[7,3],[9,3],[7,3],[8,2],[6,1],[4,3],[7,5],[_r,1]],
  s3:[[4,1],[4,1],[4,1],[7,3],[5,2],[4,1],[2,3],[6,2],[7,1],[8,3],[7,6]]};
const MOODS={
  title:{sd:.45,bar:8,mode:'aeolian',prog:[0,5,6,0],drum:[.3,0,0,0,0,0,0,0],drumEvery:2,lyre:[0,_r,4,_r,7,_r,4,_r],lyreV:.12,choir:.22,drone:.05,tunes:['t1','t2'],flute:.075},
  village:{sd:.34,bar:8,mode:'dorian',prog:[0,6,0,0,0,6,4,0],drum:[.4,0,0,0,.24,0,.12,0],tap:[0,0,.05,0,0,0,0,.04],lyre:[0,4,7,4,9,4,7,4],lyreV:.1,choir:0,drone:.035,tunes:['v1','v2','v3'],flute:.07},
  sea:{sd:.22,bar:6,mode:'aeolian',prog:[0,5,6,0],drum:[.48,0,0,.28,0,0],lyre:[0,4,7,9,7,4],lyreV:.085,choir:.18,drone:.05,tunes:['s1','s2','s3'],flute:.07},
  battle:{sd:.19,bar:8,mode:'phrygian',prog:[0,0,1,0,0,0,6,1],drum:[.7,0,.32,0,.55,.22,.32,.18],tap:[0,.07,0,.07,0,.07,0,.1],lyre:[7,_r,7,4,_r,7,_r,4],lyreV:.08,bow:[0,0,_r,0,1,_r,0,_r],bowV:.06,choir:0,drone:.065,tunes:[],flute:0}};
// the village tune changes key and pace with the island
const BIOME_MUSIC={home:{},meadow:{},sand:{mode:'mixolydian',sd:.3},pirate:{mode:'mixolydian',sd:.28,drum:[.42,0,.18,0,.32,0,.18,0]},
  rock:{mode:'aeolian',sd:.36},snow:{mode:'aeolian',sd:.4,drum:[.28,0,0,0,0,0,0,0],choir:.15},crystal:{mode:'aeolian',sd:.36,lyreV:.11,choir:.13},
  forest:{mode:'phrygian',sd:.38},skull:{mode:'phrygian',sd:.4,choir:.15},lava:{mode:'phrygian',sd:.32,drum:[.48,0,0,.24,.38,0,0,0]}};
function makeMusic(ctx,out){
  const sr=ctx.sampleRate,mtof=m=>440*Math.pow(2,(m-69)/12),deg=(mode,d)=>{const sc=MODES[mode],o=Math.floor(d/7);return sc[((d%7)+7)%7]+12*o;};
  const master=ctx.createGain();master.gain.value=0;master.connect(out);
  const comp=ctx.createDynamicsCompressor();comp.threshold.value=-20;comp.knee.value=12;comp.ratio.value=3;comp.attack.value=.01;comp.release.value=.3;comp.connect(master);
  const dry=ctx.createGain();dry.connect(comp);
  const wet=ctx.createGain();wet.gain.value=.4;dry.connect(wet);
  const rev=ctx.createConvolver();{const n=sr*3|0,b=ctx.createBuffer(2,n,sr);for(let c=0;c<2;c++){const a=b.getChannelData(c);for(let i=0;i<n;i++)a[i]=(Math.random()*2-1)*Math.pow(1-i/n,3);}rev.buffer=b;}
  wet.connect(rev);rev.connect(comp);
  const nb=ctx.createBuffer(1,sr,sr);{const a=nb.getChannelData(0);for(let i=0;i<sr;i++)a[i]=Math.random()*2-1;}
  const pan=(node,p)=>{if(ctx.createStereoPanner){const s=ctx.createStereoPanner();s.pan.value=p;node.connect(s);s.connect(dry);}else node.connect(dry);};
  // lyre: Karplus-Strong plucked string, rendered once per pitch
  const pc={};
  function pluckBuf(m){if(pc[m])return pc[m];const f=mtof(m),n=sr*2.4|0,b=ctx.createBuffer(1,n,sr),a=b.getChannelData(0),N=Math.max(2,Math.round(sr/f-.5)),L=new Float32Array(N);
    for(let i=0;i<N;i++)L[i]=Math.random()*2-1;
    for(let k=0;k<2;k++)for(let i=1;i<N;i++)L[i]=(L[i]+L[i-1])*.5;
    let mean=0;for(let i=0;i<N;i++)mean+=L[i];mean/=N;let mx=0;for(let i=0;i<N;i++){L[i]-=mean;mx=Math.max(mx,Math.abs(L[i]));}for(let i=0;i<N;i++)L[i]/=mx||1;
    const g=Math.pow(.001,1/(f*1.8));let p=0;
    for(let i=0;i<n;i++){const nx=(p+1)%N,v=L[p];a[i]=v;L[p]=(v+L[nx])*.5*g;p=nx;}
    const fe=sr*.1|0;for(let i=n-fe;i<n;i++)a[i]*=(n-i)/fe;
    return pc[m]=b;}
  function pluck(t,m,v,p){const s=ctx.createBufferSource(),g=ctx.createGain();s.buffer=pluckBuf(m);g.gain.value=v;s.connect(g);pan(g,p);s.start(t);}
  // bone flute: sine with a soft octave, delayed vibrato and a breathy attack
  function flute(t,m,d,v){const f=mtof(m),end=t+d,o=ctx.createOscillator(),o2=ctx.createOscillator(),g=ctx.createGain(),h=ctx.createGain(),lfo=ctx.createOscillator(),lg=ctx.createGain();
    o.frequency.value=f;o2.frequency.value=f*2;h.gain.value=.12;lfo.frequency.value=5.2;
    lg.gain.setValueAtTime(0,t);lg.gain.linearRampToValueAtTime(f*.007,t+Math.min(.5,d*.6));lfo.connect(lg);lg.connect(o.frequency);
    o.connect(g);o2.connect(h);h.connect(g);
    g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.05);g.gain.linearRampToValueAtTime(v*.8,t+.2);g.gain.setValueAtTime(v*.8,Math.max(t+.2,end-.05));g.gain.linearRampToValueAtTime(0,end+.1);
    const b=ctx.createBufferSource(),bf=ctx.createBiquadFilter(),bg=ctx.createGain();b.buffer=nb;b.loop=true;bf.type='bandpass';bf.frequency.value=f*2;bf.Q.value=1.5;
    bg.gain.setValueAtTime(0,t);bg.gain.linearRampToValueAtTime(v*.5,t+.03);bg.gain.linearRampToValueAtTime(v*.06,t+.15);bg.gain.setValueAtTime(v*.06,Math.max(t+.15,end-.05));bg.gain.linearRampToValueAtTime(0,end+.1);
    b.connect(bf).connect(bg);pan(g,.15);pan(bg,.15);
    for(const x of[o,o2,lfo,b]){x.start(t);x.stop(end+.15);}}
  // frame drum and a light rim tap
  function drum(t,v){const o=ctx.createOscillator(),g=ctx.createGain();o.frequency.setValueAtTime(120,t);o.frequency.exponentialRampToValueAtTime(52,t+.15);
    g.gain.setValueAtTime(v,t);g.gain.exponentialRampToValueAtTime(.001,t+.45);o.connect(g);pan(g,0);o.start(t);o.stop(t+.5);
    const s=ctx.createBufferSource(),f=ctx.createBiquadFilter(),h=ctx.createGain();s.buffer=nb;f.type='lowpass';f.frequency.value=700;
    h.gain.setValueAtTime(v*.5,t);h.gain.exponentialRampToValueAtTime(.001,t+.08);s.connect(f).connect(h);pan(h,0);s.start(t,Math.random()*.8,.1);}
  function tap(t,v){const s=ctx.createBufferSource(),f=ctx.createBiquadFilter(),h=ctx.createGain();s.buffer=nb;f.type='bandpass';f.frequency.value=1800;f.Q.value=1.2;
    h.gain.setValueAtTime(v,t);h.gain.exponentialRampToValueAtTime(.001,t+.05);s.connect(f).connect(h);pan(h,-.25);s.start(t,Math.random()*.8,.06);}
  // bowed horsehair fiddle for fights
  function bow(t,m,d,v){const f=mtof(m),o=ctx.createOscillator(),o2=ctx.createOscillator(),fl=ctx.createBiquadFilter(),g=ctx.createGain();o.type=o2.type='sawtooth';o.frequency.value=f;o2.frequency.value=f*1.004;
    fl.type='lowpass';fl.Q.value=2;fl.frequency.setValueAtTime(400,t);fl.frequency.linearRampToValueAtTime(1600,t+.06);fl.frequency.linearRampToValueAtTime(900,t+d);
    g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+.03);g.gain.linearRampToValueAtTime(v*.6,t+d);g.gain.linearRampToValueAtTime(0,t+d+.08);
    o.connect(fl);o2.connect(fl);fl.connect(g);pan(g,-.2);for(const x of[o,o2]){x.start(t);x.stop(t+d+.1);}}
  // soft "ah" choir: detuned saws through two vowel formants
  function choir(t,ms,d,v){const g=ctx.createGain(),f1=ctx.createBiquadFilter(),f2=ctx.createBiquadFilter(),mix=ctx.createGain();f1.type=f2.type='bandpass';f1.frequency.value=650;f2.frequency.value=1100;f1.Q.value=f2.Q.value=4;
    g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(v,t+d*.35);g.gain.setValueAtTime(v,t+d*.7);g.gain.linearRampToValueAtTime(0,t+d+.6);
    const os=[];for(const m of ms)for(const dt of[-7,7]){const o=ctx.createOscillator();o.type='sawtooth';o.frequency.value=mtof(m);o.detune.value=dt;o.connect(mix);os.push(o);}
    mix.connect(f1);mix.connect(f2);f1.connect(g);f2.connect(g);pan(g,.3);for(const o of os){o.start(t);o.stop(t+d+.7);}}
  // hurdy-gurdy drone on D and A, always running
  const dg=ctx.createGain(),df=ctx.createBiquadFilter();dg.gain.value=0;df.type='lowpass';df.frequency.value=520;df.Q.value=1;
  {const l=ctx.createOscillator(),lg=ctx.createGain();l.frequency.value=.13;lg.gain.value=180;l.connect(lg).connect(df.frequency);l.start();}
  for(const [m,dt] of [[38,-4],[38,4],[45,0],[50,-3]]){const o=ctx.createOscillator();o.type='sawtooth';o.frequency.value=mtof(m);o.detune.value=dt;o.connect(df);o.start();}
  df.connect(dg);pan(dg,0);
  // the sequencer: steps of a bar, a 4-bar phrase for the flute, chords from the mood's progression
  let cur=null,want=null,nextT=0,step=0,bar=0,tune=null,tuneI=0,tuneLeft=0,lastTune='',lvl=-1;
  function resolve(name,biome){const m=Object.assign({name,key:name},MOODS[name]);if(name==='village'){Object.assign(m,BIOME_MUSIC[biome]||{});m.key=name+':'+(biome||'home');}return m;}
  function startTune(){const list=cur.tunes||[];tune=null;if(!list.length||!cur.flute||Math.random()<.3)return;
    let k=list[Math.random()*list.length|0];if(k===lastTune&&list.length>1)k=list[(list.indexOf(k)+1)%list.length];lastTune=k;tune=TUNES[k];tuneI=0;tuneLeft=0;}
  function playStep(t){
    if(want&&(!cur||want.key!==cur.key&&(step===0||want.name==='battle'&&step%4===0))){const first=!cur;cur=want;step=0;bar=0;tune=null;
      dg.gain.cancelScheduledValues(t);dg.gain.setTargetAtTime(cur.drone,t,first?.6:1.2);}
    const c=cur,s=step,chord=c.prog[bar%c.prog.length];
    if(s===0&&bar%4===0)startTune();
    const dv=c.drum&&c.drum[s];if(dv&&(!c.drumEvery||bar%c.drumEvery===0))drum(t,dv);
    const tv=c.tap&&c.tap[s];if(tv)tap(t,tv);
    const lo=c.lyre&&c.lyre[s];if(lo!==undefined&&lo!==MREST)pluck(t,50+deg(c.mode,chord+lo),c.lyreV*(s===0?1.2:1)*(.85+Math.random()*.3),(Math.random()-.5)*.6);
    const bo=c.bow&&c.bow[s];if(bo!==undefined&&bo!==MREST)bow(t,50+deg(c.mode,chord+bo),c.sd*.9,c.bowV);
    if(c.choir&&s===0)choir(t,[0,2,4].map(o=>50+deg(c.mode,chord+o)),c.sd*c.bar,c.choir);
    if(tune){if(tuneLeft<=0&&tuneI<tune.length){const [d,len]=tune[tuneI++];tuneLeft=len;if(d!==MREST)flute(t,62+deg(c.mode,d),len*c.sd*.95,c.flute);}tuneLeft--;}
    step++;if(step>=c.bar){step=0;bar++;}
    return c.sd;}
  return {
    setMood(name,biome){const m=resolve(name,biome);if(!want||want.key!==m.key)want=m;},
    level(v,t=ctx.currentTime,tc=.8){if(v===lvl)return;lvl=v;master.gain.cancelScheduledValues(t);master.gain.setTargetAtTime(v,t,tc);},
    tick(now){if(!want)return;if(nextT<now)nextT=now+.05;while(nextT<now+.4)nextT+=playStep(nextT);},
    get mood(){return cur&&cur.key;}};
}
let MUS=null,musicOn=true;
try{musicOn=localStorage.getItem('fjordheim-saga-music')!=='0';}catch(e){}
function toggleMusic(){musicOn=!musicOn;try{localStorage.setItem('fjordheim-saga-music',musicOn?'1':'0');}catch(e){}toast(musicOn?'Musik an':'Musik aus');if($('bMusic'))$('bMusic').textContent='Musik: '+(musicOn?'an':'aus');}
function musicUpdate(){
  if(!AC||AC.state!=='running')return;
  if(MUS===null){try{MUS=makeMusic(AC,AC.destination);}catch(e){MUS=false;}}
  if(!MUS)return;
  if(muted||!musicOn){MUS.level(0);return;}
  let mood='village',biome='home';
  if(mode==='title'||mode==='win'||mode==='loading')mood='title';
  else if(SAIL.on||ROW.on||mode==='cut')mood='sea';
  else if(enemies.some(e=>!e.dead&&e.state==='chase'))mood='battle';
  else{const I=isleOf(P.pos.x,P.pos.z);if(I)biome=I.biome;}
  MUS.setMood(mood,biome);MUS.level(mode==='dead'?.15:mode==='menu'?.35:.55);MUS.tick(AC.currentTime);
}
// browsers only allow sound after the first click or key press
addEventListener('pointerdown',()=>{if(!muted)ac();},true);addEventListener('keydown',()=>{if(!muted)ac();},true);""")
rep("const dt=Math.min(clock.getDelta(),.05);elapsed+=dt;const t=elapsed;","const dt=Math.min(clock.getDelta(),.05);elapsed+=dt;const t=elapsed;\n  musicUpdate();")
rep("else if(e.code==='KeyM'){muted=!muted;toast(muted?'Ton aus':'Ton an');}","else if(e.code==='KeyM'){muted=!muted;toast(muted?'Ton aus':'Ton an');}else if(e.code==='KeyN')toggleMusic();",2)
rep('<span><kbd>M</kbd>Ton an/aus</span>','<span><kbd>M</kbd>Ton an/aus</span><span><kbd>N</kbd>Musik an/aus</span>')
rep('<button id="bSound" type="button">Ton: an</button>','<button id="bSound" type="button">Ton: an</button><button id="bMusic" type="button">Musik: an</button>')
rep("  $('bSound').textContent='Ton: '+(muted?'aus':'an');\n","  $('bSound').textContent='Ton: '+(muted?'aus':'an');$('bMusic').textContent='Musik: '+(musicOn?'an':'aus');\n")
rep("$('bSound').addEventListener('click',","$('bMusic').addEventListener('click',toggleMusic);\n$('bSound').addEventListener('click',")
rep("if(location.hash==='#debug')window.__fj={","if(location.hash==='#debug')window.__fj={makeMusic,get MUS(){return MUS},")
