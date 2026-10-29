# Effectivity at a small polarized-adjoint minimum

Date: 2026-10-28. Focused continuation from batch f74f431.

At a secondary-normalized polarized-adjoint minimum, a nef cube greater than one forces the unscaled nef divisor to have no sections. Combining this with the completed small-cube theorem leaves

$$
\boxed{
M^3=1
\quad\text{or}\quad
2\le M^3\le26,\qquad H^0(T,M)=0.
}
\tag{1}
$$

The proof produces an actual point where the neutral blowup is nef. It works with a fixed, reducible, or nonreduced effective divisor; it does not require a moving pencil. The canonical contribution to the volume of $K_T+M$ remains uncontrolled.

## Accepted minimum and normalization

Use the attained invariant and normalization of [adjoint-endpoint-generation.md](adjoint-endpoint-generation.md):

$$
\beta(X)=
\min_{\substack{T\text{ smooth projective birational to }X\\
M\text{ integral nef-big}}}
\operatorname{vol}_T(K_T+M).
$$

Among its minimizers, minimize the positive integer $a=M^3$. The completed [polarized adjoint wall theorem](polarized-adjoint-wall.md) gives $1\le a\le26$. It already excludes a moving first system when $a>1$. The new argument treats any effective representative, including a unique fixed divisor with repeated components.

No nefness of $K_T+M$ is assumed.

## An effective nef divisor supplies a point

**Lemma.** Let $T$ be a smooth projective complex threefold and let $M$ be an integral nef-big Cartier divisor with $H^0(T,M)\ne0$. Then there is a point $p\in T$ with

$$
\epsilon_T(M;p)\ge1.
\tag{2}
$$

**Proof.** Choose an effective divisor in the actual unscaled system and write

$$
D=\sum_i m_iS_i\in|M|,
\qquad m_i\in\mathbf Z_{>0}.
$$

Since $M$ is nef,

$$
0<M^3=M^2D=\sum_i m_iM^2S_i,
$$

so some prime component $S$ satisfies $M^2S>0$. Let its coefficient be $m\ge1$, and write $D=mS+D_{\rm rem}$, where $D_{\rm rem}$ is effective and does not contain $S$.

Resolve the normalization of $S$. The pullback of $M|_S$ is integral nef-big on a smooth surface. The surface Ein–Lazarsfeld estimate gives Seshadri constant at least one at a very general point. The precise nef-big version, including its restriction to the smooth open set, is recorded in [polarized-adjoint-wall.md](polarized-adjoint-wall.md#the-exact-surface-input), using [Ein–Lazarsfeld, *Seshadri constants on smooth surfaces*, Corollary 1.2 and its deformation proof](https://www.numdam.org/item/AST_1993__218__177_0.pdf#page=5).

Choose such a point mapping isomorphically to a smooth point $p$ of $S$, away from $D_{\rm rem}$. For every integral curve $C\subset S$ through $p$, projection formula on the surface resolution gives

$$
MC\ge\operatorname{mult}_pC.
$$

If instead $C$ is not contained in $S$, it is not contained in any component of $D_{\rm rem}$ because it passes through $p\notin D_{\rm rem}$. Therefore

$$
MC=m(SC)+D_{\rm rem}C
\ge SC\ge\operatorname{mult}_pC.
\tag{3}
$$

The last inequality is the local intersection bound for a Cartier surface smooth at $p$. These two cases cover all curves through $p$, proving (2). $\square$

Repeated components cause no problem: their coefficient $m\ge1$ strengthens the second inequality. Nor is the chosen surface assumed normal globally; the chosen point lies in its smooth locus.

The unscaled effectivity hypothesis matters. A section of $qM$ for $q>1$ would give only the corresponding weaker ambient estimate by this argument.

## The actual neutral operation

Suppose now that $(T,M)$ is a normalized $\beta$-minimizer, $a=M^3>1$, and $H^0(T,M)\ne0$. Choose $p$ from the lemma and blow it up:

$$
\pi:T'\longrightarrow T,\qquad E=\operatorname{Exc}(\pi),
\qquad M'=\pi^*M-E.
$$

The point Seshadri estimate proves that $M'$ is nef. Its exact cube is

$$
(M')^3=a-1>0,
$$

so it is big. The smooth threefold blowup formula gives

$$
K_{T'}+M'=\pi^*(K_T+M)+E.
\tag{4}
$$

For every nonnegative integer $q$, normality of $T$ gives $\pi_*\mathcal O_{T'}(qE)=\mathcal O_T$. Thus (4) preserves the complete adjoint section ring, compatibly with multiplication:

$$
\boxed{
R(T',K_{T'}+M')=R(T,K_T+M).
}
\tag{5}
$$

In particular the new pair still attains $\beta(X)$, while its secondary nef cube is smaller by one. This contradicts the chosen normalization. Hence

$$
\boxed{M^3>1\quad\Longrightarrow\quad H^0(T,M)=0.}
\tag{6}
$$

Together with $M^3\le26$, this proves (1). This is an actual smooth model change, not a formal subtraction of an effective divisor from a nef class.

## The cube-one boundary and the remaining contribution

If $M^3=1$ and $M$ is effective, the same point construction gives $\pi^*M-E$ nef with cube zero. It is therefore not big and is not an admissible competitor in the definition of $\beta$. The adjoint-ring identity (5) still holds, but does not contradict normalization.

The remaining normalized possibilities are a cube-one nef-big polarization, or a non-effective nef-big polarization with cube between two and twenty-six. No bound for $\operatorname{vol}(K_T+M)$ follows from (1). In particular the lemma supplies neither uniform generation of a multiple of $M$ nor an absolute source Hodge bound.

This closes only the current effectivity mechanism. No additional research branch or helper was started after the recorded quota threshold; the active goal's pause remains a root action after the focused batch is committed.
