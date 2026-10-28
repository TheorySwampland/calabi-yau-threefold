# The vertical module lost by residual saturation

Date: 2026-10-28. Status: a new algebraic reduction and comparison construction, awaiting independent review. The actual transport scope is that of [source-reducible-transport.md](source-reducible-transport.md), [source-reducible-conormal.md](source-reducible-conormal.md), and [source-nonreduced-branch-jet.md](source-nonreduced-branch-jet.md). No frozen note is changed.

## Result and limitation

For a fixed node branch in the nonflat source locus, the generic divisorial support can specialize to a proper sub-divisor \(B\le S\). Put \(D=S-B\). The unresolved case includes a fixed parameter curve \(R\subset D\), outside the old residual curve, which becomes a component of the transported residual curve. The full transported residual and its flat Hilbert limit \(Z\) are bounded by the retained actual theorems.

This note isolates what taking that flat limit forgets. Even if the generic residual curve and its entire flat limit are the same fixed lci curve \(Z\), the unsaturated residual ideal can contain an unbounded vertical surface module. For a Cartier surface \(D\) containing \(Z\) as a Cartier curve and an integer \(e\ge1\), the elementary family

\[
\mathscr I=I_D+t^eI_Z\subset\mathcal O_Y[t]
\tag{S1}
\]

satisfies

\[
\boxed{\mathscr I:t^\infty=I_Z[t],\qquad
I_Z[t]/\mathscr I\simeq
\mathcal O_D(-Z)\otimes_\mathbf C\mathbf C[t]/(t^e).}
\tag{S2}
\]

Thus the generic residual and the flat limit do not retain the chosen line \(\mathcal O_R(-D)\). A primitive conormal column is also insufficient: such columns can have arbitrarily negative degree inside a fixed trivial rank-two conormal bundle.

A fixed smooth **quasiprojective** threefold with trivial canonical bundle and a fixed proper ribbon realizes this algebra below. Its normal omitted surfaces \(D_n\) have

\[
\mathcal O_R(-D_n)\simeq\mathcal O_{\mathbf P^1}(-n),
\tag{S3}
\]

while the whole generic residual curve, the whole flat limit, and the tangent candidate \(A=Z\) are fixed. This is comparison data only. The ambient is not projective, and no actual proper nodal ideal-kernel equivalence or actual unbounded source invariant is constructed.

The exact local one-nonflat-branch/one-ordinary-branch nodal model is recorded separately in [source-residual-specialization-node.md](source-residual-specialization-node.md). Its role is compatible with the algebra here; neither comparison is a global counterexample.

## The saturation identity

Assume \(Z\subset D\subset Y\), with \(D\) effective Cartier, \(Z\) lci of codimension two in the smooth \(Y\), and \(Z\) Cartier on \(D\). Locally choose a primitive complete-intersection presentation

\[
I_Z=(h,k),\qquad I_D=(h).
\tag{S4}
\]

Then (S1) is the complete-intersection ideal \((h,t^ek)\). Its generic fiber is the fixed lci curve \(Z\), whereas its raw special fiber is the whole surface \(D\). Because

\[
\mathscr I\subset I_Z[t],\qquad t^eI_Z[t]\subset\mathscr I,
\]

and \(\mathcal O_Z[t]\) is flat over \(\mathbf C[t]\), its saturation is exactly \(I_Z[t]\). This proves the first identity in (S2).

For the second, quotient the inclusion by \(I_D[t]\). Since \(Z\) is Cartier on \(D\),

\[
I_Z/I_D\simeq I_{Z/D}\simeq\mathcal O_D(-Z).
\tag{S5}
\]

The image of \(\mathscr I\) is precisely \(t^e(I_Z/I_D)[t]\), proving (S2). Thus even a bound on the exponent \(e\) would not bound the lost vertical module's Hilbert polynomial or the support surface. The construction already permits \(e=1\).

This is an exact presentation of an unsaturated complete-intersection residual family, not a statement about arbitrary subcurves of a nonreduced curve. The fixed curve \(Z\) is used in its entirety.

## A fixed smooth ambient and a fixed proper ribbon

Let \(P=\mathbf P^1\), choose two quartic sections

\[
p,q\in H^0(P,\mathcal O_P(4))
\]

with no common zero, and set

\[
V=\operatorname{Tot}\bigl(\mathcal O_P(2)\oplus\mathcal O_P\oplus\mathcal O_P\bigr).
\tag{S6}
\]

Write \(w\) for the tautological fiber coordinate valued in \(\mathcal O_P(2)\), and \(u,v\) for the two global scalar fiber coordinates. Define the threefold

\[
Y=\{w^2+pu+qv=0\}\subset V.
\tag{S7}
\]

It is smooth: at each base point, at least one of the derivatives with respect to \(u,v\) is nonzero. The total-space canonical formula gives

\[
\omega_V\simeq\pi^*\mathcal O_P(-4).
\]

The equation in (S7) is a section of \(\pi^*\mathcal O_P(4)\), so adjunction gives \(\omega_Y\simeq\mathcal O_Y\).

The two global functions \(u,v\) form a regular sequence on \(Y\). Their common zero scheme

\[
Z=(u,v)\subset Y
\tag{S8}
\]

is the proper ribbon \(w^2=0\) on the zero section

\[
R=Z_{\mathrm{red}}\simeq P.
\]

It has nilpotent conormal line \(\mathcal O_P(-2)\). In particular, \(\chi(\mathcal O_Z)=0\), and complete-intersection adjunction gives

