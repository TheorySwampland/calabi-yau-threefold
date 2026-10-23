# Null curve and nonplane charge bound

Date: 2026-10-23. Status: new deduction, pending separate review. The residual contact argument descends to the cDV ample model when the upstairs Serre curves contain arbitrary null components. Finite birational descent improves, rather than enlarges, the contact budget. The only numerical loss is the factor two in the multiplicity of a cDV local ring.

## Setting

Use the setting and notation of [null Serre curve numerical descent](null-serre-curve-numerical-descent.md). Thus $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is a free birational minimum movable-volume selector, and

$$
f:X\longrightarrow Z,
\qquad H=f^*A,
\qquad d=H^3,
\qquad c_2(X)H\ge2d
\tag{1}
$$

is its crepant ample model, with $Z$ normal Gorenstein cDV and all fibers of dimension at most one. Fix an actual genuine rank-six relation with three-dimensional coordinate image. Assume that every positive-$H$-degree base curve is generically lci and that its two canonical full-evaluation defects vanish generically, namely $\gamma=0$. The null base curves may be non-lci, nonreduced, and arbitrarily complicated. Write

$$
a=Hc_2(E),\quad b=Hc_2(F),\quad
t_E=c_3(E),\quad t_F=c_3(F),\quad N=t_E+t_F.
\tag{2}
$$

Let $s$ be the common $H$-degree of the one-dimensional canonical cokernel cycles. The positive-degree generic-lci hypothesis identifies $s$ with the positive-degree coordinate-base cycle. The accepted numerical descent gives, for nonnegative integers $j,\delta,B$,

$$
a+b=d-s,
\qquad
d-N+3s+4j+4\delta+6B=48.
\tag{3}
$$

Let $I_Z$ be the ideal of the six descended coordinate sections on $Z$. On a smooth resolution of its normalized blow-up, write

$$
\pi:Y\longrightarrow Z,
\qquad I_Z\mathcal O_Y=\mathcal O_Y(-D),
\qquad L=\pi^*A-D,
\qquad g:Y\longrightarrow T\subset Q^4.
\tag{4}
$$

The moving cube is $V=L^3$. For each prime component $F_i$ of $D$, put $q_i=\operatorname{ord}_{F_i}(I_Z)$. Define its coordinate charge to be $q_iL^2F_i$. Divisors with image of dimension at most one under $g$ have charge zero.

**Theorem.** The nonplane coordinate charge on the ample model satisfies

$$
\boxed{\mu_{\mathrm{np}}
=\sum_{g(F_i)\text{ a nonplane surface}}q_iL^2F_i
\le182\,294.}
\tag{5}
$$

Together with $V\le48$, this bounds the reduced union of all exceptional surface images and all planes on $T$ by degree $209942$. Consequently the nonuniruled-target uniform Hodge bound extends to this setting with arbitrary null non-lci base curves. The proof does not bound the original volume $d$ or the point-centered plane coefficients.

## Residual contact after Stein descent

Choose general compatible planes of the two rulings. The general canonical Serre curve $C_E\subset X$ has one integral moving component and possible null components. Its Stein descent is an integral curve $\overline C_E$, finite birational over its integral image $\Omega_E\subset Z$. Let

$$
\nu_E:\overline C_E\longrightarrow\Omega_E,
\qquad
c_E=\ell\bigl(\nu_{E*}\mathcal O_{\overline C_E}/\mathcal O_{\Omega_E}\bigr)\ge0.
\tag{6}
$$

The numerical descent preserves the degree and arithmetic genus of the full Serre curve:

$$
\deg A|_{\Omega_E}=a,
\qquad
2p_a(\overline C_E)-2=a+t_E,
\qquad
p_a(\Omega_E)=p_a(\overline C_E)+c_E.
\tag{7}
$$

The coordinate pair $p_{12},p_{13}$ cuts a complete-intersection curve $W\subset Z$ containing $\Omega_E$ with generic multiplicity one. These two sections form a regular sequence: otherwise they have a common divisor, forbidden by the minimum-selector divisor-section exclusion. Since $Z$ is Gorenstein and $K_Z\simeq\mathcal O_Z$, adjunction gives $\omega_W\simeq\mathcal O_W(2A)$.

Let $R_E$ be the residual curve to $\Omega_E$ in $W$. It is Cohen–Macaulay, has no component in common with $\Omega_E$, and contains $\Omega_F$. Gorenstein residual duality gives

$$
\omega_{\Omega_E}\simeq
I_{\Omega_E\cap R_E,\Omega_E}(2A),
\qquad
I_{\Omega_E}I_{R_E}\subset I_W\subset I_Z.
\tag{8}
$$

The curve $\Omega_E$ is Cohen–Macaulay because it is integral and one-dimensional. Taking Euler characteristics in (8), then using (7), gives the exact length

$$
\ell(\Omega_E\cap R_E)=2a-2p_a(\Omega_E)+2
=a-t_E-2c_E.
\tag{9}
$$

