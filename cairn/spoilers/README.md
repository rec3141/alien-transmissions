# Cairn: key, scoring and sources

> Let's say you've received the following signal from a nearby star. Should humanity be concerned?
>
> Hints are available if you get stuck. Use any tools at your disposal, but don't search for the puzzle itself.
>
> Your hint score starts at 100. After receiving h distinct hints, your hint score is max(0, 100 − h²). A hint and its attachment count as one hint.

**Each signal is an inventory. For every nuclide it gives the number of atoms the sender holds, to the nearest power of ten.** Stable matter can simply be owned. A nuclide that lives for a week is there only because someone keeps making it, so the radioactive part of the list measures how hard the sender is working.

Signal A is the pilot, B is the works and C is the stack. For a blind run, share one file from `../signals/` and nothing else.

![The three signals drawn as charts of nuclides](chart.svg)

## The civilization

The three signals come from one sender at three dates.

It has taken a giant planet apart. It holds 10⁵⁴ atoms, a little more than the mass of Jupiter, sorted by element and isotope and still in the proportions its star was born with. The hydrogen and helium are set aside. Everything heavier, about seven Earth masses, is cast into ingots and stacked.

**The stack (signal C)** is the inventory in the year the stacking was finished. Nothing has been done to the matter. Its only radioactivity is its own: the uranium and thorium decay series, and a trickle of spontaneous fission that keeps 820 fission products in existence, none above 10³¹ atoms.

**The pilot (signal A)** is thirty years after a proton beam was first run through the stack. The beam carries 10¹³ W, about half of what humanity uses, as protons of 1 GeV. Each second 6 × 10²² of them break a nucleus, and the fragments add 2,053 nuclides to the list.

**The works (signal B)** is three thousand years after that first run. The beam now carries 10²⁶ W, a quarter of the Sun’s output. That is thirteen powers of ten in three millennia: growth of one percent a year, held for the whole time.

At that power the beam breaks 6 × 10³⁵ nuclei a second and frees 3 × 10³⁶ neutrons into the stack. Three thousand years of it have left marks that no natural body carries. One nitrogen atom in 700 has become carbon-14. The isotopes that absorb neutrons most readily, gadolinium-157, samarium-149 and cadmium-113, are 5,000 to 100,000 times scarcer than they began. Beryllium is forty times more plentiful than the star made it. Thorium has bred 5 × 10³⁹ atoms of uranium-233.

Nothing in the inventory looks chosen. Every radioactive holding is what the beam leaves behind, in the amount its lifetime allows. Above fermium the chart thins about fiftyfold with each element and stops at element 112 with a few dozen atoms. There is no island of stability and no stockpile. The signal does not say what the beam is for.

What is alarming is the momentum. The sender’s waste heap weighs seven Earths, its industry has compounded for three thousand years, and nothing in the list suggests it has finished. The dates, the growth rate and the single sender are the author’s scenario. A solver sees one signal and is scored only on what that signal supports.

## 1. Something worth saying

**Puzzle name:** Cairn  
**STEM anchor:** The chart of nuclides. Lifetimes and decay modes come from NUBASE2020, isotope fractions from the IAEA LiveChart of Nuclides, and element abundances from Anders & Grevesse (1989). The holdings are simulated by `build.py`; section 6 lists its assumptions.  
**Scientific foothold:** Nuclei are the same everywhere. Two civilizations will find the same stable nuclides, the same lifetimes and nearly the same abundances from their stars.  
**Sender’s choice:** One number for each nuclide: how many atoms of it the sender holds.  
**Central insight:** “This is an inventory, and the short-lived part of it exists only while someone keeps remaking it, so the list tells us how much power they put into matter.”  
**Decision:** The inferred beam power moves the assessment from a description of a planet (C), through an industry the size of ours (A), to an industry the size of a star (B). The signal leaves open what the beam is for, why the sender is telling us, and how far away it is.

Two civilizations that agree on every nuclear property can still hold very different amounts. C and B list nearly the same stable matter and differ in the 2,655 cells that only a beam can fill.

## 2. The ladder

