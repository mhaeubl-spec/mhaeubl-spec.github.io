// Renders each music mood offline to WAV and checks levels; then checks the live mood switching in the game.
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
 const pg=await (await b.newContext({viewport:{width:800,height:500}})).newPage();const errs=[];pg.on('pageerror',e=>errs.push(e.message));
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});
 const sec=+(process.env.SEC||28);
 for(const [name,mood,biome] of [['title','title'],['village','village','home'],['pirate','village','pirate'],['skull','village','skull'],['sea','sea'],['battle','battle']]){
   const r=await pg.evaluate(async([mood,biome,sec])=>{const sr=44100,ctx=new OfflineAudioContext(2,sr*sec,sr),m=__fj.makeMusic(ctx,ctx.destination);
     m.setMood(mood,biome);m.level(1,0,.01);for(let t=0;t<sec-.5;t+=.1)m.tick(t);
     const buf=await ctx.startRendering(),L=buf.getChannelData(0),R=buf.getChannelData(1),n=L.length;
     let pk=0,ss=0;for(let i=0;i<n;i++){const v=Math.max(Math.abs(L[i]),Math.abs(R[i]));if(v>pk)pk=v;ss+=L[i]*L[i];}
     const ab=new ArrayBuffer(44+n*4),dv=new DataView(ab),ws=(o,s)=>{for(let i=0;i<s.length;i++)dv.setUint8(o+i,s.charCodeAt(i));};
     ws(0,'RIFF');dv.setUint32(4,36+n*4,true);ws(8,'WAVE');ws(12,'fmt ');dv.setUint32(16,16,true);dv.setUint16(20,1,true);dv.setUint16(22,2,true);dv.setUint32(24,sr,true);dv.setUint32(28,sr*4,true);dv.setUint16(32,4,true);dv.setUint16(34,16,true);ws(36,'data');dv.setUint32(40,n*4,true);
     for(let i=0;i<n;i++){dv.setInt16(44+i*4,Math.max(-1,Math.min(1,L[i]))*32767,true);dv.setInt16(46+i*4,Math.max(-1,Math.min(1,R[i]))*32767,true);}
     let s='';const u=new Uint8Array(ab);for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768));
     return {peak:pk.toFixed(3),rms:Math.sqrt(ss/n).toFixed(4),wav:btoa(s)};},[mood,biome,sec]);
   fs.writeFileSync(`../music-${name}.wav`,Buffer.from(r.wav,'base64'));console.log(name,'peak',r.peak,'rms',r.rms);}
 // live game: mood follows what Eira is doing
 const mood=()=>pg.evaluate(()=>__fj.MUS&&__fj.MUS.mood);
 await pg.mouse.click(400,300);await pg.waitForTimeout(1500);console.log('title screen mood:',await mood());
 await pg.click('#bNew');await pg.waitForTimeout(4000);console.log('village mood:',await mood());
 await pg.evaluate(()=>{const e=__fj.enemies.find(e=>!e.dead);__fj.tp(e.m.g.position.x+3,e.m.g.position.z+3);});await pg.waitForTimeout(5000);console.log('near enemy mood:',await mood());
 await pg.evaluate(()=>{for(const e of __fj.enemies)e.state='idle';__fj.launch();const I=__fj.ISLANDS.find(I=>I.id==='saebel');__fj.tp(I.yard.x,I.yard.z);for(const e of __fj.enemies)e.stun=999;});await pg.waitForTimeout(5000);console.log('pirate island mood:',await mood());
 await pg.keyboard.press('KeyN');await pg.waitForTimeout(500);console.log('after N: musicOn',await pg.evaluate(()=>localStorage.getItem('fjordheim-saga-music')));
 await pg.keyboard.press('Escape');await pg.waitForTimeout(600);console.log('menu button:',await pg.textContent('#bMusic'));await pg.screenshot({path:'../music-menu.png'});
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
