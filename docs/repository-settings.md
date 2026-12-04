# Repository settings

Canonical local nonsecret administrative readback for `heatwaveqc/Too-Much-Tech-Modpack`. GitHub remains authoritative. Authorization and coordination: [Standards #103](https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103), [local readback](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706). Observed at **2026-12-04T22:47:39Z** using existing owner-local GitHub CLI access as `heatwaveqc`; no credential values were exported. This is an initial mirror, not authority to merge, release or activate automation.

## Verified scalar settings

`TYR_NATIVE_INTEGRATION_ENABLED` is verified **unset** (null below), not an unknown value: authenticated direct GET returned 404 and the successful complete repository-variable inventory omitted it. Unset is a disabled state under the reviewed installation contract. No settings were changed during this readback. No environment variable scope was changed or inferred. Release enablement and secret values are outside this snapshot.

<!-- tyr-settings:begin -->
```json
{
  "repository": "heatwaveqc/Too-Much-Tech-Modpack",
  "schema": 1,
  "settings": {
    "actions.setting.allowed_actions": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": "all",
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "actions.setting.can_approve_pull_request_reviews": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": false,
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "actions.setting.default_workflow_permissions": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": "read",
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "actions.setting.enabled": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": true,
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "actions.variable.TYR_NATIVE_INTEGRATION_ENABLED": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": null,
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "repository.allow_auto_merge": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": false,
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "repository.allow_merge_commit": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": true,
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    },
    "repository.delete_branch_on_merge": {
      "authorization": "https://github.com/heatwaveqc/Tyr-Development-Standards/issues/103",
      "evidence": "https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/42#issuecomment-7426345706",
      "kind": "nonsecret",
      "value": false,
      "verified_at": "2026-12-04T22:47:39Z",
      "verified_by": "heatwaveqc",
      "workstream": "Codex Standards #103 administrative rollout"
    }
  }
}
```
<!-- tyr-settings:end -->

## Native protection baseline

- Repository numeric ID: `1465876972`; trusted default: `main`; intended integration target: `test/full-integration`.
- Default source at capture: `79af2bf08ab88489e85dc9e6482c6d1371a3184b`. This is historical provenance, not an expected future branch tip.
- Governance: `613440fc962af4b7649c81b0d2ac270ef9634b84`. Executable adoption pin: `cdcb79e1dbd68929de0bd49c0c6af2f55e9be8f4`; no floating executable ref.
- Verified native required contexts/apps: `[]`.
- Native ruleset/effective-rule GETs were performed with owner authority; ordinary runner omission is not empty/no-bypass proof. Runtime must follow the accepted baseline-and-native-enforcement contract.

No repository ruleset was configured at capture. No missing/unknown protection is represented as compliant.

Effective rules for the intended target: none; native installation blocked.

## Actions visibility and CI evidence

Provider `heatwaveqc/Tyr-Development-Standards` is public and shares the repository owner. Existing Actions policy is preserved. GitHub documents same-owner actions/reusable workflows as allowed in selected-owner policy; no broad wildcard was added. Actual reusable resolution and repository-local token operation must still be verified after reviewed installation.

Observed successful [run 46449793289](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/actions/runs/46449793289) at `f11861175d703733b86182be85dbf66a7b182b03`, workflow ID `425414688`, path `.github/workflows/quick-checks.yml`, workflow blob `63c93a9e246f44897cb914183ead6ba61e9502bc`. This is historical gate inventory, not a fresh receipt for a future PR.

- `Verify bootstrap / metadata`: success, native job `141956862637`. Ordered observed steps: `Set up job`; `Run actions/checkout@v4`; `Run actions/setup-python@v5`; `Repository CI — packwiz/mod index`; `Integration Preflight — local schema/source ownership, read-only`; `Progression path goals — research contract only`; `Repository and preflight unit tests`; `Post Run actions/setup-python@v5`; `Post Run actions/checkout@v4`; `Complete job`.

## Adoption disposition

No native protection/required gate is configured for the intended target. Local integrator must establish reviewed actual gate and authority before activation; this snapshot does not invent a check or ruleset.

No caller, native config, grant, build, gameplay or release acceptance is asserted. No automated stale-head advancement. Local integration writer owns adoption and any separately reviewed activation; recheck settings/policy and reconcile this mirror on actual changes. [Shared installation contract](https://github.com/heatwaveqc/Tyr-Development-Standards/blob/613440fc962af4b7649c81b0d2ac270ef9634b84/docs/integration-consumer-installation.md). Existing local settings checklists and stricter authority remain in force.
