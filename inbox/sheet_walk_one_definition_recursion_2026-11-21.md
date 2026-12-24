# A Sheet Walk of the One-Definition Recursion

**Status:** record of a probe. Written to `inbox/` on 21 November 2026 (Claude Code session, VD folders project) after Can said "Yes, walk it" to the offer: write a prose sheet for one body and walk the one-definition run from it, as a note only, to test the count problem.
**Not sorted.** The subject points to `Theory/witness_sheets/` and to the VDfirst tools. Placement is the sorter's call.
**Nothing is ruled here.** The sheet, the readings and every finding are Claude's. Can's rulings that the walk leans on are quoted and dated where used.

**What was run.** `inbox/sheet_walk_probe.py` on VDfirst `claude/braces-and-replace-at-expansion` (`58ac2cd`, draft PR 8). The engine was not changed. The sheet is prose outside the trace. "What each answer used" is the reader's own note kept beside the record; the engine stores none of it.

**Related records.** `Theory/witness_sheets/witness_sheets.md` (6 October), `inbox/how_the_list_works_contribution_recursion_2026-11-12.md`, `inbox/witness_sheets_and_declarative_programs_2026-11-21.md`.

---

## 0. Short version

1. Of the six walls in the run, the prose sheet answers **two** cleanly (the two impressed forces). The other four (haze once, the length three times) cannot be answered from a sentence on the sheet.
2. **The numbering is on no paper.** "Interaction number 1" can only be answered by remembering which interaction was taken as number 0 two walls earlier. That is the first wall the sheet cannot answer.
3. **The length is a reading of the whole sheet,** including what is absent from it. It is the only kind of answer in this run that a later line on the sheet can make wrong.
4. **The one-definition form absorbs a sheet that grows mid-trace,** and its record shows the growth. A line added before the last length reading gave the right net force in both cases tried. Only a line added after the last length reading is missed.
5. **Checking a finished trace against the final sheet marks correct length readings as misreadings.** The force readings pass that check.
6. **Haze and the length are tied.** The same late line is either a third member or −3 N of haze. Which one depends on whether it was counted.

---

## 1. The entries and the sheet

Scratch entries, written only to exercise the engine. Not entry text.

```text
net-force_p          := haze_p plus contribution_p_n where n is 0
contribution_p_n     := if length_p exceeds n then impressed-force_p_n plus contribution_p_m
                        where m is the number after n, otherwise the zero vector
haze_p               := whatever acts on p that the account leaves out
length_p             := the number of interactions acting on p
impressed-force_p_n  := what interaction number n impresses on p
```

The sheet for A, written as an exam preamble. The line numbers are only for citing it below; the sheet itself is unorganised prose.

```text
1. A is a small steel block.
2. A hangs from a light string tied to a hook in the ceiling.
3. The string pulls up on A with 10 N.
4. A is in a lab at the Earth's surface. The Earth pulls down on A with 98/5 N.
5. A's mass is 2 kg.
6. Take up as positive.
7. Ignore the air.
```

A line that a second look at the scene adds later, in the variants of section 3:

```text
8. A thread tied under A pulls down on A with 3 N.
```

---

## 2. The walk on the sheet as first written

Result: `{-48/5 N}`, 25 recorded steps, every step recorded. Six of the steps are walls, that is, steps a reader cannot judge from their two sides alone.

| Wall | Step | Asked | Answered | What the answer used |
|---|---|---|---|---|
| 1 | P3 | whatever acts on A that the account leaves out | 0 N | Line 7 only. Line 7 is an instruction, not testimony. What "the account" contains is not on the sheet. |
| 2 | P7 | the number of interactions acting on A | 2 | Lines 3 and 4 counted. Lines 1, 2, 5, 6, 7 read and not counted. Nothing else on the sheet. So: the whole sheet. |
| 3 | P9 | what interaction number 0 impresses on A | 10 N | Line 3 for the size, line 6 for the sign. That number 0 is the string is on no paper. |
| 4 | P13 | the number of interactions acting on A | 2 | The whole sheet again. |
| 5 | P15 | what interaction number 1 impresses on A | −98/5 N | Line 4 for the size, line 6 for the sign. That number 1 is the Earth needs what was chosen at wall 3. |
| 6 | P19 | the number of interactions acting on A | 2 | The whole sheet again. |

### 2.1 The numbering (walls 3 and 5)

At wall 3 I took the string as number 0 because it is mentioned first. Nothing recorded that choice. At wall 5 the text in front of the reader is `what interaction number 1 impresses on A`. Neither that text nor the sheet says which interaction is number 1. I answered by remembering wall 3.

So wall 5 cannot be answered from the wording and the sheet. A second reader given the same wording and the same sheet could answer `10 N` and nobody could say they misread. A reader who took the string at both walls would get a net force of 20 N with every step looking sound.

