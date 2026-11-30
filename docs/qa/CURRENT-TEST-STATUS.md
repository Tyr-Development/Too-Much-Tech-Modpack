# Too Much Tech — current test status

Latest built snapshot: `2c242bfbf6b26265240e0010f756cb8afd10c20f`, [run 46442383321](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46442383321).

| QA level | Result |
|---|---|
| Repo / preflight | PASS; 185 exact pins |
| Assembly / server smoke | PASS; disposable ordinary Overworld boot/shutdown |
| Prism QA package | PASS; 181 client pins, published rolling Unstable |
| Client launch | FAIL — owner reported Veil incompatible with Embeddium |
| Gameplay | NOT RUN |

Renderer replacement approved; candidate removes Embeddium, pins Sodium 0.8.13 from TMM and retains Veil 4.5.2. Client launch still requires owner retest. Previous release remains available until successful authorized replacement. No Stable promotion.
