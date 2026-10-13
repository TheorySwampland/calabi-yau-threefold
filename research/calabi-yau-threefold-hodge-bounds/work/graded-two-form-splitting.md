# Graded two-form rigidity and a split foliation

## Result

Let \(X\) be a smooth connected projective complex threefold with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=0\). Let \(L\) be nef, nonsemiample, and of numerical dimension one. Fix a nowhere vanishing holomorphic three-form \(\Omega\).

The positive graded space of twisted two-forms satisfies

\[
\boxed{
\dim_{\mathbf C}\bigoplus_{a\ge1}H^0(X,\Omega_X^2\otimes L^a)\le2.
}
\tag{1}
\]

If equality holds, there are positive integers \(a,b\) and twisted vector fields

\[
v\in H^0(X,T_X\otimes L^a),
\qquad
w\in H^0(X,T_X\otimes L^b)
\]

which form a basis of this graded space under contraction with \(\Omega\). Their wedge defines the unique positive graded one-form

\[
\omega=\iota_w\iota_v\Omega
\in H^0(X,\Omega_X^1\otimes L^{a+b}).
\tag{2}
\]

The foliation defined by \(\omega\) has a split tangent sheaf:

\[
\boxed{
T_{\mathcal F}\simeq L^{-a}\oplus L^{-b}.
}
\tag{3}
\]

Its singular scheme is empty or pure Cohen–Macaulay of codimension two. In particular its punctual defect \(\lambda\) is zero.

There is also a boundary restriction. Suppose \(B\) is an irreducible generically Kupka singular curve and \(L\cdot B=0\). Let \(\nu:C\to B\) be its normalization, and let \(D\) be the zero divisor of its normalized rotational field. Then

\[
\boxed{
C\simeq\mathbf P^1,\qquad D=2p
}
\tag{4}
\]

for one point \(p\in C\). Every point of \(B\) except \(\nu(p)\) is Kupka, and the coefficient vector fields of both \(v\) and \(w\) vanish at \(\nu(p)\). This uses the normalized divisor \(D\), not the transverse trace divisor \(D+R\) when \(\nu\) ramifies.

The conclusions are conditional on the existence of two graded two-forms. No such sections are produced here. In the residual \(c_2(X)L=0\) setting, (3) removes the punctual defect from the existing curve budget; neither (1) nor (4) alone proves the unrestricted Euler sign.

## Graded dimension

The inputs from [Graded one-form connection](graded-one-form-connection.md) and [Differential tensor section trigger](tensor-section-trigger.md) are

\[
\dim_{\mathbf C}\bigoplus_{k>0}H^0(X,\Omega_X^1\otimes L^k)\le1,
\tag{5}
\]

and the absence of divisorial zeros for every nonzero positive twisted differential tensor. Also \(H^0(X,L^m)=0\) for every \(m>0\).

Contraction with \(\Omega\) identifies a twisted two-form with a twisted vector field. If two such fields are generically collinear, their maps \(L^{-a}\to T_X\) and \(L^{-b}\to T_X\) have the same saturated image. Absence of divisorial zeros makes these images saturated on all of \(X\), by the meromorphic-multiplier argument in the cited one-form note. Thus \(L^{a-b}\simeq\mathcal O_X\). Positive numerical dimension gives \(a=b\), and the two sections then differ by a constant.

Any two linearly independent homogeneous fields are therefore generically independent. Their wedge, followed by \(\Omega\), is a nonzero one-form of weight \(a+b\). Let this unique weight be \(k\). Thus

\[
a+b=k.
\tag{6}
\]

Suppose a third homogeneous field \(z\) of weight \(c\) is independent of both initial fields. Its wedges give \(a+c=k\) and \(b+c=k\), so \(a=b=c=k/2\). Any third section generically collinear with one initial field is instead a constant multiple, as above.

It remains to exclude three independent sections of this common weight. If they have generic rank three, their determinant is a nonzero section of a positive power of \(L\), impossible. If their generic rank is at most two, the evaluation-determinant criterion in the tensor-section note forces semiampleness. Hence there are at most two sections, proving (1).

In the equality case, (6) implies \(k>a,b\). Consequently

\[
H^0(X,T_X\otimes L^k)=0.
\tag{7}
\]

## Tangent splitting and punctual defect

The form (2) has no divisorial zero. Its Frobenius expression is a section of \(K_X\otimes L^{2k}\), so it vanishes. Thus \(\omega\) defines a saturated codimension-one foliation with normal determinant \(L^k\).

