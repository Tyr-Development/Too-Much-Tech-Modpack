# Sandbox milestone 0 — owner direction, 2026-11-28

- Install The Lost Cities and In Control! on the 1.21.1 NeoForge baseline.
- Temporary player start is the ordinary Minecraft Overworld, not the Lost Cities world preset. Do not enable city generation or Earth-specific spawn overrides globally during this milestone.
- Eden must be free of **modded generated structures**. This does not imply disabling vanilla structures, modded ores, or ordinary tech gameplay. Exact final dimension ID and Earth/Eden travel wiring remain open; do not equate the temporary Overworld with a finalized Eden implementation.
- Later Earth can receive ruined-city generation and dimension-scoped cyborg spawn rules. Do not apply those to Eden.
- Goal: normal survival and independent access to technology systems before quests, Ohm, custom paths or final travel gates.

## First installation increment
The provider IDs in `manifest/sandbox-pin-requests.json` are exact, researched Minecraft 1.21.1 NeoForge listings. In Control 10.3.1 is a beta (chosen for this sandbox); Lost Cities 8.4.8 is a release. Both are MIT-listed. Provider metadata and dependency closure are verified by the resolver; JAR runtime compatibility is not proven. The exact provider metadata was resolved and the resulting lock passed static validation in [CI run 46227866981](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46227866981). Both Packwiz metadata files are committed on this workstream; JAR downloads and runtime remain untested.

Run `python3 scripts/prepare_modrinth_pins.py` to preview metadata (no JAR downloads). On the dedicated integration writer's isolated checkout, `python3 scripts/prepare_modrinth_pins.py --apply` writes exact Packwiz metadata, updates index and pack hashes, and marks only those rows pinned. Then run the existing quick checks and review/commit the resulting diff. A required dependency that is not explicitly pinned stops the operation; resolve it with a reviewed exact version rather than silently selecting latest.

## Remaining infrastructure
1. Reconcile approved selection PRs #16 and #20 and this increment on the single integration writer; #18 is a separate policy stream.
2. Freeze the remaining approved, compatible target files with provider identity, exact artifact, dependencies, side, license and hashes. Resolve mutually exclusive binary forks and hold unavailable targets. Isolated alpha candidates may need separate runs. No mechanical-overlap exclusions.
3. Add a CurseForge exact-file resolver and common metadata validation; carry over appropriate TMM methods, not magic-specific configs.
4. Develop guarded full assembly, NeoForge server smoke and Prism packaging from immutable source. No full run is authorized by this source task; each run requires a separate owner-approved exact SHA/scope, manual-only trigger, default-false job guard and fresh authorization for retries.
5. Before Eden acceptance, enumerate **all** modded structure providers, including procedural generation outside the vanilla structure registry, then disable their generation specifically in Eden; test multiple new seeds and dimensions. Ordinary Overworld start is not evidence of structure-free Eden.

QA A: metadata fixture tests and quick CI; inspect approved/pinned counts and all hash/dependency records. QA B: after separate boot authorization, verify dimension/world preset and actual registry IDs before issuing commands. QA C: new-world survival, no city takeover of Overworld, normal resource acquisition, machine crafting, save/restart; later Eden structure census. All runtime QA NOT RUN.

## Integration agent — current infrastructure
PRs #16/#20/#21 merged into integration; #18 into main. The seven additional approved targets are entered in the register, not pinned. Donor reference TMM 4675ce623c2a72d82f1e5d9849088a102f9a16b6 is read-only metadata provenance. Census uses exact provider identity, Minecraft and loader metadata; candidates are not approvals of exact files. Missing CurseForge key, unsupported provider and fork/isolated decisions are explicit unresolved results. Review licenses, sides, dependency closure, versions and hashes before committing any candidate. No TMM config or JAR is copied.

The new smoke workflow is manual-only, default false, exact integration SHA, first run attempt only. It downloads only indexed hash-pinned server files and starts a disposable ordinary Overworld. It refuses unresolved donor assembly; it does not publish or package a Prism instance. A smoke of only the two currently indexed tools is a pilot, not a full technology sandbox. Review current active roster and request separate run-specific approval before dispatch. This agent's connector has no workflow dispatch operation; use GitHub Actions manual dispatch after approval. Quick CI and the roster census do not boot Minecraft.

