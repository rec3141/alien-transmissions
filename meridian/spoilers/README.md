# The nuclide transmission

## Scientific and technical handoff · Transmission 08 · December 2026

**The chart gives two civilizations a shared way to name a nucleus. The digits tell the recipient something about the sender: which nuclei its experimenters have made, weighed, and watched decay.** Two civilizations could agree on every property of a nucleus and still send different digits for it.

The transmission is a single string of 4,220 ASCII digits covering 3,465 nuclides, beginning with hydrogen‑1. For a blind decode, share only `v8/transmission-08.txt`. The coordinate key, evidence and decoding guide follow.

## 1. What each digit means

Each occupied cell is one nuclide, identified by proton number *Z* and neutron number *N*. The mass number is *A = Z + N*. Add the values for every observation documented for that nuclide.

| Value | Sender’s claim | Qualifying evidence | Nuclides |
|---:|---|---|---:|
| 1 | We made it. | The nuclide was identified as a product of an induced nuclear reaction, including induced fission. | 3,437 |
| 2 | We weighed it. | A mass spectrometer observed an intact ion containing the nuclide. Evidence ranges from a resolved nominal isotope peak to a precision ion-mass ratio. An identified molecular ion or reference ion can qualify. | 1,881 |
| 4 | We watched it decay. | A measured signature was assigned to ground-state decay. Evidence includes emitted particles, correlated daughter radiation, reconstructed decay fragments and evaluated ground-state activities supported by experiment. | 2,388 |

For example, `5` means “made and watched,” and `7` records all three observations. A clear bit leaves the corresponding claim open. Inside a row, the digit `0` marks an empty coordinate in the catalogue.

## 2. Inventory and methods

