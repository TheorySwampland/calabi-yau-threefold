# Obstruction to primitive smoothing factorization

There is a smooth projective Calabi–Yau threefold $X$ with a very ample divisor $H$, $c_2(X)\cdot H=72$, and a projective small contraction $f:X\to Y$ of relative Picard number three such that:

* $Y$ has exactly four ordinary double points and admits an explicit projective smoothing.
* The four exceptional curves satisfy $H\cdot C_{ij}=1$ and have exactly one homology relation, supported on all four curves.
* Every proper nonempty projectively contractible subset of these curves has an unsmoothable target.

Thus a smoothable small face need not admit a factorization into primitive contraction-and-smoothing steps. The same obstruction persists on every projective small resolution obtained by flops over this fixed target. This is an obstruction to a proposed reduction, not an unbounded-rank example or a result at $c_2H=12$.

## Determinant construction

Take two sufficiently general degree-two del Pezzo surfaces $T_1,T_2$. Write $L_i=-K_{T_i}$, and choose general pencils

$$
\langle a_0,a_1\rangle\subset H^0(T_1,L_1),
\qquad
\langle b_0,b_1\rangle\subset H^0(T_2,L_2).
$$

Each pencil has two distinct transverse basepoints, because $L_i^2=2$. Blowing them up gives rational elliptic surfaces $S_i\to\mathbf P^1$ with exceptional sections $e_{i1},e_{i2}$. Choose the pencils and their base identification so that the elliptic surfaces have only nodal singular fibers and their discriminant sets are disjoint. Then

$$
X=S_1\times_{\mathbf P^1}S_2
$$

is a smooth projective Schoen Calabi–Yau threefold. The product of the two blowdowns induces

$$
f:X\longrightarrow
Y=\{a_0b_1-a_1b_0=0\}\subset T_1\times T_2.
$$

The divisor $Y$ is anticanonical. The map $f$ is an isomorphism away from the four pairs of basepoints and contracts precisely

$$
C_{ij}=e_{1i}\times_{\mathbf P^1}e_{2j}\simeq\mathbf P^1,
\qquad 1\le i,j\le2.
$$

These curves are disjoint and have normal bundle $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$. Near a pair of basepoints, the two sections of each pencil are local coordinates, and the equation becomes

$$
x_0y_1-x_1y_0=0.
$$

Thus each contracted curve maps to an ordinary double point. There are no other singularities: away from the basepoints, a singularity of the fiber product would require critical points of both pencils over the same parameter, excluded by the disjoint discriminant sets. At a basepoint of only one pencil, the determinant has nonzero differential in that surface direction.

Since each $L_i$ is ample and basepoint-free, $L_1\boxtimes L_2=-K_{T_1\times T_2}$ is ample and basepoint-free. A general anticanonical perturbation

$$
Y_t=\{a_0b_1-a_1b_0+t s=0\}
$$

therefore gives a flat projective smoothing of $Y$. Adjunction gives $K_{Y_t}\simeq\mathcal O_{Y_t}$. The anticanonical exact sequence on the product of rational surfaces gives $H^1(Y_t,\mathcal O_{Y_t})=H^2(Y_t,\mathcal O_{Y_t})=0$; Lefschetz also gives simple connectedness. This construction proves projective smoothability directly, without relying on integration of an infinitesimal deformation.

## Curve relation

For sufficiently general $S_1,S_2$, the Picard group of the smooth Schoen threefold is generated, over $\mathbf R$, by the pullbacks from the two surfaces, with the common fiber class as the sole relation:

$$
N^1(X)=
\frac{N^1(S_1)\oplus N^1(S_2)}{\mathbf R(f_1,-f_2)}.
$$

