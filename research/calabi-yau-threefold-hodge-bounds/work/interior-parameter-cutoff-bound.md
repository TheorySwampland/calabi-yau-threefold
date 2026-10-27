# Interior parameter cutoff bound

Date: 2026-10-27. Status: general restriction theorem and exact full-scheme attachment range, pending separate mathematical review. Every interior parameter cutoff below \(\sqrt{V/8}\) has precisely its known weighted contribution, even with other positive fixed components attached. The proof uses the entire orthogonal family of prefix Francia cycles and excludes a hypothetical restriction obstruction by the actual small-nef-cycle floor. The subsequent [all-height attachment theorem](interior-parameter-attachment-equality.md#result) proves the same quartic equality for every interior height, without this numerical threshold; the stronger general-section surjectivity proved here remains a separate conclusion.

## Result

Use the actual smooth canonical resolution, with

$$
K=K_\Sigma,\qquad V=K^2\ge730,\qquad
|K|=|M|+Z,\qquad a=KZ\le3V/10+6.
\tag{1}
$$

Let \(F\) be a full minimal Francia core with an external \(A_{N-1}\) chain disjoint from its support. Define

$$
B_j=F+R_1+\cdots+R_j\quad(0\le j<N),
\qquad
D_k=\sum_{j=0}^{k-1}B_j
=kF+\sum_{j=1}^{k-1}(k-j)R_j.
\tag{2}
$$

Suppose \(3\le k\le N\), \(D_k\le Z\), and

$$
V>8(k-1)^2.
\tag{3}
$$

Then a general line bundle \(G\) of the canonical multidegree on \(Z\) satisfies

$$
\boxed{
H^1(Z-D_k,G-D_k)=0,\qquad
H^0(Z,G)\twoheadrightarrow H^0(D_k,G|_{D_k}).
}
\tag{4}
$$

No character assumption is needed for (4). For the trivial-character case, write \(e=e_N\) for its actual parameter height and \(m\) for the positive fixed multiplicity. If

$$
2\le e<N,\qquad m>e,\qquad V>8e^2,
\tag{5}
$$

then the actual complete base-cluster length at this core satisfies

$$
\boxed{\ell_F\le e=b_F.}
\tag{6}
$$

Thus this row joins the exact attachment scopes of the [higher-core theorem](higher-core-base-cluster-bound.md#result) and the [no-contact theorem](isolated-core-and-first-cutoff.md#result). If every core is in one of those scopes or (5), the actual restriction is an isomorphism:

$$
\boxed{Q_4(R)\simeq\mathcal Q(Z)\simeq\mathcal Q(D),\qquad
q_4(R)=w,\qquad 2q_4(R)\le10+V-3r.}
\tag{7}
$$

All positive attachments are retained. This theorem does not treat endpoint overflow \(e_N=N<m\).

## An orthogonal projection of a generic obstruction

Put \(A=D_k\). The prefix calculation gives

$$
KB_j=1,\qquad B_iB_j=-\delta_{ij},\qquad
KA=k,\quad A^2=-k,\quad p_a(A)=1.
\tag{8}
$$

Also \(L=K+A\) is nef and big, \(L^2=V+k\), and \(LB_j=0\) for \(j<k\). These are numerical facts on the full core and its disjoint external chain; they do not require a global transverse parameter at height \(k\).

Suppose the first group in (4) is nonzero for general \(G\). Choose a coefficientwise minimal nonzero supporting cycle \(B\le Z-A\), and write

$$
b=KB,\quad c=B^2,\quad x_j=BB_j,\quad
n=AB=\sum_{j=0}^{k-1}x_j,\quad Q=\sum_{j=0}^{k-1}x_j^2,\quad t=c+Q.
\tag{9}
$$

The [generic obstruction calculation](isolated-core-and-first-cutoff.md#a-generic-restriction-obstruction-has-a-numerical-cost) gives

$$
h^0(B,\mathcal O_B)=1,\qquad
c\ge-b-2,\qquad c+2n\ge b+2.
\tag{10}
$$

The second inequality is obtained from the dimension of the Abel-divisor locus for its generically regular dual section. In particular the section's finite zero divisor has length \(c+n\).

Since every \(x_j\) is an integer, \(Q\ge n\). Consequently

$$
t=c+Q\ge c+n\ge\frac{b+c+2}{2}=p_a(B)\ge0.
\tag{11}
$$

The projected class \(B+\sum_jx_jB_j\) has square \(t\) and \(L\)-degree \(b+n\). Hodge index gives

$$
(V+k)t\le(b+n)^2.
\tag{12}
$$

## The obstruction has small canonical degree

For the actual cycle \(A+B\le Z\), put \(d=K(A+B)=k+b\). Equation (10) gives

$$
(A+B)^2=-k+c+2n\ge d-(2k-2).
\tag{13}
$$

Hodge index implies \(d-d^2/V\le2k-2\). The fixed-degree bound gives \(d\le a<V/2\). For \(k\ge3\), condition (3) implies \(V>(2k-1)^2\). If the integer \(d\) were at least \(2k-1\), monotonicity of \(x-x^2/V\) on this interval would contradict that inequality. Therefore

$$
d\le2k-2,\qquad b\le k-2.
\tag{14}
$$

Now \(Q=t-c\le t+b+2\), and \(n^2\le kQ\). Weighted Cauchy–Schwarz and (14) give

$$
\begin{aligned}
(b+n)^2
&\le(b+k)\left(b+\frac{n^2}{k}\right)\\
&\le(b+k)(t+2b+2)\\
&\le(2k-2)(t+2k-2).
\end{aligned}
\tag{15}
$$

If the integer \(t\) were positive, (12) and (15) would imply

$$
V\le4(k-1)^2+k-2=4k^2-7k+2,
\tag{16}
$$

contrary to (3). Thus \(t=0\).

## Equality produces an actual forbidden cycle

All inequalities in (11) are now equalities. Hence

$$
c=-b-2,\qquad Q=n=b+2,\qquad x_j\in\{0,1\}.
\tag{17}
$$

The regular dual section's zero divisor has length \(c+n=0\), so it is a unit. Since \(G\) has the multidegree of \(K\), this gives the componentwise numerical identity

$$
(A+B)C=0\qquad(C\subset\operatorname{Supp}B).
\tag{18}
$$

Set

$$
S=\sum_{x_j=1}B_j,\qquad P=B+S.
\tag{19}
$$

This is an actual effective cycle. It is connected: \(B\) is connected because \(h^0(\mathcal O_B)=1\), the selected prefix cycles have connected union, and every selected cycle meets \(B\) with intersection one. Direct calculation gives

$$
P^2=0,\qquad KP=b+n=2b+2\le2k-2,\qquad
PB_j=0\ (j<k),\qquad PB=0.
\tag{20}
$$

No nefness has yet been asserted. Condition (3) first gives \(2(KP)^2<V\). For every canonical-null prime \(R\), Hodge index yields

$$
(PR)^2\le\frac{2(KP)^2}{V}<1.
\tag{21}
$$

Thus \(PR=0\) on the entire null locus. In particular \(PF=0\) and the fact that \(F-E\) is null imply \(PE=0\).

Let \(C\) be another positive prime in \(B\). It is absent from \(A\), whose only positive prime is \(E\). Since \(A-S\) is effective, (18) gives

$$
PC=(A+B)C-(A-S)C\le0.
\tag{22}
$$

All other component terms in \(PB\) are already zero: they are \(E\) or null primes. Equation \(PB=0\) in (20) therefore forces equality in (22) for every such \(C\). Every component of \(P\) has degree zero against \(P\), and every outside prime meets this effective cycle nonnegatively. Hence \(P\) is nef.

Its primitive connected reduction is now an actual effective nef square-zero cycle of canonical degree at most \(2k-2<\sqrt{V/2}\). This contradicts the [primitive nef-cycle floor](atomic-nef-genus-two-cycle-exclusion.md#result) in the actual source. The hypothetical generic restriction obstruction is impossible, proving (4).

## A failed parameter layer cannot be a larger complete base cluster

Assume (5), and put \(k=e+1\). The inverse-Cartan inequalities for the actual fixed block give \(D_k\le Z\), since \(k\le\min(m,N)\). The proof of the [actual symbolic image](minimal-core-parameter-weight.md#the-weighted-divisor-has-a-trivial-dualizing-sheaf) gives \(R\sigma_*\mathcal O_{D_k}=\mathcal O_{F_k}\): the ideal valuations and the vanishing of the remaining finite cokernel use Euler characteristic zero on both curves, not a parameter at the failed height. The parameter theorem therefore yields

$$
h^0(D_k,\mathcal O_{D_k})=h^0(F_k,\mathcal O_{F_k})=e=k-1.
\tag{23}
$$

For any multidegree-zero line bundle \(P'\) on \(D_k\), each prefix layer contributes at most one section. As in the corrected filtration of the [first-cutoff proof](isolated-core-and-first-cutoff.md#restriction-onto-the-first-failed-parameter-layer), its tail degrees are zero except for degree \(-1\) on the last component; sections vanish along that tail and identify with \(H^0(F,P'|_F\otimes\mathcal T^j)\). Thus \(h^0(D_k,P')\le k\). Equality would give a global section nonzero on \(F\); it is a unit there and propagates along every rational component because \(P'\) has multidegree zero. It would trivialize \(P'\), contradicting (23). Hence

$$
h^0(D_k,P')\le k-1=e.
\tag{24}
$$

General nonspecialness gives \(h^0(D_k,G)=k\), and (4) supplies this entire section space from \(Z\). If the complete local base ideal \((x',t^{\ell_F})\) had \(\ell_F\ge k\), its restriction to \(D_k\) would be a Cartier length-\(k\) cut \(\zeta\). All \(k\) sections would vanish on it. The line \(G|_{D_k}(-\zeta)\) has multidegree zero and at least \(k\) sections, contradicting (24). This proves (6). The torsion-free base-ideal pencil and independent weighted quotient then give (7).

## The numerical cost outside the section-lifting range

An interior truncated height \(e_N<N\) outside the numerical range of this section-lifting theorem satisfies \(e_N\ge\sqrt{V/8}\). Since its actual weight is \(e_N\), the weighted adjoint budget forces

$$
V-3r\ge\sqrt{V/2}-10.
\tag{25}
$$

This numerical condition is not an existence assertion. It no longer marks an open quartic-equality branch: the [all-height attachment theorem](interior-parameter-attachment-equality.md#result) proves \(\ell_F\le e_N\) for every interior truncated height by restricting the structure-sheaf algebra to the degree-two test cycle. Endpoint overflow remains separate, including small \(N\): the next prefix divisor in (2) does not exist when \(k=N+1\).
