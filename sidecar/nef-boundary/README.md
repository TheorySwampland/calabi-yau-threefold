# Rational nef boundary classes and reachable endpoints of Calabi–Yau threefolds

**Calabi–Yau 三维簇的有理 nef 边界与可达终点**

Anonymous review copy · 匿名审阅稿 · 12 December 2026

| Document · 材料 | 中文 | English |
| --- | --- | --- |
| Paper with bibliography · 论文全文与参考文献 | [PDF · 25 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 28 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance · 重要性说明 | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

## Claim · 主张

The proposed proof treats smooth connected complex projective threefolds $X$ with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Theorem 1.1 asserts that if $\rho(X)>1$, the nef boundary of this model contains a nonzero rational class. Theorem 1.3 concerns crepant birational morphisms $X\to Z$ to normal projective Gorenstein canonical threefolds with $K_Z\sim0$. If every nonzero rational nef Cartier class of $Z$ is ample, either $\rho(Z)=1$ or the map is the resolution of the Klein quotient. The argument is submitted for independent mathematical review.

第 1.1、1.3 定理分别讨论原光滑模型和实际可达的奇异目标。后者的秩指 Cartier 秩。Klein 商的目标秩为三、光滑来源秩为二十四。两个定理均不假设数值半丰沛性。论文不另行主张 Hodge 数上界，也不把经过 flop 的模型视作自动变形等价。

**The deformation question remains open in this manuscript.** Theorem 10.1 records what can be obtained by contracting big classes alone. Theorem 10.2 explains the extra inputs for a reduction of Problem 56. In particular, no uniform bound on primitive ample Cartier cubes of reachable rank-one targets has been proved here.

**本文未解决第 56 题。** 从非大有理 nef 类得到纤维化另需 (S)，纤维化情形用 (F)。即便采用这两项输入，还缺 (V) 所要求的秩一原始立方界。论文的数学结论未经 Lean 形式化证明或 Comparator 验收。

## Reading guide · 阅读顺序

* For the smooth theorem, read §§1–5 and the first two subsections of §6. The monotonicity in Lemma 2.4 avoids both the descent argument and the analysis of singular targets.
* 对一般终点，先看式 (1.4)。第 7 节处理混合次数为零的 Weil 素除子。第 8 节给出三次端点需要的次数下界，回接第 4 节。第 6.3 节和第 9 节中两种第二陈类的区别至关重要。
* [Proof and evidence](MAP.md) · 结论、依赖关系及形式化状态
* [Literature and version](PRIOR.md) · 原题、既有结果、勘误与关联稿
* [Attribution and permission](NOTICE.md) · 数学来源、人工智能辅助与[上游许可](license/OpenAI.txt)

## Reproduction · 独立复现

The package contains the TeX inputs and the [shared bibliography](tex/reference.tex). A full TeX Live installation with XeLaTeX, `latexmk`, STIX Two Text and Math, Libertinus Sans, Inconsolata and Fandol suffices. The review copies used TeX Live 2025 and `latexmk` 4.87. The [preamble](tex/style.tex) uses `yurie-thm` if present and supplies an `amsthm` fallback. There is no network, private repository, external bibliography file or proof assistant requirement.

在本目录依次核对随附材料、编译、检查新输出。编译写入 `tex/.aux/`，保留 `output/pdf/` 中的审阅版。四个入口依次编译。若只编译一份，可用 `./build.sh paper-zh` 等命令。

```sh
uv run --no-project python -B check.py --pdf
./build.sh
uv run --no-project python -B check.py --build
```

Python 3.10 or newer with its standard library is sufficient. Without `uv`, substitute `python3 -B` for `uv run --no-project python -B`. PDF checks need Poppler’s `pdfinfo`, `pdffonts`, `pdftotext` and `pdfdetach`. If `latexmk` is locally configured to honour the engine directive, `./build.sh --magic` uses that setting. For a shared macOS installation, set `TEX_LOCK` to the lock file before running the script. It takes one lock per document.

[清单](MANIFEST.sha256)固定本版全部匿名文件，[四份 PDF 的摘要](output/pdf/SHA256SUMS)固定本次交付字节。字体、引擎、定理样式和驱动版本可改变页码与字节。检查程序核对源文件、成对公式、引文定位、编号、日志、字体、中文文本顺序、元数据和链接。它不能判定数学证明是否成立。

## Export · 匿名导出

Create a new directory or a single ZIP using either command. Both read only the listed files and the manifest. Existing destinations are preserved. ZIP entries have fixed headers and contain no repository history or typesetting intermediates.

```sh
uv run --no-project python -B check.py --export output/review
uv run --no-project python -B check.py --archive output/review.zip
```

两种方式均要求使用尚不存在的目标。解压后从本说明开始，在独立目录中可执行同样的检查和编译。
