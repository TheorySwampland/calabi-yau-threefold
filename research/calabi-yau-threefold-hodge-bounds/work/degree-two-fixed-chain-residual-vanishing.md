# Degree-two fixed chain and residual vanishing

Date: 2026-10-27. Status: new geometric reduction and conditional residual interface, pending separate mathematical review. A reduced degree-two one-section block would be either integral or consist of two arithmetic-genus-one ends joined by a chain of null curves. Its actual Cartier descent makes every multiple available as a scheme in the threefold. Explicit endpoint intersection bounds kill the full residual cohomology at every multiplicity; no extension of a formal section is assumed.

The subsequent [atomic nef-cycle exclusion](atomic-nef-genus-two-cycle-exclusion.md#the-source-consequence) removes every such degree-two block from the actual large-volume minimum source, including the reducible chain and nonreduced nef alternatives. The classification and Cartier descent below form part of that exclusion. The residual criteria remain conditional byproducts for broader settings in which the atomic section threshold is absent; they are not a surviving minimum-source branch.

## Result

Use the actual nonfibred minimum selector $H$ on a smooth strict projective Calabi–Yau threefold $X$, with $V=H^3\ge730$. Let $S\in|H|$ be an actual normal Du Val member, and write

$$
\pi:\Sigma\longrightarrow S,\qquad
K=K_\Sigma=\pi^*(H|_S),\qquad
|K|=|M|+Z.
\tag{1}
$$

Let $D\le Z$ be a connected reduced union of integral fixed components $C$ with $h^0(C,K|_C)=1$, and suppose $KD=2$. The [canonical-resolution theorem](atomic-canonical-resolution-transfer.md#the-full-resolution-forest) gives

$$
D^2=0,\qquad p_a(D)=2,\qquad h^0(D,K|_D)=1,
\tag{2}
$$

and its intersection graph is a forest. Then $D$ is nef and is orthogonal to every $K$-null prime curve. Its support has exactly one of the following forms:

* One integral curve of arithmetic genus two and square zero, disjoint from every $K$-null curve.
* A chain

$$
D=E_1+R_1+\cdots+R_n+E_2,\qquad n\ge0,
\tag{3}
$$

where $KE_i=1$, $p_a(E_i)=1$, $E_i^2=-1$, and the $R_j$ are smooth rational $(-2)$-curves with $KR_j=0$. Every adjacent intersection is one transverse meeting at smooth points of the components. There are no extra null branches or contacts with any null curve outside this chain. The end curves may be singular away from their attaching points.

There is an actual effective Cartier divisor $\bar D$ on $S$, with

$$
\boxed{D=\pi^*\bar D,\qquad
\pi_*\mathcal O_{mD}=\mathcal O_{m\bar D},\qquad
R^1\pi_*\mathcal O_{mD}=0\quad(m\ge1).}
\tag{4}
$$

In particular $m\bar D\subset S\subset X$ is an actual lci curve for every $m\ge1$, including over singular points of $S$.

Let $P\in\operatorname{Pic}(X)$, and write $\widetilde P=\pi^*(P|_S)$. In the chain case, assume

$$
\widetilde P R_j=0\quad(1\le j\le n),\qquad
\widetilde P E_i\le1\quad(i=1,2),\qquad
\min_i\widetilde P E_i\le0.
\tag{5}
$$

Then

$$
\boxed{H^1\bigl(m\bar D,(2H-P)|_{m\bar D}\bigr)=0
\qquad\text{for every }m\ge1.}
\tag{6}
$$

For an integral degree-two block, the sufficient condition is simply $\widetilde P D\le1$. These are intersection conditions on the actual restricted class. They are not consequences of a total mixed-degree bound on $H^2P$.

If $m\bar D$ is the actual residual base curve in a full double intersection, (6) removes its entire section surplus and supplies the cohomological input for [ambient pencil lifting](atomic-base-residual-transfer.md#ambient-pencil-consequence). The argument retains its full multiplicity and all null-chain contractions.

There is also a nonreduced clean-base obstruction which remains useful independently of the later degree-two exclusion. More generally, let an effective cycle $A$ descend as an actual Cartier divisor $\bar A$ on $S$. If it contains an integral curve $E$ with

$$
p_a(E)=1,\qquad KE=1,\qquad AE=0,
\tag{7}
$$

then the complete ambient base cannot equal $t\bar A$ on a neighborhood of its entire support, for any $t\ge1$. This applies to every multiple of the chain (3), and also to a nonreduced degree-two cycle satisfying (7).

## Nefness and the chain structure

For divisor classes $A,B$ on $\Sigma$, Hodge index gives

$$
\left|AB-\frac{KA\,KB}{V}\right|^2
\le
\left(\frac{(KA)^2}{V}-A^2\right)
\left(\frac{(KB)^2}{V}-B^2\right).
\tag{8}
$$

Every $K$-null prime curve $R$ is a smooth rational $(-2)$-curve. Applying (8) to $D,R$ and using (2) gives

$$
|DR|^2\le\frac8V<1,
\qquad DR=0.
\tag{9}
$$

Let $C$ be a positive-degree component of $D$, and put $e=KC$. Since $D$ is reduced and $KD=2$, one has $e\in\{1,2\}$. Its one-section condition and fixed-subcycle vanishing give $p_a(C)=e$ and $C^2=e-2$. Thus (8) gives

$$
\left|DC-\frac{2e}{V}\right|^2
\le\frac4V\left(\frac{e^2}{V}-e+2\right).
\tag{10}
$$

For $e=2$, this puts $DC$ in $[0,8/V]$, so $DC=0$. For $e=1$, it gives $|DC|\le(2+2\sqrt{V+1})/V<1$; again the integral intersection is zero. The strict inequality already holds for $V>8$. Consequently $D$ is orthogonal to every component of its support. Every prime curve outside that support has nonnegative intersection with the effective divisor $D$, proving nefness.

In the forest graph, an internal null component has $DR_j=-2+\operatorname{valence}(R_j)$. Equation (9) forces valence two. A degree-one component has $DE_i=-1+\operatorname{valence}(E_i)=0$, hence valence one. A degree-two component has square zero and therefore valence zero. These alternatives give exactly (3) or a single degree-two component. A null prime outside $D$ is disjoint from $D$, since its intersection is zero and all local intersections are nonnegative.

The cycle is reduced and connected, hence primitive and numerically one-connected: any decomposition into two nonzero effective subcycles separates the vertices into two nonempty sets, and a connecting edge contributes positively. The line bundle

$$
N=\mathcal O_D(D)
\tag{11}
$$

has degree zero on every component. Since $D\le Z$, fixedness gives $h^0(\Sigma,D)=1$; regularity $q(\Sigma)=0$ then gives $H^0(D,N)=0$. On a chain, degree-zero line bundles are determined by their restrictions to the two end curves, because the rational bridges have trivial degree-zero Picard groups and their gluing graph is a tree. Thus at least one end restriction $N_i=N|_{E_i}$ is nontrivial. No torsion conclusion follows without an additional hypothesis.

## Cartier descent

The following descent statement applies to any effective divisor $A$ on $\Sigma$ with $AR=0$ for every $\pi$-exceptional curve $R$, whether or not $A$ is reduced. Both $A$ and $-A$ are relatively nef. [Nakayama, Theorem 3.1, printed pp. 320–321](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms140301.pdf#page=28), gives relative generation of their line bundles and vanishing of their first direct images for a resolution of rational surface singularities.

Relative generation and degree zero on every exceptional component provide a local section of $\mathcal O_\Sigma(A)$ which is nonzero at one point of an exceptional fibre. Its restriction is constant and nonzero on each adjacent rational component, so it is nowhere zero on the entire connected fibre. Properness permits shrinking downstairs so that it trivializes the line bundle on that whole inverse image. These local trivializations give a line bundle on $S$ whose pullback is $\mathcal O_\Sigma(A)$. The defining section of $A$ descends as well. Thus an effective Cartier divisor $\bar A$ satisfies

$$
A=\pi^*\bar A.
\tag{12}
$$

Applying the same first-direct-image vanishing to $-mA$ and pushing forward the divisor sequence gives

$$
\pi_*\mathcal O_{mA}=\mathcal O_{m\bar A}.
\tag{13}
$$

Also $R^1\pi_*\mathcal O_{mA}=0$: rationality gives $R^1\pi_*\mathcal O_\Sigma=0$, and the fibres have dimension at most one, so $R^2\pi_*\mathcal O_\Sigma(-mA)=0$. The long sequence proves the assertion. This is the same actual Cartier descent used for the [cover Francia cycle](even-cover-francia-cycle-character.md#cartier-descent-through-the-actual-du-val-surface), now applied directly on the source section.

Equation (9) verifies the hypothesis for $A=D$, proving (4). For every line bundle $T$ on $S$, projection formula and Leray give

$$
H^i(mD,\pi^*T|_{mD})
\simeq H^i(m\bar D,T|_{m\bar D})\qquad(i=0,1).
\tag{14}
$$

In the reduced chain case $\bar D$ is reduced as well: it is Cartier on the Cohen–Macaulay surface $S$, and its generic multiplicities away from the finite exceptional image are one. Equation (13) also retains every finite discrepancy at that image; no identification with an uncorrected strict-transform structure sheaf is used.

Every first ambient section vanishes on $D\le Z$. By (13) for $m=1$, its restriction to $\bar D$ is zero. Hence $\bar D$ is an actual closed subscheme of the complete base. A multiple $m\bar D$ need not remain inside that base; the vanishing result below does not require such an inclusion.

## Cohomology on the reduced chain

Let $p_i\in E_i$ be its attaching point to the chain, or the common meeting point when $n=0$. These points are smooth on the end curves. For any line bundle $L$ on $D$ whose restriction to every $R_j$ has degree zero, the gluing sequence is

$$
0\longrightarrow L\longrightarrow
L|_{E_1}\oplus\bigoplus_{j=1}^n\mathcal O_{R_j}\oplus L|_{E_2}
\longrightarrow\bigoplus_{\text{adjacent node}}L|_p
\longrightarrow0.
\tag{15}
$$

The trivializations on the bridges only change the gluing maps by nonzero scalars. Each $E_i$ is an integral Gorenstein curve of arithmetic genus one, so $\omega_{E_i}\simeq\mathcal O_{E_i}$. Every positive-degree line bundle on $E_i$ has vanishing first cohomology. Moreover a line bundle of degree at least two evaluates surjectively at $p_i$, by duality applied after subtracting that smooth point.

Suppose both end degrees are at least one and one is at least two. The bridge constants fill the difference equations along the interior of the path. Surjectivity of evaluation at the latter end fills the last equation, so the final map on global sections in (15) is surjective. Consequently

$$
\boxed{\deg L|_{E_i}\ge1\ (i=1,2),\quad
\max_i\deg L|_{E_i}\ge2
\quad\Longrightarrow\quad H^1(D,L)=0.}
\tag{16}
$$

This proof includes $n=0$, when there is just one difference equation at the common node, and includes singular end curves away from their attaching points.

If instead both end degrees are one, each end has a unique section. The same path calculation gives the exact boundary:

$$
h^1(D,L)=
\begin{cases}
1,&L|_{E_i}\simeq\mathcal O_{E_i}(p_i)\text{ for both }i,\\
0,&\text{otherwise}.
\end{cases}
\tag{17}
$$

Indeed the unique section of a degree-one line bundle vanishes at $p_i$ exactly in the displayed case. The path's gluing map fails to be surjective exactly when both endpoint evaluations are zero.

## Vanishing at every multiplicity

Apply (16) to the actual successive layers

$$
L_j=\mathcal O_D(2K-\widetilde P-jD),
\qquad j\ge0.
\tag{18}
$$

Nefness and the orthogonality proved above give $D E_i=D R_j=0$. Under (5), the end degrees of every $L_j$ are $2-\widetilde P E_i\ge1$, with at least one at least two; its bridge degrees are zero. Thus every layer has zero first cohomology.

The Cartier thickenings on the smooth surface are actual schemes, with sequences

$$
0\longrightarrow\mathcal O_D(2K-\widetilde P-(m-1)D)
\longrightarrow\mathcal O_{mD}(2K-\widetilde P)
\longrightarrow\mathcal O_{(m-1)D}(2K-\widetilde P)
\longrightarrow0.
\tag{19}
$$

Induction gives $H^1(mD,2K-\widetilde P)=0$ for all $m$. Equation (14) proves the actual downstairs statement (6). The argument does not require a section on $D$ to lift to any thickening.

For an integral block $D$, every layer (18) has degree $4-\widetilde P D$, because $D^2=0$. If $\widetilde P D\le1$, this degree is at least three, greater than $\deg\omega_D=2$. Curve duality gives the same layer vanishing and therefore (6).

For completeness, when both chain end intersections satisfy $\widetilde P E_i=1$, write $P_i=\widetilde P|_{E_i}$ and $N_i=N|_{E_i}$. Adjunction gives $K|_{E_i}=\mathcal O_{E_i}(p_i)\otimes N_i^{-1}$. Equation (17) says that the $j$th layer has nonzero first cohomology precisely when

$$
\boxed{P_i\otimes N_i^{\otimes(j+2)}
\simeq\mathcal O_{E_i}(p_i)\quad\text{for both }i.}
\tag{20}
$$

Absence of this simultaneous line-bundle relation for $0\le j<m$ is sufficient for vanishing on $m\bar D$. Its occurrence is not a proof of nonvanishing on the full thickening: a connecting map in (19) can kill that layer's cohomology. This isolates the remaining character condition without discarding the extension maps.

## An intrinsic section criterion on the actual reduced image

There is a complementary explicit test for the intrinsic-effectivity hypothesis in [atomic residual transfer](atomic-base-residual-transfer.md#result). Keep the chain and the bridge assumption $\widetilde P R_j=0$, and put

$$
Q=\mathcal O_D(K-\widetilde P),\qquad
Q_i=Q|_{E_i},\qquad d_i=1-\widetilde P E_i.
\tag{21}
$$

The endpoint line bundles have

$$
Q_i\simeq\mathcal O_{E_i}(p_i)\otimes(N_i\otimes P_i)^{-1}.
\tag{22}
$$

The following table is exact. The first column condition means existence of a nonzero section with nonzero value at $p_i$; the second means existence of a nonzero section vanishing at $p_i$.

| Degree $d_i$ | Nonzero value at $p_i$ | Zero value at $p_i$ |
| --- | --- | --- |
| $d_i\ge2$ | Always | Always |
| $d_i=1$ | $Q_i\not\simeq\mathcal O_{E_i}(p_i)$ | $Q_i\simeq\mathcal O_{E_i}(p_i)$ |
| $d_i=0$ | $Q_i\simeq\mathcal O_{E_i}$ | Never |
| $d_i<0$ | Never | Never |

For degree one this follows from the unique section; for degree zero a nonzero section trivializes the line bundle. The other rows follow by duality on the genus-one curve.

By (14), sections of $Q$ are exactly sections of $(H-P)|_{\bar D}$. Such a section is a unit at every generic point of the reduced curve $\bar D$ if and only if either of the following holds:

* Both ends satisfy the nonzero-value column.
* Both ends satisfy the zero-value column, and every bridge $R_j$ is $\pi$-exceptional; this includes $n=0$.

For the first alternative, rescale the two endpoint sections to agree through nonzero constants on all bridges. For the second, glue the two nonzero endpoint sections to the zero section on the entire bridge chain. This is allowed precisely when the chain has no generic component in $\bar D$. Conversely, all bridge sections are constants, so their common value is either nonzero everywhere or zero everywhere. These are the only two possibilities.

The distinction about contraction is essential. A section may vanish identically on a contracted null chain and still be generically nonzero on every component of the actual image curve. Requiring generic nonvanishing on every resolution component would incorrectly discard the second alternative.

When this test succeeds, the atomic residual theorem gives $H^1(\bar D,(2H-P)|_{\bar D})=0$. If $\bar D$ is the full residual base curve, it consequently gives the actual full-intersection section injection. For a proper subblock, extra components and their gluing conditions must still be handled. The reduced test does not itself lift a section through an arbitrary nonreduced base.

## A clean Cartier base is impossible on a genus-one end

Let $A$ be any effective cycle descending as in (12), and assume (7). Suppose the complete ambient base equals $F=t\bar A$ on a neighborhood of its entire support. The curve $F\subset S\subset X$ is lci, including when it is nonreduced. The actual first-order sections of $H$ globally generate

$$
\mathcal E=(I_{F/X}/I_{F/X}^2)\otimes H|_F.
\tag{23}
$$

Because $F$ is Cartier on $S$, the conormal sequence has a quotient line bundle

$$
\mathcal E\twoheadrightarrow\mathcal O_F(H-F).
\tag{24}
$$

Pull back to $tA$ and restrict to the integral curve $E$. The quotient in (24) would be globally generated there, but its degree is

$$
(K-tA)E=1.
\tag{25}
$$

An integral Gorenstein curve of arithmetic genus one has exactly one section of any degree-one line bundle, and that section has a nonempty zero divisor. Such a line bundle is not globally generated. This contradicts (24), proving the clean-base obstruction for every $t$.

No statement about a conormal determinant is needed: the actual quotient line bundle gives the contradiction. The argument permits exceptional components in $A$, a singular image on $S$, and nonreduced multiples. It does not exclude additional base structure or an unequal-multiplicity cycle on the same support.

## The moving-base cost of an isolated reduced block

Suppose, more restrictively, that the full fixed divisor satisfies

$$
Z=D+Z_0,\qquad\operatorname{Supp}Z_0\cap\operatorname{Supp}D=\varnothing,
\tag{26}
$$

with $D$ the reducible chain (3). Then $M|_D=(K-D)|_D$. A general moving section is nonzero on every component of $D$, since $|M|$ has no fixed curve. Its endpoint restrictions are sections of

$$
(K-D)|_{E_i}
\simeq\mathcal O_{E_i}(p_i)\otimes N_i^{-2}.
\tag{27}
$$

The endpoint test, now requiring nonzero restriction on every bridge as well, leaves exactly two alternatives:

* Both $N_i^2$ are nontrivial. Each degree-one bundle in (27) has a unique zero $q_i\ne p_i$. These two distinct points are basepoints of $|M|$.
* There is no bridge ($n=0$), and both $N_i^2$ are trivial. Every moving section vanishes at the common node, which is a basepoint of $|M|$.

Mixed triviality would force the restriction to one positive component to vanish identically. If a bridge is present and both endpoint squares are trivial, every moving section vanishes identically on that bridge. Both conclusions contradict the absence of a fixed curve in $|M|$.

In the first alternative the zeros $q_i$ are smooth points of the end curves, because an effective Cartier divisor of length one is supported at a smooth point. They lie away from the null chain and hence away from every $\pi$-exceptional curve by (9). In particular a block with $n\ge1$ forces two distinct actual moving basepoints, and contributes at least two to the canonical point-base cost $\sum m_x^2$. In the second alternative the common node contributes at least one. These are lower bounds; no upper bound on their multiplicities is asserted.

The reduced isolated-block hypothesis (26) is essential. Other fixed components or greater generic multiplicity change the restricted moving line bundle and are not covered by this point-cost count.

## Remaining scope

The chain classification removes arbitrary null branching from the hypothetical reduced degree-two one-section blocks. Their nefness and actual Cartier descent now feed the [general ideal-power contradiction](atomic-nef-genus-two-cycle-exclusion.md), which excludes them entirely in the stated minimum-source range. The cohomology theorem and endpoint criterion retain their stated conditional value in broader surface and liaison settings.

The remaining actual minimum-source problem concerns degree-one fixed blocks, their number and multiplicities, the residual negative-definite null configuration, and components with larger intrinsic section spaces. Outside the cycle-exclusion hypotheses, the residual criteria do not control arbitrary endpoint intersections, unequal multiplicities, or the simultaneous relation (20). No torsion normal bundle, moving surface pencil, ambient fibration, or transition is produced here, and the universal Hodge bound remains unresolved.
