# Equipment and combat progression

December 23, 2026 · TMT · [Material and machine gates](TECH-GATES-2026-12-23.md) · [Pinned builds](../../manifest/mods.json)

These are **proposed comparisons**, with 0 for salvage, 1 for mechanical workshops, 2 for established industry, 3 for advanced factories, 4 for exotic materials, 5 for nuclear equipment, 6 for dimensional gear and 7 for the final rewards. Bands describe capabilities. A recipe can arrive much earlier or later. No equipment stats, recipes or drops were changed.

Sources include item names, recipes, language data and projectile definitions from the [TMT-0039 baseline](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/commit/8369e379beb81c1822289d4ed6b071eb7383740d), plus the code linked below. Tooltips and upstream defaults need confirmation in game. The comparisons cover the researched families, not a complete runtime item list.

## Armor, exploration and personal upgrades

| Band | Family | What the player gains or what to test |
|---|---|---|
| 0–2 | Vanilla leather, chain, iron, diamond, Netherite | Baselines for physical damage. Compare identical enchantments and health. |
| 0–3 | Silent Gear and Modern Foundry | Modular parts, repairs and modifiers. Include Traveler's, Plate and Slimy armor in the test. Compare materials from other mods. |
| 1–2 | Mekanism Tools bronze, osmium, steel and glowstone. Immersive Engineering steel and Faraday gear | Compare early metal availability and specialist protection. Include mob equipment and drops. |
| 1 utility | Oritech Exo Suit | Iron armor material, unbreakable. Helmet grants night vision, legs improve speed, boots prevent fall damage and chest supplies charge. Check jetpack variants. The actual chest needs an Advanced Battery and the helmet an Enderic Lens. Utility rating does not imply starter recipes. |
| 1–3 | Create copper and Netherite diving equipment | Backtank supplies air. Boots allow underwater footing. Full Netherite coverage including leggings supports lava exploration while air lasts. |
| 2–4 | Ad Astra Space, Netherite Space and Jet suits | Steel plus oxygen gear, then Ostrum and Netherite, then Calorite engine and tank. Test cold, heat, propulsion and remaining oxygen separately. |
| 2–3 | Crossroads Technomancy and PneumaticCraft | Compare goggles, Propeller Pack, Toolbelt and Enviro-Boots with the pneumatic helmet's tracking, charging chest, movement upgrades and pressure supply. |
| 2–3 | Botania Revived | Manasteel, Elementium and Terrasteel. Compare mana maintenance against electrical upkeep. |
| 2–4 | Scorched Guns, Matter Overdrive and Create: Chromeware | Scrap, Treated Brass, Diamond Steel, Anthralite, COG Knight and Exo Suit. Compare Tritanium and implants including Subdermal Armor, Countershell and Sandevistan. Check stacking with other slots. |
| 3 | Mekanism Tools Refined Obsidian | Raw full-set sum is 31 armor, 20 toughness and 0.8 knockback resistance. Test attribute caps and gun penetration. Compare Netherite at 20, 12 and 0.4. |
| 3–5 | Mystical Agriculture | Inferium through Supremium and Awakened Supremium. Compare armor, augments and resource automation together. |
| 3–5 | Just Dire Things | Ferricore through Eclipse Alloy. Test Flight, Death Protection, Invulnerability, Phase and X-ray individually. Flight uses an End Crystal, Instant Break a Nether Star and Netherite pickaxe. |
| 4–7 | Modern Industrialization | Diesel Jetpack, Gravichestplate for creative flight, then Quantum armor. Each Quantum piece contributes 25 percentage points to incoming damage cancellation. Check special damage separately. |
| 5 | AdvancedAE Quantum | ME-linked upgrades and utility. Compare with a disconnected network and disabled power. Distinguish `advanced_ae:quantum_chestplate` from `modern_industrialization:quantum_chestplate`. |
| 5 | Mekanism MekaSuit | Modular, energy-based protection. Compare a fresh suit, sustained recharge and a depleted suit. |
| 5–7 | Draconic Evolution | Wyvern, Draconic and Chaotic chestpieces with shields, flight and Undying. Test the Curios body slot over MekaSuit and each Quantum suit. Confirm stacking, recharge order and model visibility. |

## Weapons, mining and excavation

