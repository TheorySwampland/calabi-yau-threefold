# Vanishing on the canonical Hessian radical

Date: 2026-10-14. Status: new deduction; the directed correction and common-resolution calculation have been checked within the research team, with the final theorem pending independent review.

## Result

Use the hypotheses of [the Euler-cone note](canonical-radical-euler-cone.md): $Y$ is a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$ and $q(Y)=0$, and $g:X\to Y$ is a projective smooth crepant resolution with $K_X\sim0$. The nef Cartier divisor $D$ satisfies

$$
\nu(D)=2,\qquad c_2(X)g^*D=0,\qquad\kappa(Y,D)=-\infty,
$$

and is cohomologically $1$-ample. Assume in addition that no prime divisor on $Y$ is $D$-trivial. Put

$$
R=\operatorname{rad}q_D,\qquad q_D(A,B)=DAB,
\qquad c(M)=c_2(X)g^*M.
$$

Then

$$
\boxed{M^3=0\quad\text{for every }M\in R.}
\tag{1}
$$

If $X$ is a smooth simply connected Calabi–Yau threefold, as in the residual application, then also

$$
\boxed{c|_R=0.}
\tag{2}
$$

Thus the prime-free residual satisfies both identities, strengthening the earlier cubic factorization. Neither statement uses augmented irregularity or finiteness of the smooth-locus fundamental group. The Chern functional throughout is the one from the specified smooth source.

## Cubic change in a directed flop

We first give the intersection calculation without choosing a directed lift to smooth Calabi–Yau models. Consider a projective small flop

$$
Y\xrightarrow{f}W\xleftarrow{f^+}Y^+
$$

of normal $\mathbf Q$-factorial threefolds. Let $E$ be a rational Cartier divisor that is negative on the contracted extremal ray, with transform $E^+$ relatively ample over $W$. Choose a common smooth projective resolution

$$
Y\xleftarrow{r}Z\xrightarrow{r^+}Y^+
$$

and write

$$
A=r^*E,\qquad A^+=(r^+)^*E^+,\qquad F=A-A^+.
$$

The divisor $F$ is exceptional for both maps. It is supported over the locus of the flop, because the two divisors agree under the isomorphism elsewhere. For every $r$-contracted curve $\Gamma$, one has $A\Gamma=0$ and $A^+\Gamma\ge0$: its image under $r^+$ is either a point or lies in a fibre of $f^+$. Hence $-F$ is $r$-nef. The negativity lemma gives

$$
F\ge0.
\tag{3}
$$

The projection formula gives $A^2F=(A^+)^2F=0$. Consequently

$$
E^3-(E^+)^3
=F(A^2+AA^++(A^+)^2)
=AA^+F
=-AF^2.
\tag{4}
$$

As a curve cycle, the pushforward $r_*(F^2)$ is supported on the curves contracted by $f$, and every coefficient is nonpositive. To see the sign at one such curve $C$, cut by a general surface transverse to a general point of $C$. The induced map is a resolution of a normal surface. The coefficient in question is the self-intersection of the corresponding exceptional divisor on that surface, whose exceptional intersection matrix is negative definite. Divisors mapping to points contribute no curve coefficient.

There is a strictly negative coefficient when the flop is nontrivial. In fact, if $F$ had no component dominating a contracted curve $C$, take a complete curve $\Gamma\subset r^{-1}(C)$ dominating $C$ and not contained in $\operatorname{Supp}F$, by intersecting a dominating component with general ample divisors. Then

$$
A\Gamma=\deg(\Gamma/C)\,EC<0,\qquad A^+\Gamma\ge0.
$$

This contradicts $F\Gamma\ge0$, which follows from (3). Therefore the transverse exceptional divisor is nonzero, and negative definiteness makes its square strictly negative.

Since $E$ has negative degree on every curve contracted by $f$, it follows that

$$
AF^2=E\,r_*(F^2)>0
$$

for every nontrivial flop. Equation (4) proves

$$
\boxed{(E^+)^3>E^3.}
\tag{5}
$$

This argument uses only the negativity lemma, the projection formula, and the negative-definite exceptional intersection form of a surface resolution. The weak inequality follows without using (3); effectivity of $F$ supplies strictness.

## Reducible directed correction

Let $E\ge0$ be any nonzero effective rational Cartier divisor on the given residual $Y$. It need not be prime or reduced. Choose rational $\delta>0$ such that $(Y,\delta E)$ is klt, and fix

$$
0<t<\delta/6.
$$

We produce a finite sequence of $D$-trivial, $E$-directed flops ending with

$$
P_N=D_N+tE_N\quad\text{nef}.
\tag{6}
$$

Suppose that $P_i=D_i+tE_i$ is not nef on the current model. The cone theorem supplies an $E_i$-negative extremal ray on which $P_i$ is negative, with a rational generator $C$ satisfying

$$
0<-\delta E_iC\le6.
$$

If $D_iC>0$, integral Cartierness gives $D_iC\ge1$, whence

$$
P_iC\ge1-\frac{6t}{\delta}>0,
$$

