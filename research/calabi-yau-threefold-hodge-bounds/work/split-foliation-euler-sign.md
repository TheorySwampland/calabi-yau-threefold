# Split foliation Euler sign

## Result

Let \(X\) be a smooth connected projective complex threefold with \(K_X\simeq\mathcal O_X\). Let \(L\) be nef with \(\nu(L)=1\), and let \(\mathcal F\) be a saturated codimension-one foliation with canonical singularities and

\[
T_{\mathcal F}\simeq L^{-a}\oplus L^{-b},
\qquad a,b>0.
\tag{1}
\]

Then

\[
\boxed{e(X)+(a+b)c_2(X)c_1(L)\ge0.}
\tag{2}
\]

In particular, if \(c_2(X)c_1(L)=0\), then

\[
\boxed{e(X)\ge0.}
\tag{3}
\]

Consequently the equality case

\[
\dim_{\mathbf C}\bigoplus_{j>0}H^0(X,\Omega_X^2\otimes L^j)=2
\tag{4}
\]

in the simply connected, nonsemiample, Chern-null numerical-dimension-one residual satisfies the Euler sign. In fact that residual has

\[
\boxed{e(X)\ge2,\qquad h^{2,1}(X)\le h^{1,1}(X)-1.}
\tag{5}
\]

Thus its entire positive graded two-form space has dimension at most one whenever \(e(X)\le0\). Neither (3) nor (5) assumes that the singularities are everywhere simple, that a separatrix is algebraic, or that its normalization immerses in the original threefold. The general numerical-dimension-one residual remains open when (4) fails.

The new mechanism is an effective curve on the projective bundle of tangent directions of \(\mathcal F\). Canonicity makes its dimension the expected one, and the split nef dual makes its tautological degree nonnegative. The complete derivation below is pending independent review.

## Rank zero

Write

\[
E=T_{\mathcal F},\qquad \varphi:E\longrightarrow T_X,
\qquad
\Sigma_0=\{x\in X:\operatorname{rank}\varphi_x=0\}.
\]

Here rank is the rank of the map on fibers, not the sheaf-theoretic rank. The following observation does not require the splitting (1).

**Lemma.** If a codimension-one canonical foliation on a smooth threefold has locally free tangent sheaf, then \(\Sigma_0\) is finite or empty.

**Proof.** Saturation makes the rank-at-most-one locus have codimension at least two. Suppose that an irreducible curve \(B\) lies in \(\Sigma_0\). Work near a smooth general point of \(B\). Choose a frame \(u,v\) of \(E\), a frame of \(T_X\), and a nowhere vanishing local three-form. Every matrix entry of \(\varphi\) belongs to \(I_B\). The coefficients of the defining one-form

\[
\omega=\iota_v\iota_u\Omega
\]

are its two-by-two minors, and hence belong to \(I_B^2\). This is a saturated local defining form: since \(E\) is the tangent sheaf of the saturated foliation, the minors have no common divisorial factor.

Blow up the smooth center \(B\) locally, and let \(Q\) be the exceptional divisor. If \(m\) is the vanishing order of the pulled-back one-form along \(Q\), then \(m\ge2\). Indeed, every pulled-back coefficient is divisible by a local equation of \(Q\) squared, while pullback of a holomorphic differential introduces no poles. Saturating the form gives