| Band | Family | Why it matters |
|---|---|---|
| 0–3 | Silent Gear, Modern Foundry and Mekanism Tools | Swords, axes, bows, pickaxes, hammers and paxels. Benchmark replacement cost, reach, harvesting tier and material traits. |
| 1–3 | Create | Potato Cannon and Extendo Grip can spend backtank pressure. Mechanical Drill contraptions and Mechanical Saws make bulk excavation and forestry available before powered handheld tools. |
| 1–3 | Create: Gunsmithing, Big Cannons and Chromeware | Flintlock, Revolver, Shotgun, Nailgun, Gatling, Blazegun, Launcher and grenades. Pneumatic Axe and Hammer have stone through Netherite heads. Separate artillery and autocannons from personal damage. Later test Mantis Blades, Gorilla Arms and Monowire. |
| 1–3 | Industrial tools | IE Mining Drill, saw, Revolver, Chemical Thrower and Railgun. Actually Additions Drill has 3×3 and 5×5 options, Fortune and Silk Touch. Pneumatic Jackhammer has bits and modes. Minigun uses specialized ammunition. |
| 1–4 | Oritech | Hand Drill, Chainsaw, Electric Mace and Enderic Railgun. Hand Drill needs Adamant, steel, motor and Enderic Compound. Railgun is also a mining and energy-transfer tool. |
| 1–7 | Modern Industrialization | Steam Mining Drill, Diesel Mining Drill and Quantum Sword. The steam tool can precede the wider steam factory. |
| 1–4 | Scorched Guns and Matter Overdrive | See the projectile sample below. CR4K Mining Laser is the excavation weapon. The gun called Drill is a volley rifle. Compare Phaser, Phaser Rifle, Plasma Shotgun, Ion Sniper and Omni Tool with heat and battery limits. |
| 2–5 | Alternative branches | Ender IO Dark Steel Sword, Crossroads Beam Staff and Beam Cannon, Botania Terra Blade and Terra Shatterer, Mystical Agriculture essence weapons and mining tools. Test high-end area mining and sustainability. |
| 3–5 | Mekanism | Atomic Disassembler fast efficiency 128 and full-charge attack modifier 20 in source defaults. Vein mining defaults off. Meka-Tool upgrades support vein mining, damage and teleportation. |
| 3–5 | Industrial Foregoing | Infinity Drill, Saw, Hammer, Trident and Launcher use pink slime and Tier 11 Range Addon. Infinity Charger needs an Advanced frame. Backpack has a separate recipe. Infinity Nuke uses ether gas and Nether Stars. |
| 4 | Oritech Prometheum | Pickaxe and Battleaxe both consume a Destroyer and Prometheum. Unbreakable, +2 reach. Pickaxe speed 24, enchantability 28, Netherite harvest level, 3×3 or single-block Silk Touch. Battleaxe fells trees. IDs use `promethium_pickaxe` and `promethium_axe`. |
| 4–5 | Just Dire Things | Eclipse Alloy sword, bow, pickaxe and paxel. Test Homing Arrow, Instant Break, Ore Miner, Ore X-Ray and Drops Teleport individually. |
| 5–7 | Draconic Evolution | Modular bows, swords and pickaxes from Wyvern to Chaotic. Staff of Power at Draconic and Chaotic. Compare shielded targets, area effects and charge drain. |

### Infinity Drill power milestones

| Stored FE | 0 | 4M | 16M | 80M | 480M | 3.36B | Maximum signed 64-bit value |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rank | Poor | Common | Uncommon | Rare | Epic | Legendary | Artifact |
| Face | 1×1 | 3×3 | 5×5 | 7×7 | 9×9 | 11×11 | 13×13 |

These are [upstream 1.21 thresholds](https://github.com/InnovativeOnlineIndustries/Industrial-Foregoing/blob/release-1.21/src/main/java/com/buuz135/industrial/item/infinity/InfinityTier.java). Test the actual selected area and depth before balancing. Treat Artifact as exceptional. Time a recharge using realistic generation and transfer rates.

### Scorched Guns 1.1.6.1

[Projectile data](https://github.com/ELMOSYG/scorched-guns-0.5.5-Unofficial-Port/tree/68bdd124dce17d9822d23427a684591afa1d5cd4/src/main/resources/data/scguns/guns) cross-checked against the pinned JAR. Raw values precede difficulty, criticals, attachments, falloff and mitigation. Penetration is the file's numeric field. A dash means omitted.

| Weapon | Damage | Penetration | Capacity | Projectile |
|---|---:|---:|---:|---|
| Makeshift Rifle | 8.5 | 2.0 | 16 | standard copper round |
| Turnpike | 14.5 | 2.5 | 6 | standard copper round |
| Iron Javelin | 15.5 | 3.0 | 9 | advanced round |
| Whistler | 19.0 | 3.0 | 1 | gibbs round |
| Iron Spear | 19.5 | 4.0 | 7 | gibbs round |
| Osgood .50 | 24.5 | 4.0 | 6 | beowulf round |
| Gauss Rifle | 26.0 | — | 7 | energy cell |
| Howler | 27.5 | 5.0 | 6 | krahg round |

Use the [planned Earth skeleton's Iron Spear](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/69) as the first armor benchmark. Its falloff starts at 45 blocks and ends at 100. Compare body shots at 20 and 64 blocks, then test headshots, sustained fire, and ordinary skeleton drops. The Osgood .50 is a revolver. The Howler is a separate sniper rifle.

## Evidence and test priorities

- [Oritech 1.2.13 registration](https://github.com/Rearth/Oritech/blob/v1.2.13/common/src/main/java/rearth/oritech/init/ToolsContent.java) and [tool classes](https://github.com/Rearth/Oritech/tree/v1.2.13/common/src/main/java/rearth/oritech/item/tools/harvesting).
- Mekanism 10.7.19 [armor material](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/tools/java/mekanism/tools/common/material/impl/RefinedObsidianMaterialDefaults.java), [gear defaults](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/config/GearConfig.java) and [Disassembler](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/item/gear/ItemAtomicDisassembler.java).
- [MI armor effects](https://github.com/AztechMC/Modern-Industrialization/blob/1.21.x/src/main/java/aztech/modern_industrialization/items/armor/MIArmorEffects.java), [Draconic slot logic](https://github.com/Draconic-Inc/Draconic-Evolution/blob/1.21/src/main/java/com/brandon3055/draconicevolution/items/equipment/ModularChestpiece.java) and [JDT ability definitions](https://github.com/Direwolf20-MC/JustDireThings/blob/1.21.1/src/main/java/com/direwolf20/justdirethings/common/items/interfaces/Ability.java) are branch references. Recheck against the pinned builds after changes.
- For mining, compare a fixed tunnel, a mixed ore vein and a single valuable block near a machine. Record time, yield, collateral breaks, charge or fuel spent, and recharge cost. Separate the first usable tool from sustainable throughput. No gameplay measurements have been claimed.
