# Low canonical charge and the unchanged CY trace

Date: 2026-11-01. Sixth-batch continuation from `bdfb79b`. Status: new deductions from the actual smooth-surface repair; pending separate mathematical review. No unrestricted Hodge bound is claimed.

The repaired pair has more structure than its canonical charge four: the entire canonical-support section ring, polarized by the adjoint, is unchanged by the reflection sequence. Its initial elliptic contribution survives, while the rational reflection inventory is cohomologically invisible to that ring. There is also an exact obstruction to ordinary CY recovery: pushing the repaired divisor to a smooth CY flop model restores the original Cartier trace and its original volume. A new trace operation is still required.

## The actual pair

Use the [smooth-surface reflection theorem](elliptic-surface-reflection.md), including its actual smooth integral member and $V=H^3>45$. Thus

$$
X\ \xleftarrow{\ \pi\ }\ W=\operatorname{Bl}_C X
\ \xleftarrow{\ g\ }\ T,
$$

where $C$ is a smooth elliptic curve with $HC=1$ and semistable degree-zero normal bundle, and $g$ is a sequence of ordinary blowups of smooth rational $(-1,-2)$ curves on the unchanged smooth surface. Put

$$
M=\pi^*H-E,\qquad L=g^*M=K_T+A.
$$

The actual integral divisors $A,L$ are nef-big. Besides the reported invariants, the full fixed intersection data are

$$
\boxed{
\begin{gathered}
A^3=V-12,\qquad K_TA^2=4,\qquad K_T^2A=-1,\qquad K_T^3=0,\\
L^3=V-3,\qquad K_TL^2=2,\qquad K_T^2L=-1.
\end{gathered}}
\tag{1}
$$

For the last three canonical identities, each reflection centre $D$ has $LD=0$, $K_{T_i}D=1$ and $\deg N_{D/T_i}=-3$. The blowup changes $K^3$ by $-3K D-\deg N=0$, and changes $K^2L$ by $-LD=0$. The remaining formulas follow from $A=L-K_T$.

Write $f=\pi g$. There is an actual effective exceptional divisor $F_A$ with

$$
A=f^*H-F_A,\qquad f_*A=H.
\tag{2}
$$

Initially $F_A=2E$. At each reflection the new coefficient is the pulled-back old coefficient plus one on the new exceptional divisor.

## The canonical-support ring is invariant

Let one reflection be $\rho:T_{i+1}\to T_i$, with centre $D$, exceptional divisor $F$, and $L_{i+1}=\rho^*L_i$. The canonical divisors satisfy

$$
K_{i+1}=\rho^*K_i+F,\qquad
L_iD=0,\qquad K_iD=1.
$$

For every integer $m$, pushing the sequence of the canonical divisor gives an exact sequence

$$
0\longrightarrow
\mathcal O_D(mL_i-K_i)
\longrightarrow
\rho_*\mathcal O_{K_{i+1}}(mL_{i+1})
\longrightarrow
\mathcal O_{K_i}(mL_i)
\longrightarrow0,
\tag{3}
$$

with no higher direct images. Indeed

$$
\rho_*\mathcal O_{T_{i+1}}(mL_{i+1}-K_{i+1})
=\mathcal O_{T_i}(mL_i-K_i)I_D,
$$

and the higher direct images of this sheaf vanish for the ordinary curve blowup. The kernel in (3) is always $\mathcal O_{\mathbf P^1}(-1)$, independently of $m$. It has no cohomology.

Consequently every cohomology group in (3) is preserved, and the quotient maps are compatible with multiplication of sections. Iterating gives an actual graded-ring isomorphism

$$
\boxed{
\bigoplus_{m\ge0}H^0\!\left(K_T,\mathcal O_{K_T}(mL)\right)
\simeq
\bigoplus_{m\ge0}H^0\!\left(E,\mathcal O_E(mM)\right).
}
\tag{4}
$$

