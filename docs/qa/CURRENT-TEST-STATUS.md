# Too Much Tech — current test status

Latest built snapshot: `f11861175d703733b86182be85dbf66a7b182b03`, [run 46449899296](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46449899296), Prism artifact 15393467994. [Fixed URL publication verified](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46452445135) against SHA-256 `28aef234c43373e4536171cdaaa0655f417fd1b9a2e94c040f7062469acb1367`.

| QA level | Result |
|---|---|
| Repo / preflight | PASS; 185 exact pins, metadata and scoped renderer audit |
| Assembly / server smoke | PASS; disposable ordinary Overworld boot/shutdown |
| Prism QA package | PASS; 181 client pins, rolling Unstable delivery verified |
| Client launch / in-world smoke | PASS (owner report plus Codex runtime registry capture, 2026-11-30); Sodium present, Embeddium absent |
| Targeted gameplay acceptance | NOT RUN; individual mechanics, dimension travel, progression, multiplayer and balance not accepted |
| Stable | NOT PROMOTED |

## First client runtime evidence

Owner's private Drive TMT folder: `registry.zip`, captured 2026-11-30, 104520926 bytes, ZIP SHA-256 `e6959316c5a02e136e8b96d752844a7934a6c4c1580a7026618b35ea15cba515`. SQLite SHA-256 `c3a455a185ad855e225db8a8f97a323a2c42643ed8354e4e4fe09113e3580ebc`; quick_check returned ok. Private file and mod binaries are not republished.

The runtime capture records exact source SHA, completion without reported capture errors or oversized records, 240 enumerated coverage entries (235 distinct populated runtime registry categories), 95075 runtime entries, 81088 static entries. Effective item 20070, recipe 31741, block 11838, fluid 661, entity type 609, dimension 87, loot table 11926. All 181 expected client JAR filenames matched top-level inventory plus vanilla client JAR. Filename match is not full provider-hash revalidation. Nested libraries are not independent installed mods. Captured IDs establish observed registry membership only, not functional correctness or accessibility. Capture explicitly omits arbitrary item component variants, generic full recipe codec and optional resource-manager traversal; unknown getters/codecs remain unknown.

The prior Embeddium client failure from run 46442383321 is superseded for boot by the Sodium snapshot, not erased. Experimental Settings warning suppression remains separate PR #38, not part of this tested build. No new build or release requested.