\[
N_{\mathcal F'}=\pi^*N_{\mathcal F}(-mQ)
\]

near the generic point of \(Q\). Since the center has codimension two,

\[
K_{X'}=\pi^*K_X+Q,
\qquad
K_{\mathcal F'}=\pi^*K_{\mathcal F}+(1-m)Q.
\tag{6}
\]

Thus \(Q\) has foliation discrepancy at most \(-1\), contradicting canonicity. This local extraction defines a divisorial valuation over \(X\); blowing up the closure of the center and resolving away from its general point computes the same discrepancy. No global smoothness assertion about the closure of \(B\) is needed. Therefore \(\Sigma_0\) contains no curve and is finite. \(\square\)

Only this discrepancy consequence of canonicity will be used. For any saturated rank-two distribution with locally free tangent sheaf and finite \(\Sigma_0\), the following incidence construction and Chern calculation apply even without integrability.

## Tautological incidence

Use the quotient convention

\[
p:P=\mathbf P_X(E^*)\longrightarrow X,
\qquad
p^*E^*\twoheadrightarrow\mathcal O_P(1).
\]

Thus \(P\) parametrizes lines in the fibers of \(E\), and dualizing the tautological quotient gives

\[
\mathcal O_P(-1)\longrightarrow p^*E
\overset{p^*\varphi}{\longrightarrow}p^*T_X.
\]

The composite is a section

\[
s\in H^0(P,p^*T_X\otimes\mathcal O_P(1)).
\]

Let \(S=Z(s)\) be its scheme of zeros. Its fiber over \(x\) is the projectivization of \(\ker\varphi_x\). Accordingly:

* There is no point of \(S\) over the rank-two locus.
* There is exactly one underlying point over each point of the rank-one locus.
* The whole fiber \(p^{-1}(x)\simeq\mathbf P^1\) lies in \(S\) for \(x\in\Sigma_0\).

The rank-one locus has dimension at most one, and the rank-zero locus is finite by the lemma. Thus \(\dim S\le1\). The ambient space \(P\) is a smooth fourfold and \(s\) is a section of a rank-three bundle. If \(S\) is nonempty, the principal ideal theorem gives dimension at least one for each irreducible component. The three local equations therefore have height three; in the regular local rings of \(P\), they form a regular sequence. Consequently \(S\) is a pure one-dimensional local complete intersection, and

\[
[S]=c_3(p^*T_X\otimes\mathcal O_P(1))\cap[P].
\tag{7}
\]

This identity includes the empty case, with both sides zero. The regular-section formula is [Stacks Project, Lemma 42.44.1](https://stacks.math.columbia.edu/tag/0FA8). In particular the right side is represented by an effective curve, with its full positive scheme multiplicities. No sign assertion for a localized class on an excess-dimensional zero locus is being used.

Put \(\xi=c_1(\mathcal O_P(1))\). Under (1),

\[
E^*=L^a\oplus L^b
\]

is nef, so \(\xi\) is nef on \(P\). This can also be checked directly: a curve in \(P\) gives a quotient line bundle of the sum of two pulled-back nef line bundles; at least one summand maps nontrivially to the quotient, forcing its degree to be nonnegative. Hence

\[
\xi[S]\ge0.
\tag{8}
\]

## Chern calculation

Write \(\ell=c_1(L)\) and \(k=a+b\), omitting \(p^*\) on pullbacks in products. The projective-bundle relation and normalization are

\[
\xi^2-k\ell\xi+ab\ell^2=0,
\qquad p_*\xi=1.
\tag{9}
\]

These signs follow from using the quotient projective bundle of \(E^*\), whose Chern roots are \(a\ell,b\ell\); see [Stacks Project, Section 42.36](https://stacks.math.columbia.edu/tag/02TV) and [Section 42.37](https://stacks.math.columbia.edu/tag/02TZ). In particular

\[
p_*\xi^2=k\ell,
\qquad
p_*\xi^4=k(a^2+b^2)\ell^3.
\tag{10}
\]

Since \(c_1(T_X)=0\), the top Chern class in (7) is

\[
c_3(p^*T_X\otimes\mathcal O_P(1))
=\xi^3+\xi c_2(X)+c_3(X).
\]

It follows that

\[
\begin{aligned}
\xi[S]
&=\int_P\left(\xi^4+\xi^2c_2(X)+\xi c_3(X)\right)\\
&=k(a^2+b^2)L^3+k\,c_2(X)L+e(X)\\
&=k\,c_2(X)L+e(X),
\end{aligned}
\tag{11}
\]

where the last equality uses \(\nu(L)=1\). Combining (8) and (11) proves (2) and (3). In particular this calculation does not need \(a=b\) and does not try to add sections having different twists on \(X\).

## Effective component budget

The incidence curve retains more information than the sign. Let \(C\) be the singular scheme of the foliation; locally it is defined by the two-by-two minors of \(\varphi\). Since \(E\) is locally free, it is empty or pure Cohen–Macaulay of dimension one, as proved in [Graded two-form splitting](graded-two-form-splitting.md).

For each irreducible reduced component \(B\) of \(C\), let \(H_B\subset P\) be the closure of its kernel direction over the generic rank-one locus. Let \(\mu_B\) be the generic scheme multiplicity of \(C\) along \(B\). At a general point of \(B\), elementary changes of the source and target frames write the matrix of \(\varphi\) as

\[
\begin{pmatrix}
1&0\\
0&A\\
0&B'
\end{pmatrix}.
\]

The singular scheme is \((A,B')\). In the fiber chart around its kernel line, the incidence equations are \((t,A,B')\). Thus the generic multiplicity of \(H_B\) in \(S\) is exactly \(\mu_B\), including nonreduced transverse singular schemes.

Every rank-zero point \(x\) contributes the vertical irreducible curve \(P_x=p^{-1}(x)\) to \(S\). It is a component because \(S\) is pure one-dimensional. Write its positive integral multiplicity as \(\epsilon_x\ge1\). These are all the irreducible components of \(S\), so

\[
[S]=\sum_B\mu_B[H_B]+\sum_{x\in\Sigma_0}\epsilon_x[P_x].
\tag{12}
\]

Because \(\xi P_x=1\), (11) becomes the exact effective budget

\[
\boxed{
e(X)+k\,c_2(X)L
=\sum_B\mu_B\deg(\mathcal O_P(1)|_{H_B})
+\sum_{x\in\Sigma_0}\epsilon_x.
}
\tag{13}
\]

The degree on a possibly singular \(H_B\) is equivalently computed on its normalization. Every term on the right is nonnegative, and the last terms are positive. In particular, under \(c_2(X)L=0\),

\[
e(X)\ge\#\Sigma_0.
\tag{14}
\]

## Equality-case Kupka degree

Now impose the hypotheses and equality (4) of [Graded two-form splitting](graded-two-form-splitting.md), and assume \(L\cdot B=0\) for a generically Kupka component \(B\). The cited note supplies the following already established facts: its normalization \(\nu:\widetilde B\to B\) is \(\mathbf P^1\); \(\nu^*L\simeq\mathcal O_{\mathbf P^1}\); the two restricted tangent fields span a nonabelian two-dimensional Lie algebra; and their unique common zero is the point \(p\) supporting the double rotational divisor \(2p\). Both ambient fields vanish at \(\nu(p)\).

After a constant change of basis on the normalized curve and a coordinate choice, the two normalized tangent fields are

\[
\partial_z,\qquad z\partial_z.
\]

The kernel direction of their map from the trivial rank-two bundle is consequently \([-z:1]\). It extends across infinity to a degree-one map

\[
\mathbf P^1\longrightarrow\mathbf P^1.
\]

Since \(\nu^*E\simeq\mathcal O_{\mathbf P^1}^{\oplus2}\), the corresponding lift to \(\nu^*P\simeq\mathbf P^1\times\mathbf P^1\) has

\[
\deg(\mathcal O_P(1)|_{H_B})=1.
\tag{15}
\]

This argument works for distinct weights \(a,b\): their powers are simultaneously trivial on the normalized rational curve. A ramification zero of \(d\nu\) multiplies both ambient images and therefore does not change the kernel ratio. Thus no immersion hypothesis has entered (15).

Let \(\mathscr K\) be the collection of generically Kupka components. If \(c_2(X)L=0\), the degree-zero condition \(L\cdot B=0\) for every singular component is supplied by [Foliation Chern defect](foliation-chern-defect.md). Combining (13) and (15) gives

\[
\boxed{
e(X)\ge\sum_{B\in\mathscr K}\mu_B+\#\Sigma_0.
}
\tag{16}
\]

Each \(B\in\mathscr K\) supplies at least one point in \(\Sigma_0\), namely \(\nu(p)\). Several components may supply the same point; (16) deliberately counts the set \(\Sigma_0\) only once.

In the full simply connected nonsemiample Chern-null residual, [Persistent curve decomposition](persistent-curve-decomposition.md) supplies \(\mathscr K\ne\varnothing\). Its construction uses the nonzero holomorphic Bott obstruction and the canonical generic transverse classification; no new generic-Kupka hypothesis is being introduced. Hence the first sum in (16) is at least one and \(\#\Sigma_0\ge1\), proving (5).

## Application and scope

The same construction has a direct extension beyond split tangent sheaves. Suppose \(\mathcal F\) is canonical, \(E=T_{\mathcal F}\) is locally free, \(E^*\) is nef, and its normal line bundle \(N\) satisfies

\[
N\text{ nef},\qquad \nu(N)=1,\qquad c_2(X)N=0.
\tag{17}
\]

Then again \(e(X)\ge0\). Indeed, put \(n=c_1(N)=c_1(E^*)\). The general rank-two projective-bundle calculation replaces (11) by

\[
\xi[S]
=e(X)+n\,c_2(X)+n^3-2n\,c_2(E).
\tag{18}
\]

The numerical identities \(n^3=0\) and \(n\,c_2(E)=0\) hold in (17), the latter by [Foliation Chern defect](foliation-chern-defect.md). Therefore \(\xi[S]=e(X)\), and nefness of \(E^*\) gives the sign. This extension neither assumes that \(E\) splits nor produces that splitting. It still requires local freeness and actual nefness of the foliation cotangent bundle; generic nefness does not justify nonnegative degree on the particular incidence components \(H_B\).

For the graded equality application, [Graded two-form splitting](graded-two-form-splitting.md) supplies (1), and [Differential tensor section trigger](tensor-section-trigger.md) supplies canonicity for the foliation defined by the unique positive twisted one-form. The primary singularity input to that latter deduction is Cascini–Spicer, [*MMP for co-rank one foliations on threefolds*](https://doi.org/10.1007/s00222-021-01037-1), Theorems 11.1 and 11.3 in the cited preprint, together with the established numerical-dimension-one nonvanishing bridge. The local lemma above uses only the definition of canonical discrepancy and the displayed blowup computation, rather than a classification of nonsimple points.

The sign (3) needs no simple connectedness or nonsemiampleness once a canonical split foliation and \(c_2(X)L=0\) are given. Those stronger hypotheses enter the production of the split foliation from (4) and, for the strict bound, the existence of a generically Kupka component. The proof does not establish that the two-form space is nonzero, nor create a second two-form from a single one.

The finite rank-zero condition is essential to this particular incidence proof. Without it the tautological zero scheme can have a surface over a rank-zero curve, and its top Chern class cannot be treated as an effective one-cycle by (7). Canonicity is what removes that excess-dimensional case here. Likewise, local freeness alone does not supply the nef tautological class: the positivity used in (8) comes from the nef split dual in (1), or from the explicit nef cotangent hypothesis in (17).

This closes the Euler-sign question for the full two-form equality branch, including its nonsimple doubled Kupka boundary. It leaves the zero- or one-dimensional graded two-form cases without the additional nef cotangent criterion, general reflexive tangent sheaves, and the unrelated descent of an immersed separatrix from a resolution unresolved.