This is the Picard description used in [Grassi–Morrison, Proposition 3.1 and Corollary 3.2, pp. 6–7](https://arxiv.org/pdf/alg-geom/9212004). The sufficiently general choices above can be made within this locus.

Consequently, the degree of any divisor on $C_{ij}$ has the form $u_i+v_j$. It follows that

$$
[C_{11}]-[C_{12}]-[C_{21}]+[C_{22}]=0.
$$

There is no other independent relation. Intersecting $\sum\lambda_{ij}[C_{ij}]$ with the pullbacks of $e_{11},e_{12}$ forces the two row sums to vanish; intersecting with the pullbacks of $e_{21},e_{22}$ forces the two column sums to vanish. The resulting kernel is exactly

$$
\mathbf R
\begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$

These are relations in $H_2(X,\mathbf R)$ as well as numerical relations: $H^2(X,\mathbf R)$ is spanned by divisor classes, since $H^{2,0}(X)=0$, and pairs perfectly with $H_2(X,\mathbf R)$. Therefore

$$
\rho(X/Y)=3,
$$

and every proper subset of the four curve classes is linearly independent. In matroid terminology, the four classes form a circuit.

Each $C_{ij}$ individually spans a primitive projective small ray. Indeed, blow down just $e_{1i}$ on the first surface and just $e_{2j}$ on the second. The product morphism restricted to $X$ contracts exactly $C_{ij}$. The full relative cone has four extremal rays; its fiber-degree-one slice is a square. A proper nonzero face is a vertex or an edge.

## Smoothing obstruction

For a projective nodal Calabi–Yau threefold with a small resolution, an actual smoothing requires a relation among the exceptional curve classes in which every coefficient is nonzero. A primary reference that includes actual smoothings is [Rollenske–Thomas, Theorem 1.3, p. 2](https://arxiv.org/pdf/0810.0141). Their statement uses the two rulings $A_i,B_i$ on each exceptional quadric in the blowup resolution. Pushing a relation $\sum\delta_i(A_i-B_i)=0$, with every $\delta_i\ne0$, down to the small resolution gives the required full-support relation among the exceptional curves. This supplies necessity independently of any first-order formulation.

Now let $g:X\to Z$ be a projective small contraction whose exceptional locus is a proper nonempty subset of the four curves. Its singularities are the corresponding ordinary double points, and $K_Z\simeq\mathcal O_Z$. The exceptional classes are independent, so the necessary relation does not exist. Thus $Z$ has no smoothing. In particular, every primitive contraction contained in the face of $f$ has an unsmoothable target.

The same argument applies after flops over $Y$. At a node there are two small resolutions, and replacing one by the other changes the sign of the exceptional curve functional under the natural identification of divisor spaces. The nodes are disjoint, so the four curve classes become $\varepsilon_{ij}[C_{ij}]$, with $\varepsilon_{ij}\in\{1,-1\}$. Sign changes preserve both the unique full-support relation and independence of every proper subset. Hence every projective small resolution of this fixed $Y$ has the same obstruction to a first proper contraction-and-smoothing step.

This illustrates a general obstruction: whenever the exceptional classes of a smoothable nodal small contraction form a circuit of rank greater than one, no proper subset can be smoothed after contracting just that subset. A numerical budget proved for primitive smoothable rays therefore cannot simply be summed over the independent classes of such a face. Any general rank argument needs control of the whole minimally smoothable face, or a separate operation that leaves this fixed-target setting.

## Polarization and scope

Present each $S_i$ as the blowup of a plane cubic pencil at its nine basepoints, choosing the two distinguished exceptional sections among them. Then

$$
X=(3,1,0)\cap(0,1,3)
\subset\mathbf P^2\times\mathbf P^1\times\mathbf P^2,
\qquad H=\mathcal O_X(1,1,1)
$$

is very ample, and the four distinguished curves satisfy $H\cdot C_{ij}=1$. The normal-sequence calculation gives $c_2(X)\cdot H=H^3=72$; the calculation is recorded in [small-ray-chern-obstruction.md](small-ray-chern-obstruction.md#fixed-polarized-example). Thus no large exceptional degree or polarization denominator is responsible for the failure of factorization.

For context, the transition has Hodge pairs $(19,19)\to(16,20)$: there are four nodes and three independent exceptional classes. The factorization obstruction is stronger than merely observing a decrease of the Hodge sum. It states that no proper projective sub-contraction of this face can provide an initial smoothing step, even after flops over the same target.

The example does not exclude other transition paths, preliminary contractions outside this face, or a uniform bound on relative Picard rank in terms of $c_2H$. It establishes the missing distinction between a primitive smoothable ray and a minimally smoothable higher-rank face.
