# Toric boundary curve charge

Research date: 2026-10-12. This note bounds the logarithmic Hodge cohomology of a specific class of positive-charge components: blowups of smooth projective toric threefolds along disjoint smooth curves in their boundary. The bound is independent of the original toric fan. It complements the cancellation theorem in [toric-log-hodge-localization.md](toric-log-hodge-localization.md), but does not bound the remaining interface cohomology of a reducible union.

The effective Chern-cycle formula and the bounds below are deductions here. The published inputs are the toric normal-neighborhood description, the blowup Chern formula, and logarithmic Hodge degeneration.

## Result

Let \(V\) be a smooth projective toric threefold with full reduced toric boundary \(B=\sum_\alpha D_\alpha\). Choose pairwise disjoint smooth connected curves \(\Gamma_1,\ldots,\Gamma_N\) satisfying:

* Each \(\Gamma_j\) is contained in one boundary component \(D_{\alpha(j)}\), and in no other component.
* It meets the other boundary components transversely.
* It avoids the intersection of two of those other components.

Thus the curve meets the toric boundary of its containing surface at distinct smooth points. Let

\[
f:W=\operatorname{Bl}_{\coprod_j\Gamma_j}V\longrightarrow V
\]

and let \(B_W\) consist of the strict transforms of the components of \(B\). The exceptional divisors are excluded from \(B_W\). Then \(B_W\) is simple normal crossing and

\[
K_W+B_W\sim0.
\tag{1}
\]

There are disjoint smooth curves \(\Sigma_j\subset W\), with \(\Sigma_j\simeq\Gamma_j\), such that

\[
\boxed{
c_2\bigl(T_W(-\log B_W)\bigr)
=\sum_{j=1}^{N}[\Sigma_j]\quad\text{in }A^2(W).
}
\tag{2}
\]

In particular, for any very ample integral divisor \(H\), write

\[
q=c_2\bigl(T_W(-\log B_W)\bigr)\cdot H,\qquad
d_j=H\cdot\Sigma_j,\qquad
g_j=g(\Gamma_j),
\]

and let \(r_j\) be the number of points where \(\Gamma_j\) meets the other components of \(B\). Then

\[
\boxed{
q=\sum_jd_j,\quad
N\le q,\quad
g_j\le\frac{(d_j-1)(d_j-2)}2,\quad
1\le r_j\le4d_j.
}
\tag{3}
\]

When \(q>0\), this also gives

\[
\sum_jg_j\le\frac{(q-1)(q-2)}2,\qquad
\sum_jr_j\le4q.
\tag{4}
\]

The logarithmic Hodge bounds are

\[
\boxed{
\begin{aligned}
h^1\bigl(W,\Omega_W^1(\log B_W)\bigr)&\le q,\\
h^1\bigl(W,\Omega_W^2(\log B_W)\bigr)&\le\frac{q^2+5q}{2}.
\end{aligned}}
\tag{5}
\]

For \(q=0\), there are no centers and both groups in (5) vanish. For \(q>0\), the first bound improves to \(q-1\).

Thus a component of this form with \(q\le12\) has logarithmic cohomology dimensions at most \(11\) and \(102\), respectively. These are component bounds, not bounds for a Calabi–Yau smoothing.

## Normal section

