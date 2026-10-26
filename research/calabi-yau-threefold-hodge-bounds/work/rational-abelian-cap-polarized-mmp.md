# Rational abelian cap polarized MMP

Date: 2026-10-27. Status: completed refinement of the smooth cap reduction, pending separate mathematical review. Choosing each contraction at the first absolute nef threshold of the actual ample polarization makes the boundary blowdown coefficients nondecreasing. Every coefficient is at most the final Mori threshold. The residual class on the final base is nef. Consequently the original boundary polarization has an explicit decomposition with a nef residual and boundary-curve coefficients in $[0,1)$ after normalization. This is a choice of MMP using the actual ample cone, not a consequence of positive self-intersection alone.

## Result

Use the rational-type endpoint hypotheses of [the smooth Mori reduction](rational-abelian-cap-mori-reduction.md): $V$ is smooth and projective, $A\sim-K_V$ is an abelian surface, $q(V)=1$, $h^{2,0}(V)=0$, and the restriction $\alpha:A\to E=\operatorname{Alb}(V)$ has connected elliptic fibres. Let $P$ be any ample rational divisor on $V$ and put

$$
H=P|_A,\qquad N=\mathcal O_A(A).
\tag{1}
$$

One can choose the smooth boundary-curve blowdowns

$$
V=V_0\xrightarrow{\phi_1}V_1\longrightarrow\cdots
\xrightarrow{\phi_r}V_r=W
\tag{2}
$$

so that their ample pushforwards $P_i$ and exceptional divisors $E_i$ satisfy

$$
P_{i-1}=\phi_i^*P_i-a_iE_i,
\qquad
0<a_1\le a_2\le\cdots\le a_r\le t.
\tag{3}
$$

Here $t>0$ is rational and the final Mori contraction $\beta:W\to T$, with $T=E$ or a ruled surface $T=S$, satisfies

$$
P_W\equiv tA_W+\beta^*L,
\qquad L\text{ nef on }T.
\tag{4}
$$

Identify every boundary with $A$, let $B_i\subset A$ be the smooth centre of $\phi_i$, and let $\beta_A:A\to T$ be the final restriction. The original boundary classes then satisfy

$$
\boxed{
\frac{H}{t}
\equiv N+\beta_A^*\!\left(\frac{L}{t}\right)
+\sum_{i=1}^r\left(1-\frac{a_i}{t}\right)[B_i].}
\tag{5}
$$

All terms after $N$ are nef. The curve coefficients lie in $[0,1)$, and $a_i/t$ is nondecreasing. In particular,

$$
\frac{H}{t}-N\text{ is nef on }A.
\tag{6}
$$

The point of (5) is the simultaneous control of the actual correction curves, their coefficients, and the final base contribution. The bare existence of some positive scalar in (6) would be much weaker.

## Absolute nef threshold

Let $(V_i,A_i)$ be any intermediate smooth pair, and let $P_i$ be its ample rational polarization. Since $A_i\sim-K_{V_i}$ is effective and nonzero, $K_{V_i}$ is not nef. Define

$$
\tau_i=\sup\{s\ge0:P_i-sA_i\text{ is nef on }V_i\}.
\tag{7}
$$

This is an absolute threshold; it tests every curve of $V_i$.

The cone theorem for a smooth projective threefold supplies generators $\ell_R$ for the $K$-negative extremal rays with

$$
\ell_R\text{ rational},
\qquad 1\le -K_{V_i}\cdot\ell_R\le4.
\tag{8}
$$

