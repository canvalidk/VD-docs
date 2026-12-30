# Overlapping Models and Acting-Object Activation Conditions

## Pre-Path Predictivity, the Fourier-Gears Trap, and Candidate Responses to Non-Unique Models

**Status:** exploratory working record. Written to `inbox/` at Can's request on 26 December 2026 (Gemini session). Acts as an addendum to `inbox/model_as_whnf_trace_2026-12-25.md`. Can explicitly noted this problem is newly articulated and **undecided**: *"I haven't decided yet. I just recently got enough language to state the problem neatly enough to start playing. There are a lot of similar ideas to distinguish between."*
**Not sorted.** Placement is the sorter's call; the subject spans `Theory/` (alongside `inbox/model_as_whnf_trace_2026-12-25.md`) and `Newton-analysis/_dscn_acting_object_primitives/`.

**Attribution.** The Fourier-gears argument, the pre-path identifiability requirement on acting-object activation conditions, the overlapping-conditions conflict, the wheel and atom-in-a-well examples, and the strict-ontology/approximation posture (Candidate 3) are **[Can]** (direct quotes preserved where stated). The structural unpacking, the additive-vs.-alternative overlap split, the critical-pair framing, and the pressure tests on each candidate solution are **[Gemini]**. Nothing here is ruled.

**Repo state referenced:** `canvalidk/VD-docs@7585e5b` plus local sibling `inbox/model_as_whnf_trace_2026-12-25.md`:
- `inbox/model_as_whnf_trace_2026-12-25.md`
- `Newton/Design 3/vd_acting_object_architecture_consolidation.md`
- `Newton-analysis/_dscn_acting_object_primitives/hookean_response_type_chain_d1.md`
- `inbox/how_the_list_works_contribution_recursion_2026-11-12.md`
- `Theory/prediction_sets_as_disjunctions/prediction_sets_as_disjunctions_neptune_and_vulcan.md`
- `Theory/_note_hypothesis_set_paper/hypothesis_set_paper_d4.md`

---

## 0. Summary

1. **The Fourier-gears trap and pre-path predictivity (§1).** Mathematically, any trajectory can be duplicated by a Fourier system of mechanical gears and springs. **[Can]** noted that this is not naively compatible with Newtonian mechanics because every acting object carries **activation conditions** that must be identifiable *before* the object's path is determined — enforcing that Newton predicts the future rather than retrofitting causes to a known trajectory.
2. **The overlapping-models problem (§2).** Even after retrofitted models are excluded, model uniqueness does not follow automatically unless acting-object activation conditions are mutually exclusive. This is not an edge case: almost every everyday mechanical support or connector sits inside an overlap (a compressing wheel/tire; an atom in a solid; and most starkly, an ordinary **tabletop** modeled as a rigid contact surface, a stretchable/bending surface, or a compressible surface — crossing straight across constraint vs. producer acting objects). This introduces a sharp distinction between **additive superposition** (add both in one trace) and **alternative/multi-scale overlap** (choose one per trace; never double-count).
3. **Three candidate postures seen so far (§3, undecided):**
   - **Candidate 1 (Strict Partition):** engineer mutually exclusive activation conditions.
   - **Candidate 2 (Genuine Overlap + Agreement Discipline):** allow overlapping conditions as multi-scale pluralism, guarded by a no-double-counting rule and critical-pair agreement within tolerance/haze.
   - **Candidate 3 (Strict Ontology + User Approximation, `[Can]`):** Newton only sanctions the real mechanism (e.g., rubber + air pressure); calling the wheel a spring is a user-side approximation rather than a second licensed acting object.

---

## 1. Stage 1: Why Fourier Gears Fail — Pre-Path Activation Conditions

### 1.1 The mathematical vacuity threat [Can]

> *"Look, for the mechanics of a newtonian system, there can be a variety of acceptable acting objects that explain the same system. This is most obvious with springs and fourier analysis. Every system can be duplicated with a fourier system of mechanical gears and springs moving the objects in the right way."*

If Newtonian mechanics required only that *some* collection of acting objects sums to $m\ddot{r}(t)$, the theory would be empirically vacuous: any smooth trajectory has a Fourier decomposition, and any Fourier sum can be synthesized mechanically by gears and springs.

### 1.2 How activation conditions enforce predictivity [Can]

> *"This actually isn't naively compatible with Newtonian mechanics because every acting object has acting object conditions. (conditions when an object applies its action force.) This enforces the requirement that for Newton to be correct, it needs to predict the future. The real acting objects need to be identifiable before the path of the object is determined. To figure out the fourier gears don't fulfill this condition and therefore would be inconsistent with Newton."*

### 1.3 Sharpening the exclusion [Gemini]

Retrofitted Fourier gears violate acting-object activation conditions in two distinct ways:
1. **No independent scene witness:** on a real scene (e.g., a planet or pendulum), no physical gears or springs are present to satisfy the activation conditions; positing unseen gears fails empirical search/witness tests (the same structure as Vulcan in `prediction_sets_as_disjunctions_neptune_and_vulcan.md`).
2. **Epistemic / temporal circularity:** determining which Fourier gears and spring constants reproduce $r(t)$ requires *already knowing* $r(t)$. The acting objects are not identifiable prior to solving the motion, mirroring the E10 circularity ban (reading causes off the trajectory they are supposed to predict).

