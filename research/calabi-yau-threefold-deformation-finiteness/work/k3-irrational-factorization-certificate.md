# Irrational factorization certificate

Date: 2026-10-16. Status: an exact finite certificate excluding the irrational factorization branch for all thirty-one first-center markings below and every even \(2\le k\le64\). This note proves the finite range before applying the computation. It does not use a cutoff on an otherwise unbounded curve degree.

## Input

Use the sequential two-center intersection tensor in [Sequential curve centers on a K3 boundary](k3-sequential-center.md). Suppose the intermediate block after the first blowup is Fano. Put

\[
M=J-C_1,\qquad j=M^2=h-2d_1+c_1>0,\qquad
b=MC_1=d_1-c_1,
\]

\[
g=b^2-jc_1>0,\qquad a=MC_2>0,\qquad
\kappa=C_1C_2>0,
\]

\[
n=M-C_2,\qquad k=-n^2>0.
\tag{1}
\]

Then

\[
d_2=a+\kappa,\qquad c_2=C_2^2=2a-j-k.
\tag{2}
\]

The previously established reduction of the remaining gluing branch supplies even \(2\le k\le64\). That reduction is an input here. The other input is the following complete list of marked smooth-curve blowdowns, expressed as \((h,d_1,c_1)\):

| No. | First triple | No. | First triple |
| --- | --- | --- | --- |
| 1 | \((8,2,0)\) | 17 | \((54,12,-2)\) |
| 2 | \((16,4,0)\) | 18 | \((40,4,-2)\) |
| 3 | \((64,36,18)\) | 19 | \((54,12,0)\) |
| 4 | \((24,6,0)\) | 20 | \((64,16,0)\) |
| 5 | \((54,24,8)\) | 21 | \((40,2,-2)\) |
| 6 | \((64,28,8)\) | 22 | \((64,12,-2)\) |
| 7 | \((32,8,0)\) | 23 | \((64,12,0)\) |
| 8 | \((24,2,-2)\) | 24 | \((54,6,-2)\) |
| 9 | \((64,24,4)\) | 25 | \((64,8,-2)\) |
| 10 | \((54,18,2)\) | 26 | \((54,3,-2)\) |
| 11 | \((40,10,0)\) | 27 | \((64,4,-2)\) |
| 12 | \((64,24,6)\) | 28 | \((64,20,0)\) |
| 13 | \((32,4,-2)\) | 29 | \((64,20,2)\) |
| 14 | \((54,15,0)\) | 30 | \((64,16,-2)\) |
| 15 | \((32,2,-2)\) | 31 | \((54,9,-2)\) |
| 16 | \((40,6,-2)\) |  |  |

