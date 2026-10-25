# Vertical plane correction and finite first-jet defect

Date: 2026-10-25. Status: new reduction for smooth reduced positive base curves, pending separate mathematical review. A vertical line-image divisor cannot come from a base curve with an everywhere-surjective first-jet evaluation. Its finite first-jet defect has total length at most twenty-four. A local calculation shows that this bounded defect, the reduced generic base, and bounded projection degree do not by themselves bound the numerical plane-pullback coefficient. The remaining input must use additional global minimum-selector or quadric geometry at those finite defect points.

## Actual source reduction

Use the source hypotheses and notation of [the positive-spectrum theorem](plane-positive-spectrum-volume-bound.md). Let $\Gamma\subset X$ be a smooth integral component of the positive-degree coordinate base, and assume that its generic coordinate ideal is the reduced ideal of $\Gamma$. Put

$$
h=H\Gamma>0,\qquad g=g(\Gamma).
$$

Then $h\le s\le11$. Suppose that the graph divisor over the generic point of $\Gamma$ has a line $\ell\subset Q^4$ as its coordinate image.

The first jets of the six coordinate sections define

$$
\mathcal O_\Gamma^{\oplus6}\longrightarrow
\mathcal E:=N^*_{\Gamma/X}\otimes H|_\Gamma.
\tag{1}
$$

Its generic rank is two. Every linear equation vanishing on the fixed image line $\ell$ gives a first-jet section which is zero at the generic point of $\Gamma$, hence identically zero in the vector bundle $\mathcal E$. Thus (1) factors through the fixed two-dimensional coordinate quotient defining $\ell$:

$$
0\longrightarrow\mathcal O_\Gamma^{\oplus2}
\longrightarrow\mathcal E
\longrightarrow\mathcal Q\longrightarrow0,
\tag{2}
$$

where $\mathcal Q$ has finite length. Injectivity follows from generic rank two and torsion-freeness on the smooth curve.

Adjunction on the Calabi–Yau source gives $\det N_{\Gamma/X}=\omega_\Gamma$. Therefore

$$
\tau:=\ell(\mathcal Q)
=\deg\mathcal E
=2h-2g+2.
\tag{3}
$$

In particular $\tau$ is even and at most $2h+2\le24$.

In fact $\tau$ cannot be zero. If it were, (2) would trivialize $\mathcal E$. Nakayama's lemma would imply that the coordinate ideal equals $I_\Gamma$ throughout a neighborhood of $\Gamma$: its images generate $I_\Gamma/I_\Gamma^2$, so $I_\Gamma=I+I_\Gamma^2$ implies $I_\Gamma=I$ locally.

A general coordinate hyperplane member $S_X\in|H|$ is then smooth along all of $\Gamma$, because a nonzero constant combination of the two trivializing first jets is nowhere zero. The member can be chosen integral, since the subsystem has three-dimensional image. Adjunction near $\Gamma$ gives

$$
\Gamma^2_{S_X}=2g-2-h=h>0.
\tag{4}
$$

On the other hand, the coordinate graph does not modify $S_X$ near $\Gamma$. Indeed $I|_{S_X}=I_{\Gamma,S_X}$ is an invertible ideal there, and blowing up an invertible ideal is an isomorphism. Its coordinate map contracts $\Gamma$ to the point where the general target hyperplane meets $\ell$.

Normalize and resolve $S_X$ and its graph away from that smooth neighborhood. The resulting projective surface map to the normal target slice is generically finite and contracts the unchanged curve $\Gamma$. By Stein factorization its contracted curves have negative-definite intersection matrix, contradicting (4). Thus

$$
\boxed{2\le\tau=2h-2g+2\le2h+2\le24,
\qquad g\le h\le11.}
\tag{5}
$$

Consequently every such vertical line image requires a nonempty finite locus where the coordinate ideal fails to generate the full reduced conormal bundle. Its total determinant length is uniformly bounded. In particular an everywhere-pure reduced smooth base component, disjoint from other base structure, cannot give a vertical line image.

This is a restriction on an actual source base curve. It does not assume that $T$ is smooth, klt, or $\mathbf Q$-factorial. It does retain the stated smoothness and generic reducedness of $\Gamma$; a generically nonreduced lci base curve is not covered by (5).

## Unbounded correction at one local defect

