# An isotrivial pencil from a ruled Kupka section

## Result

The surviving irrational ruled section from [the bisection exclusion](kupka-bisection-exclusion.md) also generates a genus-one pencil. This does not follow from torsion of its normal line bundle alone. The extra input is the flat normal Bott connection on the complement of the residual adjunction boundary.

Under the hypotheses below, the restricted foliation normal line bundle is actually trivial, the strong section is semiample, and its connected genus-one pencil is isotrivial. The conductor, cofactor boundary, and resolution-exceptional curves lie in finitely many fibers. Thus the remaining irrational zero-restriction branch joins the isotrivial genus-one deformation problem; it does not require a separate argument based on deformation of the rational ruling curves.

The derivation is complete under the stated hypotheses and remains pending independent review. It does not prove that the isotrivial pencil has trivial full foliation holonomy, or that the ambient nef normal bundle is semiample.

## Hypothesis and notation

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a nondicritical codimension-one foliation. Assume:

* \(C\subset X\) is a compact smooth elliptic curve consisting entirely of Kupka points with transverse saddle-node type.
* The strong separatrix algebraizes to a prime invariant surface \(A\).
* If \(g:T\to A\subset X\) is the minimal resolution of the normalization, then \(T\) is irrational ruled.
* The restricted normal line bundle \(L=g^*N_{\mathcal F}\) is numerically trivial.

The [bisection exclusion](kupka-bisection-exclusion.md) gives a ruling

\[
\pi:T\longrightarrow B
\]

over an elliptic curve \(B\), and the distinguished strong lift \(C_s\subset T\) is a section. The [strong-separatrix construction](kupka-strong-separatrix.md) gives

\[
C_s\simeq C,\qquad
C_s^2=K_T\cdot C_s=0,\qquad
N_{C_s/T}^{\otimes r}\simeq\mathcal O_{C_s}
\tag{1}
\]

for some integer \(r>0\). Fix \(r\) to be its exact torsion order.

Retain the full adjunction decomposition used in the preceding notes:

\[
M:=g^*\mathcal O_X(A)\simeq\mathcal O_T(K_T+\Gamma),
\qquad
L\simeq\mathcal O_T(K_T+C_s+E),
\tag{2}
\]

\[
\Gamma\ge0,\qquad
C_s+E=\Gamma+\rho^*G,\qquad
E\ge0,\qquad
C_s\not\subset\operatorname{Supp}E.
\tag{3}
\]

Here \(\Gamma\) contains the conductor and resolution contribution, while \(G\) is the effective cofactor divisor on the normalization. The coefficient of \(C_s\) in the total boundary is one. Nondicriticalness is used through this effective cofactor input.

Since \(L\equiv0\), intersecting (2) with \(C_s\) and with a general ruling fiber \(\ell\simeq\mathbf P^1\) gives

\[
E\cdot C_s=0,\qquad E\cdot\ell=1.
\tag{4}
\]

Thus \(E\) is disjoint from \(C_s\). It has exactly one horizontal component, with coefficient one and degree one over \(B\); all its other components are vertical for the ruling.

## Linear triviality

The numerical triviality of \(L\) strengthens to

\[
\boxed{L\simeq\mathcal O_T.}
\tag{5}
\]

Indeed, a smooth surface ruled over \(B\), including its point blowups, has

\[
\operatorname{Pic}^0(T)=\pi^*\operatorname{Pic}^0(B)
\]

and torsion-free Néron–Severi group. Consequently a numerically trivial line bundle on \(T\) lies in \(\operatorname{Pic}^0(T)\). Restriction to the section \(C_s\) is an isomorphism

\[
\operatorname{Pic}^0(T)\xrightarrow{\ \sim\ }
\operatorname{Pic}^0(C_s).
\tag{6}
\]

At an everywhere-Kupka curve, the nonzero transverse derivative of a defining foliation form identifies

\[
N_{\mathcal F}|_C\simeq\det N_{C/X}.
\]

Curve adjunction and \(K_X\simeq\mathcal O_X\) identify the right side with \(K_C\simeq\mathcal O_C\). Therefore \(L|_{C_s}\simeq\mathcal O_{C_s}\), and (6) proves (5). In particular (2) gives the linear relation

\[
K_T+C_s+E\sim0.
\tag{7}
\]

## Flat connection off the boundary

First the global surface cannot return along the weak separatrix at \(C\). Such a return would supply a distinct smooth elliptic lift \(C_w\) with coefficient at least two in \(E\), by the saddle-node conductor/cofactor calculation. No elliptic curve can be vertical for a ruling over an elliptic base, since every component of a ruling fiber is rational. Thus \(C_w\cdot\ell\ge1\), contradicting \(E\cdot\ell=1\).

Consequently the global surface has only its smooth strong branch along \(C\), and the conductor has no component along \(C_s\). Effectivity in (3) now gives

\[
\operatorname{Supp}\Gamma\subset\operatorname{Supp}E.
\tag{8}
\]

Put

\[
U=T\setminus\operatorname{Supp}E.
\]

