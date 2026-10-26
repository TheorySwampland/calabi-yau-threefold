# Thick-base residual section comparison

Date: 2026-10-25. Status: a new full-double-curve section comparison, pending separate mathematical review. Residual duality identifies the exact section surplus carried by the complete curve base. For a Cartier degree-one base curve in the stated smooth-neighborhood scope, the new arithmetic-genus bound makes every conormal layer positive. Explicit bounds on the restricted ambient class then eliminate the surplus for arbitrary base multiplicity and activate actual ambient section lifting.

Update, 2026-10-27: [atomic residual transfer](atomic-base-residual-transfer.md) proves the intrinsic-effectivity criterion for the actual full residual base, with no degree, multiplicity or smooth-neighborhood restriction. It requires a section of $(H-B)|_D$ that is a unit at every generic point of the nonreduced curve. The numerical criteria and explicit degree-one cases below remain valid in their stated scope.

## The exact residual kernel

Use the actual nonfibred minimum-selector setup, with $X$ smooth strict Calabi–Yau, $H$ integral nef and big, and

$$
V=H^3\ge730.
$$

Choose an integral member $S=S_0\in|H|$ and another member $S_1$ without a common prime component. Retain the full scheme-theoretic complete intersection

$$
C=S_0\cap S_1,\qquad\omega_C\simeq\mathcal O_C(2H).
\tag{1}
$$

Let $G\subset C$ be a pure Cohen–Macaulay residual moving curve, and let $D\subset C$ be its residual curve. Thus their ideals in $C$ are mutual annihilators. In the geometric application, $G$ is the reduced integral moving component and $D$ retains the complete curve-base multiplicities.

For every $B\in\operatorname{Pic}(X)$ there is an exact sequence

$$
\boxed{
0\longrightarrow\omega_D(B-2H)
\longrightarrow\mathcal O_C(B)
\longrightarrow\mathcal O_G(B)
\longrightarrow0.
}
\tag{2}
$$

Indeed, residual annihilation gives

$$
\mathcal I_{G/C}
=\mathcal Hom_C(\mathcal O_D,\mathcal O_C)
=\omega_D\otimes\omega_C^{-1}.
$$

