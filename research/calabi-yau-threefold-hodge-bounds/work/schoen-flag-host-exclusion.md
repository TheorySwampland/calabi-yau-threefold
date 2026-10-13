# Complete first-successor exclusion for the flag host

Research date: 2026-10-14. The deductions and exact calculation below are new, pending independent mathematical review. They continue [the flag-host construction](schoen-three-block-flag-host.md) and use the previously established [Schoen block classification](schoen-flop-small-transition.md).

The smooth CICY 6013 flag-incidence family is **not deformation-equivalent to a first small-transition successor obtained after arbitrary smooth projective deformations of the Schoen source and projective flops**. The calculation first excludes every generic minimal-model label, and the accepted birational–deformation transport theorem extends that exclusion to the whole source class. This is an unmarked integral-topological obstruction, stronger than a mismatch between the displayed bicubic contractions. It does not exclude reaching the host after a flop or another transition following the first smoothing.

## Exhaustion by three blocks

For a smoothable block target write its block dimensions as $(a_i,b_i)$, with every $a_i,b_i\geq2$, and put

\[
a=\sum_i a_i\leq9,\qquad b=\sum_i b_i\leq9,
\qquad N=\sum_i a_i b_i,\qquad r=a+b-k.
\]

The first-successor Hodge pair is $(19-r,19+N-r)$. The pair $(4,31)$ therefore requires $r=15$, $N=27$, and $a+b=15+k\leq18$. Thus $k\leq3$.

For $k=1$, $a+b=16$ and $a,b\leq9$ give $ab\geq63$, contradicting $N=27$. For $k=2$, the totals are $(a,b)=(8,9)$ up to exchange. Writing $a_1=x\in\{2,\ldots,6\}$ and $b_1=y\in\{2,\ldots,7\}$ gives

\[
N=xy+(8-x)(9-y)=36+(x-4)(2y-9).
\]

The equation $N=27$ would require $(x-4)(2y-9)=-9$, whereas $|x-4|\leq2$ and $2y-9\in\{\pm1,\pm3,\pm5\}$. There is no solution. Consequently every candidate has

\[
k=3,\qquad a=b=9,\qquad \sum_i a_i b_i=27.
\tag{1}
\]

In particular there are no inactive rows or columns, and hence no additional initial phase flops outside the active grid.

The only sorted triples of integers at least two summing to nine are $(2,2,5)$, $(2,3,4)$, and $(3,3,3)$. Pairing them subject to (1) gives four block multisets up to exchange of the two surfaces:

\[
\begin{gathered}
\{(2,2),(2,4),(5,3)\},\qquad
\{(2,3),(2,3),(5,3)\},\\
\{(2,3),(3,3),(4,3)\},\qquad
\{(3,3),(3,3),(3,3)\}.
\end{gathered}
\tag{2}
\]

Including their transposes and distinct orderings gives exactly

\[
2\cdot6+2\cdot3+2\cdot6+1=31
\tag{3}
\]

ordered cases. The ordering specifies which cross rectangles are flopped. Flops of the diagonal curves subsequently contracted have no effect on the descended cubic or second-Chern pairing.

## Integral lattice and formula

Use the integral basis $(H_A,H_B,T_1,T_2)$ obtained from

\[
T_i=-\sum_{p\in I_i}E_p+\sum_{q\in J_i}F_q,
\qquad 3H_A-3H_B+T_1+T_2+T_3=0.
\]

For $D=xH_A+yH_B+sT_1+tT_2$, put $(t_1,t_2,t_3)=(s,t,0)$. The integral-basis argument and conifold Mayer–Vietoris identification are given in the preceding flag-host note. They apply to every partition in (2), with no hidden finite-index enlargement.

The cubic polynomial and second-Chern linear functional are

\[
\begin{aligned}
F_{a,b}(x,y,s,t)
={}&3\left[
\left(x^2-\sum_i a_i t_i^2\right)
\left(3y+\sum_i b_i t_i\right)
\right.\\[-2pt]
&\left.\hspace{13mm}+
\left(3x-\sum_i a_i t_i\right)
\left(y^2-\sum_i b_i t_i^2\right)
\right]
-\sum_{i<j}a_i b_j(t_i-t_j)^3,\\
L_{a,b}(x,y,s,t)
={}&36x+36y+12\sum_i(b_i-a_i)t_i
+2\sum_{i<j}a_i b_j(t_i-t_j).
\end{aligned}
\tag{4}
\]

