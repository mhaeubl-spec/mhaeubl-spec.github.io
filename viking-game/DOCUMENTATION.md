# Fjordheim-Saga: how the game was built

This document explains how Fjordheim-Saga was made: what it is, how the code is organised, how each system works, how it was built step by step, how it was tested, and how to change it.

- **Play it:** open [`index.html`](index.html) in a browser, or the GitHub Pages site under `viking-game/`.
- **Build tools and tests:** [`tools/`](tools/) (see [section 11](#11-build-pipeline-and-how-to-change-the-game)).

---

## Contents

1. [What the game is](#1-what-the-game-is)
2. [How it was developed (timeline)](#2-how-it-was-developed-timeline)
3. [Technology and ground rules](#3-technology-and-ground-rules)
4. [Code layout](#4-code-layout)
5. [The world: terrain, islands, water and sky](#5-the-world-terrain-islands-water-and-sky)
6. [Graphics and rendering](#6-graphics-and-rendering)
7. [3D models](#7-3d-models)
8. [Gameplay systems](#8-gameplay-systems)
9. [Interface, input and sound](#9-interface-input-and-sound)
10. [Testing](#10-testing)
11. [Build pipeline and how to change the game](#11-build-pipeline-and-how-to-change-the-game)
12. [Problems found and how they were fixed](#12-problems-found-and-how-they-were-fixed)
13. [Originality](#13-originality)
14. [Known limits and ideas](#14-known-limits-and-ideas)

---

## 1. What the game is

Fjordheim-Saga is a 3D action role-playing game that runs in the browser. All the text in the game is in German.

You play **Eira**, the smallest viking in the island village of Fjordheim. The village is full of very strong but not very clever men, and Eira solves problems with ideas rather than muscle. Later she finds a rune that gives her a "Geistesblitz" (a flash of inspiration, key Q).

At a glance:

| | |
|---|---|
| Islands | The home island plus 12 islands you reach by dragon boat |
| Quests | 15 quest lines (4 at home, 11 across the islands), tracked in a journal |
| Items | 93 weapons, helmets, chest armour, boots, rings and amulets |
| Traders | 13 (Ulf at home plus one on each island) |
| Enemies | 30 enemy types, 12 of them bosses |
| Saving | 3 save slots plus an autosave, stored in the browser |
| Devices | Keyboard and mouse, or touch with an on-screen joystick on phones and tablets |

### Controls

| Key | Action |
|---|---|
| W A S D / arrow keys | Walk (Shift to run); steer the dragon boat or the rowboat |
| Mouse drag | Turn the camera; mouse wheel zooms |
| E / Enter | Talk, open, board, dock or get out |
| F / click | Attack |
| Q | Geistesblitz (needs the rune) |
| R | Eat a honey cake to heal |
| I | Equipment and bag |
| J | Journal (Tagebuch) |
| P / Esc | Menu: save, load, new game |
| M | All sound on or off |
| N | Music on or off |

### Islands

| Island | Look | Highlights |
|---|---|---|
| Fjordheim (home) | Village, pine forest, fjord | Main story, rowboat, dragon boat |
| Bernsteinholm | Sandy beaches | Arne's glass floats, amber |
| Rabenfels | Bare rock | The raven who collects shiny things |
| Frostholm | Snow and ice | Frost fire (timed ember run) |
| Trollwald | Dark forest, giant mushrooms | Grumbold the mountain troll (feed him or fight him) |
| Glutholm | Volcano and lava | Glutwurm boss, lava that hurts |
| Säbelbucht | Pirate beach | Käpt'n Rotbart, gold piles, beached pirate ship |
| Schädelinsel | Dark rocky island | Skull rock, skeleton pirates, ghost ship |
| Sturmwacht | Green meadows | Stone castle, Queen Sigrun, the Black Knight |
| Funkelbucht | Purple-grey rock | Crystal, ruby and diamond coves, Kristalldrache |
| Ulfsvik | Meadows | Second viking village, Jarl Ulfgar's three trials |
| Erzholm | Brown rock, mountain | Gold mine and silver mine with rails and carts, dwarf forge, Goldschuppe the hoard dragon |
| Neu-Fjordheim | Meadows and fields | New settlement of Fjordheim's people: palisade with gate and watchtower, unfinished great hall, fields, fish racks, sheep; sea raiders behind the hills |

---

## 2. How it was developed (timeline)

The game grew over a series of requests. Each step was built, tested in a real browser, committed to the branch `claude/available-tools-9n40b1` and opened for review in PR #1.

| Step | Request | What was done | Commit |
|---|---|---|---|
| v1 | "A 3D viking RPG in the spirit of a classic viking cartoon" | An original game: Eira, the village, four story quests, combat, levels and the dragon-boat launch at the end | `845b4b1` |
| v2 | Save function | Menu with 3 save slots and an autosave | `55bc695` |
| v3 | More detailed graphics | Canvas-drawn textures, shadows, sky shader, wind sway, foam, fires, particles, better characters | `692aa91` |
| v4 | German translation | All text, menus and dialogue in German | `ebe72ed` |
| v5 | Boats look flooded | Water kept out of the hulls | `424f7b8` |
| v6 | Stern scroll looks disconnected | Stern post rebuilt to join the hull | `ab04f05` |
| v7 | Several islands, sailing, inventory, traders | 3 islands, free sailing, equipment slots, traders and items | `68cd07b` |
| v8 | More islands and more complex quests | Trollwald and Glutholm, 5 multi-island quests, the journal | `af91693` |
| v9 | Trees hide the player in the woods | Trees near the player or between camera and player fade out | `04dbe97` |
| v10 | Make the village rowboat usable | Board, row, land on any beach or pier, saved position | `c6681a9` |
| v11 | 2 pirate islands, a castle island, a gem-cove island, a 2nd viking village | 5 islands, 3 quests, 30 trader items, 10 enemy types | `6e7b784` |
| v12 | Nordic music | Generated folk music with moods for title, village, sea and battle, and a key that changes per island | `224fe4c` |
| v13 | A gold and silver island | Erzholm with two mines, a dwarf forge, a hoard dragon and the quest "Gold und Silber" | `687b352` |
| v14 | A new village called New Fjordheim; a pirate ship stuck in a hill | Neu-Fjordheim with a palisade, an unfinished hall and the quest "Neu-Fjordheim"; beached wrecks now measure the ground under the whole hull | `c0eba9f` |
| v15 | Walk into houses; the roof turns transparent inside; chests with silver or items | All 26 longhouses can be entered through an open door: walls collide, the floor is raised above the ground, and each house has a hearth, bed, table, shelf and barrels plus 43 chests in total | `f728c64` |
| v16 | Improve the graphics | Bloom, colour grading and vignette on desktops; water with ripples, sky reflection and sun glitter; drifting clouds in the sky; the camera moves in front of houses instead of cutting through them | `9310a43` |
| v17 | Rebuild the models with more detail | Characters with eyes (iris, pupil, shine, lids), smile, fringe, beard braids, hands, bracers, belt gear and patterned hems; jagged pines and snow pines, fuller birches, bushes with berries, finer rocks; ropes and a ridge cap on the thatch | `cbc8acf` |
| v18 | Rebuild animals, monsters, longship and props | Wolves with ruff, fur tufts, fangs, bushy tail and toes; crabs with shell bumps, eye stalks, jointed legs and toothed pincers; fire lizards with flank scales, belly bands, teeth, slit pupils, claws and a ringed tail; sheep with faces, ears and hooves; trolls with big noses, pointed ears, tusks and warts; skeletons with eye sockets, glowing eyes and teeth; longships with clinker planks, keel, steering oar, shield rims, dragon eyes and side ropes; barrels, crates, market stalls and the sheep pen fence with more parts | see git log |

Up to v6 the game was edited directly as one HTML file. From v7 on, every change was written as a patch script, so the history of each feature stays readable and the whole game can be rebuilt from scratch (section 11).

---

## 3. Technology and ground rules

- **One HTML file.** HTML, CSS and JavaScript are all in [`index.html`](index.html) (about 290 KB and 2,900 lines). There is no bundler, no framework and no server code, so it works on GitHub Pages and as a Claude artifact.
- **three.js r160** is the only library. It is loaded as a script from `cdn.jsdelivr.net`, and the code uses it as `T` (`const T=THREE`).
- **No asset files.** Every model, texture, sound, piece of music and icon is generated in code when the game starts:
  - textures are drawn on `<canvas>` elements
  - models are built from three.js primitives
  - sounds and music are synthesised with the Web Audio API
- **Deterministic world.** A seeded random number generator places everything, so the world looks the same on every visit and save files stay valid.
- **German UI, English code.** Player-facing text is German; identifiers and comments are English.
- **Runs on phones.** A "lite" mode (touch screen or small screen) lowers the pixel ratio and shadow resolution, and the HUD adapts to small screens.

---

## 4. Code layout

The script is split into sections marked with `/* ---------------- name ---------------- */` comments, in this order:

| Section | Contents |
|---|---|
| utilities | `$`, `clamp`, `lerp`, `sstep` (smoothstep), the seeded `rnd()` |
| world layout | Home island shape, village positions, the `ISLANDS` table, terrain height functions |
| renderer | WebGL renderer, lights, fog, camera, sky dome shader |
| textures | `TX`: canvas textures (grass, planks, thatch, stone, hull, cloth…) |
| materials & helpers | `M()`, `S()`, `TM()`, `mesh()`, wind-sway and tree-fade shader code |
| terrain | Terrain meshes with per-vertex biome colours |
| water | Animated sea, shallow-water tint and foam |
| distant mountains, clouds | The ring of fjord mountains and drifting clouds |
| reserved spots | Keeps trees and rocks away from buildings and paths |
| buildings & props | Longhouses, tents, fires, torches, flags, barrels, stalls, piers |
| the other islands | Builder loop for all 10 islands (yard, trader, biome details, castle, coves, village…) |
| longships | The dragon boat, the raiders' ship and the beached wrecks |
| vegetation | Instanced pines, birches, bushes, grass tufts and rocks |
| characters | `viking()` builder, animal and monster models |
| particles, birds, ambient | Sparks, smoke, gem sparkles, birds, butterflies, flags |
| items | `ITEMS` table and equipment stats |
| player, DOM, audio | Player state, HUD elements, sound synthesis |
| quests, NPCs, sheep, pickups | Story quests, villagers, collectibles |
| enemies | `ET` enemy table, spawning, AI, damage |
| island quests, outer-island quests | The 9 island quest lines |
| player actions, cutscene | Attack, idea, eat; the ship-launch cutscene |
| sailing, rowboat | Boat physics, docking and landing |
| input, dialog, equipment | Keyboard, mouse, touch, dialogue boxes, inventory and shop |
| save / load, slots & menu | Snapshot, restore, slots, title menu |
| HUD, projections | Bars, quest tracker, minimap, floating labels |
| main loop, boot | `frame()` and start-up |

### Game modes

A single `mode` variable drives the game. Each frame and each input handler checks it:

`loading → title → play ⇄ dialog / gear / menu / sail / row / cut → dead / win`

### Main loop

`frame()` runs every animation frame with `dt` capped at 0.05 s. It updates:

1. water, clouds, fires, coins and boats
2. NPCs, then the active mode: player movement and combat, sailing, rowing, or the camera orbit on the title screen
3. enemies, quests, timers, particles and emitters
4. camera, sun and shadow position, tree fade, HUD, minimap and labels

Then it renders.

---

## 5. The world: terrain, islands, water and sky

### Terrain

Ground height is a pure function, `groundH(x, z)`. It returns the higher of the home island's height (`mainH`) and each island's height (`isleH`). Collision, placement, the minimap and the water all use this one function, so they always agree with what you see.

Each island in the `ISLANDS` table is described by a few numbers:

```js
{id:'burg', name:'Sturmwacht', x:218, z:10, r:46, biome:'meadow', seed:8.2,
 base:3, flat:2.6, fl:[-3,17,1], peaks:[[-26,-13,5,140], ...], silver:220}
```

`isleH` builds the island from those numbers:

1. **Coastline:** a radius `r`, wobbled by two sine waves around the angle so islands are not circles.
2. **Rolling ground:** a base height plus low-frequency sine noise.
3. **Hills:** Gaussian bumps from `peaks`, given as `[u, v, height, width]` in island-local coordinates.
4. **Flat ground:** a flat yard around the trader. An optional extra disc `fl` flattens the ground for the castle and the Ulfsvik village.

All islands are oriented toward the home island. `I.at(u, v)` turns island-local coordinates (u = out to sea, v = sideways) into world positions. The pier, yard and treasure chest are placed this way.

### Biomes

`PAL` gives each biome its colours: wet sand, sand, two grass shades, dry grass, rock and dirt, plus thresholds for where sand turns into grass and where rock begins. The terrain mesh is coloured per vertex from height and slope.

`VEG` gives each biome its vegetation density. There are 9 biomes: home, sand, rock, snow, forest, lava, pirate, skull, meadow and crystal.

### Water

- One 1100 × 1100 plane whose vertices move every frame with a few summed sine waves (`waveY`).
- Around each island, a second mesh adds a turquoise shallow-water tint and a pulsing foam line. Both are baked once into canvas textures from `groundH`.
- The boats sample `waveY` to bob and roll on the waves.

### Sky and distance

- The sky is a large sphere with a small gradient shader and a soft sun glow.
- Fog fades distant islands into the horizon.
- A ring of jagged mountains, 440–550 units out, frames the fjord.

---

## 6. Graphics and rendering

- **Lighting:** a hemisphere light plus one shadow-casting sun. The sun's shadow camera follows the player, so shadows stay sharp near the player without a huge shadow map.
- **Tone mapping:** ACES filmic. Emissive things that must stay saturated (lava, gems) use `toneMapped:false`.
- **Textures:** about ten canvas textures (grass, planks, thatch, stone, cloth, hull, stripes…), drawn once with the seeded random generator and tiled with `texRep()`.
- **Instancing:** trees, bushes, grass tufts and rocks are `InstancedMesh`es, so thousands of plants render in a few draw calls.
- **Wind:** plant materials get a vertex-shader injection (`onBeforeCompile`) that sways them by height.
- **Tree fade (v9):** pines, birches, bushes and giant mushrooms share an extra shader injection. A tree fades when it is within 7 m of Eira, or close to the line from the camera to her. Faded trees are drawn with a 4 × 4 ordered dither pattern that keeps about 22 % of the pixels. This lets you see through trees without the sorting problems that real transparency causes. Fading is off on the title screen and while sailing.
- **See-through roofs (v15):** roof materials get a shader injection (`roofMat()`). While Eira is inside a house, every roof fragment above that house's walls is dithered away, in the same 4×4 pattern as the tree fade. The shadow pass gets a matching depth material (`roofDepth()`), so the room is sunlit as well. The camera also tilts down to at least 60° and comes closer.
- **Post-processing (v16, desktop only):** the scene is drawn into a half-float HDR target with 4× MSAA. A bright pass and two blur levels (half and quarter size) make the bloom. The final pass does the ACES tone mapping itself, then adds a little saturation, cool shadows and warm light, a gentle contrast curve, a soft vignette and dithering against banding. Phones (`LITE`) and `?nopost` in the URL skip all of this and render directly as before.
- **Glow without changing colours (v16):** flames, torches and glow sprites are made brighter than white so they bloom; the strongest colour channel is raised most, so orange stays orange. Materials that skip tone mapping (lava, gems, ore, the forge) get an input colour solved numerically, so that the ACES curve turns it back into their original colour.
- **Water (v16):** the water no longer uses flat facets. Its shader computes the normal from the slope of the big swell (the same formula as `waveY`) plus four small ripple waves that fade out in the distance, reflects the sky at grazing angles (Fresnel), and has a sharp sun highlight.
- **Sky clouds (v16):** the sky dome paints soft, slowly drifting clouds from fractal noise, shaded a little on one side, behind the low-poly 3D clouds.
- **Camera and houses (v16):** if a house stands between the camera and Eira, the camera moves in front of it.
- **Particles:** a custom point-sprite shader with two pools: glowing sparks and smoke. "Emitters" feed them for campfires, torches, the volcano, lava, the beacon and the gem sparkles.
- **Lite mode:** lower pixel ratio and a 1024 px shadow map on phones.

---

## 7. 3D models

All models are built from boxes, cylinders, cones, spheres and extruded shapes:

- **`viking(options)`** builds every person. It takes about 30 options (skin, hair, beard, braids, tunic, cape, fur collar, armour, helmet type and colour, wings or horns, shield colours, weapon, girth, scale…). Villagers, traders, the queen, pirates, skeletons, knights and Eira herself all come from this one function. Equipment changes Eira's model live.
- **Animals and monsters:** `wolfModel`, `crabModel` and `lizardModel`. The trolls are `viking()` figures with green skin, a large girth and scale. Colour parameters give variants, such as the grey wolf and Graufell, or the Kristalldrache, which is a large, pale-blue lizard.
- **Buildings:** `longhouse()` builds curved thatched roofs, carved gable ends, doors and plank walls. Other props include tents, stalls, barrels, crates, sacks, torches, flags with stripe textures, piers and campfires.
- **Longships:** `longship()` builds a planked hull with a dragon head, a stern scroll, shields along the sides, a mast and a striped sail. The same function makes the dragon boat, the raiders' ship, the pirate ship and the ghost ship with different colours.
- **Special builders added in v11:**
  - `castle()`: walls, battlements, six towers, gate, keep, banners and well. It returns a local-to-world mapper so NPCs can be placed inside.
- **More detail in v17:** `viking()` now adds coloured eyes (`o.eye`) with pupil, shine and upper lids, a smiling mouth, inner ears, a fringe when no helmet is worn, beard braids with gold beads, helmet rivets (helmets sit 5 cm higher so the eyes show), hands with fingers and a thumb, leather bracers, sleeve trims, a woven hem pattern (`o.pattern`), a V-neck trim, a belt buckle, pouch and knife, a cloak brooch, boot soles and extra leg wraps. `detailedPine()` builds pines from seven jagged tiers (`spiky()` pushes alternate rim points out and down like branch tips) with root flares, and the snow pine uses the same shape with snow on each tier. Birches have bark dashes, branches and eight leaf clumps; bushes have red berries; rocks use a finer, twice-jittered shape with a flat underside. Longhouses get a sill beam, a thatch ridge cap and rope bindings over the roof. On phones (`LITE`) trees and rocks use fewer tiers and segments. In the whole world this raises the triangle count from about 1.6 to 2.2 million, of which only the islands in view are drawn.
- **More detail in v18:** `wolfModel`, `crabModel` and `lizardModel` were rewritten with the same return value `{g,body,head,legs,tail,mat,headZ}`, so `animWolf` and the enemy code work unchanged. `sheepModel` got a face, ears, a nose, hooves and more wool. `viking()` has two new options: `troll` (used by `TROLL_LOOK`: big nose, nostrils, brow ridge, pointed ears, tusks, warts) and `bones` (skeleton pirates: dark eye sockets with glowing red eyes, a nose hole and a row of teeth). `longship()` adds four clinker plank lines, a curved keel, a steering oar, dragon eyes, nostrils and neck fins, a rim and strap on every shield, side ropes and a mast top. `barrel()` has four hoops, staves and a lid; `crate()` has frames, a diagonal brace and nails; `stallFrame()` gives every market stall front planks, cross beams and a fringe on the awning; the sheep pen posts have pointed tops and rope bindings.
- **Special builders added in v14:** `palisade()` (a ring of sharpened stakes as instanced meshes, with a gate), `watchtower()`, `fishRack()`, `cropField()` and `hallFrame()` (the unfinished hall with scaffolding).
- **Special builders added in v13:** `minePortal()` (timber-framed tunnel mouth set into the mountain), `rails()` (sleepers and rails that follow the ground from each mine towards the forge), `mineCart()`, `forge()` (furnace with fire and chimney smoke, anvil, quench barrel, roof) and `oreCluster()` for glowing gold and silver ore.
  - `gemCove()`: a horseshoe of rocks with glowing crystal clusters.
  - `skullRock()`, `goldPile()` and `pirateFlag()` (with a canvas-drawn skull texture).

---

## 8. Gameplay systems

### Walk-in houses (v15)

- Every longhouse except Neu-Fjordheim's quest hall is open. `longhouse()` builds four walls with a doorway, a door standing open inward, a stone step and a plank floor.
- Walls are capsule colliders (`addWall()`, checked in `collide()`). The old circles around each house stay in `solids` with the tag `house`, so nothing else gets placed inside, but `collide()` skips them.
- The floor sits above the highest ground inside the house, so no hill pokes through it; the stone base reaches down to the ground. `walkH()` returns the floor height inside a house and on its door step, for Eira and for wandering villagers.
- `furnish()` adds a hearth with a fire, a bed with fur and blanket, a table with stools, bowl, bread and mug, a shelf with pots, barrels and a shield. Big houses get a cauldron, a second bed and, in the chief's hall, benches.
- Chests: one in each small house (sometimes two), two in each big house, 43 in all. Opening one gives silver (8–33, or 18–57 in big houses) or, with a 42 % chance, a piece of trader gear Eira doesn't own yet (up to 75 silver in value, 110 in big houses). Opened chests are saved in `Q.house`.

### Player and progression

- Hit points, level, XP, silver, honey cakes and equipment.
- Each level needs `50 × level` XP and adds 20 maximum HP.
- Six equipment slots plus a bag: weapon, helmet, chest, boots, two rings and an amulet.
- Item stats are attack, defence, HP, critical chance, speed and regeneration. Some weapons glow.

### Combat and enemies

- Enemy stats live in the `ET` table: HP, damage, speed, reach, attack rate, aggro and leash range, XP, silver, size, armour and boss flag.
- Enemies wander, chase within their aggro range, return home past their leash range, and attack on a timer.
- Bosses have a title and a big health bar. Defeated bosses are recorded in `Q.sea.b`, which other quests check with `beaten(id)`.
- Ordinary enemies respawn after a while.

### NPCs and dialogue

- `addNPC()` creates villagers with an optional wander radius, a quest marker (`!` new, `?` ready) and an `act()` function.
- Dialogue is a box with buttons. The `say(name, text, choices)` helper takes a list of `{t: label, f: action}` choices.
- Traders open the equipment screen in shop mode with their six wares.

### Quests

Quest state is kept in one object, `Q`, which is saved as a whole. Each quest has a stage number `s` plus whatever it needs (collected ids, timers…). Three functions present quests:

- `questEntries…()` writes the current goal into the on-screen tracker and gives the minimap a target.
- `QUESTS` describes each quest's steps for the journal.
- `updateQuests()` runs every frame for timers, distance checks and boss checks.

| Quest | Where | Idea |
|---|---|---|
| Fest im Schlamm | Fjordheim | Haul logs for the mud festival |
| Die Wölfe im Kiefernwald | Fjordheim | Drive the wolves out of the forest |
| Die Rätsel des Runensteins | Fjordheim | Solve riddles and gain the rune (Geistesblitz) |
| Die grauen Segel | Fjordheim | Defend the village from raiders, launch the dragon boat |
| Die Inseln im Fjord | At sea | Visit every island |
| Schätze der Inseln | All islands | Open each island's treasure chest |
| Arnes Glaskugeln | Bernsteinholm | Find lost glass floats |
| Schätze für den Raben | Rabenfels | Trade shiny things with the raven |
| Das Frostfeuer | Frostholm and Glutholm | Carry an ember from the volcano to the frozen island within 180 s |
| Grumbolds Hunger | Trollwald | Feed the troll or fight him |
| Die fünf Schwestersteine | First five islands | Light five rune stones by answering riddles |
| Die Piratenkarte | Sturmwacht and the pirate islands | Beat both pirate captains, have the queen read the map, dig up the treasure |
| Funkelsteine | Funkelbucht and Sturmwacht | Collect 3 crystals, 3 rubies and 1 diamond; Edda makes crowns; give one to the queen |
| Der Wettstreit von Ulfsvik | Ulfsvik | Riddles, a timed beacon race and the giant wolf Graufell |
| Neu-Fjordheim | Neu-Fjordheim and Fjordheim | Fetch roof beams, bring Chief Bjarke's old banner from home, defend the gate against a raid; the great hall is then finished and the banner raised |
| Gold und Silber | Erzholm | Collect gold and silver ore at the two mines, defeat the hoard dragon for its fire, and Eitri forges the Zwergenhammer |

### Sailing (v7)

- After the launch cutscene, the dragon boat is boarded at a pier.
- The boat accelerates, turns and bobs on the waves. Its hull collides with land and other ships.
- Near a pier it can dock. The sea is limited to a 285-unit radius.

### Rowboat (v10)

- The small boat at the village pier works like a mini sailing system.
- It has slower speed, reverse and animated oars. Eira sits down and rows.
- She can land on any dry beach or pier within 6 m, and the boat stays where it was left, even across saves.

### Saving

- `snapshot()` collects the player, the whole `Q` object, collected coins and logs, boat positions, play time and the win state into a small JSON object (`v:1`).
- The autosave goes to `localStorage` key `fjordheim-saga-v1`. The 3 manual slots go to `fjordheim-saga-slots-v1`.
- Saving at sea or in the rowboat places Eira safely on land when the game is loaded.
- `applyState()` fills in fields missing from older saves, so saves from earlier versions still load.

---

## 9. Interface, input and sound

- **HUD (HTML/CSS over the canvas):** name and level, HP and XP bars, silver, cakes, idea cooldown, equipment and menu buttons, a quest tracker, and a round minimap.
  - The minimap is pre-rendered once from `groundH` and biome colours, then overlaid each frame with the player, quest targets, enemies and the boat.
  - Floating labels show names, quest markers and damage numbers projected from 3D positions.
- **Equipment screen:** slot grid, bag, item details and stat comparison. The same screen is the shop.
- **Journal:** active and completed quests with all steps ticked off.
- **Touch:** a virtual joystick, action buttons and drag-to-turn camera. Detected automatically.
- **Sound effects:** generated with Web Audio: tones with pitch slides and filtered noise bursts for swings, hits, coins, splashes, footsteps, level-ups and quest jingles. No audio files. M mutes everything.

### Music (v12)

The music is composed and played live by a small sequencer (`makeMusic()` in the "music" section). There are no audio files.

**Instruments:**

| Instrument | How it is made |
|---|---|
| Lyre | Karplus-Strong plucked string: a burst of noise circulates through a short delay line and is softened on every pass. Each pitch is rendered once and cached |
| Bone flute | Sine wave with a quiet octave, vibrato that fades in, and a breathy noise "chiff" at the start of each note |
| Hurdy-gurdy drone | Four detuned sawtooth waves on D and A through a lowpass filter that slowly opens and closes |
| Frame drum | A falling sine "thump" plus a short noise slap; a light rim tap on off-beats |
| Horsehair fiddle (battle) | Two detuned sawtooth waves through a filter that opens at the start of each bow stroke |
| Choir | Detuned sawtooth chords through two vowel formant filters ("ah") with slow swells |

Everything goes through a generated stereo reverb (a convolver with a decaying-noise impulse) and a gentle compressor.

**Composition:**

- Music is written in scale degrees, so the same tunes can be played in different modes (keys).
- Each mood has a progression of chords, a lyre arpeggio pattern, a drum pattern and a set of flute melodies.
- Melodies are 4 bars long. The flute plays two phrases out of three and picks a different tune each time, so the music does not repeat exactly.

| Mood | When | Mode | Feel |
|---|---|---|---|
| Title | Title screen and win screen | Aeolian | Slow, choir and flute, a drum every other bar |
| Village | Walking on land | Dorian | Lyre dance at a walking pace, flute tunes |
| Sea | Sailing, rowing, the launch cutscene | Aeolian, 6/8 | Rowing rhythm, choir |
| Battle | Any enemy is chasing Eira | Phrygian | Fast drums, fiddle ostinato, no flute |

The village mood changes with the island: pirate and beach islands play in a brighter Mixolydian mode; Rabenfels, Frostholm and Funkelbucht play in Aeolian; the Trollwald, Schädelinsel and Glutholm play in a dark Phrygian mode. Changes happen at the next bar so the music never cuts off mid-phrase; battle music starts within half a bar.

**Scheduling:** `musicUpdate()` runs every frame. It picks the mood from the game state and asks the sequencer to schedule notes up to 0.4 s ahead on the audio clock, so timing stays exact even when frames are uneven. Browsers only allow sound after a click or key press, so the music starts with the first interaction. The music volume is lower in the menu and after Eira is knocked out. The N key and the menu button turn it off, and that choice is remembered in `localStorage`.

---

## 10. Testing

All testing was done in a real browser, automated with **Playwright** driving headless Chromium. WebGL was rendered in software (SwiftShader) at about 2 frames per second.

### Debug hook

When the page is opened with `#debug` in the URL, the game exposes `window.__fj` with access to internal state: player, quests, islands, NPCs, enemies, camera, save, and helpers such as teleport. Tests use it to jump to places, fast-forward fights and read quest state.

### Test scripts

The scripts are in `tools/test/`:

| Script | Checks |
|---|---|
| `save.js` | New game, save to slots, reload, continue |
| `isles.js`, `isles2.js` | Launch the ship, sail to every island, dock, use traders and buy items |
| `play.js` | The whole main story from start to the win screen |
| `quests2.js` | The five island quests including timers, lava damage and save or reload mid-quest |
| `outer.js` | Screenshots of the five v11 islands and their structures |
| `outerq.js` | Pirate map, gems and Ulfsvik quests from start to reward, then save and reload |
| `row.js` | Board the rowboat, row, land on a beach, reboard, save and reload |
| `fade.js` | Before and after screenshots of the tree fade |
| `lava.js` | Lava colour and damage |
| `phone2.js` | Phone-size layout with touch controls |
| `neu.js` | Screenshots of Neu-Fjordheim, the whole "Neu-Fjordheim" quest including the raid, save and reload during and after the raid |
| `creatures.js` | Spawns rows of animals and monsters in the village for close-ups, plus the sheep pen, the market stall and the longship; run with a tag to compare before and after |
| `models.js` | Close-ups of faces and people, a forest, the home wood, the snow island and a roof; run with a tag to compare before and after |
| `gfx.js` | Screenshots of the village, a coast, a forest, the sea, the volcano and the gem cove at 1280×720; run with a tag (`node gfx.js a`) to compare before and after |
| `houses.js` | Ground under every house floor, walking in through the door with the keyboard (also into the chief's hall), walls holding from inside, roof fade, opening chests for silver and items, save and reload, screenshots inside |
| `wrecks.js` | Measures how far the terrain reaches into each ship's hull and takes a screenshot of each ship |
| `erz.js` | Screenshots of Erzholm, the "Gold und Silber" quest from start to reward, then save and reload |
| `music.js` | Renders each music mood offline to WAV, checks peak and loudness, and checks live mood switching and the music toggle |

Each test fails on any JavaScript error. Screenshots were inspected by eye after every visual change.

Every release was checked with the new feature's test plus the full regression set: save, isles, phone2, play and quests2.

---

## 11. Build pipeline and how to change the game

### Why patches

From v7 on, the game was not edited by hand. Every feature is a Python patch script in `tools/patch/`. The scripts are applied in order to the v6 game (`tools/base.html`).

Each patch uses two helpers:

- `rep(old, new, count=1)` replaces an exact piece of code. It **fails if the text is not found exactly `count` times**, so a patch can never silently apply in the wrong place.
- `region(a, b, new)` replaces everything between two markers.

| Patch | Feature |
|---|---|
| `p1_css_html` … `p9_ui` | v7: islands, terrain, vegetation, characters, player, items, sailing, UI |
| `pa_hud`, `pb_fixes` | v7: HUD, minimap, fixes |
| `pc_quests`, `pd_meta` | v8: Trollwald, Glutholm, island quests, journal |
| `pe_treefade` | v9: tree fade |
| `pf_rowboat` | v10: rowboat |
| `pg_islands`, `ph_people`, `pi_quests2`, `pj_meta2` | v11: five new islands, their people and quests |
| `pk_music` | v12: generated Nordic music |
| `pl_mine` | v13: Erzholm, the gold and silver island |
| `pm_neu` | v14: Neu-Fjordheim |
| `pn_ships` | v14: wreck placement that checks the ground under the whole hull |
| `po_houses` | v15: walk-in longhouses, see-through roofs, furniture and chests |
| `pp_gfx` | v16: post-processing, water shader, sky clouds, camera in front of houses |
| `pq_models` | v17: more detailed characters, trees, bushes, rocks and roofs |
| `pr_creatures` | v18: more detailed animals, monsters, longship and props |

### Rebuilding

```bash
bash viking-game/tools/build.sh
```

This script:

1. Applies all patches (`python3 patch/run.py`) to make `tools/fjordheim.html`.
2. Checks the JavaScript syntax with `node --check`.
3. Wraps the result in a full HTML page and writes `viking-game/index.html`.

The saved scripts rebuild the current `index.html` byte for byte.

### Running the tests

```bash
cd viking-game/tools/test
npm install            # installs three.js for offline use
npm install playwright # if Playwright is not installed globally
node save.js           # or any other test
```

The tests serve the game from a fake address and route the three.js CDN request to the local copy, so they run without internet access.

### Adding something new

1. Create a new patch file whose name sorts last, for example `pk_myfeature.py`.
2. Use `rep()` with enough surrounding code to be unique.
3. Typical places to hook in:
   - **New island:** add a row to `ISLANDS`, add an `ISLE_LOOK` entry for colours and texts, add a branch in the island builder loop, and add entries in `ISLE_NPC` and `TRADERS`.
   - **New item:** add an entry to `ITEMS`. Weapons need a `w:[kind,{colours}]` shape; armour needs a `look`.
   - **New enemy:** add an entry to `ET` and a model branch in `spawnEnemy`.
   - **New quest:** add state to the `Q` literal (both copies), normalise it in `applyState`, and add entries to the tracker, `QUESTS` (journal) and `updateQuests`.
4. Run `build.sh`, then the relevant tests.

---

## 12. Problems found and how they were fixed

| Problem | Cause | Fix |
|---|---|---|
| Boats looked flooded (v5) | The animated sea plane showed through the open hulls | Each hull got an invisible "lid" at its rim that writes only depth and is drawn before the water, so the water is never drawn inside a boat |
| Stern scroll looked detached (v6) | The curled stern post started away from the hull planks | Rebuilt as a chain of tapering segments that rises from the end of the hull and rolls into the scroll |
| Lava looked pale yellow (v8) | ACES tone mapping washed out the bright orange | Lava material set to `toneMapped:false` with a deeper colour and a pulsing glow |
| Quest items missing on some islands (v8) | Too few spots met the placement rules | Placement falls back to looser rules if strict rules find nothing |
| Hard to see Eira in forests (v9) | Trees between camera and player | Dithered tree fade (section 6) |
| Could not reboard the rowboat after landing on a beach (v10) | Eira landed farther away than the boarding range | Larger talk range, a closer landing search, and the boat stops instead of bouncing when it hits land |
| Sword visible while rowing (v10) | Weapon stayed in the hand | Weapon hidden while rowing, restored on landing |
| Sister-stone quest needed all ten islands (v11) | Quest code counted every island | It now uses only the five islands that have a rune stone |
| Pirate and ghost wrecks stuck in a hill (v14) | Placement only checked the ground at the middle of the ship, so the bow could end up inside a slope (up to 7 m) | Many beach spots and headings are tested; the ground is measured under the whole hull and the keel rests on its highest point |
| Roof shadow stayed on the floor inside houses (v15) | The shadow pass draws the roof's flat underside, which sat below the height limit used to hide the roof | The limit is now just above the wall tops; textured and plain roof parts also use separate shadow materials |
| Bjarke blocked the door of his hall (v15) | He stood 2.3 m straight in front of it, which did not matter while the door was closed | He now stands beside the door |
| Hidden parts showed anyway, and instanced stakes vanished (v14) | Static scenery is merged into a few big meshes at start-up; the merge ignores `visible` and does not understand instanced meshes | Parts that change during a quest, and instanced meshes, are added to the scene directly instead of the merged scenery |

---

## 13. Originality

The game was inspired by the general feel of classic children's viking cartoons: a small, clever hero in a village of strong men. All the names, characters, story, dialogue, art and music are original. It does not use or recreate any existing show's characters, names, designs or story.

---

## 14. Known limits and ideas

- The game is one large file. A module split would make editing easier, but it would need a build step or more requests on GitHub Pages.
- Boss fights in v11 were tested with shortcuts. Their balance has not been tested in full play.
- The Ulfsvik race gives about 17 seconds, which is easy when running.
- Saves live in the browser's `localStorage`, so they do not move between devices.
- Ideas for later: day and night, weather, more music themes (for example a boss theme), sailing races, an end-game quest linking the queen and both villages.
