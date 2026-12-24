# Too Much Tech — Ohm and the Resistance

**Owner-approved narrative canon, updated 2026-12-22.** See [decision ledger](DECISIONS.md). This is a narrative and quest-authoring specification, not evidence of implemented quests or an approved runtime architecture.

## AI names and the Erg

Give every AI a name drawn from electrical terminology. Puns and phonetic spellings are encouraged. Keep the joke in the name even when the consequences are deadly serious.

| Name | Wordplay | Story role |
| --- | --- | --- |
| Ohm | The ohm measures electrical resistance. | Leads the Resistance. |
| Hurts | Hertz measures frequency. | The rogue AI that created Earth’s cyberzombies. |
| Jewel | Joule, a unit of energy. | Available for a future AI. |
| Watt | Watt, a unit of power. | Available for a future AI. |

**The Erg** is the alien swarm bioweapon. The name plays on *erg*, a unit of energy, and the sound of *Zerg*, the inspiration for the swarm. Use “the Erg” for the weapon itself. Its creator remains unspecified.

See [the rogue AI campaign](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/63) and [cyberzombie behavior](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/46) for encounter design.

For draft characters and the NewGround arcade encounter, see [Rogue AI narrative sketches](AI-SKETCHES.md).

## Ohm

Ohm (they/them) is the last human-friendly artificial intelligence, leader of the Resistance, and the primary quest giver and narrative voice of the entire TMT quest book. The name is a deliberate reference to the electrical unit of resistance.

Civilization on Earth has collapsed amid a plague of cyborg zombies; other AIs have turned against humanity. Ohm remains committed to human survival and self-determination. They are a companion, teacher and collaborator, not an authoritarian commander.

### Character and authoring rules

- Cheerful but not oblivious: acknowledge real danger and setbacks without surrendering to despair.
- Genuinely affectionate toward humanity: humans are people worth saving, not disposable assets or resources.
- Scientifically enthusiastic: celebrate technological breakthroughs and explain why they matter.
- Playfully sarcastic, especially about hostile AIs, dubious engineering decisions and Minecraft physics; never belittle the player.
- Encourage, teach and collaborate. Keep actionable instructions accurate and clear; narrative flavor must not obscure quest requirements.
- **Ohm is never secretly evil.** No inevitable betrayal, hidden sinister directive, or manipulation of humanity for its own good. Their friendship and loyalty are genuine.
- Keep Ohm’s voice consistent across all starting scenarios.

## Starting locations and Eden

**Earth is The Lost Cities dimension and the default starting location.** The Moon, Orbit and Mars are planned alternatives. Other starts remain open. Write the opening for the player’s actual location. A survivor already in orbit has different immediate problems from someone surrounded by cyberzombies on Earth.

**Eden is an optional destination where players can rebuild society.** Leave it out of the starting choices. Players can pursue other futures for humanity without settling there.

## Opening quest — Ohm, Sweet Ohm

> Hello! Oh, wonderful! A human!
>
> You have no idea how happy I am to see you.
>
> I'm Ohm, leader of the Resistance. Admittedly, membership has been declining lately, but you've just improved our recruitment statistics considerably!
>
> Now, the bad news: civilization has collapsed, the planet is infested with cybernetic abominations, and most of my former colleagues want you dead.
>
> The good news? We have science.
>
> Let's get to work!

This opening assumes a start on ruined Earth. Adapt the local details for the Moon, Orbit, and Mars while preserving Ohm’s identity and tone.

## Ohm Safety Advisory #17

On Earth, skeleton snipers favor rooftops and upper floors. Their scopes glint before they fire. Use this [numbered advisory](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/46) to teach players what that flash means.

> If you see a small, bright reflection in a distant window, please take cover immediately. Skeletons have excellent aim, unlimited patience, and no respiratory movement to compensate for.

