# A bent positive exterior

Date: 2026-10-12. Status: a new regular unimodular exterior family with explicit integral heights and two independent integral bends. It removes the old four-edge divisibility obstruction, but no attachment within the charge budget is obtained.

## Result

The positive exterior of [flag-positive-exterior.md](flag-positive-exterior.md) can be changed substantially while retaining all 168 unit tetrahedra and an actual normal algebraic toric local family. First offset its five collinear \(A_{\mathrm{far}}\)-vertices by one lattice step. Then move the origin along the nineteen-edge \(B_{\mathrm{far}}\)-path and apply two integral piecewise linear shears.

This gives an explicit family with four parameters
\[
0\le p\le19,\qquad W,r,h\in\mathbf Z.
\]
The old four \(B_{\mathrm{near}}\)-edge determinants, all equal to \(4\), can now simultaneously become \(5,5,7,7\), agreeing with the corresponding four determinants of the bent collar. Thus their divisibility obstruction was a property of the previous exterior model.

The displayed matching example still has at least fourteen mismatches, even after the collar modifications described below. A separate bounded parameter search does not find an attachment with twelve or fewer mismatches. Neither statement excludes other exterior or collar models.

## Offset configuration

Use the exterior combinatorics (2), (5), and (6) of [flag-positive-exterior.md](flag-positive-exterior.md), but replace the ring coordinates by
\[
\begin{aligned}
(a_0,\ldots,a_7)=(& (1,0,0),(0,1,0),(-1,3,0),(-1,2,0),\\
&(-1,1,0),(-1,0,0),(-1,-1,0),(0,-1,0)).
\end{aligned}
\tag{1}
\]
Every consecutive planar determinant is one. The five far vertices still lie on \(x=-1,z=0\).

