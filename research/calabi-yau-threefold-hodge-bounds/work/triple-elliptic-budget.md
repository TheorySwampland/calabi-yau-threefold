# Triple elliptic budget

Date: 2026-10-12. Status: an explicit projective semistable construction with rational double surfaces and an elliptic triple curve, together with a fixed-topology obstruction for its natural twisting parameter. The calculations are exploratory and have not received independent review. They do not resolve the unrestricted Hodge bound.

The subsequent [mixed-boundary calculation](mixed-boundary-obstruction.md) realizes the high-genus surface lead at the end of this note. In its explicit caps, the normal budget bounds the total correction genus by six; split ruled insertion and the stated single-curve automorphism correction do not amplify it. Different caps and more general corrections remain outside that argument.

## Result

There is a projective simple normal crossing threefold with three components, rational elliptic double surfaces, and one elliptic triple curve that smooths to a strict projective Calabi–Yau threefold with

\[
(h^{1,1},h^{2,1})=(19,19).
\]

The construction starts with three projective bundles and uses exactly nine blowups along elliptic curves. More generally, the same nine-curve total holds for the effective normal classes in the bundle family below, even when its integer twists vary. Whenever the indicated correction has a projective semistable smoothing, its Hodge pair remains \((19,19)\). Thus neither those twists nor the choice of nine smooth elliptic fibers produces unbounded Hodge numbers.

