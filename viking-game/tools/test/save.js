const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const ctx=await b.newContext({viewport:{width:1280,height:760}});const pg=await ctx.newPage();
 const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()==='error')errs.push('CONSOLE '+m.text())});
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 const html='<!doctype html><html><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 const w=ms=>pg.waitForTimeout(ms);
 const tp=async(x,z)=>{await pg.evaluate(([x,z])=>__fj.tp(x,z),[x,z]);await w(250);};
 const tpTo=async(key,off)=>{await pg.evaluate(([k,o])=>{const n=__fj.npcs[k];__fj.tp(n.pos.x,n.pos.z+o);},[key,off]);await w(300);};
 const talk=async(...o)=>{await pg.evaluate(()=>{const h=__fj.npcs.harek;h.w.tx=h.w.cx=-12;h.w.tz=h.w.cz=6;h.pos.x=-12;h.pos.z=6;});await pg.keyboard.press('KeyE');await w(250);for(const x of o){await pg.keyboard.press('Digit'+x);await w(250);}};
 const st=async l=>console.log(l,JSON.stringify(await pg.evaluate(()=>({mud:__fj.Q.mud,coins:__fj.P.coins,lvl:__fj.P.lvl,shipZ:+__fj.ship.position.z.toFixed(1),logsVisible:__fj.logItems().filter(l=>l.g.visible).length,wolves:__fj.enemies.filter(e=>!e.dead).length,mode:__fj.mode}))));
 await pg.goto('http://local.test/#debug');await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:90000});await w(500);await pg.click('#bNew');await w(300);
 await tpTo('chief',1.8);await talk(1);await tpTo('torvald',-1.8);await talk(1,1);
 await tp(-20,-14);await tp(6,-14);  // one log, one coin
 await st('before save');
 await pg.keyboard.press('Escape');await w(300);
 await pg.click('#slots .slot:nth-child(2) button');await w(400);
 await pg.screenshot({path:'../s10-menu.png'});
 await pg.click('#bResume');await w(200);
 await tp(16,-21);await tp(-4,-31);await tpTo('torvald',-1.8);await talk(1);
 await st('after talk');await pg.waitForFunction(()=>__fj.mode==='play',null,{timeout:400000}).catch(async e=>{await st('TIMEOUT');console.log('ERRS',errs.slice(0,5).join('\n'));console.log('fps',await pg.evaluate(()=>new Promise(r=>{let n=0;const t0=performance.now();(function f(){n++;if(performance.now()-t0<3000)requestAnimationFrame(f);else r(n/3);})();})));await pg.screenshot({path:'../dbg.png'});throw e;});
 await st('after launch');
 await pg.click('#bMenu');await w(300);
 const load=pg.locator('#slots .slot:nth-child(2) button',{hasText:'Laden'});await load.click();await w(200);await load.click();await w(600);
 await st('after load slot1');
 // reload page, load from title
 await pg.reload();await pg.waitForFunction(()=>window.__fj&&__fj.mode==='title',null,{timeout:90000});await w(500);
 console.log('title buttons:',await pg.evaluate(()=>['bCont','bLoad'].map(id=>id+':'+!document.getElementById(id).hidden).join(' ')));
 await pg.click('#bLoad');await w(300);await pg.screenshot({path:'../s11-titleload.png'});
 await pg.locator('#slots .slot:nth-child(2) button',{hasText:'Laden'}).click();await w(800);
 await st('loaded from title');
 console.log(errs.join('\n')||'no errors');await b.close();
})();
