# Active and passive intersection after separation

Date: 2026-10-28. Status: actual-sector intersection deductions and one unified completion criterion; awaiting independent review.

## Result

Retain the actual ideal-kernel setting and the frozen [passive-separation theorem](source-nonreduced-passive-separation.md). Write

\[
S=D+R,
\qquad D=\sum_i\nu_iP_i,
\qquad A=A_R.
\]

The full Cartier divisor \(D\), the embedded regular Cartier curve \(A\subset R\), and the reduced passive primes \(P_i\) are bounded. All passive primes occur in \(D\). The retained identities and estimates are

\[
\gamma=[A]+[C]-D^2,
\quad HA+HC\le K,
\quad
\lambda|_R\simeq\mathcal O_R(S+D+A),
\tag{1}
\]

\[
\alpha:=\deg\lambda|_A\in[0,2b],
\qquad
\beta:=\deg\lambda_C=2b-\alpha\in[0,2b],
\qquad
N:=S+qH\text{ nef},
\tag{2}
\]

where \(q\) is uniform and \(1\le b\le49\). Every full multiplicity in \(S,C,D,R,A\) remains present.

There are three new conclusions.

* For every passive prime \(P\), one has \(S^2P=PC\). Thus \(S^2D=DC\) is uniformly bounded. The contribution \(S[C_{\mathrm{pass}}]\) of every residual component lying in the passive union, with its full cycle multiplicity, is bounded on both sides.
* The numerical restriction of \(S\) to a passive prime still present in \(R\) is bounded. The possible negative contribution to \(SD^2\) is confined to a precisely defined canonical-degree term of the generated node-gradient pencil on the passive primes omitted entirely from \(R\).
* A uniform upper bound for

    \[
    \boxed{\chi(\mathcal O_C)-A^2+\mathfrak q(S)}
    \tag{3}
    \]

    bounds the full support degree \(H^2S\) and hence the actual transformed point objects. Here \(A^2=\deg\mathcal O_A(A)\) is computed on the full \(R\), and \(\mathfrak q(S)\) is the omitted-pencil term defined in (16) below.

The criterion also admits \(S[C_{\mathrm{out}}]\) in place of \(\chi(\mathcal O_C)\), up to a uniform additive constant, where \(C_{\mathrm{out}}\) is the weighted residual cycle outside the passive union. Thus passive-contained residual components no longer supply an independent intersection obstruction.

The passive-pencil term is uniformly bounded when both original node branches are generically ordinary or both lie in the nonflat source locus. Up to a uniform constant, only omitted passive primes with one branch of each kind contribute to (3).

No bound for (3) is assumed to follow solely from boundedness of \(D\) and \(A\). The final section identifies exactly where the omitted-pencil term can be unbounded.

## The Chern identity along a passive prime

The original actual Chern-character identity is

\[
\gamma=\lambda\cdot[S]-S^2+[C].
\tag{4}
\]

For a passive prime \(P\), the retained node calculation gives

\[
P\gamma=0,
\qquad (\lambda|_P)^{\otimes2}\simeq\mathcal O_P.
\]

In addition,

\[
\lambda\cdot[S]\cdot P=0.
\tag{5}
\]

To see this without extending \(\lambda\) to the ambient threefold, decompose the full surface cycle into its reduced primes with their coefficients. On a passive component, the Chern degree is zero by torsion. On a different nonpassive component \(Q\), its intersection with \(P\) is a proper effective Cartier curve on \(Q\). The restriction of \(\lambda|_Q\) to that curve is also the restriction of \(\lambda|_P\), since both come from the one line bundle on the full \(S\). Its degree is zero. This proves (5), including nonreduced intersection curves and all surface coefficients.

Intersect (4) with \(P\). It follows that

\[
\boxed{S^2P=PC.}
\qquad
\boxed{S^2D=DC.}
\tag{6}
\]

The passive primes and \(D\) belong to bounded divisor families. Choose uniform ample comparisons \(aH\pm P\) and \(aH\pm D\). Since \(HC\le K\), (6) bounds the absolute values of these intersections. This controls \(S^2D\); it does not replace it by the different intersection \(SD^2\).

## The passive residual correction has bounded intersection

For each passive prime, put

\[
D_P=C\cap P,
\qquad
M_P=\mathcal O_P(S+D_P).
\tag{7}
\]

The [passive residual theorem](source-passive-residual.md) says that \(D_P\) is an effective Cartier curve, possibly empty, and that \(M_P\) is globally generated with

\[
M_P^2=0.
\tag{8}
\]