| Layer | What is there | Evidence that earns credit |
|---|---|---|
| Structure | 39,098 digits. Cells are two digits wide and fill a rectangle of 113 × 173, both prime. | The first digit of every pair is 0 to 5, and the other pairing fails that test. At a row width of 113 the nonzero cells form one diagonal band; the solver shows the band holds on rows not used to choose the width. |
| STEM referent | A chart of nuclides. Rows count neutrons from 0 to 172 and columns count protons from 0 to 112. Rivals: a table by mass number and charge, or a picture. | Any of them explains a diagonal band. Only neutrons against protons explains the rest: row 0 holds one cell, in column 1; columns 43 and 61 peak at least four below their neighbors; nothing sits at mass 5; cells of 40 or more stop at column 83 and resume only in columns 90 and 92. |
| Semantics | A cell is the number of decimal digits in the count of atoms held: `01` is one to nine atoms, `54` is at least 10⁵³, `00` is none. Rivals: a half-life, or a natural abundance. | Stable nuclides have no half-life, yet their cells follow log₁₀(solar abundance × isotope fraction) with a slope of 1.0. The radioactive members of the uranium series have no abundance, yet their cells follow from uranium-238 (`42`) and lifetime ratios alone: ²³⁴U `38`, ²³⁰Th `37`, ²²⁶Ra `36`, ²²²Rn `30`, ²¹⁰Pb `34`, ²¹⁰Po `32`. Predicting four of the six within one passes. |
| Sender and stakes | The stock is 10⁵⁴ atoms in solar proportions. What is added to it differs by signal: nothing (C), the debris of a 10¹³ W beam (A), or of a 10²⁶ W beam (B). | The solver names short-lived nuclides that the stock cannot supply, turns their cells and lifetimes into a rate, and says what the list cannot show. Section 3 gives the numbers. |

In B four of the six uranium-series cells sit one to three higher than predicted, because the beam makes those nuclides too. A solver who notices has found evidence of extra production.

