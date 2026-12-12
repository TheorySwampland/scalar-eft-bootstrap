# A three-mass counterexample to convex hull exhaustion for scalar EFT moments

**标量 EFT 矩空间中闭凸包穷尽性的三质量反例**

| Document · 文档 | 中文 | English |
| --- | --- | --- |
| Full paper · 论文全文 | [18 页 PDF](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [19-page PDF](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance · 重要性说明 | [2 页 PDF](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [2-page PDF](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

[Proof map · 证明映射](mapping.md) · [Prior work · 相关工作](comparison.md) · [Formal source · 形式化源码](lean/README.md) · [Notice · 来源与许可](NOTICE.md)

## Result · 结论

Theorem 1.2 gives a raw feasible vector outside the closed convex hull of all rescaled limiting maximizers in the [specified moment problem][atlas]. Its squared masses are $1,2,3$. Equations (19)–(26) give the example and the first separating bound. Equations (27)–(29) reduce the required coefficient degree to twelve. The sign proof uses all orders. Theorem 6.1 independently gives $\beta_\mu>(\mu+2)/(4\mu+2)>1/4$ for every finite $\mu>1$. A common marked pair gives $\beta_\mu\ge360/719$ for $1<\mu\le2$.

定理 1.2 的反例用同一个概率测度满足每一阶的绝对可积性和矩方程。即使取遍所有阈值、全部极限最优点与所有有限向上缩放，再作有限凸组合和逐系数闭包，仍无法得到该反例。反例中的参数已明确给出。面外分离所需的一个系数由紧性选取。任何原始谱表示在三个质量上均须有无限多个自旋。结论仅涉及四维二次减除的形式矩问题，未把它与特定解析振幅类等同。

[Comparator accepted](lean/audit/comparator.json) the exact negation of the conjunction with the default Lean kernel, using a separately exported proof without sandboxing. The [main audit](lean/audit/Audit.txt) lists 45 transitive axiom checks. Strict inclusion and the positive-weight bounds were compiled and [audited separately](lean/audit/SupplementAudit.txt), with 55 further checks. The explicit degree-twelve separation and the assertion about all raw representations are proved in the text.

[验收报告](lean/audit/comparator.json)只接受原题合取命题的否证。原核验用单独导出的解答与默认 Lean 内核，未启用沙箱。正权、无条件反例和严格包含另行编译并通过[补充审计](lean/audit/SupplementAudit.txt)。十二阶分离及任一原始表示在每层均须有无限多个自旋的结论为纸面推论。

## Review · 审阅

The directory is self-contained apart from external toolchains and pinned software dependencies. Its relative links work without the original checkout. The [inventory](SHA256SUMS) covers the distributed files other than itself. From the root of this directory, the following read-only commands need Python 3.11 or later and Poppler tools `pdfinfo`, `pdftotext` and `pdffonts`. A local Python interpreter can replace `uv run --no-project python`.

```sh
uv run --no-project python -B script/arithmetic.py
uv run --no-project python -B script/check.py
```

* [Arithmetic](script/arithmetic.py) checks the mixed-moment bounds, the signs of the explicit parameters, all six symmetric three-mass matrix units in 546 dispersive coefficient comparisons, the two forward tests, all 18 entries of the [degree-twelve coefficient table](mapping.md), 336 rational interpolation samples and the unit-spacing bound. Only finite identities are tested.
* [File check](script/check.py) verifies the [review file inventory](SHA256SUMS) and reads the [PDF digests](output/pdf/SHA256SUMS), embedded fonts, metadata, link targets, [source digests](lean/source.tsv), dependency revisions, licence texts and the retained audit output. It does not invoke a theorem prover.

两条命令都不运行 Lean。算例只用于检查有限公式与常数，极限和全阶结论由论文证明。形式化材料的版本、原题模板、匿名化差异及独立重建命令见 [Lean 入口](lean/README.md)。

## Typesetting · 编译

The four entries use XeLaTeX. They share the [layout](tex/layout.tex), the bilingual [article](tex/article.tex) with a common [bibliography](tex/reference.tex), and the bilingual [significance text](tex/significance.tex). Each PDF is monolingual. Install a full TeX Live with XeTeX, xeCJK, STIX Two Text and Math, Libertinus Sans, Inconsolata and Fandol. The local theorem style is optional. The portable branch uses `amsthm`. No bibliography processor, custom fonts or network access are needed once TeX Live is installed.

For an independent build, run these commands in a fresh copy so the archived PDF digests remain available for comparison.

```sh
sh script/build.sh
uv run --no-project python -B script/check.py --rebuilt
```

单份编译可用 `sh script/build.sh paper-zh`，也可选 `paper-en`、`significance-zh` 或 `significance-en`。默认使用 `latexmk -xelatex`。若现有 `latexmk` 配置已按文件头选择引擎、切换至源文件目录并将产物写入 `.aux`，可设置 `TEX_NATIVE=1`。有共享排版锁的 macOS 环境可将 `TEX_LOCK` 设为该锁文件路径。脚本对每份文档分别执行一次带锁命令。

The review build used TeX Live 2025 and a fixed source date. Other installations may change pagination and file digests. The `--rebuilt` option checks the new build logs, PDF copies, citations and bilingual numbering without requiring the archived file hashes. The `--typeset` option also requires those hashes. Intermediate logs and SyncTeX files are local only.

[atlas]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/102-scalar-eft-moment-convex-hull.md