One has \(HD_P\le HC\le K\). The retained Cartier-line transfer on the bounded integral surfaces \(P\) therefore bounds the line bundles \(\mathcal O_P(D_P)\). Their self-intersections and their intersections with bounded restricted ambient line bundles are uniformly bounded.

Expanding (8) and using (6) gives the exact relation

\[
\boxed{2S D_P=-PC-D_P^2.}
\tag{9}
\]

In particular \(S D_P\) is bounded on both sides. One also obtains

\[
\boxed{M_PD_P=\frac{D_P^2-PC}{2},}
\qquad 0\le M_PD_P\le B_1
\tag{10}
\]

for one uniform \(B_1\), where nonnegativity uses that \(M_P\) is nef and \(D_P\) is effective.

Now let \([C_{\mathrm{pass}}]\) be the full weighted sum of the integral components of \(C\) contained in at least one passive prime. Every such reduced curve occurs in the cycle of at least one \(D_P\): at its generic point, the quotient \(\mathcal O_C\twoheadrightarrow\mathcal O_{D_P}\) is nonzero. Its multiplicity in \(C\) is at most \(HC\le K\). Consequently, as effective cycles,

\[
[C_{\mathrm{pass}}]\le K\sum_P[D_P].
\tag{11}
\]

Use the nef divisor \(N=S+qH\) in (2). Equations (9)–(11) and the bounded number of passive primes give

\[
0\le N[C_{\mathrm{pass}}]
\le K\sum_P\bigl(SD_P+qHD_P\bigr)\le B_2.
\]

Since \(HC_{\mathrm{pass}}\le K\),

\[
\boxed{-qK\le S[C_{\mathrm{pass}}]\le B_2.}
\tag{12}
\]

This argument does not replace \(C\) by its reduction. Its full cycle coefficients enter (11). A separate scheme decomposition of \(C\) into a passive and nonpassive subscheme is unnecessary for the numerical conclusion.

## Restriction to a retained passive prime

Suppose a passive prime \(P\) remains a component of \(R\). Restrict a general regular divided tangent section to the integral \(P\). It is nonzero, so it cuts an effective Cartier divisor \(A_P\) on \(P\), possibly empty. The complete degree budget is additive over the full surface cycle of \(R\), hence

\[
HA_P\le HA\le K.
\]

The bounded Cartier-line lemma therefore controls \(\mathcal O_P(A_P)\). Restricting the exact line identity in (1) gives

\[
\boxed{
\mathcal O_P(S)=\lambda|_P\otimes\mathcal O_P(-D-A_P),
\qquad
\mathcal O_P(R)=\lambda|_P\otimes\mathcal O_P(-2D-A_P).
}
\tag{13}
\]

The torsion factor is numerically trivial. Thus the numerical classes in (13), and their pairings with every bounded ambient divisor restriction, lie in bounded finite sets after the retained finite-type stratification. In particular all contributions \(SPP_j\), with \(P\) retained and \(P_j\) passive, are bounded on both sides. The same holds for \(K_PM_P\), where

\[
K_P=\mathcal O_P(P)
\]

by adjunction. For uses requiring actual line-bundle families, (13) also shows directly that their squares belong to bounded line-bundle families; this retains the possible two-torsion gluing.

For a passive prime omitted from \(R\), its coefficient in \(S\) is already its bounded coefficient in \(D\). Nevertheless \(R|_P\) may have unbounded degree. The elementary injection \(\mathcal O_P(-R)\hookrightarrow\mathcal O_P\) is available there, since \(P\) is not a component of \(R\), but it does not bound the numerical class of \(R|_P\).

## The remaining contribution to the passive square

Expand

\[
SD^2=\sum_i\nu_i^2SP_i^2
+2\sum_{i<j}\nu_i\nu_jSP_iP_j.
\tag{14}
\]

For distinct primes, \(P_iP_j\) is an effective curve cycle of bounded \(H\)-degree. The universal nef shift gives

\[
SP_iP_j\ge-qHP_iP_j.
\]

For a diagonal term, (7) and adjunction on the integral Gorenstein surface give

\[
SP_i^2=K_{P_i}M_{P_i}-K_{P_i}D_{P_i}.
\tag{15}
\]

The second term is bounded. The first is also bounded for primes retained in \(R\), by (13). Define the remaining nonnegative quantity

\[
\boxed{
\mathfrak q(S)=
\sum_{P_i\not\subset R_{\mathrm{red}}}
\nu_i^2\max\{0,-K_{P_i}M_{P_i}\}.
}
\tag{16}
\]

All coefficients and prime families in this expression are already bounded. Equations (13)–(15) prove that one uniform constant \(B_3\) satisfies

\[
\boxed{-SD^2\le B_3+\mathfrak q(S).}
\tag{17}
\]

