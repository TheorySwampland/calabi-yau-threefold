# A bounded stable mark and the remaining residual contact

Date: 2026-10-28. Status: new boundedness results inside the actual common-point ideal-kernel sector, awaiting independent review. This continuation uses the actual proper correspondence and the actual extension deformation family. It introduces no substitute local model and does not alter earlier notes.

## Result and exact scope

Retain the full ideal-Fourier–Mukai hypotheses. Thus \(X,Y\) are smooth strict projective Calabi–Yau threefolds,

\[
P=I_{\mathcal Z},\qquad
\Theta:D^b(X)\xrightarrow{\sim}D^b(Y),\qquad
M_x=\Theta(\mathcal O_x),
\tag{M1}
\]

and \(e:\mathcal Z\to Y\) is the actual proper flat family of connected reduced nodal source curves \(C_y\), smooth in general. Every original curve contains the fixed common point \(x_0\). The parameter pairs \((Y,H)\) are bounded, and the ordinary transposed curves have class \(\gamma\) and one of finitely many polynomials

\[
dn-b,\qquad d=H\gamma\le K,\qquad1\le b\le49.
\tag{M2}
\]

The preceding point-algebra note showed that the marked mixed-Hom module, rather than the unmarked exterior point algebra, reconstructs the incidence and its relative node \(T^1\). Two new actual-sector mechanisms now give partial bounds for that marking.

**Stable-mark theorem.** The original genus satisfies \(2\le g\le G\). The coarse stabilization maps \(Y\to\overline M_g\) form a bounded family, and a fixed Cartier multiple of their total stable discriminant has uniformly bounded degree in the original \(H\)-frame. Hence every original node that survives iterative rational-tail pruning has uniformly bounded symbolic normal smoothing order. Rational bridge chains are included: their parameters multiply under stabilization.

**Extension-space theorem.** Let the full noncommon support \(S\) be smooth integral, let the nonempty residual curve meet it properly, and suppose the actual tangent system has a nonzero moving part. If

\[
\rho=\dim\operatorname{Ext}^1_Y(I_C(-S),\mathcal O_S(-A))=2,
\tag{M3}
\]

then the remaining horizontal zero-Hessian fixed components also have bounded negative square. Thus this proper-residual moving-pencil sector is bounded without an additional node-order hypothesis.

The supporting proofs are [source-marked-presentation.md](source-marked-presentation.md) and [source-residual-integrability.md](source-residual-integrability.md). The stable-mark theorem gives a finite-type presentation of part of the actual marked data; it does not bound every unstable expansion or the complete kernel embedding.

## The bounded Hilbert incidence supplies the stable mark

The actual ordinary source Hilbert map identifies a dense open of \(X\) with an open of a three-dimensional component \(Z\) in the relative Hilbert scheme of curves with the polynomials (M2). Let

\[
\mathscr W\subset Z\times Y
\tag{M4}
\]

be the restricted universal curve. The pairs \((Z,\mathscr W\to Y)\) occur in finite-type families. Over the ordinary open, this incidence is the actual \(\mathcal Z\), so \(\mathcal Z\) and \(\mathscr W\) are birational over \(Y\).

For general \(y\), the smooth original \(C_y\) is the smooth projective normalization of the integral generic curve of \(\mathscr W\to Y\). Flattening the bounded evaluation families gives finitely many fiber Hilbert polynomials. Normalization genus is no larger than arithmetic genus, so

\[
g\le G
\tag{M5}
\]

uniformly. This bounds the genus of the original curves, not only the already bounded genus \(b+1\) of the transposed curves.

The lower bound uses the actual common point. At a general smooth \(C=C_y\), the injective three-dimensional Hilbert family and full faithfulness give \(h^0(N_{C/X})=3\). Every one of these normal sections vanishes at \(x_0\). Their pairwise wedges are sections of \(\omega_C\) vanishing at least twice at \(x_0\). If \(g\le1\), all wedges vanish, so the complete section space lies in a saturated line subbundle \(L\subset N_{C/X}\). Then \(h^0(L)=3\) and every section vanishes at \(x_0\), impossible on a rational or genus-one smooth curve. Therefore

