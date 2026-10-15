# The full positive Green pencil

Date: 2026-10-16. Status: new consequences in the one-point continuous-quotient branch. The pointwise conic classification is elementary; the new geometric step extends the closed-common-part argument from singular currents to arbitrary absolutely continuous Green currents. It removes the nonzero scalar degeneracy, identifies the common measure class of every Green current and the Green square, and makes the entire future Lorentz cone nef. A separate conditional theorem gives a holomorphic flat pullback if two Green hyperplane fields extend as transverse holomorphic foliations. The existence of those extensions, or of any open regularity patch, remains unproved. Independent review remains pending.

## Setting

Retain the accepted residual threefold and assume that the continuous potential quotient \(Q\) is a point. The [one-point theorem](quotient-null-potential-quotient.md#the-one-point-alternative) gives a linear map

\[
L:W\longrightarrow\{\text{closed real }(1,1)\text{-currents with Hölder potentials}\},
\qquad [L(v)]=v,
\tag{1}
\]

where \(W\) has a Lorentz form \(B\) of signature \((1,2)\). Each actual Green current is \(U_\alpha=L(\alpha)\), for a future-null class \(\alpha\), and there are infinitely many distinct actual Green rays. The normalization is

\[
vw=B(v,w)c_2(X).
\tag{2}
\]

For distinct actual Green rays, their product is a positive scalar multiple of a fixed nonzero current \(R_*\). The [Lebesgue theorem](quotient-null-green-lebesgue.md#absolute-continuity-of-a-green-pair-product), together with [singular-overlap exclusion](quotient-null-singular-overlap.md#the-one-point-quotient-excludes-a-singular-green-current), gives absolute continuity of every \(U_\alpha\) and \(R_*\) relative to a smooth positive volume measure \(\mu\). Three independent Green classes span \(W\), so every \(L(v)\) has \(L^1\) coefficient densities.

Fix a Kähler form \(h\), and write \(\sigma_T=T\wedge h^2\) for a positive \((1,1)\)-current. For a positive \((2,2)\)-current, its trace is its wedge with \(h\). Almost-everywhere statements about coefficient densities below are relative to \(\mu\), unless another measure is specified.

Choose once and for all a linear identification

\[
M:W\xrightarrow{\ \sim\ }\operatorname{Sym}_2(\mathbf R),
\qquad \det M(v)=B(v,v),
\tag{3}
\]

which sends the future cone to the positive semidefinite cone. A harmless constant rescaling of the determinant normalization can be included if a different normalization of \(B\) is used. In a holomorphic coordinate chart, the coefficient densities in (1) define a real-linear map

\[
\ell_x:W\longrightarrow\operatorname{Herm}_3(\mathbf C)
\tag{4}
\]

for almost every \(x\).

## Rank one from the zero square

For each actual Green current \(U\), its coefficient matrix has rank at most one almost everywhere. This follows directly from \(U^2=0\) and continuous potentials, without identifying a Bedford–Taylor product with the pointwise product of densities.

Indeed, on a coordinate ball let \(U=dd^cu\), with \(u\) continuous and psh. Convolve on smaller balls. The smooth positive forms \(U_\varepsilon\) converge coefficientwise at almost every Lebesgue point to the density \(U_x\), while local uniform convergence of the potentials gives

\[
U_\varepsilon^2\longrightarrow U^2=0
\tag{5}
\]

weakly. Applying Fatou's lemma to the nonnegative trace densities \(U_\varepsilon^2\wedge h\), against nonnegative compactly supported test functions, gives \(U_x^2=0\) almost everywhere. A positive Hermitian matrix with zero square as a \((2,2)\)-form has rank at most one.

Select a countably infinite collection of distinct actual Green rays, containing a basis of \(W\). Remove the union of their exceptional null sets. At every remaining point, all their images under (4) are positive semidefinite and have rank at most one.

## Pointwise conic classification

**Algebraic theorem.** Let

\[
\ell:\operatorname{Sym}_2(\mathbf R)\longrightarrow\operatorname{Herm}_3(\mathbf C)
\]

be real-linear. Suppose that \(\ell(uu^{\mathsf T})\) has rank at most one for infinitely many distinct real projective directions \([u]\). Then the same is true for every \(u\), and exactly one of the following possibilities occurs:

* \(\ell=0\).
* \(\ell(H)=\lambda(H)aa^*\), where \(a\ne0\) and \(\lambda\) is a nonzero real-linear functional.
* \(\ell(H)=\varepsilon AHA^*\), where \(A\in\mathbf C^{3\times2}\) has complex rank two and \(\varepsilon\in\{1,-1\}\).

The possible real dimensions of the image are \(0,1,3\); dimension two cannot occur. If infinitely many distinct future rank-one rays have positive semidefinite images, the third possibility has \(\varepsilon=1\).

**Proof.** Write \(u=(s,t)\). Each \(2\times2\) minor of \(\ell(uu^{\mathsf T})\) is a homogeneous quartic in \((s,t)\). Its vanishing at infinitely many projective points makes it identically zero.

If \(\ell\ne0\), a real change of input basis and a unitary change of output basis give

\[
X=\ell(E_{11})=a e_1e_1^*,\qquad a\in\mathbf R\setminus\{0\}.
\]

Write

\[
Y=\ell(E_{12}+E_{21})
 =\begin{pmatrix}b&y^*\\y&E\end{pmatrix},
\qquad
Z=\ell(E_{22})
 =\begin{pmatrix}c&z^*\\z&D\end{pmatrix}.
\]

The pivot minors of \(X+tY+t^2Z\), coefficient by coefficient, give

\[
E=0,\qquad aD=yy^*,\qquad
bD=yz^*+zy^*,\qquad cD=zz^*.
\tag{6}
\]

If \(y=0\), then \(D=z=0\), so the whole image lies in \(\mathbf R e_1e_1^*\). If \(y\ne0\), the last two equations give

\[
z=\kappa y,\qquad c=a|\kappa|^2,\qquad
b=2a\operatorname{Re}\kappa.
\]

Set \(r=(\bar\kappa,y/a)^{\mathsf T}\) and \(C=[e_1,r]\). Direct substitution yields \(\ell(H)=aCHC^*\), with \(C\) of complex rank two. Absorb \(|a|\) into \(C\) and undo the coordinate changes. This proves the classification. In the third case, every nonzero future rank-one input has a nonzero image with sign \(\varepsilon\), so any positive semidefinite such image forces \(\varepsilon=1\). \(\square\)

The positivity conclusion for the third case does not apply to the scalar case. For example,

\[
\ell\!\begin{pmatrix}s^2&st\\st&t^2\end{pmatrix}
 =(s^2-t^2)aa^*
\tag{7}
\]

is positive on infinitely many future rays and negative on others. An infinite Green limit set need not be the entire real null circle. Accordingly, the full future-cone positivity below is asserted only after the scalar branch has been removed.

For a fixed identification (3), a full-rank factor \(A\) in the positive third case is unique up to a common unit complex scalar. To see this, two such factors have the same column space, so \(A'=AC\). The equations \(CHC^*=H\) for \(H=E_{11},E_{22},E_{12}+E_{21}\) force \(C=e^{i\theta}I\). Changing an oriented determinant-normalized Lorentz identification corresponds to a real \(\operatorname{SL}_2\) change of the two columns. Allowing an orientation reversal also allows real matrices of determinant \(-1\).

## A common positive part without singularity

**Lemma.** Let \(U,V\) be two absolutely continuous actual Green currents. Their greatest common positive order-zero subcurrent \(U\sqcap V\) exists and is closed.

**Definition.** The individual density matrices have rank at most one. At a point where both are nonzero with the same complex image line, use a common positive rank-one matrix \(P_x\), normalized to have \(h\)-trace one, and write

\[
U_x=f(x)P_x,\qquad V_x=g(x)P_x.
\]

Set

\[
(U\sqcap V)_x=\min\{f(x),g(x)\}P_x.
\tag{8}
\]

Set this density to zero when either factor vanishes or their image lines are different. This is measurable and integrable. A positive matrix dominated by a rank-one positive matrix has its image in that same line. Thus any positive order-zero current dominated by both \(U\) and \(V\) is dominated by (8). This also proves that the definition is intrinsic, independent of the chosen coordinate system and trace.

**Local closedness.** First take two positive closed uniformly laminar graph subcurrents \(A_1,A_2\). Their rank-one polar is the normal to their plaque wherever their trace is nonzero. The order minimum is zero where the two normals differ.

Near a common-direction point, choose a graph box in which both supported families are disjoint graphs over the same bidisk:

\[
A_1=\int[H_a]\,d\nu_1(a),\qquad
A_2=\int[K_b]\,d\nu_2(b).
\tag{9}
\]

Let \(S=A_1\sqcap A_2\). Since \(S\le A_1\), its trace disintegrates along \(H_a\) with conditional measures absolutely continuous with respect to hypersurface volume. Since \(S\le A_2\) as well, almost every such point has the same tangent hyperplane for \(H_a\) and its second-family plaque.

For a fixed \(H_a\), the [Eremenko–Gabrielov tangency theorem](https://www.math.purdue.edu/~gabriea/laminations.pdf#page=1) says that the inclusion of \(H_a\) is tangent to only finitely many leaves of the second family on a compact subset of its source. A countable exhaustion therefore leaves at most countably many tangent plaques. Unless one is the identical plaque \(H_a\), each intersection is a proper analytic subset of \(H_a\), hence has zero hypersurface volume. Conditional absolute continuity then gives zero \(S\)-mass to those intersections.

Consequently \(S\) is supported on plaques shared by the two families. Normalize their parameters by graph value at a fixed base point, and let \(C\) be the Borel set of common graphs. Exactly as for the singular-current argument,

\[
S=\int_C[H_a]\,
 d\bigl((\nu_1|_C)\wedge_{\min}(\nu_2|_C)\bigr)(a).
\tag{10}
\]

Indeed the two trace densities have the same hypersurface-volume factor on a common plaque, so taking their minimum takes the minimum of the transverse weights. These weights are constant along each entire plaque; hence (10) is closed in the graph box.

No assertion that the two trace measures are mutually singular away from common plaques is used. They may both be absolutely continuous there. Their matrix-valued common positive part is zero when their rank-one normals differ.

**Global closedness.** Use the accepted \(O(r^2)\) graph approximation and the independent translated grids for \(U\) and \(V\). On an intersection of cells, put

\[
S_{r,Q,R}=U_{r,Q}\sqcap V_{r,R}.
\]

Domination \(U_{r,Q}\le U\) makes the approximant density a scalar multiple of the rank-one density of \(U\), and similarly for \(V\). On the parallel-normal locus the scalar minimum inequality applies; on the independent-normal locus both minima vanish. Thus, as positive currents on the cell intersection,

\[
0\le (U\sqcap V)-S_{r,Q,R}
 \le (U-U_{r,Q})+(V-V_{r,R}).
\tag{11}
\]

The product partition of unity has bounded overlap and derivatives \(O(r^{-1})\). Its total defect in (11) is \(O(r^2)\). Local closedness of \(S_{r,Q,R}\), followed by integration by parts against a fixed test form, therefore bounds \(d(U\sqcap V)\) by \(O(r^2+r)\). Letting \(r\to0\) proves closedness.

This is the same quantitative assembly as in [the singular-overlap note](quotient-null-singular-overlap.md#the-approximation-rate-makes-the-global-minimum-closed), with (11) replacing the need for a common rank-one polar of \(U+V\). \(\square\)

## Exclusion of the scalar branch

For two distinct actual Green rays, the [no-common-current lemma](quotient-null-singular-overlap.md#distinct-green-rays-have-no-common-closed-subcurrent) gives

\[
U_\alpha\sqcap U_\beta=0.
\tag{12}
\]

Its proof only uses positivity, closedness, bounded potentials, the zero squares, and Lorentz intersection theory; it does not assume singularity. Thus, wherever two distinct Green density matrices are both nonzero, they have different complex image lines almost everywhere.

Fix any four distinct actual Green rays \(\alpha_1,\ldots,\alpha_4\). Suppose the nonzero scalar alternative of the algebraic theorem occurs at \(x\):

\[
\ell_x(v)=\lambda_x(v)a_xa_x^*.
\tag{13}
\]

All four scalars \(\lambda_x(\alpha_i)\) are nonnegative. A nonzero linear functional on \(W\) vanishes on at most two distinct projective points of the irreducible null conic. At least two of the four scalars are therefore strictly positive. Those two Green densities have a nonzero common positive part at \(x\), contrary to (12). Taking the finite union of these pairwise exceptional null sets excludes (13) almost everywhere.

Define the measurable set

\[
E=\{x:\ell_x\ne0\}.
\tag{14}
\]

After changing it on a null set, the classification is now

\[
\boxed{
\ell_x(v)=A_xM(v)A_x^*\quad(x\in E),\qquad
\ell_x(v)=0\quad(x\notin E),\qquad
\operatorname{rank}_{\mathbf C}A_x=2.
}
\tag{15}
\]

In particular, every nonzero future-null input has a nonzero positive rank-one density at every regular point of \(E\), and every future-timelike input has a positive rank-two density there. The common kernel of these \((1,1)\)-forms is a complex tangent line: it is annihilated by the two coefficient covectors given by the columns of \(A_x\). With the convention \(i\sum H_{j\bar k}dz_j\wedge d\bar z_k\), its coordinate equation is \(A_x^{\mathsf T}v=0\).

The factors \(A_x\) can be chosen measurably in a coordinate chart, by choosing measurable rank-one factors for the two diagonal input matrices and using the cross coefficient to match their phases. With \(A_x=0\) outside \(E\),

\[
|A_x|^2=\operatorname{tr}\ell_x(M^{-1}(I))
\tag{16}
\]

in the fixed coordinate Hermitian metric, so \(A\in L^2_{\mathrm{loc}}\). This is a measurable frame statement; it is not continuity.

## The common trace carrier

**Proposition.** On each chart,

\[
\boxed{
\operatorname{tr}(R_*)\ \sim\ \mu|_E\ \sim\ \sigma_{U_\alpha}
}
\tag{17}
\]

for every actual Green ray \(\alpha\). The same trace equivalence holds for \(L(v)\) for every nonzero future-causal vector \(v\). Here \(\sim\) denotes mutual absolute continuity.

The second equivalence in (17) follows immediately from (15): each of those positive density matrices vanishes outside \(E\) and has strictly positive trace on \(E\).

For the first equivalence, one must control the product measure rather than simply multiply densities. There are two separate arguments.

**Geometric domination.** Let \(U_0,V_0\) be absolutely continuous uniformly laminar subcurrents in a transverse pair box. Their transverse measures are absolutely continuous with respect to planar area. On almost every first-family plaque, the second transverse measure pushes forward under planar quasiconformal holonomy to an absolutely continuous measure on a complex transversal inside that plaque. Integrating the intersection curves over that measure gives a curve-current trace absolutely continuous with respect to hypersurface volume on the first plaque. Therefore the geometric product satisfies

\[
\operatorname{tr}(U_0\wedge V_0)\ll\sigma_{U_0}.
\tag{18}
\]

The same holds with the two factors exchanged. This is the leafwise version of the QC/Fubini argument in [the Green-pair product proposition](quotient-null-green-lebesgue.md#absolute-continuity-of-a-green-pair-product).

The accepted transverse-pair exhaustion converges in trace mass. All approximating product traces in (18) are absolutely continuous with respect to the fixed full trace \(\sigma_U\), by \(U_0\le U\). Absolute continuity relative to a fixed measure passes through total-variation convergence. Hence

\[
\operatorname{tr}(U\wedge V)\ll\sigma_U,\qquad
\operatorname{tr}(U\wedge V)\ll\sigma_V.
\tag{19}
\]

For any distinct actual Green pair, its product is a positive scalar multiple of \(R_*\). Thus (19) and (15) imply \(\operatorname{tr}(R_*)\ll\mu|_E\).

**A one-sided density inequality.** For any two absolutely continuous positive currents \(U,V\) with continuous potentials, local convolution and Fatou's lemma give

\[
(U_x\wedge V_x)\wedge h
\ \le\ (U\wedge V)\wedge h.
\tag{20}
\]

Here the expression on the left is the measure given by the classical top-degree exterior product of the \(L^1\) coefficient forms, whose local integrability is part of the conclusion. To prove (20), convolve local continuous psh potentials. Their smooth wedges converge weakly to the Bedford–Taylor product, while their coefficient matrices converge almost everywhere. The nonnegative trace densities then satisfy the stated measure inequality by Fatou.

For two distinct actual Green rays, (15) makes their density image lines independent at every regular point of \(E\). Thus the left side of (20) has strictly positive density almost everywhere on \(E\). This gives \(\mu|_E\ll\operatorname{tr}(R_*)\), completing (17).

Equation (20) is only an inequality. Neither absolute continuity nor (17) is used to identify the Bedford–Taylor density with the classical product density.

In particular, \(E\) has positive volume, \(R_*\) has positive density almost everywhere on \(E\), and all the indicated positive currents have the same topological support. These statements give no uniform positive lower bound, do not make \(E\) open, and do not show that \(\mu(X\setminus E)=0\).

## The entire future cone is nef

**Corollary.** Let \(\overline{\mathcal C^+}\) be the closed future Lorentz cone, including zero. Then

\[
\boxed{\operatorname{Nef}(X)\cap W=\overline{\mathcal C^+}.}
\tag{21}
\]

For \(v\in\overline{\mathcal C^+}\), formula (15) makes \(L(v)\) a positive current. It retains Hölder potentials by (1), so its Lelong numbers vanish everywhere. The regularization theorem for positive closed \((1,1)\)-currents then gives smooth representatives of \(v\) bounded below by \(-\varepsilon h\), for arbitrarily small \(\varepsilon>0\). Thus \(v\) is nef. The precise primary reference is [Demailly, *Regularization of closed positive currents and intersection theory*, Main Theorem 1.1 and Corollary 6.4](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/regularization.pdf). Corollary 6.4 states the stronger conclusion that a positive current has nef class when its Lelong numbers vanish outside a countable subset.

Conversely, let \(v\in W\) be nef. Since \(c_2(X)\cdot h>0\), equation (2) and \(v^2h\ge0\) give \(B(v,v)\ge0\). Choose two distinct actual Green classes and let \(D\) be their sum. Then \(D\) is nef and future-timelike. The inequality \(vDh\ge0\) gives \(B(v,D)\ge0\), which selects the future component of the Lorentz causal cone. This proves (21).

The result does not identify \(L(v)\) with a canonical positive representative of its class. It constructs a positive Hölder representative throughout the future cone.

## Two holomorphic kernel foliations give a flat pullback

The remaining regularity issue has a concrete conditional solution.

**Conditional theorem.** Suppose that on a connected polydisc, the hyperplane kernels of two distinct actual Green density forms extend as transverse nonsingular holomorphic foliations. Suppose \(L(W)\) is not identically zero there. Then, after a constant real change of the two input coordinates, the full pencil is the pullback of the constant positive pencil on \(\mathbf C^2\) by a holomorphic map

\[
F=(F_1(z_1),F_2(z_2)).
\tag{22}
\]

In particular its densities are real analytic. Where \(dF_1,dF_2\) are nonzero, the pencil is nondegenerate and constant in the local holomorphic coordinates \(F_1,F_2,z_3\).

**Proof.** Holomorphic first integrals for the two foliations give coordinates \((z_1,z_2,z_3)\). Normalize their source rays to the two diagonal matrices. Formula (15) and closedness of the diagonal currents give

\[
U=i f(z_1)\,dz_1\wedge d\bar z_1,\qquad
V=i g(z_2)\,dz_2\wedge d\bar z_2,
\tag{23}
\]

with \(f,g\ge0\) locally integrable. Indeed distributional closedness forces each coefficient to be independent of the other two complex coordinates.

The off-diagonal source matrix gives a real closed current

\[
C=i\bigl(c\,dz_1\wedge d\bar z_2+
          \bar c\,dz_2\wedge d\bar z_1\bigr),
\qquad |c|^2=fg
\quad\text{almost everywhere}.
\tag{24}
\]

These identities hold also where \(\ell=0\). Distributional closedness of \(C\) gives

\[
\partial_{\bar z_1}c=\partial_{z_2}c
 =\partial_{z_3}c=\partial_{\bar z_3}c=0.
\tag{25}
\]

Thus the \(L^1\) coefficient \(c\) has a representative holomorphic in \(z_1\), antiholomorphic in \(z_2\), and independent of \(z_3\). This is the distributional Cauchy–Riemann equation and Weyl's lemma, with \(z_2\) conjugated.

Since the pencil is nonzero somewhere, (15) shows that both \(f\) and \(g\) are nontrivial. Choose a Fubini slice \(z_2=b\) with \(0<g(b)<\infty\). Equation (24) gives

\[
f(z_1)=\frac{|c(z_1,b)|^2}{g(b)}
\quad\text{for almost every }z_1.
\tag{26}
\]

Similarly \(g\) is the squared modulus of a one-variable holomorphic function. Write these representatives as \(f=|p|^2\), \(g=|q|^2\). The quotient \(c/(p\bar q)\), away from their zero sets, is holomorphic in \((z_1,\bar z_2)\) and has constant modulus one. It is constant; absorb that constant in \(p\). The identity extends across the zero sets, giving

\[
c=p(z_1)\overline{q(z_2)}.
\tag{27}
\]

Therefore the rank-one source vector \((s,t)\in\mathbf R^2\) maps to

\[
i\bigl(s\,p(z_1)dz_1+t\,q(z_2)dz_2\bigr)
 \wedge
\overline{\bigl(s\,p(z_1)dz_1+t\,q(z_2)dz_2\bigr)}.
\tag{28}
\]

Take holomorphic primitives \(dF_1=p(z_1)dz_1\), \(dF_2=q(z_2)dz_2\). Polarization gives the full pencil as the pullback in (22). \(\square\)

This theorem requires holomorphic extension of two hyperplane fields. A smooth common kernel line, or a smooth nondegenerate pencil, is a weaker hypothesis. The existing varying-period example in [the continuation note](quotient-null-continuation.md) already shows why flatness cannot be deduced from smooth closedness alone.

## Smooth closure need not be Betti flat

The new [coframe connection note](quotient-null-pencil-torsion.md) gives a stronger local obstruction than the varying-period model, which does admit a flat real Betti description. In holomorphic coordinates \((p,q)\), set

\[
x=\operatorname{Im}p,\qquad
z=\sqrt{x^2+2\operatorname{Im}q}>0,\qquad
\alpha=\frac{dq+(x+z)dp}{\sqrt z},\qquad
\beta=\frac{i[dq+(x-z)dp]}{\sqrt z}.
\tag{29}
\]

The three forms \(i\alpha\wedge\bar\alpha\), \(i\beta\wedge\bar\beta\), and \(i(\alpha\wedge\bar\beta+\beta\wedge\bar\alpha)\) are closed, and \(\alpha\wedge\beta=2i\,dp\wedge dq\), so they form a smooth nondegenerate positive conic pencil. The companion note gives explicit closed real expressions for all three forms and computes the intrinsic \(SU(1,1)\) connection. One curvature component is

\[
G=\frac{i}{4z^3}\alpha\wedge\beta\ne0.
\tag{30}
\]

Thus even a flat real Betti description is not forced by smooth closedness. Adding an unused complex coordinate gives a threefold example with a holomorphic common kernel line. This is compatible with the preceding conditional theorem, which assumes holomorphicity of two hyperplane foliations, a stronger condition.

## Remaining regularity gap

The proved unconditional conclusion is a measurable rank-two frame \(A\in L^2_{\mathrm{loc}}\), supported on the common positive-volume carrier \(E\), with the positive current identities (15), the measure-class identities (17), and the nef-cone identity (21).

Absolute continuity of a lamination's transverse measure need not make its density continuous. For example, on a polydisc,

\[
U=f(z_1)i\,dz_1\wedge d\bar z_1,\qquad
V=i\,dz_2\wedge d\bar z_2,
\qquad 1\le f\le2,
\tag{31}
\]

are closed uniformly laminar currents with traces and mixed-product trace equivalent to volume, even when \(f\) is a bounded measurable function with no continuous representative. This two-current example does not satisfy the extra closed off-diagonal conic identity. Its role is only to show that the existing QC/Fubini and measure-equivalence conclusions alone do not supply continuity.

The additional conic closedness is therefore essential to any regularity argument. The conditional theorem isolates one sufficient geometric input: holomorphic extension of two transverse Green hyperplane fields. No such extension, no small essential oscillation estimate, and no positive uniform density bound has yet been deduced from the accepted measured graph approximation.

## Thirty-second-batch continuation

The [null-Lagrangian continuation](quotient-null-pencil-null-lagrangian.md) identifies all Bedford–Taylor pencil products with classical products of the actual densities. The [calibration theorem](quotient-null-pencil-calibration.md) gives a regular patch under whole-neighborhood conditioning. A [compact branched model](quotient-null-compact-branch.md) shows the relevance of the strict divisor identity, and the [unitary extension obstruction](quotient-null-unitary-branch.md) excludes a global holomorphic factorization off an analytic set. Neither a regular neighborhood nor that holomorphic factorization is yet established for the actual measurable carrier.

## Thirty-third-batch continuation

The [whole-cone minimizer formulation](quotient-null-pencil-convex-domain.md) and [concentration-defect reduction](quotient-null-pencil-defect.md) isolate the current analytic obstacle to an actual smooth patch. If such a patch exists, [actual recurrence and Bianchi identities](quotient-null-smooth-flatness.md) force its transverse connection to be flat and its conic factors to be holomorphic. The [elliptic extension](quotient-null-flat-period-extension.md) and [parabolic meridian analysis](quotient-null-parabolic-meridian.md) then exclude smooth nondegeneracy on a Zariski-open set under the strict divisor hypothesis. A smooth patch with a nonanalytic boundary is not excluded by that global argument.
