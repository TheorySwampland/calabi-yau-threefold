# Stationary three-generator curve evaluation

## Result

The strict curve-cycle descent for an lci vertex does not iterate formally through an arbitrary three-generator curve ideal. There is a local rank-two evaluation with five independent sections such that:

* its ten pairwise determinants are linearly independent, so it satisfies the no-subpencil condition and every four-dimensional section subspace has six independent determinants;
* the full evaluation cokernel has generic curve length six;
* every general four-section evaluation has generic curve length seven;
* no four-section evaluation of finite generic colength has length below seven.

Thus a fifth section enlarges the local image, and it produces genuine rank-six determinant relations, but it need not decrease the minimum curve cycle among four-section choices. This is a local algebraic obstruction to an iteration argument, not a Calabi–Yau example or a counterexample to the global boundedness proposition. The construction preserves the determinant independence used in [global section regeneration](global-section-quadric-regeneration.md).

These are new deductions pending independent mathematical review. No computer algebra is needed: the lengths and independence follow from the explicit homogeneous calculation below.

## Evaluation module

Work first over the regular local surface

\[
R=\mathbb C[[x,y]],\qquad \mathfrak m=(x,y),
\qquad F=R^2.
\tag{1}
\]

Let

\[
(f_1,f_2,f_3,f_4)=(x^3,x^2y,xy^2,y^3),
\qquad (N_1,N_2,N_3,N_4)=(10,20,30,40),
\]

and consider the five sections

\[
v_0=(1,0),\qquad v_i=(x^{N_i},f_i)quad(1\le i\le4).
\tag{2}
\]

Their complex span \(V\) has dimension five. Their full \(R\)-module image is

\[
M=Rv_0+\cdots+Rv_4=R\oplus\mathfrak m^3,
\qquad \ell_R(F/M)=6.
\tag{3}
\]

The first equality follows by subtracting \(x^{N_i}v_0\) from \(v_i\). The six monomials of degree less than three give the second equality.

The determinant sections are

\[
p_{0i}=f_i,
\qquad p_{ij}=x^{N_i}f_j-x^{N_j}f_i
\quad(1\le i<j\le4).
\tag{4}
\]

All ten are linearly independent over \(\mathbb C\). Indeed, in a constant linear relation, the homogeneous term of degree \(N_4+3\) is

\[
-x^{N_4}\sum_{i<4}a_{i4}f_i.
\]

The independent cubics \(f_1,f_2,f_3\) force all \(a_{i4}=0\). Descending through \(N_3+3\) and \(N_2+3\) eliminates every remaining coefficient of a \(p_{ij}\). The four degree-three terms then eliminate the coefficients of \(p_{0i}\).

Consequently

\[
\bigwedge^2V\longrightarrow R
\quad\text{is injective}.
\tag{5}
\]

In particular, no two independent constant sections become dependent over the fraction field. This example does not exploit a hidden subpencil. For every four-space \(W\subset V\), its six determinants remain independent and their Plücker relation is a quadratic form of rank six on their span.

## General four-section length

Take a general four-space \(W\subset V\). Evaluation at the closed point has rank one. Choose a basis of \(W\) whose first vector has nonzero \(v_0\)-coefficient and whose other three vectors have zero \(v_0\)-coefficient.

The first coordinate of the first evaluated vector is a unit. Row operations over \(R\), followed by elimination using that vector, put the four-section image into the form

\[
N_W\simeq R\oplus J_W,
\qquad J_W=(g_1,g_2,g_3)\subset\mathfrak m^3.
\tag{6}
\]

The initial cubic forms of \(g_1,g_2,g_3\) span a general three-dimensional subspace of \(\mathbb C[x,y]_3\). To see this, the kernel of the \(v_0\)-coefficient on a general \(W\) is a general three-space in \(\langle v_1,v_2,v_3,v_4\rangle\), whose second-coordinate cubic map is an isomorphism onto \(\mathbb C[x,y]_3\). The pivot elimination changes these cubics only in higher order: every first coordinate \(x^{N_i}\) has order at least ten.

For a general cubic three-space \(U\), multiplication gives a surjection

\[
\mathbb C[x,y]_1\otimes U\longrightarrow\mathbb C[x,y]_4.
\tag{7}
\]