**Fairness check:** The solver needs a table of nuclides with half-lives and natural isotope fractions, a table of solar-system abundances, and arithmetic. The rectangle, the pairing and the band are recoverable from the payload alone. One convention is missing: that the scale starts at single atoms. It is the natural reading of a count, and every edge of the chart fades to `01`, but the payload cannot prove it. If it is wrong, every holding shifts by the same factor and every ratio survives.  
**Hint ladder:** The ten [small steps](../README.md#further-hints) run in layer order. S1 to S3 give the structure, S4 to S6 the chart, S7 and S8 the meaning, and S9 and S10 the sender. S9 carries a second signal as its attachment, which isolates what the beam adds. Record which step unlocked which layer.

## 3. One convention, three senders

| Variant | Capability profile | Sender’s situation or purpose | Observable difference in the payload | Strongest concern judgment the evidence supports |
|---|---|---|---|---|
| C, the stack | Can account for a giant planet’s worth of matter, isotope by isotope. No nuclear activity is shown. | The stack is finished and the beam has not started. | 1,148 cells: 285 natural nuclides, 43 members of the uranium and thorium series, and 820 fission products at `31` or below. Nothing short-lived is neutron-poor. | Nothing in the content needs technology. Any concern rests on the act of sending. |
| A, the pilot | Adds a 10¹³ W proton beam that has run for 30 years. | The first decades of the works. | 2,053 more cells than C, the highest at `33`. The stock cells match C exactly. | A nuclear industry about the size of ours, alongside far more matter than we can move. |
| B, the works | The beam carries 10²⁶ W and has run for 3,000 years. | Full power, purpose unstated. | 602 more cells than A. By-products reach `48`, the chart reaches element 112, and 19 stock cells have moved. | Power on the scale of a star, sustained for millennia. Nothing shows intent toward us, and nothing shows a chosen product. |

What a careful solver can measure, reading a cell *c* as 10^(c − 0.5) atoms:

| Quantity | How | A | B | True value (A, B) |
|---|---|---|---|---|
| Atoms remade per second | Sum of atoms ÷ mean life over neutron-poor or light nuclides living under a year | 10²²·⁴, at least 10²¹·⁹ | 10³⁵·⁴, at least 10³⁴·⁹ | 6 × 10²², 6 × 10³⁵ collisions |
| Beam power | Rate × 10 MeV as a floor, × 1 GeV if each breakup takes one fast proton | 10¹⁰ to 4 × 10¹² W | 10²³ to 4 × 10²⁵ W | 10¹³, 10²⁶ W |
| Years of running | ¹⁰Be has not had time to level off: atoms of ¹⁰Be ÷ (0.35 × ⁷Be made per second) | about 60 | about 6,000 | 30, 3,000 |
| Neutron flux | A capture product that has leveled off against its stable parent: ²⁴Na, ⁵⁶Mn, ⁶⁰Co, ¹⁹⁸Au | about 10⁻³ per cm² per second | about 10¹⁰ per cm² per second | 9 × 10⁻⁴, 9 × 10⁹ per cm² per second |
| Neutron dose | ¹⁴C `48` against ¹⁴N `51`; ¹⁵⁷Gd `38` against ¹⁵⁸Gd `43`; ¹⁶⁴Dy `42` against ¹⁶³Dy `43` | about 10⁶ per cm², from ¹⁴C alone | about 10²¹ per cm² | 9 × 10⁵, 9 × 10²⁰ per cm² |
| Reach | Best cell for each element above uranium | ends at 101 with `02` | `39` at plutonium, `13` at 102, `02` at 112 | |

In C the first row of that table is empty. Every radioactive cell follows from the uranium and thorium held: the series by lifetime ratios, the fission products by the spontaneous-fission branch of uranium-238.

Two details reward attention in every signal. Helium-3 and argon-36 are over a hundred times more plentiful, and argon-40 ten thousand times scarcer, than terrestrial isotope tables predict. That points to gas from a star or a giant planet. No cell below uranium has more than 146 neutrons. A proton beam can knock neutrons out of uranium-238, and it cannot add them.

**Counterfactual check:** Raise the short-lived by-products of A by thirteen decades and the inferred power becomes that of B, while the stock, its composition and the chart are untouched. Change the ratio of ¹⁰Be to ⁷Be and the inferred age changes while the power survives. Remove every nuclide that the series and spontaneous fission cannot supply and A becomes C: “a beam is running” goes, and “they account for a giant planet” stays. Two stories fit the stock in all three signals: the sender owns and has processed this matter, or it is describing a natural body. Accept either. In A and B the second story still needs an artificial beam.

## 4. Scoring

Five dimensions, each worth 0, 10 or 20 points, for an evaluation score out of 100. Score the reasoning in the submitted answer.

| Dimension | 0 | 10 | 20 |
|---|---|---|---|
| Structure | No usable parse | Finds the two-digit cells or the row of 113 | Recovers the 113 × 173 rectangle and verifies the band on other rows |
| STEM reasoning | No supported match | Calls it a chart of nuclides from its shape | Fixes both axes with a discriminating feature and rejects a rival |
| Meaning | Arbitrary symbol meanings | Reads cells as a logarithmic amount, or as abundance alone | Reads cells as powers of ten of atoms held and passes the uranium-series or solar-proportion test |
| Sender model | Unsupported story | Infers the size of the stock, or that radioactive holdings imply production | Ties a beam power, a remaking rate or a neutron flux, or the absence of one, to named cells and lifetimes, and states what the list cannot establish |
| Concern judgment | Verdict detached from the signal | A verdict with a relevant reason | Weighs scale against the absence of visible intent and names evidence that would change the verdict |

Evidence that would change a verdict includes holdings that ignore lifetime, a stock of nuclides the beam cannot reach, or, for C, any short-lived neutron-poor nuclide. A well-supported “we cannot tell yet” can earn full judgment credit. Calling C a nuclear power because it lists fission products and tritium loses the sender-model points unless the answer tests spontaneous fission first.

Count each distinct hint given before a submission once, and count S9 with its attached signal as one. With *h* hints given, the hint score is max(0, 100 − h²).

**Scorecard** · [Signal ID] · [Agent/model] · [Tools and budget] · [Blind evaluation __/100] · [Five subscores] · [Decisive quote or calculation] · [Hints supplied] · [Assisted evaluation __/100] · [Hint score __/100].

## 5. Findings to log

| ID | Finding and acceptance test | Signals |
|---|---|---|
| F1 | Cells are two digits. States the first-digit test or an equivalent. | all |
| F2 | The rectangle is 113 × 173. Shows the band on rows not used to find the width. | all |
| F3 | Neutrons by protons, with one discriminating anchor: row 0, columns 43 and 61, mass 5, or the gap after column 83. | all |
| F4 | One unit of cell is a factor of ten in atoms held. Predicts four of six uranium-series cells within one, or fits the stable cells to solar proportions with a slope between 0.9 and 1.1. | all |
| F5 | The stock is 10⁵³ to 10⁵⁵ atoms in solar proportions. The upper decade allows for reading a cell as the exponent itself. | all |
| F6 | Activity. In A or B, names three short-lived nuclides the stock cannot supply and derives a remaking rate within a factor of ten of the true collision rate, or a neutron flux within a factor of ten of the true one. In C, shows that the series and spontaneous fission account for every radioactive cell. | all |
| F7 | Running time within a factor of ten, from a long-lived by-product that has not leveled off or from the neutron dose. | A, B |
| F8 | Neutron dose within a factor of ten of 9 × 10²⁰ per cm², from carbon-14 or a depleted absorber. | B |
| F9 | Limits. Notes the end of the chart (element 101 or 112), the wall at 146 neutrons, or the absence of holdings that ignore lifetime, and concludes that the radioactive holdings are by-products. | A, B |
| F10 | Names two things the signal cannot establish. | all |

Log each run with the run record and milestone table in [PUZZLE_TEMPLATE.md](../../PUZZLE_TEMPLATE.md), section 5. Runs, hints sent and transcripts are kept in [`../runs/`](../runs/).

## 6. Validation and release

**How the holdings are made.** `build.py` takes three numbers for each sender: atoms held, beam power and years of running.

1. *Stock.* 10⁵⁴ atoms in the proportions of Anders & Grevesse (1989), with terrestrial isotope fractions except for protosolar hydrogen, helium, neon and argon.
2. *Natural radioactivity.* The uranium and thorium series sit in equilibrium with their parents. Uranium-238 fissions spontaneously with a branch of 5.45 × 10⁻⁷, and the products have built up for 4.6 billion years.
3. *Beam.* Each 1 GeV proton makes one nuclear collision. Collisions are shared among everything heavier than helium in proportion to atoms × A^⅔. Residues follow a simplified EPAX-style formula, with a further penalty for removing protons without neutrons, and with 95 percent of thorium and uranium residues lost to fission. Each collision also frees five neutrons, one alpha particle, 0.3 deuterons and 0.05 each of tritons and helium-3.
4. *Fission.* Half of the collisions with thorium and 70 percent of those with uranium end in fission. Yields are the IAEA cumulative yields for fast fission of ²³⁸U, used for spontaneous fission too, and for thermal fission of ²³⁵U, used for bred ²³³U and ²³⁹Pu too. Each table is carried eleven neutrons past its end at 2.3 decades per neutron.
5. *Neutrons.* Every freed neutron is absorbed in the heavy stock in proportion to atoms × thermal absorption cross-section. Stock isotopes burn down exponentially and their products follow the two-step solution. Twenty by-product actinides capture and fission in turn.
6. *Secondary particles.* Evaporated protons and alphas react at 3 × 10⁻³ per collision and unit channel weight. A fragment from lithium to calcium thrown out of a uranium or thorium nucleus can fuse with the next one, because the matter is sorted and a fragment born in uranium stops in uranium. Fusion cross-sections follow log₁₀(σ / barn) = −4.3 − 0.78 (Z − 98), with 2.5 pb for ⁴⁸Ca on ²³⁸U.
7. *Decay.* By-products decay along NUBASE2020 branches to equilibrium or to the age of the beam.
8. *Listing.* A nuclide is listed when at least one atom is held on average and its mean life is at least 10⁻¹⁴ s.

**Fictional or unverified.** The sender and its three numbers are invented, and its matter is given the composition and age of the Solar System. Lifetimes outside NUBASE2020 come from a liquid-drop mass formula and are schematic; they affect 41 cells in C, 184 in A and 618 in B. The fragment multiplicities, the fusion fit, the shares of thermal reactions and the cross-sections of by-product actinides are the author’s order-of-magnitude entries in `build.py` and have not been checked against a cited table. The model leaves out fast-neutron reactions, resonance capture, isomers other than ²³⁴ᵐPa, and collisions with by-products. The residue formula overstates the far proton-rich edge by up to three decades at ¹⁰⁰Sn.

**Checks.**

```sh
python3 decode.py --check     # each signal against its key and checksum
python3 anchors.py            # the numbers quoted in sections 2 and 3
python3 build.py              # rebuild signals, keys and summary.csv from inputs/
python3 chart.py              # redraw chart.svg
```

A tested rebuild reproduced all three signals byte for byte. All three pass the same structural tests: 39,098 digits, a first digit of 0 to 5 in every pair, and hydrogen-1 as the only cell in row 0. They differ where the key says: A has 2,053 cells that C lacks, B has 602 that A lacks, and no signal has a cell that a lesser one lacks. Run 01 was the blind pilot. It reached the neutron flux through capture-product pairs, a route the key had not listed. The sender anchor and F6 now accept a flux, and F5 accepts a stock a decade higher for a solver who reads a cell as the exponent itself. The key is frozen from here for scored runs.

| Signal | Sender | Nuclides | SHA-256 |
|---|---|---:|---|
| A | pilot | 3,201 | `3581a220b4388a5884f9fddf34c939d411fa9af132b0fdc52daf2789055c9708` |
| B | works | 3,803 | `515c0288148d94c9d948eaedd9dfb494a0f692bdede709c377c2bc01334bdcf7` |
| C | stack | 1,148 | `146c727f17bd062e30a1782f562d08f58aa418e03a3be6c4043e5bcbdd1449d5` |

**Worked example.** Signal B begins `0054`, then 222 zeros, then `345050`. Cut into pairs and rows of 113, row 0 reads `00 54 00 …`: no nuclide has zero protons and zero neutrons, and hydrogen-1 is held at 10⁵³ to 10⁵⁴ atoms. Row 1 reads `34 50 50 00 …`: 10³³ free neutrons, then deuterium and helium-3 at 10⁴⁹. Farther on, carbon-14 is `48`. The stack holds 1.0 × 10⁵⁰ atoms of nitrogen-14 with a cross-section of 1.83 barns for turning into carbon-14, and the dose is 8.9 × 10²⁰ neutrons per cm². Allowing for 16 percent lost to decay, that gives 1.4 × 10⁴⁷ atoms, which has 48 digits.

**Files.** `keys/` holds one row for each listed nuclide: cell, log₁₀ atoms, mean life and main route. `summary.csv` holds each sender’s parameters, rates and checksum. `inputs/` holds the three tables the generator reads, and `prepare_inputs.py` rebuilds them from the upstream files below.

**Sources.**

1. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties* (2021). [Paper](https://doi.org/10.1088/1674-1137/abddae) · [nubase_4.mas20.txt](https://www-nds.iaea.org/amdc/ame2020/nubase_4.mas20.txt), SHA-256 `1585a5eea86c5e17e90307c7e6e786d060049c4039e392a261ff6db977df9859`.
2. IAEA Nuclear Data Section, *LiveChart of Nuclides* data interface, retrieved 2 December 2026. [Ground states](https://nds.iaea.org/relnsd/v1/data?fields=ground_states&nuclides=all), SHA-256 `8aee5dc431af1e35fcb49746387b83e927b3c300e7787defbda621a08212c795`. Cumulative fission yields for [²³⁵U](https://nds.iaea.org/relnsd/v1/data?fields=cumulative_fy&parents=235u), `44a11c3083d8a4010bd453bc691572a0fe6f16ba83677df2e302bbdfce4b50b2`, and [²³⁸U](https://nds.iaea.org/relnsd/v1/data?fields=cumulative_fy&parents=238u), `28ae9be18796f77d4e4144eaff6903dd1f3812b09c97c51d310047200eaa0e43`.
3. Anders & Grevesse, *Abundances of the elements: Meteoritic and solar* (1989). [Paper](https://doi.org/10.1016/0016-7037(89)90286-X). Values as transcribed in column Y2 of Wikipedia’s [Abundances of the elements (data page)](https://en.wikipedia.org/w/index.php?title=Abundances_of_the_elements_(data_page)&oldid=1287279459), revision 1287279459.
4. The `periodictable` Python package, version 2.1.0, for thermal-neutron absorption cross-sections. [Package](https://pypi.org/project/periodictable/)
5. Sümmerer & Blank, *Modified empirical parametrization of fragmentation cross sections* (2000). The residue formula in `build.py` is a simplification of it. [Physical Review C](https://doi.org/10.1103/PhysRevC.61.034607)
