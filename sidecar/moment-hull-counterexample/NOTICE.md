# Source and licence · 来源与许可

This is an anonymous copy for private review. No new distribution licence is granted for the article, significance notes, local proofs, statement extracts or supporting materials. Publication and redistribution of these items require a separate decision by their respective rights holders. The third-party licences below remain in effect for their covered files.

本目录供匿名审阅。正文、重要性说明、本地证明和题面切片均未在此另行授权公开分发。所附第三方许可只作用于各自覆盖的文件。必要的上游署名和版权声明保留在源码与许可文本中，与本文作者身份无关。

## Reused source · 复用源码

* [Tau Ceti][tau] at `e0c9948c9a026d0ec4127fb1b9869c43aac2c83c`. The [27 files](lean/output/notice/TauCeti.sha256) in [TauCeti](lean/output/TauCeti/) are unmodified and retain their copyright notices. The [Apache licence](lean/output/notice/TauCeti-LICENSE) accompanies them. [Legendre linearization][lin] explicitly credits B. Braams and [lean-DLMF][dlmf]. The [block matrix file][block] retains its upstream attribution. No separate copy of lean-DLMF is included.
* [Mathlib][mathlib] at `31ce06eaadf4a200c0e1407c5f10953cf606b8f8` and eight transitive Lake packages are recorded in the [lockfile](lean/output/lake-manifest.json) and [licence index](lean/output/notice/Lake.tsv). The index identifies the exact text by digest. The Mathlib licence text matches the [Tau Ceti licence file](lean/output/notice/TauCeti-LICENSE). Seven packages use the [other copy of Apache 2.0](lean/output/notice/Apache-2.0), and Cli uses [MIT](lean/output/notice/Cli-LICENSE).
* Lean and Lake come from the [pinned toolchain](lean/output/lean-toolchain) under their [upstream licence][lean]. Their binaries and the nine dependency source trees and caches are external to the review copy.

## Statement and text · 题面与正文

The [definition][def] and [negative reference][ref] come from the fixed statement revision `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` supplied for review. Only a documentation URL in the definition was normalized, as detailed in the [source note](lean/README.md). The [public question][atlas] and [formulation record][record] are cited separately. The article restates the mathematical hypotheses in full. Original journal PDFs, third-party article sources and unpublished manuscripts are not distributed here.

The TeX sources use TeX Live packages. They load `yurie-thm` when installed and otherwise use the included `amsthm` declarations. No local style file is redistributed. The PDFs embed subsets of the STIX Two, Libertinus Sans, Inconsolata and Fandol fonts supplied by TeX Live. Font files and the TeX installation are not included as source dependencies.

[tau]: https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c
[lin]: lean/output/TauCeti/RingTheory/Polynomial/ShiftedLegendre/Linearization.lean
[block]: lean/output/TauCeti/LinearAlgebra/Matrix/Submatrix/Basic.lean
[dlmf]: https://github.com/bjbraams/lean-DLMF
[mathlib]: https://github.com/leanprover-community/mathlib4/tree/31ce06eaadf4a200c0e1407c5f10953cf606b8f8
[lean]: https://github.com/leanprover/lean4/blob/0b77e12952ad39077d80d8bd6b66d601f225c321/LICENSE
[atlas]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/102-scalar-eft-moment-convex-hull.md
[record]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/scalar-eft-convex-hull-refinement-2026-10-22.md
[def]: lean/output/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Definition.lean
[ref]: lean/input/comparator/lean/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Refutation/Challenge.lean
