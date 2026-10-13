# Augmented irregularity of a canonical residual model

Date: 2026-10-14. Status: a deduction from established decomposition and abundance results, with an application to the residual model; pending independent review. This note applies in both numerical dimensions one and two.

## Result

Let $Y$ be a normal projective $\mathbf Q$-factorial canonical threefold over $\mathbf C$ with

$$
K_Y\equiv0,\qquad q(Y)=h^1(Y,\mathcal O_Y)=0.
$$

Write $\widetilde q(Y)$ for the maximum of $q(Y')$ over finite quasi-étale covers $Y'\to Y$. If $\widetilde q(Y)>0$, then every nef rational Cartier divisor on $Y$ is semiample.

Consequently the existence of even one nonsemiample nef rational Cartier divisor implies

$$
\boxed{\widetilde q(Y)=0.}
\tag{1}
$$

For a threefold as above, (1) also implies that the ordinary topological group

$$
\boxed{\pi_1(Y_{\mathrm{reg}})\text{ is finite}.}
\tag{2}
$$

Neither conclusion requires a Chern-class equality, an Euler-characteristic equality, a restriction on the numerical dimension, or the absence of divisor components in the null locus. The proof of semiampleness uses $q(Y)=0$ and $\mathbf Q$-factoriality explicitly.

## Product cover

[Greb–Kebekus–Peternell, Corollary 3.6 and its proof, equation (3.6.6)](https://arxiv.org/pdf/1110.5250#page=6) gives a finite surjective quasi-étale morphism

$$
p:A\times Z\longrightarrow Y,
$$

where $A$ is abelian of dimension $\widetilde q(Y)$, $Z$ is canonical, $K_Z\sim0$, and $\widetilde q(Z)=0$. This is the Albanese splitting consequence of Kawamata's theorem, stated there as Proposition 3.3.

If $\widetilde q(Y)>0$, the dimension leaves two possibilities:

*    $A\times Z$ is an abelian threefold.
*    $A\times Z=E\times S$, where $E$ is elliptic and $S$ is a surface with Du Val singularities whose minimal resolution is a K3 surface.

A one-dimensional normal $Z$ with $K_Z\sim0$ would be elliptic, contradicting $\widetilde q(Z)=0$; hence the intermediate value $\dim A=2$ is excluded. In the surface case, the crepant minimal resolution $\widetilde S$ has trivial canonical bundle and $q(\widetilde S)=q(S)=0$, which identifies it as K3.

There is also an elementary rank bound in this positive-augmented-irregularity sector:

$$
\widetilde q(Y)=1\Longrightarrow\rho(Y)\le21,
\qquad
\widetilde q(Y)=3\Longrightarrow\rho(Y)\le9.
\tag{3}
$$

Finite surjective pullback injects $N^1(Y)_{\mathbf R}$ into the numerical divisor space of the cover. For $E\times S$, the absence of a mixed Picard term gives $\rho(E\times S)=1+\rho(S)\le1+\rho(\widetilde S)\le21$. For an abelian threefold, $\rho(A)\le h^{1,1}(A)=9$. These bounds also do not require a Chern-null divisor.

## Numerical effectivity upstairs

Let $D$ be a nef rational Cartier divisor on $Y$, choose $m>0$ such that $mD$ is Cartier, and put $L=\mathcal O_{A\times Z}(p^*(mD))$.

On an abelian variety, a nef line bundle is algebraically equivalent to an effective line bundle; see [Bauer, Lemma 1.1](https://arxiv.org/pdf/alg-geom/9712019#page=2). In particular, its numerical class has an effective Cartier representative. This statement allows a change by a line bundle in $\operatorname{Pic}^0$; it does not assert that the original nef line bundle has a section.

For $E\times S$, every line bundle splits as

$$
L\simeq\operatorname{pr}_E^*L_E\otimes\operatorname{pr}_S^*L_S.
$$

Indeed $q(S)=0$ makes $\operatorname{Pic}^0(S)$ trivial, so the family of restrictions to $S$ is constant; the see-saw principle gives the decomposition after fixing a point on each factor. Nefness restricts to both factors. On $E$, a positive-degree line bundle has a section, and a degree-zero line bundle is numerically equivalent to $\mathcal O_E$.

Let $r:\widetilde S\to S$ be the minimal resolution and put $N=r^*L_S$. The line bundle $N$ is nef. If $N\not\equiv0$, then $-N$ has negative degree against an ample divisor and has no section. K3 Riemann–Roch therefore gives

$$
h^0(\widetilde S,N)\ge\chi(\widetilde S,N)
=2+\frac{N^2}{2}>0.
$$

If $N\equiv0$, then $N\simeq\mathcal O_{\widetilde S}$ because the Picard group of a K3 surface has no numerically trivial nontrivial element. The identity $r_*\mathcal O_{\widetilde S}=\mathcal O_S$ identifies the relevant spaces of sections, so $L_S$ has a section as well.

In either product-cover case, we have an effective Cartier divisor $B$ satisfying

$$
B\equiv p^*(mD).
\tag{4}
$$

## Effective descent

Put $d=\deg p$ and $F=p_*B$. The divisor $F$ is effective and $\mathbf Q$-Cartier, the latter using $\mathbf Q$-factoriality of $Y$. For any ample Cartier divisors $H_1,H_2$ on $Y$, the projection formula and (4) give

$$
F H_1H_2
=B\,p^*H_1\,p^*H_2
=dmD H_1H_2.
$$

The criterion in [Greb–Kebekus–Peternell, Lemma 4.1](https://arxiv.org/pdf/1110.5250#page=7) then gives

$$
F\equiv dmD.
\tag{5}
$$

This application of the proper projection formula intersects cycles with Cartier divisors. It does not pull back singular curves and does not require flatness of $p$.

The group of numerically trivial line bundles modulo $\operatorname{Pic}^0(Y)$ is finite. Since $q(Y)=0$, the identity component is trivial. Hence every numerically trivial Cartier line bundle on $Y$ is torsion. After clearing the Cartier denominator in (5), this yields

$$
F\sim_{\mathbf Q}dmD.
\tag{6}
$$

The same argument applied to the numerically trivial $\mathbf Q$-Cartier divisor $K_Y$ gives $K_Y\sim_{\mathbf Q}0$. Choose a positive rational $\varepsilon$ small enough that $(Y,\varepsilon F)$ is klt. Now

$$
K_Y+\varepsilon F\sim_{\mathbf Q}\varepsilon dmD
$$

is nef. Threefold log abundance makes it semiample, and therefore makes $D$ semiample. One precise statement covering this application is [Fujino, *Abundance theorem for semi log canonical threefolds*, Theorem A.2, pp. 530–531](https://www.math.kyoto-u.ac.jp/~fujino/Abundance.pdf#page=18), applied to the structure morphism $Y\to\operatorname{Spec}\mathbf C$.

The descent argument only pushes forward a divisor. It requires neither a Galois product cover nor a claimed descent of the original upstairs line bundle through a $\operatorname{Pic}^0$ twist.

## Fundamental group

For a projective canonical threefold with $K_Y\sim_{\mathbf Q}0$ and $\widetilde q(Y)=0$, finiteness of $\pi_1(Y_{\mathrm{reg}})$ follows from [Braun–Figueroa, §6, proof of Theorem 6, Case 1, together with Theorem 6.1](https://arxiv.org/pdf/2401.01315v2#page=17). The relevant case has zero boundary. Their theorem for a general log pair is stated with the weaker rank bound $\max(4,2\widetilde q(Y))$; that displayed bound alone would not establish (2).

As a separate exact cross-check, [Fu–Guo–Song–Wang, Theorem 1.3](https://arxiv.org/pdf/2610.09269#page=4) explicitly gives a finite-index subgroup $\mathbf Z^{2\widetilde q(Y)}$ in $\pi_1(Y_{\mathrm{reg}})$ for projective klt varieties with numerically trivial canonical class. This is a preprint submitted on 7 October 2026. The threefold conclusion above already has the earlier source.

These are statements about the smooth locus. [Greb–Kebekus–Peternell, Corollary 8.25](https://arxiv.org/pdf/1110.5250#page=33) concerns $\pi_1(Y)$ itself and is not used as a substitute. Finiteness supplies no uniform bound for the order of the group.

## Residual application

Suppose $g:X\to Y$ is the projective crepant morphism in the residual problem, with $X$ a smooth simply connected projective Calabi–Yau threefold. Canonical singularities are rational, so

$$
q(Y)=q(X)=0.
$$

If a finite quasi-étale cover of $Y$ has positive irregularity, every rational nef $D$ on $Y$ is semiample by the preceding proof. For $0<\nu(D)<3$, its sufficiently divisible linear system, followed by Stein factorization, gives a morphism

$$
f_D:Y\longrightarrow T,\qquad\dim T=\nu(D).
$$

The composition $f_D\circ g$ is a proper fibration from the already smooth $X$. Thus any such cover excludes the no-smooth-fibred-model alternative, in both numerical dimensions one and two. Equivalently, a residual nonsemiample divisor forces (1) and (2).

The restriction is useful because zero irregularity on $X$ alone does not exclude positive irregularity on a quasi-étale cover of its singular contraction. The argument supplies that exclusion through semiampleness. It leaves the zero-augmented-irregularity case open; the rank bound (3) does not apply to that residual sector. No bound on the residual singular-curve genera or Hodge numbers follows here.
