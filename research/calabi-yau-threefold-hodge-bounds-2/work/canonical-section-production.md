# Descent from canonical support on a disjoint blowup

Date: 2026-10-28. Starting state: 54d1800. Status: new actual integral descent and a nef indecomposability theorem in the stated birational model class; pending separate mathematical review. Both nef-big conditions are verified on the produced smooth model. The primitive-trace and overlapping-centre cases remain open.

## Result

Retain the attained invariant

$$
\mu_{\rm adj}(X)=\min L^3,
\qquad L\text{ and }A=L-K_T\text{ integral, nef and big},
\tag{1}
$$

over smooth projective $T$ birational to the strict projective Calabi–Yau threefold $X$. Put $\nu=L^3$ and $\omega=A^3$. The [small-cube note](adjoint-small-volume.md) leaves $\omega\le728$ and locates the section surplus on the full effective canonical divisor $K_T^\Omega$. The results here apply without that upper bound for $\omega$.

Assume that $T$ is a simultaneous blowup of pairwise disjoint smooth connected curves and distinct points on a smooth projective Calabi–Yau model $X_0$. The trace of $L$ is allowed to be arbitrary. Then:

* If that integral trace is numerically divisible by $t\ge3$, there is an explicitly constructed admissible smooth pair $(T',L')$ with

    $$
    \boxed{(L')^3\le\frac{(2t-1)^2}{t^3}\nu\le\frac{25}{27}\nu.}
    \tag{2}
    $$

* For a point-only presentation and every $t\ge2$, the stronger bound is

    $$
    \boxed{(L')^3\le\frac{3t-1}{2t^3}\nu\le\frac5{16}\nu.}
    \tag{3}
    $$

* For $t=2$, if all curve centres have genus at most one, the construction gives $(L')^3\le3\nu/8$. A failure of descent in the remaining case requires a genus-at-least-two centre with odd adjoint weight $s\ge13$ satisfying the explicit inequality (25) below.
* At a minimum with this disjoint presentation, there is no decomposition

    $$
    \boxed{A=P+Q,\qquad
    P\text{ integral nef-big},\quad
    Q\text{ integral nef},\quad Q\not\equiv0.}
    \tag{4}
    $$

The last assertion follows from another actual contraction of canonical support, with an admissible smaller class. It is a proved property in this model class, not an application of the original Calabi–Yau selector's atomicity.

## The canonical section space for a point presentation

First suppose that $\pi:T\to X_0$ blows up only distinct points. Write

$$
L=\pi^*D-\sum_j(r_j-2)F_j,\qquad
A=\pi^*D-\sum_jr_jF_j,\qquad r_j\ge2.
\tag{5}
$$

Here $K_T^\Omega=2\sum_jF_j$, and $r_j\ge2$ follows from nefness of $L$ on lines in $F_j\simeq\mathbf P^2$. The source trace $D$ is nef: every curve has a strict transform, and the exceptional coefficients of $L$ are nonnegative. It is big as well.

The order interval $r_j-2\le\operatorname{ord}_{p_j}<r_j$ has length

$$
\ell\bigl(\mathfrak m_{p_j}^{r_j-2}/\mathfrak m_{p_j}^{r_j}\bigr)
=\binom{r_j+2}{3}-\binom{r_j}{3}=r_j^2.
\tag{6}
$$

Equivalently, the two layers of $\mathcal O_{2F_j}(L)$ are $\mathcal O_{\mathbf P^2}(r_j-2)$ and $\mathcal O_{\mathbf P^2}(r_j-1)$. They have no positive cohomology. Since $L-K_T=A$ is nef-big, vanishing and the exact sequence along $K_T^\Omega$ give

$$
\boxed{
h^0(T,L)-h^0(T,A)=\sum_jr_j^2-h^1(T,A).
}
\tag{7}
$$

The whole ambient canonical section space has dimension $\sum_jr_j^2$; its extendable subspace is the left side of (7). Meanwhile,

$$
\boxed{\nu-\omega=\sum_j\bigl(r_j^3-(r_j-2)^3\bigr).}
\tag{8}
$$

Thus the same local weights govern the section surplus and the canonical volume charge. The operation below rescales these actual vanishing orders and contracts the exceptional planes for which the rescaled adjoint would otherwise fail nefness.

## A nef source trace after an allowed flop

For the mixed presentation, write the curve exceptional divisors as $E_i$ and the point exceptional divisors as $F_j$. If the trace is numerically $tH$, then

$$
\begin{aligned}
L&\equiv t\pi^*H-\sum_i(s_i-1)E_i-\sum_j(r_j-2)F_j,\\
A&\equiv t\pi^*H-\sum_i s_iE_i-\sum_jr_jF_j,
\qquad s_i\ge1,\quad r_j\ge2.
\end{aligned}
\tag{9}
$$

The class $H$ is integral. Numerical equivalence suffices: all produced divisors are integral Cartier, and admissibility and the objective depend on their numerical classes.

The trace $H$ is nef on every curve other than possibly the finitely many centres $C_i$. Suppose $d=HC_i<0$, and put $s=s_i$. The normal degree is $n=2g(C_i)-2$, and nefness on the exceptional surface gives

$$
A^2E_i=s(2td-sn)\ge0.
\tag{10}
$$

Therefore $g(C_i)=0$. Write $N_{C_i/X_0}=\mathcal O(a)\oplus\mathcal O(-2-a)$. The two quotient sections of $\mathbf P(N_{C_i/X_0}^*)$ give

$$
td\ge s\max\{a,-2-a\}.
$$

Since $d<0$, both normal summands must be negative. Hence this is a $(-1,-1)$ curve.

Run a projective $H$-directed MMP, flopping centres in the same contracted ray together. The trace is big because pushforward retains all sections of multiples of the big divisor $L$. Choose a sufficiently small effective klt rational divisor numerically proportional to that trace and run its MMP with scaling. Every negative curve is among the disjoint centres, so every step consists of the stated ordinary flops. The coefficient calculation below shows that the only remaining negative curves are untouched centres. The process is therefore finite, remains smooth and projective, and leaves the common blowup $T$ unchanged. The effective big MMP and directed-flop framework are those in [Birkar–Cascini–Hacon–McKernan, Corollary 1.4.1 and Corollary 1.4.2](https://arxiv.org/pdf/math/0610203#page=10) and [Kawamata, *Flops connect minimal models*](https://arxiv.org/abs/0704.1013).

On the common exceptional quadric, the new adjoint weight is

$$
s^+=s+td\ge1,
\tag{11}
$$

where the inequality is precisely nefness of $L$ on the other ruling. The new source trace has degree $-d>0$ on the flopped curve. All remaining curves have nonnegative trace degree: take their strict transforms on $T$ and use the nonnegative new exceptional coefficients. Thus, after these explicit model changes, $H$ is nef and big. The centres remain pairwise disjoint, the source remains a smooth Calabi–Yau threefold, and (9) still holds with the new curve weights. From now on use this presentation.

## Integer rounding and the retained centre

Put $h=H^3$. At a curve centre retain the blowup exactly when

$$
q_i=\left\lfloor\frac{s_i}{t}\right\rfloor\ge2;
$$

at a point centre retain it exactly when

$$
q_j=\left\lfloor\frac{r_j}{t}\right\rfloor\ge3.
$$

Let $T'$ be the blowup of the source at this retained subset, and let $f:T\to T'$ contract the other disjoint exceptional divisors. Define

$$
\begin{aligned}
A'&=\pi'^*H-\sum_{i\ {m retained}}q_iE_i'
-\sum_{j\ {m retained}}q_jF_j',\\
L'&=A'+K_{T'}^\Omega
=\pi'^*H-\sum_{i\ {m retained}}(q_i-1)E_i'
-\sum_{j\ {m retained}}(q_j-2)F_j'.
\end{aligned}
\tag{12}
$$

These are actual integral Cartier divisors on a smooth projective model.

Both nef tests can be checked on $T$. Outside the exceptional support, $f^*A'-A/t$ is effective exceptional, so its intersection with a curve is nonnegative. On a curve exceptional divisor put $\xi=\mathcal O_E(1)=-E|_E$. Its relevant restrictions lie between

$$
p^*(H|_C)quad\text{and}\quad
p^*(H|_C)+\frac st\xi=A|_E/t.
$$

Both endpoints are nef; the first uses $HC\ge0$. Every retained coefficient $q$, and then $q-1$, is in the interval $[0,s/t]$. The restrictions are therefore nef convex combinations. A dropped centre has coefficient zero. On a point exceptional plane the restrictions have the nonnegative degrees $q$ and $q-2$, or degree zero after contraction. This proves nefness of both $A'$ and $L'$.

Moreover $f^*A'-A/t$ is effective and both classes are nef, so

$$
(A')^3\ge\omega/t^3>0.
\tag{13}
$$

Hence $A'$ is big, and $L'=A'+K_{T'}^\Omega$ is big as well. The pair (12) is admissible without any freeness or section-atomicity assumption.

## The volume estimate

For a curve centre put

$$
d_i=HC_i\ge0,\qquad n_i=2g(C_i)-2,\qquad
G_i(z)=3d_i z^2-n_i z^3,\qquad x_i=s_i/t.
$$

Its contribution to the original canonical gap is

$$
\delta_i=t^3\bigl(G_i(x_i)-G_i(x_i-1/t)\bigr).
\tag{14}
$$

For a point put $\delta_j=r_j^3-(r_j-2)^3$. The disjoint blowup identities give

$$
\nu=\omega+\sum_i\delta_i+\sum_j\delta_j.
\tag{15}
$$

Set

$$
u_i=\max\{\lfloor s_i/t\rfloor-1,0\},\qquad
v_j=\max\{\lfloor r_j/t\rfloor-2,0\}.
$$

The produced cube is exactly

$$
\boxed{
(L')^3=\frac\omega{t^3}
+\sum_i\bigl(G_i(x_i)-G_i(u_i)\bigr)
+\sum_j\left((r_j/t)^3-v_j^3\right).
}
\tag{16}
$$

All gap terms in (15) are nonnegative. For curves, (10) says $n_i x_i\le2d_i$, so $G_i$ is nondecreasing on $[0,x_i]$.

For a point, write $x=r/t$ and $a=x-v$. Integrality gives

$$
2/t\le a\le3-1/t.
$$

The expression $[x^3-(x-a)^3]/a=3x^2-3xa+a^2$ is decreasing in $a\in[0,x]$. Comparing $a$ with $2/t$ proves

$$
x^3-v^3\le\frac{3t-1}{2t^3}\delta_j.
\tag{17}
$$

For a curve, put $a=x-u$ and $b=1/t$. Then

$$
b\le a\le2-1/t.
$$

If $n\le0$, $G$ is convex on $[0,x]$. Its average slope over the longer interval $[x-a,x]$ is no greater than that over $[x-b,x]$. Thus

$$
G(x)-G(u)\le\frac{2t-1}{t^3}\delta_i
\qquad(g(C_i)\le1).
\tag{18}
$$

If $n>0$, then $d>0$ and $0<n\le2d/x$. The inequality

$$
G(x)-G(x-a)\le(a/b)^2\bigl(G(x)-G(x-b)\bigr)
\tag{19}
$$

is affine in $n$, so it suffices to check $n=0$ and $n=2d/x$. The first follows from the preceding convexity argument. At the second endpoint the two differences are respectively

$$
da^2(3-2a/x),\qquad db^2(3-2b/x),
$$

which prove (19) since $a\ge b$. Consequently

$$
G(x)-G(u)\le\frac{(2t-1)^2}{t^3}\delta_i.
\tag{20}
$$

Equations (15)–(20) prove (2)–(3). The coefficient $(2t-1)^2/t^3$ is decreasing for $t\ge2$ and is $25/27<1$ at $t=3$. When $t=2$ and all curves have genus at most one, the largest coefficient is $3/8$ from (18). Every stated inequality therefore gives a strict descent in the objective.

## The exact twice-divisible remainder

Take $t=2$. Every point has residual contribution at most $5\delta_j/16$, every genus-at-most-one curve at most $3\delta_i/8$, and every even-weight curve at most $\delta_i/2$ by (19). A curve of weight one contributes $\delta_i/8$.

It remains to consider a curve with $n>0$ and odd $s\ge3$. Here $u=(s-3)/2$. Its original gap and its new contribution $R=G(s/2)-G(u)$ are

$$
\begin{aligned}
\delta&=(12s-6)d-(3s^2-3s+1)n,\\
R-\delta&=\frac{(15s^2+3s-19)n-(60s+6)d}{8}.
\end{aligned}
\tag{21}
$$

Nefness retains the additional condition

$$
0<n\le\frac{4d}{s}.
\tag{22}
$$

If every $R-\delta\le0$, (16) gives $(L')^3<\nu$ because its first term is $\omega/8$ rather than $\omega$. Thus failure of descent requires a curve with $R>\delta$. Combining (21) and (22) forces

$$
s>38/3.
\tag{23}
$$

Equivalently, with $\eta=4d-sn\ge0$,

$$
R-\delta=
\left(\frac34-\frac{19}{2s}\right)d
-\frac{15s^2+3s-19}{8s}\eta.
\tag{24}
$$

Therefore an attained minimum whose trace is twice an integral class can survive this construction only if some retained-presentation curve satisfies

$$
\boxed{
g(C)\ge2,\quad s\text{ odd},\quad s\ge13,\quad
(15s^2+3s-19)n>(60s+6)d,
\quad sn\le4d.
}
\tag{25}
$$

These are necessary conditions. They do not produce such a centre or prove that the global sum in (16) fails to descend when one occurs.

## An actual repair for a nef decomposition

Suppose, in the same disjoint model class, that $A=P+Q$ as in (4). Apply the source-orientation argument to the trace of $P$. A trace-negative curve is again $(-1,-1)$; its new exceptional weight is nonnegative by nefness of $P$. After the directed flops, the trace $D_P$ is nef on the smooth Calabi–Yau source, while $T$, $P$, $Q$, and $K_T^\Omega$ remain unchanged.

Write

$$
P=\pi^*D_P-\sum_i p_iE_i-\sum_jp_jF_j,
\qquad p_i,p_j\in\mathbf Z_{\ge0}.
$$

Contract exactly the curve exceptional divisors with $p_i=0$ and the point exceptional divisors with $p_j\le2$. Let $f:T\to T_P$ be that smooth blowdown, and put

$$
P_P=f_*P,\qquad L_P=P_P+K_{T_P}^\Omega.
\tag{26}
$$

The trace and convex-combination argument used for (12) proves that $P_P$ is nef-big and $L_P$ is nef. For a retained curve, the weight changes from $p_i\ge1$ to $p_i-1\ge0$; for a retained point it changes from $p_j\ge3$ to $p_j-2\ge1$. Bigness follows from the effective canonical summand. Thus (26) is admissible.

On the common model the exact difference is

$$
\boxed{
L-f^*L_P
=Q+\sum_{i\ {m dropped}}E_i
+\sum_{j\ {m dropped}}(2-p_j)F_j.
}
\tag{27}
$$

The right side is pseudoeffective, and both $L$ and $f^*L_P$ are nef-big. Moreover $L^2Q>0$: a Kodaira decomposition $L\equiv\epsilon B+G$ with $B$ ample and $G\ge0$ gives $L^2Q\ge\epsilon^2B^2Q>0$. Expanding the cube difference in (27) consequently yields

$$
L^3-(L_P)^3\ge L^2Q>0.
\tag{28}
$$

This contradicts attained minimality and proves (4). The contraction of the low-weight canonical components is essential: simply declaring $P+K_T$ nef on the original model would be false.

## A normalization of the minimum

There is a useful simplification beyond the disjoint presentation. Among all minimizers choose one maximizing the positive integer $A^3\le L^3$.

If a smooth point blowdown $f:T\to S$ has $L=f^*H$, then $A_S=H-K_S$ is nef by the strict-transform curve test, and

$$
A=f^*A_S-2E,\qquad A_S^3=A^3+8.
$$

It is therefore an admissible pair with the same objective and a larger adjoint cube. Such a blowdown is absent from the chosen representative.

For a smooth curve blowdown with $L=f^*H$, write $p=(H-K_S)C$ and $n=\deg N_{C/S}$. If $p\ge0$, the same curve test proves that $A_S=H-K_S$ is nef, and

$$
A=f^*A_S-E,\qquad A_S^3-A^3=3p-n\ge p\ge0.
$$

The first inequality uses $A^2E=2p-n\ge0$. Equality of the two positive cubes is impossible: two nef-big classes differing by a nonzero effective divisor cannot have equal cube, by the equality case of the [big-nef Khovanskii–Teissier inequality](https://arxiv.org/abs/math/0608260). Thus this admissible blowdown also strictly increases $A^3$ and is absent.

For either blowdown, $h^0(L)$ is unchanged and $H^0(A)$ injects into $H^0(A_S)$, so the canonical section surplus weakly decreases. This is a normalization, not a decrease of $\mu_{\rm adj}$. A smooth curve blowdown can fail the adjoint test only at $p<0$, which requires $K_SC>HC\ge0$. Singular contractions introduce further Cartier and smoothness conditions.

## Remaining boundary

The operations prove trace primitivity in the simultaneous-point sector, exclude trace divisibility by at least three in the disjoint curve-and-point sector, and impose (25) on a possible twice-divisible survivor. They also prove the genuine nef indecomposability (4) on these models.

For a primitive point trace, (7)–(8) still leave the square-weight sum $\sum r_j^2$ and upper-jet superabundance $h^1(T,A)$ uncontrolled. Neither small $\omega$ nor the complete-system result on a smooth Calabi–Yau source supplies an integral nef summand or a new admissible extraction from that high-jet subsystem.

Disjointness is used in the restriction test, the cube identity, and the smooth contraction of precisely the discarded centres. On successive or overlapping blowups, rounding can violate the nef restriction on an older exceptional surface. No extension to those models, bound for the remaining canonical section surplus at an arbitrary minimum, or unrestricted Hodge bound is asserted.
