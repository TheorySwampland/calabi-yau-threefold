# Local energy from the supported hypersurface plaque

Date: 2026-10-14. Status: new derived local regularity and approximation theorem using a published holomorphic-motion extension theorem. Independent review remains pending. The construction gives bounded local energy from the accepted laminar geometry; it does not give vanishing CR defect or a global energy bound.

At a transverse intersection of two supported uniformly laminar Green hypersurface families, their curve direction has an ambient continuous \(W^{1,p}\) extension for every finite \(p\). Smooth exact rank-one projections approximate this extension uniformly with bounded \(W^{1,p}\) norms and bounded CR defect. Thus these local energy and projection properties follow from the actual geometry. The missing steps are compatibility away from the selected carriers, control of the costs of exhausting the whole trace measure, and vanishing of the CR defect.

## Accepted geometric input

Use the orbit current and the geometric exhaustion in [quotient-null-orbit-support.md](quotient-null-orbit-support.md) and [quotient-null-transversality.md](quotient-null-transversality.md). Write
\[
R=P^2,\qquad \mu=R\wedge\omega,\qquad
\Pi(x)=\operatorname{pr}_{\ell_x}.
\tag{1}
\]
Almost every point for \(\mu\) belongs to a transverse pair of supported plaques from two of the selected uniformly laminar hypersurface subcurrents. Their intersection curve has tangent \(\ell_x\). The graph families and their relatively compact flowboxes can be selected countably. Compatibility identifies the intersection direction whenever supported pairs meet.

The argument below applies to these actual graph families. It does not assume a Sobolev bound on \(\Pi\), a lower bound for the current density, full transverse support, or a foliation extending the whole measured carrier.

## A hypersurface motion

Consider a compact family of pairwise disjoint holomorphic hypersurface graphs
\[
\Gamma_a=\{(z,w):w=f_a(z)\},\qquad z=(z_1,z_2)\in\Delta^2.
\tag{2}
\]
Reparametrize by \(f_a(0)=a\). Then \((z,a)\mapsto f_a(z)\) is a holomorphic motion of its transverse parameter set: it is holomorphic in \(z\), injective in \(a\), and equals \(a\) at \(z=0\). After shrinking the graph box, boundedness of the graphs permits adjoining three fixed transverse points outside their range and normalizing them to \(0,1,\infty\).

