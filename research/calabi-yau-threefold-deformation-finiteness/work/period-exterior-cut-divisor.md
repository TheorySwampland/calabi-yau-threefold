# An arithmetic obstruction at two exterior cuts

Date: 2026-10-14. Status: an exact calculation for the exterior of the [fixed crossing curve](period-crossing-building.md), together with a conditional degeneration theorem. If either of two specified conifold-cluster curves is pinched while the parameter tends to infinity, every component of this exterior has zero outer Higgs arrow. This permits arbitrary further degeneration and internal changes of marking on both sides of that cut. It does not classify all exterior degeneration curves.

Continuation: the formal finite-pair profile below is excluded for actual positive-energy five-punctured limits by the [integral trace-pairing argument](period-exterior-pair-spectrum.md). The exact pair-root groups instead have [determinant divisor one](period-exterior-pair-divisor.md), so this continuation uses a different obstruction.

## Exterior tuple

Use the basis \((e_1,e_2,f_1,f_2)\), the standard symplectic matrix \(J\), and \(\tau_v=I+vv^tJ\). Put

\[
\begin{aligned}
h&=e_2+f_2,&r&=f_1,\\
a&=e_1+8f_1+(n+3)h,&c&=e_1+2f_1+(1-n)h,\\
e&=2e_1+f_1+(1-2n)h.
\end{aligned}
\tag{1}
\]

