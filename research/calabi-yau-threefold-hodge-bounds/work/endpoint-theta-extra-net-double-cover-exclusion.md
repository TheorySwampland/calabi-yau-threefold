# Endpoint theta extra-net exclusion

Date: 2026-10-25. Status: a new exclusion of the remaining extra-section plane net, using the companion almost-minimal residual bound; pending separate mathematical review. This note supplies the theta-characteristic obstruction to a double cover and excludes both plane-map alternatives at low gonality. Consequently every gonality pencil satisfies $h^0(E+F)=2$. No rank-eight hypothesis or embedding of the threefold in a quadric is used, and the multiplication-cokernel bound remains unproved.

## Result

Retain the endpoint notation

$$
K_C=2A,\qquad \deg A=3b+6,\qquad
g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242,
$$

where $A$ is very ample. Let $E$ be a gonality pencil of degree $k$, and assume the remaining extra-section alternative from [the plane-net reduction](endpoint-theta-extra-section-plane-reduction.md):

$$
F=\operatorname{Fix}|A-E|,\qquad \deg F=2,
\qquad \varepsilon=0,
\qquad P=E+F\text{ is basepoint-free},
\qquad h^0(P)=3.
\tag{1}
$$

Put $M=A-P$. The accepted residual theorem makes $M$ basepoint-free and birational. Its degree and projective dimension are

$$
D=\deg M=3b+4-k,\qquad
r=h^0(M)-1=b+1-\frac k2.
\tag{2}
$$

**Theorem.** Configuration (1) is impossible. Consequently every gonality pencil in the established endpoint satisfies

$$
\boxed{h^0(C,E+F)=2.}
\tag{3a}
$$

The proof uses the companion [almost-minimal residual bound](endpoint-theta-almost-minimal-residual-bound.md), which gives $k\le6$ when $f+\varepsilon=2$. Both plane-map alternatives in (1) are excluded already for $k\le8$ below.

There is also an independent reduction that does not use the almost-minimal bound: configuration (1) would force the complete plane net $|P|$ to be birational onto its integral image, with

$$
\boxed{b\le k\le b+4,\qquad k\text{ even}.}
\tag{3}
$$

Its plane image has degree $k+2$, has at least one double point, and has no point of multiplicity greater than two. In particular, the alternative that $|P|$ is a double cover of a smooth plane curve is impossible.

The independent argument leaves only the high-gonality birational plane-model alternative in (3). The almost-minimal residual bound then removes it. Thus the double-cover exclusion remains available separately from that new companion theorem.

## Sections of a theta characteristic on a double cover

**Lemma.** Let $\pi:C\to B$ be a finite morphism of degree two between smooth connected complex projective curves. Let $\gamma=g(B)$, and let $A$ be a theta characteristic on $C$. If $A$ is very ample, then

$$
\boxed{h^0(C,A)\le\gamma+1.}
\tag{4}
$$

**Proof.** The finite morphism is flat, so $\mathcal V=\pi_*A$ is a rank-two vector bundle on $B$. Since $\chi(C,A)=0$, Riemann–Roch on $B$ gives

$$
\deg\mathcal V=2\gamma-2.
\tag{5}
$$

Very ampleness separates every scheme-theoretic length-two fibre, including ramified fibres. Finite-flat base change therefore shows that $\mathcal V$ is globally generated. A general section of a globally generated rank-two bundle on a curve is nowhere zero: vanishing at a specified point imposes two independent linear conditions, and that point varies in a one-dimensional variety. Hence

$$
0\longrightarrow\mathcal O_B\longrightarrow\mathcal V
\longrightarrow\det\mathcal V\longrightarrow0.
\tag{6}
$$

The determinant is globally generated. If $\gamma=0$, its degree in (5) is negative, which is impossible. For every $\gamma\ge1$, Riemann–Roch and the degree-zero bound for a line bundle give

$$
h^0(\det\mathcal V)
=\gamma-1+h^0(K_B\otimes(\det\mathcal V)^{-1})
\le\gamma.
$$

Taking sections in (6) proves $h^0(C,A)=h^0(B,\mathcal V)\le\gamma+1$. This handles the elliptic-base case as well and requires no semistability or splitting classification. $\square$

The proof in fact only uses $\deg A=g(C)-1$ and separation of the length-two fibres. The theta identity supplies that degree exactly.

## The first higher-Castelnuovo bound in the low range

