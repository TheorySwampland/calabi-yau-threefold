# Chern degree bound for the Pfaffian host

Date: 2026-10-14. Status: complete argument below, pending independent review. The new Chern calculation was independently derived by two exploration agents, including its twist convention and numerical constants. This is a boundedness theorem for the stated presentation class, not for all projective Calabi–Yau threefolds.

The two remaining odd-corank alternating presentations have uniformly bounded host degree:

$$
\boxed{\deg Y\le24\quad(s=5,\ N=13),\qquad
\deg Y\le43\quad(s=9,\ N=39).}
\tag{1}
$$

Consequently the embedded smooth threefolds in either presentation class form a bounded family and have only finitely many Hodge pairs. No normality, klt, local factoriality, or global-generation hypothesis on the presenting bundle or on the host is required. The earlier normality, conductor, and contraction gaps are unnecessary for this boundedness conclusion; this argument does not resolve those separate singularity questions.

## Setup

Let $E$ be an arbitrary vector bundle of odd rank $m$ on $\mathbf P^N$, and let

$$
A\in H^0\!\left(\mathbf P^N,\bigwedge^2E\otimes\mathcal O(t)\right).
$$

Suppose the entire degeneracy scheme

$$
X=D_{m-s}(A)
$$

is a nonempty smooth connected projective threefold, has its expected codimension $c=s(s-1)/2$, and has trivial canonical bundle. We consider

$$
(s,c,N)=(5,10,13)\quad\text{or}\quad(9,36,39).
$$

The argument only uses $c_1(X)=0$ rationally after establishing these formats. In particular it does not need $h^1(\mathcal O_X)=h^2(\mathcal O_X)=0$ for the degree calculation.

Put

$$
H=\mathcal O_X(1),\quad
d=\int_XH^3>0,\quad q=\int_XHc_2(X),\quad
e=\int_Xc_3(X)=\chi_{\mathrm{top}}(X).
\tag{2}
$$

Define the codimension-three host

$$
Y=D_{m-3}(A)\subset\mathbf P^N,
\qquad \delta=\deg Y.
$$

The established host argument proves that $Y$ is integral, Cohen–Macaulay, and Gorenstein, without assuming normality; see [Pfaffian Fano host bound, Proposition 1](pfaffian-fano-host-bound.md). Briefly, every component of $Y$ has dimension at least $N-3$, so it meets $X$. Near $X$, the residual alternating entries are independent normal coordinates and the host is the generic irreducible codimension-three Pfaffian germ. Connectedness of $X$ therefore forces a unique component, of codimension three. The grade-three Pfaffian resolution makes it Cohen–Macaulay, and generic reducedness makes it integral. The same note proves the intrinsic recovery

$$
X=\left(V\!\left(\operatorname{Fitt}_{s-1}(\mathcal I_Y)\right)\right)_{\mathrm{red}}.
\tag{3}
$$

## Formal twist and host class

Use $F=E(t/2)$ solely as notation for rational Chern characters. No square root of $\mathcal O(t)$ is assumed to exist. Write

$$
c_1(F)=\alpha h,\qquad \operatorname{ch}_3(F)=\gamma h^3,
$$

where $h=c_1(\mathcal O_{\mathbf P^N}(1))$.

Along $X$, the alternating map $F^*\to F$ has constant corank $s$. Let $Q$ denote its formal cokernel bundle, of rank $s$. More explicitly, if $C$ is the honest cokernel of $E^*\to E(t)$, then $Q=C(-t/2)$. The image after formal twisting is symplectic. The kernel is $Q^*$, and consequently

$$
[F]-[F^*]=[Q]-[Q^*],
\qquad
c_1(Q)=\alpha H,\quad
\operatorname{ch}_3(Q)=\gamma H^3.
\tag{4}
$$

All these identities may be read directly as Chern-character identities after multiplying the honest twisted bundles by $\exp(\pm tH/2)$.

Transversality of the smooth expected degeneracy scheme gives

$$
\mathcal N:=N_{X/\mathbf P^N}\simeq\bigwedge^2Q
\tag{5}
$$

in the formal notation; the honest bundle on the right is $\bigwedge^2C\otimes\mathcal O_X(-t)$. Adjunction gives

