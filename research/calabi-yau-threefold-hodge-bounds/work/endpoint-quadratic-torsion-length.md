# Endpoint quadratic torsion length

Date: 2026-10-23. Status: new necessary condition on general geometric reductions, with an elementary Mayer–Vietoris proof; pending separate mathematical review. It excludes the recorded bounded-torsion family from general endpoint lifting, but supplies no uniform upper bound on the torsion of all possible reductions.

## Result

Retain the nonfibred minimum-selector endpoint

$$
Z\subset\mathbf P^{b+3},\qquad b\ge242,\qquad
\deg Z=3b+6,
\qquad
\operatorname{Hilb}(\mathbf C[Z],t)
=\frac{1+bt+(b+4)t^2+bt^3+t^4}{(1-t)^4}.
\tag{1}
$$

Let $P=\mathbf C[x_0,\ldots,x_{b+3}]$, put

$$
\mathcal J=(I_Z(2)),\qquad T=P/\mathcal J,
\tag{2}
$$

and choose four general linear forms $\ell_1,\ldots,\ell_4$. The quadratic ring of the resulting Artinian reduction is

$$
B=T/(\ell_1,\ldots,\ell_4)T.
\tag{3}
$$

Suppose $\operatorname{Proj}B$ is nonempty finite of length at most $b+4$. Then

$$
\boxed{\operatorname{length}H^0_{B_+}(B)\ge3b+6.}
\tag{4}
$$

This strengthens the [nonvanishing saturation obstruction](endpoint-quadratic-saturation-obstruction.md). In particular, the [explicit torsion family](endpoint-quadratic-torsion-family.md), whose saturation defect has total length $13$, cannot occur as a **general** Artinian reduction of an actual endpoint model. This exclusion does not contradict the existence of those abstract quartic apolar algebras.

The proof only needs the established consequence that $Z$ is a three-dimensional irreducible component of the full quadratic scheme. It does not require that component to be generically reduced, nor does it assume that the whole quadratic scheme is pure, saturated, or Cohen–Macaulay.

## An isolated finite component produces torsion

We first prove a graded-ring lemma. Let $M$ be a standard graded algebra whose projective scheme is the disjoint union

$$
\operatorname{Proj}M=\Gamma\sqcup Y,
\tag{5}
$$

where $\Gamma$ is a nonempty finite scheme of length $d$. The scheme $Y$ can be nonreduced and need not be equidimensional. If $\ell$ is a general linear form, then

$$
\operatorname{length}H^0_{M_+}(M/\ell M)\ge d.
\tag{6}
$$

All local cohomology below is taken with respect to the homogeneous maximal ideal in a fixed ambient polynomial ring.

Put $H=H^0(M)$ and $\overline M=M/H$. Then $\overline M$ is the saturated coordinate ring of (5). Let $R_\Gamma$ and $R_Y$ be the saturated coordinate rings of the two disjoint subschemes. Their ideal sum is supported only at the irrelevant ideal, so the usual intersection sequence gives

$$
0\longrightarrow\overline M
\longrightarrow R_\Gamma\oplus R_Y
\longrightarrow C\longrightarrow0,
\tag{7}
$$

with $C$ of finite length. A general $\ell$ is regular on all three saturated coordinate rings: each has no irrelevant associated prime, and one avoids the finitely many other associated primes. Tensoring (7) with the quotient by $\ell$ therefore gives

$$
0\longrightarrow K\longrightarrow\overline B
\longrightarrow B_\Gamma\oplus B_Y
\longrightarrow C/\ell C\longrightarrow0,
\tag{8}
$$

where

$$
K=(0:_C\ell)(-1),\qquad
\overline B=\overline M/\ell\overline M,
\qquad B_\Gamma=R_\Gamma/\ell R_\Gamma,
\qquad B_Y=R_Y/\ell R_Y.
\tag{9}
$$

The one-dimensional ring $R_\Gamma$ is Cohen–Macaulay, so $B_\Gamma$ has length $d$. Since $C$ is finite-dimensional, the kernel and cokernel of its multiplication map by $\ell$ have equal total dimension. Thus

$$
\operatorname{length}K=\operatorname{length}(C/\ell C).
\tag{10}
$$

Let $E$ be the image of $\overline B$ in $B_\Gamma\oplus B_Y$. Its finite-length submodule is

$$
H^0(E)=E\cap\bigl(B_\Gamma\oplus H^0(B_Y)\bigr).
\tag{11}
$$

By (8), the codimension of this intersection inside the finite-dimensional space on the right is at most $\operatorname{length}(C/\ell C)$. The finite kernel $K$ contributes its full length to $H^0(\overline B)$. Consequently (10) gives

$$
\begin{aligned}
\operatorname{length}H^0(\overline B)
&\ge\operatorname{length}K+d+\operatorname{length}H^0(B_Y)
-\operatorname{length}(C/\ell C)\\
&=d+\operatorname{length}H^0(B_Y)\ge d.
\end{aligned}
\tag{12}
$$

Finally, regularity of $\ell$ on $\overline M$ gives

$$
0\longrightarrow H/\ell H\longrightarrow M/\ell M
\longrightarrow\overline B\longrightarrow0.
\tag{13}
$$

The left-hand module is finite-length. Local cohomology therefore makes $H^0(M/\ell M)\to H^0(\overline B)$ surjective. Equation (12) proves (6). Initial irrelevant torsion can only increase the bound; it need not be silently discarded.

