# Negative tangent vanishing on the even-scroll cover

Date: 2026-10-23. Status: new application of the full-cone cotangent HN theorem to the actual even-scroll cover, pending separate mathematical review. Every prime Weil divisor on its small ample model inherits a growing degree floor from the original minimum selector. Together with the bounded carried Chern pairing, this kills every negative cone tangent weight throughout the established range $V\ge730$. The cover polarization need not be an actual minimum. No nonzero tangent direction is produced, so the vanishing is not yet a volume or Hodge bound.

## Result

Retain the actual construction and hypotheses of [even-scroll-cover-reduction.md](even-scroll-cover-reduction.md). Thus $X$ has an actual minimum selector $H$ with volume $V\ge730$, and a normal degree-eight exceptional divisor has an actual Picard-group square root. The resulting smooth strict Calabi–Yau cover has a small ample-model morphism

$$
f^{\dagger}:X^{\dagger}\longrightarrow T,
\qquad H^{\dagger}=(f^{\dagger})^*A^{\dagger},
\qquad \tau:T\longrightarrow Y,
\qquad A^{\dagger}=\tau^*A,
\tag{1}
$$

where $\tau$ is finite of degree two. Write

$$
W=(A^{\dagger})^3=2V,\qquad
c^{\dagger}=c_2(X^{\dagger})H^{\dagger}\le36,\qquad
r=h^0(X,H).
\tag{2}
$$

Then every prime Weil divisor $Q\subset T$ satisfies

$$
\boxed{(A^{\dagger})^2Q\ge\delta:=r-3.}
\tag{3}
$$

Let $R^{\dagger}=\bigoplus_{n\ge0}H^0(T,nA^{\dagger})$ be the full section ring. One has

$$
\boxed{
\operatorname{Ext}^1_T\bigl(\Omega_T^1,
\mathcal O_T(-mA^{\dagger})\bigr)
=T^1_{R^{\dagger}}(-m)=0
\quad\text{for every }m\ge1.
}
\tag{4}
$$

The statement uses the original source's minimum property only to obtain (3). It neither chooses a new polarization on the cover nor asserts preservation of the Chern bound under such a choice.

## The prime-degree floor survives the finite cover

For a prime Weil divisor $Q\subset T$, let $P=\tau(Q)\subset Y$. Finite maps preserve dimension, so $P$ is a prime Weil divisor. Write $d_Q\in\{1,2\}$ for the degree of $Q\to P$, and let $P_X$ be the strict transform of $P$ on $X$. It is a nonexceptional prime divisor for the original ample-model morphism $f:X\to Y$.

Projection formula, valid for these divisor cycles without assuming they are Cartier, gives

$$
(A^{\dagger})^2Q
=d_QA^2P
=d_QH^2P_X.
\tag{5}
$$

The [minimum-selector positive-prime theorem](minimum-selector-positive-prime-degree.md) gives $H^2P_X\ge r-3$. Since $d_Q\ge1$, equation (5) proves (3). In particular the bound applies to every prime on the singular ample model, including primes with no moving linear system and primes that are not Cartier. It is not only a bound for the moving divisors on $X^{\dagger}$.

The same calculation gives $(H^{\dagger})^2F\ge r-3$ for every prime divisor $F\subset X^{\dagger}$, because $f^{\dagger}$ is small and hence contracts no divisor.

## The numerical margin already covers weight one

The cover identities give

$$
c^{\dagger}=c-2V+12\epsilon,\qquad
0\le c^{\dagger}\le36,\qquad \epsilon\in\{0,1\},
\qquad r=\frac{2V+c}{12}.
\tag{6}
$$

Consequently

$$
\delta=r-3
=\frac V3+\frac{c^{\dagger}}{12}-\epsilon-3
\ge\frac V3-4.
\tag{7}
$$

The original ceiling $c\le2V+24$ also gives $\delta\le V/3-1<W/6$. In particular $\delta>0$, and

$$
\begin{aligned}
\delta-\frac{\delta^2}{W}
&\ge\frac56\delta\\
&\ge\frac{5V}{18}-\frac{10}{3}\\
&\ge\frac{1795}{9}>36\ge c^{\dagger}.
\end{aligned}
\tag{8}
$$

Here the last numerical bound uses $V\ge730$. Thus the strict HN inequality holds already for $m=1$; its left margin only increases when $m$ increases. The separate [birational-polarization theorem](even-cover-birational-polarization.md) strengthens $\epsilon\in\{0,1\}$ to $\epsilon=1$, but that strengthening is not needed for (8).

## Application to the full cone

The target $T$ has isolated terminal Gorenstein singularities. Indeed, $f^{\dagger}$ is small and crepant with smooth source. Any exceptional discrepancy-zero divisorial valuation over $T$ would have to occur as a divisor on that smooth source; smallness excludes it. Gorenstein terminal threefold singularities are isolated cDV hypersurfaces, so $T$ satisfies the local complete intersection hypothesis. This is the same discrepancy argument used in [minimum-selector-cdv-ample-model.md](minimum-selector-cdv-ample-model.md), here with no divisorial exceptional locus at all.

The [full-cone HN theorem](cdv-full-cone-negative-tangent-vanishing.md) applies to $f^{\dagger}$, $A^{\dagger}$, the bound (3), and the actual smooth-source Chern pairing $c^{\dagger}$. For each $m\ge1$, equation (8) implies

$$
c^{\dagger}
<m\delta-\frac{\delta^2}{W}.
\tag{9}
$$

The theorem therefore gives the Ext vanishing in (4). Since $X^{\dagger}$ is strict and $T$ has rational singularities, the full section ring lies in the strict Calabi–Yau scope of the [cotangent-complex cone bridge](semismall-cone-tangent-source-injection.md). That comparison identifies the displayed Ext group with $T^1_{R^{\dagger}}(-m)$ and proves the full-cone assertion.

No condition on the base scheme of $|H^{\dagger}|$, its first-map degree, or the genera of exceptional divisors is needed. In particular the argument does not wait for descent to an actual minimum on $X^{\dagger}$.

## Remaining implication

This eliminates the proposed need to transport the bounded Chern pairing to a new minimum merely to apply the negative tangent criterion. The inherited prime-degree floor is sufficient on the carried small model itself.

The vanishing does not imply that this model cannot exist. A contradiction would require a separate construction or existence theorem forcing a nonzero negative tangent class for these actual even-scroll covers. An infinitesimal deformation of a slice, a local quotient singularity, or the fixed curve alone does not automatically provide such a class in the full cone. No such existence statement, uniform volume bound or absolute Hodge bound is asserted here.

The subsequent [conductor-algebra calculation](even-cover-conductor-algebra.md) constructs a nonzero weight $-2$ deformation of the actual intermediate quadratic ring $A[z]$, but proves that its total family cannot admit simultaneous normalization with central fibre the full cover ring, even after ramification. It therefore supplies no missing negative tangent for this theorem. The separate [anti-divisor fibration constraint](even-cover-anti-divisor-surface-fibration.md) and [negative-prime degree bound](small-polarization-negative-prime-degree-bound.md) provide geometric restrictions compatible with the vanishing. After the Type III source correction, the latter excludes all negative-Chern primes on the carried model for $V>8751$ only if its endpoint condition covers every such prime; otherwise it excludes just the covered class. The present negative-tangent vanishing does not use that additional Chern conclusion. Neither result supplies an unrestricted minimum or a Hodge bound.

