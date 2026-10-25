# Trace linkage of the elliptic image line

Date: 2026-10-25. Status: an exact global trace–linkage theorem, including an actual three-generator residual ideal and its discriminant factor. These deductions await independent review. The remaining residual degree is not bounded.

Continuation: [global variation of the residual pencil](general-elliptic-pencil-variation.md) parameterizes the actual linked residual sections by a finite Grassmannian map and describes the trace-norm alternative intrinsically. Its normal-space restriction on the all-isotropic case retains the stated semistability hypothesis on the elliptic normal bundle; no primitive-volume bound or fibration follows yet.

## Actual projection and quotient character

Retain the [elliptic Serre projection setting](general-elliptic-bundle-projection.md):

\[
X\xrightarrow{f}Y=X/\langle\sigma\rangle
\xrightarrow{q}\mathbb P^3,\qquad
H=f^*A,\qquad
H^3=d=2a,\qquad A^3=a.
\tag{1}
\]

Here \(X\) is a smooth strict projective Calabi–Yau threefold of Picard number one, \(H\) is primitive, ample and free, and \(q\) is the finite projection defined by four complete degree-one sections. The normal quotient \(Y\) is Gorenstein canonical with trivial canonical bundle. The complete-\(H\) projective image is not assumed normal.

Let \(\Gamma\subset X\) be the actual smooth elliptic source curve with \(H\Gamma=2\). It is invariant under \(\sigma\), and its quotient

\[
C=\Gamma/\sigma\simeq\mathbb P^1
\]

is a closed curve in \(Y\). Indeed, taking invariants of the surjection \(\mathcal O_X\to\mathcal O_\Gamma\) gives the corresponding quotient of \(\mathcal O_Y\). Its projection is an isomorphism onto a line \(\ell\subset\mathbb P^3\). Write

\[
\begin{gathered}
\mathcal A^+=q_*\mathcal O_Y,\qquad
\mathcal A^-=\bigl((q\circ f)_*\mathcal O_X\bigr)^-,\\
T=q^{-1}(\ell),\qquad
B=\mathcal A^+|_\ell,\qquad
\epsilon:B\twoheadrightarrow\mathcal O_\ell,\qquad
J=\ker\epsilon.
\end{gathered}
\tag{2}
\]

The scheme \(T\) is the complete intersection of two members of \(|A|\). It is a Gorenstein CM curve, finite flat of degree \(a\) over \(\ell\), and

\[
\omega_T=\mathcal O_T(2A).
\tag{3}
\]

The branch algebra of \(\Gamma\to\ell\) is

\[
\mathcal O_\ell\oplus\mathcal O_\ell(-2),\qquad
w^2=f_4,
\tag{4}
\]

where \(f_4\) has four simple zeros.

## The annihilator is a quartic line

**Proposition.** The quotient character in (2) has

\[
\boxed{\operatorname{ann}_B(J)\simeq\mathcal O_\ell(-4).}
\tag{5}
\]

Its inclusion into \(B\) is a subbundle over \(\ell\).

**Proof.** Relative duality for \(T\to\ell\), using (3), gives

\[
B^\vee\simeq B(4).
\tag{6}
\]

The annihilator is \(\operatorname{Hom}_B(\mathcal O_\ell,B)\). The adjunction underlying finite duality identifies

\[
\operatorname{Hom}_B(\mathcal O_\ell,B(4))
\simeq\operatorname{Hom}_{\mathcal O_\ell}
(\mathcal O_\ell,\mathcal O_\ell)
=\mathcal O_\ell.
\]

