# Uniform bounds for the Hodge numbers of projective Calabi–Yau threefolds

**射影 Calabi–Yau 三维簇的 Hodge 数统一界**

**Proposed proof for independent review · 供独立审阅的候选证明**

One integer $B\ge0$ is sought for all smooth connected complex projective threefolds $X$ with $K_X\simeq\mathcal{O}_X$ and $H^1(X,\mathcal{O}_X)=H^2(X,\mathcal{O}_X)=0$, bounding $h^{1,1}(X)+h^{2,1}(X)$. The manuscript addresses the full class. It gives no effective value of $B$ and makes no claim of priority or formal verification.

定理 1.1 针对理论物理研究图谱第 2 题（版本 `a722fedb`）的全部量词，不限制极化、次数、基本群或纤维化。一般情形的论证已写全，尚待独立专家审阅。没有已编译的 Lean 解答或 Comparator 验收记录。

## Reading guide · 阅读入口

| Document · 材料 | 中文 | English |
| --- | --- | --- |
| Paper with bibliography · 论文全文 | [PDF · 35 页](output/pdf/paper-zh.pdf) · [TeX](tex/paper-zh.tex) | [PDF · 39 pages](output/pdf/paper-en.pdf) · [TeX](tex/paper-en.tex) |
| Significance · 重要性说明 | [PDF · 2 页](output/pdf/significance-zh.pdf) · [TeX](tex/significance-zh.tex) | [PDF · 2 pages](output/pdf/significance-en.pdf) · [TeX](tex/significance-en.tex) |

The two papers have matching section, theorem and equation numbers and share a 33-entry bibliography. For the middle Betti bound read Lemmas 2.1 and 3.1–3.5. For the Picard bound, start with the two comparison diagrams in §7. The construction requires the uniform surface estimate (4.1), the fibre statement (5.1) and the incidence argument in §6. The sum over exceptional divisors is estimated in §§8–9. The order of the two limits is visible in (10.7).

两版论文章节、定理与公式编号相同，共用 33 条参考文献。建议重点审读第 6 节在例外曲面上的两次截交、第 7 节几何泛纤维上的固定部分等式 (7.4)，以及第 9 节两种推前和按曲面像分组的求和。中间 Betti 数与 Picard 数的论证在最后才合并。

* [Proof and evidence · 证明与证据对照](MAP.md) connects each section to its hypotheses and distinguishes the comparison statement from a verified solution.
* [Source and scope · 文献与适用范围](PRIOR.md) identifies the versions, earlier results, OpenAI inputs and search limits.
* [Attribution and permission · 来源与许可](NOTICE.md) records adaptations, AI assistance and the [upstream licence](license/OpenAI.txt).

## Reproduction · 独立复现

The directory is self-contained apart from a TeX installation. No network access, parent project, private file, bibliography processor or proof assistant is needed to typeset it. The supplied PDFs use TeX Live 2025, XeLaTeX, `latexmk` 4.87, STIX Two Text and Math, Libertinus Sans, Inconsolata and Fandol. Use the [shared preamble](tex/style.tex) and [diagram definitions](tex/diagram.tex) with the included chapters. The optional `yurie-thm` package has an `amsthm` fallback. The [references](tex/reference.tex) are typeset directly.

在本目录执行以下命令。第一条核对原始文件与双语结构，第二条依次编译四个入口到 `tex/.aux/`，第三条核对随附 PDF 及新生成的日志、引用编号、嵌入字体和匿名元数据。编译不会覆盖审阅版。

```sh
uv run --no-project python -B check.py
./build.sh
uv run --no-project python -B check.py --pdf --build
```

Python 3.10 or later with only the standard library suffices. Where `uv` is unavailable, replace `uv run --no-project python -B` by `python3 -B`. The two flags for PDF and build inspection require Poppler's `pdfinfo`, `pdftotext` and `pdffonts`. To build just one entry use `./build.sh paper-en` or another stem from the table. On an installation where `latexmk` reads the engine directive, `./build.sh --magic` uses that configuration. For a shared macOS TeX queue set `TEX_LOCK` to its lock file before invoking the script. The script locks one document at a time.

[文件清单](MANIFEST.sha256)固定交付内容，[PDF 校验值](output/pdf/SHA256SUMS)指向本次交付的字节。不同字体、引擎、驱动或定理环境可能影响字节和页码。检查程序按顺序比对陈列式的数学内容，按段比较行内公式及出现次数，并核对标签、引文、双语编号和中文正文用字的提取顺序。它不判定证明是否成立。

To reproduce the anonymous folder, choose a destination that does not exist yet. For example, run `uv run --no-project python -B check.py --export output/review`. Only the files named in the manifest and the manifest itself are copied. Local build files and version-control history are excluded. The copy can be checked and built by the same commands.

For a single anonymous file, run `uv run --no-project python -B check.py --archive output/review.zip`. This writes the same 47 files under `threefold-hodge-bound/` with fixed ZIP headers. Both export options create new destinations and refuse to overwrite existing ones.

若需交付一个独立文件，可用上面的 `--archive` 命令打包。解压后从包内的 `README.md` 开始。目录导出与 ZIP 导出都只读取清单指定的文件及清单本身，不收录工作目录中的其他内容。