The smoothing and invariant formulas used below are [Lee, *d-semistable Calabi–Yau threefolds of Type III*, Theorem 2.2, Proposition 3.2, Corollary 3.4, and Proposition 4.1](https://arxiv.org/html/1811.11531). These respectively give the Kawamata–Namikawa criterion, the Euler formula, the restriction-kernel formula for \(h^{1,1}\), and the normal-class criterion in the three-component setting.

## Bundle pair

Let \(f:S\to\mathbb P^1\) be a smooth rational elliptic surface with section, and fix a smooth fiber \(F=f^{-1}(t_0)\). Thus

\[
-K_S\sim F,\qquad F^2=0,\qquad \rho(S)=10,\qquad e(S)=12.
\]

Use the quotient convention for projectivization and put

\[
V(n)=\mathbb P_S\bigl(\mathcal O_S\oplus\mathcal O_S(nF)\bigr),
\qquad H=c_1(\mathcal O_{V(n)}(1)),\qquad n\geq0.
\]

There are two sections

\[
D_-\sim H-nF,\qquad D_+\sim H+F,
\]

each isomorphic to \(S\), meeting transversely along \(F\). Here and below, a divisor on \(S\) in a formula on \(V(n)\) means its pullback. To construct \(D_+\), choose a degree-one polynomial \(q\) vanishing at \(t_0\) and a degree-\((n+1)\) polynomial \(p\) with \(p(t_0)\ne0\). The quotient

\[
\mathcal O_S\oplus\mathcal O_S(nF)
\xrightarrow{(p,q)}\mathcal O_S((n+1)F)
\]

is surjective and defines \(D_+\); the quotient onto \(\mathcal O_S\) defines \(D_-\). The normal bundles and canonical class satisfy

\[
N_{D_-/V(n)}\simeq\mathcal O_S(-nF),\qquad
N_{D_+/V(n)}\simeq\mathcal O_S((n+2)F),
\]

\[
K_{V(n)}+D_-+D_+\sim0.
\]

These identities follow directly from the two quotients and the projective-bundle canonical divisor formula.

## Projective semistable example

Take three copies \(V_1,V_2,V_3\) of \(V(0)=\mathbb P^1\times S\). Glue the indicated sections by the identity on \(S\):

| Double surface | Section in the first component | Section in the second component |
| --- | --- | --- |
| \(D_{12}\) | \(D_{1,+}\) | \(D_{2,+}\) |
| \(D_{23}\) | \(D_{2,-}\) | \(D_{3,-}\) |
| \(D_{13}\) | \(D_{1,-}\) | \(D_{3,+}\) |

The triple curve is the common \(F\). For a double surface, the normal class is the sum of its two normal bundles and the triple-curve divisor. Accordingly the three normal classes, in the table order, are

\[
5F,\qquad F,\qquad 3F.
\]

Choose nine distinct smooth fibers of \(S\), all different from \(F\). Blow up \(V_1\) along five of them in \(D_{1,+}\) and three in \(D_{1,-}\). Blow up \(V_2\) along the remaining fiber in \(D_{2,-}\). Leave \(V_3\) unchanged. Every center avoids the triple curve and the other boundary section. Hence each proper-transform boundary is still isomorphic to \(S\), its normal class is reduced by the selected fiber divisor, and the three collective normal classes become zero. Denote the resulting glued threefold by \(X_0\).

Here is an explicit ample matching. Let \(B\) be a sufficiently large multiple of an ample divisor on \(S\), let \(E_1,\ldots,E_8\) be the exceptional divisors on the first component, and let \(E_9\) be the exceptional divisor on the second. Take

\[
\begin{aligned}
L_1&=3H+\pi_1^*(B+6F)-\sum_{j=1}^{8}E_j,\\
L_2&=3H+\pi_2^*(B+F)-E_9,\\
L_3&=3H+\pi_3^*B.
\end{aligned}
\]

The restrictions on \(D_{12},D_{23},D_{13}\) are respectively

\[
B+4F,\qquad B,\qquad B+3F
\]

from either adjacent component. On every modified \(\mathbb P^1\)-fiber over \(S\), the exceptional component has degree \(1\) and the strict transform of the original fiber has degree \(2\). On an unmodified fiber the degree is \(3\). Thus each \(L_i\) is relatively ample over \(S\), and becomes ample for sufficiently positive \(B\). The matching proves that \(X_0\) is projective.

The boundary blowups preserve \(K_{V_i}+D_{i,-}+D_{i,+}\sim0\). The connected triple curve and compatible gluing give \(\omega_{X_0}\simeq\mathcal O_{X_0}\); triviality of the collective normal classes gives \(d\)-semistability. All components and double surfaces have vanishing positive structure-sheaf cohomology. The alternating resolution

\[
0\longrightarrow\mathcal O_{X_0}\longrightarrow
\bigoplus_i\mathcal O_{V_i'}\longrightarrow
\bigoplus_{i<j}\mathcal O_{D_{ij}}\longrightarrow
\mathcal O_F\longrightarrow0
\]

therefore gives \(H^1(X_0,\mathcal O_{X_0})=H^2(X_0,\mathcal O_{X_0})=0\) and \(h^3(X_0,\mathcal O_{X_0})=1\). Kawamata–Namikawa applies. The ample bundle extends because its obstruction lies in \(H^2(\mathcal O_{X_0})=0\), so the smoothing is projective; semicontinuity gives the two required structure-sheaf vanishings on the smooth fiber.

## Hodge calculation

Before blowing up, each component has Picard rank \(11\) and Euler number \(24\). An elliptic-curve blowup adds one to the Picard rank and zero to the Euler number. Thus

\[
\sum_i\rho(V_i')=(11+8)+(11+1)+11=42,
\qquad \sum_i e(V_i')=72.
\]

Consider the alternating restriction map

\[
\mu:\bigoplus_iH^2(V_i',\mathbb Q)
\longrightarrow\bigoplus_{i<j}H^2(D_{ij},\mathbb Q).
\]

Modulo \(\mathbb Q[F]\), the target consists of three copies of the nine-dimensional space \(H^2(S,\mathbb Q)/\mathbb Q[F]\). Base-divisor differences have rank \(18\) there. In the remaining three fiber-class coordinates, base-divisor differences have rank two; the section restrictions of \(H\) add the third direction. For the displayed gluing, the remaining compatibility equation before exceptional corrections is \(a_1-a_2+a_3=0\), so this third direction is nonzero. Every exceptional restriction is a multiple of \(F\), hence adds no new output direction. Consequently

\[
\operatorname{rank}\mu=21,\qquad
\dim\ker\mu=42-21=21.
\]

Lee's formula subtracts the two component relations, giving \(h^{1,1}=19\). His Euler formula gives

\[
e(X_t)=\sum_i e(V_i')-2\sum_{i<j}e(D_{ij})+3e(F)
=72-2\cdot36=0.
\]

Hence \(h^{2,1}=h^{1,1}=19\). Equality of this Hodge pair with that of the usual generic Schoen threefold is not an identification of deformation types.

## Twisting budget

For three bundles \(V(n_i)\) glued through these section pairs, write the three normal classes as \(k_eF\). Each component contributes \((-n_i)+(n_i+2)=2\) to the sum of coefficients; each of the three double surfaces contributes one additional triple-curve term. Therefore

\[
\boxed{\sum_e k_e=9.}
\]

If all normal classes are effective, then \(k_e\geq0\). General reduced representatives of \(k_eF\) are \(k_e\) distinct smooth elliptic fibers avoiding \(F\). The associated semistable correction therefore always uses nine elliptic blowups. The restriction-rank argument above still has rank \(21\), since the difference of the two section restrictions on \(V(n_i)\) is \(a_i(n_i+1)F\) for fiber degree \(a_i\), and is nonzero. Every projective semistable smoothing obtained in this manner has the same Hodge pair \((19,19)\).

Projectivity is a genuine additional condition. If every edge glues a plus section to the next minus section cyclically, an ample class \(a_iH+\pi_i^*B_i\) on an unmodified component has \(a_i>0\), and matching would imply

\[
\sum_i a_i(n_i+1)F=0,
\]

which is impossible. This obstruction concerns the unmodified cyclic gluing; it does not assert that every subsequent boundary blowup remains nonprojective. In the noncyclic pairing used above, the normal coefficients are

\[
k_{12}=n_1+n_2+5,\qquad
k_{23}=1-n_2-n_3,\qquad
k_{13}=-n_1+n_3+3.
\]

Effectivity already gives \(n_2+n_3\leq1\) and \(n_1\leq n_3+3\leq4\).

[Felten–Filip–Ruddat, *Smoothing toroidal crossing spaces*, Theorem 1.1](https://arxiv.org/html/1908.11235) permits globally generated \(\mathcal T^1\) in place of its triviality, with projective singular locus. Thus there is a broader smoothing framework before making the nine corrections. It does not remove either the displayed coefficient budget or the need to establish projectivity of the smooth fiber. In the projective case, extension of a polarization can also be treated by [Chan–Ma, *Smoothing pairs over degenerate Calabi–Yau varieties*, Theorem 1.1](https://arxiv.org/html/1910.08256), using \(H^2(\mathcal O)=0\).

## Remaining gap

The independent general three-component calculation gives \(\sum\rho(D_{ij})=30\) for rational double surfaces in the semistable case; see [log-Chern degeneration](log-chern-degeneration.md). The present double surfaces each have rank ten, so realize this interface total. A bounded interface rank does not bound the genus of every possible correction curve.

For example, suppose a rational surface \(S\) with smooth anticanonical curve \(T\) has \(T^2<0\), and admits a big semiample divisor \(A\) with \(A\cdot T=0\) and \(A|_T\simeq\mathcal O_T\). For sufficiently divisible \(m\), a general smooth member \(C_m\in|mA|\) avoids \(T\) and satisfies

\[
g(C_m)=1+\frac{m^2A^2}{2}.
\]

This is a conditional mechanism for high-genus curves invisible to the triple-intersection degree. There is also a local filling pair:

\[
V_m=\mathbb P_S\bigl(\mathcal O_S\oplus\mathcal O_S(mA-T)\bigr),
\qquad D_-\sim H-(mA-T),\quad D_+\sim H+T.
\]

A section of \(mA\) nonvanishing on \(T\), together with the section defining \(T\), constructs \(D_+\); the two boundary normals are \(-mA+T\) and \(mA+T\), and \(K_{V_m}+D_-+D_+\sim0\). This pair alone is not a global construction: three identical negative-\(T^2\) interfaces violate the nonnegative triple-degree condition for effective normal classes. One would need components with different boundary surfaces, balancing the negative anticanonical self-intersection by positive ones, while maintaining effective normal classes and compatible ample restrictions. No such unbounded projective family has been established here. This is the remaining geometric gap beyond the fixed nine-elliptic-curve model.
