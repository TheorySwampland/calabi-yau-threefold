# Transverse Schwarzian obstruction

## Result

Let \(X\) be a smooth simply connected projective Calabi–Yau threefold, and let \(\mathcal F\subset T_X\) be a saturated rank-two foliation. Write \(N\) for its normal line bundle. The residual case considered here has

\[
K_{\mathcal F}=N,\qquad N\text{ nef},\qquad
\nu(N)=1,\qquad \kappa(N)=-\infty,
\]

and the preceding [negative-twist argument](nef-extension-bott.md) gives

\[
H^q(X,N^m)=0\qquad(m\ne0,\;0\le q\le3).
\tag{1}
\]

Put \(Z=\operatorname{Sing}(\mathcal F)\) and \(U=X\setminus Z\); here every singular component, including isolated points, is removed. The new conclusions are:

* \(H^0(X,\mathcal F^*\otimes N^{-m})=0\) for every \(m\ge1\).
* Vanishing of the ordinary holomorphic Schwarzian class in \(H^1(U,N^{-2})\) automatically supplies a holomorphic transverse projective structure on \(U\). No separate basicness hypothesis is needed.
* More generally, let \(P\) be an effective divisor with invariant support. If \(P\cdot H^2<N\cdot H^2\) for some ample \(H\), vanishing of the class after passage to \(H^1(U,N^{-2}(P))\) supplies a meromorphic transverse projective structure on \(X\).
* The ordinary class can be explicitly nonzero at a linear Kupka singularity which already admits a meromorphic transverse affine structure. Thus the holomorphic obstruction on \(U\) must be distinguished from the meromorphic existence problem.

The derivations below are complete pending independent review. They do not establish the required Schwarzian vanishing. In particular, they do not prove that the residual foliation is transversely projective. The previous [projective-branch exclusion](foliation-modular-exclusion.md) turns the third statement into a conditional exclusion, without supplying its missing premise.

## Negative twist

The tangent sheaf \(\mathcal F\) is reflexive: it is the kernel of a morphism from a locally free sheaf to a torsion-free sheaf. For a reflexive sheaf of rank two, the usual alternating pairing gives

\[
\mathcal F^*\otimes\det\mathcal F\simeq\mathcal F.
\]

This identity holds on the locally free locus and extends by reflexivity. Since \(K_X\simeq\mathcal O_X\) and \(\det\mathcal F=N^{-1}\), it yields

\[
\mathcal F^*\otimes N^{-m}
\simeq\mathcal F\otimes N^{1-m}
\hookrightarrow T_X\otimes N^{1-m}.
\tag{2}
\]

For \(m=1\), a nonzero section would be a nonzero global vector field. The Calabi–Yau volume form identifies such a field with a holomorphic two-form, whereas \(H^0(X,\Omega_X^2)=0\).

For \(m\ge2\), a nonzero section of the right-hand side of (2) would give a nonzero map

\[
N^{m-1}\longrightarrow T_X.
\]

Restrict to a sufficiently general complete-intersection curve with class a positive multiple of \(H^2\), avoiding the relevant codimension-two sets. The cotangent bundle restricts to a nef bundle with degree zero; consequently its dual has no positive-degree line subbundle. The proposed map has positive degree because \(N\) is nef and numerically nontrivial. This is impossible. The generic-nef input is Miyaoka's theorem, stated as [Campana–Peternell, Theorem 1.2](https://www.numdam.org/item/10.24033/bsmf.2599.pdf).

We have therefore proved

\[
\boxed{H^0(X,\mathcal F^*\otimes N^{-m})=0\quad(m\ge1).}
\tag{3}
\]

The same argument with a divisor \(P\) gives the useful numerical version

\[
P\cdot H^2<(m-1)N\cdot H^2
\quad\Longrightarrow\quad
H^0(X,\mathcal F^*\otimes N^{-m}(P))=0.
\tag{4}
\]

Indeed, a section would give \(N^{m-1}(-P)\to T_X\) with positive ample degree. Formula (4) requires no invariance assumption on \(P\); invariance will enter only when differentiating a meromorphic projective connection.

## Ordinary Schwarzian class

