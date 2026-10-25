# Canonical half-discrepancy and section budget

Date: 2026-10-25. Status: a new exact section-space calculation on the actual canonical moving curve, pending separate mathematical review. The residual discrepancy determines the extra sections of the restricted canonical bundle. Adding the relative canonical divisor removes part of the displayed discrepancy but introduces precisely that divisor as a complete fixed part; its canonical quadratic image is unchanged. In the simple-point case the resulting bundle is a genuine theta characteristic with at least the original number of base points in its quadratic-generation defect. An elementary evaluation argument also proves nonnegativity of the residual pencil parameter without a discrepancy penalty.

## The actual canonical resolution

Use the actual normal Du Val section supplied by [general-section normality](all-chern-canonical-section-normality.md). Let $S_0$ be its smooth minimal resolution, with

$$
q(S_0)=0,\qquad p_g(S_0)=r-1,\qquad K_{S_0}^2=V.
$$

Write $|K_{S_0}|=|N|+Z$, where $Z$ is the entire canonical fixed divisor. Resolve the point base of $|N|$ by $\pi:T\to S_0$. Let $E_i^*$ be the total transforms of the successive exceptional curves and $m_i\ge1$ the successive base multiplicities. Put

$$
\begin{aligned}
P&=\pi^*K_{S_0},& E&=K_T-P=\sum_iE_i^*,\\
M&=\pi^*N-\sum_i m_iE_i^*,&
F&=P-M=\pi^*Z+\sum_i m_iE_i^*.
\end{aligned}
\tag{1}
$$

The complete system $|M|$ is free and birational. In particular, $F\ge E$ as effective divisors. A general $C\in|M|$ is smooth and integral, and avoids all components of $F$. Define

$$
A=M|_C,\quad D=E|_C,\quad
D_1=(F-E)|_C,\quad
A_+=A+D,\quad B=P|_C=A_++D_1.
\tag{2}
$$

Adjunction gives the actual line-bundle identities

$$
K_C=2A+2D+D_1=2A_++D_1=2B-D_1.
\tag{3}
$$

The bundle $A$ is complete, free and birational, with $h^0(A)=r-2$.

## Exact section count

Set

$$
\mu=ME=\sum_i m_i,\qquad
\gamma=\frac12M(F-E)
=\frac12\left(NZ+\sum_i m_i(m_i-1)\right).
\tag{4}
$$

Then $\gamma$ is a nonnegative integer, $\deg D=\mu$, and $\deg D_1=2\gamma$. The exact section statements are

$$
\boxed{
h^1(T,\mathcal O_T(F))=\gamma,
\qquad h^0(C,B)=h^0(C,A)+\gamma,
}
\tag{5}
$$

$$
\boxed{
H^0(C,A_+)=\sigma_D H^0(C,A),
\qquad\operatorname{Fix}|A_+|=D,
}
\tag{6}
$$

where $\sigma_D$ is the canonical section of $\mathcal O_C(D)$. Thus the complete moving part of $A_+$ is exactly $A$.

Here is the section-space proof. Since $F$ is the fixed divisor of $|P|$ and $|M|$ is free, $h^0(F)=1$: a second divisor in $|F|$, multiplied by a general member of $|M|$, would contradict the fixed multiplicities of $F$ in $|P|$. Every section of $P$ vanishes along $F\ge F-E$, so

$$
h^0(M+E)=h^0(P-(F-E))=h^0(P)=p_g(S_0).
$$

Consequently $h^2(F)=h^0(K_T-F)=p_g(S_0)$. Since $q(T)=0$, Riemann–Roch gives

$$
h^1(F)=\frac12F(K_T-F)
=\frac12F(M+E)=\frac12M(F-E)=\gamma.
\tag{7}
$$

The last equality uses $FE=-\sum_i m_i=-ME$, in the total-transform intersection basis. Also $H^1(P)=H^1(K_{S_0})=0$. The restriction sequence

$$
0\longrightarrow\mathcal O_T(F)
\longrightarrow\mathcal O_T(P)
\longrightarrow\mathcal O_C(B)\longrightarrow0
$$

therefore proves (5).

Similarly, $h^0(E)=1$ and $h^2(E)=h^0(P)=p_g(S_0)$. Since $E^2=K_TE$, Riemann–Roch gives $H^1(E)=0$. Restricting $M+E$ to $C$ yields $h^0(A_+)=p_g(S_0)-1=h^0(A)$. The natural inclusion in (6) is therefore equality. Freeness of $A$ identifies its complete fixed divisor exactly, proving (6).

## The source discrepancy decomposition

