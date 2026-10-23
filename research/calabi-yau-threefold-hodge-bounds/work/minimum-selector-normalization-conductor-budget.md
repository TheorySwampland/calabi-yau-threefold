# Normalization conductor budget for a minimum selector

Date: 2026-10-23. Status: new deduction. The normalization of a nonnormal rank-six target has conductor of weighted hyperplane degree at most $1058$. Every nonnegative sum of its prime divisors above geometric planes is rigid, including split normalization branches. These facts put the conductor into a bounded remainder of the signed divisor relation. They also give a direct bound in the plane-supported conductor subcase, but do not by themselves prove finite generation of the remaining shifted section modules.

## Setting

Let $T\subset Q^4\subset\mathbf P^5$ be an integral threefold with

$$
T\in|\mathcal O_{Q^4}(A)|,
\qquad 2\le A\le24.
\tag{1}
$$

These are the target-degree bounds from the [mixed-base linkage budget](minimum-selector-mixed-linkage-budget.md) for a general genuine rank-six relation with generically lci curve base, attached to a free birational minimum movable-volume selector in the high-Chern range. The conductor calculation itself only needs (1).

Let

$$
\nu:Z=T^\nu\longrightarrow T,
\qquad h=\nu^*\mathcal O_T(1).
\tag{2}
$$

The divisor $h$ is ample and free, with $h^3=2A$. Let $C\ge0$ denote the divisorial conductor on the normalization, including its actual integer multiplicities. Since $T$ is a Gorenstein hypersurface in $Q^4$, finite duality gives

$$
\boxed{K_Z+C\sim(A-4)h.}
\tag{3}
$$