Choose a foliated atlas on \(U\), with local transverse coordinates \(z_i\). On an overlap write

\[
z_i=f_{ij}(z_j).
\]

Use the classical Schwarzian convention

\[
S(f)=\frac{f'''}{f'}-\frac32\left(\frac{f''}{f'}\right)^2.
\]

The chain rule makes

\[
c_{ij}=S(f_{ij})(dz_j)^2
\tag{5}
\]

a Čech cocycle with coefficients in \(N^{-2}|_U\). Denote its class in ordinary coherent-sheaf cohomology by

\[
s_{\mathcal F}\in H^1(U,N^{-2}).
\tag{6}
\]

This is the image of the basic Schwarzian obstruction after forgetting basicness. The distinction matters: the ordinary sheaf \(N^{-2}\) permits coefficients varying along leaves. The standard basic obstruction and its relationship with the Bott class are discussed in [Asuke, Definition 4.15 and the paragraph following it, pp. 37–38](https://www.ms.u-tokyo.ac.jp/preprint/pdf/2005-33.pdf).

Suppose \(s_{\mathcal F}=0\). There are holomorphic local sections

\[
p_i=q_i(dz_i)^2
\]

such that \(p_j-p_i=c_{ij}\). A priori the functions \(q_i\) can depend on leaf coordinates. Apply the Bott partial connection along \(\mathcal F\) to these equations. Both \((dz_i)^2\) and the cocycle (5) are horizontal, so the local derivatives glue to

\[
\nabla_{\mathcal F}p
\in H^0\bigl(U,\mathcal F^*\otimes N^{-2}\bigr).
\tag{7}
\]

The sheaf in (7) is the restriction of a reflexive sheaf on \(X\). Since \(Z\) has codimension at least two, its section extends to \(X\), and (3) makes it zero. Thus every \(q_i\) is constant along leaves.

Now solve the one-variable Schwarzian equation locally on each transversal. The transformation rule for the \(q_i\) and the Schwarzian chain rule ensure that the resulting transverse first integrals differ by Möbius transformations. This is a holomorphic transverse projective structure on \(U\).

Conversely, a holomorphic transverse projective structure makes the basic Schwarzian obstruction, and hence its ordinary image (6), vanish. Therefore in this setting

\[
\boxed{s_{\mathcal F}=0
\iff \mathcal F|_U\text{ has a holomorphic transverse projective structure}.}
\tag{8}
\]

The implication from ordinary vanishing to basic vanishing is the additional information furnished by (3).

## Invariant pole

Let \(P\ge0\) be a Cartier divisor whose reduced support is invariant under \(\mathcal F\), and assume

\[
P\cdot H^2<N\cdot H^2
\tag{9}
\]

for some ample \(H\). Consider the image

\[
s_{\mathcal F,P}\in H^1(U,N^{-2}(P)).
\]

If this image vanishes, the preceding construction gives sections \(p_i\) with poles bounded by \(P\). Invariance ensures that a leafwise derivation preserves their pole order: if \(a=0\) locally defines an invariant component, then \(v(a)\in(a)\) for every local \(v\in\mathcal F\). Hence (7) is replaced by

\[
\nabla_{\mathcal F}p
\in H^0\bigl(U,\mathcal F^*\otimes N^{-2}(P)\bigr)
=H^0\bigl(X,\mathcal F^*\otimes N^{-2}(P)\bigr)=0,
\]

where the final equality follows from (4) and (9). The meromorphic connection is therefore basic. Away from \(P\), the local Schwarzian equations define a transverse projective atlas; along \(P\), their coefficients give the usual meromorphic projective connection. This is a meromorphic transverse projective structure on \(U\).

It also defines one on \(X\): choose rational defining data for \(\mathcal F\) and a rational transverse vector field to express the connection as a meromorphic projective connection matrix on \(U\). Its coefficient forms extend meromorphically across \(Z\) by Hartogs, and its structure equations persist. Thus

\[
\boxed{\begin{gathered}
P\text{ effective with invariant support},\quad
P\cdot H^2<N\cdot H^2,\quad s_{\mathcal F,P}=0\\
\Longrightarrow\quad
\mathcal F\text{ is meromorphically transversely projective on }X.
\end{gathered}}
\tag{10}
\]

No vanishing theorem for \(H^1(U,N^{-2}(P))\) has been established here. If the support is not invariant, leafwise differentiation can increase the pole order, so (9) alone is insufficient.

## Linear Kupka model

There is a concrete reason that (1) cannot replace the missing premise in (8) or (10). On a bidisc with coordinates \((x,y)\), consider

\[
\omega=x\,dy-\lambda y\,dx,\qquad \lambda\ne0.
\tag{11}
\]

The origin is the only singular point. The normal line is locally trivial, and its dual generator maps to \(\omega\). On \(\{x\ne0\}\) take the local transverse functions

\[
z=yx^{-\lambda},
\]

and on \(\{y\ne0\}\) take

\[
t=xy^{-1/\lambda}.
\]

Branches differ by nonzero constant multiplication, so each family defines a holomorphic transverse affine structure on its entire open set. On the overlap,

\[
t=z^{-1/\lambda},\qquad
S(t)(dz)^2
=\frac{1-\lambda^{-2}}{2}\frac{(dz)^2}{z^2}
=\frac{1-\lambda^{-2}}{2x^2y^2}\,\omega^2.
\tag{12}
\]

Here \(\omega^2\) denotes the corresponding generator of \(N^{-2}\), via the conormal inclusion. The two open sets are Stein. In their Čech description of

\[
H^1(\Delta^2\setminus\{0\},\mathcal O),
\]

the Laurent monomial \(x^{-2}y^{-2}\) is nonzero: a holomorphic function on \(\{x\ne0\}\) has no negative \(y\)-powers, and one on \(\{y\ne0\}\) has no negative \(x\)-powers. Their difference cannot produce that coefficient. Consequently the ordinary class represented by (12) is nonzero exactly when

\[
\lambda\ne\pm1.
\tag{13}
\]

The two exceptional values have a direct interpretation. At \(\lambda=1\), the map \((x,y)\mapsto[y:x]\) is a projective transverse submersion off the origin. At \(\lambda=-1\), the holomorphic function \(xy\) is a transverse submersion there. The latter is not Kupka, since \(d\omega=(1+\lambda)dx\wedge dy=0\). The former is the radial model and is not canonical: in the blowup chart \(x=u,y=uv\), its pullback is \(u^2dv\), so saturation and the surface canonical-bundle formula give foliation discrepancy \(-1\). Thus a linear canonical Kupka model has the nonzero obstruction (12).

Nevertheless, every model (11) is meromorphically transversely affine, because

\[
\frac{\omega}{xy}=\frac{dy}{y}-\lambda\frac{dx}{x}
\]

is closed. The affine structure is allowed poles along the two separatrices. This example demonstrates the difference between holomorphic projective structure on the full regular locus and meromorphic projective structure with divisorial poles. It also supplies the identical obstruction along a singular curve by taking the product with a disc.

## Remaining obstruction

By (1), the localization sequence gives an isomorphism

\[
H^1(U,N^{-2})\simeq H^2_Z(X,N^{-2}).
\tag{14}
\]

In particular, the new class can survive entirely as local cohomology supported on the singular set. Formula (12) exhibits such a class at a model curve; canonical singularities and even local analytic linearity do not force it to disappear. This is not a scalar Chern-number obstruction.

The recent transverse-jet formalism does not supply an automatic bypass. [Fazoli, Corollary 5.5](https://arxiv.org/pdf/2505.11662) characterizes transverse affine structures by horizontal splittings of the first Bott-jet sequence on the smooth locus. Theorem 5.9 characterizes second-order transverse differential equations by a projective structure together with a flat extension on a determinant line. Theorem 6.11 starts with an existing transverse projective structure before constructing a singular one from a meromorphic section of its prolongation. None of these statements proves that the required splitting or equation exists for this singular residual foliation.

The remaining target is therefore specific: produce a vanishing of \(s_{\mathcal F,P}\) with controlled invariant poles, or construct the meromorphic projective structure by another mechanism. The acyclicity of all nonzero powers of \(N\), by itself, establishes neither step.
