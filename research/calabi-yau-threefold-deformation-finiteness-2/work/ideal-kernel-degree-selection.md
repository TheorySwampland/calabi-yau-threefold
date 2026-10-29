# Ideal-kernel degree selection

Author: Lacia. Date: 2026-10-28. Status: actual eligible-kernel transport, a class-dependent degree selector, an original-parameter fibration theorem, and conditional vertical-support control; independent review pending. No universal degree bound or unrestricted partner finiteness is claimed.

## Result

The degree question can be posed using representatives of source deformation classes. It need not bound every Fourier–Mukai equivalence. The [degree-normalization companion](ideal-kernel-degree-normalization.md) proves that the actual eligible incidence ideal survives local deformation of the target. Consequently each fixed source deformation class has a bounded-degree eligible representative wherever it occurs over a bounded target family, with a bound \(K_\alpha\) depending on that class. One very general target represents every occurring class and degree. Uniformity across the classes remains open.

The other remaining interface in the [no-common-point theorem](no-common-point-kernel-bound.md) also becomes more precise. In its higher-rank genus-two surface-quotient case, the [quotient companion](ideal-kernel-genus-two-quotient.md) proves an actual morphism on the original parameter threefold:

\[
f:Y\longrightarrow\mathbf P^1,
\qquad H^2F\le d^2/2.
\tag{1}
\]

Here \(F\) is a general abelian surface fiber and \(d\) is the ordinary transposed curve degree. All curve-class-null primes are vertical and belong to a bounded family when \(d\) is bounded. Purity and simplicity bound every actually extracted whole-fiber part of a regular full support. With a supplied uniform nef shift, they bound a full vertical regular support, including its multiplicities.

The induced quotient on the original source \(X\) remains rational. Horizontal supports and supports without a regular full tangent section are not included in that vertical completion.

## The eligible representative is retained

An eligible datum means the actual equivalence

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad p:\mathcal Z\to X,
\quad e:\mathcal Z\to Y,
\tag{2}
\]

with \(X,Y\) smooth strict projective Calabi–Yau threefolds, \(e\) flat with connected reduced nodal curve fibers and smooth general fiber, no common source point, and smooth geometrically integral generic transpose. Its ordinary degree is \(d=HD_x>0\) in the supplied very ample target frame.

