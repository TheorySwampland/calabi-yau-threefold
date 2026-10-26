# Chern budget for a nonnormal type-III contraction

Research date: 2026-10-12. Scope corrected: 2026-10-27. Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be an integral very ample divisor, and put $c=c_2(X)\cdot H$. For a pairwise disjoint collection of nonnormal primitive type-III exceptional divisors satisfying the full semismooth conic model in the geometric setup below, this note proves

\[
\boxed{2n_r+8n_e\leq c,}
\tag{1}
\]

where $n_r$ counts the rational case with normalization ruled over $\mathbf P^1$, and $n_e$ counts the unramified elliptic case specified below. In particular, $c=12$ permits at most one selected elliptic divisor; if one occurs, at most two selected rational divisors occur with it. For a rational-only collection, the equality case can also be excluded, giving $n_r\leq5$ when $c=12$.

The argument does not bound all nonnormal type-III divisors or intersecting collections. Its general-genus calculation identifies a remaining obstruction within this conic model. The additional vertical nonnormal case is outside its hypotheses: [Brown–Wemyss, Proposition 9.14 and Remark 9.17](https://arxiv.org/html/2610.31073v1#S9.SS4) invalidate the unrestricted smooth-centre classification. This does not disprove the displayed budget for the explicitly specified collection.

## Geometric setup

Assume that the nonnormal exceptional divisor $E\to C$ of a primitive type-III contraction has the following semismooth conic geometry. Write

\[
\nu:S\longrightarrow E,\qquad p:S\longrightarrow C',\qquad q:C'\longrightarrow C
\]

for its normalization and the Stein factorization. Here $C,C'$ are smooth projective curves; set $g=g(C)$ and $g'=g(C')$. The first three conditions below are explicit hypotheses. Under them, the normalization and blowup calculation in [Uehara, *Calabi–Yau threefolds with infinitely many divisorial contractions*, Proposition 2.4 and its proof, p.11](https://arxiv.org/pdf/math/0312498#page=11) gives the intersection formula in the fourth item:

* $E$ is semismooth, and $C_0=\operatorname{Sing}(E)$ is a smooth section of $E\to C$, hence isomorphic to $C$.
* $S$ is a smooth $\mathbf P^1$-bundle over $C'$, and $q$ is a connected double cover.
* The reduced conductor $B\subset S$ is a section of $p$, and $\nu|_B:B\to C_0$ has degree two.
* One has

    \[
    E^3=7-3g'-4g,\qquad c_2(X)\cdot E=6g'-4g-2.
    \tag{2}
    \]

In this model the generic fibre is a pair of rational curves exchanged by monodromy, rather than a generic double line. This is the conic geometry discussed in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, §3, p.7](https://arxiv.org/pdf/alg-geom/9707008#page=7). Double fibres occur at branch points. A transverse crepant surface resolution at a general target point has two intersecting $(-2)$-curves, so its singularity is $A_2$. Nonnormality alone, or the generic transverse type alone, is not being used to infer the full model.

Let $F$ denote a ruling fibre on $S$, and define the positive integers

\[
d=\nu^*H\cdot F,\qquad u=H\cdot C_0.
\tag{3}
\]

Here $d$ is the degree on one geometric component of a general conic fibre; the whole fibre has degree $2d$.

## Conductor calculation

The normalization formula is $\nu^*K_E=K_S+B$. It also follows directly from Uehara's blowup construction: the total transform of $E$ is $S+2D$, while the canonical divisor of the blown-up threefold is $D$ and $D|_S=B$.

Put $k=B^2$. Ruled-surface adjunction gives

\[
K_S\equiv-2B+(2g'-2+k)F.
\]

Comparing $(K_S+B)^2=4-4g'-k$ with (2) yields

\[
k=4g-g'-3.
\tag{4}
\]

Write $M=\nu^*H\equiv dB+bF$. Since $M\cdot B=2u$, one has $b=2u-dk$. Consequently

\[
\boxed{\nu^*(H+dE)\equiv2\bigl(u+d(g'-1)\bigr)F.}
\tag{5}
\]

These are numerical identities; no splitting of the ruled bundle is assumed.

## Rational correction

The rational case means $(g,g')=(0,0)$. Then $S\simeq\mathbb F_3$, $B$ is its negative section, $k=-3$, and $b=3d+2u$. Formula (2) gives $c_2(X)\cdot E=-2$.

Using $\nu^*E=K_S+B$, one obtains

\[
\nu^*(H+E)\equiv(d-1)B+(3d+2u-5)F.
\tag{6}
\]

On $\mathbb F_3$, a class $xB+yF$ is nef when $x\geq0$ and $y\geq3x$. Here these conditions are $d\geq1$ and $2u-2\geq0$, which follow from integrality and ampleness of $H$. Nefness descends through the finite normalization. On every curve outside $E$, the effective Cartier divisor $E$ has nonnegative intersection. Thus $H+E$ is nef on $X$.

This argument needs only integral ampleness, not very ampleness. It does not assert that $H+E$ contracts precisely the original ruling: its additional zero curves depend on $d$ and $u$.

## Elliptic correction

The elliptic case means $(g,g')=(1,1)$. Hurwitz then makes $q$ unramified. Here $k=0$, $E^3=c_2(X)\cdot E=0$, and (5) becomes

\[
\nu^*(H+dE)\equiv2uF.
\tag{7}
\]

Thus $H+dE$ is nef, vanishing exactly on ruling components inside $E$ and positive on all curves outside $E$. If its contraction has polarization $A$ on the target, then

\[
A\cdot C=u,
\tag{8}
\]

because pullback through the degree-two cover $q$ doubles the degree. Since $H|_{C_0}$ embeds a smooth elliptic curve, $u\geq3$.

## Combined budget

For the disjoint selected collection, define

\[
L=H+\sum_{i\in r}E_i+\sum_{i\in e}d_iE_i.
\tag{9}
\]

Equations (6) and (7) prove nefness on each selected divisor. Outside their union, effectiveness proves strict positivity. The class is big, being ample plus effective. Base-point-freeness gives a crepant birational contraction $f:X\to Y$ with $L=f^*A$ for an ample rational Cartier class $A$. The target is canonical with numerically trivial canonical class. Moreover,

\[
c_2(X)\cdot L=c-2n_r.
\tag{10}
\]

Use the orbifold localization formula proved in [the type-III Chern-budget note](type-iii-chern-budget.md#orbifold-localization). A generic transverse ADE singularity of rank $r$ and group $G$ contributes $(r+1-|G|^{-1})(A\cdot C)$; the remaining orbifold Chern term is nonnegative. Its primary sources are [Roulleau, §2.5](https://doi.org/10.1090/tran/7507) for the surface correction and [Graf–Kirschner, Proposition 6.9](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=25) for orbifold Chern positivity.

Each selected elliptic image has transverse type $A_2$, whose coefficient is $3-1/3=8/3$, and degree $A\cdot C_i=u_i$. Any additional contracted curve locus contributes nonnegatively; isolated singularities do not affect this pairing. Therefore

\[
c-2n_r\geq\frac83\sum_{i\in e}u_i\geq8n_e,
\]

which proves (1). For integral ample $H$, the same argument instead gives $2n_r+\frac83n_e\leq c$.

For a rational-only collection, equality $2n_r=c>0$ would make $L$ a big nef class with $c_2(X)\cdot L=0$. Its contraction cannot be an isomorphism: an ample class annihilated by the nef-nonnegative functional $c_2(X)$ would force that functional to vanish, contrary to $c_2(X)\cdot E_i=-2$. [Oguiso–Sakurai, Theorem 3.4, p.26](https://arxiv.org/pdf/math/9909175#page=26) classifies every nontrivial birational $c_2$-contraction as one of four explicit morphisms. Each has divisorial exceptional components, all smooth $\mathbf P^2$ or $\mathbb F_2$. But every exceptional component of the contraction of (9) lies in the union of the selected nonnormal prime divisors, so none can be one of those smooth surfaces. This excludes equality. Hence $n_r<c/2$, giving $n_r\leq5$ at $c=12$.

## General-genus obstruction

For $g'\geq1$, (5) still gives a nef and big correction $H+dE$. Its descended degree is $A\cdot C=u+d(g'-1)>0$. Applying the same $A_2$ correction to a disjoint collection gives

\[
c\geq\sum_i\left[\frac83u_i-\frac23d_i(5g_i'-6g_i+1)\right].
\tag{11}
\]

Let $\beta=g'-2g+1\geq0$, so the double cover has branch degree $2\beta$. The individual expression is

\[
\boxed{q_E=\frac83u-\frac23d\bigl(4(g-1)+5\beta\bigr).}
\tag{12}
\]

The genus and branch terms have the wrong sign for a uniform positive cost. This calculation does not supply a lower bound for $q_E$ as those parameters grow. It therefore closes the rational and unramified elliptic cases above, while leaving the higher-genus or branched case unresolved. No family violating a fixed-Chern bound is asserted.