**Inventory.** The October 2026 FRIB discovery catalogue supplies the occupied coordinates. The selection includes every entry marked `DISCOVERED`, including the free neutron and the two- and four-neutron systems. The occupied range extends through *Z* = 118 and *N* = 177. Ground and isomeric states share a coordinate. [Frozen inventory](https://people.frib.msu.edu/~chenj/isotope-discovery/archived/IsotopeDiscoveryMap-202610.json)

**Production.** Evidence comes from FRIB discovery-method codes, identified reaction products in ENSDF, and experimental papers. Observing an isotope in a natural sample or identifying it as the daughter of spontaneous decay establishes its presence. Crediting induced production requires a record identifying it as a reaction product. [ENSDF archive](https://www.nndc.bnl.gov/ensdfarchivals/) · [¹⁰⁴Nb induced-fission identification](https://meetings-archive.aps.org/haw/2023/c10/1/)

**Mass.** The evidence combines mass-spectrographic discoveries, experimental inputs in AME2020 and AME2026, and reviewed ion measurements. The AME2026 selection uses labelled isotopes in spectrometric mass comparisons, experimental group identifiers, uncertainty scale factors and traceable references. A reported ion measurement can qualify even when the evaluators adopt an extrapolated mass. Masses inferred solely from decay energies establish a different observable. [AME2020 experimental inputs](https://doi.org/10.1088/1674-1137/abddb0) · [AME2026 experimental inputs](https://doi.org/10.1088/1674-1137/aebcec)

**Decay.** The compilation combines ENSDF parent-specific decay datasets, NUBASE ground-state assignments and studies reporting observed decay products. A lifetime value alone is insufficient. Where multiple states can contribute, the assignment matters. For example, the measured proton emission of ¹⁸⁸At has a model-dependent parent-state assignment. Its watch bit is clear. [NUBASE2026](https://doi.org/10.1088/1674-1137/aebced) · [¹⁸⁸At proton-emission study](https://doi.org/10.1038/s41467-025-60259-6)

## 3. Wire format

1. Start with 179 rows indexed by *N* from 0 to 178 and 127 columns indexed by *Z* from 0 to 126. Fill empty cells with zero.
2. In each row, transmit the span from the first occupied column to the last. Preserve every internal zero. An empty row has an empty payload.
3. Join the row payloads with the literal four digits `0000`. The file consists entirely of ASCII digits, with no line breaks.

The first two rows read `31 | 5331`, where the bar represents the separator. The final occupied row is *N* = 177. An empty padding row at *N* = 178 accounts for the trailing `0000`. The longest internal zero run has length three, so the separator recovers all 179 payloads unambiguously when the splitter retains the final empty field.

The wire omits each row’s starting *Z*. The keyed CSV preserves it. To render the chart with one pixel per coordinate and high neutron numbers at the top, place each digit at pixel `(Z, 178 - N)` on a 127 × 179 canvas.

Wire SHA-256: `129203efe08793e1e16e13b3d28a4aaede2f9e2498af990149abc5ffebfef7ce`.

## 4. The recipient’s decoding guide

**1. Find the row boundaries.** Four zeroes divide the stream into 178 occupied rows and a final empty field. Shorter zero runs have positional meaning. For instance, row 90 spans 31 columns and contains 30 occupied cells.

**2. Identify the physical coordinates.** Treat every nonzero digit as an occupied cell. Test a nuclide catalogue by grouping on neutron count, sorting on proton count and comparing the occupied spans and internal gaps row by row. The narrowing at each end suggests a nuclide chart. Reproducing its irregular holes tests the identification much more precisely.

**3. Register each row separately.** The first row starts at *Z* = 1. The next two start at *Z* = 0. That gives the following anchors:

| *N* | Payload | First cells |
|---:|---|---|
| 0 | `31` | ¹H = 3, ²He = 1 |
| 1 | `5331` | Free neutron = 5, ²H = 3, ³He = 3, ⁴Li = 1 |
| 2 | `17311111` | Two-neutron system = 1, ³H = 7, ⁴He = 3 |

Sliding a whole row horizontally produces the same bytes. A recipient can recover absolute proton numbers using a matching inventory or independent anchors. The exact width of the padded canvas also requires external information.

**4. Ask what the sender can tell you about themselves.** Once the recipient recognizes ¹³⁰Te, both parties already have a name for the same nucleus. A recipient who knows its half-life learns little from a coarse lifetime bin. But even complete knowledge of tellurium physics cannot tell them whether someone in the sender’s laboratory has counted a tellurium decay. A single bit can answer that question.

Test this reading by extracting the three bitplanes with `digit & 1`, `digit & 2` and `digit & 4`. Compare nuclides whose digits differ by one bit and ask what the experimental record says.

| Pair | Observation that distinguishes the digits |
|---|---|
| ¹⁷⁰Er = 2 and ¹⁶O = 3 | Both have ion-mass evidence. The compilation also documents induced production for ¹⁶O. |
| ²⁶²Bh = 5 and ²⁵⁷Rf = 7 | Both have production and decay evidence. SHIPTRAP directly weighed ²⁵⁷Rf. [Mass measurement](https://doi.org/10.1103/PhysRevC.106.054325) |
| ¹²⁸Te = 3 and ¹³⁰Te = 7 | Both have double-beta lifetime evidence. The ¹²⁸Te determination uses daughter xenon accumulated in minerals. For ¹³⁰Te, detectors counted decay events. [Double-beta review](https://doi.org/10.3390/universe6100159) |

**5. Read technological capability from positive evidence.** A verified `7` for ²⁵⁷Rf establishes the ability to produce a rare heavy nucleus, weigh its ions and observe its decay. A neighboring clear bit is weaker evidence. Coverage varies with the available literature, the measurement method and the ability to distinguish ground states from isomers.

**6. Recognize the fingerprint of the source.** The same nuclear physics is available to any observer. An exact match to Earth’s particular discovery holes and measurement records points to shared data and helps date the compilation. The bytes alone give no distance to the transmitter or unique identification of its operator.

## 5. Evidence and verification

The companion archive includes the blind payload in `v8/transmission-08.txt`, its coordinate key in `v8/capabilities-v8.csv`, and a consolidated per-nuclide ledger in `evidence-final.csv`. To trace a cell, filter that ledger by nuclide. For ¹³⁶Sn the entries document induced production, β-decay observation and mass measurement. Their bitwise OR is `7`. The mass bibliography maps 84 AME2026 reference keys to their citations and the corresponding nuclides. [β-decay study](https://doi.org/10.1103/PhysRevLett.114.192501) · [Tin mass measurements](https://doi.org/10.1103/ctyj-ls15)

From the extracted archive root, run `python3 verify.py` for an offline check of every occupied coordinate, every positive bit and the wire checksum. For a source rebuild, use a fresh extracted copy with Python 3, Pillow and Poppler’s `pdftotext`, then run:

```sh
python3 fetch_inputs.py
sh rebuild.sh
```

The source manifest records the eight upstream inputs and their checksums. A tested rebuild reproduced the final CSV and wire byte for byte.

## 6. Bibliography

**Catalogues and evaluated data**

1. FRIB, *Discovery of Nuclides Project*. October 2026 discovery-map snapshot, filtered on `DISCOVERED`. [Dataset DOI](https://doi.org/10.11578/frib/2279152) · [Frozen JSON](https://people.frib.msu.edu/~chenj/isotope-discovery/archived/IsotopeDiscoveryMap-202610.json)
2. National Nuclear Data Center, *Evaluated Nuclear Structure Data File*. Distribution dated 5 November 2026. Decay and reaction dataset identifiers and NSR references appear in the ledgers. [Archived distribution](https://www.nndc.bnl.gov/ensdfarchivals/distributions/dist26/ensdf_261105.zip)
3. Kondev et al., *The NUBASE2020 evaluation of nuclear physics properties* (2021), and *The NUBASE2026 Evaluation of Fundamental Nuclear Physics Properties* (2026). [2020 edition](https://doi.org/10.1088/1674-1137/abddae) · [2026 edition](https://doi.org/10.1088/1674-1137/aebced)
4. Huang et al. and Wang et al., *The AME 2020 atomic mass evaluation*, Parts I and II (2021). [Input data](https://doi.org/10.1088/1674-1137/abddb0) · [Recommended values](https://doi.org/10.1088/1674-1137/abddaf)
5. Huang et al., *The AME2026 atomic mass evaluation*, Parts I and II (2026). [Input data](https://doi.org/10.1088/1674-1137/aebcec) · [Tables and references](https://doi.org/10.1088/1674-1137/aebceb) · [Full AMDC bibliography](https://amdc.impcas.ac.cn/masstables/Ame2026/full_references.pdf)

**Experimental studies and reviews**

6. Lorusso et al. (2015). β-decay half-lives of 110 neutron-rich nuclei across the *N* = 82 shell gap. [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.114.192501)
7. Kiss et al. (2022). β-decay properties of neutron-rich Pm, Sm, Eu and Gd isotopes. [Astrophysical Journal](https://doi.org/10.3847/1538-4357/ac80fc)
8. Ong et al. (2026). β-decay half-lives beyond ⁵⁴Ca. [Physical Review Letters](https://doi.org/10.1103/5yrq-s3g5)
9. *Direct high-precision mass spectrometry of superheavy elements with SHIPTRAP* (2022). Includes ²⁵⁷Rf. [Physical Review C](https://doi.org/10.1103/PhysRevC.106.054325)
10. Niwase et al. (2023). Discovery and direct mass measurement of ²⁴¹U. [Physical Review Letters](https://doi.org/10.1103/PhysRevLett.130.132502)
11. Mollaebrahimi et al. (2025). Precision mass measurements beyond *N* = 82 in tin, including ¹³⁶Sn–¹³⁸Sn. [Physical Review Letters](https://doi.org/10.1103/ctyj-ls15)
12. Barabash (2020). *Precise Half-Life Values for Two-Neutrino Double-β Decay*. Experimental counting results and geochemical determinations. [Universe](https://doi.org/10.3390/universe6100159)
13. *Decay scheme of ⁵⁰V* (2020) and *Detection of the natural alpha decay of tungsten* (2004). Experimental evidence for the electron-capture and α-decay cases. [Vanadium study](https://doi.org/10.1103/PhysRevC.102.024319) · [Tungsten study](https://arxiv.org/abs/nucl-ex/0408006)
14. Kondo et al. (2023). *First observation of ²⁸O*. Detection of the decay fragments of ²⁷O and ²⁸O. [Nature](https://doi.org/10.1038/s41586-023-06352-6)
15. *New proton emitter ¹⁸⁸At implies an interaction unprecedented in heavy nuclei* (2025). Example of an observation with model-dependent parent-state attribution. [Nature Communications](https://doi.org/10.1038/s41467-025-60259-6)

For additional experiments, follow the DOI, NSR key, ENSDF dataset or AME page and reference code attached to each nuclide in the evidence ledger. The machine-readable mass bibliography supplements this selected reading list.