### First reviewed pin batch
CI [46229674115](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46229674115) resolved 46 metadata candidates, 94 unresolved, nine isolated review, 62 inactive, two already pinned; 61 frozen donor candidates overlap these categories. Promoted 20 standard-license candidates with provider-declared required dependencies closed in this subset. 22 total exact Packwiz pins. Core examples: Mekanism, Crossroads with Essentials, PneumaticCraft, Embers; client/server sides from provider. This is a metadata-only candidate, not proof of JAR-declared dependency closure or a full tech sandbox. CurseForge secret absent. Manual review of remaining licenses, missing required libraries, donor candidates, official mirrors, and beta/alpha versions remains. No binary or gameplay tests run.

### Second pin pass and dispatch wiring
Publisher Modrinth mirrors expanded to Mekanism modules, Create Crafts & Additions, Ender IO and Evolution; Patchouli uses exact NeoForge release ID BIogJv2D. CC-BY permitted for private metadata-linked QA. Four identified custom-license tech releases are eligible for official provider downloads only, not redistribution; distribution review remains pending. Independent console #23 and main bridge PR #24; integration runner validates exact TMT receipt or direct owner identity. No smoke or release authorized by this change. See CI evidence before merging.

Second reviewed batch: seven exact pins from CI 46232732742: Create, Create Crafts & Additions, Ender IO, CC:Tweaked, Mekanism Generators/Additions/Tools. 29 total. Runtime NOT RUN.

Third reviewed batch: 12 exact pins, including Oritech, Actually Additions, Patchouli, KubeJS, JEI, LootJS and six provider-declared libraries. Evidence: CI 46232825450; total 41. Private download-only review for selected dependencies retains no-binary-redistribution restriction. JDT exact file 7463040 reviewed on official CurseForge (project 1002348, MIT, 1.21.1 NeoForge, client and server). Audit one original JAR for identity and mandatory dependencies; no pack download or game boot.

Fourth reviewed batch: 14 exact pins from CI 46232933420, including Draconic Evolution + Brandon's Core and CodeChickenLib, AE2 + GuideME, Ender IO Evolution + mandatory conduit optimizer, Industrial Foregoing (Modrinth 3.6.27 instead of surveyed 3.6.39), Powah and libraries. 55 total pins. Some libraries are for still-pending Ad Astra. The JDT CDN audit failed HTTP 403, so JDT remains approved/unpinned. No hash invented, no bypass of provider controls, no runtime test. Removed one-off JDT audit from automatic roster census; preserve script for a separately reviewed file access attempt. All custom-license downloads are private QA metadata links; public redistribution review pending.

### CurseForge authentication resolved
Owner configured `CURSEFORGE_API_KEY`; CI 46322965836 and 46323056511 authenticated to official API, retrieved JDT 1.5.7 file 7463040 from official CDN, matched provider SHA-1, inspected mod ID/version and required Minecraft/NeoForge ranges (no additional required mod dependency). Pinned original release, no source rebuild. Credential scoped to approved CF hosts; never stored in pack or emitted in logs. 56 total pins. Census before JDT promotion: 34 compatible metadata candidates, 67 unresolved, nine isolated review, 62 inactive, 55 already pinned; 18 CF candidates, no bulk CF pin promotion yet. No full assembly, boot or client QA. Future CF metadata promotion needs side/license/dependency review; Prism client installation authentication needs verification.