Fix one center \(\Gamma\subset D\). A toric open neighborhood of an invariant divisor \(D\) is the total space of its normal line bundle. This is the open variety associated with the star of the ray defining \(D\); see [Hanlon–Hicks, *Aspects of functoriality in homological mirror symmetry for toric varieties*, §2.3, p.11](https://arxiv.org/pdf/2010.08817#page=11).

Concretely, take all cones containing that ray, together with their faces. Projecting their fan along the primitive ray gives the fan of \(D\). A lattice splitting identifies the original fan with the line-bundle fan over \(D\); the zero section is \(D\) and its normal line bundle identifies the line bundle. In particular,

\[
N_{\Gamma/V}=A\oplus L,\qquad
A=N_{\Gamma/D},\quad L=N_{D/V}|_\Gamma.
\tag{6}
\]

Use the convention that \(\mathbf P_{\mathrm{lines}}\) parametrizes one-dimensional subspaces. The exceptional divisor and its intersection with the strict transform of \(D\) are

\[
E=\mathbf P_{\mathrm{lines}}(A\oplus L),\qquad
D'\cap E=\mathbf P_{\mathrm{lines}}(A).
\]

The complementary section

\[
\Sigma=\mathbf P_{\mathrm{lines}}(L)\subset E
\tag{7}
\]

is isomorphic to \(\Gamma\) and disjoint from \(D'\). It meets the other strict boundary components exactly over the \(r\) punctures of \(\Gamma\). In particular,

\[
B_W\cdot\Sigma=r.
\tag{8}
\]

The splitting is specific to the invariant toric containing divisor. It is not assumed for an arbitrary curve on an arbitrary log Calabi–Yau threefold.

## Chern calculation

For a smooth pair with reduced simple normal crossing boundary and \(c_1(V)=B\), the residue sequence gives

\[
c_2\bigl(T_V(-\log B)\bigr)
=c_2(V)-\sum_{\alpha<\beta}D_\alpha D_\beta.
\tag{9}
\]

This class vanishes for a toric variety with its full boundary, since its logarithmic tangent bundle is trivial.

For a blowup along a smooth codimension-two center, the ordinary formula is

\[
c_2(W)=f^*c_2(V)+f^*[\Gamma]-f^*c_1(V)\,E.
\tag{10}
\]

This is the codimension-two specialization of [Aluffi, *Chern classes of blow-ups*, §1.1](https://arxiv.org/pdf/0809.2425#page=1); his projective-bundle convention is the lines convention. Equivalently it is Fulton's *Intersection Theory*, Example 15.4.3.

Only \(D\) contains the center, so \(D'=f^*D-E\) and every other boundary divisor has strict transform \(f^*D_\beta\). Consequently the change in the pairwise-boundary sum in (9) is

\[
-E\,f^*(B-D).
\]

Using (10), and the vanishing of the original logarithmic Chern class, gives

\[
c_2\bigl(T_W(-\log B_W)\bigr)
=f^*[\Gamma]-E f^*D.
\tag{11}
\]

Let \(j:E\hookrightarrow W\), let \(p:E\to\Gamma\), and put \(\xi=c_1\mathcal O_E(1)\). The excess-intersection formula gives

\[
f^*[\Gamma]=j_*\bigl(\xi+p^*c_1(A\oplus L)\bigr),
\qquad
E f^*D=j_*p^*c_1(L).
\]

Therefore

\[
c_2\bigl(T_W(-\log B_W)\bigr)
=j_*\bigl(\xi+p^*c_1(A)\bigr).
\tag{12}
\]

The projection \(\mathcal O_E(-1)\to p^*A\) vanishes precisely on \(\mathbf P_{\mathrm{lines}}(L)\), so the divisor class inside the parentheses is \([\Sigma]\). This proves (2) for one center. The centers and their exceptional divisors are disjoint, so the calculation adds over all centers.

## Degree budget

Since \(H\) is very ample and every \(\Sigma_j\) is an actual smooth connected curve, \(d_j\) is a positive integer. This proves \(q=\sum_jd_j\) and \(N\le q\).

An embedded smooth curve of degree \(d\) has genus at most \((d-1)(d-2)/2\): if its span has dimension at least two, a general projection to the plane is birational onto a degree-\(d\) plane curve; the span-one case is a line. This proves the genus bound in (3). For positive integers \(a,b\),

\[
\frac{(a+b-1)(a+b-2)}2
-\frac{(a-1)(a-2)}2
-\frac{(b-1)(b-2)}2=ab-1\ge0,
\]

which gives the total-genus bound in (4).

The embedding by \(H\) exhibits \(K_W+4H\) as a quotient of \(\Omega^3_{\mathbf P^M}(4)|_W\). The latter is globally generated, so \(K_W+4H\) is nef. By (1) and (8),

\[
0\le(K_W+4H)\cdot\Sigma_j=4d_j-r_j.
\tag{13}
\]

Finally \(r_j>0\): otherwise the complete positive-dimensional curve \(\Gamma_j\) would lie in the affine torus \(D_{\alpha(j)}\setminus\bigcup_{\beta\ne\alpha(j)}D_\beta\). This completes (3)–(4).

## Logarithmic cohomology

Write \(E_{\mathrm{exc}}=\coprod_jE_j\), and set

\[
U=W\setminus B_W,\qquad
Z_j=E_j\setminus B_W,\qquad
T=U\setminus\coprod_jZ_j.
\]

Then \(T\simeq(\mathbf C^*)^3\). By (6)–(7), \(Z_j\) is the total space of a line bundle over

\[
\Gamma_j^\circ=\Gamma_j\setminus
\left(\Gamma_j\cap\bigcup_{\beta\ne\alpha(j)}D_\beta\right).
\]

Its cohomology therefore agrees, as a mixed Hodge structure, with that of \(\Gamma_j^\circ\).

The divisor \(B_W+E_{\mathrm{exc}}\) is simple normal crossing. Its logarithmic residue sequence is

\[
0\longrightarrow\Omega_W^p(\log B_W)
\longrightarrow\Omega_W^p(\log(B_W+E_{\mathrm{exc}}))
\longrightarrow
\bigoplus_j\Omega_{E_j}^{p-1}
  \bigl(\log(B_W|_{E_j})\bigr)
\longrightarrow0.
\tag{14}
\]

The logarithmic Hodge-to-de Rham spectral sequence degenerates at its first page; see [Deligne, *Théorie de Hodge II*, Corollary 3.2.13(ii), p.38](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=35). Thus

\[
H^a\bigl(W,\Omega_W^b(\log(B_W+E_{\mathrm{exc}}))\bigr)
\simeq\operatorname{Gr}_F^bH^{a+b}(T,\mathbf C)
\]

as vector spaces. Since \(H^k(T)\) has only Hodge type \((k,k)\), the groups with \((a,b)=(1,1)\) and \((1,2)\) vanish. Applying the same comparison on \(E_j\) gives

\[
\begin{aligned}
h^0(E_j,\mathcal O_{E_j})&=1,\\
h^0\bigl(E_j,\Omega_{E_j}^1(\log(B_W|_{E_j}))\bigr)
&=\dim\operatorname{Gr}_F^1H^1(\Gamma_j^\circ)
=g_j+r_j-1.
\end{aligned}
\tag{15}
\]

Consequently (14) yields

\[
\begin{aligned}
h^1\bigl(W,\Omega_W^1(\log B_W)\bigr)&\le N,\\
h^1\bigl(W,\Omega_W^2(\log B_W)\bigr)&\le\sum_j(g_j+r_j-1).
\end{aligned}
\tag{16}
\]

The first expression is especially explicit. If \(v_j\) is the primitive ray of \(D_{\alpha(j)}\), the residue of \(d\log\chi^m\) along \(E_j\) is \(\langle m,v_j\rangle\). The degree-one part of (14) therefore gives

\[
h^1\bigl(W,\Omega_W^1(\log B_W)\bigr)
=N-\dim_{\mathbf C}\operatorname{span}\{v_1,\ldots,v_N\}.
\tag{17}
\]

For \(N>0\) this is at most \(N-1\). The degree-two group is similarly the cokernel of the residue map

\[
\bigwedge^2\mathbf C^3\longrightarrow
\bigoplus_jH^0\bigl(E_j,\Omega_{E_j}^1(\log(B_W|_{E_j}))\bigr).
\tag{18}
\]

Finally, (3) implies

\[
\sum_j(g_j+r_j-1)
\le\sum_j\frac{d_j^2+5d_j}{2}
\le\frac{q^2+5q}{2},
\]

which proves (5).

## Degeneration scope

Suppose components of a projective semistable degeneration satisfy these hypotheses, and the relative polarization restricts to a very ample \(H_i\) on each component. The charge identity in [log-chern-degeneration.md](log-chern-degeneration.md) gives

\[
\sum_iq_i=c_2(X_t)\cdot H_t=c.
\]

For components of the class treated here, their *summed individual* logarithmic cohomology dimensions are consequently at most \(c\) and \((c^2+5c)/2\). Their original toric Picard ranks may still be arbitrarily large; the logarithmic bounds do not see those ranks.

This does not allow one to replace \(h^1(P,F_p|_P)\) in [toric-log-hodge-localization.md](toric-log-hodge-localization.md) by the sum of its component \(h^1\)'s. The normalization sequence of the reducible union \(P\) has additional terms from sections on double strata and their compatibility on higher strata. A bound on the number of positive-charge components does not by itself bound these interface terms. Likewise, general toric clusters leave the degree-two local-system cohomology identified in that note.

The theorem also makes no claim for arbitrary positive-charge log Calabi–Yau components, intersecting or successive blowup centers, or polarizations that become merely nef after semistable modification. Those extensions require further arguments.
