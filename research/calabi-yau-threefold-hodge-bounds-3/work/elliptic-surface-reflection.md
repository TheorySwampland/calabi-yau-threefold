# Integral curve blowups from a smooth second-subtraction surface

Date: 2026-11-01. Fifth-batch deduction. A supplied smooth integral surface in the second elliptic subtraction system gives an actual finite sequence of ordinary curve blowups producing a nef-big Cartier divisor. The process uses the negative definite curve lattice of that fixed surface and needs no bound on the number of blowups. It decreases the adjoint volume by three relative to the original source cube. Existence of the smooth surface and recovery of a complete divisor on a CY model remain separate gaps. New deductions await separate mathematical review.

## Actual smooth-surface gate

Let $X$ be the smooth strict CY source, $H$ its integral nef-big selector, and $C\subset X$ a supplied smooth elliptic degree-one witness with degree-zero normal determinant. On the actual curve blowup write

$$
\pi:W=\operatorname{Bl}_C X\longrightarrow X,\qquad
P=\pi^*H,\qquad E=\operatorname{Exc}(\pi),\qquad
M=P-E,\qquad Q=P-2E.
\tag{1}
$$

Assume

$$
\boxed{M\text{ is nef},\qquad V:=H^3>45,\qquad
\text{there is a smooth integral }S\in|Q|.}
\tag{2}
$$

The earlier [Serre nefness theorem](elliptic-serre-nef.md) supplies the first hypothesis in its stated ample smooth-witness sector. The complete system in the last hypothesis is $H^0(X,HI_C^2)$, identified with $H^0(X,H\mathfrak m_p^2)$ in [elliptic-plane-projection.md](elliptic-plane-projection.md). Its dimension does not prove the last hypothesis. In particular, the elliptic-attachment obstruction in [elliptic-plane-curve.md](elliptic-plane-curve.md) shows why a general smooth or canonical member cannot simply be assumed.

Here $K_W=E$. Put $K=K_S$ and $B=E|_S$. Adjunction and the actual blowup intersections $P^2E=0$, $PE^2=-1$, $E^3=0$ give

$$
\boxed{
K=M|_S\text{ nef-big},\quad K^2=s:=V-5,\quad
B^2=-1,\quad KB=3,\quad Q|_S=K-B.
}
\tag{3}
$$

Thus $S$ is a smooth minimal surface of general type. The divisor $B$ may be reducible or nonreduced; its numerical identities are all that the argument needs.

## The surface inequality persists after reflection

Let $B_i$ be an integral divisor on this same smooth surface satisfying $B_i^2=-1$ and $KB_i=3$, and put $R_i=K-B_i$. If an integral curve $D\subset S$ has $R_iD<0$, set

$$
k=KD\ge0,\qquad m=B_iD\ge k+1.
$$

The intersection form on the span of $K,B_i$ has matrix

$$
\begin{pmatrix}s&3\\3&-1\end{pmatrix}.
$$

Orthogonal projection and the Hodge index theorem give

$$
D^2\le\frac{k^2+6km-sm^2}{s+9}.
$$

Adjunction gives $D^2\ge-k-2$. Combining them yields

$$
\boxed{s(m^2-k-2)\le k^2+6km+9k+18.}
\tag{4}
$$

If $m\ge2$ and $0\le k\le m-1$, the denominator $m^2-k-2$ is positive and

$$
\frac{k^2+6km+9k+18}{m^2-k-2}\le40.
$$

For fixed $m$ the quotient increases with $k$, so it suffices to put $k=m-1$. The resulting comparison with $40$ is

$$
40(m^2-m-1)-(7m^2+m+10)
=(m-2)(33m+25)\ge0.
$$

Since $s>40$, equation (4) forces $m=1,k=0$. The Hodge index theorem then gives $D^2<0$, and adjunction forces $D^2=-2$ and $p_a(D)=0$. Hence

$$
\boxed{R_iD<0\quad\Longrightarrow\quad
D\simeq\mathbf P^1,\quad KD=0,\quad D^2=-2,\quad B_iD=1.}
\tag{5}
$$

This argument is the numerical part of the companion [surface barrier](elliptic-plane-curve.md), applied repeatedly on one unchanged smooth surface. Its hypotheses on $B_i$ are preserved by the reflection

$$
B_{i+1}=B_i+D,
\tag{6}
$$

because $(B_i+D)^2=-1+2-2=-1$ and $KD=0$.

## Every reflection is an ordinary smooth curve blowup

Suppose $T_i$ is a smooth projective threefold carrying the same smooth surface $S_i\simeq S$ as an effective Cartier divisor $Q_i$, and

$$
K_{T_i}+Q_i=g_i^*M,\qquad
K_{T_i}|_{S_i}=B_i,\qquad
Q_i|_{S_i}=K-B_i.
\tag{7}
$$

These hold initially for $T_0=W$ and $Q_0=S$. A curve on $T_i$ outside $S_i$ has nonnegative intersection with $Q_i$, because $Q_i$ is effective. Thus any negative curve is one of the curves in (5), lying on $S_i$.

Blow up such a curve:

$$
\rho_i:T_{i+1}=\operatorname{Bl}_D T_i\longrightarrow T_i,
\qquad F_i=\operatorname{Exc}(\rho_i),\qquad
Q_{i+1}=\rho_i^*Q_i-F_i.
\tag{8}
$$

The new divisor is the actual strict transform of $S_i$. Since $D$ is a Cartier curve on the smooth surface, its strict transform is again isomorphic to $S$. Under this isomorphism $F_i|_{S_{i+1}}=D$. The ordinary curve-blowup canonical formula therefore gives

$$
K_{T_{i+1}}+Q_{i+1}=\rho_i^*(K_{T_i}+Q_i),\qquad
K_{T_{i+1}}|_{S_{i+1}}=B_i+D.
\tag{9}
$$

This realizes exactly (6) while preserving (7). All models and divisors remain smooth and Cartier respectively. Locally the normal sequence also records the wall type:

$$
0\to\mathcal O_{\mathbf P^1}(-2)
\to N_{D/T_i}\to\mathcal O_{\mathbf P^1}(-1)\to0.
$$

Its extension group is $H^1(\mathcal O(-1))=0$, so $N_{D/T_i}=\mathcal O(-2)\oplus\mathcal O(-1)$. On the exceptional ruled surface, the new divisor restricts to the nef line bundle $\mathcal O_{\mathbf P(\mathcal O(1)\oplus\mathcal O(2))}(1)\otimes\mathcal O_{\mathbf P^1}(-1)$. Global nefness will follow from termination of the surface process, rather than from that local calculation alone.

The degree-one complete section space is preserved at each step. Negative intersection with $D$ forces every effective member of $|Q_i|$ to contain $D$, so all its sections vanish along the blowup centre and lift to $Q_{i+1}$. This statement does not assert that the entire graded section ring of $Q_i$ is unchanged.

## Termination uses a finite negative definite lattice

There are finitely many integral curves $D$ with $KD=0$. Indeed, bigness gives a numerical decomposition $aK=A+F$ with $A$ ample and $F$ effective. Any such curve has $FD=-AD<0$, so it is a component of $F$. Each is a smooth rational $(-2)$-curve by adjunction.

Their intersection matrix is negative definite. The Hodge index theorem is negative definite on the numerical orthogonal complement of $K$. Their numerical classes are independent: a nontrivial dependence could be separated into effective divisors $D_+,D_-$ with disjoint support and $D_+\equiv D_-$. Then $D_+^2=D_+D_-\ge0$, contradicting Hodge index, since $KD_+=0$ and a nonzero effective divisor is numerically nonzero.

Let $\Lambda$ be this negative definite integral lattice. At every step $B_i-B\in\Lambda$, and the orthogonal projection of $B_i$ to $\Lambda_{\mathbf R}$ has constant square, since (6) is a root reflection. Only finitely many lattice translates of the original projected vector have that square. Hence only finitely many numerical classes $B_i$ can occur.

Fix an ample divisor $A_S$ on $S$. Every performed step strictly increases $A_SB_i$, because $A_SD>0$. No class can repeat, so the process terminates. At termination $K-B_N$ has no negative curve, by (5), and is nef. Since every curve outside the effective divisor $Q_N=S_N$ already has nonnegative intersection, the full threefold divisor $Q_N$ is nef.

This proves termination without bounding the rank of $\Lambda$, its root-chain lengths, or the number of blowups. Those quantities may be large.

## Exact output of the Cartier repair

**Theorem.** Under (1)–(2), a finite sequence of ordinary smooth curve blowups $g:T\to W$ produces an integral nef-big Cartier divisor $A$ such that

$$
\boxed{
A^3=V-12,\qquad K_TA^2=4,\qquad
K_T+A=g^*M,\qquad \operatorname{vol}(K_T+A)=V-3.
}
\tag{10}
$$

Moreover $H^0(T,A)$ is the complete system $H^0(X,HI_C^2)$ transported through the construction, and

$$
\boxed{2A^3+K_TA^2=2V-20.}
\tag{11}
$$

**Proof of the numerical statements.** Restriction to the unchanged smooth surface gives

$$
A^3=(K-B_N)^2=s-6-1=V-12,\qquad
K_TA^2=B_N(K-B_N)=3+1=4.
$$

The positive cube and nefness make $A$ big. Equation (9) gives the actual adjoint equality. The original $M$ is nef and $M^3=V-3$, so its pullback has that volume. The section-space and objective identities follow from the preceding argument. $\square$

Thus the actual adjoint minimum satisfies $\beta(X)\le V-3$, and the canonical integer satisfies $\gamma(X)\le2V-20$, in this smooth-member sector. Neither inequality is uniform in $V$. The pair on $T$ need not be a global minimizer of either invariant.

The construction resolves the Cartier and nefness issue for this specified smooth surface, even though an inverse Francia flip would introduce an index-two model. The seventh-batch [Du Val extension](elliptic-du-val-repair.md) now proves the same output for an actual integral normal Du Val member, using effective ideal-root cycles on its fixed minimal resolution. It avoids the changed intersections of ambient point resolution. Neither version establishes existence of the required member or recovers $A$ as a complete divisor on a smooth CY flop model. Therefore neither yet contradicts the original source-volume minimum or proves the unrestricted Hodge bound.
