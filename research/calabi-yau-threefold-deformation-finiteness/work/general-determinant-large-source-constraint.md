# Complete-polarization constraint on a large exceptional source

Date: 2026-10-27. Status: the actual quadratic normalization algebra forces a nonzero tangent extension in the positive quadratic normal direction. A complete-\(H\) pencil through a bad elliptic center has intersection multiplicity at least six there, and the negative quotient is described by an exact elliptic multiplication matrix. These deductions await independent review. They do not exclude the remaining large center or prove a primitive-volume bound.

## Actual data

Retain the [source-extension setting](general-determinant-source-closure.md). Thus \(X\) is smooth strict Calabi–Yau of Picard number one, \(H\) is primitive ample and free, and its complete map factors as
\[
X\xrightarrow{q}Y=X/\sigma\xrightarrow{j}V_H
\subset\mathbf P^{s-1},
\qquad H=q^*A_Y,\qquad d=H^3.
\tag{1}
\]
The symplectic involution acts trivially on \(H^0(X,H)\). The normalization algebra \(j_*\mathcal O_Y\) is generated as an \(\mathcal O_{V_H}\)-module by its unit and at most six generators of degree two, as established in [the normalization-generator calculation](general-quotient-evaluation-base.md).

Let \(C\subset X\) be a fixed elliptic center whose exceptional surface supports a negative quotient of \(G\). Identify its image in \(Y\) with \(C\), and write
\[
H_C=H|_C,\qquad h=\deg H_C,\qquad
N_{C/X}=A\oplus A^{-1},\qquad a=\deg A,
\]
\[
P=C\cap\Gamma,\qquad n=\deg P\le4,\qquad
a>h+n,\qquad u=a-h.
\tag{2}
\]
The established upper bound is \(a\le2h-2\). On the unique eligible exceptional section \(S_-\simeq C\),
\[
G|_{S_-}=K\oplus Q,\qquad
\deg Q=-p<0,\qquad
\deg K=2h-a+p>0.
\tag{3}
\]
The source ribbon \(R\) has
\[
\mathcal O_R=\mathcal O_C\oplus A^{-1},
\qquad H|_R=r^*H_C,\qquad
h^0(\omega_R(-H))=u.
\]
Its actual universal extension \(F_R\) satisfies
\[
d\le4h\left(1+\frac1u\right),
\qquad
\dim\operatorname{Ext}^1_X(F_R,E)=p.
\tag{4}
\]

The new statements below concern this actual exceptional source. They make no additional claim about a general horizontal negative curve.

## The relative differential is generated in degree two

The module generation in (1) has a useful differential consequence:
\[
\boxed{
\Omega_{Y/V_H}(2A_Y)
\text{ is globally generated.}
}
\tag{5}
\]

Indeed, choose the global degree-two algebra generators \(z_1,\ldots,z_m\), with \(m\le6\). Over an open set on which \(\mathcal O_{V_H}(1)\) is trivial, their divided representatives generate \(\mathcal O_Y\) as an algebra over \(\mathcal O_{V_H}\). Their relative differentials therefore generate \(\Omega_{Y/V_H}\). Changes of trivialization occur through units pulled back from the base, whose relative differentials vanish. Consequently the local maps glue to a surjection
\[
\mathcal O_Y(-2A_Y)^{\oplus m}
\twoheadrightarrow\Omega_{Y/V_H}.
\tag{6}
\]
No smoothness of \(V_H\), or immersion of \(C\to V_H\), is used here.

## The second normal direction does not split from the tangent

Along \(C\), the quotient has transversal \(A_1\) singularities. In equivariant local coordinates,
\[
\sigma(t,x,y)=(t,-x,-y),\qquad
u_0=x^2,\quad v_0=y^2,\quad w_0=xy,
\qquad u_0v_0=w_0^2.
\]
Here \(x\) represents the conormal \(A^{-1}\). The conormal sequence on \(C\subset Y\) is an exact sequence of vector bundles
\[
0\longrightarrow
A^{-2}\oplus\mathcal O_C\oplus A^2
\longrightarrow \Omega_Y|_C
\longrightarrow\Omega_C
\longrightarrow0.
\tag{7}
\]
The left side is canonically \(\operatorname{Sym}^2N_{C/X}^*\). Local injectivity follows because the differential of \(u_0v_0-w_0^2\) vanishes after restricting to \(C\).

