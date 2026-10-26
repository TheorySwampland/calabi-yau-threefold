# Evaluation kernel and the unresolved Segre term

Date: 2026-10-27. Status: a constraint on the actual normalized evaluation kernel, valid across singular curves and isolated rank-zero points, and an arbitrary-ideal formula on a rank-one evaluation neighborhood. The remaining sign is a specific zero-dimensional Segre inequality. These deductions await independent review; no general sign theorem or primitive-volume bound is proved.

## Actual data

Retain the smooth quotient resolution \(Z\), the corrected rank-two bundle \(G\), and the nef divisors \(L,N\), with

\[
\det G=N,\qquad K_Z=0,\qquad
\mathcal F=\operatorname{im}\bigl(V\otimes\mathcal O_Z\to G\bigr),
\qquad V=H^0(Z,G).
\]

The [branch calculation](general-determinant-base-branch-control.md) proves that \(G(L)\) is globally generated. It also proves that a non-nef horizontal curve \(C\) with \(LC<d/8\) has normalization \(\nu:\overline C\to C\) satisfying

\[
\overline C\simeq\mathbf P^1,
\qquad
\nu^*G\simeq\mathcal O_{\mathbf P^1}(n_C+1)
\oplus\mathcal O_{\mathbf P^1}(-1),
\qquad n_C=NC\ge0.
\tag{1}
\]

The negative quotient in (1) is unique. The question here is whether an arbitrary evaluation ideal supported over such curves can increase the moving fourth power of \(\xi=\mathcal O_{\mathbf P_Z(G)}(1)\).

## The normalized evaluation kernel

Assume that evaluation has generic rank one on \(C\), but allow \(C\) to be singular, to meet other base components, and to contain points where evaluation has rank zero. Define the actual bundle

\[
\mathcal F_C=(\nu^*\mathcal F)/\mathrm{torsion}
\]

on \(\overline C\simeq\mathbf P^1\). It is globally generated, because it is a quotient of \(V\otimes\mathcal O_{\mathbf P^1}\).

Every global section maps to zero in the negative summand of (1). Consequently the image of \(\mathcal F_C\to\nu^*G\) is

\[
S_C=\mathcal O_{\mathbf P^1}(n_C+1)(-Z_C),
\tag{2}
\]

for an effective divisor \(Z_C\). This divisor records the common zeros of the positive evaluation direction on the normalization. Put

\[
a_C=\deg S_C=n_C+1-\deg Z_C\ge0,
\]

and define \(K_C\) by the exact sequence of vector bundles

\[
0\longrightarrow K_C
\longrightarrow\mathcal F_C
\longrightarrow S_C
\longrightarrow0.
\tag{3}
\]

**Proposition.** If \(K_C=\bigoplus_j\mathcal O_{\mathbf P^1}(b_j)\), then

\[
\boxed{
\sum_j\max(-b_j,0)\le a_C\le n_C+1.
}
\tag{4}
\]

**Proof.** Let \(K_C^+\) be the direct sum of the positive-degree summands of \(K_C\). It is a subbundle of \(\mathcal F_C\): both \(K_C/K_C^+\) and \(\mathcal F_C/K_C\) are locally free. The quotient \(\mathcal F_C/K_C^+\) is globally generated, so its determinant has nonnegative degree. Its degree is

\[
a_C+\sum_{b_j\le0}b_j,
\]

which proves (4). \(\square\)

This is an actual evaluation constraint, rather than a replacement of the base by a smooth or monomial model. It survives singularities of \(C\) and isolated rank-zero points because it is stated on the normalization using the pulled-back image sheaf. It does not cover the different case in which evaluation has generic rank zero along \(C\).

## Arbitrary transverse generator

The kernel in (3) has a direct ideal interpretation on a rank-one neighborhood. Suppose the cokernel of \(\mathcal F\to G\) is an invertible sheaf \(Q_B\) on a subscheme \(B\subset Z\), with reduced support a smooth curve \(C\):

\[
0\longrightarrow\mathcal F
\longrightarrow G
\longrightarrow i_*Q_B
\longrightarrow0.
\tag{5}
\]

No complete-intersection, ordinary-power, or reducedness hypothesis is imposed on the ideal \(\mathcal I_B\). Assume \(Q_B|_C=Q\simeq\mathcal O_{\mathbf P^1}(-1)\), and write

\[
M_C=\mathcal I_B/(\mathcal I_C\mathcal I_B).
\]

Tensoring (5) with \(\mathcal O_C\) gives

\[
0\longrightarrow Q\otimes M_C
\longrightarrow\mathcal F|_C
\longrightarrow A_C
\longrightarrow0,
\qquad A_C\simeq\mathcal O_{\mathbf P^1}(n_C+1).
\tag{6}
\]

Indeed, the relevant Tor sheaf is \(Q\otimes\mathcal I_B/(\mathcal I_C\mathcal I_B)\), because \(\mathcal I_B\subset\mathcal I_C\). After removing torsion, (6) identifies the kernel in (3) with \((M_C/\mathrm{torsion})(-1)\).

