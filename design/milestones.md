# The Dreamers: milestone map (draft v0.1)

Status: DRAFT. 5 phases x 4 milestones = 20 (4/phase confirmed by Brad).
Rewards: every phase and final reward is `^` (no official reward IDs, no item transfers).

## Read this first: what is and isn't verified

The repo was empty when this was written, and the Beneath the Void helper repo isn't available here. So:

- **Mission IDs below are NOT real IDs.** The "Objective" column names an objective *category* (e.g. `DIVE_DEEP`, which Brad has already proven). Every ID/params cell marked `VERIFY` must be filled in from the Beneath the Void milestone table or from MBINCompiler's expedition/mission tables before building.
- Only `DIVE_DEEP` (Amount = depth units) is known to work from earlier testing. Everything else is a candidate.
- Inline titles are counted against the ~31 char cap (count in brackets).
- Rule of thumb: prefer milestones the game already checks for (discover, scan, warp, dive, build) over anything bespoke.

## Text layout

- Inline title (<=31 chars) goes in the season file directly.
- Story text goes in `*_LONG` keys for the Gate 3 language mod. Key pattern: `DREAMERS_P<phase>_M<n>_LONG`.
- Final transmission key: `DREAMERS_FINAL_TRANSMISSION_LONG` (language mod only; too long to inline).

---

## Phase I: The Silence
*Loneliness. You wake somewhere empty, and the only signal is music.*

| # | Inline title | Beat | Objective / ID / params | `_LONG` draft |
|---|---|---|---|---|
| 1 | Wake on the Silent World [24] | You have nothing but quiet and a damaged ship. | Gather basic resources. `VERIFY` ID, Amount | Nothing here answers you. Wind, dust, and the sound of your own breathing. Start with what the ground will give. |
| 2 | Find the Singing Structure [26] | A transmission pulls you to an ancient structure. | Discover/scan a ruin or structure. `VERIFY` | The signal is not a call for help. It has no coordinates and no plea. Something old is humming, and you are the first to hear it. |
| 3 | Listen to the Fragment [22] | You play the fragment: a few bars of music, cut off. | Interact with the structure/monolith. `VERIFY` | A melody, eleven notes long, then silence. It stops in the middle of a phrase. Whoever wrote it meant to come back. |
| 4 | Leave the Silence Behind [24] | The music points somewhere else. | Warp/travel to a new system. `VERIFY` Amount | The fragment carries a direction, the way a song carries a mood. You follow it, because there is nothing else to follow. |

## Phase II: Echoes of Yesterday
*Archaeology. Gardens, monuments, settlements; a culture takes shape.*

| # | Inline title | Beat | Objective / ID / params | `_LONG` draft |
|---|---|---|---|---|
| 1 | Walk the Abandoned Garden [25] | A garden still grows, tended by no one. | Discover flora (N species). `VERIFY` Amount | Someone planted this in rows, in colours that make no sense for survival. It has outlived whoever planted it. |
| 2 | Record a Drowned Monument [25] | A monument lies beneath the sea. | `DIVE_DEEP` (proven). Amount = depth units, suggest 50-100, tune in test | They built where almost no one would look. That was the point. Some things are made to be found, not seen. |
| 3 | Read the Settlement's Ruins [27] | A settlement with no weapons, no walls, no records of conflict. | Visit/scan settlement or ruin type. `VERIFY` | No walls. No armoury. Only rooms facing outward, toward the sky. The Korvax logs flag it as an inefficient design. |
| 4 | Piece Together Their Culture [28] | You assemble what the fragments say. | Collect/learn lore or log N discoveries. `VERIFY` Amount | A people of every kind, in every shape. The Gek tell stories of them. The Vy'keen call it curiosity. Something larger is still missing. |

## Phase III: The Unfinished Symphony
*Mystery deepens. They knew it was ending, and kept creating.*

