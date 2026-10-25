# Atomic eigenquadric lifting

Date: 2026-10-25. Status: new quadratic-relation argument, pending separate mathematical review. An integral anti-invariant divisor fibred over $\mathbf P^1$ after normalization must acquire a linearly growing number of extra sections on its normalization. The zero-defect case excludes a normal anti-divisor on the actual atomic even cover without assuming freeness or canonical singularities. A rational base is essential to the quantitative statement.

## Rational-base lemma

Let $U$ be a smooth connected projective threefold with $H^1(U,\mathcal O_U)=0$. Let $L$ be an involution-invariant line bundle with a chosen linearization and

\[
H^0(U,L)=W^+\oplus\mathbf Cz,
\qquad \dim W^+=r,
\tag{1}
\]

where $z$ is anti-invariant. Assume that $D=(z=0)$ is integral and that $L$ is section-atomic:

\[
h^0(U,L-G)\le1
\quad\text{for every nonzero effective divisor }G.
\tag{2}
\]

Let $\rho:S\to D^\nu\to D$ be a smooth projective resolution of the normalization, put $N=\rho^*(L|_D)$, and suppose there is a surjective morphism with connected fibres $p:S\to\mathbf P^1$. Write

\[
k=\operatorname{rank}(p_*N),\qquad
q=h^0(S,N)-r\ge0.
\]

Then

\[
\boxed{r\le2q+2k.}
\tag{3}
\]

If the general fibre $F$ has $NF=e\ge0$, one also has $k\le e+1$. In particular, $e\le3$ gives

\[
\boxed{q\ge\left\lceil\frac{r-8}{2}\right\rceil.}
\tag{3a}
\]

When $D$ is normal, $q=0$ and (3) becomes $r\le2k$. Neither $N$ nor $L$ is assumed free.

## Restriction defect and a quadratic block

The divisor sequence and $H^1(U,\mathcal O_U)=0$ give

\[
H^0(D,L|_D)=H^0(U,L)/\mathbf Cz\simeq W^+.
\tag{4}
\]

