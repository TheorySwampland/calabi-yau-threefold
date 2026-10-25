# Quartic generation from a free double

Date: 2026-10-25. Status: new section-ring generation theorem, pending separate mathematical review. The actual even-cover section ring is generated in degrees at most four, including the five remaining cases with possible degree-one base curves. The proof uses an integral moving curve and Gorenstein duality, and does not require that the complete intersection of two degree-one divisors be integral. Quartic generation does not itself supply a negative cone deformation.

## Result

Let $T$ be a normal projective threefold and $P$ an ample Cartier divisor. Assume its full section ring

\[
R=\bigoplus_{n\ge0}H^0(T,nP)
\]

is Cohen–Macaulay and Gorenstein, with $R_0=\mathbf C$ and $\omega_R\simeq R$. Suppose that $|P|$ has no fixed divisor, its rational map has three-dimensional image, $h^0(T,P)\ge5$, and $|2P|$ is free. Then

\[
\boxed{R\text{ is generated as a }\mathbf C\text{-algebra by }R_1,R_2,R_3,R_4.}
\tag{1}
\]

The degree-one map may have base curves. It is enough for the moving system on a resolution to have an integral general member and an integral intersection of two general members; these properties hold here by Bertini.

For the actual even-scroll cover, write $U=X^{\dagger}$, $L=H^{\dagger}$ and $U\to T$ for its small ample model, with $L$ pulled back from $P$. The [full-ring calculation](even-cover-conductor-algebra.md#full-ring-and-quadratic-intermediate-algebra), [birationality theorem](even-cover-birational-polarization.md) and [free-double theorem](near-high-chern-quadratic-freeness.md) verify these hypotheses. Therefore its actual full ring satisfies (1) for every $V\ge730$, without a minimum hypothesis on $L$. The source full section ring satisfies the same bound.

## A moving-curve rank lemma

Resolve the base ideal of $|P|$:

\[
\pi:\widetilde T\longrightarrow T,
\qquad \pi^*P=M+F,
\qquad |M|\text{ free},\quad F\ge0.
\]

Multiplication by the defining section of $F$ identifies $H^0(\widetilde T,M)$ with $R_1$. Choose two general sections $x,y\in R_1$. Write $D_x,D_y\in|M|$ for their moving divisors. Bertini gives an integral $D_x$ and an integral curve

\[
C=D_x\cap D_y.
\]

The curve is not contained in $F$: its image under $|M|$ is a general codimension-two linear section of the three-dimensional image, whereas the image of each component of $F$ has dimension at most two.

The restriction map

\[
R_1/\langle x,y\rangle
\longrightarrow H^0(C,\pi^*P|_C)
\tag{2}
\]

is injective. Indeed, first use

\[
0\longrightarrow\mathcal O_{\widetilde T}
\xrightarrow{x}M\longrightarrow M|_{D_x}\longrightarrow0.
\]

Its global-section kernel is $\mathbf Cx$. On the integral projective surface $D_x$, the analogous sequence for the Cartier divisor $C$ has kernel $\mathbf Cy|_{D_x}$, since $H^0(D_x,\mathcal O_{D_x})=\mathbf C$. Thus a section of $M$ vanishing on $C$ lies in $\langle x,y\rangle$. Multiplication by the section of $F$ is injective on $C$, proving (2).

Put $s=\dim R_1$. It follows that for every $a\in R_1\setminus\langle x,y\rangle$, multiplication by its restriction to the integral curve gives a space

\[
\dim\bigl(a|_C\cdot R_1|_C\bigr)=s-2.
\tag{3}
\]

No assertion that $R/(x,y)$ is a domain is needed. Its projective complete intersection can retain every degree-one base curve as an extra component.

## Two quadratic parameters

The absence of a fixed divisor makes the common zero locus of general $x,y$ on $T$ at most one-dimensional. Since $|2P|$ is free, choose $q_1,q_2\in R_2$ with no common zero on that locus. Thus

\[
x,y,q_1,q_2
\]

form a homogeneous system of parameters of degrees $(1,1,2,2)$. Cohen–Macaulayness makes it a regular sequence. Its Artinian quotient

\[
\mathcal A=R/(x,y,q_1,q_2)
\tag{4}
\]

is graded Gorenstein, with

\[
\omega_{\mathcal A}\simeq\mathcal A(6),
\qquad \mathcal A_6\simeq\mathbf C,
\qquad \mathcal A_n=0\quad(n>6).
\tag{5}
\]

Here the shift is the sum of the four parameter degrees, since $\omega_R\simeq R$. Multiplication gives perfect pairings

\[
\mathcal A_i\times\mathcal A_{6-i}\longrightarrow\mathcal A_6.
\tag{6}
\]

This is graded Artinian Gorenstein duality; see, for example, the formulation in [Bricalli–Favale–Pirola, Section 2](https://link.springer.com/article/10.1007/s00029-023-00882-7). It applies to the positive grading here and does not assume generation in degree one.

There is no nonzero $\bar a\in\mathcal A_1$ annihilating $\mathcal A_1$. Otherwise a lift $a\in R_1\setminus\langle x,y\rangle$ would satisfy

\[
aR_1\subset xR_1+yR_1+\langle q_1,q_2\rangle
\quad\text{inside }R_2.
\tag{7}
\]

Restricting (7) to the curve $C$ above makes its left side have dimension $s-2$ by (3), while its right side has dimension at most two. Since $s\ge5$, this is impossible. Hence

\[
\boxed{\{a\in\mathcal A_1:a\mathcal A_1=0\}=0.}
\tag{8}
\]

## Removing the top generator degrees

Under the perfect pairing $\mathcal A_1\times\mathcal A_5\to\mathcal A_6$, the annihilator of the product subspace $\mathcal A_1\mathcal A_4\subset\mathcal A_5$ consists exactly of those $a\in\mathcal A_1$ with $a\mathcal A_1=0$. Indeed, orthogonality says that $ab$ pairs to zero with every element of $\mathcal A_4$, for every $b\in\mathcal A_1$; the pairing $\mathcal A_2\times\mathcal A_4$ is perfect. Equation (8) therefore gives

\[
\mathcal A_5=\mathcal A_1\mathcal A_4.
\tag{9}
\]

Also $\mathcal A_1\ne0$, so its perfect pairing with $\mathcal A_5$ gives

\[
\mathcal A_6=\mathcal A_1\mathcal A_5.
\tag{10}
\]

Consequently $\mathcal A$ is generated in degrees at most four. Lifting these generators together with the parameters gives (1), by induction on degree: any discrepancy after lifting is a sum of the parameters times lower-degree elements of $R$.

## Exact remaining quartic obstruction

The argument isolates what would be required to improve (1) to cubic generation. The degree-four indecomposable quotient is

\[
\mathcal Q_4=
\mathcal A_4/
\bigl(\mathcal A_1\mathcal A_3+\mathcal A_2\mathcal A_2\bigr).
\]

By (6), its dual is exactly

\[
\boxed{\mathcal Q_4^*\simeq
\{a\in\mathcal A_2:
a\mathcal A_1=0,\ a\mathcal A_2=0\}.}
\tag{11}
\]

The parameters have degree at most two, so the degree-four indecomposable quotient is unchanged when passing from $R$ to $\mathcal A$. Thus (11) is an exact criterion for the absence of actual quartic generators, rather than a Hilbert-series necessary condition. The moving-curve argument proves (8) in degree one; it does not prove that the degree-two space in (11) vanishes.

In the actual cover, the parameters can all be chosen invariant: the source degree-one system already has three-dimensional image and the invariant degree-two subsystem is free. The quotient and every multiplication map above are then equivariant. The Gorenstein socle has invariant character, because the involution preserves the Calabi–Yau volume form and all four parameters are invariant. Accordingly (11) respects the invariant and anti-invariant summands, and generators in (1) can be chosen as eigenvectors.

Quartic generation supplies neither finite degree-one base nor a negative tangent of the full cone. The precise cubic-generation theorem with finite degree-one base remains a separate stronger result. In particular, the remaining quartic obstruction (11) cannot be discarded merely from the free doubled system or the known dimensions of its eigenspaces.

The [canonical fixed-cycle interpretation](even-cover-quartic-fixed-cycle.md) now places any nonzero obstruction (11) on a general invariant Du Val surface section. It forces positive first cohomology of the full canonical fixed part and a disconnecting fixed subcycle with numerical data $(KA,A^2,p_a(A))=(0,-2,0),(1,-1,1)$ or $(2,0,2)$. Its two positive rows are Francia cycles, while the null-root alternative can coexist with cohomology elsewhere; unconditional cubic generation is not inferred.

The [uniform quartic bound](even-cover-quartic-generator-bound.md) bounds the actual remaining generator space by thirty in the five positive-base rows, including at most fifteen invariant generators. The [cubic-subalgebra theorem](cubic-subalgebra-cartier-normalization.md) further uses (9)–(10) to show that the full ring is generated as a module over $\mathbf C[R_1,R_2,R_3]$ by the unit and those quartics. It also proves that $|3L|$ is free and that the corresponding cubic projective model has an actual Cartier polarization. These conclusions retain possible degree-one base curves and do not imply cubic generation.

The later [canonical moving-volume theorem](canonical-moving-volume-bound.md#the-two-additional-source-rows) bounds the original source volume by $V\le254016$ throughout $c_2(X)H\ge2V-8$, with arbitrary degree-one base locus. Every established even-scroll cover comes from that range. Thus eliminating the bounded quartic space or proving finite degree-one base is no longer required to close this actual cover branch under the accepted Hodge-transfer inputs. The five-row algebra and base-locus statements above record independent structural bounds; they are not a remaining unbounded-volume frontier.
