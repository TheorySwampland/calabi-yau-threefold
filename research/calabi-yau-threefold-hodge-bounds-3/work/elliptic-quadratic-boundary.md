# A reduced quadratic boundary on the elliptic exceptional surface

Date: 2026-11-01. Seventh-batch deduction from `83cd588`. In the split non-two-torsion normal sector, any actual quadratic-normal image of dimension at least two has a reduced simple-normal-crossing general divisor on the exceptional ruled surface. At most two crossings occur. Thus its possible ambient singularities along that surface have a nondegenerate quadratic block; normality makes them Du Val. This weakens the local lifting requirement without asserting global normality or controlling every other base curve. New deductions await separate mathematical review.

## Actual quadratic system

Let $C\subset X$ be the supplied smooth elliptic degree-one witness through $p$, and retain

$$
L=H|_C=\mathcal O_C(p),\qquad
N_{C/X}=P\oplus P^{-1},\qquad P^2\ne\mathcal O_C.
$$

On $W=\operatorname{Bl}_C X$, let $E$ be the exceptional ruled surface and put $Q=\pi^*H-2E$. Its actual section space is $U_2=H^0(HI_C^2)$. Write

$$
I=\operatorname{im}\left\{U_2\longrightarrow
H^0(C,L\operatorname{Sym}^2N^*)\right\},
\qquad \dim I\ge2.
\tag{1}
$$

Choose the basis of the three-dimensional target

$$
A=a x^2,\qquad B=\sigma xy,\qquad D=c y^2,
\tag{2}
$$

where $a,\sigma,c$ are the nonzero sections of $LP^{-2},L,LP^2$, respectively. The zero of $\sigma$ is $p$; the zero points of $a,c$ are different from $p$. The actual restriction of $|Q|$ to $E$ is the image system $I$ in $|\mathcal O_E(2)\otimes L|$.

No assumption of raw-image normality, evaluated rank two, or surjectivity in (1) is made here.

## Classification of the general boundary

**Theorem.** A general divisor $B_S=S|_E$ of the actual image system in (1) is reduced and has simple normal crossings. It is smooth except in the following two cases, up to interchange of $x,y$:

* $I=\langle A,B\rangle$. The general divisor is the union of two smooth elliptic sections meeting transversely at one point over $p$.
* $P$ has exact order four and $I=\langle A,D\rangle$. The general divisor is the union of the fibre over the common zero of $a,c$ and a smooth unramified double section, meeting transversely at two points.

In the second case the unramified double section is understood as a smooth curve finite of degree two over $C$; no splitting into two global sections is required.

**Proof.** If $I$ is the full three-dimensional space, the ruled-surface calculation in [elliptic-ruled-quadric.md](elliptic-ruled-quadric.md) gives a smooth general member. Suppose $\dim I=2$ and project to the pure coefficient space $\langle A,D\rangle$.

If that projection has rank two, $I$ has the graph form

$$
I=\langle A+\lambda B,\ D+\eta B\rangle.
$$

The preceding ruled-surface calculation proves smoothness except when $P$ has order four and $\lambda=\eta=0$. In that exception $a,c$ have the same simple zero $q\ne p$, and their line bundles agree. A general restriction factors as

$$
\tau(\alpha x^2+\gamma y^2),\qquad \alpha\gamma\ne0,
$$

with $\tau(q)=0$. The quadratic factor has two distinct roots on every fibre after the étale cover trivializing the degree-zero normal summands. Its zero curve is consequently smooth and unramified of degree two over $C$. It meets the fixed fibre over $q$ transversely in two distinct points. This gives the second case.

If the projection has rank one, $I$ contains its kernel $\mathbf C B$ and has the form

$$
I=\langle B,\alpha A+\gamma D\rangle.
\tag{3}
$$