Here $K_T$ is the complete effective canonical divisor, with all discrepancy multiplicities, not its reduced support.

On $E=\mathbf P(N_{C/X}^*)$, write $\zeta=\mathcal O_E(1)$. The initial restriction is

$$
M|_E=\zeta+p_C^*\mathcal O_C(p).
$$

For $m>0$, its direct image to $C$ is the rank-$m+1$ semistable bundle

$$
\operatorname{Sym}^mN_{C/X}^*\otimes\mathcal O_C(mp)
$$

of positive degree $m(m+1)$. Hence

$$
\boxed{
h^0(K_T,mL)=m(m+1),\qquad H^{>0}(K_T,mL)=0
\quad(m>0).
}
\tag{5}
$$

At $m=0$, the dimensions are $(h^0,h^1,h^2)=(1,1,0)$. Thus the canonical-support ring retains exactly the original elliptic ruled surface's cohomology; arbitrarily many rational reflections do not add a new section or higher-cohomology term to it.

The line bundle $M|_E=\zeta+p_C^*\mathcal O_C(p)$ is ample: $\zeta$ is nef and relatively ample, and the second summand is pulled back from an ample bundle on the base. Thus the Proj of the intrinsic ring (4) is the original smooth ruled surface $E$. This statement uses the complete restricted ring; it does not claim that every restricted section extends to $T$ in every degree.

There is an analogous statement on the fixed smooth surface $S$. Its canonical restriction is $B_i=K_{T_i}|_S$, with $B_i^2=-1$ and $K_SB_i=3$. Reflection replaces it by $B_i+D$, and

$$
0\to\mathcal O_D(-B_i)\to\mathcal O_{B_i+D}\to\mathcal O_{B_i}\to0
$$

again has acyclic kernel $\mathcal O_D(-1)$. Initially $B_0=E|_S$ has $(h^0,h^1)=(1,2)$, computed from its ruled-surface presentation. Therefore

$$
\boxed{h^0(B_i,\mathcal O_{B_i})=1,\qquad
h^1(B_i,\mathcal O_{B_i})=2}
\tag{6}
$$

throughout the process. The resulting possibly nonreduced genus-two canonical restriction has not acquired unbounded global nilpotent-section cohomology.

## The exact remaining section deficit

Put $r=h^0(X,H)$. The positive first-neighborhood restriction theorem gives

$$
H^{>0}(W,\pi^*H-2E)=0,\qquad h^0(W,\pi^*H-2E)=r-3.
$$

These cohomology groups are preserved by every reflection: the new strict divisor pushes to $I_DA_i$, and its quotient in $A_i$ is $A_i|_D=\mathcal O_{\mathbf P^1}(-1)$. Thus

$$
H^{>0}(T,A)=0,\qquad h^0(T,A)=r-3,
\qquad h^0(T,K_T+A)=r-1.
\tag{7}
$$

Threefold Riemann–Roch and nef-big vanishing determine the linear adjoint coefficient from the last equality. Since $\chi(\mathcal O_T)=0$,

$$
(K_T^2+c_2(T))A=c_2(X)H.
$$

For every positive integer $m$ this gives

$$
h^0(T,K_T+mA)
=\frac{V-12}{6}m^3+m^2+\frac{c_2(X)H}{12}m.
$$

Comparing with $h^0(X,mH)=Vm^3/6+c_2(X)H\,m/12$ yields the exact formula

$$
\boxed{
h^0(X,mH)-h^0(T,K_T+mA)=2m^3-m^2.
}
\tag{8}
$$

These are actual subspaces of the source section spaces. In (2), the divisor $mF_A-K_T$ is effective for every $m\ge1$: initially it is $(2m-1)E$, and each reflection adds $m-1$ to its new exceptional coefficient. Thus $K_T+mA=f^*(mH)-(mF_A-K_T)$ imposes genuine source ideal conditions.

