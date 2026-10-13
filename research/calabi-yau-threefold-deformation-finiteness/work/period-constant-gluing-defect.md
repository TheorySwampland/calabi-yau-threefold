# A forced Hodge-plane swap at the constant-side node

Date: 2026-10-14. Status: an exact obstruction to continuous Hodge-flag gluing of the [zero-outer component pattern](period-constant-zero-outer.md), valid for every root normalization that contracts its unipotent node. The corresponding flat local systems do glue before specialization, with an explicitly escaping integral lattice. No theorem promoting component convergence and vanishing neck energy to the required flag continuity is proved here; consequently this does not exclude an actual degenerating VHS.

Continuation, 2026-10-14: the subsequent [finite-annulus estimate](period-rank-one-collar.md) gives exponential decay of the outer arrow for rank-one unipotent monodromy. Its [application to this tree](period-constant-zero-outer-exclusion.md) now excludes an actual VHS degeneration, using polynomial Hodge-norm comparison and the surviving triple-leaf node. The conditional argument and the exact prelimit flat gluing below retain their stated scope; the later proof supplies the missing analytic input without assuming bounded transitions.

## Plane calculation

Keep the integral vectors

\[
w=e_2+3f_1,\quad d=f_2,\quad r=f_1,\quad
c=e_1+3f_2,\quad s=-3e_1+e_2,
\]

and write

\[
F=\langle w,d\rangle,\qquad F^\perp=\langle r,c\rangle,
\qquad E=\langle r,s\rangle.
\tag{1}
\]

The pair leaf has nonconstant middle plane \(F\) and constant outer plane \(F^\perp\). The triple leaf has nonconstant middle plane \(E\) and constant outer plane \(E^\perp\). Directly,

\[
E^\perp=\langle a,b\rangle,
\qquad a=e_2=w-3r,\qquad b=r+3d.
\tag{2}
\]

In particular, this is the graph over \(F\) of a rank-one map:

\[
E^\perp=\{f+\ell(f)r:f\in F\},
\qquad \ell(w)=-3,\qquad \ell(d)=\tfrac13.
\tag{3}
\]

For the root normalizer \(G_\epsilon\) that fixes \(F\) and sends \(r\mapsto\epsilon r\), \(c\mapsto\epsilon^{-1}c\),

\[
G_\epsilon E^\perp
=\{f+\epsilon\ell(f)r:f\in F\}
\longrightarrow F,
\qquad
G_\epsilon E\longrightarrow F^\perp.
\tag{4}
\]

Thus the triple leaf's entire outer plane approaches the root's middle plane. This conclusion is uniform over the choice of complex line inside the leaf outer plane: even an escaping sequence of constant polarized outer Hodge structures on \(E^\perp\) cannot avoid it. Every accumulation point of \(G_\epsilon L_\epsilon\), for arbitrary complex lines \(L_\epsilon\subset E^\perp_\mathbf C\), lies in \(\mathbf P(F_\mathbf C)\).

For example, the Plücker vector has the exact expression

\[
(G_\epsilon a)\wedge(G_\epsilon b)
=3w\wedge d+\epsilon w\wedge r-9\epsilon r\wedge d.
\tag{5}
\]

The finite limiting plane is nondegenerate; this is not a collapse to an isotropic line.

## Independence of normalization

Put \(A=WD\) and \(R=I+rr^tJ\). Suppose \(g_j\in\operatorname{Sp}_4(\mathbf R)\) satisfy

\[
g_jAg_j^{-1}\longrightarrow A_0,
\qquad g_jRg_j^{-1}\longrightarrow I.
\tag{6}
\]

After a bounded change of the root frame converging to a fixed symplectic isomorphism, one may assume \(g_jAg_j^{-1}=A\). Here is an elementary justification. The matrices in the first limit satisfy \(A_j^6=I\), and the polynomial \(x^6-1\) has distinct roots, so their limit is semisimple. The spectral projector

\[
P_F(A_j)=2I-A_j-A_j^{-1}
\tag{7}
\]

converges to the rank-two nondegenerate projector for the nonreal eigenplane. The complementary plane is the one-eigenspace. Choose symplectic bases continuously on these two planes and align the order-six action on the first. This gives the asserted bounded changes of frame. The signed real conjugacy class of the nonreal eigenplane cannot change in this process: its symplectic pairing is nondegenerate at the limit.

In this frame \(g_j\) preserves \(F\oplus F^\perp\). Its restriction \(P_j\) to \(F\) centralizes the elliptic matrix

\[
A|_F=\begin{pmatrix}0&1\\-1&1\end{pmatrix}.
\]

That centralizer in \(\operatorname{Sp}(F)\simeq\operatorname{SL}_2(\mathbf R)\) is a compact circle, so \(P_j\) and \(P_j^{-1}\) stay bounded. On the other hand,

\[
g_jRg_j^{-1}-I=(g_jr)(g_jr)^tJ,
\qquad
\|g_jRg_j^{-1}-I\|_{\mathrm F}=\|g_jr\|^2,
\tag{8}
\]

where \(J\) is the standard orthogonal symplectic matrix and \(\|\cdot\|_{\mathrm F}\) is the Frobenius norm. Hence \(h_j=g_jr\to0\). Applying (3),

\[
g_jE^\perp
=\{u+h_j\ell(P_j^{-1}u):u\in F\}
\longrightarrow F.
\tag{9}
\]

Its symplectic complement tends to \(F^\perp\). The plane error is at most a fixed constant times \(\|g_jRg_j^{-1}-I\|_{\mathrm F}^{1/2}\). Thus the plane swap in (4) is forced by contraction of \(R\), independently of the chosen collapsing root normalization.

