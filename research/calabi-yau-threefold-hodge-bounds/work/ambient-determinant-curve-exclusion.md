# Ambient determinant curve exclusion

Date: 2026-10-23. Status: new deduction from the actual ambient quotient, the curve component argument, and Hodge index, pending separate mathematical review. A low-degree effective determinant cannot carry the quotient forced by an ambient negative-tangent extension. The geometric exclusion holds at every twist at least three, and already at twist two when each prime component has degree at least two. The actual very ample minimum selector supplies that latter condition. This does not address a general nef-big selector with singular or nonample canonical section.

## Result

Let $X$ be a smooth projective threefold with $K_X\sim0$, and let $H$ be very ample. Let $D>0$ be an effective integral divisor satisfying

$$
0<e=H^2D<V=H^3.
\tag{1}
$$

Suppose there is a morphism

$$
\varphi:\Omega_X^1\longrightarrow\mathcal O_D(D-mH)
\tag{2}
$$

that is surjective at the generic point of every prime component of $D$, retaining the possibly nonreduced divisor structure. Then:

* If $m\ge3$, the hypotheses are contradictory.
* If $m\ge2$ and $H^2E\ge2$ for every prime component $E$ of $D$, the hypotheses are contradictory.

In the actual very ample minimum-volume setting outside the fibred smooth-birational class, every prime satisfies $H^2E\ge h^0(X,H)-3\ge2$, by the [prime-span bound](chern-poor-determinant-restriction.md#a-uniform-support-count-in-the-lifting-branch). Thus the second conclusion applies to the low-degree determinant produced by an ambient extension at every $m\ge2$. No compatibility between the ambient HN filtration and a surface HN filtration is required.

The proof uses (2), rather than merely a section annihilating a cohomology class. The quotient construction giving (2) is recorded below so that this interface remains explicit.

## Restriction to a curve component

Choose a sufficiently general smooth $S\in|H|$. Every intersection of $S$ with a prime component of $D$ is integral, by Bertini irreducibility for the very ample system on that integral surface. The section may also be chosen to avoid every zero-dimensional exceptional set and not to contain any positive-dimensional component of the locus where (2) is not surjective.

Write

$$
K=K_S=H|_S,\qquad B=D|_S=\sum_i a_iC_i,
\qquad M=mK-B.
\tag{3}
$$

Then $K$ is ample and integral, $K^2=V$, and $KB=e$. Reduction of (2) to each reduced integral curve $C_i$ remains nonzero at its generic point. Indeed, at the generic point of a prime of multiplicity $a$, a trivialization of (2) has target $R/(t^a)$ over a DVR; a surjection to that target remains surjective after reduction modulo $t$. Restriction to sufficiently general $S$ preserves this nonzero generic reduction. Dualizing on $C_i$ gives a nonzero morphism

$$
\tau_i:\mathcal O_{C_i}(M)\longrightarrow T_X|_{C_i}.
\tag{4}
$$

Fix one component $C=C_i$. The normal sequence of the smooth section gives

$$
0\longrightarrow T_S|_C\longrightarrow T_X|_C
\longrightarrow\mathcal O_C(K)\longrightarrow0.
\tag{5}
$$

If the composition of (4) with the last map is nonzero, comparison of degrees on the integral curve gives

$$
MC\le KC.
\tag{6}
$$

Otherwise (4) factors through $T_S|_C$. Compose it with the normal derivative map $T_S|_C\to\mathcal O_C(C)$. A nonzero composition yields

$$
C^2\ge MC.
\tag{7}
$$

If that composition is zero, the map is a derivation tangent to the reduced curve. In characteristic zero it lifts regularly to the normalization $\nu:\widetilde C\to C$, giving a nonzero map $\nu^*\mathcal O_C(M)\to T_{\widetilde C}$. Hence

$$
MC\le2-2g(\widetilde C)\le2.
\tag{8}
$$

These are exhaustive alternatives, and they allow singular $C$. The regular normalization lift and the tangent/normal degree comparison are explained in the [surface determinant exclusion](negative-tangent-determinant-exclusion.md#component-dichotomy); the original component construction is [Naie–Reider, *Twisted Kodaira–Spencer classes and the geometry of surfaces of general type*, §3, equations (3.2)–(3.3)](https://arxiv.org/pdf/1109.1189#page=10). The extra normal direction (6) is the only addition needed for the ambient quotient.

## The degree contradiction

Put $e_i=KC_i$. Since $B=\sum_i a_iC_i$ is effective and $K$ is ample and integral,

$$
1\le e_i\le e<V.
\tag{9}
$$

Hodge index for $K$ consequently gives

$$
C_i^2\le\frac{e_i^2}{V}<e_i.
\tag{10}
$$

The three alternatives (6)–(8) therefore give the uniform component estimate

$$
MC_i\le\max\{e_i,2\}\le2e_i.
\tag{11}
$$

Summing with the multiplicities in $B$ gives $MB\le2e$. But Hodge index also gives $B^2\le e^2/V<e$, so

$$
MB=me-B^2>(m-1)e.
\tag{12}
$$

For $m\ge3$, equations (11)–(12) contradict each other. This proves the first conclusion.

If every $e_i=H^2E_i$ is at least two, then (11) strengthens to $MC_i\le e_i$. Thus $MB\le e$, contradicting (12) already for $m\ge2$. This proves the second conclusion. The argument does not need nefness of $B$ or $M$, a discriminant estimate on the surface, or an identification of any surface HN term.

The prime-span bound used in the minimum-selector application is a statement about the original very ample model. No divisor is transported through a flop in this argument. Also $h^0(X,H)\ge5$: an embedding of the threefold into $\mathbf P^3$ would identify it with $\mathbf P^3$, contrary to $K_X\sim0$.

## The ambient quotient interface

For clarity, suppose a negative-tangent class has extension

$$
0\longrightarrow\mathcal O_X(-mH)\longrightarrow\mathcal E
\longrightarrow\Omega_X^1\longrightarrow0,
\tag{13}
$$

and a saturated rank-three subsheaf $\mathcal F\subset\mathcal E$ maps generically isomorphically to $\Omega_X^1$. Let its rank-one torsion-free quotient be

$$
\mathcal E/\mathcal F=\mathcal I_Z(D-mH),
\qquad\operatorname{codim}_X Z\ge2.
\tag{14}
$$

The map from $\mathcal O_X(-mH)$ to (14) is a nonzero section $d\in H^0(X,\mathcal I_Z(D))$. Assume its divisor is the nonzero effective $D$ satisfying (1), as supplied by the ambient HN argument. The map $\mathcal F\to\Omega_X^1$ is injective because it is generically injective and $\mathcal F$ is torsion-free. The snake lemma gives

$$
\operatorname{coker}(\mathcal F\to\Omega_X^1)
\simeq\mathcal I_Z(D-mH)/d\mathcal O_X(-mH)
\hookrightarrow\mathcal O_D(D-mH).
\tag{15}
$$

At every prime component of $D$, the ideal $\mathcal I_Z$ is the unit ideal. Thus the composite from $\Omega_X^1$ to the last sheaf in (15) is surjective at every such generic point, exactly as required in (2). Restricting to $S$ avoids the generic points of $Z$ along these curve components, even when $Z$ has dimension one. No identification of the restricted subsheaf with a surface HN term is used.

This lemma therefore eliminates every ambient HN determinant with $0<H^2D<H^3$ at $m\ge2$ in the stated minimum-selector setting. Producing that low-degree determinant is a separate ambient HN calculation. The absence of a very ample actual minimum in general, and contributions from a merely nef-big section, remain outside the conclusion.

The [free-slice extension](free-slice-negative-tangent-cutoff.md) now treats a nef-big selector with a free multiple $qH$. On a smooth member of $|qH|$, the ambient normal term is $qH|_S$ and null curve components contribute an explicit correction. When the ample-model contraction is small, that correction is absent: $|2H|$ free and $c_2(X)H<2H^3$ imply $H^1(X,T_X(-mH))=0$ for every $m\ge3$. This retains the original selector $H$ and concerns its smooth-source tangent groups; it does not identify them with all singular-cone tangents.
