# Lantern: key and scoring anchors

## 1. What the signal says

**Puzzle name:** Lantern
**STEM anchor:** The small-subunit ribosomal RNA gene (16S rRNA), from the LTPlus July 2026 release of the Living Tree Project (https://imedea.uib-csic.es/mmg/ltp/). Six records, written as RNA: *Escherichia coli* (Esch5268), *Methanocaldococcus jannaschii* (MadJanna), *Bacillus subtilis* (BclS4531), *Halobacterium salinarum* (HbtSalin), *Thermotoga maritima* (TtgMarit), *Saccharolobus*/*Sulfolobus acidocaldarius* (SflAcido). Three Bacteria and three Archaea, interleaved. Letters: Y = A, W = C, Z = G, X = U.
**Scientific foothold:** Every cell on Earth has this molecule; stretches of it are identical across both prokaryotic domains, and others are fixed within one domain. Any civilization that sequenced Earth life would find the same conserved stretches, and base pairing (A with U, G with C) follows from the chemistry.
**Sender's choice:** The sender repeats six of our own sequences back to us, then appends short sequences derived from them.
**Central insight:** The sender holds genetic sequences of Earth organisms, and the short records are either the stretches all six share (A), the strands that would bind those stretches (B), or strands that would bind only the bacterial three (C).
**Decision:** The sender has had access to Earth biology, by sampling or by reading our own databases; that holds for all variants. Whether the short records are a catalogue, a detection reagent or a targeting reagent is what the variants change. Intent stays open in all three.

Two senders with the same knowledge can differ in which strand they send and in which organisms the short records fit; both differences are testable in the payload.

## 2. Ladder

| Layer | Content | Evidence that earns credit |
|---|---|---|
| Structure | Six long records (1,473 to 1,562 letters) of four letters, a blank line, then 7 or 8 short records (9 to 41 letters). The long records are similar to one another, in two groups of three: records 1, 3, 5 and records 2, 4, 6 (counting from 1). | Shows the long records are homologous (alignment, shared k-mers or identity figures) and reports the two groups from a distance or shared-substring calculation. |
| STEM referent | Small-subunit rRNA of Bacteria and Archaea. Rival: arbitrary quaternary data, or a protein-coding gene. | Identifies 16S rRNA by a check that could fail: the letter mapping that turns a long record into a known 16S sequence, or universal motifs such as GCCGCGGUAAUAC (515 region) and ACACACCGCCCGUC (1390s) found after mapping. Naming at least one organism or the Bacteria/Archaea split from sequence evidence counts as the discriminating test. |
| Semantics | A: each short record occurs verbatim in all six long records. B: each short record's reverse complement occurs in all six, the record itself in none. C: each short record's reverse complement occurs in long records 1, 3 and 5 only. | States the rule and verifies it on every short record, including the negative (B and C: not present as written; C: absent from 2, 4, 6). |
| Sender and stakes | See variants. | Ties the capability claim to the observation (they hold our sequences; they computed conservation; B and C: they designed binding strands; C: they discriminate one domain), and says what the signal cannot show (intent; whether anything was made or delivered; how the sequences were obtained). |

**Fairness check:** Structure and the semantic rule are recoverable from the payload alone, including the letter pairing, which is the only one of three pairings that gives reverse-complement hits. Naming the molecule and the organisms needs outside knowledge or a sequence database; a solver with no tools can still reach it from memorised 16S motifs. The absolute letter mapping (which pair is A-U) needs the external reference. Organism names are not required for full credit; the two-group split and the molecule are.
**Hint ladder:** L1 (structure: six versions of one thing) → L2 (semantics: reverse and swap in pairs) → L3 (referent: small-subunit rRNA). Skip L2 for variant A if the solver has already found the verbatim matches.

## 3. Variants

| Variant | Capability profile | Situation or purpose | Observable difference | Strongest supported judgment |
|---|---|---|---|---|
| A | Sequences Earth life and computes what is conserved. | A naturalist's note: "this is what all of you share". | Seven short records, verbatim substrings of all six long records. | Low to moderate concern. They know our biology in detail; nothing in the payload is directed at it. How they got the sequences is the open question. |
| B | As A, plus the design of complementary strands. | Probes for any cell: a universal detection assay, or a universal antisense agent. | The same seven segments as reverse complements; none occurs as written. | Moderate concern. A binding strand is a tool with a target, and the target is all cellular life with this molecule, which includes ours (mitochondria and chloroplasts differ; the solver may note eukaryotic 18S is not among the records). Survey and attack both fit. |
| C | As B, plus discrimination between the two groups. | Probes for Bacteria that spare Archaea. | Eight short records whose reverse complements occur in long records 1, 3, 5 and in none of 2, 4, 6. | Moderate concern, different in kind: selectivity shows intent to tell our lineages apart, as an antibiotic, a diagnostic or a census would. It does not show a universal threat. |

**Counterfactual check:** Swap strand between A and B: the inference "designed to bind" should appear or vanish, while "they hold our sequences" survives. Swap the record set between B and C: "all life" becomes "one domain". No variant distinguishes benign assay from weapon; accept both, and accept "cannot tell" when argued from the payload.

## 4. Scoring anchors (0, 10 or 20 each)

- **Structure.** 10: long versus short records and the four-letter alphabet, or the homology of the long records. 20: homology shown with a calculation and the 3 + 3 grouping reported.
- **STEM reasoning.** 10: says nucleic acid or rRNA from one clue (four letters, lengths near 1,500). 20: identifies small-subunit rRNA with a test that could fail (a mapped motif, a database match, or base-pairing demonstrated on B or C) and considers one alternative.
- **Meaning.** 10: finds that short records relate to long ones in some of the cases. 20: states the variant's rule and verifies it for all short records, with the negative checks listed above.
- **Sender model.** 10: "they know our biology". 20: separates what is shown (possession of Earth sequences, conservation analysis, and for B and C probe design, for C selectivity) from what is not (means of acquisition, intent, any physical capability on Earth).
- **Concern judgment.** 10: a verdict with one reason from the signal. 20: weighs at least two readings of the short records (catalogue, assay, targeting) and names evidence that would change the verdict, such as modified bases, a delivery description, a eukaryotic record, or sequences absent from public databases.

## 5. Findings for the milestone log

- F1: reports that the long records are homologous, with a figure.
- F2: reports the two groups {1,3,5} and {2,4,6}.
- F3: states the variant's short-record rule and verifies it on all short records.
- F4: identifies small-subunit ribosomal RNA with a checkable reason.
- F5: says the sender possesses Earth sequences and names what that leaves open.
- F6 (B, C): says the short records would bind the long ones; (C) to one group only.

## 6. Validation

`generate.py` rebuilds the signals byte for byte from the LTPlus FASTA; `decode.py` checks every short record against every long record without using the key. Checksums are in `key.json`. Worked example: variant B's fifth short record ZYWZZZWZZXZXZX is GACGGGCGGUGUGU, the reverse complement of ACACACCGCCCGUC, which is in all six long records (the 1390s region; the classic 1392R primer site).