## Conditional flag obstruction

The root limit is \((A,I,A^{-1})\). In the zero-outer pattern, compatibility at the finite \(A\)-edge places \(F\) in the middle Hodge positions, because the pair leaf's nonconstant elliptic summand is \(F\). Consequently the root's polarized top Hodge line lies in \(F^\perp_\mathbf C\).

At the other edge the triple leaf's zero-outer condition places its top line in \(E^\perp_\mathbf C\). Equation (9) says that, in any root frame satisfying (6), every limiting transported leaf top line lies in \(F_\mathbf C\). Since \(F\cap F^\perp=0\), the root and leaf top lines cannot match continuously. This remains true when the leaf constant outer Hodge structure varies with the sequence.

Equivalently, choosing the other finite root Hodge assignment could accommodate the transported triple-leaf outer plane, but would break the matching at the finite edge. The two edge requirements cannot hold simultaneously. This is stronger than merely observing that the independently normalized node matrices have different ranks: even after replacing both node matrices by their semisimplifications, the actual normalizing transformations do not preserve the desired Hodge positions.

This proves the following precise conditional exclusion: the component pattern cannot arise from a degeneration that supplies a common limiting Hodge flag at the unipotent edge after transporting the triple-leaf flat outer plane into the normalized root frame. A bounded invertible transition extending to the special fiber would supply such compatibility. So would any stronger gluing theorem that explicitly identifies these limiting top lines.

The current [component compactness argument](period-component-energy.md) permits independent normalizations. The [vanishing collar-energy estimate](period-no-neck-energy.md) does not assert the displayed cross-node flag identification. In particular, it is not valid to infer continuity in a fixed compact dual just from vanishing Hodge energy while the symplectic frames escape. The conditional exclusion therefore leaves a real analytic gap.

## Integral lattice escape

The ordered basis \((w,d,r,c)\) is unimodular. Let \(L\) be its integral span and take \(\epsilon=1/m\), for an integer \(m\ge1\). The actual transported lattice in the normalized root coordinates is

\[
L_m=G_{1/m}L
=\mathbf Zw+\mathbf Zd+\mathbf Z(r/m)+\mathbf Z(mc).
\tag{10}
\]

It is self-dual for the same symplectic form. The root and pair matrices preserve it. The lattice intersection and indices are

\[
L\cap L_m=\mathbf Zw+\mathbf Zd+\mathbf Zr+\mathbf Z(mc),
\qquad
[L:L\cap L_m]=[L_m:L\cap L_m]=m.
\tag{11}
\]

The shortest nonzero lattice length is at most \(\|r\|/m\), while

\[
\|G_{1/m}RG_{1/m}^{-1}-I\|_{\mathrm F}
=m^{-2}\|r\|^2.
\tag{12}
\]

Thus the explicit rank loss has a quantified lattice cost. It cannot occur through integral symplectic changes of basis in one fixed lattice: a sequence of nonzero integral matrices cannot converge to zero. Nor can it occur while the transported lattices stay in a compact set of full lattices. In contrast, the finite factor \(A\) remains exactly constant throughout (10), so its finite order and matching finite Hodge characters do not prevent this escape.

There is also a small integral shadow of the plane swap. The primitive lattice \(E^\perp\cap L\) has basis \((a,b)\) and polarization pairing three. Its limiting projection to \(F\) is

\[
\mathbf Zw+3\mathbf Zd\subset F\cap L,
\tag{13}
\]

of index three. It is not preserved by \(A\), since \(Aw=-d\). This observation does not by itself exclude a singular lattice modification or passage to a saturated lattice.

## Flat gluing still exists

The arithmetic escape does not obstruct gluing the flat local systems before the limit. For every \(\epsilon>0\), use the root tuple

\[
(A,G_\epsilon R^{-1}G_\epsilon^{-1},
  G_\epsilon QG_\epsilon^{-1}),
\]

the pair-leaf tuple \((W,D,A^{-1})\), and the unchanged triple-leaf tuple \((S,U,V,R)\). The finite-edge transition is the identity. The unipotent-edge transition from the triple-leaf frame to the root frame is \(G_\epsilon\), and satisfies exactly

\[
(G_\epsilon R^{-1}G_\epsilon^{-1})G_\epsilon
=G_\epsilon R^{-1}.
\tag{14}
\]

Transporting the original integral lattice by the same frame changes makes both edge transitions lattice isomorphisms. This is simply a presentation of the original constant six-puncture flat local system; it also remains a valid flat restriction of the original ten-puncture representation. The transition fails to have a bounded invertible limit precisely as (10) describes.

Over \(\mathbf Q((t))\), the transition has elementary exponents \((0,0,1,-1)\) in the basis \((w,d,r,c)\). In the fixed root lattice \(\mathbf Q[[t]]^4\), the node matrix \(I+t^2N_r\) reduces to the identity. In the actual transported lattice with basis \((w,d,tr,t^{-1}c)\), the same operator has the original nontrivial transvection matrix and retains its rank after reduction. These are different lattices, and exchanging them is exactly the singular modification hidden by semisimplification.

Hence a purely flat or integral construction does not resolve the problem. The newly isolated missing requirement is a theorem about horizontal Hodge flags across this specific escaping unipotent transition. Proving that actual VHS limits satisfy the flag compatibility above would exclude the zero-outer tree; constructing a horizontal plumbing that avoids it would show how the component pattern can survive.

The [exact calculation](period-constant-gluing-defect.py) checks the graph formula, the symplectic complement and Plücker limit, the spectral projector and finite-edge action, the lattice intersection for arbitrary integer \(m\), and the two different integral reductions of the node matrix. Run with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-constant-gluing-defect.py
```
