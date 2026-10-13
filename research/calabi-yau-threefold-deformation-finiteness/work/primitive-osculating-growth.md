# Growth after a primitive second-jet defect

Date: 2026-10-14. Status: a restriction on the third osculating space under an everywhere-rank-nine second-jet hypothesis. This note does not bound the primitive degree.

Subsequent result (2026-10-14): [finite-characteristic termination](primitive-characteristic-termination.md) separately bounds the entire everywhere-rank-nine branch. The osculating-rank restrictions below remain useful additional information.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold over \(\mathbf C\), and suppose

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12,
\qquad d=H^3>48.
\]

Use the complete embedding

\[
X\hookrightarrow\mathbf P(V^*)=\mathbf P^N,
\qquad V=H^0(X,H),
\qquad N=d/6.
\]

The last equality follows from Riemann–Roch and Kodaira vanishing. Assume that

\[
j^2:V\otimes\mathcal O_X\longrightarrow J^2(H)
\]

has rank nine at every point. Let \(r_s\) denote the generic vector-space rank of \(j^s\), so the generic projective dimension of the \(s\)-th osculating space is \(r_s-1\). Then the second Gauss map is finite. Moreover,

\[
\boxed{N\ge12\quad\Longrightarrow\quad r_3\ge12.}
\tag{1}
\]

Thus (1) applies when \(d\ge72\). The unique second-order relation also gives

\[
\boxed{r_3\le16.}
\tag{2}
\]

Neither bound requires nondegeneracy of the quadratic symbol. No constant-rank assumption on \(j^3\) or \(j^4\) is made.

## Finite second Gauss map

The constant-rank result in [A bounded twist for the second-jet defect](primitive-second-jet-defect.md) gives an exact sequence

\[
0\longrightarrow E\longrightarrow J^2(H)
\longrightarrow H^{a+1}\otimes P^{-1}\longrightarrow0,
\qquad a\in\{1,2\},
\tag{3}
\]

where \(P\) is torsion and \(E=\operatorname{im}(j^2)\) is a globally generated rank-nine vector bundle. Since \(K_X\simeq\mathcal O_X\), the principal-part filtration gives

\[
\det J^2(H)\simeq H^{10},
\qquad
\det E\simeq H^{9-a}\otimes P.
\tag{4}
\]

The quotient \(V\otimes\mathcal O_X\twoheadrightarrow E\) defines a morphism to the Grassmannian of rank-nine quotients of \(V\). After identifying quotients with their dual subspaces of \(V^*\), this is the second Gauss map \(\gamma_2\). Its pullback of the Plücker line bundle is \(\det E\), which is ample by (4). A positive-dimensional projective fiber would contain a curve on which this line bundle has degree zero. Therefore \(\gamma_2\) has finite fibers and, being proper, is finite onto its image.

This step uses the rank-nine hypothesis at every point. A merely generic rank-nine evaluation defines only a rational Gauss map, so the preceding ample-pullback argument does not automatically apply.

## Fundamental form convention

At a general point \(x\), let

\[
W_s(x)\subset\operatorname{Sym}^sT_x^*X
\]

be the vector space of degree-\(s\) fundamental forms. In particular,

\[
\dim W_s=r_s-r_{s-1}.
\tag{5}
\]

