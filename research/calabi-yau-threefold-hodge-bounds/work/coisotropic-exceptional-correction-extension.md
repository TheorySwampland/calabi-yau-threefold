# Coisotropic exceptional correction and differential extension

Date: 2026-10-27. Status: new removal of a zero-degree contact correction, pending separate mathematical review. The actual ramification correction need not vanish as a divisor. If it has zero $H^2$-degree, extension of differential forms across the canonical contraction still gives Hodge sum at most $42$. The remaining correction in each dual contact description therefore has degree at least $h^0(H)-3$.

## Result

Use the notation and hypotheses of [coisotropic contact normalization and ramification](coisotropic-contact-normalization-ramification.md#result). In particular, $X$ is a smooth strict projective Calabi–Yau threefold in the nonfibred minimum-selector setting, $H$ is the integral nef-big actual minimum positive closed-movable-volume class, and a genuine rank-six system defines a generically finite map to a Hurwitz hypersurface. On the chosen smooth contact model $B$, put

$$
A_B=K_B+2h,\qquad
M=\psi(A_B),\qquad
V=H^3,\qquad r=h^0(X,H).
\tag{1}
$$

The preceding note proves that $A_B$ is semiample and numerically nonzero, after excluding its quadric zero-adjoint case. Hence $M$ is a nonzero integral closed-movable class. Its exact cotangent morphism retains the effective source correction $R$:

$$
\mathcal O_X(M-H-R)\hookrightarrow\Omega_X^1,
\qquad R\ge0.
\tag{2}
$$

Then

$$
\boxed{H^2R=0\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{3}
$$

This strengthens the sufficient condition $R=0$ in the preceding note. It does not identify a zero-degree effective divisor with the zero divisor.

Since the genuine rank-six system gives $r\ge6$, the accepted positive-prime bound also gives

$$
\boxed{h^{1,1}(X)+h^{2,1}(X)>42
\quad\Longrightarrow\quad H^2R\ge r-3.}
\tag{4}
$$

Both statements apply separately to either surface contact description. Above the bound, each description therefore requires a correction of positive $H^2$-degree; an exceptional correction alone cannot survive as the obstruction.

## Equality before extension

Assume $H^2R=0$. Slope semistability of $\Omega_X^1$ in the nef limit, applied to (2), gives $H^2M\le V$. The actual minimum gives

$$
V\le V^{2/3}\operatorname{vol}(M)^{1/3}
\le H^2M\le V.
\tag{5}
$$

Thus $H^2M=\operatorname{vol}(M)=V$. Equality in the movable Khovanskii–Teissier inequality implies $M\equiv H$, exactly as in [the preceding equality argument](coisotropic-contact-normalization-ramification.md#equality-when-the-source-correction-vanishes). The proportionality source is [Lehmann–Xiao, Theorem 7.5](https://epiga.episciences.org/3779/pdf#page=21).

Consequently

$$
L=\mathcal O_X(M-H)
\tag{6}
$$

is numerically trivial. Since $q(X)=0$, it is torsion. The morphism (2) is a nonzero section

$$
\alpha\in H^0\bigl(X,\Omega_X^1\otimes L^{-1}(R)\bigr).
\tag{7}
$$

The remaining step is to remove the possible poles of this torsion-twisted differential along $R$.

## Extension across the canonical contraction

The actual full-ring contraction is

$$
a:X\longrightarrow Z,\qquad H=a^*P,
\tag{8}
$$

where $P$ is ample Cartier, $Z$ is canonical Gorenstein with trivial canonical bundle, and $a$ is crepant. These are the established [Cartier descent and canonical-target properties](nef-big-locally-trivial-weight-cutoff.md#cartier-descent-and-tangent-pushforward). For any prime $E\subset X$, nefness and projection formula give

$$
H^2E=0\quad\Longleftrightarrow\quad\dim a(E)\le1.
\tag{9}
$$

Because $R$ is effective, $H^2R=0$ implies that every component of $R$ satisfies (9).

Choose a finite étale cover $p:X'\to X$ that trivializes $L$. It may be taken connected by using a connected component of the cyclic torsion cover. Put $H'=p^*H$ and $R'=p^*R$. Pullback of (7) gives a nonzero meromorphic one-form

$$
\alpha'\in H^0(X',\Omega_{X'}^1(R')),
\qquad (H')^2R'=0.
\tag{10}
$$

Take the Stein factorization of $a\circ p$:

$$
X'\xrightarrow{a'} Z'\xrightarrow{q}Z.
\tag{11}
$$

Here $a'$ is proper and birational, $q$ is finite, and $H'=(a')^*q^*P$. Thus $a'$ is the ample-model contraction for $H'$. Over the complement of the exceptional image of $a$, which has codimension at least two, $a$ is an isomorphism and $q$ is the finite étale cover supplied by $p$. Thus $q$ is quasi-étale. The same volume-form argument that proves the properties in (8) applies directly to $X'$: its nowhere-zero volume form gives $K_{Z'}\simeq\mathcal O_{Z'}$, the map $a'$ is crepant, and $Z'$ is canonical, hence klt.

Every component of $R'$ is $a'$-exceptional by (10) and projection formula. Therefore $\alpha'$ gives a regular one-form on the isomorphism locus downstairs, whose complement has codimension at least two. Reflexivity extends it to a section of $\Omega_{Z'}^{[1]}$.

Apply [Greb–Kebekus–Kovács–Peternell, *Differential forms on log canonical spaces*, Theorem 1.4](https://arxiv.org/html/1003.2913). For a klt target, reflexive differential forms extend regularly to a log resolution. If $a'$ is not itself a log resolution, take an additional smooth resolution $\mu:W\to X'$ only to invoke this theorem. The resulting regular form on $W$ agrees generically with $\mu^*\alpha'$. Regular one-forms descend through a proper birational morphism between smooth varieties: they agree on the isomorphism locus and extend across the codimension-two complement on the smooth target. Hence $\alpha'$ is regular on $X'$.

Since $p$ is étale, regularity can also be checked after pullback. Thus (7) itself has no pole along $R$:

$$
\boxed{\alpha\in H^0(X,\Omega_X^1\otimes L^{-1}).}
\tag{12}
$$

This is an actual removal of the exceptional pole divisor, not a numerical replacement of $R$ by zero. Its multiplicities and the singularities of its support are unrestricted.

The finite étale cover $X'$ has a nonzero holomorphic one-form. The accepted Beauville decomposition argument gives a further finite étale cover that is an abelian threefold or the product of a K3 surface and an elliptic curve. Their Hodge sums are $18$ and $42$. Finite étale pullback injects each Hodge space of $X$, proving (3).

## Positive-degree consequence

For the actual nef-big minimum selector, [the positive-prime theorem](minimum-selector-positive-prime-degree.md#result) states

$$
H^2E>0\quad\Longrightarrow\quad H^2E\ge r-3
\tag{13}
$$

for every prime divisor $E$. It requires the nonfibred actual minimum assumptions already in force, but does not require freeness or very ampleness of $H$. The six independent coordinate sections give $r\ge6$, so the right side is positive.

Write $R=\sum_i m_iE_i$ with positive integral multiplicities. If its degree is positive, then

$$
H^2R\ge(r-3)\sum_{H^2E_i>0}m_i\ge r-3.
\tag{14}
$$

If its degree is zero, (3) applies. This proves (4), as well as the equivalent sufficient criterion

$$
\boxed{H^2R<r-3\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le42.}
\tag{15}
$$

The preceding normalization theorem locates $R$ over contact curves where the normalization differential drops rank. The present result further requires a positive-degree source component in any case above Hodge sum $42$, in each dual description. It supplies no upper bound for that positive degree and does not cancel arbitrary positive-degree corrections.
