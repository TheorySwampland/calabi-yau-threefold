# Endpoint quadratic separator filtration

Date: 2026-10-23. Status: exact graded refinement of the torsion-length theorem, pending separate mathematical review. It identifies the additional modules whose regularity or length would need control; it does not exclude all general geometric lifts.

## Result

Retain the endpoint and finite-small-quadratic-section hypotheses of [the torsion-length theorem](endpoint-quadratic-torsion-length.md). After three general linear sections, let

$$
M=T/(\ell_1,\ell_2,\ell_3)T,
\qquad
\Gamma_0=Z\cap V(\ell_1,\ell_2,\ell_3).
\tag{1}
$$

The reduced point scheme $\Gamma_0\subset\mathbf P^b$ is arithmetically Gorenstein. Its coordinate ring $R$ has

$$
\operatorname{Hilb}(R,t)=\frac{a(t)}{1-t},
\qquad
a(t)=1+bt+(b+4)t^2+bt^3+t^4.
\tag{2}
$$

The full scheme $\operatorname{Proj}M$ has an isolated finite component supported on $\Gamma_0$, possibly thickened. Let $Y$ be its complementary open and closed subscheme. Replace only that isolated thickening by $\Gamma_0$, obtaining the saturated coordinate ring

$$
M'=R_{\Gamma_0\sqcup Y},
\qquad K=\ker(M\longrightarrow M').
\tag{3}
$$

Write $R_Y$ for the saturated coordinate ring of $Y$, and define the separator ideal and its finite quotient by

$$
J=\ker(M'\longrightarrow R_Y)\subset R,
\qquad C=R/J.
\tag{4}
$$

For a general fourth linear form $\ell=\ell_4$, put

$$
B=M/\ell M,\qquad B_Y=R_Y/\ell R_Y,
\qquad N=J/\ell J.
\tag{5}
$$

Then $H^0_{B_+}(B)$ has a graded filtration with successive factors

$$
\boxed{K/\ell K,\qquad N,\qquad H^0(B_Y).}
\tag{6}
$$

All three factors have finite length. The middle factor is determined by the separator quotient:

$$
\boxed{
\operatorname{Hilb}(N,t)=a(t)-(1-t)\operatorname{Hilb}(C,t),
\qquad \operatorname{length}N=3b+6.
}
\tag{7}
$$

Thus the earlier total-length bound has the exact refinement

$$
\operatorname{length}H^0(B)
=3b+6+\operatorname{length}(K/\ell K)
+\operatorname{length}H^0(B_Y).
\tag{8}
$$

No generic reducedness of the quadratic hull along $Z$ is assumed in this statement.

## Proof of the filtration

By the isolation argument in [the preceding note](endpoint-quadratic-torsion-length.md#three-hyperplanes-isolate-the-endpoint-component), the support of $K$ in projective space is contained in the finite set $\Gamma_0$. It may also have irrelevant torsion. Hence $\dim K\le1$ as a graded module. A general $\ell$ is a parameter on every one-dimensional component of $K$, so $K/\ell K$ has finite length.

The rings $M'$, $R$, and $R_Y$ are saturated. General $\ell$ is regular on each of them. Tensoring the exact sequence from (3) therefore gives

$$
0\longrightarrow K/\ell K\longrightarrow B
\longrightarrow M'/\ell M'\longrightarrow0.
\tag{9}
$$

Since the left-hand term is finite-length, local cohomology gives the exact sequence

$$
0\longrightarrow K/\ell K\longrightarrow H^0(B)
\longrightarrow H^0(M'/\ell M')\longrightarrow0.
\tag{10}
$$

For disjoint projective subschemes, the ideal sum is supported at the irrelevant vertex. Consequently $J$ is an ideal of finite colength in $R$, and (4) gives

$$
0\longrightarrow J\longrightarrow M'\longrightarrow R_Y\longrightarrow0,
\qquad
0\longrightarrow J\longrightarrow R\longrightarrow C\longrightarrow0.
\tag{11}
$$

Regularity on $R_Y$ allows the first sequence to be reduced modulo $\ell$ without a left-hand Tor term:

$$
0\longrightarrow N\longrightarrow M'/\ell M'
\longrightarrow B_Y\longrightarrow0.
\tag{12}
$$

The module $J$ has dimension one, and $\ell$ is regular on it because it is a submodule of $R$. Thus $N$ has finite length. Applying local cohomology to (12) gives

$$
0\longrightarrow N\longrightarrow H^0(M'/\ell M')
\longrightarrow H^0(B_Y)\longrightarrow0.
\tag{13}
$$

Equations (10) and (13) prove (6). The second sequence of (11) and regularity on $J$ give

$$
\operatorname{Hilb}(N,t)
=(1-t)\bigl(\operatorname{Hilb}(R,t)-\operatorname{Hilb}(C,t)\bigr),
\tag{14}
$$

which is (7). Evaluating at $t=1$ proves the length assertions.

## Degreewise form

Put $c_m=\dim C_m$, with $c_{-1}=0$, and let $a_m$ be the coefficient of $t^m$ in $a(t)$. Then

$$
\dim N_m=a_m+c_{m-1}-c_m\ge0.
\tag{15}
$$

In particular, the actual geometric torsion satisfies

$$
\dim H^0(B)_m\ge a_m+c_{m-1}-c_m,
\qquad
\sum_{i=0}^m\dim H^0(B)_i\ge h_{\Gamma_0}(m)-c_m.
\tag{16}
$$

Here

$$
h_{\Gamma_0}(0),h_{\Gamma_0}(1),h_{\Gamma_0}(2),h_{\Gamma_0}(3),h_{\Gamma_0}(m\ge4)
=1,b+1,2b+5,3b+5,3b+6.
\tag{17}
$$

For $m\ge5$, equation (15) says $\dim N_m=c_{m-1}-c_m$. Thus the tail of the forced separator contribution is precisely the decline of the finite quotient $C$. The total-length theorem does not by itself locate that contribution in high degree.

## A limitation of a high-degree-torsion argument

Suppose $I_Y$ contains a linear form $f$ that vanishes at none of the points of $\Gamma_0$, and also a second independent linear form $g$. Then

$$
\boxed{C_m=0\text{ for }m\ge4,
\qquad N_m=0\text{ for }m\ge5.}
\tag{18}
$$

Indeed, $f$ is regular on $R$, and $A_f=R/(f)$ is an Artinian Gorenstein algebra with Hilbert series $a(t)$ and one-dimensional socle in degree four. The class of $g$ is nonzero in $(A_f)_1$, since $R$ has no linear equations and $g$ is independent of $f$. Consequently $C$ is a quotient of $A_f$ by a nonzero homogeneous ideal. Every nonzero ideal in an Artinian Gorenstein algebra meets, hence contains, its one-dimensional socle: multiply a nonzero homogeneous element by a complementary-degree element using the perfect Gorenstein pairing. The quotient therefore has zero degree-four part, and every higher part is already zero in $A_f$. This proves the first assertion of (18), and (7) proves the second.

More generally, the same conclusion holds if $I_Y$ contains such an $f$ and any additional separator with nonzero class in $A_f$. No example realizing this condition as an endpoint lift is asserted. The conditional conclusion shows that a proof forcing torsion in degree at least five would need additional geometric input beyond the separator filtration and the Gorenstein pairing alone.

## Exact remaining issue

The module $C$ records the graded failure to separate the isolated Gorenstein point component from the complementary quadratic scheme. Its Hilbert function redistributes the fixed contribution $3b+6$ through (7). The other two factors in (6) are nonnegative additional contributions: $K/\ell K$ retains the isolated component's nilpotent thickening and intermediate irrelevant torsion, while $H^0(B_Y)$ retains the failure of the complementary scheme to have positive-depth hyperplane section.

No bound on the regularity of $C$, on either additional factor, or on their sum follows here from generation of the full endpoint ideal by quadrics and cubics. In particular, (7) is an exact geometric necessary condition, not an upper bound on the saturation defect of arbitrary quartic apolar algebras. Controlling those three specified modules, or excluding the corresponding separated geometric configuration, remains the missing step.

## Unconditional endpoint application

The later [component-isolation theorem](endpoint-quadratic-component-isolation.md) proves that the required isolated point component after three general sections exists for every endpoint. Therefore (6)–(16) hold for every general four-linear-parameter reduction, without the finite-small-hull hypothesis stated at the start. The complementary scheme $Y$ may have dimension greater than one; its saturated coordinate ring still admits the general regular linear form used in the proof. If $Y$ is empty, take $R_Y=0$, $J=R$, and $C=0$, so the formulas reduce to the Artinian reduction of the isolated component together with its extra thickening and irrelevant torsion.
