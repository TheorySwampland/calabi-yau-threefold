# Polarized path bound for a K3 product cap

Date: 2026-10-27. Status: a complete bound in the product-cap branch, using the actual endpoint ample restrictions and the exact transport through arbitrary smooth K3 links. It does not claim that every nef isotropic cap has this product form.

## Result

Let \(X_0\) be a projective normally matched SNC path with \(\omega_{X_0}\simeq\mathcal O_{X_0}\), smooth components, K3 double surfaces, no triple intersection, and endpoint caps

\[
W_-=R_-\times\mathbb P^1,\qquad
W_+=R_+\times\mathbb P^1,
\tag{1}
\]

where each \(R_i\) is a smooth rational elliptic surface. Assume that each endpoint boundary is a smooth anticanonical K3 surface. Identify all double K3 surfaces with \(S\) along the internal links. Write the endpoint normals as

\[
N_-=4F,\qquad N_+=4G,
\tag{2}
\]

where \(F,G\) are the primitive genus-one fiber classes induced by the two product presentations. Then

\[
\boxed{F\cdot G\in\{0,2\}.}
\tag{3}
\]

If the rays are distinct, the total actual internal normal defect \(E\) satisfies

\[
E\sim4(F+G),\qquad E^2=64.
\tag{4}
\]

Let \(A=\sum_i(c_i+p_i)\) be the total internal fixed-curve and isolated-point-pair count, and let \(G_{\mathrm{fix}}\) be the sum of the fixed-curve genera. Then, for distinct rays,

\[
\boxed{A\le1118,\qquad G_{\mathrm{fix}}\le48.}
\tag{5}
\]

Consequently, any strict projective Calabi–Yau smoothing in the established smooth-component semistable setting satisfies

\[
\boxed{h^{1,1}+h^{2,1}\le1208.}
\tag{6}
\]

The same upper bound covers the common-ray case. All internal links are permitted; no bound on their number is assumed. The endpoint caps in (1) are the actual caps, without additional boundary blowups.

## Product boundary and actual polarization

For one endpoint, write \(f=-K_R\) for the primitive elliptic fiber class on \(R\), and let \(t\) denote the pullback of a point from the second factor. Then

\[
-K_W=f+2t.
\tag{7}
\]

A smooth anticanonical K3 divisor \(S\) is the degree-two base change of \(R\to\mathbb P^1\) associated to a degree-two map from the second \(\mathbb P^1\). One sees this directly by writing its equation as a degree-two pair of coefficients multiplying a basis of \(H^0(R,f)\). A common zero of those coefficients would make the divisor reducible; thus they define a degree-two morphism. Smoothness forces its two branch values to be smooth fibers of \(R\).

There is therefore a finite double cover

\[
q:S\longrightarrow R
\tag{8}
\]

with deck involution \(\iota\). Its fixed locus consists of two disjoint smooth elliptic curves, each of class \(F\). The fiber and normal identities are

\[
q^*f=2F,\qquad q_*F=f,\qquad t|_S=F,
\qquad N_{S/W}=4F.
\tag{9}
\]

Every ample real divisor on the product is \(P=\operatorname{pr}_R^*A+bt\), with \(A\) ample on \(R\) and \(b>0\). Its actual boundary restriction has the form

\[
H=P|_S=q^*B,\qquad B=A+\frac b2f\text{ ample on }R.
\tag{10}
\]

In particular, \(H\) is \(\iota\)-invariant. Formula (10), rather than an arbitrary ample class on \(S\), is the endpoint input below.

## Opposite-ray degree comparison

Let \(G\) be a primitive nef isotropic class on \(S\) with

\[
J=F\cdot G>2.
\tag{11}
\]

Choose a general smooth fiber \(T\in|G|\). It cannot be stable under \(\iota\). Indeed, if it were stable, the restriction of \(\iota\) to \(T\) would be a nontrivial elliptic-curve involution. It is nontrivial because otherwise \(T\) would be a component of the fixed locus, contrary to \(F\cdot G>0\).

Every intersection of \(T\) with either fixed elliptic curve is transverse. At such a point, the tangent to the fixed curve is the \(+1\)-eigenspace of \(d\iota\), while the tangent to the invariant curve \(T\) is its \(-1\)-eigenspace: a nontrivial finite involution of a smooth curve has derivative \(-1\) at a fixed point. Thus \(\iota|_T\) would have exactly \(2J\) fixed points. Riemann–Hurwitz says that an elliptic involution has either zero or four fixed points, contradicting (11).

