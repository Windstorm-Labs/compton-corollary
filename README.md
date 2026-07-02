# Paper 16: The Compton Corollary — Reproduction Code

**Bekenstein's Bound at the Compton Scale of a Massive Elementary Particle**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20163451-blue)](https://doi.org/10.5281/zenodo.20163451)
[![License: MIT](https://img.shields.io/badge/Code-MIT-green)](https://opensource.org/licenses/MIT)
[![License: CC BY 4.0](https://img.shields.io/badge/Data-CC_BY_4.0-lightgrey)](https://creativecommons.org/licenses/by/4.0/)
[![Track: Entropic Bounds](https://img.shields.io/badge/Track-2_·_Entropic_Bounds-8b5cf6)](https://windstorminstitute.org/#track2)

> **Track 2 of the Windstorm Institute — Entropic Bounds in Analog Systems.** Computational reproduction of the §3 comparison table in [Paper 16](https://github.com/Windstorm-Institute/compton-corollary).

---

## What this repo contains

The entire computational content of Paper 16 is one transcendental constant evaluated against five Lie-algebra dimensions. The script is short, self-contained, and uses only the Python standard library.

```
compton_ratios.py    Reproduces Table from §3:
                     2·dim(adj G) / e^(2π) for G ∈ {G₂, F₄, E₆, E₇, E₈},
                     in both linear and log₂ ratios.
```

## Quick start

```bash
git clone https://github.com/Windstorm-Labs/compton-corollary
cd compton-corollary
python3 compton_ratios.py
```

Output reproduces the (corrected) §3 table line-for-line — the deposited code is authoritative; the published G₂/F₄ log2 entries had transcription errors (51.6/76.9 for the correct 53.0/73.9), now corrected in the paper. Headline numbers:
- E₈ at **92.6%** (linear) / **98.8%** (log₂) of e^(2π)
- The ceiling: e^(2π) ≈ **535.49** ≈ **9.06 qubits**

## Why this is intentionally minimal

Paper 16 doesn't have a lattice survey or large-scale simulation — it's a short empirical observation paper. The comparison table is the paper's entire numerical claim, and reproducing it is two `math` library calls. The repo exists to make that reproducibility trivial and to anchor the paper's empirical content at a citable URL.

If you want the lattice computations that anchor the broader Track 2 series, those live at:
- [Windstorm-Labs/lattice-qft-test](https://github.com/Windstorm-Labs/lattice-qft-test) — Paper 13
- [Windstorm-Labs/escrow-spacetime](https://github.com/Windstorm-Labs/escrow-spacetime) — Paper 14
- [Windstorm-Labs/nesc-recipe](https://github.com/Windstorm-Labs/nesc-recipe) — Paper 15

The Compton Corollary uses **𝒩<sub>esc</sub> notation only** (from Paper 15) without invoking the escrow recipe — the paper is explicit that the function under evaluation here is Bekenstein's, not a derived consequence of the escrow framework.

## In the Series

### Track 2 — Entropic Bounds in Analog Systems · 7 papers (Papers 10–16)

| # | Paper | DOI | Labs mirror |
|---|---|---|---|
| 10 | [Phonon Extraction Bound](https://github.com/Windstorm-Institute/phonon-extraction-bound) | [10.5281/zenodo.20014391](https://doi.org/10.5281/zenodo.20014391) | [Labs](https://github.com/Windstorm-Labs/phonon-extraction-bound) |
| 11 | [Gravitational Entropy Escrow](https://github.com/Windstorm-Institute/gravitational-entropy-escrow) | [10.5281/zenodo.20032023](https://doi.org/10.5281/zenodo.20032023) | [Labs](https://github.com/Windstorm-Labs/gravitational-entropy-escrow) |
| 12 | [C8 Clarification Note](https://github.com/Windstorm-Institute/c8-clarification-note) | [10.5281/zenodo.20041992](https://doi.org/10.5281/zenodo.20041992) | [Labs](https://github.com/Windstorm-Labs/c8-clarification-note) |
| 13 | [Lattice QFT Test](https://github.com/Windstorm-Institute/lattice-qft-test) | [10.5281/zenodo.20057538](https://doi.org/10.5281/zenodo.20057538) | [Labs](https://github.com/Windstorm-Labs/lattice-qft-test) |
| 14 | [Spacetime as Escrow Bookkeeping](https://github.com/Windstorm-Institute/escrow-spacetime) | [10.5281/zenodo.20126091](https://doi.org/10.5281/zenodo.20126091) | [Labs](https://github.com/Windstorm-Labs/escrow-spacetime) |
| 15 | [The 𝒩<sub>esc</sub> Recipe](https://github.com/Windstorm-Institute/nesc-recipe) | [10.5281/zenodo.20145106](https://doi.org/10.5281/zenodo.20145106) | [Labs](https://github.com/Windstorm-Labs/nesc-recipe) |
| 16 | [The Compton Corollary](https://github.com/Windstorm-Institute/compton-corollary) *(this paper)* | [10.5281/zenodo.20163451](https://doi.org/10.5281/zenodo.20163451) | [Labs](https://github.com/Windstorm-Labs/compton-corollary) |

---

## License

Code: MIT · Data/figures: CC BY 4.0 · Paper text: CC BY 4.0 (see [Windstorm-Institute/compton-corollary](https://github.com/Windstorm-Institute/compton-corollary) for the paper)