Away from the coordinate base, the residual intersection consists of $V/2$ transverse ordinary intersections of $\Omega_E$ and $\Omega_F$, after the compatible pair is chosen generally. These lie in the open set where all source and target maps used in the construction are smooth and unramified. Let $z_{E,p}$ be the remaining local length at a base point $p\in Z$, and put $z_E=\sum_pz_{E,p}$. Thus

$$
z_E=a-t_E-V/2-2c_E\ge0,
\qquad
z_F=b-t_F-V/2-2c_F\ge0.
\tag{10}
$$

Combining (3) and (10) gives a strengthened residual budget:

$$
\boxed{V+z_E+z_F+2c_E+2c_F+4s+4j+4\delta+6B=48.}
\tag{11}
$$

The six coordinates are independent, so the threefold $T\subset Q^4$ is nondegenerate and $V\ge4$. Therefore

$$
\boxed{z_E+z_F\le44-4s.}
\tag{12}
$$

The conductor terms in (11) are nonnegative. In particular, null components upstairs cannot consume an unrecorded amount of residual contact downstairs.

## Curve center

No curve component of the base of $I_Z$ lies in $\operatorname{Sing}Z$. Indeed, over the generic point of a singular curve, the resolution $f:X\to Z$ has a divisorial exceptional component. If all six sections vanished on that curve, their pullbacks would vanish along this divisor, contrary to the absence of a divisorial coordinate base on $X$.

Consequently there is a finite subset $S$ of the base curves in $Z$ outside which $f$ is an isomorphism, the base is lci, and both spinor hulls are locally free. Enlarge $S$ to include the images of all singular points of $E,F$. For every curve-centered exceptional divisor $F_i$, the fiber $F_i\cap\pi^{-1}(p)$ over a fixed $p\in S$ has dimension at most one. Its coordinate image also has dimension at most one. A general plane of either ruling avoids finitely many such images; both choices can be made compatible.

The strict moving curves therefore meet the curve-centered part $D_C$ only above $Z\setminus S$. At those points the smooth local canonical-section calculation applies. Under (8), the Serre section is multiplication by $p_{23}$ up to a unit, and its zero-dimensional reflexive defect is zero. The divided coordinate $p_{23}/D$ is a unit above the base, because the common line of the compatible planes avoids every exceptional image. Hence the local intersection order of $D_C$ with the strict $E$-curve equals its local residual length $z_{E,p}$; the same holds for $F$.

The second Chern classes of the two pulled-back spinors sum to $L^2$. It follows that

$$
\boxed{b_C=L^2D_C\le z_E+z_F\le44-4s.}
\tag{13}
$$

This uses only the smooth open part of the curve centers. It makes no assertion that the null components upstairs are lci or that their spinor hulls are free.

## Point center

Let $F$ be a point-centered Rees prime of $I_Z$ with nonplane surface image, centered at $p$. Set

$$
q_F=v_F(I_Z),\qquad \beta_F=v_F(\mathfrak m_{Z,p}),
\qquad h_p=\min\{z_{E,p},z_{F,p}\}.
\tag{14}
$$

