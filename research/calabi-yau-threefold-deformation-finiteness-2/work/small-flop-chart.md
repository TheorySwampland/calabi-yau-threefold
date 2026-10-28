# Cubic transport across a small flop

Date: 2026-10-28. Status: an exact wall-fold criterion, a parity obstruction and actual examples; the new deductions await independent review.

## Result

An integral linear map that fixes a small-contraction wall pointwise and identifies the two cubic forms while exchanging sides is a strong additional structure. It can exist, as the classical flop involution of a generic \((2,4)\) hypersurface shows, but is not supplied by finitely many cubic types.

For a primitive small flop, use the natural identification of free divisor lattices by strict transform and write

\[
F^+=F-T\ell^3,\qquad
\kappa^+=\kappa+2S\ell,
\qquad T,S>0,
\tag{1}
\]

where \(F(D)=D^3\), \(\kappa(D)=c_2(X)D\), and \(\ell\) is the primitive integral functional positive on the contracted curve ray. Let \(H=\ker\ell\), and let \(B\) be the symmetric trilinear polarization of \(F\).

**Wall-fold criterion.** There is an integral lattice isomorphism \(r\) fixing \(H\) pointwise, exchanging its two sides, and satisfying \(F^+\circ r=F\), if and only if there is \(e\in\Lambda\) such that

\[
\boxed{
\ell(e)=2,\qquad B(e,H,H)=0,\qquad F(e)=4T.
}
\tag{2}
\]

Then \(r(v)=v-\ell(v)e\) and \(r^2=1\). Preserving the second-Chern functional as well is equivalent to the further condition

\[
\boxed{\kappa(e)=-2S.}
\tag{3}
\]

Every such integral fold on a Calabi–Yau threefold necessarily has

\[
\boxed{T\equiv S\equiv0\pmod2.}
\tag{4}
\]

In particular, the flop of one globally primitive \((-1,-1)\)-curve cannot admit this kind of integral fold. This concerns a map fixing the actual wall pointwise; it does not exclude an unrelated isomorphism of cubic lattices or of threefolds.

The [retained 16-node example](../../calabi-yau-threefold-deformation-finiteness/work/flop-volume.md) supplies a second obstruction. Its entire smooth projective flop orbit has only two models, yet their cubics have discriminants \(0\) and \(-62208\). They admit no real linear cubic isomorphism at all. Thus even a finite actual flop orbit, with finite cubic and second-Chern types, need not carry volume-preserving linear transitions between its cubic charts.

## Source and marking

[Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, arXiv:alg-geom/9707008v4, Proposition 2.1 and equations (2.1.1)–(2.1.2)](https://arxiv.org/pdf/alg-geom/9707008v4) gives (1). If \(n_d\) counts the ordinary curves of numerical class \(d\ell\) in the local splitting calculation, then

\[
T=\sum_{d>0}n_dd^3,
\qquad
S=\sum_{d>0}n_dd,
\qquad n_d\in\mathbf Z_{\ge0}.
\tag{5}
\]

The primitive functional is used throughout, so global divisibility of an actual exceptional curve is retained in \(d\). In particular

\[
T\ge S>0,\qquad T-S\in6\mathbf Z.
\tag{6}
\]

The natural marking in (1) is the identity on divisors away from the exceptional curves. It is not a cubic isometry: the two forms differ by a nonzero cubic. Also, a non-nef strict transform has the same section-theoretic volume as the original divisor, but that volume need not equal its new intersection cube. The retained [flop-volume calculation](../../calabi-yau-threefold-deformation-finiteness/work/flop-volume.md#exact-ample-minimum) already illustrates this distinction explicitly.

The predecessor's [generic-cone argument](../../calabi-yau-threefold-deformation-finiteness/work/quotient-cone-action.md) uses the small Wilson group of elliptic ruled-divisor reflections, which preserves one fixed cubic and Chern form. Its statement expressly excludes the larger action involving flops from that fixed-cubic argument. The present question is whether actual small flops can furnish an additional compatible map between cubic charts.

## Proof of the wall-fold criterion

Suppose \(r\in\operatorname{GL}(\Lambda)\) fixes \(H\) pointwise. Since \(\ell\) is primitive, choose \(u\in\Lambda\) with \(\ell(u)=1\). The map has the form

\[
r(v)=v+\ell(v)a,
\qquad a=r(u)-u\in\Lambda.
\]

Its induced action on the rank-one quotient \(\Lambda/(\Lambda\cap H)\) is multiplication by \(1+\ell(a)\). Unimodularity makes this multiplier \(\pm1\), and exchanging sides makes it \(-1\). Set \(e=-a\). Then

\[
\ell(e)=2,
\qquad r(v)=v-\ell(v)e,
\qquad \ell(rv)=-\ell(v),
\qquad r^2=1.
\tag{7}
\]

The cubic-isometry equation is equivalent to

\[
F(rv)-F(v)=-T\ell(v)^3.
\tag{8}
\]

Write \(v=p+te\) with \(p\in H\) and \(t=\ell(v)/2\). Reflection sends this vector to \(p-te\), so

\[
F(rv)-F(v)=-6tB(e,p,p)-2t^3F(e).
\tag{9}
\]

Comparing the coefficients of \(t\) and \(t^3\) in (8)–(9) gives exactly \(B(e,H,H)=0\) and \(F(e)=4T\). Conversely those identities prove (8), and (7) is an integral involution. This establishes (2).

For the Chern functional, direct substitution gives

\[
\kappa^+(rv)-\kappa(v)
=-\ell(v)\bigl(\kappa(e)+2S\bigr).
\tag{10}
\]

Primitivity of \(\ell\) now gives (3).

The numerical criterion does not by itself show that \(r\) maps an entire actual nef chamber to the adjacent one. It maps the two local sides of the wall to one another. Full chamber transport requires compatibility with the remaining walls. The positive example below has this compatibility from its actual flop involution.

## The polar root and its geometric limitation

Condition \(B(e,H,H)=0\) is the same polar vanishing supplied by an exceptional divisor mapping to a curve. However, a fold at a small wall has \(F(e)=4T>0\), whereas the fixed-cubic divisorial reflection in [the contraction-wall theorem](contraction-cubic-induction.md) uses an exceptional class of cube zero.

There is a further distinction. Let \(h=f^*A\) be a supporting class with \(A\) ample on the small target. Since \(h\in H\),

\[
e\cdot h^2=0.
\tag{11}
\]

Every nonzero effective divisor \(E\) on \(X\) has \(E\cdot h^2>0\). Indeed, smallness leaves a nonzero effective Weil divisor \(f_*E\) on the target, and its degree against the ample square \(A^2\) is positive. Consequently neither \(e\) nor \(-e\) is represented by a nonzero effective divisor. A small-flop folding root, when it exists, is a noneffective integral divisor class; it cannot be recovered as an exceptional prime on the source.

Suppose in addition that \(h\) lies in the nondegenerate Hodge-index domain, so that \(B_h\) has signature \((1,\rho-1)\). Then

\[
B_h(e,H)=0.
\tag{12}
\]

The vector \(h\in H\) is positive for \(B_h\), so \(e\) is negative for that form. It is uniquely determined by the wall and \(B_h\):

\[
e=
\frac{2B_h^{-1}\ell}{\ell(B_h^{-1}\ell)}.
\tag{13}
\]

Here \(B_h^{-1}\ell\) denotes the vector dual to the covector \(\ell\). The polar form \(B_e\) has rank exactly two. Its restriction to the codimension-one space \(H\) vanishes, giving rank at most two. Rank one would make it a scalar multiple of \(\ell^2\), which would put \(e\) in the radical of \(B_h\), contrary to nondegeneracy. Thus the candidate is tightly constrained even before integrality and its required cube are tested.

In rank two this test is explicit. Choose an integral basis \((u,h)\) with \(\ell(u)=1\), \(\ell(h)=0\), and write

\[
F(xu+yh)=ax^3+3bx^2y+3cxy^2+dy^3,
\qquad d=h^3>0.
\]

The only possible root is

\[
e=2u-\frac{2c}{d}h.
\tag{14}
\]

Hence an integral fold requires \(d\mid2c\), and its flop weight must satisfy

\[
\boxed{
T=2a-\frac{6bc}{d}+\frac{4c^3}{d^2}.
}
\tag{15}
\]

These conditions are necessary and sufficient for the cubic fold in rank two. Chern preservation still requires (3). They are equalities for the actual flop weight, not estimates supplied by boundedness of cubic types.

## Parity obstruction

For integral classes \(u,v\), Riemann–Roch on a strict CY threefold gives

\[
\chi(u+v)-\chi(u)-\chi(v)
=\frac{B(u,u,v)+B(u,v,v)}2\in\mathbf Z.
\tag{16}
\]

It follows that

\[
F(u+v)-F(u)-F(v)
=3\bigl(B(u,u,v)+B(u,v,v)\bigr)
\equiv0\pmod2.
\tag{17}
\]

Thus \(F\bmod2\) is additive on the integral lattice. If a fold exists, \(F(e)=4T\) is even, and (7), (17) imply

\[
F(rv)-F(v)\equiv0\pmod2
\qquad\text{for every }v\in\Lambda.
\]

Choose \(v\) with \(\ell(v)=1\) in (8). This gives \(T\) even. Equation (6) then gives \(S\) even, proving (4). The argument does not require that the fold preserve \(\kappa\).

If (3) does hold, the root has the additional numerical restrictions

\[
F(e)\in8\mathbf Z_{>0},
\qquad
\kappa(e)=-2S<0,
\qquad
F(e)+2\kappa(e)=4(T-S)\in24\mathbf Z_{\ge0}.
\tag{18}
\]

These restrictions do not bound \(T\) or the root height.

The odd-weight case occurs in actual compact geometry. The [retained Schoen construction](conifold-source-selector.md#an-actual-degree-escape-example) has projectively contractible individual ordinary curves with a global divisor of degree \(-1\). Their homology classes are therefore primitive, and their single-curve flops have \(T=S=1\). None admits an integral map of the kind in (2). No new Schoen construction or claim about its full birational orbit is made here.

## An actual positive fold

Consider a generic hypersurface

\[
X=\{a(y)s_0^2+b(y)s_0s_1+c(y)s_1^2=0\}
\subset\mathbf P^1\times\mathbf P^3,
\tag{19}
\]

where \(a,b,c\) are quartics. Adjunction and Lefschetz give a strict CY threefold of Picard rank two. Write \(h,H\) for the two hyperplane classes. The projection to \(\mathbf P^3\) factors through a small resolution of the double cover with branch equation \(b^2-4ac=0\). The three coefficients vanish transversely at \(4^3=64\) points; these give 64 ordinary exceptional curves, all of degree one against \(h\) and zero against \(H\).

The root-exchange birational involution is the flop followed by an isomorphism of its endpoint with \(X\). Its divisor action is

\[
r(h)=-h+4H,\qquad r(H)=H.
\tag{20}
\]

This construction and action are [Brodie–Constantin–Lukas–Ruehle, *Flops for Complete Intersection Calabi–Yau Threefolds*, arXiv:2112.12106v2, Theorem 5.6 and Example 5.7](https://arxiv.org/pdf/2112.12106v2). It gives an actual complex isomorphism after the flop, not merely an identification of deformation types.

For completeness, ambient intersection theory gives

\[
F(xh+yH)=12xy^2+2y^3,
\qquad
\kappa(xh+yH)=24x+44y.
\tag{21}
\]

Indeed \(h^2=0\), \(hH^2=4\), \(H^3=2\), and \(c_2(X)=8hH+6H^2\). Here

\[
\ell(xh+yH)=x,\qquad T=S=64,
\qquad e=2h-4H.
\]

Direct substitution gives

\[
\ell(e)=2,\quad B(e,H,H)=0,\quad
F(e)=256=4T,\quad \kappa(e)=-128=-2S.
\tag{22}
\]

The natural adjacent forms are

\[
F^+=F-64x^3,\qquad \kappa^+=\kappa+128x,
\]

and (20) satisfies \(F^+\circ r=F\), \(\kappa^+\circ r=\kappa\). It exchanges the nef chambers

\[
\operatorname{Cone}(h,H)
\quad\text{and}\quad
\operatorname{Cone}(H,4H-h).
\]

Thus (2)–(3) are realizable in actual rank-two geometry. The class \(e\) is noneffective, in agreement with (11); an exceptional divisor is not the origin of this reflection.

## A finite actual orbit without cubic-isometry transitions

Retain the complete-intersection construction and the full two-model orbit proved in [the predecessor's flop-volume note](../../calabi-yau-threefold-deformation-finiteness/work/flop-volume.md). Its source has configuration

\[
X\subset\mathbf P^1\times\mathbf P^4,
\qquad \text{bidegrees }(1,1),(1,4),
\]

and the flop exchanges the two projective small resolutions of a 16-node determinantal quintic. In the natural integral divisor basis the retained cubics are

\[
F(x,y)=12xy^2+5y^3,
\qquad
F^+(x,y)=-16x^3+12xy^2+5y^3.
\tag{23}
\]

For a binary cubic \(ax^3+bx^2y+cxy^2+dy^3\), the discriminant is

\[
\Delta=b^2c^2-4ac^3-4b^3d-27a^2d^2+18abcd.
\]

Consequently

\[
\boxed{\Delta(F)=0,\qquad \Delta(F^+)=-62208.}
\tag{24}
\]

A real invertible linear change multiplies the discriminant by a nonzero sixth power. It cannot change its vanishing. Thus no real linear map identifies these cubics, irrespective of whether it fixes the wall. Adding the second-Chern functional cannot remove that obstruction.

The root test detects the same failure locally. Here \(\ell=x\), \(T=16\), and (14) gives the only real candidate

\[
e=2h-\frac85H,
\qquad F(e)=\frac{1024}{25}\ne64=4T.
\tag{25}
\]

It is not integral and it also fails the required cubic equality. The flop weight is even, so parity is necessary but insufficient.

The construction, its two-model orbit and its volume minima are retained results, not contributions of this note. Their new use here is precise: a finite list of actual cubic and Chern types, even over the entire smooth flop orbit, does not imply volume-preserving linear wall transitions. The example does not contradict boundedness; its entire orbit is explicitly bounded.

## The chart compatibility still needed

When a fold does exist, it preserves the averaged cubic

\[
G=F-\frac T2\ell^3,
\qquad G\circ r=G,
\qquad G(e)=0.
\tag{26}
\]

By (4), this average is integral for an actual integral CY fold. It recovers a zero-cube reflection identity for a polynomial depending on the chosen wall; it does not replace the source cubic by one common polynomial for all walls.

On the union of the two adjacent nef chambers, the section-theoretic volume is the piecewise cubic

\[
\mathcal V(v)=G(v)+\frac T2|\ell(v)|^3.
\tag{27}
\]

Thus the fold preserves this local piecewise volume. It still does not preserve the original polynomial \(F\): equation (8) has a nonzero defect. Therefore it cannot simply be added to the fixed-cubic reflection group in [the contraction-wall theorem](contraction-cubic-induction.md). One must retain a compatible system of cubic charts and actual chamber transitions.

There are two distinct finiteness hypotheses. Finitely many cubic isomorphism types allow a fresh integral change of basis at each model. They do not control the natural transition marking or imply (2). By contrast, finitely many literal cubic polynomials \(F_i\) in one compatible lattice marking give only finitely many candidate small-wall hyperplanes: each actual adjacent pair satisfies

\[
F_i-F_j=T\ell^3,
\]

and its nonzero difference determines \(\ker\ell\). This latter condition can support a chamber argument without a fold, but is strictly stronger than finite cubic types. The two-model example shows why cubic-isometry transitions cannot serve as an automatic replacement for compatibility of markings.

No assertion is made that every small flop satisfies (2), that a local fold transports every other wall, or that finite cubic types provide a uniform polarization through arbitrary flop length. The exact root test, the parity obstruction and the two actual examples isolate these missing steps without assuming the cone conjecture.

The root-cube substitution, the positive fold identity and the homogeneous binary discriminants were checked by exact symbolic arithmetic using `uv` and SymPy. These checks concern the new numerical interface; the retained geometric constructions were not independently re-audited.
