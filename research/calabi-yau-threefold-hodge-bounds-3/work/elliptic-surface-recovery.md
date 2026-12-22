# Recovering a surface from an actual union smoothing

Date: 2026-11-01. Seventh-batch continuation from `83cd588`. Status: new deductions in the supplied elliptic/rational contact setup, pending independent mathematical review. The result constructs an algebraic source surface from a genuine fixed-source smoothing and identifies its exact conductor correction along the rational tail. Persistent ambient incidence alone does not supply that smoothing.

## The two different deformation questions

Retain the smooth strict CY threefold $X$, ample $H$, smooth elliptic witness $C$, and rational curve $D$ of [elliptic-incidence-class.md](elliptic-incidence-class.md). Thus $HC=HD=1$, the component normal bundles are acyclic, $N_{D/X}=\mathcal O(-1)^{\oplus2}$, and $E=C\cup D$ is a reduced nodal lci curve with one transverse node at the reduced complete base point $p$.

The ambient incidence function $\delta$ concerns the unique separate lifts of $C,D$ as the complex structure of $X$ changes. By contrast, the Hilbert germ $\operatorname{Hilb}(X)_{[E]}$ concerns embedded deformations of their union while $X$ is fixed. The previous note gives

$$
0\to H^0(N_{E/X})\to L_p
\xrightarrow{\epsilon}Q_p\to H^1(N_{E/X})\to0,
\tag{1}
$$

where $L_p=T_pC\otimes T_pD$ and $Q_p=T_pX/(T_pC+T_pD)$ are one-dimensional. No implication from $\delta\equiv0$ or $\tau=d\delta_0=0$ to $\epsilon=0$ or to an actual fixed-source union smoothing is assumed.

## The formal-to-algebraic gate is one-dimensional

If $\epsilon\ne0$, the union is infinitesimally rigid on fixed $X$. Suppose $\epsilon=0$. The Hilbert tangent space is then one-dimensional, and its unique nonzero tangent direction smooths the node.

**Proposition.** The completed local Hilbert ring is exactly one of

$$
\boxed{\mathbf C[[u]]\quad\text{or}\quad
\mathbf C[[u]]/(u^m),\qquad m\ge2.}
\tag{2}
$$

In particular, a nonconstant compatible formal embedded deformation over $\mathbf C[[t]]$ forces the first case and produces an actual algebraic Hilbert curve smoothing $E$.

**Proof.** The Hilbert scheme is of finite type, and its Zariski tangent dimension is one. Its completed local ring is therefore a quotient of $\mathbf C[[u]]$ by an ideal contained in $(u^2)$. Every nonzero ideal of this power-series DVR is $(u^m)$ for some $m\ge2$; the other possibility is the zero ideal. A map to the reduced domain $\mathbf C[[t]]$ kills the nilpotent parameter in the second case and is constant. In the first case the actual Hilbert germ is a smooth algebraic curve. Its tangent direction has nonzero node-smoothing parameter by (1), so nearby members smooth the node. $\square$

Thus an all-order **embedded** smoothing has no further formal-surface algebraization gap in this one-dimensional Hilbert germ. The unresolved gate is whether the fixed-source obstruction function is zero or has some finite order $m$. The ambient incidence determinant does not answer that question.

## Construction of the actual source surface

Assume henceforth that the first case of (2) occurs. Normalize the projective closure $B$ of the Hilbert component through $[E]$, take its universal curve, and normalize the irreducible surface component dominating $B$. Denote the resulting proper surface family by $U\to B$ and its evaluation by

$$
e:U\longrightarrow X.
$$

Near the central fibre the universal family is already smooth: the node has the local smoothing equation $xy=u$. Nearby members are smooth connected elliptic curves of $H$-degree two. They are distinct, so their evaluation has an actual algebraic prime surface image

$$
S=e(U)\subset X.
\tag{3}
$$

This construction does not yet say that $S$ is normal, rational, or anticanonical.

Write the central fibre as $C_0+D_0$. The fibre intersection gives

$$
(C_0+D_0)D_0=0,\qquad C_0D_0=1,
\qquad\boxed{D_0^2=-1.}
\tag{4}
$$

Evaluation is immersive along all of $D_0$. Indeed, the elementary normal modification on the rational component gives

$$
N_{E/X}|_D\simeq\mathcal O_D\oplus\mathcal O_D(-1).
$$