The [two-ruling incidence and horizontal-zero argument](linked-curve-nonplane-valuation-bound.md#horizontal-zero-curve) takes place on the smooth graph resolution. It therefore works over the singular base $Z$ as well: both strict moving curves meet a prescribed dense good open subset of $F$ transversely. At that open set one may prescribe a function $\tau\in\mathfrak m_{Z,p}$ of valuation $\beta_F$, with $\tau=t^{\beta_F}u$ and $u$ a unit.

Since $\Omega_E\cap R_E$ has local length $z_{E,p}$ at this base point,

$$
\mathfrak m_{Z,p}^{z_{E,p}}\subset I_{\Omega_E,p}+I_{R_E,p}.
\tag{15}
$$

Write $\tau^{z_{E,p}}=c+r$ with the two terms in these two ideals. If the valuation of the second ideal exceeded $z_{E,p}\beta_F$, then $c/t^{z_{E,p}\beta_F}$ would be a unit at the selected point of the strict $E$-curve, contradicting its vanishing there. Interchanging the two ideals uses the strict $F$-curve, which is contained in the residual $R_E$. The product containment in (8) now gives

$$
q_F\le v_F(I_{\Omega_E,p})+v_F(I_{R_E,p})
\le2z_{E,p}\beta_F.
\tag{16}
$$

The other chirality gives

$$
\boxed{h_p\ge1,\qquad q_F/\beta_F\le2h_p.}
\tag{17}
$$

The positivity follows because both strict moving curves pass through $p$ and each lies in the other's residual. There are finitely many Rees primes, so one compatible pair satisfies all these open conditions simultaneously. For the set of point centers with a nonplane Rees image, (12) gives

$$
H_*:=\sum_ph_p\le(z_E+z_F)/2\le22-2s.
\tag{18}
$$

At each such point replace $I_{Z,p}$ by the primary ideal

$$
I_p^+=I_{Z,p}+\mathfrak m_{Z,p}^{2h_p+1}.
\tag{19}
$$

The strict inequality in (17) means that every added generator vanishes on $F$ after division by a coordinate of order $q_F$. Its two-dimensional generator image survives on the normalized blow-up of $I_p^+$, with the same normalized valuation, image degree, covering degree, and charge. This is the strict-truncation argument, which uses normal blow-ups and does not require the base local ring to be regular.

The primary Hilbert–Samuel multiplicity equals the sum of these Rees charges, including all Rees primes of the truncated ideal. This remains valid for the excellent Cohen–Macaulay local domain $R=\mathcal O_{Z,p}$. Indeed, choose a parameter reduction $J=(f_1,f_2,f_3)$ of a primary ideal $K$. After completion, the finite extension $\mathbf C[[f_1,f_2,f_3]]\subset\widehat R$ is free of rank $\ell(R/J)=e(K,R)$. The normalized blow-up of $J$, which is also the normalized blow-up of $K$, is finite over the blow-up of the parameter-ring maximal ideal. The DVR degree formula above its exceptional $\mathbf P^2$ gives the free rank as the sum of $v_F(K)$ times the residue-field degrees. Each residue-field degree is the self-intersection degree of the tautological line bundle on $F$. Computing that same degree with the original $K$-generators identifies it with the generator-image covering degree times the image degree. This proves the required charge formula without regularity of $R$. Monotonicity and the power formula give

$$
\mu_{P,\mathrm{np}}(p)
\le e(I_p^+,\mathcal O_{Z,p})
\le (2h_p+1)^3e(\mathfrak m_{Z,p},\mathcal O_{Z,p})
\le2(2h_p+1)^3.
\tag{20}
$$

For the last inequality, a smooth point has multiplicity one; a singular cDV point is a hypersurface of multiplicity two, since a general hyperplane section is Du Val. Thus no uniform bound on the cDV type is needed. The basic multiplicity and reduction framework is given in [Swanson–Huneke, Chapter 11](https://www.math.purdue.edu/~iswanso/book/SwansonHuneke.pdf).

The function $(2h+1)^3$ is superadditive on positive integers. Summing (20) and using (18) yields

$$
\boxed{\mu_{P,\mathrm{np}}
\le2(2H_*+1)^3
\le2(45-4s)^3
\le182\,250.}
\tag{21}
$$

If no such point occurs, the charge is zero. Combining (13) and (21) proves (5).

## Bounded branch support

Write $T\in|\mathcal O_{Q^4}(m)|$. The moving-cube theorem and independence of the coordinates give $2\le m\le24$, $\deg T=2m\le48$, and $[\mathbf C(X):\mathbf C(T)]\le12$. The [minimum-selector plane count](minimum-selector-nonuniruled-branch-support.md#plane-count) applies without a generic-lci hypothesis: it uses only divisor-section exclusion and the finite normalized graph. Hence $T$ contains at most $2m^3\le27648$ planes.

Each nonplane exceptional surface has degree at most its positive integral coordinate charge. The reduced union $B_T$ of those surfaces and all planes on $T$ therefore satisfies

$$
\boxed{\deg B_T\le182294+27648=209942.}
\tag{22}
$$

This captures every surface image of a divisor exceptional over $X$. Such a divisor is also exceptional over $Z$; if it has a surface image under the coordinate map, it is the strict transform of a Rees prime of the normalized graph over $Z$. Divisors introduced after that graph have image of dimension at most one and contribute no surface.

If $T$ is nonuniruled, the pluricanonical pullback argument in [the branch-support theorem](minimum-selector-nonuniruled-branch-support.md#pluricanonical-pullback-and-branch-containment) puts every divisorial branch component over $T_{\mathrm{sm}}$ in $B_T$. Purity then makes the degree-at-most-twelve normalization cover finite étale over $T_{\mathrm{sm}}\setminus B_T$. Apply the [bounded tame-cover compactification](bounded-tame-cover-compactification.md) to the bounded pairs $(T,B_T\cup\operatorname{Sing}T)$, and then the [birational low-degree Hodge injection](birational-calabi-yau-low-degree-hodge-injection.md).

This proves a uniform bound for $h^{1,1}(X)+h^{2,1}(X)$ in the nonuniruled-target branch under the stated positive-degree generic-lci and $\gamma=0$ hypotheses. Arbitrary null non-lci coordinate-base curves are included. The theorem is conditional on those hypotheses for the chosen relation; their production from a special good-pencil relation is addressed separately in the numerical-descent note.

The companion [Gorenstein Rees discrepancy theorem](gorenstein-rees-discrepancy-bound.md) extends the local inequality to the ample model: $A_Z(F)\le2q_F$ at curve centers and $A_Z(F)\le3q_F$ at point centers. Crepancy identifies $A_Z(F)$ with $A_X(F)$. Applying the sharper separate bounds (13) and (21) gives canonical charge at most $546838$ away from point-centered plane images. The existing normal-canonical-target closure therefore transfers to the present source hypotheses as well, with the same explicit target-family input retained in that companion note. Uniruled nonnormal and uniruled normal non-klt targets remain outside that target closure.
