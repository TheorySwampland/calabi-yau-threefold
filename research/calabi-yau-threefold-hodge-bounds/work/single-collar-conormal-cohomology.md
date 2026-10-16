# Single-collar conormal cohomology

Batch-forty-two analytic input: the [adiabatic HYM estimate](collar-adiabatic-curvature.md) gives leafwise curvature L² square O(t), conormal second fundamental L² square O(t^{1/2}) and leafwise quotient curvature L¹ norm O(t^{1/2}). The norms use varying bundle metrics. Transverse and gauge control are missing, so these estimates do not yet supply the global extension excluded below.

## Status

This is a new batch-41 deduction, with a complete argument below, pending independent review. It uses the accepted endpoint geometry, occupied-null-form classification, collar excision, and boundary scalar acyclicity as inputs; it does not re-audit those inputs.

The new result is that even one localized boundary collar cannot have a globally extended conormal line. Consequently, a nonzero rational boundary class cannot simultaneously have two distinct smooth semipositive representatives and one real-analytic semipositive representative. Only that one boundary class is used analytically. A second boundary class, smooth or otherwise, is unnecessary: the fixed interior class $D$ supplies the required numerical test.

No existence of smooth collars or real-analytic representatives is deduced from nefness, zero Lelong numbers, or nonrigidity among arbitrary positive currents. In particular, this does not yet bound the Lorentz radical or exclude the endpoint.

## Accepted setting

Let $g\colon X\to Y$ be the accepted crepant model, with $X$ a smooth simply connected projective Calabi–Yau threefold and $Y$ a normal projective $\mathbb Q$-factorial canonical threefold with $K_Y\sim0$. Let $D$ denote the fixed nef interior class of numerical dimension two. We use the accepted rational space $W$ and Lorentz form $Q$ with

$$
W=\mathbb RD\oplus\operatorname{rad}(q_D),\qquad
Q(D,D)=1,\qquad
AB=Q(A,B)D^2\quad(A,B\in W).
$$

Its future cone $\mathcal C$ is the nef cone inside $W$. Nonzero rational classes on $\partial\mathcal C$ have numerical dimension one; nonzero rational classes in $\mathcal C$ have no effective positive multiple. Pullbacks to $X$ are understood in cup-product expressions when needed.

The following accepted results are used.

