# Plan: Authority Dictionary (AD) — Zenodo Archival Snapshot

**Status:** working plan (drafting blueprint). Written to `inbox/` at Can's request on 29 December 2026 (Gemini session).
**Not sorted.** Placement is the sorter's call (likely `Theory/` or a dedicated publishing/Zenodo folder once drafted).
**Repo state referenced:** `canvalidk/VD-docs@5738302`.

**Attribution.** The purpose, genre, target length direction, terminology lock (*Valid Dictionary* = project; *Authority Dictionary* = mathematical object), three-part structure, and scope cut (*very little* from the late-December frontier) are **[Can]**. The section breakdown, concrete-hook selection, editorial guardrails, and source map are **[Gemini]**.

---

## 0. Purpose, Genre, and Scope

- **Purpose [Can]:** Record Can's work on the **Authority Dictionary (AD)** cleanly on Zenodo (with timestamp and DOI) *before* finalizing and publicly sharing the VD compiler.
- **Genre [Can]:** A short, dense **archival snapshot / technical priority note** — *not* a tutorial, *not* a persuasion piece, and *not* an attempt to convince skeptics. Written so readers can retroactively recognize the object, its rules, and the author's grasp of where it leads (*"so people won't say, oh he laid out some rules, then others realised how powerful it is"*).
- **Target length [Gemini]:** **5–7 pages** (~2,500–3,500 words).
- **Terminology lock [Can]:**
  - **Valid Dictionary (VD):** the name of the project / programme.
  - **Authority Dictionary (AD):** the name of the mathematical object.
- **Scope cut on late-December 2026 frontier [Can]:** Keep very minimal / largely out of scope. Do **not** pull speculative late-December developments (WHNF-as-existence, models-as-traces, overlapping acting-object models, Mori–Zwanzig/BBR stat-mech haze framing) into the core claims. At most, reserve a single passing bullet in the closing open-directions note if useful.
- **Guardrails [Gemini]:**
  1. **Concrete hooks over slogans:** Every downstream direction in Part 3 must include one crisp, specific mechanism or example (e.g., `<<loop>>`, `5 + 6 -> 11` with unnamed equality, Nernst/Planck/Unattainability, `0/0` mass estimation) so it cannot later be dismissed as vague foresight.
  2. **Separate Definitions/Rules from Consequences/Hypotheses:** Tag core AD definitions cleanly apart from structural consequences and open conjectures so future revisions to any conjecture never undermine the core object.
  3. **Protect standalone papers:** State the trace $\to$ hypothesis-set interface cleanly without reproducing the standalone philosophy-of-science paper (`Theory/_note_hypothesis_set_paper/hypothesis_set_paper_d4.md`).
  4. **Decouple the AD from compiler details:** Note explicitly that a reference compiler and Newtonian instance are separate companion implementations, so temporary implementation details are not confused with the AD itself.

---

## 1. Proposed Structure (Three-Part Arc + Closing Status Block)

### Title & Abstract (~150 words)

- **Working title candidates:**
  - *The Authority Dictionary: Representation, Rules, and Structural Consequences*
  - *The Authority Dictionary: A Formal Object for Auditable Theories*
- **Abstract job:** Define what the Valid Dictionary project studies (physical theories as prediction-generating procedures over disciplined interpreters), define the **Authority Dictionary (AD)** in two sentences (named, immutable, append-only log of entries pairing headwords with entry-owned operational residues, structured into triplet law-houses), and preview the main consequences (lazy functional semantics, triplet minimality and unequal law corners, trace-generated hypothesis sets, peripheral witness sheets, and findings forced by Newtonian mechanics).

---

### Part 1 — Representing Natural Language and Theoretic Systems (~1 page)

*Goal: State the representational frame cold and concisely, without arguing epistemology.*

1. **The target:** A theory treated not as a static axiomatization of abstract mathematics, but as a prediction-generating procedure executed by a disciplined interpreter (trained human or machine — differing in degree of reliability/discipline, not in kind).
2. **The three-way separation:**
   - **`valid_definition`:** the exact string returned by a named AD for a headword (checked character-for-character).
   - **`valid_meaning` / `raw_meaning`:** the observed causal effect of an utterance on a disciplined interpreter (operationally: the convergent content of a probe dossier at a handle, under a coarse-graining and error budget).
   - **`accuracy`:** whether the world is as stated.
