# Contracting an unbalanced universal curve configuration

Date: 2026-10-28. Starting state: `f74f431`. Status: an actual projective source-transfer operation, pending separate mathematical review. The intrinsic ruled-divisor hypotheses below produce the contraction, descent of all four source maps, and nefness of the pushed complete canonical moving class. They cover negative total normal degree and therefore go beyond the preceding nonnegative-normal-degree criterion. Disjointness and the stated unbalanced normal type remain explicit.

## Actual input and result

Retain the quartic normal closure and its four smooth Calabi–Yau source models:
$$
\mathbf C(X_i)\subset\mathscr L,\qquad
G=\operatorname{Gal}(\mathscr L/R),\qquad
H=\operatorname{Gal}(\mathscr L/\mathbf C(X_1)),\quad h=|H|\le6.
$$
Let $Z$ be a smooth projective $G$-model with morphisms to every $X_i$. Let
$$
M=\operatorname{Mov}|m_3K_Z|
$$
be integral, nef, big and birational, with
$$
M^3\le m_3^3\operatorname{vol}(\mathscr L).
\tag{1}
$$
The preceding [point-plane operation](transfer-threshold-production.md) supplies such a model with no positive ordinary point plane. The present theorem does not require $M$ to be generated or to have finite base locus.

Suppose a full $G$-orbit $\mathcal E$ consists of pairwise disjoint smooth divisors, each universally exceptional over the four $X_i$, and each with the intrinsic data
$$
E\simeq\mathbb F_e,\qquad e>0,\qquad
S^2=-e,\quad S\cdot f=1,\quad f^2=0,
$$
$$
\boxed{
E|_E\sim-S+b f,\qquad a:=b+e\ge0.
}
\tag{2}
$$
Here $f$ is the ruling fibre and $S$ is the unique negative section. Universal exceptionality means that the image of $E$ in each $X_i$ has dimension at most one.

**Theorem.** These data produce a $G$-equivariant projective smooth curve blowdown
$$
p:Z\longrightarrow U,
\tag{3}
$$
contracting precisely the ruling fibres of the orbit divisors. The centres are disjoint smooth rational curves $C_E$, with
$$
N_{C_E/U}\simeq\mathcal O_{\mathbf P^1}(a)\oplus
\mathcal O_{\mathbf P^1}(b),\qquad a>b.
\tag{4}
$$
Every morphism to every $X_i$ descends through (3).

The pushed divisor is the actual complete canonical moving part,
$$
M_U=p_*M=\operatorname{Mov}|m_3K_U|.
$$
It is integral, nef, big and birational, and
$$
\boxed{M_U^3\le m_3^3\operatorname{vol}(\mathscr L).}
\tag{5}
$$
Thus neither a fixed-part correction nor a source map is discarded.

The companion [universal-curve-germ.md](universal-curve-germ.md) supplies the projective contraction and intrinsic ruled-surface proof. The remaining sections record the exact global charge and source-transfer consequences.

## Why the source maps descend

On $\mathbb F_e$ with $e>0$, every morphism to a curve factors through the standard ruling. Indeed the pullback of an ample divisor on the image is a nef divisor of square zero. Writing it as $xS+yf$, nefness gives $x\ge0$ and $y\ge ex$. If $x>0$, its square is at least $ex^2>0$, a contradiction. Thus it is a multiple of $f$, and the morphism is constant on every ruling fibre.

Consequently every map $E\to X_i$ in (2) is constant on the fibres that will be contracted. This proves the needed descent from universal exceptionality itself. Unlike a general universally exceptional ruled surface, this unbalanced rational ruled surface has no second curve fibration that could obstruct descent.

The group action preserves the unique ruling and permutes the disjoint orbit divisors, so the simultaneous contraction is equivariant.

## The contraction is projectively produced

Choose a $G$-invariant ample Cartier divisor $A$ with $A-K_Z$ ample. Write on each orbit divisor
$$
A|_E=r_ES+t_Ef,\qquad r_E>0,\quad t_E>r_Ee.
$$
Set
$$
L=A+\sum_{E\in\mathcal E}r_EE.
\tag{6}
$$
Its restriction to $E$ is
$$
L|_E=(t_E+r_Eb)f,
\qquad
t_E+r_Eb>r_E(e+b)=r_Ea\ge0.
\tag{7}
$$
It is positive on every curve outside the orbit divisors, because $A$ is ample and the added divisors are effective. Thus $L$ is nef and big, with null curves exactly the ruling fibres.

Adjunction gives
$$
K_Z|_E=-S-(a+2)f.
$$
For a sufficiently large integer $n$, the restriction of $nL-K_Z$ to every $E$ is nef; off the orbit it is positive, using $A-K_Z$ ample. It is big as well. The ordinary base-point-free theorem therefore produces the contraction defined by a multiple of $L$.

