# Haze as the Ontological Cost of Macroscopic Objects

## Why Accepting a Table as Real Is Bizarre, the Newton–Thermodynamics Boundary, and the Mori–Zwanzig / BBR Floor

**Status:** exploratory working record. Written to `inbox/` at Can's request on 26 December 2026 (Gemini session). Continues the three-part series started in `inbox/model_as_whnf_trace_2026-12-25.md` and `inbox/overlapping_models_and_acting_object_conditions_2026-12-26.md`. Introduces a framing to be developed further; nothing here changes installed entries or settles haze's final mathematical type.
**Not sorted.** Placement is the sorter's call; the subject bridges `Theory/` (`witness_sheets/`, `randomness_declarative_boundary/`, `model_as_whnf_trace`) and `Newton-analysis/_dscn_haze/` + `Newton-analysis/_dscn_lumping_consequences/`.

**Attribution.** The core thesis — that Newton's ontological parity puts tables on the same shelf as particles and fields, that upgrading `wood` to `table` is a kind of "cheating" (accepting an approximation) that carries an ontological cost, that haze and lumping tolerance jointly mark the exact line between Thermodynamics and Newton, and that statistical mechanics / BBR recoil makes haze's necessity natural — is **[Can]** (verbatim quotes preserved where stated). The Mori–Zwanzig and Fluctuation–Dissipation elaboration, the two-layer scope split inside haze, and the open pressure tests are **[Gemini]**. Nothing here is ruled beyond Can's stated framing.

**Repo states referenced:**
- `canvalidk/VD-docs@7585e5b` plus local siblings `inbox/model_as_whnf_trace_2026-12-25.md` and `inbox/overlapping_models_and_acting_object_conditions_2026-12-26.md`:
  - `Newton-analysis/_dscn_lumping_consequences/lumping_horizon_and_thermodynamic_boundary.md`
  - `Newton-analysis/_dscn_haze/HAZE_AND_THE_LANGUAGE_OF_APPROXIMATION_2026-09-13.md`
  - `Newton-analysis/_dscn_haze/route_to_haze_regress_and_expansion_direction_2026-11-11.md`
  - `inbox/HAZE_FLUID_PARTICLES_AND_INVESTIGATION_DIRECTION_2026-09-12.md`
  - `Theory/randomness_declarative_boundary/randomness_declarative_boundary.md`
  - `inbox/whnf_records_and_actually_there_2026-12-20.md`
- `canvalidk/VD-Newton@ce396cf` (`pass to VD-docs/`, staged and not yet transferred to `VD-docs`):
  - `HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11.md`
  - `HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11.md`

**Literature note.** The blackbody-radiation (BBR) thermal-recoil results — Einstein (1916/1917), Chang et al. (2009), Hackermüller et al. (2004), Schäfer, Stickler & Hornberger (2024), and Nimmrichter et al. (2025) — are cited through `VD-Newton/pass to VD-docs/HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11.md` (no PDF of those papers is currently downloaded locally in `VD-Newton` or `VD-docs`). References to the Mori–Zwanzig projection-operator formalism (Zwanzig 1961; Mori 1965) and the Fluctuation–Dissipation Theorem are drawn from standard statistical-mechanics background and were **not** primary-text checked in this session; verify exact primary citations and technical conditions before any outward publication.

---

## 0. Summary

1. **Why a table's reality in Newton is bizarre (§1).** Inside Newtonian mechanics, there is no built-in way to distinguish the "existence" granted to a table (`mechanical-composition` of contact surfaces in a shape) from the "existence" granted to a particle or a gravitational field. Upgrading a messy, non-fundamental material (`wood`) onto the same ontological shelf as fundamental particles and fields is a kind of "cheating" — inherently accepting the approximation that `wood` is fully explained by `table`.
2. **Haze (and lumping tolerance) as the cost of the upgrade (§2).** You do not get that ontological promotion for free. The suppressed microscopic reality of the material surfaces at two linked seams between Newton and Thermodynamics: **lumping tolerance** (kinematics / object-making) and **haze** (dynamics / force-accounting). Accepting that tables, springs, and gears exist physically carries the corollary that things are also randomly, "inexplicably" jittery.
3. **The statistical-mechanics route: $\eta(t)$ + BBR (§3).** Starting from statistical mechanics makes haze's necessity straightforward and natural: Mori–Zwanzig projection of microscopic dynamics onto macroscopic objects mathematically manufactures an orthogonal fluctuating force $\eta(t)$, Fluctuation–Dissipation locks its variance to $k_B T$ for any real dissipative/radiating body at $T > 0$, and **BBR thermal recoil** (Einstein 1916/1917; Chang et al. 2009) closes even the perfect-vacuum / classical-determinism escape because thermal photons are massless (outside Newton II's `MaterialObject` domain) and spontaneously emitted.
4. **Scope caveat (§4).** $\eta(t)$ + BBR cleanly explains the **irreducible floor** of haze — why haze can never universally collapse to exact zero for real macroscopic matter — while coarse-tolerance Newtonian accounts also let haze absorb unnamed keyable macroscopic forces (drafts, building gravity, undetected Neptune) below tolerance $\epsilon$.

