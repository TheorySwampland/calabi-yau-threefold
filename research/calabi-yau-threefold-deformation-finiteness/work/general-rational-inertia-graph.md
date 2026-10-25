# Rational inertia graph and deformation rigidity

Date: 2026-10-25. Status: an exact axis-normalizer formula, a conditional rational-quotient graph reduction, a chosen-contraction deformation theorem, and a weighted logarithmic-defect identity. These are new deductions awaiting independent review. The global weighted sign and unrestricted deformation finiteness remain unresolved.

Continuation: [rational inertia weight obstruction](general-rational-inertia-weight-obstruction.md) derives a strict cubic/Chern condition from an exact rational negative part, null fixed support, and a finite directed smooth-flop history ending nef with endpoint orthogonality; it excludes a single smooth rational conic fixed component. Persistent exceptional \(H^2\) classes absorb the nonzero source index. Its separate positive-augmented-irregularity criterion requires finite-kernel maps from the full inertia fundamental groups, a premise not established by the Chern-null hypotheses.

## Setup and result

Let \(q:X\to Y\) be a projective crepant resolution of a projective Gorenstein quotient threefold with \(K_Y\simeq\mathcal O_Y\), where \(X\) is a smooth strict Calabi–Yau threefold. Let \(\mathcal Y\) be the canonical orbifold. Suppose

\[
\chi\bigl(\mathcal Y,R(T_{\mathcal Y})\bigr)=0
\quad\text{for every algebraic representation }R\text{ of }\mathrm{SL}_3.
\tag{RG1}
\]

