# Del Pezzo nef bundle bound in the excess-two branch

Date: 2026-10-14.

Status: derived argument, pending independent review. The conclusion is conditional on the stated nefness of the normalized bundle. It does not establish that nefness or address arbitrary Calabi–Yau threefolds.

## Statement

Let \(Y\) be a smooth complex projective variety of dimension \(n\geq11\), with

\[
\operatorname{Pic}(Y)=\mathbb Z[M],\qquad M\text{ ample},\qquad -K_Y=(n-1)M.
\]

Let \(F\) be a nef vector bundle of rank \(r=n-3\) with \(\det F=M^{\otimes2}\), and put \(E=F\otimes M\). If a regular section of \(E\) has a smooth threefold zero locus \(X\), then

\[
\boxed{(M|_X)^3\leq124.}
\]

The resulting smooth threefolds are algebraically bounded by the bounded-polarization-volume criterion already recorded in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md). In particular, their Hodge vectors form a finite set.

The proof establishes either global generation of \(F\), followed by reduction of its Chern class to that of a rank-four bundle, or an exceptional numerical case with \((M|_X)^3=4\). No global generation of \(M\) is assumed.

## Del Pezzo input

Kuznetsov–Prokhorov, *On higher-dimensional del Pezzo varieties*, [arXiv:2206.01549](https://arxiv.org/pdf/2206.01549), supplies the following facts.

* Theorem 1.2 classifies del Pezzo varieties. For smooth \(Y\) of dimension at least seven, \(d=M^n\) lies in \(\{1,2,3,4\}\). These cases are respectively a sextic in \(\mathbb P(1^n,2,3)\), a quartic in \(\mathbb P(1^{n+1},2)\), a cubic hypersurface, and an intersection of two quadrics. The higher-degree non-conical cases have dimension at most six; their cones are singular.
* Proposition 2.2 gives a smooth fundamental ladder for smooth \(Y\). In degree one, \(|M|\) has a single smooth basepoint; global generation therefore cannot be assumed.
* Lemma 2.4 gives smooth linear surface sections through each smooth point in degree at least two. Remark 2.5 states the same assertion in degree one, with its proof omitted. Stopping the ladder in dimension three gives a smooth threefold section through every point.

The numerical cohomology input is

\[
H^4(Y,\mathbb Q)=\mathbb Q\,M^2.
\]

Indeed, all four models are complete intersections of ample hypersurfaces in ordinary or weighted projective space. Apply Mavlyutov, *Cohomology of complete intersections in toric varieties*, [Pacific Journal of Mathematics 191 (1999), Proposition 1.4, page 134](https://msp.org/pjm/1999/191-1/pjm-v191-n1-p08-p.pdf): ambient cohomology restricts isomorphically in degrees below the dimension of the complete intersection. Weighted projective space has one-dimensional even rational cohomology.

Every smooth threefold section \(T\) used below is cut out by \(r=n-3\) sections of the original \(M\), not merely by divisors whose sections exist on intermediate members. The required lifting follows at each ladder step from

\[
0\longrightarrow\mathcal O_{Y_k}\longrightarrow M|_{Y_k}
\longrightarrow M|_{Y_{k-1}}\longrightarrow0
\]

and \(H^1(Y_k,\mathcal O_{Y_k})=0\). The intermediate members are smooth Fano varieties. Adjunction and Grothendieck–Lefschetz give

\[
-K_T=2M|_T,\qquad\operatorname{Pic}(T)=\mathbb Z[M|_T].
\]

## Segre positivity on the threefold section

Use the positive Segre convention

\[
\sigma_j(F)=\pi_*\eta^{r-1+j},\qquad
\pi:\mathbb P_Y(F)\longrightarrow Y,\qquad
\eta=c_1(\mathcal O_{\mathbb P(F)}(1)).
\]

Thus \(\sigma_1=c_1\), \(\sigma_2=c_1^2-c_2\), and \(\sigma_3=c_1^3-2c_1c_2+c_3\). Define

\[
a_j=\int_Y\sigma_j(F)M^{n-j}
=\int_{\mathbb P(F)}\eta^{r-1+j}(\pi^*M)^{n-j}.
\]

All \(a_j\) are nonnegative because both divisor classes on the right are nef; moreover \(a_0=d>0\) and \(a_1=2d>0\).

Suppose \(a_3=0\). The mixed-intersection Khovanskii–Teissier inequalities, obtained also by approximating both nef classes by ample classes, imply for every \(j>3\)

\[
a_3^{\,j}\geq a_0^{\,j-3}a_j^{\,3}.
\]

Consequently \(a_j=0\) for all \(j\geq3\). This uses the full interpolation inequality; local log-concavity without the no-internal-zero property would not alone suffice.

Each \(\sigma_j(F)\) is pseudoeffective: approximate the nef tautological class by ample classes, take complete intersections, and push their classes to \(Y\). A pseudoeffective class with zero degree against the complementary power of an ample class is numerically zero. One justification is to represent the approximating effective cycles by positive integration currents: their mass against a fixed Kähler form is the degree, and zero limiting mass forces the limiting cohomology class to vanish. We therefore have

\[
\sigma_j(F)=0\quad\text{numerically for }3\leq j\leq n.
\]

Since \(H^4(Y,\mathbb Q)=\mathbb Q M^2\), write \(\sigma_2(F)=bM^2\) numerically, with \(b\geq0\). The inverse Chern–Segre identity now gives

\[
c_j(F)-2M c_{j-1}(F)+bM^2c_{j-2}(F)=0.
\]

Inductively \(c_j(F)=\gamma_jM^j\) numerically, with

\[
\gamma_0=1,\qquad\gamma_1=2,\qquad
\gamma_j=2\gamma_{j-1}-b\gamma_{j-2}.
\]

The rank condition gives \(\gamma_{r+1}=\gamma_{r+2}=0\); these are genuine numerical equalities because \(r+2=n-1\leq n\) and powers of the ample class remain nonzero. If \(b=0\), the recurrence gives \(\gamma_{r+1}=2^{r+1}\), a contradiction. If \(b>0\), the two consecutive zero values propagate backwards through the recurrence to \(\gamma_0=0\), again a contradiction. Hence

\[
\boxed{a_3>0.}
\]

For every smooth threefold section \(T\), this is exactly

\[
\int_T\bigl(c_1(F|_T)^3-2c_1(F|_T)c_2(F|_T)+c_3(F|_T)\bigr)>0.
\]

## Lifting section from the threefold

For \(1\leq i<r\), Kodaira vanishing on \(\mathbb P(F)\) gives

\[
H^i(Y,F(-iM))=0.
\]

In fact, \(K_{\mathbb P(F)}=-r\eta-r\pi^*M\), so

\[
(\eta-i\pi^*M)-K_{\mathbb P(F)}
=(r+1)\eta+(r-i)\pi^*M
\]

is ample: \(\eta\) is nef and relatively ample, and \(r-i>0\). The projective-bundle direct-image formula identifies the indicated cohomology groups.

At the endpoint \(i=r\), use

\[
F(-rM)=K_Y\otimes F(2M).
\]

The Le Potier vanishing theorem gives \(H^q(Y,K_Y\otimes F(2M))=0\) for \(q\geq r\). A primary source with exactly this scope is Manivel, *Vanishing theorems for ample vector bundles*, [arXiv:alg-geom/9603012, Theorem A, page 1](https://arxiv.org/pdf/alg-geom/9603012): specialize its nef vector bundle to \(F\), its ample line bundle to \(2M\), and its exterior factor to \(\bigwedge^1F\), with differential degree \(p=n\). Equivalently, \(F(2M)\) is ample and has rank \(r\).

Thus

\[
H^i(Y,F(-iM))=0\qquad(1\leq i\leq r).
\]

Tensor the Koszul resolution of the regular complete intersection \(T\) by \(F\). These vanishings imply \(H^1(Y,F\otimes\mathcal I_T)=0\), hence

\[
\boxed{H^0(Y,F)\twoheadrightarrow H^0(T,F|_T).}
\]

The endpoint Le Potier vanishing is essential to this argument. Nefness alone does not justify applying Kodaira vanishing when the horizontal coefficient \(r-i\) becomes zero.

## Global generation or the exceptional case

Fukuoka–Hara–Ishikawa, *Classification of rank two weak Fano bundles on del Pezzo threefolds of degree four*, [Mathematische Zeitschrift 301 (2022), Theorem 1.7, page 2888](https://eprints.gla.ac.uk/266661/1/266661.pdf), proves the following auxiliary result of unrestricted bundle rank: a nef bundle \(G\) on a smooth Picard-rank-one Fano threefold with \(\det G=-K_T\) and \(\int_T\sigma_3(G)>0\) is globally generated, except possibly when \(T\) is a degree-one del Pezzo threefold and

\[
G\simeq\mathcal O_T^{\oplus(r-2)}\oplus (M|_T)^{\oplus2}.
\]

All its hypotheses hold for \(G=F|_T\). There are two cases.

If an exceptional restriction occurs on any smooth threefold section, then \(d=1\) and

\[
\int_Yc_2(F)M^{n-2}=1,\qquad
\int_Yc_3(F)M^{n-3}=0.
\]

Put \(q_j=\int_Yc_j(F)M^{n-j}\). Nef Schur positivity gives

\[
0\leq q_j\leq2q_{j-1}.
\]

Here the upper bound is the nonnegativity of the Schur class \(c_1c_{j-1}-c_j\), multiplied by \(M^{n-j}\); it follows by approximation from the usual ample-bundle Schur positivity. Since \(q_3=0\), all \(q_j\) with \(j\geq3\) vanish. Therefore

\[
(M|_X)^3=\sum_{j=0}^r q_j=1+2+1=4.
\]

If no exceptional restriction occurs, take any \(y\in Y\) and a smooth threefold section \(T\ni y\). The bundle \(F|_T\) is globally generated, and all its sections lift to \(Y\). Hence the evaluation map for \(F\) is surjective at \(y\). Since \(y\) is arbitrary, \(F\) is globally generated on all of \(Y\). This includes the unique basepoint of \(|M|\) in degree one.

## Rank reduction and the volume bound

Suppose \(F\) is globally generated. More generally, let \(G\) be a globally generated bundle of rank \(k>4\) on \(Y\) with \(\det G=2M\), where \(k\leq r\). A general section has either empty zero locus or a smooth zero locus \(Z\) of dimension \(n-k\). If nonempty, adjunction gives

\[
-K_Z=(n-3)M|_Z.
\]

Each connected component is Fano. The Fano index bound gives

\[
n-3\leq\dim Z+1=n-k+1,
\]

which is impossible for \(k>4\). The required index bound can also be seen directly: if a smooth \(m\)-fold satisfies \(-K_Z=iL\) with \(L\) ample, then Kodaira vanishing and absence of negative sections force the degree-\(m\) polynomial \(\chi(Z,tL)\) to vanish at \(-1,\ldots,-(i-1)\); because \(\chi(Z,\mathcal O_Z)=1\), this implies \(i\leq m+1\).

Thus a general section of \(G\) is nowhere vanishing. Its quotient by \(\mathcal O_Y\) is locally free, globally generated, has rank \(k-1\), and has the same total Chern class. Iterating gives a globally generated rank-four quotient with the same total Chern class as \(F\). In particular,

\[
c_j(F)=0\qquad(j>4).
\]

The same nef Schur inequality as above gives \(0\leq q_j\leq2^jd\). Finally, the twist formula for the top Chern class has coefficient one in every term:

\[
c_r(F\otimes M)=\sum_{j=0}^r c_j(F)M^{r-j}.
\]

Consequently

\[
(M|_X)^3
=\int_YM^3c_r(E)
=\sum_{j=0}^4q_j
\leq d(1+2+4+8+16)
\leq4\cdot31=124.
\]

## Boundedness consequence and scope

The bundle \(E=F\otimes M\) is ample and \(\det E=(n-1)M=-K_Y\). Adjunction gives \(K_X\simeq\mathcal O_X\). The ample-bundle Lefschetz theorem and the Fano vanishing on \(Y\) show that \(X\) is connected and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), so the strict Calabi–Yau bounded-volume criterion applies.

Using the previously established very-ampleness multiplier, \(8M|_X\) is very ample and has cube at most \(512\cdot124=63488\). The existing Hilbert-polynomial argument then proves algebraic boundedness of every original \(X\), not just boundedness of a deformation representative.

The only nontrivial ambient input beyond the del Pezzo slice geometry is \(H^4(Y,\mathbb Q)=\mathbb Q M^2\). The Segre argument is reusable for a nef rank-\(r\) bundle with \(r+2\leq n\), first Chern class a positive multiple of \(M\), and this cohomology condition. It should not be transferred to an ambient variety with higher-dimensional codimension-two numerical cohomology without further work.
