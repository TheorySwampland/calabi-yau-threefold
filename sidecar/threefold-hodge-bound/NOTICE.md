# Attribution and permission · 来源与许可

This is an anonymous review copy. AI systems were used to develop, write, translate and check the argument. The two earlier OpenAI manuscripts below are mathematical sources in their own right. No public licence for the new paper, translations or accompanying tools is granted here. This copy carries no endorsement by any cited institution or author.

本材料供匿名审阅。论证发展、写作、翻译和检查均使用了人工智能。下列两篇 OpenAI 预印本各自提供了应明确归属的数学方法。本说明没有为新稿、译文或配套工具另行指定公开许可，也不代表被引机构或作者对本文的认可。

## Mathematical source · 数学来源

* [OpenAI, *Uniform Pluricanonical Iitaka Fibrations*, 3 October 2026](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-Pluricanonical-Iitaka-Fibrations-October-3-2026). Section 2 adapts the count of sections on a thickened fibre in §6.4, formula (6.14), to the normalization of a covering incidence. The chain-fibration construction and the general scalar theorem of that paper are not assumed.
* [OpenAI, *Uniform indices for semi-log-canonical log Calabi–Yau pairs*, 5 October 2026](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Uniform-indices-for-semi-log-canonical-log-Calabi-Yau-pairs-October-5-2026). Section 3 specializes and expands the arguments of Lemmas 3.1, 3.2 and 4.1 to smooth threefolds. Sections 5, 7 and 10 reuse the diagonal system, model comparison, fibre estimate and stretching bound. Both language versions rewrite the proofs with the hypotheses, constants and notation used here. Theorem 5.1 of that preprint is not an input.
* The two works are cited at revision `231fff3d84657fd4e36282e32c099d048bbe6b68`. The [repository licence](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/LICENSE) is included unchanged as [license/OpenAI.txt](license/OpenAI.txt), with Git blob `261eeb9e9f8b2b4b0d119366dda99c6fd7d35c64`. This is the upstream Apache License 2.0. The supplied TeX is a separate bilingual exposition. No upstream PDF, source tree or Lean module is bundled.
* [Theoretical Physics Research Atlas, Problem 2](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/02-calabi-yau-threefold-hodge-bounds.md) is credited for the problem. Its editorial material and external verification files are not redistributed. The [bibliography](tex/reference.tex) identifies the other mathematical sources.

第 2 节把第一篇的加厚计数移到覆盖族的关联簇上。第 3 节详写第二篇的光滑三维特例，后续各节继续使用其中的对角线、模型比较和范数方法。两版均重新组织了证明并明示具体假设，固定版本的上游许可原文随附。原题只按数学内容陈述，未附带题库、私人研究记录或形式化源码。详见[证明对照](MAP.md)和[文献核对](PRIOR.md)。

## Typesetting · 排版

The TeX files use [STIX Two](https://ctan.org/pkg/stix2-otf), [Libertinus](https://ctan.org/pkg/libertinus-fonts), [Inconsolata](https://ctan.org/pkg/inconsolata) and [Fandol](https://ctan.org/pkg/fandol). The first three font families have SIL Open Font License notices in the TeX distribution. The Fandol distribution identifies the GPL with a font exception. The PDF copies embed font subsets. No standalone font files or TeX packages are included. The optional theorem customization has an independent `amsthm` fallback.

排版所用字体和宏包由编译环境提供。PDF 中嵌入字体子集，交付目录不另行分发字体文件或宏包。标准定理环境的备用定义随稿提供。