The smoothing normal section has nonzero image in the node-smoothing line, so it is the nowhere-zero section of the trivial summand. Away from the node this makes the evaluation differential have rank two. At the node, $xy=u$ and the nonzero smoothing coefficient give the local image as a smooth surface graph, proving the same assertion there.

This supplies a smooth local surface branch along the rational tail. It does not prevent other points of the proper universal family from mapping to that branch or to the same points of $D$.

## Degree two removes generic multiple evaluation

**Theorem.** If

$$
H^2S>4,
\tag{5}
$$

then evaluation is generically birational onto $S$.

**Proof.** Resolve the surface $S$. General moving member curves lift birationally to distinct curves $F$ of genus one on this resolution. The pullback of $H$ is nef and big, has square $H^2S$, and has degree two on $F$. Since $F$ moves, $F^2\ge0$. The surface Hodge index theorem gives

$$
(H^2S)F^2\le(HF)^2=4.
$$

Condition (5) and integrality force $F^2=0$. Distinct general members have zero intersection and are disjoint. Hence a very general point of the swept surface lies on only one member. Each member is itself an embedded curve in $X$, so evaluation has generic degree one. After resolving the parameter map, these curves form an elliptic fibration on a smooth model of the surface. $\square$

In Picard rank one, (5) follows from $V=H^3>4$. Indeed $HD=1$ makes $H$ numerically primitive. Every prime divisor $S$ is then numerically $aH$ with an integer $a\ge1$, so $H^2S=aV>4$.

The theorem removes generic multiple-cover ambiguity. It does not remove conductor branches meeting the central rational tail.

## The exact conductor cost of algebraizing the local branch

Assume (5), and let $\nu:\overline S\to S$ be the normalization. The central $D_0$ identifies with a curve in the smooth locus of $\overline S$, still with self-intersection $-1$.

Here is why possible exceptional fibres of evaluation do not change this local assertion. A positive-dimensional evaluation fibre over a point of $D$ could not be vertical over $B$: every universal fibre is an actual subscheme of $X$, and normalization is finite. If it were horizontal, properness over $B$ would make it meet the central fibre. That would contradict the local immersion and the fact that the central fibre embeds as $C\cup D$. Thus evaluation is finite over a neighborhood of $D$. Its birational factor to the normal surface $\overline S$ is an isomorphism near the central $D_0$.

Since $S$ is a Cartier Gorenstein surface in the smooth CY threefold, normalization adjunction gives

$$
K_{\overline S}+B_{\rm cond}=\nu^*(S|_S),
\tag{6}
$$