Suppose first that $k\le b-1$. Let $C_M\subset\mathbf P^r$ be the birational residual image. Its normalization is $C$, so

$$
p_a(C_M)\ge3b+7.
$$

For the first higher-Castelnuovo function, use the notation and formula in [the residual Castelnuovo refinement](endpoint-theta-residual-castelnuovo-refinement.md#the-first-higher-castelnuovo-threshold), based on [Petrakiev, Theorem 2.7(a) and formula (9)](https://arxiv.org/pdf/math/0604517#page=5). Equation (2) gives

$$
D-1=3r+\frac k2,
\qquad
q_1=3,\qquad t_1=\frac k2.
$$

The equality $q_1=3$ holds because $k<b+1$. The correction term is

$$
\max\left\{0,\left\lfloor\frac{3-r+t_1}{2}\right\rfloor\right\}
=\max\left\{0,\left\lfloor\frac{k-b+2}{2}\right\rfloor\right\}=0.
$$

Therefore

$$
\boxed{\pi_1(D,r)=3r+3(t_1+1)=3b+6<3b+7.}
\tag{7}
$$

The hypotheses of the higher-Castelnuovo theorem hold: $r\ge(b+3)/2>6$ and $D-(2r+1)=b+1>0$. It follows that $C_M$ lies on a surface of degree $r-1$. The scroll-ruling lemma proved in the cited companion note then gives

$$
k\le\left\lfloor\frac{2D}{r-1}\right\rfloor
=\left\lfloor8+\frac{2(k-b+4)}{b-k/2}\right\rfloor
\le8.
\tag{8}
$$

For the last inequality, the numerator of the correction is at most six and its denominator is at least $(b+1)/2>6$. The estimate includes arbitrarily negative correction terms. It uses the normalization's gonality, so no smoothness assumption on $C_M$ is imposed.

## Exclude both low-range plane maps

The accepted plane-net reduction gives two possibilities for $|P|$: a birational plane model of degree $k+2$, or a double cover of a smooth plane curve of degree $(k+2)/2$.

Under (8), a birational plane model has degree at most ten. Its normalization has genus at most

$$
\frac{(10-1)(10-2)}2=36,
$$

contrary to $g(C)=3b+7\ge733$.

In the double-cover case the smooth plane image has genus

$$
\gamma=\frac{k(k-2)}8\le6.
$$

Lemma (4) would give $h^0(A)\le7$, contrary to $h^0(A)=b+2\ge244$. Hence neither plane map is possible when $k\le b-1$, and

$$
\boxed{k\ge b.}
\tag{9}
$$

This contradiction is entirely curve-theoretic. No low-rank theta-family closure or spinor-pencil inequality is needed.

## Exclude the remaining double-cover range

For a double cover of the smooth plane curve just described, Riemann–Hurwitz gives

$$
3b+7\ge2\gamma-1,
\qquad k(k-2)\le12b+32.
\tag{10}
$$

But (9) gives $k(k-2)\ge b(b-2)$, so (10) would require

$$
b^2-14b-32\le0,
$$

which is false for $b\ge242$. This excludes the double-cover case completely.

The accepted residual inequality $k+f+\varepsilon\le b+6$, together with (1), gives $k\le b+4$. Its parity relation makes $k$ even. Combining these facts with (9) proves (3). The point-multiplicity conclusions are inherited from the plane-net reduction: the base divisor $F$ is the pullback of the centre of the original projection pencil, and a plane point of multiplicity at least three would give a pencil of degree below $k$.

## Close the extra-section case

The companion [almost-minimal residual theorem](endpoint-theta-almost-minimal-residual-bound.md) gives $k\le6$ whenever $f+\varepsilon=2$. Under (1), both plane-map alternatives are therefore excluded by the preceding low-range argument. Equivalently, its bound contradicts (9). This proves that (1) is impossible.

The accepted Castelnuovo refinement gives $f\le2$. The prior Noether argument already proves $h^0(E+F)=2$ for $f\le1$, and the plane-net reduction shows that any extra section for $f=2$ would give exactly (1). Thus (3a) holds for every gonality pencil.

The [same-net switching obstruction](endpoint-theta-extra-section-plane-reduction.md#what-switching-inside-the-net-can-achieve) remains a valid conditional statement, but no such net survives the combined endpoint argument. No selection of a pencil outside that net is necessary. The multiplication-cokernel bound and dependence of the two actual normal classes remain separate open requirements; the present conclusion alone is not a uniform Hodge bound.