* **Collar package.** If a nonzero rational boundary class $A$ has at least two distinct smooth semipositive representatives on $X$, the endpoint excludes the fibration and global affine alternatives in Koike's theorem. There is a regular proper pluriharmonic collar $h\colon N\to I$, a nowhere-zero closed holomorphic one-form $\theta=2\partial h$ on $N$, and a nonnegative smooth function $\chi$ with compact support in the interior of $I$, such that

    $$
    \beta=i\chi(h)\theta\wedge\overline\theta
    $$

    extends smoothly by zero to $X$, is nonzero, and satisfies $[\beta]=t\,g^*A$ for some $t>0$. One can restrict to a nonempty connected collar component. The discussion is in [Minimal current and essential-set obstruction](minimal-current-and-essential-set-obstruction.md), using [Koike's Theorem 1.3](https://arxiv.org/html/2110.04864v2).
* **Excision.** The compact support of $\beta$ is disjoint from the entire exceptional locus of $g$. It therefore lies in an open set $Y^\circ\subset Y_{\rm reg}$ over which $g$ is an isomorphism. This is the single-collar part of [Collar excision and determinant cohomology](collar-excision-and-determinant-cohomology.md).
* **Occupied null form.** A saturated rank-one reflexive subsheaf $L\subset\Omega_Y^{[1]}$ satisfying $c_1(L)D^2=0$ has the form $L\simeq\mathscr O_Y(-B)$ with a nonzero integral $\mathbb Q$-Cartier class $B\in\mathcal C$. The accepted stronger conclusion that $B$ is already on the boundary can be used, but is not needed here. See [Weil form boundary twist](weil-form-boundary-twist.md).
* **Scalar acyclicity.** For every nonzero integral $\mathbb Q$-Cartier boundary class $B$ and every nonzero integer $m$,

    $$
    H^q(Y,\mathscr O_Y(mB))=0\qquad\text{for all }q.
    $$

    This includes non-Cartier twists and nonquotient canonical points. See [Weil boundary acyclicity and collar obstruction](weil-boundary-acyclicity-and-collar-obstruction.md).

The extension theorem for reflexive differentials gives $\Omega_Y^{[1]}\simeq g_*\Omega_X^1$. Its application below is the same as in the accepted two-collar cohomology lift, now in degree one; see [Greb–Kebekus–Kovács–Peternell, Theorem 1.5](https://www.numdam.org/item/PMIHES_2011__114__87_0/).

## Degree-one lift

**Proposition.** Let $\beta$ be one collar from the accepted package. Suppose a saturated rank-one reflexive subsheaf

$$
L\hookrightarrow\Omega_Y^{[1]}
$$

agrees with $\mathbb C\theta$ on a neighborhood of $\operatorname{supp}\beta$ under the isomorphism with $X$. Then

$$
H^1(Y,L)\ne0.
$$

**Proof.** Saturation and the fact that $\theta$ is nowhere zero show that $L$ is a line bundle near the collar support and that $\theta$ lifts to a nowhere-zero holomorphic section $s_\theta$ of $L$ there. This is an assertion about the actual inclusion in the cotangent sheaf, rather than an abstract isomorphism of its generic fiber.

On this neighborhood put

$$
\eta=i\chi(h)s_\theta\otimes\overline\theta.
$$

It extends by zero to a compactly supported smooth $L$-valued $(0,1)$-form on $Y^\circ$. Since $s_\theta$ is holomorphic, $\theta$ is closed, and

$$
\bar\partial\chi(h)=\frac{\chi'(h)}2\overline\theta,
$$

we have $\bar\partial\eta=0$. Under the cotangent inclusion, $\eta$ maps to $\beta$, using the usual Dolbeault identification of $\Omega^1$-valued $(0,1)$-forms with $(1,1)$-forms.

For the open immersion $j\colon Y^\circ\hookrightarrow Y$, extension by zero gives

$$
H^1_c(Y^\circ,L)
=H^1(Y,j_!L)
\longrightarrow H^1(Y,L).
$$

Compose with the map induced by

$$
L\longrightarrow\Omega_Y^{[1]}
\simeq g_*\Omega_X^1
\longrightarrow Rg_*\Omega_X^1.
$$

The resulting map to $H^1(X,\Omega_X^1)$ sends $[\eta]$ to $[\beta]$. This follows from extension-by-zero naturality on the open set where $g$ is an isomorphism, exactly as for the accepted degree-two collar lift. It requires neither a Dolbeault resolution across singular points nor local freeness of $L$ there.

Finally, $[\beta]=t\,g^*A\ne0$ in $H^1(X,\Omega_X^1)$ by the Kähler Hodge decomposition. Therefore the image of $[\eta]$ in $H^1(Y,L)$ cannot vanish. ∎

## Numerical identification of the conormal

The same collar gives more than its $D^2$-degree.

**Lemma.** Under the proposition's hypothesis,

$$
g^*c_1(L)\,[\beta]=0\quad\text{in }H^4(X,\mathbb R),
$$

where $g^*c_1(L)$ is the rational class obtained by pulling back a Cartier power. It is not being identified with the Chern class of a reflexive sheaf pullback. In particular,

$$
c_1(L)\,A=0,\qquad c_1(L)D^2=0.
$$

**Proof.** Choose a positive integer $m$ such that $L^{[m]}$ is invertible on $Y$. The nonvanishing section $s_\theta^{\otimes m}$ trivializes $g^*L^{[m]}$ on a neighborhood of the compact collar support. Choose a smooth Hermitian metric on this line bundle that gives that holomorphic frame constant norm one on a smaller neighborhood of the support. A partition of unity extends this prescribed metric to all of $X$.

Its curvature form vanishes near $\operatorname{supp}\beta$, so its product with $\beta$ is identically zero. Dividing the resulting cup-product equality by $m$ and using $[\beta]=t\,g^*A$ proves the first assertion.

The fixed interior class $D$ satisfies

$$
AD=Q(A,D)D^2,\qquad Q(A,D)>0.
$$

Intersecting $c_1(L)A=0$ with $D$ therefore gives $c_1(L)D^2=0$. No second boundary class is involved. ∎

The occupied-null-form input now writes $L=\mathscr O_Y(-B)$ with $B\in\mathcal C\setminus\{0\}$. Moreover, $BA=0$, so the Lorentz multiplication law gives $Q(B,A)=0$. A nonzero future-cone vector orthogonal to a nonzero future null vector is a positive multiple of it. Consequently,

$$
B=bA\quad\text{for some }b>0.
$$

Thus the conormal twist lies on the very same boundary ray as the collar, a stronger identification than its being some boundary class.

**Theorem — single-collar obstruction.** In the accepted endpoint, the conormal of one localized boundary collar cannot extend to a saturated rank-one reflexive subsheaf of $\Omega_Y^{[1]}$ agreeing with its defining one-form near the full collar support.

**Proof.** The degree-one lift gives $H^1(Y,L)\ne0$. The numerical lemma and occupied-null-form classification give $L=\mathscr O_Y(-B)$ for a nonzero boundary class $B$. Boundary scalar acyclicity gives $H^1(Y,L)=0$. ∎

The hypothesis concerns extension near the support of one collar; it does not require extension of two collar conormals, extension of their common tangent line, or an analysis of a foliation's zero scheme. The internal class $D$ is used only through $Q(A,D)>0$ and the accepted identity $AD=Q(A,D)D^2$.

## Real-analytic extension criterion

The following elementary lemma provides an actual extension under a concrete additional regularity assumption.

**Lemma.** Let $M$ be a connected complex manifold and let $\Theta$ be a nonzero real-analytic semipositive $(1,1)$-form of pointwise rank at most one. Suppose that on some nonempty open set where $\Theta\ne0$, its conormal line is holomorphic. Then that line extends meromorphically over $M$, and hence defines a saturated rank-one coherent subsheaf of $\Omega_M^1$.

Here the conormal line at a rank-one point is the image of the Hermitian form in the holomorphic cotangent space, equivalently the annihilator of its kernel.

**Proof.** In holomorphic coordinates write

$$
\Theta=i\sum_{a,b}h_{a\bar b}(z,\bar z)\,dz_a\wedge d\bar z_b.
$$

The real-analytic matrix $H=(h_{a\bar b})$ has rank at most one. On the rank-one locus, its nonzero columns span the conormal. Holomorphicity of this projective line is expressed, without division, by

$$
h_{a\bar b}\,\partial_{\bar z_k}h_{c\bar d}
-h_{c\bar b}\,\partial_{\bar z_k}h_{a\bar d}=0
\quad\text{for every }a,b,c,d,k.
$$

These identities are invariant in their vanishing under holomorphic coordinate changes: derivative terms from a change of the antiholomorphic frame are linear combinations of column wedges, which vanish because the matrix has rank at most one. They hold on the given open set. The real-analytic identity principle propagates them through overlapping connected coordinate charts to all of $M$, including points where $H=0$.

Near any point, complexify the coefficients to holomorphic germs $h_{a\bar b}(z,w)$. The rank-one minors and the displayed differential identities continue holomorphically to the complexification. Choose a column $b$ and row $a$ for which $h_{a\bar b}$ is not identically zero. Each meromorphic quotient

$$
\frac{h_{c\bar b}(z,w)}{h_{a\bar b}(z,w)}
$$

has all $w$-derivatives zero. Fixing a generic constant $w=w_0$ therefore expresses it as a meromorphic function of $z$ alone. Thus the vector of holomorphic functions

$$
\bigl(h_{1\bar b}(z,w_0),\ldots,h_{n\bar b}(z,w_0)\bigr)
$$

defines the required meromorphic conormal line on this chart. It agrees with the original line wherever both are defined, so these local lines glue. Saturating in $\Omega_M^1$ gives a coherent rank-one subsheaf. On a smooth manifold this saturated subsheaf is reflexive, hence is an invertible sheaf, although its inclusion may fail to be a subbundle at a subset of codimension at least two. ∎

This lemma does not assert that every real-analytic rank-one closed semipositive form has holomorphic kernel. The initial open set with holomorphic conormal is essential and will be supplied by the collar.

## One-boundary real-analytic obstruction

**Theorem.** Let $A\in\partial\mathcal C\setminus\{0\}$ be rational. Assume that its pullback class on $X$ has at least two distinct smooth semipositive representatives. Then it has no real-analytic semipositive representative.

One may first multiply $A$ by a positive integer to clear the Cartier index; all these assumptions and the conclusion are invariant under that scaling.

Equivalently, if a rational boundary class does have a real-analytic semipositive representative, that representative is the only smooth semipositive representative in the class. This is uniqueness only among smooth representatives; arbitrary singular positive currents are not addressed by this conclusion.

**Proof.** Let $\beta=i\chi(h)\theta\wedge\overline\theta$ be the single collar supplied by the accepted package. Suppose $\Theta$ is a real-analytic semipositive representative of $g^*A$.

Because $A^2=0$, positivity and integration against a Kähler form imply

$$
\Theta^2=0,
$$

so $\Theta$ has rank at most one everywhere. It is nonzero and real analytic on connected $X$, hence has rank one on an open dense subset. Similarly,

$$
\Theta\wedge\beta=0
$$

pointwise, because the product is positive and its cohomology class is zero. On the nonempty open intersection where $\chi(h)>0$ and $\Theta\ne0$, the two rank-one forms therefore have the same conormal, namely $\mathbb C\theta$.

The real-analytic extension lemma produces a global saturated rank-one subsheaf $L_X\subset\Omega_X^1$. On the collar it agrees with $\mathbb C\theta$: the generic equality extends by the holomorphic identity principle, and saturation together with the nonvanishing of $\theta$ identifies the actual subline there.

Since $X$ is projective, this coherent analytic subsheaf is algebraic. Its generic fiber is a one-dimensional subspace of the rational cotangent space of the common function field of $X$ and $Y$. Taking its saturated intersection with $\Omega_Y^{[1]}$ defines a coherent saturated rank-one reflexive subsheaf

$$
L\subset\Omega_Y^{[1]}.
$$

On the isomorphism open set it agrees with $L_X$. Collar excision therefore makes $L$ an actual extension of $\mathbb C\theta$ near the full support of $\beta$. This contradicts the single-collar obstruction. ∎

No second boundary class is required. The numerical part tests the one collar against the already given interior $D$, using $AD=Q(A,D)D^2$ with positive coefficient. No real-analytic representative of an interior class is assumed, and no simultaneous choice of representatives for multiple classes is made.

## Remaining step

The new implication is

$$
\begin{gathered}
\text{one rational boundary class with two smooth semipositive representatives}\\
\text{and one real-analytic semipositive representative}
\end{gathered}
\quad\Longrightarrow\quad\text{contradiction}.
$$

More fundamentally, one collar's globally extended conormal would carry a nonzero $H^1$ class, whereas the endpoint's actual scalar acyclicity forbids it. This degree-one obstruction is independent of the two-collar common-line construction and of zero-scheme arguments for global vector fields.

The unresolved bridge is still an existence or extension statement. The established nonrigidity of positive currents in interior classes does not provide two smooth representatives of a boundary class, and even a smooth semipositive representative need not be real analytic. These implications have not been assumed.