---

## 1. Why Accepting a Table as Real in Newton Is Bizarre

### 1.1 Can's argument: ontological parity and the "cheat" [Can]

> *"Right. so the first thing to establish is the physical reality of a table is actually quite bizzare in the first place. See, there is no way to distinguish the 'existence' given to a gravitational field vs the 'existence' of a table. Any principle that seperates these will need further rules and commitments and expecting it to be present without making those rules explicit would be dishonest. To clarify in NM, a table is what we call a mechanical composition which involves contact surfaces in a particular shape. And the existence of that table object in the scene is determined by the trace/model. Which means a table exists, just like particles exist. That hopefully starts you to get to see that it isn't unreasonable to expect that enabling the ontological existence of a table should cost us something."*

> *"What I mean is that, Newton as a theory is putting tables, particles, fields on the same level of existence. And you can imagine that a 'table' isn't as fundemental as particles or fields. So you can imagine that upgrading tables to that same level costs something. You are inherently 'accepting an approximation'. Which is that 'wood' is fully explained by 'table'. Do you see that this seems like a cheating somehow?"*

### 1.2 Why this reframes haze [Gemini]

Ordinary intuition treats a table as an obvious, free pre-theoretical object, and treats a gravitational field or a residual term like `haze` as an abstract theoretical posit. VD reverses that naive hierarchy:

- Inside Newtonian mechanics, `table` is not a brute pre-theoretical given. It is a **mechanical composition** of contact surfaces arranged in a shape, admitted into the scene through the trace/model (`inbox/whnf_records_and_actually_there_2026-12-20.md`, `inbox/model_as_whnf_trace_2026-12-25.md`) on the exact same ontological footing as a `MaterialObject` (particle) or a `Gravity` field.
- Yet physically, a table is made of **wood** — an enormously complex thermal assembly of atoms, fibers, internal vibrations, and coupled electromagnetic modes. It is plainly not fundamental in the way elementary particles or fields might be.
- Promoting `table` (and `spring`, `gear`, `wheel`) up onto the same ontological shelf as fundamental particles and fields is therefore a structural **cheat**: the theory grants first-class citizenship to `table` by swallowing the approximation that `wood` is completely captured by `table`.

Once that promotion is seen for what it is, expecting a free lunch — exact, deterministic, zero-residual closure on macroscopic objects — is what becomes bizarre. Everything in `wood` that was swept under the rug to manufacture `table` has to show up as a cost inside the theory that enabled `table`.

---

## 2. Two Lines Between Newton and Thermodynamics

### 2.1 Can's core statement on haze [Can]

> *"I believe the reality of haze communicates 1 idea. If you want to accept that a table is real physically, you have to accept that some things move randomly. The exact line between Thermodynamics and Newton is what we are really discovering here. The first line we noticed was with lumping tolerance, and now we have haze as well. Haze tells us that, the theory that accepts that tables, springs, gears exist, also says all things are also randomly, 'inexplicably' jittery... something to do with BBR prolly."*

### 2.2 How Line 1 (lumping) and Line 2 (haze) lock together [Gemini]

Putting the August lumping-horizon work next to the December haze and thermal-recoil records gives a two-sided price tag for promoting macroscopic objects into Newtonian mechanics:

1. **Line 1 — The Lumping Horizon (kinematics / object-making)** (`lumping_horizon_and_thermodynamic_boundary.md`):
   - Upgrading `wood` to a single Newtonian body requires its constituent tracks to stay mutually redundant within a working tolerance $\epsilon_x$ over interval $\tau$.
   - Internal thermal motion directly bounds that licence: fluids fail on **interval** ($t_{\max} \sim \epsilon_x^2 / D \propto 1/(k_B T)$), while solids stay confined and fail on **tolerance** ($\langle u^2 \rangle \sim k_B T / (m\omega^2)$).