Surjectivity is open, and the explicit choice

\[
U_0=\langle x^3,\ x^2y+y^3,\ xy^2\rangle
\tag{8}
\]

proves it is nonempty. Its products by \(x,y\) span all five quartic monomials: \(x^4,x^3y,x^2y^2,xy^3\) are obtained directly, and the product \(y(x^2y+y^3)\) then supplies \(y^4\).

Therefore the initial ideal of \(J_W\) contains every monomial of degree four. It has no term of degree below three and has exactly a three-dimensional degree-three part. Hence

\[
\operatorname{Hilb}(R/J_W)=(1,2,3,1),
\qquad \ell_R(R/J_W)=7.
\tag{9}
\]

The higher-order pivot terms do not alter this length: their initial cubic span gives the upper bound seven, while three generators in \(\mathfrak m^3\) give the matching lower bound through degree three. Thus

\[
\boxed{\ell_R(F/N_W)=7>6=\ell_R(F/M).}
\tag{10}
\]

The local determinant ideal of the four-section map is exactly \(J_W\), since the reduced matrix has one unit entry and three entries in its other row. Thus (10) is also the colength of its scheme-theoretic vertex ideal. The distinction here is between four-section and full-evaluation colength, not between an ideal length and a Buchsbaum–Rim multiplicity.

## Minimality among four-section choices

The value seven cannot be lowered by a special four-space with finite colength.

If some element of \(W\) has nonzero \(v_0\)-coefficient, the unit pivot gives (6). All three remaining entries lie in \(\mathfrak m^3\), so the quotient retains the six monomials of degree below three and at least one degree-three class. Its length is at least seven whenever finite.

If every element of \(W\) has zero \(v_0\)-coefficient, then necessarily

\[
W=\langle v_1,v_2,v_3,v_4\rangle.
\]

Its first-coordinate image lies in \((x^{10})\), so the cokernel maps onto \(R/(x^{10})\) and does not have finite length. This choice cannot improve the finite-colength minimum.

Consequently general four-spaces attain the minimum seven, even though all five sections together attain colength six. Once a general four-space is chosen, adding the omitted fifth section strictly enlarges its module image, but choosing four general sections again leaves the minimum unchanged.

The two-generator lci situation behaves differently. A parameter ideal \(I\) in a regular local surface has \(\ell(R/I)=e(I)\). A strict enlargement, followed by three general generators, strictly reduces its colength by the reduction argument. Here the old ideal already has three generators, so that parameter-ideal comparison is unavailable. Equation (9) exhibits the resulting stationary case explicitly.

## Curve interpretation and boundary

Taking the product with a formal smooth parameter \(z\) gives the same evaluation on \(\mathbb C[[x,y,z]]^2\). Its fixed one-dimensional support is the \(z\)-axis. At its generic point, full evaluation has length six and every general four-section vertex has length seven. A general four-section ideal is Cohen–Macaulay of codimension two, but is not lci: its three independent cubic generators are minimal. There are no embedded point defects in this product model.

Thus embedded points are not the only obstruction to iterating strict lci descent. A generically non-lci curve can already be stationary, while five sections, no subpencil and genuine rank-six determinant relations are all available.

No primitive ample line bundle, projective Calabi–Yau threefold, complete embedding or global complementary spinor system has been constructed from this local model. Those global conditions may exclude it. The remaining research problem is to obtain such a global restriction or a descent invariant stronger than the minimum four-section curve length; local module enlargement and determinant independence alone do not supply it.

## General-pencil restriction

The later [general-pencil curve-evaluation cutoff](general-pencil-curve-evaluation-cutoff.md) supplies such a global restriction for rank-six components reached by a relation whose support contains a member of the chosen general pencil. Its coordinate ideal has order at most two along every curve, including null fibres, and this condition is open on the whole relation component. At a general relevant relation, paired evaluation and the determinant-order bound force both full spinor evaluations to equal their canonical images at every generic curve point, so $\gamma=0$ even for non-lci bases.

The present order-three local model remains valid; it lies beyond that geometric cutoff. The new result leaves point-supported canonical-cokernel torsion and reflexive-hull defects, and does not remove the coordinate base or bound the volume in general.
