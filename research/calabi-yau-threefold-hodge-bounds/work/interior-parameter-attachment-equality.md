# Interior parameter attachment equality

Date: 2026-10-26. Status: exact attachment theorem for every interior truncated parameter height, pending separate mathematical review. The proof uses the image of the structure-sheaf algebra on the degree-two test cycle. It does not require general canonical-degree sections to lift onto the first failed parameter layer. In particular the previous volume threshold is unnecessary. The subsequent [endpoint completion](endpoint-exceptional-point-equality.md#result) supplies the complementary case and proves the full weighted quartic equality.

## Result

Use the actual smooth canonical resolution and notation

$$
K=K_\Sigma,\qquad V=K^2\ge730,\qquad |K|=|M|+Z.
\tag{1}
$$

Let \(F\) be a full minimal Francia core with a disjoint external \(A_{N-1}\) chain \(R_1,\ldots,R_{N-1}\), and suppose that its actual character is trivial. Retain the parameter height \(e=e_N\) and the positive fixed multiplicity \(m\) from the [minimal-core parameter theorem](minimal-core-parameter-weight.md#the-transverse-parameter-algebra). Assume

$$
2\le e<N,\qquad m>e.
\tag{2}
$$

For a general line bundle \(G\) of the canonical multidegree on the full fixed scheme \(Z\), let \(\ell_F\) be the complete base-cluster length at the moving point of this core. Then

$$
\boxed{\ell_F\le e=b_F.}
\tag{3}
$$

All other positive components, their multiplicities, and their attachments remain in \(Z\). The full core \(F\) may be reducible or nonreduced. No inequality between \(V\) and \(e^2\) is imposed.

Together with the [higher-core theorem](higher-core-base-cluster-bound.md#result) and the [no-contact theorem](isolated-core-and-first-cutoff.md#result), this gives

$$
\boxed{
Q_4(R)\simeq\mathcal Q(Z)\simeq\mathcal Q(D),
\qquad q_4(R)=w,
\qquad 2q_4(R)\le10+V-3r
}
\tag{4}
$$

whenever no core is in the endpoint-overflow case \(e_N=N<m\). Here \(D\) is the actual weighted divisor and \(w=\sum_F b_F\). The subsequent [endpoint theorem](endpoint-exceptional-point-equality.md#result) supplies that final type, so (4) now holds without this restriction on the core collection.

## The degree-two test receives every general section

Put

$$
D_j=jF+\sum_{i=1}^{j-1}(j-i)R_i
\qquad(1\le j\le N).
\tag{5}
$$

The fixed divisor is antinef on every null prime. Its inverse-Cartan inequalities imply \(D_j\le Z\) whenever \(j\le\min(m,N)\). In particular both \(D_2\) and \(D_{e+1}\) are actual subcycles.

The [degree-two test-cycle theorem](higher-core-base-cluster-bound.md#a-degree-two-test-cycle-receives-every-general-section) applies because

$$
KD_2=2,\qquad p_a(D_2)=1.
\tag{6}
$$

For a general \(G\) it gives

$$
\boxed{
H^0(Z,G)\twoheadrightarrow H^0(D_2,G|_{D_2}),
\qquad h^0(D_2,G|_{D_2})=2.
}
\tag{7}
$$

The same general choice has one set-theoretic base point \(p\) on this core, at a smooth point of its positive prime away from every intersection. The [curvilinear base-ideal calculation](higher-core-base-cluster-bound.md#the-general-base-ideal-is-curvilinear) gives

$$
\widehat{\mathcal O}_{Z,p}=\mathbf C[[x,t]]/(t^m),
\qquad
\widehat{\mathfrak b}_{G,p}=(x',t^{\ell_F}),
\qquad 1\le\ell_F\le m.
\tag{8}
$$

One may take \(x'\) to be a global section \(\sigma\) lifting the nonzero section of \(G|_F\simeq\mathcal O_F(p)\), written in a local frame. It has a simple reduced zero at \(p\).

## A failed parameter does not survive restriction to the second layer

Contract only the external chain, writing \(\sigma_{\mathrm{ctr}}:\Sigma\to Y\), and let \(F_j\subset Y\) be the actual primitive symbolic multiple. For every \(j\le N\), the natural quotient construction gives

$$
R(\sigma_{\mathrm{ctr}})_*\mathcal O_{D_j}
=\mathcal O_{F_j}.
\tag{9}
$$

The [symbolic-image argument](minimal-core-parameter-weight.md#the-weighted-divisor-has-a-trivial-dualizing-sheaf) uses the pushed ideal valuations, rationality of the contraction, and Euler characteristic zero. For the identification in (9), it does not require \(F_j\) to carry a transverse parameter. The compatibility at the first failed height is also recorded in the [interior-cutoff calculation](interior-parameter-cutoff-bound.md#a-failed-parameter-layer-cannot-be-a-larger-complete-base-cluster).

These are quotient identifications of \(\mathcal O_Y\)-algebras. Therefore restriction \(D_j\to D_2\), after pushforward, is exactly the quotient \(F_j\to F_2\).

Set \(s=e+1\), and let \(\mathfrak n_s=I_{F/F_s}\). The character is trivial, so the beginning of the actual transverse filtration is

$$
0\longrightarrow\mathfrak n_s^2
\longrightarrow\mathfrak n_s
\longrightarrow\mathcal O_F
\longrightarrow0.
$$

Its connecting map sends \(1\in H^0(F,\mathcal O_F)=\mathbf C\) to a nonzero class. Otherwise a global lift of \(1\) would generate the locally principal transverse ideal \(\mathfrak n_s\) by Nakayama, providing a parameter on \(F_s\) contrary to \(s=e+1\). Thus \(H^0(\mathfrak n_s)\to H^0(\mathcal O_F)\) is zero.

Every global function on \(F_s\) is constant on the full \(F\); after subtracting that constant it lies in \(H^0(\mathfrak n_s)\), and hence in \(H^0(\mathfrak n_s^2)\). Equivalently, every nonconstant global function has transverse order at least

$$
s-e+1=2.
\tag{10}
$$

Its restriction to \(F_2\) is consequently zero. Combining this with (9) gives the decisive algebra statement

$$
\boxed{
\operatorname{im}\bigl[
H^0(D_s,\mathcal O_{D_s})
\longrightarrow H^0(D_2,\mathcal O_{D_2})
\bigr]=\mathbf C.
}
\tag{11}
$$

The transverse ideal here is the ideal of the full core \(F\). It need not be the whole nilradical when \(F\) is nonreduced. Equation (10) and the quotient compatibility remain valid for that full ideal.

## A longer base cluster would collapse the lifted two-dimensional space

The section \(\sigma\) in (8) is a unit everywhere on \(D_s\) away from \(p\). On the full \(F\), its zero scheme is just the Cartier point \(p\). Its nonzero value at the external contact propagates along every rational component of the chain, where \(G\) has degree zero. Nonvanishing on the reductions gives a unit on all their infinitesimal structure by Nakayama.

Thus \(\sigma|_{D_s}\) is regular and cuts a Cartier cluster \(\zeta_s\) supported at \(p\), with

$$
\operatorname{length}\zeta_s
=\deg(G|_{D_s})=KD_s=s.
\tag{12}
$$

Locally it is the ideal \((x')\) in \(\mathbf C[[x',t]]/(t^s)\).

Suppose \(\ell_F\ge s\). Restricting (8) to \(D_s\) then gives exactly the principal base ideal \((x')\). Every section of \(G\) on \(Z\), after restriction to \(D_s\), is divisible by \(\sigma|_{D_s}\) at \(p\); away from \(p\) this is automatic because \(\sigma\) is a unit. The local quotients therefore glue to a global function. Consequently

$$
\operatorname{im}\bigl[H^0(Z,G)\to H^0(D_s,G)\bigr]
\subseteq
\sigma|_{D_s}\,H^0(D_s,\mathcal O_{D_s}).
\tag{13}
$$

Restrict (13) to \(D_2\). Equation (11) makes its image a single line:

$$
\operatorname{im}\bigl[H^0(Z,G)\to H^0(D_2,G)\bigr]
\subseteq\mathbf C\cdot\sigma|_{D_2}.
\tag{14}
$$

This contradicts the surjective two-dimensional restriction in (7). Hence \(\ell_F<s=e+1\), proving (3).

Finally, the [torsion-free base-ideal pencil](higher-core-base-cluster-bound.md#a-torsion-free-pencil-bounds-the-quadratic-quotient) bounds \(\dim\mathcal Q(Z)\) by the sum of these actual complete base-cluster lengths. All previously closed types already have length at most their weight, and (3) supplies that inequality for every interior truncated type. The independent [weighted restriction quotient](weighted-francia-section-lifting.md#result) has dimension \(w\). These upper and lower bounds give (4).

## The endpoint completion

The proof here stops precisely at \(e_N=N<m\): there is no primitive failed layer \(F_{e_N+1}\) in the range \(j\le N\), and the constant-image statement (11) is unavailable. The [endpoint completion](endpoint-exceptional-point-equality.md#result) instead retains the whole core block and fills the boundary at the parameter's exceptional last-root point. Hence both the interior and endpoint types now have their exact weighted contribution. The former numerical condition \(e_N\ge\sqrt{V/8}\) no longer describes an unresolved interior branch.
