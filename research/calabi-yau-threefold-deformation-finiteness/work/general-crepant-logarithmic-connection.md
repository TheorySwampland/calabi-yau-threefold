# Crepant logarithmic connection

Date: 2026-10-27. Status: a new geometric consequence of the punctured tangent connection. The complete argument below awaits independent mathematical review. It proves a quotient conclusion when the reduced exceptional fiber is a smooth divisor, and excludes nontrivial small resolutions. It does not settle the case of a reducible or singular exceptional divisor.

The main advance over the [cone calculation](general-cone-connection-discriminant.md) is a pole-filtration argument on the actual resolution. No specialization of a meromorphic connection to a normal cone is assumed. The argument requires only a connection on the punctured tangent bundle; curvature, torsion, and volume preservation play no role.

## Result

Let \(Y\) be a smooth complex algebraic threefold and \(D\subset Y\) a smooth connected projective rational divisor. Assume

\[
K_Y|_D\simeq\mathcal O_D,
\qquad
N:=N_{D/Y}\simeq K_D.
\tag{LC1}
\]

The second identification follows from the first by adjunction. If \(T_{Y\setminus D}\) admits an algebraic connection, then

\[
\boxed{D\simeq\mathbf P^2.}
\tag{LC2}
\]

Neither ampleness nor nefness of \(-K_D\) is an assumption. In particular the assertion concerns arbitrary algebraic neighborhoods of the exceptional divisor.

Let \(f:Y\to(X,x)\) instead be a projective crepant resolution of an isolated Gorenstein canonical threefold germ, and put \(U=X\setminus\{x\}\). Two consequences are:

* If the reduced exceptional fiber is a smooth divisor \(D\), a connection on \(T_U\) implies

    \[
    \widehat{\mathcal O}_{X,x}
    \simeq\mathbf C[[u,v,w]]^{\mu_3},
    \qquad
    \zeta(u,v,w)=(\zeta u,\zeta v,\zeta w).
    \tag{LC3}
    \]

    The analytic germ is the same scalar quotient.

* If \(f\) is small and nontrivial, \(T_U\) admits no connection.

