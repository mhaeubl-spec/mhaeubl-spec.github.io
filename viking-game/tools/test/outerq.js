const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:800,height:500}});const errs=[];
 const html='<!doctype html><html lang="de"><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 const open=async()=>{const pg=await ctx.newPage();pg.on('pageerror',e=>errs.push(e.message));
  await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
  await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
  await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
  await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:120000});return pg;};
 let pg=await open();await pg.click('#bNew');await pg.waitForTimeout(600);
 const ev=(f,a)=>pg.evaluate(f,a),W=ms=>pg.waitForTimeout(ms);
 const Qs=async l=>console.log(l,JSON.stringify(await ev(()=>({k:__fj.Q.karte,g:__fj.Q.gems,w:{s:__fj.Q.wett.s,done:__fj.Q.wett.done,race:__fj.Q.wett.race,t:Math.round(__fj.Q.wett.t)},coins:__fj.P.coins,wpn:__fj.P.gear.weapon,bag:__fj.P.bag,mode:__fj.mode,near:__fj.near}))));
 const talk=async(key,choices,lbl,off=1.1)=>{await ev(([k,o])=>{const n=__fj.npcs[k],p=n.pos;__fj.tp(p.x+o,p.z+o);},[key,off]);await W(700);
   const nr=await ev(()=>__fj.near);if(nr!==key)console.log('  WARN near',nr,'wanted',key);
   await pg.keyboard.press('KeyE');await W(500);
   for(const c of choices){if(await ev(()=>__fj.mode)!=='dialog')break;await pg.click(`#dlg button >> nth=${c}`).catch(e=>console.log('  no button',c));await W(400);}
   for(let i=0;i<3&&await ev(()=>__fj.mode)==='dialog';i++){await pg.keyboard.press('Escape');await W(300);}
   if(lbl)await Qs(lbl);};
 await ev(()=>{__fj.launch();__fj.P.maxHp=99999;__fj.P.hp=99999;for(const e of __fj.enemies)e.stun=9999;});
 // pirate map
 await talk('sigrun',[0],'karte start');
 await ev(()=>{__fj.Q.sea.b.push('rotbart');});await W(800);await Qs('rotbart beaten');
 await ev(()=>{__fj.Q.sea.b.push('knochenhand');});await W(800);await Qs('both beaten');
 await talk('sigrun',[0],'sigrun map');
 await ev(()=>{const p=__fj.MAPX;__fj.tp(p.x+1.5,p.z);__fj.cam.dist=7;__fj.cam.pitch=.5;});await W(1500);await pg.screenshot({path:'../o-dig.png'});
 await ev(()=>{const p=__fj.MAPX;__fj.tp(p.x,p.z);});await W(900);await Qs('dug');
 // gems
 await talk('edda',[0,0],'gems start');
 const gp=await ev(()=>__fj.GEMP.map(p=>[p.x,p.z]));
 await ev(()=>{const p=__fj.GEMP[0];__fj.tp(p.x+1.4,p.z);__fj.cam.dist=6;__fj.cam.pitch=.5;});await W(1500);await pg.screenshot({path:'../o-gem.png'});
 for(const [x,z] of gp){await ev(([x,z])=>__fj.tp(x,z),[x,z]);await W(800);}
 await Qs('gems collected');
 await talk('edda',[0,0],'edda crowns');
 await talk('sigrun',[0],'crown delivered');
 // Ulfsvik
 await talk('ulfgar',[0],'wett start');
 await talk('bragi',[0,0,1,2,0],'bragi');
 await talk('ulfgar',[0],'race start');
 await ev(()=>{const b=__fj.ISLANDS.find(I=>I.id==='ulfsvik').beacon;__fj.tp(b.x+1.5,b.z);});await W(1200);await Qs('at beacon');
 await ev(()=>{const b=__fj.ISLANDS.find(I=>I.id==='ulfsvik').beacon;__fj.tp(b.x+4,b.z+3);__fj.cam.yaw=Math.atan2(-4,-3)+Math.PI;__fj.cam.dist=9;__fj.cam.pitch=.35;});await W(2000);await pg.screenshot({path:'../o-beacon.png'});
 await ev(()=>{const u=__fj.ulfgar.pos;__fj.tp(u.x+1.5,u.z+1.5);});await W(1200);await Qs('back at ulfgar');
 await ev(()=>{__fj.Q.sea.b.push('graufell');});await W(1000);await Qs('graufell');
 await talk('ulfgar',[0],'wett reward');
 await pg.keyboard.press('KeyJ');await W(800);await pg.screenshot({path:'../o-journal.png'});await pg.keyboard.press('KeyJ');await W(300);
 // race failure path in a reload
 await ev(()=>__fj.save());await pg.close();
 pg=await open();await pg.click('#bCont');await W(1500);
 console.log('reload',JSON.stringify(await pg.evaluate(()=>({k:__fj.Q.karte.s,g:__fj.Q.gems.s,w:__fj.Q.wett,fire:__fj.emitters?1:0}))));
 console.log('ERRORS:',errs.join('|')||'none');await b.close();})();