a contradiction. Thus $D_iC=0$. The cone, contraction, length and Cartier-descent statements used here are [Fujino, Theorem 1.1(4)–(5), pp. 728–729](https://ems.press/content/serial-article-files/41145#page=2).

Every $E_i$-negative curve lies in $\operatorname{Supp}E_i$. A fibre-type contraction is therefore impossible. If the contraction were divisorial, its exceptional prime would be a component of $E_i$. The [canonical Chern-null restriction theorem](canonical-null-restriction.md#restriction-to-the-exceptional-prime) would make that prime $D_i$-trivial, contrary to the prime-free hypothesis. This exclusion uses the Chern-null equality and the smooth crepant source, in addition to nefness.

The contraction is consequently small, and its flip for $(Y_i,\delta E_i)$ is an $E_i$-directed canonical flop. Cartier descent makes $D_{i+1}$ the nef Cartier pullback of the same line bundle on the contraction target. The transformed $\delta E_i$-pair remains klt, so the same $\delta$ and $t$ work at every stage.

The retained smooth crepant source and Chern-null equality are supplied by [canonical small-flop lifting](canonical-small-flop-lifting.md#chern-null-divisor-transport). The absence of $D_i$-trivial primes is preserved as well: restrict the common pullback of $D_i$ and $D_{i+1}$ to a common resolution of a prime and its strict transform. Numerical triviality descends under a proper surjective morphism.

[Kollár, *Flops*, Theorem 6.2, printed p. 31](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=17) terminates every sequence directed by the fixed effective rational divisor $E$ on a $\mathbf Q$-factorial canonical threefold. The process therefore ends with (6). It corrects $D+tE$; it does not assert that the full $E$-minimal model program ends with $E_N$ nef.

Intersection products involving $D_i$ are unchanged at every step because $D_i$ is pulled back from the common contraction target. In particular,

$$
D_N^3=D^3,\qquad D_N^2E_N=D^2E,\qquad D_NE_N^2=DE^2.
\tag{7}
$$

## Cubic vanishing

Suppose that the cubic does not vanish on the rational subspace $R$. Density of rational points, oddness, and scaling give an integral Cartier class $M\in R$ with $M^3>0$. Choose $k\gg0$ so that

$$
\chi(kM)=\frac{k^3M^3}{6}+\frac{k\,c(M)}{12}>0.
$$

The Riemann–Roch and $1$-ampleness argument in the [Euler-cone note](canonical-radical-euler-cone.md#euler-characteristic-and-effective-support) gives an effective divisor

$$
E\sim mD+kM
$$

for all sufficiently large integers $m$. Since $M\in R$,

$$
D^2E=DE^2=0,\qquad E^3=k^3M^3>0.
\tag{8}
$$

Apply the reducible directed correction. By (7), its nef endpoint satisfies

$$
D_NP_N^2=0.
\tag{9}
$$

A nonzero nef divisor has strictly positive intersection with the square of a nef and big divisor. For clarity, if $P_N$ were big, choose an ample $H$ and $\eta>0$ such that $P_N-\eta H$ is numerically equivalent to an effective real divisor. Then nefness gives

$$
D_NP_N^2\ge\eta D_NP_NH\ge\eta^2D_NH^2>0,
$$

contradicting (9). Thus $P_N$ is not big, so $P_N^3=0$. Expanding by (7) now gives

$$
0=P_N^3=t^3E_N^3.
$$

But (5) makes $E_N^3\ge E^3>0$. This contradiction proves (1).

## Chern vanishing in the smooth Calabi–Yau residual

Assume now that $X$ is simply connected. If $c|_R\ne0$, choose an integral Cartier $M\in R$ with $c(M)>0$. We have already proved $M^3=0$, so

$$
\chi(M)=\frac{c(M)}{12}>0.
$$

Again choose an effective $E\sim mD+M$ for $m\gg0$. This time $E^3=0$. The preceding endpoint calculation gives $E_N^3=0$. Strictness in (5) therefore prohibits every nontrivial step: already on the original $Y$,

$$
P=D+tE\quad\text{is nef},\qquad P^3=0,\qquad DP^2=0.
\tag{10}
$$

For an ample $H$, effectivity of $E$ and nefness give

$$
P^2H\ge PDH\ge D^2H>0.
$$

Thus $\nu(P)=2$. Moreover

$$
c_2(X)g^*P=t\,c(M)>0.
\tag{11}
$$

[Lazić–Oguiso–Peternell, Proposition 2.2(ii)](https://arxiv.org/pdf/1601.01273#page=5) says that a nonsemiample nef Cartier divisor on a smooth Calabi–Yau threefold has zero second-Chern pairing. After clearing denominators, its contrapositive applied to (11) makes $g^*P$ semiample.

The Stein factorization of its morphism gives a fibration $X\to T$ onto a projective surface. Its general fibres are irreducible curves. Their classes are positive multiples of $(g^*P)^2$, so (10) gives zero $g^*D$-degree. Taking the closure of this two-dimensional family in the Chow scheme gives a compact family of generically irreducible $g^*D$-null curves covering $X$. [Lazić–Oguiso–Peternell, Theorem 2.7(ii)](https://arxiv.org/pdf/1601.01273#page=7) then makes $g^*D$ semiample, since $\nu(g^*D)=2$.

Finally $g_*\mathcal O_X=\mathcal O_Y$ identifies its sections with those of $D$ and descends semiampleness, contradicting $\kappa(Y,D)=-\infty$. This proves (2).

## Scope

The prime-free assumption is essential to the directed divisorial exclusion. Cohomological $1$-ampleness is used only to produce the effective $mD+kM$. Both hypotheses are available on the specified reduced residual model, as explained in the Euler-cone note.

The conclusion is a vanishing theorem on a possibly large subspace:

$$
M^3=c_2(X)g^*M=0\qquad(M\in\operatorname{rad}q_D)
$$

in the smooth simply connected source setting. It supplies no bound for the dimension of that radical, and does not settle uniform Hodge boundedness.
