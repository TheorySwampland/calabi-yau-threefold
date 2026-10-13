# Rank-free degree bound for ample-bundle zero loci on quadrics

Date: 2026-10-13. Status: complete deduction conditional on the newly established minimal-lift comparison in [ample-bundle-minimal-lift-comparison.md](ample-bundle-minimal-lift-comparison.md); that comparison and this deduction await independent review. No classification of rank-three bundles on quadrics is assumed.

## Statement

Let $X$ be a smooth strict Calabi–Yau threefold that is the entire zero scheme of a regular section of an ample vector bundle $E$ of rank $r=n-3$ on a smooth quadric $Q^n$, where $n\ge4$. Write $H=\mathcal O_{Q^n}(1)$ and also denote its restriction to $X$ by $H$.

For $n\ge11$,

$$
H^3\le26.
\tag{1}
$$

For all $n\ge4$, with no restriction on the presenting rank, this class is algebraically bounded and has uniformly bounded Hodge numbers. A deliberately coarse explicit bound valid in every dimension is

$$
H^3\le20\,000\,000,
\qquad
h^{1,1}(X)+h^{2,1}(X)\le760\,000\,000.
\tag{2}
$$

The purpose of (2) is to make rank independence explicit. The large constant comes entirely from treating the finite range $4\le n\le10$ by a crude intersection inequality. In the high-dimensional range, (1) gives the much smaller Hodge-sum bound $988$ using the same elementary estimate.

## Normalized nefness and generation

Adjunction and the ample-bundle Lefschetz theorem give $\det E=-K_{Q^n}=nH$, as established in [ample-bundle-zero-locus-bound.md](ample-bundle-zero-locus-bound.md).

The quadric has Picard number one, and its minimal dominating family consists of lines with anticanonical degree $\ell=n$. For $n\ge11$, the comparison theorem in [ample-bundle-minimal-lift-comparison.md](ample-bundle-minimal-lift-comparison.md) proves that

$$
n\xi+\pi^*K_{Q^n}=n(\xi-\pi^*H)
$$

is nef on $\mathbf P(E)$. Equivalently,

$$
F:=E(-1)\quad\text{is nef},\qquad
\operatorname{rank}F=n-3,\qquad c_1(F)=3H.
\tag{3}
$$

