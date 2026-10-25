# Trace rank constrains the Petri stabilizer

Date: 2026-10-25. Status: new structural refinement, pending separate mathematical review. The trace pairing controls the intermediate field in the actual function-field Petri argument. A large stabilizer must make the product space totally isotropic. Odd extension degree then gives a stronger section bound. This is a refinement of the actual curve interface; it does not replace the unrestricted source-volume estimate.

## Result

Retain the setup of the [function-field Petri theorem](gonal-function-field-linear-petri-bound.md): a smooth curve $C$, an effective discrepancy $K_C=2A+D_0$, a complete free pencil $E$ of degree $k$, and a birational complete doubled pencil $|2E|$. Write

$$
n=h^0(A-E)>0,\qquad q=h^0(2E),\qquad
h=\dim\frac{H^0(A)}{H^0(E)H^0(A-E)},
$$

$$
\epsilon=2n+k-2h^0(A)\ge0.
\tag{1}
$$

Split the actual pushforward $\pi_*A=\bigoplus_i\mathcal O(a_i)$ under the pencil map. Put $p=\#\{a_i\ge0\}$ and $z=\#\{a_i=-1\}$, so

$$
k=2p+\epsilon,\qquad 0\le z\le\epsilon,
\qquad \#\{a_i=0\}=h.
\tag{2}
$$

Let $L=\mathbf C(C)$ and $K=\mathbf C(\mathbf P^1)$. As in the cited theorem, let $T$ be the $K$-span of doubled-pencil ratios, $U=(\pi_*A)_{\ge1,\eta}$, and $W=TU$. Let

$$
F=\{x\in L:xW\subset W\},\qquad
\delta=[F:K],\qquad \Delta=\dim_KW-\dim_KU.
\tag{3}
$$

Then the following alternatives hold:

$$
\begin{array}{ll}
\delta\le z:&q-2\le h+z+\delta\le h+2z,\\[2mm]
\delta>z:&q-2\le2h+\epsilon.
\end{array}
\tag{4}
$$

In the second alternative, if $[L:F]$ is odd, there is the stronger bound

$$
\boxed{3(q-2)\le4h+2\epsilon.}
\tag{5}
$$

In particular, if $k$ is odd, one of the two inequalities

$$
\boxed{q\le h+2\epsilon+2
\quad\text{or}\quad
3(q-2)\le4h+2\epsilon}
\tag{6}
$$

must hold. The field in (3) is the stabilizer of the actual product space, not an arbitrarily chosen intermediate cover.

## Rank divisibility of the restricted trace form

The accepted proof supplies

$$
\dim_KT=q-2,\qquad
\dim_KU=p-h,\qquad
U\subset W\subset(\pi_*A)_{\ge-1,\eta},
$$

$$
\Delta\le h+z,\qquad
\delta\le\Delta,\qquad q-2\le\Delta+\delta.
\tag{7}
$$

The last two assertions are the field-Kneser argument already proved there. In particular $W$ is a proper nonzero $F$-subspace of $L$.

The generic trace pairing is

$$
B(x,y)=\operatorname{Tr}_{L/K}(\lambda xy),
\qquad\lambda\ne0.
\tag{8}
$$

Its restriction to $(\pi_*A)_{\ge0,\eta}\times(\pi_*A)_{\ge-1,\eta}$ vanishes. Therefore the restriction $B|_{W\times W}$ has rank at most $z$: its radical contains $W\cap(\pi_*A)_{\ge0,\eta}$, a subspace of codimension at most $z$.

This radical is an $F$-subspace. If $x$ belongs to it, $a\in F$ and $w\in W$, then $aw\in W$ and

$$
B(ax,w)=B(x,aw)=0.
$$

Both $W$ and its radical consequently have $K$-dimension divisible by $\delta$. It follows that

$$
\boxed{\operatorname{rank}_K(B|_W)\in\delta\mathbf Z,
\qquad0\le\operatorname{rank}_K(B|_W)\le z.}
\tag{9}
$$

If $\delta>z$, the restricted form vanishes identically. This is the additional geometric input absent from a general expansion estimate for arbitrary subspaces of a field.

## The isotropic dimension bound

Assume $\delta>z$. Since $W$ is an $F$-space, vanishing of (8) on $W$ implies that the $F$-valued pairing

$$
B_F(x,y)=\operatorname{Tr}_{L/F}(\lambda xy)
\tag{10}
$$

also vanishes there. Indeed $B(ax,y)=0$ for every $a\in F$, and nondegeneracy of the trace pairing for the separable extension $F/K$ forces $B_F(x,y)=0$.

The form $B_F$ is nondegenerate on $L$ over $F$. Thus

$$
\dim_FW\le\left\lfloor\frac{[L:F]}2\right\rfloor.
\tag{11}
$$

Without a parity assumption this gives $2\dim_KW\le k$, hence $2\Delta\le2h+\epsilon$ by (2) and (7). Since $q-2\le2\Delta$, the second row of (4) follows. The first row follows directly from (7).