To go on I needed a list: number 0 is the string's pull, number 1 is the Earth's pull. Can's 12 November ruling says "The set is entirely given at this stage", so the list should exist before wall 2. The walk adds only this: **the list is made from the sheet and is not a sentence of it.** It is a judgement about lines 3 and 4 (and about line 2's hook, which acts on the string and not on A). Written onto A's sheet it would be a made thing sitting among testimony, which is the hazard the 21 November record names for derived values.

Where the list lives is open. The Design 2.1 testimony inventory already has a row for it (`interaction-set`: members, numbering, length, admission and no-more-elements grounds).

### 2.2 The sign (walls 3 and 5)

Both force readings used line 6, "Take up as positive". That line cannot be unfaithful to the scene. It is on the sheet in this probe because exam preambles put it there.

### 2.3 Haze (wall 1)

The sheet cannot testify to what the account leaves out. I answered `0 N` on the strength of "Ignore the air", which is an instruction. Also, in the text haze is asked before the contribution, so the wall came before the set had been counted. The answer depends on a set that had not been made yet. The engine does not force that order; I took the walls left to right.

### 2.4 What kind of thing an interaction is

Counting at wall 2 needed a judgement of what counts as "an interaction acting on A". No entry backs it in these scratch entries. This is where the meta-object entries of `witness_sheets.md` §5.2 would come in.

---

## 3. The count problem: a sheet that grows

The reader answers each wall from the sheet as it stands at that moment.

| Variant | When line 8 is added | Length answers, in order | Result | Right for the 8-line scene? |
|---|---|---|---|---|
| A | never | 2, 2, 2 | −48/5 N | (7-line scene: yes) |
| B | after wall 3 | 2, 3, 3, 3 | −63/5 N | yes |
| B2 | after wall 5 | 2, 2, 3, 3 | −63/5 N | yes |
| C | after the last wall | 2, 2, 2 | −48/5 N | no; −63/5 N is right |

### 3.1 The one-definition form re-reads the length at every level

Because the condition is judged afresh at each level, a member added before the last length reading is picked up, and the answer comes out right for the grown scene. Both B and B2 show this. It works here only because the new member took the next number. A new member that pushed the others along the numbering was not tried.

The record shows the growth. The same wording has different answers at different steps:

```text
B:   'the number of interactions acting on A':  P7 '2', P13 '3', P19 '3', P25 '3'
B2:  'the number of interactions acting on A':  P7 '2', P13 '2', P19 '3', P25 '3'
```

Nothing flags this today. Each answer is filed as its own meaning-preservation step. A view that grouped steps by their wording would show it.

A form that took the whole list once at the start would not show it.

### 3.2 Checking the finished trace against the final sheet (variant C)

Variant C leaves the same record as A. Re-reading A's six answers against the 8-line sheet:

| Wall | Answer on record | Against the final sheet |
|---|---|---|
| 1 | haze 0 N | The sheet still cannot say. If the thread is not a member, −3 N is right. |
| 2, 4, 6 | length 2 | The final sheet gives 3. The reading looks like a misreading, though it was right when made. |
| 3, 5 | 10 N, −98/5 N | Still right. |

So an audit over the final sheets treats the two kinds of reading differently. A reading of one sentence stays right when the sheet grows. A reading of a count does not. The audit would report three reading errors where nobody misread; what happened is that the sheet was not finished.

### 3.3 Haze and the length are the same fact seen twice

Line 8 has to go somewhere. Either the thread is a third member, and the length is 3, or it is left out of the account, and haze is −3 N. Both give −63/5 N. Giving the thread to neither gives −48/5 N, which is wrong for the scene. So in this scene "haze is 0 N" and "there are no more members" are one claim. This supports the guess made earlier on 21 November that the two stuck points are one; it is one scene and not an argument.

---

## 4. What the walk suggests (Claude's, not ruled)

- **A sheet reading comes in two kinds.** One cites a sentence. The other cites the whole sheet and its silence. Only the second can be undone by a later line. In this run the second kind is the length and, through it, haze.
- **A numbered set has to be on some paper** before the adding starts, with its "no more" stated. Then a sheet that grows conflicts with a written line, and the conflict can be seen without re-running anything.
- **The mark on a step would need to say more than which sheet.** For wall 5 it would need to name the list as well; for walls 2, 4 and 6 it would need to say the whole sheet was read.
- **Grouping steps by wording** is a cheap view that shows a grown sheet in the one-definition form. It belongs to the organising layer.

## 5. Open

1. Where does the numbered set live: on A's sheet, on a paper of its own, or in the text of the trace?
2. Is "no more members" testimony that can be unfaithful, a commitment, or the same thing as haze?
3. Where do the sign convention and "ignore the air" go, since neither is testimony?
4. Should haze be asked after the contribution, since its answer depends on the set?
5. Not tried: a new member that changes the numbering of earlier ones; a second body sharing an interaction; sheets for the string and the Earth.