Fix a smooth projective target family \(\mathscr Y\to T\), with \(T\) irreducible of finite type. The kernel-deformation theorem of [Morimura, §§3.3–3.4 and Theorem 4.1](https://arxiv.org/pdf/2203.04901v1) extends a specified Fourier–Mukai kernel over common smooth projective versal deformations of strict Calabi–Yau varieties of dimension greater than two. Pullback from that common chart gives local transport along the prescribed target family after étale localization.

The companion proves the additional eligibility steps. After shrinking, the deformed perfect kernel is a flat torsion-free rank-one sheaf with trivial determinant on each product. A fiberwise nonzero augmentation into the trivial line recovers its actual relative incidence ideal. Properness allows simultaneous preservation of the flat nodal original fibers, the empty common-point locus, and a nonempty smooth geometrically integral transposed open. The original source changes in a smooth projective family, and the degree stays constant.

Thus this operation changes the target and source within genuine families while retaining the whole eligible kernel. It is stronger than transporting a numerical class or a spherical pair. It does not lower the degree of the supplied kernel, and it does not extend an arbitrary generic equivalence across a missing boundary point.

## Selection for one source class

Let \(\alpha\) be one exact smooth projective deformation class of sources. Define

\[
U_{\alpha,K}=
\{t\in T:\text{some eligible datum over }Y_t
\text{ has source in }\alpha\text{ and }d\le K\}.
\tag{3}
\]

Actual eligibility-preserving transport makes every \(U_{\alpha,K}\) open. The sets increase with \(K\), and their union \(U_\alpha\) is the locus where this source class occurs. Noetherianity gives

\[
\boxed{U_{\alpha,K_\alpha}=U_\alpha}
\tag{4}
\]

for some finite \(K_\alpha\). Equivalently the minimum eligible degree

\[
\delta_\alpha(t)=
\min\{HD_x:\text{an eligible datum over }Y_t
\text{ has source in }\alpha\}
\tag{5}
\]

is upper semicontinuous and bounded on \(U_\alpha\). The representative at \(t\) may be a different member of \(\alpha\) from the initially supplied source. The statement does not claim that the original source varieties are isomorphic.

There are countably many source deformation classes and degrees, using projective Hilbert presentations. For each occurring pair \((\alpha,d)\), the locus admitting an eligible datum of exactly that degree is also open, because local transport preserves \(d\). Every nonempty such locus is dense in irreducible \(T\). Hence a very general complex point \(t_*\) lies in all of them:

\[
\boxed{
\text{Every eligible pair }(\alpha,d)\text{ occurring over }T
\text{ occurs over }Y_{t_*}.
}
\tag{6}
\]

In particular \(\delta_\alpha(t_*)\) is the smallest degree attained by this class anywhere in the target family. A bounded frame with finitely many irreducible base pieces needs only finitely many selected very general targets.

Equations (4) and (6) have distinct strengths. The first bounds the degree across targets for one fixed source class. The second moves all classes to one fixed very general target. Neither bounds \(K_\alpha\) uniformly over infinitely many classes.

## The remaining uniform selector

In the sectors already covered by the frozen bounded-degree theorem—Picard-one targets, or dominant ordinary two-step chains—it is enough to prove the following statement for the finitely many targets selected in (6):

\[
\text{One eligible representative per occurring source deformation class}
\quad\text{has degree at most one uniform }K.
\tag{7}
\]

A bound in (7) gives finiteness of those source classes by the frozen theorem, and (6) transports that conclusion over the whole target family. Conversely, finitely many source classes over the selected targets supply (7) by choosing one actual representative of each. Taking the maximum of their finitely many bounds in (4) then gives a selector at every target where each class occurs.

This is an exact reduction to eligible components over very general targets. It does not prove either finiteness or the uniform bound in (7).

The available elementary changes do not furnish a degree descent in the Picard-one bottleneck. Target automorphisms preserve the primitive ample ray and hence the fixed \(H\)-degree. Source automorphisms reparameterize the same curves. Tensoring a normalized rank-one ideal changes its determinant, and undoing that determinant change removes the proposed numerical normalization. A nongeometric replacement must still be shown to carry the entire point family to an eligible incidence ideal.

Moreover, for fixed factors the given equivalence kernel is infinitesimally rigid:

\[
\operatorname{Ext}^1(I_{\mathcal Z},I_{\mathcal Z})
\simeq HH^1(X)=0.
\tag{8}
\]

Thus the local transport in this packet preserves degree; a descent must reach a different eligible component. The earlier spherical-pair twist sequence does not retain eligibility and does not disprove (7). The exact incidence determinant and relative-dualizing identities supply necessary positivity, but no upper bound for the selected degree has been obtained from them.

## The genus-two quotient extends on the original \(Y\)

Now supply the ordinary degree bound \(d\le K\), and suppose the ordinary genus is two and ordinary two-step chains fail to dominate. The frozen quotient analysis gives rational maps

\[
q:Y\dashrightarrow B,
\qquad g:X\dashrightarrow B.
\tag{9}
\]

A resolved general \(Y\)-leaf is birational to an abelian surface \(A_b\), and its ordinary curves descend to translates of a smooth principal theta divisor. The resolved general \(X\)-leaf is birational to the corresponding abelian theta-parameter surface.

The new extension argument uses the actual flat evaluation \(e\). If \(q\) had an indeterminacy point \(y\), a resolution of its graph would have an exceptional fiber over \(y\) dominating \(B\). On a general resolved leaf \(F_b\), an exceptional curve \(R_b\) through that fiber lies in the effective canonical divisor and is contracted in the abelian minimal model to a point \(a_b\).

Theta translates through \(a_b\) form a smooth genus-two curve in the abelian parameter surface. Pulling back the universal theta divisor retains the product of this parameter curve with \(R_b\). Its proper image therefore consists of original source parameters whose curves contain the fixed \(y\).

Those positive-genus parameter curves cannot disappear on the original \(X\). On a resolved source leaf birational to an abelian surface, the effective canonical divisor is supported only on rational blowup curves. A divisor contracted by the resolution to the Calabi–Yau \(X\) must have its leaf intersection in that canonical divisor. Varying the positive-genus parameter curves thus gives a surface in \(X\), all lying inside the single original fiber \(C_y\). This contradicts flatness of \(e\), whose fibers have dimension one.

The quotient companion supplies the complete generic-field and incidence argument, including the case where \(R_b\) maps onto a base curve rather than to a point. The conclusion is an actual morphism with connected fibers on the original model:

\[
\boxed{f:Y\longrightarrow\mathbf P^1.}
\tag{10}
\]

The base is \(\mathbf P^1\) because \(H^1(Y,\mathcal O_Y)=0\). A general fiber is itself abelian: it has trivial canonical bundle by adjunction and is birational to its abelian minimal model.

The proof cannot be exchanged between \(X\) and \(Y\). The transposed projection \(p\) may have surface fibers, so a surface of parameters inside one such fiber is not a contradiction. Consequently (10) does not extend \(g\) on the original source or convert its horizontal modifications into relative flops.

## A bounded fiber pencil and bounded null primes

Write \(F\) for a general fiber of (10) and \(\Theta=D_x\subset F\). Since \(\Theta^2=2\), Hodge index on the abelian surface gives

\[
\boxed{2H^2F\le(H\Theta)^2=d^2\le K^2.}
\tag{11}
\]

The fiber Hilbert polynomial is \((H^2F)n^2/2\), and \(h^0(Y,\mathcal O_Y(F))=2\). Hence the actual fiber pencils belong to bounded families in the original target frame. This bounds the number and component data of their singular fibers after finite stratification.

Let \(\gamma=[D_x]\). If an effective prime divisor \(P\) dominates \(\mathbf P^1\), then its restriction to a general abelian fiber is a nonzero effective curve. The principal theta divisor is ample, so \(P\gamma>0\). Therefore

\[
P\gamma=0
\quad\Longrightarrow\quad
P\text{ is a component of a fiber},
\qquad H^2P\le K^2/2.
\tag{12}
\]

The null primes form a bounded family, including the moving smooth whole fibers. A proper closed set containing all of them is neither needed nor asserted.

## Purity bounds an actual whole-fiber part

Let \(S\) be an actual full support with a regular tangent zero curve \(A\), retaining all multiplicities. The frozen purity–simplicity argument gives

\[
h^0(Y,I_A(S))=1,
\qquad HA\le K.
\tag{13}
\]

Suppose an actual effective decomposition is available:

\[
S=S'+f^*B,
\qquad S'\ge0,\quad B\ge0\text{ on }\mathbf P^1.
\tag{14}
\]

For each vertical irreducible component \(C_i\) of the pure Cohen–Macaulay curve \(A\), let \(\mu_i\) be its generic scheme length. Define

\[
B_A=\sum_b
\max_{f(C_i)=b}\{\mu_i\}\,[b],
\qquad \deg B_A\le HA.
\tag{15}
\]

At a vertical generic point, the base parameter has its \(\mu_i\)-th power zero in the Artinian local ring of length \(\mu_i\). At a horizontal generic point, the section of \(S'\) already vanishes on \(A\), since the section of \(f^*B\) is a unit there and their product cuts out \(S\supset A\). Thus multiplication by the section of \(f^*B_A\) makes the restriction of the section of \(S'\) vanish at every generic point of \(A\). Purity makes it vanish on the entire scheme.

Multiplying by sections from the base now gives

\[
h^0(Y,I_A(S))
\ge h^0\bigl(\mathbf P^1,\mathcal O(B-B_A)\bigr).
\]

Equations (13)–(15) imply the quantitative bound

\[
\boxed{\deg B\le\deg B_A\le HA\le K.}
\tag{16}
\]

This argument permits horizontal components and nonreduced layers of \(A\). It requires the actual decomposition (14); numerical proportionality to the fiber class does not supply that decomposition.

## Conditional vertical-support completion

Suppose in addition that the whole \(S\) is vertical and one supplied uniform integer \(q\) makes \(S+qH\) nef. On a fiber

\[
F_b=\sum_i m_iP_i,
\]

the matrix \(Q_{ij}=HP_iP_j\) is negative semidefinite with kernel generated by \((m_i)\). Every proper principal submatrix is negative definite. Write the support coefficients on this fiber as \(n_i\), and extract

\[
k_bF_b,
\qquad
k_b=\min_i\left\lfloor\frac{n_i}{m_i}\right\rfloor.
\tag{17}
\]

The residual coefficients are nonnegative and at least one is less than its corresponding \(m_i\). Nefness gives \(Qn\ge-q(H^2P_i)_i\). After deleting such an anchored coefficient, the inverse of the negative principal matrix bounds every other residual coefficient. The bounded pencil has bounded component matrices and only boundedly many singular fibers, so the total residual divisor is bounded. Over a smooth whole fiber the residual is zero.

The extracted whole-fiber divisor is bounded by (16). Hence the full vertical \(S\), with all coefficients, has bounded degree. This is the conditional vertical-support theorem proved in the quotient companion.

No regular full tangent section has been manufactured in the passive case. Nor does (17) control a horizontal support prime merely because some numerical coefficient points in the fiber direction. Those two cases remain outside this completion. If every nonflat support of a given eligible family lies in the stated vertical regular sector, the retained whole-point-family argument applies and gives the bounded-partner conclusion under the supplied ordinary degree bound.

## Remaining selection and support question

The actual eligible transport replaces a bound on every equivalence by the classwise selector (7), but uniformity in the source class is still missing. No incidence argument or verified nongeometric replacement currently supplies that uniformity.

Under a supplied degree bound, the genus-two quotient now has an actual bounded abelian-surface fibration on \(Y\), and the vertical regular support sector is controlled. The original-source fibration gap, horizontal supports, and passive supports without a regular full section remain explicit. Results bounding models over a fibration base cannot simply be applied to the original \(X\) while its map is only rational.

No universal kernel-production statement, uniform eligible degree selector, or complete higher-rank genus-two partner theorem is proved. The new results are the actual classwise transport and selection reduction, the original-\(Y\) fibration, and the stated whole-fiber and vertical-support bounds.