This is an identity of Weil divisor classes; $K_Z$ and $C$ need not separately be $\mathbf Q$-Cartier. The normalization-and-conductor duality is given in [Kollár, *Duality and normalization, variations on a theme of Serre and Reid*, §48–50](https://arxiv.org/pdf/1811.00042#page=14). Since $\omega_T\simeq\mathcal O_T(A-4)$ is invertible, its pullback identifies the canonical sheaf of $Z$ with the conductor ideal times $\nu^*\omega_T$ in codimension one, giving (3).

## Weighted conductor degree

**Proposition.** If $D\subset T$ is the intersection with two general hyperplanes and $\widetilde D\subset Z$ is its inverse image, then $\widetilde D$ is the smooth normalization of $D$ and

$$
\boxed{h^2C
=2\bigl(p_a(D)-g(\widetilde D)\bigr)
=2\delta(D)
\le2(A-1)^2\le1058.}
\tag{4}
$$

To prove this, normality gives $\dim\operatorname{Sing}Z\le1$. A general intersection of two members of the free system induced by the finite $\nu$ avoids this locus. Bertini on the smooth locus makes $\widetilde D$ smooth and integral. The curve $D$ is integral by Bertini and is a complete intersection of type $(2,A)$ in $\mathbf P^3$. The finite restriction $\widetilde D\to D$ is birational, since its generic point lies in the normal locus of $T$. It is therefore the normalization.

The arithmetic genus of the complete intersection is

$$
p_a(D)=1+\frac{2A(2+A-4)}2=(A-1)^2.
\tag{5}
$$

Adjunction is legitimate along $\widetilde D$, since the entire curve lies in $Z_{\mathrm{sm}}$. Restricting (3) gives

$$
\begin{aligned}
2g(\widetilde D)-2
&=(K_Z+2h)h^2\\
&=(A-2)h^3-h^2C\\
&=2A(A-2)-h^2C.
\end{aligned}
\tag{6}
$$

Equations (5)–(6) give (4). No assertion that normalization or the conductor commutes with an arbitrary hyperplane base change is used. Possible non-Cohen–Macaulay points of $Z$ are among its singular points and are avoided by $\widetilde D$.

Write $C=\sum_j c_jC_j$. Every $h^2C_j$ is a positive integer. More precisely,

$$
h^2C_j=[\mathbf C(C_j):\mathbf C(\nu(C_j))]\deg\nu(C_j).
\tag{7}
$$

Consequently (4) bounds every conductor coefficient, the number of its prime components, and the sum of the degrees of their distinct images. It also retains their covering-degree weights. In particular,

$$
\boxed{\sum_j c_jh^2C_j\le1058,
\qquad c_j\le1058.}
\tag{8}
$$

For $A=2,3,4$, the sharper bounds from (4) are $2,8,18$, respectively.

## Rigidity of normalized plane sums

Return to the minimum-selector source $X$ and its coordinate map. Let $P_1,\ldots,P_r$ be all prime divisors of $Z$ above the geometric planes contained in $T$. Several $P_i$ may lie above one plane, and $P_i\to\nu(P_i)$ may have degree greater than one. There are finitely many such primes, by finiteness of $\nu$ and the [minimum-selector plane count](minimum-selector-nonuniruled-branch-support.md#plane-count), which does not require nonuniruledness.

**Proposition.** For every nonnegative integer vector $m$,

$$
\boxed{h^0\!\left(Z,\mathcal O_Z\!\left(\sum_i m_iP_i\right)\right)=1.}
\tag{9}
$$

A section of this reflexive divisorial sheaf is a rational function $u\in\mathbf C(Z)$ whose poles are supported on the indicated $P_i$. Since $Z$ is normal, $u$ is regular on their complement.

The rational map $X\dashrightarrow Z$ is defined at the generic point of every prime divisor of the smooth $X$, because $Z$ is proper. No source prime $E\subset X$ can have its coordinate image contained in a geometric plane: the three independent linear equations of that plane would give three independent sections of $H-E$, contradicting the [minimum-selector exclusion](free-minimum-reduced-vertex-bound.md#divisor-section-exclusion)

$$
h^0(X,H-E)\le1\qquad(E>0).
$$

Thus the pullback of $u$ has no pole at the generic point of any source prime. Normality of $X$ makes it a global regular function, and projectivity makes it constant. Dominance then makes $u$ constant as well. The canonical constant section exists, so the section space has dimension exactly one.

This argument treats all normalized primes simultaneously. It does not identify different primes above one plane or require a $\mathbf Q$-Cartier pullback of their sums.

## Conductor in the signed divisor relation

Suppose the signed divisorial balance under consideration has the form

$$
e\Gamma_+\sim-eK_Z+e\Gamma_-,
\qquad 1\le e\le12,
\tag{10}
$$

where $\Gamma_+,\Gamma_-$ are effective with disjoint supports and $e\Gamma_\pm$ are integral. Decompose

$$
\Gamma_-=\sum_i\alpha_iP_i+E,
\qquad\alpha_i\ge0,
\qquad E\ge0,
\qquad h^2E\le M,
\tag{11}
$$

where $E$ contains no normalized plane prime. Substitution of (3) gives

$$
\boxed{e\Gamma_+
\sim e(C+(4-A)h+E)+\sum_i(e\alpha_i)P_i.}
\tag{12}
$$

The effective part of the class shift satisfies

$$
\boxed{h^2\bigl(e(C+E)\bigr)\le12(1058+M).}
\tag{13}
$$

Thus the conductor contributes a bounded weighted remainder, even if some of its components are themselves normalized plane primes. Such components may be retained in the class shift; they do not create another unbounded negative-plane coefficient.

For a fixed $Z$ with finitely generated Cox ring, (9), (13), and the [fixed-target Cox theorem](fixed-target-cox-rigid-boundary-bound.md) bound all coefficients in (11) and the degree of $\Gamma_+$. More generally, the same conclusion follows from finite generation of the finitely many shifted section modules over the canonical plane-section polynomial ring. The conductor estimate supplies the weighted degree needed for these statements, rather than only a bound on its reduced support.

## Plane-supported conductor subcase

There is a direct consequence requiring no finite-generation assumption. Suppose both $C$ and $\Gamma_-$ are supported on the $P_i$ and that (10) holds.

If $A>4$, then

$$
e\Gamma_++e(A-4)h\sim eC+e\Gamma_-.
\tag{14}
$$

The right side is a nonnegative integral plane sum, whose section space has dimension one by (9). The left side has at least two sections: multiply sections of the positive free divisor $e(A-4)h$ by the canonical section of $e\Gamma_+$. This contradiction rules out $A>4$ in this subcase.

If $A=4$, rigidity makes the effective divisors in (10) equal:

$$
\Gamma_+=C+\Gamma_-.
$$

Disjoint support then forces $\Gamma_-=0$. Hence

$$
\boxed{A=4\quad\Longrightarrow\quad
\Gamma_-=0,\quad\Gamma_+=C,\quad h^2\Gamma_+\le18.}
\tag{15}
$$

If, in addition, every coefficient of $\Gamma_+$ is strictly less than one, (15) forces $C=0$, since the conductor coefficients are integers. As $T$ is a hypersurface and hence $S_2$, absence of divisorial nonnormality makes it normal. Thus a genuinely nonnormal target with $A\ge4$ and such a positive-coefficient bound must have a nonplane component in $C+\Gamma_-$.

## What the conductor bound does not supply

The budget (4) does not imply finite generation of the shifted modules or of the Cox ring of $Z$. In particular, it does not make the conductor pair klt or imply that its normalization is of Fano type.

The adjunction limitation is visible even on the smooth Cartier locus of a conductor component $P$. Writing $C=cP+C'$ there gives

$$
K_P+(c-1)P|_P+C'|_P=(A-4)h|_P.
\tag{16}
$$

At conductor coefficient $c=1$, the normal-bundle term disappears. Thus a bound on the conductor coefficient and degree gives no negative normal direction from this formula alone. The rigorous remaining input for the general nonnormal branch is a finite-generation or contraction statement for the shifted modules in (12), or another argument controlling their sections. This note bounds the conductor and establishes the normalized plane rigidity; it does not close that general branch.

## Anticanonical degree consequence

Equation (6) also gives a smaller bound for the anticanonical term than estimating the conductor and hyperplane terms separately:

$$
\boxed{-K_Zh^2=4A+2-2g(\widetilde D)
\le4A+2\le98.}
\tag{17}
$$

No positivity of $-K_Zh^2$ is asserted. Taking hyperplane degree in the signed relation (10) nevertheless yields

$$
\boxed{h^2\Gamma_+\le98+h^2\Gamma_-.}
\tag{18}
$$

Thus a bound for the total negative mass on the normalization would bound the total positive mass with the fixed additive constant $98$. The unbounded plane coefficients of $\Gamma_-$ remain the issue isolated above.