The multiparameter form of the Bers–Royden extension theorem extends this motion to the whole transverse sphere on a smaller base polydisc. The radius \(1/3\), expressed through Kobayashi distance, and the extension are used explicitly in [Mitra–Shiga, *Extensions of holomorphic motions and holomorphic families of Möbius groups*, proof of Proposition 7.1, pp. 1183–1184](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12708/ojm47_04_1167.pdf#page=18). Denote the extension by
\[
H(z,a),\qquad H_z(a)=H(z,a).
\tag{3}
\]
For fixed \(a\), it is holomorphic in both base variables; for fixed \(z\), it is a quasiconformal homeomorphism of the transverse sphere. On a smaller relatively compact base, its Beltrami coefficient satisfies
\[
H_{\bar a}=\nu(z,a)H_a,\qquad
\|\nu(z,\cdot)\|_\infty\le k<1.
\tag{4}
\]
Moreover \(z\mapsto\nu(z,\cdot)\) is holomorphic into the \(L^\infty\) unit ball. This follows from the full-sphere case of [the same paper, Theorem 3.1 and the discussion immediately following it](https://ir.library.osaka-u.ac.jp/repo/ouka/all/12708/ojm47_04_1167.pdf#page=11). Banach-valued Cauchy estimates therefore bound \(\partial_{z_j}\nu\) uniformly on smaller base polydiscs.

Choose bounded affine transverse regions whose closures avoid the point at infinity throughout this smaller motion. Define its tangent slopes in ambient coordinates by
\[
V_j(z,w)=H_j(z,H_z^{-1}(w)),\qquad
H_j=\partial_{z_j}H,\qquad j=1,2.
\tag{5}
\]
These fields are continuous. On every original graph they equal \(\partial_{z_j}f_a\). The extended graphs are complex hypersurfaces through every point of a smaller open region, with conormal
\[
\alpha=dw-V_1\,dz_1-V_2\,dz_2.
\tag{6}
\]

## Ambient Sobolev bound

**Proposition.** On relatively compact regions of the extended graph box,
\[
V_j\in C^0\cap W^{1,p}\quad(1<p<\infty),
\qquad \bar\partial V_j\in L^\infty.
\tag{7}
\]
There are smooth approximating slopes \(V_{j,n}\to V_j\) uniformly on compact subsets, with uniform local \(W^{1,p}\) bounds for every finite \(p\), and uniform local bounds for \(\bar\partial V_{j,n}\).

**Proof.** Smooth \(\nu\) only in the transverse variable \(a\). If needed, first multiply by cutoffs tending to one on the plane. These are bounded linear operations on the transverse coefficient and preserve holomorphic dependence on \(z\). The resulting \(\nu_n\) satisfy
\[
\|\nu_n\|_\infty\le k,
\qquad
\|\partial_{z_j}\nu_n\|_\infty\le M
\tag{8}
\]
on the chosen smaller base. Solve their normalized Beltrami equations to obtain \(H_n\). The normalized measurable Riemann mapping theorem, its stability under bounded almost-everywhere convergence of coefficients, and holomorphic parameter dependence are the classical [Ahlfors–Bers construction](https://www.cimat.mx/~mmoreno/teaching/fall10/AhlforsBers.pdf).

Here the approximations can be taken locally uniform in the base parameter: convolution converges in every finite local \(L^q\) norm for each fixed \(z\), while the uniform Banach-valued Cauchy bounds give equicontinuity in \(z\). The normalized quasiconformal compactness theorem and uniqueness then give \(H_n\to H\) locally uniformly, also locally uniformly in \(z\). The same holds for inverse transverse maps. Cauchy estimates in \(z\) give convergence of \(H_{j,n}\) and \(H_{jk,n}\) on smaller compact sets. Consequently
\[
V_{j,n}=H_{j,n}\circ H_{z,n}^{-1}\longrightarrow V_j
\tag{9}
\]
uniformly there. Smoothness of the transverse coefficients permits ordinary differentiation of the approximating identities.

Differentiate \(H_{\bar a,n}=\nu_n H_{a,n}\) with respect to \(z_j\), and use \(H_{j,n}=V_{j,n}(z,H_n)\). Eliminating \(\partial_wV_{j,n}\) gives the exact identity
\[
(\partial_{\bar w}V_{j,n})\circ H_{z,n}
=\frac{\partial_{z_j}\nu_n}{1-|\nu_n|^2}
\frac{H_{a,n}}{\overline{H_{a,n}}}.
\tag{10}
\]
The final factor has modulus one. Thus
\[
\|\partial_{\bar w}V_{j,n}\|_\infty
\le\frac{M}{1-k^2}.
\tag{11}
\]
Local planar elliptic estimates for \(\bar\partial_w\), together with the uniform bound for \(V_{j,n}\), imply
\[
\|D_wV_{j,n}(z,\cdot)\|_{L^p(W')}
\le C_p
\tag{12}
\]
for every finite \(p>1\), uniformly in \(n\) and \(z\), when \(W'\Subset W\) are fixed transverse regions.

The identities \(V_{j,n}(z,H_n(z,a))=H_{j,n}(z,a)\), differentiated in the base variables, give
\[
\begin{aligned}
\partial_{\bar z_k}V_{j,n}
&=-(\partial_{\bar w}V_{j,n})\overline{V_{k,n}},\\
\partial_{z_k}V_{j,n}
&=H_{jk,n}\circ H_{z,n}^{-1}
-(\partial_wV_{j,n})V_{k,n}.
\end{aligned}
\tag{13}
\]
Cauchy estimates bound \(V_{k,n}\) and \(H_{jk,n}\) uniformly. Equations (11)–(13) therefore bound all six real ambient derivatives in \(L^p\), not merely derivatives along plaques. Uniform convergence and weak compactness prove the Sobolev assertion. They also pass the bounded antiholomorphic derivatives to the limit. In particular,
\[
\bar\partial V_j
=(\partial_{\bar w}V_j)
\left(d\bar w-\sum_k\overline{V_k}\,d\bar z_k\right)
\in L^\infty.
\tag{14}
\]
This proves (7) and the approximation assertion. \(\square\)

The conormal (6), kept unnormalized, consequently belongs to \(C^0\cap W^{1,p}\) for every finite \(p\), and has \(\bar\partial\alpha\in L^\infty\). Normalizing it to unit length would introduce derivatives of its norm, so bounded antiholomorphic derivative is asserted for the displayed graph conormal.

All constants are local. They depend on the margin inside the parameter and transverse boxes, the quasiconformal bound \(k<1\), and the bounded graph geometry. No uniform control is asserted while these choices degenerate.

## A transverse pair

**Theorem.** Let two supported uniformly laminar hypersurface graph families meet transversely at a point. On a sufficiently small neighborhood of that point, their intersection direction has an ambient extension \(L\) with orthogonal projection
\[
\pi\in C^0\cap W^{1,p}_{\mathrm{loc}}\quad(1<p<\infty).
\tag{15}
\]
On relatively compact smaller neighborhoods there are smooth exact rank-one orthogonal projections \(\pi_n\) such that
\[
\begin{gathered}
\pi_n\longrightarrow\pi\quad\text{uniformly},\qquad
\sup_n\|\pi_n\|_{W^{1,p}}<\infty\quad(1<p<\infty),\\
\sup_n\|(I-\pi_n)\bar\partial\pi_n\|_{L^\infty}<\infty.
\end{gathered}
\tag{16}
\]
On the carrier of this supported pair, \(\pi\) equals the measured intersection projection.

**Proof.** Extend the two graph families separately by the preceding construction. In common ambient holomorphic coordinates, let \(\alpha,\beta\) be their unnormalized conormals. Coordinate changes are smooth with bounded derivatives on the smaller box, so the established Sobolev and antiholomorphic bounds persist. Define
\[
\theta=\frac{|\alpha\wedge\beta|}{|\alpha|\,|\beta|}.
\tag{17}
\]
At the given point \(\theta>0\). Continuity therefore gives a smaller neighborhood with \(\theta\ge\kappa>0\). The extended intersection line is \(L=\ker\alpha\cap\ker\beta\).

In a holomorphic frame, form the complex cross-product vector \(v\) from \(\alpha\wedge\beta\); thus \(\alpha(v)=\beta(v)=0\). For a fixed smooth Hermitian metric, the projection onto \(\mathbb Cv\) is a smooth function of the nonzero vector \(v\). Differentiating this expression yields
\[
|D\pi|\le C\theta^{-1}
\bigl(1+|D\alpha|+|D\beta|\bigr).
\tag{18}
\]
Here \(|\alpha|\) and \(|\beta|\) have positive lower bounds and finite upper bounds on the graph box. The constant term allows derivatives of the fixed metric and coordinate frame. The Sobolev chain rule on the region where \(\theta\ge\kappa\) proves (15).

Apply Beltrami smoothing to both motions as in (9), giving smooth conormals \(\alpha_n,\beta_n\) with uniform convergence and the preceding uniform derivative bounds. For large \(n\), their angle is at least \(\kappa/2\). Their cross products \(v_n\) are nonzero, so their orthogonal projections \(\pi_n\) are smooth and exact rank one. Equation (18) proves the energy bound and continuity of the projection formula proves uniform convergence.

The CR defect uses fewer derivatives. In a flat Hermitian frame, \(\pi_n=v_nv_n^*/|v_n|^2\), and
\[
(I-\pi_n)\bar\partial\pi_n
=\frac{(I-\pi_n)(\bar\partial v_n)v_n^*}{|v_n|^2}.
\tag{19}
\]
For a varying smooth metric the same cancellation removes the terms proportional to \(v_n\); bounded metric coefficients suffice for the resulting norm estimate. Since \(v_n\) is a holomorphic polynomial in the coefficients of \(\alpha_n,\beta_n\),
\[
|(I-\pi_n)\bar\partial\pi_n|
\le C\theta_n^{-1}
\bigl(|\bar\partial\alpha_n|+|\bar\partial\beta_n|\bigr)
\le C_\kappa.
\tag{20}
\]
This proves (16). The extensions agree with the original hypersurface tangents on the respective original plaque families, so their intersection agrees with the selected supported-pair direction. \(\square\)

The extended hypersurface leaves are holomorphic. At a uniformly transverse intersection their intersections are holomorphic curves, so the extension also supplies local curve plaques through every point of this smaller ambient neighborhood. This does not make the transverse dependence holomorphic: the CR defect in (20) is bounded, not proved to be zero.

## Countable carrier and finite approximation

**Corollary.** There are countably many Borel carrier sets \(A_j\subset U_j\) covering \(\mu\)-almost all of \(X\), with continuous ambient projection fields \(\pi^{(j)}\) on \(U_j\), such that
\[
\pi^{(j)}\in W^{1,p}_{\mathrm{loc}}(U_j)\quad(1<p<\infty),
\qquad \pi^{(j)}=\Pi\quad\mu\text{-almost everywhere on }A_j.
\tag{21}
\]
Each field has the smooth approximations and bounds of (16) on smaller neighborhoods.

**Proof.** Apply the theorem at the transverse supported-pair points supplied by the accepted geometric exhaustion. Use the countable selected graph families, inner graph boxes, angle levels \(\theta\ge1/m\), and countable neighborhood subcovers. These produce countably many Borel descriptions; the completed-measure carrier can be replaced by a Borel representative after discarding a null set. The accepted uniqueness of the supported intersection germ identifies the resulting line with \(\ell\) on each selected carrier. \(\square\)

This is a statement about a countable full-measure carrier. On overlaps, \(\pi^{(i)}\) and \(\pi^{(j)}\) agree wherever both describe the actual supported carrier. They need not agree on the rest of \(U_i\cap U_j\), because the holomorphic-motion extension fills transverse gaps noncanonically relative to the other graph family. In particular, (21) does not provide one Sobolev field on a neighborhood of \(\operatorname{supp}\mu\).

There is nevertheless a finite version useful for approximation. For every \(\eta>0\), choose finitely many mutually disjoint compact sets
\[
K_j\subset A_j\cap U_j,\qquad
\mu\!\left(X\setminus\bigcup_jK_j\right)<\eta.
\tag{22}
\]
To do this, first make the carrier sets disjoint in their countable order, retain finitely many carrying all but \(\eta/2\) of the mass, and then use inner regularity. Finitely many disjoint compact sets admit disjoint neighborhoods whose closures lie in their respective \(U_j\).

Choose smooth cutoffs \(\rho_j\), with disjoint supports in those neighborhoods and equal to one near \(K_j\), and take the local smooth projections \(\pi_n^{(j)}\) from (16). The globally smooth fields
\[
Q_{\eta,n}=\sum_j\rho_j\pi_n^{(j)}
+\left(1-\sum_j\rho_j\right)\frac I3
\tag{23}
\]
are Hermitian positive semidefinite of trace one. They are exact rank-one projections near every \(K_j\), with uniformly bounded CR defects there. For each fixed \(\eta\) and finite \(p\),
\[
\sup_n\|Q_{\eta,n}\|_{W^{1,p}(X)}\le C_{\eta,p}<\infty,
\qquad
\limsup_{n\to\infty}\|Q_{\eta,n}-\Pi\|_{L^2(\mu)}^2\le C\eta.
\tag{24}
\]
The energy bound follows from the local bounds and the fixed finite cutoffs; uniform convergence on the compact carrier pieces and boundedness elsewhere give the second assertion.

No bound for \(C_{\eta,p}\) as \(\eta\downarrow0\) follows from this argument. Also, the exceptional set in (22) is small for \(\mu\), not necessarily for ambient volume; hence (24) implies no global decay of the ambient idempotency or CR defects from [quotient-null-transverse-energy.md](quotient-null-transverse-energy.md).

## Remaining estimate

The local conditions in the preceding trace-promotion theorem now have a geometric source: on every fixed transverse supported-pair box, exact projection identity, convergence on its carrier, and all finite Sobolev bounds are automatic. The local CR defect has the explicit bounded expression (19)–(20). What is not established is its vanishing, a globally compatible choice of these extensions, or summability of the costs in (18) over an exhaustion of the measured carrier.

The quantitative denominator in that cost is the angle between the two extended hypersurface conormals. The accepted almost-everywhere transversality supplies a positive angle at each good point but does not supply an inverse-angle moment or a uniform flowbox margin. Moderation controls neighborhoods of ambient analytic sets; the angle here also depends on transverse holomorphic-motion data, so its small-value locus has not been identified as an ambient analytic sublevel set. Thus no inverse-angle estimate is inferred from moderation alone.

## Compatibility across carriers

The [supported-hypersurface barrier](quotient-null-barrier-energy.md) controls the entire current near each fixed supported pair, with integrated directional discrepancy \(O(r^{2+\delta})\). This complements the individual-carrier extensions above. It does not supply a tube-mass lower bound, a uniform exhaustion cost or agreement of ambient extensions away from the carriers.