It follows that \(q|_T\) is birational onto an integral curve \(C\subset R\). Indeed, a degree-two generic restriction would require \(\iota(T)=T\). The normalization of \(C\) is therefore the elliptic curve \(T\), so \(p_a(C)\ge1\). Projection gives

\[
C\cdot f=T\cdot q^*f=2J>0.
\tag{12}
\]

Riemann–Roch on the rational surface \(R\), with \(K_R=-f\), gives

\[
\chi\bigl(\mathcal O_R(C-f)\bigr)
=1+\frac{(C-f)\cdot C}{2}=p_a(C)\ge1.
\tag{13}
\]

By Serre duality,

\[
h^2\bigl(R,\mathcal O_R(C-f)\bigr)
=h^0\bigl(R,\mathcal O_R(-C)\bigr)=0.
\tag{14}
\]

Hence \(C-f\) is linearly equivalent to an effective divisor. That effective divisor is nonzero, since \((C-f)\cdot f=2J>0\). Pairing it with the ample divisor \(B\) in (10) proves the strict comparison

\[
\boxed{G\cdot H=C\cdot B>f\cdot B=F\cdot H}
\quad\text{for every actual ample boundary restriction }H.
\tag{15}
\]

This argument applies on every rational-elliptic quotient (8). It does not require the two involutions to generate a finite group.

## Arbitrary-link matching

Suppose \(J>2\), and let \(H_-\), \(H_+\) be the actual endpoint restrictions of a global ample line bundle on the path. Apply (15) first to the left quotient and then to the right quotient. It gives

\[
F\cdot H_-<G\cdot H_-,\qquad
G\cdot H_+<F\cdot H_+.
\tag{16}
\]

The [exact K3-link polarization transport](k3-link-polarization-transport.md) gives an effective correction \(Z\) and a number \(\ell>0\) such that

\[
H_+=H_-+4\ell F-Z,\qquad
0\le Z\le\ell E,\qquad E\sim4F+4G.
\tag{17}
\]

Intersecting the two coefficientwise effective inequalities with the nef classes \(F\) and \(G\) gives

\[
F\cdot H_+\le F\cdot H_-,\qquad
G\cdot H_-\le G\cdot H_+.
\tag{18}
\]

Together, (16) and (18) would imply

\[
F\cdot H_+\le F\cdot H_-<G\cdot H_-
\le G\cdot H_+<F\cdot H_+,
\tag{19}
\]

which is impossible. This proves \(J\le2\). Rational root components of the effective correction cause no loss: only their nonnegative intersection with a nef fiber class was used.

The value \(J=1\) is impossible for two nef isotropic K3 classes. In that case \((F-G)^2=-2\), and K3 Riemann–Roch makes one of \(F-G\), \(G-F\) effective. The first has negative intersection with the nef class \(F\), and the second with the nef class \(G\). This proves (3). If \(J=0\), the two primitive nef isotropic classes coincide by Hodge index.

## Coefficient bound for the total defect

Assume \(F\cdot G=2\), and put

\[
H=F+G,\qquad H^2=4,\qquad E\sim4H,\qquad H\cdot E=16.
\tag{20}
\]

This \(H\) is integral, nef, and big; it need not be ample. Write the actual total effective divisor as \(E=\sum_C b_CC\), and divide it into its positive-degree part \(D\) and its \(H\)-null part \(B_0\). Then

\[
H\cdot D=16,\qquad
\sum_{H\cdot C>0}b_C\le16.
\tag{21}
\]

