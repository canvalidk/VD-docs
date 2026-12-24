# Foundations of the Valid Dictionary

*First draft · 12 December 2026 · A guide for new readers, human or AI.*

Two blocks of 3 kg and 5 kg hang from a string over a pulley. In the usual idealisation, with $g = 9.8$ m/s², the heavier block accelerates downwards at **2.45 m/s²**. A reader who knows the exercise can write down the answer in seconds.

Where did the reader get permission to use the same tension on both sides? What else did they commit to when they attributed a force to the string? If a timing experiment disagrees, where does the theory say to look?

The **Valid Dictionary (VD)** aims to reconstruct how a physicist gets from a question and a scene to a prediction. It treats a theory as a generator of predictions. Each run pairs an answer with a **trace** of what the entries required, what the reader supplied and what they did. A trace can also show exactly where work stopped. The larger ambition is to discover commitments even a competent physicist might overlook, then put those commitments to work in deduction and experiment.

**First pass.** Read this page in order, then try the [reading check](#a-check-for-a-fresh-reader). For a short route through the original arguments, read [what the VD is trying to do](Theory/Orientational/what_the_vd_is.md), [The Chain](Theory/the_chain/the_chain_2026-11-14.md), [Theory Logical Structure](Theory/theory_logical_structure/THEORY_LOGICAL_STRUCTURE_2026-11-05.md) and [the Atwood comparison](Theory/atwood_set_comparison_v3_trace/atwood_set_comparison_v3_trace_2026-11-08.md). The other links let you follow a particular question.

| Start with a question | Follow it through |
| --- | --- |
| How can writing make a theory run? | [Language](#1-language) → [Meaning](#2-meaning) → [Authority](#3-authority) |
| How does a theory produce an answer? | [Admission](#4-admission) → [Execution](#5-execution) → [The scene](#6-the-scene) |
| What has the answer committed us to? | [Deduction](#7-deduction) → [Evidence](#8-evidence) → [Reconstructing Newton](#9-reconstructing-newton) |

**How to weigh the sources.** A rule can govern VD construction while its justification remains open. A worked trace tests a particular edition. In conversation records, distinguish Can's statements and decisions from the writer's analysis, including passages labelled *forced* or *proposed*. Some important connections still live in `inbox/`. This guide links to them directly.

## 1. Language

Before anyone can doubt `1 + 1 = 2`, the marks have to do enough for someone to recognise a claim. Appealing to another definition presupposes a reader who can already do something with that definition.

[The language problem](Theory/_note_language_problem/language_problem_revised_draft_d2.md) describes a move called **perfection**. On one disputed matter, one party yields authority to the other's standard. The result is exact relative to that standard for as long as the agreement holds. If the standard keeps moving, the move fails.

[The Chain](Theory/the_chain/the_chain_2026-11-14.md) connects this to building a first compiler. The builder takes the behaviour of the hardware as given and builds a language out of operations it already performs. The VD tries this with trained readers. For example, schooling makes `+` reliably elicit addition. A writer can use that response to teach a new operation, then use the new operation in a later entry. The VD calls the stability this requires **discipline**.

**Open.** This suggests how a technical language can get started among readers who share some training. How the very first shared standard could arise remains a harder question. The [question exercise](Theory/what_is_a_question_op_run/what_is_a_question_op_run_2026-11-12.md) uses the [Overlapping Problems technique](Theory/op_technique_overlapping_problems/op_technique_overlapping_problems_2026-11-12.md) to examine a related difficulty. What entitles us to call a string a question?

## 2. Meaning

A person follows an exit sign towards a bolted door. The sign worked on the reader. It failed to direct them to a usable exit. [Definition and meaning](Theory/definition_and_meaning/definition_and_meaning_in_the_valid_dictionary_2026-11-10.md) separates three things a trace will need to keep apart.

- A **definition** (`valid_definition`) is the exact string a named dictionary gives for a word.
- **Meaning** (`valid_meaning`) concerns the change an utterance causes in a given context, including what a reader thinks and does.
- **Accuracy** concerns whether things are as the utterance says.

How could we tell whether two readers take the same operation from different marks? [A mathematical route to handles](Theory/handle_residue_derivation/handle_derivation_note_rewritten.md) starts with two unfamiliar machines. A **stimulant** is what reaches a target. A **handle** is the local trigger through which it performs an operation. A **dossier** records how it responds across probes. **Discipline** is the stability that lets this record converge. Even a stable distribution of different answers can qualify.

The note calls the convergent content of such a dossier `raw_meaning`. Comparing dossiers requires saying which differences matter and how much disagreement is acceptable. This gives the writer a test. Present an entry to independent readers with the same inputs. Do they perform the same operation? Do they silently add the same assumption? Agreement alone cannot tell us whether the assumption was licensed.

## 3. Authority

An **Authority Dictionary** is a named, append-only log. Adding an entry leaves the earlier wording intact. Each entry pairs a **headword**, the term being defined, with a defining string. A headword can have several entries. Record the edition, the entry selected and its arguments so another reader can recover the same claim.

“According to Newton, edition D” applies to the whole inference. We can establish what follows in D and still be wrong about which object we measured. [Why the name matters](Theory/authority_dictionary_name/AUTHORITY_DICTIONARY_NAME_AND_ACCORDING_TO_RECONSTRUCTION_2026-09-08.md) explains the scope of a claim. [Why a theory needs an immutable identity](Theory/theory_immutable_object_and_id/WHY_A_THEORY_NEEDS_AN_IMMUTABLE_OBJECT_AND_UNIQUE_ID_2026-09-08.md) explains the stakes across experiments. Different predictions can teach us about one continuing theory only if we can identify what stayed fixed.

A further [proposal about renaming](Theory/authority_documents/authority_documents_and_name_free_language_structure_d1.md) asks what would survive a consistent change of every use of a word. Changing a single occurrence can change which trained response the reader brings to it.

## 4. Admission

[Alpha and the One](Theory/_note_alpha_and_the_one/alpha_and_the_one_draft_d1.md) asks when a candidate earns a separate place in a catalogue. Its `*` stands for everything the catalogue has yet to distinguish. The essay explores how a threshold for evidence affects what gets admitted. [Why the triplet rule?](Theory/triplet_as_admission_event/why_the_triplet_rule_is_needed_d2.md) asks the next question. Once we accept a distinction, what must we write down to give it theoretical work to do?

The VD's [law-house rules](Core/VD_LAW_HOUSE_FOUNDATION.md) organise a law around a **triplet**. One headword already has a definition when the law enters the log. This is the **November word** or **anchor**. Two **winter words** enter together. Each of the three inward entries says how the other two jointly bear on its headword. Three outward entries connect these roles to the rest of the dictionary.

| Part of the six-entry house | Newton II example |
| --- | --- |
| One earlier definition, the **chimney** | Obtain a material object's acceleration from its trajectory in an inertial frame. |
| Three inward definitions, the **corners** | Ask for acceleration given force and mass, force given mass and acceleration, or mass given force and acceleration. |
| Two later definitions, the **walls** | Provide routes for identifying net force and inertial mass outside this cycle. |

In this example acceleration is the anchor. Net force and inertial mass are the two winter words. This is the intended structure. An edition can still lack a wall. The [mass example](#further-tests-of-the-reconstruction) shows why three ways of reading one equation give different computational problems.

**Open.** The rules specify how to write a VD law. Whether every physical law admits this treatment remains a research question. [Why three law corners?](Theory/law_corners_and_the_orientation_trap/why_three_law_corners_2026-10-19.md) flags a disagreement with rule 8 about how much one corner may say. [Triplet minimality and house count](Theory/triplet_minimality_and_house_count/triplet_minimality_and_house_count_2026-11-01.md) asks whether the structure is necessary, what depends on log order and where persistence belongs. Requiring a headword to anchor at most one law is a [separate, disputed restriction](Theory/unique_november_and_3cnf/unique_november_and_3cnf_2026-11-21.md).

## 5. Execution

[Normalising a question](Core/vd_dictionary_question_answering.md) means choosing the headword and arguments that express what was asked. “What is its acceleration?” could ask for a trajectory derivative or invoke Newton II for a material object. The choice already affects which answers are available.

A trace proceeds on demand. Suppose we ask for the lighter block's acceleration through Newton II. Here is the wording of [entry E8 in Design 3](https://github.com/canvalidk/VD-Newton/blob/ce396cf61c115efb51408fd08e69090fb2e8c41f/09_design_3/newton_design_3.py).

> For one material-object, its net-force-material-object divided by its inertial-mass-material-object.

1. **Expand** the chosen entry. It asks for net force and inertial mass.
2. **Deliver the arguments.** Both demands concern this same block. The evaluator carries the identity to each use.
3. **Record the response.** The wording around the headwords is the **residual string**. In this case “divided by” should elicit division once the operands arrive. The interpreter's response is recorded as a reduction. Its correctness can be checked separately.

[The function-call model](Code/function_call_model/2026-09-01-function-call-model.md) separates these operations. [Positional locality](Code/no_lookup_positional_locality/VD_NO_LOOKUP_RULE_RESIDUAL_LAYER_CLOSURE_d2.md) explains why the reader cannot silently retrieve an object identity from an earlier line. [Argument delivery](Code/argument_layer/VD_ARGUMENT_LAYER_FROM_LOCAL_RESIDUES_d1.md) puts it at the point of use. The [entry-writing guide](Newton/guidance%20on%20stuff/entry_writing_guide_auditable_compositions.md) asks whether the remaining words depend on a skill the reader already has or conceal a new concept that deserves an entry.

This distinction matters for auditing. A trace records what a reader did on one occasion. Repeated trials can tell us how reliably the wording elicits the intended operation.

A cycle of definitions alone may never supply a value. [The Haskell experiment](Theory/_note_theories_as_haskell/vd_haskell_essay_d2.md) illustrates the loop. The [confluence argument](Theory/vd-acyclic-confluence.md) covers only the acyclic part of the dictionary. In the pulley problem, an unknown tension can remain in the equations while the reader establishes what constrains it. An unresolved value, an inapplicable headword and contradictory premises call for different responses.

## 6. The scene

Where does “3 kg” enter? The [witness sheets record](Theory/witness_sheets/witness_sheets.md) places testimony about each object between the scene and the person answering a demand for input. A paragraph in a textbook can serve as several sheets. A demand for the mass may reach a **wall** where the reader supplies a value from the sheet. The same paragraph can mix a measured mass, an observed connection and a modelling decision to treat the string as massless. The trace receives the answer without needing to know the sheet's layout.

This revises the earlier picture of a sheet as internal trace memory. A lab record can misdescribe the scene, a reader can misread the record, or the entries can expose an inconsistency among supplied claims. Each failure calls for a different check.

**Design question.** [Witness sheets and declarative programs](inbox/witness_sheets_and_declarative_programs_2026-11-21.md) explores how to record testimony as demands arise. Suppose a trace estimates the mass from force and acceleration. Reusing that estimate as an independent weighing would conceal a dependency. Record how the estimate was obtained whenever it is reused. [Randomness at the boundary](Theory/randomness_declarative_boundary/randomness_declarative_boundary.md) asks a related question about a theory that supplies probabilities while an experiment supplies an outcome.

## 7. Deduction

Accept, for the sake of argument, that Earth exerts a Newtonian gravitational force on a block. That claim identifies a source and commits us to a reciprocal force on Earth. If our system includes the block and excludes Earth, the interaction crosses its boundary. Including both changes that conclusion. Supplying only a downward force of 29.4 N can give the same numerical answer while losing the source. We cannot recover Earth by inspecting the number.

[It Is Actually There](Theory/actually_there_prediction_sets/IT_IS_ACTUALLY_THERE.md) asks how something never directly observed can be forced into the account. Read it with [Witness Sheets, §§4–5](Theory/witness_sheets/witness_sheets.md). A dependency can require a quantity to exist even when its value remains unknown. The further proposal is that admitting an object as a kind should carry all the attributes of that kind, including those a particular calculation never reaches. The entries would have to express those obligations.

[Theory Logical Structure](Theory/theory_logical_structure/THEORY_LOGICAL_STRUCTURE_2026-11-05.md) proposes a two-way test for a reconstruction. Freeze the dictionary $D$, the premise $P$ with its arguments and all additional premises. Write $P \vdash_D Q$ for a consequence according to that edition. The goal is a valid trace from $P$ to $Q$ if and only if that consequence holds.

- Can the entries recover the consequences we independently expect?
- Can every step in a proposed trace be defended from those same premises?

A missing entry, a valid argument the evaluator cannot find and an inference requiring extra evidence are three different findings.

**Dictionary identity is a conjecture.** Could a full expansion replace the original statement while preserving everything else one could deduce? Recovering one consequence goes only part of the way.

## 8. Evidence

Deduction asks what else accepting a premise commits us to. Testing a prediction asks which premises the derivation actually **needed**. A reciprocal force on Earth may follow from a gravity claim even when calculating the block's acceleration from supplied forces never requires its value.

[Where does the theory say to look?](Theory/_note_hypothesis_set_paper/hypothesis_set_paper_d4.md), draft 4, §§3–5, proposes a **hypothesis set** for each issued derivation. If theory $T$ together with world commitments $A_1,\ldots,A_n$ entails prediction $p$, then

$$
T \vdash p \lor \neg A_1 \lor \cdots \lor \neg A_n.
$$

The disjuncts give the physical part of the set. They include the prediction and the negation of each needed commitment. Each alternative needs its own test. [Nobody Made a Mistake](Theory/nobody_made_a_mistake/nobody_made_a_mistake_meaningful_substitutions.md) breaks a further possibility into checks on individual substitutions. These concern the execution of the derivation. For instance, a reader who writes `19.6 / 8 → 2.45` claims that the replacement preserves what matters here. Recomputing it tests the step, outside the physical disjunction above.

Under the draft's rule, one alternative holding **acquits** the theory on that trial. Rejecting every alternative **convicts** it at the stated limits. Otherwise the trial remains **open**. Finding a slip can acquit without supplying positive evidence for the theory. The corrected calculation starts a new trial.

[Neptune and Vulcan](Theory/prediction_sets_as_disjunctions/prediction_sets_as_disjunctions_neptune_and_vulcan.md) asks how a missing-body hypothesis can direct a search. One persistent body must account for many observations under the same dynamics. The theory constrains the form of the search. The observed discrepancies help determine where to look. Read draft 4 for the later treatment of what a search can exclude.

[Theories and belief](Theory/theories_and_belief/theories_and_belief.md) asks how evidence from one trial can affect confidence in the generator of future predictions. [The urn model](Theory/how_balls_turn_green_or_red/how_balls_turn_green_or_red_2026-11-01.md) explores the delay while checks are outstanding. How much support a success earns and how to compare rival theories remain separate questions.

## 9. Reconstructing Newton

### Return to the pulley

In the [historical Atwood trace](Theory/vd_trace_level2_v3.md), the evaluator gets stuck on tension. Following the reaction forces outside the two-block system points to the string and pulley. The diagnostic identifies where to ask. For the [ideal model in the later synthesis](inbox/NEWTON_ENTRY_STRUCTURE_SYNTHESIS_2026-11-08.md), the reader supplies a taut, inextensible string of negligible mass, a fixed support and negligible pulley friction and inertia. Those assumptions license equal tension magnitudes and the coupling of the accelerations.

With the lighter block rising, the heavier descending and $T_s$ the shared tension in newtons, the equations in SI units are

$$
3a = T_s - 29.4, \qquad 5a = 49.0 - T_s.
$$

Adding gives $8a = 19.6$ and hence $a = 2.45$ m/s². Now compare three documents in order.

1. [Hypothesis sets from traces](Theory/hypothesis_sets_from_traces/hypothesis_sets_from_traces_2026-11-05.md) proposes sorting entry applications, supplied premises and substitutions. It also explains how including an irrelevant false premise could wrongly acquit a theory.
2. [The hand-written set](Theory/atwood_hypothesis_set_by_hand/atwood_hypothesis_set_by_hand_2026-11-07.md) fixes a 1.5% tolerance, divides it between prediction and measurement, and specifies how a timed drop would yield an observed acceleration.
3. [The comparison with v3](Theory/atwood_set_comparison_v3_trace/atwood_set_comparison_v3_trace_2026-11-08.md) finds that the old trace omitted pulley inertia and the measurement procedure, while recording information unnecessary for this particular prediction. The author had already seen summaries of the trace, so the comparison was only partly blind.

**Open problem.** Can we generate the needed commitments and their tests before observing the result? A record of every step gives candidates. Establishing necessity, tracking the measurement procedure and keeping all approximations within one error budget take further work.

### Further tests of the reconstruction

- **Which block?** [Trackability and lumping](Newton-analysis/_dscn_particle_and_mass_origins/tracks_to_particles/vd_trackability_scene_to_particles_d4.md) starts with a scene and tracks. Under what tolerance can several tracks represent one body? This matters when a mass measured yesterday is assigned to the block released today.
- **What mass?** [The mass problem](Newton-analysis/_note_why_mass_estimation/mass_estimation_introduction_candidate_2026-09-06.md) distinguishes exact recovery from estimation. Exact zero force and zero acceleration admit every positive mass. With measured vectors, [reconciling the channels too early](Newton-analysis/_dscn_mass_estimator/why_reconciliation_cannot_be_upstream_of_E10.md) can erase the disagreement that would test the law. The [estimator project](https://github.com/canvalidk/Mass-estimator-testor) investigates the additional choices needed.
- **Which interaction?** Two springs can exert equal forces on one block. Adding the two values requires keeping both interactions distinct. To find where the reactions land we also need the participants of each. The [force account](Newton-analysis/criticism_history/NML3_WARRANTED_FORCE_ACCOUNT_FOUNDATIONAL_EXPLICATION_2026-08-05.md) explains what must accompany a number.
- **What might be missing?** [Finishing a list](inbox/how_the_list_works_contribution_recursion_2026-11-12.md) tells us we added every listed contribution. [Haze](Newton-analysis/_dscn_haze/HAZE_AND_THE_LANGUAGE_OF_APPROXIMATION_2026-09-13.md) represents the combined influence left unnamed in the account. Write $\mathbf F_{\rm net}=\mathbf C_0+\mathbf H$, where $\mathbf C_0$ is the explicit sum. Subtraction gives the haze required for agreement. An independently supplied restriction $\mathbf H\in S$ makes that requirement testable. An empty list gives $\mathbf C_0=0$ and leaves $\mathbf H$ to be constrained.

## Where to check a claim

| Question | Where to look |
| --- | --- |
| Why this idea, and what rule implements it? | [Theory](Theory/) develops arguments. [Core](Core/) states working rules. Check the specific record for corrections and unresolved alternatives. |
| Which text is current? | [The catalogue](catalog.yaml) records draft choices, copies and supersessions. [Organisation](ORGANIZATION.md) explains the difference between improving a draft and correcting a record. |
| What does the evaluator actually do? | [Code](Code/) holds design work. [VDfirst](https://github.com/canvalidk/VDfirst) holds the implementation. Check its branch and commit for a specific capability. |
| What does Newton actually say? | [Newton](Newton/) and [Newton-analysis](Newton-analysis/) preserve the work behind the entries. [VD-Newton](https://github.com/canvalidk/VD-Newton) maintains the live entries. The [November synthesis](inbox/NEWTON_ENTRY_STRUCTURE_SYNTHESIS_2026-11-08.md) explains intended connections and marks gaps. |

**Edition check.** The [Design 3 ledger at ce396cf](https://github.com/canvalidk/VD-Newton/blob/ce396cf61c115efb51408fd08e69090fb2e8c41f/09_design_3/DESIGN_3_ENTRY_STRUCTURE.md) lists the force-sum entries through P-FS4. Its [entry text](https://github.com/canvalidk/VD-Newton/blob/ce396cf61c115efb51408fd08e69090fb2e8c41f/09_design_3/newton_design_3.py) includes the independent restriction on haze. Recursive expansion over individual interactions was still a draft at that snapshot. The older Atwood exercise illustrates the method. Use the actual entries of a named edition to establish what that edition can run.

## A check for a fresh reader

A 2 kg material body in an inertial frame has an empty interaction list. The allowed magnitude of haze is at most 0.02 N. Take the values as exact.

1. What can you predict about its acceleration? Can you infer that it is free?
2. What changes if the observed acceleration magnitude is 0.006 m/s²? What about 0.015 m/s²?
3. For each conclusion, identify what the dictionary supplies, what the scene supplies and what remains unknown. Could either number by itself identify a source?

Compare your reasoning with the [December discussion of null particles and Newton I](https://github.com/canvalidk/VD-Newton/blob/ce396cf61c115efb51408fd08e69090fb2e8c41f/pass%20to%20VD-docs/HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11.md). It revisits the [earlier Newton I correction](Newton/Design%203/vd_design_3_newton_i_correction.md) after haze enters the force account. “Null particle” is a proposal in that discussion.

For a broader reading check, explain how the first-compiler idea connects to the pulley problem. Identify one commitment the trace recovered, one it missed and one claim about the VD that this example leaves open. The [auditability introduction](Theory/Orientational/vd_auditability_intro.md) explains why finding unnamed commitments matters.
