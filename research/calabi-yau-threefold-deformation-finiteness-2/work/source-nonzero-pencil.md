# A nonzero tangent pencil and its finite defect

Date: 2026-10-28. Status: new reductions and conditional support bounds at the actual ideal-kernel scope, awaiting independent review. The committed source packet remains unchanged. This note concerns nonzero tangent systems of image dimension at most one. The preceding passive-discriminant theorem already bounds every passive attachment once the entire nonpassive part is bounded.

## Retained scope

Use the actual common-point ideal-kernel equivalence, the proper flat family of connected reduced nodal original curves, and the bounded parameter pairs \((Y,H)\). Ordinary smooth integral transposed curves have class \(\gamma\) and polynomial

\[
P_\gamma(n)=dn-b,\qquad d=H\gamma\le K,\qquad1\le b\le49.
\tag{T1}
\]

At the noncommon point under consideration, suppose first that the full divisorial support \(S\) is normal and integral and its actual determinant system \(V\) is nonzero. A nonzero section cuts an effective Cartier curve \(A\subset S\), with

\[
\lambda=\mathcal O_S(S+A)\text{ nef},\qquad
\lambda|_A\simeq\omega_A,\qquad
HA+HC=d,\qquad
0\le b_A=-\chi(\mathcal O_A)\le b.
\tag{T2}
\]

The full residual lci curve is \(C\), and the exact ordinary-curve pairing is

\[
S\gamma=2b_A-A^2+SC.
\tag{T3}
\]

Write a general tangent divisor as \(A=F+M\), where \(F\) is the full fixed Weil divisor and \(M\) is its moving Weil divisor. These are not assumed Cartier on the normal surface. The [normal nef shift](source-normal-residual.md) gives

\[
S+3H\text{ nef},\qquad
H^2S+3H^3\le18d^2(S\gamma+3d).
\tag{T4}
\]

The new coefficient-one calculation below works on the actual Gorenstein curve \(A\), without smooth adjunction on a Weil component. The two supporting notes give a bounded-order symbolic-jet criterion for normal \(S\), and a sharper residual-contact reduction when \(S\) is smooth.

## The coefficient-one conductor has degree two

Let \(R\) be a reduced fixed component whose coefficient in \(A\) is one, and assume \(R\not\subset C\). Every tangent determinant vanishes on \(R\). Away from the finite residual intersection, the residual pair is unimodular, so the source gradient has rank one; this closed rank condition extends over all of \(R\). The original curves are nodal at every parameter, so its rank never drops to zero. The nondegenerate node Hessian gives

\[
\lambda^{\otimes2}|_R\simeq\mathcal O_R,
\qquad \lambda R=0.
\tag{T5}
\]

This conclusion does not apply automatically when \(R\subset C\): there the determinant can vanish because both residual equations vanish, while the source gradient can have rank two.

