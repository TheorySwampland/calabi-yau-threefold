# Conductor cost of an ordinary attachment flop

Date: 2026-10-25. Status: new direct geometric deduction, pending separate mathematical review. An ordinary flop of a curve outside an exceptional Cartier divisor loses exactly $(k^3-k)/6$ functions from the divisor's Stein algebra, where $k$ is its intersection degree. For a normal divisor with generically connected fibres, this loss is bounded by the normalization defect of its image curve. In particular, a smooth image point forces $k=1$ without any reduced-fibre hypothesis.

## Single-wall theorem

Let $X,X^+$ be smooth projective Calabi–Yau threefolds related by the ordinary flop of a single $(-1,-1)$-curve $C\subset X$. Assume both models have proper morphisms

$$
f:X\longrightarrow Y,\qquad f^+:X^+\longrightarrow Y
\tag{1}
$$

with fibres of dimension at most one and

$$
R^1f_*\mathcal O_X=R^1f^+_*\mathcal O_{X^+}=0.
\tag{2}
$$

Let $E\subset X$ be an integral effective Cartier divisor with $C\not\subset E$, and suppose

$$
k=E\cdot C>0,\qquad f(C)=y.
\tag{3}
$$

Write $E^+$ for its strict transform, and put

$$
\mathcal A=f_*\mathcal O_E,
\qquad \mathcal A^+=f^+_*\mathcal O_{E^+}.
\tag{4}
$$

Then, under their common identification away from $y$, there is an inclusion of coherent $\mathcal O_Y$-algebras and an exact length formula:

$$
\boxed{
\mathcal A^+\subseteq\mathcal A,
\qquad
\operatorname{length}_y(\mathcal A/\mathcal A^+)
=\frac{k^3-k}{6}.
}
\tag{5}
$$

The quotient is supported at $y$. Normality of $E$, smoothness of its fibres, and transversality of $C\cap E$ are not assumptions of (5).

## Blowup and finite map on the divisor

Use the ordinary-flop diagram

$$
X\xleftarrow{p}W\xrightarrow{q}X^+,
\qquad Q\simeq C\times C^+,
\tag{6}
$$

where $W$ is the blowup of $C$ and $q$ contracts the other ruling of $Q$. Since $C\not\subset E$, the strict transform $\overline E$ is the whole Cartier pullback:

$$
\overline E=p^*E.
\tag{7}
$$

The divisor $\overline E$ is integral, but it need not be normal. Because $Rp_*\mathcal O_W=\mathcal O_X$, projection formula applied to the Cartier sequence gives

$$
Rp_*\mathcal O_{\overline E}=\mathcal O_E.
\tag{8}
$$

Explicitly, apply $Rp_*$ to $0\to\mathcal O_W(-p^*E)\to\mathcal O_W\to\mathcal O_{\overline E}\to0$. This proves (8) without making a claim about the singularities of the surface blowup.

Let $S=C\cap E$, a finite scheme of length $k$. Restricting (7) to $Q$ gives

$$
\overline E\cap Q=S\times C^+
\tag{9}
$$

scheme-theoretically. Thus no fibre $C\times\{z\}$ of $q|_Q$ is contained in $\overline E$. The proper birational map

$$
q_E:\overline E\longrightarrow E^+
\tag{10}
$$

is therefore quasi-finite, hence finite. It gives an exact sequence

$$
0\longrightarrow\mathcal O_{E^+}
\longrightarrow q_{E*}\mathcal O_{\overline E}
\longrightarrow\mathcal Q\longrightarrow0,
\tag{11}
$$

where $\mathcal Q$ is supported on $C^+$. It may have a nonreduced scheme structure along that support.

## Pushforward and Euler calculation