The finite length in (5) does not control the higher terms of the coordinate ideal at its defect points. The following calculation isolates the issue without asserting a global Calabi–Yau construction.

Work in the smooth local threefold with coordinates $(x,y,z)$, and let

$$
\Gamma=(x,y),\qquad
I_n=(x,zy,y^n),\qquad n\ge2.
\tag{6}
$$

Away from $z=0$, the ideal is exactly $I_\Gamma$. Modulo $I_\Gamma^2$, its nonzero first jets form the matrix

$$
\begin{pmatrix}1&0\\0&z\end{pmatrix}.
\tag{7}
$$

The local first-jet cokernel therefore has length one, independently of $n$. This is the contribution at one point; it is not claimed to be the entire even global length in (5).

Include the redundant coordinate $y^{n+1}$, and take a general coordinate member

$$
S:\ x+\lambda zy+\mu y^n=0.
$$

It is smooth. On $S$, eliminate $x$. The remaining coordinate map is

$$
[zy:y^n:y^{n+1}]=[z:y^{n-1}:y^n].
\tag{8}
$$

Before division, the coordinate fixed curve is $y=0$ with coefficient exactly one. The residual point ideal is $(z,y^{n-1})$.

In the target affine chart where the first coordinate in (8) is nonzero, put

$$
u=\frac{y^{n-1}}z,\qquad v=\frac{y^n}z.
\tag{9}
$$

The rational surface map is birational:

$$
y=\frac vu,\qquad z=\frac{v^{n-1}}{u^n}.
\tag{10}
$$

Its target is the smooth affine plane, and the strict curve $\Gamma_S=(y=0)$ is contracted to $(u,v)=(0,0)$. For the Cartier target curve $C=(v=0)$, the full numerical pullback equals ordinary Cartier pullback. At the generic point of $\Gamma_S$, $z$ is a unit, so (9) gives

$$
\boxed{\operatorname{coeff}_{\Gamma_S}(g^*_{\rm num}C)=n.}
\tag{11}
$$

This coefficient is unaffected by resolving the remaining indeterminacy at $y=z=0$. It is already the valuation at the generic point of the strict curve.

Thus the following local quantities remain fixed while the positive-degree-vertical-type pullback coefficient grows: the generic reduced base coefficient is one, the first-jet defect at the bad point has length one, the source section is smooth, the target surface is smooth, and the function-field degree is one. Bounded ramification degree cannot bound (11), because this is a contracted valuation rather than a horizontal divisorial ramification index.

## Consequence for the plane-spectrum route

The actual theorem (5) confines the smooth reduced vertical-line sector to finite first-jet degeneration and bounds the normalization genus of its source curve. The calculation (6)–(11) shows why extending the positive-spectrum estimate by replacing each vertical coefficient with a function only of $s$, first-jet length, and map degree is not justified.

The local model does not impose the six-coordinate rank-six quadric relation, the bounded complete-intersection threefold target, the global minimum-selector condition, or the Calabi–Yau compactification. It is therefore neither a counterexample to the desired global bound nor a construction of an admissible Calabi–Yau sequence. It identifies the remaining requirement: global control of the higher point-supported base structure at the finitely many first-jet defect points, or a geometric restriction on which target plane valuations that structure can induce.

In particular, curve normal-bundle generation and finite covering degree alone do not close the at-most-twenty-two affected-plane sector of [the positive-spectrum theorem](plane-positive-spectrum-volume-bound.md#residual-boundary).

## Global continuation

The [whole-line Cartier theorem](vertical-plane-cartier-line-bound.md) supplies additional global information absent from the local calculation. If a supporting plane is Cartier near the entire compact image line, its vertical coefficient is exactly $(A-1)q_F$; for the Cartier sum of both maximal planes it is $(A-2)q_F$. The proof uses source atomicity and the full transverse exceptional intersection matrix, so it tolerates the higher point structure left uncontrolled here. Cartier behavior only at the eventual slice point is insufficient.

There is also a separate cancellation mechanism: [a nef Cartier pencil class orthogonal to all point-plane images](plane-kernel-pushforward-volume-bound.md) pairs with the pushed-forward source polarization without any unbounded plane term. This bounds the pencil degree and original selector volume even if individual vertical plane corrections are not estimated first. Both statements require their additional target hypotheses; the local model (6)–(11) is not a counterexample to either theorem.