Suppose first that $\alpha\gamma\ne0$. Over $p$, the two roots of the second generator have $xy\ne0$, and the base derivative of $\sigma xy$ is nonzero at each. Away from $p$, a common zero lies on a coordinate axis and over the simple zero of the corresponding pure coefficient; the derivative of that coefficient is nonzero. This remains true when the zeros of $a,c$ coincide, because the two axis points remain distinct. The system has finite base, with a nonzero derivative available at each base point. Bertini therefore gives a smooth general member.

If one of $\alpha,\gamma$ is zero, interchange the axes to obtain $I=\langle A,B\rangle$. A general equation is

$$
x(\alpha a x+\beta\sigma y)=0,\qquad\alpha\beta\ne0.
\tag{4}
$$

The first factor is a smooth section of $E\to C$. The coefficients $a,\sigma$ in the second factor have no common zero, so the second factor is another smooth section. Their only intersection is over $p$. In local coordinates there, (4) has the form $x(\alpha a(p)x+\beta t+\cdots)$, with both indicated coefficients nonzero. The two branches are transverse. This proves the first case. Rank zero is impossible for a two-dimensional subspace, since the kernel of projection is one-dimensional. $\square$

The phrase “pure generator” alone does not characterize the exceptional first case. For example, a graph pencil with evaluated rank two can contain a pure generator while its general ruled boundary is smooth. The theorem concerns the exact subspaces stated.

## Ambient singularities at the crossings

At a smooth point of $B_S$, the actual ambient divisor $S$ is smooth, because its restriction to $E$ already has nonzero differential. At a crossing of $B_S$, choose coordinates $(u,v,e)$ on $W$ with $E=(e=0)$. Up to a local unit, the equation of $S$ has the form

$$
uv+eF(u,v,e)=0.
\tag{5}
$$

If the linear coefficient in $e$ is nonzero, $S$ is smooth. Otherwise the quadratic form has rank at least two, from the $uv$ block. The analytic splitting lemma puts (5) into the form

$$
u'v'+h(e')=0.
\tag{6}
$$

If $S$ is normal near this point, $h$ cannot vanish identically: that would give two branches with a one-dimensional singular locus. Thus $h$ has finite order, and (6) is a Du Val $A_n$ singularity or a smooth point. This is the same explicit quadratic-block argument used in [elliptic-wall-trace.md](elliptic-wall-trace.md).

**Corollary.** Under (1), a general actual member normal on a neighborhood of $E$ has only Du Val singularities there. It has at most two singular points on $E$. The order-four diagonal case is therefore an exception to automatic smoothness, not to this local canonical conclusion.

Conversely, if such a general member is nonnormal near $E$, a singular curve passes through one of the at most two crossing points and leaves $E$. It cannot have a component contained in $E$, because the member is smooth at the general point of every component of $B_S$. The remaining failure is consequently attached to ambient base geometry, rather than an uncontrolled singular curve intrinsic to the ruled boundary.

One sufficient normality test is actual generic smoothness along every other base curve of $|Q|$ meeting a neighborhood of $E$. Bertini makes a general member smooth outside its base, and the theorem gives generic smoothness on its base curves contained in $E$. If the first-normal map is nonzero at the generic point of each remaining base curve, a general member has no singular curve near $E$. As a Cartier hypersurface in a smooth threefold, it is then normal there. This criterion does not assert that those first-normal maps are nonzero.

## Remaining global gate

The [Du Val repair theorem](elliptic-du-val-repair.md) now applies to an actual integral normal Du Val member without first making the surface smooth by ambient point blowups. The present calculation shows that two actual quadratic-normal directions are enough to control its exceptional-surface boundary, even when their point evaluation has only rank one. The eighth-batch [contact-budget refinement](first-image-conductor-curve.md) makes normality near the order-four crossings automatic, because those crossings move away from the fixed off-exceptional base curves. The [base-curve adjunction theorem](elliptic-base-curve-adjunction.md) also excludes repeated negative curves in the one-axis case. Global canonical control of the other base curves and finite residues remains necessary. The case $\dim I\le1$ is not covered, and no source-volume or Hodge bound follows from the local boundary theorem alone.