2. **Line 2 — Haze and Thermal Recoil (dynamics / force-accounting)** (`HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11.md`, `HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11.md`):
   - Even *after* a warm solid is lumped into one body and every explicit mechanical acting object is cleared ($\mathbf C_0 = \mathbf 0$, a **null particle** alone in vacuum), Force-Sum still yields $\mathbf F_{\mathrm{net}} = \mathbf H$, $\mathbf a = \mathbf H / m$.
   - The December BBR recoil calculation shows that **even a warm solid's center of mass wanders unboundedly over time** ($\operatorname{rms}(\delta x) = \sqrt{q\tau^3 / 3}/m \propto \tau^{3/2}$) from its own thermal photon emission. Thus the *interval* horizon catches solids too, not only fluids.

**Implication for the declarative boundary (`randomness_declarative_boundary.md`).** Earlier VD notes contrasted Newtonian mechanics ("unexplained motion ⇒ look for a missing acting object") against quantum mechanics ("random input boundary"). If this framing holds, **the random input boundary already appears inside Newtonian mechanics**, right along its seam with thermodynamics.

---

## 3. Viewing Haze Through Statistical Mechanics: $\eta(t)$ + BBR

**[Can]** noted the strategic clarity of approaching haze from statistical mechanics:

> *"now is it starting to feel natural why haze exists then? It seems like it might be easy to argue why haze 'must' exist when starting from stat mechanics then? That's a useful insight already."*

### 3.1 Mori–Zwanzig projection: the math of the "cheat" [Gemini]

In statistical mechanics, the Mori–Zwanzig formalism captures the exact mathematical cost of upgrading `wood` to `table`. Start from exact, deterministic microscopic Hamiltonian dynamics for all internal atoms and environmental degrees of freedom, and **project** onto a small set of macroscopic variables (such as the center-of-mass position $X$ and momentum $P$ of a table, block, or spring endpoint). The resulting equation of motion is an **exact identity**, not an ad hoc patch:

$$
\dot{P}(t)
=
\underbrace{F_{\mathrm{macro}}(X)}_{\text{resolved macro forces}}
\;-\;
\underbrace{\int_0^t K(t-s)\,P(s)\,ds}_{\text{dissipation / memory kernel}}
\;+\;
\underbrace{\eta(t)}_{\text{orthogonal / "random" force}}.
$$

Three structural features match Can's intuition directly:

1. **The projection itself manufactures $\eta(t)$.** Throwing away the microscopic degrees of freedom of `wood` to treat `table` as a closed first-class object forces an orthogonal remainder $\eta(t)$ into the dynamics.
2. **Macroscopically, $\eta(t)$ appears "inexplicably" random.** Because $\eta(t)$ depends on the discarded microscopic initial conditions of the wood and bath, no macroscopic acting object in the resolved vocabulary explains its fluctuations.
3. **Fluctuation–Dissipation locks $\eta(t) \not\equiv 0$ at $T > 0$.** The memory/dissipation kernel $K$ (friction, drag, emissivity — the couplings real macroscopic objects actually have) is tied to the variance of $\eta(t)$ by $\langle \eta(t)\,\eta(s) \rangle \propto k_B T\,K(t-s)$, the same relation as Einstein's (1916/1917) $\mathbb{E}[\Delta^2]/\tau = 2 R k_B T$. You cannot have real, finite-temperature, dissipative macroscopic objects with identically zero random fluctuations.

### 3.2 Why BBR thermal recoil is even stronger than classical $\eta(t)$ [Gemini]

As recorded in `VD-Newton/pass to VD-docs/HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11.md`:

- **Einstein (1916/1917)** showed that molecules in a thermal radiation bath experience both drag $-Rv$ and fluctuating momentum impulses $\Delta$ with $\mathbb{E}[\Delta^2]/\tau = 2 R k_B T$, remarking that tiny momentum exchanges safely ignored in practice are still required for theoretical consistency.
- **Chang et al. (2009)** showed for a small dielectric sphere in a radiation bath that mean radiative power scales as $V(T_e^5 - T_i^5)$ (cancelling at thermal equilibrium $T_e = T_i$), while the **one-axis momentum-impulse variance rate scales as $V(T_e^6 + T_i^6)$** (adding at equilibrium, and persisting even for a warm solid radiating into cold empty vacuum).

