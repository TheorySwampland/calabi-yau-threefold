# Toric prism ordinary-triple candidate

## Status

Update, 2026-10-16: the specific fan and global smoothness gaps recorded below are completed in [the transition proof](toric-prism-ordinary-triple-transition.md), with an exact [coherent fan certificate](toric-prism-coherent-fan.md). That construction remains pending separate independent review. The rest of this note preserves the original twenty-fifth-batch candidate and its then-open qualifications.

This is a concrete candidate for a compact projective Calabi–Yau transition with exactly one singularity analytically equivalent to

\[
uv=zt(z+t),
\]

two globally independent exceptional curves, and Hodge change \((95,3)\to(93,4)\). The polytope and Hodge computations below were executed exactly in Sage. The coherent fan construction and global smoothness argument are recorded as a proof outline, not as an independently checked compact example. The exploration was paused before an explicit complete fan and all special-member charts were written out. In particular, the proposed example must not yet be promoted to an established counterexample to any stronger monotonicity statement.

The completed local facts \(n=2\), \(\mu=4\), the Friedman nodal smoothing criterion, and the transition formula are inputs. No existing obstruction for the earlier fiber-product or factorized-double-cover classes is being revisited.

## Polytope

Use coordinates \((a,b,c,h)\) on \(N=\mathbf Z^4\). Let \(\Delta\) be defined by

\[
h\leq1,\quad-h\leq1,\quad h-a\leq1,\quad a\leq1,
\qquad h-b\leq1,\quad h-c\leq1,\quad b+c\leq1.
\]

Its twelve vertices are the following two sets:

\[
\begin{aligned}
h=1 &: \quad a\in\{0,1\},\quad (b,c)\in\{(0,0),(1,0),(0,1)\},\\
h=-1 &: \quad a\in\{-2,1\},\quad (b,c)\in\{(-2,-2),(-2,3),(3,-2)\}.
\end{aligned}
\]

All facet inequalities are primitive integral inequalities of constant one, and the origin lies in the strict interior. Thus \(\Delta\) is reflexive. With the convention \(\langle m,v\rangle\leq1\), the vertices of its polar are

\[
\begin{gathered}
m_F=(0,0,0,1),\quad (0,0,0,-1),\quad(-1,0,0,1),\quad(1,0,0,0),\\
(0,-1,0,1),\quad(0,0,-1,1),\quad(0,1,1,0).
\end{gathered}
\]

Sage found 120 lattice points in \(\Delta\), of which 119 lie on the boundary, and exactly eight lattice points in \(\Delta^*\): its seven vertices and the origin. The facet \(F=\{h=1\}\) is the triangular prism \([0,1]\times\operatorname{conv}\{(0,0),(1,0),(0,1)\}\); its only lattice points are its six vertices. The retained [polytope enumeration](prism-ordinary-triple-polytope.sage) prints the vertices, lattice points, facets, and face vectors. It does not independently verify the Hodge correction terms, complete fan, or special-member smoothness.

## Local chart

Take the fan consisting of cones over faces of \(\Delta\). The chart at the fixed point \(P\) corresponding to \(F\) has semigroup generators

\[
u=(1,0,0,0),\quad v=(-1,0,0,1),\quad z=(0,1,0,0),\quad t=(0,0,1,0),\quad w=(0,-1,-1,1).
\]

Their unique relation is \(u+v=z+t+w\), so the chart is \(uv=ztw\). Here the characters are \(m_F-m\), consistent with the stated polar convention.

The complete anticanonical system restricts to

\[
c_0+c_u u+c_v v+c_z z+c_t t+c_w w+c_suv+c_q(uv)^2=0.
\]

Set \(c_0=0\), keeping the other coefficients general, in particular \(c_zc_tc_w\ne0\). Eliminate \(w\). The holomorphic Morse lemma with parameters \((z,t)\), applied to \((u,v)\), leaves a plane factorization

\[
zt\bigl(Cz+Dt+zt\,G(z,t)\bigr),\qquad CD\ne0.
\]

The three smooth branches are transverse, hence the germ is the required ordinary-triple plane suspension. For small \(c_0\ne0\), the three singular axes of \(uv=ztw\) meet the hypersurface at one point each, and these are ordinary nodes. Each of the three square faces of \(F\) has a dual edge of lattice length one, so these are also the global intersection numbers of the three corresponding ambient singular curves with an anticanonical member.

## Proposed projective refinement

The following construction specifies coherent subdivisions without listing their entire fans. Start from the strictly convex support function of the original projective fan, with value one on every boundary lattice ray. On those rays use the perturbation

\[
1+\delta q(a,b,c,h),\qquad
q=(a-\tfrac12)^2+(b-\tfrac12)^2+(c-\tfrac12)^2+(h-1)^2,
\]

where \(\delta>0\) is sufficiently small to preserve the original facet separation. All six prism vertices have height \(q=3/4\). Strict convexity of \(q\), via its tangent hyperplanes, exposes every boundary lattice point in the induced facetwise subdivisions. Make a still smaller generic rational perturbation only outside \(F\). This should give a fine coherent coarsening that leaves \(F\) and its three square faces intact; all other affine weight dependencies are removed. The assertion to retain for completion is that every remaining nonsimplicial cell is forced by a face of \(F\), so the unresolved positive-dimensional singular strata are precisely the three indicated toric curves.

