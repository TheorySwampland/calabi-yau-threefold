# Euler defect along a quotient curve

Date: 2026-10-14. Status: an exact formula from motivic McKay correspondence, with an explicit local obstruction to a nonnegative special-point correction; pending independent review. The local example is not a compact residual-model counterexample.

## Result

Let $g:X\to Y$ be a projective crepant resolution of a projective complex threefold with Gorenstein quotient singularities everywhere. Write $e$ for ordinary topological Euler characteristic, using compact supports on nonproper strata. Let $C_i$ be the irreducible components of the one-dimensional singular locus, and let $\overline C_i\to C_i$ be their normalizations. Put

$$
g_i=g(\overline C_i),\qquad r_i=\operatorname{rank}(\text{generic transverse ADE type along }C_i).
$$

There is a finite set $P\subset\operatorname{Sing}Y$ containing all isolated singularities, all singular points of the reduced singular curve, and all points where its generic quotient or inertia-cover description changes. For $p\in P$, let $G_p\subset\operatorname{SL}_3(\mathbf C)$ be its local quotient group and let $k(G_p)$ be the number of conjugacy classes, including the identity. A branch at $p$ means a point of some $\overline C_i$ above $p$; branches of the same $C_i$ are counted separately. Define

$$
\delta_p=k(G_p)-1-\sum_{\text{branches of }C_i\text{ at }p}r_i.
\tag{1}
$$

Then

$$
\boxed{e(X)-e(Y)=\sum_i r_i(2-2g_i)+\sum_{p\in P}\delta_p.}
\tag{2}
$$

The raw defect $\delta_p$ need not be nonnegative. Its exact correction is

$$
\boxed{\delta_p+R_p=2a_p\ge0,}
\tag{3}
$$

where $R_p$ is the ramification contribution of the one-dimensional inertia covers defined below, and $a_p$ counts conjugacy classes in $G_p$ with zero-dimensional fixed space and age one. Thus

$$
\boxed{e(X)-e(Y)=\sum_i r_i(2-2g_i)-\sum_{p\in P}R_p+2\sum_{p\in P}a_p.}
\tag{4}
$$

Already among three-dimensional Gorenstein quotient germs admitting projective crepant resolutions, one special point can have $\delta_p=-m$ for any $m\ge1$.

## Inertia cover and local count

