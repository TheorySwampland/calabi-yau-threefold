# Intersection cohomology bound for finite covers

Date: 2026-10-14. Status: complete deduction from the cited stratification and intersection-complex results, pending independent review.

Finite covers of bounded degree, with branch support in a bounded family of projective pairs, have uniformly bounded rational intersection Betti numbers. Any smooth proper small resolutions of those covers consequently have uniformly bounded ordinary Betti numbers. The proof works through permutation local systems on the branch complement; it does not require constructing a bounded algebraic family of the covers or of their resolutions.

## Precise hypothesis

Fix an integer $n\ge1$ and an integer $M\ge1$. Suppose the pairs $(Y,B)$ under consideration occur among the fibers of finitely many projective morphisms

$$
\mathcal Y\longrightarrow T
$$

of complex schemes of finite type, equipped with finitely many labeled closed subschemes $\mathcal B_i\subset\mathcal Y$. Here $Y$ is normal and integral of dimension $n$, and $B$ is the union of the supports of the labeled fiber subschemes. Assume $B\ne Y$.

For each such pair, consider finite surjective morphisms

$$
f:W\longrightarrow Y,
\qquad 1\le\deg f\le M,
\tag{1}
$$

with $W$ normal and integral, such that $f$ is étale over $Y\setminus B$. It would suffice to require étaleness over $Y_{\mathrm{reg}}\setminus B$ instead. The labels and the possibly nonreduced structures on the $\mathcal B_i$ play no further role: this argument uses only their supports and the stated étaleness condition.

The boundedness hypothesis is actual finite-type boundedness of the pairs. Birational boundedness of the pairs, or boundedness of $Y$ while allowing unbounded branch supports, is not substituted for this hypothesis.

**Theorem.** The vectors

$$
\bigl(\dim_{\mathbb Q}IH^i(W,\mathbb Q)\bigr)_{i=0}^{2n}
\tag{2}
$$

take only finitely many values. If, in addition, a cover admits a smooth proper small resolution $\pi:X\to W$, the ordinary rational Betti vector of $X$ belongs to the same finite collection.

In particular, when $n=3$ and the resolutions are smooth projective strict Calabi–Yau threefolds, their Hodge pairs and Hodge-number sums are uniformly bounded. Terminality, the Gorenstein condition and triviality of the canonical class are not required for the intersection-cohomology assertion itself.

## Finite stratified topology

After a finite stratification of the parameter spaces, we may work with flat families over smooth locally closed bases. Enlarge the labeled closed set by the relative nonsmooth locus. On every relevant fiber this replaces $B$ by

$$
B^+=B\cup\operatorname{Sing}Y,
\qquad U=Y\setminus B^+.
\tag{3}
$$

Then $U$ is smooth, dense and connected, and every cover in (1) is finite étale over $U$.

