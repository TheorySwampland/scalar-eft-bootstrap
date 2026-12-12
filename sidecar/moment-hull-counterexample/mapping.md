# Proof map · 结论与证明对应

The [English article](output/pdf/paper-en.pdf) and [中文论文](output/pdf/paper-zh.pdf) share the same numbered equations and theorem statements. Numbers below refer to either version. The paper is self-contained. This map distinguishes the written mathematics, the particular declarations in the accompanying sources and the checks actually recorded for them.

## Question · 原题

The [reference declaration][challenge] negates a conjunction. With $\mathcal H$ defined in (6) the target is

$$
\neg\bigl[(\forall\mu>1,\ \beta_\mu>0)\ \land\ C=\mathcal H\bigr].
$$

[Solution.lean][solution] proves precisely the following statement, with no arguments or extra assumptions.

```lean
ResearchAtlas.Atlas0102ScalarEftMomentConvexHull.Refutation.not_scalar_moment_hull_exhaustion :
  ¬ ResearchAtlas.Atlas0102ScalarEftMomentConvexHull.MomentHullConjecture
```

The body of this proof uses the first clause at $\mu=2$ under the assumption of the conjunction. The [three-mass construction][witness] and the [uniform hull inequality][hull] then contradict the second clause. On its own, this proof of the negation does not prove either clause separately.

主入口反设合取命题，仅由第一款取得 $\beta_2>0$，据此用三质量族反驳第二款。论文另证所有有限阈值上的正权，因而能无条件断言存在原始可行反例，并与容易的反向包含合成严格包含。这一步对应补充入口，必须分开看核验记录。

## Definition · 定义

| Paper · 正文 | [Definition.lean][definition] | Correspondence · 对应 |
| --- | --- | --- |
| §1, (1) | `Index`, `Coefficients`, `crossingCoefficient` | Retains all pairs with $2m+3n\ge2$. At fixed total degree setting $s=1$ extracts the homogeneous coefficient of $u^q$. |
| §1, (2) | `legendreCoefficient`, `angularKernel` | $P_j(1+2x)$, including the zero tail past $j$. Both the direct Kronecker term and the alternating crossed term occur. |
| Definition 1.1, (3) | `SpectralPoint`, `moment`, `Feasible`, `coefficientBody` | $i\in\mathbb N$ encodes $j=2(i+1)$. One Borel probability measure integrates every signed kernel absolutely and realizes every allowed equality. Only its coefficient projection is closed. |
| (4)–(5) | `thresholdSet`, `optimalWeight`, `limitingMaximizers` | 余量在 $y<\mu$ 的质量为零。先在原始对上取上确界，再在系数与标记权的联合闭包中取截面。 |
| (6) | `scaleMass`, `MomentHullConjecture` | 所有 $\mu>1$，所有有限 $\lambda\ge1$，截面的全部点，有限凸组合，最后取乘积拓扑闭包。 |

## Main proof · 主证明

The declaration names below are in `ScalarHull` unless qualified. Each row identifies what is used in the formal proof. Nearby strengthenings in the article are separated below.

| Paper · 正文 | Source · 源码 | Scope · 范围 |
| --- | --- | --- |
| Lemma 2.1, (8)–(9) | [Bound][bound] · `wave_one_sq_bound`, `uniform_wave`, `uniform_wave_sq` | The fourth-order bound is 64. The higher moments and their squares are uniformly bounded at each order. The displayed finite list of numerical majorants is a paper calculation. |
| Lemmas 2.2–2.3, (10)–(12) | [Exposure][exposure], [Compact][compact], [Interpolation][interpolation] · `compact_grid`, `grid_recur`, `interpolate`, `disp_interpolate` | The compact set of mixed arrays, vanishing forward defect and column recurrence supply the three rows. The sign argument needs no weak limit of spectral measures. |
| Lemma 3.1, (13)–(16) | [Face][face], [Interpolation][interpolation] · `test_eq_rowTest`, `light_two_eq_zero`, `test_nonneg_of_interpolation` | The shifted array at $(r,n)$ in the code corresponds to $F(r+3,n+3)$. The test pairs the middle row with $(1,9,13,-57,-86,120)$. |
| Lemma 4.1, (17)–(18) | [Scale][scale], [Hull][hull] · `feasible_scaleMass`, `compact_penalty`, `marker_raised`, `hull_sign` | 在联合闭包后取最优截面，才消掉 $K\lvert\beta_\mu-b\rvert$。统一的闭半空间随有限凸组合与外层闭包保留。最终结论是 $\mathcal H$ 在 $G=0$ 上服从 $W+KB\ge0$。 |
| Lemma 5.1, (19)–(24) | [Rational][rational], [GeometricWave][geo], [Feasibility][feasible] · `rational_rows`, `matrix_spectra`, `feasible_three` | Partial fractions, nonnegative even spin sums, scalar subtraction and one common normalizer give full raw feasibility. The formal argument uses existence of a sufficiently large heavy diagonal. |
| (25), Lemma 5.2 | [Witness][witness] · `three_mass_family`, `raw_violation`, `counterexample_of_pos`, `exhaustion_fails_of_pos` | $NW=-28/2187$, $NB\le336\varepsilon$. For every $K\ge0$ the code takes $\varepsilon=1/(10^5(K+1))$. Only $\beta_2>0$ is required for exclusion from the completed hull. |
| Negation of (CH-M-rem) | [Solution][solution], [main type and axioms][audit] | The precise unconditional negation above. |

