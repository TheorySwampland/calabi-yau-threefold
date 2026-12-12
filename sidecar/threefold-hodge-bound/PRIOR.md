# Source and scope · 文献与适用范围

Checked on 12 December 2026 UTC. The comparisons below concern stated hypotheses, conclusions and the parts of the proofs used in the paper. They do not certify all of the cited works. No public proof or counterexample with the exact unrestricted quantifiers was identified in this search. This is a report of the search, with no priority claim.

核对日期为 2026 年 12 月 12 日（UTC）。核查对象包括题面及其修订、实际 PDF 或 TeX 中的定理、相关研究和公开形式化目录。检索可能漏掉不同命名、未公开或尚未收录的工作。结论的证据层次见[证明对照](MAP.md)。

## Problem · 原题

The *Theoretical Physics Research Atlas*, Problem 2, *Uniform boundedness of Hodge numbers for projective CY₃s*, was consulted at revision `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`. The entry has Git blob `4ad6a0e36817a171b6de7be5309ebd0bae21e175`. The last change to that entry, `2488fbb697a7dd542e85dccd35baa1ad87614cc2`, was dated 8 October 2026. The source repository is private. The full proposition is stated in §1 and can be read independently. The fixed copy and earlier inputs agree on the proposition. No subsequent erratum changing the proposition was located in the file history, the Atlas review material or the issue search.

原题要求一个与三维簇无关的非负整数，既不要求有效性也不要求最优值。存在某个辅助极化、另取光滑射影 flop 模型和通过变形选取非常一般纤维都是证明中的选择。它们没有加入全称量词的前提。题面文件的 SHA-256 为 `b1ef0bd514ec116105ebda608345585e0b39d527adaebc2c0936b08883b39207`。

## Mathematical literature · 数学文献

