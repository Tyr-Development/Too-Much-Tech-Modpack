# Actually Additions — owner-approved technology inclusion (2026-11-28)

## Decision

The owner explicitly selected **Actually Additions** for **Too Much Tech** on 2026-11-28. Treat as **approved / targeted inclusion**, not just a research recommendation. This is a technology / quirky-engineering addition, not a demand to move the pack toward magic-first progression. Follow TMT's inclusive-first-pass policy: subsystem overlap alone is not an exclusion reason.

**Integration boundary:** This isolated source PR does NOT itself edit `manifest/mods.json` or `docs/DECISIONS.md`, which are shared integration-writer-owned files. The designated integration writer must reconcile the explicit approval into those canonical registers, and only then pin through `index.toml` + packwiz after exact artifact and license/dependency review. No mod JAR is currently installed by this research PR; do not report runtime PASS.

## Release evidence

- Name: **Actually Additions**
- Canonical mod ID for intake: `actuallyadditions` (candidate registry slug: `actually-additions`).
- Official CurseForge project: https://www.curseforge.com/minecraft/mc-mods/actually-additions
- Explicit 1.21.1 NeoForge file page: https://www.curseforge.com/minecraft/mc-mods/actually-additions/files/8281896
- **1.3.26** beta, exact published binary: **`actuallyadditions-1.3.26+mc1.21.1.jar`**, uploaded **2026-06-19**; CurseForge file ID **8281896**. The ancillary `-sources`, `-api`, and `-javadoc` JARs are **not** the gameplay mod binary.
- Secondary source: https://modrinth.com/mod/actually-additions/version/1.3.26 — published 1.21.1 NeoForge client-and-server target.
- License caution: CurseForge displays **Custom License** while Modrinth presents MIT licensing; verify terms of the particular distributed JAR and allowed modpack distribution before publication. No license interpretation is assumed from the source repository alone.
- This is provider release metadata only; no SHA-256, local download, boot, dependency resolution or gameplay test has been performed.

## Contribution to the pack

Distinctive machine progression: **Atomic Reconstructor**, **Empowerer**, crystal conversions, laser relays for energy/item/fluid transport, automation tools (Farmer, breakers/placers), drills and gadgets, and renewable **canola-derived oil** → Oil Generator fuel. It complements—not replaces—the separately owner-approved **Create: Diesel Generators** petroleum extraction/refining/combustion production chain. Do not assume canola oil is accepted directly by diesel machinery: verify fluid tags, recipe and fuel compatibility before adding KubeJS interop.

Pack fit: optional standalone tech branch, with full practical FTB quest walkthrough of Reconstructor → crystals → machines → Empowerer → lasers → canola-oil production and actual automation. No new forced universal machine prerequisites or arbitrary crafting slog.

## Dependencies, compatibility and integration notes

1. **Patchouli:** Upstream 1.3.26 explicitly warns when the booklet is opened without Patchouli. Patchouli is **already owner-targeted** in TMT with Crossroads; do not create a duplicate target entry. Verify the build's exact Patchouli compatibility and handbook onboarding.
2. **Curios:** Existing Actually Additions devices may use Curios (e.g., Crafting Table on a Stick), and upstream changelog says 1.3.14+ builds against original Curios. Verify whether Curios is optional or mandatory for the selected binary and compatible with TMT's active equipment configuration.
3. **Cross-mod machines:** Probe laser energy transfer and capability connections to Mekanism, Create Crafts & Additions / FE bridges, Ender IO, and JDT; avoid duplication exploits, chunk border faults and energy loops. Upstream fixed a Mekanism energy-cube transfer bug in 1.3.7; do not infer all current interoperability from the changelog alone.
4. **Resources and balance:** Audit Black Quartz and crystals, Canola/Flax/Rice/Coffee worldgen, machine processing, canola oil values, fluid tags, FE generation, harvest/farmer behavior, and ore processing compatibility.
5. **EMI/JEI / tags:** Upstream 1.3.16 corrected JEI and EMI recipe-tree accounting for the Reconstructor; verify the actual TMT recipe viewer and full advancement/quest displays.
6. **Dangerous effects / performance:** Verify lens effects, long-range diggers / harvest automation, phantom interfaces and logistics on a disposable dedicated server, including chunk boundaries and save/reload behavior.
7. **Coverage:** Current 1.21.1 generation differs from classic 1.12.2. The upstream migration changelog expressly removed older features including Solar Panels, Item Repairer, Potion Rings, certain armor, food, and other content. Quest author must survey the **selected 1.3.26 JAR**, not assume legacy features survive.

## Integration handoff

- **Owner**: isolated Actually Additions research PR; exact source is this branch's reviewed head SHA.
- **Base**: `test/full-integration`.
- **Owned path**: `docs/research/ACTUALLY-ADDITIONS-INCLUSION-2026-11-28.md` only.
- **Shared-path action required** (designated integration writer): append owner-approved `actually-additions` to `manifest/mods.json` with `status: approved`, `targeted_inclusion: true`, `selection_state: targeted`, `packwiz_installed: false` and exact release research metadata; record decision in `docs/DECISIONS.md`. Do not mark `pinned` until actual indexed source/hash exists.
- **A — offline QA**: review published exact binary and transitive dependencies, license, mod IDs, recipes, Curios/Patchouli, existing target collisions, version compatibility and resource tags. No QA was executed here beyond provider metadata research.
- **B — in-game commands**: none authored; commands would need verification in an authorized disposable world first.
- **C — in-game play**: craft and use Reconstructor/Empowerer; canola oil production; laser networks / Create + Mekanism energy transfer; machine and crop worldgen; restart persistency; server/client stability.
- **NOT RUN**: packwiz pin, dependency download, complete assembly, NeoForge server boot, Prism client package/launch, multiplayer gameplay. All still require appropriate integration ownership and run authorization.