### Comprehensive sandbox roster expansion
CI 46334436366 resolved 102 metadata candidates; 18 Modrinth pins promoted. CI 46334596640 generated 95 permitted CurseForge pins, including required libraries; 169 total pins. Provider-declared dependency closure reviewed; original provider downloads only, no public binary redistribution; mixed-provider aliases validated against CF project identity. This is static metadata evidence, not binary version-range closure or runtime proof. Exact donor version pins used where identity/digest verified. Biomancy unofficial port selected because BioFactory requires it; do not co-install alternative. Existing isolated-test gates retained. No unselected research mods added. Remaining approved unpinned:
- `biogene`: No unique official provider project returned.
- `biomancy-reforged`: Alternative to dependency-selected Biomancy unofficial port; do not co-install.
- `biomation`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `biotech-machinery`: provider does not permit third-party download
- `cloning-bug`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `create-biotech`: provider does not permit third-party download
- `enhanced-genetics`: provider does not permit third-party download
- `micro-mayhem`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `patientzero`: Manual custom-license/download-only and side/dependency review pending.
- `tmt-unified-progression`: TMT-specific source implementation not available; TMM is not a compatible donor.
- `celestech`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `ad-astra-planets`: provider does not permit third-party download
- `create-universe`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `infinite-dimensions`: provider does not permit third-party download
- `machina-mod`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `cocktails-delight`: missing required CF project 637808
- `cooking-for-blockheads`: Metadata plan not yet promoted; dependency/side/license review required.
- `default-options`: Metadata plan not yet promoted; dependency/side/license review required.
- `keysets`: GitHub exact asset origin not yet integrated.
- `trashslot`: Metadata plan not yet promoted; dependency/side/license review required.
- `scorched-guns-2`: Competing port identity and compatibility review outstanding.

Draft mechanical crafter PR #29 is not source-ready and Eden–Nether #27 is design only. No progression, Earth/Eden dimension implementation or superhero/Ohm runtime source is included. Ordinary Overworld sandbox only. Exact frozen candidate and one smoke authorization required before dispatch.

### Final alias/port reconciliation
CI 46334830635 verified all 169 existing exact provider pins; additional eight pins promoted (four MR, four CF): PatientZero, Cooking for Blockheads, Default Options, TrashSlot, Cocktails Delight, Scorched Guns 2 and its two required libraries. Balm cross-provider byte identity and Brewin' and Chewin' provider identity resolve duplicate dependencies; single Scorched Guns port selected. **177 exact pins**, 15 remaining approved entries (including the alternative Biomancy port and isolated experiments):
- `biogene`: No unique official provider project returned.
- `biomancy-reforged`: Alternative to dependency-selected Biomancy unofficial port; do not co-install.
- `biomation`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `biotech-machinery`: provider does not permit third-party download
- `cloning-bug`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `create-biotech`: provider does not permit third-party download
- `enhanced-genetics`: provider does not permit third-party download
- `micro-mayhem`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `tmt-unified-progression`: TMT-specific source implementation not available; TMM is not a compatible donor.
- `celestech`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `ad-astra-planets`: provider does not permit third-party download
- `create-universe`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `infinite-dimensions`: provider does not permit third-party download
- `machina-mod`: Existing isolated-test gate; not selected for combined sandbox without individual QA.
- `keysets`: GitHub exact asset origin not yet integrated.

Retain exact versions for first smoke rather than updating known pins again. Pending full exact provider audit of 177 pins, static CI, frozen candidate and exact SHA owner approval. No full build or server runtime evidence yet.

### Owner-approved experimental Prism pass
First smoke 46335173806 failed fetching the first CurseForge artifact after 51 verified JARs (JDT by index), prior to NeoForge startup. Resolver now retrieves exact API-returned URL and logs filename; no guessed CDN URL for actual fetch. Exact GitHub releases supported. CI 46353984123 resolved seven more pins; 184 total: Create Biotech 2.0.1, Infinite Dimensions, Ad Astra Planets, CelesTech 0.1.12-alpha, Cloning Bug, KeySets, Micro Mayhem. Eight remaining:
- biogene: Numeric project 1367211 returned no compatible NeoForge file; identity needs further review.
- biomation: Provider slug did not resolve to unique project.
- biotech-machinery: GitHub release exact 2.5 exists; required CF project 1149915 lacks permitted compatible file; 1661978 resolved but orphaned.
- enhanced-genetics: No authorized alternate binary; CF opted out; source build unverified.
- create-universe: Required CF project 676721 unresolved; physics dependencies not closed.
- machina-mod: Provider requires GeckoLib version not satisfied by current exact pin; check version compatibility.
- tmt-unified-progression: Shared engine integration not source-ready.
- biomancy-reforged: Alternative port, would conflict with BioFactory-required installed port.
Prism package uses exact commit and official Packwiz bootstrap; no credential, third-party binary or user settings shipped. Client provider auth and launch still require testing. Server smoke first; one explicitly authorized combined run only. No Stable or public release promotion.
