# The branch defect of a general projection with assigned point jets

Date: 2026-10-28. Status: new general calculation with the generic-existence argument below, pending separate mathematical review. It concerns an actual family of maps from one fixed Calabi–Yau source. The point blowup and very ampleness are hypotheses here; their production and quantitative optimization belong to [the point-jet map-family construction](jet-map-family-production.md).

## Setup and result

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $p_1,\ldots,p_N$ be distinct points with $N\ge1$, and let

$$
a:W=\operatorname{Bl}_{\{p_1,\ldots,p_N\}}X\longrightarrow X,
\qquad E_1,\ldots,E_N\simeq\mathbf P^2
$$

be the blowup and its exceptional divisors. Let $H$ be ample Cartier and let $q,k\ge1$ be integers such that

$$
A=q\left(a^*H-k\sum_iE_i\right)
\quad\text{is very ample}.
\tag{1}
$$

Put $r=qk$ and $e=A^3$. There is a nonempty Zariski-open set of four-dimensional subspaces of $H^0(W,A)$ defining finite morphisms

$$
h:W\longrightarrow\mathbf P^3
\tag{2}
$$

of degree $e$, for which the following statements hold.

* The ramification is simple in codimension one: over a general point of each target branch component there is exactly one ramified point, of index two, and every other sheet is unramified.
* No surface $h(E_i)$ is a component of the target branch divisor. Thus the **entire** fibre over its generic point is étale.
* If $R$ is the ramification divisor and $D\subset\mathbf P^3$ is the reduced target branch divisor, then

    $$
    h_*R=D,
    \qquad
    \boxed{d:=\deg D=4e+2Nr^2.}
    \tag{3}
    $$

Let $L/\mathbf C(\mathbf P^3)$ be the normal closure of the resulting field inclusion $\mathbf C(X)=\mathbf C(W)$. Write $B_W$ and $B_X$ for the reduced divisorial branch supports of the normalizations in $L$ over $W$ and over the **original** $X$, respectively. Then

$$
\boxed{B_W=h^*D-2R,}
\tag{4}
$$

and

$$
\boxed{
B_X\sim q(d-8)H,
\qquad
\operatorname{mult}_{p_i}B_X=r(d-8)+4
\quad(1\le i\le N).}
\tag{5}
$$

Every branch prime on $X$ has inertia order two in $L/\mathbf C(X)$. Nevertheless the normalization over the original $X$ is not log canonical. In fact the given very ampleness already forces $e\ge6$, and (5) gives $\operatorname{mult}_{p_i}B_X\ge22$.

The construction therefore produces an actual open family with only simple divisorial inertia and a persistent, very bad point-centred branch valuation after blowing down the assigned base points. Generality of the projection does not remove this defect.

## Generic projection with control at the exceptional divisors

Let $V=H^0(W,A)$. Choose two general sections $s_0,s_1$ and set

$$
C=(s_0=s_1=0)\subset W.
$$

Bertini and connectedness of ample complete intersections make $C$ a smooth connected curve. It meets each $E_i$ transversely in $r^2$ points, because

$$
A|_{E_i}\simeq\mathcal O_{\mathbf P^2}(r).
\tag{6}
$$

