# General polarization criterion for the Hodge bound

Date: 2026-10-28. Status: the displayed estimates below have complete derivations from the stated standard inputs, but await separate mathematical review. They do not prove the unrestricted proposition. Their purpose is to isolate the remaining geometric selection problem and provide a direct bound for the Hodge-number sum once a polarization degree is controlled.

Throughout, $X$ is a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. No assumption on its fundamental group is made.

## Quantitative theorem

Define

$$
\Psi(d)=9d+30+\binom{d+7}{5}(25d+15),
\qquad
\Phi(d)=9d+30+\binom{14d+16}{5}(1350d+60).
$$

The following bounds hold.

1. If $A$ is very ample and normally generated, and $d=A^3$, then

    $$
    h^{1,1}(X)\le9d+30,
    \qquad
    h^{2,1}(X)\le\binom{d+7}{5}(25d+15),
    $$

    and therefore $h^{1,1}(X)+h^{2,1}(X)\le\Psi(d)$.

2. If $A$ is any very ample divisor and $d=A^3$, normal generation is unnecessary for the bound

    $$
    h^{1,1}(X)+h^{2,1}(X)\le\Phi(d).
    $$

3. If $H$ is any ample Cartier divisor and $v=H^3$, then

    $$
    \boxed{h^{1,1}(X)+h^{2,1}(X)\le\Psi(6144^3v).}
    $$

The coefficient $6144$ is deliberately coarse. The content relevant to the exploration is that no independent upper bound for $c_2(X)H$ is needed once an ample integral volume is bounded. The theorem controls the sum, not merely its difference.

### Numerical preparation

Let $A$ be very ample, put $d=A^3$, $c=c_2(X)A$, and $r=h^0(X,A)$. Hirzebruch–Riemann–Roch and Kodaira vanishing give

$$
h^0(X,kA)=\frac{k^3d}{6}+\frac{kc}{12}
=\frac{k^3-k}{6}d+kr
\quad(k>0).
\tag{1}
$$

The complete embedding is nondegenerate in $\mathbf P^{r-1}$. The elementary degree–codimension inequality gives $d\ge r-3$. Equivalently,

$$
r\le d+3,
\qquad
c=12r-2d\le10d+36.
\tag{2}
$$

For a smooth general $S\in|A|$, the exact sequence $0\to\mathcal O_X(-A)\to\mathcal O_X\to\mathcal O_S\to0$ and Kodaira–Serre vanishing show $q(S)=0$. Adjunction and the corresponding section sequence give

$$
K_S=A|_S,\qquad p_g(S)=r-1,\qquad e(S)=d+c.
$$

Consequently

$$
h^{1,1}(S)=d+c-2r=\frac{4d+5c}{6}\le9d+30.
\tag{3}
$$

Weak Lefschetz is an injection $H^2(X,\mathbf C)\hookrightarrow H^2(S,\mathbf C)$ respecting Hodge type. Thus $h^{1,1}(X)\le9d+30$.

### Equation and deformation estimate

First assume that $A$ is normally generated and embed $X\hookrightarrow\mathbf P^N$ by its complete system, with $N=r-1\le d+2$. Let $\mathcal I$ be its ideal sheaf.

The sheaf $\mathcal I$ is $5$-regular. Indeed, normal generation gives $H^1(\mathbf P^N,\mathcal I(4))=0$. The ideal sequence and Kodaira vanishing give

$$
H^2(\mathcal I(3))=H^1(X,3A)=0,
\quad
H^3(\mathcal I(2))=H^2(X,2A)=0,
\quad
H^4(\mathcal I(1))=H^3(X,A)=0.
$$

