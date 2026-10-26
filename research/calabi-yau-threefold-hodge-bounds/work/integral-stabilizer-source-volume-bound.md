# Integral stabilizer dimension improves the source volume bound

Date: 2026-10-27. Status: new general minimum-source deduction, pending separate mathematical review. Reverse field expansion and integral dimension over the actual Petri stabilizer improve the unrestricted linear deficit coefficient from forty to thirty-five. The subsequent [trace-split cover theorem](trace-split-cover-source-bound.md) excludes its largest even configuration and improves the bound further. The argument here is retained as the integral-dimension step.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with no fibred smooth flop model. Let $H$ be its actual integral nef-big minimum positive integral movable-volume selector. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad
d=\max\left\{0,\frac{2V-c}{4}\right\}.
\tag{1}
$$

Then

$$
\boxed{
V\le\max\left\{
729,\ 
\left\lfloor\frac{100d+1176}{3}\right\rfloor,\
35d+359
\right\}.}
\tag{2}
$$

The number $d$ is an integer by the retained Riemann–Roch identity $(c-2V)/4=3h^0(H)-V$. In particular,

$$
\boxed{c\ge2V-40\ \Longrightarrow\ V\le729,}
\qquad
\boxed{\limsup_{V\to\infty}\frac cV\le\frac{66}{35}.}
\tag{3}
$$

Here the limsup means any unbounded-volume sequence of these minimum sources. For every $V\ge1026$, one also has

$$
\boxed{35c\le66V+1436.}
\tag{4}
$$

