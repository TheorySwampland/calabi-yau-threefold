# Proof and evidence · 证明与证据对照

The two language versions have the same numbering. “Proposed” means a proof in the paper, subject to mathematical review. A cited result is used under its stated hypotheses. The external assertion (S) and the missing estimate (V) are kept separate from the boundary theorems. [Bibliography](tex/reference.tex) · [Literature and version](PRIOR.md)

两版论文共用编号。“候选”指文内给有证明、尚待独立数学审阅。引入的文献结论均保留适用条件。下表的条件性与形式化状态分开记录。

## Claim · 结论

| Statement | Precise scope and evidence | 适用范围与证据 |
| --- | --- | --- |
| [1.1](tex/en/01.tex) · [光滑边界](tex/zh/01.tex) | Proposed for the whole smooth class (1.1), $\rho(X)>1$. Proof ends in §6.2, using one ray, the identity map and §§2–5. The case $c=0$ uses Oguiso–Sakurai. | 非零有理 nef 边界类存在。未要求单连通、给定极化或变换模型。未断言得到极射线或立方为零。 |
| [1.2–1.3](tex/en/01.tex) · [可达终点](tex/zh/01.tex) | A crepant birational morphism from the specified smooth source, a normal projective Gorenstein canonical target with $K_Z\sim0$, and condition (1.2). Proposed exclusion of $c\ne0$ for $\rho(Z)>1$, proved in §9 using §§2–8. | 只在这些假设下分类。$c=0$ 的双有理收缩表取自既有工作。目标或为 Cartier 秩一，或为 Klein 商。后者的目标秩三、来源秩二十四。 |
| [3.1](tex/en/03.tex) · [属界](tex/zh/03.tex) | Proposed for any reachable target. Each component of the pure one-dimensional scheme must meet the isomorphism locus, and $0<q\le\ell$. The constant in (3.2) is absolute. | $\ell$ 取自目标上全部 Weil 素除子的次数。允许光滑来源有例外除子。不声称开集上整个一次上同调消失。 |
| [6.1](tex/en/06.tex) · [有理陈类](tex/zh/06.tex) | Proposed for a canonical threefold with trivial Cartier canonical class, a rational ample $h$, a smooth point with $\varepsilon(h;x)>s>0$ and the strict bound (6.1). The conclusion (6.2) concerns $\widehat c_2(T_Z)$. | 常数为 $C=8/s$。光滑情形若高阶消失集无曲面分支，可对每个 nef 测试类取界。不能直接替换为光滑解消的第二陈类。 |
| [7.1](tex/en/07.tex) · [下降](tex/zh/07.tex) | Proposed under (7.1) for a reachable target. Vanishing of $B^2P$ forces the prime Weil divisor $P$ to be rationally Cartier. | 要求 $B$ 在每条整曲线上为正、立方为零且平方不数值平凡。未要求 $P$ 或其严格变换正规。 |
| [10.1](tex/en/10.tex) · [收缩结论](tex/zh/10.tex) | Proposed consequence of 1.3 and the base point free theorem. At most $\rho(X)-1$ birational morphisms. | 可停在原模型的非零立方零 nef 有理类、秩一可达目标或例外来源。三种可能允许重叠，不使用 (S)、(F)、(V)。 |
| [10.2](tex/en/10.tex) · [条件归约](tex/zh/10.tex) | With (S) the cube-zero option gives a fibration. With (S), (F), (V) and Birkar’s cited boundedness result the exact question (10.1) follows. | 数值半丰沛性只在立方为零时使用。纤维化有界性只用于原光滑模型已有态射的情形。秩一原始 Cartier 立方界没有证明。 |

## Proof dependency · 证明依赖

