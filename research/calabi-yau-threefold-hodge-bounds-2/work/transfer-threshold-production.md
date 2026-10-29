# Removing point-base overhead from source transfer

Date: 2026-10-28. Starting state: `8620a6a`. Status: an actual equivariant model change preserving the original source divisor and the canonical-volume bound, pending separate mathematical review. It removes every positive canonical-moving exceptional plane of normal degree minus one on the smooth common cover. It does not bound the complete transfer number $\tau$, since curve, singular and other finite-cover fibre configurations remain.

## Actual retained data

Use the quartic normal closure
$$
R\subset F=\mathbf C(X)\subset\mathscr L,
\qquad G=\operatorname{Gal}(\mathscr L/R),
\qquad H=\operatorname{Gal}(\mathscr L/F),
\qquad h=|H|\le6.
$$
The four conjugate source fields have smooth Calabi–Yau models $X_1,\ldots,X_4$, with $X_1=X$. In the general-type branch, take a smooth projective $G$-equivariant common model $Z$ mapping to every $X_i$ and resolving the complete $m_3$-canonical system. Write
$$
|m_3K_Z|=|M|+F_{\rm fix}.
\tag{1}
$$
Here $m_3$ is the universal canonical birationality integer used in [normal-closure-source-transfer.md](normal-closure-source-transfer.md), $M$ is generated and birational, and
$$
M^3\le m_3^3\operatorname{vol}(\mathscr L).
\tag{2}
$$

The companion [quartic-threshold-ray.md](quartic-threshold-ray.md) proves the geometric contraction theorem used below, including projectivity and the full four-source valuation argument. The construction does not assume that the four source forms span all of $H^0(K_Z)$.

## Produced point model

**Theorem.** There is a finite sequence of $G$-equivariant projective smooth blowdowns
$$
Z\longrightarrow Z^{\rm pt}
\tag{3}
$$
with these properties.

* Every contracted divisor is a plane $P\simeq\mathbf P^2$ with $N_{P/Z_j}\simeq\mathcal O_{\mathbf P^2}(-1)$ and positive degree for the current complete canonical moving divisor.
* Every map to every $X_i$ descends through the sequence.
* The pushed divisor
  $$
  M^{\rm pt}=\operatorname{Mov}|m_3K_{Z^{\rm pt}}|
  $$
  is integral, nef, big and birational. Its base locus is finite, rather than necessarily empty.
* It satisfies the unchanged upper bound
  $$
  \boxed{(M^{\rm pt})^3\le m_3^3\operatorname{vol}(\mathscr L).}
  \tag{4}
  $$
* No plane with normal bundle $\mathcal O(-1)$ has positive $M^{\rm pt}$-degree on the resulting smooth model.

If $b_P=M_j\cdot\ell_P>0$ at each removed plane, the operation has the exact cumulative charge
$$
\boxed{
(M^{\rm pt})^3=M^3+\sum_P b_P^3,
\qquad
\sum_Pb_P^3\le m_3^3\operatorname{vol}(\mathscr L)-M^3.
}
\tag{5}
$$
There is no multiplicative factor for the number of stages.

The result is a change of the actual common cover. It does not merely discard valuations in a formal numerical expression.

## Why positivity makes the plane universally exceptional

The short argument explains the quartic input. Contract a plane $P$ with normal bundle $\mathcal O(-1)$ to a smooth point $u$ on $U$. Let $b=M\cdot\ell_P>0$. The moving part downstairs has base order $b$ at $u$. Its full $m_3$-canonical system has base order at least $b$.

The four holomorphic three-forms pulled back from the $X_i$ descend through this smooth blowdown as forms, before asserting descent of the maps. The $m_3$-th power of each belongs to the complete pluricanonical system. Thus every descended source form vanishes at $u$. Pulling it back through a smooth threefold point blowup adds order two, so
$$
\operatorname{ord}_P\Omega_i\ge3
\qquad(i=1,\ldots,4).
\tag{6}
$$

On the other hand, if the restriction of this valuation were a prime on some smooth $X_i$, its form order would be $e_i-1$, with $e_i$ the inertia order in $\mathscr L/\mathbf C(X_i)$. Each sheet stabilizer is a subgroup of $S_3$, and inertia is cyclic in characteristic zero. Hence $e_i\le3$ and the represented-prime order would be at most two, contradicting (6).