No odd-gonality assumption, free-selector assumption, or spinor presentation is imposed. The coefficient $179/95$, previously established only in the [odd-gonality sector](trace-rank-petri-stabilizer.md#the-odd-gonality-source-sector), is extended to every source by the subsequent trace-split theorem.

## Retained curve interface

For $V\ge730$, use the actual normal section and canonical moving curve from the [coupled source theorem](coupled-curve-linear-deficit-bound.md). Put $s=d+12$. Its data satisfy

$$
h^0(A)=b+2,\quad \deg A=3b+c_0,\quad
K_C=2A+D_0,\quad \deg D_0=2t_0,
\tag{5}
$$

$$
c_0\ge2,\quad t_0\ge0,\quad w=c_0+t_0\le s,\quad
g(C)=3b+w+1,\quad V\le3b+s,\quad \beta\le s-2.
\tag{6}
$$

Let $E$ be a gonality pencil, of degree $k$, and let $q=h^0(2E)$. The [linear pencil transfer](minimum-selector-linear-pencil-transfer.md) gives

$$
3V\le16k+4\beta.
\tag{7}
$$

If $b\le5s$, then $V\le16s$. If $b>5s$ but $k<\max\{24,6w\}$, then $k\le6s-1$, so

$$
3V\le100s-24.
\tag{8}
$$

It remains to treat

$$
b>5s,\qquad k\ge\max\{24,6w\}.
\tag{9}
$$

In this range the retained proof makes both the residual and doubled-pencil series birational. Write

$$
\epsilon=2h^0(A-E)+k-2b-4,\qquad \eta=k\bmod2.
\tag{10}
$$

Thus $\epsilon\ge0$ and $\epsilon\ge\eta$. The [reverse trace estimate](birational-residual-trace-petri-bound.md#actual-canonical-moving-curve) supplies

$$
2k+5\epsilon\le b+c_0+4w-3.
\tag{11}
$$

Set $a=\max\{2,w-2\}$ and $R=\lfloor k/2\rfloor-a$. The two exact higher-Castelnuovo alternatives already established in the coupled theorem are

$$
\begin{array}{c|c}
\text{quotient}&g(C)\le\pi_2\\ \hline
4&3k+10a+5\eta-6+\mu,\quad0\le\mu\le2,\\
5&\frac52k+15a+\frac{15}{2}\eta-10.
\end{array}
\tag{12}
$$

Their surface alternative would give gonality at most twenty-two and has already been excluded by (9). If $w=2$ or $3$, the retained bound $b\le29$ contradicts $b>5s\ge60$. Hence below $w\ge4$ and $a=w-2$.

## Quotient four

Substitute (11) into the first row of (12), retaining $\epsilon\ge\eta$. One obtains

$$
3b\le3c_0+10w+20a-23-5\eta+2\mu
\le33w-59.
\tag{13}
$$

Consequently

$$
V\le34s-59\le35s-61.
\tag{14}
$$

The last comparison uses $s\ge12$.

## Quotient five with small stabilizer or odd extension

Use the actual stabilizer $F$ of $W=TU$, with $\delta=[F:K]$, $N=[L:F]$, and $z$ the number of degree-minus-one summands of $\pi_*A$.

If $\delta\le z$, the [trace-stabilizer theorem](trace-rank-petri-stabilizer.md#the-actual-canonical-moving-curve) gives

$$
2k+\epsilon\le b+c_0+2w-1.
\tag{15}
$$

Inserting this into the second row of (12) yields

$$
7b\le5c_0+6w+60a-49+30\eta-5\epsilon
\le71w-144.
\tag{16}
$$

Thus $V\le(220s-432)/7<35s-61$.

If $\delta>z$ and $N$ is odd, the same retained theorem gives

$$
7k+13\epsilon\le4b+4c_0+6w-2.
\tag{17}
$$

The resulting comparison is

$$
22b\le20c_0+16w+210a-164+105\eta-65\epsilon
\le246w-544.
\tag{18}
$$

Hence $V\le(380s-816)/11<35s-61$. The parity of $N$, not of $k$, determines this case.

## Quotient five with even extension

Suppose $\delta>z$ and $N$ is even. Then $k=N\delta$ is even, so $\eta=0$. Put

$$
\alpha=\dim_F(FU).
\tag{19}
$$

The [integral stabilizer constraint](birational-residual-trace-petri-bound.md#integral-dimension-over-the-stabilizer) gives $N\ge6$, $2\le\alpha\le N/2-1$, and

$$
(\alpha-1)\delta\le w-1-\frac{3\epsilon}{2},
\qquad
b\ge2(N-\alpha)\delta-c_0-1+\epsilon.
\tag{20}
$$

The second row of (12), with $\eta=0$, gives

$$
3b\le\frac52N\delta+14w-41.
\tag{21}
$$

Combining the lower bound on $b$ in (20) with (21) and $c_0\le w$ proves

$$
(7N-12\alpha)\delta\le34w-76-6\epsilon.
\tag{22}
$$

The coefficient on the left is positive, since $\alpha\le N/2-1$.

We claim

$$
\boxed{k=N\delta\le8w-8.}
\tag{23}
$$

There are three exhaustive numerical cases.

* If $N\le8(\alpha-1)$, the first inequality in (20) gives $k\le8w-8-12\epsilon$.
* If $\alpha=2$ and $N>8(\alpha-1)$, evenness forces $N\ge10$. The decreasing function $N/(7N-24)$ is then at most $5/23$. Equation (22) gives $k\le(170w-380-30\epsilon)/23<8w-8$.
* If $\alpha\ge3$ and $N>8(\alpha-1)$, then $11N>48\alpha$. Hence $N/(7N-12\alpha)<4/17$, and (22) gives $k<(4/17)(34w-76-6\epsilon)<8w-8$.

This proves (23). It is precisely where the integral even extension degree is used: for $\alpha=2$, no degree strictly between eight and ten is possible.

Finally, (21) and (23) give

$$
3b\le34w-61,\qquad
\boxed{V\le35s-61.}
\tag{24}
$$

This closes the remaining high-gonality branch.

## Source conclusion

The low-section case $V\le16s$ is smaller than $35s-61$ for $s\ge12$. Together, (8), (14), (16), (18), and (24) prove

$$
V\le\max\left\{
\left\lfloor\frac{100s-24}{3}\right\rfloor,\ 35s-61
\right\}
\tag{25}
$$

whenever $V\ge730$. Substituting $s=d+12$ and adjoining $V\le729$ proves (2).

If $d\le10$, both terms in (25) are below $730$: at $d=10$ they are $725$ and $709$. This proves the first statement of (3), without a parity restriction.

For $d\le19$, (2) gives $V\le1025$. Thus $V\ge1026$ forces $d\ge20$, where

$$
35d+359-\frac{100d+1176}{3}=\frac{5d-99}{3}>0.
\tag{26}
$$

Consequently $V\le35d+359$ there. Since $d=(2V-c)/4>0$, rearrangement proves (4), and division along an unbounded sequence proves the second statement of (3).

## Remaining obstruction

The new argument supplies no absolute upper bound on $d$ or $V$. It sharpens the necessary Chern ratio for a hypothetical unbounded minimum-source sequence and extends the former odd-gonality near-high-Chern conclusion to every source. The universal Hodge bound and the construction of an admissible unbounded-Hodge sequence both remain open.

The potentially largest numerical branch has an even intermediate cover. The subsequent trace-split theorem uses its actual section bundle to exclude the degree-eight case, but does not turn an intermediate curve cover into a threefold map or fibration.