These are the transported exterior vectors denoted \(a',c',e',r\) in the crossing calculation. Define

\[
A=\tau_{e_2+3f_1}\tau_{f_2},\quad R=\tau_r,\quad
K=AR^{-1}=Q^{-1},\quad P=\tau_a\tau_c\tau_e,\quad B=PR.
\tag{2}
\]

The actual exterior product-one tuple is

\[
(T',\tau_a,\tau_c,\tau_e,R,K),\qquad
T'=(BK)^{-1},\qquad T'P=A^{-1}.
\tag{3}
\]

The order in (3) matters. All four conifold matrices fix \(h\). Their constant pairings do not determine their representation up to conjugacy: the relations

\[
e-2c+3r=-h,\qquad a-c-6r=(2n+2)h
\tag{4}
\]

retain the parameter. The two cluster products are regular unipotent, with

\[
(P-I)^3=36n^2hh^tJ,\qquad (B-I)^3=32n^2hh^tJ.
\tag{5}
\]

They have the positive MUM sign for \(S=-J\). Also \(A^6=I\), \([A,R]=I\), and \(K^6=I-6rr^tJ\). Thus the exterior's original mixed node has a negative rank-one unipotent part. In a pure polarized component limit that part must disappear, by the [rank-one sign criterion](period-node-sign.md#nilpotent-criterion). Its remaining finite plane has the real conjugacy class of the positive order-six pair \(A\).

## Exact determinant divisor

Cut around the first three conifolds. The other side has tuple and image

\[
(T',P,R,K),\qquad G_{3,n}=\langle P,R,A\rangle.
\tag{6}
\]

Cut around all four instead. The other side has

\[
(T',B,K),\qquad G_{4,n}=\langle B,K\rangle\subset G_{3,n}.
\tag{7}
\]

Both determinant divisors are exactly

\[
\boxed{q(G_{3,n})=q(G_{4,n})=4n^2,\qquad
q(G)=\gcd_{g\in G}\det(g-I).}
\tag{8}
\]

For the lower bound let \(m=2n\). Every generator displacement satisfies these three conditions:

* Its first row is divisible by \(m\).
* Its third column is divisible by \(m\).
* Its \((1,3)\) entry is divisible by \(m^2\).

For \(A,R\), that row and column are zero. For \(P\), they are

\[
\operatorname{row}_1(P-I)=(0,-2n,0,2n),\quad
\operatorname{col}_3(P-I)=(0,2n,0,2n)^t,\quad(P-I)_{13}=0.
\tag{9}
\]

These conditions are preserved by multiplication: in the intersection entry of the cross term, every summand is divisible by \(m^2\). They are preserved by inversion because

\[
g^{-1}-I=-J(g-I)^tJ
\tag{10}
\]

interchanges the indicated row and column up to signs. Divide the first row of \(g-I\) by \(m\); the third column remains divisible by \(m\). Hence \(m^2\mid\det(g-I)\) for every \(g\in G_{3,n}\), and therefore for \(G_{4,n}\).

The upper bounds follow from exact words:

\[
\det(T'R-I)=4n^2,\qquad
\det(BK^2-I)=-68n^2,\qquad
\det(B^2K-I)=128n^2.
\tag{11}
\]

The last two integers have gcd \(4n^2\). The three-punctured root (7) thus retains the same growing arithmetic obstruction as (6).

## Degeneration consequence

Consider a sequence of actual polarized horizontal period maps restricting to (3), with \(n\to\infty\), in which either specified cluster curve is pinched. Use the independently normalized component convergence and energy conservation of [component compactness](period-component-energy.md).

Every component on the detached conifold side has zero outer arrow. The entire branch group fixes \(h\), as do all its subgroups. After normalization and convergence, a subsequence of unit fixed vectors gives a nonzero fixed vector in each limiting representation. The fixed-part lemma for a pure polarized component gives \(\alpha=0\).

Every component on the other side also has zero outer arrow. Any fixed word in its component generators belongs before normalization, up to conjugacy, to \(G_{3,n}\) or \(G_{4,n}\). Its determinant displacement is a multiple of \(4n^2\). Component convergence makes that integer bounded, so it is eventually zero. Thus every element of the limiting component group satisfies \(\det(g-I)=0\). The [rank-four character argument](period-determinant-bound.md#why-the-zero-value-is-excluded) forces a nonzero invariant part and hence \(\alpha=0\).

This proof does not bound the lengths of component words in the original marking. It permits parameter-dependent internal braids, twists, and additional stable components on the indicated sides of the specified cut. Consequently,

\[
\boxed{\text{Either specified cut pinched, }n\to\infty
\quad\Longrightarrow\quad\text{every exterior component has zero outer energy}.}
\tag{12}
\]

By conservation, neither cut can occur in an exterior sequence required to retain positive outer energy. In particular neither realizes the budget \(\sum a_v=1\) in the [Hodge-holonomy note](period-node-hodge-holonomy.md#exterior-energy-budget).

## Other fixed conifold clusters

Stable selection of a subset of the four conifold entries, preserving their order, gives the following spectra. Each polynomial is \((x-1)^2(x^2-tx+1)\).

| Selected conifold subset | \(t\) |
| --- | ---: |
| \(a,c\) | \(-34\) |
| \(a,e\) | \(-223\) |
| \(a,r\) | \(1\) |
| \(c,e\) | \(-7\) |
| \(c,r\) | \(1\) |
| \(e,r\) | \(-2\) |
| \(a,c,e\) | \(2\) |
| \(a,c,r\) | \(-30\) |
| \(a,e,r\) | \(-198\) |
| \(c,e,r\) | \(-6\) |

Besides the triple and all-four blocks already treated, the quasi-unipotent choices are the order-six pairs \((a,r),(c,r)\) and the pair \((e,r)\). The last obeys

\[
(\tau_eR)^2=I-2(e+r)(e+r)^tJ.
\tag{13}
\]

Its negative rank-one unipotent part must disappear on a polarized root seeing this product. The present calculation does not force retention of that Jordan block, so (13) alone does not exclude that degeneration.

This table concerns the specified stable-selection curves. Arbitrary exterior braids can transport conifold vectors by \(T'\) or \(K\), which do not preserve \(h\). Neither the table nor the branch fixed-vector argument classifies those curves.

## Finite-pair carrier filter

Suppose that, after detaching one of the order-six pair leaves, a single five-punctured component carries positive outer energy. It contains the original MUM marking, the two remaining conifold markings, the pair node, and the exterior node \(K\). This argument permits loss of nilpotent rank at the original unipotent markings.

The pair leaf has its nonconstant rank-two system in the middle Hodge positions and a constant outer pair. The [finite-node Hodge-holonomy theorem](period-node-hodge-holonomy.md#finite-node-character) forces its positive-pair node on the retained component to have top weight zero and middle weight \(5/6\). At \(K\), the finite positive order-six plane may be outer, giving weights \((1/6,0)\), or middle, giving \((0,5/6)\).

The retained component has no fixed part. Its peripheral displacement ranks are at most \(3,1,1,2,2\), and their sum must be at least eight. At least one original conifold therefore retains rank one. Thus the middle arrow is nonzero as well as the outer arrow.

Write \(a=\operatorname{pardeg}E^{3,0}\), \(b=\operatorname{pardeg}E^{2,1}\). Here \(\deg K_{\log}=3\). Each original conifold marking contributes at least one to the outer-arrow divisor, even if its monodromy becomes trivial. Each finite positive order-six point contributes at least \(5/6\), for either finite-plane assignment. The [signed local-order calculation](period-constant-root-pair.md#divisor-bound) gives

\[
b-a+3\ge 2+\frac56+\frac56,\qquad b-a\ge\frac23.
\tag{14}
\]

If \(K\)'s finite plane is middle, the middle divisor has order at least \(1/3\) at each finite point. Hence

\[
b\le\frac76,\qquad a\in\mathbf Z_{>0},\qquad b\in\mathbf Z+\frac23.
\tag{15}
\]

These give \(a\ge1\), \(b\le2/3\), contradicting (14). This carrier is impossible with the middle assignment at \(K\), including the assignment required by the cited exterior budget.

If \(K\)'s finite plane is outer, the middle divisor has order at least one at \(K\) and \(1/3\) at the pair node. Thus

\[
b\le\frac56,\qquad a\in\mathbf Z+\frac16,\qquad b\in\mathbf Z+\frac56.
\tag{16}
\]

Together with \(a>0\) and (14), this leaves exactly

\[
\boxed{(a,b)=\left(\frac16,\frac56\right).}
\tag{17}
\]

Both divisor inequalities are equalities. No extra middle-arrow zero occurs at the MUM or conifold markings, so their expected unipotent residues are retained. Equation (17) is a necessary Hodge profile, not an existence statement for the integral exterior representation. Further degeneration of this five-punctured carrier is not addressed by this filter.

## Scope and certificate

Short exterior words already exhibit parameter growth:

\[
\operatorname{tr}(\tau_aK)=-n^2-3n-5,\qquad
\operatorname{tr}[T',P]=36n^2+5,\qquad
\operatorname{tr}[T',K]=28n^2+5.
\tag{18}
\]

They obstruct bounded matrices in this marking. They do not establish compactness modulo arbitrary exterior changes of marking, or preclude a different crossing component from carrying positive outer energy. The full exterior need not inherit the growing divisor of its cut subgroups.

The [new certificate](period-exterior-cut-divisor.py) verifies (3), (5), the row and column divisibility input, all three determinant witnesses, the fixed-subset spectra, (13), and (18). Run:

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-exterior-cut-divisor.py
```