The fibre normal degree is $E\cdot f=-1$, and $K_Z\cdot f=-1$. The resulting smooth-source divisorial contraction is the ordinary blowup of a smooth curve, with the normal bundle determined by (2). This is the curve-contraction case of [Mori, *Threefolds whose canonical bundles are not numerically effective*, Theorem 3.3](https://annals.math.princeton.edu/1982/116-1/p04). Because the orbit divisors are disjoint, the component contractions commute and give (3).

No projective contraction or nef pushforward was assumed in advance.

## Nefness despite negative total normal degree

For each centre set
$$
w_E=M\cdot f\ge0,\qquad
d_E=M_U\cdot C_E,\qquad n_E=a+b.
$$
The complete canonical-ring comparison gives
$$
M=p^*M_U-\sum_Ew_EE.
\tag{8}
$$
On $E$ this becomes
$$
M|_E=w_ES+(d_E-w_Eb)f.
$$
Intersecting with the actual negative section yields
$$
\boxed{M\cdot S=d_E-w_Ea\ge0.}
\tag{9}
$$
Hence $d_E\ge w_Ea\ge0$.

For every other curve $C'\subset U$, its strict transform $\widetilde C'$ is not contained in an exceptional divisor, so
$$
M_U\cdot C'=M\cdot\widetilde C'
+\sum_Ew_E\,E\cdot\widetilde C'\ge0.
$$
Together with (9), this proves nefness of $M_U$. This argument remains valid if earlier operations have left base curves; finite base locus is unnecessary.

The map of the complete moving system remains birational, and smooth birational invariance identifies the full canonical rings. The fixed divisor downstairs is effective, so
$$
\operatorname{vol}(M_U)\le m_3^3\operatorname{vol}(\mathscr L).
$$
Since $M_U$ is nef, this is exactly (5).

The total normal degree $n_E=a+b$ need not be nonnegative. In particular,
$$
a=0,\quad b=-e,\quad e>0
$$
is covered, with $N_{C_E/U}=\mathcal O\oplus\mathcal O(-e)$ and $n_E=-e<0$. Nefness here comes from the negative-section inequality (9), not from the frozen total-normal-degree test.

## Exact charge and iteration

The blowup intersection formula gives
$$
\boxed{
M_U^3-M^3
=\sum_E\left(3w_E^2d_E-w_E^3(a+b)\right).
}
\tag{10}
$$
Using (9),
$$
3w_E^2d_E-w_E^3(a+b)
\ge w_E^3(2a-b)
=w_E^3(a+e)\ge0.
\tag{11}
$$
Thus the cube may increase during contraction, but it remains below the same complete canonical-volume bound.

Any finite iteration in which each new orbit satisfies (2) and is disjoint obeys the cumulative estimate
$$
\boxed{
\sum_{\text{all contracted }E}w_E^3(a_E+e_E)
\le m_3^3\operatorname{vol}(\mathscr L)-M_{\rm initial}^3.
}
\tag{12}
$$
There is no accumulated multiplicative factor. A positive $w_E$ has a positive charge; a zero-weight contraction can have zero charge. Termination of a procedure that repeatedly performs these contractions follows from decreasing Picard rank, not from an asserted uniform bound on the number of zero-charge divisors.

## The original source divisor and transfer bound survive

The $H$-linearized $h$-th power of the moving line bundle descends to a Cartier divisor on the finite quotient $U/H$. As before, stabilizer characters are killed by $h$. Its norm sections are birational off their base locus, and finite pullback proves nefness and bigness. If this quotient divisor is $D_U$, then
$$
q_U^*D_U\sim hM_U,\qquad
D_U^3=h^2M_U^3
\le h^2m_3^3\operatorname{vol}(\mathscr L).
\tag{13}
$$

Every contracted divisor is exceptional over every $X_i$, and all source maps have descended. Equation (8), with compatible norm divisors, therefore gives the same pushed integral movable class on the original source:
$$
\boxed{(U/H\to X)_*D_U\sim D_X.}
\tag{14}
$$
The original field, source and source minimum have not changed.

The finite relative $K$-MMP from $U/H$ to $X$ defines a new compatibility number $\tau_U>0$. The complete section-ring argument of [normal-closure-source-transfer.md](normal-closure-source-transfer.md) applies through the numerical negativity of each step, without assuming generation of $D_U$. Consequently
$$
\boxed{
\mu(X)\le\operatorname{vol}_X(D_X)
\le(\tau_U^{-1}+hm_3)^3
\frac{\operatorname{vol}(\mathscr L)}h.
}
\tag{15}
$$
No additional volume factor is paid for the curve operation. Neither a monotone comparison with every previous MMP threshold nor a uniform lower bound for $\tau_U$ is asserted.

## Remaining curve configuration

This theorem produces the smooth contraction and all four source descents from a disjoint universally exceptional unbalanced ruled orbit with $a\ge0$. It also proves nefness when its total normal degree is negative.

It does not treat intersecting group orbits, a positive-genus ruling base, balanced negative normal bundles, or the unbalanced case with both normal summands negative. In those cases fibrewise descent or nefness can still fail. No generic Atiyah flop, automatic projective alternate ruling, or uniform threshold follows.

The resulting model operation is therefore a new actual piece of source transfer, with the complete canonical moving ring and its bound retained. The unrestricted Hodge-bound problem remains unresolved.
