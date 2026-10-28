# Zero-irregularity cubic branch centres

Date: 2026-10-28. Status: new bounded source sector and a local point-centre obstruction, with complete derivations below, pending separate mathematical review. This continues the unit at commit d178348. The principal boundedness proof stays in the projective category and does not use Albanese geometry. An analytic flop construction explains the corresponding source modification but is not a prerequisite for the bound.

## Result

Let $X$ be a strict smooth projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ be a non-Galois degree-three subfield with a rationally connected smooth projective model. Let $L/K$ be its $S_3$ normal closure. The normalization

$$
q:Z=\operatorname{Norm}_{L}(X)\longrightarrow X
$$

is a normal Gorenstein double cover. Write its trace algebra and branch section as

$$
q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad
b\in H^0(X,N^2),
\qquad B=\operatorname{div}(b).
\tag{1}
$$

The branch divisor $B$ is reduced.

Assume the following global ordinary-curve hypothesis. There are pairwise disjoint smooth connected curves $C_i\subset X$ such that $B$ is smooth away from their union. For their simultaneous blowup

$$
\pi:W=\operatorname{Bl}_{\coprod_i C_i}X\longrightarrow X,
\qquad E_i=\pi^{-1}(C_i),
$$

one has

$$
\pi^*B=B_1+\sum_i m_iE_i,\qquad m_i\ge2,
\tag{2}
$$

where $B_1$ is smooth, meets each $E_i$ transversely, and $B_1\cap E_i\to C_i$ is finite étale of degree $m_i$. Thus the hypothesis excludes unrecorded tangent collisions and residual point singularities.

**Theorem.** Suppose every $C_i$ with $m_i\ge3$ is rational. The curves with $m_i=2$ may have arbitrary genus. Then:

* Every $m_i$ is even.
* If $Z_1$ is the normalization of $W$ in $L$, then $Z_1$ is smooth projective and

$$
\boxed{R(Z,\omega_Z)=R(Z_1,K_{Z_1})=R(L).}
\tag{3}
$$

* The sources $X$ are uniformly birationally and Hodge bounded, and their normal-closure canonical volumes are uniformly bounded.
* In the general-type branch, the geometric genus of $L$ and the sign multiplicity $p_g(L^{A_3})$ are uniformly bounded.

There is no bound on the multiplicities, the number of centres, the genus of a multiplicity-two centre, or the degree of $B$. No hypothesis on $q(L)$ is imposed; in particular the theorem reaches the previously uncontrolled $q(L)=0$ sector.

For $m_i\ge4$, the original normalization is not klt along the associated valuation, since $A_X(\operatorname{ord}_{E_i})=2$ and $2-m_i/2\le0$. The new conclusion therefore does not follow merely by applying the canonical-normalization theorem to the original $Z$. The new mechanism is **global pluricanonical extension despite local noncanonical singularities**.

## Rational-centre geometry

Fix an index with $C=C_i\simeq\mathbf P^1$ and $m=m_i\ge3$. The finite étale cover $B_1\cap E\to\mathbf P^1$ splits as $m$ disjoint sections of the ruled surface $E=\mathbf P(N_{C/X})$. Three disjoint sections trivialize a projective-line bundle by assigning them the values $0,1,\infty$. Thus

$$
E\simeq\mathbf P^1\times\mathbf P^1.
$$

Every additional section is constant in this trivialization: it avoids the first three sections, whereas a nonconstant map $\mathbf P^1\to\mathbf P^1$ is surjective.

Adjunction on the Calabi–Yau source gives $\det N_{C/X}\simeq K_C\simeq\mathcal O_{\mathbf P^1}(-2)$. The splitting theorem for vector bundles on $\mathbf P^1$ and the triviality of its projectivization consequently give

$$
\boxed{N_{C/X}\simeq\mathcal O(-1)\oplus\mathcal O(-1).}
\tag{4}
$$

Write the first factor of $E$ for the original centre $C$. Then