Here $F(D)=D^3$ and $L(D)=c_2\cdot D$. Before flopping, the cubic is $3D_A^2(D_B\cdot f_B)+3(D_A\cdot f_A)D_B^2$ and $c_2\cdot D=12(D_A\cdot f_A+D_B\cdot f_B)$. Each ordered cross rectangle consists of $a_i b_j$ curves of degree $t_i-t_j$, giving respectively the flop corrections $-a_i b_j(t_i-t_j)^3$ and $2a_i b_j(t_i-t_j)$. The subsequent diagonal-node smoothing preserves both pairings on the degree-zero lattice: triple products agree through the common complement, and the second-Chern pairing follows from the Calabi–Yau Riemann–Roch formula and constancy of Euler characteristic for an extended line bundle.

For the host, the classes $(H,V,\eta,U)$ form an integral basis, not merely a rational basis; see also [the integral Picard calculation](cicy6013-integral-picard.md). To see this, smooth its 54-node bicubic image and remove disjoint node neighborhoods from both the smoothing and the small resolution. On each boundary $S^2\times S^3$, the small-resolution neighborhood induces an integral isomorphism on $H^2$, whereas the Milnor fiber has zero $H^2$. The Mayer–Vietoris descriptions through the common complement identify the kernel of all exceptional-curve degree maps with the integral $H^2$ of a smooth bicubic, namely $\mathbf ZH\oplus\mathbf ZV$. The already known rational span of $H,V,\eta,U$ implies that every exceptional degree vector is a rational combination of those of $\eta,U$. Since exceptional curves of degrees $(U,\eta)=(1,0)$ and $(0,1)$ both occur, the two coefficients are integers. Subtracting these multiples of $U,\eta$ leaves an integral class in the kernel. This proves the asserted integral basis, including absence of torsion.

The host cubic is obtained in the ambient projective product by taking the coefficient of $H^2V^2\eta^2U$ in

\[
(xH+yV+s\eta+tU)^3
(V+\eta)(U+H+V)(U+V+\eta)(\eta+2H).
\tag{5}
\]

Its second-Chern functional is $L_{\rm host}=36x+36y+36s+24t$.

## Exact invariant comparison

The cubic content means the gcd of the entries of the symmetric integral trilinear tensor, rather than the gcd of the polynomial coefficients. The host has cubic content one and second-Chern content twelve. These are preserved by an integral lattice isomorphism carrying the cubic and second-Chern pairings.

In fact the second-Chern content alone leaves only two cases. The exact computation of (4) over all 31 ordered cases gives the distribution

| Second-Chern content | 4 | 6 | 12 | 36 |
| --- | --- | --- | --- | --- |
| Number of ordered cases | 12 | 12 | 2 | 5 |

The two cases with content twelve also have cubic content one:

\[
\begin{array}{c|c}
(a_1,a_2,a_3)&(b_1,b_2,b_3)\\\hline
(2,2,5)&(3,3,3)\\
(3,3,3)&(5,2,2)
\end{array}.
\tag{6}
\]

For each of these and for the host let $\lambda=L/12$, a primitive integral functional. Any isomorphism of the integral cubic–second-Chern pairs induces an isomorphism after reduction modulo five and carries $\ker\lambda$ to $\ker\lambda$. Consequently

\[
\nu_5(F,L)=
\#\{v\in\mathbf F_5^4:\lambda(v)=0,\ F(v)=0\}
\tag{7}
\]

is an invariant of the pair. Direct exact evaluation gives

\[
\boxed{\nu_5(F_{\rm host},L_{\rm host})=49,
\qquad \nu_5(F_{a,b},L_{a,b})=25
\text{ for both cases in (6)}.}
\tag{8}
\]

Equivalently, the associated plane cubics over $\mathbf F_5$ have respectively twelve and six projective rational points, since each nonzero vector orbit has four elements. Thus neither remaining case is integrally isomorphic to the host pair. Together with the content exclusions, this exhausts every candidate in (1).

For an explicit count certificate, the three primitive covectors in the order host, first case of (6), second case of (6) are

\[
(3,3,3,2),\qquad(3,3,3,1),\qquad(3,3,4,-1).
\]

The following substitutions give saturated integral bases of their respective kernels:

\[
\begin{aligned}
(x,y,s,t)_{\rm host}&=(-r-s+2z,r,s,-3z),\\
(x,y,s,t)_A&=(r,s,z,-3r-3s-3z),\\
(x,y,s,t)_B&=(r,s,z,3r+3s+4z).
\end{aligned}
\]

