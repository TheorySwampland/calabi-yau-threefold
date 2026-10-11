# Chern budget for a type-III contraction

Research date: 2026-10-12. Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be an integral ample divisor, and put $m=c_2(X)\cdot H$. This note proves a bound for a pairwise disjoint collection of smooth elliptic ruled exceptional divisors. If $H$ is very ample, the number of these divisors is at most $\lfloor4m/9\rfloor$, hence **at most five when $m=12$**. The proof combines an explicit nef correction with the positive local contribution of a transverse $A_1$ singularity to the orbifold second Chern class.

The argument is complete within the stated scope. It does not bound intersecting configurations, nonnormal exceptional divisors, all higher-genus ruled exceptional divisors, or the full Picard number. In particular, it does not resolve the global Hodge question or the full [fixed-Chern question](fixed-chern.md).

Follow-up estimates cover three additional subclasses: [ruled-type-iii-budget.md](ruled-type-iii-budget.md) handles disjoint smooth bundles of every positive base genus; [elliptic-ade-budget.md](elliptic-ade-budget.md) handles the specified intersecting smooth elliptic ADE configurations without vertex monodromy; and [nonnormal-type-iii-budget.md](nonnormal-type-iii-budget.md) handles rational and unramified elliptic normalization cases. They retain explicit exclusions for more general intersections, singular ruling fibers, and higher-genus nonnormal divisors. Small rays require a different mechanism: [small-ray-chern-obstruction.md](small-ray-chern-obstruction.md) gives both a sheaf obstruction and infinitely many dependent rays on a fixed polarized example.

## Elliptic statement

Let $E_1,\ldots,E_n$ be pairwise disjoint exceptional divisors of primitive type-III contractions on $X$. Assume that each $E_i$ is a smooth $\mathbf P^1$-bundle over a smooth elliptic curve $C_i$. In particular, there are no reducible or multiple ruling fibres. Let $F_i$ denote a fibre and set

\[
d_i=H\cdot F_i,\qquad M_i=H|_{E_i},\qquad s_i=\frac{M_i^2}{d_i}.
\tag{1}
\]

Then $s_i$ is a positive integer and

\[
\boxed{\frac34\sum_{i=1}^n s_i\leq m.}
\tag{2}
\]

Consequently $n\leq\lfloor4m/3\rfloor$ for ample $H$. For very ample $H$, let $n_{-1}$ count the $E_i$ whose normalized ruled invariant is $e_i=-1$, and let $n_{\geq0}$ count those with $e_i\geq0$. The stronger conclusion is

\[
\boxed{n_{-1}+2n_{\geq0}\leq\left\lfloor\frac{4m}{9}\right\rfloor.}
\tag{3}
\]

Thus $m=12$ allows at most five such divisors in total, and at most two if every $e_i$ is nonnegative. No assumption on the fundamental group is used.

## Nef correction

Choose a minimal section $S_i$ on $E_i$, and use the usual ruled-surface notation

\[
S_i^2=-e_i,\qquad S_i\cdot F_i=1,\qquad F_i^2=0,\qquad
M_i\equiv d_iS_i+b_iF_i.
\tag{4}
\]

Here $d_i,b_i,e_i$ are integers. Since the base has genus one,

\[
K_{E_i}\equiv-2S_i-e_iF_i,\qquad
M_i^2=d_i(2b_i-d_ie_i),\qquad
s_i=2b_i-d_ie_i\in\mathbf Z_{>0}.
\tag{5}
\]

Positivity follows from $M_i^2>0$ and $d_i>0$. Adjunction gives $E_i|_{E_i}=K_{E_i}$. Define

\[
L=H+\sum_i\frac{d_i}{2}E_i.
\tag{6}
\]

Disjointness and (5) yield

\[
L|_{E_i}\equiv M_i+\frac{d_i}{2}K_{E_i}
\equiv\frac{s_i}{2}F_i.
\tag{7}
\]

Thus $L$ is nonnegative on every curve in $E_i$, and it vanishes exactly on ruling fibres there. If a curve $\Gamma$ is outside all the $E_i$, every $E_i\cdot\Gamma$ is nonnegative, so $L\cdot\Gamma\geq H\cdot\Gamma>0$. It follows that $L$ is nef. It is big because it is the sum of an ample divisor and an effective rational divisor.

The base-point-free theorem therefore gives a birational contraction $f:X\to Y$ and an ample rational Cartier divisor $A$ on $Y$ with $L=f^*A$. The entire contracted locus consists of the selected ruling fibres. Locally near each $E_i$, this is the same contraction as the given primitive contraction. In particular, its image is the smooth curve $C_i$, and the generic transverse singularity is $A_1$. The latter assertion also follows by taking a transverse surface: its minimal resolution has one exceptional $(-2)$-curve. The target is a canonical Calabi–Yau threefold and the contraction is crepant.

