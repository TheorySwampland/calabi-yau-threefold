# Rank-zero base jet and exceptional geometry

Date: 2026-10-27. Status: new local-to-global normal-bundle determination, an exact canonical fixed coefficient, and an actual blowup description, pending separate mathematical review. In the generically reduced one-section branch, a singular point of a general first member on the curve is fixed, unique, and smooth on the curve. Its normal bundle is a repeated two-torsion line bundle. The first exceptional canonical coefficient is exactly two. Two actual blowups make the transformed system free along the original exceptional surface and leave a controlled alternative on a Hirzebruch surface. These statements do not produce an unconditional deformation removing the curve.

## Result

Use the actual nonfibred minimum-selector source of [the null-attachment theorem](atomic-fixed-cycle-multiplicity.md), with $V=H^3\ge730$. Let $C$ be the image of an integral positive canonical fixed component with one intrinsic canonical section. Assume that the complete base scheme is generically reduced along $C$. The cited theorem and [the first-jet theorem](one-section-base-curve-obstruction.md) give

$$
HC=p_a(C)=h^0(C,L)=1,\qquad L=H|_C,
\qquad \mathcal E=N^*_{C/X}\otimes L,
\tag{1}
$$

where $C$ is integral and lci, and an exact sequence

$$
0\longrightarrow V_C\otimes\mathcal O_C
\xrightarrow{j}\mathcal E\longrightarrow Q\longrightarrow0,
\qquad \dim V_C=2,\quad \operatorname{length}Q=2.
\tag{2}
$$

Here $V_C$ is the actual first-jet image of $H^0(X,H)$. The vector-bundle map has rank two away from finitely many points.

For a general normal Du Val member $S\in|H|$, precisely one of the following holds.

* $S$ is smooth along all of $C$.
* There is a unique point $p\in C$ at which $j$ has rank zero. This point is independent of $S$, is smooth on $C$, and is the only singular point of $S$ on $C$. Moreover

$$
\boxed{
\mathcal E\simeq\mathcal O_C(p)^{\oplus2},\qquad
N^*_{C/X}\simeq T^{\oplus2},\qquad
T=\mathcal O_C(p)\otimes L^{-1},\qquad T^2\simeq\mathcal O_C.
}
\tag{3}
$$

In the second case, let $E\simeq C$ be the strict transform on the minimal resolution of $S$, and let $R_1$ be the first exceptional curve meeting it. If $|K|=|M|+Z$ is the canonical fixed decomposition, then

$$
\boxed{
\operatorname{mult}_E Z=1,\qquad
\operatorname{mult}_{R_1}Z=2,\qquad
ME=0,\qquad
(Z-E-2R_1-\text{the remaining null terms})E=0.
}
\tag{4}
$$

In particular $|M|$ has no basepoint on $E$ and maps it to a point. Neither the length of the remaining $A_n$ chain nor its other coefficients are bounded here.

## A rank-zero point exhausts the determinant

The determinant of (2) is a nonzero section $\delta$ of $\det\mathcal E$, a line bundle of degree two. Suppose $j$ has rank zero at a point $p$. In local trivializations all four entries of its matrix belong to $\mathfrak m_p$, so $\delta\in\mathfrak m_p^2$.

The point $p$ cannot be singular on $C$. On the normalization, the sum of the orders of the pullback of $\mathfrak m_p$ over a singular curve point is at least two: a multibranch point has at least two branches, while a singular unibranch point has multiplicity at least two. Hence the pullback of $\delta\in\mathfrak m_p^2$ would have total vanishing degree at least four. This contradicts $\deg\det\mathcal E=2$.

Thus $p$ is smooth. Both columns of $j$ vanish there, and consequently

$$
\operatorname{div}(\delta)=2p.
\tag{5}
$$

Factoring the two columns through $\mathcal E(-p)$ gives a map $\mathcal O_C^2\to\mathcal E(-p)$ whose determinant is nowhere zero, by (5). It is an isomorphism, including at any other, possibly singular, point of $C$. This proves the first assertion of (3), uniqueness of $p$, and

$$
Q\simeq\mathcal O_p^{\oplus2}.
\tag{6}
$$

