# Haze and momentum conservation

**Discussion record · 31 December 2026 · Claude, at Can's request**

> **Status.** A record of one conversation (31 December, 13:43 to 14:14). Nothing here is ruled and no installed entry changes. Can called it "good progress" and also said "we aren't done yet". Read it as a line of reasoning that stops partway.

> **Correction, 1 January 2027.** Can pointed out that a radiating particle's speed does change, because its glow is even only on average. He is right. The first row of §8 gave a statement about the average as if it were about the particle. The correction is §8a. The main line (§§2 to 7) is unchanged, and §5 gains its cleanest case.

Can's statements are quoted as typed, with the time sent.

**Grades.** *[Can]*: he stated it. *[Agreed]*: one of us proposed it and the other accepted it. *[Claude]*: Claude's step, not objected to and not ruled. *[Retracted]*: said by Claude, then withdrawn. *[Open]*: not settled.

---

## 0. Short version

1. Mechanical closure is a statement about the list. It makes the listed forces cancel. It says nothing about haze, so it does not make the centre of mass move uniformly. *[Can]*
2. With fixed masses, the centre of mass obeys $M\mathbf a_{\mathrm{cm}}=\sum_i\mathbf H_i$. Uniform motion needs mechanical closure and zero total haze. *[Claude, from 1]*
3. Giving light a bespoke momentum does not rescue this. A thing with zero mass cannot enter the centre of mass, so the quantity would no longer be what Newton means by momentum. *[Can]*
4. Direction taken: keep momentum as mass times velocity, and let conservation hold only when total haze is zero. *[Agreed, on Claude's reading of his words; see §4]*
5. This explains why a lone jittering or glowing particle looks paradoxical, and it bounds where such cases can turn up. *[Can; the wording of the bound is Claude's]*
6. There is a proof of uniform motion for a mechanically closed system with zero haze. There is none for a hazed system, and accounting cannot supply one. Widening the system does not prove it. *[Can]*
7. So if a hazed system's uniform motion is ever to hold, it has to be said separately, as a statement about haze. *[Agreed: Claude's guess, Can's "Yes I think so."]*

---

## 1. The question that opened it

> ok the other idea which might turn into a hint is considering how haze interacts with momentum conservation. Because haze makes it much harder to consider closed systems. Think about this... if a particle in space decays via BBR, its clearly not interacting with any massive body, but it's still loosing energy and thus speed and thus momentum no? *(13:43)*

Claude answered this too fast and too widely. Can's reply:

> no I think you rushed ahead with this one. lets think slower. *(13:51)*

What was in that first answer, and what became of it, is in §8. The steps below are the slow version.

---

## 2. Step one: mechanical closure is not enough

> Previously we had a definition of momentum conservation that depended on force accounting. If every action has a corresponding reaction in a set of particles, the system is mechanically closed and thus momentum is conserved. Lets call this idea mechanical closure. But then clearly, this property isn't enough if a hazed system for the center of mass velocity to remain constant. *(13:51)*

**The idea already in the project.** The 8 November synthesis (§10.5, in `inbox/`) states it as: "Every relevant active interaction touching the system has all its participants inside it." The first-law article puts it as pairing: list the forces on the chosen particles, pair each with its reaction, and "If every force pairs, the system is mechanically closed".

**The reasoning.** *[Claude]* Take a set of bodies with fixed masses $m_i$. Force-Sum for each one is

$$
\mathbf F_{\mathrm{net},i}=\mathbf H_i+\mathbf C_{0,i}.
$$

Mechanical closure says every listed force on a member has its equal and opposite reaction on another member. So the listed forces cancel in the sum:

$$
\sum_i\mathbf C_{0,i}=\mathbf 0 .
$$

Nothing in closure mentions the hazes, so they stay:

$$
\sum_i m_i\mathbf a_i=M\mathbf a_{\mathrm{cm}}=\sum_i\mathbf H_i .
$$

The centre of mass keeps a constant velocity only if the hazes sum to zero.

**What this shows.**

- Closure is about the list. Conservation is about the motion. Haze is the gap between them.
- Before haze, with $\mathbf H=\mathbf 0$ stipulated, the first implied the second. That is why a definition of conservation through force accounting worked.
- The argument uses nothing about what haze is. It holds for any haze.
- It assumes fixed masses. That assumption was kept explicit and the changing-mass case was left alone.

---

## 3. Step two: light cannot be added to the momentum

> well lets explore this idea a bit. in newton, we think photons dont have mass. That means we would have to come up with a bespoke definition of momentum for particles, but even if we did for the case of BBR, we still wouldn't get the COM velocity = 0 idea, since you can't contribute to COM with zero mass. So if we did that, we would have to change what we mean by momentum. *(13:56)*

("COM velocity = 0" is as typed. Claude read it as the centre-of-mass velocity staying constant.)

**The reasoning.** *[Claude, following Can]* In Newton, with fixed masses, momentum is not a separate idea from the centre of mass:

$$
\mathbf P=\sum_i m_i\mathbf v_i=M\mathbf v_{\mathrm{cm}} .
$$

Mass is the weight in both. Now give light a momentum $\mathbf p_{\mathrm{light}}$ and no mass.

- The ledger $\mathbf P+\mathbf p_{\mathrm{light}}$ can stay constant.
- The bodies' centre of mass still changes velocity, by $-\Delta\mathbf p_{\mathrm{light}}/M$.
- Light cannot be put into the centre of mass to repair this, because its weight there is zero.

So "momentum is conserved" would become a ledger that balances, with no statement about motion attached.

**A second sign.** *[Claude, his own inference]* Change to a frame moving at $\mathbf V$. Under Newton's rule each body's momentum shifts by $-m\mathbf V$. A carrier with zero mass would not shift. So the bespoke quantity does not transform like momentum either.

Standard physics repairs this by letting energy carry inertia, so that light does enter the centre. That leaves Newton, which was Can's point.

**The fork.** *[Claude]*

| | What is kept | What is lost |
|---|---|---|
| 1. Extend momentum to light | A ledger that balances | The centre-of-mass meaning; momentum as mass times velocity |
| 2. Keep momentum as it is | Every definition | Conservation as a law. It holds only when total haze is zero. |

---

## 4. The direction taken

> yes. this direction for momentum conservation seems the correct direction to pursue, but we aren't done yet. It does however start to explain how thinking naively about brownian motion and BBR for single particles seems paradoxical. Abd gives us the language to bound when we will find these paradoxical examples. *(14:02)*

Claude read "this direction" as branch 2, said so, and asked to be corrected if that was wrong. Can went on without correcting it. So branch 2 is recorded as the direction, on that reading.

---

## 5. Why lone particles look paradoxical, and where to expect it

**The explanation.** *[Can's claim; wording Claude's]* A lone particle with an empty list is mechanically closed, trivially: no listed interaction crosses its boundary. The naive step is to read that as "momentum is conserved, so it moves uniformly". Then it jitters in a fluid, or recoils from its own glow, with nothing on the list to blame.

In the new language that is no paradox. Closure was a statement about the list, and the particle is null, not free. This is the 11 December distinction, now stated for systems.

**The bound.** *[Claude; not separately accepted]* A paradox of this kind can appear only where an account is mechanically closed and its total haze is not zero. Its size is the summed haze impulse over the window, divided by the total mass:

$$
\Delta\mathbf v_{\mathrm{cm}}=\frac1M\int_0^\tau\sum_i\mathbf H_i\,dt .
$$

That is why it shows for single small particles and not for planets.

**Sizes, for scale.** These are model numbers computed earlier in the same session, not measurements. The first two take the haze to be thermal only.

| Object | Haze averaged over one second | Compare with |
|---|---|---|
| 1 µm bead in water at 20 °C | about 9 fN | 1.7 times its buoyant weight |
| 2 kg block on a 1 Hz spring (assumed quality factor 100, steady loss) | about $3\times10^{-11}$ N | a 0.02 N tilt is some $6\times10^{8}$ times larger |
| 50 nm sphere in vacuum at 300 K, from its own radiation | about $1\times10^{-25}$ N | an rms speed change near $1\times10^{-7}$ m/s after one second |

---

## 6. Step three: there is no proof for a hazed system

In §5's exchange Claude had added a split between the two examples, including this sentence about Brownian motion:

> the hidden parts are molecules, which have mass. Widen the system to include them and the centre of mass moves uniformly again. The paradox belongs to the account. *(Claude, replying to 14:02)*

Can picked that sentence out:

> this is very interesting see... now I believe this claim will be surprisingly interesting as we keep going. Because what do you mean by mass moves uniformly? Also, how can you prove it by accounting it? The whole point is that you can't account it. What I mean is that we have a proof of uniform motion for mechanically closed systems with zero mass. But we don't have one for haze. See? *(14:10)*

("zero mass" is as typed. Claude read it as "zero haze", said so, and was not corrected.)

**What the sentence had assumed.** *[Agreed]*

- **A full list.** Every molecule and every interaction among them, written down and paired. Nobody can account that, and haze exists because of it.
- **Zero haze on every molecule.** In the widened account each molecule has its own haze. Claude had set them all to zero without saying so.
- **A thing to point at.** That centre is a weighted sum over some $10^{23}$ positions nobody tracks. By the lumping-horizon result a fluid does not stay one body, so it is not an object with a track.

So nothing was proved. A haze-free, fully listed account was assumed underneath and the answer read off it. That is the "nothing else acts" premise moved down one level.

**The one proof we have.**

| Premise | For a few listed bodies | For particle plus fluid |
|---|---|---|
| Every listed force is paired inside the system | Checked on the list | No list exists |
| Total haze is zero | Stipulated | Assumed for each molecule |
| Conclusion: the centre of mass moves uniformly | Follows | Does not follow |

For a hazed system there is no proof. Accounting cannot supply one, because haze is what the account does not contain.

**What widening does.** It makes a new account with its own haze. The claim moves there. It is not proved there.

**Withdrawn.** *[Retracted]*

- "Widen the system and the paradox dissolves."
- The clean split between Brownian motion and radiation. What survives is weaker: for molecules Newton can at least state the widened claim, and for light it cannot.
- The total-haze rule from Claude's first answer (§8).

---

## 7. Where it points

Claude's guess, as put to Can:

> If a hazed system's uniform motion is ever to hold, it has to be said separately, as a statement about haze. It can't fall out of the list. Is that the step you're heading for? *(Claude, replying to 14:10)*

> Yes I think so. *(14:14)*

What that statement says is *[Open]*. Two conditions it would have to meet were noted by Claude and not discussed:

- It cannot be derived from the list. That is §6.
- It has to be checkable from something other than the motion it is asked to explain. Otherwise any missing momentum can be called hidden, and conservation can never fail.

---

## 8. Set aside from Claude's first answer

Recorded so that it is neither lost nor mistaken for part of the agreed line.

| What Claude said in his first answer (between 13:43 and 13:51) | Status |
|---|---|
| Losing energy does not by itself mean losing speed. The radiated energy comes from internal heat. Seen from the body's own frame an even glow picks out no direction, so on average the velocity stays. | *[Claude]* **Corrected 1 January 2027.** True of the average only. See §8a. |
| The momentum falls because the mass falls, at the radiated power over $c^2$. A calculation for a decaying atom found an apparent friction and traced it to this ([Sonnleitner, Trautmann and Barnett 2017](https://doi.org/10.1103/PhysRevLett.118.053601), read through an automatic summary). | Set aside. It needs changing mass, which §2 holds fixed, and it leaves Newton. After §8a it is also not needed for the main line. |
| "Total haze on the listed bodies equals minus the rate at which the hidden parts gain momentum." | *[Retracted]* A postulate presented as a derivation. It assumes the hidden parts have momentum and obey closure, which is the thing in question. |
| The Pioneer probes as a real case: a steady unexplained acceleration, later matched to about 80 %, within the errors, by an independent model of the spacecraft's heat ([Turyshev et al. 2012](https://doi.org/10.1103/PhysRevLett.108.241101), read through an automatic summary). | Kept as an example only. Not discussed. |
| If any missing momentum can be called hidden, conservation can never fail. | Kept, as the second condition in §7. |

---

## 8a. Correction of 1 January 2027: a glowing particle's velocity does change

> I just realised, we got something wrong... BBR can change in speed. Cause its only even in all directions on average. *(1 January 2027, 17:14)*

**What was wrong.** Claude's first answer on 31 December said the speed stays, and §8 recorded that as "on average the velocity stays". The statement is true of the average over many runs. It was allowed to read as a statement about the particle. In any one run each photon kicks the particle in some direction, and the kicks do not cancel.

The 11 December thermal-recoil record already had this: for a single photon the average recoil is zero and the actual recoil is never zero. It also breaks a rule Claude had stated himself, that haze is one definite force in a run and averages only describe what carries between runs.

**The careful statement.** Mass is held fixed, as in §2.

- In a single run the particle's velocity changes, and so does its momentum. *[Can]*
- Averaged over many runs the velocity change is zero. *[Claude]*
- The speed is as likely to rise as to fall. It does not drop systematically, so "losing energy, thus speed" still does not follow. The radiated energy comes out of the heat. *[Claude]*
- The spread grows with time. For the 50 nm sphere of the 11 December record it is about $1\times10^{-7}$ m/s after one second, the figure already in §5's table. *[Claude]*

**What it does to the main line.** *[Claude]* It helps it. A lone glowing particle with an empty list is mechanically closed, and its velocity still changes in every run. That is the cleanest case of closure without conservation, and it needs no change of mass. It sits inside fixed-mass Newton.

It also means Can's opening question in §1 was closer to right than Claude's first answer made it look. The speed and the momentum do change. What was open to dispute was only "loses" and "because of the energy".

---

## 9. Bearing on the built-up-picture record

*[Claude; not discussed with Can.]* Two points touch `haze_built_up_picture_provisional_2026-12-31`.

- **Its toy systems are fully listed underneath.** The bead spring, the two-atom body and the trapped gas are all models where every hidden part is a Newtonian particle with paired forces and no haze of its own. So they show how a leftover arises if such an account exists underneath. §6 says that cannot be assumed for a real system. The "starting condition of the unlisted" reading rests on the same assumption.
- **Its impulse formula assumes fixed mass.** $\mathbf J=\Delta\mathbf p-\int\mathbf C_0\,dt$ counts a change of mass as haze. With fixed mass it is fine. That record has not been edited.

---

## 10. Open

1. What the separate statement about haze says (§7).
2. Whether "this direction" was branch 2 (§4), and whether "zero mass" meant "zero haze" (§6). Both are Claude's readings.
3. Whether the bound in §5 is the bound Can had in mind.
4. Changing mass. Held fixed throughout.
5. What "closed system" should mean once mechanical closure and conservation are separate.
6. The tension in §9.
7. Whether any of this is already in print. Not searched.

---

## Provenance

- **[Can]** The opening question; mechanical closure as the name and the observation that it is not enough; the argument about light and the centre of mass; the claim that this explains and bounds the paradoxes; the objection that uniform motion of a hazed system has no proof by accounting.
- **[Claude]** The sum over Force-Sum, the frame-change remark, the fork, the wording of the bound, the three hidden assumptions, the guess in §7, and §§8 to 9.
- **Records used:** `HAZE_NULL_PARTICLES_AND_NEWTON_I_2026-12-11`, `HAZE_THERMAL_RECOIL_AND_MECHANICAL_INTERACTION_2026-12-11`, `haze_built_up_picture_provisional_2026-12-31` and `haze_remainder_prior_art_search_2026-12-31` (this folder); `inbox/NEWTON_ENTRY_STRUCTURE_SYNTHESIS_2026-11-08` §10.5; `Newton-analysis/newton_first_law_article`; the lumping-horizon record in `_dscn_lumping_consequences`.
- **Entries:** VD-Newton Design 3 at `ce396cf`. No entry there names mechanical closure or momentum.