| Fixed text · 固定文本 | Scope and role · 范围与用途 |
| --- | --- |
| [Engel–Filipazzi–Greer–Mauri–Svaldi, 2507.00973v1](https://arxiv.org/pdf/2507.00973v1), Definitions 2.1 (CY), 2.10, Corollaries 1.2 and 8.3 | Boundedness in families for fibred Calabi–Yau threefolds. The smooth class here satisfies (CY) by Hodge symmetry. The stronger condition on every quasi-étale cover is unnecessary. 本文用有纤维化的光滑射影模型，结合 [Batyrev](https://arxiv.org/abs/alg-geom/9710020v2) 把 Betti 界传回。 |
| [K. Xu, 2611.30618v1](https://arxiv.org/pdf/2611.30618v1), Lemma 2.1, Theorems 1.1, 1.3 and 1.4 | The [record](https://arxiv.org/abs/2611.30618v1) and PDF have different titles. The PDF states a finite-marked-chamber result in 1.3, a bigness criterion in 1.4 and a conditional global statement in 1.1. Only the transverse curve-centre calculation in Lemma 2.1 is used in the proof, with details in §4. 标记是同一数值空间中的标记。本文没有假设室数有限，也不依赖 Integral Anosov 猜想。 |
| [S. Filipazzi and F. Xu, 2607.27048v1](https://arxiv.org/pdf/2607.27048v1), §1.1.1 and Theorem 1.2 | Their Hodge-bundle integrality theorem bypasses an estimate for the middle Betti number of a threefold fibre. 此处只比较问题范围，不由整性反推 Betti 数界。 |
| [A. Kanazawa, 2609.17513v3](https://arxiv.org/pdf/2609.17513v3), Theorem 5.10 | For a very ample polarization of degree $d$ the bounds concern $h^{1,1}-h^{2,1}$. The Atlas links v1. The version used for comparison here is v3, dated 16 November 2026. 使用新版的定理编号，保留非常充沛性与次数依赖。 |
| [G. Mboya, 2608.21934v1](https://arxiv.org/abs/2608.21934v1) and [S.-J. Lee, 2611.37923v1](https://arxiv.org/abs/2611.37923v1) | The former treats quartic K3 fibrations in scrolls. The latter reviews explicit bounds for sectors associated with elliptic compactifications. 两者都有额外几何结构，不能把其中的分类或场数上界当成原题的常数。 |
| [T. W. Grimm, hep-th/0507153v3](https://arxiv.org/pdf/hep-th/0507153v3), §2.1, (2.5)–(2.7) | Geometric interpretation of the Kähler and complex structure parameters. 重要性说明区分实维数和复维数，没有断言稳定化后仍有同样多的无质量场。 |

The [bibliography](tex/reference.tex) lists the sources used in the proof. For Kawamata–Viehweg vanishing the applicable statement is [Fujino, Theorem 1.2](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv2.pdf), version 0.03 of 3 May 2026. On a projective klt threefold with trivial canonical divisor it applies to the big and nef Cartier divisors in §§2, 4 and 5. For threefold log abundance the bibliography includes [Matsuki's correction](https://arxiv.org/abs/math/0302360v1). The numerical comparison for minimum volume uses the equality case in [Boucksom–Favre–Jonsson, Theorem D](https://arxiv.org/pdf/math/0608260v2). For bounded cubes one uses [Birkar, Corollary 1.6](https://arxiv.org/pdf/2006.11238v2) with zero boundary and an integral big and nef divisor. [Liu, Theorem 1.2](https://arxiv.org/pdf/1809.00481v1) gives generation in degrees four and five. The orbifold Chern inequality is [Graf–Kirschner, Proposition 6.9](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=26).

技术性引文的两个细节值得说明。第 7 节的标记理想主化用 [Włodarczyk 的定义 2.1.3 与命题 3.0.8](https://arxiv.org/pdf/math/0401401v1)，须保留已生成开集。第 8 节用 [Dinh–Nguyên 的定理 B、C](https://arxiv.org/pdf/math/0501449v2) 得到混合硬 Lefschetz 同构和正交直和，再变形到普通 Kähler 情形确定符号。实原始 $(1,1)$ 上原交数为负，$(2,2)$ 上为正，与 [Li 式 (2.2)、定理 2.2](https://arxiv.org/pdf/1501.07654v1#page=4) 一致。这一写法无须依赖不同文本中对符号因子的排印约定。

## OpenAI · 证明归属

Both source trees are fixed at [OpenAI Math Release `231fff3d`](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md). The corresponding preprint dates are 3 and 5 October 2026. The public file versions were compared with the source record and the PDFs. The issue and literature searches did not identify a later correction to the particular passages used here. The [release itself](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/README.md) cautions that unformalized results can contain errors.

* [Uniform Pluricanonical Iitaka Fibrations, §6.4](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026/build/sections/scalar.tex). The thickened-fibre count (6.14) motivates the second inequality in Lemma 2.1. The paper gives its own count on the incidence family. 第一条不等式使用同一族上的两次消失阶传递。这里不预设该预印本的链纤维化或高维归纳结论。
* [Hodge structure, §3](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/hodge.tex) and [diagonal estimate, §4](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/diagonal.tex). OpenAI's Lemma 4.1 assumes a canonical projective $n$-fold with integral principal canonical divisor, an ample rational $h$ of volume in $[1,2]$ and a **strict** very general lower bound $\epsilon(h;x)>c>0$. It bounds the rank of the smallest rational Hodge substructure containing the top forms on a resolution. 本文在光滑三维情形重述证明。伸长度量估计、例外平面的纤维积分、对角线系统及局部充沛模型比较均归于该预印本。它们在第 10 节再次发挥作用。
* [General rank theorem, §5](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026/build/sections/rank.tex). Theorem 5.1 requires, among other hypotheses, rational connectedness of smooth resolutions of every lower-dimensional positive-dimensional rational image. The proof here does not infer that condition from the absence of a fibred flop model. 先前在该定理假设下的中间上同调推论已使用一般变形。本稿用三维正性与光滑对角线证明替代该秩输入，也不把最高型子结构的界直接用于 $H^2$。
* [Maximal multipoint Seshadri constants](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Maximal-Multipoint-Seshadri-Constants-in-Higher-Dimensions-October-5-2026) concern sufficiently large point counts for a given polarization. The paper needs a prescribed count varying with the volume and uses [Küchle's explicit lower bound](https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf#page=4) instead. The [scope of the associated formal release](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/docs/039.md) includes the surface result. 不将多点渐近结论当成无条件的三维单点正性界。

## Search boundary · 检索边界

* The [OpenAI formal list](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/formalization.yaml) and [Hodge filtration module](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/Analysis/HodgeTheory/Decomposition/HodgeFiltration.lean) were checked separately from the paper releases. The module works with a smooth projective presentation. A decomposition theorem alone gives no uniform dimension bound across the input varieties.
* The [Anthropic formal-math list](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md) had six listed projects at `6bb031d7`. The search included the collection and the terms `CalabiYauThreefold`, `uniform_hodge_bound` and `Calabi Hodge threefold` across the three code collections.
* In [Google DeepMind PaperLib](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md), the [threefold Hodge diamond](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/AlgebraicGeometry/CalabiYau/Quintic/HodgeWall.lean) takes the two Hodge numbers as parameters. The [Hodge decomposition](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Geometry/Riemannian/HodgeDecomposition.lean) and [Ricci-form result](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/Geometry/ComplexGeometricAnalysis/CalabiYau.lean) address background questions. The [open catalogue](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json) had 24,807 entries in the checked snapshot. The title check included Calabi–Yau, Hodge numbers, Picard number or rank and flop chambers. No compilation or axiom audit of these projects was undertaken.
* The Hexagon catalogue was queried for [Calabi](https://hexagonmath.org/search?q=Calabi), [Hodge numbers](https://hexagonmath.org/search?q=Hodge%20numbers), [Picard number](https://hexagonmath.org/search?q=Picard%20number), [Picard rank](https://hexagonmath.org/search?q=Picard%20rank) and [threefold](https://hexagonmath.org/search?q=threefold). The searches returned 7, 5, 2, 1 and 18 entries respectively, with overlaps. For example, [derived invariance for fourfolds](https://hexagonmath.org/2609.00104v1) has a different dimension and quantifier. These result counts are time-dependent.
* Scholarly title, abstract and text searches included uniform Hodge and middle Betti bounds, Picard-rank bounds, marked flop chambers, corrections and errata. A class with a fibration, a fixed very ample degree or a fixed Hodge pair does not by itself cover Problem 2.

以上检索未发现可直接代入原题的公开全证或反例。尤其不能将输入给定的 Hodge 数、某一簇上的 Hodge 分解、单独的 Ricci 形式定理或其他维数的不变性结论记作本题的 Lean 验证。检索只反映这些材料在核对时的状态。

## Fingerprint · 文件指纹

The following SHA-256 digests identify the actual PDF files consulted, and the JSON catalogue where indicated. The articles and databases are obtained from the linked sources and are not part of this package.

| Source | SHA-256 |
| --- | --- |
| OpenAI, Iitaka | `88c226e29ee72119478882f48b674d5bd0d4813a331dfa35067fef758e0e4df8` |
| OpenAI, semi-log-canonical | `588f61707a03040f0265823b76aa32e17f238bfed772f79bdcd8f9867746a126` |
| 2507.00973v1 | `f15d20626f103938e81a3af9732a3b3744b3477e71e4325ddc23ce21641ddf6c` |
| 2611.30618v1 | `6f1a6eed4929be5fc8c6ba6ab61aa673b7b9474d637b39061f71d32ef7a201d8` |
| 2609.17513v3 | `6c3985aa6ca7a1b841c9976d2b9e540c655b4afad657bfc822ccb7cf298fd3ab` |
| 2607.27048v1 | `53f9ca5775d6428da56c6c461013eab539e07b04f90437d6201ddd930c2efc15` |
| Fujino, version 0.03 | `900325db1b2ac237388ba4136c7e482922334bf0edc84ed506a2326b0a50e952` |
| DeepMind catalogue | `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec` |
