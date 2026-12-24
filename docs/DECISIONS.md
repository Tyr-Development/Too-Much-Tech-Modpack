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
| TMT-0011 | 2026-11-28 | Owner-directed | Ohm and the Resistance | Ohm (they/them), last human-friendly AI and Resistance leader, is the cheerful, supportive quest-book narrator and companion throughout TMT. Humanity-first allegiance, escalating Resistance enforcement, unique destructible Ohm Base on Earth, global quest-book shutdown on Ohm's destruction, and first-Murderbot advancement are approved alongside the opening quest, narrative arc and no-betrayal rule: [narrative canon](NARRATIVE.md). |
| TMT-AI-20261222 | 2026-12-22 | Owner-directed | Electrical names | Use electrical terms and puns for all AIs. Hurts created the cyberzombies. Jewel and Watt are examples with open roles. The alien swarm bioweapon is the Erg. See [AI names and the Erg](NARRATIVE.md#ai-names-and-the-erg). |
| TMT-WORLD-20261222 | 2026-12-22 | Owner clarification | Origins and resettlement | Earth, the Moon, Orbit, and Mars are planned starts. Other origins remain open. Reserve Eden for the optional route to rebuild society there. See [starting locations and Eden](NARRATIVE.md#starting-locations-and-eden). |
| TMT-WORLD-20261223 | 2026-12-23 | Owner-directed | Default start | **Earth is The Lost Cities dimension.** New players start there by default so the opening takes place in the ruined cities. The Moon, Orbit and Mars remain planned alternatives. Eden remains a later destination. The ordinary Overworld start belongs to the temporary sandbox. |
| TMT-COMBAT-20261223 | 2026-12-23 | Owner-approved | Earth skeleton snipers | Naturally spawned vanilla skeletons on Earth replace their bows with Scorched Guns **Iron Spear** rifles (`scguns:iron_spear`). Favor rooftops and upper floors. Give them a 64-block engagement range with line of sight and a visible scope glint before firing so players can take cover. Rifles can drop with randomized remaining durability. See [Ohm’s warning](NARRATIVE.md#ohm-safety-advisory-17) and [implementation and acceptance for both decisions](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/69). |

### TMT-0011 — rationale and follow-up

Owner explicitly approved the character, voice, opening dialogue and narrative role on 2026-11-28. A genuinely trustworthy ally contrasts with hostile technology; rejected alternatives include a secret-villain twist or manipulative protector. Quest authors must follow the linked canon. Runtime, world-start mechanics and visual presentation remain separate workstreams.

Owner follow-up on 2026-11-28: Ohm protects humanity even against the player. Villager massacres can provoke Resistance Murderbots; the player may find the singular Earth structure Ohm Base and destroy Ohm, disabling the quest book for the entire server. This deliberately rejects player-only quest penalties and an indestructible narrator. The advancement **Ohm My God, What Have I Done?** recognizes defeating the first Resistance Murderbot. Exact implementation, balance and administrative recovery remain open; see the narrative specification.

### TMT-WORLD-20261128-01 — Eden–Nether seamless excavation (owner-directed, experimental)

Owner approved the development target on 2026-11-28: persistent, bidirectional 1:1-coordinate bedrock breaches linking Eden to the subterranean Nether (The Below), preferably using local horizontal Immersive Portals CE portals. Local breaches are preferred over global stacking to limit server overhead. Compare no-mod, local-breach and globally stacked baselines; target less than 10% additional steady-state server MSPT in ordinary gameplay. Validate compatibility, safe traversal, persistence, claims and entity migration. If the experiment fails, preserve excavation access with a lightweight custom transition. See [development issue #26](https://github.com/heatwaveqc/Too-Much-Tech-Modpack/issues/26) for acceptance and benchmark details. This is an approved development goal, not an installed mod, runtime acceptance or full-build authorization. Ore-free Eden remains an open choice.

See [DESIGN.md](DESIGN.md) for the specific choices awaiting discussion.