3. **Representation vs. realization (the matrix analogy):** An AD represents a linguistic or theoretic structure the way a matrix represents a linear transformation — determinately, regardless of whether any community realizes it or whether it is empirically accurate.
4. **Name-free structure and naming gauge:** Globally consistent renaming ($L \sim \pi(L)$) preserves underlying structured-context organization, while isolated local renaming breaks installed handles. An AD fixes one naming gauge and establishes the scope `"according to D"` ($P \vdash_D Q$). **Immutability + unique ID** make the theory an enduring, addressable generator across separate empirical trials.
5. **The first-compiler lens (2–3 sentences):** Just as a first compiler yields to silicon's disciplined behavior and bootstraps upward, an AD yields to already-installed reactions in trained readers and builds auditable technical procedures in natural language.

---

### Part 2 — The Rules of an Authority Dictionary (~1.5–2 pages)

*Goal: State the mathematical object crisply enough that the compiler and future work can cite it verbatim.*

1. **Core log object:**
   - $D = (\text{Name}, [E_1, E_2, \dots, E_m])$: a named, immutable, append-only log of entries.
   - Multi-valued lookup: a headword may accumulate multiple complementary entries without mutating earlier wording.
   - Entry form: $E_n:\ A := \operatorname{Res}_n(B_1, \dots, B_k)$, separating auditable **headwords** from the **entry-owned residue** $\operatorname{Res}_n()$.
2. **Residue & locality rules:**
   - **Operational machinery:** $\operatorname{Res}_n()$ is not decorative prose; it is a handle routing a disciplined interpreter to an operation.
   - **Positional locality (no-lookup):** A residue's meaning depends only on its own text and explicitly delivered arguments — never on text located elsewhere in the log or trace.
   - **No concealed devices (Rule 21):** Residual prose must rely only on already-installed reactions; any load-bearing new concept must be promoted to an auditable headword.
3. **Law-houses (triplets):**
   - **Directed hypergraph, not pairwise graph:** A law is a minimal 3-headword directed hypercycle $A \to (B, C)$, $B \to (A, C)$, $C \to (A, B)$; flattening to pairwise arrows is lossy.
   - **Temporal admission signature:** Exactly **one** headword is previously defined (**November** / anchor); exactly **two** are newly co-born in the law (**Winters**).
   - **Six-entry law-house:** Chimney (outward grounding of November, before triplet) $<$ three inward triplet corners $<$ two walls (outward groundings of the two winters, after triplet). Houses chain when a wall of one law serves as the November anchor of a later law.
   - **Status note on unique-November (`R-LAW-05`):** Flagged explicitly as a candidate normal-form / no-hubs restriction (fan-out $\le 1$, each headword anchoring at most one law) rather than a proved necessity.
4. **Traces, periphery, and substitutions:**
   - **Demand-driven trace:** Expands entries, delivers object arguments to points of use, and records interpreter responses.
   - **Peripheral witness sheets:** Unstructured, separable per-object testimony sitting between scene and trace; the trace depends on wall answers, never on sheet layout.
   - **Meaningful substitutions:** Every residual reduction (`render -> reduced`) recorded in the trace as an auditable claim of preserved meaning.

*(Optional micro-example, ~8–10 lines: schematic 6-entry house for Newton II — trajectory acceleration chimney, three inward corners, net-force and inertial-mass walls — to anchor the notation visually without turning into a tutorial.)*

---

### Part 3 — Structural Consequences and Where This Leads (~2.5–3 pages)

*Goal: Dense, specific, non-obvious consequences demonstrating full command of the programme's reach.*

#### 3.1 Lazy Functional Semantics and Lossy Serialisation
- Encoding a triplet as mutually recursive lazy bindings compiles (structural well-formedness) and yields `<<loop>>` on evaluation until grounded by external wall inputs: the runtime cycle *is* the law.
- **Lossy serialisation diagnosis:** Stating one node stripped of its triplet (*"energy is conserved"*) manufactures artificial mystery; stating the completed cycle (*"in an energetically closed system..."*) renders the law near-tautological and relocates empirical bite to the walls (that closed systems exist and one currency suffices).