$$
\mathcal O_E(E)=\mathcal O(-1,-1),
\qquad
\mathcal O_E(B_1)=\mathcal O(0,m).
$$

Restricting $B_1=\pi^*B-mE$ to $E$ yields

$$
\mathcal O(0,m)=\mathcal O(B\cdot C+m,m),
\qquad
B\cdot C=-m.
\tag{5}
$$

Since $B\sim2N$, the integer $m$ is even. Write $m=2r$. Equation (5) becomes

$$
\boxed{N|_C\simeq\mathcal O_{\mathbf P^1}(-r).}
\tag{6}
$$

In particular, an odd ordinary multiplicity at least three along a rational centre is incompatible with the stated global étale-direction hypothesis. Multiplicity-two centres are already even and do not require (4)–(6).

## The forced jet vanishing

Let $a\ge0$ be an integer and let $s\in H^0(X,N^a)$. At a rational centre as above, the degree-$j$ normal jet belongs to

$$
H^0\!\left(C,N^a|_C\otimes
\operatorname{Sym}^j N_{C/X}^{\vee}\right)
=
H^0\!\left(\mathbf P^1,\mathcal O(j-ar)^{\oplus(j+1)}\right).
$$

This space vanishes for $j<ar$. Taking the first nonzero normal jet gives the uniform order inequality

$$
\boxed{\operatorname{ord}_C(s)\ge ar
\qquad\text{for every }s\in H^0(X,N^a).}
\tag{7}
$$

This uses all global sections, not merely the two sections defining the standard canonical subsystem. It is the additional global information that makes the singularity correction absorbable.

## Full pluricanonical extension

All multiplicities in (2) are even, say $m_i=2r_i$. Normalizing the double cover after the blowup divides the square-root coordinate by the $r_i$th power of a local exceptional equation. The resulting cover $q_1:Z_1\to W$ has line bundle

$$
N_1=\pi^*N-\sum_i r_iE_i
$$

and branch divisor exactly $B_1$. Since $B_1$ is smooth, $Z_1$ is smooth. It is finite over projective $W$, hence projective. There is a proper birational morphism $Z_1\to Z$.

Because $K_X=0$ and $Z$ is a Gorenstein double-cover hypersurface,

$$
\omega_Z\simeq q^*N,
\qquad
q_*\omega_Z^k\simeq N^k\oplus N^{k-1}
\quad(k\ge1).
\tag{8}
$$

Fix the source volume form $\Omega_X$. Locally write the cover as $y^2=b$. A global $k$-pluricanonical section of $Z$ has the form

$$
\left(a_k+c_{k-1}y\right)
\left(\frac{\Omega_X}{y}\right)^k,
\qquad
a_k\in H^0(X,N^k),\quad
c_{k-1}\in H^0(X,N^{k-1}).
\tag{9}
$$

The expression $\Omega_X/y$ is a local dualizing generator; its apparent denominator is the usual double-cover residue expression, not a pole on the smooth branch locus.

Near a rational centre, use an exceptional parameter $\rho$ on $W$. The blowup of a smooth curve has

$$
\pi^*\Omega_X=\rho\,\Omega_W
$$

up to a unit, while $y=\rho^r y_1$ on the normalized cover. Hence

$$
\left(\frac{\Omega_X}{y}\right)^k
=
\rho^{k(1-r)}
\left(\frac{\Omega_W}{y_1}\right)^k.
\tag{10}
$$

Equation (7) gives

$$
\operatorname{ord}_E(a_k)\ge kr,
\qquad
\operatorname{ord}_E(c_{k-1}y)
\ge (k-1)r+r=kr.
$$

Each term in (9) therefore has order at least

$$
kr+k(1-r)=k\ge0
\tag{11}
$$

along the exceptional cover divisor. Both eigensummands extend, for every pluricanonical degree.

At a multiplicity-two centre, $r=1$, so the correction factor in (10) is one. Extension there needs no jet vanishing and no assumption on the centre's genus. Away from the exceptional divisor the map is an isomorphism. Thus every global section of $\omega_Z^k$ extends to $Z_1$.

