const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
 const pg=await b.newPage({viewport:{width:1280,height:760}});
 const errs=[];pg.on('pageerror',e=>errs.push('PAGEERR '+e.message));pg.on('console',m=>{if(m.type()==='error')errs.push('CONSOLE '+m.text())});
 await pg.route('**/cdn.jsdelivr.net/**',r=>r.fulfill({path:path.join(__dirname,'node_modules/three/build/three.min.js'),contentType:'application/javascript'}));
 await pg.route('**/fonts.googleapis.com/**',r=>r.fulfill({body:'',contentType:'text/css'}));
 const html='<!doctype html><html><head><meta charset="utf-8"></head><body>'+fs.readFileSync('../fjordheim.html','utf8')+'</body></html>';
 await pg.route('http://local.test/**',r=>r.fulfill({body:html,contentType:'text/html'}));
 await pg.goto('http://local.test/#debug');await pg.waitForTimeout(1500);
 await pg.click('#bNew');await pg.waitForTimeout(400);
 const w=ms=>pg.waitForTimeout(ms);
 const tp=async(x,z)=>{await pg.evaluate(([x,z])=>__fj.tp(x,z),[x,z]);await w(250);};
 const tpTo=async(key,off=1.8)=>{await pg.evaluate(([k,o])=>{const n=__fj.npcs[k];__fj.tp(n.pos.x,n.pos.z+o);},[key,off]);await w(300);};
 const talk=async(...opts)=>{await pg.evaluate(()=>{for(const [k,x,z] of [['harek',-12,6],['bo',12,8],['freya',-14,12]]){const h=__fj.npcs[k];if(h.w){h.w.tx=h.w.cx=x;h.w.tz=h.w.cz=z;}h.pos.x=x;h.pos.z=z;}});await w(100);await pg.keyboard.press('KeyE');await w(250);console.log('  talking to:',await pg.evaluate(()=>document.getElementById('dlgN').textContent));for(const o of opts){await pg.keyboard.press('Digit'+o);await w(250);}};
 const st=async(l)=>console.log(l,JSON.stringify(await pg.evaluate(()=>({Q:__fj.Q,lvl:__fj.P.lvl,xp:__fj.P.xp,hp:Math.round(__fj.P.hp),coins:__fj.P.coins,weapon:__fj.P.gear.weapon,rune:__fj.P.rune,mode:__fj.mode}))));
 // Quest 1
 await tpTo('chief',1.8);await talk(1);await st('after chief');
 await tpTo('torvald',-1.8);await talk(1,1);await st('after torvald');
 for(const [x,z] of [[-20,-14],[16,-21],[-4,-31]]){await tp(x,z);await w(200);}
 await st('logs');
 await tpTo('torvald',-1.8);await talk(1);await w(2500);await pg.screenshot({path:'../s4-launch.png'});await pg.waitForFunction(()=>__fj.mode==='play',null,{timeout:400000});await st('launched');await pg.screenshot({path:'../s4b-afterlaunch.png'});
 // Quest 2 wolves
 await tpTo('asta',1.8);await talk(1);
 let kills=0;
 for(let i=0;i<60&&kills<4;i++){
   const pos=await pg.evaluate(()=>{const e=__fj.enemies.find(e=>e.type==='wolf'&&!e.dead);return e?[e.m.g.position.x,e.m.g.position.z]:null});
   if(!pos)break; await tp(pos[0]+1.2,pos[1]);
   for(let k=0;k<6;k++){await pg.keyboard.press('Space');await w(450);}
   kills=await pg.evaluate(()=>__fj.Q.wolves.k);
 }
 await pg.screenshot({path:'../s5-wolves.png'});
 await st('wolves');
 await tpTo('asta',1.8);await talk(1);await st('asta reward');
 // Quest 3 riddles
 await tpTo('gunnhild',1.8);await talk(1);
 await pg.evaluate(()=>__fj.tp(__fj.stone.x+1.8,__fj.stone.z+1.2));await w(300);
 await pg.keyboard.press('KeyE');await w(250);await pg.screenshot({path:'../s6-riddle.png'});
 await pg.keyboard.press('Digit1');await w(250);await pg.keyboard.press('Digit2');await w(250);await pg.keyboard.press('Digit3');await w(300);
 await st('riddles');
 await tpTo('gunnhild',1.8);await talk(1);await st('rune');
 // Quest 4 raid
 await tpTo('chief',1.8);await talk(1);await st('raid start');
 await pg.evaluate(()=>{__fj.P.lvl=6;__fj.P.maxHp=200;__fj.P.hp=200;});
 for(let i=0;i<80;i++){
   const pos=await pg.evaluate(()=>{const e=__fj.enemies.find(e=>e.type!=='wolf'&&!e.dead);return e?[e.m.g.position.x,e.m.g.position.z,e.type]:null});
   if(!pos)break; await tp(pos[0]+1.4,pos[1]);
   if(pos[2]==='boss'){await pg.keyboard.press('KeyQ');}
   for(let k=0;k<6;k++){await pg.keyboard.press('Space');await w(450);}
   await pg.evaluate(()=>{__fj.P.hp=__fj.P.maxHp;});
   if(i===3)await pg.screenshot({path:'../s7-raid.png'});
 }
 await st('raid');
 await tpTo('chief',1.8);await talk(1);await w(500);await pg.screenshot({path:'../s8-win.png'});await st('win');
 console.log(errs.join('\n')||'no errors');
 await b.close();
})();
