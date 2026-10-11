# Boundedness from a nef and big fourfold extension

## Result

Let $X$ be a smooth connected projective threefold with

\[
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\]

Suppose that $X$ is an effective Cartier divisor on a normal projective fourfold $Y$, and that $D=\mathcal O_Y(X)$ is nef and big. Put $H=D|_X$. Ampleness of $H$ is **not** assumed.

Then $D$ is semiample and descends as an ample Cartier line bundle $A$ to its normal ample model

\[
f:Y\longrightarrow Z.
\]

The image $W=f(X)$ is a normal ample Cartier divisor, $W\in|A|$, and

\[
g=f|_X:X\longrightarrow W
\]

is a crepant resolution of a canonical Gorenstein threefold with $K_W\sim0$. Moreover,

\[
\boxed{K_Z\sim-A,\qquad Z\text{ is Gorenstein}.}
\tag{1}
\]

Exactly one of the following occurs.

* $Z$ is a canonical Gorenstein Fano fourfold.
* $Z$ is the generalized projective cone over the polarized canonical threefold $(W,A|_W)$.

In the first case, the dimension-four canonical Fano volume bound $V_4$ gives

\[
\boxed{H^3=D^4=A^4\le V_4.}
\tag{2}
\]

All smooth threefolds $X$ satisfying this first alternative have uniformly bounded Hodge numbers. This includes arbitrary projective crepant resolutions of $W$, with divisorial or small exceptional loci. No Picard-rank bound, primitivity assumption, or bound on the number of exceptional divisors is required separately.

This strengthens [ample-fourfold-extension.md](ample-fourfold-extension.md), whose nef-and-big variant still required $H$ to be ample. The new steps are Cartier descent without ampleness on $X$, rational singularities along a singular section, and the passage from bounded nef degree to bounded Hodge numbers. The conclusion is a synthesis of the cited theorems and the argument below; it is pending independent review.

## Restriction and vanishing

Since $D$ is nef and big on a fourfold,

\[
H^3=D^4>0.
\]

Thus $H$ is nef and big on the smooth Calabi–Yau threefold $X$. Kawamata–Viehweg vanishing, Serre duality, and the assumed vanishings at twist zero give

\[
H^1(X,kH)=H^2(X,kH)=0
\qquad(k\in\mathbf Z).
\tag{3}
\]

Take a projective resolution $p:\widetilde Y\to Y$. Normality, Leray, and the projection formula give

\[
H^1(Y,-mD)\hookrightarrow H^1(\widetilde Y,-mp^*D)=0
\qquad(m>0),
\]

where the last equality follows by Serre duality and Kawamata–Viehweg vanishing on the smooth fourfold. The exact sequence

\[
0\longrightarrow\mathcal O_Y((k-1)D)
\xrightarrow{\,t\,}\mathcal O_Y(kD)
\longrightarrow\mathcal O_X(kH)\longrightarrow0
\tag{4}
\]

then propagates $H^1$-vanishing from negative twists to every integer:

\[
\boxed{H^1(Y,kD)=0\quad(k\in\mathbf Z).}
\tag{5}
\]

No rational-singularity or Cohen–Macaulay hypothesis on the original ambient $Y$ has been used.

## Semiampleness and Cartier descent

The base-point-free theorem applied to $(X,0)$ and $H$ says that **every sufficiently large integer** $m$ has $mH$ globally generated. This stronger formulation, rather than freeness only for divisible $m$, is recorded in [Fujino, *Base point free theorems*, Theorem 2.1](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re07.pdf).

Every section of $mH$ lifts to $mD$ by (4)–(5). These sections remove all base points on $X$. The section $t^m$ is nonzero outside $X$. Hence $mD$ is globally generated for every sufficiently large $m$.

Let $f:Y\to Z$ be the contraction with connected fibers associated to $D$, and choose $k>0$ with $kD=f^*B$ for an ample Cartier $B$. Because $D$ is big, $f$ is birational. Its target is normal. For sufficiently large $m$, the morphisms defined by $mD$ and $(m+1)D$ are constant on every connected fiber of $f$: each globally generated bundle has degree zero on every curve in that fiber. The morphisms therefore descend to $Z$, giving Cartier line bundles $A_m,A_{m+1}$ with

\[
f^*A_m\simeq mD,
\qquad f^*A_{m+1}\simeq(m+1)D.
\]

Define $A=A_{m+1}\otimes A_m^{-1}$. Then $f^*A\simeq D$. Pullback is injective on line bundles because $f_*\mathcal O_Y=\mathcal O_Z$. It follows that $A^{\otimes k}\simeq B$, so $A$ is ample. Thus $D$ itself descends as a Cartier line bundle, without an index ambiguity.

The section $t\in H^0(Y,D)=H^0(Z,A)$ cuts out an effective ample Cartier divisor $W$ on $Z$, and $f^*W=X$ as Cartier divisors. Taking section rings in (4) gives

\[
R(Y,D)/(t)\simeq R(X,H).
\tag{6}
\]

Therefore $W=\operatorname{Proj}R(X,H)$, with its scheme structure. A full section ring of a line bundle on a normal variety is integrally closed, so $W$ is normal and integral. The map $g:X\to W$ is the birational contraction associated to $H$, with $H=g^*(A|_W)$.

## Canonical section and ambient Gorenstein property