*Edge case:* if an engineer physically builds a real Fourier gear-and-spring contraption and attaches it to a block beforehand, its activation conditions *are* satisfied pre-path on the scene, and Newton legitimately predicts the resulting path from those gears. What activation conditions bar is **trajectory-derived / post-hoc** acting objects.

---

## 2. Stage 2: The Overlapping-Models Problem

### 2.1 Non-uniqueness from overlapping conditions [Can]

Even once post-hoc Fourier gears are excluded, a real conflict remains:

> *"However, there is still a conflict. For there to never be different models describing the same thing, the acting object conditions need to be designed perfectly to be mutually exclusive. For example, a wheel. The spring of a wheel can be the pressure in the wheel and the rubber, or it is a series of springs until the limit of proportionality. Or for example, is this an atom in a well, or a mass on a spring lattice? These alternative modellings occur when the acting object conditions overlap."*

**[Can]** immediately sharpened how pervasive the problem is:

> *"Oh before we move on, we undersold the overlapping models problem. Consider modelling a tabletop as contact surface, vs stretchable surface vs a compressible surface etc."*

### 2.2 Why the tabletop example escalates the problem [Gemini]

The wheel and crystal examples can make overlapping models look like a narrow multi-scale edge case. The **tabletop** shows it sits at the center of ordinary Newtonian mechanics:

- **Ubiquity:** Almost every everyday mechanical support or connector carries a stack of overlapping descriptions — a tabletop (rigid contact surface vs. stretchable/bending plate vs. compressible elastic foundation), a string (inextensible constraint vs. Hookean spring vs. massive continuum), a wall (fixed support vs. recoiling/elastic body).
- **Crosses constraint vs. producer acting objects:** In `vd_acting_object_architecture_consolidation.md`, a rigid contact surface is a **constraint** acting object (`F = C`, solved sideways from no-penetration), whereas a stretchable or compressible surface is a **producer** acting object (force computed inwardly from stiffness and deflection). The same tabletop sits under both genres, and which description works depends on the precision and question (equilibrium normal force vs. sag under a heavy load vs. local indentation/bounce).
- **Co-occurring mechanisms:** A real table simultaneously bends (stretchable/flexural) *and* indents locally (compressible), while behaving like a rigid contact surface within coarse tolerances — so there is no single obvious "one true acting object" sitting underneath.

### 2.3 Connection to "Model ≈ Trace" [Gemini]

In `inbox/model_as_whnf_trace_2026-12-25.md`, the "not 1 to 1" gap looked primarily at **many traces of one model** (different queries, evaluation orders, or arithmetic steps over the same WHNF record graph). Overlapping activation conditions expose the mirror phenomenon: **one scene + one dictionary $D$ admitting genuinely different models** — distinct WHNF acting-object graphs, different wall inputs, and different hypothesis sets (e.g., tire-as-spring fails past the limit of proportionality or on a puncture, whereas air-pressure + rubber carries more inputs and a wider domain).

### 2.4 Immediate structural hazard: superposition vs. double-counting [Gemini]

`Newton/Design 3/vd_acting_object_architecture_consolidation.md` relies on minimal instantiation so that multiple acting-object instances can coexist on one particle's `mechanical-composition` without interference — for example, a charged spring receiving both a `Spring` instance and an `Electrostatic` instance whose forces **add** in the force sum.

Overlapping activation conditions split into two fundamentally different cases:

| Overlap kind | Example | Legal handling |
|---|---|---|
| **Additive / superposable overlap** | Charged spring (`Spring` + `Electrostatic`), or gravity + spring on one block | Independent mechanisms: **both** enter the *same* trace's `interaction-set` and their forces add. |
| **Alternative / multi-scale overlap** | Tire as `AirPressure + Rubber` vs. tire as `HookeanSpring` (within proportional limit); atom in a fixed well vs. mass on a spring lattice | Rival/multi-grain descriptions of the *same* mechanism: choose **one** per trace (producing two alternative models); **never** put both in the same `interaction-set`, or the force is double-counted. |

Any solution to the overlapping-models problem must keep these two cases cleanly apart.

---

## 3. Candidate Solutions Seen So Far (Undecided)

Three broad postures surfaced in this session. None is adopted yet.

### Candidate 1: Mutually Exclusive Activation Conditions (Strict Partition)

- **Idea:** Design the dictionary's acting-object activation conditions so that no two non-superposable acting-object types can simultaneously activate on the same physical mechanism.
- **What it buys [Gemini]:**
  - Restores uniqueness of the acting-object decomposition per scene.
  - Eliminates the risk of alternative-overlap double-counting at the entry level.
- **Pressure tests [Gemini]:**
  - Appears to outlaw multi-scale / coarse-grained modeling inside one dictionary (e.g., forbidding a macroscopic Hookean spring model of a tire whenever a finer air-pressure + rubber entry also exists).
  - Unclear whether a clean, globally mutually exclusive partition of physical mechanisms can even be written down in advance without freezing out new decompositions.