A smaller staircase perturbation on \(F\), for example by a multiple of \(a(b+2c)\), refines it into the tetrahedra

\[
A_0A_1A_2B_0,\qquad A_1A_2B_0B_1,\qquad A_2B_0B_1B_2,
\]

where \(A_i=(0,p_i,1)\), \(B_i=(1,p_i,1)\), and \((p_0,p_1,p_2)=((0,0),(1,0),(0,1))\). These tetrahedra are unimodular. Completing the fine projective refinement gives a toric map \(V\to W\) with the same rays on both sides. Locally this is the standard small toric resolution of \(uv=ztw\). Its fiber over \(P\) is a chain of two curves: the two interior triangles of the staircase give the two components, and there is no interior edge giving an exceptional surface over \(P\).

For reference, elementary local charts can be obtained by first blowing up \((u,z)\). One chart has \(u=z\lambda\) and \(\lambda v=tw\); resolving \((\lambda,t)\) gives charts

\[
(\lambda,\eta,z,w):\quad t=\lambda\eta,\quad v=\eta w,\quad u=z\lambda,
\]

and

\[
(t,\xi,z,v):\quad\lambda=t\xi,\quad w=\xi v,\quad u=zt\xi.
\]

The other first-blowup chart has \(z=u\eta\), \(v=\eta tw\). Substituting the displayed anticanonical equation gives the local special member. For example, in the first final chart the central fiber is \(z=w=0\), \(\lambda\eta=0\); the derivatives in the \(z,w\) directions, together with the nonzero \(c_z,c_t,c_w\), show smoothness along its two affine components. This chart description was derived during the batch; a complete presentation across the compact curve charts remains to be checked.

Away from the preimage of \(P\), the subsystem \(c_0=0\) has no base point. Indeed, the only toric orbit whose dual face consists solely of \(m_F\) is \(P\). Bertini therefore handles the smooth ambient locus. A fine four-dimensional toric refinement is smooth in codimension three; the remaining isolated quotient points lie in maximal cones. Outside \(F\), the corresponding original facet vertex coefficient is nonzero, so the anticanonical member avoids those fixed points. The three deliberately unresolved ambient curves meet the special hypersurface only at \(P\). These observations are the proposed global smoothness argument; their compatibility with the coarsening is the main fan-level qualification above.

## Rank and smoothing argument

Assuming the proposed global refinement has the stated properties, let \(X_0\to Y_0\) be the restricted map. The six prism rays give toric Weil divisors whose local class group has rank \(6-4=2\). Their strict transforms on the smooth local resolution distinguish the two exceptional curve classes. Since these divisors extend globally from the toric model, both exceptional classes remain independent in \(H_2(X_0,\mathbf Q)\). Thus the global relative rank is exactly two.

For \(c_0\ne0\), the nearby map \(X_{c_0}\to Y_{c_0}\) resolves exactly three nodes. The local simultaneous \(A_2\) picture gives their classes \(\alpha,\beta,\alpha+\beta\). Their full-support relation, together with the two global separating divisors, makes the global exceptional rank two. Friedman's criterion gives an actual smoothing of \(Y_{c_0}\). The chosen ample polarization extends to this smoothing because \(H^2(Y_{c_0},\mathcal O)=0\), so it can be taken projective with the same Hilbert polynomial.

The passage to a smoothing of \(Y_0\) is a Hilbert-scheme argument. Fix one sufficiently high common polarization for the family. The Hilbert scheme for its polynomial has finitely many irreducible components. The union of those components meeting the smooth locus is closed. Every nearby nodal fiber lies in that union by its projective smoothing, hence the central fiber lies there too. A curve through its Hilbert point in such a component, with generic point in the smooth locus, supplies a projective smoothing of \(Y_0\). This argument depends on the preceding global construction and nodal class computation; it does not assert that arbitrary singular fibers inherit smoothability merely from an unspecified adjacent family.

## Numerical computation

The exact facet-interior counts for \(\Delta\) are \(2,2,12,1,0,2,1\), summing to twenty. Every facet of \(\Delta^*\) has no interior lattice point. Both codimension-two correction sums in Batyrev's formula vanish. Therefore a smooth anticanonical member of a full MPCP model has

\[
h^{1,1}=120-5-20=95,\qquad h^{2,1}=8-5=3.
\]

If the special member is smooth as proposed, it has the same Hodge numbers. The one-point transition would then have

\[
\Delta h^{1,1}=-2,\qquad
\Delta h^{2,1}=\frac{4+2}{2}-2=1,
\qquad\Delta(h^{1,1}+h^{2,1})=-1.
\]

The numbers are an executed polytope computation and a conditional consequence of the construction. They do not remove the stated global verification gap. The modular K3-root counting idea explored alongside this candidate was left incomplete and yields no additional theorem in this batch.
