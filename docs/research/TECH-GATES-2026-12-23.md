# Where to gate industry in Too Much Tech

December 23, 2026 · Minecraft 1.21.1 · NeoForge 21.1.265 · Design research for [TMT-0040](../DECISIONS.md#tmt-0040--ae2-expansion-owner-directed-2026-12-23)

**Start with the first machine or component that buys a player a new capability.** A player who brings home one rocket engine can make a trip. A player who brings home a working production line can supply a colony. Decide which reward each expedition earns. The [equipment survey](EQUIPMENT-2026-12-23.md) identifies the personal rewards to check at each step.

## What the evidence covers

This is a partial, static survey of the [integration baseline](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/commit/8369e379beb81c1822289d4ed6b071eb7383740d) plus the six additions in TMT-0040. See the [pin register](../../manifest/mods.json) and [Packwiz files](../../mods) for exact builds and digests. The earlier November capture predates this roster. The evidence here comes from the pinned JARs, including recipes that load conditionally. A recipe ID such as `oritech:crafting/frame` maps to `data/oritech/recipe/crafting/frame.json`. A leading `#` marks a tag.

Counts below measure reach. Count each JSON recipe in the named JAR once per exact input `item` or `tag` value, including nested alternatives. Exclude result, output, byproduct and condition fields. Count compatibility recipes even if disabled. This misses code-defined mechanics, alternate field formats and indirect consumers. A high count identifies a promising ingredient to inspect. A hard gate requires confirming every way to obtain or replace it in a loaded pack.

## The best first experiments

| Capability | Best place to intervene | Why it matters |
|---|---|---|
| New JDT material tier | First craft of that tier's goo | One reusable block opens a family of conversions. Players can then scale production. |
| Industrial Foregoing machines | Each frame upgrade in the Dissolution Chamber | Four distinct frame tags, with different fluid prerequisites. Infinity equipment needs separate review. |
| Modern Industrialization electricity | Basic Machine Hull | 48 direct recipe references. A narrow transition out of steam, leaving steam tools available. |
| Higher-tier power generation | Powah capacitors and crystal recipes | The Dielectric Casing touches 67 recipes. Moving it would also delay the starter equipment. |
| Planetary flight | Engine Frame and successive rocket engines | Tier 1 starts with steel. Later engines consume the previous engine and local plates. |
| Interplanetary ME access | Quantum Bridge Card and the bridge infrastructure | Preserve convenient base crafting. Test whether a remote network can bypass a planned freight challenge. |
| Late personal equipment | Polonium pellets, Quantum Alloy Plates and Draconic cores | Equipment upgrades can come later than the machines used to make them. |

## Just Dire Things

The four ordinary crafting recipes are `justdirethings:gooblock_tier1` through `gooblock_tier4`. Each tier above the first consumes the previous block. The `raw_*_ore-goospread` recipes separately specify the minimum goo tier. The table lists distinct ingredients, not quantities.

| Tier | Goo | Additional ingredients | Block converted | Raw material |
|---|---|---|---|---|
| 1 | Primogel | Clay balls, dirt, rotten flesh, sugar | Iron | Ferricore |
| 2 | Blazebloom | Blaze powder, redstone dust, nether wart | Gold | Blazegold |
| 3 | VoidShimmer | Ender pearl, end stone, dragon's breath | Diamond | Celestigem |
| 4 | Shadowpulse | Sculk, sculk shrieker, echo shard | Netherite | Eclipse Alloy |

- **First access and replication differ.** Just Dyna Things supplies `justdirethings:gooblock_tier2-goospread_tag` through tier 4. Each requires the target tier and converts lower goo into an inactive block. Check activation and sharing on a server. This can multiply an existing unlock.
- Productive Bees has four matching `bee_conversion/justdirethings/*_bee` recipes using the corresponding goo. Check bee trading, feeding and comb output independently. Tiered coal also uses the goo ladder.
- **Equipment has a second control.** Ferricore feeds `justdirethings:upgrade_blank` (47 references), including templates. JDTE's Extended Upgrade uses Celestigem and feeds 17 recipes. For flight, invulnerability, instant breaking or ore vision, change only the relevant upgrade if ordinary factory access should remain open.
- Retaining dragon's breath as a prerequisite ties Celestigem to access to that resource. Check alternate sources before treating this as a dragon kill. If goo is supposed to gate only the material, also test direct ore, ingot and finished-item acquisition.

## Industrial materials and machines

| System | Material or process | Central blocks and components | Alternate routes and design consequences |
|---|---|---|---|
| Create | Andesite plus iron **or** zinc nuggets. Heated copper and zinc make brass. | Andesite Alloy (75), Andesite Casing (30), Brass Casing (11), Precision Mechanism (7). | Both mixing and crafting make alloy. Casings accept stripped wood or logs. A Mechanical Drill already needs only alloy, casing and iron. MI has `compat/create/assembler/precision_mechanism` using a gold plate, cogwheels and iron bolts. |
| Oritech | Nickel (42 references to `#c:ingots/nickel`), steel, magnetic coils, then Adamant. | Motor (36) feeds the Pulverizer and Assembler. Machine Frame Block has **one** direct reference, the Placer. Core 1 uses planks and a crafting table. | `motor/motorcraft` and `assembler/motor` both exist. Core 2 takes copper or iron. Core 3 can use carbon fibre or nickel. Nickel controls motorized industry much better than it controls entry into the whole mod. |
| Oritech advanced | Adamant uses nickel and diamond. Duratium feeds the Atomic Forge. Prometheum uses a Heisenberg Compensator and two Overcharged Crystals. | `crafting/atomicforge`, `atomicforge/prometheum`, Core 7. | `mixing/compat/create/duratium` accepts **Adamant and Netherite**. Foundry, Ender IO and IE routes use platinum and Netherite. The forge itself needs Duratium, so removing every pre-forge source creates a loop. Raw iron in `grinder/raw/iron` yields small nickel clumps. Check first-machine access before counting this as starter nickel. |
| Mekanism | Osmium ingots (26), redstone infusion, then diamond and refined obsidian. | Metallurgic Infuser, Basic Control Circuit tag (46), Steel Casing (28), Advanced, Elite and Ultimate circuits. | Osmium occurs independently in infuser, casing and basic circuit. Higher circuits have both crafting and `control_circuit/infused_*` recipes. Oritech's `atomicforge/compat/mekanism/basic_control_circuit` also uses osmium. Steel Casing alone leaves early metallurgy open. |
| Mekanism late game | Lead and steel casings for fission casings. Polonium pellets, Ultimate circuits, HDPE and induction cells for powered gear. | Teleportation Core for Digital Miner. Atomic alloy and Refined Obsidian for Atomic Disassembler. Polonium also feeds Fusion Reactor Frames. | The Disassembler can precede the Meka-Tool by a large margin. Gate it directly if mining speed matters. Preserve a route to fission before demanding polonium. |
| Modern Industrialization | Copper and tin economy, bronze, fire clay, then steel and circuits. | Bronze Machine Casing (20), Steel Machine Casing, Basic Machine Hull (48), Advanced, Turbo, Highly Advanced and Quantum hulls. | Bronze Boiler uses tank, fire clay bricks, plates and furnace. Steam Mining Drill uses iron, copper, diamond, bucket and furnace. Neither needs a bronze casing. Basic Hull uses steel casing, tin cable, analog circuit and redstone battery. Later casing materials include aluminum, stainless steel, titanium with chromium, then iridium. |
| Industrial Foregoing | Logs, iron and redstone block make Pity. Simple adds latex, Advanced pink slime and Netherite scrap, Supreme ether gas and Netherite ingots. | Frame tags Pity (28), Simple (12), Advanced (24), Supreme (5). Fluid Extractor, Latex Processing Unit and Dissolution Chamber all start from Pity. | Avoid requiring plastic or latex for Pity. The chamber takes `#c:plastics`. Other plastic suppliers may help. Infinity Drill, Hammer and Launcher use pink slime and a Tier 11 Range Addon directly. That addon takes latex, glass panes, redstone and emeralds. The Mob Slaughter Factory uses Pity. Gating Advanced frames alone misses this route. Ether gas uses a Wither and purple lens, and the Fluid Laser Base itself takes an Advanced frame. |
| PneumaticCraft | Compressed Iron via explosion crafting or the Pressure Chamber. Plastic has LPG and biodiesel routes. | Pressure Tube (40), Air Compressor, Pressure Chamber walls, Printed Circuit Board (23). | Preserve the first compressed iron source. The chamber is also a later iron-production route. Plastic scarcity alone cannot enforce oil access. |
| Immersive Engineering | Coke bricks, creosote and treated wood. Blast bricks use nether bricks and magma. | Engineer's Workbench, iron and steel mechanical components, Light and Heavy Engineering Blocks. | Both crafting and blueprints make the components. Other steel producers can skip the local blast furnace. Changing a Heavy Engineering Block targets large builds more precisely than restricting all steel. |
| Ender IO | Grains of Infinity plus iron make Void Chassis. | Void Chassis (12) for Alloy Smelter and SAG Mill, Basic Capacitor, then Double-Layer and Octadic. | **Both** `fire_crafting/deepslate_infinity` and `fire_crafting/bedrock_infinity` specify `minecraft:overworld`. Earth is planned as a distinct Lost Cities dimension. Test first access there. Milling cobbled deepslate already needs a mill that takes a Void Chassis. |
| Actually Additions | Black Quartz and iron for Iron Casing. Restonia and Black Quartz for Basic Coil. | Atomic Reconstructor, Advanced Coil (29). | Reconstructor takes the casing, iron and redstone. Do not require Restonia for the first reconstructor without another producer. |
| Powah | Dielectric Paste uses coal, clay and either lava or blaze powder. | Dielectric Casing (67), Energizing Orb and tier capacitors. | The capacitors for Spirited and Nitro use the corresponding crystal and a large basic capacitor. Check both branches before assuming a sequential upgrade chain. |
| Extreme Reactors | Graphite, iron, glass, uranium **or** yellorium. | Basic and Reinforced casings, Controller and Fuel Rod. | Controller and rod have separate uranium and yellorium variants. Reinforced casing has iron-block alternatives and recycling recipes. Steel alone is a poor gate. |
| Crossroads | Axles and gears have multiple metals. Lens Array takes diamond, emerald, ruby and pure quartz. | Lens Array (15), Beam Extractor, Detailed Crafter, then path-specific Copshowium equipment. | First Detailed Crafter uses tin, obsidian, a crafting table and Lens Array. Cheaper recipes already require specialization. Keep rotary play independent of beam progression. |
| Ad Astra | Steel → Desh → Ostrum → Calorite. | NASA Workbench, Engine Frame, Steel Engine, then Desh, Ostrum and Calorite engines. | Later engines consume the prior engine. Each rocket also takes matching tanks and blocks. Check fuel, oxygen, launch platform and a return route separately for Earth, Moon, Orbit and Mars. Eden is a resettlement destination. |
| Draconic Evolution | Draconium, gold and diamonds, then Nether Stars, awakened metal and Chaos fragments. | Draconium Core (60), Wyvern Core (40), Awakened Core, Chaotic Core. Fusion Crafting Core and tiered injectors control processing. | Check both the core and required injector tier. Chaotic Injector includes a dragon egg. Test repeatability and shared access on multiplayer worlds. |

## AE2 as a high-power industrial network

**Keep local storage useful early. Separate the ability to store something from the ability to produce or move it remotely.** A player who builds a factory on Mars could automate it with the same network tools they learned on Earth. The next breakthrough would be integrating the two sites.

| Capability | Concrete control | Routes to check |
|---|---|---|
| First network | Certus Quartz, Charged Certus, Fluix, printed circuits and Silicon Press | The Charger uses iron and copper. The Inscriber adds pistons. `ae2:transform/fluix_crystals` takes Charged Certus, redstone and Nether Quartz. The singular `fluix_crystal` recipe takes Charged Certus and Fluix dust. Standard calculation prints take Certus. Check meteorites, Mysterious Cube loot, crystal growth, block deconstruction and press copying before moving the first supply. |
| Local storage and crafting | Formation and Annihilation Cores, Logic and Calculation Processors, then Engineering Processors for the Drive | Controller needs smooth Sky Stone, Fluix and an Engineering Processor. Small controllerless networks and external inventories via Storage Bus make Controller and Drive poor universal locks. MI has a Packer route for printing and an Assembler route with molten redstone for finishing processors under `modern_industrialization:compat/ae2/`. The presses remain relevant. |
| Portable interface | AE2 Wireless Access Point and Wireless Crafting Terminal | Base AE2 offers direct and upgrade recipes. AE2WTLib adds pattern access, pattern encoding and a combined terminal. Its `quantum_bridge_card` uses Quantum Ring, Quantum Link and Advanced Card. Keep local crafting and remote reach separate. |
| Parallel fabrication | ExtendedAE Entro Crystal → Concurrent Processor. Entro Infused Ingot for Machine Frame and Assembler Matrix | Check Entro Seed on Fluix, recycling and the transform route. Both cutter and Inscriber can make prints. Both assembler and Inscriber can finish processors. The processor has 11 direct references. Review Infinity Cells independently of storage capacity. |
| Quantum computing | AdvancedAE Quantum Unit | **The addon list changes the recipe.** With ExtendedAE, `advanced_ae:eaequantumunit` uses Crafting Unit, Singularity and Concurrent Processor. The mutually exclusive `quantumunit` uses two Shattered Singularities instead of the processor. Editing only that recipe misses TMT. |
| Quantum equipment | Shattered Singularity → Quantum Alloy → Quantum Alloy Plate and Quantum Processor | The plate uses Netherite and a Nether Star. Check the alternate processor print using an alloy block. Chestplate takes a Quantum Storage Component, which takes a 256k cell component and spatial component. Quantum Upgrade Base feeds 24 recipes. Gate combat benefits separately from ordinary computing. |
| Chemistry | Applied Mekanistics Chemical Cell Housing uses osmium, Quartz Glass and redstone | Dedicated chemical cells, external storage and portable storage need separate testing. An interface with an existing tank may already cover the desired use. |
| Bulk storage | MEGA Cells Accumulation Processor and first 1M component | The 1M recipe consumes 256k components. Sky Steel for housings uses lava, Charged Certus, iron and Sky Stone. Bulk Cell Component adds spatial storage and a 1M component. Check chemical cells with Applied Mekanistics. |
| Power storage | Applied Flux energy components, FE Cell Housing and Flux Accessor | 1k component takes Redstone Crystal, Certus dust and Logic Processor. Housing uses insulating resin, redstone and Quartz Glass. The accessor needs an Energy Processor made via a Charged Redstone print. Compare remote FE delivery with Flux Networks before assigning an age. |

## Other controls worth testing

| Branch | First useful restriction | What could get around it |
|---|---|---|
| Refined Storage | Quartz Enriched Iron → Machine Casing (23), Processor Binding and processors | Quartz, iron, string and slime are widely available. Test this parallel digital path whenever delaying ME storage. |
| RFTools, XNet | RFTools Machine Frame uses iron, gold nuggets and blue dye. It feeds Builder, Dimension Builder and XNet Controller. | Prefer the quarry Shape Card for excavation or the Empty Dimlet and Dimensional Shard for dimensions. A frame change also delays logistics. |
| Flux Networks | Flux Dust → Flux Core with obsidian and an Eye of Ender, then Plug and Point | A Flux Controller alone misses both endpoints. Compare Applied Flux and other energy transport. |
| Integrated Dynamics, LaserIO, Modular Routers | Crystallized Menril, smelted Logic Chip (13), Blank Module (16), respectively | Menril trees vary by starting dimension. Raw Logic Chip needs clay, gold nuggets, a quartz block and redstone. A router uses its Blank Module as well as iron. These routes can supply early logistics without AE2. |
| Matter Overdrive | Tritanium plates and ingots for Machine Casing (15). Isolinear Circuits I–III for advanced devices. | MK1 takes iron, redstone and glass. Replicator specifically uses plates, MK3, Integration Matrix and ME Conversion Matrix. Check what it can copy before relying on scarce items. |
| Modern Foundry and Silent Gear | Grout → Seared Melter → Smeltery Controller via molten copper. Scorched Foundry Controller uses molten obsidian. Silent Gear has templates and blueprints. | Restricting only one controller or paper blueprints leaves the other production methods. For ammunition, track casting and recycling under [#71](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/71). |
| Scorched Guns and Create | Blueprint families, frames, firing units, case materials and ammunition | Iron Spear has Gun Bench and Create Mechanical Crafter paths. Heavy Gun Parts have Anthralite and treated iron options. Gibbs rounds use a Medium Diamond Steel Casing, Sheol Dust and advanced tips in both presses and sequenced assembly. Keep scavenged rifles possible while gating renewable ammunition. |
| Mystical Agriculture | Prosperity Shard for seed base and Infusion Crystal, Inferium for the essence ladder. | Altar and pedestals use stone, red wool and gold. Check seed acquisition and alternate crystal recipes. Essence recipes cover nickel, osmium, platinum, uranium, Certus, Grains of Infinity and Draconium. An output recipe alone does not establish access to the first seed. |
| Botania Revived | Livingrock for Mana Pool and Runic Altar. Runes, lapis and Manasteel for Terrestrial Agglomeration Plate. | The altar can use a Mana Pearl or Mana Diamond. Preserve the optional magitech path. |

## Before changing recipes

1. Pick one capability and write down which routes the player should retain. Decide whether one salvaged or traded item should unlock local reproduction.
2. Check the loaded recipe manager, resolved item tags, loot, trades, structure salvage, alternative drops and machine byproducts. Test the first specimen separately from sustainable production. Check seeds, bees, replication, recycling and quarry output.
3. From Earth, Moon, Mars and Orbit, trace a fresh start through power, life support, outbound travel and return. Keep a viable start even without another player. Test Ender IO first because its fire recipes name a dimension.
4. Prioritize a small trial with the four goo crafts, the three Dissolution Chamber frame upgrades and one MI hull. Verify that normal quantities are easy to automate after a breakthrough. No gate or planetary assignment in this document changes the pack.