For each orbit of generic exceptional components, let \(C_i\) be the compact smooth curve obtained in the Stein factorization of a resolution of the normalized exceptional divisor, as in the [full Cartan construction](general-branched-period-reduction.md#the-full-cartan-local-system). Assume additionally, for the rational graph conclusion, that

\[
g(C_i)=0\quad\text{for every }i.
\tag{RG2}
\]

**Rational graph theorem.** Under (RG1)–(RG2), every generic nontrivial stabilizer is \(C_2\), every zero-dimensional stabilizer enhancement is \(V_4=C_2\times C_2\), and every normalized singular curve is rational. Write \(r\) for the number of those curves, \(v\) for the number of enhancement points, and \(d_j\) for the number of enhancement branches on the \(j\)-th normalization, counting self-incidences separately. Then

\[
\sum_jd_j=3v,\qquad 4r=3v,
\qquad \sum_j(4-d_j)=0,
\tag{RG3}
\]

and

\[
e(Y)=0,\qquad e(X)=2r.
\tag{RG4}
\]

The valency is four on average; neither individual \(d_j=4\) nor a lower bound \(d_j\ge2\) follows from this argument.

**Deformation theorem.** For a semismall crepant resolution of a quotient target as above, without requiring (RG1)–(RG2), the locus in \(\operatorname{Def}(X)\) obtained by lifting locally trivial deformations of \(Y\) is smooth and has codimension \(\sum_i g(C_i)\). Its tangent space is the kernel of the full Cartan period map. In particular, (RG2) makes this locus all of the small deformation germ: every small source deformation admits the locally trivial deformation of this same contraction.

This is a conditional intersection of two reductions. The [very-general rational-base reduction](general-branched-period-reduction.md#rational-base-at-a-very-general-contraction) produces (RG2) for a canonical target, which can cease to be quotient. The theorem here requires (RG1) and the quotient property on the target to which (RG2) is applied.

Finally, on a smooth simple-normal-crossings exceptional model with the local \(V_4\)-Hilbert resolution at every enhancement, the residue functional of [central residue compensation](general-central-residue-compensation.md#result) satisfies

\[
\Theta_EE_j=\frac{4-d_j}{3},\qquad
N\Theta_E=\frac13\sum_j n_j(4-d_j)
\quad\text{for }N=\sum_jn_jE_j.
\tag{RG5}
\]

Equation (RG3) cancels the unweighted sum. It does not determine the weighted sign needed for compensation. A separate ordinary Chern bridge below closes the conditional subcase in which every fixed conic component has \(d_j\ge2\), subject to a directed smooth-flop history; that lower-valency condition is not established here.

## The axis-normalizer formula

The [finite representation-index criterion](general-representation-orbifold-selection.md#a-finite-test-for-every-representation) identifies (RG1) with vanishing of every trace coefficient

\[
\mu_t=\sum_S\frac{e_c(S)}{|H_S|}
\#\{h\in H_S:\operatorname{tr}(h\mid T)=t\}.
\tag{RG6}
\]

It also shows that every zero-dimensional full stabilizer is conjugate into \(\mathrm{SO}_3(\mathbb C)\). This is a local orthogonal representation, without a global quadratic tensor conclusion.

Consider a cyclic generic singular curve with normalization \(C_j\), genus \(g_j\), and stabilizer \(K_j\simeq C_{n_j}\). At an enhancement branch let \(L\) be its fixed axis in a local quotient chart, with full stabilizer \(H\subset\mathrm{SO}_3\). The axis stabilizer is

\[
N_H(K_j)=\operatorname{Stab}_H(L),\qquad
 e_{pj}=[N_H(K_j):K_j]\in\{1,2\}.
\tag{RG7}
\]

Indeed, a finite group fixing \(L\) pointwise is cyclic on its orthogonal plane. An element preserving \(L\) acts on it by \(+1\) or \(-1\); the kernel is exactly \(K_j\). The index-two case reverses the cyclic generator. Let \(d_j\) count the branches with \(e_{pj}=2\). Other marked branches are allowed and cancel from the formula.

For \(t\ne3\), put

\[
a_t(K)=\frac{\#\{h\in K\setminus\{1\}:\operatorname{tr}(h)=t\}}{|K|}.
\tag{RG8}
\]

Every nonidentity element of a finite rotation group fixes a unique axis. Partitioning those elements by the \(H\)-orbits of their axes gives

\[
\frac{\#\{h\in H:\operatorname{tr}(h)=t\}}{|H|}
=\sum_{\text{axis orbits }L}
\frac{\#\{h\in K_L\setminus\{1\}:\operatorname{tr}(h)=t\}}
{|N_H(K_L)|}.
\tag{RG9}
\]

Each puncture initially subtracts \(a_t(K_j)\) from the open curve contribution and restores \(a_t(K_j)/e_{pj}\). Consequently,

\[
\boxed{
\mu_t=
\sum_{\text{cyclic }j}a_t(K_j)
\left(2-2g_j-\frac{d_j}{2}\right)
+\sum_{\text{closed noncyclic }j}a_t(K_j)(2-2g_j),
\quad t\ne3.
}
\tag{RG10}
\]

A generic noncyclic \(K\subset\mathrm{SL}_2\) cannot be an axis-fixing subgroup of a finite \(\mathrm{SO}_3\)-group. Such a curve therefore has no enhancement under (RG1), explaining the second sum. Its base is smooth and closed. The formula uses normalization branches and remains valid when several branches belong to the same global curve.

When all generic groups are cyclic, define

\[
x_n=\sum_{j:n_j=n}\frac{2-2g_j-d_j/2}{n}.
\tag{RG11}
\]

For \(t=1+\zeta+\zeta^{-1}\), with \(\zeta\) of exact order \(m>1\), a cyclic group has one such element if \(m=2\), and two if \(m>2\), provided \(m\mid n\). Hence

\[
\mu_t=s_m\sum_{m\mid n}x_n,
\qquad s_2=1,\quad s_m=2\ (m>2).
\tag{RG12}
\]

There are finitely many orders. Descending induction on divisibility shows that vanishing of all these coefficients forces every \(x_n=0\), or

\[
\sum_{j:n_j=n}(4-4g_j-d_j)=0
\quad\text{for each }n.
\tag{RG13}
\]

Thus the index separates cyclic orders, while cancellation among different marked curves of the same order remains possible.

## Reduction to the trivalent V4 graph

Assume (RG2). Every component cover maps finitely onto the normalized singular curve, so Riemann–Hurwitz first gives \(g_j=0\).

For a cyclic generic group of order \(n_j\ge3\), axis reversal exchanges the endpoint nodes of \(A_{n_j-1}\). If this monodromy is nontrivial, the associated degree-two component cover is connected, is rational by (RG2), and is branched at exactly the \(d_j\) axis-reversing branches. Riemann–Hurwitz gives \(d_j=2\). If the monodromy is trivial, \(d_j=0\). Therefore

\[
2-\frac{d_j}{2}>0\quad\text{when }n_j\ge3.
\tag{RG14}
\]

Every closed noncyclic generic group also has strictly positive curve weight in (RG10). It contains an element of order greater than two: a finite subgroup of \(\mathrm{SL}_2\) with exponent two is at most \(\{\pm1\}\).

For any trace arising from an element of order greater than two, every summand in (RG10) is nonnegative, and a curve carrying that element contributes positively. The weights uncontrolled by (RG14) are those for \(C_2\), which contribute solely to trace \(-1\). Thus \(\mu_t=0\) excludes every generic group other than \(C_2\).

Every nonidentity element of an enhancement group fixes an axis, and its pointwise axis stabilizer is now \(C_2\). All nonidentity elements have order two. A faithful finite exponent-two subgroup of \(\mathrm{SO}_3\) is simultaneously diagonalizable, is contained in the even-sign group, and has order at most four. Since an enhancement group has no common invariant vector, it is exactly \(V_4\). It has three axes, all of normalizer index two. Hence \(\sum_jd_j=3v\).

The only nonidentity trace equation is

\[
0=\mu_{-1}=\frac12\sum_j(2-d_j)+\frac34v
=r-\frac34v.
\tag{RG15}
\]

This proves (RG3), including multiple incidence of one global curve at a point. The local hypersurface model is

\[
\mathbb C^3/V_4\simeq\{uvw=z^2\}\subset\mathbb C^4,
\tag{RG16}
\]

with three singular branches. For \(A_1\), reversal acts trivially on its single Dynkin node. There is consequently no degree-two component cover to which the preceding Riemann–Hurwitz argument applies. In particular, no global double cover or developability assumption has been made, and the argument does not exclude \(d_j=0\).

The identity-trace equation is

\[
0=\mu_3=e(Y_{\rm reg})+
\frac12(2r-3v)+\frac14v.
\tag{RG17}
\]

It gives \(e(Y_{\rm reg})=v/2\). Adding the unweighted strata gives \(e(Y)=0\). The resolution fiber has Euler number two over a generic \(A_1\)-point and four over a \(V_4\)-point. For the latter, the local toric Hilbert resolution has three rational curves meeting at one point; the Euler number is independent of the crepant resolution by the local McKay Euler formula in [Batyrev–Dais, Theorem 5.4](https://arxiv.org/pdf/alg-geom/9410001#page=14). Hence

\[
e(X)=e(Y_{\rm reg})+2(2r-3v)+4v=2r.
\tag{RG18}
\]

Vanishing orbifold representation indices do not imply Euler number zero for the smooth resolution.

## The locally trivial deformation locus

Let \(q:X\to Y\) now be any projective semismall crepant resolution in the setup, retaining the quotient assumption but dropping (RG1)–(RG2). Write \(\operatorname{Def}^{\rm lt}(Y)\) for the locally trivial deformation germ.

Rational singularities give \(q_*\mathcal O_X=\mathcal O_Y\). Contraction with the volume form and extension of reflexive differential forms on klt spaces give

\[
q_*T_X\simeq q_*\Omega_X^2\simeq\Omega_Y^{[2]}\simeq T_Y.
\tag{RG19}
\]

Under these two direct-image identities, [Bakker–Guenancia–Lehn, Proposition 2.26](https://link.springer.com/article/10.1007/s00222-022-01096-y) identifies locally trivial deformations of the target with locally trivial deformations of the specified morphism. The effectivization argument following their Corollary 2.27 and used in Corollary 2.29 produces an actual local deformation of this chosen \(q\). The conclusion concerns that chosen morphism; Corollary 2.27 alone is not being used to choose an unrelated resolution.

For a quotient target with torsion canonical class, \(\operatorname{Def}^{\rm lt}(Y)\) is smooth by [Graf–Schwald, Corollary 1.6](https://arxiv.org/pdf/2001.06339#page=3). The source Kuranishi germ is smooth by Bogomolov–Tian–Todorov. The forgetful map

\[
\iota:\operatorname{Def}^{\rm lt}(Y)\longrightarrow\operatorname{Def}(X)
\tag{RG20}
\]

has derivative the Leray injection \(H^1(T_Y)\hookrightarrow H^1(T_X)\) induced by (RG19).

The semismall decomposition theorem, with the Hodge realization in [de Cataldo–Migliorini, Theorem 1.0.1](https://arxiv.org/pdf/math/0204067#page=4), gives

\[
H^3(X,\mathbb Q)\simeq H^3(Y,\mathbb Q)\oplus
\bigoplus_iH^1(C_i,\mathbb Q)(-1).
\tag{RG21}
\]

A quotient variety is a rational homology manifold, so its intersection complex is the shifted constant sheaf. The relevant curve local system is the permutation system of exceptional components, whose middle extension gives the compact component covers including ramification. Semismallness rules out relevant point strata. Hodge types, quotient Dolbeault theory, and the volume form give

\[
h^1(T_X)-h^1(T_Y)=\sum_i g(C_i).
\tag{RG22}
\]

The locally trivial deformation of the morphism preserves its exceptional incidence and component covers, so its tangent directions have zero resolved Cartan periods. The [surjective full Cartan map](general-branched-period-reduction.md#the-full-cartan-local-system) and (RG22) identify the tangent space:

\[
\operatorname{im}H^1(T_Y)=\ker\left[
H^1(T_X)\longrightarrow\bigoplus_iH^0(K_{C_i})
\right].
\tag{RG23}
\]

Thus (RG20) is locally an embedding of the stated codimension. Under (RG2), it is a local isomorphism. This is an all-orders statement: the zero first-order period space accompanies an actual smooth deformation space of the same dimension. Since \(H^1(\mathcal O_X)=H^2(\mathcal O_X)=0\), the original contracting line bundle also extends uniquely on sufficiently small deformations.

For (RG1), semismallness holds automatically. At an enhancement every nonidentity rotation fixes an axis. The valuative McKay correspondence identifies crepant divisors with junior conjugacy classes, with centers given by images of the corresponding fixed subspaces; see [Ito–Reid, Theorems 1.4 and 1.6, and §2.10](https://arxiv.org/pdf/alg-geom/9411010#page=2). Thus there are no point-centered crepant exceptional divisors. Generic curve stabilizers already fix a line. Every fiber has dimension at most one, which is the semismall condition in this birational threefold setting.

The missing implication is explicit: this theorem does not establish that a very general canonical contraction has quotient singularities. Conversely, after a rational quotient target has been reached, higher-order source deformation alone cannot remove its markings.

## The logarithmic defect of a rational component

Impose additional geometric hypotheses: every exceptional prime \(E_j\) is smooth, the reduced union \(E\) has simple normal crossings, and the morphism has the local Hilbert-resolution model at every \(V_4\)-point. In particular, the three local branches at a point belong to distinct smooth primes. These hypotheses are not automatic for arbitrary crepant resolutions or for self-incidences of a global prime.

Then \(E_j\to\mathbb P^1\) is a rational conic bundle with exactly \(d_j\) reducible fibers. Each is two rational curves meeting at one point and is exactly the boundary contributed by the other exceptional primes. Write \(f\) for a fiber class and \(B_j=(E-E_j)|_{E_j}\). Then

\[
B_j\equiv d_jf,\qquad e(E_j)=4+d_j,
\qquad K_{E_j}^2=8-d_j,\qquad K_{E_j}f=-2.
\tag{RG24}
\]

It follows that

\[
e(E_j\setminus B_j)=4-2d_j,\qquad
(K_{E_j}+B_j)^2=8-5d_j,
\tag{RG25}
\]

and

\[
3e(E_j\setminus B_j)-(K_{E_j}+B_j)^2=4-d_j.
\tag{RG26}
\]

For the residue functional

\[
\Theta_E=c_2(X)+\frac23E^2-Z_E,
\tag{RG27}
\]

the [SNC surface identity](general-log-discriminant-compensation.md#the-joint-surface-identity) is \(3\Theta_EE_j=3e(E_j\setminus B_j)-(K_{E_j}+B_j)^2\), proving (RG5). In particular,

\[
\Theta_EE=0,\qquad
N\Theta_E=\frac13\sum_jn_j(4-d_j).
\tag{RG28}
\]

If every \(d_j=4\), this pairing vanishes for arbitrary coefficients. Otherwise the unweighted identity gives no weighted sign. Movability of a positive part restricts \(-N|_{E_j}\), but no argument here converts those restrictions to the required weighted inequality. Rationality alone does not imply a nonnegative logarithmic Bogomolov–Miyaoka–Yau defect.

## A conditional ordinary Chern bridge

For any smooth rational conic component of (RG24), the adjunction formula gives a simpler numerical quantity:

\[
c_2(X)E_j=e(E_j)-K_{E_j}^2=2d_j-4.
\tag{RG29}
\]

Suppose a rational pseudoeffective divisor has the exact decomposition \(L=P_\sigma+N_\sigma\), with \(N_\sigma=\sum_jn_jE_j\), \(n_j>0\), and \(L|_{E_j}\equiv0\). Assume \(c_2(X)L=0\), every component occurring in \(N_\sigma\) is such a smooth conic bundle with \(d_j\ge2\), and \(P_\sigma\) admits a finite directed sequence of smooth flops ending nef with strictly positive Chern costs at each nontrivial directed step. These are the usual smooth Chern transport hypotheses; no logarithmic residue-history condition is needed in this implication.

Miyaoka positivity at the nef endpoint and the Chern transport formula give \(c_2(X)P_\sigma\ge0\). Equation (RG29) gives \(c_2(X)N_\sigma\ge0\), hence both vanish. Strict positive flop costs force the directed history to be empty, so \(P_\sigma\) is already nef. A curve contained in the fixed support has zero intersection with \(L\); any other curve has nonnegative intersection with both \(P_\sigma\) and \(N_\sigma\). Thus \(L\) is nef, and in particular its Nakayama negative part vanishes.

This conditional argument needs no weighted logarithmic inequality. Its missing local premise is substantial: the index and component-cover calculations prove no \(d_j\ge2\) bound for \(A_1\). Unmarked rational \(A_1\)-curves remain allowed by those calculations; on a smooth such component (RG29) is negative.

## An actual boundary and the remaining input

The even-sign quotient

\[
Y=(E_1\times E_2\times E_3)/V_4
\tag{RG30}
\]

has forty-eight rational \(A_1\)-curves and sixty-four \(V_4\)-points, with four markings on every curve. Its smooth strict crepant resolution has \((h^{1,1},h^{2,1})=(51,3)\). The Hodge data and the fact that the three elliptic moduli give all local source deformations appear in [Donagi–Macerato–Sharpe, the table in §1 and Theorem 4.4](https://arxiv.org/pdf/1707.05322#page=12). These agree with (RG18) and the local isomorphism (RG20).

The tangent bundle of the abelian cover is equivariantly trivial. Every even-sign element has eigenvalue one, so the equivariant holomorphic Euler characteristic vanishes for every tangent representation. This gives (RG1), as calculated in the [representation-index example](general-representation-orbifold-selection.md#an-actual-undetected-quotient). The example has positive augmented irregularity. If the elliptic factors are pairwise nonisogenous, a nef class vanishing on every singular curve has zero degrees along all three factor axes and is zero. It does not supply the required nonzero Chern-null residual class.

The example shows that rationality, index cancellation, and disappearance of ordinary Cartan periods can coexist with persistent enhancements. Useful missing global inputs are a proof that the canonical rational endpoint is quotient, or a weighted sign or rational-selection theorem using the actual Chern-null nef geometry. Equation (RG28) identifies the exact weighted quantity in the SNC Hilbert-model overlap; the ordinary Chern alternative requires the unproved lower-valency bound. Neither missing premise is asserted here.