If $[L:F]$ is odd, (11) instead gives $2\dim_KW\le k-\delta$, or

$$
\delta\le\epsilon+2h-2\Delta.
$$

Combining this with (7), and setting $t=q-2$, gives $t\le2\Delta$ and $t\le\epsilon+2h-\Delta$. Adding the first inequality to twice the second proves $3t\le2\epsilon+4h$, which is (5). Odd $k=[L:K]$ makes $[L:F]$ odd for every intermediate field, proving (6).

## The actual canonical moving curve

Use the [coupled curve setup](coupled-curve-linear-deficit-bound.md#coupling-the-actual-subtheta-curve), with $h^0(A)=b+2$, $\deg A=3b+c_0$, $w=c_0+t\le s$, $b>5s$ and $k\ge\max\{24,6w\}$. That argument has already established all hypotheses above, as well as

$$
q\ge\frac k2+\frac{3\epsilon}2+3-w,
\qquad
h+\epsilon\le\frac{b-k+c_0+1}{2}.
\tag{12}
$$

The two stronger alternatives respectively yield

$$
\begin{array}{ll}
\delta\le z:&2k+\epsilon\le b+c_0+2w-1,\\[1mm]
\delta>z,\ [L:F]\text{ odd}:&
7k+13\epsilon\le4b+4c_0+6w-2.
\end{array}
\tag{13}
$$

These follow by substituting the upper bound for $h+\epsilon$ into (4) or (5), respectively, and comparing with the lower bound for $q$ in (12).

Consequently, failure of both numerical inequalities in (13) forces an actual intermediate map $C\to C_F$ of even degree, where $C_F$ is the smooth curve with function field $F$, and forces its product space $W$ to be totally isotropic over $F$. It does not force that even degree to be two, that the extension be Galois, or that $C_F$ have a bounded genus. The remaining case therefore has additional actual cover structure, but no bounded-volume conclusion is inferred from that structure alone.

## The odd-gonality source sector

There is an explicit source consequence when the actual canonical moving curve has odd gonality. Retain $V,c,d$ from the [coupled source theorem](coupled-curve-linear-deficit-bound.md), and put $s=d+12$. If $V\ge730$ and that gonality is odd, then

$$
\boxed{V\le\max\left\{
\left\lfloor\frac{100d+1176}{3}\right\rfloor,
\left\lfloor\frac{760d+7683}{22}\right\rfloor
\right\}.}
\tag{14}
$$

In particular an unbounded sequence within this sector satisfies

$$
\boxed{\limsup\frac cV\le\frac{179}{95},}
\qquad
c\ge2V-40\quad\Longrightarrow\quad V\le729.
\tag{15}
$$

Here the numerical Chern implication also assumes odd gonality whenever $V\ge730$; it is not an assertion about every minimum source.

To prove (14), first take the high-gonality case $b>5s$ and $k\ge\max\{24,6w\}$. Odd $k$ makes the extension degree in the second row of (13) odd. Either row implies

$$
7k\le4b+4c_0+6w-2.
$$

For the first row, multiply its weaker bound $2k\le b+c_0+2w-1$ by $7/2$ and use $b>5s\ge5w$; the difference from the displayed right side is $(b+c_0)/2-w+3/2>0$. For the second row, discard the nonnegative $13\epsilon$.

Use the two exact higher-Castelnuovo quotients in the coupled theorem. In its quotient-four case, the genus comparison gives

$$
9b\le12c_0+11w+70a-6.
$$

In its quotient-five case, odd parity gives
$\pi_2=\tfrac52k+15a-\tfrac52$, and hence

$$
22b\le20c_0+16w+210a-59.
$$

For $w\ge4$, substitute $a=w-2$ and $c_0\le w$. The resulting bounds are $b\le(93w-146)/9$ and $b\le(246w-479)/22$. Replacing $w$ by $s\ge12$, the second is the weaker bound, since their difference is $(168s-1099)/198>0$. If $w=2$ or $3$, the previous coupled estimate already gives $b\le29$, contrary to $b>5s$. Therefore $V\le3b+s$ gives

$$
V\le\frac{760s-1437}{22}
=\frac{760d+7683}{22}
$$

in the high-gonality case. In the low-gonality case, the actual pencil transfer gives $3V\le100s-24=100d+1176$. If $b\le5s$, the bound $V\le16s$ is smaller than this latter bound for $s\ge12$. These three cases prove (14).

For large $V$, $d=(2V-c)/4$. Dividing the two affine bounds in (14) along any unbounded sequence gives the larger asymptotic ratio $2-4/(380/11)=179/95$. Finally, $d\le10$ makes both entries of (14) at most $725$, contradicting $V\ge730$. This proves (15). The even-gonality source sector is still subject only to the unrestricted bound unless one of the stronger actual stabilizer conditions is independently known.
