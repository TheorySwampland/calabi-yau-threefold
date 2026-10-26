# Birational residual series sharpen the trace Petri bound

Date: 2026-10-27. Status: new curve deduction, pending separate mathematical review. Birationality of the residual series allows the field-expansion argument to run with the two factors exchanged. The resulting estimate does not require the doubled pencil itself to be birational. When that additional birationality holds, integral dimensions over the actual stabilizer further constrain the even-degree branch.

## Result

Let $C$ be a smooth connected complex projective curve, let $K_C=2A+D_0$ with $D_0\ge0$, and let $E$ be a complete free pencil of degree $k$. Suppose that the complete moving part of $|A-E|$ is birational. Retain the notation of the [function-field Petri theorem](gonal-function-field-linear-petri-bound.md):

$$
n=h^0(A-E),\qquad q=h^0(2E),\qquad
\epsilon=2n+k-2h^0(A),
\qquad
h=\dim\frac{H^0(A)}{H^0(E)H^0(A-E)}.
\tag{1}
$$

For $\pi:C\to\mathbf P^1$ defined by $E$, split

$$
\pi_*A=\bigoplus_i\mathcal O(a_i),\qquad
p=\#\{a_i\ge0\},\qquad z=\#\{a_i=-1\}.
\tag{2}
$$

Then

$$
\boxed{4(q-2)\le k+\epsilon+2h+2z
\le k+3\epsilon+2h.}
\tag{3}
$$

In particular, this is available before any separate proof that $|2E|$ is birational. The fixed divisor of $|A-E|$ is allowed.

## Reverse field expansion

Put $K=\mathbf C(\mathbf P^1)$ and $L=\mathbf C(C)$. Trivialize $A$ generically and form the actual spaces

$$
T=\operatorname{span}_K\{\beta/u^2:\beta\in H^0(2E)\},\qquad
U=(\pi_*A)_{\ge1,\eta},\qquad W=TU,
\tag{4}
$$

where $u\ne0$ is a section of $E$. The established splitting argument gives

$$
\dim_KT=q-2,\qquad \dim_KU=p-h,\qquad
U\subset W\subset(\pi_*A)_{\ge-1,\eta}\ne L,
\tag{5}
$$

$$
k=2p+\epsilon,\qquad 0\le z\le\epsilon.
\tag{6}
$$

The generic span of $H^0(A-E)$ is exactly $U$: each positive summand of $\pi_*A$ is generated generically after twisting by $\mathcal O(-1)$, and the other summands have no sections. Choose a nonzero actual section $u_0\in H^0(A-E)$. Birationality of the moving series therefore implies

$$
K(U/u_0)=L.
\tag{7}
$$

Removing the fixed divisor does not change any section ratio.

The [field-expansion lemma](gonal-function-field-linear-petri-bound.md#a-function-field-expansion-lemma), applied with generating factor $U/u_0$ and other factor $T$, gives

$$
\boxed{\dim_KU\le2\bigl(\dim_KW-\dim_KT\bigr).}
\tag{8}
$$

Only (7), $T\ne0$, and $W\ne L$ are required here. In particular, $K(T)=L$ is unnecessary. The external input remains the separable stabilizer form of Kneser's theorem, recorded in [Bachoc–Serra–Zémor, arXiv:1510.01354v2, page 2 after Theorem 2](https://arxiv.org/pdf/1510.01354v2#page=2).

The generic trace form

$$
B(x,y)=\operatorname{Tr}_{L/K}(\lambda xy),\qquad\lambda\ne0,
\tag{9}
$$

is nondegenerate. Its restriction to $(\pi_*A)_{\ge0,\eta}\times(\pi_*A)_{\ge-1,\eta}$ is zero. Consequently $B|_W$ has rank $\rho\le z$. Its radical is contained in $W^\perp$, and hence

$$
\dim_KW-\rho\le k-\dim_KW,\qquad
2\dim_KW\le k+\rho.
\tag{10}
$$

Combining (8) and (10) gives $2(q-2)+(p-h)\le k+\rho$. Substituting (6) yields the sharper version

$$
4(q-2)\le k+\epsilon+2h+2\rho,
\tag{11}
$$

which proves (3).

## Actual canonical moving curve

Retain the [coupled curve setup](coupled-curve-linear-deficit-bound.md#coupling-the-actual-subtheta-curve):

$$
h^0(A)=b+2,\quad \deg A=3b+c_0,\quad
\deg D_0=2t_0,\quad w=c_0+t_0\le s,\quad s\ge12,
\tag{12}
$$

$$
c_0\ge2,\qquad b>5s,\qquad
k\ge\max\{24,6w\}.
\tag{13}
$$

The retained argument establishes residual birationality, $h^0(A-2E)\ge2$, and

$$
q\ge\frac k2+\frac{3\epsilon}{2}+3-w,\qquad
h+\epsilon\le\frac{b-k+c_0+1}{2}.
\tag{14}
$$

Comparison with (3) now gives

$$
\boxed{2k+7\epsilon-2z\le b+c_0+4w-3,}
\qquad
\boxed{2k+5\epsilon\le b+c_0+4w-3.}
\tag{15}
$$

Also $\epsilon\equiv k\pmod2$, directly from (1). This parity belongs to the section count; it does not impose odd gonality.

## Integral dimension over the stabilizer

Suppose additionally that $|2E|$ is birational, as already established in (13). Let

$$
F=\{x\in L:xW\subset W\},\qquad
\delta=[F:K],\qquad N=[L:F],\qquad k=N\delta,
\tag{16}
$$

$$
\alpha=\dim_F(FU),\qquad \tau=\dim_F(FT),\qquad
m=\dim_FW.
\tag{17}
$$

Both generating properties imply $\alpha,\tau\ge2$. Indeed, $\alpha=1$ would put every ratio of elements of $U$ in $F$, contradicting (7); $\tau=1$ would give $T\subset F$, since $1\in T$. The field $F$ is proper because $W$ is nonzero and proper.

The product of the two $F$-spans is $W$, whose stabilizer over $F$ is exactly $F$. Kneser's theorem over $F$ gives

$$
\boxed{\alpha+\tau-1\le m.}
\tag{18}
$$

If $\delta>z$, the [trace-rank divisibility theorem](trace-rank-petri-stabilizer.md#rank-divisibility-of-the-restricted-trace-form) makes $W$ totally isotropic for the nondegenerate $F$-valued trace form. Therefore

$$
\alpha+\tau-1\le m\le\left\lfloor\frac N2\right\rfloor.
\tag{19}
$$

Thus $N\ge6$, and an even extension of degree two or four cannot occur in this branch.

For even $N$, (14), (17), and (19) imply the two useful integral constraints

$$
\boxed{(\alpha-1)\delta\le w-1-\frac{3\epsilon}{2},}
\qquad
\boxed{b\ge2(N-\alpha)\delta-c_0-1+\epsilon.}
\tag{20}
$$

For the first, use $\tau\le N/2+1-\alpha$ and $\tau\delta\ge q-2$. For the second, use

$$
\alpha\delta\ge\dim_KU
=\frac{k-\epsilon}{2}-h
\ge k-\frac{b+c_0+1}{2}+\frac\epsilon2.
\tag{21}
$$

These are actual function-field constraints. They retain the integer $\alpha$ and the extension degree $N$, rather than replacing both by real dimension inequalities. Their [source-volume consequence](integral-stabilizer-source-volume-bound.md) is independent of the parity of the original gonality.