Put
\[
\mathcal T=(\Omega_Y|_C)^*.
\]
The inverse image of the positive normal line \(A^2\) under the dual of (7) is a rank-two bundle \(\mathcal T_A\) fitting
\[
0\longrightarrow\mathcal O_C
\longrightarrow\mathcal T_A
\longrightarrow A^2
\longrightarrow0.
\tag{8}
\]
Denote its class by
\[
\alpha_C\in H^1(C,A^{-2}).
\tag{9}
\]
This is the tangent extension of the invariant square-zero thickening whose conormal is \(A^{-2}\). The canonical normal subline \(A^2\) is not a canonical tangent subline of \(\mathcal T\).

**Theorem.** Every actual bad center in (2) satisfies
\[
\boxed{\alpha_C\ne0.}
\tag{10}
\]

**Proof.** Let \(U\) be the image of \(H^0(X,H)\) in \(H^0(C,H_C)\), put \(w=\dim U\), and write
\[
f:C\longrightarrow\mathbf P(U^*)
\]
for the resulting basepoint-free map. A basepoint-free pencil in \(U\), together with the Euler sequence, gives
\[
0\longrightarrow H_C^{\oplus(w-2)}
\longrightarrow f^*T_{\mathbf P(U^*)}
\longrightarrow H_C^2
\longrightarrow0.
\tag{11}
\]
Thus
\[
\operatorname{Hom}\!\left(A^2,
f^*T_{\mathbf P(U^*)}\right)=0,
\tag{12}
\]
because the two relevant line degrees are \(h-2a<0\) and \(2h-2a<0\). The same vanishing holds for the full ambient projective space: the additional linear normal directions contribute copies of \(H_C\).

If \(\alpha_C=0\), choose a splitting in (8). It gives a line subbundle
\[
A^2\hookrightarrow\mathcal T.
\]
The differential of \(Y\to\mathbf P^{s-1}\) is zero on this line by (12). Dualizing therefore gives a surjection
\[
\Omega_{Y/\mathbf P^{s-1}}|_C
\twoheadrightarrow A^{-2}.
\]
Since \(V_H\hookrightarrow\mathbf P^{s-1}\) is a closed immersion,
\[
\Omega_{Y/\mathbf P^{s-1}}
=\Omega_{Y/V_H}.
\]
Twisting the displayed quotient by \(2H_C\), equation (5) makes
\[
H_C^2A^{-2}
\]
globally generated. Its degree is \(2h-2a<0\), a contradiction. This proves (10). \(\square\)

The vanishing in (12) consequently does not show that the actual quadratic normal symbol is killed by the complete-\(H\) map. Its differential is defined on \(\mathcal T_A\), and is already nonzero generically on the tangent subline \(\mathcal O_C\). Passing directly from \(\mathcal T_A\) to its quotient \(A^2\) would discard the required class \(\alpha_C\).

If \(f\) is immersive, put
\[
N_f=f^*T_{\mathbf P(U^*)}/T_C.
\]
The normal bundle of the linear span in the full ambient space restricts to \(H_C^{\oplus(s-w)}\). The composition of the actual differential on \(\mathcal T_A\) with that bundle vanishes: it kills the tangent subline and hence factors through \(A^2\), which has no map to \(H_C\). The differential therefore induces
\[
\nu_C:A^2\longrightarrow N_f.
\]
The connecting map for the normal sequence sends \(\nu_C\) to \(\alpha_C\), up to the harmless sign convention for extensions. By (12) this connecting map is injective on \(\operatorname{Hom}(A^2,N_f)\). Hence
\[
\boxed{
f\text{ immersive}\quad\Longrightarrow\quad
\nu_C\ne0.
}
\tag{13}
\]
There is also an elementary numerical consequence under this immersion hypothesis, for \(w\ge4\):
\[
\boxed{
2a\le3h-w+2.
}
\tag{13a}
\]
To prove it, saturate the nonzero image of \(\nu_C\). After twisting by \(H_C^{-1}\), it is a line subbundle of \(N_f(-H_C)\) of degree at least \(2a-h\). The latter bundle is globally generated by the Euler sequence and has degree \(2h\). Its complementary locally free quotient \(Q'\) has rank \(w-3\) and degree at most \(3h-2a\). It is generated and has no quotient \(\mathcal O_C\): such a quotient would give a section of \(f^*\Omega_{\mathbf P(U^*)}(H_C)\), whereas the Euler sequence identifies that section space with the kernel of the inclusion \(U\hookrightarrow H^0(H_C)\). Thus \(h^1(Q')=0\). A generated positive-rank bundle on an elliptic curve with no trivial quotient satisfies
\[
\deg Q'=h^0(Q')\ge\operatorname{rk}Q'+1=w-2;
\]
equality with the rank would make its evaluation map an isomorphism from a trivial bundle. This proves (13a). In particular, the immersed image has unstable normal bundle, since its subline of degree at least \(2a>2h\) exceeds the slope \(wh/(w-2)\). For a large center satisfying (15), (13a) reads \(u\le(h-s+3)/2\). Immersion of the actual restricted map is not assumed elsewhere in this note.

