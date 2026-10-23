# Intrinsic quotient endpoint and contraction selection

Date: 2026-10-23. Status: new contraction-rank restrictions, forced small contraction in an isotropic quadratic case, an integral quotient-ancestry condition, and a lower bound on independent flop directions before a divisorial contraction. These deductions remain subject to independent review. They do not bound the endpoint volume or resolve deformation finiteness.

The [integral endpoint continuation](general-integral-endpoint-selection.md) identifies the single curve's primitivity with a target torsion kernel, proves that a primitive flop destroys the factored cubic in rank at least four, and bounds wall degrees using a smooth containing surface. Local quotient and formal lattice examples show why parity and integral data alone do not remove the single-node or supporting-volume obstruction.

## Endpoint data

Let \(M\) be a smooth strict projective Calabi–Yau threefold of Picard rank \(r=1+e\), with a primitive ample class \(A\) and integral classes \(D_1,\ldots,D_e\) forming a rational divisor basis. Assume

\[
F(x,y):=\left(xA+\sum_i y_iD_i\right)^3
=a x^3-6xQ(y),\qquad
Q(y)=\sum_i\delta_i y_i^2,
\tag{1}
\]

\[
c_2(M)\left(xA+\sum_i y_iD_i\right)=c_Ax,
\qquad a>0,\ c_A>0,\ \delta_i>0.
\tag{2}
\]