$$
(s-1)\alpha=N+1,
\qquad
\alpha=\frac72\ (s=5),\qquad \alpha=5\ (s=9).
\tag{6}
$$

The host class follows directly from the Pfaffian resolution, avoiding any convention about Schur $P$-polynomials. Write $m=2u+1$, $c_1(E)=a h$, and $\ell=a+ut$. The honest resolution is

$$
0\longrightarrow\mathcal O(-2\ell-t)
\longrightarrow E^*(-\ell-t)
\longrightarrow E(-\ell)
\longrightarrow\mathcal I_Y\longrightarrow0.
\tag{7}
$$

This is the grade-three Buchsbaum–Eisenbud resolution with the global twists recorded in [Kapustka–Kapustka, equations (1.1)–(1.2)](https://arxiv.org/html/1306.5628#S1). Since $\alpha=\ell+t/2$, its Chern-character identity is

$$
\operatorname{ch}(\mathcal O_Y)
=1-e^{-\alpha h}\bigl(\operatorname{ch}F-\operatorname{ch}F^*\bigr)
-e^{-2\alpha h}.
$$

The displayed formal factors correspond to the integer twists in (7). Expanding the degree-three term and using $\operatorname{codim}Y=3$ gives

$$
[Y]=\operatorname{ch}_3(\mathcal O_Y)
=\left(\frac{\alpha^3}{3}-2\gamma\right)h^3,
\qquad
\boxed{\delta=\frac{\alpha^3}{3}-2\gamma.}
\tag{8}
$$

Indeed, $\operatorname{ch}F-\operatorname{ch}F^*=2\alpha h+2\gamma h^3+\cdots$, which makes the cancellation in degrees one and two explicit. Equivalently, the class is $c_1(F)c_2(F)-c_3(F)$.

## Euler identity

For any rank-$s$ bundle $Q$, expansion in Chern roots gives

$$
\operatorname{ch}_2\!\left(\bigwedge^2Q\right)
=(s-2)\operatorname{ch}_2(Q)+\frac12c_1(Q)^2,
$$

$$
\operatorname{ch}_3\!\left(\bigwedge^2Q\right)
=(s-4)\operatorname{ch}_3(Q)+c_1(Q)\operatorname{ch}_2(Q).
\tag{9}
$$

On the other hand, the tangent-normal sequence and $c_1(X)=0$ give

$$
\operatorname{ch}_2(\mathcal N)=\frac{N+1}{2}H^2+c_2(X),
\qquad
\operatorname{ch}_3(\mathcal N)=\frac{N+1}{6}H^3-\frac12c_3(X).
\tag{10}
$$

For $s=5$, equations (6), (9), and (10) yield

$$
\operatorname{ch}_2(Q)=\frac7{24}H^2+\frac13c_2(X),
$$

$$
e=\left(\frac{21}{8}-2\gamma\right)d-\frac73q.
$$

Eliminating $\gamma$ with (8) gives

$$
\boxed{3e=(3\delta-35)d-7q\qquad(s=5).}
\tag{11}
$$

For $s=9$, the corresponding calculations are

$$
\operatorname{ch}_2(Q)=\frac{15}{14}H^2+\frac17c_2(X),
$$

$$
e=\left(\frac{55}{21}-10\gamma\right)d-\frac{10}{7}q,
$$

and therefore

$$
\boxed{7e=(35\delta-1440)d-10q\qquad(s=9).}
\tag{12}
$$

These identities connect the host degree to intrinsic Chern numbers of its deepest smooth stratum. They are valid even when the host is nonnormal.

## Two generated bundles

The following calculation applies to every smooth threefold with $c_1(X)=0$ embedded in projective space. Put $G=\mathcal N(-1)$. The Euler sequence and the tangent-normal sequence give a surjection

$$
\mathcal O_X^{N+1}\longrightarrow G.
$$

Let $K$ be its rank-four kernel. Both $G$ and $K^*$ are globally generated vector bundles:

$$
0\longrightarrow K\longrightarrow\mathcal O_X^{N+1}
\longrightarrow G\longrightarrow0,
\qquad
\mathcal O_X^{N+1}\twoheadrightarrow K^*.
\tag{13}
$$

Directly twisting (10), or using the tangent-normal sequence in $K$-theory, gives

$$
c_1(G)=4H,
\qquad c_2(G)=10H^2-c_2(X),
$$

$$
c_3(G)=20H^3-6Hc_2(X)-c_3(X).
\tag{14}
$$

Since $c(K)c(G)=1$,

$$
c_3(K^*)=c_1(G)^3-2c_1(G)c_2(G)+c_3(G)
=4H^3+2Hc_2(X)-c_3(X).
\tag{15}
$$

The third Chern number of a globally generated vector bundle of rank at least three on a smooth projective threefold is nonnegative. One elementary proof chooses general sections giving a trivial subbundle of corank three: its rank-drop locus has expected codimension four and is empty. The resulting rank-three quotient remains globally generated, and the zero scheme of a general section represents its top Chern class as an effective zero-cycle.

Apply this to both bundles in (13). Equations (14)–(15) give

$$
\boxed{e\le20d-6q,\qquad e\le4d+2q.}
\tag{16}
$$

No sign assumption on $q$, Kodaira vanishing, or second-Chern-class pseudo-effectivity theorem is needed.

## Elimination and boundedness

For $s=5$, substitute (11) into (16):

$$
(95-3\delta)d-11q\ge0,
\qquad
(47-3\delta)d+13q\ge0.
$$

Thirteen times the first inequality plus eleven times the second gives

$$
(1752-72\delta)d\ge0.
$$

As $d>0$ and $\delta$ is an integer, $\delta\le\lfloor73/3\rfloor=24$.

For $s=9$, substitution of (12) gives

$$
(1580-35\delta)d-32q\ge0,
\qquad
(1468-35\delta)d+24q\ge0.
$$

Three times the first inequality plus four times the second gives

$$
(10612-245\delta)d\ge0,
$$

so $\delta\le\lfloor1516/35\rfloor=43$. This proves (1).

Integral projective subvarieties of fixed projective space and bounded degree form a bounded family. The bounded-host/Fitting argument in [the host note](pfaffian-fano-host-bound.md) now applies without its earlier klt hypothesis: (3) recovers $X$ from the embedded host independently of $E$, its rank, or its matrix presentation. Therefore these threefolds are bounded.

There is also a direct route using the [local polar criterion](pfaffian-host-local-polar-criterion.md). Boundedness of the hosts supplies a uniform integer $D$ for which every $\mathcal I_Y(D)$ is globally generated. Its restriction to the rank-$s$ bundle $\mathcal I_Y\otimes\mathcal O_X$ then has rank at least three at every point. That criterion bounds $\deg X$, and fixed ambient space plus bounded degree again gives boundedness. This avoids any need to commute reduction with Fitting ideals in a family.

Passing to the smooth locus of a finite-type Hilbert family gives a smooth proper family after stratification. Its Betti and Hodge numbers take only finitely many values. Thus both formats have a uniform Hodge bound. The proof does not calculate the resulting numerical Hodge constant.

## Consequence for the presentation route

The arbitrary nonsplit symmetric cases and the ordinary square-matrix cases were already bounded by scalar determinant jets in [Nonsplit determinant jet bound](nonsplit-determinant-jet-bound.md). The present argument closes the remaining odd-corank-five and odd-corank-nine alternating cases. The lower alternating formats are the quintic hypersurface and the codimension-three projective-six-space case treated in [Nonsplit Pfaffian cohomology bound](nonsplit-pfaffian-cohomology-bound.md).

Accordingly, arbitrary-rank and arbitrary-twist symmetric or alternating bundle presentations whose entire smooth Calabi–Yau threefold locus has the expected codimension do not yield an unbounded Hodge family. This does not say that every Calabi–Yau threefold admits one of these presentations, and it does not cover arbitrary nonsquare ordinary matrices.

As a numerical check on (11), the Grassmannian linear-section example has $(\delta,d,q,e)=(14,42,84,-98)$, and both sides equal $-294$. Applying the same character computation in corank three recovers the familiar projective-six-space identity $e=35d-d^2-7q$. These checks agree with the direct resolution derivation; they are not substitutes for it.
