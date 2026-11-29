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