Thus only the negative canonical degree of an omitted passive gradient pencil can contribute an unbounded passive square term. A bound on \(S^2D\) from (6) does not establish (17) without retaining this distinction.

## One completion criterion

Intersect the first identity in (1) with \(S\). On the full Cartier curve \(A\), the line identity in (1) gives

\[
SA=\alpha-DA-A^2.
\]

The residual dualizing identity gives \(SC=\chi(\mathcal O_C)+\beta/2\). Therefore

\[
\boxed{
S\gamma=b+\frac\alpha2-A^2
+\chi(\mathcal O_C)-DA-SD^2.
}
\tag{18}
\]

The bounded families of \(D\) and \(A\) control \(|DA|\). Combining (17)–(18), there is one constant \(B_4\) such that

\[
S\gamma\le2b+B_4+
\chi(\mathcal O_C)-A^2+\mathfrak q(S).
\tag{19}
\]

**Completion theorem.** If the expression in (3) is uniformly bounded above by \(L\), then

\[
\boxed{
H^2S\le18K^2\bigl(2b+B_4+L+qK\bigr).
}
\tag{20}
\]

**Proof.** Apply the retained all-genus nef-functional estimate to \(S+qH\), use (19), and drop the nonnegative term \(qH^3\) from the left. The whole-support completion theorem then bounds the actual point objects, retaining their torsion lines, residual schemes and extension classes. \(\square\)

Let \([C_{\mathrm{out}}]=[C]-[C_{\mathrm{pass}}]\). Equations (2), (12), and \(\chi(\mathcal O_C)=SC-\beta/2\) show that

\[
\chi(\mathcal O_C)-S[C_{\mathrm{out}}]
\]

is bounded on both sides. Hence one may equivalently require an upper bound for

\[
S[C_{\mathrm{out}}]-A^2+\mathfrak q(S).
\tag{21}
\]

For example, independent bounds for \(-A^2\), \(\chi(\mathcal O_C)\), and \(\mathfrak q(S)\) suffice. If every residual component is passive, the residual term is already bounded by (12), regardless of residual multiplicity. If a separate argument makes the full residual scheme reduced, the elementary bound \(\chi(\mathcal O_C)\le h^0(\mathcal O_C)\le HC\le K\) also suffices for that term. Neither condition is assumed in (20).

## The two-branch alternatives on a passive prime

Write \(U=X\setminus\Sigma\) for the ordinary source open. At the node \(x\) of the general original curve over a passive prime \(P\), classify its two branch components by whether they meet \(U\) or lie in \(\Sigma\). A finite extension can order the branches; the conclusions descend to the integral \(P\).

If both components lie in \(\Sigma\), each branch belongs to one of the finitely many branches at \(x\) of the finitely many source curves in \(\Sigma\). Their tangent lines are constant on a dense parameter open. Their span is the node tangent plane, so the source-gradient map from \(P\) to \(\mathbf P(T_x^*X)\) is constant. Its generated pullback line is \(M_P\), hence

\[
M_P\simeq\mathcal O_P
\quad\text{when both branches lie in }\Sigma.
\tag{22a}
\]

No regular section on the full support is needed for this argument.