The normal Bott connection extends to a holomorphic flat connection on \(M|_U\). The local extension mechanism is the one established in [the rational-normalization note](kupka-rational-normalization.md), applied only on this open surface:

* Away from \(C_s\), the cofactor is a unit and there is no conductor. If \(u=0\) locally defines the normal surface and \(H\) lifts the cofactor, write \(\omega=H\,du+u\eta\). The normal connection form \((\eta/H)|_A\) pulls back holomorphically to the resolution, including over isolated normal singularities.
* Near \(C_s\), the ambient Kupka product has strong surface \(y=0\) and defining form \(\omega=y\,a(x,y)\,dx+b(x,y)\,dy\), where \(b(x,0)=xv(x)\), \(v(0)\ne0\), and the zero weak eigenvalue gives \(a(0,0)=0\). The normal connection form \(a(x,0)\,dx/b(x,0)\) is holomorphic across the strong curve.

These extensions agree on the dense regular leaf locus, and their curvature vanishes there by integrability. Therefore the extended curvature vanishes on all of \(U\). In particular,

\[
c_1(M)|_U=0\quad\text{in }H^2(U,\mathbf C).
\tag{9}
\]

This does not extend the connection across \(E\). Its possible polar behavior there is essential.

## Boundary support of the strong class

Write \(E_1,\ldots,E_n\) for the irreducible components of \(\operatorname{Supp}E\). The kernel of restriction

\[
H^2(T,\mathbf C)\longrightarrow H^2(U,\mathbf C)
\]

is spanned by their divisor classes. This is the divisor-support localization sequence: in degree two, cohomology with support maps by the fundamental classes of the irreducible boundary curves. Equivalently, Poincaré duality with supports identifies this contribution with the top-dimensional homology of the boundary.

Together with (9), this gives

\[
c_1(M)\in\operatorname{Span}_{\mathbf C}\{[E_1],\ldots,[E_n]\}.
\]

All classes in this relation are rational. A consistent finite linear system with rational coefficients and rational right side has a rational solution. Hence the complex span can be replaced by the rational span.

Equations (2), (7), and (8) consequently imply

\[
[C_s]\in
\operatorname{Span}_{\mathbf Q}\{[E_1],\ldots,[E_n]\}
\subset N^1(T)_{\mathbf Q}.
\tag{10}
\]

This is the added numerical information supplied by the normal connection.

## Effective isotropic boundary

The smooth irreducible curve \(C_s\) is nef: it has self-intersection zero, and its intersection with every different irreducible curve is nonnegative. Every \(E_i\) lies in \(C_s^\perp\), by (4). The Hodge index theorem therefore makes the intersection matrix

\[
\mathcal I=(E_i\cdot E_j)_{i,j}
\]

negative semidefinite.

Relation (10) supplies a nonzero vector in \(\ker\mathcal I\). Decompose the boundary into connected components, or equivalently decompose this matrix into blocks using the graph of positive off-diagonal intersections. At least one connected block is singular.

A singular connected negative-semidefinite symmetric matrix whose off-diagonal entries are nonnegative has a one-dimensional kernel generated by a vector with strictly positive entries. To see this, add a sufficiently large positive scalar multiple of the identity. The resulting nonnegative irreducible matrix has a positive Perron–Frobenius eigenvector; its largest eigenvalue is the added scalar because the original largest eigenvalue is zero. Its eigenspace is one-dimensional. Since the original matrix has integral entries, its kernel generator may be chosen rational.

It follows that some connected part of the boundary supports a nonzero effective rational divisor \(Z\) with

\[
Z^2=0,\qquad Z\cdot C_s=0.
\tag{11}
\]

The equality case of the Hodge index theorem identifies their numerical rays:

\[
Z\equiv bC_s,\qquad b>0.
\tag{12}
\]

The positivity follows by intersecting with an ample divisor. After clearing denominators, take \(Z\) to be integral. Intersecting with the ruling fiber and using \(C_s\cdot\ell=1\) then gives

\[
Z\equiv mC_s,\qquad m=Z\cdot\ell\in\mathbf Z_{>0}.
\tag{13}
\]

In particular \(Z\) includes the unique horizontal boundary component; a divisor supported only on vertical components could not have positive intersection with \(\ell\). By construction its support is disjoint from \(C_s\).

## Semiampleness of the strong section

Consider

\[
Q=\mathcal O_T(Z-mC_s).
\]

It is numerically trivial by (13), hence belongs to \(\operatorname{Pic}^0(T)\). Because \(Z\) is disjoint from \(C_s\),

\[
Q|_{C_s}\simeq N_{C_s/T}^{-m}.
\]

Equation (1) makes this restriction torsion of order dividing \(r\). The restriction isomorphism (6) therefore gives \(Q^{\otimes r}\simeq\mathcal O_T\), and

\[
rZ\sim rmC_s.
\tag{14}
\]

The two effective divisors in (14) have disjoint support. Their defining sections have no common zero, so they give a morphism

\[
f_0:T\longrightarrow\mathbf P^1.
\tag{15}
\]

