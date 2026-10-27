# Weighted Francia section lifting

Date: 2026-10-27. Status: new simultaneous weighted restriction theorem, pending separate mathematical review. Every individual minimal-core null block now has an intrinsic quartic weight represented by an actual adjoint divisor. These weights give independent quotients of the full primitive quartic space even when other positive fixed components attach. The theorem is a lower quotient statement; injectivity of that full restriction remains open.

## Result

Use the actual canonical resolution and notation

$$
K=K_\Sigma,\quad V=K^2\ge730,\quad |K|=|M|+Z,
\quad a=KZ\le\frac{3V}{10}+6.
\tag{1}
$$

Let \(F_1,\ldots,F_s\) be all the canonical minimal Francia cores. For a trivial-character external-chain core, use its full weight and divisor from the [minimal-core parameter theorem](minimal-core-parameter-weight.md#result):

$$
b_i=\min(m_i,e_{N_i}),\qquad
D_i=b_iF_i+\sum_{j=1}^{b_i-1}(b_i-j)R_{i,j}.
\tag{2}
$$

Here the external \(A_{N_i-1}\) chain is disjoint from the support of the full core, which may be reducible or nonreduced. For every other core set \(b_i=1\) and \(D_i=F_i\). This includes no-contact and nontrivial-character blocks, as well as the [rational overlap configuration](rational-overlap-francia-quartic-bound.md#result), whose intrinsic quartic weight is one.

Set

$$
D=\sum_{i=1}^sD_i\le Z,\qquad w=\sum_{i=1}^sb_i.
\tag{3}
$$

Then for every \(q\ge2\),

$$
\boxed{
H^1(Z-D,qK-D)=0,\qquad
R_q\twoheadrightarrow H^0(D,qK).
}
\tag{4}
$$

Consequently, for the actual primitive quartic quotient,

$$
\boxed{
Q_4(R)\twoheadrightarrow
\mathcal Q(D)=\bigoplus_{i=1}^s\mathcal Q(D_i),
\qquad \dim\mathcal Q(D_i)=b_i,
\qquad w\le q_4(R).
}
\tag{5}
$$

Each weighted target is a free rank-one module over the actual algebra \(A_i=\mathbf C[t]/(t^{b_i})\). Equation (5) is a quotient of vector spaces with these specified target modules; it does not assert an action of \(\bigoplus_iA_i\) on the entire source.

Together with the weighted adjoint estimate,

$$
\boxed{2w\le10+V-3r,\qquad w\le q_4(R).}
\tag{6}
$$

These conclusions allow arbitrary attachments to other positive fixed components. They do not replace the second inequality by equality.

## Nested Francia cycles are orthogonal

For a weighted core put

$$
B_{i,j}=F_i+R_{i,1}+\cdots+R_{i,j}
\quad(0\le j<b_i),
\qquad B_{i,0}=F_i.
\tag{7}
$$

The effective sum of these nested cycles is \(D_i\). Direct intersection gives

$$
KB_{i,j}=1,\qquad B_{i,j}^2=-1,\qquad
B_{i,j}B_{i,k}=0\quad(j\ne k).
\tag{8}
$$

Thus each is a Francia cycle, although the ones with a rational tail need not have trivial dualizing sheaf. Their supports overlap; orthogonality in (8) is an intersection statement.

For an unweighted core use just \(B_{i,0}=F_i\). Different cores and their attached null configurations have disjoint support by the [Francia block separation theorem](francia-block-adjoint-contraction.md#maximality-prevents-a-null-connection). List all the cycles in (7) as \(B_1,\ldots,B_w\). Then

$$
D=\sum_{\alpha=1}^wB_\alpha,\qquad
KB_\alpha=1,\qquad B_\alpha B_\beta=-\delta_{\alpha\beta}.
\tag{9}
$$

The minimal-core parameter theorem gives

$$
L=K+D\text{ nef and big},\qquad
L^2=V+w,\qquad LB_\alpha=0.
\tag{10}
$$

This is the intersection input needed for simultaneous lifting. Disjointness of the \(B_\alpha\) is not needed.

## A minimal obstruction and Hodge index

Suppose that the first group in (4) is nonzero. Choose a coefficientwise minimal nonzero \(A\le Z-D\) supporting nonzero \(H^1(A,qK-D)\). The [minimal-support lemma](francia-block-adjoint-contraction.md#a-minimal-cohomology-support-has-one-constant) gives \(h^0(\mathcal O_A)=1\), and a nonzero dual section is generically regular. Write

$$
b=KA,\quad c=A^2,\quad
x_\alpha=AB_\alpha,\quad n=AD=\sum_\alpha x_\alpha,
\quad Q=\sum_\alpha x_\alpha^2,\quad t=c+Q.
\tag{11}
$$

The integers \(x_\alpha\) can be negative, since the cycles are allowed to share components with \(A\). Adjunction and the finite zero divisor of the dual section give

$$
c\ge-b-2,\qquad c+n\ge(q-1)b\ge b.
\tag{12}
$$

Also \(Q\ge n\), because \(x^2\ge x\) for every integer, and \(n^2\le wQ\). Hence

$$
t\ge b,\qquad Q\le t+b+2.
\tag{13}
$$

The rational divisor class \(A+\sum_\alpha x_\alpha B_\alpha\) has square \(t\) and \(L\)-degree \(b+n\). Hodge index gives

$$
(V+w)t\le(b+n)^2.
\tag{14}
$$

If \(b\ge1\), the purely numerical calculation in the [unweighted simultaneous lifting proof](francia-block-adjoint-contraction.md#simultaneous-lifting-from-all-cores), with \(w\) in place of its core count, applies to (12)–(14). It uses no effectivity or disjoint-support property of the projected class. For completeness, when \(w\ge b\) it gives

$$
(b+n)^2\le b^2+(2b+w)Q
\le(3b+4w+6)t,
\tag{15}
$$

and when \(b\ge w\ge1\), weighted Cauchy–Schwarz gives

$$
(b+n)^2\le(b+w)(t+2b+2).
\tag{16}
$$

In either case \(V\le3(b+w)+6\). But \(A+D\le Z\), so \(b+w\le a\), and

$$
V\le3a+6\le\frac{9V}{10}+24,
\tag{17}
$$

contradicting \(V\ge730\). The case \(w=0\) is immediate from \(D=0\) and the already established positive-twist vanishing on \(Z\).

## The null root cannot meet two weighted layers positively

It remains to exclude \(b=0\). Negative definiteness of the canonical null locus and (12) force \(c=-2\), so \(A\) is a positive ADE root with connected support. Equations (12)–(13) give \(n\ge2\), \(Q\ge2\), and \(t=Q-2\).

If \(Q\ge3\), then (14) and \(n^2\le wQ\) yield

$$
V(Q-2)\le2w,\qquad V\le2w\le2a<V,
\tag{18}
$$

a contradiction. If \(Q=2\), necessarily \(n=2\). The intersection vector \((x_\alpha)\) must therefore have exactly two entries equal to one and every other entry zero.

The full connected null configuration containing \(A\) can meet only one minimal core. If that core is unweighted, it gives only one coordinate in (11), which already excludes this vector. If the configuration is internal to a weighted core, it has zero intersection with \(F_i\) and with its external chain, so every coordinate is zero.

The only remaining possibility is the weighted external \(A_n\) chain. Write \(A=\sum_{k=1}^n a_kR_{i,k}\) and set \(a_{n+1}=0\). A positive \(A_n\) root has coefficients one on an interval and zero elsewhere. Formula (7) gives

$$
AB_{i,0}=a_1,\qquad
AB_{i,j}=a_{j+1}-a_j\quad(1\le j<b_i).
\tag{19}
$$

This vector has at most one positive entry, equal to one; it can also have one negative entry. It cannot have two positive entries. This excludes the final case and proves the vanishing in (4).

## The actual weighted quotient

The divisor sequence and the vanishing just proved make \(H^0(Z,qK)\to H^0(D,qK)\) onto for \(q\ge2\). The actual source restriction onto \(Z\) is onto because

$$
qK-Z=K+((q-2)K+M)
\tag{20}
$$

has nef-big vanishing. Threefold restriction and the Du Val resolution identify the required section spaces, proving the second assertion of (4).

Every degree-one section vanishes on \(D\le Z\). Thus degree-one times degree-three products vanish there, and the degree-two restriction is onto. Restriction therefore gives the first map in (5). The supports of the \(D_i\) are disjoint, even though their constituent cycles in (7) are nested. The quotient on their sum splits as the displayed direct sum. The primitive parameter theorem gives its rank-one \(A_i\)-module for a weighted core, and the minimal-core degree-two pencil gives one dimension in every unweighted case.

For each full individual null block, its intrinsic quotient has the same dimension \(b_i\): this is the [minimal-core parameter calculation](minimal-core-parameter-weight.md#result) or the [rational-overlap calculation](rational-overlap-francia-quartic-bound.md#result). The full fixed divisor consequently retains all of those block contributions independently, including their nilpotent lengths. The remaining question is whether the restriction in (5) is injective. The existing identification \(Q_4(R)\simeq\mathcal Q(Z)\) removes the ambient-to-fixed-scheme kernel but does not answer this internal attachment question.