The construction only asserts that $kL=f^*A_k$ for some sufficiently divisible even integer $k$ and some ample Cartier divisor $A_k$ on $Y$. It does **not** assert that $2L$ descends as a Cartier divisor. No upper bound for $k$ is needed below.

For a smooth ruled surface over an elliptic curve, $e(E_i)=K_{E_i}^2=0$. Hence the tangent-normal sequence gives

\[
c_2(X)\cdot E_i=e(E_i)-K_{E_i}^2=0,
\qquad
c_2(X)\cdot L=m.
\tag{8}
\]

The fibre classes are independent: $E_i\cdot F_j=-2\delta_{ij}$. The relative Picard rank of $f$ is therefore $n$.

## Orbifold localization

The following general formula supplies the positive cost that (8) alone does not detect. Let $f:X\to Y$ be a crepant resolution of a projective canonical threefold with $K_Y\equiv0$. Write $C_j$ for the irreducible components of its one-dimensional singular locus. At a general point of $C_j$, assume the transverse singularity is an ADE surface singularity of rank $r_j$ and local group $G_j\subset\mathrm{SL}_2(\mathbf C)$. These are the usual generic transverse singularities of a canonical threefold. For every ample rational Cartier divisor $A$ on $Y$,

\[
\boxed{
c_2(X)\cdot f^*A
=\widehat c_2(Y)\cdot A
+\sum_j\left(r_j+1-\frac1{|G_j|}\right)(A\cdot C_j).
}
\tag{9}
\]

Here $\widehat c_2$ denotes the orbifold second Chern class, which is different from the second Chern class obtained by pushing forward the class of a resolution. It is defined using the quotient structure in codimension two; a global quotient presentation of $Y$ is unnecessary. Isolated worse singularities and finitely many special points on the $C_j$ do not contribute to (9).

For completeness, take a sufficiently divisible $q$ and a general surface $T\in|qA|$ avoiding these finitely many points and meeting each $C_j$ transversely. Its inverse image $\widetilde T\subset X$ is the minimal resolution of its ADE singularities. The surface correction is

\[
c_2(\widetilde T)-\widehat c_2(T)
=\sum_j(qA\cdot C_j)\left(r_j+1-\frac1{|G_j|}\right).
\tag{10}
\]

