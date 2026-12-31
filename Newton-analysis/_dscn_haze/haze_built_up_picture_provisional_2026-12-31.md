# Haze: the built-up picture (provisional)

**Discussion record · 31 December 2026 · Claude, at Can's request**

> **Provisional. Read this first.**
>
> - Nothing here is ruled. No installed entry is changed, and P-FS1 to P-FS4 stand as they are.
> - This is one picture of haze that holds together today. It was built over one night and one morning, and parts of it replaced each other within hours (§9).
> - The central form (§2) is exact only in simplified one-dimensional systems where the hidden parts respond in proportion to how far they are moved. One nonlinear example has already broken it (§8).
> - Whether anyone has already read haze this way has not been searched.
> - Do not cite this record as the VD's definition of haze.

**Grades.** *[Can]*: he stated it. *[Exact]*: follows by algebra in the stated model. *[Simulated]*: seen in a computer run of a toy system. *[Proposed]*: Claude's reading, not accepted by Can. *[Open]*: not settled.

---

## 0. Short version

1. A list of contributions says how the net force changes. It does not say what the net force is when the list contributes nothing. Haze is that missing piece. *[Proposed]*
2. Haze is an input, like a starting position or a starting velocity. **It is the starting condition of everything the account leaves off its list.** *[Proposed, from Can's "haze is an input"]*
3. In the simplest systems it can be written down: the force the hidden parts would exert if the object were held still where it started, minus what the law says there. *[Exact in linear systems]*
4. In one run it is one definite force history. Statistics enter only when we ask what carries over to another run. *[Exact in linear systems; the first half is also Can's]*
5. It is zero only if every hidden part that touches the object starts relaxed and at rest. *[Exact in linear systems]*

---

## 1. What we started from

Force-Sum says

$$
\mathbf F_{\mathrm{net}}=\mathbf H+\mathbf C_0 .
$$

$\mathbf C_0$ is the sum of the listed forces. $\mathbf H$ is haze. Four of Can's statements fix what the picture has to respect. *[Can]*

| Statement, as typed | What it rules out |
|---|---|
| "haze isnt a set its ultimately replaceable by a force vector" | Treating haze as a set or a tolerance band |
| "haze is an input to existing newtonian mechanics. In other words it can't be deduced from already existing info." | Computing haze from the listed objects, or adding a haze term per spring |
| "ultimately haze, in at least any given possible inputs and conditions is by definition not a contribution" (11 December) | Any step that turns part of haze into a contribution |
| "think upgrading metal to spring" | Blaming haze on having a centre of mass. The cost comes when a material becomes an acting object. |

He also asked to drop $\mathbf H\in S$ unless it is needed, and to keep open that haze has several forms.

---

## 2. What haze is

### The idea

To predict a thrown ball, Newton needs its starting position and velocity. No law supplies them. They come from the scene.

A block on a spring needs more than that. The spring is made of something, and that something has its own starting positions and velocities. The account does not list them. They still push on the block. Haze is their effect.

| Needed as an input | For what | Supplied by a law? |
|---|---|---|
| Starting position and velocity | The object | No |
| Mass | The object | No |
| **Haze** | **Everything not on the list** | **No** |

This is why haze cannot be deduced from the account. The account does not mention the things it depends on. *[Proposed]*

### The form

Take a block at position $x$, attached to hidden parts that respond linearly. Split the hidden motion into modes with frequencies $\omega_j$, couplings $\gamma_j$ and unit mass. The true force on the block is then exactly

$$
F(t)=\underbrace{-k\,x(t)}_{\text{law}}
\;\underbrace{-\int_0^t K(t-s)\,v(s)\,ds}_{\text{friction with memory}}
\;+\;\underbrace{H(t)}_{\text{haze}},
$$

$$
H(t)=\sum_j\gamma_j\left[\left(q_j(0)-\frac{\gamma_j}{\omega_j^2}x(0)\right)\cos\omega_j t+\frac{p_j(0)}{\omega_j}\sin\omega_j t\right].
$$

*[Exact in this model]* Three things can be read off.

- **What it depends on.** The starting state of the hidden parts, where the object was at the start, and the time since. These are the $x_1,x_2,x_3,\dots$ in Can's $H(x_1,x_2,x_3,\dots)$.
- **What it does not depend on.** Anything the object does afterwards.
- **What it is physically.** The same expression is the force the hidden parts would exert on an object *held still at its starting place*, minus the law's force there.

The first two terms are the spring's true response, and they belong to the contribution. Can expected this: "you need to consider thhe true response function of the spring and then you still get a remainder haze". *[Can]*

> **Disclaimer.** The split is standard statistical mechanics (Mori, Zwanzig; worked for this model in [Chakraborty 2026](https://doi.org/10.48550/arXiv.2611.26394), section II.A, not read in full). Reading $H$ as Force-Sum's haze, and as an input of the same kind as a starting position, is the proposal. The installed entries also have no force law that depends on past motion, so where the memory term would live is *[Open]*.

---

## 3. What to do when the input lands

1. Fix the object, the list, the frame, and the moment the account opens.
2. Add haze once to $\mathbf C_0$. P-FS1 already says this.
3. Carry on as usual. Every prediction becomes a function of haze, and the textbook prediction is that function at $\mathbf H=\mathbf 0$.

What a motion experiment sees is haze added up over a window of length $\tau$. That is an impulse,

$$
\mathbf J=\Delta\mathbf p-\int_0^\tau\mathbf C_0\,dt ,
$$

the interval form of P-FS3 given in the 11 December thermal-recoil record.

A different opening moment is a different account, with its own haze. Nothing is converted when the account is reopened. *[Proposed]*

---

## 4. What to put in it

**By stipulation.** A classroom problem sets $\mathbf H=\mathbf 0$. "Neglect air resistance" is a statement about an input.

**By reading.** Hold the object still where it starts and read the force on it beyond the law. Or release it with the listed interactions contributing nothing and read $m\mathbf a$. The second is a null run, and haze is its zero reading, like the tare on a scale. *[Proposed]*

A reading from one run is a value for that run. What it says about the next run depends on how long the hidden parts remember. *[Exact in linear systems]*

| The hidden parts… | Haze looks like… | Over a longer window its impulse… |
|---|---|---|
| change more slowly than the window | a steady force $H_0$ | grows in proportion to $\tau$ |
| forget quickly, and their motion leaks away | a wander with rate $q$ | spreads as $\sqrt{q\tau}$ |
| cannot leak away (a lossless spring bolted to a wall) | a bounded rattle | stops spreading |
| keep something that changes the law itself | not haze (§6) | |

This is the piecewise structure Can asked to keep open. A tilted bench or a draft is the first row. Thermal jitter is the second.

When the hidden parts start in thermal equilibrium, one formula covers the first three rows:

$$
\operatorname{Var}J(\tau)=2k_BT\int_0^\tau(\tau-s)\,K(s)\,ds .
$$

If $K$ barely changes over the window this grows as $\tau^2$. If $K$ dies quickly it becomes $2Rk_BT\,\tau$, where $R=\int_0^\infty K\,ds$ is the ordinary drag, so $q=2Rk_BT$.

> **Disclaimer.** The formula assumes thermal equilibrium. A tilted bench is not a thermal fluctuation, so the formula does not give its size. Only the pattern carries over: slow sources look steady. Nothing here says when a setting has stayed the same between two runs, and every carry-over assumes that it has.

---

## 5. Why it should not be zero

Three arguments, in the order Claude would lead with them, then one about where haze comes from. All are *[Proposed]* as arguments for haze in Newton.

**The past is still in the spring.** Start with a cold, relaxed spring and throw the block. Haze is exactly zero. Now open the account a little later, in the same run. Haze is there, because the block's own earlier motion is still ringing in the spring, and an account that starts now cannot list it. This needs no temperature and no randomness. *[Exact; also simulated]*

**One starting state in all of them.** In the linear model $H(t)=0$ for all $t$ only if every hidden mode starts exactly relaxed and exactly at rest. Setting haze to zero is a claim about every hidden part. *[Exact]*

**What takes also gives.** Any channel through which an object loses motion to hidden parts is one through which warm hidden parts return some. In equilibrium the two are tied by $q=2Rk_BT$ ([Callen and Welton 1951](https://doi.org/10.1103/PhysRev.83.34), not read in full).

**The second upgrade is the one that costs.** A two-atom body on its own has zero haze however much it vibrates, because internal forces cancel in pairs. The same holds in a uniform field or one that varies linearly, if the force on each atom is proportional to its mass. Haze appears when something outside acts on the body through a law that is not the whole story. This supports Can's correction about metal and spring. *[Exact; also simulated]*

> **Disclaimer.** None of this shows that haze is large. For a 2 kg block on a 1 Hz spring at 20 °C, with an assumed quality factor of 100 and an assumed steady (viscous) loss, the thermal part averaged over one second is about $3\times10^{-11}$ N. No classroom instrument would see it. The arguments also say nothing about how big an unlisted draft or tilt is. And if the spring leaks and the object has rested long enough, the first argument fades: the past is forgotten.

---

## 6. What haze cannot hold

- **Anything that appears only with a contribution.** If the leftover grows when a listed force is varied, and it was not in the null reading, it is not haze.
- **Anything that changes the law.** Trap gas behind a piston and let it push a block. In each run the leftover follows the block's position, because the gas keeps its hidden energy and that energy sets the strength of the push. That energy belongs in the law as an input. *[Simulated; the rule is Proposed]*

The working rule is: **what the hidden parts keep, and that changes the law, goes into the law. Haze is what remains.** This is a choice made when the account is set up. It is not an operation that turns haze into a contribution, so it is meant to respect the 11 December ruling. Whether it does is for Can to say. *[Open]*

There is also a blind spot. P-FS2 and P-FS3 are one equation, so along a given direction one can solve for an unknown contribution or for haze, not both. A constraint force found by closure swallows haze unseen. *[Proposed]*

---

## 7. A small example

A 2 kg block sits on a track with a relaxed spring attached. *(Illustrative numbers, not data.)*

1. **Null run.** Nothing is pulled. The block accelerates at $0.010\ \mathrm{m/s^2}$, so $H=0.020$ N.
2. **Test run.** The spring pulls with 5 N. Force-Sum predicts $5.020/2=2.51\ \mathrm{m/s^2}$. The textbook says 2.50.
3. **Suppose we see 2.60.** The run needs $5.20-5=0.20$ N of haze. We read 0.020 N. The extra came with the spring, so haze cannot explain it. The spring's law is wrong, or something is missing from the list.

Step 3 is the test that keeps haze honest. It assumes the setting did not change between the runs.

---

## 8. The systems behind this

All runs are toy systems in arbitrary "bead units".

| System | Result | Grade |
|---|---|---|
| Two-atom body: alone, in a uniform field, in a linear field | Leftover zero to rounding | Exact |
| The same body in a cubic field | Leftover not zero, and it partly follows position (correlation $-0.74$) | Simulated |
| Block on a 200-bead linear spring, warm start | Moving-block leftover equals the held-block force to 0.0003, typical size 0.9 | Exact; simulated |
| Same hidden start, block thrown the other way | Leftover changes by at most about 0.001 (numerical error) | Exact; simulated |
| Cold relaxed spring, account opened at the start | Leftover zero to 0.0003 | Exact; simulated |
| Same cold run, account opened later | Leftover up to 4.1, typical size 0.8 to 0.95 | Exact; simulated |
| Nonlinear 40-bead spring, block barely moving | Match with the held-block force still 0.93 after 60 time units | Simulated |
| **Nonlinear 40-bead spring, fast release** | **Match falls from 0.99 to 0.12 within 10 time units** | Simulated |
| Trapped gas, face moved slowly outward | Leftover is a fixed fraction of the law within each run. The fraction varies between runs by 0.32 for 20 particles and 0.07 for 400. | Simulated |

"Match" is the correlation across runs between the two forces at the same moment.

The nonlinear row is the clearest limit on §2. Once the block moves far, the held-still force is no longer the haze of the moving block. What replaces the form there is *[Open]*.

Holding the object still is a known device in the theory of Brownian motion. For a heavy particle in a gas of non-interacting particles, the statistics of the leftover approach those of the force on a fixed particle ([Kim and Karniadakis 2013](https://doi.org/10.1103/PhysRevE.87.032129), read through an automatic summary).

---

## 9. What was dropped on the way

Kept here so that nobody rebuilds it by accident.

| Earlier version | What happened to it |
|---|---|
| Haze is a member of a set $S$ | Not needed for this picture. A set can still be worked out when someone needs a guarantee. P-FS4 is untouched. |
| Haze is a constant tare | Only right when the hidden parts are slower than the window |
| Haze is two numbers, $H_0$ and $q$ | They are two limits of one thing (§4), and $q$ is not always a fixed number |
| Haze follows nothing the account tracks | Too strong. The trapped gas breaks it. Replaced by the rule in §6. |
| Haze must be argued from temperature | No longer needed. Can had said this direction "seems a bit odd". |

One earlier description has not been reconciled. The 11 September brief calls haze a zero vector with uncertainty based on $\epsilon$. In this picture the spread comes from the hidden parts and the window, and $\epsilon$ only decides whether it matters. That changes his wording, so it needs his ruling. *[Open]*

---

## 10. Open, and what would break the picture

1. **Nonlinear springs.** Find the form that survives when the object moves far, or show that only statistics survive.
2. **Persistence.** Every carry-over from a null run assumes the setting stayed the same. A record can test this and cannot prove it. The mass-estimator work forbids borrowing between readings, and that tension is unresolved.
3. **The frame.** A steady haze proportional to mass looks exactly like a non-inertial frame. If no object is ever free, it is unclear how the frame is fixed.
4. **Forces that cannot be switched off.** Gravity and constraint forces have no null run. How haze is read beside them is not worked out.
5. **The memory term.** The form needs a force law that remembers. The entries have none.
6. **Light.** A warm body alone still recoils from what it emits. Radiation is a hidden part outside the material-object entries, and the toy systems do not include it.
7. **Three dimensions, rotation, real materials.** Not touched.
8. **Novelty.** The prior-art search of this date covered the earlier claim (a remainder term with an allowance). It did not cover "haze is the starting condition of the unlisted".

---

## 11. Provenance

- **[Can]** Force-Sum with haze; haze as an input; haze as a vector; haze never a contribution; the second upgrade; the true response function; the leftover idea; the instruction to try simple systems and to keep this record provisional.
- **[Claude]** The starting-condition reading, the held-still form as haze, the rule in §6, the example, the runs and the grades.
- **Records used, all in this folder:** `NML3_HAZE_AND_THE_LOGIC_OF_NEWTONIAN_FORCE_ACCOUNTS_2026-09-10`, `MFP1_DETECTION_WITH_HAZE_INVESTIGATION_BRIEF_2026-09-11`, `HAZE_APPROXIMATE_CAR_PREDICTIONS_AND_CORE_NM_2026-09-12`, `HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11`, `HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11`, `haze_cost_of_macroscopic_objects_and_stat_mech_2026-12-26`, `haze_projection_and_thermodynamics_idea_dump_2026-12-26`, `haze_remainder_prior_art_search_2026-12-31`.
- **Entries:** VD-Newton Design 3 at `ce396cf`.

**To repeat the runs.** Beads have mass 1 and bonds stiffness 1. *Linear spring:* 200 beads, block mass 50, far end fixed, solved by normal modes with $\omega_j=2\sin(\theta_j/2)$, $\gamma_j=\sqrt{2/201}\,\sin\theta_j$, $\theta_j=\pi j/201$; the warm start has $k_BT=1$ with the block at 3 moving at 2, or at $-6$ for the reversed throw; the cold run starts relaxed with the block thrown at 2 and the account opened at 0, 100 and 300. *Nonlinear spring:* 40 beads, bond force $r-0.8r^2+0.8r^3$, $k_BT=0.1$, 800 runs, block released at 0.05 or 0.5; the law is a cubic fit to held-block forces at five places and the memory is read from held-block fluctuations at 0. *Gas:* non-interacting particles of mass 1 between a wall and a face moved from 10 to 20 at speed 0.01. The code is not filed.
