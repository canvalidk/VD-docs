# Pass receipt: 2026-12-30 (VD-Newton @ ce396cf)

| | |
|---|---|
| From | VD-docs |
| To | VD-Newton |
| Date | 2026-12-30 |
| Source | `canvalidk/VD-Newton` on GitHub, branch `main` @ `ce396cf61c115efb51408fd08e69090fb2e8c41f` ("Record thermal recoil research and the distinction between haze and mechanical contributions for VD-docs"), staging folder `pass to VD-docs/` |
| Status | **Complete** for the 4 files the folder held at that commit. 2 ingested, 2 still held at source. |

This receipt covers everything in `pass to VD-docs/` at `ce396cf`. It replaces nothing: the earlier receipts beside it stand as issued.

## 1. How the pass was handled

- **Read at his request.** The two December haze records were named to him as waiting in the staging folder, and he said: "sort the easy ones you said."
- **Read from GitHub, not from the local clone.** The local VD-Newton clone was not connected to the session. Anything staged locally after `ce396cf` and not pushed is not covered here.
- **Hashes checked.** The full SHA-256 of each file was compared with its blob at `ce396cf`, and again after it landed in VD-docs `inbox/`. They match.
- **Intake.** Each document was copied into VD-docs `inbox/` and put through the math normalization check. Both were no-ops, so nothing was banked and the managed copies are byte-identical to the staged ones. Each was then moved to its home and catalogued.
- **Home.** `Newton-analysis/_dscn_haze/`, flat. This is the home each record's own handoff line names. Neither proposes an entry change, so neither went to the Criticism History.
- **No relations bound.** Section 1 of the thermal-recoil record says how the "promotion" language in the 11 November route-to-haze record is to be read. That was not entered as a correction of that record. Binding it is the user's call.

## 2. Notes for your side

1. **Not applied at source.** Rows 1 and 2 are received. Confirm the hashes below, then move the two files out of `pass to VD-docs/` (into `to delete/pass to VD-docs/`, as on 5 November) or delete them. This receipt changed nothing in VD-Newton.
2. **Handoff lines are stale from today.** Each record ends "Managed intake pending." The managed copies keep that line as written.
3. **Rows 3 and 4 are still HELD, not received.** Their home is undecided, as the 2026-11-05 receipt said. Keep them where they are.
4. **Where the cited VD-docs records are now.** Both records cite November inbox records at a pinned commit, and those links still resolve. The current homes: `route_to_haze_regress_and_expansion_direction_2026-11-11.md` is in `Newton-analysis/_dscn_haze/`; `how_the_list_works_contribution_recursion_2026-11-12.md` is still in `inbox/`.
5. **Two VD-docs records already cite these by staging path.** `haze_cost_of_macroscopic_objects_and_stat_mech_2026-12-26.md` and `haze_projection_and_thermodynamics_idea_dump_2026-12-26.md`, both now in `_dscn_haze/` beside them.

## 3. Files

| # | Source path under `pass to VD-docs/` | SHA-256 at source | Disposition | VD-docs home |
|---:|---|---|---|---|
| 1 | `HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11.md` | `d50d9f827d3f72300adb67059ff6cb59219097b7c0830f91d6f90edd8f658ba3` | Ingested; remove at source | `Newton-analysis/_dscn_haze/` |
| 2 | `HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11.md` | `601c937d2f1e103f2bac0872932012115a1ee7f22b227dd1919d148265dc8dfe` | Ingested; remove at source | `Newton-analysis/_dscn_haze/` |
| 3 | `NML3_MEMBERSHIP_AND_SUMMATION_LOOPS_2026-09-07.md` | `d3e30ab25c3129d3efd20a95d2ecca78e193bb0527e7a70e0a23052f360ed929` | **HELD, not received.** Keep at source | — |
| 4 | `NML3_INTERMEDIATE_EXPRESSION_TWO_APPROACHES_2026-09-09.md` | `717be139453e7182fd3bd94520e062be26744c78bf791b5db435ed6d17aba578` | **HELD, not received.** Keep at source | — |

---
*Issued from `outbox/VD-Newton/`. A record of VD-docs under the custody rule; this copy is permanent. The ledger entry is the 2026-12-30 paragraph of the `inbox` folder note in `catalog.yaml`.*
