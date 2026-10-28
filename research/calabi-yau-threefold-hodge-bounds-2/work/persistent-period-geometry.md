# Global BCOV bound for a compact smoothing curve

Date: 2026-10-28. Status: new synthesis of published BCOV and Arakelov formulas, with the finite-cover descent and stated consequences derived below; pending independent review. The unrestricted Hodge bound remains unresolved.

A compact smoothing curve controls the entire node inventory, including the long circuits invisible to controlled local coalescence. Let a non-isotrivial family of strict Calabi–Yau threefolds have smooth projective total space, compact base curve of genus $g$, and $s$ singular fibres. Put $\ell=2g-2+s$, and write $(\rho,h)=(h^{1,1},h^{2,1})$ for a smooth fibre. If every singular fibre has only isolated rational singularities, then its total Milnor number satisfies

$$
\boxed{M\le
\pi\ell\bigl(h+2\sqrt h+2\bigr)
\bigl(12+\max\{\rho-h,0\}\bigr)+6sh.}
$$

No unipotent-monodromy hypothesis is needed for this bound. If every singular fibre is nodal, the last term can be omitted, and $M$ is exactly the total number of nodes. The additional input is the global complexity $\ell$ of an actual compact smoothing curve; no polarization degree occurs in the estimate.

## Family hypothesis

Let $f:\mathcal Y\to C$ be a surjective flat projective morphism from a smooth connected projective fourfold to a smooth connected projective curve. Its smooth fibres are connected complex projective threefolds with trivial canonical bundle and $H^1(\mathcal O)=H^2(\mathcal O)=0$. Let $S\subset C$ be the finite set of singular values, $U=C\setminus S$, and assume the family over $U$ is non-isotrivial.

Set

$$
s=|S|,\qquad \ell=2g(C)-2+s,\qquad
\rho=h^{1,1}(Y),\quad h=h^{2,1}(Y),\quad
\chi=2(\rho-h),
$$

for a smooth fibre $Y$. We will obtain $\ell>0$ from the Arakelov inequality. A projective polarization exists on the family, but neither its degree nor its Hilbert polynomial is bounded or used.

For the main theorem assume that each singular fibre is normal and has only isolated rational singularities. Since it is a Cartier hypersurface in the smooth total space, it is Gorenstein; rationality is equivalent to canonical singularities here. Let $\mu_s$ be the sum of the local hypersurface Milnor numbers on the fibre over $s$, and put $M=\sum_{s\in S}\mu_s$. Several singularities on the same fibre are allowed.

The nodal case satisfies these hypotheses. Smoothness of the total space then makes the map a holomorphic Morse function at each node, so its local parameter has order one. This is the transversality required for the coefficient “number of nodes divided by six.” The estimate does not apply that coefficient to a ramified nodal germ whose total space is singular.

Relative minimality is not an additional hypothesis for the formulas used below. It appears in a different semistable intersection formula and is not being imported from there.

## Published input

Write

$$
a_s=\lim_{t\to s}\frac{\log\tau_{\mathrm{BCOV}}(Y_t)}{\log|t-s|^2}
$$

for the BCOV logarithmic slope. Its normalization is unchanged throughout this note.