The last identity is finite duality for the closed immersion into the Gorenstein curve $C$; the relevant Hom description is recorded in [Stacks, finite morphisms](https://stacks.math.columbia.edu/tag/0FKW). Twisting and using (1) proves (2). In particular,

$$
\boxed{
\dim\ker\bigl[H^0(C,B)\to H^0(G,B)\bigr]
=h^1\bigl(D,(2H-B)|_D\bigr).
}
\tag{3}
$$

If $G$ is reduced and integral and $\nu:\Gamma\to G$ is its normalization, then $\mathcal O_G\hookrightarrow\nu_*\mathcal O_\Gamma$. Therefore

$$
h^0(C,B)
\le h^0\bigl(\Gamma,\nu^*(B|_G)\bigr)
+h^1\bigl(D,(2H-B)|_D\bigr).
\tag{4}
$$

No surjectivity onto the normalization is assumed. The conductor can impose further conditions; it does not increase the right side.

## A criterion retaining every thick subcurve

Put $L=(2H-B)|_D$. A sufficient condition for the kernel in (3) to vanish is

$$
\boxed{
\deg(L|_E)>2p_a(E)-2
\quad\text{for every nonzero pure Cohen–Macaulay subcurve }E\subseteq D.
}
\tag{5}
$$

This criterion retains nonreduced subcurves. To prove it, suppose that

$$
0\ne\eta\in H^0(D,\omega_D\otimes L^{-1}).
$$

Take $E$ defined by the annihilator of $\eta$. The image of $\mathcal O_D\to\omega_D\otimes L^{-1}$ is $\mathcal O_E$, which is pure Cohen–Macaulay because it is a submodule of the dualizing sheaf. Finite duality identifies $\eta$ with a generically generating section of $\omega_E\otimes L^{-1}|_E$. Consequently

$$
0\longrightarrow\mathcal O_E
\longrightarrow\omega_E\otimes L^{-1}|_E
\longrightarrow T\longrightarrow0,
\qquad\dim\operatorname{Supp}T=0.
$$

Euler characteristic gives

$$
0\le\operatorname{length}T
=2p_a(E)-2-\deg(L|_E),
\tag{6}
$$

contradicting (5). Serre duality on the Cohen–Macaulay curve $D$ now proves the vanishing in (3).

The arithmetic-genus formulation (5) also applies when the support meets a Du Val singularity or is not Cartier on $S$. It does not replace its arithmetic genera by uncorrected numerical intersections on a singular surface.

## The surface cycle test

Suppose that $S$ is normal Du Val and smooth in a neighborhood of $D$, so that $D$ and every pure subcurve $E\subseteq D$ are effective Cartier divisors there. Since $K_S=H|_S$, adjunction converts (5) into

$$
\boxed{(H-B-E)E>0\qquad(0<E\le D).}
\tag{7}
$$

This is a finite test on the integral coefficient subcycles of $D$. In particular, it holds if the component intersection matrix of $D$ is negative definite and

$$
(H-B)R\ge0
\quad\text{for every irreducible component }R\subset D.
\tag{8}
$$

Indeed, $(H-B)E\ge0$ and $E^2<0$ for every nonzero such subcycle. Intersections between different base components are retained in (7); they cannot be discarded by checking only the separate reduced components.

For comparison, if $D$ itself is reduced and $H[D]<V/8$, the [small reduced-curve vanishing](minimum-selector-double-curve-production.md#vanishing-on-a-small-reduced-curve) gives $H^1(D,H)=0$. If $(H-B)|_D$ has a section nonzero at every generic point, multiplication injects $\omega_D(B-2H)$ into $\omega_D(-H)$. This also kills the kernel. That reduced argument does not by itself cover thick base schemes; (5) and (7) do.

## Arbitrary multiplicity on a degree-one curve

Assume now

$$
D=mR,\qquad m\ge1,\qquad HR=1,
$$

where $R$ is integral and $S$ is smooth along $R$. The new [degree-one arithmetic-genus theorem](minimum-selector-double-curve-production.md#result) gives

$$
g=p_a(R)\in\{0,1\},\qquad R^2=2g-3.
\tag{9}
$$

Write $b=BR$. Every nonzero pure subcurve of $mR$ is $kR$ for some $1\le k\le m$. The left side of (7) is

$$
(H-B-kR)(kR)
=k(1-b)+k^2(3-2g).
\tag{10}
$$

It is strictly positive for every $k\ge1$ whenever $b\le3-2g$. Thus

$$
\boxed{
\begin{array}{ll}
BR\le3,&p_a(R)=0,\\
BR\le1,&p_a(R)=1
\end{array}
\quad\Longrightarrow\quad
H^1\bigl(mR,(2H-B)|_{mR}\bigr)=0
\text{ for every }m\ge1.
}
\tag{11}
$$

The sign of the normal contribution matters. The successive structure layers of $mR$ are $\mathcal O_R(-iR)$, whose degrees are $i(3-2g)>0$ for $i>0$. After twisting by $2H-B$, their degrees are

$$
2-b+i(3-2g),\qquad i=0,\ldots,m-1.
\tag{12}
$$

For rational $R$ these are at least $-1$ under $b\le3$, so every layer has vanishing first cohomology. For arithmetic-genus-one $R$, they are positive under $b\le1$, and the same conclusion follows by duality. This independently explains why increasing the actual base multiplicity creates no extra section in (3) within the stated range.

The genus-one statement includes a nodal or cuspidal $R$ lying on smooth $S$. It uses arithmetic genus and its dualizing sheaf, not the genus of its normalization.

## Activating ambient section lifting

Let the complete intersection (1) be the base of a very general parameter pencil containing only integral members, as constructed in [the universal-pencil lifting theorem](universal-pencil-restriction-section-lifting.md#a-parameter-pencil-with-every-member-integral). Suppose

$$
0<H^2B<V,\qquad h^0(S',B|_{S'})\ge2
\quad\text{for general }S'\in|H|,
\tag{13}
$$

and suppose that the actual normalization restriction satisfies

$$
h^0\bigl(\Gamma,\nu^*(B|_G)\bigr)\le2.
\tag{14}
$$

If (5) holds, or if the concrete hypotheses of (11) apply to the full residual base $D$, equations (3)–(4) give $h^0(C,B)\le2$. The surface-to-$C$ restriction is injective because $H^2B<V$, and semicontinuity supplies at least two sections. Hence $h^0(C,B)=2$.

The universal-pencil theorem now gives

$$
\boxed{h^0(X,B)=2.}
\tag{15}
$$

Removing the fixed divisor produces an actual nonzero integral movable class of mixed degree below $V$, contradicting the minimum. This is a full-scheme lifting argument: arbitrary multiplicity of a Cartier degree-one base curve is allowed in (11).

The remaining hypotheses are explicit. The bound on $H^2B$ does not imply the componentwise bound on $BR$. If the moving-curve pencil is $Q|_\Gamma$ but $\nu^*(B|_G)=Q|_\Gamma+A$ with a positive exceptional correction, (14) must be checked for that corrected line bundle; the uncorrected pencil's two sections are insufficient. Finally, the concrete intersection formulas (9)–(12) require the stated smooth-neighborhood condition. At a non-Cartier Du Val point, criterion (5) remains valid but the local arithmetic-genus contribution has not been bounded here.
