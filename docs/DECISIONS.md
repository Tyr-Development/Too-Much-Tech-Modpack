# Decision log

This ledger separates confirmed owner direction, bootstrap technical assumptions, and unresolved questions. Add an ID, date, decision authority, rationale, alternatives and follow-up for substantive changes. Do not upgrade a *provisional* item to *approved* without owner direction.

| ID | Date | State | Subject | Decision / current assumption |
| --- | --- | --- | --- | --- |
| TMT-0001 | 2026-11-20 | Owner-directed | Project | Create a distinct Too Much Tech modpack repository. |
| TMT-0002 | 2026-11-20 | Bootstrap provisional | Version | Start with Minecraft 1.21.1, NeoForge 21.1.265 and Java 21 for familiar tooling; reassess before roster selection. |
| TMT-0003 | 2026-11-20 | Bootstrap provisional | Tooling | packwiz for declarative indexing; Prism for eventual test delivery; Python standard-library repository validator. |
| TMT-0004 | 2026-11-20 | Bootstrap process | QA safety | Automate lightweight static checks; require distinct owner authorization for full assembly/boot/package/release. |
| TMT-0005 | 2026-11-20 | Open | Mod roster | No tech, worldgen, QoL or progression mod has been approved, pinned, or installed. |
| TMT-0006 | 2026-11-20 | Open | Progression | Power, automation, storage, machines, gating and endgame design remain unspecified. |
| TMT-0007 | 2026-11-20 | Open | Licensing | License for new original repository content and rights for redistributed mod assets must be determined. |
| TMT-0008 | 2026-11-20 | Bootstrap process | Branches | Use `main` for accepted foundation and `test/full-integration` for source integration; temporary scoped PR branches. |
| TMT-0009 | 2026-11-20 | Owner-directed | Sister-project development policy | Adopt the mature TMM governance, frozen donor, QA, build authorization, branch hygiene, inclusion and quest-teaching methods; adapt to TMT without copying magic-only gameplay or old command consoles. See [parity map](SISTER-PROJECT-PARITY.md). |
| TMT-0010 | 2026-11-20 | Bootstrap process | Safe reporting | A read-only daily branch inventory and PR collision advisory is permitted; no automatic branch deletion or full build authorization. |
| TMT-0011 | 2026-11-28 | Owner-directed | Ohm and the Resistance | Ohm (they/them), last human-friendly AI and Resistance leader, is the cheerful, supportive quest-book narrator and companion throughout TMT. Approved opening quest, narrative arc and explicit no-betrayal rule: [narrative canon](NARRATIVE.md). |

### TMT-0011 — rationale and follow-up

Owner explicitly approved the character, voice, opening dialogue and narrative role on 2026-11-28. A genuinely trustworthy ally contrasts with hostile technology; rejected alternatives include a secret-villain twist or manipulative protector. Quest authors must follow the linked canon. Runtime, world-start mechanics and visual presentation remain separate workstreams.

See [DESIGN.md](DESIGN.md) for the specific choices awaiting discussion.