#### 3.2 Triplet Minimality, House Counts, and Unequal Law Corners
- **Minimality (Peirce):** Two-place relations cannot express a combination; binary hidden-variable encodings smuggle a triple junction, which Rule 21 forbids. The temporal signature (1 old, 2 new) is the unique orientation of a ternary constraint that admits new concepts.
- **House count (Lewis):** Walls supply uniqueness; the excess of independent equations over unknowns is the house's empirical (Ramsey) content. Classic *"law vs. definition?"* disputes (e.g., $F = ma$) reduce to wall counts.
- **Why laws have three unequal statements & the orientation trap:** Standard "alternative formulations" of one law (e.g., Third Law: Nernst / Planck / Unattainability; Second Law: Clausius / Kelvin–Planck / Carathéodory) are unequal because each is read off a different corner with different surrounding borrowings. Foundational disputes over *"which statement is fundamental"* often reduce to log-order disputes over the same houses.
- **Law forest & equivalence-principle splits:** `R-LAW-01` forces Berge-acyclicity (a forest); adding fan-out $\le 1$ (`R-LAW-05`) parallels Tovey variable splitting in bounded-occurrence 3-CNF, forcing multi-role quantities to split into distinct headwords linked by explicit identifications.

#### 3.3 Deduction ($P \vdash_D Q$), "Actually There", and Trace-Generated Hypothesis Sets
- **Deductive testing:** Fixing dated $D$ turns *"what does premise $P$ commit us to?"* into an auditable trace test ($P \vdash_D Q$), separating two mechanisms of unseen commitment (**reachability** via entry/law dependencies vs. **kind membership** via meta-object/kind rules).
- **Hypothesis sets from traces:** A derivation of prediction $p$ from $T$ and commitments $A_1, \dots, A_n$ entails the disjunction $p \lor \neg A_1 \lor \dots \lor \neg A_n$, fixed *before* observation. Walking the trace sorts steps into:
  - *Entry applications* ($T$, no member),
  - *Supplied wall premises & witness-sheet fidelity* (empirical commitments, including existential search members like Neptune/Vulcan),
  - *Meaningful substitutions* (`5 + 6 -> 11`), which mechanize *"nobody made a mistake"* as meaning-preservation claims **without naming a single kind of equality** (separating machine discipline from human interpretation — e.g., floating-point disagreement).
- **Verdict asymmetry & windows (brief pointer):** Acquittal (any member holds) $\neq$ support; conviction requires rejecting every member, generating measurable **in-hand delay windows** and **rerun windows** after found mistakes. *(Explicitly note that the full historical/philosophical hypothesis-set account is developed as a separate paper.)*

#### 3.4 Peripheral Witness Sheets and the Declarative Boundary
- **B-implementing-A:** Lazily appending scene testimony and allocating sheets on demand during a trace (Option B) while auditing the issued trace against frozen complete sheets $W_{\mathrm{final}}$ (Option A) cleanly separates pure process operations (empty heap `emp`) from scene-backed input substitutions, and diagnoses sheet incoherence or measurement circularity when monotonicity or order-independence breaks.
- **Random declarative boundary:** Unlike Newtonian force accounts (where unexplained acceleration forces a missing object witness), genuinely random outcomes (e.g., quantum measurement) enter at a distribution-governed boundary input rather than through fabricated hidden-object sheets.

#### 3.5 Proof-of-Fruit from Reconstructing Newtonian Mechanics
*Brief, concrete evidence that running real physics through AD rules produces substantive structural findings rather than mere notation:*
- **Why inertial mass must be estimated:** Keeping force-side and trajectory-side measurement channels independent upstream of Newton II prevents baking the law into its own inputs and exposes the exact `0/0` indeterminacy of a resting/unaccelerated material object (mass *is* committed structurally without an evaluable scalar).
- **Trackability / lumping horizons and `haze`:** Identifying persistent bodies from scene tracks requires a tolerance-governed lumping horizon, while finite force accounting requires an explicit residual $\mathbf{F}_{\mathrm{net}} = \mathbf{C}_0 + \mathbf{H}$ (`haze`) bounded independently to keep closure testable — marking where idealized mechanics meets approximation and thermodynamic limits.

---

### Part 4 — Implementation Status and Explicitly Open Questions (~0.5 page)

*Goal: Lock down provenance and cleanly bracket open seams.*

- **Companion artifacts:** Reference compiler/evaluator (`VDfirst`) and Newtonian mechanics dictionary (`VD-Newton`) are developed separately; this document defines the underlying AD object and its core theoretical consequences.
- **Explicitly open / active questions:**
  1. Whether `R-LAW-05` (unique-November) is a forced principle or an optional fan-out-$\le 1$ normal-form convention.
  2. Whether peripheral entries are restricted strictly to explicit definitions/residuals (determining the falsifiable strength of the triplet hypothesis).
  3. How persistence / re-identification across moments and instances enters the law-house and trace architecture (constants like $G$, persistent mass, multi-moment orbits).
  4. Exact trace-to-hypothesis-set pruning (closing the gap between *used* premises and *needed* premises, plus observation-side reductions).
  5. Ongoing compiler/ontology work (e.g., lazy record representations for kind admission, multi-scale acting-object overlap, and non-Newtonian theories).