An integral Gorenstein curve of arithmetic genus one has trivial dualizing bundle. Adjunction on the Calabi–Yau threefold gives $\det N^*_{C/X}\simeq\mathcal O_C$, so the remaining assertions of (3) follow. Since $h^0(C,\mathcal O_C(p))=1$, the actual first-jet map is surjective onto the full two-dimensional space $H^0(C,\mathcal E)$.

## The singular point does not vary with the member

On the smooth part of $C$, a member containing $C$ is singular at a point exactly when its first normal jet vanishes there. At a point where $j$ has rank two, no nonzero vector of $V_C$ vanishes. At a rank-one point, exactly one line of $V_C$ vanishes. There are only finitely many such points, so a general member avoids all of their kernel lines. A rank-zero point belongs to every member's singular locus.

The possible intrinsic singularities of $C$ require a separate observation: a nonzero conormal jet at such a point need not give a smooth ambient surface. In the present source, the end-chart descent theorem in [the null-attachment note](atomic-fixed-cycle-multiplicity.md#the-end-curve-descends-without-a-genus-correction) proves that $C$ is smooth at every singular point of the general Du Val member. Thus a general member is smooth at the intrinsic singularities of $C$. Combining this with the preceding finite-kernel argument proves the dichotomy in the result. No claim identifying the gradient with a conormal fibre is used at a singular point of $C$.

## The first exceptional coefficient is two

At the generic point of $C$, the actual base ideal is $I_C$. Quotienting by the local equation of the general member therefore gives order one along its strict transform. This proves $\operatorname{mult}_E Z=1$.

Assume the second branch of the dichotomy. The null-attachment theorem makes the exceptional configuration at $p$ an $A_k$ chain met at an end. One can choose analytic ambient coordinates $(x,y,z)$ so that

$$
S:\ xy=z^{k+1},\qquad C:(y,z)=0,\qquad k\ge1.
\tag{7}
$$

Here $x$ is a parameter on $C$. To justify that this normal form retains the given curve, start with the resolution end chart

$$
x=b,\qquad y=a^{k+1}b^k,\qquad z=ab.
\tag{8}
$$

Transversality writes the strict curve as $a=\varphi(b)$. Put $z'=z-x\varphi(x)$ and

$$
y'=y-\sum_{j=1}^{k+1}\binom{k+1}{j}
(z')^{k+1-j}x^{j-1}\varphi(x)^j.
$$

These are convergent analytic coordinate changes. They give $xy'=(z')^{k+1}$ and $C=(y',z')$, which is (7) after relabeling.

The first jet of the defining section of $S$ is $x\,dy$. Formula (3) therefore gives another actual section $g$ whose local equation has

$$
g\equiv x\bigl(A(x)y+B(x)z\bigr)\pmod{(y,z)^2},
\qquad B(0)\ne0.
\tag{9}
$$

Every actual section has the same form without the condition on $B(0)$. Pull back its restriction to $S$ through (8). Each of $xy,xz,y^2,yz,z^2$ has order at least two along $R_1=(b=0)$, so every canonical section has order at least two there.

For the chosen $g$, its $xz$ term contributes

$$
B(0)\,a b^2.
\tag{10}
$$

It cannot cancel identically along $R_1$. If $k\ge2$, every other order-two contribution is a multiple of $a^2b^2$. If $k=1$, the other possible order-two contributions are multiples of $a^2b^2,a^3b^2,a^4b^2$. The coefficient of $ab^2$ remains nonzero. Thus some canonical section has order exactly two on $R_1$, proving the second assertion of (4).

Write $u_0=Z_{\mathrm{out}}E\ge0$, where $Z_{\mathrm{out}}$ consists of all fixed components outside the surviving chain. Since $KE=1$, $E^2=-1$ and $ER_1=1$, nefness of $M$ gives

$$
0\le ME=1-(-1+2+u_0)=-u_0.
\tag{11}
$$

Hence $u_0=ME=0$. The moving system has a nonzero restriction to $E$, since $E$ is no longer a fixed component of $M$. A nonzero section of its degree-zero line bundle is nowhere zero. Therefore $M|_E\simeq\mathcal O_E$, the moving system has no basepoint on $E$, and its map contracts $E$.

## The first two actual blowups

Continue in the rank-zero branch. Blow up the actual lci curve and then the fibre over $p$:

$$
\mu_1:Y_1=\operatorname{Bl}_C X\longrightarrow X,
\qquad
\mu_2:Y_2=\operatorname{Bl}_F Y_1\longrightarrow Y_1.
\tag{12}
$$

Let $D_1$ be the first exceptional divisor. The regular-immersion identity for the conormal algebra and the blowup construction give

$$
D_1=\mathbf P_C(N^*_{C/X})\simeq C\times\mathbf P^1,
\qquad
\mathcal O_{D_1}(-D_1)=T\boxtimes\mathcal O_{\mathbf P^1}(1).
\tag{13}
$$

Here $\mathbf P$ parametrizes line quotients. The relevant general facts are [Stacks, regular immersions](https://stacks.math.columbia.edu/tag/0638) and [Stacks, blowing up](https://stacks.math.columbia.edu/tag/01OF); the smooth-centre version, with the tautological sign explicit, is [Lemma 37.17.3](https://stacks.math.columbia.edu/tag/0FUT). The first blowup can be singular over an intrinsic singularity of $C$. It is smooth near the fibre used in the second blowup, because $p$ is smooth on $C$.

Set $H_1=\mu_1^*H-D_1$. Every actual section transforms to a section of $H_1$, and (3) gives

$$
H_1|_{D_1}=\mathcal O_C(p)\boxtimes\mathcal O_{\mathbf P^1}(1).
\tag{14}
$$

The actual restrictions are the unique section of $\mathcal O_C(p)$ times the full linear system on $\mathbf P^1$. Their base on $D_1$ is exactly

$$
F=\{p\}\times\mathbf P^1.
\tag{15}
$$

This is an actual base curve on $Y_1$, so all sections transform again to $H_2=\mu_2^*H_1-D_2$, where $D_2$ is the second exceptional divisor. Let $D'_1$ be the strict transform of $D_1$. Since $F$ is Cartier on $D_1$, this strict transform is isomorphic to $D_1$, and

$$
\boxed{
H_2|_{D'_1}=\mathcal O_C\boxtimes\mathcal O_{\mathbf P^1}(1),\qquad
\mathcal O_{D'_1}(D'_1)=L^{-1}\boxtimes\mathcal O_{\mathbf P^1}(-1).
}
\tag{16}
$$

The actual restrictions generate the line bundle in (16). Consequently the transformed rational map is a morphism on an open neighborhood of all of $D'_1$ and restricts there to the projection $C\times\mathbf P^1\to\mathbf P^1$, followed by its linear inclusion in the target projective space.

The cubic self-intersections have an exact cost:

$$
\boxed{H_1^3=V-3,\qquad H_2^3=V-7.}
\tag{17}
$$

These are cubic self-intersections, not asserted volumes of nef divisors. For the first blowup, (13) gives $(\mu_1^*H)^2D_1=0$, $(\mu_1^*H)D_1^2=-1$ and $D_1^3=0$, proving the first equality. Along $F$, the normal sequence is

$$
0\longrightarrow\mathcal O_{\mathbf P^1}\longrightarrow N_{F/Y_1}
\longrightarrow\mathcal O_{\mathbf P^1}(-1)\longrightarrow0.
\tag{18}
$$

It splits, since $H^1(\mathbf P^1,\mathcal O(1))=0$. Therefore $D_2$ is the Hirzebruch surface $\mathbb F_1$. The tautological intersection calculation gives $D_2^3=-\deg N_{F/Y_1}=1$ and $(\mu_2^*H_1)D_2^2=-H_1F=-1$, proving the second equality in (17). This computation remains valid for singular lci $C$, because (13) is still a projective bundle and the second centre lies in the smooth locus.

## The remaining base on the new exceptional surface

On $D_2\simeq\mathbb F_1$, let $A_2=D'_1\cap D_2$ be the negative section and let $f_2$ be a ruling fibre. The projective-bundle description in (18) gives

$$
A_2^2=-1,\qquad
H_2|_{D_2}=A_2+2f_2.
\tag{19}
$$

The actual system is free on $A_2$, by (16). Its restriction to $D_2$ therefore has precisely the following alternative:

$$
\boxed{
\begin{array}{ll}
\text{no fixed curve:}&\text{the base has length at most }3;\\
\text{a fixed curve:}&\text{the base is one smooth section }B_2\sim A_2+f_2,
\text{ with multiplicity one}.
\end{array}}
\tag{20}
$$

For the proof, any fixed divisor must be disjoint from $A_2$. It cannot contain a ruling fibre. Its degree over the ruling is at most one, since the total divisor in (19) has ruling degree one. Thus a nonzero fixed divisor is exactly a section of class $A_2+f_2$. The residual class is $f_2$, and its actual section space has dimension at least two because it generates $\mathcal O_{A_2}(1)$. It is consequently the full basepoint-free ruling pencil. This proves the scheme assertion in the second row. If there is no fixed curve, two general restricted sections have no common component, and their intersection has length $(A_2+2f_2)^2=3$. The base is a closed subscheme of that intersection.

The statement concerns the base restricted to $D_2$. It does not assert that the ambient base is generically reduced along $B_2$; a local ideal $(v,u^m)$ with $D_2=(u=0)$ has reduced restriction $(v)$ for every $m\ge1$.

## Conditional continuation along the rational section

There is a precise iteration if the second row of (20) continues. At stage $k\ge2$, write the newest exceptional surface and the transformed line bundle as

$$
D_k\simeq\mathbb F_{k-1},\qquad
A_k^2=-(k-1),\qquad
H_k|_{D_k}=A_k+kf_k,
\tag{21}
$$

where $A_k$ is its intersection with the previous exceptional surface. The actual system is free on $A_k$. Its restricted base is either zero-dimensional of length at most $k+1$, or one smooth section

$$
B_k\sim A_k+(k-1)f_k.
\tag{22}
$$

In the latter case it has normal bundle and degree

$$
N_{B_k/Y_k}\simeq
\mathcal O_{\mathbf P^1}(k-1)\oplus\mathcal O_{\mathbf P^1}(-1),
\qquad H_kB_k=k.
\tag{23}
$$

Indeed the normal line inside $D_k$ has degree $B_k^2=k-1$, while $\mathcal O_{D_k}(-D_k)=A_k+f_k$ has degree one on $B_k$. The normal extension splits because $H^1(\mathbf P^1,\mathcal O(k))=0$. Blowing up this actual base curve and subtracting the exceptional divisor once makes the system free on the strict transform of $D_k$. The new exceptional surface is $\mathbb F_k$ and has the form (21) with $k$ replaced by $k+1$. The restricted residual pencil is again the full ruling pencil.

Consequently, for as long as this particular sequence of divisorial alternatives continues,

$$
\boxed{
H_{k+1}^3=H_k^3-2k-2,\qquad
H_k^3=V-(k^2+k+1)\quad(k\ge2).
}
\tag{24}
$$

The base-length alternative follows from $(A_k+kf_k)^2=k+1$, and the same fixed-divisor argument as for (20). All the successive centres lie in a smooth neighborhood of the newest exceptional surface, even if the original $C$ was singular elsewhere.

No nefness of $H_k$ follows from these local calculations, and no upper bound on the number of stages follows from the cubic formula alone. The construction also leaves any base away from these exceptional neighborhoods untreated.

## The deformation gap

The normal form (3) makes the smooth-curve deformation problem explicit. If $T$ is nontrivial, both $H^0(C,N_{C/X})$ and $H^1(C,N_{C/X})$ vanish; the curve persists uniquely under nearby deformations, rather than disappearing automatically. If $T$ is trivial, actual first jets detect every embedded tangent, but the Hilbert germ can still be an isolated nonreduced scheme.

The companion [pair-restriction deformation note](torsion-elliptic-pair-restriction-deformation.md) records the actual restriction derivative, sufficient conditions for escape, and the remaining nilpotent alternative. Neither (3), the contraction in (16), nor the conditional rational-section sequence proves that this alternative is absent in a compact Calabi–Yau threefold. Thus this note supplies actual local geometry and exact fixed multiplicity, while leaving the unrestricted volume and Hodge bound open.
