# Arithmetic restriction on conic accumulation

Date: 2026-10-12. This note records an additional arithmetic condition imposed by an actual exceptional conic surface. It supplements the singular-cubic finiteness results; it does not prove finiteness in their remaining branch.

Update, 2026-10-13: both alternatives retained below are now excluded under strict Chern positivity by [the integral conic factor](integral-conic-factor.md) and [the square-zero finiteness argument](nef-square-zero-contraction-finiteness.md). The calculations here remain the intermediate accumulation input.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold, and assume

$$
c_2(X)D>0\qquad(0\ne D\in\operatorname{Nef}(X)_{\mathbf R}).
$$

Fix a very ample integral divisor $H$. Suppose that $X$ has infinitely many distinct normal exceptional divisors of primitive type-III contractions. After discarding finitely many divisors, write

$$
m=H^2E>0,\qquad s=HE^2>0,\qquad k=E^3<0,
\qquad d=Hf>0,
$$

where $f$ is a general conic fibre. There is a positive integer $j$ satisfying

$$
\boxed{j=\frac{2m}{d}\in\mathbf Z_{>0},\qquad
mk+2js+j^2=0.}
\tag{1}
$$

Writing $c(E)=c_2(X)E$ and $\kappa=12(1-g(E\to B))$, the same equation becomes

$$
\boxed{c(E)m-4js=\kappa m+2j^2.}
\tag{2}
$$

These are consequences of the **rationally split** rank-two intersection form of a conic contraction, not merely of its Hessian rank.

For any sequence of distinct such divisors, pass to a subsequence with

$$
\frac{E_i}{m_i}\longrightarrow\alpha.
$$

Then $\alpha$ is nonzero and nef, and

$$
H^2\alpha=1,\qquad \alpha^3=0,\qquad
\operatorname{rank}q_\alpha\le2,\qquad c(\alpha)>0.
\tag{3}
$$

Furthermore $m_i,d_i\to\infty$, $j_i/m_i\to0$, and

$$
\boxed{j_i\,H(E_i/m_i)^2\longrightarrow\frac{c(\alpha)}4.}
\tag{4}
$$

There are two alternatives.

* If $\nu(\alpha)=2$, the integers $j_i$ are bounded. After another subsequence, $j_i=j$ is constant and $c(\alpha)=4jH\alpha^2$. The limit is a smooth point of the intersection cubic, with Hessian rank exactly two.
* If $\nu(\alpha)=1$, then $j_i\to\infty$ while $j_i/m_i\to0$. In this case $\alpha^2=0$, so the low-rank singular locus of the intersection cubic contains an actual nonzero **real nef** class.

Thus an infinite conic sequence carries more information than an arbitrary sequence of integral points in the rank-two Hessian locus. In the numerical-dimension-two alternative it lies, after extraction, on one fixed additional affine quadric (2). This remains a necessary condition rather than a finiteness theorem.

## The split intersection form