This is [Mori's Theorem 1 and the preceding definition of extremal rational curve](https://pmc.ncbi.nlm.nih.gov/articles/PMC349565/); the full proof is in [Mori's 1982 Annals paper](https://annals.math.princeton.edu/1982/116-1/p04). On the part of the cone with $K_{V_i}\ge0$, the class $P_i+sK_{V_i}$ is positive for every $s\ge0$. The cone decomposition therefore gives

$$
\tau_i=
\min_{R\,\text{$K$-negative}}
\frac{P_i\cdot\ell_R}{-K_{V_i}\cdot\ell_R}.
\tag{9}
$$

The minimum is finite, positive, and attained. To see attainment directly, choose $m>0$ with $mP_i$ integral. Every ratio in (9) belongs to the discrete positive set

$$
\bigcup_{d=1}^4\frac{1}{md}\mathbf Z_{>0}.
\tag{10}
$$

There is at least one $K$-negative ray, and any nonempty subset of this set has a least element. Thus the minimum is rational and is computed by an actual extremal rational curve. This avoids assuming that an arbitrary boundary point of the nef cone is rational or is computed by a curve.

Every rational curve of $V_i$ maps constantly to the elliptic curve $E$. The chosen extremal contraction is consequently over $E$. A horizontal curve, even one with $K_{V_i}$-negative degree, cannot supply an earlier omitted obstruction: nonnegativity on the full cone is already equivalent to the ray conditions used in (9), together with the $K$-nonnegative part. No relative-nef substitute is used in (7).

## Monotone contraction

Choose a $K$-negative extremal ray computing (9). The smooth Mori reduction proves that a birational contraction of this ray is the blowdown of a smooth curve in the unchanged abelian boundary. It also proves that the pushforward $P_{i+1}$ remains ample.

For one such step $\phi:V_i\to V_{i+1}$, with exceptional divisor $D$ and fibre $\ell$, write

$$
A_i=\phi^*A_{i+1}-D,
\qquad
P_i=\phi^*P_{i+1}-aD.
\tag{11}
$$

Since $A_i\cdot\ell=1$, the wall equation gives $a=\tau_i$. Hence

$$
P_i-\tau_iA_i
=\phi^*(P_{i+1}-\tau_iA_{i+1}).
\tag{12}
$$

The left side is nef. Nefness descends along the surjective morphism $\phi$, so the class on $V_{i+1}$ is nef. Its next absolute threshold is therefore at least $\tau_i$. This proves the monotonicity in (3), including equality when successive contractions lie on the same nef wall.

Every birational step reduces the Picard number, so this process eventually reaches a fibre-type contraction $\beta:W\to T$. Put $t=\tau_W$. The nef class $P_W-tA_W$ is trivial on its extremal ray. The Picard-number drop for a Mori contraction gives

$$
P_W-tA_W\equiv\beta^*L.
\tag{13}
$$

The class $L$ is nef: any irreducible curve of $T$ is dominated by a curve in $W$, and intersection with its pullback is the positive covering degree times intersection with $L$. This proves (4). The last inequality $a_r\le t$ follows from (12) at the last birational step.

The proof uses the actual Mori contraction and its one-dimensional relative Picard space. It does not apply a descent assertion to an arbitrary fibration with a fibrewise numerically trivial divisor.

## Boundary decomposition

The unweighted normal and weighted polarization identities from the smooth reduction are

$$
N_W=N+\sum_i[B_i],
\qquad
H_W=H+\sum_i a_i[B_i].
\tag{14}
$$

Restricting (4) to $A$ and substituting (14) gives

$$
H=tN+\beta_A^*L+\sum_i(t-a_i)[B_i],
\tag{15}
$$

which is (5). Every $B_i$ is nef on the abelian surface, every coefficient $t-a_i$ is nonnegative, and pullback preserves nefness.

In the del Pezzo case $T=E$, write $\beta_A^*L=u[C]$. Then $u>0$. Indeed, the individual-cap normal obstruction gives $N_W^2\le0$ because $N_W\cdot C=d>0$, while $H_W=tN_W+uC$ is ample; its positive square forces $u>0$. Thus (5) becomes

$$
\frac{H}{t}
\equiv N+\frac{u}{t}[C]
+\sum_i\left(1-\frac{a_i}{t}\right)[B_i],
\qquad u>0.
\tag{16}
$$

In the conic case, $\beta_A=h:A\to S$ is the finite double cover from the smooth reduction. Its deck involution $j$, ramification divisor $R$, and conic discriminant $\Delta$ still satisfy

$$
N_W+j^*N_W\equiv4R-h^*\Delta,
\qquad
H_W-j^*H_W=t(N_W-j^*N_W).
\tag{17}
$$

The new conclusion is that the residual class $L$ in $H_W=tN_W+h^*L$ can be chosen nef simultaneously with $a_i\le t$. If $L\equiv0$, then $P_W\equiv tA_W$ would be ample, making $N_W$ ample, contrary to the individual-cap normal obstruction. Thus $L$ is numerically nonzero as well.

## Fibre budget and scope

Put $\lambda_i=a_i/t\in(0,1]$ and $m_i=B_i\cdot C$. In the del Pezzo case, $d=K_F^2\in\{1,\ldots,9\}$ and the generic fibre of the original cap satisfies

$$
\left(\frac{P|_{F_V}}{t}\right)^2
=d-\sum_i m_i\lambda_i^2>0,
\qquad
N\cdot C=d-\sum_i m_i.
\tag{18}
$$

In the conic case, let $f_S$ be a ruled fibre of $S\to E$, let $\ell=L\cdot f_S\ge0$, and put $d=8-\Delta\cdot f_S$. Then

$$
\left(\frac{P|_{F_V}}{t}\right)^2
=d+\frac{4\ell}{t}-\sum_i m_i\lambda_i^2>0.
\tag{19}
$$

The inequality $\lambda_i\le1$ is obtained by selecting the sequence through the full ample cone. It cannot be imposed on an arbitrary preselected blowdown presentation. A large coefficient in such a presentation can force a different extremal curve to be contracted first, changing the final Mori model.

These identities do not yet bound the number or genera of the centres, or the discriminant of the final Mori fibration. In particular $\lambda_i$ need not have a uniform positive lower bound, and centres with $m_i=0$ do not appear in (18) or (19). The completed refinement supplies a stronger positive decomposition for combining the endpoints and internal links; it does not establish that their global compatibility has a uniform topological budget.