Choose a nowhere-vanishing three-form on $X$. On the open set where $g$ is an isomorphism, it defines a rational top form on $W$. Since a proper birational map to a normal variety is an isomorphism at each codimension-one generic point of the target, this form has divisor zero on $W$. Thus $K_W\sim0$ is Cartier. Its pullback has divisor zero on $X$ as well, and

\[
K_X=g^*K_W.
\]

Computing discrepancies on any resolution dominating $X$ shows that $W$ is canonical. In particular it is rational and Cohen–Macaulay, hence Gorenstein. This establishes the claimed crepant resolution without presupposing mild singularities of the ample model.

Rationality of $W$ identifies the cohomology of $kA|_W$ with that of $kH$. Thus (3) implies that the full section ring $R(X,H)=R(W,A|_W)$ is Cohen–Macaulay. Its canonical module is itself, since $K_W\sim0$, so its $a$-invariant is zero.

The regular-element lifting and graded adjunction argument of [ample-fourfold-extension.md](ample-fourfold-extension.md) now applies to (6). It gives

\[
\omega_{R(Y,D)}\simeq R(Y,D)(-1).
\]

Sheafifying on $Z=\operatorname{Proj}R(Y,D)$, where $\mathcal O_Z(1)=A$ is Cartier, proves (1).

## Cone alternative

The Cartier divisor $W$ has rational singularities. Elkik's deformation theorem therefore implies that $Z$ has rational singularities in a neighborhood of $W$. See [Elkik, *Singularités rationnelles et déformations*, Theorem IV](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0047/PPN356556735_0047.pdf). Locally a Cartier equation presents the required flat deformation over a smooth curve.

The nonrational locus of $Z$ is closed and disjoint from the ample divisor $W$. It is consequently finite. The whole singular locus need **not** be finite, and no such assertion is needed here.

If the nonrational locus is nonempty, [Ishii, *Quasi-Gorenstein Fano 3-folds with isolated non-rational loci*, Proposition on pp. 335–336](https://www.numdam.org/article/CM_1991__77_3_335_0.pdf), applies in dimension four. Its relative-canonical-algebra finite-generation hypothesis follows from BCHM exactly as in the ample-extension note. It makes $Z$ a generalized projective cone over a normal threefold with trivial canonical class and rational singularities. The section $W$ avoids the nonrational vertex. Projection from that vertex identifies $W$ with the cone base, with polarization $A|_W$.

If the nonrational locus is empty, $Z$ is rational and Gorenstein. Hence it is canonical, and (1) makes it a canonical Gorenstein Fano fourfold. [Birkar, *Singularities of linear systems and boundedness of Fano varieties*, Theorem 1.1](https://arxiv.org/pdf/1609.05543), with dimension four and $\epsilon=1$, gives (2).

## Hodge bound

Effective base-point freeness gives an integer $b$, depending only on dimension three, such that $bH$ is globally generated for every nef and big Cartier $H$ on a smooth threefold with $K_X\sim0$. One may take $b=1536$, by [Fujino, *Effective base point free theorem for log canonical pairs — Kollár type theorem*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf), with $n=3$ and $a=1$. In the nonconical alternative,

\[
(bH)^3\le b^3V_4.
\]

[Borisov–Li, *On complete intersections with trivial canonical class*, Corollary 3.3](https://arxiv.org/html/1404.7490#S3), states that fixed-dimensional weak Calabi–Yau varieties carrying a big base-point-free Cartier divisor of bounded top self-intersection have only finitely many stringy $E$-functions. Apply it **directly to the smooth $X$** and the divisor $bH$. Its stringy $E$-function is its ordinary Hodge–Deligne polynomial. For a smooth projective variety each coefficient is $(-1)^{p+q}h^{p,q}$, so finiteness of these polynomials gives the desired uniform Hodge bound.

Equivalently, apply the theorem to $(W,bA|_W)$ and use Batyrev's invariance under crepant resolution. The latter formulation and the more general bounded-family statement are developed in [crepant-bounded-family.md](crepant-bounded-family.md). The direct application to $X$ already proves the result; it requires no simultaneous family of all crepant resolutions.

A Chern bound also follows. Replace $b$ by a fixed multiple if needed and choose a smooth connected general $S\in|bH|$. It is a minimal surface of general type because $K_S=bH|_S$ is nef and big. Riemann–Roch and (3) give

\[
K_S^2=b^3H^3,
\qquad p_g(S)=\frac{b^3H^3}{6}+\frac{b\,c_2(X)\cdot H}{12}-1.
\]

The surface Noether inequality yields

\[
\boxed{c_2(X)\cdot H\le4b^2V_4+\frac{36}{b}.}
\tag{7}
\]

The constants are qualitative; no numerical evaluation or sharpness is claimed.

## Scope and remaining gap

The nonconical condition concerns the **ample model $Z$**, not the original $Y$. The positive-section construction

\[
Y=\mathbf P_X(\mathcal O_X\oplus H)
\]

works for every smooth Calabi–Yau threefold and every nef and big $H$. Its positive section is nef and big, while its ample model is the generalized projective cone over the ample model of $(X,H)$. Therefore smoothness or nonconicality of the original $Y$ does not imply boundedness by this argument.

Likewise, the theorem does not say that every Calabi–Yau threefold admits a nonconical nef-and-big fourfold extension. Infinitesimal extension classes, a Hilbert series, and local smoothing data do not supply that global geometric condition. The general uniform Hodge-boundedness question remains unresolved.