Use the smooth canonical Deligne–Mumford stack $\mathcal Y\to Y$, with trivial stabilizer over the smooth locus and no reflections. Its existence for quotient singularities is given by [Yasuda, Lemma 4.29](https://arxiv.org/pdf/math/0110228#page=32). The Cartier canonical bundle makes each local stabilizer a subgroup of $\operatorname{SL}_3(\mathbf C)$.

Every nonidentity element of such a stabilizer has fixed-space dimension zero or one. A one-dimensional fixed space has age one. If the fixed space is zero-dimensional, then

$$
\operatorname{age}(h)+\operatorname{age}(h^{-1})=3,
$$

so inversion pairs its age-one and age-two conjugacy classes.

Let $T_\alpha$ be the coarse curves of the connected one-dimensional components of the nonidentity inertia of $\mathcal Y$. Each $T_\alpha$ is a smooth projective curve and maps finitely onto the normalization of one $C_i$. Denote this map by

$$
f_\alpha:T_\alpha\longrightarrow\overline C_i.
$$

At a general point of $C_i$, the stabilizer is a finite subgroup $H_i\subset\operatorname{SL}_2(\mathbf C)$. Its nonidentity conjugacy classes number $k(H_i)-1=r_i$. Consequently the covers above $\overline C_i$ have total degree $r_i$. They encode the permutation of these labels around the singular curve; they need not split into degree-one covers.

For each $p\in P$, define

$$
R_p=\sum_{\alpha}\ \sum_{\substack{q\in T_\alpha\\q\mapsto p}}\bigl(e_q(f_\alpha)-1\bigr).
\tag{5}
$$

The inner sum runs over points of $T_\alpha$ mapping to $p$ under $T_\alpha\to\overline C_i\to Y$, and $e_q(f_\alpha)$ is the ramification index. Each local branch contributes its own ramification sum. Let $b_p$ be the number of these points, counted without ramification multiplicity. The degree count gives

$$
b_p=\sum_{\text{branches at }p}r_i-R_p.
\tag{6}
$$

In a local chart $[\mathbf C^3/G_p]$, the inertia is the disjoint union of $[(\mathbf C^3)^h/C_{G_p}(h)]$ over conjugacy classes $[h]$. Each class with a fixed line gives one point above $p$ on a one-dimensional inertia curve. Each class with zero-dimensional fixed space gives a zero-dimensional inertia component. The latter classes number $2a_p$ by inversion. Therefore

$$
k(G_p)-1=b_p+2a_p.
\tag{7}
$$

Equations (1), (6), and (7) prove (3). In particular an isolated quotient point, where there are no curve branches, contributes $\delta_p=2a_p$. Zero-dimensional inertia components can also occur at a special point on the singular curve.

## Euler calculation

The motivic McKay transformation rule, applied with constructible support, identifies the Euler characteristic of a crepant resolution with the sum of the ordinary Euler characteristics of the coarse inertia components. See [Yasuda, Corollary 4.3 and Theorem 4.19](https://arxiv.org/pdf/math/0312115#page=49). The identity component contributes $e(Y)$; the nonidentity curve components contribute $e(T_\alpha)$; the zero-dimensional components contribute $2a_p$. Hence

$$
e(X)-e(Y)=\sum_\alpha e(T_\alpha)+2\sum_{p\in P}a_p.
\tag{8}
$$

These are ordinary Euler characteristics of the coarse inertia spaces. No stabilizer-order weighting is used. In particular the same correspondence with support at a point gives

$$
e\bigl(g^{-1}(p)\bigr)=k(G_p).
\tag{9}
$$

Riemann–Hurwitz applied to all $f_\alpha$ gives

$$
\sum_\alpha e(T_\alpha)=\sum_i r_i(2-2g_i)-\sum_{p\in P}R_p,
$$

which proves (4), and then (2). Alternatively, over $C_i^\circ=C_i\setminus P$ the ADE fibre has Euler characteristic $r_i+1$. Euler integration of the fibre, followed by (9), gives (2) directly. Monodromy does not change the Euler characteristic of a locally trivial fibre family; it enters when its open base is replaced by a compact normalization cover.

The total ramification $\sum_pR_p$ is even by Riemann–Hurwitz. Individual $R_p$ and $\delta_p$ can be odd. Enlarging $P$ by a generic curve point adds $R_p=a_p=\delta_p=0$.

## Dihedral example

Fix $m\ge1$, put $n=2m+1$, and let $\zeta$ be a primitive $n$th root of unity. Let $G$ be the dihedral group of order $2n$ generated on $\mathbf C^3$ by

$$
r(x,y,z)=(\zeta x,\zeta^{-1}y,z),\qquad
s(x,y,z)=(y,x,-z).
$$

Both generators have determinant one, and $srs=r^{-1}$. Thus $V=\mathbf C^3/G$ is a Gorenstein quotient threefold. It has a smooth crepant resolution projective over $V$: [Bridgeland–King–Reid, Theorem 1.2](https://arxiv.org/pdf/math/9908027#page=4), together with the projectivity of the Hilbert–Chow morphism on page 2.

The invariant ring is generated by

$$
a=xy,\qquad b=x^n+y^n,\qquad c=z(x^n-y^n),\qquad d=z^2,
$$

with the single relation

$$
V=\{c^2=d(b^2-4a^n)\}\subset\mathbf A^4.
\tag{10}
$$

Indeed invariants under $r$ are generated by $xy,x^n,y^n,z$ with $x^ny^n=(xy)^n$; the involution exchanges $x^n,y^n$ and negates $z$, giving precisely the displayed invariant generators and relation.

The singular locus has two branches at the origin:

* The axis $a=b=c=0$ has generic stabilizer $\langle r\rangle$ and transverse type $A_{n-1}=A_{2m}$.
* The cusp $c=d=0$, $b^2=4a^n$, has generic stabilizer of order two and transverse type $A_1$.

All involutions are conjugate because $n$ is odd. The remaining nonidentity conjugacy classes are the $m$ pairs $\{r^j,r^{-j}\}$, so

$$
k(G)=m+2,\qquad
\delta_0=(m+2)-1-(2m+1)=-m.
\tag{11}
$$

The normalization cover explains the entire negative defect. Along the $A_{2m}$ axis, the quotient coordinate is $d=z^2$. The $2m$ nonidentity cyclic labels are paired by inversion, producing $m$ degree-two local inertia covers, each ramified once at the origin. The $A_1$ branch has one label and no additional ramification after normalizing the cusp. Thus

$$
R_0=m.
$$

Every nonidentity element of $G$ fixes a line: rotations fix the $z$-axis, and each involution has eigenvalues $1,-1,-1$. Hence $a_0=0$, and (3) reads $-m+m=0$.

Thus a special point joining just two ADE branches can have an arbitrarily negative raw defect. This phenomenon persists with quotient singularities and a smooth projective-over-affine crepant resolution. It cannot be removed by counting only isolated quotient points or by treating every special-point contribution as nonnegative.

## Application to the residual model

Under the numerical-dimension-two, nonsemiample hypotheses of [the canonical reflexive Euler obstruction](canonical-reflexive-euler.md#result), assume additionally that $Y$ has quotient singularities everywhere. That result gives ordinary $e(Y)=0$. Formula (4) then computes the smooth resolution cost exactly:

$$
e(X)=\sum_i r_i(2-2g_i)-\sum_pR_p+2\sum_pa_p.
\tag{12}
$$

Combining this with its coherent identity, for $\mathcal R_j=R^jg_*\Omega_X^1$, gives

$$
\chi(Y,\mathcal R_1)-\chi(Y,\mathcal R_2)
=\sum_i r_i(1-g_i)-\frac12\sum_pR_p+\sum_pa_p.
\tag{13}
$$

This is an exact signed formula. The dihedral family rules out a nonnegative or uniformly bounded raw special-point defect based only on local quotient and ADE data. A bound still needs independent global control of the weighted curve genera, inertia-cover ramification, or the coherent side of (13).

The example is affine, with its resolution projective over that affine target. It does not construct a compact Calabi–Yau threefold satisfying the residual divisor hypotheses, and it does not disprove a global uniform rank bound. Simple connectedness of the smooth resolution alone does not trivialize the local system on $C_i\setminus P$: its monodromy need not factor through the fundamental group of $X$.