[Liu–Xia, Theorem 3.4 and Theorem 4.1, arXiv:1801.06281v2](https://arxiv.org/pdf/1801.06281v2) imply, when the local monodromies are unipotent,

$$
\sum_s a_s=p+\frac{\chi}{12}w,
\qquad
0<2w\le p\le2\pi\ell C(h),
\qquad C(h)=(\sqrt h+1)^2+1.
$$

Here $w=\deg\mathcal H^{3,0}_e$ and $p=3\deg\mathcal H^{3,0}_e+\deg\mathcal H^{2,1}_e$ are degrees of the canonical Deligne extensions. Their Corollary 3.7 gives $a_s=\#\operatorname{Sing}(Y_s)/6$ for nodal fibres. These statements allow multiple nodes in a fibre and do not require relative minimality.

[Eriksson–Freixas i Montplet–Mourougane, Corollary 7.7(2), arXiv:1809.05452v2](https://arxiv.org/pdf/1809.05452v2) gives, for a fibre with isolated rational singularities,

$$
a_s=\frac{\mu_s}{6}-\alpha_s^{1,2}.
$$

Their definition (4.4) uses the lower logarithm of the semisimple monodromy, with angles in $(-1,0]$. Therefore

$$
\boxed{0\le\alpha_s^{1,2}\le h.}
$$

Indeed, $\alpha_s^{1,2}$ is the sum of $h=\dim\operatorname{Gr}_{F_\infty}^{1}H^3$ numbers in $[0,1)$. In the nodal case it is zero. This finite-monodromy term is retained; rational singularities alone do not justify dropping it.

## Finite-cover descent

The Liu–Xia inequalities can be used without assuming unipotent monodromy on the original curve, provided their degrees are interpreted after a finite cover and divided by its degree. No cover-degree factor survives in the bound.

Choose a finite connected étale cover $U'\to U$ on which every peripheral monodromy is unipotent. Such a cover can be obtained from the kernel of the integral monodromy representation modulo $3$. To see why it works, write a peripheral power in that kernel as $I+3A$, with $A$ integral. If a root of unity $\zeta$ is an eigenvalue, then $(\zeta-1)/3$ is an algebraic integer all of whose conjugates have absolute value at most $2/3$. Its norm forces it to be zero. Thus every eigenvalue is $1$.

Compactify to $\pi:C'\to C$ of degree $d$. This cover is branched only over $S$. Put $S'=\pi^{-1}(S)$. Logarithmic Riemann–Hurwitz gives

$$
2g(C')-2+|S'|=d\ell.
$$

Normalize the base-changed family and resolve its total space projectively, with the resolution an isomorphism over $U'$. The result has smooth projective total space and the same smooth fibres over $U'$. Its actual singular-value set is contained in $S'$, so its actual logarithmic base degree is at most $d\ell$. The BCOV slope at a point $s'$ over $s$ equals $e_{s'}a_s$, where $e_{s'}$ is the ramification index: the BCOV invariant of the smooth fibre is pulled back, and $\log|t|^2=e_{s'}\log|t'|^2+O(1)$. A modification confined to the special fibre does not change this coefficient.

Consequently

$$
\sum_{s'\in S'}a_{s'}=d\sum_{s\in S}a_s.
$$

Apply the unipotent formulas on $C'$, and divide by $d$. With $w=w'/d$ and $p=p'/d$, one obtains

$$
\boxed{\sum_s a_s=p+\frac{\chi}{12}w,
\qquad0<2w\le p\le2\pi\ell C(h).}
$$

These normalized quantities are also the corresponding Hodge-form integrals on $U$, so their values do not depend on the chosen cover. They need not be integral on the original curve. This proves the required form of the BCOV–Arakelov estimate for quasi-unipotent monodromy. In particular, non-isotriviality forces $\ell>0$.

## Global Milnor estimate

**Theorem.** Under the family hypothesis and isolated-rational-singularity assumption,

$$
\boxed{M\le\pi\ell C(h)
\bigl(12+\max\{\rho-h,0\}\bigr)+6sh.}
$$

**Proof.** Sum the local BCOV formula:

$$
M=6\sum_s a_s+6\sum_s\alpha_s^{1,2}
=6p+\frac{\chi}{2}w+6\sum_s\alpha_s^{1,2}.
$$

Because $w\le p/2$, $w>0$, and $\alpha_s^{1,2}\le h$,

$$
M\le\left(6+\frac{\max\{\chi,0\}}4\right)p+6sh.
$$

Substitute $p\le2\pi\ell C(h)$ and $\chi=2(\rho-h)$.

Since $s=\ell-2g(C)+2\le\ell+2$, a bound involving only $\ell$ and the smooth-fibre Hodge numbers is

$$
\boxed{M\le
\ell\left[\pi C(h)\bigl(12+\max\{\rho-h,0\}\bigr)+6h\right]+12h.}
$$

In particular, if $\rho\le A$, $h\le H$, and $\ell\le L_0$, then

$$
M\le\pi L_0 C(H)(12+A)+6(L_0+2)H.
$$

For a completely nodal family all $\alpha_s^{1,2}=0$, so the sharper bound is

$$
\boxed{N_{\mathrm{total}}\le
\pi\ell C(h)\bigl(12+\max\{\rho-h,0\}\bigr).}
$$

If $\chi\le0$, this simplifies to $N_{\mathrm{total}}\le12\pi\ell C(h)$. An integer bound can be obtained by taking a ceiling.

## Consequence for the persistent relation quotient

Let one fibre $Z$ of the compact family have $N$ nodes and a smooth projective small crepant resolution $X\to Z$. Let $Y$ be a nearby smooth fibre, and write

$$
q=h^{2,1}(Y)-h^{2,1}(X),\qquad
r=h^{1,1}(X)-h^{1,1}(Y)=N-q.
$$

The relation kernel $K\subset\mathbb Q^N$ and its persistent quotient $K/K_{\le F(q)}$ are those of [circuit-relation-budget.md](circuit-relation-budget.md). The global estimate bounds $N$ itself, so it bounds every circuit support and the number of coordinates required to describe that quotient. It does not require the quotient to vanish or to be generated by local coalescences.

Put

$$
P=\pi\ell C(h)\bigl(12+\max\{\rho-h,0\}\bigr)+6sh,
$$

where $(\rho,h)$ are the Hodge numbers of $Y$. Then $N\le M\le P$, and

$$
\boxed{r\le P-q,\qquad
h^{1,1}(X)+h^{2,1}(X)\le\rho+h+P-2q.}
$$

In the completely nodal case remove $6sh$ from $P$. This supplies a global condition controlling long circuits without bounding a chosen polarization or the normalized integral monodromy determinant.

Conversely, if the marked fibre contains a circuit of rank $R$, then $N\ge R+1$. A completely nodal compact completion must satisfy

$$
\boxed{\ell\ge
\frac{R+1}{\pi C(h)\bigl(12+\max\{\rho-h,0\}\bigr)}.}
$$

For an isolated-rational completion the corresponding estimate is

$$
\boxed{\ell\ge
\frac{\max\{R+1-12h,0\}}
{\pi C(h)\bigl(12+\max\{\rho-h,0\}\bigr)+6h}.}
$$

Thus bounded smooth-fibre Hodge numbers and unbounded circuit rank force unbounded compactification complexity in this class of completions. The lower bound concerns an actual complete curve, not the number of local parameters of the smoothing germ.

## Arbitrary boundary and the negative contribution

The same argument can retain boundary fibres outside the isolated-rational class. Keep smooth projective total space and non-isotriviality, but define

$$
E_-:=\sum_{s\text{ outside the counted nodal fibres}}\max\{-a_s,0\}.
$$

The finite-cover descent still gives the global BCOV–Arakelov identity. Since a nodal fibre contributes its node count divided by six,

$$
\boxed{N_{\mathrm{nodal}}\le
\pi\ell C(h)\bigl(12+\max\{\rho-h,0\}\bigr)+6E_-.}
$$

For isolated rational boundary fibres, the proved bound $\max\{-a_s,0\}\le\alpha_s^{1,2}\le h$ recovers an explicit error term. The subsequent [Kulikov boundary theorem](kulikov-boundary-charge.md) proves that $a_s\ge0$ for projective semistable Kulikov germs with smooth total space and simple normal crossings central fibre: the stratum expression $12a_s=\chi(D^{(2)})-6Q$ equals the sum of nonnegative Euler characteristics of the double-surface complements. The same sign descends when such a model exists after finite base change and agrees with the original smooth fibres. Thus this boundary class contributes zero to $E_-$. General semistable germs without the stated Kulikov condition retain the explicit negative allowance.

## Missing production statement

The theorem is conditional on a compact completion with controlled $\ell$, smooth total space, and the stated boundary type or negative-slope budget. A local smoothing disk does not supply any of those global bounds. Algebraizing and compactifying a germ can introduce more singular values, a base of higher genus, or boundary fibres outside the isolated-rational class. Resolving a total space can also change the special-fibre type; the finite-cover argument above deliberately uses the general BCOV identity after such a resolution rather than treating the new fibres as nodal.

The remaining geometric target is a uniformly controlled compact completion of suitable transition smoothings, or another construction that bounds $\ell$ and $E_-$. This is distinct from the already inherited theorem for ancestors of a bounded algebraic endpoint family. The present argument begins with endpoint Hodge data and an explicit global smoothing-curve condition. It provides no universal completion or endpoint-production theorem.