Why this strengthens the classical Mori–Zwanzig argument:
- Against classical Mori–Zwanzig alone (or Brownian gas collisions), a determinist can still reply: *"$\eta(t)$ is only random because you were too lazy to track every atom of the wood and air deterministically."*
- Against **BBR recoil in vacuum**, that escape fails on two independent VD grounds:
  1. **No Newtonian acting-object partner:** thermal photons have zero rest mass, so Newton II's `MaterialObject` entry does not apply to them and Newton III has no paired material participant to place in $\mathbf C_0$.
  2. **Intrinsically random emission:** spontaneous emission timing and direction are genuinely random, not merely unrecorded classical initial conditions.

Thus, even if you strip away every external body and put a warm solid alone in empty vacuum, BBR recoil guarantees an irreducible random momentum floor that cannot be keyed into Newtonian mechanical contributions.

---

## 4. Scope Caution: Two Layers Inside VD's `haze` [Gemini]

Viewing haze through $\eta(t)$ + BBR is compelling, provided we do **not** collapse *everything* VD calls `haze` into thermal noise. In current VD-docs records (`HAZE_AND_THE_LANGUAGE_OF_APPROXIMATION_2026-09-13.md`, `route_to_haze_regress_and_expansion_direction_2026-11-11.md`), `haze` currently spans two distinct layers:

| Layer inside VD's `haze` | What lives here | Explained by $\eta(t)$ + BBR? |
|---|---|---|
| **Coarse-account omissions** | Unnamed macroscopic Newtonian forces left out below the user's tolerance $\epsilon$ (faint drafts, gravity of nearby walls, undetected Neptune) | **No.** These can be directed, persistent, and coherent; at tighter $\epsilon$ they can appear as keyed mechanical acting objects in a finer trace. |
| **Irreducible floor ($\eta(t)$ + BBR)** | Coarse-graining orthogonal noise from upgrading `wood` → `table` plus thermal/BBR photon recoil remaining even at $\mathbf C_0 = \mathbf 0$ in vacuum | **Yes.** Cannot be converted into macroscopic Newtonian acting objects without dissolving `table` back into atoms and massless photons. |

Read carefully, **$\eta(t)$ + BBR explains why haze has a strictly nonzero irreducible floor** (so exact closure $\mathbf H \equiv \mathbf 0$ can never hold universally for real macroscopic matter), rather than claiming that every coarse omitted force in an everyday trace is thermal noise.

---

## 5. Open Questions for Further Development

1. **One `haze` or two?** Should VD keep coarse macroscopic omissions and the irreducible $\eta(t)$ + BBR floor inside one `haze` headword (differentiated only by tolerance/regime), or split them — or refine "true haze" toward the irreducible no-reproducible-structure floor (connecting to `route_to_haze_regress_and_expansion_direction_2026-11-11.md` §6's baseball argument)?
2. **Haze's mathematical type.** The installed entry P-FS4 (`H ∈ S`) is a hard set: it *permits* a wiggle (and permits $\mathbf H = \mathbf 0$), but cannot express randomness, zero mean, or variance scaling ($\propto T_i^6$, $\propto 2 R k_B T$). If haze communicates that real macroscopic objects are randomly jittery, does its type need a stochastic / distributional / no-reproducible-structure layer?
3. **Top-down (stat mech) vs. inside-out (VD-Newton).** Starting from stat mech makes it clean to show why $\eta(t)$ + BBR *must* exist when macroscopic objects are promoted. How much of that necessity can be stated *from inside* VD-Newton without importing statistical mechanics as a hidden premise, versus marking the exact interface where Newton hands off to Thermodynamics?
4. **Dissipative acting objects and FDT.** In Mori–Zwanzig and Einstein (1917), the dissipation kernel ($-Rv$, friction, damping) and the random noise $\eta(t)$ are mathematically coupled at $T > 0$. What does this imply if VD-Newton introduces dissipative acting objects (friction, linear drag, damped springs) alongside `haze`?
5. **Intake of the December 11 VD-Newton records.** `HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11.md` and `HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11.md` are still staged in `VD-Newton/pass to VD-docs/`; moving them into `VD-docs/Newton-analysis/_dscn_haze/` will keep the full chain together in one repo.