For every closed subscheme $D\subset X$ one has $R^1f_*\mathcal O_D=0$: apply the ideal sequence and use $R^2f_*\mathcal I_D=0$, which follows from the fibre-dimension bound. The same assertion holds on $X^+$. This is the argument in [reduced-fibre-attachment-transversality.md](reduced-fibre-attachment-transversality.md#vanishing-on-a-fibre-subscheme), using [Stacks Project, Tag 0E7D](https://stacks.math.columbia.edu/tag/0E7D).

In particular $R^1f_*\mathcal O_E=R^1f^+_*\mathcal O_{E^+}=0$. The equality $f\circ p=f^+\circ q$, (8), and finiteness of (10) identify

$$
Rf^+_*q_{E*}\mathcal O_{\overline E}=Rf_*\mathcal O_E=\mathcal A.
\tag{12}
$$

Pushing forward (11) consequently gives

$$
0\longrightarrow\mathcal A^+\longrightarrow\mathcal A
\longrightarrow f^+_*\mathcal Q\longrightarrow0,
\qquad R^1f^+_*\mathcal Q=0.
\tag{13}
$$

The last vanishing also uses $R^2f^+_*\mathcal O_{E^+}=0$. Since the support of $\mathcal Q$ maps to $y$, (13) yields

$$
\operatorname{length}_y(\mathcal A/\mathcal A^+)
=\chi(\mathcal Q)
=\chi(\mathcal O_E)-\chi(\mathcal O_{E^+}).
\tag{14}
$$

For a Cartier divisor on a smooth Calabi–Yau threefold, Riemann–Roch gives

$$
\chi(\mathcal O_E)=\frac{2E^3+c_2(X)E}{12}.
\tag{15}
$$

The ordinary flop formulas are $(E^+)^3=E^3-k^3$ and $c_2(X^+)E^+=c_2(X)E+2k$; see [Wilson, §2, printed p. 3](https://arxiv.org/pdf/alg-geom/9707008#page=3). Substitution into (14)–(15) proves (5).

## Bound from the image curve

Assume now that $B=f(E)$ is a reduced integral curve, that $E$ is normal, and that the generic fibre of $E\to B$ is geometrically connected. Let $\nu:\widetilde B\to B$ be the normalization. Stein factorization then gives

$$
\mathcal A=\nu_*\mathcal O_{\widetilde B}.
\tag{16}
$$

Indeed $\mathcal A$ is a finite algebra over $B$, has generic rank one, and is integrally closed because $E$ is normal. Thus it is the normalization algebra. The reduced image of $E^+$ is the same $B$, and the natural map $\mathcal O_B\to\mathcal A^+$ is injective. Consequently

$$
\mathcal O_B\subseteq\mathcal A^+
\subseteq\nu_*\mathcal O_{\widetilde B}.
\tag{17}
$$

Writing

$$
\delta_B(y)=
\operatorname{length}_y\bigl(\nu_*\mathcal O_{\widetilde B}/\mathcal O_B\bigr),
\tag{18}
$$

equation (5) gives the pointwise bound

$$
\boxed{\frac{k^3-k}{6}\le\delta_B(y).}
\tag{19}
$$

In particular, if $B$ is smooth at $y$, then $k=1$. The defining equation of $E$ restricts to a uniformizer on the smooth curve $C$, so $E$ is smooth at the intersection and $C$ meets it transversely. This conclusion has no reduced-fibre assumption and applies at a reducible or nonreduced fibre as well. It does not say that the attachment lies on a smooth fibre.

For example, degree two costs at least one unit of centre defect; degree three costs four; degree four costs ten. No bound for the actual $\delta_B(y)$ is proved here. If the Stein map has degree greater than one, (16) is replaced by a finite cover algebra and the normalization defect of $B$ alone does not give (19).

## Additivity in the stated outside-curve scope

Consider a finite sequence of ordinary flops over the same $Y$, each flopping a curve $C_i$ **outside the current strict transform $E_i$**, with $k_i=E_iC_i>0$. Assume (1)–(2) on all models and the normal, generically connected hypothesis for $E_0\to B$ used in (16). Repeated application of (5) gives nested algebras

$$
\mathcal O_B\subseteq\mathcal A_m\subseteq\cdots
\subseteq\mathcal A_0=\nu_*\mathcal O_{\widetilde B}
\tag{20}
$$

and the additive bound

$$
\boxed{
\sum_i\frac{k_i^3-k_i}{6}
=\operatorname{length}(\mathcal A_0/\mathcal A_m)
\le\sum_{y\in B}\delta_B(y).
}
\tag{21}
$$

If $E_m$ is normal, its Stein algebra is again the normalization algebra in the unchanged generic function field. Then $\mathcal A_m=\mathcal A_0$, so every $k_i=1$.

The outside-curve condition in this paragraph is essential to the supplied proof. After a higher-degree flop the divisor can be nonnormal; this note makes no assertion that every subsequent positive-degree flopping curve lies outside it, and does not apply (21) to a sequence lacking that condition.

This identifies the exact loss of centre functions caused by a dirty ordinary attachment. Together with [the fibre-intersection note](reduced-fibre-attachment-transversality.md), it removes higher multiplicity over smooth image points in the stated scope. Attachments to already singular fibres, repeated attachments to one original fibre, and the possible normalization defect of a singular image curve remain separate issues.
