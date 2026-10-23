# A finite exceptional thickening for negative tangent classes

Date: 2026-10-23. Status: new consequence of the exact null HN budget and the minimum-selector ADE rank bound, pending separate mathematical review. Before any generic-moduli hypothesis, all negative tangent classes in the stated range are supported on one fixed exceptional thickening of order four. The final corollary combines the separate exceptional-support vanishing theorem with the HN quadratic to lower the weight cutoff in Chern-poor subranges.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold outside the fibred smooth-birational class. Let $H$ be an integral nef representative of the actual minimum positive integral movable volume, and write

$$
V=H^3\ge730,\qquad
0\le c=c_2(X)H\le2V+24,\qquad
r=h^0(X,H)=\frac{2V+c}{12}.
$$

Let $f:X\to Y$ be the full-ring ample-model contraction, with $H=f^*A$ for an ample Cartier divisor $A$. Put

$$
E_{\mathrm{red}}=\sum_{E\text{ an exceptional prime of }f}E.
$$

For $m\ge7$, every nonzero $\xi\in H^1(X,T_X(-mH))$ has the HN annihilator $D$ from the [nef-big theorem](nef-big-negative-tangent-annihilator.md). It satisfies

$$
\boxed{
0<D\le4E_{\mathrm{red}},\qquad
\sum_E\operatorname{mult}_E D\le14.
}
\tag{1}
$$

The second sum is over global prime divisors. The stronger bound by fourteen holds for the sum of all geometric coefficients in the transverse ADE cycles, before identifying nodes under monodromy.

Let $s$ be the section defining $4E_{\mathrm{red}}$. This one section, independent of $m$ and $\xi$, annihilates the whole group:

$$
\boxed{
s\,H^1(X,T_X(-mH))=0,
\qquad
H^1(X,T_X(-mH))
\simeq H^0\!\left(4E_{\mathrm{red}},
T_X(4E_{\mathrm{red}}-mH)|_{4E_{\mathrm{red}}}\right).
}
\tag{2}
$$

If there is no exceptional prime, the group is zero. No generic-moduli or irregularity hypothesis is used in (1)–(2). The coefficient bound four is sharp for the lattice constraints below; this does not assert existence of a corresponding HN determinant on a threefold.

## The transverse root-cycle budget

The [locally trivial cutoff calculation](nef-big-locally-trivial-weight-cutoff.md) combines the positive-prime degree floor with the HN quadratic: in the present numerical range and for $m\ge7$, every component of $D$ is exceptional. There is no divisor contracted to a point. The [exceptional curve rank theorem](minimum-selector-exceptional-curve-rank.md) gives

$$
\sum_iN_i\le5,\qquad
a_i:=A\Gamma_i\ge r-2,\qquad
\frac c{r-2}\le6+\frac{72}{V},
\tag{3}
$$

where $\Gamma_i$ are the singular curve centres and $N_i$ is the geometric transverse ADE rank. Their possible irreducible diagrams are $A_1,\ldots,A_5,D_4,D_5$.

Over a general point of $\Gamma_i$, write the transverse divisor cycle as

$$
Z_i=\sum_{v=1}^{N_i}n_{i,v}C_{i,v},
\qquad n_{i,v}\in\mathbf Z_{\ge0},
\qquad Q_i=n_i^t\mathsf C_i n_i,
\tag{4}
$$

where $\mathsf C_i$ is the positive ADE Cartan matrix. Coefficients are constant on each monodromy orbit. A general surface pulled back from a sufficiently large multiple of $A$ avoids all special points and meets $\Gamma_i$ in the corresponding degree many transverse slices. The intersection matrix on each slice is $-\mathsf C_i$, so

$$
-HD^2=\sum_i a_iQ_i.
\tag{5}
$$

