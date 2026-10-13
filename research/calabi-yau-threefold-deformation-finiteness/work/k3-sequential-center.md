# Sequential curve centers on a K3 boundary

Date: 2026-10-14. Status: a rank bound, strict proximity inequalities, and the exact cubic tensor for sequential curve blowups. Intersecting centers are allowed. These results identify a genuine remaining extension beyond the completed disjoint-center theorem; they do not establish finiteness for intersecting centers.

Continuation: [two intersecting centers against an unblown block](k3-two-intersecting-to-unblown.md) and [the rank-two two-plus-one format](k3-two-plus-one-rank-bound.md) now have bounded mixed degree and finitely many smoothing classes. [Nonpositive total center square](k3-nonpositive-center-sum.md) bounds the local weighted Gram data in a larger subclass. General intersecting-center gluing remains open.

## Format

Start with a smooth Picard-one Fano threefold \(V\) and a smooth anticanonical K3 surface \(S\). Successively blow up smooth connected curves

\[
C_1,\ldots,C_m
\]

on the strict transforms of \(S\). The centers need not be disjoint. Blowing up a Cartier divisor on the smooth surface \(S\) leaves that surface unchanged, so every strict transform is canonically identified with the original K3 surface. Thus the symbols \(C_j\) denote actual curves on one fixed \(S\), independently of the order of the ambient blowups.

Let \(Y\) be the final threefold. Write \(E_j\) for the **total transform** on \(Y\) of the exceptional divisor created at step \(j\). These total transforms, rather than their strict transforms, are the convenient Picard basis. Put

\[
J=-K_V,
\qquad h=J^3=(J|_S)^2,
\qquad d_j=JC_j,
\qquad c_j=C_j^2=2g(C_j)-2,
\]

\[
k_{ij}=C_iC_j\quad(i<j).
\tag{1}
\]

The normal and anticanonical identities are

\[
-K_Y=S_Y=\pi^*J-\sum_jE_j,
\qquad
E_j|_{S_Y}=C_j,
\qquad
n:=S_Y|_{S_Y}=J|_S-\sum_jC_j.
\tag{2}
\]

They use multiplicity one of each center in the current smooth anticanonical surface; no disjointness is needed.

Now take two such blocks and assume the projective, normal-matched, smooth-total-space semistable gluing hypotheses, with a strict Calabi–Yau smoothing of Picard number one. The [component-topology reduction](k3-component-topology.md) explains why adding more Fano-derived blocks with K3 double surfaces does not enlarge this problem.

## The rank budget survives intersections