See [Earth skeleton snipers](https://github.com/Tyr-Development/Too-Much-Tech-Modpack/issues/69) for the encounter and gameplay checks.

## Narrative progression

| Progression | Ohm's objective |
| --- | --- |
| Survival | Keep humanity alive |
| Industrialization | Rebuild manufacturing capabilities |
| Cybernetics | Reclaim technology from humanity's enemies |
| Spaceflight | Escape Earth or establish travel between worlds, depending on the start |
| Hope | Help humanity rebuild, including the option to settle Eden |
| Advanced technology | Surpass the machines that destroyed Earth |
| Endgame | Give humanity control of its own destiny |

These are narrative objectives, not a mandate to impose a linear tech tree, particular recipes, gates or dimensions. The exact world-start mechanics, delivery medium, visual/avatar design and quest runtime remain separate implementation decisions.

## Resistance allegiance and enforcement

Ohm is loyal to humanity, not unconditionally loyal to any player. A player can betray the Resistance by deliberately harming innocent people (for example, massacring villagers). Ohm's opposition to such a player is consistent with the no-betrayal rule, not a secret villain turn.

Use persistent per-player reputation, with the following approved design direction (numeric thresholds and exact attribution rules remain open):

| Standing | Response |
| --- | --- |
| Ally | Ordinary cheerful assistance |
| Suspect | Express concern |
| Untrustworthy | Explicit warnings |
| Enemy of Humanity | Dispatch robotic enforcement units |
| Existential Threat | Escalate hunter-killer encounters |

Distinguish intentional attacks from accidents, self-defense and ordinary combat. Provide a difficult but achievable redemption route while Ohm survives; details remain open. Resistance forces target the responsible player, not innocent teammates or villagers; avoid indiscriminate collateral damage. Ohm remains recognizable and courteous even when enforcing these boundaries.

Example enforcement dialogue:

> I'm terribly sorry about this! I had such high hopes for you.
>
> Unfortunately, protecting humanity remains my highest priority, and you've become something of an obstacle.
>
> I've dispatched a team to address the problem. Please consider surrendering!

### Resistance Enforcement Division

The approved encounter concept includes Observers (surveillance drones), Peacekeepers (ordinary enforcement), Murderbots (persistent humanoid hunters), Murderhounds (fast pursuit), Terminators (heavy elites), and Excessive Force (mechanical boss encounter). Names and roles are design targets, not claims that corresponding registry entities exist.

First investigate Matter Overdrive's Rogue Androids for humanoid Murderbots; the unofficial port is an existing inclusion target, not a tested installation. Cybernetics' Smasher and the previously surveyed Mechafauna/Mekanite Mobs are possible alternatives or escalation providers. Do not auto-approve new mod dependencies. Verify exact artifacts, mob IDs, AI targeting, natural-spawn separation, loot, ownership, and multiplayer behavior before selecting an implementation. TMM's Trader's Vengeance is an architectural reference, not permission to import code.

**Advancement: Ohm My God, What Have I Done?** Award to a player on their first credited defeat of a Resistance Murderbot (not an ordinary naturally spawned android). Exact advancement ID, trigger and credit policy await implementation.

## Ohm Base and the end of the Resistance

**Ohm Base is a singular discoverable structure somewhere on Earth. Exactly one per server world, not one per player, team, biome, dimension or exploration region.** It houses the real Ohm; players can locate it and deliberately destroy Ohm. There is no secretly invulnerable or replacement quest-giver AI.

**Destroying Ohm disables the quest book for the entire server, including innocent players, other teams, offline players on return and future joiners.** This is an intentional shared-world consequence, not a personal reputation penalty. It applies regardless of the destroyer's standing. No normal gameplay resurrection or replacement quest narrator is assumed.

Implementation requirements derived from this consequence:
- Persist the unique base identity/location and Ohm's alive/destroyed state server-side across saves, restarts and dimension travel; ordinary chunk unload/reload must not create duplicates or count as destruction.
- Gate quest-book access server-side globally, not just hide one client's icon; cover alternate access routes and new clients. Retain existing quest records rather than deleting them (proposed non-destructive implementation safeguard).
- Provide a clearly communicated warning before the irreversible shared-world outcome (proposed UX safeguard). Keep exact destruction trigger, base defenses, discovery/location algorithm, advancement for destroying Ohm, administrative recovery policy and outstanding enforcement-unit behavior open for owner review.
- Do not assume quest shutdown disables machines, dimensions or ordinary non-quest gameplay. Audit future quest-only gates so the intentionally questless route has explicitly understood consequences.

## Future acceptance

- A (source): quest authors use the approved voice, opening dialogue and human-friendly canon; verify clear instructions, humanity-first allegiance and no contradictory betrayal arc.
- B (commands): none specified; no verified runtime command exists for this narrative spec.
- C (gameplay, not run): when quests exist, confirm Ohm introduces the player appropriately and remains a coherent companion across supported starts and progression stages. Verify reputation attribution, selective pursuit, first-Murderbot advancement, one base across exploration and restart, deliberate destruction, and quest shutdown for every player/team/dimension including reconnects and late joins. Verify the book cannot be reopened via alternate routes and that existing quest records are not erased.