This is the standard Euler correction: the exceptional ADE tree has Euler number $r_j+1$, while its orbifold point contributes $1/|G_j|$. The formula, including all ADE coefficients, is explicitly recorded in [Roulleau, *On generalized Kummer surfaces and the orbifold Bogomolov–Miyaoka–Yau inequality*, Trans. Amer. Math. Soc. 371 (2019), §2.5, p. 7656](https://doi.org/10.1090/tran/7507), with an [author offprint](https://www.i2m.univ-amu.fr/perso/xavier.roulleau/Site_Pro_English/Publications_files/Roulleau,%20On%20generalized%20kummer%20surfaces%20and%20the%20orbifold%20Bogomolov-Miyaoka-Yau%20inequality.pdf#page=6).

Adjunction on the smooth resolution and on the orbifold smooth locus gives

\[
c_2(\widetilde T)=c_2(X)\cdot f^*(qA)+(qA)^3,
\qquad
\widehat c_2(T)=\widehat c_2(Y)\cdot qA+(qA)^3.
\tag{11}
\]

Subtracting and dividing by $q$ proves (9). [Graf–Kirschner, *Finite quotients of three-dimensional complex tori*, Ann. Inst. Fourier 70 (2020), Proposition 6.9, pp. 905–906](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=25) proves

\[
\widehat c_2(Y)\cdot A\geq0
\tag{12}
\]

for projective klt threefolds with numerically trivial canonical class. Their Proposition/Definition 5.3 distinguishes the birational second Chern class from the orbifold class. Scaling extends the stated positivity for ample line bundles to the rational Cartier $A$ used here.

As a separate consequence, if $A$ is Cartier and the singular curve locus is nonempty, then $A\cdot C_j\geq1$ and

\[
\sum_j r_j<c_2(X)\cdot f^*A.
\tag{13}
\]

This bounds the rank contributed by divisors dominating curves, including configurations with higher ADE rank. It does not count divisors mapping to isolated points. For an arbitrary polarization on $X$, obtaining such a descended Cartier divisor with controlled Chern degree is an additional problem.

## Elliptic cost

Apply (9) to the contraction (6). Every generic transverse singularity is $A_1$, so $r_i=1$, $|G_i|=2$, and the coefficient is $3/2$. Equation (7) gives

\[
A\cdot C_i=\frac{s_i}{2}.
\tag{14}
\]

This positive half-integer lower bound comes directly from the integral ruled-surface lattice. It does not require a bound for the Cartier index of $A$ on $Y$. Combining (8), (9), (12), and (14) proves

\[
m=\widehat c_2(Y)\cdot A+\frac34\sum_i s_i
\geq\frac34\sum_i s_i,
\tag{15}
\]

which is (2).

Suppose now that $H$ is very ample. Its restriction $M_i$ is very ample on $E_i$. The normalized invariant of a ruled surface over an elliptic curve satisfies $e_i\geq-1$.

* If $e_i\geq0$, the minimal section $S_i$ is a smooth elliptic curve. Therefore $M_i\cdot S_i=b_i-d_ie_i\geq3$, giving $s_i=2(b_i-d_ie_i)+d_ie_i\geq6$.
* If $e_i=-1$, there is a smooth elliptic curve $B_i\subset E_i$ with $B_i\equiv2S_i-F_i$. This is [Gallego–Purnaprajna, *Normal presentation on elliptic ruled surfaces*, J. Algebra 186 (1996), Proposition 3.2 and (3.2.4)](https://arxiv.org/pdf/alg-geom/9511013#page=8). Hence $s_i=M_i\cdot B_i\geq3$.

Only the elementary fact that a very ample line bundle on a smooth elliptic curve has degree at least three is used; projective normality of $H$ or $M_i$ is unnecessary. Thus

\[
3n_{-1}+6n_{\geq0}\leq\sum_i s_i\leq\frac{4m}{3},
\tag{16}
\]

which proves (3).

## Rational side bound

For comparison, let $E\to C$ be a normal exceptional conic bundle of a primitive type-III contraction, and write $g=g(C)$. Let $a_r$ be the number of line-pair fibres with an $A_r$ singularity on $E$, including $r=0$ for a smooth intersection of the two components, and let $b_s$ be the number of double-line fibres with a $D_s$ singularity. Set

\[
N=\sum_{r\geq0}a_r(r+1)+\sum_{s\geq2}b_s s.
\tag{17}
\]

[Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, New Trends in Algebraic Geometry (1999), Lemma 3.2](https://arxiv.org/pdf/alg-geom/9707008#page=8) gives

\[
E^3=K_E^2=8(1-g)-N.
\tag{18}
\]

Since $E$ has rational double point singularities and is a conic bundle over $C$, one has $\chi(\mathcal O_E)=1-g$. Riemann–Roch on $X$, applied to $0\to\mathcal O_X(-E)\to\mathcal O_X\to\mathcal O_E\to0$, yields

\[
\boxed{c_2(X)\cdot E=12(1-g)-2E^3=4(g-1)+2N.}
\tag{19}
\]

Thus a negative value occurs only for $g=0$ and $N=0$ or $1$. [Oguiso–Peternell, *Calabi–Yau threefolds with positive second Chern class*, Comm. Anal. Geom. 6 (1998), Proposition 4.4, pp. 164–165](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1805786902546571265-1805786902546571265-5fe215890b0ca28d8e9b8695af478bbd.pdf#page=12) proves that $E+2H$ is nef for a normal type-III exceptional divisor and integral ample $H$. Although the surrounding section assumes that $c_2$ is strictly positive on the nef cone, the proof of this nefness statement uses only the contraction geometry and integrality of $H$, so the statement applies here.

For pairwise disjoint such divisors with negative $c_2$-pairing, $2H+\sum_i E_i$ is nef: on a curve contained in one $E_i$, the other $E_j$ restrict trivially; outside their union all intersection contributions are nonnegative. Applying $c_2(X)$ to this nef class gives

\[
4u_0+2u_1\leq2m,
\qquad\boxed{2u_0+u_1\leq m,}
\tag{20}
\]

where $u_N$ counts the selected rational conic bundles with the indicated $N$. In particular, the number of selected smooth rational $\mathbf P^1$-bundles is at most $\lfloor m/2\rfloor$. This argument alone does not charge the cases $(g,N)=(1,0)$ or $(0,2)$, whose value in (19) is zero. The elliptic theorem above resolves the first of these two cases under its disjointness and smoothness assumptions.

## Remaining obstruction

For a smooth ruled exceptional surface over a curve of genus $g>1$, formula (19) gives $c_2(X)\cdot E=4(g-1)>0$. The analogous correction $H+(H\cdot F)E/2$ increases the Chern degree by $2(H\cdot F)(g-1)$. Thus the elliptic proof cannot be reused with the same fixed budget. Intersecting ADE configurations also require simultaneous control of the rational polarization degrees on their singular curves; (13) supplies a bound once a Cartier polarization with controlled Chern degree is available, but does not provide that polarization.

The result established here is therefore a positive bound for one concrete class of exceptional rank that is invisible to the direct pairing $c_2(X)\cdot E$. No family with growing Hodge numbers at fixed $c_2\cdot H$ is constructed.