The first twenty-seven markings come from the rank-two Fano table of Diarmuid Crowley and Johannes Nordström, [*Exotic G2-manifolds*](https://link.springer.com/article/10.1007/s00208-020-02009-1), *Mathematische Annalen* 381 (2021), 29–74, Table 3 and Section 4.4, especially Lemma 4.6. The last four record additional smooth-curve blowdown markings of the same Fano families; retaining only one marking per family would omit them. The completeness input also uses Mori–Mukai, Definition 1.3 and Theorem 1.7: the remaining nine primitive rank-two families have no smooth-curve blowdown to a Picard-one Fano. See the [primary classification paper](https://www.kurims.kyoto-u.ac.jp/~mukai/paper/Fano1983.pdf), pp. 103–105. The classification and marking analysis are geometric inputs; the algebraic certificate below is independent of how the list was obtained.

## Universal coefficient identity

Define

\[
t=a-j,\qquad y=j\kappa-ab,\qquad S_0=t^2+jk,
\]

\[
P=t^3-3kt^2-3jkt+jk^2,
\qquad R=t^3-3kt^2-2jk^2,
\]

\[
W=b(b+j)^2-g(3b+2j).
\tag{3}
\]

The Gram determinant in the basis \((M,C_1,C_2)\) is

\[
\det G=\frac{gS_0-y^2}{j}.
\tag{4}
\]

Thus signature \((1,2)\) gives \(0\le y^2<gS_0\).

Let \(T\) denote the ordered-blowup cubic. In the basis \((M,E_1,E_2)\),

\[
\begin{aligned}
T(u,v,w)={}&ju^3+3bu^2v+3c_1uv^2-(b+2c_1)v^3\\
&-3auw^2-3\kappa vw^2-(a+c_2)w^3.
\end{aligned}
\tag{5}
\]

The following vectors form a rational basis of \(n^\perp\):

\[
v_0=kM-tn,
\qquad v_1=kC_1+(b-\kappa)n.
\tag{6}
\]

Write the restricted quadratic and cubic as

\[
Q=Q_0X^2+2Q_1XY+Q_2Y^2,
\qquad T=AX^3+BX^2Y+CXY^2+DY^3.
\]

Their quadratic coefficients are

\[
Q_0=kS_0>0,\quad
Q_1=k[kb-t(b-\kappa)],\quad
Q_2=k[kc_1+(b-\kappa)^2].
\tag{7}
\]

Since \(Q_0\ne0\), divisibility \(Q\mid T\) is equivalent to the vanishing of

\[
\begin{aligned}
\mathcal R_1&=CQ_0^2-AQ_0Q_2-2Q_1(BQ_0-2AQ_1),\\
\mathcal R_2&=DQ_0^2-Q_2(BQ_0-2AQ_1).
\end{aligned}
\tag{8}
\]

Expanding (5) on the basis (6) gives the exact identities

\[
j\mathcal R_1=-k^4H_2,
\qquad j^2\mathcal R_2=-k^4J_3,
\tag{9}
\]

where

\[
\boxed{H_2=Py^2-gS_0R,}
\tag{10}
\]

\[
\boxed{
\begin{aligned}
J_3={}&(t^2-2kt-jk)y^3+bH_2\\
&-gt(t^3+3jkt-2jk^2)y+kS_0^2W.
\end{aligned}}
\tag{11}
\]

In particular, \(Q\mid T\) is equivalent to \(H_2=J_3=0\). No division by \(t-k\), \(nC_2\), or a variable cubic coefficient occurs. The identity therefore includes a possible coordinate branch in which one of the null-ray coefficients is rational.

## Finite range

Assume \(H_2=0\). The case \(P=0\) would imply \(R=0\). But

\[
P-R=-3jk(t-k),
\qquad R(k)=-2k^2(k+j)\ne0,
\tag{12}
\]

so \(P\ne0\). Equations (4) and (10) imply

\[
0\le\frac RP=\frac{y^2}{gS_0}<1.
\tag{13}
\]

Consequently \(P-R\) has the sign of \(P\). If \(t<k\), (12) would force \(P>0\), whereas

\[
R=t^2(t-3k)-2jk^2<0,
\]

contradicting (13). The case \(t=k\) was already excluded. Thus

\[
t>k,\qquad P<0,\qquad R\le0.
\tag{14}
\]

In particular, \(nC_2=k-t<0\). If \(t\ge3k\), the inequality \(R\le0\) gives

\[
t-3k\le\frac{2jk^2}{t^2}\le\frac{2j}{9}.
\]

If \(t<3k\), the same upper bound is automatic. Therefore

\[
\boxed{j+k<a\le3k+\frac{11j}{9}.}
\tag{15}
\]

For every integer \(a\) in this proved range, (10) determines

\[
y^2=\frac{gS_0R}{P},\qquad
\kappa=\frac{ab+y}{j}.
\tag{16}
\]

Both signs of an integral square root \(y\) must be retained. Thus no search over an unbounded \(\kappa\) is needed.

## Exact certificate

The companion [Python certificate](k3-irrational-factorization-certificate.py) uses only integer arithmetic and the standard library. From this research unit, run

```console
uv run work/k3-irrational-factorization-certificate.py
```

It checks all thirty-one first triples, all even \(2\le k\le64\), and every integer \(a\) in (15). It handles the \(P=0\) branch explicitly, tests the exact square in (16), retains both signs, and checks integrality and positivity of \(\kappa\). At every remaining integral center candidate it independently expands the original cubic (5), computes both remainders (8), and checks (9).

The completed run gave:

| Stage | Count |
| --- | --- |
| Integer degree values in the proved range | 70,720 |
| Integral-square values of \(y^2\) | 21 |
| Integral positive-center candidates | 20 |
| Full quadratic/cubic factorizations | 5 |
| Factorizations with irrational null rays | 0 |

The five full factorizations are:

| First triple | \(k\) | \(a\) | \(\kappa\) | \(d_2\) | \(c_2\) | \(Q_1^2-Q_0Q_2\) |
| --- | --- | --- | --- | --- | --- | --- |
| \((16,4,0)\) | 2 | 12 | 8 | 20 | 14 | 256 |
| \((32,8,0)\) | 4 | 24 | 16 | 40 | 28 | 16,384 |
| \((64,16,0)\) | 8 | 48 | 32 | 80 | 56 | 1,048,576 |
| \((54,6,-2)\) | 10 | 60 | 18 | 78 | 70 | 1,440,000 |
| \((64,4,-2)\) | 2 | 60 | 8 | 68 | 64 | 2,304 |

Every displayed discriminant is a positive integer square. Hence all five quadratic forms split over \(\mathbf Q\). The certificate does not claim that these five data sets arise from actual curve blowups or satisfy the common ample chamber; their rationality already removes them from the irrational branch.

**Conclusion.** For the stated geometric input list and \(k\)-bound, the restricted cubic cannot vanish on an irrational null ray of \(n^\perp\). Indeed, rational coefficients would force the irreducible binary quadratic to divide the cubic, and the exact certificate excludes every such factorization. This closes the irrational branch; the previously separate rational-null argument remains an input to the full mixed-degree conclusion.