In particular \(C_s\) is semiample. Take the Stein factorization of (15), with connected-fiber map \(f:T\to B'\). The curve \(B'\) has genus zero. If it had positive genus, every rational ruling fiber of \(\pi\) would map to a point of \(B'\), so \(f\) would factor through \(\pi:T\to B\). But the section \(C_s\) is contained in one fiber of \(f\), while \(\pi|_{C_s}\) is an isomorphism onto \(B\); this would force \(f\) to be constant, a contradiction.

Thus

\[
f:T\longrightarrow\mathbf P^1
\tag{16}
\]

has connected fibers, and a positive multiple of \(C_s\) is a fiber. A general fiber \(F\) is smooth, and \(F\) is numerically proportional to \(C_s\). By (1) and adjunction,

\[
2g(F)-2=F^2+K_T\cdot F=0.
\]

Therefore (16) is a genus-one fibration.

## Isotriviality and regular fiber

The pencil is necessarily isotrivial. The ruling restricts to a finite map

\[
\pi|_F:F\longrightarrow B
\tag{17}
\]

on every general smooth fiber, of fixed positive degree \(d=F\cdot\ell\). By Riemann–Hurwitz it is étale. After choosing origins, it is an isogeny of elliptic curves. There are only finitely many isomorphism classes of degree-\(d\) covers of a fixed elliptic curve, as is clear from the finitely many index-\(d\) sublattices of its fundamental group. Hence the \(j\)-invariant of the smooth fibers of (16) is constant.

Every component of \(E\) is vertical for (16), because it has zero intersection with \(C_s\). Equations (3) and (8) make the conductor and the cofactor vertical as well. Every resolution-exceptional curve is disjoint from \(C_s\): the global surface is smooth along \(C\), and its distinguished lift lies in the normalization's smooth locus. Such a curve is therefore also vertical.

A general fiber consequently avoids the conductor, the resolution-exceptional locus, and the cofactor divisor. Its image in \(X\) is a smooth embedded elliptic curve contained in the regular locus of the foliation. The line bundles in (2) restrict as

\[
L|_F\simeq M|_F\simeq\mathcal O_F.
\tag{18}
\]

For \(L\) this follows already from (5). For \(M\), the boundary \(\Gamma\) is absent near \(F\), and \(K_T|_F\simeq\mathcal O_F\) because \(F\) is a smooth fiber of a genus-one fibration.

Thus its ordinary normal sequence is again

\[
0\longrightarrow\mathcal O_F
\longrightarrow N_{F/X}
\longrightarrow\mathcal O_F
\longrightarrow0.
\tag{19}
\]

The exact period-deformation mechanism in [Parabolic holonomy and transverse elliptic deformation](kupka-parabolic-period.md), together with [the cyclic cover and descent for a smooth multiple fiber](kupka-multiple-fiber-descent.md), applies once full fiber holonomy is trivial. The distinguished fiber here is supported entirely on the smooth curve \(C_s\), so its possible multiplicity is covered by that descent argument. Isotriviality supplies no nonisotrivial monodromy argument for the remaining full-holonomy input.

## Why the rational ruling is insufficient

Even in the favorable case that \(A\) itself is a smooth geometrically ruled elliptic surface, its rational ruling curves do not deform out of it. For a ruling fiber \(\ell\), adjunction gives \(N_{A/X}|_\ell\simeq\mathcal O_{\mathbf P^1}(-2)\), and

\[
0\longrightarrow\mathcal O_{\mathbf P^1}
\longrightarrow N_{\ell/X}
\longrightarrow\mathcal O_{\mathbf P^1}(-2)
\longrightarrow0
\]

splits because \(H^1(\mathbf P^1,\mathcal O(2))=0\). Hence \(h^0(N_{\ell/X})=1\). The existing ruling already supplies a smooth one-dimensional family with nonzero tangent direction, so the local Hilbert scheme is a smooth curve and all small embedded deformations remain in \(A\).

In this smooth minimal case the divisor does admit a projective type III contraction to its elliptic ruling base, by [Filipazzi–Hacon–Svaldi, *Boundedness of elliptic Calabi–Yau threefolds*, Lemma 5.1](https://ems.press/content/serial-article-files/47769). If the ambient normal bundle \(N_{\mathcal F}\) is nef and trivial on \(A\), a multiple descends through that contraction by relative basepoint freeness for \((X,\varepsilon A)\), since \(-\varepsilon A\) is relatively ample. Birational pullback preserves numerical dimension, Iitaka dimension, and nef dimension. Thus contraction alone transfers the residual nonabundance problem to the singular target; it does not solve it. This paragraph is restricted to a smooth geometrically ruled divisor and is not applied to an arbitrary nonnormal normalization image.

## Remaining issue

The zero-restriction irrational strong section has now acquired an isotrivial genus-one pencil, with all relevant boundary vertical. The new mechanism is the boundary-supported Chern class supplied by the extended normal connection, followed by the torsion detection isomorphism on \(\operatorname{Pic}^0\).

What remains is a global constraint on full holonomy along the elliptic fibers, or another mechanism forcing those fibers to cover the threefold. The compact section model in the bisection note shows why zero restricted normal class and a compact strong surface alone do not settle this. No unrestricted Hodge bound or ambient semiampleness is asserted.