---

## 2. Source Map in `VD-docs` (for Drafting)

| Planned Section | Primary `VD-docs` Sources |
|---|---|
| **Part 1 — Representation** | `Theory/Orientational/what_the_vd_is.md`; `Theory/definition_and_meaning/definition_and_meaning_in_the_valid_dictionary_2026-11-10.md`; `Theory/handle_residue_derivation/handle_derivation_note_rewritten.md`; `Theory/authority_documents/authority_documents_and_name_free_language_structure_d1.md`; `Theory/authority_dictionary_name/AUTHORITY_DICTIONARY_NAME_AND_ACCORDING_TO_RECONSTRUCTION_2026-09-08.md`; `Theory/theory_immutable_object_and_id/WHY_A_THEORY_NEEDS_AN_IMMUTABLE_OBJECT_AND_UNIQUE_ID_2026-09-08.md`; `Theory/the_chain/the_chain_2026-11-14.md` |
| **Part 2 — Rules** | `Core/VD_LAW_HOUSE_FOUNDATION.md`; `Code/no_lookup_positional_locality/VD_NO_LOOKUP_RULE_RESIDUAL_LAYER_CLOSURE_d2.md`; `Code/function_call_model/2026-09-01-function-call-model.md`; `Theory/witness_sheets/witness_sheets.md` |
| **Part 3.1 — Lazy Functional** | `Theory/_note_theories_as_haskell/vd_haskell_essay_d2.md` |
| **Part 3.2 — Triplets & Corners** | `Theory/triplet_as_admission_event/why_the_triplet_rule_is_needed_d2.md`; `Theory/triplet_minimality_and_house_count/triplet_minimality_and_house_count_2026-11-01.md`; `Theory/law_corners_and_the_orientation_trap/why_three_law_corners_2026-10-19.md`; `Theory/unique_november_and_3cnf/unique_november_and_3cnf_2026-11-21.md` |
| **Part 3.3 — Deduction & Hypothesis Sets** | `Theory/theory_logical_structure/THEORY_LOGICAL_STRUCTURE_2026-11-05.md`; `Theory/actually_there_prediction_sets/IT_IS_ACTUALLY_THERE.md`; `Theory/nobody_made_a_mistake/nobody_made_a_mistake_meaningful_substitutions.md`; `Theory/_note_hypothesis_set_paper/hypothesis_set_paper_d4.md`; `Theory/hypothesis_sets_from_traces/hypothesis_sets_from_traces_2026-11-05.md`; `Theory/how_balls_turn_green_or_red/how_balls_turn_green_or_red_2026-11-01.md` |
| **Part 3.4 — Witness Sheets & Boundary** | `Theory/witness_sheets/witness_sheets.md`; `inbox/witness_sheets_and_declarative_programs_2026-11-21.md`; `Theory/randomness_declarative_boundary/randomness_declarative_boundary.md` |
| **Part 3.5 — Newton Proof-of-Fruit** | `Newton-analysis/_note_why_mass_estimation/mass_estimation_introduction_candidate_2026-09-06.md`; `Newton-analysis/_dscn_mass_estimator/why_reconciliation_cannot_be_upstream_of_E10.md`; `Newton-analysis/_dscn_particle_and_mass_origins/tracks_to_particles/vd_trackability_scene_to_particles_d4.md`; `Newton-analysis/_dscn_haze/HAZE_AND_THE_LANGUAGE_OF_APPROXIMATION_2026-09-13.md` |

---

## 3. Small Decisions to Lock Before Writing the Draft

1. **Title choice:** Pick a clean, memorable title that foregrounds *Authority Dictionary* (and mentions *Valid Dictionary* in subtitle or abstract).
2. **Notation weight in Part 2:** Decide whether Part 2 uses minimal formal tuples/hyperedge notation (recommended: fast to read, unambiguous to cite) or heavier set-theoretic notation.
3. **One worked micro-example or none:** Decide whether to include a compact 6-entry Newton II schematic in Part 2 (~10 lines) so readers see chimney / triplet / walls immediately.
4. **Literature citations:** Keep external citations minimal (e.g., Peirce, Lewis, Tovey, Duhem/Quine only where verified against primary texts, or omit formal citations entirely if keeping this as a pure self-contained technical snapshot) so nothing unverified from working notes leaks into a Zenodo DOI.