| # | Inline title | Beat | Objective / ID / params | `_LONG` draft |
|---|---|---|---|---|
| 1 | Find a Half-Built Monument [26] | A monument stops mid-construction. | Discover/scan a structure. `VERIFY` | The scaffolds are still up. A tool lies where it was put down. Nobody came back to finish. |
| 2 | Catalogue Unfinished Life [25] | A garden of half-engineered creatures. | Discover fauna (N species). `VERIFY` Amount | Not weapons, not livestock. Creatures designed to be beautiful and then left to wander. |
| 3 | Cross the Quiet Between Stars [29] | The fragments continue across systems. | Warp N times. `VERIFY` Amount | Every site you find carries another bar of the same song, as if it were being passed hand to hand across the galaxy. |
| 4 | Hear the Second Movement [24] | The melody assembles into something longer. | Interact/scan at a site. `VERIFY` | The song has no ending, and was never meant to. The last bars were left blank for someone else. |

## Phase IV: The Last Dream
*Revelation. The final message, and what the unfinished works mean.*

| # | Inline title | Beat | Objective / ID / params | `_LONG` draft |
|---|---|---|---|---|
| 1 | Follow the Final Signal [23] | A last signal, stronger than the rest. | Travel/warp to a target system. `VERIFY` | The last transmission is the loudest, and the most calm. |
| 2 | Descend to the Last Chamber [27] | The last archive is deep underground or underwater. | `DIVE_DEEP` (proven). Amount: deeper than Phase II, tune in test | They did not hide it. They put it where only someone who truly wanted to know would go. |
| 3 | Receive the Last Message [24] | You hear the final transmission. | Interact with the archive. `VERIFY` | See `DREAMERS_FINAL_TRANSMISSION_LONG` below. |
| 4 | Accept What Cannot Last [23] | You leave. Nothing was saved, and nothing was lost. | Travel/warp or return to station. `VERIFY` | You expected an answer. You got a permission. Unfinished is not the same as failed. |

### Final transmission (language-mod key `DREAMERS_FINAL_TRANSMISSION_LONG`)

> We did not build because we believed our works would last forever.
> We built because, for one brief moment in eternity, something existed that otherwise never would have.
> And that was enough.
> Dream on, Traveller.

## Phase V: The Dream Continues
*Belonging. You don't defeat anything. You make something.*

**This is the riskiest phase.** NMS has no native "create something beautiful" objective, so each milestone must be mapped to something the game can count. Options per milestone (test at Gate 1, pick one):

| # | Inline title | Beat | Option A | Option B | Option C |
|---|---|---|---|---|---|
| 1 | Plant Something New [19] | A garden | Farm/plant objective (grow N plants) `VERIFY` | Discover/scan flora (weak fit) | Build N garden-type base parts `VERIFY` |
| 2 | Raise a Monument [16] | A monument | Build N base parts of any type `VERIFY` | Place a specific vanilla part (e.g. a statue/decor piece) | Place N pieces within a radius |
| 3 | Compose a Melody [16] | Music | Build a music-capable base part (instrument/speaker) `VERIFY` | Interact with the ByteBeat machine part | Fallback: drop this milestone, reuse option B of #2 |
| 4 | Dream On, Traveller [19] | Sanctuary | Return to base after #1-#3 | Visit/interact at your own base | Build a Planetary base computer (or similar) |

Caveats:
- ByteBeat has no known native completion signal. If nothing checkable exists, Phase V #3 becomes an honour-system milestone or a base-part build.
- "Create something" is a player action the game can count only as a build/plant/interact event. Flag it if testing shows it doesn't register.
- Needs a **Gate 1 test** before the rest of the map is built around it.

`_LONG` drafts (all four options can share the same text):

1. *Plant Something New:* "They left their gardens unfinished. You plant the next row."
2. *Raise a Monument:* "It does not need to be useful. It needs to exist."
3. *Compose a Melody:* "Eleven notes, and then yours. The song was never meant to end."
4. *Dream On, Traveller:* "No one will ask why you made it. That is the answer."

---

## Open questions for Brad

1. Which Phase V options to test first (my suggestion: build parts for #2, plant for #1, base-part music for #3).
2. Where is the Beneath the Void repo? Needed to turn the `VERIFY` cells into real IDs.
3. Which save slot will be used.

## Next steps

1. Fill `VERIFY` cells from the proven milestone table.
2. Gate 1 test: one expedition with Phase V options + `DIVE_DEEP` to confirm the mapping loads and completes.
3. Write the `*_LONG` keys into a language-mod stub.