## Three hyperplanes isolate the endpoint component

Under the finite-small-section hypothesis in (3), the [fourfold-host exclusion](endpoint-lefschetz-and-quadratic-hull.md#a-general-reduced-quadratic-section-forces-nonpurity) makes $Z$ a three-dimensional irreducible component of $\operatorname{Proj}T$. The argument uses only the length of the general finite section, not its reducedness: the four-dimensional components have degree at most that length, whereas none of that degree can contain $Z$.

Choose $\ell_1,\ell_2,\ell_3$ generally and put

$$
M=T/(\ell_1,\ell_2,\ell_3)T.
\tag{14}
$$

The set-theoretic intersection of $Z$ with any other irreducible component of $\operatorname{Proj}T$ has dimension at most two, because $Z$ itself is an irreducible component. Three general hyperplanes avoid all these finitely many intersections. They also meet $Z$ transversely in its smooth locus, giving exactly $\deg Z=3b+6$ distinct support points.

These points are isolated from every other component of $\operatorname{Proj}M$. Their full scheme structure defines an open and closed finite subscheme $\Gamma\subset\operatorname{Proj}M$. Any generic nilpotent structure of the quadratic hull along $Z$ can thicken $\Gamma$, but cannot reduce its length. Therefore

$$
\operatorname{length}\Gamma\ge3b+6,
\qquad
\operatorname{Proj}M=\Gamma\sqcup Y.
\tag{15}
$$

Apply (6) to a general fourth linear form $\ell_4$. Equations (3), (14), and (15) give exactly (4).

The necessary generality conditions are compatible: choose successive linear forms in the intersection of the dense open conditions for the geometric sections, regularity on the full section ring of $Z$, and regularity on the saturated rings used in (7). The argument concerns general ordered four-tuples; it makes no assertion for an isolated special Artinian reduction.

## Consequence and remaining issue

The recorded explicit family has

$$
\operatorname{Hilb}H^0(B,t)=2t+6t^2+4t^3+t^4,
\qquad \operatorname{length}H^0(B)=13.
\tag{16}
$$

For every endpoint value $b\ge242$, this is smaller than $3b+6$. Hence that entire family fails the new necessary condition for general geometric lifting, even though it has the endpoint Hilbert vector, quadratic-and-cubic generation, strong Lefschetz, and nonzero saturation defect.

The general obstruction now demands torsion whose total length grows at least linearly with $b$. No upper bound on that length for arbitrary quartic apolar algebras with Hilbert vector $(1,b,b+4,b,1)$ is established here. Proving such an upper bound, or using the geometric source to control where this forced torsion occurs, remains additional input. There is no claim that the finite-small-hull branch or the global Hodge-number problem is solved.

## Component and graded follow-up

The [curvilinear component theorem](endpoint-quadratic-curvilinear-component.md) shows that the endpoint's generic quadratic thickening is $\mathbf C(Z)[\epsilon]/(\epsilon^m)$ for some $m\ge1$. Retaining that multiplicity sharpens the lower bound to $m(3b+6)$. The [separator filtration](endpoint-quadratic-separator-filtration.md) identifies the graded pieces carrying the reduced degree contribution and the other torsion; it does not force high-degree torsion or bound its total length above. If there are exactly three minimal cubics, the separate [component-degree inequality](endpoint-three-cubic-component-degree.md) gives $27\deg U\le3b+6$ for every degenerate fourfold component. None of these conclusions assumes that the cubic count is automatically three.

## Unconditional endpoint application

The subsequent [component-isolation theorem](endpoint-quadratic-component-isolation.md) proves that $Z$ is a three-dimensional irreducible component of $Q(Z)$ without a hypothesis on the dimension or degree of the other components. Consequently, for **every general ordered four-linear-parameter reduction** in (3),

$$
\boxed{\operatorname{length}H^0_{B_+}(B)\ge m(3b+6),}
\tag{17}
$$

where $m$ is the generic curvilinear multiplicity along $Z$. The projective scheme $\operatorname{Proj}B$ may be empty, finite, or positive-dimensional.

Indeed, the proof after (14) only uses that $Z$ is an irreducible component. Three general hyperplanes isolate the finite scheme of length $m\deg Z$ supported on its general point section. The isolated-component lemma imposes no dimension restriction on the complementary scheme $Y$: saturated coordinate rings still admit a general regular linear form, and the same finite-length kernel/cokernel argument applies. If $Y$ is empty, the saturated intermediate ring is simply the coordinate ring of that finite scheme and its general linear quotient has length $m\deg Z$ directly. Thus no finiteness assumption on the final quadratic hull is needed for (17).

The same argument removes the finite-small-hull hypothesis from the exact [separator filtration](endpoint-quadratic-separator-filtration.md). This extension does not bound the three factors of that filtration above.

The component-isolation theorem also applies to every free high-Chern minimum-selector first image $Z_1$, of degree $V=L^3$. If $T_1$ is its quadratic ring, the same isolated-support-point argument gives

$$
\operatorname{length}H^0\bigl(T_1/(\ell_1,\ell_2,\ell_3,\ell_4)T_1\bigr)\ge V
\tag{18}
$$

for four general ambient linear forms. Neither Gorensteinness nor regularity of the first-image ring is needed for this inequality: the three-hyperplane section isolates at least $V$ support points of its three-dimensional component, and the graded lemma applies to the quadratic ring directly. The endpoint's stronger $mV$ formulation uses the separately proved curvilinear multiplicity statement.