### Candidate 2: Genuine Overlap with Critical-Pair Agreement and No-Double-Counting (Multi-Model Pluralism) [Gemini]

- **Idea:** Accept overlapping activation conditions as a *feature* rather than a defect — explaining why one Newtonian dictionary licenses multiple valid models (traces) of the same scene at different levels of detail and cost.
- **Disciplines required:**
  1. **No-double-counting rule:** distinguish additive superposition from alternative/multi-scale cuts so rival descriptions of the same mechanism yield separate traces rather than summed entries in one `interaction-set`.
  2. **Critical-pair consistency:** analogously to critical pairs in rewriting systems, whenever two alternative acting-object models *both* have their activation conditions satisfied on a scene, their predictions must agree within their combined haze/tolerances.
     - *Diagnostic payoff:* Can's second example — **atom in a fixed potential well** (Einstein) vs. **mass on a coupled spring lattice** (Debye) — *does* diverge on collective modes / low-temperature behavior. Under critical-pair consistency, that divergence diagnoses an undeclared activation/idealization condition (the fixed well silently assumes neighbors do not recoil), showing their true activation conditions do not actually overlap in that regime.
  3. **Distinct hypothesis sets:** each valid model produces its own hypothesis set, making the tradeoff between cheaper narrower models (spring up to proportional limit) and heavier wider models (air pressure + rubber) explicit.
- **What it buys:** Fits real multi-scale physics and `hookean_response_type_chain_d1.md` (interface-reduced Hookean objects) naturally.
- **Pressure tests:** Requires a formal or auditable criterion distinguishing *independent additive mechanisms* from *alternative descriptions of one mechanism* — which the current architecture does not yet supply.

### Candidate 3: Strict Ontology + User-Side Approximation [Can]

- **Idea [Can]:**
  > *"Seems like its also entirely possible to simply say, well... its really a wheel and you are approximating it. So Newton doesn't sanction the spring, its an approximation of it."*
- **Reading [Gemini]:** Under this posture, Newton's acting-object conditions do not genuinely overlap on the tire at all. Only the real underlying mechanism (rubber + air pressure) is sanctioned by the dictionary's acting-object entries. Treating the wheel as a series of springs up to the limit of proportionality is a **user-side approximation** (handled via tolerance/haze or an approximate substitution, not by admitting a second licensed `Spring` acting object).
- **What it buys [Gemini]:**
  - Aligns tightly with Can's rule from `inbox/model_as_whnf_trace_2026-12-25.md`: *"Newton doesn't make idealizations. the user does."*
  - Keeps WHNF acting-object admission strictly tied to real mechanisms ("actually there") without blurring real posits and effective surrogates.
  - Avoids having to declare a tire "literally a spring" inside the dictionary's ontology.
- **Pressure tests [Gemini]:**
  - **The tabletop test (rigid constraints vanish):** No real tabletop is mathematically rigid — every real table bends and compresses microscopically under load. Under strict Candidate 3, a rigid contact-surface normal force (`F = C`) would *never* be genuinely sanctioned by Newton on any real table, collapsing ordinary textbook normal forces into approximations. Worse, a real tabletop bends (stretchable) *and* indents locally (compressible) at the same time, so even dropping rigid contact does not leave one uniquely "real" acting object.
  - **The bottoming-out regress:** If the wheel is not "really" a Hookean spring because it is "really" rubber elasticity + air pressure, is rubber + air pressure "really" rubber + air pressure, or is *that* itself a macroscopic approximation of molecules, atoms, and electromagnetic interactions? Candidate 3 needs an account of where "really sanctioned by Newton" bottoms out (and how interface-reduced Hookean objects in `hookean_response_type_chain_d1.md` relate to "real" springs such as a coiled steel wire).
  - **Same-level alternatives:** It also needs to check cases where neither model is obviously "more real" than the other at the Newtonian level (e.g., competing constitutive decompositions at the same scale).

---

## 4. Open Questions for Future Development

1. **Where do the unwritten acting-object entries land?** As Can noted, the relevant acting-object entries are not written yet; writing out concrete activation conditions for at least two potentially overlapping acting objects (e.g., an interface-reduced Hookean spring vs. a gas-pressure/elasticity account) will test Candidates 1–3 directly.
2. **How does the architecture prevent double-counting** without banning legitimate superposition (charged spring, gravity + spring)?
3. **Under Candidate 3, where does "really is" bottom out** inside a Newtonian dictionary — and does a coiled metal spring count as "really a spring" or also an approximation of atomic lattice bonds?
4. **How do overlapping acting-object models interact with `haze`?** If Candidate 3 treats spring-modeling of a wheel as an approximation, does the discrepancy between the wheel and the spring live inside the user's haze allowance, or as a separate approximation substitution?
5. **Can pre-path identifiability be stated cleanly inside VD?** That is, how does the trace/witness-sheet architecture enforce that an acting object's activation conditions and parameters were established independently of the trajectory being predicted (generalizing the E10 anti-circularity separation to arbitrary acting objects)?
