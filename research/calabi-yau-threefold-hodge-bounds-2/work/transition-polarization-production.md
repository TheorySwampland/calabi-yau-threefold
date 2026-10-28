# A deformation barrier to a new minimum polarization

Date: 2026-10-28. Status: a new obstruction to a specific polarization-production mechanism, deduced below from the smooth-deformation cone theorem and the existing atomic small-model theorem; pending separate mathematical review. No uniform node-rank bound or polarization across a singular transition is produced.

The mechanism tested here is to deform a smooth partial-transition endpoint, allow projective flops, and then choose a cheaper integral polarization from its larger nef or movable cone. Its numerical form cannot work: the full spectrum of minimum volumes and their nef-model second-Chern pairings is unchanged. In the low-Chern atomic sector, there is a stronger conclusion. An ample minimum appearing after such a deformation already exists on a smooth flop model of the original endpoint. Thus the deformation cannot remove the failure of ampleness at that numerical minimum either.

## Numerical input

For a smooth strict projective Calabi–Yau threefold $X$, let

$$
\mathscr S(X)=\left\{(D^3,c_2(X')D):
X\dashrightarrow X'\text{ a smooth projective small modification},\quad
D\in\operatorname{Pic}(X')\text{ nef and big}\right\}.
\tag{1}
$$

Put

$$
v(X)=\min\{v:(v,c)\in\mathscr S(X)\},
\qquad
\gamma(X)=\min\{c:(v(X),c)\in\mathscr S(X)\}.
\tag{2}
$$

These minima exist: cubes are positive integers and the second-Chern pairing of a nef divisor on a smooth Calabi–Yau threefold is a nonnegative integer. The $c_2$ in (1) is evaluated on the nef model. The raw pairing of a movable divisor on an earlier model can change under a flop.

The companion [polarization-spectrum theorem](transition-cone-specialization.md) proves that $\mathscr S(X)$, and hence both numbers in (2), are invariant under smooth projective deformation and projective flops. Its primary input is [Lutz, *The Morrison cone conjecture under deformation*, arXiv:2410.05949v3, Theorem 4.15](https://arxiv.org/html/2410.05949v3#S4.SS4). The proof uses the actual relative nef-model construction, integral Wilson reflections, and the Hilbert polynomial on smooth nef models. It does not assume the cone conjecture.

One additional part of that construction matters below. Given an ample integral class on a smooth flop model of a very general deformation of $X$, the construction supplies a smooth projective family whose central fibre is a smooth flop model $X'$ of $X$, with a relatively nef-big integral divisor $D$ of the same cube and Chern pairing. Its general divisor is ample. Indeed, on a general fibre the construction is a sequence of small modifications, so the divisor section ring agrees with that of the original ample class. A nef model with that section ring maps to the original smooth ample model. This birational morphism is crepant; a nontrivial crepant birational morphism to a smooth variety is impossible. Thus this map is an isomorphism. In the fixed-model nef version, Lutz's Theorem 4.15(1) gives the same assertion directly: its relative flops are isomorphisms on a very general fibre.

## A small contraction cannot disappear in a smooth source family

**Lemma.** Let $\pi:\mathcal X\to\Delta$ be a smooth projective family of strict Calabi–Yau threefolds. Let $\mathcal D$ be a line bundle with $D=\mathcal D|_{X_0}$ nef and big. Suppose its full ample contraction

$$
f:X_0\longrightarrow Y
\tag{3}
$$

is small. If $\mathcal D|_{X_t}$ is ample for general $t$, then $D$ was already ample and (3) is an isomorphism.

**Proof.** After shrinking the disk, the ample contraction extends to a relative contraction $\mathcal X\to\mathcal Y$. To see the needed family properties, choose $m>0$ with $mD$ generated. Kawamata–Viehweg vanishing and cohomology and base change extend its sections, and openness of surjectivity makes $m\mathcal D$ relatively generated after shrinking. Its fibrewise cube is the constant positive number $m^3D^3$, so all $D_t$ are nef and big. Vanishing and Riemann–Roch then make the dimensions of the graded section spaces constant. The relative full section ring has flat graded pieces, commutes with base change, and defines a flat projective $\mathcal Y\to\Delta$ with central fibre $Y$.

For general $t$, ampleness gives $Y_t\simeq X_t$. If (3) were nontrivial, $Y$ would have isolated terminal Gorenstein, hence hypersurface cDV, singularities. Thus $\mathcal Y$ would be an actual global smoothing of $Y$.

Let

$$
a=\dim_{\mathbf Q}\operatorname{span}\{[C]:C\text{ an exceptional curve of }f\}
\subset H_2(X_0,\mathbf Q).
$$

Collapsing the rational-tree fibres gives

$$
b_2(Y)=b_2(X_0)-a.
\tag{4}
$$

On the other hand, the Milnor fibre of an isolated three-dimensional hypersurface singularity has no reduced cohomology below degree three. The specialization sequence, or Mayer–Vietoris using the common exterior and links, therefore gives

$$
b_2(Y_t)=b_2(Y).
\tag{5}
$$

These are the same topological identities used in [the actual smoothing comparison](small-model-deformation.md#the-precise-hodge-correction); no smoothing is inferred merely from local cDV smoothability. Here the smoothing has already been constructed from the assumed smooth source family and the general ampleness.

Since $\pi$ is smooth and proper, $b_2(X_t)=b_2(X_0)$. Combining $X_t\simeq Y_t$ with (4)–(5) forces $a=0$. A nontrivial projective small contraction has an exceptional curve whose class is nonzero, because an ample divisor on $X_0$ has positive degree on it. This contradiction proves the lemma. ∎

The lemma applies to every isolated cDV small contraction with smooth source. It does not require the individual exceptional curves to be ordinary $(-1,-1)$ curves, nor a simultaneous resolution of a pre-existing smoothing.

## Cost of newly appearing ampleness

Fix $V=v(X)$ and a Chern value $c$ attained at this minimum. Assume that every nef-big divisor $D$ realizing $(V,c)$ on a smooth projective flop model $X'$ obeys section atomicity:

$$
h^0(X',D-E)\le1
\quad\text{for every nonzero effective integral divisor }E.
\tag{6}
$$

This is the existing minimum-selector property in the residual nonfibred sector. It is stated explicitly because minimum positive volume alone, without the surrounding nonfibred alternative, is not being asserted to imply (6) for an arbitrary Calabi–Yau threefold.

**Theorem.** Suppose

$$
r=\frac{2V+c}{12}\ge3,
\qquad 7c<2V-24.
\tag{7}
$$

If a smooth projective flop model of a very general small deformation of $X$ admits an ample integral divisor with numerical pair $(V,c)$, then a smooth projective flop model of $X$ itself admits an ample integral divisor with exactly that pair.

**Proof.** Apply the relative nef-model construction described after (2). It gives a smooth family with central fibre a smooth flop model $X'$ of $X$ and central nef-big divisor $D$ realizing $(V,c)$; the general divisor is ample. Spectrum invariance ensures $D^3=V=v(X)$, so the atomicity hypothesis applies to this particular divisor.

By [the atomic small-model theorem](nef-model-hodge-transfer.md#result), (6) and $r\ge3$ exclude every divisor contracted to a point, and any divisor contracted to a curve would force $7c\ge2V-24$. Condition (7) therefore makes the ample contraction of $D$ small. The lemma makes it an isomorphism. Hence $D$ is already ample on $X'$. ∎

Equivalently, under (6) and $r\ge3$, the first appearance of an ample minimum with pair $(V,c)$ after smooth deformation and flops, when no central smooth flop model has such an ample minimum, necessarily satisfies

$$
\boxed{7c\ge2V-24.}
\tag{8}
$$

This is stronger than numerical-spectrum invariance. In general an ample class on a general fibre can correspond only to a nef-big class on a special fibre; disappearing elliptic ruled walls are precisely why the distinction matters. The atomic inequality rules out the required divisorial contraction in the sector (7), and the topological lemma rules out a nontrivial small contraction.

If the existing residual feedback $c<48V^{3/4}-36$ also holds, (8) implies $V<168^4$, by the already recorded calculation in [the small-model note](nef-model-hodge-transfer.md#the-high-volume-consequence). Consequently, for $V\ge168^4$, smooth deformation and flops cannot create an ample minimum of the same residual pair that was absent on all source flop models. The theorem is local in deformation; it iterates along a chain when the stated atomicity hypothesis is available at each central step.

## Application to an actual partial transition

Let $X\to Z\rightsquigarrow W$ be the actual maximal partial transition over a fixed small ample model, as constructed in [coloop-partial-transition.md](coloop-partial-transition.md). If the source minimum $H$ has pair $(V,c)$, its descended line bundle on $Z$ extends to a nef-big integral line bundle $H_W$ with

$$
H_W^3=V,
\qquad c_2(W)H_W=c.
\tag{9}
$$

This is the inherited fixed-target transfer. It does not transport $H$ through a further contraction of an $H$-positive curve. In particular,

$$
v(W)\le V;
\qquad v(W)=V\ \Longrightarrow\ \gamma(W)\le c.
\tag{10}
$$

If $v(W)=V$, the class $H_W$ is still a minimum. When $W$ remains in the atomic residual sector, the theorem applies to every candidate at the pair $(V,c)$. Subsequent smooth deformation and flops cannot manufacture an ample minimum at this pair unless one already exists on a smooth flop model of $W$. If instead $v(W)<V$, the lower minimum is already available on such a model of $W$ before deforming it; the argument gives no upper bound for its new Chern pairing in terms of $c$.

The surviving node curves may still prevent $H_W$ from being ample. No independent-node bound, circuit-rank bound, or new projective contraction meeting those nodes follows from (10). The new conclusion is a precise obstruction to improving the endpoint by smooth deformation and polarization reselection: both the numerical selection and, in (7), the existence of an ample selection reduce to the original smooth birational class. A successful construction must supply a new class there, or cross another actual singular transition with a controlled comparison. The Brauer detector order and the global integral nef/effective threshold are not bounded by this argument.