This proves (5). Its inclusion, twisted by four, is the dual of the surjection \(\epsilon\). Consequently its cokernel is locally free on \(\ell\). These are the finite-morphism duality identities of [Stacks, Example 48.20.11](https://stacks.math.columbia.edu/tag/0B6X). \(\square\)

Set \(K=\operatorname{ann}_B(J)\). A generator \(j\) of \(K(4)\) maps under \(\epsilon\) to a quartic section

\[
b=\epsilon(j)\in H^0(\ell,\mathcal O_\ell(4)).
\tag{7}
\]

The point of the next calculation is to identify this actual quartic, rather than just its degree.

## Trace norm identifies the branch quartic

The established Ulrich calculation gives

\[
\mathcal U=\mathcal A^-(2)\simeq\mathcal O_{\mathbb P^3}^{\oplus a}.
\tag{8}
\]

Multiplication of two anti-invariant sections, followed by the Gorenstein trace functional

\[
\lambda:\mathcal A^+(4)\longrightarrow\mathcal O_{\mathbb P^3},
\]

defines a perfect constant symmetric pairing \(G\) on \(\mathcal U\). It differs only by a nonzero scalar from the pairing used in the projection Jacobian identity; fix the normalization consistently with \(\lambda\).

Restriction to \(\Gamma\) is a nonzero constant row \(c\):

\[
t|_\Gamma=c(t)w,\qquad
c:\mathcal U|_\ell\twoheadrightarrow\mathcal O_\ell.
\tag{9}
\]

Put

\[
v=G^{-1}c^{\mathsf t},\qquad
\kappa=cG^{-1}c^{\mathsf t},
\tag{10}
\]

and choose a constant section \(u\) with \(c(u)=1\). Under (8), \(u,v\) are actual global anti-invariant sections of \(2H\).

**Theorem.** With \(j=uv\), one has

\[
\boxed{
j\text{ generates }K(4),\qquad
\epsilon(j)=\kappa f_4,\qquad
v^2=\kappa j
}
\tag{11}
\]

on the indicated restrictions to \(T\) and \(\ell\). A change of the trace normalization only changes the scalar convention.

**Proof.** Multiplication by \(B\) is selfadjoint for \(G\). For \(b_0\in B\), pairing against an arbitrary \(t\in\mathcal U|_\ell\) gives

\[
G(b_0v,t)=G(v,b_0t)
=c(b_0t)=\epsilon(b_0)c(t).
\]

Nondegeneracy therefore gives

\[
b_0v=\epsilon(b_0)v,\qquad Jv=0.
\tag{12}
\]

Hence \(uv\in K(4)\). Moreover

\[
\lambda(uv)=G(u,v)=c(u)=1.
\]

The trace restricts to the isomorphism \(K(4)\simeq\mathcal O_\ell\) used in proving (5), so \(uv\) is its generator. Restricting its product to \(\Gamma\) gives

\[
\epsilon(uv)=w\cdot\kappa w=\kappa f_4.
\]

Finally \(v^2\in K(4)\), and its trace is \(G(v,v)=\kappa\), proving the final identity in (11). \(\square\)

The same argument shows that \(v\) annihilates every anti-invariant section whose restriction in (9) is zero. Indeed, its product with such a section belongs to \(K(4)\) and has zero trace.

## The actual residual curve downstairs

Define \(R\subset T\) by the ideal \(K\). Since \(B/K\) is locally free over \(\ell\), \(R\) is CM and finite flat of degree \(a-1\). Equation (3) gives \(p_a(T)=a+1\), or \(\chi(\mathcal O_T)=-a\). Hence

\[
\boxed{
A\cdot R=a-1,\qquad
p_a(R)=a-2.
}
\tag{13}
\]

For the genus, use

\[
\chi(\mathcal O_R)
=\chi(\mathcal O_T)-\chi(K)
=-a-(-3)=3-a.
\]

The trace norm distinguishes two scheme-theoretic cases.

If \(\kappa\ne0\), the map \(K\to\mathcal O_\ell\) is multiplication by a nonzero quartic, and is injective. Thus \(K\cap J=0\), and

\[
\boxed{
0\longrightarrow\mathcal O_T
\longrightarrow\mathcal O_C\oplus\mathcal O_R
\longrightarrow\mathcal O_{(f_4=0)}
\longrightarrow0.
}
\tag{14}
\]

The curves are genuinely linked with no common component, and their intersection consists exactly of the four reduced elliptic branch points.

If \(\kappa=0\), then \(K\subset J\) and

\[
K^2=0.
\tag{15}
\]

This nonzero annihilator is supported generically on \(C\), so \(C\) is generically nonreduced as a component of \(T\). Formula (14) does not apply. Very ampleness of \(2H\) makes \(c\ne0\); it does not make \(c\) nonisotropic for \(G\).

These cases depend on the chosen projection. They do not identify the singular-locus alternative of the preceding Gauss dichotomy with a single trace-norm case.

## A global three-generator residual ideal upstairs

Let \(h_1,h_2\in H^0(X,H)\) be the pullbacks of the two equations of \(\ell\), and set

\[
T_X=(h_1=h_2=0)\subset X.
\]

This is a Gorenstein complete-intersection curve with \(\omega_{T_X}=\mathcal O_{T_X}(2H)\). Let \(R_X\) be the curve residual to \(\Gamma\) in \(T_X\).

**Theorem.** The trace-dual section \(v\) in (10) gives the actual ideal sheaf

\[
\boxed{
\mathcal I_{R_X}=(h_1,h_2,v),
}
\tag{16}
\]

and

\[
\boxed{
H\cdot R_X=d-2,\qquad
p_a(R_X)=d-3.
}
\tag{17}
\]

Here (16) is a statement about ideal sheaves on \(X\), not an assertion about a saturated ideal in an arbitrarily chosen polynomial presentation.

**Proof.** Duality for a CM quotient of a Gorenstein curve gives

\[
\operatorname{ann}_{\mathcal O_{T_X}}
\mathcal I_{\Gamma/T_X}
\simeq
\omega_\Gamma\otimes\omega_{T_X}^{-1}
=\mathcal O_\Gamma(-2H).
\tag{18}
\]

The quotient by this annihilator is again CM. Locally, dualizing \(0\to I\to A_0\to A_0/I\to0\) over a one-dimensional Gorenstein ring identifies the residual quotient with \(\operatorname{Hom}_{A_0}(I,A_0)\), a maximal CM module.

Equations (12) and the final observation after (11) show that \(v\) annihilates both the invariant and anti-invariant kernels of restriction to \(\Gamma\). It is a nonzero section of the left side of (18), twisted by \(2H\). The right side has one-dimensional space of sections, generated by the unit of \(\mathcal O_\Gamma\). Thus \(v\) generates the annihilator as an \(\mathcal O_\Gamma\)-module. Lifting this ideal from \(T_X\) proves (16).

The residual degree is \(H\cdot T_X-H\cdot\Gamma=d-2\). Furthermore,

\[
\chi(\mathcal O_{T_X})=-d,\qquad
\chi(\mathcal O_\Gamma(-2H))=-4,
\]

so \(\chi(\mathcal O_{R_X})=4-d\), proving (17). \(\square\)

When \(\kappa\ne0\), restriction \(v|_\Gamma=\kappa w\) shows that \(\Gamma\cap R_X\) is exactly the four reduced fixed points. When \(\kappa=0\), (16) instead gives \(\Gamma\subset R_X\).

This construction reaches the established source-curve criterion with a computable number of sections. The opposite liaison identity gives

\[
0\longrightarrow\mathcal I_{T_X}(H)
\longrightarrow\mathcal I_\Gamma(H)
\longrightarrow\omega_{R_X}(-H)
\longrightarrow0.
\tag{19}
\]

The Koszul resolution yields

\[
h^0(\mathcal I_{T_X}(H))=2,\qquad
H^1(\mathcal I_{T_X}(H))=0.
\]

The complete degree-two pencil gives \(h^0(\mathcal I_\Gamma(H))=s-2\). Therefore, in both trace-norm cases,

\[
\boxed{h^0(\omega_{R_X}(-H))=s-4.}
\tag{20}
\]

For \(s\ge5\), the [source-curve inequality](general-small-wall-continuation.md#a-source-curve-obstruction) applies. It yields only

\[
d\le4(d-2),
\tag{21}
\]

which is no upper volume bound. The global three-generator curve is actual, but its degree and genus grow with the source volume.

## The discriminant left after the quartic

Assume \(\kappa\ne0\) and also that \(T\) is generically reduced. Equivalently in (14), \(R\) is generically reduced. In characteristic zero the generic finite algebras are then separable, so their ordinary trace determinants are nonzero.

Write \(B_R=(R\to\ell)_*\mathcal O_R\). The finite-flat discriminant is the determinant of the ordinary multiplication-trace pairing, as in [Stacks, §49.3](https://stacks.math.columbia.edu/tag/0BVH). From (14), the inclusion

\[
B\hookrightarrow
\mathcal O_\ell\oplus B_R
\]

has quotient \(\mathcal O_{(f_4=0)}\). Its determinant vanishes to order one at each of the four points. Restricting the trace pairing through this inclusion multiplies its determinant by the square of that determinant. Consequently

\[
\boxed{
\operatorname{Disc}(T)
=\text{const}\cdot f_4^2\operatorname{Disc}(R).
}
\tag{22}
\]

The determinant degrees are

\[
\deg\det B=-2a,\qquad
\deg\det B_R=4-2a,
\]

as follows from their ranks and Euler characteristics. Hence

\[
\boxed{
\deg\operatorname{Disc}(T)=4a,\qquad
\deg\operatorname{Disc}(R)=4a-8.
}
\tag{23}
\]

Thus the elliptic branch quartic accounts for eight units of discriminant degree. It does not control the growing residual discriminant. Without generic reducedness, the relevant ordinary trace determinants can vanish identically; the effective-divisor interpretation of (22)–(23) is then unavailable.

## The unresolved multiplication step

The trace vector gives a constant endomorphism \(v\,c\) of the globally trivial Ulrich bundle \(\mathcal U\). Along \(\ell\), it commutes with the invariant algebra action. If \(\kappa\ne0\), the normalized operator

\[
P=\kappa^{-1}v\,c
\]

is a rank-one projector. If \(\kappa=0\), \(v\,c\) is nonzero and square-zero.

For invariant degree-one sections, the multiplication matrices on \(\mathcal U\) have linear entries and are selfadjoint for \(G\). Their commutators with this constant endomorphism vanish along \(\ell\), so their entries belong to the ideal generated by its two linear equations. This is a global constraint, but not global commutation.

No argument here promotes those relations to an algebra-compatible decomposition away from the line or bounds the remaining invariant field degree. The actual residual ideal (16) and discriminant (23) isolate the part that must be controlled. Picard number one, the ACM vanishings and very ampleness of \(2H\) have not yet provided that control, and the isotropic branch retains a generically nonreduced line component.
