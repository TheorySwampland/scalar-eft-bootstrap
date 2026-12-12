# Formal proof · 形式化材料

The [proof map](../mapping.md) records the mathematical scope and the checks actually completed. The files here are a standalone source copy for private review. The typeset proofs do not require this software.

| Entry · 入口 | Purpose · 用途 |
| --- | --- |
| [Definition][def] | Common predicate for the affirmative and negative statements. |
| [Solution](output/Solution.lean) | The original negation of the conjunction. It takes positivity at threshold two from the assumed conjunction. |
| [Supplement](output/Supplement.lean) | The independent positive-weight construction and the conclusions about the individual clauses. |
| [Audit](output/Audit.lean) · [SupplementAudit](output/SupplementAudit.lean) | Separate type and transitive axiom queries. See the [45 main checks](audit/Audit.txt) and [55 supplement checks](audit/SupplementAudit.txt). |
| [Original negative reference][ref] | A separate comparison input. Its `sorry` is part of the reference template. No proof module imports it. |
| [Source ledger](source.tsv) · [licence notice](../NOTICE.md) | Recorded input digests, anonymous review digests, external sources and licensing. |

## Recorded evidence · 留存证据

[合并文件记录](audit/combined.txt)与[分文件审计记录](audit/Audit.txt)给出主否证的实际类型与公理依赖。主入口的依赖闭包共有 53 个模块，包括一个题面定义、27 个 Tau Ceti 文件和 25 个本地模块。补充入口另用 23 个模块，已经单独编译并核对传递公理。完整的核验范围以[映射](../mapping.md)为准。

The review sources and records are pinned to `dfbbdc6986c2abdbcf423a55c85132bacded8a5c`. The [supplement manifest](audit/supplement.sha256) covers all 76 proof modules, both audit files and the four configuration inputs. The main comparison was recorded at `85018c89ee7e7901812c7023ab605da4616a66f4`. Its proof sources were compiled at `4550d2f686b7a741e321cb2bc72a9f647e151ec8`. Subsequent changes to the separate supplement leave the main import closure unchanged. The locked reference comes from `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`.

The [original comparison report](audit/comparator.json) records acceptance of the exact negation with the default Lean kernel. It was run on macOS without sandboxing. The solution had already been incrementally built and exported. The comparison process skipped its own solution build and export, built and exported the reference declaration, and checked the statements and axioms. See the [input digests](audit/solution.sha256), [export receipt](audit/export.json) and [toolchain header](audit/export-header.json). The 272,352,303-byte binary export is not packaged. The digests in that receipt are records of the original run.

原报告的验收目标只有合取命题的否证。补充入口、论文的显式参数、十二阶分离和任意原始表示的性质均不在该目标内。原验收使用增量构建结果与单独导出的解答，只使用默认内核，未启用沙箱。

The [source ledger](source.tsv) gives SHA-256 digests before and after packaging. The archived solution and supplement manifests refer to the first column of digests. The read-only check matches these to the second column, allowing the single documented change below. The only changed source line is a documentation link in [Definition][def]. That link has been replaced by the number of the same Atlas problem and the revision identifier. The full mathematical definitions are included. The post-comment text, all imports, every definition, theorem and proof, the comparison fixture, configuration and lockfile are unchanged. The compiler records refer to the original source bytes. No new verification run was performed on the copy.

匿名版只将 [Definition][def] 文件头的一条文档链接换为题号和原版本的文字引注。前后摘要分列，题面声明、证明和依赖版本不变。留存记录针对原始字节。稿件整理时没有重新运行 Lean。

## Reproduction · 独立重现

A reader can check the recorded files without invoking Lean. From this directory, with Python 3.11 or later, Poppler and `uv` available, run

```sh
uv run --no-project python -B ../script/check.py
```

For a fresh build, keep the directory structure including both `input` and `output`. Use [Lean 4.37.0-rc1](output/lean-toolchain), elan and the [Lake manifest](output/lake-manifest.json). The first installation needs access to the toolchain and the pinned public dependencies. No local package overrides or original checkout are required. From this directory the main build and type audit are

```sh
cd output
export LEAN_NUM_THREADS=1
elan toolchain install "$(cat lean-toolchain)"
lake exe cache get
lake build Solution
lake env lean -j1 -DautoImplicit=false -DrelaxedAutoImplicit=false Audit.lean
```

The separate supplement can be built from the same directory.

```sh
lake build Supplement
lake env lean -j1 -DautoImplicit=false -DrelaxedAutoImplicit=false SupplementAudit.lean
```

The [comparison configuration](output/comparator.json) names one theorem, `ResearchAtlas.Atlas0102ScalarEftMomentConvexHull.Refutation.not_scalar_moment_hull_exhaustion`. The permitted axioms are `propext`, `Classical.choice` and `Quot.sound`. To reproduce the comparison independently in a supported Linux environment, use a clean copy accessible to the default sandbox, with the sibling input directory readable. From `output` the command is

```sh
LEAN_NUM_THREADS=1 lake comparator --json
```

命令按读者独立重建所需列出。默认构建只取 `Solution`。补充入口与审计文件分别执行，比较目标只有原题的否命题。参考模板与解答使用相同命名空间，不能把两者一同导入。构建产物、依赖缓存和系统配置均未打包。

[def]: output/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Definition.lean
[ref]: input/comparator/lean/ResearchAtlas/Atlas0102ScalarEftMomentConvexHull/Refutation/Challenge.lean