The construction works for a path of any length \(m\ge1\). Write
\[
p+q=m,\qquad p,q\ge0,\qquad
q_j=(0,0,j-p)\quad(0\le j\le m),
\tag{2}
\]
and keep
\[
A'=(-1,0,1),\qquad B'=(-2,0,0),\qquad C'=(-1,0,-1).
\tag{3}
\]
For the actual exterior, \(m=19\), and \(q_0=b_2,q_m=b_{21},A'=b_{22},B'=b_0,C'=b_1\).

The tube tetrahedra are \(\{a_i,a_{i+1},q_j,q_{j+1}\}\). For \(i=2,3,4,5\), add the four tetrahedra obtained by joining \(\{a_i,a_{i+1}\}\) to
\[
(q_m,A'),\quad(A',B'),\quad(B',C'),\quad(C',q_0).
\tag{4}
\]
The quotient ray list at any far ring edge is
\[
(1,-p),(1,1-p),\ldots,(1,q),(0,1),(-1,0),(0,-1).
\tag{5}
\]
Its consecutive determinants are one, including the closing pair. Hence all cells are unimodular. The strict lifting below proves that these cells embed together.

## Strict height

Put
\[
P=\frac{p(p+1)}2,\qquad Q=\frac{q(q+1)}2,\qquad
M=\frac{m(m-1)}2+1,\qquad \phi(s)=\frac{s(s-1)}2.
\tag{6}
\]
Set
\[
\begin{aligned}
H(a_i)&=M(0,0,1,2,4,7,11,5)_i,\\
H(q_j)&=\phi(j-p),\\
H(A')&=q+7M,\\
H(B')&=(3m+14)M+P+Q+1,\\
H(C')&=p+1+7M.
\end{aligned}
\tag{7}
\]
For \(m=19\), \(M=172\).

The supporting covectors are
\[
\begin{aligned}
(\beta_0,\ldots,\beta_7)
&=((0,0),(-1,0),(-4,-1),(-6,-2),\\
&\hspace{15mm}(-7,-3),(-7,-4),(-6,-5),(0,-5)),\\
(\ell_0,\ldots,\ell_7)
&=((1,1),(2,1),(-1,0),(-1,0),\\
&\hspace{15mm}(-1,0),(-1,0),(0,-1),(1,-1)).
\end{aligned}
\tag{8}
\]
A support on ring edge \(\{a_i,a_{i+1}\}\) has the form
\[
F=M\beta_i(x,y)+a\bigl(\ell_i(x,y)-1\bigr)+bz.
\tag{9}
\]
For a tube cell with \(s=j-p\), use
\[
(a,b)=\left(\frac{s(s+1)}2,s\right).
\tag{10}
\]
For \(i=2,3,4,5\), set
\[
R_i=M(4,6,7,7)_i,\quad
\xi_i=7M-R_i,\quad
\alpha_i=q+\xi_i,\quad
\delta_i=p+1+\xi_i,\quad
\gamma_i=H(B')-2R_i.
\tag{11}
\]
The outer support coefficients are:

| Remaining pair | \(a\) | \(b\) |
| --- | --- | --- |
| \(q_m,A'\) | \(Q+q\xi_i\) | \(\alpha_i\) |
| \(A',B'\) | \(\gamma_i\) | \(\alpha_i\) |
| \(B',C'\) | \(\gamma_i\) | \(-\delta_i\) |
| \(C',q_0\) | \(P+p\xi_i\) | \(-\delta_i\) |

All these affine functions agree with \(H\) on their cell and satisfy
\[
H(v)-F(v)\ge1
\tag{12}
\]
at every other vertex of the full configuration.

Here is a direct proof. For the unscaled ring heights \(h_i=(0,0,1,2,4,7,11,5)_i\),
\[
h_k-\beta_i(a_k)\ge1
\]
off the ring edge. The only incidences with \(\ell_i(a_k)>1\) are
\[
(i,k)=(0,2),(1,0);
\tag{13}
\]
both have excess one and unscaled ring residual one. These occur only in tube supports, where
\[
0\le a=\frac{s(s+1)}2\le\frac{m(m-1)}2=M-1.
\]
Their scaled residual is therefore \(M-a\ge1\). Every other ring residual is positive; the far-edge covectors have \(\ell_i\le1\) on the whole ring.

Tube residuals at axis vertices have the factorization
\[
\phi(z)+\frac{s(s+1)}2-sz
=\frac{(z-s)(z-s-1)}2.
\tag{14}
\]
The top and bottom outer supports have axis residuals
\[
\frac{(q-z)(q-z+1+2\xi_i)}2,\qquad
\frac{(z+p)(z+p+1+2\xi_i)}2.
\tag{15}
\]
They vanish only at the specified endpoint. For the two intermediate outer supports, add the respective constants
\[
\gamma_i-Q-q\xi_i\ge P+1,\qquad
\gamma_i-P-p\xi_i\ge Q+1.
\tag{16}
\]
Indeed \(0\le\xi_i\le3M\), while
\[
\gamma_i\ge3mM+P+Q+1.
\]

On a far edge the three outer-vertex residuals are
\[
\alpha_i-b,\qquad\gamma_i-a,\qquad\delta_i+b.
\tag{17}
\]
The table proves strict positivity whenever the vertex is not in the cell. For the other tube edges, put \(T=s(s+1)/2\). The \(A'\)- and \(C'\)-residuals are respectively
\[
\begin{array}{c|cc}
i& A'&C'\\ \hline
0,7&q+7M+2T-s&p+1+7M+2T+s\\
1&q+6M+3T-s&p+1+6M+3T+s\\
6&q+M+T-s&p+1+M+T+s.
\end{array}
\tag{18}
\]
For integral \(s\), \(2T-s\ge0\), \(2T+s\ge-1\), \(3T-s\ge0\), \(3T+s\ge-1\), \(T-s\ge0\), and \(T+s\ge-1\). These give positive residuals. The corresponding \(B'\)-residuals are
\[
H(B')+3T,\qquad H(B')-2M+5T,\qquad H(B')-12M+T,
\tag{19}
\]
all positive. This proves (12) for all parameters.

## Integral hinge

The following elementary fact supplies both bends without solving a new height problem.

Let a finite integral configuration have strict support \(H(v)-F_\sigma(v)\ge1\) for its selected unimodular tetrahedra. Let \(\lambda\) be an integral affine function such that every selected tetrahedron lies in one of its closed half-spaces. For an integral vector \(b\) with \(d\lambda(b)=0\), define
\[
\Phi(x)=x+\min(\lambda(x),0)b.
\tag{20}
\]
This is a piecewise integral affine homeomorphism, unimodular on each half-space, and preserves \(\lambda\).

Define new heights by
\[
H'(\Phi(v))=H(v)+K|\lambda(v)|.
\tag{21}
\]
On the same side of the hinge as a cell, its support residual is unchanged. On the opposite side, the new residual is
\[
H(v)-F_\sigma(v)
+|\lambda(v)|\bigl(2K+dF_\sigma(b)\bigr).
\tag{22}
\]
Thus any integer
\[
2K\ge\max_\sigma\{-dF_\sigma(b),0\}
\tag{23}
\]
preserves strict support. This provides an explicit finite formula for \(K\), because all support functions are known. Repeating this procedure permits successive hinges whenever each current tetrahedron lies in one half-space.

Apply first
\[
S_W(x,y,z)=(x+W\min(z,0),y,z),
\tag{24}
\]
and then
\[
T_{r,h}(x,y,z)=(x+r\min(y,0),y,z+h\min(y,0)).
\tag{25}
\]
Every initial cell lies in \(z\ge0\) or \(z\le0\), since the shift \(p\) is integral. After (24), every \(B\)-vertex still has \(y=0\), and each ring edge has endpoints on the same side of \(y=0\). Hence (25) also acts affinely on each selected cell. Equations (21)–(23) preserve a strict integral lifting after each step.

Consequently the full bent exterior is an embedded regular unimodular subcomplex. The saturated toric construction in [flag-collar-height.md](flag-collar-height.md#toric-consequence) gives an actual normal algebraic local family on its interior, with reduced \(\mathbf P^3\) components, primitive \(\mathcal O(1)\), positive integral node orders, and zero residual node divisor away from the coordinate boundary. This concerns the algebraic family; no identification with a bounded analytic Milnor representative is asserted.

## Interface

Specialize to \(m=19\), \(q=19-p\). The final interface coordinates are
\[
\begin{aligned}
a_6&=(-1-r,-1,-h),&
a_7&=(-r,-1,-h),&
a_0&=(1,0,0),\\
a_1&=(0,1,0),&
a_2&=(-1,3,0),\\
b_{21}&=(0,0,q),&
b_{22}&=(-1,0,1),&
b_0&=(-2,0,0),\\
b_1&=(-1-W,0,-1),&
b_2&=(-pW,0,-p).
\end{aligned}
\tag{26}
\]

For comparison, use the collar of [flag-bent-collar.md](flag-bent-collar.md), with \(n=L-1\ge1\) and bend \((u,v)\). The determinant invariant is
\[
\kappa(e)=|\det(v_1-v_0,c-v_0,d-v_0)|,
\tag{27}
\]
where \(v_0v_1c\) and \(v_0v_1d\) are the two interface triangles at \(e\). Its marked-model meaning and charge implication are proved in [flag-positive-exterior.md](flag-positive-exterior.md#marked-interface-invariant). The same hypothesis remains essential: a proposed gluing must retain the labelled primitive quotient rays and face maps of both actual toric sector structures.

The complete twenty-four-edge table is:

| Edge | Collar \(\kappa_U\) | New exterior \(\kappa_C\) |
| --- | ---: | ---: |
| \(a_6a_7\) | \(3\) | \(19\) |
| \(a_7a_0\) | \(6n-3\) | \(\lvert 19+pqW\rvert\) |
| \(a_0a_1\) | \(3\) | \(\lvert 19+pqW\rvert\) |
| \(a_1a_2\) | \(3\) | \(\lvert 19+2pqW\rvert\) |
| \(b_{21}b_{22}\) | \(5\) | \(\lvert -3h+3(q-1)r-4\rvert\) |
| \(b_{22}b_0\) | \(5\) | \(\lvert 3h-3r+4\rvert\) |
| \(b_0b_1\) | \(7\) | \(\lvert 3h(1-W)+3r-4\rvert\) |
| \(b_1b_2\) | \(7\) | \(\lvert 3h(1-W(p-1))+3(p-1)r-4\rvert\) |
| \(a_7b_2\) | \(n\) | \(p\) |
| \(a_7b_{21}\) | \(2n\) | \(q\) |
| \(a_0b_2\) | \(4n-1\) | \(\lvert -Whp-h+pr+2p\rvert\) |
| \(a_0b_{21}\) | \(2n+1\) | \(\lvert -h-qr-2q\rvert\) |
| \(a_1b_2\) | \(2n-1\) | \(p\) |
| \(a_1b_{21}\) | \(n+1\) | \(q\) |
| \(a_6b_{21}\) | \(2\) | \(\lvert q-1\rvert\) |
| \(a_6b_{22}\) | \(\lvert u-2v-4\rvert\) | \(\lvert q-2\rvert\) |
| \(a_6b_0\) | \(9\) | \(\lvert 2-W\rvert\) |
| \(a_6b_1\) | \(\lvert 4u+v+2\rvert\) | \(\lvert 2-p\rvert\) |
| \(a_6b_2\) | \(1\) | \(\lvert 1-p\rvert\) |
| \(a_2b_{21}\) | \(1\) | \(\lvert 3q-1\rvert\) |
| \(a_2b_{22}\) | \(\lvert 2u+v-3\rvert\) | \(3\lvert q-2\rvert\) |
| \(a_2b_0\) | \(3\) | \(3\lvert W-2\rvert\) |
| \(a_2b_1\) | \(\lvert u+2v-3\rvert\) | \(3\lvert p-2\rvert\) |
| \(a_2b_2\) | \(2\) | \(\lvert 3p-1\rvert\) |

## Four matching edges

Take
\[
p=17,\qquad q=2,\qquad W=-2,\qquad r=2,\qquad h=-1.
\tag{28}
\]
Then the four \(B_{\mathrm{near}}\)-edge determinants are exactly
\[
(5,5,7,7).
\tag{29}
\]
This proves that the old common factor four is not an invariant of all positive exterior developments.

This example does not solve the attachment problem. A stronger negative statement holds for this particular exterior even if the collar bend is allowed to be \((u,v)=(t,1-t)\) and its outer vertex \(a_2\) is moved to
\[
a_2=(s,2-s,d),\qquad s,d,t\in\mathbf Z.
\tag{30}
\]
This modified collar has a positive regular lifting by [the apex construction](flag-apex-collar.md#collar-family). Any proposed attachment must still realize the prescribed marked sector structures.

Ten mismatches are independent of \(s,d,t,n\):

| Edge | Collar determinant | Exterior determinant |
| --- | ---: | ---: |
| \(a_6a_7\) | \(3\) | \(19\) |
| \(a_7a_0\) | \(6n-3\) | \(49\) |
| \(a_0a_1\) | \(3\) | \(49\) |
| \(a_1a_2\) | \(3\) | \(117\) |
| \(a_6b_0\) | \(9\) | \(4\) |
| \(a_6b_2\) | \(1\) | \(16\) |
| \(a_6b_{21}\) | \(2\) | \(1\) |
| \(a_2b_0\) | \(3\) | \(12\) |
| \(a_2b_2\) | \(2\) | \(50\) |
| \(a_2b_{21}\) | \(1\) | \(5\) |

The \(a_7a_0\) row is impossible because \(6n-3\) is divisible by three. At \(a_2b_1\) and \(a_6b_1\), equality would require respectively
\[
|t+1|=45,\qquad 3|t+1|=15,
\]
so at least one more edge mismatches. Finally equality at
\[
a_0b_2,\quad a_0b_{21},\quad a_7b_2,\quad a_7b_{21}
\]
requires, respectively,
\[
n=9,\quad n=3,\quad n=17,\quad n=1.
\]
At least three of these four edges mismatch. These edge sets are disjoint. Hence this seed retains at least
\[
10+1+3=14
\tag{31}
\]
mismatches throughout the displayed enlarged collar family.

## Calculation and limit

The support formulas were checked with exact arithmetic for every shift \(p\) at \(m=1,2,19\); the minimum nonfacet residual was one. Equations (13)–(19), rather than those finite checks, prove strict support for all parameters.

The interface table was computed symbolically in \(p,W,r,h,n,u,v\). A bounded search considered all
\[
0\le p\le19,\quad |W|\le5,\quad |r|\le10,\quad |h|\le20.
\]
For each exterior, all possible matching values of \(n\ge1\) were solved directly from the seven linear equations involving \(n\). Among the twenty rows independent of \((u,v)\), at most seven matched. Even if all four remaining rows matched, at least thirteen of the twenty-four edges would mismatch. Thus this search excludes the displayed box for the original collar, without placing a bound on \(n,u,v\). It is not a proof for unbounded \(W,r,h\), nor for arbitrary modified collars.

The new result is the explicit positive family and the genuine removal of the previous divisibility constraint. Finding compatible marked sector data with at most twelve forced charges remains open; determinant agreement would itself be only a necessary condition for gluing.