Conversely, a pluricanonical form on $Z_1$ is regular on the smooth locus of $Z$ outside a codimension-two subset. It extends as a section of the invertible dualizing power $\omega_Z^k$ by normality. This proves, compatibly with multiplication,

$$
H^0(Z,\omega_Z^k)=H^0(Z_1,kK_{Z_1})
\qquad(k\ge1),
$$

and hence (3).

The argument does not claim that arbitrary **local** dualizing forms extend across the original noncanonical singularities. It proves that the global coefficient spaces in (8) vanish sufficiently along the negative rational curves.

## Parity and the projective quotient

Let $H=\operatorname{Gal}(L/F)=\langle\sigma\rangle$. In the local expression (9), $\sigma(y)=-y$ and $\Omega_X$ is invariant. Therefore the natural deck characters are

$$
\begin{array}{c|c|c}
k& H^0(Z,\omega_Z^k)^H&
H^0(Z,\omega_Z^k)^{\operatorname{sgn}_H}\\ \hline
k\text{ even}&H^0(X,N^k)&H^0(X,N^{k-1})\\
k\text{ odd}&H^0(X,N^{k-1})&H^0(X,N^k).
\end{array}
\tag{12}
$$

In particular the even invariant Veronese has the exact graded identification

$$
\boxed{
\bigoplus_{\ell\ge0}H^0(L,2\ell K_L)^H
=
\bigoplus_{\ell\ge0}H^0(X,N^{2\ell})
=
R(X,B).
}
\tag{13}
$$

The equality is one of rings with the indicated degree rescaling. Using an even Veronese is essential to retain the natural character in (12).

Assume now $\kappa(L)=3$. Its projective canonical model $Y_{\mathrm{can}}$ has a regular $S_3$ action. Equation (13) identifies its $H$ quotient with

$$
T=Y_{\mathrm{can}}/H
=\operatorname{Proj}R(X,B).
\tag{14}
$$

The divisor $B$ is big because this quotient has dimension three. Choose a sufficiently small positive rational $\epsilon$ such that $(X,\epsilon B)$ is klt. Its adjoint is $K_X+\epsilon B=\epsilon B$. The supplied ordinary minimal-model theorem and log abundance produce the same ample model as (14), since positive rational rescaling changes only Veronese grading. Thus $X\dashrightarrow T$ is a **nonextracting projective birational contraction**, despite the original half-branch pair being non-klt.

Every prime of $T$ is represented on $X$. The source volume form consequently has zero canonical divisor on $T$, and all valuations have nonnegative canonical discrepancies by pullback to a common resolution. Therefore

$$
\boxed{K_T=0\text{ is Cartier},\qquad T\text{ is canonical}.}
\tag{15}
$$

This is the projective globalization step. It does not require a projective simultaneous flop of the original curves. The supplied inputs are the 2026-09-24 [ordinary minimal-model corollary](../input/openai/generalized-lc-minimal-models/sections/01-introduction.tex) and [log abundance theorem](../input/openai/log-abundance/sections/introduction.tex), at source commit 1581d4cbdd69a0faf34b2089614fe2a814316a6a. The general invariant-ring criterion is also recorded in [nonklt-field-change.md](nonklt-field-change.md) and [nonklt-adjoint-contraction.md](nonklt-adjoint-contraction.md).

## Uniform boundedness on the projective target

Set $Q=Y_{\mathrm{can}}/S_3$. It is projective and has the rationally connected field $K$. The quotient map

$$
p:T\longrightarrow Q
$$

is finite of degree three. Its canonical norm boundary is effective, has positive coefficients $1/3$ or $2/3$, and satisfies

$$
K_Q+\Gamma\sim_{\mathbf Q}0,\qquad
A_{Q,\Gamma}(v)\ge\frac13.
\tag{16}
$$