In particular, the retracted noncompact neighborhood used in [the local movement counterexample](general-determinant-source-closure.md#positive-normal-degree-does-not-force-movement-locally) cannot realize the complete degree-at-most-two normalization algebra in (1) when \(a>h\). Its retraction would make \(\alpha_C=0\).

## A complete-\(H\) pencil has multiplicity at least six

**Proposition.** If
\[
h^0(X,\mathcal I_C(H))\ge2,
\]
then
\[
\boxed{d\ge6h.}
\tag{14}
\]

**Proof.** Choose two distinct members \(D_1,D_2\in|H|\) containing \(C\). Primitivity and Picard number one make every member of \(|H|\) integral, so the two divisors have no common divisorial component.

The sections and their local trivializations can be chosen invariant under \(\sigma\). Their normal power series along the generic point of \(C\) have only even degrees and start in degree at least two. Their quadratic symbols lie in
\[
H_C\otimes\operatorname{Sym}^2N_{C/X}^*
=
H_CA^{-2}\oplus H_C\oplus H_CA^2.
\]
The first summand has negative degree. It has no global section, so both quadratic symbols are divisible by \(y\).

If their quadratic symbols are independent, their span is the span of \(xy\) and \(y^2\). Blow up the two-dimensional normal slice at its origin. Both total orders are two, contributing four to the intersection multiplicity. On the \(y=xz\) chart, their strict transforms have initial terms \(z\) and \(z^2\), after a constant change of generators. The absence of degree-three terms before blowing up makes the second strict transform have order at least two at their common point. Their remaining local intersection multiplicity is therefore at least two. The original intersection multiplicity is at least six.

If the quadratic symbols are dependent, a constant combination has order at least four. The product-of-orders lower bound then gives at least eight, unless both original orders are already at least four, which gives a still larger bound. The same argument applies if one quadratic symbol vanishes.

Thus the coefficient of \(C\) in the effective curve \(D_1D_2\) is at least six. Intersecting with the nef \(H\) gives
\[
d=H D_1D_2\ge6HC,
\]
as required. \(\square\)

Combine this with the actual large-curve selection \(d<4h+36\). For \(d>108\), such an exceptional center must satisfy
\[
\boxed{
h^0(X,\mathcal I_C(H))\le1,\qquad
w\ge s-1.
}
\tag{15}
\]
Its complete-\(H\) image therefore spans either the whole ambient space or a hyperplane. This conclusion uses the actual source and does not assume projective normality or that \(f\) is immersive.

There are at most two exceptional centers satisfying this large-curve selection in the standing range. Indeed,
\[
\sum_i h_i=\frac{2d+c}{3},\qquad c\le24,
\]
whereas three such centers would give
\[
\frac{3(d-36)}4<\frac{2d+c}{3},
\]
hence \(d<324+4c\le420\).

## The exact multiplication matrix and its point support

The restricted Serre sequence on \(S_-\simeq C\) is
\[
0\longrightarrow J:=H_C(P)A^{-1}
\longrightarrow G|_{S_-}
\longrightarrow M:=H_C(-P)
\longrightarrow0.
\tag{16}
\]
Here
\[
\deg J=n-u<0,\qquad \deg M=h-n>0.
\]
Let
\[
e_C\in H^1(C,A^{-1}(2P))
\]
be its extension class.

**Proposition.** There is an effective divisor \(D_C\) on \(C\), of degree
\[
t=u-n-p\ge0,
\]
such that
\[
\boxed{
K=M(-D_C),\qquad
p=u-n-t.
}
\tag{17}
\]
The connecting map
\[
\partial_{e_C}:H^0(C,M)\longrightarrow H^1(C,J)
\tag{18}
\]
has rank exactly \(t\), with
\[
\boxed{
\ker\partial_{e_C}
=H^0(C,M(-D_C)).
}
\tag{19}
\]
Moreover \(e_C\) is supported on \(D_C\) in the precise cohomological sense
\[
\boxed{
e_C\in
\ker\!\left[
H^1(A^{-1}(2P))
\longrightarrow H^1(A^{-1}(2P+D_C))
\right].
}
\tag{20}
\]

**Proof.** In the splitting (3), the composition \(K\to M\) is nonzero: otherwise the positive-degree \(K\) would inject into the negative-degree \(J\). Its zero divisor is \(D_C\). Comparing degrees gives (17). Since \(H^0(J)=H^0(Q)=0\),
\[
\ker\partial_{e_C}
=\operatorname{im}H^0(G|_{S_-})
=\operatorname{im}H^0(K)
=H^0(M(-D_C)).
\]
Both \(K\) and \(M\) have positive degree on the elliptic curve, so the difference of their section dimensions is exactly \(t\). Pulling (16) back along \(K=M(-D_C)\to M\) gives a split extension, using the inclusion of \(K\) in (3). This is exactly (20). \(\square\)

Under Serre duality, (18) is the multiplication matrix
\[
H^0(H_C(-P))
\times H^0(AH_C^{-1}(-P))
\longrightarrow H^0(A(-2P))
\xrightarrow{\,e_C\,}\mathbf C.
\tag{21}
\]
Equation (20) says that the functional \(e_C\) annihilates
\[
H^0(A(-2P-D_C)).
\]
The divisor may be nonreduced; the formulation includes its higher jets.

The actual section space \(V\simeq H^0(X,\mathcal I_\Gamma(H))\) maps into the kernel in (19). Thus \(D_C\) is contained scheme-theoretically in the base divisor of the restricted selected-line system after the known \(P\) factor is removed. Let \(\rho\) be the dimension of that restricted system. Since \(V\) has codimension two in \(H^0(X,H)\),
\[
\rho\ge w-2.
\]
It follows that
\[
\boxed{
t\le h-n-w+2,\qquad
a-2h+w-2\le p\le a-h-n.
}
\tag{22}
\]
For a large center as in (15), this strengthens to
\[
\boxed{p\ge a-2h+s-3.}
\tag{23}
\]

These are restrictions on the actual multiplication and restriction maps. They do not bound \(t\) by a constant: the restricted selected-line base can have isolated points, and the constant degree bound for its curve part does not control those points.

## What the degree-two curve removes from the cross-Ext map

There is an exact dimension description when \(P=\varnothing\). Then \(R\cap\Gamma=\varnothing\), and restricting the universal extension to \(\Gamma\) gives
\[
0\longrightarrow\mathcal O_\Gamma^{\oplus u}
\longrightarrow F_R|_\Gamma
\longrightarrow H|_\Gamma
\longrightarrow0.
\tag{24}
\]
Let \(\rho_\Gamma\le2\) be the rank of its dual connecting map
\[
\mathbf C^u\longrightarrow H^1(\Gamma,H^{-1}|_\Gamma).
\]
The target has dimension two because \(H\Gamma=2\). Hence
\[
\dim\operatorname{Hom}(F_R,\mathcal O_\Gamma)
=u-\rho_\Gamma.
\]
The already established exact obstruction is
\[
\operatorname{Ext}^1(F_R,E)
=
\ker\!\left[
\operatorname{Hom}(F_R,\mathcal O_\Gamma)
\xrightarrow{\delta_\Gamma}
\operatorname{Ext}^2(F_R,\mathcal O_X)
\right],
\]
with target dimension \(h-w\). Since \(p=u-t\) in this case,
\[
\boxed{
\operatorname{rank}\delta_\Gamma=t-\rho_\Gamma,\qquad
0\le\rho_\Gamma\le\min\{2,t\},\qquad
t-\rho_\Gamma\le h-w.
}
\tag{25}
\]
Thus the degree-two source curve supplies a rank-at-most-two restriction map, but the remaining global map still has rank governed by the actual elliptic multiplication matrix. For example, if \(e_C=0\), then \(t=0\), so \(\rho_\Gamma=0\), \(\delta_\Gamma=0\), and its kernel has dimension \(u\). This is an implication, not an assertion that such a splitting occurs on the compact source.

## Remaining requirement

The actual quadratic normalization algebra excludes a split positive quadratic tangent direction: every exceptional bad center must carry the nonzero class \(\alpha_C\) in (10). In the large-degree sector, the complete-\(H\) restriction has kernel of dimension at most one, and the original Serre restriction has the explicit multiplication and divisor description (17)–(23).

Neither \(\alpha_C\ne0\) nor these rank formulas supplies a uniform upper bound on \(h\), \(a\), or \(p\). In particular, vanishing of \(\operatorname{Hom}(A^2,f^*T_{\mathbf P})\) cannot replace control of the extension (8), and the ACM property does not make the map in (25) injective. A further global restriction on this actual tangent extension or on the compatible multiplication matrices is still needed.