Let \(\nu:\overline R\to R\) be the normalization, and let \(A'\) be the union of the other primary components of \(A\). Since \(A\) is a Cohen–Macaulay curve and \(R\) has generic multiplicity one, there is a finite partial normalization

\[
\overline R\amalg A'\longrightarrow A
\tag{T6}
\]

which is an isomorphism at the generic point of every component. Its conductor on the smooth curve \(\overline R\) is an invertible ideal \(\mathcal O_{\overline R}(-\Delta_R)\), with \(\Delta_R\) effective. Finite duality and the Gorenstein property of \(A\) give

\[
\nu^*(\omega_A|_R)
\simeq\omega_{\overline R}(\Delta_R).
\tag{T7}
\]

For clarity, this is the component of
\(\mathcal H om_A(\nu_*\mathcal O_{\overline R\amalg A'},\omega_A)
=\nu_*\omega_{\overline R\amalg A'}\)
on \(\overline R\); tensoring the conductor ideal with the invertible \(\omega_A\) gives the stated identity. The conductor-as-Hom description is recalled in [the Gorenstein-curve reference, Definition 2.4][conductor]. Other components of \(A\) may be nonreduced; only the chosen component has generic multiplicity one.

Combining (T2), (T5), and (T7),

\[
\boxed{2g(\overline R)-2+\deg\Delta_R=0.}
\tag{T8}
\]

There are two possibilities.

* If \(g(\overline R)=1\), then \(\Delta_R=0\). The conductor is the unit ideal on this component, so \(R\) is smooth and is an isolated component of \(A\).
* If \(g(\overline R)=0\), then \(\overline R\simeq\mathbf P^1\) and \(\deg\Delta_R=2\).

If the rational \(R\) is singular, its intrinsic normalization conductor is contained in the partial conductor in (T7), and already has degree at least two. An intrinsic conductor of total degree at most two permits only a single ordinary node or cusp. Indeed, on one branch the conductor contains \(t^2\mathbf C[[t]]\); a singular subring with this conductor is \(\mathbf C+t^2\mathbf C[[t]]\). With two branches the conductor must be the sum of their maximal ideals, and the local ring consists of pairs with the same constant term. Three branches or a larger conductor would exceed degree two. In either case \(R\) is Gorenstein of arithmetic genus one.

The finite duality formula for \(R\subset A\) now identifies
\(\omega_R\) with \(\omega_A|_R\) tensored by the conductor ideal of the complementary subcurve on \(R\). Both dualizing sheaves are invertible, so this ideal is an effective Cartier ideal. Its degree is zero because \(\deg\omega_R=\deg\omega_A|_R=0\). It is the unit ideal. Hence this singular rational alternative is also isolated from \(A'\).

Consequently

\[
\boxed{\text{A coefficient-one fixed }R\not\subset C
\text{ that meets the rest of }A
\text{ is a smooth rational curve, with }\deg\Delta_R=2.}
\tag{T9}
\]

In particular this applies to a coefficient-one component on which the moving tangent map is nonconstant. The conclusion does not require that the support surface be smooth, that \(R\) be Cartier on it, or that \(A\) be connected.

## The singular conormal defect consumes this conductor

Assume \(R\) is the smooth rational curve in (T9). Both \(A\) and \(R\) are lci curves in the smooth threefold \(Y\). The inclusion of ideals gives a map of rank-two bundles

\[
(I_A/I_A^2)|_R\longrightarrow I_R/I_R^2.
\tag{T10}
\]

Its determinant is generically nonzero because \(R\) has multiplicity one in \(A\). By adjunction, the determinant line is

\[
\omega_R^{-1}\otimes\omega_A|_R
\simeq\mathcal O_R(\Delta_R).
\tag{T11}
\]

Its zero divisor is the complementary conductor divisor \(\Delta_R\). This can be checked directly from the local complete-intersection presentation: write \(I_R=(u,v)\), \(I_A=(h,k)\), and

\[
h=au+bv,\qquad k=cu+dv.
\tag{T12}
\]

The determinant \(ad-bc\), restricted to \(R\), generates the component conductor; equivalently this is the adjunction map induced by the two Koszul presentations. In particular it has total vanishing order two.

The first row in (T12) is the normal derivative of the equation \(h\) of \(S\). Let \(B_R\) be the common-zero divisor of its coefficients on \(R\). It is finite because the normal surface is smooth at the generic point of \(R\). Every common zero of \(a,b\) divides \(ad-bc\), with its full order. Therefore

\[
\boxed{B_R\le\Delta_R,
\qquad 0\le\deg B_R\le2.}
\tag{T13}
\]

Equivalently, the saturation of
\(\mathcal O_R(-S)\to N_{R/Y}^{\vee}\)
is \(\mathcal O_R(-S+B_R)\). Thus the failure of the equation of \(S\) to give a subbundle along this curve is bounded by two, even though the singularity type of \(S\) itself has not been bounded.

This is a defect of the support equation. It must be distinguished from the residual divisor \(D_R=C\cap R\) below; a residual contact can occur at a smooth point of the actual tangent curve \(A\) and need not consume the conductor in (T13).

## The residual correction and the bounded-order criterion

For every reduced fixed \(R\not\subset C\), not necessarily smooth, the supporting [symbolic-discriminant note](source-pencil-discriminant.md) identifies the exact node smoothing line as

\[
\boxed{\mathcal T_R^1=\mathcal O_R(A-D_R),
\qquad D_R=C\cap R\text{ finite effective Cartier}.}
\tag{T14}
\]

It follows by factoring the canonical torsion column \((-b,a)\) through the everywhere rank-one source-gradient kernel. If \(C\cap S=Z\) is finite, then
\(\deg D_R\le\operatorname{length}Z\le K+2\)
outside the already bounded complete-system surface-image case.

The original proper nodal family has an intrinsic formal discriminant along \(R\). If its generic symbolic normal order is \(k\), its first nonzero term is a global section

\[
q_k\in H^0\left(R,
I_R^{(k)}/I_R^{(k+1)}\otimes\mathcal O_R(A-D_R)\right),
\qquad k\ge2.
\tag{T15}
\]

Symbolic powers are used to retain singular points of \(R\); an ordinary conormal symmetric power is not substituted there. For each fixed \(k_0\), the symbolic graded sheaves in (T15) for \(2\le k\le k_0\) form bounded families on the bounded embedded reduced curves. One concrete proof takes ordinary powers of their universal ideals and removes the maximal zero-dimensional torsion; its length is bounded by the uniformly bounded \(h^0\) of the ordinary thickening. Finite Quot spaces then bound the symbolic quotients and their successive kernels.

After normalization and removal of torsion, uniform generation of their duals yields a constant \(a=a(k_0)\) such that

\[
k\le k_0\Longrightarrow
AR\ge\deg D_R-aHR\ge-aHR.
\tag{T16}
\]

The complete proof and its exact scope are in [source-pencil-discriminant.md](source-pencil-discriminant.md). A nonzero quadratic symbolic jet is the case \(k_0=2\).

If every reduced fixed component is outside \(C\) and satisfies this order bound, numerical intersection on the normal surface gives

\[
AM=M^2+FM\ge0,
\qquad
A^2=AM+\sum_R n_R AR\ge-aK.
\tag{T17}
\]

Here two general moving Weil divisors have no common component, so their Mumford numerical intersection is nonnegative. No smooth adjunction is used. For a proper residual intersection, \(SC\le K+2\), and (T3)–(T4) give the new conditional normal-support bound

\[
\boxed{H^2S\le18K^2(3K+2b+K+2+aK).}
\tag{T18}
\]

Thus negative tangent square is controlled in this normal residual-bearing sector whenever the nonzero symbolic order is uniformly bounded, including singular fixed curves. No uniform order bound has yet been obtained from the actual equivalence.

## The horizontal zero-Hessian defect is explicit

For the smooth rational coefficient-one curve in (T9), put \(b_R=\deg B_R\le2\), and retain the finite residual divisor \(D_R\). Saturating the first row of (T10) gives a line quotient

\[
\mathcal U=\omega_R^{-1}\otimes\mathcal O_R(S-B_R)
\]

of \(N_{R/Y}^{\vee}\). The first normal derivatives of the tangent sections give a nonzero map from the fixed source tangent space to
\(J_0=\mathcal O_R(A)\otimes\mathcal U\).
Remove its common zero divisor \(E_0\) to obtain the quotient line \(J=J_0(-E_0)\) defining the induced tangent map on \(R\). Since \(\lambda R=0\),

\[
\deg J=2-b_R-\deg E_0.
\tag{T18a}
\]

The [finite-defect calculation](source-pencil-discriminant.md#the-exact-finite-obstruction-on-a-horizontal-rational-component) proves that, when \(q_2=0\), the restriction of this quotient to the source node plane has common zero divisor \(E\) satisfying

\[
E\le D_R+B_R.
\tag{T18b}
\]

The proof retains orders. In local normal coordinates with \(dh=e\,d\xi\), and residual coefficient \(d\) along \(R\), the vanishing mixed discriminant coefficient gives
\(de\,\beta_u=\eta^tQ^{-1}\beta_{\mathcal P}\),
where \(Q\) is the invertible source node form and \(\eta\) is regular. At a zero of \(\beta_{\mathcal P}\), the saturated \(\beta_u\) is a unit, giving (T18b). The vanishing square coefficient makes its kernel isotropic. After removing \(E\), the complementary node branch is a subline of the trivial source bundle isomorphic to \(J(-E)\).

Thus a nonconstant induced tangent map with zero quadratic jet must satisfy

\[
\boxed{1\le\deg J\le
\min\{2-b_R,\ \deg D_R+b_R\}.}
\tag{T18c}
\]

A defect of degree two forces the induced tangent map on \(R\) to be constant. A defect of degree one leaves only degree one. If \(b_R=0\), a nonconstant zero-Hessian case requires residual contact. If \(b_R=1\) and \(D_R=0\), the complementary node branch is a constant line in \(T_xX\). These are restrictions on the actual source tangent map. They do not bound \(AR\), and a constant restriction is not silently converted into a bounded fiber on a singular surface before resolving the moving system.

## What closes on a smooth support with proper residual curve

The second supporting note, [source-pencil-residual.md](source-pencil-residual.md), assumes that the full \(S\) is smooth integral and that nonempty \(C\) meets it properly. Suppose the moving divisor \(M\ne0\).

If \(M^2>0\), Hodge index bounds \(H^2S\le K^2\). If \(M^2=0\), the moving system is a free pencil. Smooth component adjunction is legitimate in this stated sector, and it bounds all multiplicity-at-least-two negative fixed components. A coefficient-one arithmetic-genus-one component is vertical, even when \(A\) is disconnected. Vertical components are bounded using the degree of the full pencil fiber.

The remaining coefficient-one horizontal curve is smooth rational with \(MR\in\{1,2\}\). Its regular parameter-normal Hessian has target \(\mathcal O_R(A-D_R)\). If this Hessian is nonzero, bounded normal bundles in the ambient \(Y\) bound its negative normal degree. If \(D_R=0\) and the Hessian is zero, the established global isotropic-line argument forces verticality. Consequently an unbounded sequence in this \(M\ne0\) sector must contain a curve satisfying all the following conditions

\[
R\simeq\mathbf P^1,\qquad n_R=1,\qquad
MR\in\{1,2\},\qquad
D_R\ne0,\quad q_2=0.
\tag{T19}
\]

In particular, the sector where every horizontal coefficient-one fixed component avoids the residual intersection is now bounded, with nonempty residual curves allowed. The proof does not require \(\lambda\) big or \(A\) connected. The actual flat limit is \(A\cup C\), whose connectedness does not imply connectedness of \(A\).

If \(M=0\) in the proper-residual setting, every component of \(A\) is fixed and has \(\lambda\)-degree zero. Thus \(b_A=0\). This fully fixed zero-charge case is separate from (T19); it has no moving pencil with which to prove verticality.

## A contained Cartier residual curve is already bounded

There is an additional numerical improvement when the full \(S\) is normal integral and the **whole** residual curve \(C\subset S\) is effective Cartier, allowing multiplicities. This hypothesis is not inferred from ambient lci containment.

The retained identities, with \(D=A-C\), are

\[
2SC=DC,\qquad SC\le K^2/16,\qquad
b=b_A+b_C,\qquad0\le b_C\le b_A,
\quad b_C=SC-\chi(\mathcal O_C).
\tag{T20}
\]

Cartier adjunction on \(C\) gives the new exact identity

\[
\boxed{C^2=2b_C-3SC.}
\tag{T21}
\]

Because \(C\le A\) and \(HA+HC=d\), one has \(HC\le K/2\). Hodge index and (T21) give

\[
\boxed{-K^2/12\le SC\le K^2/16,
\qquad C^2\ge-3K^2/16.}
\tag{T22}
\]

Thus the residual Hilbert polynomial is bounded independently of any lower bound for \(A^2\): \(\chi(\mathcal O_C)=SC-b_C\), with \(b_C\le49\). The Cartier union sequence and \(DC=2SC\) further give

\[
\chi(\mathcal O_D)=SC-b_A+b_C,
\qquad
A^2=D^2+2b_C+SC.
\tag{T23}
\]

Both \(C\) and \(D\) are therefore bounded embedded curve families. The residual correction is bounded on both sides, and a negative \(A^2\) can diverge only through \(D^2\to-\infty\).

The actual first normal data along \(C\) are bounded as well. By (T4), \(\mathcal O_C(S+3H)\) is nef on every reduced component, and its total degree is bounded by (T22) and \(HC\le K/2\). On a bounded family of proper Cohen–Macaulay curves, line bundles with bounded nonnegative component degrees form a bounded family: normalize the reduced curve, bound the component line bundles and the finite conductor quotient, and then use the uniformly finite nilpotent filtration to lift by finite-type extension families. The proof is recorded in [source-pencil-residual.md](source-pencil-residual.md).

It follows that \(\mathcal O_C(S)\) is bounded. Since \(C\) is a bounded lci curve family, its conormal bundle in \(Y\) is bounded, and the actual inclusion

\[
\mathcal O_C(-S)\longrightarrow N_{C/Y}^{\vee}
\tag{T24}
\]

lies in a finite-type family of maps. The Cartier containment hypothesis is what makes (T24) a conormal line subbundle. Moreover the exact contained-Cartier comparison gives

\[
\mathcal O_C(A)\simeq\omega_C\otimes\mathcal O_C(S).
\tag{T25}
\]

Thus this line bundle too is bounded. In particular, for a uniform \(u\), every reduced component \(R\subset C\) satisfies

\[
AR\ge-uHR.
\tag{T26}
\]

No node-Hessian assertion on such a contained component is used in deriving (T26).

**Contained-fixed-part consequence.** If the full fixed part \(F\) is supported on \(C\), equations (T17) and (T26) give \(A^2\ge-uK\). Together with \(SC\le K^2/16\) and (T4), this bounds \(S\) and the full point objects. More generally, if fixed components outside \(C\) have uniformly bounded symbolic order, combine (T16) and (T26) to get \(A^2\ge-\max\{a,u\}K\), with the same conclusion.

There is an exact cancellation in the ordinary-curve pairing:

\[
\boxed{S\gamma=2(b_A-b_C)-D^2.}
\tag{T27}
\]

It follows by substituting (T23) into (T3). When \(F=C\) exactly, \(D=A-C\) has no fixed component, so its normal numerical square is nonnegative. Hence \(S\gamma\le2b\), giving the explicit bound

\[
\boxed{H^2S\le18K^2(3K+2b).}
\tag{T28}
\]

More generally, (T28) holds whenever \(D^2\ge0\), even if \(A^2<0\). This is a new contained-residual sector that is bounded without any hypothesis on higher discriminant jets. The possible unbounded direction is the remaining fixed part of \(D\) outside \(C\), not the residual curve's own normal data.

## Exact remaining obstruction

The new results replace part of the singular-surface problem by finite intrinsic data on actual tangent curves: conductor degree two for a coefficient-one component meeting the rest, support-equation defect at most two, and the exact residual smoothing-line correction. A nonzero jet of bounded symbolic order converts that data into a support bound.

The unresolved implications remain explicit.

* A finite defect bound does not by itself make a horizontal zero-Hessian curve vertical. In the smooth proper-residual case, the dangerous moving degree is already one or two, so merely bounding it adds no normal-degree estimate.
* The first nonzero symbolic discriminant order is finite for each curve, but is not uniformly bounded by these arguments. Higher-order vanishing must still be excluded or bounded by an actual geometric or derived constraint.
* For a general contained or mixed residual curve, a fixed component inside the residual curve has no finite \(D_R\) in (T14); the torsion map vanishes generically there, so its additional normal correction must be retained. The whole-contained-Cartier sector is different: (T24)–(T26) bound this normal data and those fixed-component contributions directly.
* A fully fixed proper-residual tangent system can have zero curve charge. Positive-charge arguments and moving-pencil arguments cannot be inserted into that branch.

Normality is used for the numerical Weil intersection and the nef shift. The smooth proper-residual theorem uses actual smooth surface adjunction only in its declared scope. None of these statements silently assumes a regular section on an arbitrary reducible or nonreduced full support. The remaining general source issue is still the nonzero low-dimensional tangent image, rather than a new passive-multiplicity obstruction.

[conductor]: https://msp.org/gt/2023/27-3/gt-v27-n3-p05-p.pdf