[Kanemitsu, Proposition 4.3 in the published version of *Classification of Mukai pairs with corank 3*](https://www.numdam.org/item/10.5802/aif.3242.pdf) states that a nef bundle $F$ on $\mathbf P^n$ or $Q^n$, $n\ge3$, is globally generated if $c_1(F)+\operatorname{rank}F\le c_1(Q^n)$ in the quadric case. Here both sides are $n$. Thus $F$ is globally generated. This application concerns the proposition's general nef-bundle criterion, not the paper's corank-three classification theorem.

## Peeling off trivial subbundles

The following argument explains the relevant special case of [Tironi, Lemma 2.4](https://arxiv.org/pdf/1108.4489). It only uses global generation and the Kobayashi–Ochiai index bound.

Suppose $G$ is a globally generated quotient bundle obtained from $F$ by successively dividing out nowhere-vanishing sections. Then $c_1(G)=3H$. If $k=\operatorname{rank}G\ge5$, a general section would, if its zero scheme $Z$ were nonempty, have a smooth zero scheme of dimension $n-k$. On every connected component, adjunction would give

$$
-K_Z=(n-3)H|_Z.
$$

The index bound would imply $n-3\le(n-k)+1$, contradicting $k\ge5$. Consequently the general section is nowhere zero and gives

$$
0\longrightarrow\mathcal O_{Q^n}\longrightarrow G
\longrightarrow G'\longrightarrow0
$$

with $G'$ again globally generated and with the same total Chern class.

At $k=4$, a nonempty zero scheme has dimension $n-4$ and index $n-3$. Equality in the index bound identifies each connected component with $\mathbf P^{n-4}$, with $H|_Z=\mathcal O(1)$. Its embedding in the ambient projective space is therefore linear. A smooth $Q^n$ contains no linear projective space larger than $\mathbf P^{\lfloor n/2\rfloor}$, whereas $n-4>\lfloor n/2\rfloor$ for $n\ge9$. Thus the section is nowhere zero in this case too.

We obtain a globally generated quotient $G$ of rank three with

$$
c(F)=c(G).
\tag{4}
$$

If a general section of this $G$ is nowhere zero, divide it out once more and obtain a globally generated rank-two quotient with the same total Chern class. No splitting of these exact sequences is required.

## Chern estimate

Because $n\ge11$, the first three Chow groups of the quadric have the usual hyperplane generators; write

$$
c_j(F)=a_jH^j\quad(0\le j\le3),\qquad a_0=1,\ a_1=3.
$$

All higher Chern classes vanish by (4). There are two cases.

If the rank-three quotient has a nowhere-vanishing general section, the further rank-two quotient gives $a_3=0$. Nef Schur nonnegativity gives

$$
0\le\int_{Q^n}H^{n-2}\bigl(c_1(F)^2-c_2(F)\bigr)=2(9-a_2),
$$

so $a_2\le9$. Hence

$$
\sum_{j=0}^3a_j\le1+3+9=13.
\tag{5}
$$

Otherwise a general section of the rank-three quotient has nonempty smooth zero scheme $Z$ of dimension $n-3$, with $-K_Z=(n-3)H|_Z$. Kobayashi–Ochiai identifies every connected component with a smooth quadric $Q^{n-3}$ polarized by its hyperplane bundle. The zero scheme has only one component: two components of dimension $n-3$ in $\mathbf P^{n+1}$ must meet when $n\ge7$.

Such a polarized quadric spans a $\mathbf P^{n-2}$ in $\mathbf P^{n+1}$. The containing quadric equation restricts nontrivially to this span, since $\mathbf P^{n-2}$ is larger than a maximal linear subspace of $Q^n$. Therefore

$$
Z=Q^n\cap\mathbf P^{n-2},\qquad
N_{Z/Q^n}\simeq\mathcal O_Z(1)^{\oplus3}.
$$

The regular section identifies $G|_Z$ with this normal bundle. Thus $a_2=3$ by restricting $c_2(G)$ to $Z$, and $a_3=1$ since $[Z]=H^3$. In this case

$$
\sum_{j=0}^3a_j=1+3+3+1=8.
\tag{6}
$$

The top Chern class after twisting is

$$
c_r(E)=c_r(F(1))=\sum_{j=0}^r c_j(F)H^{r-j}.
$$

Using $[X]=c_r(E)$, $\int_{Q^n}H^n=2$, and (5)–(6), we conclude

$$
(H|_X)^3=2\sum_{j=0}^3a_j\le26.
$$

One can stop before distinguishing the two rank-three cases: $a_j\le3^j$ from Schur positivity gives the weaker bound $2(1+3+9+27)=80$. The refinement to $26$ uses only the index characterization and the elementary geometry of an embedded quadric.

## Finite-dimensional remainder and boundedness

For $4\le n\le10$, the original bundle is ample with $c_1(E)=nH$. The Schur-positive inequality $c_1(E)^r-c_r(E)\ge0$ after intersection with $H^3$ gives

$$
(H|_X)^3\le\int_{Q^n}H^3c_1(E)^{n-3}
=2n^{n-3}\le2\cdot10^7.
$$

Together with (1), this proves the degree bound in (2). Since $H|_X$ is already very ample, [polarized-bound.md](polarized-bound.md) gives $h^{1,1}+h^{2,1}\le38H^3$, proving the numerical Hodge assertion.

For algebraic boundedness, the same note gives $c_2(X)H\le10H^3$. Kodaira vanishing and Riemann–Roch yield $h^0(H)=H^3/6+c_2(X)H/12\ge0$, so also $c_2(X)H\ge-2H^3$. There are therefore finitely many Hilbert polynomials and embedding dimensions for the complete linear system $|H|$. A finite union of Hilbert schemes contains every such $X$.

## Scope

This closes the arbitrary-rank smooth-quadric subclass. Combined with the projective-space consequence of [ample-bundle-minimal-lift-comparison.md](ample-bundle-minimal-lift-comparison.md), it handles both ambient varieties singled out by the characterization of Picard-one Fanos with minimal free anticanonical degree at least their dimension.

It does not assert that a general corank-four Mukai ambient is projective space or a quadric, nor that its index equals its pseudoindex. The remaining intermediate minimal-free-length cases are recorded in [ample-bundle-minimal-length-reduction.md](ample-bundle-minimal-length-reduction.md). The argument provides bounded intrinsic polarization for this subclass; it does not need to prove that every presenting bundle splits.