There are finite algebraic Whitney stratifications of the family and its base compatible with all the labeled closed sets, such that the family is locally topologically trivial along each connected base stratum, preserving the fiber strata. The algebraic-map statement is [de Cataldo–Migliorini, *The Hodge theory of algebraic maps*, Theorem 3.2.3, p. 710](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/HTAMAnnENS.pdf#page=18). Applying the stratification construction compatibly with the finitely many closed labels retains the complements in (3).

Every algebraic stratum has finitely many connected components. Along any such component, composing local trivializations along a path identifies the stratified pairs $(Y,B^+)$ at its endpoints. Thus there are only finitely many relevant stratified topological types of pairs $(Y,U)$.

Fix one representative $(Y_0,U_0)$ for each type. The group $\pi_1(U_0)$ is finitely generated. For example, a finite semialgebraic triangulation of the compact pair $(Y_0,B^+_0)$ identifies $U_0$ with the complement of a subcomplex; that complement has the homotopy type of a finite CW complex. This also shows that the finiteness used here does not require compactness of $U_0$.

## Finite permutation monodromy

Restrict a cover to $U$:

$$
f_U:U'=f^{-1}(U)\longrightarrow U.
$$

It determines the rank-$d$ permutation local system

$$
\mathcal L=(f_U)_*\mathbb Q_{U'},
\qquad d=\deg f\le M.
\tag{4}
$$

After transporting to a chosen representative $U_0$, its monodromy comes from a homomorphism

$$
\pi_1(U_0)\longrightarrow\mathfrak S_d.
\tag{5}
$$

If $\pi_1(U_0)$ has $g$ generators, there are at most $(d!)^g$ such homomorphisms before conjugacy. Since $d\le M$, only finitely many local systems (4) can occur on each representative. No claim is made that all of these homomorphisms are realized by the algebraic covers under consideration; counting a finite superset is sufficient.

Consequently the pairs $(Y,U)$ together with the local systems $\mathcal L$ have only finitely many stratified topological types.

## Finite pushforward

Normalize the intersection complex perversely, so that $IC_Z|_{Z_{\mathrm{reg}}}=\mathbb Q[\dim Z]$. Write $j:U\hookrightarrow Y$ and $j':U'\hookrightarrow W$. Then

$$
IC_W=j'_{!*}\mathbb Q_{U'}[n].
$$

A finite morphism is proper and is exact for the perverse $t$-structure. The intermediate extension is the image of the natural map from the perverse extension by zero to the perverse direct image. Proper base change and composition of direct images therefore give

$$
\begin{aligned}
Rf_*IC_W
&=Rf_*j'_{!*}\mathbb Q_{U'}[n]\\
&\simeq j_{!*}(f_U)_*\mathbb Q_{U'}[n]\\
&=IC_Y(\mathcal L).
\end{aligned}
\tag{6}
$$

The perverse exactness and intermediate-extension facts used here are stated in [de Cataldo–Migliorini, §§3.7–3.8, pp. 716–717](https://www.math.stonybrook.edu/~mde/MyPublishedPapers/HTAMAnnENS.pdf#page=24). Equivalently, (6) follows from the strict support and cosupport characterization: finite maps preserve support dimensions and proper pushforward commutes with Verdier duality.

Taking hypercohomology yields

$$
IH^i(W,\mathbb Q)
\simeq\mathbb H^{i-n}\bigl(Y,IC_Y(\mathcal L)\bigr).
\tag{7}
$$

A stratum-preserving homeomorphism of pairs transports the intersection complex with its local system and preserves these hypercohomology groups. There are only finitely many possibilities for their input by the preceding two sections. Each group is finite-dimensional, so (7) proves the finiteness assertion (2).

## Small resolution

For a proper small resolution $\pi:X\to W$ with $X$ smooth of dimension $n$,

$$
R\pi_*\mathbb Q_X[n]\simeq IC_W,
\qquad
H^i(X,\mathbb Q)\simeq IH^i(W,\mathbb Q).
\tag{8}
$$

This is the small-map intersection-complex identification; see [de Cataldo–Migliorini, *The decomposition theorem, perverse sheaves and the topology of algebraic maps*, Remark 4.2.4](https://arxiv.org/pdf/0712.0349#page=56). Smallness here means that every nondense fiber-dimension stratum satisfies $\dim S+2\dim\pi^{-1}(w)<n$.

There is also a direct proof of the needed consequence. The composition $h=f\circ\pi:X\to Y$ is small, since $f$ is finite and preserves the dimensions of the images of fiber-dimension loci. Over $U$, it is the covering defining (4). The same small-map statement gives $Rh_*\mathbb Q_X[n]=IC_Y(\mathcal L)$, recovering (7)–(8) in one step.

In dimension three, a proper birational morphism from a smooth threefold which is a small resolution in the birational sense has no exceptional divisors. Its positive-dimensional fibers are curves over finitely many points, so it is also small in the intersection-cohomology sense used in (8). Thus no separate bound on the number or configuration of exceptional curves is needed.

For a smooth projective strict Calabi–Yau threefold,

$$
h^{1,1}(X)=b_2(X),
\qquad
h^{2,1}(X)=\frac{b_3(X)-2}{2}.
$$

The finite Betti collection therefore proves the asserted Hodge bound. The constant depends only on the fixed finite-type family of branch pairs and on $M$; no effective value is extracted.

## Scope

This argument closes the topological boundedness step once the bounded branch-pair family, uniform cover-degree bound, and existence of smooth small resolutions have been supplied. It does not prove those geometric inputs, establish algebraic boundedness of the normal covers or their resolutions, or construct a simultaneous small resolution. It does not replace a small resolution by an arbitrary resolution, whose additional exceptional divisors can change ordinary Betti numbers.