Integrality makes pullback of these sections injective. Let $W\subset H^0(S,N)$ be their $r$-dimensional image, of codimension $q$. The sheaf $\mathcal E=p_*N$ is torsion-free on $\mathbf P^1$, and therefore a vector bundle. By [Grothendieck's splitting theorem](https://doi.org/10.2307/2372388), write

\[
\mathcal E\simeq\bigoplus_{j=1}^k\mathcal O_{\mathbf P^1}(a_j),
\qquad
r+q=h^0(\mathcal E)=\sum_j\max\{a_j+1,0\}.
\tag{5}
\]

Choose homogeneous base coordinates $s,t$ and consider

\[
\Psi:H^0(\mathbf P^1,\mathcal E(-2))
\longrightarrow\bigl(H^0(\mathbf P^1,\mathcal E)/W\bigr)^3,
\qquad f\longmapsto(s^2f,stf,t^2f)\bmod W.
\tag{5a}
\]

A nonzero $f\in\ker\Psi$ gives three linearly independent sections $u_0,u_1,u_2\in W$. Independence follows because multiplication of a nonzero vector-bundle section by a nonzero binary quadratic cannot vanish identically. Their evaluations in $H^0(S,N)$ satisfy

\[
u_0u_2-u_1^2=0\quad\text{in }H^0(S,2N).
\tag{6}
\]

Indeed the evaluation map $p^*\mathcal E\to N$ sends these three sections to $p^*(s^2)\eta,p^*(st)\eta,p^*(t^2)\eta$, with a common local factor $\eta$. This proves (6) even if the evaluation has a zero divisor; no relative generation is used.

Lift the $u_i$, using (4), to independent invariant sections $x_i\in W^+$. Equation (6) holds on the dense open subset of $D$ where $\rho$ is an isomorphism. Since $D$ is integral, it holds on $D$. The degree-two divisor sequence therefore gives

\[
x_0x_2-x_1^2=zy
\quad\text{for some }y\in H^0(U,L).
\tag{7}
\]

The left side is invariant and $z$ is anti-invariant. Multiplication by the nonzero section $z$ is injective, so $y$ must be anti-invariant. By (1), $y=\lambda z$. Thus

\[
\boxed{x_0x_2-x_1^2-\lambda z^2=0.}
\tag{8}
\]

This is a nonzero quadratic relation of rank three or four in the independent variables $x_0,x_1,x_2,z$. It contradicts (2). Explicitly, factor $x_1^2+\lambda z^2$ into two linear forms over $\mathbf C$. A prime component of $(x_0=0)$ must occur in one of their zero divisors, giving two independent sections with a common prime component. Such a component exists because the presence of the independent sections makes $L$ nontrivial, so $x_0$ cannot be nowhere zero.

Therefore $\Psi$ is injective. Each summand in (5) loses at most two sections upon twisting by $-2$, so

\[
r+q-2k\le h^0(\mathcal E(-2))\le3q.
\tag{8a}
\]

This is (3). If $D$ is normal, $\rho_*\mathcal O_S=\mathcal O_D$ makes $q=0$, as asserted.

Finally, on a smooth integral general fibre a line bundle of degree $e\ge0$ has at most $e+1$ sections: evaluation at $e+1$ distinct points is injective. Generic base change gives $k=h^0(F,N|_F)$, proving the last assertion of the lemma.

## Actual even-cover consequence

Take the actual cover $U=X^{\dagger}$ and its carried polarization $L=H^{\dagger}$, outside the accepted fibred and volume-at-most-twelve branches. The [atomic-cover theorem](bounded-chern-section-atomic-selector.md#the-actual-cover-is-atomic-outside-a-bounded-branch) gives (2) on this same model, retaining the involution and the unique anti-invariant section.

Suppose its anti-divisor $D=(z=0)$ were normal. Nef-big vanishing and the divisor sequence give $h^0(\mathcal O_D)=1$, so normality makes it connected and integral. On its minimal resolution, the [anti-divisor fibration theorem](even-cover-anti-divisor-surface-fibration.md) supplies a fibration with general fibre of $N$-degree at most three.

Its base is $\mathbf P^1$ without any freeness hypothesis. The fixed rational curve $C^{\dagger}$ lies in $D$; the normalization of its strict transform $\widetilde C$ is $\mathbf P^1$, and

\[
N\widetilde C=L C^{\dagger}=4(r-1)>3.
\tag{9}
\]

It cannot be vertical, since nefness gives degree at most three to every component of a fibre. Therefore it dominates the base, which is rational. This is the fixed-curve argument in [the conductor genus note](anti-divisor-conductor-genus-bound.md#normal-anti-divisor-in-the-free-case); this particular step does not use freeness.

The lemma gives $r\le2k\le8$. But the cover identities give

\[
r=\frac V3+\frac{c^{\dagger}}{12}-1>8
\qquad(V\ge730, c^{\dagger}\ge0).
\tag{10}
\]

This contradiction proves

\[
\boxed{\text{In the residual actual atomic even-cover branch, }D\text{ is not normal}.}
\tag{11}
\]

If $D$ is reduced, its nonnormal locus contains a curve: it is a Cartier surface in a smooth threefold, hence Cohen–Macaulay, and normality would follow from regularity in codimension one. Nonreduced and reducible anti-divisors are not excluded.

There is one immediate restriction on the nonreduced alternative: $D$ cannot be a multiple $aP$ of a single prime with $a\ge2$. In that case $L\sim aP$, so $P$ is integral nef and big. Nef-big vanishing, Riemann–Roch and Chern nonnegativity on nef classes give

\[
h^0(U,L-P)=h^0(U,(a-1)P)
\ge\frac{(a-1)^3}{6a^3}L^3
\ge\frac{L^3}{48}>1,
\]

contradicting atomicity. Thus an anti-divisor with only one prime component is reduced and integral. Any surviving nonreduced anti-divisor has at least two prime components; no exclusion of those mixed supports is claimed.

## Remaining scope

For an integral nonnormal anti-divisor whose low-degree fibration does have base $\mathbf P^1$, equation (3a) gives a quantitative alternative to (11): normalization must add at least $\lceil(r-8)/2\rceil$ sections. On the actual cover, this excess is exactly a space of conductor-quotient sections. If $\nu:D^\nu\to D$ and $\mathcal Q=\nu_*\mathcal O_{D^\nu}/\mathcal O_D$, then

\[
q=h^0\bigl(D,\mathcal Q\otimes L|_D\bigr).
\tag{12}
\]

Indeed the normalization sequence tensored by $L|_D$ is exact, and $H^1(D,L|_D)=0$ follows from $0\to\mathcal O_U\to L\to L|_D\to0$, nef-big vanishing and strictness. No bound on the support degree of $\mathcal Q$ is inferred from (12).

The rational-base hypothesis is not automatic for a nonnormal $D$: a curve on its normalization above the fixed $\mathbf P^1$ can be a nontrivial finite cover with positive genus. Thus the quantitative bound is asserted only when a fibration to $\mathbf P^1$ is actually available.

Equation (11) concerns the actual anti-divisor, not the base scheme of $|L|$. It does not prove that the complete base is finite or empty, and it constructs neither a threefold fibration nor a negative cone tangent. No minimum property of $L$ or Chern sign on another flop model is used.