\[
\omega_Z\simeq\mathcal O_Z,
\qquad N_{Z/Y}^{\vee}\simeq\mathcal O_Z^{\oplus2}.
\tag{S9}
\]

The ambient \(Y\), the proper embedded curve \(Z\), its reduced support \(R\), and its conormal bundle are all fixed. Any one chosen ample polarization on this quasiprojective ambient restricts to fixed degrees on these proper curves.

## The normal surface and its primitive unbounded line

For any integer \(n\ge1\), choose sections

\[
a,b\in H^0(P,\mathcal O_P(n))
\]

with no common zero. Define

\[
h_n=au+bv,\qquad D_n=(h_n)\subset Y.
\tag{S10}
\]

It is an effective Cartier divisor with line \(\pi^*\mathcal O_P(n)\). It contains the fixed \(Z\). The coefficient pair \((a,b)\) is everywhere primitive, so \(Z\) is Cartier on \(D_n\).

The pair can be chosen so that

\[
r=aq-bp\in H^0(P,\mathcal O_P(n+4))
\tag{S11}
\]

has only simple zeros. Indeed, the linear system generated by \(qH^0(\mathcal O_P(n))\) and \(pH^0(\mathcal O_P(n))\) is basepoint-free, and having simple zeros and having \((a,b)\) basepoint-free are simultaneous nonempty open conditions.

Locally where \(a\) is a unit, eliminate \(u\). After an invertible rescaling, \(D_n\) has the equation

\[
w^2+r\ell=0.
\tag{S12}
\]

Where \(r\ne0\), this surface is smooth. At a simple zero of \(r\), its only singularity is \(w=\ell=r=0\), an ordinary \(A_1\) surface singularity. Thus \(D_n\) is integral and normal, with \(n+4\) such singular points along \(R\). The Cartier divisor \(Z\) on \(D_n\) has full cycle \(2R\).

On \(R\), the conormal sequence for \(Z\subset D_n\subset Y\) begins

\[
0\longrightarrow\mathcal O_R(-n)
\xrightarrow{(a,b)}\mathcal O_R^{\oplus2}
\longrightarrow\mathcal O_R(n)\longrightarrow0.
\tag{S13}
\]

The first column is primitive at every point. Nevertheless its degree tends to minus infinity. Since \(\omega_Z\) is trivial and \(K_Y=0\), adjunction also gives

\[
\mathcal O_R(Z)\simeq\mathcal O_R(-D_n)
\simeq\mathcal O_R(-n).
\tag{S14}
\]

Thus, for the fixed Cartier tangent candidate \(A=Z\),

\[
AR=-n,\qquad D_nR=n.
\tag{S15}
\]

The line \(\mathcal O_{D_n}(D_n+Z)\) is in fact trivial near the proper ribbon, so the zero-charge canonical comparison along \(R\) is retained. Normality, bounded multiplicity two, a fixed ribbon, and a fixed trivial ambient conormal have not selected a bounded support line.

Each singular point has Cartier index two for the reduced \(R\), while \(2R=Z\) is Cartier. The example does not rely on unbounded Cartier index or on cancellation among several Weil classes.

## The fixed flat residual limit does not change this

Apply (S1) to \(D_n\supset Z\), with any fixed \(e\ge1\):

\[
\mathscr I_n=I_{D_n}+t^eI_Z.
\tag{S16}
\]

Every generic residual curve is exactly \(Z\), and the flat Hilbert limit is exactly \(Z\), with all its double structure. Both are independent of \(n\). The raw special residual pair is locally \((h_n,0)\), so its common divisor is the omitted surface \(D_n\), with a unit old residual coefficient. The conormal column in (S13) remains arbitrary as \(n\) varies.

One may also multiply the raw ideal by a fixed horizontal Cartier factor whose support is disjoint from \(R\). For example \(u-1\) is nonzero on \(R\). At the level of these specialized equation ideals, its generic divisorial factor is retained, whereas the special fiber acquires \(D_n\). This reproduces the retained-versus-omitted factorization near the complete curve \(R\). It is not an assertion that these equation families extend to an actual global kernel with the required regular tangent system on every full support component.

The missing information is exactly the vertical module

\[
\mathcal O_{D_n}(-Z)\otimes\mathbf C[t]/(t^e)
\tag{S17}
\]

in (S2). Saturation discards it. A bounded flat Hilbert limit and a bounded exponent do not recover its line degree.

## The lifting issue in the actual problem

The retained source transport adds substantial information absent from arbitrary equation ideals: a degree-zero dualizing line, a trivial generic source conormal after normalizing \(R\), and a second original node branch with its actual ordinary Hilbert image. The construction above even keeps the generic residual conormal trivial, by (S9), but it supplies no global source evaluation map or proper original curve family.

Consequently, a valid closure must use more than the following three data: bounded full residual limit, bounded full tangent curve, and local primitiveness of the support column. It must identify that column as a specific kernel or impose a degree constraint using the actual source derivatives or the ordinary branch. At present this note provides no such identification.

The separate [nodal specialization comparison](source-residual-specialization-node.md) shows how the one-nonflat/one-ordinary branch configuration can retain a high residual saturation order locally. The two comparisons isolate different lost data: the exponent in a raw residual ideal, and the degree of its vertical support line. Neither is a projective actual-kernel counterexample, nor evidence for an actual unbounded family of Calabi–Yau sources.

Only full fixed curves and their whole flat limits were used here. No boundedness statement for arbitrary nonreduced subcurves is invoked. The unresolved global lifting step remains part of the reducible full-support problem; unrestricted exact smooth-projective Calabi–Yau deformation finiteness is not decided.
