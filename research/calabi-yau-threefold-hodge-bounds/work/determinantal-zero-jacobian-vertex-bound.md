# Determinantal zero-Jacobian vertex bound

Batch-thirty-eight extension: [the free-spinor valuation theorem](free-spinor-nonplane-valuation-bound.md) removes the initial-row hypothesis for the qualitative bound, allowing arbitrary two-by-four presentations and arbitrarily deep Rees valuations. It gives the larger general constant C(48,91,125); this note retains its sharper C(48,133) in the initial-row subclass. A new weighted family has nonplane charge m(m+1).

## Status

This note treats finite rank-six quadric vertices whose Plücker coordinates are the maximal minors of a two-by-four matrix with projectively full-rank initial rows. It computes the local spinor defect and the complete exceptional charge, including the first six-generated zero-Jacobian example. Combined with the global spinor inequality and the [finite-center numerical envelope](finite-center-numerical-envelope-bound.md), the computation gives a qualitative degree bound for a mixture of these vertices and arbitrary finite complete-intersection vertices. The subsequent [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md) supplies the required three-dimensional image automatically.

These are new deductions pending independent mathematical review. The note does not classify all zero-Jacobian ideals, and the constant below is not a bound for the unrestricted Calabi–Yau class.

## Setting

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbb Z[H]$, where $H$ is primitive and very ample. Set $d=H^3$ and assume $c_2(X)H\ge2d$. Six independent sections of $H$ satisfy the Plücker quadratic equation and have finite base scheme $Z$. Resolve their projection to $Q^4=\operatorname{Gr}(2,4)$ by the normalized blowup $\pi:Y\to X$, and write

$$
I\mathcal O_Y=\mathcal O_Y(-D),\qquad
L=\pi^*H-D,\qquad f:Y\to T\subset Q^4.
$$

The [primitive finite-base projection theorem](finite-base-primitive-projection-dimension.md) gives $\dim T=3$. Thus $T\in|\mathcal O_{Q^4}(A)|$ with $A\ge2$, and

$$
V=L^3=2Ae\ge4,\qquad e=[\mathbb C(X):\mathbb C(T)].
\tag{1}
$$

At each base point allow either an arbitrary complete-intersection ideal, as in the [previous local calculation](arbitrary-complete-intersection-vertex-spinor-bound.md), or the following determinantal presentation over $R=\mathbb C[[x,y,z]]$:

$$
M=\begin{pmatrix}u_1&u_2&u_3&u_4\\v_1&v_2&v_3&v_4\end{pmatrix},
\qquad s_{ij}=u_iv_j-u_jv_i.
\tag{2}
$$

For positive integers $a,b$, require $u_i\in\mathfrak m^a$ and $v_i\in\mathfrak m^b$, and require the degree-$a$ and degree-$b$ initial rows to have rank two at every point of $\mathbf P^2$. Local spinor frame changes and interchange of the two rulings are allowed. Put $h=a+b$.

The initial-rank condition is stronger than the assertion that $I_2(M)$ is primary. All minors have order at least two, so this is a zero-Jacobian subclass.

## Local theorem

Let $N_p$ be the sum of the two spinor defect lengths, and let $\mu_p=e(I_p,R)$ be the Samuel multiplicity. For (2),

$$
\boxed{
N_p=(a+b)(a^2+b^2),\qquad
\mu_p=(a+b)^3,\qquad
\Delta_p:=\mu_p-N_p=2ab(a+b).
}
\tag{3}
$$

There is exactly one exceptional prime on the normalized blowup over $p$. It is $F\simeq\mathbf P^2$, with

$$
\operatorname{ord}_F(I)=h,\qquad L|_F=\mathcal O_{\mathbf P^2}(h).
\tag{4}
$$

Its image in $Q^4$ is a nonplane surface. Consequently its entire charge $hL^2F=h^3$ belongs to $\mu_{\mathrm{np}}$.

### Spinor complex

Put $U=M^{\mathsf T}$ and choose the fixed invertible alternating matrix $J$ of size two. Up to a sign, the Plücker matrix is $P=UJM$. Its complementary alternating matrix is $P^\#$. Since the maximal-minor ideal has grade three, the Buchsbaum–Rim complex is exact:

$$
0\longrightarrow R^2\xrightarrow{U}R^4
\xrightarrow{P^\#}R^4\xrightarrow{M}R^2
\longrightarrow Q\longrightarrow0,
\qquad Q=\operatorname{coker}M.
\tag{5}
$$

The end maps differ from the displayed ones only by fixed changes of basis. In particular,

$$
\ker P=\ker M=\operatorname{im}P^\#,
\qquad
\ker P^\#=\operatorname{im}U\simeq R^2.
$$

Under the latter identification, $\operatorname{im}P$ is $\operatorname{im}(JM)$. The two spinor homologies are therefore $0$ and $Q$, so $N_p=\operatorname{length}Q$. This identifies the relevant module; it does not replace it by the colength of the maximal-minor ideal without proof.

For the homogeneous initial matrix, with $S=\mathbb C[x,y,z]$, the graded version of (5) is

$$
0\to S(-2a-b)\oplus S(-a-2b)
\to S(-a-b)^4\to S^4
\to S(a)\oplus S(b)\to Q_0\to0.
\tag{6}
$$

Exactness and these shifts are the rank-two instance of the Buchsbaum–Rim complex recorded in [Failla–Flores–Peterson, §2, equation (2)](https://arxiv.org/pdf/1803.10337#page=2). Hence

$$
\operatorname{Hilb}(Q_0;t)
=\frac{t^{-a}+t^{-b}-4+4t^{a+b}-t^{2a+b}-t^{a+2b}}{(1-t)^3}.
\tag{7}
$$

The numerator and its first two derivatives vanish at $1$. Its third derivative gives

$$
\operatorname{length}Q_0
=-\frac16\left.\frac{d^3}{dt^3}
\bigl(t^{-a}+t^{-b}-4+4t^{a+b}-t^{2a+b}-t^{a+2b}\bigr)\right|_{t=1}
=(a+b)(a^2+b^2).
\tag{8}
$$

The same length holds for the nonhomogeneous matrix (2). Give the free modules in its Buchsbaum–Rim complex the shifts in (6). The associated graded complex is exactly (6), which is exact in positive homological degree. Successively lifting each initial syzygy then proves strictness of the differentials: subtract the lift of an initial boundary to increase the filtration order, and iterate in the complete local ring. Thus the associated graded cokernel is $Q_0$. Completion preserves finite lengths, so this also proves the assertion for the uncompleted local ring.

### Blowup and surface image

On the ordinary point blowup $\widetilde X=\operatorname{Bl}_{\mathfrak m}\operatorname{Spec}R$, divide the two pulled-back rows by the local equations of $aE$ and $bE$. Their restrictions to $E\simeq\mathbf P^2$ are the two initial rows. The rank hypothesis implies that their maximal minors generate the unit ideal near $E$. It follows that

$$
I\mathcal O_{\widetilde X}=\mathcal O_{\widetilde X}(-hE).
\tag{9}
$$

The resulting map to the ordinary blowup of $I$ is an isomorphism away from $E$. Its restriction to $E$ has pullback of the projective hyperplane bundle equal to $\mathcal O_E(h)$, so it is finite. The whole map is therefore proper and quasi-finite, hence finite. Since $\widetilde X$ is normal and the map is birational, it is the normalization of that blowup. This proves (4), and the multiplicity formula gives $\mu_p=h^3$.

The map $E\to\operatorname{Gr}(2,4)$ has universal subbundle pullback

$$
S_E\simeq\mathcal O_E(-a)\oplus\mathcal O_E(-b),
\qquad 0\to S_E\to\mathcal O_E^4\to Q_E\to0.
$$

For $\eta=c_1(\mathcal O_E(1))$, its two Schubert degrees are

$$
c_2(S_E^*)=ab\eta^2,
\qquad c_2(Q_E)=(a^2+ab+b^2)\eta^2.
\tag{10}
$$

Both are positive. On either ruling plane of $Q^4$, one of these two classes restricts to zero. A finite map onto a plane would therefore contradict (10). The exceptional image is nonplanar, proving the remaining local assertion.

## Global charge bound

Write $N=\sum_pN_p$, $\mu=\sum_p\mu_p$, and $\Delta=\mu-N$. For a complete-intersection point, the accepted local calculation gives $\Delta_p=0$ and no nonplane charge. For a determinantal point, (3) gives $\Delta_p>0$. Thus $\mu\ge N$ in the present mixed subclass by a local computation.

The global two-spinor Riemann–Roch and integral Cohen–Macaulay Serre-curve argument gives

$$
k=\frac{d-N}{4}>0\quad\Longrightarrow\quad k\le12.
\tag{11}
$$

Here its positivity hypothesis holds because $d-N=V+\Delta>0$. Equation (11) is the integral Cohen–Macaulay curve argument in the [general finite-vertex linkage note](arbitrary-finite-vertex-spinor-linkage-bound.md). That companion also obtains $\mu_p-N_p=2\operatorname{length}(C_E\cap C_F)_p\ge0$ for arbitrary finite vertices; the present subclass has its own explicit local proof. Together with (1),

$$
V+\Delta=4k\le48,\qquad 0\le\Delta\le44.
\tag{12}
$$

Only the following unordered positive pairs can occur:

| $(a,b)$ | $\Delta_p=2ab(a+b)$ | $\mu_p=(a+b)^3$ |
| --- | ---: | ---: |
| $(1,1)$ | $4$ | $8$ |
| $(1,2)$ | $12$ | $27$ |
| $(1,3)$ | $24$ | $64$ |
| $(2,2)$ | $32$ | $64$ |
| $(1,4)$ | $40$ | $125$ |

Indeed, at fixed $h=a+b$, $ab\ge h-1$, so (12) implies $2h(h-1)\le44$ and $h\le5$; the pair $(2,3)$ already costs $60$.

If $(1,4)$ occurs, the remaining defect budget is at most $4$, and the nonplane charge is at most $125+8=133$. If it does not occur, every remaining row has $\mu_p/\Delta_p\le8/3$, so the total charge is at most $\lfloor44\cdot8/3\rfloor=117$. Consequently

$$
\boxed{\quad 0<V\le48,\qquad \mu_{\mathrm{np}}\le133.\quad}
\tag{13}
$$

The finite-center numerical envelope now gives

$$
d\le C(48,133),\qquad
h^{1,1}(X)+h^{2,1}(X)\le38C(48,133).
\tag{14}
$$

The last step uses the previously established very-ample Hodge estimate. Neither normality of $T$ nor rationality of the normalized blowup is required by that envelope. Its constant is qualitative.

## Basic example

Take

$$
M=\begin{pmatrix}x&y&z&0\\0&x&y&z\end{pmatrix}.
\tag{15}
$$

The rows have rank two everywhere on $\mathbf P^2$. Its minors generate $\mathfrak m^2$, although one coordinate is $y^2-xz$ rather than $y^2$. Thus

$$
N_p=4,\qquad\mu_p=8,\qquad\Delta_p=4.
$$

The exceptional map is the Veronese surface, up to a linear change of its six coordinates, and its charge is $8$. This is a genuine six-generated non-complete-intersection, zero-Jacobian local example. The calculation in `tmp/batch36-determinantal.m2` confirms the ideal, cokernel length, and Betti ranks $(2,4,4,2)$; the proof above is independent of that computation.

## Why total charge is the wrong general target

Dropping the projectively full-rank initial-row condition permits unbounded total multiplicity with fixed spinor excess. For $n\ge3$, consider

$$
M_n=\begin{pmatrix}x&y&z^{n-1}&0\\0&x&y&z\end{pmatrix},
\qquad
I_n=(x^2,xy,xz,y^2,yz,z^n).
\tag{16}
$$

The cokernel has generators $e,f$ and relations

$$
xe=0,\qquad ye+xf=0,\qquad z^{n-1}e+yf=0,\qquad zf=0.
$$

A vector-space basis is $e,ze,\ldots,z^{n-1}e,ye,f$. To verify independence, define $x,y,z$ on this vector space by the four relations and zero on the remaining products; the actions commute and give the inverse presentation. Hence $N_p=n+2$. The quotient $R/I_n$ has basis $1,x,y,z,\ldots,z^{n-1}$ and the same length, but that equality is separately computed here.

The compact Newton faces have primitive inward weights $(1,1,1)$ and $(n-1,n-1,1)$, with ideal orders $2$ and $n$. Their exceptional images are respectively the cubic scroll defined by $x^2,xy,xz,y^2,yz$, and the plane defined by $xz,yz,z^n$. The first map is the conic system through one point of $\mathbf P^2$, which has degree $3$ on its point blowup. The second has dense coordinates $x/z^{n-1},y/z^{n-1}$, so has covering degree one onto the plane. Thus the two charges are $6$ and $n$:

$$
\mu_p=n+6,\qquad \Delta_p=4,\qquad \mu_{\mathrm{np},p}=6.
\tag{17}
$$

One can also obtain the multiplicity directly from monomial lattice counting. With $r=x+y$ in exponent space, the lower Newton boundary is $z=n-(n-1)r$ on $0\le r\le1$ and $z=2-r$ on $1\le r\le2$. Six times the complementary volume is

$$
6\left(\int_0^1r[n-(n-1)r],dr+\int_1^2r(2-r),dr\right)=n+6.
$$

The finite calculations for $3\le n\le8$ in `tmp/batch36-determinantal-family.m2` check the two colength formulas; (16)–(17) hold for every $n\ge3$. This family shows why a general inequality bounding $\mu$ only by $\mu-N$ cannot work. Its unbounded part is planar, which is precisely the part handled by the global envelope.

## Remaining direction

The useful next local target is a bound for the nonplane part of the exceptional charge in terms of the spinor excess, allowing arbitrary finite Plücker ideals. The homogeneous initial-row theorem supplies one concrete case and the family (16) distinguishes this target from a false total-multiplicity bound. The projection-dimension issue is settled by the subsequent finite-base theorem. Treating positive-dimensional vertices and obtaining a suitable low-rank quadric remain separate global problems.