For higher cohomological degrees the required vanishings follow from $\dim X=3$ and the usual cohomology of $\mathcal O_{\mathbf P^N}(5-i)$. In particular, $\mathcal I(5)$ is globally generated. This is the standard regularity implication in [Stacks Project, Tag 08A8](https://stacks.math.columbia.edu/tag/08A8).

Put $s=h^0(\mathbf P^N,\mathcal I(5))$. The evaluation map, restriction to $X$, and duality give

$$
\mathcal O_X(-5A)^{\oplus s}\twoheadrightarrow\mathcal I/\mathcal I^2,
\qquad
N_{X/\mathbf P^N}\hookrightarrow\mathcal O_X(5A)^{\oplus s}.
\tag{4}
$$

There is no sum over the possible degrees of generators: the single globally generated sheaf $\mathcal I(5)$ suffices. We have

$$
s\le\binom{N+5}{5}\le\binom{d+7}{5},
\qquad
h^0(X,5A)=20d+5r\le25d+15.
\tag{5}
$$

The restricted Euler sequence and $H^1(X,A)=H^2(X,\mathcal O_X)=0$ imply

$$
H^1(X,T_{\mathbf P^N}|_X)=0.
$$

The normal sequence therefore makes $H^1(X,T_X)$ a quotient of $H^0(X,N_{X/\mathbf P^N})$. Contraction with a nowhere vanishing holomorphic three-form identifies $T_X\simeq\Omega_X^2$. From (4) and (5),

$$
h^{2,1}(X)=h^1(X,T_X)
\le h^0(X,N_{X/\mathbf P^N})
\le\binom{d+7}{5}(25d+15).
\tag{6}
$$

This proves assertion 1.

### Normal generation after a fixed multiple

For any ample and globally generated $B$, the morphism $f:X\to\mathbf P(H^0(B)^*)$ is finite. The pushforward $f_*\mathcal O_X$ is $4$-regular: by the projection formula the defining vanishings are $H^i(X,(4-i)B)=0$ for $i=1,2,3$, and all three follow from Kodaira vanishing; higher groups vanish by dimension.

The standard propagation and multiplication statements for regularity, [Stacks Project, Tags 08A6 and 08A7](https://stacks.math.columbia.edu/tag/08A7), give surjections

$$
H^0(X,kB)\otimes H^0(X,B)\twoheadrightarrow H^0(X,(k+1)B)
\quad(k\ge4).
\tag{7}
$$

Write $R_k=H^0(X,kB)$. Iterating (7) gives $R_{4m}=R_4(R_1)^{4m-4}$, and grouping each four factors from $R_1$ shows that $\operatorname{Sym}^mR_4\twoheadrightarrow R_{4m}$. Hence the fourth Veronese of the complete section ring is generated in degree one. Since $B$ is ample, its Proj is $X$; therefore $4B$ is very ample and normally generated. This reasoning does not assume that $|B|$ already embeds $X$.

For assertion 2, take $B=A$ where $A$ is the original very ample divisor of degree $d$. Set $L=4A$ and use its embedding. Equation (1) and $r\le d+3$ give

$$
h^0(X,L)=10d+4r\le14d+12,
\qquad
h^0(X,5L)=1330d+20r\le1350d+60.
$$

Thus the ambient dimension for the $L$ embedding is at most $14d+11$. Its ideal is $5$-regular by the preceding argument applied to $L$. Equations (4) and (6) now give

$$
h^{2,1}(X)\le\binom{14d+16}{5}(1350d+60).
$$

Together with the sharper surface bound (3) for the original $A$, this proves assertion 2.

Finally, [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective6.pdf), gives the globally generated multiple

$$
B=2^{3+1}(3+1)!(1+3)H=1536H
$$

for any ample Cartier $H$ on $X$. Here the pair is $(X,0)$, and $H-K_X=H$ is nef and big. The preceding paragraph makes $A=4B=6144H$ very ample and normally generated. Apply assertion 1 with $d=6144^3H^3$ to prove assertion 3.

## Qualitative selection problem

The estimates do not require either a smooth divisor in the primitive polarization or a bound for the first embedding dimension. Those are supplied by fixed multiples and (1)–(2). The unresolved datum is the choice of an integral class with bounded positive volume.

For example, define

$$
\mu_{\mathrm{nef}}(X)=\min\{L^3:\ L\text{ is a nef and big Cartier divisor on }X\}.
$$

The minimum exists because this is a nonempty subset of the positive integers. A uniform bound for these minima would settle the Hodge question. In fact it would prove the stronger conclusion of actual boundedness: [Birkar, *Geometry of polarised varieties*, Corollary 1.6, arXiv:2006.11238v2](https://arxiv.org/pdf/2006.11238) applies to $(X,0)$ and the selected $L$. Bounded projective families have uniformly bounded Betti and Hodge numbers after stratification. Birkar's Corollary 1.4 also handles big integral divisors without nefness for uniform birationality, but its uniform volume estimate is a lower bound. It does not select a divisor of bounded volume from above.

Likewise, a uniform bound for

$$
\mu_{\mathrm{amp}}(X)=\min\{H^3:\ H\text{ is an ample Cartier divisor on }X\}
$$

would give the explicit bound in assertion 3. These are sufficient conditions, not claims that Hodge boundedness is equivalent to polarized or birational boundedness.

## Effect of the supplied theorem

The [supplied numerical semiampleness paper](../input/openai/numerical-semiampleness/sections/introduction.tex), version 2026-10-03 at source commit `1581d4c`, is accepted directly under its original hypotheses. Its Calabi–Yau corollary makes every nef rational divisor numerically equivalent to a semiample rational divisor. On the present $X$, numerical triviality of a line bundle implies torsion because $\operatorname{Pic}^0(X)=0$ and $\operatorname{Pic}^{\tau}/\operatorname{Pic}^0$ is finite. Clearing denominators and the finite torsion therefore makes the original nef rational divisor itself semiample.

This supplies a morphism for a given nef rational divisor. It does not bound the divisor's integral volume or the index needed to clear a normalization. For example, replacing an ample Cartier $H$ by $H/k$ with $k\ge(H^3)^{1/3}$ makes its rational volume at most one. The available integral multiple is still $H$, whose volume is $H^3$. This does not meet an integral bounded-volume hypothesis. The same index issue is present when the normalized class is packaged as the nef part of a generalized pair.

The Picard-rank-one branch makes the limitation particularly precise. Every nonzero nef rational class there is ample, so numerical semiampleness is already accounted for by ampleness. For the generalized pair $(X,0+M)$ with a positive nef part descending to $X$, the adjoint $K_X+M=M$ is already nef. An MMP for this adjoint has no negative step to force a new model or a smaller integral class. The supplied existence and termination theorem does not by its statement add a bound for $\mu_{\mathrm{amp}}(X)$ in this branch. This is a missing deduction, not a claim that such a bound is false.

## Two general boundedness routes

The following observations delimit two ways one might try to bypass selection.

### Polarized fibration theorem

[Zhu, *Boundedness of Polarized Calabi–Yau Fibrations*, arXiv:2610.13178v1, Theorem 1.3](https://arxiv.org/html/2610.13178v1), posted 2026-10-09, proves actual boundedness for weak polarized log Calabi–Yau fibrations with fixed dimension, finite rational boundary set, positive singularity threshold, bounded base degree, and bounded volume of an integral relative polarization on the general fiber. This is a strengthening of earlier birational boundedness, but the fiber-volume parameter remains an input. Applied to $X\to\operatorname{Spec}\mathbf C$, it asks for precisely an ample integral volume bound on $X$. Applied to a positive-dimensional base, the existence of the fibration is additional geometry. Thus its quantifiers do not close the unrestricted question on their own.

### Projective cone and the BAB threshold

The projective cone construction does not directly put an arbitrary polarized $X$ into the uniformly klt Fano class. Suppose a sufficiently divisible polarization is used so that the projective cone $Z$ is normal and its canonical class is rational Cartier. Blowing up its vertex gives a $\mathbf P^1$ bundle $p:Y\to X$ with exceptional section $E\simeq X$ and $E|_E=-H$ for the defining polarization.

Write $K_Y=f^*K_Z+aE$. Adjunction on $E$ gives

$$
0=K_E=(K_Y+E)|_E=(a+1)E|_E=-(a+1)H.
$$

Therefore $a=-1$: the vertex has log discrepancy zero. In the usual cone presentation the hyperplane class is anticanonical, but the cone is only log canonical at the vertex. The positive uniform discrepancy required by BAB is absent. A smoothing to a uniformly klt Fano host could restore a volume bound in a suitable flat polarized setup; universal existence of such a smoothing is a separate assertion, not a consequence of the cone construction, log abundance, or existence of generalized minimal models.

## Next general target

The remaining geometric work is to produce either an integral positive-volume class with a uniform upper bound, or a genuinely weaker direct control of $h^{2,1}$ that avoids polarized boundedness. Semiampleness has removed the lack of sections for a given rational nef class. It has not yet supplied the uniform class-selection statement, and the Picard-rank-one branch remains part of that obstruction.
