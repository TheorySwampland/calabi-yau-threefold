# Rational null lines and arithmetic goodness of a core cubic

Date: 2026-11-01. Status: new deductions from the retained core geometry and ordinary arithmetic inputs; awaiting independent review. The universal core rank bound improves to fourteen. No localized ten-variable asymptotic, rank-nine theorem, or ample-degree bound is asserted.

## Result

Let \(Z\) be an accessible canonical core, put \(V=N^1(Z)_{\mathbf Q}\), and write

\[
n=\dim V,\qquad F(v)=v^3,\qquad
C=\operatorname{Amp}(Z),\qquad K=\operatorname{Nef}(Z).
\]

Let \(\Phi\) denote the symmetric polarization normalized by \(F(v)=\Phi(v,v,v)\). A rational null subspace means a rational vector subspace \(U\subset V\) on which \(F\) vanishes identically.

**Theorem 1.** If \(n\ge9\), there is no two-dimensional rational null subspace. Equivalently, the projective cubic \(\{F=0\}\) contains no rational projective line. Consequently

\[
h_{\mathbf Q}(F)\ge n-1\qquad(n\ge9).
\tag{1}
\]

Combining this with the retained bound \(h_{\mathbf Q}(F)\le13\) for geometrically integral core cubics gives

\[
\boxed{\rho(Z)\le14.}
\tag{2}
\]

**Theorem 2.** If \(n\ge9\), then for every \(0\le r\le n\),

\[
\#\{x\in\mathbf Z^n:\ |x|\le B,\
\operatorname{rank}\operatorname{Hess}F(x)=r\}
\ll_F B^r
\qquad(B\ge1).
\tag{3}
\]

Here coordinates are fixed in any rational basis, and clearing the cubic's denominators does not affect the statement. In particular \(F\) is good in Davenport's arithmetic sense. The proof uses the full reduced tangent space at each rational point; neither smoothness of that point nor a point-counting theorem for nonlinear projective varieties is required.

The mechanism is a rational linear section through an ample class. It freezes the quadratic dependence on a proposed null line. The resulting cubic contains two conjugate singular points, so the known weak-approximation theorem supplies a rational point on the actual real nef boundary. The section is an auxiliary cubic in divisor-class space, not a new canonical core.

## Retained interface and rational section

We use the following conclusions of [core-cubic-rank.md](core-cubic-rank.md) and [core-chern-cone.md](core-chern-cone.md):

* \(C\) is a full connected component of \(\{F>0\}\), and \(K=\overline C\) is a pointed closed convex cone.
* Every point of \(\partial K\) has cube zero, and \(\partial K\) contains no nonzero rational point.
* For rational ample \(e\), the bilinear form \(q_e(v,w)=\Phi(e,v,w)\) has signature \((1,n-1)\), and \(F\) is hyperbolic with respect to \(e\).

These properties pass to every rational linear subspace \(W\subset V\) containing \(e\). Indeed, put

\[
C_W=C\cap W_{\mathbf R},\qquad K_W=K\cap W_{\mathbf R}.
\]

For every \(v\in K_W\), the points \(v+\varepsilon e\) belong to \(C_W\) for \(\varepsilon>0\), so \(K_W=\overline{C_W}\). Its relative interior is exactly \(C_W\): if a point \(v\in K_W\) were an interior point but not in \(C\), then \(v-\varepsilon e\in K_W\) for small \(\varepsilon>0\), and adding the ample vector \(\varepsilon e\) would put \(v\) in \(C\), a contradiction. Thus

\[
\partial_{W_{\mathbf R}}C_W\subset\partial C.
\tag{4}
\]

In particular the relative boundary has no nonzero rational point and lies in \(\{F|_W=0\}\). The connected open cone \(C_W\) is therefore also closed in the positive component containing it, and hence equals that entire component. Pointedness is inherited from \(K\).