If

\[
M_C/\mathrm{torsion}
=\bigoplus_{j=1}^r\mathcal O_{\mathbf P^1}(m_j),
\]

then the actual constraint is

\[
\boxed{
\sum_{j=1}^r\max(1-m_j,0)\le n_C+1.
}
\tag{7}
\]

Equivalently,

\[
n_C+1-r+\sum_{j=1}^r\min(m_j,1)\ge0.
\tag{8}
\]

The rank term is necessary. The expression \(n_C-1+\sum_j\min(m_j,1)\) is equivalent to (8) only when \(r=2\). Additional generators of positive degree do not enlarge the budget in (7).

## The arbitrary rank-one ideal correction

There is a formula for (5) that retains the full ideal. First suppose (5) describes the entire evaluation image, allowing several curve components and their intersections, provided \(Q_B\) remains invertible on \(B\). Choose a smooth principalization

\[
f:Z'\longrightarrow Z,
\qquad
\mathcal I_B\mathcal O_{Z'}=\mathcal O_{Z'}(-D).
\]

The image

\[
G'=\operatorname{im}(f^*\mathcal F\to f^*G)
\]

is a vector bundle. Locally (5) is a surjection from \(\mathcal O^2\) onto \(\mathcal O_B\), with a unit coefficient. Thus its kernel is \(\mathcal O\oplus\mathcal I_B\), and after principalization the image is \(\mathcal O\oplus\mathcal O(-D)\). The bundle \(G'\) is generated by \(V\), and its tautological map has the same degree \(k\) and image \(T\) as the original map. Write \(e_T=\deg T\).

Write

\[
f_*(D^2)=-\sum_\alpha e_\alpha[C_\alpha],
\qquad
s_0(B,Z)=f_*(D^3).
\tag{9}
\]

Here \(e_\alpha\) is the generic transverse Hilbert–Samuel multiplicity, while the degree of \(s_0(B,Z)\) includes the full contribution at special points. These are the curve and point components of the Segre class, with the displayed signs. Segre classes depend on the integral closure of the full ideal, as recalled in [Cid-Ruiz, *Segre classes and integral dependence*, introduction and Section 3](https://link.springer.com/article/10.1007/s00208-026-03532-3).

Let \(q_\alpha\) be the degree of \(Q_B\) on the normalization of \(C_\alpha\), and put \(n_\alpha=NC_\alpha\). Direct elementary-transform intersection gives

\[
\boxed{
k e_T-\xi^4
=-\sum_\alpha e_\alpha(n_\alpha+2q_\alpha)
-\deg s_0(B,Z).
}
\tag{10}
\]

To verify this, let \(j:D\hookrightarrow Z'\), and let \(Q_D\) be the pullback of \(Q_B\) to the Cartier divisor \(D\). Then

\[
c_1(G')=f^*N-D,
\]

\[
c_2(G')=f^*c_2(G)-f^*N\,D+j_*c_1(Q_D).
\tag{11}
\]

The products of \(D\) with pulled-back codimension-two classes vanish. Also

\[
f^*N\,D^2=-\sum_\alpha e_\alpha n_\alpha,
\qquad
D\,j_*c_1(Q_D)=-\sum_\alpha e_\alpha q_\alpha.
\]

Substituting (11) into \((\xi')^4=c_1(G')^3-2c_1(G')c_2(G')\) proves (10). This argument retains arbitrary transverse ideals and special-point contributions in \(D^3\).

If all the reduced curve quotients have \(q_\alpha=-1\), the needed sign becomes precisely

\[
\boxed{
\deg s_0(B,Z)
\ge\sum_\alpha e_\alpha(2-n_\alpha).
}
\tag{12}
\]

For a neighborhood of a single component, the same calculation identifies its data, but a global moving-degree inequality still requires the complete evaluation ideal. When rank-zero strata prevent (5), the resolution identity in [the actual evaluation analysis](general-determinant-evaluation-segre.md) remains applicable.

## The one-multiplicity gap

Even in the single-curve case of (5), the standard positivity supplied by the generated transform does not prove (12). Restricting \(G'\) to the effective exceptional cycle \(D\), nonnegativity of the degree-two Schur class gives

\[
\bigl(c_1(G')^2-c_2(G')\bigr)D\ge0.
\]

Using (11), with \(q=-1\) and generic multiplicity \(e_C\), this reads

\[
\boxed{D^3\ge e_C(1-n_C).}
\tag{13}
\]

The desired lower bound is \(e_C(2-n_C)\). Thus this positivity estimate is short by exactly the generic multiplicity \(e_C\).

The same gap has a direct resolution interpretation. For an exceptional prime over the negative tautological section, let \(\delta_E\) be the moving square on its generic surface fiber and let \(\tau_E\) be its moving cube. Generation gives \(\delta_E,\tau_E\ge0\); the moving correction is the weighted sum of \(\delta_E-\tau_E\). The missing inequality compares the total weighted generic fiber degree with the total weighted cubic degree. It is stronger than the separate nonnegativity of those degrees.

## Remaining requirement

Equation (4) is valid for the actual normalized evaluation image, and (7) controls the negative degrees of arbitrary transverse generators wherever the rank-one presentation exists. Neither calculation yet controls the multiplication in the Rees algebra or proves (12). Passing to a monomial initial ideal without controlling specialization of the Rees algebra would not preserve the required conclusion merely from the generator degrees.

The unresolved invariant is therefore the point component of the full Segre class, or equivalently the aggregate difference between the moving cubic degree and the generic moving fiber degree over the rational negative section. Singular points, intersections, and rank-zero strata must be retained in that invariant. The ordinary-power calculation establishes the favorable sign in its stated case; it cannot replace this missing general inequality.

## Appendix: Newton compensation under an additional hypothesis

The generator budget does prove the missing sign when the full transverse ideal has a compatible monomial presentation. This appendix records that implication; it does not assert such a presentation or a suitable specialization for the actual evaluation ideal.

Assume (5) near a smooth rational curve \(C\), with \(Q|_C=\mathcal O(-1)\), and assume two regular normal directions split as

\[
\mathcal N_{C/Z}=\mathcal O(a)\oplus\mathcal O(-a-2),
\qquad a\ge-1.
\]

Suppose \(\mathcal I_B\) is monomial in compatible normal coordinates \(x,y\), and its minimal generator bundle is the direct sum of the corresponding monomial line bundles. A generator \(x^u y^v\) then has degree

\[
w(u,v)=-au+(a+2)v
\]

in \(M_C\). Let the successive vertices of the compact Newton boundary be

\[
p_i=(u_i,v_i),\quad 0\le i\le r,
\quad
u_0>u_1>\cdots>u_r=0,
\quad
0=v_0<v_1<\cdots<v_r,
\]

and set \(w_i=w(p_i)\), \(d_i=u_i v_{i+1}-u_{i+1}v_i>0\). The two-variable Segre formula gives

\[
e_C=\sum_{i=0}^{r-1}d_i,
\qquad
\deg s_0(B,Z)=\sum_{i=0}^{r-1}d_i(w_i+w_{i+1}).
\tag{14}
\]

For example, (14) follows by triangulating the Newton region from the origin: twice a triangle's area is \(d_i\), and its linear moment is its area times \((w_i+w_{i+1})/3\). The required Segre integral in two variables is proved in [Aluffi, *Segre classes of monomial schemes*](https://www.math.fsu.edu/~aluffi/papers/2013Scoms.pdf).

**Proposition.** Under these additional hypotheses, the actual generation budget (7) implies

\[
\boxed{\deg s_0(B,Z)\ge e_C(2-n_C).}
\tag{15}
\]

**Proof.** Newton vertices form a subset of the minimal generators, so

\[
\sum_{w_i\le0}(1-w_i)\le n_C+1.
\tag{16}
\]

If \(a=-1\), every \(w_i=u_i+v_i\) is positive, and adjacent sums are at least two. If \(a=0\), the first weight is zero and all later weights are at least two. Both cases give (15) term by term.

Suppose \(a\ge1\). The weights strictly increase along the boundary. Let \(h\) be the number of nonpositive weights and put \(S=-\sum_{i<h}w_i\). Then (16) gives \(n_C\ge S+h-1\). If \(h\ge3\), every adjacent sum is at least \(-S\ge2-n_C\), proving the result.

For \(h=2\), the only adjacent sum that can be smaller than \(1-S\) is \(w_0+w_1=-S\), and its deficit is exactly one. For \(h=1\), all sums are at least \(2-S\), except possibly the first when \(w_1=1\); its deficit is again exactly one. Since \(2-n_C\) is no larger than the relevant comparison value, it suffices to compensate this possible deficit.

In either exceptional case, the next edge exists, and its adjacent sum exceeds the comparison value by at least \(-w_0=au_0\). Moreover

\[
d_0=u_0v_1,
\qquad
d_1=u_1(v_2-v_1)+v_1(u_1-u_2)\ge v_1.
\]

Thus the weighted surplus of the next edge is at least

\[
d_1au_0\ge u_0v_1=d_0,
\]

which compensates the entire weighted deficit of the first edge. Every remaining edge has nonnegative surplus. Summing and using (14) proves (15). \(\square\)

This compensation uses all Newton boundary vertices and the rank-corrected generator budget. It is not restricted to a complete-intersection ideal or an ordinary power. The unproved bridge to the actual problem is still substantial: no specialization has been constructed that simultaneously preserves the needed Segre correction, retains the generation budget, and controls the contributions from singular, intersecting, or rank-zero strata. Consequently (15) is not asserted for the arbitrary actual evaluation ideal.
