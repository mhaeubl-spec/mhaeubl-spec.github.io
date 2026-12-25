rep('#bMenu{margin-left:auto;pointer-events:auto;min-height:36px;padding:4px 12px;font-size:14px;text-align:center}',
'''.hbtns{display:flex;gap:6px;margin-top:8px;pointer-events:auto}
.hbtns button{flex:1;min-height:34px;padding:4px 8px;font-size:14px;text-align:center}
.lbl.isle em{font-size:30px}.lbl.isle span{font-size:13px;color:#e9f4ff}
#gear{background:rgba(6,14,20,.62);padding:12px 0}
.invbox{margin:auto;width:min(900px,calc(100% - 24px));max-height:calc(100% - 8px);overflow:auto;padding:16px 18px}
.invhead{display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:4px}
.invhead h2{font:400 34px/1 "Pirata One",serif;color:var(--gold);margin:0;flex:1 1 auto}
.purse{display:inline-flex;align-items:center;gap:6px;font-weight:800;font-size:18px}
.invhead button{text-align:center;min-width:110px}
.invsub{margin:0 0 10px;color:var(--muted);font-size:15px;min-height:1.45em}
.invsub.note{color:var(--gold)}
.invgrid{display:grid;grid-template-columns:1fr 1fr;gap:6px 22px}
.invgrid h3{font:400 23px/1 "Pirata One",serif;color:var(--gold);margin:6px 0 4px}
.gstats{display:flex;flex-wrap:wrap;gap:2px 14px;font-size:14px;color:var(--muted);margin:0 0 6px}
.gstats b{color:var(--ink)}
.item{display:flex;align-items:center;gap:10px;padding:8px 0;border-top:1px solid rgba(217,173,87,.25)}
.item .ic{width:42px;height:42px;flex:none;border-radius:8px;background:#1a110a;border:1px solid #5b4426;display:grid;place-items:center}
.item .ic svg{width:27px;height:27px}
.item .tx{flex:1 1 auto}
.item .tx .sl{display:block;font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:.07em;color:var(--muted)}
.item .tx b{display:block;font-size:16px;line-height:1.2}
.item .tx small{display:block;font-size:13px;color:var(--muted);line-height:1.3}
.item .tx small.st{color:var(--ink)}
.up{color:#8be38b}.dn{color:#ff8a7a}
.item .bt{display:flex;flex-direction:column;gap:4px;flex:none}
.item button{min-height:36px;padding:4px 10px;font-size:14px;text-align:center;min-width:112px}
.item button:disabled{opacity:.45;cursor:default}
.item.empty .tx b{color:var(--muted);font-weight:400;font-style:italic}
.empty-note{color:var(--muted);font-size:14px;padding:8px 0;border-top:1px solid rgba(217,173,87,.25)}''')
rep('  .keys{display:none}\n','  .keys{display:none}\n  .invgrid{grid-template-columns:1fr}.invhead h2{font-size:28px}.invbox{padding:12px}.item button{min-width:96px}\n')
rep('''      <span id="ideaBox" class="off" title="Geistesblitz"><i class="ico rune"></i><b id="ideaT">keine Idee</b></span>
      <button id="bMenu" type="button">Menü</button>
    </div>''','''      <span id="ideaBox" class="off" title="Geistesblitz"><i class="ico rune"></i><b id="ideaT">keine Idee</b></span>
    </div>
    <div class="hbtns"><button id="bGear" type="button">Ausrüstung</button><button id="bMenu" type="button">Menü</button></div>''')
rep('''      <span><kbd>R</kbd>Honigkuchen essen</span>''','''      <span><kbd>R</kbd>Honigkuchen essen</span>
      <span><kbd>I</kbd>Ausrüstung</span>''')
rep('''<div class="box panel"><h2>Platt wie eine Flunder!</h2><p>''','''<div class="box panel"><h2>Platt wie eine Flunder!</h2><p id="deadP">''')
rep('''<div id="dead" class="overlay" hidden>''','''<div id="gear" class="overlay" hidden>
  <div class="panel invbox" role="dialog" aria-labelledby="gearT">
    <div class="invhead"><h2 id="gearT">Ausrüstung</h2><span class="purse" title="Silber"><i class="ico coin"></i><b id="gearCoins">0</b></span><button id="bGearClose" type="button">Schließen</button></div>
    <p class="invsub" id="gearSub"></p>
    <div class="invgrid">
      <section><h3 id="gearLT">Angelegt</h3><div class="gstats" id="gearStats"></div><div id="gearL"></div></section>
      <section><h3 id="gearRT">Rucksack</h3><div id="gearR"></div></section>
    </div>
  </div>
</div>

<div id="dead" class="overlay" hidden>''')