For a normal exceptional conic surface $p:E\to B$, the image of $N^1(X)_{\mathbf Q}$ in $N^1(E)_{\mathbf Q}$ is the two-dimensional space spanned by $K_E$ and the fibre divisor $f$. This is [Uehara, Fact (iii), p. 6](https://arxiv.org/pdf/math/0312498#page=6); the normal Du Val case is included in [smooth-cubic-type-iii-finiteness.md](smooth-cubic-type-iii-finiteness.md). The pairing is

$$
\begin{pmatrix}k&-2\\-2&0\end{pmatrix}.
$$

It is split over $\mathbf Q$ because $f$ is a rational isotropic vector. Write

$$
H|_E\equiv-\frac d2K_E+b f,\qquad b\in\mathbf Q.
$$

Then

$$
s=-\frac d2k-2b,\qquad
m=\frac{d^2}{4}k+2db,
\qquad s^2-mk=4b^2.
\tag{5}
$$

The first three quantities $m,s,k$ are integers. Since a rational square root of an integer is an integer, (5) gives

$$
t=|2b|\in\mathbf Z.
$$

For $k<0$ and $m>0$, the second equation in (5) implies $b>0$. If also $s>0$, then $t^2=s^2-mk>s^2$, so $t>s$. Directly from (5),

$$
m=\frac d2(t-s).
$$

Hence $j=t-s=2m/d$ is a positive integer. Expanding $(s+j)^2=s^2-mk$ proves (1). Riemann–Roch and adjunction give $2k+c(E)=\kappa$, which proves (2).

No assumption that the fibre class is primitive in the integral curve lattice is used. Here $f$ is the whole general $\mathbf P^1$ fibre, and $d=Hf$ is its ordinary positive integral degree.

## Compactness and growth

The facts needed to pass to the limit have already appeared separately in [fixed-model-conic-sign-finiteness.md](fixed-model-conic-sign-finiteness.md). Their combined use is as follows.

By [Uehara, Lemma 1.7, p. 8](https://arxiv.org/pdf/math/0312498#page=8), $E+4H$ is nef. The slice of the nef cone defined by $H^2D=1$ is compact, and strict Chern positivity is uniform on that slice. Consequently, for a constant $\varepsilon>0$,

$$
c(E)+4c(H)\ge\varepsilon(m+4H^3).
\tag{6}
$$

There are only finitely many exceptional divisors with bounded $m$, by [Uehara, Lemma 1.8(ii)](https://arxiv.org/pdf/math/0312498#page=8). Thus $m_i\to\infty$, and the normalized nef corrections

$$
\frac{E_i+4H}{m_i+4H^3}
$$

have a convergent subsequence. Its limit is the same as that of $E_i/m_i$, proving the nefness and normalization in (3). In particular $c(E_i)=O(m_i)$, and (6) gives $c(\alpha)>0$.

The base genera are bounded by $h^{2,1}(X)$, using the semismall summand $H^1(B)(-1)\subset H^3(X)$. Hence $\kappa_i$ belongs to a fixed finite set. From $2k_i+c(E_i)=\kappa_i$ and (6), eventually $k_i<0$, and

$$
F(E_i/m_i)=\frac{\kappa_i-c(E_i)}{2m_i^3}\longrightarrow0.
$$

The rank-at-most-two Hessian locus is closed, so its rank condition passes to the limit. The sign-finiteness theorem in [fixed-model-conic-sign-finiteness.md](fixed-model-conic-sign-finiteness.md) allows us to discard the finitely many normal divisors with $s_i\le0$.

Finally, bounded $d_i$ also allows only finitely many such divisors. A general ruling fibre has normal bundle $\mathcal O\oplus\mathcal O(-2)$ in $X$, so its Hilbert component is locally a smooth curve and sweeps out its unique exceptional surface. For each bounded positive degree $d$, the Hilbert scheme with polynomial $dt+1$ has only finitely many components. This is the bounded-fibre-degree argument in the same sign-finiteness note. Thus $d_i\to\infty$, and (1) gives

$$
\frac{j_i}{m_i}=\frac2{d_i}\longrightarrow0.
$$

Divide (2) by $m_i^2$. The terms $\kappa_i/m_i$ and $2(j_i/m_i)^2$ tend to zero. This proves (4).

## The two numerical dimensions

Because $\alpha$ is nonzero and nef with zero cube, its numerical dimension is one or two. If $\nu(\alpha)=2$, then $H\alpha^2>0$. Equation (4) makes $j_i$ bounded; after fixing this positive integer on a subsequence, (4) becomes $c(\alpha)=4jH\alpha^2$. The matrix of $q_\alpha$ on the span of $\alpha,H$ has determinant

$$
-(H\alpha^2)^2<0,
$$

so the limiting Hessian has rank exactly two. Also $dF_\alpha=3\alpha^2\ne0$, proving smoothness of this projective cubic point.

If $\nu(\alpha)=1$, then $H\alpha^2=0$. A bounded subsequence of $j_i$ would contradict (4), since $c(\alpha)>0$. Hence $j_i\to\infty$. Nefness implies $\alpha^2=0$ numerically, so $[\alpha]\in\operatorname{Sing}(V(F))\cap R_2$. This is a real nef low-rank singular point, not just the complex point forced somewhere on the cubic by [singular-cubic-type-iii-finiteness.md](singular-cubic-type-iii-finiteness.md).

For fixed $j$ and $\kappa$, the quadratic equation left by (2) can be written

$$
Q_j(E)=\kappa H^2E+2j^2,
\qquad
Q_j(v)=c(v)H^2v-4jHv^2.
$$

The Hodge index theorem makes $Q_j$ positive definite on the hyperplane $H^2v=0$. It need not be positive definite on all of $N^1(X)_{\mathbf R}$, so this observation alone does not bound its integral points. No such boundedness is asserted.

## Remaining use

[Reducible cubic finiteness](reducible-cubic-contraction-finiteness.md), [linear Hessian component finiteness](linear-hessian-contraction-finiteness.md), and [the low-rank singularity criterion](singular-cubic-type-iii-finiteness.md) exclude several possible locations of an infinite sequence. The formulas here apply to the remaining nonlinear part of the Hessian locus on an irreducible cubic with low-rank singularities.

The unbounded-$j$ alternative supplies a nef square-zero class, but it need not be rational. The bounded-$j$ alternative supplies the additional quadric, but its integral points are not yet controlled. Neither alternative currently gives a fibration or a uniform Hodge bound.

Status: complete necessary-condition deduction as written, pending independent review. Only this new work note was created; no summary or commit was changed.