The form \(q_e|_W\) has signature \((1,\dim W-1)\). To see this, split off the positive vector \(e\); its orthogonal complement in \(W\) lies in the negative-definite primitive hyperplane of \(V_{\mathbf R}\). Hyperbolicity also restricts immediately. The Hessian of \(F|_W\) at \(e\) is therefore nondegenerate, including after extension of scalars, so its projective hypersurface is not a cone.

The factor-sector proofs in [core-cubic-rank.md](core-cubic-rank.md#reducible-cubic) use precisely these inherited properties. They therefore apply to \(F|_W\), without claiming that \(W\) arises from another variety:

\[
\begin{aligned}
F|_W\text{ reducible over }\mathbf Q&\ \Longrightarrow\ \dim W\le4,\\
F|_W\text{ irreducible over }\mathbf Q\text{ but geometrically reducible}
&\ \Longrightarrow\ \dim W\le3.
\end{aligned}
\tag{5}
\]

The first implication uses the Lorentz quadratic factor and Meyer's theorem; the second uses the span of three conjugate linear factors and the nondegenerate Hessian. In particular, whenever \(\dim W\ge5\), the restricted cubic is geometrically integral and nonconical.

## Definite form on a rational null subspace

Fix rational ample \(e\). For every nonzero rational \(u\) with \(F(u)=0\),

\[
q_e(u,u)<0.
\tag{6}
\]

This is the retained null-vector lemma, also recorded in [core-cubic-semistability.md](core-cubic-semistability.md#rational-zero-subspace). Its short proof is useful here. If \(q_e(u,u)\ge0\), change the sign of \(u\) to make \(\Phi(e,e,u)\ge0\). Then

\[
F(e+tu)=F(e)+3t\Phi(e,e,u)+3t^2q_e(u,u)>0
\qquad(t\ge0).
\]

The whole path remains in \(C\); rescaling and taking \(t\to\infty\) puts \(u\) on \(\partial K\), contrary to the core condition.

Consequently \(q_e\) is negative definite on every rational null subspace \(U\). Negativity on its nonzero rational vectors first gives real negative semidefiniteness by density. A nonzero kernel would contain a rational vector because the matrix is rational, contradicting (6).

## Binary section and conjugate singular point

Suppose that \(U\subset V\) is a two-dimensional rational null subspace. Define

\[
\alpha_U:V\longrightarrow\operatorname{Sym}^2U^*,
\qquad
\alpha_U(v)(u,u')=\Phi(v,u,u').
\tag{7}
\]

Polarization of \(F|_U=0\) gives \(U\subset\ker\alpha_U\). The value \(\alpha_U(e)=q_e|_U\) is negative definite, so \(e\notin\ker\alpha_U\). Set

\[
W=\ker\alpha_U\oplus\mathbf Qe,
\qquad m=\operatorname{rank}\alpha_U\le3.
\]

Then

\[
d:=\dim W=n-m+1\ge n-2.
\tag{8}
\]

Choose rational coordinates \((t,u_1,u_2,z)\) on \(W\), with \(t\) the coefficient of \(e\), \((u_1,u_2)\) coordinates on \(U\), and \(z\) in a complement of \(U\) in \(\ker\alpha_U\). The restricted cubic has the form

\[
F|_W=tq(u_1,u_2)
+u_1R_1(t,z)+u_2R_2(t,z)+G(t,z),
\tag{9}
\]

where \(q=3q_e|_U\) is a nondegenerate definite rational binary quadratic form, the \(R_i\) are quadratic, and \(G\) is cubic. There are no cubic terms in \(u\), and every coefficient of a term quadratic in \(u\) vanishes on \(\ker\alpha_U\); these two facts give exactly (9).

If \(n\ge9\), then \(d\ge7\). By the preceding section, the projective cubic

\[
Y_W=\{F|_W=0\}\subset\mathbf P^{d-1}_{\mathbf Q}
\]

is geometrically integral and nonconical. The equation \(q(u_1,u_2)=0\) has two distinct conjugate points in \(\mathbf P(U_{\mathbf C})\), defined over an imaginary quadratic extension. At either point every first derivative of (9) vanishes: the \(t\)-derivative is \(q(u)\), while all other derivatives vanish at \(t=z=0\). Thus these are two conjugate singular points of \(Y_W\).

On the other hand, every rational point of \(\mathbf P(U)\) is smooth on \(Y_W\), because the same transverse derivative is the nonzero value \(q(u)\). Hence

\[
Y_{W,\mathrm{sm}}(\mathbf Q)\ne\varnothing,
\qquad
Y_{W,\mathrm{sm}}(\mathbf Q_v)\ne\varnothing
\quad\text{for every place }v.
\tag{10}
\]

## Arithmetic input and the actual boundary

The ordinary arithmetic input used here is the following published consequence of Harari's work: a geometrically integral, nonconical cubic in \(d\ge7\) homogeneous variables, containing a conjugate quadratic pair of singular points and smooth points over every completion of a number field, satisfies weak approximation on its smooth locus.

This exact formulation, with the ambient-variable convention and local-solubility premise stated nearby, appears in [Swarbrick Jones, *Weak approximation for cubic hypersurfaces of large dimension*, Algebra & Number Theory 7 (2013), printed p. 1354](https://msp.org/ant/2013/7-6/ant-v7-n6-p03-p.pdf#page=3). The underlying primary sources are [Harari, *Méthode des fibrations et obstruction de Manin*, Duke Mathematical Journal 75 (1994), §5.1, printed pp. 249–251](https://www.imo.universite-paris-saclay.fr/~david.harari/articles/duke.pdf#page=29), and [Harari, *Principe de Hasse et approximation faible sur certaines hypersurfaces*, Annales de la Faculté des Sciences de Toulouse 4 (1995), Theorem 3.2.1, printed p. 739](https://www.numdam.org/item/AFST_1995_6_4_4_731_0.pdf#page=10), with [Appendix Propositions 1–2, printed pp. 758–759](https://www.numdam.org/item/AFST_1995_6_4_4_731_0.pdf#page=29). The former treats quartic norm fibrations and the latter supplies the Brauer-group calculations. The §5.1 location is in the 1994 paper; the year attached to that section in Jones's introductory citation is reversed. We use the stated conjugate-pair cubic consequence, rather than applying a norm-fibration proposition while omitting its auxiliary conditions.

All its hypotheses have been verified for \(Y_W\). It remains essential to use weak approximation at the correct real component. The relative boundary of the full-dimensional pointed cone \(C_W\) has dimension \(d-1\), whereas the affine singular locus of the geometrically integral cubic has dimension at most \(d-2\). Therefore some nonzero boundary point is nonsingular on \(\{F|_W=0\}\). Near it, the smooth zero hypersurface has a connected local positive side. That side meets \(C_W\), and the full-positive-component property places the entire local positive side in \(C_W\). Its local zero sheet is consequently an actual boundary sheet.

Projectivization gives a nonempty open patch

\[
\mathcal U\subset Y_{W,\mathrm{sm}}(\mathbf R)
\]

whose representatives, with the appropriate sign, lie on \(\partial C_W\). Weak approximation, applied only at the real place, gives a rational point in \(\mathcal U\). A rational representative then lies on the nonzero rational boundary prohibited by (4). This contradiction proves Theorem 1's null-line assertion.

If \(F=\sum_{j=1}^hL_jQ_j\), the common kernel of the \(L_j\) is a rational null subspace of dimension at least \(n-h\). The absence of a two-dimensional null subspace gives (1). The bound \(h\le13\) is the separately retained localized Bernert deduction in [core-cubic-refinement.md](core-cubic-refinement.md). For \(n\ge9\), the cubic is geometrically integral by the factor bounds, so the two inequalities imply \(n\le14\). Smaller ranks and the separately bounded factor sectors cause no exception to (2).

## Full tangent space and Hessian rank

Write \(H(x)=\operatorname{Hess}F(x)\), and let

\[
V_r=\{x\in V_{\overline{\mathbf Q}}:\operatorname{rank}H(x)\le r\}
\]

carry its reduced scheme structure. Fix a rational point \(x\) of exact rank \(r\), and define rational vector spaces

\[
T=T_xV_r,\qquad K_x=\ker H(x),\qquad U=T\cap K_x.
\tag{11}
\]

The tangent-kernel identity is

\[
\Phi(T,K_x,K_x)=0.
\tag{12}
\]

For clarity, it holds at singular points as well. In rational coordinates with an invertible \(r\times r\) leading block of \(H(x)\) and zero kernel block, differentiate each bordering \((r+1)\times(r+1)\) minor along a vector \(v\in T\). Such minors vanish on the reduced rank locus, and their derivatives are the determinant of the leading block times the corresponding kernel-block entry of \(H(v)\). Thus that entire block vanishes, proving (12). This is the identity stated in [Bonolis–Browning–Glas–Wang, *The Artin–Davenport conjecture on cubic forms*, arXiv:2610.08226v2, Lemma 3.1](https://arxiv.org/html/2610.08226v2#S3), where the reduced tangent convention is explicit. The preprint is an ordinary input; the elementary identity has also been proved here.

It follows that

\[
F|_U=0,\qquad \Phi(U,U,T+K_x)=0.
\tag{13}
\]

For the second assertion, use (12) directly for the \(T\)-summand. For the \(K_x\)-summand, move one of the vectors of \(U\subset T\cap K_x\) into the first slot and use symmetry.

Assume \(n\ge9\), so Theorem 1 gives \(\dim U\le1\). If \(D:=\dim T>r\), then the dimension formula gives

\[
\dim U\ge D-r\ge1,
\qquad
\operatorname{codim}(T+K_x)=r-D+\dim U\le0.
\]

Consequently \(U\) is one-dimensional and \(T+K_x=V\). Equation (13) would give \(q_e(u,u)=0\) for a nonzero rational \(u\in U\), contradicting (6). We have proved the stronger pointwise statement

\[
\boxed{\dim T_xV_r\le r
\quad\text{for every rational }x\in V_r\setminus V_{r-1}.}
\tag{14}
\]

The cases \(r=0\) and \(r=n\) obey the same conclusion; alternatively \(V_0=\{0\}\) follows directly from the nondegenerate ample Hessian.

## Integer count

A rational point of exact rank \(r\) cannot lie on any geometric irreducible component of \(V_r\) of dimension greater than \(r\), since the tangent dimension at that point would be at least the dimension of that component, contrary to (14). Let \(E_r\) be the union of all remaining geometric components. This is a fixed closed cone defined over \(\mathbf Q\): the component dimensions and their union are Galois invariant. It has dimension at most \(r\), and contains every rational point of exact rank \(r\).

A fixed affine algebraic cone \(E\subset\mathbf A^n\) of dimension at most \(r\) has \(O_E(B^r)\) integer points of height at most \(B\). One elementary proof chooses a rational linear Noether normalization of the cone and clears its denominators. The resulting integer linear map sends the height box into an integer box of side \(O_E(B)\), while its fibers on \(E\) have uniformly bounded size because the map is finite. Summing over this box gives the stated bound. Applying it to \(E_r\) proves (3).

Thus the geometric rank loci may still have components of dimension greater than their rank label, but those components contain no rational points of that exact rank. No assertion of a global geometric dimension bound is needed for arithmetic goodness.

## Scope

The argument proves the universal accessible-core bound \(\rho(Z)\le14\), strengthens the \(h\)-invariant lower bound in ranks at least nine, and establishes Davenport goodness in those ranks. It does not use GIT semistability or a reduction to rational linear components of the Hessian rank loci.

These statements do not by themselves localize the ten-variable rational-zero theorem to the actual nef boundary. They also give no uniform ample Cartier cube, no bound for the Picard number of a smooth source before exceptional divisors are contracted, and no proof of unrestricted deformation finiteness.