\[
\boxed{2\le g\le G.}
\tag{M6}
\]

The proper nodal family has a unique stabilization \(\mathcal Z^{\mathrm{st}}\to Y\), compatible with base change. Normalize the generic curves in (M4), spread them over dense opens of the bounded \(Y\)'s, and take their coarse moduli maps to the projective \(\overline M_g\). These are specified finite-type rational maps. Their actual extensions are the stabilization maps.

A graph-closure argument bounds these extensions: close the graph of the specified rational map, stratify until its fibers are the closures of the open graphs, and retain those fibers whose proper projection to \(Y\) is an isomorphism. Noetherian induction gives finitely many graph families. This does not assert that all morphisms from bounded threefolds to \(\overline M_g\) are bounded; the generic maps here come from (M4).

The total boundary line of the stable-curve stack descends to its coarse space after one fixed power, since the proper finite-type stack has bounded finite stabilizers. Pulling that line and its canonical section back through the bounded graphs gives an effective divisor

\[
\Delta_Y=m\Delta_{\mathrm{st}},
\qquad H^2\Delta_Y\le D_0
\tag{M7}
\]

for uniform positive integers \(m,D_0\). The [supporting note](source-marked-presentation.md#stabilization-and-bounded-extension-of-its-coarse-map) gives the full graph lemma and the precise stabilization and descent references.

No source model, inverse generator, or family of all birational completions is assumed bounded in this argument. Only the bounded ordinary Hilbert incidence and the existence of the actual proper nodal family are used.

## Stabilization bounds retained node orders

Let \(R\subset Y\) be an integral parameter curve along which a specified original node is fixed. Work at its generic point and use the exceptional valuation of the blowup of \(R\); this measures the generic symbolic normal order in the smooth target.

After passing to the resulting DVR, remove rational tails iteratively from the special fiber. A remaining node either survives stabilization or belongs to a chain of rational bridges. Contracting a bridge with node parameters \(t_1,t_2\) gives

\[
s=u\,t_1t_2
\tag{M8}
\]

with \(u\) a unit. Along a chain, the stabilized parameter is the product of its node parameters. Their valuations are therefore summands of a stabilized discriminant valuation.

An effective divisor of bounded \(H\)-degree has bounded multiplicity at a general point of any integral curve. Equations (M7)–(M8) consequently give

\[
\boxed{\operatorname{ord}_R(t)\le D_0}
\tag{M9}
\]

for every original node remaining after that pruning. This is an order bound on the actual original smoothing parameter, not merely a bound on the number of nodes.

A node erased during rational-tail pruning is different. Its parameter need not occur in (M8). In particular a side-tail attached to a bridge can map to a stable node while its own parameter remains invisible. The condition is survival after pruning, not simply having a stable node as final image.

If the general original \(C_y\), for \(y\in R\), is integral, it has no rational tail to remove. Its genus is at least two, so (M9) applies. Thus any order escape relevant to the pencil argument must occur in the reducible original-fiber boundary and at a node removed with an unstable rational tail.

## The actual normal-pencil boundedness consequence

Let the full \(S\) be normal integral with nonzero tangent system. A general actual tangent divisor has fixed and moving Weil parts \(A=F+M\), with

\[
HA+HC=d,\quad
\lambda=\mathcal O_S(S+A)\text{ nef},\quad
0\le b_A=-\chi(\mathcal O_A)\le b,
\quad
S\gamma=2b_A-A^2+SC.
\tag{M10}
\]

For a reduced fixed component \(R\not\subset C\), the specified source point is a node of every original curve over \(R\), and its exact smoothing line is \(\mathcal O_R(A-D_R)\), where \(D_R=C\cap R\) is finite Cartier. These are the actual nodes to which (M9) applies.

Suppose first that \(C\) meets \(S\) properly and that, for every fixed \(R\), this node survives rational-tail pruning at general \(y\in R\). The [symbolic-jet theorem](source-pencil-discriminant.md#result), with \(k_0=D_0\), gives

\[
A^2\ge-a(D_0)K.
\tag{M11}
\]

The complete-system surface-image case is already bounded. Otherwise \(SC\le K+2\), and the normal nef shift gives

\[
\boxed{H^2S\le
18K^2\bigl(3K+2b+K+2+a(D_0)K\bigr).}
\tag{M12}
\]

This closes the corresponding normal proper-residual pencil sector even when every quadratic parameter Hessian under consideration is zero: higher order is now bounded by the actual stabilized family. General integrality of the original fibers over all its fixed components is a sufficient, stronger hypothesis.

There is a parallel consequence for a whole contained Cartier residual curve. The [contained-residual normal-data theorem](source-pencil-residual.md#the-contained-residual-conormal-data-are-bounded) bounds \(AR\) for fixed components lying in \(C\), independently of a node identification there. If every fixed component outside \(C\) satisfies the pruning hypothesis, combine those bounds with (M9)–(M11). This bounds \(A^2\), then \(S\), and then the full actual point objects. Containment of the **whole** residual curve as a Cartier divisor on normal \(S\) is retained; a mixed or merely Weil contained residual curve is not silently included.

## A second actual mechanism uses the extension family

Now specialize to full smooth integral \(S\), nonempty residual \(C\) meeting it properly, and a nonzero moving tangent part. The earlier reduction leaves a free moving pencil and coefficient-one horizontal fixed curves

\[
R\simeq\mathbf P^1,\qquad
j=MR\in\{1,2\},\qquad q_2=0.
\tag{M13}
\]

Let \(D_R=C\cap R\), \(\delta=\deg D_R\), and let \(E\le D_R\) be the finite divisor removed from the restriction of the divided tangent map to the source node plane. Put \(e=\deg E\). The exact Hessian calculation gives \(e\ge j\), and the two source branch lines split as

\[
P_R=U\oplus U',\qquad
U'\simeq\mathcal O_R(M-E),\qquad
\deg P_R=R^2+2-\delta.
\tag{M14}
\]

If the fixed-endpoint extension space in (M3) has dimension two, its projective line of extensions gives an immersed source branch \(\Gamma_e\) through \(x\). The tangent map is injective: a first-order trivialization of a middle extension preserves its intrinsic torsion and changes the fixed endpoints only by their scalar automorphisms, so a nonzero projective extension tangent cannot disappear.

Every point of that source branch has the same full torsion support \(S\), so \(\Gamma_e\times S\subset\mathcal Z\). Its tangent is annihilated by the full tangent system, and is an actual node branch for every parameter on \(R\). Therefore the kernel branch \(U\) in (M14) is a constant source line. Comparing determinants gives

\[
\boxed{R^2=j-e-2+\delta\ge j-2.}
\tag{M15}
\]

Thus a negative component has \(j=1\) and \(-R^2\le1\); \(j=2\) contributes no negative square. The other fixed-component contributions were already bounded. The [integrability note](source-residual-integrability.md#an-extension-curve-supplies-the-kernel-branch) completes the aggregate support bound in this \(\rho=2\), nonzero-moving, proper-residual sector.

No stabilization hypothesis is needed for (M15). Accordingly, an escape in the remaining smooth proper-residual moving-pencil case must have

\[
\rho=1.
\tag{M16}
\]

This is a full fixed-endpoint extension condition, rather than just the dimension of the point object's self-Ext group.

## A constant complementary branch has a constrained ordinary alternative

There is further information when \(e=j\) in (M14). Then \(U'\) is a constant line in the fixed source tangent space. Properness of \(R\) and nodality over every point of \(R\) promote this to an actual fixed source curve. Choose a fixed source coordinate nonzero on that line; it parametrizes the chosen node branch. Every higher branch coefficient is a regular function on the complete \(R\), hence constant. The common formal branch is therefore an irreducible algebraic curve component

\[
\Gamma\subset C_y\qquad(y\in R).
\tag{M17}
\]

If it supplies both source branches, the node plane is constant and \(R^2=\delta-2\) is already bounded below. Otherwise \(\Gamma\) is smooth at \(x\) and supplies only the complementary branch.

A precise specialization lemma prevents this branch from lying in the nonflat locus \(\Sigma\). Along a source arc generically in \(\Sigma\), close the generic divisorial fiber in \(Y\) over the arc DVR. Its special Cartier divisor is supported on the full integral multiplicity-one \(S\), and containment in the actual special incidence forces its multiplicity to be exactly one. The two incidence equations share its moving Cartier factor. Differentiating shows that the arc tangent lies in \(\ker V\). This contradicts the nonzero divided tangent value of the complementary branch.

It follows that generic nearby \(z\in\Gamma\) are ordinary points, with \(D_z\) containing \(R\) as a component. The first-order flat limit shows that this component has multiplicity one. The original curves are smooth along the nearby fixed branch away from \(x\), uniformly over proper \(R\); their restricted source conormal is the constant two-dimensional annihilator of \(T_z\Gamma\). Hence

\[
\mathcal O_R^{\oplus2}\longrightarrow N_{R/Y}^{\vee}
\tag{M18}
\]

is generically invertible, with determinant of degree two. Dualizing bounds the two splitting degrees of \(N_{R/Y}\) above by zero, while their sum is \(-2\). Thus

\[
\boxed{N_{R/Y}\simeq\mathcal O(-1)^{\oplus2}
\quad\text{or}\quad\mathcal O\oplus\mathcal O(-2).}
\tag{M19}
\]

The contact divisor also satisfies \(\delta\le2\): the source derivatives along the fixed tangent branch vanish on \(R\), so its divided determinant is a nonzero section of \(\mathcal O_R(A-R)\), of degree two, vanishing along \(D_R\). Consequently the only contact pairs in this alternative are

\[
(j,\delta)=(1,1),(1,2),(2,2).
\tag{M20}
\]

These ordinary transposed curves are reducible. The retained integrality theorem concerns general ordinary points; it does not exclude a whole source curve lying in the ordinary reducible locus. No stronger integrality assertion is used here. Details of the properness, Cartier specialization, and contact arguments are in [source-residual-integrability.md](source-residual-integrability.md).

## The marked presentation still missing

The stabilized presentation is genuinely finite type and supplies the required order bound for every node retained in the semistable core. It does not bound the original contraction

\[
\mathcal Z\longrightarrow\mathcal Z^{\mathrm{st}}
\]

or the embedding of its unstable rational tails into the unknown source \(X\). Those are additional marks of the original ideal-kernel mixed module. A bounded coarse stabilization map cannot be substituted for the full marked correspondence.

The unresolved smooth proper-residual moving configuration is now more specific: a unique fixed-endpoint extension, a horizontal coefficient-one rational fixed curve, zero quadratic Hessian, and a specified node that is removed by rational-tail pruning if its order escapes the stable bound. If \(e=j\), it additionally gives the ordinary rational two-contact component (M19)–(M20). If \(e>j\), the complementary branch line has strictly negative degree and need not integrate to a fixed source curve.

The separate fully fixed zero-charge case \(M=0\), \(b_A=0\), remains outside the free-pencil extension argument. General singular active pencil components and general non-Cartier or mixed residual curves retain their earlier hypotheses and corrections.

Thus the new actual-sector bound covers the stable part of the marked presentation and the two-dimensional extension branch. A universal bound for the unstable tail contraction/embedding data, or an actual exclusion of the remaining tail-node configuration, is still needed. No bounded universal source or unrestricted deformation-finiteness theorem has been assumed or proved.