where the conductor divisor is effective and Cartier near $D_0$. This is the same finite-duality conductor formula used in [singular-center-extraction.md](singular-center-extraction.md#singular-curve-extraction-and-the-conductor-correction); only its restriction to the smooth neighborhood of $D_0$ is needed here. Adjunction on that rational curve gives $K_{\overline S}D_0=-1$. Therefore

$$
\boxed{SD=-1+B_{\rm cond}D_0.}
\tag{7}
$$

This is the global correction missing from the local negative-normal calculation. Even generically birational evaluation can have other branches at points of $D$, and their conductor contributes to (7).

In Picard rank one write $S\equiv aH$, and decompose the conductor near $D_0$ as

$$
B_{\rm cond}=bD_0+B',\qquad D_0\not\subset\operatorname{Supp}B'.
$$

Then (4) and (7) give the quantitative necessity

$$
\boxed{B'D_0=a+b+1\ge b+2.}
\tag{8}
$$

Thus simply identifying whole vertical copies of $D$ cannot compensate for the negative branch. Additional conductor components must cross it with total intersection multiplicity at least two; if $D_0$ itself is a conductor component, that total is at least three. This is an actual condition on the surface produced by the Hilbert family, not an abstract formal-branch count.

## A usable sufficient criterion for a negative source prime

A concrete global condition removes the correction:

$$
\boxed{e^{-1}(D)=D_0\quad\text{set-theoretically}.}
\tag{9}
$$

Equivalently, every other member of the proper Hilbert family, including its boundary, misses $D$. The properness requirement matters; checking only nearby smooth members does not establish (9).

Under (9), the finite map near $D_0$ has only one point in every fibre and is immersive there. The fibres are therefore reduced; Nakayama's lemma for the finite local algebra makes the map an isomorphism onto its image near $D$. Consequently $S$ is smooth along $D$, the conductor term vanishes, and

$$
\boxed{SD=-1.}
\tag{10}
$$

This produces an actual effective source prime and a projectively available negative extremal operation for $(X,\varepsilon S)$, $0<\varepsilon\ll1$. It does not assume that the ray of $D$ itself is extremal. It is impossible in Picard rank one.

Accordingly, in the Picard-one, $V>4$ sector, any genuine fixed-source smoothing of $C\cup D$ necessarily has returning members in its proper Hilbert component and the conductor charge (8). This is a stronger conclusion than the earlier ambiguity about generic evaluation degree.

Normal acyclicity does not establish the no-return criterion in this argument. It makes the relative Hilbert germs at $[C]$ and $[D]$ uniquely lift over an ambient deformation; on the fixed source these two component germs are isolated. A different degree-two member meeting $D$ is not a deformation of $D$, however, and a boundary member containing a copy of $D$ need not lie in its component Hilbert germ either. Thus the already proved uniqueness statement supplies no control of the proper degree-two family over such members. Proving (9), or bounding the horizontal and crossing conductor in (8), requires additional global information about that family.

If further global information identifies the produced surface as smooth rational anticanonical with $K_S^2=0$, the bounded program of [elliptic-incidence-class.md](elliptic-incidence-class.md#A-bounded-projective-program-for-that-actual-surface) applies. Neither that identification nor rationality follows solely from (9): (10) supplies a negative source prime, while the nine-curve count requires the previously stated rational-surface hypotheses.

## The raw first image detects an integrated family

There is another global consequence in the retained small ordinary-graph scope. Suppose the raw degree-one image is $Y_0$, its normalization is $Y$, and the graph map $G\to Y$ is small and birational, as in [elliptic-ruled-quadric.md](elliptic-ruled-quadric.md).

For every nearby smooth degree-two elliptic member $E_t$, the actual restriction $R_1\to H^0(E_t,H)$ is onto. This follows from the central reduced-base jet argument in [elliptic-incidence-class.md](elliptic-incidence-class.md#What-the-nodal-union-adds) and openness of the restriction rank. Thus the degree-one map restricts to a double cover of a line on $E_t$. These curves avoid the finite complete base.

Their union is the surface $S$. Its strict transform in $G$ is not an exceptional divisor of the small map, so that map is an isomorphism at its generic point. The finite normalization $Y\to Y_0$ must consequently identify two generic points along the moving curves on this surface. Hence

$$
\boxed{\text{an actual fixed-source union smoothing forces a divisorial nonnormal locus in }Y_0.}
\tag{11}
$$

If the raw image is normal in codimension one, such an integrated Hilbert family cannot exist. In the $\epsilon=0$ branch, its one-dimensional Hilbert tangent direction must then be obstructed at a finite order $m$ in (2). No uniform bound for that order follows.

## A common formal branch needs actual factorization

Degeneracy of the quadratic normal image is weaker than producing a formal Cartier surface common to the actual sections. There is a precise global obstruction to the latter in the section-atomic scope.

Suppose two independent actual sections of $H$ shared a height-one formal factor along $C$. On a regular local ring of $X$, if their algebraic germs had no common height-one factor, they would form a regular sequence. Faithfully flat completion preserves that property, contradicting the common formal height-one factor. Thus their algebraic zero divisors share an actual prime component $A$ through $C$. Dividing both sections by it gives

$$
h^0(X,H-A)\ge2,
$$

contrary to section atomicity.

Therefore a common normal direction or pure quadratic generator cannot be treated as a common formal surface branch of a space of at least two actual degree-one sections. Higher-order terms must separate such branches at some finite stage unless an actual divisorial fixed part exists. This argument does not rule out a surface containing $C$ that is not a common component of those sections, and it does not bound the separation order.

## Remaining bridge

The new construction begins after one genuine global gate: a nonconstant fixed-source union deformation. At that point the Hilbert scheme algebraizes the family, degree two controls generic evaluation, and (7) records exactly how additional branches alter the desired negative source divisor. The no-return criterion (9) is sufficient for an actual negative prime; the Picard-one alternative forces the nonzero conductor charge (8).

The ambient incidence class can vanish without proving this fixed-source deformation exists, and an integrated family can still have the returning branches measured by (8). A reverse theorem from persistent incidence or degenerate quadratic normal data to the rational anticanonical surface remains unproved. These two global gates, rather than expected dimension or a formal leading coefficient, are the next targets.