The image of $V$ in $H^0(C,A|_C)$ is a very ample linear series, since it is the restriction of the given embedding of $W$. Choose two more sections $s_2,s_3$ so that their restrictions define a general pencil in this induced embedding of $C$. In characteristic zero such a pencil is basepoint free on $C$, has only simple ramification, and has distinct branch values. This is the dimension-one case of [SGA 7 II, Exposé XVII, Theorem 2.5.2](https://grothendiecksga.com/read/sga7/en/17-2.html).

The pencil can also be chosen so that the images of all the finitely many marked points

$$
C\cap\bigcup_iE_i
$$

avoid its branch values. Here is a direct incidence check. In the dual projective space of the induced curve embedding, the hyperplanes through a marked point form a hyperplane. It is not contained in the discriminant: a general hyperplane through that point meets the curve transversely there and everywhere else. Its intersection with the discriminant therefore has codimension two. A general pencil line avoids this closed subset. Repeating the argument for the finite marked set imposes finitely many compatible open conditions.

The four sections have no common zero on $W$, because their only possible common zeros lie on $C$, where the last two have no common zero. They define (2), with $h^*\mathcal O(1)=A$. Since $A$ is ample, no fibre can contain a curve, so the projective morphism $h$ is finite. It is surjective and has degree $A^3=e$.

These choices describe a nonempty open set in the flag parameter space of a two-dimensional subspace inside a four-dimensional subspace of $V$. The flag projection to $\operatorname{Gr}(4,V)$ is smooth and open. Thus the following properties hold on a nonempty open set of actual four-section projections, rather than only for one chosen pencil.

### Detecting all divisorial ramification on the curve

Let $\ell=(x_0=x_1=0)\subset\mathbf P^3$. Then $C=h^{-1}\ell$, and adjunction identifies the ramification divisor of $h_C:C\to\ell$ with

$$
R_{h_C}=R|_C.
\tag{7}
$$

The left side is reduced. Every component of $R$ meets $C$, because its finite image is a projective surface and meets $\ell$. Consequently every coefficient of $R$ is one. The finite-map ramification formula makes every ramification index along a prime of $R$ equal to two.

There cannot be two ramified sheets above the generic point of a target branch component, or a residue degree greater than one on a ramification component. Indeed, pushforward and restriction to $\ell$ give

$$
(h_*R)|_\ell=(h_C)_*R_{h_C}.
\tag{8}
$$

The right side is a reduced sum of points, by the distinct-branch-value property of the pencil. Every branch surface meets $\ell$, so a coefficient greater than one in $h_*R$ would contradict (8). This proves $h_*R=D$ with $D$ reduced and proves the stated simple branching.

If $h(E_i)$ were contained in $D$, every image of a marked point in $C\cap E_i$ would be a branch value of $h_C$, by (8). The chosen marked-point avoidance excludes this. Hence

$$
\boxed{h(E_i)\not\subset D\quad\text{for every }i.}
\tag{9}
$$

The target branch divisor is the entire nonétale image of this finite map between smooth varieties, so (9) means that all the sheets over the generic point of $h(E_i)$ are unramified. It is stronger than merely saying that $E_i$ is not a component of $R$.

The general projection framework and the formula $R\in|K_W+4A|$ are also recorded in [Deopurkar–Duryev–Patel, *Ramification divisors of general projections*, §1–2](https://arxiv.org/pdf/1901.01513). The curve-pencil argument above supplies the additional simple-branch and marked-divisor assertions needed here.

## The target branch degree

For the blowup of distinct points on a smooth threefold with trivial canonical bundle,

$$
K_W=2\sum_iE_i.
$$

The ramification formula for (2) therefore gives

$$
R\sim K_W-h^*K_{\mathbf P^3}
=2\sum_iE_i+4A.
\tag{10}
$$

As $h_*R=D$, projection formula and (6) give

$$
d=R A^2=4A^3+2\sum_iE_iA^2
=4e+2Nr^2.
$$

This proves (3). The discriminant degree counts the full ramification pushforward here because it has just been proved reduced; that reduction is not assumed for an arbitrary degree-$e$ map.

## Branch of the normal closure over the blown-up source

At the generic point of a component of $D$, the inertia action on the $e$ sheets is a transposition. There is one orbit of length two and $e-2$ fixed sheets.

The normal closure over $W$ is unramified at the ramified sheet of $h$, since that intermediate sheet has already absorbed the index-two inertia. It is ramified with index two at each of the unramified sheets. Thus the reduced branch support over $W$ is exactly the residual divisor in

$$
h^*D=2R+B_W.
$$

There is no additional divisorial branch away from $h^{-1}D$, because the normal closure of a finite étale cover is finite étale. This proves (4) as an equality of divisors, not just a numerical equivalence. The residual divisor is reduced even if some of its components map to $D$ with residue degree greater than one.

One may also identify the full generic monodromy as $S_e$: the connected curve cover $C\to\mathbf P^1$ is simply branched, so its transitive monodromy group is generated by transpositions and equals $S_e$. This group is a subgroup of the monodromy of $h$, forcing equality. The divisor formula (4) needs only the codimension-one transposition description.

By (9), $B_W$ contains none of the exceptional $E_i$. The normal-closure cover is also unramified at the generic point of each $E_i$.

## Exact multiplicity after blowing down

Branching at primes is invariant under the identification of the source function fields. Since $a$ is an isomorphism away from the assigned points and $B_W$ has no exceptional component,

$$
B_X=a_*B_W
$$

is reduced, and $B_W$ is its strict transform. Equations (4) and (10) give

$$
\begin{aligned}
B_W
&\sim dA-2R\\
&\sim(d-8)A-4\sum_iE_i\\
&\sim q(d-8)a^*H-\bigl(r(d-8)+4\bigr)\sum_iE_i.
\end{aligned}
\tag{11}
$$

Pushing forward proves the class statement in (5). For the multiplicity, the ordinary blowup formula is

$$
a^*B_X=B_W+\sum_i\operatorname{mult}_{p_i}(B_X)E_i.
\tag{12}
$$

The exceptional divisor classes are independent of $a^*\operatorname{Pic}(X)$: restriction to $E_i$ detects the corresponding coefficient because $E_i|_{E_i}=\mathcal O_{\mathbf P^2}(-1)$. Comparing (11) and (12) therefore gives the exact multiplicity in (5). The comparison is not merely an upper or lower multiplicity estimate.

All divisorial branch inertia orders on $X$ remain two, since its prime divisors correspond to the nonexceptional primes of $W$. Thus the branch boundary for the Galois cover of the original source is

$$
\Delta_X=\frac12B_X.
\tag{13}
$$

## The point-centred non-lc valuation

The exceptional valuation of $E_i$ over the original smooth threefold has log discrepancy $A_X(E_i)=3$. Put

$$
\mu=r(d-8)+4.
$$

Its pair discrepancy is therefore

$$
\boxed{A_{X,\Delta_X}(E_i)=3-\frac\mu2.}
\tag{14}
$$

In particular, $\mu\ge6$ makes the pair non-klt and $\mu>6$ makes it non-lc. In the present very ample point-blowup setup, the latter inequality always holds, as follows.

The smooth complete-intersection curve $C$ has degree $e$ in its induced projective embedding. Adjunction gives

$$
g(C)=1+\frac12(K_W+2A)A^2=e+Nr^2+1.
\tag{15}
$$

A general plane projection of the embedded smooth curve is birational onto a degree-$e$ plane curve. Its arithmetic genus bounds $g(C)$, so

$$
e+Nr^2+1\le\frac{(e-1)(e-2)}2,
\qquad
\boxed{e(e-5)\ge2Nr^2.}
\tag{16}
$$

Since $N,r\ge1$, this implies $e\ge6$. Equations (3) and (5) then give $d-8\ge18$ and $\mu\ge22$, hence

$$
A_{X,\Delta_X}(E_i)\le-8.
\tag{17}
$$

For the finite normalization $Z_X=\operatorname{Norm}_L(X)$, the finite-cover discrepancy formula multiplies (14) by the positive ramification index of an extension valuation. In fact that index is one here, because the cover over $W$ is unramified along $E_i$ by (9). Thus $Z_X$ is not log canonical. Its canonical divisor is rational Cartier because $K_{Z_X}=q_X^*(K_X+\Delta_X)$ for the finite Galois cover $q_X:Z_X\to X$.

## Deformation implication and scope

The simple-branch and exceptional-image avoidance conditions hold on a nonempty open set of projections of the fixed very ample pair $(W,A)$. On that open set, $e$, $d$, the divisor class of $B_X$, and every point multiplicity in (5) are fixed. Thus varying the actual four-section map inside this incidence cannot remove the displayed non-lc valuation on the original source. It persists even though the map on $W$ is finite between smooth varieties and every divisorial inertia group on $X$ is of order two.

The calculation does not prove that all projections of $(W,A)$ have the same branch support or singularity type. At special projections, higher inertia or coincident branch behaviour can replace (4). Nor does it forbid changing the base scheme, changing the line bundle, choosing another target field, or selecting a different rational map of $X$.

This is a general point-jet mechanism on a fixed source, not a family with unbounded Calabi–Yau Hodge numbers. It identifies a concrete failure of canonical normalization under generic perturbation that retains the assigned blowup data. The absolute Hodge-bound question remains unresolved.
