# Nonsplit Pfaffian cohomology bound

Date: 2026-10-14. Scope: smooth connected complex projective threefolds with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. The numerical Hodge estimates and the kernel calculation below are deductions from the displayed arguments. The existence results for the low-degree Tonoli families and the degree bound in projective six-space are established inputs.

Nonsplit Pfaffian bundles do permit coordinate-ring cohomology that the split argument in [mixed-sign-matrix-bound.md](mixed-sign-matrix-bound.md) excludes. Nevertheless, they cannot produce unbounded Hodge numbers in $\mathbf P^6$. More generally, for nonsplit symmetric or alternating expected-rank loci in ordinary projective space, a uniform bound on the degree-one normality defect suffices to restore boundedness.

## Projective six-space

**Proposition.** Every smooth strict Calabi–Yau threefold embedded in $\mathbf P^6$ satisfies

$$
h^{1,1}(X)+h^{2,1}(X)\le188.
\tag{1}
$$

This includes every nonsplit Pfaffian presentation, without a bound on the rank, Chern class, or cohomology of the presenting bundle.

The established geometric inputs are that every such embedding is linearly normal, and a nondegenerate member has degree $12\le d\le41$. Degenerate members are the quintic in $\mathbf P^4$, the $(2,4)$ complete intersection in $\mathbf P^5$, and the $(3,3)$ complete intersection in $\mathbf P^5$. The linear-normality statement and the upper degree bound are in [Kapustka–Kapustka, Section 2, Proposition 2.1 and Corollary 2.2](https://arxiv.org/html/1306.5628#S2). Their [Corollary 5.1](https://arxiv.org/html/1306.5628#S5) excludes degree eleven in the nondegenerate smooth case.

Here is the Hodge estimate. First assume that $X\subset\mathbf P^6$ is nondegenerate and put $H=\mathcal O_X(1)$. Linear normality and Kodaira vanishing give

$$
7=h^0(X,H)=\chi(X,H)
=\frac d6+\frac{c_2(X)H}{12},
\qquad c_2(X)H=84-2d.
\tag{2}
$$

Take a smooth hyperplane section $S\subset X$. Adjunction gives $K_S=H|_S$ and $K_S^2=d$. The restriction sequence and Kodaira vanishing give $q(S)=0$ and $p_g(S)=6$. Consequently Noether's formula gives

$$
e(S)=12\chi(\mathcal O_S)-K_S^2=84-d,
\qquad h^{1,1}(S)=70-d.
$$

Weak Lefschetz injects $H^2(X,\mathbf C)$ into $H^2(S,\mathbf C)$ as a morphism of Hodge structures. Therefore

$$
h^{1,1}(X)\le70-d.
\tag{3}
$$

There is also an exact Euler-characteristic formula. The normal bundle has rank three, and the tangent-normal sequence gives

$$
c_3(N_{X/\mathbf P^6})=35H^3-7Hc_2(X)-c_3(X).
$$

The self-intersection formula gives $\int_Xc_3(N)=d^2$. Substituting (2) yields

$$
e(X)=-d^2+49d-588.
\tag{4}
$$

Since $e(X)=2(h^{1,1}(X)-h^{2,1}(X))$, equations (3) and (4) give

$$
h^{1,1}(X)+h^{2,1}(X)
\le434+\frac{d^2-53d}{2}.
\tag{5}
$$

The right side is convex in $d$. Both endpoint values on $[12,41]$ equal $188$, which proves (1) for nondegenerate embeddings. The weaker input $11\le d\le41$ alone would give $203$.

For the three degenerate cases, weak Lefschetz gives $h^{1,1}=1$. If $m=h^0(X,H)$, the same Riemann–Roch and normal-bundle calculation in $\mathbf P^6$ gives $e(X)=49d-84m-d^2$. The pairs $(m,d)=(5,5),(6,8),(6,9)$ give Hodge sums $102,90,74$, respectively. This completes the proof. In particular, no assertion about projective normality in degree two or higher was used.

## Linear kernel format

Let $b\ge0$ and let $E$ be a vector bundle on $\mathbf P^6$ fitting into a surjective linear presentation

$$
0\longrightarrow E\longrightarrow
\mathcal O_{\mathbf P^6}^{\oplus a}
\longrightarrow\mathcal O_{\mathbf P^6}(1)^{\oplus b}
\longrightarrow0.
\tag{6}
$$

Suppose a section of $\bigwedge^2E(1)$ defines a nonempty smooth codimension-three Pfaffian locus $X$ with trivial canonical bundle. Write $\operatorname{rk}E=2u+1$. The Pfaffian canonical formula is

$$
\omega_X=\mathcal O_X\bigl(2(c_1(E)+u)-6\bigr).
$$

Since $c_1(E)=-b$ and $\mathcal O_X(1)$ is ample, this forces

$$
u=b+3,\qquad \operatorname{rk}E=2b+7,
\qquad a=3b+7.
\tag{7}
$$

The codimension-three Pfaffian resolution is then

$$
0\longrightarrow\mathcal O(-7)
\longrightarrow E^*(-4)
\longrightarrow E(-3)
\longrightarrow\mathcal I_X\longrightarrow0.
\tag{8}
$$

For the resolution and its canonical formula, see [Kapustka–Kapustka, equations (1.1) and (1.2)](https://arxiv.org/html/1306.5628#S1). Neither formula requires $E$ to split.

The cohomology of (6), its dual, and (8) gives

$$
H^0(\mathcal I_X(1))=H^1(\mathcal I_X(1))=0,
\qquad H^0(\mathcal I_X(2))=0,
\qquad h^1(\mathcal I_X(2))=b.
\tag{9}
$$

To check the last equality explicitly, split (8) into two short exact sequences at the image of $E^*(-4)$. After twisting by two, the first sequence is $0\to\mathcal O(-5)\to E^*(-2)\to C(2)\to0$. The dual of (6) shows that $H^i(E^*(-2))=0$ for $0\le i\le4$, so $H^1(C(2))=H^2(C(2))=0$. The second sequence identifies $H^1(\mathcal I_X(2))$ with $H^1(E(-1))$. Twisting (6) by $-1$ identifies the latter with $\mathbf C^b$. The other assertions of (9) follow by the same vanishing of intermediate line-bundle cohomology. The untwisted resolution also gives $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$.

Thus the two first section counts are

$$
h^0(X,H)=7,\qquad h^0(X,2H)=28+b.
$$

Applying Riemann–Roch at $H$ and $2H$ determines the degree and the second Chern pairing:

$$
\boxed{d=14+b,\qquad c_2(X)H=56-2b.}
\tag{10}
$$

This identifies a real growth mechanism: increasing the number of linear relations increases the quadratic normality defect and the degree by exactly the same amount. It also identifies its obstruction. The established degree bound $d\le41$ forces

$$
\boxed{b\le27,\qquad \operatorname{rk}E\le61,\qquad a\le88.}
\tag{11}
$$

These bounds concern the specific kernel format (6), not every redundant Pfaffian presentation of the same variety. Substitution of $d=14+b$ into (3)–(5) gives

$$
e(X)=-b^2+21b-98,
\qquad h^{1,1}(X)\le56-b,
$$

$$
h^{1,1}(X)+h^{2,1}(X)
\le161+\frac{b^2-25b}{2}\le188
\qquad(0\le b\le27).
\tag{12}
$$

The source of actual smooth examples is narrower than the necessary range (11). General kernel maps give the degree-15 and degree-16 constructions with $b=1,2$; the degree-17 examples with $b=3$ require special maps with additional syzygies. [Kapustka–Kapustka, Table 2 and Section 5](https://arxiv.org/html/1310.0774) describe these constructions. In particular, a general surjection in (6) by itself does not guarantee a section of $\bigwedge^2E(1)$ with a smooth codimension-three locus. That paper's Corollary 5.17 proves $h^{1,1}\ge2$ for one degree-17 family; the exact pair $(2,24)$ is stated there as conjectural, so it is not used in any bound above.

## Degree-one defect in higher corank

There is a useful partial extension of the split theorem. Let $E$ now be an arbitrary vector bundle of rank $m$ on $\mathbf P^N$, and let $X$ be an entire smooth nonempty expected-rank locus of a section of $\operatorname{Sym}^2E(t)$ or $\bigwedge^2E(t)$. Assume $X$ is a strict Calabi–Yau threefold. Put $s=m-k$, where $k$ is its rank along $X$, and put $\varepsilon=1$ in the symmetric case and $\varepsilon=-1$ in the alternating case. Write $c_1(E)=eH$ on projective space.

The local Schur-complement normal-bundle argument from [mixed-sign-matrix-bound.md](mixed-sign-matrix-bound.md) does not use splitting. It therefore still gives

$$
(s+\varepsilon)(2e+mt-s)=8,
\qquad N=3+\frac{s(s+\varepsilon)}2.
\tag{13}
$$

Consequently $N\in\{4,9,31\}$ for symmetric forms and $N\in\{4,6,13,39\}$ for alternating forms. What no longer follows is the polynomial-ring specialization argument establishing arithmetical Cohen–Macaulayness.

Set

$$
\delta(X)=h^1\bigl(\mathbf P^N,\mathcal I_X(1)\bigr).
$$

**Proposition.** Within these nonsplit expected-rank formats, a uniform upper bound $\delta(X)\le\Delta$ implies boundedness of the polarized varieties and finiteness of their Hodge diamonds.

Indeed, the restriction sequence gives

$$
v:=h^0(X,H)=N+1-h^0(\mathcal I_X(1))+\delta(X)
\le40+\Delta.
$$

Riemann–Roch, Kodaira vanishing, and $c_2(X)H\ge0$ imply

$$
d=H^3\le6v\le240+6\Delta,
\qquad c_2(X)H=12v-2d.
$$

There are only finitely many integer pairs $(v,d)$ in this range. They determine the Hilbert polynomial

$$
P_X(n)=\frac d6(n^3-n)+vn.
\tag{14}
$$

The corresponding Hilbert schemes in the finitely many spaces allowed by (13) form a finite-type parameter space. Its smooth loci give finitely many connected smooth proper families, on each of which Hodge numbers are constant.

Thus a putative unbounded sequence in the nonsplit higher-corank format must have unbounded degree-one normality defect along a subsequence. Large cohomology of the presenting bundle alone is insufficient. The Tonoli kernel format instead has $\delta(X)=0$: its first nonzero defect occurs in degree two, which is already controlled by (10)–(11).

Fixed ambient dimension alone does not bound the defect in the general Calabi–Yau problem: an arbitrarily high very ample embedding can be smoothly projected to $\mathbf P^7$, and then included linearly in the larger permitted ambient spaces. Such an embedding need not admit an expected-rank presentation satisfying (13). No theorem here gives that presentation, or proves a uniform degree-one defect bound for all nonsplit higher-corank presentations.