Suppose instead that both branch components meet \(U\). Let \(r_P\) be the generic order along \(P\) of the selected node discriminant. The valuation bound needed here is a direct divisorial version of the frozen [bounded stable-map presentation](source-stable-map-presentation.md#what-properness-supplies-over-the-original-base).

Indeed, its bounded smooth coarse-graph resolution \(Y'\to Y\) already carries a bounded effective divisor obtained from a fixed descended power of the total domain-node line. The strict transform \(P'\) represents \(\operatorname{ord}_P\): the proper birational morphism is an isomorphism at the generic point of a divisor of smooth \(Y\). If \(J\) is the retained relative very ample polarization, the bounded degree \(J^2B_{\mathrm{node}}\), together with the positive integer \(J^2P'\), bounds the coefficient of \(P'\) uniformly. No blowup of a parameter curve is needed.

Properness supplies the stable-map limit over the DVR of \(P\) after finite extension. The same descended-line calculation as in the frozen valuation theorem divides the total node thickness by the ramification index. The [full-path retention lemma](source-tail-hilbert-limit.md#both-ordinary-branch-components-retain-the-full-path) applies to this DVR: both original component maps are nonconstant because their ordinary opens map injectively to the Hilbert closure. Therefore the entire path over the original node is retained. This proves

\[
r_P\le B_{\mathrm{map}}'
\quad\text{when both branches are ordinary generically}.
\tag{22b}
\]

Only the valuation center has changed from the frozen application; the bounded graph and the two-component retention argument are the same inputs.

Use the leading-discriminant relation from [the passive matrix theorem](source-passive-residual.md#the-leading-normal-term-glues-across-passive-intersections). With \(r_j>0\) the smoothing orders of all passive primes and an effective Cartier curve \(Z_P\), it gives

\[
\sum_jQ_{Pj}r_j=-HM_P-HZ_P.
\]

The off-diagonal entries are nonnegative. Consequently

\[
0\le HM_P\le-Q_{PP}r_P
\le(-Q_{PP})B_{\mathrm{map}}'.
\tag{22c}
\]

The occurring matrices are bounded, so this bounds \(HM_P\). A uniform ample comparison \(aH\pm P\), restricted to \(P\), and nefness of \(M_P\) then bound \(|K_PM_P|\). Thus both same-kind branch alternatives contribute only a uniform constant to (16).

Let \(\mathfrak q_{\mathrm{mix}}(S)\) be the sum in (16) restricted to omitted passive primes for which exactly one branch lies in \(\Sigma\) and the other meets \(U\). Then

\[
\boxed{\mathfrak q(S)\le B_5+\mathfrak q_{\mathrm{mix}}(S).}
\tag{22d}
\]

The completion criterion therefore remains valid after replacing \(\mathfrak q\) by \(\mathfrak q_{\mathrm{mix}}\) and enlarging its uniform constant. One ordinary branch alone does not imply (22b): a rational tail on the other side can be deleted in stabilization, which is precisely why the retained two-branch argument is not invoked in that case.

## The omitted gradient pencil

The term in (16) has a geometric interpretation on each omitted passive prime, with no normality or slc assumption.

Normalize \(P\), then resolve its normalization:

\[
\widetilde P\xrightarrow{\pi}\overline P
\xrightarrow{\nu}P.
\]

Since \(P\) is Gorenstein, finite duality gives

\[
K_{\overline P}+B_{\mathrm{cond}}=\nu^*K_P
\]

as Weil divisors, where the conductor divisor \(B_{\mathrm{cond}}\) is effective. This is the normalization-duality identity in [Kollár, *Duality and normalization, variations on a theme of Serre and Reid*, arXiv:1811.00042v2, Section 4, paragraphs 48–50](https://arxiv.org/pdf/1811.00042v2). Only Gorenstein duality and effectivity of the conductor are used.

Put \(\widetilde M=\pi^*\nu^*M_P\), and let \(\widetilde B_{\mathrm{cond}}\) be the strict transform of the conductor. All exceptional corrections have degree zero against \(\widetilde M\), so

\[
K_PM_P
=K_{\widetilde P}\widetilde M
+\widetilde B_{\mathrm{cond}}\widetilde M.
\tag{22}
\]

If the gradient morphism is constant, \(M_P\) is trivial and this term is zero. Otherwise the generated line has square zero and defines a curve image. Let

\[
f:\widetilde P\longrightarrow B,
\qquad \widetilde M=f^*L,
\qquad \ell=\deg L>0
\]

be its Stein factorization. The general fiber \(F\) is a smooth connected curve. Equation (22) becomes

\[
\boxed{
K_PM_P=
\ell\bigl(2g(F)-2+
\widetilde B_{\mathrm{cond}}F\bigr).
}
\tag{23}
\]

Thus this degree is nonnegative if the general fiber is not rational. If it is negative, the general fiber is rational and its conductor degree is zero or one. The genus here is the genus of the general fiber of the resolved gradient morphism, not the genus of its base curve.

There is also control from the actual residual correction. Equation (10) and projection formula give

\[
M_PD_P=
\ell\,\bigl(F\cdot\pi^*\nu^*D_P\bigr)\le B_1.
\tag{24}
\]

The intersection in parentheses is a nonnegative integer. If it is positive, then \(\ell\le B_1\), and (23) bounds the negative canonical degree. Therefore any unbounded contribution to (16) must have \(\ell\to\infty\) on omitted passive primes whose gradient morphism has rational general fiber, conductor degree at most one on that fiber, and residual correction vertical for that morphism.

This is a necessary location for an escaping term, not an assertion that such an actual kernel family exists. The node-pencil condition \(M_P^2=0\) alone does not bound \(\ell\), and boundedness of the surface \(P\) does not supply a bound for the degree of a chosen morphism from it.

The uniform numerical criterion (20) keeps this remaining term together with the divided tangent self-intersection and the nonpassive residual contribution. It does not require separate restrictions on support multiplicity, discard nilpotent structure, or replace the original actual extension by an object on \(R\). No unrestricted source-boundedness or CY deformation-finiteness conclusion is claimed.