Appending respectively the complement vectors $(1,0,0,-1)$, $(0,0,0,1)$, and $(0,0,0,-1)$ gives determinant $-1,-1,1$ and covector evaluation one. The restricted cubic is divisible by three as an integral polynomial. Write $Q=F|_{\ker\lambda}/3$; division by three does not change its zeros modulo five. Reduction gives

\[
\begin{aligned}
Q_{\rm host}\equiv{}&-2r^2s+r^2z+rs^2+rsz-2rz^2
-2s^3-2s^2z+2sz^2+z^3,\\
Q_A\equiv{}&-2r^2s-2r^2z+2rsz-rz^2
+2s^3+2s^2z-sz^2-z^3,\\
Q_B\equiv{}&2r^3-r^2z-2rs^2-rz^2-s^2z+2sz^2+z^3
\pmod5.
\end{aligned}
\]

For each fixed $z=0,1,2,3,4$, enumerate the 25 choices of $(r,s)$:

| Restricted cubic | $z=0$ | $z=1$ | $z=2$ | $z=3$ | $z=4$ | Total |
| --- | --- | --- | --- | --- | --- | --- |
| Host | 9 | 10 | 10 | 10 | 10 | 49 |
| First remaining candidate | 13 | 3 | 3 | 3 | 3 | 25 |
| Second remaining candidate | 13 | 3 | 3 | 3 | 3 | 25 |

The standalone [exact calculation](schoen-three-block-invariant.py) computes the host pair directly in the ambient Chow ring, enumerates all 31 cases, prints their invariants and the kernel certificates, and asserts the stated counts. From the research-unit directory it runs as

```sh
uv run work/schoen-three-block-invariant.py
```

The recorded execution completed successfully. All arithmetic is integral or over the finite field; no numerical tolerance or bounded search for a lattice change is used.

## Geometric obstruction for the displayed contraction

There is a separate, simpler obstruction if one insists on identifying the natural bicubic contractions. For three ordered Schoen blocks, the cross curves have three primitive relative curve directions, with multiplicities

\[
m_{ij}=a_i b_j+a_j b_i\qquad (i<j).
\tag{9}
\]

The two opposite rectangles acquire the same direction after the prescribed flop. These are the three positive-root directions in a rank-two lattice. Because every block dimension is at least two, each product is either four or at least six. Hence each $m_{ij}$ is either eight or at least ten: multiplicity nine is impossible.

The host's displayed bicubic contraction has direction multiplicities $15,30,9$. The retained cross curves are disjoint $(-1,-1)$ curves in the smooth locus of the Schoen partial resolution. Their normal bundles have $H^0=H^1=0$, so they persist uniquely under a smoothing, with constant integral divisor degrees. A change of basis in the relative divisor lattice can permute the three directions but preserves their multiplicities. Thus no degeneration preserving this contraction can identify the host with a Schoen first successor. For the first survivor in (6), the Schoen multiplicities are explicitly $12,21,21$.

This packet argument is only about the marked contraction. The integral-pair argument (4)–(8) supplies the stronger unmarked deformation obstruction.

## Whole source-class corollary

Let $\mathcal D_{\mathrm{Sch}}$ be the smooth projective deformation class of the general Schoen threefold. Allow arbitrary smooth projective deformation and projective flops before a first nontrivial projective small contraction, and then smooth its target projectively. The resulting smooth deformation class cannot be the CICY 6013 flag-host class.

Indeed, the accepted [birational–deformation transport theorem](birational-deformation-transport.md), equation (2), identifies all first-successor deformation-class labels obtained in this way with the labels obtained from projective birational models of one sufficiently very general source. The [local completeness of the Schoen family](schoen-deformation-successor.md) lets that source be chosen within the general Schoen construction where the block classification applies. A hypothetical flag-host successor would therefore have the same integral cubic and second-Chern pair as one of the 31 generic labels just excluded. This contradicts (8), or the second-Chern content test for the other 29 cases.

This uses transport of smooth deformation-class labels. It does not require every special source to retain a Schoen presentation or every individual contraction and exceptional curve to persist unchanged. Smooth deformation may be interleaved with the projective flops before the first transition, by the same transport theorem.

## Scope

The flag host remains a valid bounded family of smooth $(4,31)$ threefolds and 54-node bicubic small resolutions. What fails is its proposed identification with a Schoen first-successor smoothing class, including the entire smooth source deformation class and arbitrary projective flops before that first transition. The generic block calculation and the accepted transport theorem supply these two parts of the conclusion, respectively.

**Flops or additional transitions after the first smoothing are outside this exclusion.** Such a flop can change the cubic and second-Chern pair, so the present obstruction cannot be propagated across it. A general three-block host of another form also remains open.
