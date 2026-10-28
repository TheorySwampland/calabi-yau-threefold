# Point support of the transition denominator

Date: 2026-10-28. Status: new structural strengthening of the accepted rational-transfer theorem; the deduction below awaits separate mathematical review. It removes curve-centred crepant divisors from the denominator inventory and gives an integral-transfer criterion. It does not bound the remaining point indices.

## Result

Use the output of [rational polarization transfer](singular-polarization-comparison.md):

$$
\pi':\mathcal Y'\longrightarrow(C,0),\qquad
Y'=\mathcal Y'_0,\qquad
g:X'\longrightarrow Y',
$$

where $\mathcal Y'$ is a $\mathbf Q$-factorial Gorenstein terminal fourfold, $Y'$ is an irreducible reduced normal Gorenstein canonical Cartier fibre, and $X'$ is a smooth crepant model obtained from the original smooth source $X$ by flops. Let $\mathcal L'$ be the integral Weil $\mathbf Q$-Cartier transform of the endpoint divisor, and put

$$
A=\mathcal L'|_{Y'},\qquad P=g^*A.
$$

The inherited theorem gives

$$
P^3=v,\qquad c_2(X')P=c,
\qquad \rho(X'/Y')=r=\rho(X)-\rho(W).
\tag{1}
$$

**Theorem.** The non-Cartier locus $F$ of $\mathcal L'$ is finite. Every nonintegral coefficient in $P$ lies on a crepant exceptional prime $E$ satisfying

$$
g(E)=\{p\},\qquad p\in F\cap Y'.
\tag{2}
$$

Each such point is a non-locally-complete-intersection point both of $\mathcal Y'$ and of $Y'$. In particular, curve-centred crepant divisors contribute no denominator.

**Integral-transfer criterion.** The class $P$ is an integral nef-big Cartier divisor, and the endpoint pair $(v,c)$ belongs to the source's smooth nef-model spectrum, if either:

* $\mathcal Y'$ is locally a complete intersection at every possible non-Cartier point of $\mathcal L'$; it suffices that $Y'$ be locally a complete intersection there; or
* $g$ has no point-centred exceptional prime over $F\cap Y'$.

Consequently, in either case $\mu(X)\le v$. If a source minimizing polarization also supplies the inherited endpoint candidate of volume $\mu(X)$, taking $v=\mu(W)$ forces equality of the minimum volumes.

There are at most $r$ primes in (2), by the independent-exceptional-divisor argument already proved for (1). This is a point inventory, not the full ADE inventory over singular curves.

## Scope and source

The [entry](../ENTRY.md) and [active continuation](continuation.md) were read fully for this continuation beyond `bd9e8da`. The relative MMP and rational-transfer theorem are used as established input, with no re-audit. No claim about preservation of factoriality by arbitrary fourfold flops is made.

The local inputs are the three-dimensional Gorenstein terminal hypersurface description, [Dao, *Picard groups of punctured spectra of dimension three local hypersurfaces are torsion-free*, Corollary 3.5 and Theorem 3.6](https://arxiv.org/pdf/1004.0471), and [Grothendieck, SGA 2, Exposé XI, Theorem 3.13(ii) and Corollary 3.14](https://arxiv.org/pdf/math/0511279#page=113). A modern formulation of the last input is [Windisch, *On local divisor class groups of complete intersections*, Fact 1.1, Theorem 1 and Corollary 3.4](https://arxiv.org/pdf/2303.05270): a local complete intersection of dimension at least four is parafactorial, and a normal local complete intersection which is factorial in codimension at most three is factorial.

The explicit local flop used below is [Coates, *Wall-crossings in toric Gromov–Witten theory II: Local examples*, §9](https://arxiv.org/pdf/0804.2592#page=32). Its nodal function and the Cartier-index calculation are given here. They demonstrate a local obstruction and do not construct a compact strict Calabi–Yau example.

## Cartierness in codimension three

Let $T$ be a $\mathbf Q$-factorial Gorenstein terminal fourfold. At points of codimension at most two it is regular. At a point $\eta$ of codimension three, the local ring

$$
R=\mathcal O_{T,\eta}
$$

is a three-dimensional Gorenstein terminal local ring, hence a hypersurface with an isolated singularity. This is the local-ring statement, including its residue field; no assertion that an arbitrary hyperplane section preserves $\mathbf Q$-factoriality is needed.

The punctured spectrum of $R$ is regular, so

$$
\operatorname{Cl}(R)=\operatorname{Pic}(\operatorname{Spec}R\setminus\{\mathfrak m_R\}).
$$

The group on the right is torsion-free by Dao's theorem. On the other hand, $\mathbf Q$-factoriality makes the local class group torsion. Hence it vanishes, and $R$ is factorial. Thus every Weil divisor on $T$ is Cartier in codimension at most three.

For a fixed integral Weil divisor $D$, the non-Cartier locus is the noninvertibility locus of the coherent rank-one reflexive sheaf $\mathcal O_T(D)$, so it is closed. In dimension four its codimension is at least four. It is therefore a finite set of closed points. Applying this to $T=\mathcal Y'$ and $D=\mathcal L'$ proves the first assertion.

This result is about the particular divisor's non-Cartier locus. It does not require the entire singular locus of $T$ to be finite: terminal singularities along curves are permitted.

## Restriction and pullback

The restriction $A$ is an integral Weil divisor on $Y'$, as in the rational-transfer theorem. It is Cartier on the neighbourhood $Y'\setminus F$. In particular, it is Cartier near the generic point of every curve in $Y'$.

Write

$$
P=\widetilde A+\sum_E a_EE,
\qquad a_E\in\mathbf Q,
\tag{3}
$$

on the smooth model $X'$. The strict transform $\widetilde A$ is integral Cartier. If the centre of an exceptional prime $E$ meets $Y'\setminus F$, then near its generic point the pullback is the pullback of an integral Cartier divisor. Its valuation along $E$ is an integer. A nonintegral $a_E$ therefore requires the entire centre of $E$ to be contained in the finite set $F$. Since that centre is irreducible, it is one point. This proves (2).

More precisely, if $e_p$ is the local Cartier index of $\mathcal L'$ at $p\in F\cap Y'$, then the denominator of every coefficient over $p$ divides $e_p$. The common denominator measured after pullback consequently divides

$$
\operatorname{lcm}\{e_p:p\in F\cap Y'\}.
\tag{4}
$$

The pullback denominator may be smaller than (4). No estimate for these finite local orders is inferred from their number.

## Complete-intersection repair

Suppose that $p\in F$ were a local complete intersection point of $\mathcal Y'$. The four-dimensional local ring $R=\mathcal O_{\mathcal Y',p}$ is then parafactorial. Every localization of $R$ at a nonmaximal prime has dimension at most three and is factorial by the preceding argument. Equivalently, $\mathcal O(\mathcal L')$ is invertible on the punctured spectrum. Parafactoriality trivializes that line bundle there; its unique reflexive extension is free on $\operatorname{Spec}R$. Thus $\mathcal L'$ is Cartier at $p$, a contradiction.

This proves that every point of $F$ is non-lci. Furthermore, the base parameter $t$ is a nonzerodivisor in $R$. The complete-intersection property lifts across a regular element: if $R/(t)$ is a complete intersection, then so is $R$. Hence a point of $F\cap Y'$ is also a non-lci point of the central fibre.

If all possible bad point germs are lci, $F$ is empty near $Y'$, so $A$ and $P$ are Cartier. Alternatively, if there is no exceptional divisor centred over $F$, all coefficients in (3) are integral. Both cases give the integral-transfer criterion. Notice that this second criterion permits non-Cartier points of $A$ resolved only by small exceptional loci.

## A vertical flop can create index two

Local complete-intersection or Cartier preservation is not automatic from smoothness of the initial fourfold and nodality of its central fibre. The following local model shows the failure explicitly.

Let $\mathbf G_m$ act on $\mathbf A^5$ with coordinates $(x_0,x_1,x_2,u,v)$ and weights

$$
(1,1,1,-1,-2).
\tag{5}
$$

The positive GIT chamber is the smooth fourfold

$$
T_+=\operatorname{Tot}_{\mathbf P^2}
\bigl(\mathcal O(-1)\oplus\mathcal O(-2)\bigr).
$$

The other chamber gives a fourfold $T_-$ whose orbifold description is the total space of three copies of $\mathcal O(-1)$ over $\mathbf P(1,2)$. The coarse birational map $T_+\dashrightarrow T_-$ is a flop, projective over their common affine contraction. The canonical class is trivial, since the weights in (5) sum to zero.

On the chart $v\ne0$, set $v=1$. The residual group is $\mu_2$, acting by sign on $(x_0,x_1,x_2,u)$. Thus $T_-$ has at its exceptional point the quotient germ

$$
\mathbf A^4/\tfrac12(1,1,1,1).
\tag{6}
$$

This germ is terminal and Gorenstein: the nontrivial element has age two and determinant one. A line bundle of odd GIT character on the smooth phase transforms to the nontrivial character module at (6). It is not Cartier, while its square is Cartier. Thus its local Cartier index is exactly two.

Now use the invariant function

$$
t=u x_0+v(x_1^2+x_2^2).
\tag{7}
$$

On $T_+$ the critical points lie on the zero section and satisfy

$$
x_0=0,\qquad x_1^2+x_2^2=0.
$$

These are the two reduced points $[0:1:i]$ and $[0:1:-i]$. The two equations meet transversely on $\mathbf P^2$, so local base coordinates $a,b$ put (7) in the form

$$
t=au+bv.
\tag{8}
$$

The central fibre therefore has exactly two ordinary double points, and the other fibres are smooth. The total space is smooth. The zero section is a Weil divisor of the central fibre; blowing up its ideal gives a projective smooth small resolution, since locally this is the usual small resolution of $au+bv=0$. The flop is vertical for (7), because both exceptional loci lie in $t=0$.

On the quotient chart of $T_-$ the central equation is

$$
u x_0+x_1^2+x_2^2=0
\quad\text{modulo }\mu_2.
\tag{9}
$$

It is the quotient of a threefold node by simultaneous sign. Equivalently, it is the affine cone over $Q=\mathbf P^1\times\mathbf P^1$ embedded by $\mathcal O_Q(2,2)$. Blowing up the vertex gives the smooth crepant resolution

$$
\operatorname{Tot}_Q\mathcal O_Q(-2,-2)\longrightarrow (9).
$$

Let $E\simeq Q$ be its exceptional divisor and let $A$ be the image of a hyperplane divisor on the double cover. The invariant function defining $2A$ has pullback divisor

$$
2\widetilde A+E.
$$

Consequently,

$$
g^*A=\widetilde A+\tfrac12E.
\tag{10}
$$

This exhibits exactly the point-centred fractional coefficient allowed by the theorem. The quotient point is non-lci, consistently with parafactoriality. For a directed flop, choose the odd character which has negative degree on the exceptional curves of $T_+$; it has the same index-two obstruction on $T_-$.

The maps $T_\pm\to\mathbf A^1$ in this local construction are not proper compact Calabi–Yau families. The example rules out a purely local assertion that the relevant smoothing and flop hypotheses preserve factoriality or Cartierness. It proves neither the occurrence of an index-two minimum-volume drop in a compact strict Calabi–Yau transition nor an unbounded-index statement. In particular, a local fractional divisor calculation alone does not determine whether its numerical class has an integral global representative.

## Remaining mechanism

The exact denominator problem has reduced from all crepant exceptional divisors to finitely many non-lci point germs on the relative nef model. Generic singular curves, including their ADE root systems, contribute no fraction to this particular pullback. A point-index bound, an lci production theorem at those points, or a construction avoiding denominator clearing would complete a different part of the polarization comparison. None is supplied by the count of point primes alone.