Let \(m=m_1+m_2\) be the total number of blowups on both blocks, counted with their order. Let \(r\) be the rank of the combined restriction image in \(H^2(S,\mathbf Q)\). Each curve blowup increases \(b_2\) by one. The same semistable Picard formula used in [the center-span argument](k3-disjoint-center.md#center-span) gives

\[
1=(2+m)-r-1,
\qquad\text{hence}\qquad r=m.
\tag{3}
\]

Normal matching gives

\[
J_1+J_2=\sum_jC_{1j}+\sum_jC_{2j}.
\tag{4}
\]

An actual common ample restriction can be written

\[
\ell=a_1J_1-\sum_jb_{1j}C_{1j}
=a_2J_2-\sum_jb_{2j}C_{2j},
\qquad a_1,a_2>0.
\tag{5}
\]

The positivity of \(a_i\) follows by testing the ample divisor on a general complete-intersection curve in the original Fano avoiding every center. At this step no sign assumption on the exceptional coefficients is necessary.

The coefficient determinant for \(J_1,J_2\) in (4)–(5) is \(-(a_1+a_2)\ne0\). Thus both anticanonical restrictions lie in the rational span of the \(m\) center classes. Those classes generate the combined restriction image, which has rank \(m\) by (3). Therefore

\[
\boxed{\text{all center classes are independent,}\qquad m\le\rho(S)\le20.}
\tag{6}
\]

This also excludes repeated centers, numerically proportional centers, and a later center with the same class as an earlier one. The proof genuinely allows intersections: it uses the restriction-rank formula and projectivity, not the diagonal center Gram matrix of the disjoint case.

After (6), distinct curves on the same K3 surface meet only in finitely many points. A general exceptional fiber of step \(j\) therefore avoids all later centers. Testing ampleness on that fiber gives

\[
b_j>0
\tag{7}
\]

for every coefficient in the total-transform basis of either block.

## Strict proximity inequality

The blowup order carries additional information when centers meet:

\[
\boxed{i<j,\quad C_iC_j>0\quad\Longrightarrow\quad b_i>b_j.}
\tag{8}
\]

Here the \(b_j\) are the coefficients of any actual ample divisor

\[
L=a\pi^*J-\sum_jb_jE_j.
\]

To prove (8), fix a point \(p\in C_i\cap C_j\), and list all centers through \(p\) in their blowup order. Consider two consecutive entries \(C_u,C_v\) in that list. Immediately after blowing up \(C_u\), its exceptional fiber \(F_u\simeq\mathbf P^1\) over \(p\) meets the strict K3 surface in one point, transversely. Blowing up the next center \(C_v\) removes this intersection from the strict transform \(\Gamma\) of \(F_u\). Thus \(\Gamma\) is disjoint from the K3 surface and from every later center.

In the total-transform divisor basis on the final block,

\[
(\pi^*J)\Gamma=0,\qquad
E_u\Gamma=-1,\qquad E_v\Gamma=1,
\qquad E_w\Gamma=0\quad(w\ne u,v).
\]

Consequently \(L\Gamma=b_u-b_v>0\). Chaining these inequalities through the list proves (8). This argument does not require the curves to meet transversely inside \(S\): the exceptional fiber is transverse to the smooth surface containing the next center.

The curves \(\Gamma\) also satisfy \(S_Y\Gamma=0\) and \(K_Y\Gamma=0\). Thus the new inequalities come from curves invisible to the common K3 restriction class alone. Ignoring these curves would incorrectly enlarge the ample cone.

## Exact intersection tensor

The standard blowup identities, applied at each step, give

\[
(\pi^*J)^2E_j=0,
\qquad
(\pi^*J)E_j^2=-d_j.
\tag{9}
\]

Just before step \(j\), the anticanonical degree of its center is

\[
(-K_{Y_{j-1}})C_j=d_j-\sum_{i<j}k_{ij}.
\]

The normal bundle of \(C_j\) in that threefold has degree this number plus \(c_j\). Hence

\[
E_j^3=-d_j-c_j+\sum_{i<j}k_{ij}.
\tag{10}
\]

For \(i<j\), the later exceptional divisor occurs once in \(E_i^2E_j\), so the pushforward formula gives zero. If it occurs twice, the center restriction contributes:

\[
E_i^2E_j=0,
\qquad E_iE_j^2=-k_{ij}.
\tag{11}
\]

All products of three distinct exceptional divisors vanish. So do \((\pi^*J)E_iE_j\) for \(i\ne j\). Indeed the latest exceptional divisor in each such product occurs once, with the other factors pulled back from the preceding threefold.

Expanding (9)–(11) gives the exact cubic

\[
\boxed{
\begin{aligned}
L^3={}&a^3h-3a\sum_jd_jb_j^2
+\sum_j(d_j+c_j)b_j^3\\
&+\sum_{i<j}k_{ij}b_j^2(3b_i-b_j).
\end{aligned}}
\tag{12}
\]

The K3 square is

\[
\ell^2=a^2h-2a\sum_jd_jb_j
+\sum_jc_jb_j^2+2\sum_{i<j}k_{ij}b_ib_j.
\tag{13}
\]

As a consistency identity, setting \(a=b_j=1\) in (12) gives

\[
S_Y^3=h-2\sum_jd_j+\sum_jc_j+2\sum_{i<j}k_{ij}=n^2,
\]

as required by restriction to the K3 surface.

For an intersecting pair, (7)–(8) make its cubic contribution in (12) strictly positive. Thus the disjoint-center cubic is missing a term with a determined sign, rather than merely unspecified small corrections.

## Change of order

For two adjacent blowups along curves meeting with intersection number \(k\), compare the two orders using the same labeled coefficients \(b_i,b_j\). Their cubic polynomials differ by

\[
\boxed{L_{i\text{ then }j}^3-L_{j\text{ then }i}^3
=k(b_i-b_j)^3.}
\tag{14}
\]

This follows directly by subtracting the two cross terms in (12). The corresponding ample chambers satisfy \(b_i>b_j\) and \(b_j>b_i\), respectively, and the cubics agree on the wall \(b_i=b_j\).

For a transverse intersection point not lying on another center, the local geometry explains the wall. Choose coordinates with \(S=(x=0)\), \(C_i=(x=y=0)\), and \(C_j=(x=z=0)\). The union has ideal \((x,yz)\). One chart of its blowup has equation

\[
yz=vx,
\]

an ordinary double point. The two sequential orders give its two small resolutions. The curve measuring \(b_i-b_j\) is the exceptional rational curve over that point. No such simple-node description is asserted for tangencies or multiple-center intersection points; formulas (8)–(14) still hold there.

Changing order preserves the intersection numbers of the center classes on \(S\). It therefore does not turn an intersecting-center problem into the solved disjoint-center problem.

## What remains unbounded

The rank bound (6) leaves finitely many ordered incidence graphs: there are at most twenty vertices, and an edge records whether \(k_{ij}>0\). The inequalities (8) describe a compatible strict order of the corresponding ample coefficients. They do not bound the positive integer edge weights \(k_{ij}\).

The Euler formula also has no intersection term. Sequential blowups still give

\[
h^{2,1}(X_t)=21+h^{2,1}(V_1)+h^{2,1}(V_2)-m
+\sum_{i,j}g(C_{ij}),
\tag{15}
\]

under the stated Picard-one smoothing hypothesis. Thus a genus or Hodge bound alone does not obtain an intersection bound from this formula. Nor does (6) concentrate positive genus in a single center on each block: that earlier conclusion used disjointness and no longer follows.

The precise new obstruction is therefore a bound for the weighted center Gram matrix, compatible with the strict proximity chamber and the cubic (12). Establishing such a bound, or finding a genuine geometric escape satisfying all common-polarization and smoothing conditions, is the next task. The present note makes no assertion that unbounded numerical weights are geometrically realizable in this gluing format.

The smooth initial anticanonical K3 surface is part of this sequential format. If only the final double surface is known to be a smooth K3 on a Fano-derived block, its image under a chosen blowdown sequence need not be a smooth anticanonical surface. The component-topology and anticanonical reduction alone do not justify silently replacing that broader situation by the present one.