The [positive-genus quotient smoothing](general-low-genus-quotient-selection.md#endpoint-cubic-and-intrinsic-ray) has exactly these data. The geometric conclusions below use (1)–(2); quotient ancestry enters only in its own section.

The ample ray is intrinsically determined by the cubic and \(c_2\), and

\[
c_2(M)=\frac{c_A}{a}A^2.
\tag{3}
\]

In particular, every prime effective divisor has \(x>0\). Every nonzero nef class also has \(x>0\), so \(c_2(M)\) is strictly positive on the nef cone away from the origin. The preceding note already proves that there is no nonzero square-zero divisor class.

Define the rational quadratic form and its positive cone by

\[
q(x,y)=a x^2-6Q(y),\qquad
\mathcal P=\{x>0,\ q(x,y)>0\}.
\tag{4}
\]

This is a convex Lorentz cone. The ample cone lies in \(\mathcal P\), and the nef cone lies in \(\overline{\mathcal P}\).

## Nondegenerate restriction form

For a divisor class \(E=xA+\sum_i z_iD_i\), write

\[
B_E(U,V)=EUV.
\]

If \(x>0\), its matrix in the displayed rational basis is

\[
[B_E]=
\begin{pmatrix}
ax&-2\delta_1z_1&\cdots&-2\delta_ez_e\\
-2\delta_1z_1&-2x\delta_1&&0\\
\vdots&&\ddots&\\
-2\delta_ez_e&0&&-2x\delta_e
\end{pmatrix}.
\tag{5}
\]

The lower block is negative definite, and its Schur complement is

\[
ax+\frac{2Q(z)}x>0.
\]

Consequently

\[
\boxed{\operatorname{rank}B_E=r,\qquad
\operatorname{signature}(B_E)=(1,r-1)}
\tag{6}
\]

for every class with \(x>0\), including every effective prime divisor. Equivalently,

\[
\det B_E=(-2)^e\left(\prod_i\delta_i\right)
x^{e-1}\left(ax^2+2Q(z)\right)\ne0.
\tag{7}
\]

No positivity of \(E^3\) is needed. This property is stronger than the Hodge index statement obtained by polarizing with an ample divisor.

One consequence is that restriction of divisor classes to any prime divisor is numerically injective: if \(U|_E\) is numerically trivial, then \(EUV=0\) for every \(V\), so (6) gives \(U=0\).

The integral group preserving \(F\) and \(c_2\) is finite. It fixes the intrinsic primitive class \(A\), and its restriction to \(\ker c_2\) preserves the negative-definite form \(AUV\). The integral isometry group of this definite lattice is finite. Moreover, an automorphism acting trivially on the divisor lattice preserves an ample line bundle up to finite torsion, so it belongs to a finite polarized automorphism group; strictness gives \(H^0(T_M)=0\). Hence \(\operatorname{Aut}(M)\) is finite as well. This argument does not apply to arbitrary birational selfmaps, because flops change the cubic.

## Divisorial contraction restriction

**Proposition.** A birational contraction from \(M\) cannot contract a divisor to a point. If it contracts a prime divisor \(E\) to a curve, its target has Picard rank at most one. Thus for \(r\ge3\), \(M\) has no primitive divisorial contraction.

Here primitive means that the relative Picard rank is one.

**Proof.** Let \(\phi:M\to T\) be such a contraction and \(W=\phi^*N^1(T)_{\mathbb R}\). If \(E\) maps to a point, each class in \(W\) restricts trivially to \(E\), putting the nonzero space \(W\) in the radical of \(B_E\), contrary to (6).

If \(E\) maps to a curve, products of two classes from \(W\) restrict to zero on \(E\). Thus \(W\) is totally isotropic for \(B_E\). A nondegenerate form of signature \((1,r-1)\) has totally isotropic subspaces of dimension at most one. Hence \(\rho(T)\le1\). For a primitive divisorial contraction this says \(r-1\le1\). \(\square\)

There is also a cube restriction without primitivity.

**Proposition.** Every prime exceptional divisor of a birational contraction from \(M\) has strictly negative cube.

**Proof.** Let \(P=pA+y\) be the nef and big pullback of an ample class on the target. Then \(P^2E=0\). Write \(E=xA+z\), with \(x>0\), and suppose \(E^3\ge0\). Put

\[
u=\sqrt{\frac{6Q(y)}{ap^2}}<1,\qquad
v=\sqrt{\frac{6Q(z)}{ax^2}}\le1.
\]

Weighted Cauchy–Schwarz gives

\[
\begin{aligned}
P^2E
&=ap^2x-2xQ(y)-4p\langle y,z\rangle_Q\\
&\ge ap^2x\left(1-\frac{u^2}{3}-\frac{2uv}{3}\right)\\
&\ge\frac{ap^2x}{3}(1-u)(u+3)>0,
\end{aligned}
\]

a contradiction. \(\square\)

In particular every primitive divisorial contraction that does occur has type III and negative exceptional cube. Its target is smoothable by [Gross, *Primitive Calabi–Yau threefolds*, Theorem 0.4](https://arxiv.org/pdf/alg-geom/9512002#page=4). This does not assert that a divisorial contraction exists, or apply that theorem to a simultaneous nonprimitive contraction.

## Forced small contraction

**Theorem.** Suppose \(r\ge3\). If the quadratic form \(q\) in (4) is isotropic over \(\mathbb Q\), then \(M\) admits a primitive small contraction. In particular,

\[
\boxed{r\ge5\quad\Longrightarrow\quad
M\text{ admits a primitive small contraction}.}
\tag{8}
\]

**Proof.** Suppose there is no primitive small contraction. The preceding proposition excludes primitive divisorial contractions as well.

We first claim

\[
\operatorname{Nef}(M)=\overline{\mathcal P}.
\tag{9}
\]

If equality failed, a segment inside \(\mathcal P\) starting at \(A\) would meet a nef boundary point of positive cube. Such a point is nef and big. Local rational polyhedrality of the nef cone on the big locus supplies a nearby rational codimension-one face inducing a primitive birational contraction. Both its possible types have been excluded. The precise cone input is [Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 1.9 and Corollary 1.11](https://arxiv.org/pdf/alg-geom/9701006#page=4). This proves (9).

If \(q\) is rationally isotropic, its projective null quadric has infinitely many rational points, since its dimension is \(r-2\ge1\). Every nonzero null vector has \(x\ne0\), and its sign can be chosen so that \(x>0\). By (9), these give infinitely many rational nef rays of cube zero. They have numerical dimension two, because square-zero classes have already been excluded, and they have positive second-Chern pairing. Semiampleness therefore produces genus-one fibrations.

Different rays give different fiber-space structures. Indeed, pullbacks of ample divisors for one morphism to a surface span a cone all of whose elements have cube zero. Strict convexity of the Lorentz cone allows only one ray in that cone. Thus the base has Picard rank one, and a fixed fibration accounts for only one null ray.

This contradicts [Oguiso–Peternell, *Calabi–Yau threefolds with positive second Chern class*, Main Theorem 1, journal p. 154](https://intlpress.com/site/pub/files/_fulltext/journals/cag/1998/0006/0001/CAG-1998-0006-0001-a005.pdf#page=2): a Calabi–Yau threefold with strictly positive \(c_2\) has only finitely many proper algebraic fiber-space structures. Their Lemma 1.2 supplies the semiampleness assertion used here. Their hypotheses allow terminal \(\mathbb Q\)-factorial threefolds and do not require simple connectedness. The theorem is distinct from the rational-polyhedral nef-cone question posed in the same paper.

Finally, \(q\) is nondegenerate, rational, and indefinite. Meyer's theorem makes it isotropic over \(\mathbb Q\) when \(r\ge5\), proving (8). \(\square\)

For \(r=3,4\), the exact remaining alternative is a small contraction, or an anisotropic rational quadratic form with the entire Lorentz cone nef. The argument does not decide the latter case. For \(r=2\), a rational null quadric has only two points, so the infinite-fibration contradiction is unavailable.

The conclusion in (8) selects a small contraction, rather than a fibration. Its target is smoothable unless the contraction replaces a single \(\mathbf P^1\) by one ordinary double point, by [Gross, *Deforming Calabi–Yau threefolds*, corrected 2025 version, Theorem 5.1](https://arxiv.org/pdf/alg-geom/9506022v2#page=38). Neither the single-node exception nor a primitive-volume bound for the resulting smoothing has been removed.

## Shape of a possible fibration

Any morphism \(\pi:M\to S\) onto a surface with connected fibers has

\[
\boxed{\rho(S)=1,\qquad
\text{all fibers are one-dimensional},\qquad
\pi\text{ has no everywhere-defined section}.}
\tag{10}
\]

To prove the first assertion, let \(P=\pi^*H_S\) for an ample Cartier class \(H_S\). Then \(x(P)>0\), so \(B_P\) is Lorentzian. The space \(\pi^*N^1(S)\) is totally isotropic for \(B_P\), and thus has dimension at most one.

If a prime divisor \(E\) mapped to a point, \(P|_E\) would be numerically trivial, putting \(P\) in the radical of \(B_E\). This contradicts (6). Hence there are no two-dimensional fibers.

If an everywhere-defined section existed, its image \(E\) would be isomorphic to \(S\). The form \(B_E\) factors through restriction to \(N^1(E)=N^1(S)\), which has dimension one. This contradicts its rank \(r\ge2\). Thus any fibered endpoint in this class must be a genus-one fibration without an everywhere-defined section over a Picard-rank-one base. A rational section is not excluded: its closure can be a birational modification of the base with larger Picard rank. No morphism onto a curve is possible, by the previously established square-zero obstruction.

## Independent flop direction before a divisor

The nondegeneracy also gives a constraint after leaving the original nef chamber.

Consider a sequence of smooth flops from \(M\) to \(M'\), identifying divisor spaces by strict transform. Let \(\ell_j\) be the wall functionals, and let

\[
k=\dim_{\mathbb R}\operatorname{span}\{\ell_j\}.
\]

For a fixed prime divisor class \(E\), the standard cubic flop law gives

\[
B'_E
=B_E-\sum_j n_j\ell_j(E)\,\ell_j\otimes\ell_j,
\qquad n_j>0.
\tag{11}
\]

For a nonordinary flop, \(n_j\) is the sum of the local cubic multiplicities. The sign of \(\ell_j(E)\) is immaterial for the rank argument. Formula (11) is the polarization of the [existing integral flop formula](rank-two-orbit.md#directed-wall-calculation), valid in any Picard rank. Its correction has rank at most \(k\).

Suppose the transform of \(E\) is the exceptional divisor of a primitive divisorial contraction on \(M'\). Its strict transform on \(M\) is still a prime divisor, so the initial \(B_E\) has full rank \(r\).

* For type II, the pullback hyperplane from the target lies in the radical of \(B'_E\), so \(\operatorname{rank}B'_E\le1\).
* For type III, that hyperplane is totally isotropic, so \(\operatorname{rank}B'_E\le2\).

Therefore

\[
\boxed{
k\ge r-1\text{ for type II},\qquad
k\ge r-2\text{ for type III}.
}
\tag{12}
\]

Repeatedly crossing the same linear wall directions does not improve this rank budget. Equation (12) is a necessary condition, not an upper bound on the number of flops or a guarantee of a divisorial endpoint.

## Integral quotient ancestry

For the actual endpoints constructed from a symplectic double quotient, the integral divisor lattice satisfies more than (1)–(2).

Use the notation of the [preceding construction](general-low-genus-quotient-selection.md#integral-polarization-through-the-transition). Let \(b:W\to X\) be the blowup of the fixed curves, \(p:W\to Z\) the finite double cover, and \(F_i\subset W\) its exceptional divisors. Let \(A_0\) be the primitive quotient polarization, \(L=q^*A_0\), and write

\[
f^*A_0\equiv kH,\qquad k\in\{1,2\}.
\]

In the free branch \(k=1\). Then

\[
p^*L\equiv k b^*H,\qquad p^*E_i=2F_i,
\tag{13}
\]

while the free Picard lattice of \(W\) has basis \(b^*H,F_1,\ldots,F_n\).

Under the integral conifold injection, an endpoint class \(xA+\sum_{i=1}^e y_iD_i\) becomes an integral class on \(Z\) with zero coefficients on the higher-genus exceptional classes. Pulling it to \(W\) and comparing coefficients in (13) gives

\[
kx\in\mathbb Z,\qquad 2y_i\in\mathbb Z.
\]

Thus, modulo torsion, the endpoint lattice \(\Lambda_M\) satisfies

\[
\boxed{
\mathbb ZA\oplus\bigoplus_i\mathbb ZD_i
\ \subseteq\ \Lambda_M
\ \subseteq\
\frac1k\mathbb ZA\oplus
\bigoplus_i\frac12\mathbb ZD_i.
}
\tag{14}
\]

In particular its index over the displayed integral sublattice is at most \(k2^e\). The subgroup of possible \(x\)-coordinates is \(\frac1j\mathbb Z\), with \(j\mid k\), so

\[
c_2(M)(\Lambda_M)=\frac{c_A}{j}\mathbb Z.
\tag{15}
\]

For a free source, \(j=1\): the intrinsic primitive ample class \(A\) realizes the smallest positive value of the Chern functional on the entire integral divisor lattice. This is an invariant condition, since \(x(D)=c_2(M)D/c_A\) is intrinsic. It survives arbitrary torsion in the original Picard group.

## Limit of a purely numerical selector

The already-established [Oguiso example](general-flop-cohomology-bound.md#a-fixed-seed-obstruction-for-arbitrary-marking) shows why the new small-contraction conclusion cannot be replaced by a fibration using only (1)–(2).

For that general \((1,1),(1,1),(2,2)\) complete intersection in \(\mathbf P^3\times\mathbf P^3\), put

\[
A=h_1+h_2,\qquad D=h_1-h_2.
\]

The recorded cubic and Chern form become

\[
F(xA+yD)=40x^3-24xy^2,\qquad
c_2(M)(xA+yD)=88x.
\tag{16}
\]

Thus it has the same intrinsic-ray shape, with \(a=40,\delta=4,c_A=88\). Its nef cone is \(x\ge|y|\), so every nonzero nef class has

\[
F\ge16x^3>0.
\]

Both boundary contractions are small. The two flops return isomorphic varieties and exhaust the possible smooth minimal models, as in [Oguiso, Proposition 6.1 and Lemmas 6.3–6.4](https://arxiv.org/pdf/1206.1649#page=13). Hence no smooth model in this birational class has a fibration. Exchanging the ambient factors and deforming among smooth complete intersections also supplies the sign symmetry \(D\mapsto-D\). No new classification of this example is being used.

The example is excluded by the extra quotient-ancestry restrictions. If \(k=1\), the integral class \(h_1=(A+D)/2\) contradicts the \(x\)-integrality in (14). If \(k=2\), the quotient formulas would force

\[
40=A^3=4d,\qquad
88=c_A=c+3T\ge2d+2c.
\]

Thus \(d=10\), \(c\le34\), and integrality of the section count gives

\[
s=h^0(X,H)=\frac{2d+c}{12}\le4.
\]

But the complete quasi-étale double branch has \(s\ge5\): \(s<4\) cannot give a three-dimensional image, while \(s=4\) would make the canonical quotient birational to \(\mathbf P^3\), contradicting its Kodaira dimension zero. So this example is not an actual quotient endpoint of the specified kind.

The distinction is useful. The cubic, Chern positivity, intrinsic ample ray, and finite reflection symmetry do not force a fibered birational model. Integral ancestry supplies a genuine additional restriction, but no theorem has yet turned (14)–(15) into rational boundary selection or a volume bound.

## Remaining selection problem

The special cubic now forces a precise contraction structure. There are no type II contractions; primitive divisorial contractions disappear in rank at least three; rational isotropy in those ranks forces a small contraction, automatically in rank at least five. A subsequent divisorial contraction needs enough independent flop directions as in (12).

These results do not provide a decreasing primitive volume. The intrinsic ample class \(A\) is positive on every contracted curve and therefore does not descend through the selected small contraction. A different supporting polarization must be used, and its integral size has not been bounded. The single-node smoothing obstruction is also still present.

The strongest remaining target is therefore a selection theorem using the integral ancestry (14), together with actual small-contraction geometry, to control either a smooth transition endpoint or the size of a supporting primitive polarization. The no-square-zero and Chern-positivity statements alone cannot supply that step.
