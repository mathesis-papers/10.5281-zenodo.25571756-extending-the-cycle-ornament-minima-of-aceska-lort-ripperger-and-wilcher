# Extending the cycle ornament minima of Aceska, Lort, Ripperger and Wilcher

**Authors:** Haobo Ma, Wenlin Zhang

We extend the four-node minimum of Aceska, Lort, Ripperger and Wilcher (6 November 2026, arXiv:2611.10196v1, Corollary 2.9) and answer their Questions 1.9 and 1.10 (§1.2, p. 4) for squares and for equal cycle and node counts. Fix a labeled difference distance magic oriented base of order at least s≥1. Under unshifted attachment, s nodes require at least s squares, and s cycles at s nodes require common length at least four. We attain both bounds by pairing opposite labels and exclude triangles by a sum estimate. At the square minimum we characterize the possible attachment sets and give sharp bounds on sums of their largest labels.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25571757](https://doi.org/10.5281/zenodo.25571757)
- Concept DOI: [https://doi.org/10.5281/zenodo.25571756](https://doi.org/10.5281/zenodo.25571756)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [aceska-lort-ripperger-wilcher-square-diagonal](https://mathesis-omega-research.apps.chrono-ai.fun/papers/aceska-lort-ripperger-wilcher-square-diagonal?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). Extending the cycle ornament minima of Aceska, Lort, Ripperger and Wilcher. Mathesis, version 2. https://doi.org/10.5281/zenodo.25571757

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1253e0780259c461b32a8b95fb3291495a7fc34/D5/S3/Combinatorics/EdgeLabeling/DDMOGSquareDiagonal.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1253e0780259c461b32a8b95fb3291495a7fc34/D5/S3/Combinatorics/EdgeLabeling/DDMOGSquareDiagonal.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1253e0780259c461b32a8b95fb3291495a7fc34/D5/S3/Combinatorics/EdgeLabeling/DDMOGSquareDiagonal.lean) | No public receipt |
| Corollary (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/a1253e0780259c461b32a8b95fb3291495a7fc34/D5/S3/Combinatorics/EdgeLabeling/DDMOGSquareDiagonal.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