Therefore $P$ is exceptional over all four source copies. Its image in each has dimension at most one. A projective plane has no nonconstant morphism to a projective curve, so each map is constant on $P$ and descends to $U$. This argument uses all actual source maps and the complete pluricanonical system. It is valid for any quartic monodromy group, in particular for the primitive retained $A_4$ or $S_4$ case.

Distinct planes with normal bundle $\mathcal O(-1)$ on a smooth threefold are disjoint. If two met, write their restrictions on each other as $aH$ and $bH'$, with $a,b>0$. The same intersection number would give $P^2P'=-a=b^2$, a contradiction. Thus a full $G$-orbit can be contracted simultaneously.

For projectivity, choose a $G$-invariant ample Cartier divisor $A$ with $A-K_Z$ ample. If $a_P=\deg(A|_P)$, then
$$
A+\sum_Pa_PP
$$
is nef and big, has null curves exactly on the orbit planes, and its difference from $K_Z$ is nef and big. The ordinary base-point-free theorem contracts them projectively; the normal bundle identifies their images as smooth points. The companion gives the details.

Each contraction reduces Picard rank. New positive planes can be treated by the same argument, so the process terminates.

## Nefness survives the isolated base

For one blowdown $p:Z_j\to Z_{j+1}$,
$$
p^*M_{j+1}=M_j+\sum_P b_PP.
\tag{7}
$$
The complete canonical-ring identity makes $M_{j+1}$ exactly the full moving part downstairs. Its only new base points are the finitely many contraction points; old base points also remain finite.

A line bundle with no positive-dimensional base locus is nef: for every curve, some section is nonzero at its generic point, and its divisor gives nonnegative intersection with that curve. Thus every $M_j$ stays nef. It stays birational because its section ratios are unchanged.

Since $m_3K_{Z_j}-M_j$ is the effective fixed divisor of the complete canonical system,
$$
M_j^3=\operatorname{vol}(M_j)
\le m_3^3\operatorname{vol}(\mathscr L)
$$
at every stage. The point-blowup intersection formula gives the cube increment $b_P^3$ and proves (5).

Consequently isolated canonical base points need not be resolved merely to obtain a nef transfer divisor. Resolving them again would recreate the overhead just removed.

## Cartier norm descent and the same original source class

Set
$$
W^{\rm pt}=Z^{\rm pt}/H,
\qquad g^{\rm pt}:W^{\rm pt}\to X.
$$
The $H$-linearized line bundle $\mathcal O(M^{\rm pt})^{\otimes h}$ descends to a Cartier divisor $D^{\rm pt}$: every stabilizer character on its fibre is killed by $h$. The elementary local descent argument is recorded in the companion. Thus
$$
q^*D^{\rm pt}\sim hM^{\rm pt}.
\tag{8}
$$
It follows by finite pullback that $D^{\rm pt}$ is nef and big, and
$$
\boxed{
(D^{\rm pt})^3
=h^2(M^{\rm pt})^3
\le h^3m_3^3\frac{\operatorname{vol}(\mathscr L)}h.
}
\tag{9}
$$

Orbit-product sections are nonzero outside the finite canonical base locus. They separate generic $H$-orbits by the same orbit-polynomial argument as in the earlier transfer theorem. Hence their descended system has only a finite base locus and is birational. Global generation at those remaining points is not asserted.

The pushed source divisor is unchanged. Indeed, on a common comparison with the original $Z$, (7) says that the two canonical moving divisors differ by divisors contracted to points in every $X_i$. Using compatible orbit-product divisors in (8), their downstairs difference is exceptional over $X$. Therefore
$$
\boxed{g^{\rm pt}_*D^{\rm pt}\sim D_X,}
\tag{10}
$$
where $D_X$ is the actual integral movable source class already produced in [normal-closure-source-transfer.md](normal-closure-source-transfer.md). No new minimum, different function field, or fractional source class is substituted.

## The refined transfer number

The quotient $W^{\rm pt}$ has quotient singularities and maps birationally to the original $X$. Its canonical divisor is effective and exceptional over $X$. A finite relative $K$-MMP ends in $X$.