## Independent construction · 独立正权

The [supplement][supplement] imports the main proof and the construction of a positive tower. The main proof does not import this branch. The status of the supplement is given under **Evidence**.

| Paper · 正文 | Source · 源码 | Scope · 范围 |
| --- | --- | --- |
| Lemma 6.2, (31)–(33) | [Gram][gram], [GramLegendre][gramleg], [Legendre][leg] · `Gram.gram_terminal`, `Gram.connect_comparison`, `VS.H_even_hasSum` | The finite grid includes the terminal polynomial. The Legendre product identity uses the attributed Tau Ceti source. |
| Lemma 6.3, (34)–(35) | [StringPairAngle][angle], [StringPair][pair] · `VS.R_mul_E_eq_pair_sum`, `VS.sym_finiteSeries` | 加权的有限和每次都满足交叉对称。插值矩阵的符号和极限留数的偏波正性是不同条件。 |
| Lemma 6.4, (36)–(38) | [Triangle][triangle], [TriangleApply][apply], [InvariantLimit][limit] · `triangle_limit`, `VS.finiteSeries_limit`, `VS.exists_subtracted` | The code takes the projected limit at $s$-degree at least two after multiplication by $\sigma_2$. The paper also proves coefficientwise convergence of $M_{\ell,K}$ before that multiplication. |
| Theorem 6.1, (30), (39) | [Tower][tower], [Positive][positive], [StringWeightAll][weight] · `marked_of_rows`, `VS.raw_normalized`, `VS.raw_threshold`, `optimalWeight_lower` | One measure gives a raw pair with $b>(\mu+2)/(4\mu+2)>1/4$ for each real $\mu>1$. |
| Theorem 6.1, (40) | [StringWeightOne][one], [Positive][positive], [Supplement][supplement] · `VS.H_one_tsum_le`, `optimalWeight_near`, `VS.scalar_second`, `VS.raw_threshold_two_refined`, `optimalWeight_gt_half` | 单位间距时总权上界为 $65/27$。仅扣第一层标量得到 $9/20$，再扣第二层的 $3/40$ 得到一个原始对的 $360/719$ 下界。单调性将同一对用于 $1<\mu\le2$。 |
| Theorem 1.2, set inclusion | [Inclusion][inclusion], [Supplement][supplement] · `completedHull_subset`, `counterexample`, `exhaustion_fails`, `completedHull_strict` | The construction removes the positivity hypothesis and the inclusion argument gives $\mathcal H\subsetneq C$. |

## Written deductions · 纸面推论

* Lemma 2.2 also explains compactness of $C$ and existence of the limiting optimal slices. These baseline deductions go beyond compactness of the mixed arrays used by the main proof.
* The constants in (9), the bound $165855$, and the explicit choice (26) with $K=10^{11}$, $\varepsilon=(5/7)^{112}$ and $D=(9/7)^{112}$ specialize the estimates. The explicit separation through degree fourteen and its reduction to degree twelve in (27)–(29) are paper arguments. In particular $W_{12}$ differs from $W$ on the example. Its value is $(-28+4480\varepsilon)/(2187N)$. The coefficient multiplying $G_{12}$ is obtained by compactness for a fixed tolerance. It is not numerically tabulated.
* 任何原始代表在三个质量上都需要无穷多个自旋的论证使用 $G=0$、$W<0$ 和三行线性独立性。这里只排除了有限自旋的原始代表。第 7 节关于标记权有统一正下界的其他选择族的推论，也属于纸面证明。
* The [arithmetic companion](script/arithmetic.py) checks exact finite identities and examples. It cannot establish a limiting argument, transitive axiom dependency, or acceptance of a theorem. The paper does not claim a value for $\lim_{\mu\to\infty}\beta_\mu$, convergence of optimal vectors or the earlier two-mass extremality result.

## Coefficient table · 系数表

For the explicit example in (26), the separating functional is $\Phi=W_{12}+10^{11}B+L_{12}G_{12}$, with the last coefficient chosen by compactness as in the proof of Theorem 1.2. Below are the coefficients of its three constituent linear forms on the independent coordinates in (1). Each column acts on the entire vector $g$, with $g_{1,0}=1$.

各行的三个数依次是 $g_{m,n}$ 在三个线性型中的系数。取 $s=1,u=x$，把 $[2(1+x+x^2)]^m[-x(1+x)]^n$ 代入 (11)、(15)、(27) 即可复算。这里展示的是十二阶以内的投影。证明符号约束所用的高阶等式没有截断。