We use two standard facts from Pietro De Poi and Giovanna Ilardi, [On higher Gauss maps](https://arxiv.org/html/1504.02739), Corollary 3.5 and Theorem 3.6: the first derivatives of forms in \(W_{s+1}\) belong to \(W_s\), and the general fiber dimension of \(\gamma_s\) is the dimension of the common vector vertex of \(W_{s+1}\). Their setting is an irreducible complex projective variety, with these constructions at a general point; it does not assume full jet spanning.

Explicitly, define

\[
A_{s+1}(x)=\{v\in T_xX:\partial_vF=0
\text{ for every }F\in W_{s+1}(x)\}.
\tag{6}
\]

Then \(\dim A_{s+1}\) is the general fiber dimension of \(\gamma_s\). If it is positive, the associated projective common vertex is \(\mathbf P(A_{s+1})\), of dimension \(\dim A_{s+1}-1\). Consequently finiteness of \(\gamma_2\) gives

\[
A_3(x)=0.
\tag{7}
\]

We will also use the following consequence with the zero space included. If \(W_{s+1}=0\) generically, the differential of \(\gamma_s\) vanishes generically. In characteristic zero its image is a point. The osculating space is then one fixed \(\mathbf P^{r_s-1}\) on a dense open set. Each point of that open set belongs to its own osculating space, so

\[
X\subset\mathbf P^{r_s-1}.
\tag{8}
\]

For a nondegenerate complete embedding, (8) is impossible if \(r_s-1<N\). This explains why vanishing of the next fundamental form cannot simply be treated as harmless termination of growth.

## Span of a divisor

Let \(D\subset X\) be an irreducible divisor. Its numerical class is \(mH\) for an integer \(m\ge1\), because \(H^2D>0\). Hyperplanes containing \(D\) correspond, under the complete embedding, to

\[
H^0(X,H-D)\subset V.
\]

If \(m>1\), the line bundle \(H-D\) has negative intersection with \(H^2\) and has no nonzero section. If \(m=1\), it is numerically trivial. Any nonzero section then has an effective, numerically trivial zero divisor, which must be empty; the section trivializes the line bundle. Thus in both cases

\[
h^0(X,H-D)\le1,
\qquad
\boxed{\dim\langle D\rangle\ge N-1.}
\tag{9}
\]

In particular, if \(r_s\le N-1\), the rational map \(\gamma_s\) cannot have a general two-dimensional fiber. Indeed, the closure of an irreducible component of such a fiber is a divisor. On the domain of the map the component lies in the fixed osculating \(\mathbf P^{r_s-1}\), and its closure lies there too. This contradicts (9), since \(r_s-1\le N-2\). A three-dimensional general fiber would make the map constant and is excluded by (8).

This argument concerns general fibers on the domain of a rational map. It requires no extension of \(\gamma_s\) across its indeterminacy locus.

## Third-order growth

Assume \(N\ge12\), and suppose for contradiction that \(r_3\le11\). Since \(r_2=9\), equation (5) gives

\[
\dim W_3\le2.
\tag{10}
\]

The case \(W_3=0\) contradicts (7). Consider any nonzero quartic \(F\in W_4\). Its first derivatives span a subspace of \(W_3\), so their span has dimension at most two. For a homogeneous polynomial over characteristic zero, the dimension of its derivative span equals the number of essential variables: a constant directional derivative vanishes exactly along directions that can be omitted after a linear change of coordinates.

If \(F\) has two essential variables, its derivative span has dimension two and therefore equals \(W_3\). All cubics in \(W_3\) then depend on the same two variables. The remaining tangent direction belongs to \(A_3\), contradicting (7). Hence every nonzero element of \(W_4\) has one essential variable and is a scalar multiple of a fourth power of a linear form.

A vector space consisting entirely of such fourth powers has dimension at most one. To see this, two independent fourth powers must have independent linear forms, and their sum has two essential variables. We have therefore reduced to

\[
W_4=0
\quad\text{or}\quad
W_4=\mathbf C\ell^4
\quad\text{for some nonzero }\ell\in T_x^*X.
\tag{11}
\]

If \(W_4=0\), equation (8) puts \(X\) in a fixed \(\mathbf P^{r_3-1}\), contrary to \(r_3-1\le10<N\). In the second case, \(A_4=\ker\ell\) has dimension two. Thus \(\gamma_3\) has general fiber dimension two. Its general fiber closes to a divisor contained in \(\mathbf P^{r_3-1}\), again impossible by (9), since

\[
r_3-1\le10<N-1.
\]

Both cases contradict the assumptions. This proves \(r_3\ge12\).

## Upper bound from the symbol

At a general point, the unique relation among second derivatives has a nonzero quadratic symbol

\[
q\in\operatorname{Sym}^2T_xX.
\]

The symbol is nonzero because very ampleness makes the first-jet evaluation surjective: a second-jet relation with zero quadratic symbol would give a nonzero relation among first jets. It annihilates the five-dimensional space \(W_2\subset\operatorname{Sym}^2T_x^*X\) under the natural pairing. The derivative inclusion \(\partial_vW_3\subset W_2\) for every \(v\) gives

\[
q(\partial)\partial_vF=0
\quad(F\in W_3).
\]

Since constant-coefficient derivatives commute, the linear polynomial \(q(\partial)F\) has every first derivative zero; it is therefore zero. Thus

\[
W_3\subset\ker\!\left(
q(\partial):\operatorname{Sym}^3T_x^*X\longrightarrow T_x^*X
\right).
\tag{12}
\]

For every nonzero \(q\), this contraction is surjective. Indeed, under the natural perfect symmetric-power pairings, its transpose is multiplication by \(q\):

\[
T_xX\longrightarrow\operatorname{Sym}^3T_xX,
\qquad v\longmapsto qv.
\]

This map is injective because the symmetric algebra of \(T_xX\) is an integral domain. Thus the kernel in (12) has dimension \(10-3=7\), and (5) yields

\[
r_3=9+\dim W_3\le9+7=16.
\]

## Limitation

For \(d\ge72\), the everywhere-rank-nine branch has \(12\le r_3\le16\). These are restrictions on generic osculating growth. They neither imply that the third-jet map has constant rank or spans all third jets, nor bound \(N=d/6\). In particular, this note does not remove the surviving positive-twist second-jet defect and does not settle deformation finiteness.