Define $\tau_{\rm pt}$ from this actual program and $D^{\rm pt}$ exactly as before:
$$
\tau_{\rm pt}=
\min\left(
\{1\}\cup
\left\{
\frac{-K_{W_i}C_i}{D_iC_i}:D_iC_i>0
\right\}
\right).
\tag{11}
$$
For rational $0<t<\tau_{\rm pt}$, every step is negative for $K_{W_i}+tD_i$. Divisorial contractions preserve the section ring by the effective exceptional difference, and flips preserve it in codimension one. This divisor argument does not require a general member of the finite-base system to give a klt pair for every fixed $t$.

The full section-ring equality and finite-cover comparison therefore remain
$$
\operatorname{vol}(K_{W^{\rm pt}}+tD^{\rm pt})
=t^3\operatorname{vol}_X(D_X),
$$
$$
\boxed{
\mu(X)\le\operatorname{vol}_X(D_X)
\le(\tau_{\rm pt}^{-1}+hm_3)^3
\frac{\operatorname{vol}(\mathscr L)}h.
}
\tag{12}
$$
There is no new factor from the plane contractions.

This does not assert $\tau_{\rm pt}\ge\tau$ for every choice of programs: later extremal rays can change. It does assert that, on the produced smooth common cover, no positive norm degree remains on a plane of normal bundle $\mathcal O(-1)$. In particular, an initial quotient ray which lifts to such smooth point blowdowns cannot contribute a positive-denominator term to (11). Later singular or non-plane modifications are not silently included in this exclusion.

The existing quartic canonical-volume estimate yields
$$
\mu(X)\le5740^4(\tau_{\rm pt}^{-1}+hm_3)^{12},
$$
with the same unresolved need to control the remaining program.

## A separate supplied-curve operation

There is a limited curve analogue which uses additional geometry. Suppose an actual $G$-equivariant smooth blowdown
$$
p:Z\to U
$$
contracts disjoint exceptional ruled surfaces to disjoint smooth curves $C_j$, and every map to every $X_i$ is constant on the fibres of $p$. Assume the current complete canonical moving divisor $M$ is nef and has finite base locus.

Write
$$
M=p^*M_U-\sum_j b_jE_j,
\qquad b_j\ge0,
\qquad d_j=M_UC_j,
\qquad n_j=\deg N_{C_j/U}.
\tag{13}
$$
The new moving part has base contained in the curves $C_j$ and finitely many points. For $b_j>0$, nefness on the exceptional surface gives
$$
\boxed{M^2E_j=2b_jd_j-b_j^2n_j\ge0.}
\tag{14}
$$
If $n_j\ge0$, then $d_j\ge0$. If $b_j=0$, restriction to any multisection of $E_j\to C_j$ gives the same nonnegativity directly. Every other curve avoids the generic base locus, so $M_U$ is nef.

The complete canonical-volume bound still applies, and the exact cube change is
$$
\boxed{
M_U^3-M^3
=\sum_j(3b_j^2d_j-b_j^3n_j)\ge0
\quad\text{if every }n_j\ge0.
}
\tag{15}
$$
It is therefore an actual contraction without an additional transfer-volume factor under these displayed hypotheses.

For curves, universal exceptionality alone does not make every source map constant on the blowdown fibres. Disjointness of the group orbit is also not automatic, and negative normal degree can make the pushed class non-nef. Thus this criterion is separate from the unconditional plane procedure; it is not a general curve repair or a promised continuation through all residual rays.

## What remains in the genuine quartic branch

The point operation replaces a generated canonical moving system by a nef one with finite base locus, preserving all four source maps, Cartier norm descent, the original source class, and the same canonical-volume upper bound. This is a produced model change, rather than another broad fixed-source example or a scalar rescaling of the transfer inequality.

The remaining small-threshold configurations can involve ramified finite fibres, positive-genus lifted curves, conductor contribution, negative intersection with the canonical fixed part, curve blowdowns failing (13)–(15), and singular or non-plane lifts. The companion gives an exact curve formula retaining those terms and does not assume they vanish.

No uniform bound for $\tau_{\rm pt}$ or an absolute Hodge bound follows yet. Further work must control those actual remaining configurations or produce a different useful source class or field.