| $k$ | $(m,n)$ | $W_{12}$ | $B$ | $G_{12}$ |
| ---: | ---: | ---: | ---: | ---: |
| 2 | $(1,0)$ | 0 | 1 | 1 |
| 3 | $(0,1)$ | 0 | 0 | 0 |
| 4 | $(2,0)$ | 0 | -52 | -54 |
| 5 | $(1,1)$ | 0 | 0 | 0 |
| 6 | $(3,0)$ | 0 | 964 | 1068 |
| 6 | $(0,2)$ | 0 | 0 | 0 |
| 7 | $(2,1)$ | 1536 | 0 | 0 |
| 8 | $(4,0)$ | 120320/3 | -7488 | -9416 |
| 8 | $(1,2)$ | 2624/3 | 0 | 0 |
| 9 | $(3,1)$ | -147968/3 | 0 | 0 |
| 9 | $(0,3)$ | -1216 | 0 | 0 |
| 10 | $(5,0)$ | -661504 | 20736 | 35712 |
| 10 | $(2,2)$ | -15616 | 0 | 0 |
| 11 | $(4,1)$ | 609280 | 0 | 0 |
| 11 | $(1,3)$ | 15232 | 0 | 0 |
| 12 | $(6,0)$ | -3465216 | 0 | -41472 |
| 12 | $(3,2)$ | -79872 | 0 | 0 |
| 12 | $(0,4)$ | -2304 | 0 | 0 |

## Evidence · 审计记录

The [combined record](lean/audit/combined.txt) at `d4b88d5e18fff4218c86fd714b3321246e7b2e77` was followed by incremental compilation of the 53-module import closure of [Solution][solution] at `4550d2f686b7a741e321cb2bc72a9f647e151ec8`. The [separate audit][audit] at `7bc5859ece548d5f941d6ba10fc0d2238e63f9c1` records 45 transitive axiom checks, including the exact negative theorem. The only axioms reported for it are `propext`, `Classical.choice` and `Quot.sound`.

The [Comparator report](lean/audit/comparator.json) at `85018c89ee7e7901812c7023ab605da4616a66f4` recorded **accepted** on 12 December 2026 at 04:29:59 UTC. The run used a separately [exported solution](lean/audit/export.json) from the trusted incremental build and no sandbox on macOS. The report records successful challenge build and export, statement comparison, axiom check and the default Lean kernel check. Its own solution build and export are marked skipped. The [source manifest](lean/audit/solution.sha256) contains 53 modules and five verification inputs. The supplementary branch was outside this target.

Comparator 对锁定的合取命题否证给出 **accepted**，只运行默认内核。此次核验使用受信增量构建的独立导出，未启用沙箱。补充入口的 [55 项传递公理检查](lean/audit/SupplementAudit.txt)与主否证分开。匿名副本的说明链接替换及可复现范围见 [Lean 说明](lean/README.md)。

The final source and audit snapshot is `dfbbdc6986c2abdbcf423a55c85132bacded8a5c`. The [supplement](lean/output/Supplement.lean) compiled at 04:36:40 UTC. Its [separate audit](lean/audit/SupplementAudit.txt) at 04:37:06 UTC records 55 transitive axiom checks, including the quantitative weight bounds, the unconditional counterexample, and strict inclusion. The two audits cover 100 distinct declarations. Each reported dependency list contains only the same three standard axioms. The [supplement manifest](lean/audit/supplement.sha256) covers the 76-module import closure and six auxiliary inputs. No comparison result is claimed for the supplement.

[challenge]: lean/input/comparator/lean/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Refutation/Challenge.lean
[definition]: lean/output/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Definition.lean
[solution]: lean/output/Solution.lean
[audit]: lean/audit/Audit.txt
[supplement]: lean/output/Supplement.lean
[bound]: lean/output/ScalarHull/Bound.lean
[exposure]: lean/output/ScalarHull/Exposure.lean
[compact]: lean/output/ScalarHull/Compact.lean
[interpolation]: lean/output/ScalarHull/Interpolation.lean
[face]: lean/output/ScalarHull/Face.lean
[scale]: lean/output/ScalarHull/Scale.lean
[hull]: lean/output/ScalarHull/Hull.lean
[rational]: lean/output/ScalarHull/Rational.lean
[geo]: lean/output/ScalarHull/GeometricWave.lean
[feasible]: lean/output/ScalarHull/Feasibility.lean
[witness]: lean/output/ScalarHull/Witness.lean
[gram]: lean/output/ScalarHull/Gram.lean
[gramleg]: lean/output/ScalarHull/GramLegendre.lean
[leg]: lean/output/ScalarHull/Legendre.lean
[angle]: lean/output/ScalarHull/StringPairAngle.lean
[pair]: lean/output/ScalarHull/StringPair.lean
[triangle]: lean/output/ScalarHull/Triangle.lean
[apply]: lean/output/ScalarHull/TriangleApply.lean
[limit]: lean/output/ScalarHull/InvariantLimit.lean
[tower]: lean/output/ScalarHull/Tower.lean
[positive]: lean/output/ScalarHull/Positive.lean
[weight]: lean/output/ScalarHull/StringWeightAll.lean
[one]: lean/output/ScalarHull/StringWeightOne.lean
[inclusion]: lean/output/ScalarHull/Inclusion.lean