These are the norm identities for a finite cover whose source has Cartier $K=0$ and canonical singularities. In the general-type case $\Gamma\ne0$: otherwise the full normal closure is unramified in codimension one, and its canonical divisor is torsion, a contradiction.

[Chen–Di Cerbo–Han–Jiang–Svaldi, Theorem 1.6](https://arxiv.org/pdf/1804.09127) gives log boundedness modulo flops of these rationally connected pairs. On a bounded small model $Q'$ choose a very ample Cartier $A$ with uniformly bounded $A^3$, and normalize $Q'$ in $F$. Every prime of that normalization is still represented on $X$. The section-ring transfer then produces an integral big movable divisor $D$ on $X$ with

$$
\operatorname{vol}_X(D)=3A^3.
\tag{17}
$$

The established movable-volume theorem supplies the source Hodge bound.

The same bounded pair support controls the closure volume. If $B_2,B_3$ are the full-inertia-two and full-inertia-three target divisors, then

$$
\Gamma=\frac13B_2+\frac23B_3,\qquad
\Theta=\frac12B_2+\frac23B_3,\qquad
K_{Y_{\mathrm{can}}}\sim_{\mathbf Q}\pi^*(\Theta-\Gamma)
=\pi^*\frac{B_2}{6}.
\tag{18}
$$

The reduced support is bounded on $Q'$. A uniform Cartier hypersurface containing it bounds the reflexive canonical section spaces after normalization, exactly as in [the canonical-volume argument](cubic-residual-bound.md#bounding-the-normal-closure-volume-itself). Thus $\operatorname{vol}(L)$ is uniformly bounded, and a uniform birational pluricanonical multiple also bounds $p_g(L)$ and $p_g(L^{A_3})$ in the general-type branch.

If $\kappa(L)\le2$, the [non-general-type normal-closure theorem](non-general-type-normal-closure.md) already gives the source Hodge bound and the canonical volume is zero. This completes the theorem.

## The actual source untwisting and its category

The rational-centre calculation also produces an actual operation preserving $F$, $K$, and $L$. For a centre with $m=2r\ge4$, the exceptional divisor satisfies

$$
E=\mathbf P^1\times\mathbf P^1,\qquad
\mathcal O_E(E)=\mathcal O(-1,-1),\qquad
B_1\cap E=\coprod_{j=1}^{2r}\mathbf P^1\times\{p_j\}.
\tag{19}
$$

Blow up these disjoint $(-1,-1)$ curves and blow the exceptional divisors down along their other ruling. The analytic blowing-down criterion applies: the normal bundle restricts to $\mathcal O_{\mathbf P^1}(-1)$ on each contracted fibre. This is the usual Atiyah flop; the analytic existence statement follows from the blowing-down theorem of [Fujiki, *On the blowing down of analytic spaces*](https://ems.press/content/serial-article-files/41790), with the $\mathbf P^1$ fibre cohomology vanishing. The result is a smooth proper Moishezon threefold $X^+$, isomorphic to $X$ in codimension one. It is not asserted to be projective.

Each component in (19) is contracted to a different point of the new curve. It is a $(-1)$-curve on the smooth branch surface $B_1$, since its normal bundle in that surface is $\mathcal O_E(E)|_{\mathbf P^1}=\mathcal O(-1)$. Consequently the transformed branch $B^+$ is smooth at those points and no longer contains the new curve. The original transverse condition ensures the smooth embedded local image. Away from the changed curves nothing is modified.

Multiplicity-two centres may be left untouched; their half-branch pair is klt and their normal double cover is canonical. Thus the normalization of $X^+$ in the unchanged quadratic field $L/F$ is a canonical proper Moishezon double cover. If there are no multiplicity-two centres, it is smooth.

The finite analytic cover is obtained from the strict-transform line bundle $N^+$ and the relation $(N^+)^2\simeq\mathcal O_{X^+}(B^+)$. Smallness preserves this divisor relation and the square class defining $L/F$. There is no extension or replacement of the chosen fields.

The [proper-Moishezon canonical-ring criterion](nonklt-field-change.md) provides an independent globalization route through a projective modification and the projective canonical model. The principal proof above is stronger for this concrete configuration: (7)–(14) construct the needed projective quotient directly on the original projective $X$, so no algebraization or projectivity assertion for $X^+$ is needed.

## An ordinary point can make the canonical pencil big

The rational-curve mechanism does not automatically extend to point centres. The following local calculation identifies a precise obstruction to using the standard pencil's low-genus pole support at an ordinary point.

Let $p\in X$ be an ordinary branch point of multiplicity $m$, with local equation

$$
b=b_m+\text{higher terms},
\qquad D_m=(b_m=0)\subset\mathbf P^2
$$

a smooth plane curve. Let $\Omega_1,\Omega_2,\Omega_3$ be the conjugate source forms and put $\eta=\Omega_2-\Omega_3$. As an anti-invariant canonical form on a resolution, $\eta$ pushes to a dualizing section on $Z$, so locally

$$
\eta=s\,\frac{\Omega_1}{\sqrt b},
\qquad
u=\left(\frac{\eta}{\Omega_1}\right)^2=\frac{s^2}{b},
\qquad k=\operatorname{ord}_p(s).
\tag{20}
$$

Assume the tangent curve $S_k=(s_k=0)\subset\mathbf P^2$ is smooth and transverse to $D_m$. The hypotheses below have $k\ge1$.

On $\operatorname{Bl}_pX$, write $b=\rho^m\beta$, $s=\rho^k\sigma$, and $\Omega_1=\rho^2\Omega_W$ up to units. If $m=2r$, the normalized root is $\sqrt b=\rho^r v$ and the order of $\eta$ along the exceptional cover surface is $k-r+2$. If $m=2r+1$, its order is $2k-2r+4$, because the cover ramifies along the exceptional divisor. Regularity therefore forces

$$
\boxed{k\ge\lfloor m/2\rfloor-2.}
\tag{21}
$$

Meanwhile

$$
u=\rho^{2k-m}\frac{\sigma^2}{\beta}.
\tag{22}
$$

One can extract a horizontal divisor for this rational pencil on a smooth projective complete graph over $X$ as follows.

* If $2k>m$, set $d=2k-m$. At the generic point of $D_m$, use weights $(1,d)$ on $(\rho,\beta)$. The residue coordinate $z=\beta/\rho^d$ satisfies $\bar u=\sigma_0^2/z$. The generic horizontal curve is birational to $D_m$.
* If $2k=m$, the first exceptional plane carries $u=s_r^2/b_{2r}$. A general member $b_{2r}-\lambda s_r^2=0$ is a smooth plane curve of degree $2r$. Bertini applies away from the base points, and at a transverse base point its derivative is $db_{2r}\ne0$.
* If $2k<m$, set $d=m-2k$ and $\varepsilon=\gcd(2,d)$. Use primitive weights $(2/\varepsilon,d/\varepsilon)$ on $(\rho,\sigma)$ at the generic point of $S_k$. The residue coordinate $z=\sigma^{2/\varepsilon}/\rho^{d/\varepsilon}$ satisfies $\bar u=z^\varepsilon/\beta_0$. For odd $m$ this curve is birational to $S_k$. For $m=2r$ it is the double cover of $S_k$ branched at $D_{2r}\cap S_k$; globally $z$ has line bundle $\mathcal O_{S_k}(r)$.

The resulting geometric genus is

$$
g(R)=
\begin{cases}
k^2+(r-3)k+1,&m=2r,\ k<r,\\
(2r-1)(r-1),&m=2r,\ k\ge r,\\
(k-1)(k-2)/2,&m=2r+1,\ k\le r,\\
r(2r-1),&m=2r+1,\ k\ge r+1.
\end{cases}
\tag{23}
$$

For the first case, Riemann–Hurwitz uses the $2rk$ transverse branch points and $g(S_k)=(k-1)(k-2)/2$. The other cases are the plane-curve genus formula.

The residue curves in (23) are geometrically integral over $\mathbf C(u)$. Any constant-field extension from the Stein factorization would embed in their function fields, so that extension is trivial. Choose a complete graph containing the extracted valuation. On its proper smooth generic surface $F_u$, the curve $R$ is a positive-coefficient component of an effective canonical divisor: the graph is a resolution of smooth $X$ with $K_X=0$, and every extracted divisor has strictly positive discrepancy.

A smooth surface with such a canonical component of genus at least two is of general type. Indeed, contract its $(-1)$-curves. The high-genus component survives. Kodaira dimension zero cannot have a nonzero effective canonical component on the minimal model. In Kodaira dimension one, nefness and $K^2=0$ make $K\cdot R=0$, while Hodge index gives $R^2\le0$; adjunction would then give arithmetic genus at most one. Thus both non-general-type possibilities are excluded.

Equations (21)–(23) consequently prove:

* Every ordinary even non-klt point $m=2r\ge6$ with these nondegenerate tangent jets forces $\kappa(F_u)=2$.
* Every ordinary odd point $m\ge13$ with these jets does the same.
* For $m=7,9,11$, the only local low-genus window in this calculation has $2k<m$ and $k\le3$.

The [complete graph trace theorem](horizontal-surface-production.md) then makes the movable trace of this canonical quotient pencil big. This is an obstruction to obtaining a fibration from **this** pencil's small pole field. It does not preclude another fibration, another source operation, or a different rationally connected subfield. No global existence assertion for a minimum-degree cubic map with the prescribed jets is used.

## A decomposition constraint at an even point

There is also an $S_3$ restriction independent of the transversality assumption on $s_k$. Suppose $m=2r\ge8$. The exceptional double plane

$$
P\longrightarrow\mathbf P^2
$$

has ample canonical bundle $\pi_P^*\mathcal O(r-3)$. Its complete canonical map is precisely its double-plane map followed by the Veronese embedding, because the second eigenspace contributes no canonical sections. Its deck involution $H$ is therefore central in $\operatorname{Bir}(P)=\operatorname{Aut}(P)$.

Let $D$ and $I$ be the decomposition and inertia groups of this exceptional valuation in $L/K$. The subgroup $H$ lies in $D$ and acts nontrivially on the residue surface, so $I\cap H=1$. Tame inertia is central in its decomposition group over the fixed constant field $\mathbf C$. If $D=S_3$, it follows that $I=1$; the faithful residue action would then place a noncentral transposition inside $\operatorname{Bir}(P)$, contradicting the preceding canonical-map observation. Hence

$$
\boxed{D=H=C_2,\qquad I=1.}
\tag{24}
$$

The prime has a $G$-orbit of length three. Its target valuation has cubic residue degrees $1+2$, with source discrepancies $(3,A')$, where

$$
A'=
\begin{cases}
1,&k=r-2,\\
2,&k=r-1,\\
3,&k\ge r.
\end{cases}
\qquad
\gamma=-\frac{2A'}3.
\tag{25}
$$

These values follow from the orders of $\Omega_1$ and $\eta$ above; at equal order their invariant and anti-invariant leading coefficients cannot cancel identically. In the first case one exceptional point valuation is mixed with a represented degree-two residue sheet. For $m=6$ the exceptional surface is K3, so the ample-canonical-involution argument does not apply.

## Scope

The theorem gives a genuine zero-irregularity bounded alternative at ordinary rational curve centres. It supplies a degree-preserving source modification, and its main proof converts the entire global canonical ring into a projective finite canonical Calabi–Yau quotient without changing the subfield $K$.

It does not bound centres of positive genus with higher multiplicity, tangent collisions, or arbitrary point singularities. The ordinary-point calculation shows why a high-multiplicity point can strengthen the big canonical-pencil obstruction rather than remove it. Degree-minimality has not been used to eliminate these remaining configurations, and no universal replacement field has been constructed.