The [connection-defect construction](general-schur-defect-connection.md#local-connection) shows that \(d_{2,1}=0\) already supplies the connection used here. Thus all-Schur-MCM implies the quotient conclusion in the first situation, while \(d_{2,1}>0\) in the second. The conclusion does not require a differential-simplicity hypothesis.

## Positive canonical extension

Set

\[
F=T_Y(-\log D),
\qquad A=F|_D.
\tag{LC4}
\]

The logarithmic tangent sequence restricted to \(D\) is the Atiyah extension of its normal line bundle:

\[
0\longrightarrow\mathcal O_D
\longrightarrow A
\longrightarrow T_D
\longrightarrow0.
\tag{LC5}
\]

Its extension class is \(\pm c_1(N)=\pm c_1(K_D)\). This description uses only first-order transition functions of the embedding: differences between local logarithmic normal frames are the logarithmic derivatives of the normal transition functions. In particular nonlinear terms in the neighborhood do not change (LC5).

By [Peternell, *Varieties with generically nef tangent bundles*, Corollary 5.10 in the arXiv version](https://arxiv.org/pdf/0807.0982), a smooth projective rational surface has an ample polarization \(H\) for which \(T_D\) is generically ample. Fix such an \(H\). Equivalently, its smallest Harder–Narasimhan slope is positive:

\[
\mu_{\min,H}(T_D)>0,
\qquad
d:=(-K_D)\cdot H>0.
\tag{LC6}
\]

We claim that the extension itself has positive smallest slope:

\[
\boxed{\mu_{\min,H}(A)>0.}
\tag{LC7}
\]

First (LC5) implies \(\mu_{\min,H}(A)\geq0\). If equality held, let \(Q\) be the last Harder–Narasimhan quotient, a torsion-free semistable sheaf of slope zero. The composite \(\mathcal O_D\to A\to Q\) cannot vanish: otherwise \(Q\) would be a quotient of \(T_D\), contradicting (LC6).

Saturate this nonzero section inside \(Q\). Its rank-one saturation has double dual \(\mathcal O_D(B)\) for an effective divisor \(B\). Semistability gives \(B\cdot H\leq0\), hence \(B=0\). The induced section of \(\mathcal O_D\) is a nonzero constant, so the saturation is exactly \(\mathcal O_D\). Therefore \(Q/\mathcal O_D\) is torsion-free and, if nonzero, has slope zero. It is also a quotient of \(T_D\), again contradicting (LC6). Consequently \(Q=\mathcal O_D\).

This would give a nonzero map \(A\to\mathcal O_D\). Applying \(\operatorname{Hom}(-,\mathcal O_D)\) to (LC5) rules it out: \(H^0(D,\Omega_D^1)=0\), and the connecting map

\[
\mathbf C=\operatorname{Hom}(\mathcal O_D,\mathcal O_D)
\longrightarrow
\operatorname{Ext}^1(T_D,\mathcal O_D)
=H^1(D,\Omega_D^1)
\tag{LC8}
\]

sends \(1\) to the nonzero class \(\pm c_1(K_D)\). Its nonvanishing also follows from \(K_D\cdot H=-d\ne0\). This proves (LC7).

The rank of \(A\) is three and its total \(H\)-degree is \(d\). Since every Harder–Narasimhan slope is positive,

\[
0<\mu_{\min,H}(A),
\qquad
\mu_{\max,H}(A)<d.
\tag{LC9}
\]

The usual characteristic-zero tensor-product rule for maximal slopes, obtainable by restriction to a Mehta–Ramanathan general curve, now gives, for every \(k\geq1\),

\[
\begin{aligned}
\mu_{\max,H}
\bigl(A^*\otimes\operatorname{End}(A)\otimes N^k\bigr)
&=\mu_{\max,H}(A)-2\mu_{\min,H}(A)-kd\\
&<d-kd\leq0.
\end{aligned}
\tag{LC10}
\]

A sheaf of negative maximal slope has no nonzero section. We have proved the pole-coefficient vanishing

\[
\boxed{
H^0\bigl(D,A^*\otimes\operatorname{End}(A)\otimes N^k\bigr)=0
\quad\text{for every }k\geq1.
}
\tag{LC11}
\]

## Pole filtration

Put

\[
G=\Omega_Y^1(\log D)\otimes\operatorname{End}(F),
\qquad j:Y\setminus D\hookrightarrow Y.
\tag{LC12}
\]

Because \(\Omega_Y^1(\log D)|_D=A^*\), the quotient sheaves in the pole filtration are

\[
G(kD)/G((k-1)D)
\simeq A^*\otimes\operatorname{End}(A)\otimes N^k.
\tag{LC13}
\]

By (LC11), induction on \(k\) gives \(H^0(Y,G(kD)/G)=0\) for every \(k\geq1\). In the algebraic category

\[
j_*(G|_{Y\setminus D})=G(*D)=\varinjlim_kG(kD).
\tag{LC14}
\]

Taking the filtered limit on the quasi-compact separated scheme \(Y\) therefore gives

\[
H^0\bigl(Y,G(*D)/G\bigr)=0.
\tag{LC15}
\]

The exact sequence \(0\to G\to G(*D)\to G(*D)/G\to0\), followed by the degree-one Leray injection for \(j\), shows that

\[
H^1(Y,G)\longrightarrow H^1(Y\setminus D,G|_{Y\setminus D})
\quad\text{is injective.}
\tag{LC16}
\]

The obstruction to a logarithmic connection on \(F\) lies in \(H^1(Y,G)\). A connection on \(T_{Y\setminus D}=F|_{Y\setminus D}\) kills its restriction, so (LC16) kills the obstruction itself. Moreover (LC15) gives \(H^0(Y,G)\simeq H^0(Y\setminus D,G|_{Y\setminus D})\). The difference between the given connection and any logarithmic extension therefore extends uniquely. We conclude:

\[
\boxed{\text{Each connection on }T_{Y\setminus D}
\text{ extends uniquely to a logarithmic connection on }F.}
\tag{LC17}
\]

This is an algebraic pole argument. It does not treat an arbitrary holomorphic connection on an arbitrary punctured analytic neighborhood as a meromorphic one. The algebraic connection furnished by the local MCM construction is sufficient for the stated application.

## Restricted Atiyah class

A logarithmic connection on \(F\) restricts to an \(A^*\)-valued connection on \(A\). To see this directly, if \(t\) is a local equation of \(D\), then \(dt=t\,d\log t\); the logarithmic connection thus preserves \(tF\), and the induced Leibniz rule on \(D\) uses the inclusion \(\Omega_D^1\hookrightarrow A^*\).

The dual of (LC5) is

\[
0\longrightarrow\Omega_D^1
\longrightarrow A^*
\longrightarrow\mathcal O_D
\longrightarrow0.
\tag{LC18}
\]

Its extension class is \(\pm c_1(N)\). Hence the normalized Atiyah class of \(A\) lies in the kernel of

\[
H^1(D,\Omega_D^1\otimes\operatorname{End}A)
\longrightarrow H^1(D,A^*\otimes\operatorname{End}A).
\tag{LC19}
\]

The connecting map for (LC18) gives a global endomorphism \(B\) such that

\[
a(A)=c_1(N)\otimes B.
\tag{LC20}
\]

The sign is absorbed into \(B\). The Atiyah-class and Chern-character identities used here are those of [Atiyah, *Complex analytic connections in fibre bundles*, §2 and §5](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf), as in the cone calculation.

Since \(D\) is connected and projective, the characteristic polynomial of \(B\) is constant. The generalized eigenspaces give vector subbundles \(A_\lambda\), with ranks \(r_\lambda\) summing to three. Applying the trace of (LC20) to each direct summand gives

\[
c_1(A_\lambda)=r_\lambda\lambda c_1(N),
\qquad
\lambda=
-\frac{c_1(A_\lambda)\cdot H}{r_\lambda d}
\in\mathbf Q_{<0}.
\tag{LC21}
\]

The numerator is positive because \(A_\lambda\) is a nonzero quotient of \(A\), whose smallest slope is positive. Also \(c_1(A)=-c_1(N)\), so

\[
\operatorname{tr}B=-1,
\qquad
\frac13\leq b_2:=\operatorname{tr}(B^2)<1.
\tag{LC22}
\]

Here the lower bound is weighted Cauchy–Schwarz. For the upper bound, list the three eigenvalues with multiplicity: their negatives are strictly positive and sum to one, so their squares sum to strictly less than one. Nilpotent parts contribute to neither trace.

Finally (LC5) and the second Chern-character identity give

\[
K_D^2-2c_2(D)=b_2K_D^2.
\tag{LC23}
\]

For a rational surface, \(K_D^2+c_2(D)=12\). Combining this with (LC23) yields

\[
24=(3-b_2)K_D^2,
\qquad
K_D^2\geq9.
\tag{LC24}
\]

Since every smooth projective rational surface has \(K_D^2\leq9\), with equality only for \(\mathbf P^2\), this proves (LC2). The upper bound \(b_2<1\) is what permits the conclusion without assuming \(K_D^2>0\) in advance.

## Quotient germ

Suppose now that the reduced fiber of a crepant resolution is the smooth divisor \(D\). Canonical singularities are klt, and [Hacon–McKernan, *Shokurov's rational connectedness conjecture*, Corollary 1.6](https://arxiv.org/pdf/math/0504330) makes the fiber rationally chain connected. A smooth projective rationally chain connected surface is rational. Crepancy gives \(K_Y|_D\simeq\mathcal O_D\), so (LC2) applies and

\[
D\simeq\mathbf P^2,
\qquad N\simeq\mathcal O_{\mathbf P^2}(-3).
\tag{LC25}
\]

For every \(i\geq1\), the Euler sequence and line-bundle cohomology on \(\mathbf P^2\) give

\[
H^1(\mathbf P^2,T_{\mathbf P^2}(3i))=0,
\qquad
H^1(\mathbf P^2,\mathcal O(3i-3))=0.
\tag{LC26}
\]

These are exactly the groups \(H^1(D,T_D\otimes N^{-i})\) and \(H^1(D,N\otimes N^{-i})\) controlling successive changes in the formal neighborhood. The conormal bundle is ample. The formal-neighborhood criterion in [Andreatta–Mella, *Morphisms of projective varieties from the viewpoint of minimal model theory*, Proposition 4.5.2](https://arxiv.org/pdf/math/0205224) therefore identifies

\[
\widehat Y_D
\simeq
\widehat{\operatorname{Tot}(\mathcal O_{\mathbf P^2}(-3))}_{\mathbf P^2}.
\tag{LC27}
\]

Because \(f_*\mathcal O_Y=\mathcal O_X\), formal functions compute the completed local ring from this neighborhood. The fiber ideal and the ideal of its reduced support define cofinal filtrations, so it is legitimate to use the \(D\)-adic completion. Thus

\[
\widehat{\mathcal O}_{X,x}
\simeq
\prod_{m\geq0}H^0(\mathbf P^2,\mathcal O(3m))
\simeq\mathbf C[[u,v,w]]^{\mu_3},
\tag{LC28}
\]

with the usual completed graded multiplication. This proves the completed quotient assertion without any algebraization claim. In the analytic category, the formal principle for exceptional compact subspaces upgrades (LC27) to an equivalence of neighborhoods, and their contractions give the analytic quotient. A precise source for that formal principle is [Hironaka–Rossi, *On the equivalence of imbeddings of exceptional complex spaces*](https://doi.org/10.1007/BF01361027); the corresponding equivalence theorem is also generalized in [Krasnov, *On the equivalence of imbeddings of complex spaces that can be blown down*, Theorem 1](https://www.mathnet.ru/links/129a315ecef1125eb1b65032918c9f71/im2000_eng.pdf).

Consequently the finite quotient branch of the [cotangent-tower result](general-cotangent-tower-stabilization.md) applies in this geometric situation. This argument obtains the quotient directly; it does not assume the missing finite Jacobian detector in order to derive it.

## Small resolution

Suppose the exceptional locus of a nontrivial smooth resolution has codimension at least two. Locally trivialize \(T_Y\) and subtract the trivial connection from the given connection on the complement. The difference is a section of the locally free sheaf \(\Omega_Y^1\otimes\operatorname{End}(T_Y)\). Hartogs extension across codimension two extends this section uniquely. The extended local connections glue, so \(T_Y\) admits a connection on all of \(Y\).

The exceptional fiber of a resolution of a klt germ is rationally chain connected by the same Hacon–McKernan theorem, and a positive-dimensional fiber contains a nonconstant rational curve \(\nu:\mathbf P^1\to Y\). Pulling back the connection gives a connection on \(\nu^*T_Y\). Every bundle on \(\mathbf P^1\) splits as a sum of line bundles. Its Atiyah class vanishes only when each summand has degree zero, hence

\[
\nu^*T_Y\simeq\mathcal O_{\mathbf P^1}^{\oplus3}.
\tag{LC29}
\]

But the derivative of the nonconstant morphism is a nonzero map

\[
\mathcal O_{\mathbf P^1}(2)
=T_{\mathbf P^1}
\longrightarrow\nu^*T_Y,
\tag{LC30}
\]

which (LC29) forbids. This proves the small-resolution obstruction. It also shows that a nontrivial projective small resolution of a klt germ cannot carry a connection on the tangent bundle of its puncture, without needing crepancy in this last argument.

## Remaining geometry

The pole argument is stronger than a cone-specialization argument, but its present input is a single smooth rational divisor. For a boundary with several components, restricting \(T_Y(-\log E)\) introduces logarithmic tangent bundles along intersection curves, and the pole filtration has mixed normal twists. The positivity and coefficient vanishing in (LC7)–(LC11) do not follow from the proof above. If the exceptional divisor is singular, the vector-bundle restriction and eigenbundle calculation also require replacement.

Even an orbifold version of the Chern inequality would need another argument at its endpoint. For example, the weighted projective surface \(\mathbf P(1,1,2)\) has \(K^2=8\) and orbifold \(c_2=5/2\), so it satisfies \(K^2\geq3c_2^{\mathrm{orb}}\). These numbers follow from the weighted Euler sequence: writing \(h=c_1(\mathcal O(1))\), its tangent Chern class is \((1+h)^2(1+2h)\), and \(\int h^2=1/2\). Its anticanonical section cone is \(\mathbf A^3/\mu_4\) for weights \((1,1,2)\), since the section ring is the fourth Veronese of the weighted polynomial ring. That cone has a nonisolated singular locus along the image of the weight-two axis. This is a limitation of the inequality, not a counterexample under the isolated-germ hypotheses.

Thus the surviving general problem is to control these singular or reducible exceptional fibers, or to prove that the all-Schur-MCM hypothesis reduces them to the geometric situations handled here. No such reduction is asserted in this note.

Continuation on 2026-10-27: [the exceptional-boundary theorem](general-crepant-exceptional-boundary.md) settles the isolated single-prime case without assuming its divisor smooth or normal and without a separate connection hypothesis. Reflexive cotangent MCM supplies rigidity and punctured Picard torsion; the actual contraction, deformation comparison and link sequence force P². Thus the remaining nonquotient smooth-projective-crepant geometry under this depth hypothesis requires at least two exceptional primes. The same note records conditional pole and residue constraints at a crossing boundary; it does not prove the required positivity there.