All \(H\)-null irreducible curves are smooth rational \((-2)\)-curves. Their intersection matrix is negative definite by Hodge index. They form a finite ADE configuration of rank at most \(19\). This is the usual K3 contraction root configuration; it also follows directly from negative definiteness and the fact that two distinct such curves have intersection zero or one. The underlying root description is recalled in [Huybrechts, *Lectures on K3 surfaces*, Chapter 8, §1, and Chapter 14, §0](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

Let \(Z_0\) be the sum of all positive roots of that finite root system, expressed as an effective integral combination of its simple curves. Equivalently \(Z_0=2\rho\). For every simple curve \(R_i\),

\[
Z_0\cdot R_i=-2,\qquad H\cdot Z_0=0.
\tag{22}
\]

The Cartan-matrix calculation gives the following values for each connected component of rank \(r\):

| Root type | \(-Z_0^2/r\) for that component |
| --- | ---: |
| \(A_r\) | \((r+1)(r+2)/3\) |
| \(D_r\) | \(2(r-1)(2r-1)/3\) |
| \(E_6\), \(E_7\), \(E_8\) | \(52\), \(114\), \(310\) |

These formulas are obtained by solving the Cartan system \(\mathsf A z=2\mathbf1\) and evaluating \(z^{\mathsf T}\mathsf A z\). For \(r\le19\), each ratio is at most \(444\), attained for \(D_{19}\). Summing over the connected components therefore gives

\[
-Z_0^2\le444\cdot19=8436.
\tag{23}
\]

If the null configuration is empty, take \(Z_0=0\). Otherwise, \(Z_0\cdot E=0\) and (22) imply

\[
\sum_{H\cdot C=0}b_C=\frac{Z_0\cdot D}{2}.
\tag{24}
\]

For any component \(C\) of \(D\), put \(d_C=H\cdot C\ge1\). Adjunction gives \(C^2\ge-2\). Apply the negative-definite Cauchy–Schwarz inequality on \(H^\perp\) to \(Z_0\) and \(C-(d_C/4)H\). It yields

\[
\begin{aligned}
Z_0\cdot C
&\le\sqrt{(-Z_0^2)\left(\frac{d_C^2}{4}-C^2\right)}\\
&\le\sqrt{8436\left(\frac{d_C^2}{4}+2\right)}
\le\frac32\sqrt{8436}\,d_C.
\end{aligned}
\tag{25}
\]

Equations (21), (24), and (25) now give

\[
\sum_Cb_C
\le16+12\sqrt{8436}<1119.
\tag{26}
\]

Since the coefficient sum is integral, it is at most \(1118\). This controls the actual null-root multiplicities as well as their support.

## Genus and smoothing bound

Null-root components have genus zero. For a positive-degree component, Hodge index and adjunction give

\[
g(\widetilde C)\le1+\frac{C^2}{2}
\le1+\frac{d_C^2}{8}.
\tag{27}
\]

Using \(\sum b_Cd_C=16\) and the integrality of the positive degrees,

\[
\sum_Cb_Cg(\widetilde C)
\le16+\frac{16^2}{8}=48.
\tag{28}
\]

The [arbitrary-link divisor budget](link-divisor-budget.md) bounds the total fixed count by \(\sum_Cb_C\) and the fixed genus by the left side of (28), proving (5).

Each cap \(R_i\times\mathbb P^1\) has \(b_2=11\) and \(b_3=0\). After eliminating the \(22\)-dimensional source restrictions of the internal links, let \(r\ge0\) denote the residual rank of the actual boundary restriction map. This rank retains any contribution from internal defect classes; it is not identified with the sum of the two endpoint Picard images. The established semistable cohomology calculation gives

\[
h^{1,1}=21+A-r,\qquad
h^{2,1}=21+G_{\mathrm{fix}}-r.
\tag{29}
\]

Therefore

\[
h^{1,1}+h^{2,1}
\le42+A+G_{\mathrm{fix}}
\le42+1118+48=1208.
\tag{30}
\]

If \(F=G\), the total defect is \(8F\). The [common-ray bound](k3-isotropic-common-ray-bound.md) gives \(A\le272\), \(G_{\mathrm{fix}}\le8\), and hence the sharper bound \(h^{1,1}+h^{2,1}\le322\). Thus (6) holds across both possibilities in (3).

## Simultaneous polarization in the one-center case

There is a useful additional check when the caps admit the same actual ample boundary class, or when they are joined by the simplest link. For the latter, start with the \(\mathbb P^1\)-bundle whose section normals are \(-4F,4F\), and blow up its second section along one smooth connected curve \(C\in|4F+4G|\). The resulting link normals are \(-4F,-4G\).

For an actual ample divisor on this link, let \(\ell>0\) be its degree on a general bundle fiber and let \(a>0\) be its degree on an exceptional fiber. The two components of a fiber over \(C\) have degrees \(a\) and \(\ell-a\), so \(0<a<\ell\). Restriction gives

\[
H_+=H_-+4(\ell-a)F-4aG,
\qquad
H_*:=H_-+4(\ell-a)F=H_++4aG.
\tag{31}
\]

The class \(H_*\) is ample and fixed by both deck involutions. If necessary, choose a rational ample class nearby in their common fixed subspace and scale it to an integral class. The group generated by the involutions is then finite, because the automorphism group of a polarized K3 surface is finite.

If \(F\ne G\), the two involutions are distinct. At a point fixed by both, finite-group holomorphic linearization and an invariant Hermitian metric make their derivatives unitary reflections. If their tangent fixed lines coincided, their derivatives, and hence their germs and global automorphisms, would coincide. Their fixed elliptic curves therefore meet transversely. The total of \(4(F\cdot G)\) intersection points is fixed by the nontrivial symplectic product of the two involutions.

A nontrivial finite symplectic automorphism of a K3 surface has at most eight fixed points; see [Huybrechts, Chapter 15, Lemma 1.4 and Corollary 1.5](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). The upper bound follows directly from holomorphic Lefschetz: the trace sum is \(2\), and each isolated fixed point contributes \(1/((1-\lambda)(1-\lambda^{-1}))\ge1/4\). Thus \(4(F\cdot G)\le8\), recovering (3) in this narrower scope.

For arbitrary links a common invariant ample class need not be available from the transport identity. The quotient-curve comparison (15) is the step that removes that restriction and proves the whole-path result above.

## Abstract sufficient hypothesis

The product assumption is one source of the exact property used in the argument. More generally, let the actual endpoint normals be \(mF,nG\), with \(m,n\ge1\), and suppose each cap has a boundary involution whose fixed locus consists of exactly two disjoint smooth elliptic fibers in its own primitive normal ray. Assume that every actual ample boundary restriction from that cap is invariant under its involution. These are additional geometric hypotheses, not consequences asserted here for a general isotropic cap.

For either involution, its quotient \(q:S\to R\) is smooth: along each fixed curve the local action is a reflection, and there is no other fixed locus. The quotient has \(q(R)=p_g(R)=0\), while the canonical formula gives \(q^*(-K_R)=2F\). Thus \(K_R\) is not pseudo-effective, and the surface classification makes \(R\) rational. The two branch images are linearly equivalent to \(-K_R\), since their pullbacks are \(2F\) and the Picard group of a rational surface is torsion-free. They generate a base point free anticanonical genus-one pencil, with primitive fiber \(f=-K_R\). Hence all identities in (9) that concern the quotient still hold. Any invariant ample real class \(H\) descends numerically to the ample class \(\frac12q_*H\) on \(R\).

Consequently the degree comparison (15) and the transport contradiction apply unchanged, proving again \(F\cdot G\in\{0,2\}\). In the distinct-ray case put \(d=m+n\). Then

\[
E\sim mF+nG,\qquad H=F+G,\qquad H^2=4,\qquad H\cdot E=2d.
\tag{32}
\]

Every \(H\)-null root is orthogonal to both \(F\) and \(G\), because those classes are nef. Therefore it is also orthogonal to \(E\), and the same \(2\rho\) argument applies even though \(E\) need not be a multiple of \(H\). It gives

\[
A\le\left(1+\frac34\sqrt{8436}\right)2d<140d,
\qquad
G_{\mathrm{fix}}\le2d+\frac{d^2}{2}.
\tag{33}
\]

Let \(B_2,B_3,M\) be the uniform cap Betti and isotropic multiplicity constants in [the nef isotropic cap theorem](nef-isotropic-k3-cap-bound.md). The whole-path smoothing formula then yields

\[
h^{1,1}+h^{2,1}
\le2B_2+B_3+20+284M+2M^2.
\tag{34}
\]

The common-ray estimate already proved in [the common-ray note](k3-isotropic-common-ray-bound.md) is smaller than this bound. Thus (34) treats the whole branch defined by this abstract invariant-restriction hypothesis, with arbitrary internal links.

## Scope

This is an actual endpoint-compatibility theorem and a bound on the complete internal topology in the product-cap branch, and qualitatively under the stated abstract extension. It supplies no projective unbounded family. General nef isotropic endpoint caps remain outside this result unless their actual ample restrictions admit the rational-elliptic quotient description used above. The [nef restriction-cone theorem](k3-isotropic-cap-nef-restriction.md) gives additional information for those general caps, but does not supply such a quotient automatically.
