# Verified repository settings

Post-transfer readback during [#42 / PR #50](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50), December 6, 2026 America/Phoenix. Public repository ID 1465876972, organization ID 365746652, admin connector access verified. Previous personal-account settings mirror preserved in immutable main snapshot [ab035cd](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/blob/ab035cdfe8f7890863edb3ba00ceded0afb57d9c/docs/repository-settings.md). Prior secret-presence/Actions policy observations are historical, not fresh post-transfer verification. Admin API for Actions variables/secrets/settings inaccessible via connector; owner/Codex must verify presence and settings (never values). No administrator write performed. Custom controller explicitly suspended pending native queue acceptance; do not reuse old grants.

<!-- tyr-settings:begin -->
```json
{
  "repository": "Tyr-Development/Too-Much-Tech-Modpack",
  "schema": 1,
  "settings": {
    "repository.allow_auto_merge": {
      "kind": "nonsecret",
      "value": false,
      "authorization": "https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50",
      "evidence": "https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50",
      "verified_at": "2026-12-07T02:56:00Z",
      "verified_by": "TMT integration vertical (GitHub API readback)",
      "workstream": "#42 organization migration"
    },
    "repository.allow_merge_commit": {
      "kind": "nonsecret",
      "value": true,
      "authorization": "https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50",
      "evidence": "https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50",
      "verified_at": "2026-12-07T02:56:00Z",
      "verified_by": "TMT integration vertical (GitHub API readback)",
      "workstream": "#42 organization migration"
    },
    "repository.delete_branch_on_merge": {
      "kind": "nonsecret",
      "value": false,
      "authorization": "https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50",
      "evidence": "https://github.com/Tyr-Development/Too-Much-Tech-Modpack/pull/50",
      "verified_at": "2026-12-07T02:56:00Z",
      "verified_by": "TMT integration vertical (GitHub API readback)",
      "workstream": "#42 organization migration"
    }
  }
}
```
<!-- tyr-settings:end -->

## Current permanent native rules

### Protect main — 28846477

Enforcement: active; bypass actors: 0; target: {"exclude":[],"include":["refs/heads/main"]}. Verified via [ruleset](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/rules/28846477).

```json
[
  {
    "type": "deletion"
  },
  {
    "type": "non_fast_forward"
  },
  {
    "type": "pull_request",
    "parameters": {
      "required_approving_review_count": 0,
      "dismiss_stale_reviews_on_push": false,
      "required_reviewers": [],
      "require_code_owner_review": false,
      "dismissal_restriction": {
        "enabled": false,
        "allowed_actors": []
      },
      "require_last_push_approval": false,
      "required_review_thread_resolution": false,
      "require_extra_approval_for_unattributed_changes": true,
      "allowed_merge_methods": [
        "merge",
        "squash",
        "rebase"
      ]
    }
  },
  {
    "type": "required_status_checks",
    "parameters": {
      "strict_required_status_checks_policy": true,
      "do_not_enforce_on_create": false,
      "required_status_checks": [
        {
          "context": "Verify bootstrap / metadata",
          "integration_id": 15368
        }
      ]
    }
  }
]
```

### Protect test/full-integration — 28846484

Enforcement: active; bypass actors: 0; target: {"exclude":[],"include":["refs/heads/test/full-integration"]}. Verified via [ruleset](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/rules/28846484).

```json
[
  {
    "type": "deletion"
  },
  {
    "type": "non_fast_forward"
  },
  {
    "type": "pull_request",
    "parameters": {
      "required_approving_review_count": 0,
      "dismiss_stale_reviews_on_push": false,
      "required_reviewers": [],
      "require_code_owner_review": false,
      "dismissal_restriction": {
        "enabled": false,
        "allowed_actors": []
      },
      "require_last_push_approval": false,
      "required_review_thread_resolution": false,
      "require_extra_approval_for_unattributed_changes": true,
      "allowed_merge_methods": [
        "merge",
        "squash",
        "rebase"
      ]
    }
  },
  {
    "type": "required_status_checks",
    "parameters": {
      "strict_required_status_checks_policy": true,
      "do_not_enforce_on_create": false,
      "required_status_checks": [
        {
          "context": "Verify bootstrap / metadata",
          "integration_id": 15368
        }
      ]
    }
  }
]
```

Native merge queue is not configured in either ruleset as of this readback. Do not enable until CI migration is integrated and the queue-admission plan is reviewed. Owner must verify organization Actions permissions, selected allowed workflows (including existing shared Standards caller), and CurseForge secret presence/authentication before affected operations.
