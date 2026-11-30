# Too Much Tech — current test status

**Latest tested frozen commit:** `26af7758710be27ed8d8ba419265c09497172283` — [smoke and Prism run 46354434855](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46354434855).

| QA level | Evidence | Result |
|---|---|---|
| Repository CI | Exact SHA quick checks | PASS |
| Integration preflight | 184 exact provider metadata pins reviewed | PASS |
| Integration assembly | 165 server-side JARs fetched and hash-verified; NeoForge installed | ASSEMBLED |
| Server boot smoke | Loader pre-loading failure; Bountiful requires missing Kambrik 8.0.0-beta.2 | FAIL |
| Prism QA package | Skipped after failed smoke | NOT RUN |
| Client launch | No graphical launch | NOT RUN |
| Gameplay acceptance | No world reached | NOT RUN |

[Archived server/crash logs](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46354434855/artifacts/15347686431). Sole reported mandatory dependency failure was Kambrik; subsequent runtime issues are unknown. Earlier download failure 46335173806 is resolved. Add exact Kambrik pin from frozen TMM donor a9ccb9783ba0c2677f9b68cff414aebcff5bccec; Kotlin for Forge 5.13.0 already indexed. The revised source candidate is not yet runtime-tested. No retry without explicit fresh owner authorization.