Let $\beta=V-M^2$ be the moving-volume defect and write $\deg(K_C-2A)=2t$. The exact identities are

$$
\boxed{
t=\mu+\gamma,\qquad
\beta=\mu+2\gamma+K_{S_0}Z,
\qquad \beta-t=\gamma+K_{S_0}Z.
}
\tag{8}
$$

Indeed,

$$
\beta=(K_{S_0}+N)Z+\sum_i m_i^2,
\qquad
2t=NZ+\sum_i m_i(m_i+1),
$$

and (4) gives (8). In particular,

$$
g(C)=V+1-\gamma-K_{S_0}Z.
\tag{9}
$$

For the minimum-selector notation $b=r-4$, $J=3r-V$ and $\deg A=3b+c$, this refines the coupled source budget to

$$
\boxed{c+t=12-J-\gamma-K_{S_0}Z.}
\tag{10}
$$

The parameter $\gamma$ measures the residual discrepancy after subtracting the relative canonical divisor. It includes both $NZ/2$ and the excess point multiplicities $m_i(m_i-1)/2$. It is not merely the parity of those multiplicities.

## The fixed part returns in quadratic multiplication

For a line bundle $L$ on $C$, write

$$
\delta(L)=h^0(2L)-
\operatorname{rank}\bigl[\operatorname{Sym}^2H^0(L)\to H^0(2L)\bigr].
$$

Equation (6) identifies the multiplication images for $A$ and $A_+$ after multiplication by $\sigma_{2D}$. Riemann–Roch and (3) therefore give

$$
\boxed{
\delta(A_+)-\delta(A)
=2\mu+h^0(D_1)-h^0(2D+D_1)
\ge\max\{0,\mu-\gamma\}.
}
\tag{11}
$$

For the inequality, the difference is nonnegative by the inclusion of section spaces. Also $h^0(D_1)\ge1$, while Clifford gives $h^0(2D+D_1)\le t+1$: this effective divisor has residual $2A$, whose section space has dimension at least two. Using $t=\mu+\gamma$ proves the other lower bound.

More decisively, the two images in the actual canonical section space are identical:

$$
\boxed{
\sigma_{D_1}\operatorname{im}\!\left[
\operatorname{Sym}^2H^0(A_+)\to H^0(2A_+)\right]
=
\sigma_{2D+D_1}\operatorname{im}\!\left[
\operatorname{Sym}^2H^0(A)\to H^0(2A)\right]
\subset H^0(K_C).
}
\tag{12}
$$

Thus replacing $A$ by $A_+$ changes the displayed discrepancy from $t$ to $\gamma$, but does not reduce this canonical quadratic cokernel. Its degree parameter increases by $\mu$, and $(c+\mu)+\gamma=c+t$.

If $Z=0$ and every point multiplicity is one, then $\gamma=0$, $\mu=\beta$, and $B=A_+$ is a genuine theta characteristic. Nevertheless,

$$
\operatorname{Fix}|B|=D,\qquad\deg D=\beta,
\qquad h^0(B)=h^0(A),
$$

$$
\boxed{
\delta(B)=\delta(A)+2\beta+1-h^0(2D)
\ge\delta(A)+\beta.
}
\tag{13}
$$

The added half-discrepancy therefore supplies no new sections in the simple-point case, and its fixed part cannot be omitted from a Petri argument.

## Residual pencil positivity without a discrepancy loss

There is an independent improvement that applies to every actual curve with $K_C=2A+D_0$, $D_0\ge0$, $\deg D_0=2t$. For any basepoint-free pencil $Q$ of degree $k$, set $n=h^0(A-Q)$ and $u=h^0(A+D_0-Q)-n$. Riemann–Roch gives $h^0(A+D_0)-h^0(A)=t$. Choose a pencil section whose zero divisor avoids $D_0$; multiplication by it injects the quotient defining $u$ into $H^0(A+D_0)/H^0(A)$, because it is a unit along $D_0$. Hence $u\le t$. The pencil trick gives $2h^0(A)-n\le h^0(A+Q)=k-t+n+u$, and therefore

$$
\boxed{
\epsilon:=2h^0(A-Q)+k-2h^0(A)
\ge t-u\ge0.
}
\tag{14}
$$

This argument uses actual section quotients and works without a theta correction, independently of the canonical surface realization. It sharpens the earlier estimate $\epsilon\ge-t$ in [the parameterized moving-volume argument](parameterized-canonical-moving-volume-bound.md#residual-birationality-with-variable-discrepancy). The subsequent Petri geometry and source-bound synthesis are separate from the exact half-discrepancy calculation here.
