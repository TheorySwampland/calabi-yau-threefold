# Positive orbifold Chern cost at a complete-intersection wall

Date: 2026-10-23. Status: derived positive wall-cost theorem for a specified complete-intersection GIT presentation, with a proper virtual-localization hypothesis. The proof treats all equation and coordinate weights together. It extends the preceding four-weight calculation, but does not give a presentation theorem for arbitrary canonical flops. The unrestricted shared compensation inequality and deformation-finiteness problem remain unresolved.

## Result and precise scope

Consider a proper rank-one GIT wall crossing to which the virtual Kalkman formula of [González–Woodward, *A wall-crossing formula for Gromov–Witten invariants under variation of GIT quotient*, version 7, Theorem 2.8](https://arxiv.org/pdf/1208.1727#page=37) applies. In particular, retain its equivariant perfect-obstruction-theory and global-resolution hypotheses. We calculate one isolated wall contribution with a \(\mathbb G_m\)-equivariant local presentation

\[
Z=(F_1=\cdots=F_r=0)\subset\mathbb A^{r+4}.
\tag{1}
\]

Assume the following.

* The equations form a regular sequence. The coordinate weights \(w_1,\ldots,w_{r+4}\) are nonzero integers of both signs, and \(F_j\) has character weight \(e_j\).
* Both stable quotient stacks are smooth threefolds and are the canonical orbifolds of their coarse spaces. Their contractions to the wall are small, with nonempty exceptional loci over the relevant fixed point.
* The equivariant canonical character is trivial:

\[
\sum_i w_i=\sum_j e_j.
\tag{2}
\]

The positive-coordinate chamber is called the old chamber, and the negative-coordinate chamber the new chamber. Let \(D\) be a common coarse Cartier divisor whose equivariant line class at the fixed point is \(qh\), where \(h\) is the character-one class. The directed case has \(q<0\).

Then all \(e_j\) are nonzero, and the two rational numbers

\[
R=\frac{\prod_j e_j}{\prod_i w_i},
\qquad
A=\sum_i w_i^2-\sum_j e_j^2
\tag{3}
\]

satisfy \(R>0\) and \(A>0\). With new minus old convention, the isolated contribution to the wall change is

\[
\boxed{\ \Delta(D^3)=-Rq^3,
\qquad
\Delta(\widehat c_2D)=\frac{RA}{2}q<0.\ }
\tag{4}
\]

There is also a version with a zero-dimensional complete-intersection fixed scheme of positive length \(\mu\). Its two changes are \(-\mu Rq^3\) and \(\mu RAq/2\), as proved below.

This is a theorem about a proper wall contribution, or a localized contribution identified through that proper wall framework. It does not assign ordinary integrals separately to two nonproper affine quotient stacks. It also does not assume an auxiliary coordinate torus preserves the defining equations.

## Smallness counts the weights

Let \(n_+\) and \(n_-\) be the numbers of positive and negative coordinate weights. Let \(r_+,r_-,r_0\) count equation weights of the indicated signs. Thus

\[
n_++n_-=r+4,
\qquad r_++r_-+r_0=r.
\tag{5}
\]

On the positive exceptional locus all negative coordinates vanish. A negative-weight equation restricts to zero there. A zero-weight equation also restricts to zero, since a polynomial in positive-weight coordinates has no nonconstant weight-zero monomial and the equation vanishes at the fixed point. At most the \(r_+\) positive equations cut the weighted projective positive-coordinate space.

The exceptional locus is nonempty and has dimension at most one by smallness. Its dimension is at least \(n_+-1-r_+\), so

\[
r_+\ge n_+-2.
\]

The same argument on the negative side gives \(r_-\ge n_--2\). Adding and using (5) forces

\[
\boxed{\ r_0=0,
\qquad r_+=n_+-2,
\qquad r_-=n_--2.\ }
\tag{6}
\]

In particular \(n_+,n_-\ge2\), and exactly two coordinate weights of each sign remain after matching equation weights. The sign of \(R\) is now determined without estimating any coefficient:

\[
\operatorname{sgn}(R)=(-1)^{r_--n_-}=1.
\tag{7}
\]

## Smoothness matches the equation weights

Choose a point of the negative exceptional locus. There all positive coordinates vanish. The derivative of a positive-weight equation \(F_j\) with respect to a negative coordinate vanishes there: its remaining character weight is positive, whereas a polynomial in negative coordinates has nonpositive weight.

The only possibly nonzero Jacobian entries in this positive-equation row are therefore in positive-coordinate columns. If such an entry in column \(i\) is nonzero, its character weight \(e_j-w_i\) must be nonpositive. Hence

\[
w_i\ge e_j>0.
\tag{8}
\]

Smoothness of the stable quotient stack implies that its stable atlas \(Z^{\rm ss}\) is smooth. Because (1) is a regular-sequence presentation, the full Jacobian has rank \(r\). Its \(r_+\) positive-equation rows are consequently independent, so a nonzero minor supplies an injective matching of those rows to distinct positive-coordinate columns satisfying (8).

At a point of the positive exceptional locus, the same argument matches every negative equation weight to a distinct negative coordinate weight satisfying

\[
|w_i|\ge |e_j|.
\tag{9}
\]

The two matchings use disjoint sets of columns. Pairing each equation weight with its matched coordinate weight, and calling the four unmatched coordinate weights \(u_1,\ldots,u_4\), gives

\[
\begin{aligned}
A
&=\sum_{j=1}^r\bigl(w_{\pi(j)}^2-e_j^2\bigr)
  +\sum_{\ell=1}^4u_\ell^2\\
&\ge\sum_{\ell=1}^4u_\ell^2>0.
\end{aligned}
\tag{10}
\]

This is the aggregate geometric estimate. It uses the Jacobian rank on both exceptional loci and the smallness count, rather than a separate analysis of exceptional surfaces or contraction formats.

## The virtual residue is an ordinary orbifold change

The virtual normal complex at the fixed point has coordinate weights \(w_i\) and equation weights \(e_j\). Its inverse Euler class is

\[
\frac{\prod_j(e_jh)}{\prod_i(w_ih)}=Rh^{-4}.
\tag{11}
\]

The complete-intersection obstruction theory descends to the usual tangent theory on the smooth stable quotient stacks. The virtual quotient tangent class is

\[
[T^{\rm vir}]
=\sum_i[\mathcal O(w_i)]
-\sum_j[\mathcal O(e_j)]-[\mathcal O].
\tag{12}
\]

The last summand removes the Lie algebra of \(\mathbb G_m\). By (2), its first Chern character vanishes. Thus at the fixed point

\[
c_2(T^{\rm vir})=-\frac A2h^2.
\tag{13}
\]

Virtual Kalkman wall crossing now takes the residue of (11) times the relevant characteristic class. With the orientation from the positive-coordinate chamber to the negative-coordinate chamber, the local jump is minus that residue. For \(D^3\), the integrand is \(Rq^3h^{-1}\). For \(c_2D\), it is \(-RAqh^{-1}/2\). This proves (4).

The source theorem explicitly accommodates a complete-intersection singular fixed point; its Example 2.9 illustrates the ratio of coordinate and equation Euler factors. Consequently the calculation does not require a residual torus action on the equations. The proper master-space hypothesis supplies the wall identity, while smoothness and the canonical-orbifold hypothesis identify its virtual Chern classes with the orbifold Chern classes actually needed here.

For \(r=0\), the four unmatched weights are the four coordinates, and (4) recovers the [four-weight formula](general-shared-exceptional-selection.md#a-universal-four-weight-orbifold-wall-calculation).

## A finite neutral fixed scheme

The same argument admits a finite fixed scheme with multiplicity. Add \(k\) weight-zero coordinates and \(k\) weight-zero equations. Assume that their restrictions to the neutral coordinate space form a zero-dimensional regular complete intersection \(F\), supported at the relevant fixed point, of length

\[
\mu=\operatorname{length}(F)>0.
\tag{14}
\]

Retain the same moving-coordinate and moving-equation presentation as above, and retain smoothness of both stable quotient stacks and smallness of both contractions. The neutral equations may also contain invariant products of moving coordinates.

On an exceptional locus those products vanish. The neutral equations therefore leave a zero-dimensional neutral factor. The dimension count proving (6) is unchanged. At a negative exceptional point, the derivatives of a positive-weight equation in neutral columns vanish, just as they do in negative columns; its positive-coordinate matching still satisfies (8). The opposite matching is unchanged as well. Thus \(R>0\) and \(A>0\) still hold for the moving weights.

The fixed part of the obstruction theory is the ordinary local-complete-intersection obstruction theory of \(F\). Its virtual degree equals its actual length \(\mu\). The moving inverse Euler class is still (11). Integrating over the fixed contribution therefore gives

\[
\boxed{\ \Delta(D^3)=-\mu Rq^3,
\qquad
\Delta(\widehat c_2D)=\frac{\mu RA}{2}q<0.\ }
\tag{15}
\]

In particular neutral deformation parameters can contribute positive multiplicity without affecting the sign. No reducedness assumption on \(F\) is needed.

## Consequence for a canonical movable-divisor program

Suppose a rational effective movable divisor on a projective canonical Calabi–Yau threefold has a finite directed MMP to a nef divisor. Suppose every wall admits the proper/localized presentation above, with smooth canonical orbifold quotient stacks on both sides. Summing the contributions (15) gives

\[
\widehat c_2(Y_0)D_0
=\widehat c_2(Y_r)D_r
+\sum_{i,\lambda}
\frac{\mu_{i,\lambda}R_{i,\lambda}A_{i,\lambda}}2
(-q_{i,\lambda}),
\tag{16}
\]

where the second sum ranges over the nontrivial fixed wall contributions. All summands are positive. Nef orbifold Chern nonnegativity at the endpoint proves nonnegativity at the beginning. Equality implies that there was no directed step, so the initial divisor was already nef.

At an isolated quotient starting target, \(c_{Y_0}=\widehat c_2(Y_0)\). More generally they agree on the annihilator of its singular curves. Thus (16) supplies the positivity and rational equality-to-nef implication sought in the shared-compensation problem whenever this wall hypothesis is established. Any additional retained curve equations remain conditions on the original divisor; they are not discarded or replaced by constraints on a separately chosen endpoint class.

This enlarges the sufficient local mechanism beyond a four-coordinate quotient, allowing arbitrarily many complete-intersection equations and a finite nonreduced neutral fixed scheme. It does not assume that contributions from different initial exceptional primes can be counted independently.

## Remaining hypothesis

The [common canonical endpoint](general-shared-exceptional-selection.md#result) is now available for rational effective initial classes. What has not been shown is that the corresponding canonical wall program has the complete-intersection presentations, proper localization data, and smooth canonical orbifold stable quotients required here.

In particular, a singular complete-intersection quotient stack can have a virtual tangent class different from the tangent class of the canonical orbifold of its coarse space. Smoothness in the theorem cannot be replaced merely by canonical quotient singularities of the coarse quotient. Nor is the fixed-locus positivity argument claimed for a general positive-dimensional or non-complete-intersection derived fixed locus.

Therefore (16) is a proved positive-cost mechanism under its explicit wall hypotheses, not a proof of the shared inequality for arbitrary finite exceptional support. The remaining bridge is geometric: establish an adequate presentation for the actual canonical walls, or compare their orbifold tangent classes to another model with an equally positive wall contribution. The previously established local failure of intrinsic Chern monotonicity remains unchanged.