The small canonical intersection has not made this deficit a bounded finite-codimension error. Recovering the full Cartier source trace restores a cubic number of sections. Likewise the nonadjoint rings satisfy

$$
h^0(X,mH)-h^0(T,mA)=2m^3+o(m^3).
$$

The linear coefficient $c_2(X)H$ in the adjoint Hilbert polynomial remains a source-dependent parameter; it is not bounded by (5) or (8).

## Crepant simplification leaves a finite canonical inventory

The companion [repaired adjoint contraction](repaired-adjoint-contraction.md) constructs the actual semiample contraction of

$$
D=K_T+2A=L+A.
$$

Since $L$ and $A$ are nef, a $D$-null curve has $K_T=A=L=0$. This contraction is crepant and descends both $A$ and $L$ as Cartier divisors. Its target is Gorenstein canonical, with the same intersections (1).

Every new exceptional prime $F_i$ of the reflection sequence is rational, and $L|_{F_i}$ is numerically trivial because its centre has $M$-degree zero. Thus

$$
D^2F_i=A^2F_i.
$$

If this number is zero, the prime is contracted by the semiample $D$-map. The original ruled divisor $E_0$ is not contracted: its strict transform has $L^2E_0=2$, hence $D^2E_0>0$.

For the positive inventory, write $K_T=\sum k_iE_i$ with integral $k_i>0$. Nefness and (1) give

$$
\sum_i k_iA^2E_i=4.
$$

There are at most four primes with $A^2E_i>0$. After the crepant contraction, therefore, the transported canonical divisor has at most five prime components: at most four of positive $A^2$-degree, and possibly the original elliptic ruled prime if its $A^2$-degree is zero. Every other retained canonical prime is birational to a rational surface. This is a bound on the actual retained divisor inventory, not a bound on the number of prior blowups.

Under the ample atomic scope ensuring that the original $M$-map on $W$ is small, all of this crepant contraction's exceptional locus lies in the rational reflection inventory. The companion note records the resulting scoped Hodge comparison

$$
IH^3(Y,\mathbf Q)\simeq
H^3(X,\mathbf Q)\oplus H^1(C,\mathbf Q)(-1).
$$

Its rational-stratum hypotheses are explicit there. The reflection-step count disappears from this middle-Hodge comparison. It does not bound $IH^3(Y)$.

## Ordinary CY trace recovery necessarily restores the old volume

There is a decisive obstruction to interpreting the repaired pair as a smaller complete source polarization. Let $X'$ be a smooth projective CY model birational to $X$. Smooth minimal CY threefolds are isomorphic in codimension one under their birational map. Denote the strict transform of $H$ by $H'$.

If the divisor obtained by pushing $A$ through a proposed recovery is this unchanged trace, then it is precisely $H'$. Normality and codimension-one identification give, compatibly with multiplication,

$$
\boxed{R(X',H')=R(X,H),\qquad
\operatorname{vol}_{X'}(H')=V.}
\tag{9}
$$

This applies whether or not $H'$ is nef. If it is nef, its cube is $V$. It therefore cannot be a Cartier descent of the nef divisor $A$, whose cube is $V-12$, or of $L$, whose cube is $V-3$, on a common pullback model.

In particular, contracting canonical support and then making the pushed trace nef by CY flops does not preserve either of the smaller cubes: it forgets exceptional ideal conditions and recovers the original complete ring. The volume restoration is exactly twelve for $A$ and three for $L$.

An $A$-trivial crepant sequence cannot instead end with numerically trivial canonical class while preserving $A$: it preserves $K_TA^2=4$, whereas a CY endpoint would give zero. The low canonical charge does not remove this elementary intersection obstruction.

The new finite inventory and canonical-support ring make the remaining task more specific. A successful CY recovery must supply a genuinely different integral divisor trace, or use another invariant whose comparison retains the source ideal conditions. No such trace change is produced by the present note.