* [§2](tex/en/02.tex) · [双侧逼近](tex/zh/02.tex). Under the contradiction hypothesis, a nonzero rational nef boundary would violate (1.2). Local rational polyhedrality inside the big cone is used **upstairs**, then restricted to the rational pullback plane. Equations (2.2)–(2.5) bound approximation from both sides. No assumption about continued fractions of general cubic irrationals is made.
* [§3](tex/en/03.tex) · [极点比较](tex/zh/03.tex). For a fixed model, first choose the slope perturbation in (3.10), then spread out. In (3.11) the two choices of meromorphic representatives can differ only by a section with negative degree after allowing their poles. Only a nonexceptional pole is differentiated. The Frobenius ideal in (3.12) allows nonreduced curves.
* [§4](tex/en/04.tex) · [局部正性](tex/zh/04.tex). Lemma 4.1 uses (2.7) from Lemma 2.4 in the smooth case and from Lemma 8.1 in general. Compare neighbouring polarizations **before** extracting subsequences. The two ends need no shared good indices.
* [§5](tex/en/05.tex) · [行列式与结式](tex/zh/05.tex). Lemma 5.1 computes the leading term directly. Lemma 5.2 uses the order in one transverse base variable and two affine fibre variables. This gives the factor $648=3\cdot6^3$ in (5.4). The construction is motivated by OpenAI’s diagonal system. It does not assume that preprint’s Hodge estimate.
* [§6](tex/en/06.tex) · [绝对喷射](tex/zh/06.tex). The pulled-back symbols come from the ambient three-dimensional charts. The finite surface cover in (6.8) can ramify. The factor $24$ in (6.2) comes from $\binom{4}{2} 2^{2}$ with the lines convention. For a smooth identity map, (6.7) closes the argument.
* [§7](tex/en/07.tex) · [Weil 除子](tex/zh/07.tex). The conductor enters with a minus sign. Equations (7.3)–(7.4) give descent off finitely many points. On the normalized graph the sum of the two opposite transforms is exceptional, relatively ample and nonpositive. Equation (7.5) excludes the remaining obstruction.
* [§8](tex/en/08.tex) · [三次端点](tex/zh/08.tex). Lemma 8.1 is internal to the contradiction. In degree three the norm (8.3) gives only the exponent $2/3$ in the lower bound on surface degree. Lemma 8.2 allows a twist depending on the divisor, keeping the error bounded. Lemma 8.3 fixes $\delta$ first, then $M$, then increases $T$. In (8.9) the integral normal equation is what turns proximity to a plane into membership.
* [§9](tex/en/09.tex) · [商空间](tex/zh/09.tex). The two separate subsequences give (9.1) for an ample class, using the rational Bogomolov–Gieseker inequality for the other sign. Only **after** excluding fixed curves in Lemma 9.1 can the ordinary pairing (1.3) be shown to vanish. The explicit class in (9.2) is a choice, with no minimality assertion.
* [§10](tex/en/10.tex) · [原题](tex/zh/10.tex). The morphisms used in the proof are all from the current target, so a Cartier line bundle pulls back to the original smooth source. Neither flops nor singular transitions are edges of the deformation relation merely by their existence. The finite-type family argument is used in the sufficient direction only.

## Formal status · 形式化状态

| Layer | Record checked on 12 December 2026 UTC |
| --- | --- |
| Mathematical manuscript · 数学稿 | The arguments above are on paper. 内部纸面核对过关键证明，不等于同行确认或形式化证明。 |
| Lean statement · 题面 | The separate declaration `finite_deformation_classes` represents (10.1) by `Relation.EqvGen InOneFamily`. Its proof body is `sorry`. The two statement reviews of 26 November 2026 concern the formulation, with fingerprint `1243a232c288a456` on the second review. |
| Lean proof · 证明 | No completed Lean proof of Theorem 1.1, 1.3 or the intervening argument is asserted. No compiled proof of those claims is evidenced here. An earlier binary cubic test proposed for formalization is not this proof. |
| Comparator · 验收 | The record for Problem 56 is `Drafted`, with proof status `None`. There is no accepted solution of the original declaration in the record inspected. “Pass” on a statement review is distinct from acceptance of a proof. |
| Reproduction · 复现 | The bundle reproduces the typesetting and checks the bilingual mathematical notation, references and metadata. No proof assistant, axiom check or proof replay was run for this edition. |

核对用的陈述文件 Git 对象为 `540d5db0f186c642d8a098701bb2f5a3f39151ad`，定义文件为 `91f0c893bf4b54cd5e663f687dc3d6d37c51973b`。二者都不是本稿的证明文件。独立包不含形式化源码，也不以编译通过的 TeX 代替 Lean 验收。
