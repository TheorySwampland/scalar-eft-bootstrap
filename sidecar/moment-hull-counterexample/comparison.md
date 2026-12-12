# Scope and prior work · 题目与已有工作

## Fixed question · 固定问题

The paper addresses [problem 102][entry], specifically (CH-M-rem), with (F1)–(F7) of the [formulation record][record]. The [amplitude proposal][begl] motivated these definitions. The moment problem allows even spins $j\ge2$ at any squared mass $y\ge1$, with no bound on the number of spins at one mass. It requires a common Borel probability measure and absolute integrability of all prescribed signed kernels. It uses every invariant at a given degree. The threshold $\mu$ is a lower bound on the remainder.

以下版本按实际内容核对。公开题卡与定义记录从 `c239c9dc470205da00724fa3d3b5600855714993` 到 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5` 的对应 Git 文件对象相同。后者为 2026-12-12 查阅时的公开版本。

| Object · 对象 | Immutable identifier · 固定标识 |
| --- | --- |
| [Atlas entry][entry] | `fa0373df4f10b24eaa2d59ace11f7de0bca62ac4` (blob) |
| [Formulation record][record] | `890b3369432dd7b4cb6c7575243a9efdb77f34b1` (blob) |
| [Formal statement](lean/output/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Definition.lean) and [negative reference](lean/input/comparator/lean/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Refutation/Challenge.lean) | `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b` (statement snapshot) |
| Earlier two-mass manuscript, 1 November 2026, equations (1)–(7) | `79d253f57801382f00cafb432f64fbcdd1f82468` (unpublished revision) |
| Three-mass proof, initial combined type and axiom record | `d4b88d5e18fff4218c86fd714b3321246e7b2e77` (proof revision) |
| Independent weight construction and second scalar term | `6006d55e45d28342c9333787d0daa0af9ddfab9b` and `410b61d50130005b930aa15056cd15d78a9d2a8a` (source revisions) |
| Accepted refutation and final independently audited supplement | `85018c89ee7e7901812c7023ab605da4616a66f4` and `dfbbdc6986c2abdbcf423a55c85132bacded8a5c` |

The two official text files agree across the two public revisions. At statement repository revision `7ef5dba19eafb45ca622c236980032d7e76ab6a7`, the registry records verification of the negative statement. Comparing this revision with the fixed input `72201c4` showed a change to the status record only for this problem. The source question, definitions, negative target, toolchain and dependency pins are unchanged. The earlier two-mass proposal in the descriptive record is not a restriction on the mathematical statement. The [source ledger](lean/source.tsv) and [proof map](mapping.md) describe the version used for review.

题卡的基线已经包括低阶矩界、任意固定阶的一致界、逐系数紧性、极限最优点的存在以及 $1<\mu\le3$ 时 $\beta_\mu\ge4/(3\pi^2)$。这些内容用于确定初始问题。本文保留全部极限最优点。没有另选单条最优曲线，也没有用某个有限投影的最优值替代原始上确界。

## Distinct arguments · 不同的论证

* The unpublished proposal at squared masses $1,100$ combines a Legendre $Q_j$ expansion, a claim of extremality, and a comparison of the mass-one spin-two weight with $\beta_2$. Its rational enclosure concerns one number. The present proof uses no part of that extremality argument or numerical certificate.
* A separate two-mass sign test was conditional on $\beta_2\ge1/2$. The present construction directly uses the three levels $1,2,3$ and needs only $\beta_2>0$ for the initial separation. The stronger quantitative estimates permit simple specified rational choices for the parameters.
* The positive-weight argument starts with the known Cheung–Hillman–Remmen spectrum. It proves the needed crossing and partial-wave positivity on the chosen parameter line and estimates the normalization after removing the scalars. The large-gap upper bound, convergence of a family of optimizers, and uniqueness of a spectral representation are outside the paper.

旧稿中质量平方 $1,100$ 的极点方案、另一个以 $\beta_2\ge1/2$ 为前提的二质量检验和本文的三质量证明是三条不同路线。本文不为前两条路线的极点性、数值证书或其他未使用的主张背书。三质量面上的符号约束、对联合闭包的一致估计与负双留数的相对大小构成同一个反例证明。十二阶检验由该证明继续化简。

## Literature · 文献核对

| Source · 来源 | Relevant result and boundary · 已有结果与区别 |
| --- | --- |
| [Caron-Huot–Van Duong, v2][chvd], §§4.2–5. [Berman–Elvang–Geiser–Lin, v1][begl], §§2.6, 4.1–4.2, Fig. 6 | Scalar exchange can be separated. Single-mass infinite spin towers and rescaling tests are established precedents. The latter paper compares two projections of six coordinates. The theorem concerns the marked all-order moment formulation, with no identification of formal limits with analytic amplitudes. |
| [Huang–Remmen, v2][hr], (4)–(11). [Calisto–Cheung, v1][cc], (40), (43), App. B | 多质量有理函数、用角变量偶幂证明正性以及双质量模型已有直接先例。本文不把构造无限自旋塔或允许有符号的部分分式系数单独作为贡献。 |
| [Berman et al., v2][bch], (5.17), §§6.3–6.4. [Shao–Vichi, v2][sv], §V, (37), (65), (71) | At unit spacing and inclusive cutoff $K=N-1$ the corrected coefficients in the paper are exactly $\frac{N}{N+1}A_{m+1}^{(N,n+1)}$, with zero extension for $n+m<K$. The three-level array already has a negative entry. The witness holds the mixed entry fixed, reduces the light coupling and adjusts the heavy diagonal while preserving positivity. The comparison is between coefficients, with massless terms and overall sign conventions kept separate. |
| [Cheung–Hillman–Remmen, v2][chr], (2), (6)–(9). [Mansfield–Spradlin, v2][ms], (3.3), Thm. 7. [Berman et al., v1][begl], (5.1), §§5.3, 5.5 | 变形谱、留数和相应正性有文献依据。乘二次不变量与删标量也都有先例。这里先乘再删，保留首层自旋二，并在同一测度中证明全阶绝对可积性和每个有限阈值的严格权重下界。文中给出限定参数线上的直接证明。 |
| [Berman–Geiser, v2][bg], assumptions 5, 7 and §5.1. [Berman–Riva, v1][br], §II. [Huang–Lindwasser–Tsai, v1][hlt], §2.2 | Sequential mass and spin bounds, a planar trajectory bound, and bounds for helicity amplitudes use different spectral or scattering hypotheses. In particular, a finite spin cutoff at each of the relevant levels excludes all raw representations of the witness. |
| [Huang–Wan–Wang–Zhou, v1][hwwz], §§4.4–4.5. [Xu, v2][xu], §6.2 | 有限自旋首层与因子化、乘积表示等额外输入可以约束谱的位置。这些唯一性论证没有给出本文所用联合最优截面的闭凸包等式。 |

**Scalar sign.** At unit mass and coupling, the scalar coefficient of the residue $4/(9-x^2)$ is $2\log(2)/3$. It must be subtracted in the convention where the positive coefficient multiplies $(1-s)^{-1}$. Compare [the first preprint version][begl] (2.12)–(2.13), the [published version][journal] and [Caron-Huot–Van Duong][chvd] (5.2). The plus sign displayed in (2.13) is inconsistent with that removal. This is a direct residue check. No formal publisher correction is asserted.

**符号说明。** 公式定位采用各篇指定的预印本版本。去标量的减号直接由留数确定，不能把 (2.13) 的加号只归因于网页渲染。未找到足以改变所用问题定义的正式勘误。

## Public record · 公开检索

The following checks were made on 12 December 2026 UTC. For the GitHub sources, the named revisions were checked against the public default branch tips. The search covered the exact statement name, problem title, scalarless amplitudes, extremal amplitudes, moment hulls, twice-subtracted relations, positivity and the arXiv identifiers of the main references.

* [OpenAI mathematics catalogue][oa] at `231fff3d84657fd4e36282e32c099d048bbe6b68` and [Anthropic formal mathematics][ant] at `6bb031d7ecd6f25331359cd20e5d4333f389da9b`. The available catalogue and project descriptions and targeted repository searches yielded no matching theorem.
* [Google DeepMind Formal Papers][gdm] at `6fbdced1be1cb1154052f19f5ca64052e32dc819` and [AlphaProof Nexus][apn] at `0647711a71183c1ea492ad60860776617ce1ea88`. The [open catalogue][cat] had 24,807 records, with [manifest][manifest] built at `2026-12-11T23:24:31Z`. Its SHA-256 was `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`. No entry used any of the thirteen arXiv identifiers in the table. [PaperLib][leg] includes relevant Legendre identities. The attached proofs use the credited [Tau Ceti][tau] modules.
* [Hexagon][hex] was searched by topic and across the titles and abstracts of 3,335 distinct works returned in 34 pages. The first identifier returned for that snapshot was `2612.01341`. The exact term search and a wider search including crossing, effective field theory, positivity and scattering did not identify an equivalent resolution.

上述检索没有定位到与本题量词和闭包等价的外部完整解答。目录更新、异名结果和未收录材料都可能改变这一判断。本文不主张优先权，机构检索也不构成数学证明的前提。

[entry]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/102-scalar-eft-moment-convex-hull.md
[record]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/scalar-eft-convex-hull-refinement-2026-10-22.md
[begl]: https://arxiv.org/html/2412.13368v1
[journal]: https://doi.org/10.1007/JHEP05(2026)149
[chvd]: https://arxiv.org/pdf/2011.02957v2
[hr]: https://arxiv.org/html/2203.00696v2
[cc]: https://arxiv.org/html/2606.26450v1
[bch]: https://arxiv.org/html/2607.14230v2
[sv]: https://arxiv.org/html/2607.27300v2
[chr]: https://arxiv.org/html/2408.03362v2
[ms]: https://arxiv.org/pdf/2409.09561v2
[bg]: https://arxiv.org/html/2412.17902v2
[br]: https://arxiv.org/html/2612.07430v1
[hlt]: https://arxiv.org/html/2612.07900v1
[hwwz]: https://arxiv.org/html/2610.02124v1
[xu]: https://arxiv.org/html/2606.19283v2
[oa]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml
[ant]: https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b
[gdm]: https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819
[apn]: https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88
[cat]: https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json
[manifest]: https://google-deepmind.github.io/formal-papers/data/manifest.json
[leg]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Analysis/OrthogonalPolynomials/LegendreBinomial.lean
[tau]: https://github.com/TauCetiProject/TauCeti/tree/e0c9948c9a026d0ec4127fb1b9869c43aac2c83c
[hex]: https://hexagonmath.org/api/v1/works