The two vector fields give a generically invertible morphism

\[
L^{-a}\oplus L^{-b}\longrightarrow T_{\mathcal F}.
\tag{8}
\]

The target is reflexive, and both determinants equal \(L^{-k}\). The determinant of (8) is a nonzero global holomorphic function and is therefore constant and nowhere zero. The map is an isomorphism on the locally free locus of the target; reflexivity extends the isomorphism across its complement, by [Stacks Project, Lemma 31.13.12](https://stacks.math.columbia.edu/tag/0EBJ). This proves (3).

Let \(Z\) be the singular scheme of \(\omega\). The tangent sequence is

\[
0\longrightarrow L^{-a}\oplus L^{-b}
\longrightarrow T_X
\longrightarrow I_Z\otimes L^k
\longrightarrow0.
\tag{9}
\]

It gives a locally free resolution of \(I_Z\) of length one. At a closed point of the smooth threefold, the depth lemma gives \(\operatorname{depth}\mathcal O_Z\ge1\) whenever \(Z\) is nonempty there. Since \(\omega\) has no divisorial zero, the support has dimension at most one. Hence there are no isolated or embedded zero-dimensional components, and the nonempty singular scheme is pure Cohen–Macaulay of dimension one. Thus \(\lambda=0\).

In the residual setting, [Persistent curve decomposition](persistent-curve-decomposition.md) consequently gives the already established bound

\[
h^{2,1}(X)-h^{1,1}(X)\le c_2(X)H-1
\]

for any integral ample \(H\). This is a conditional removal of the punctual obstruction, not an absolute Hodge bound.

## Weighted bracket

Choose coefficient fields \(v_i,w_i\) in local frames of \(L\), with

\[
v_i=g_{ij}^a v_j,\qquad w_i=g_{ij}^b w_j.
\]

Write

\[
f_i=\operatorname{div}_{\Omega}v_i,
\qquad
g_i=\operatorname{div}_{\Omega}w_i.
\]

The use of \(g_i\) for divergence is separate from the transition unit \(g_{ij}\). Direct differentiation gives

\[
\begin{aligned}
[v_i,w_i]
&=g_{ij}^{a+b}
\left([v_j,w_j]+b\,v_j(\log g_{ij})w_j-a\,w_j(\log g_{ij})v_j\right),\\
f_i&=g_{ij}^a\left(f_j+a\,v_j(\log g_{ij})\right),\\
g_i&=g_{ij}^b\left(g_j+b\,w_j(\log g_{ij})\right).
\end{aligned}
\]

Thus

\[
ab[v_i,w_i]-b^2f_iw_i+a^2g_iv_i
\]

defines a global section of \(T_X\otimes L^{a+b}\). It vanishes by (7). Omitting chart indices,

\[
\boxed{
[v,w]=\frac ba f\,w-\frac ab g\,v.
}
\tag{10}
\]

Taking ambient divergence and using \(\operatorname{div}[v,w]=v(g)-w(f)\) gives

\[
a\,v(g)-b\,w(f)=(b-a)fg.
\tag{11}
\]

Cartan's formula applied to (2) gives

\[
d\omega
=\iota_{-[v,w]+g v-f w}\Omega.
\]

Using (10), the local rotational field is therefore

\[
\boxed{
\operatorname{rot}(\omega)
=\frac{k}{b}g\,v-\frac{k}{a}f\,w,
\qquad k=a+b.
}
\tag{12}
\]

One also obtains

\[
\mathcal L_v\omega=\frac{k}{a}f\,\omega,
\qquad
\mathcal L_w\omega=\frac{k}{b}g\,\omega.
\tag{13}
\]

In particular the coefficient fields preserve the foliation singular scheme and every irreducible component of its reduced support.

## Restriction to a normalized curve

Let \(B\) satisfy the hypotheses of (4). By (13), the restricted derivations lift to its normalization and give sections

\[
\xi\in H^0(C,T_C\otimes\nu^*L^a),
\qquad
\zeta\in H^0(C,T_C\otimes\nu^*L^b).
\]

The normalized rotational-field theorem gives \(g(C)\le1\), and its nonzero field has divisor of degree \(2-2g(C)\).

First suppose \(C\simeq\mathbf P^1\). Degree zero gives \(\nu^*L\simeq\mathcal O_C\). Choose a trivialization compatible with all powers, so \(\xi,\zeta\) become ordinary holomorphic vector fields.

The divergences also become global holomorphic functions on \(C\), with the appropriate frame correction. Explicitly, if the coefficient convention in a local frame gives \(\nu^*v_i=h_i^a\xi\), define

\[
F=h_i^{-a}\nu^*f_i-a\,\xi(\log h_i).
\tag{14}
\]

The divergence transformation rule shows that this is independent of the chart. It is holomorphic; similarly

\[
G=h_i^{-b}\nu^*g_i-b\,\zeta(\log h_i)
\]

is global and holomorphic. Hence \(F,G\) are constants. Formula (14) uses only derivatives along the normalized curve; it does not require a chosen trivializing unit on the normalization to extend through a singular point of \(B\) in \(X\).

Equations (10)–(12) descend to

\[
[\xi,\zeta]=\frac ba F\zeta-\frac ab G\xi,
\qquad
(b-a)FG=0,
\tag{15}
\]

and the normalized rotational field is

\[
r=\frac{k}{b}G\xi-\frac{k}{a}F\zeta.
\tag{16}
\]

One can verify these identities on the dense smooth locus using extending local units; both sides are holomorphic on \(C\), so they hold everywhere. The frame-derivative terms in (16) cancel because two vector fields on a curve are pointwise collinear.

If \(C\) is elliptic, its rotational field has no zero and gives \(\nu^*L^k\simeq\mathcal O_C\). Pass to a finite étale cover of \(C\) trivializing the torsion line bundle \(\nu^*L\). The same construction gives (15)–(16) there with constant \(F,G\). This is only a cover of the curve used to analyze its sections; no ambient covering space is asserted.

## Double zero

The fields \(\xi,\zeta\) in (15) must be linearly independent over \(\mathbf C\). Otherwise, allowing one of them to be zero, write \(\xi=c\zeta\). Their bracket is zero, so

\[
b^2F=a^2cG.
\]

If \(a=b\), this immediately makes (16) zero. If \(a\ne b\), the second equation in (15) gives \(FG=0\), and the same conclusion follows; the case \(c=0\) is immediate as well. This contradicts the nonzero generic rotational field.

An elliptic curve, including the finite étale cover used above, has only a one-dimensional space of holomorphic vector fields. Therefore \(C\) is rational.

On \(\mathbf P^1\), (15) makes the span of \(\xi,\zeta\) a two-dimensional Lie algebra. It is nonabelian: two commuting rational vector fields on a curve have constant ratio. Equation (16) is a nonzero multiple of its commutator. Indeed, when \(a=b\) this is immediate from (15); when \(a\ne b\), either \(F=0\) or \(G=0\), giving the same conclusion.

A nonabelian two-dimensional Lie subalgebra of \(H^0(\mathbf P^1,T_{\mathbf P^1})\) is conjugate to

\[
\left\langle\partial_z,\ z\partial_z\right\rangle.
\]

Its commutator line is generated by \(\partial_z\), which has one double zero at infinity, and both generators vanish at that point. For an elementary check, a commutator generator cannot have two simple zeros: after writing it as \(z\partial_z\), the equation \([u,z\partial_z]=c\,z\partial_z\) with \(c\ne0\) has no quadratic-polynomial solution \(u\). Thus its zero divisor is a double point.

It follows that the normalized rotational divisor is \(D=2p\), and \(\xi(p)=\zeta(p)=0\). Their ambient images show \(v(\nu(p))=w(\nu(p))=0\). By [Normalized Kupka vector field](normalized-kupka-vector-field.md), every non-Kupka preimage lies in \(\operatorname{Supp}D\); conversely a Kupka point has nonzero rotation and an immersed curve. Hence \(\nu(p)\) is the unique non-Kupka point of \(B\), proving (4).

## Scope

The argument uses the new one-form rigidity to control a different graded tensor space, split a global tangent sheaf, and constrain the normalized boundary of every generically Kupka curve in the two-section case. The split tangent conclusion needs neither \(c_2(X)L=0\) nor simple connectedness. The boundary conclusion additionally requires \(L\cdot B=0\).

The case of a single positive twisted two-form remains separate. This note does not manufacture either a two-form or a second one-form from local Bott or weak-jet data. It also gives no global meromorphic affine extension and no assertion that a one-point nonsimple canonical boundary is impossible.