No special-point contribution enters this pairing. The exact [null HN budget](nef-big-negative-tangent-annihilator.md#the-null-determinant) is

$$
c=\frac{\Delta(\mathcal F)H}{6}
+\frac23(-HD^2)+H[Z]_2,
$$

with all three terms nonnegative. Equations (3)–(5) imply

$$
\sum_iQ_i
\le\frac{-HD^2}{r-2}
\le\frac{3c}{2(r-2)}
\le9+\frac{108}{V}<10.
\tag{6}
$$

Every Cartan norm is an even nonnegative integer: its diagonal terms are $2n_v^2$ and each edge contributes $-2n_vn_w$. Hence

$$
\boxed{\sum_iQ_i\le8.}
\tag{7}
$$

In particular, the nonzero centre norms partition one of $2,4,6,8$. This uses the complete geometric diagram, not only its quotient by monodromy.

## The coefficient and total-height bound

For a positive-definite Cartan matrix $\mathsf C$, Cauchy–Schwarz in its quadratic form gives

$$
n_v^2\le (n^t\mathsf Cn)(\mathsf C^{-1})_{vv}.
\tag{8}
$$

For $A_\ell$, direct inversion of the tridiagonal Cartan matrix gives

$$
(\mathsf C^{-1})_{vv}
=\frac{v(\ell+1-v)}{\ell+1}\le\frac32
\qquad(\ell\le5).
$$

For $D_\ell$, number the chain $1,\ldots,\ell-2$ and attach the two fork leaves $\ell-1,\ell$ to node $\ell-2$. The inverse diagonal is

$$
1,2,\ldots,\ell-2,\frac\ell4,\frac\ell4.
$$

These are the squared lengths of the fundamental weights for the simple roots $e_j-e_{j+1}$, $j<\ell$, and $e_{\ell-1}+e_\ell$ in the Euclidean coordinate realization. For $D_4,D_5$ the largest entry is at most three. Equations (7)–(8) therefore give $n_v^2\le24$, hence $n_v\le4$. The $D_4$ vector $(2,4,2,2)$ has norm eight, showing the sharpness of four at the lattice level.

For the total geometric coefficient sum $h=\sum_{i,v}n_{i,v}$, the same inequality gives

$$
h^2\le\left(\sum_iQ_i\right)
\left(\sum_i\mathbf1^t\mathsf C_i^{-1}\mathbf1\right).
\tag{9}
$$

The second factor for $A_\ell$ is $\ell(\ell+1)(\ell+2)/12$; for $D_4$ and $D_5$ it is fourteen and thirty, respectively. Among direct sums of total rank at most five other than $D_5$, this factor is at most $35/2$, attained by $A_5$. Indeed the $A$-type expression is superadditive in the rank, while $D_4$ plus the only possible additional rank-one factor contributes $14+1/2<35/2$. Thus (7)–(9) give $h^2\le140$ and $h\le11$ in these cases.

For the remaining $D_5$ case, use the coordinate realization

$$
x\in\mathbf Z^5,\qquad \sum_jx_j\equiv0\pmod2,
\qquad Q=\sum_jx_j^2,
\qquad h=4x_1+3x_2+2x_3+x_4.
\tag{10}
$$

The final equality follows by expanding the simple roots in the preceding numbering. If $Q\le8$, every $|x_j|\le2$, and at most two coordinates have absolute value two. Two such coordinates use the entire square budget and give $h\le2(4+3)=14$. With only one, the other four have absolute value at most one, giving $h\le2\cdot4+3+2+1+0=14$. With none, $h\le10$. Therefore $h\le14$ in every case. The vector $n=(2,4,4,2,2)$, corresponding to $x=(2,2,0,0,0)$, has norm eight and height fourteen.

The coefficient of a global prime appears once on every node in its monodromy orbit. Thus identifying nodes can only decrease the total sum, proving (1).

## One annihilator for the whole group

For a nonzero class choose its HN divisor $D$. Because $D\le4E_{\mathrm{red}}$, multiplication by the section defining $4E_{\mathrm{red}}-D$ after multiplication by $d$ shows $s\xi=0$. The zero class is annihilated as well, so the statement holds on the entire vector space.

Every exceptional prime has $H^2$-degree zero. Consequently

$$
H^2(4E_{\mathrm{red}}-mH)=-mV<0,
$$

and nef-slope semistability of $T_X$ gives $H^0(X,T_X(4E_{\mathrm{red}}-mH))=0$. The divisor exact sequence identifies its connecting map with the kernel of multiplication by $s$, which is the whole group. This proves (2).

The result bounds the required thickening and the geometric coefficients. It does not bound special fibres, the genus of the ruling curve on an arbitrary representative, or the space of sections on this thickening. The separate generic-moduli argument is needed for vanishing.

## A lower-weight corollary on the general representative

Now choose the jointly general representative specified in [nef-big-negative-weight-uniform-vanishing.md](nef-big-negative-weight-uniform-vanishing.md), so that the smooth resolution of every nonmovable prime has irregularity at most one. The exceptional-support exclusion in that argument rules out every nonzero negative tangent class with a wholly exceptional HN annihilator, for every positive weight. Keep the other hypotheses of this note and put

$$
b=r-3=\frac{2V+c}{12}-3>0.
$$

For any integer $m\ge2$,

$$
\boxed{
m>\frac cb+\frac bV
\quad\Longrightarrow\quad
H^1(X,T_X(-mH))=0.
}
\tag{11}
$$

Indeed the stated inequality is $c<mb-b^2/V\le m^2V/4$, so the HN annihilator exists if the group is nonzero. Here $b\le V/3-1<mV/2$. If its degree $e$ were positive, the positive-prime floor would give $e\ge b$. Since $e<mV/2$ and $u\mapsto mu-u^2/V$ is strictly increasing on this interval, the HN quadratic would give

$$
c\ge me-\frac{e^2}{V}
\ge mb-\frac{b^2}{V},
$$

a contradiction. Thus the annihilator is exceptional and the cited exclusion applies. Criterion (11) gives a concrete improvement for weights two through six whenever the Chern ratio is small enough. For example, $c\le V/3$ already gives vanishing at $m=2$: the difference $2b-b^2/V-c$ decreases with $c$, and at $c=V/3$ equals $23V/1296-29/6-9/V>0$ for $V\ge730$.

This lower-weight statement uses the jointly general representative. The finite-thickening result (1)–(2) remains valid for arbitrary representatives satisfying the numerical and minimum-selector hypotheses.
