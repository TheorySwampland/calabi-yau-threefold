# Absolute section condition on an anti-nef point cycle

Date: 2026-10-27. Status: an exact cohomological condition on an actual prepared absolute negative part. Its point-ideal quotient injects into the first cohomology consumed by the subsequent smooth-flop history. In an integral normalization, a nonzero fixed part therefore rules out a history consisting entirely of ordinary flops of positive-part degree minus one. The condition is stronger than mere relative anti-nefness, but its Riemann–Roch consequence has the wrong sign for the desired Chern lower bound. Tensoring the section condition with the ancestral cotangent sheaf requires additional information. The selected weighted compensation inequality remains open. These deductions await independent mathematical review.

## Setting

Use the isolated adjacent target of [prepared compensation](general-contained-charge-compensation.md). Write

\[
f:X\longrightarrow Y^+,
\qquad L=f^*B=P+M,
\qquad M=N_\sigma(L),
\tag{AC1}
\]

where \(X\) is a smooth projective Calabi–Yau threefold, \(f\) is crepant, \(Y^+\) is \(\mathbb Q\)-factorial with only isolated canonical singularities, and \(B\) is rational, big and effective movable. Prepare over \(Y^+\), so that \(P\) is \(f\)-nef and \(-M\) is \(f\)-nef. The coefficients of \(M\) are rational in the finite big-divisor chamber under consideration.

Take a common positive multiple at the outset so that \(B\), \(P\) and \(M\) are Cartier, and retain the same letters for these scaled divisors. In particular \(M\) is an effective integral exceptional divisor. Every statement about degree one or degree two below refers to this explicit integral normalization. It is not a bound uniform over rational approximants with unbounded denominators.

Choose a finite \(P\)-directed history of smooth flops

\[
X=X_0\dashrightarrow X_1\dashrightarrow\cdots
\dashrightarrow X_r,
\qquad P_r\text{ nef and big}.
\tag{AC2}
\]

These are the actual positive-part flops after preparation, not the relative comparison which selected the canonical first wall. Keep the positive local terms of the smooth-flop formula in the convention of [the escape-moment calculation](general-escape-moment-budget.md#the-actual-moment-ledger). Write their multiplicities and directed degrees as

\[
n_\nu\in\mathbb Z_{>0},
\qquad \delta_\nu=-P_{j(\nu)}\gamma_\nu\in\mathbb Z_{>0},
\]

\[
\mathsf S=\sum_\nu n_\nu\delta_\nu,
\qquad
\mathsf V=\sum_\nu n_\nu\delta_\nu^3.
\tag{AC3}
\]

For an ordinary flop there is one term, with \(n_\nu=1\) and \(\gamma_\nu\) its actual flopping curve. For a nonordinary flop, the effective local curve classes in this formula can include nontrivial multiples. A claim about all terms in (AC3) is consequently stronger than a claim about only the degree of a reduced exceptional component.

## The actual point-ideal quotient

For every integer \(k\ge1\), put

\[
I_k=f_*\mathcal O_X(-kM)\subseteq\mathcal O_{Y^+},
\qquad
\lambda(k)=\operatorname{length}(\mathcal O_{Y^+}/I_k).
\tag{AC4}
\]

The quotient has finite support. Relative Kawamata–Viehweg vanishing applies to \(-kM\): it is \(f\)-nef, it is \(f\)-big because \(f\) is birational, and \(K_X\sim0\). Thus

\[
R^{i>0}f_*\mathcal O_X(-kM)=0.
\tag{AC5}
\]

This is the general relative vanishing statement, for example [Fujino–Moriyama, *On a vanishing theorem for surfaces*, Theorem 2.4 and Definition 2.3](https://www.math.kyoto-u.ac.jp/~fujino/VanishingForSurfaces.pdf#page=3). The cited theorem is stated for smooth complex analytic spaces of arbitrary dimension; it is not their separate surface theorem. No ampleness of \(-M\), reducedness of \(M\), or smoothness of its components is required here.

Rationality of \(Y^+\) gives \(Rf_*\mathcal O_X=\mathcal O_{Y^+}\). Pushing forward the exact sequence of \(kM\) therefore yields

\[
f_*\mathcal O_{kM}=\mathcal O_{Y^+}/I_k,
\qquad
R^{i>0}f_*\mathcal O_{kM}=0.
\tag{AC6}
\]

In particular its higher cohomology vanishes. Riemann–Roch on the smooth threefold gives the exact polynomial

\[
\boxed{
\lambda(k)=\chi(\mathcal O_{kM})
=\frac{k^3}{6}M^3+\frac{k}{12}c_2(X)M.
}
\tag{AC7}
\]

Unlike a general module colength polynomial, this formula has no unspecified higher-image term: (AC5) removes it for the structure sheaf. If \(M\ne0\), then \(\lambda(k)>0\) for every \(k\ge1\).

Absolute fixedness gives a further statement which is absent for an arbitrary anti-nef point cycle. Every section of \(kL\) vanishes along \(kM\). Indeed its order at each exceptional prime is at least \(k\sigma_{E_i}(L)\); the integral normalization makes this exactly the coefficient required by \(kM\). Multiplication by the canonical section of \(kM\) therefore identifies

\[
H^0(X,kP)\xrightarrow{\ \simeq\ }H^0(X,kL).
\tag{AC8}
\]

Twisting the sequence of \(kM\) by \(kL\), and using (AC6), now gives the natural short exact sequence

\[
\boxed{
0\longrightarrow
H^0\!\left(Y^+,(\mathcal O_{Y^+}/I_k)\otimes\mathcal O_{Y^+}(kB)\right)
\longrightarrow H^1(X,kP)
\longrightarrow H^1(Y^+,kB)
\longrightarrow0.
}
\tag{AC9}
\]

The left vector space has dimension \(\lambda(k)\). Its identification with \(H^0(\mathcal O_{Y^+}/I_k)\) requires local trivializations of \(kB\), whereas its injection and its dimension do not. Thus the absolute section condition allocates actual point conditions to global first cohomology. It is more than a supported-square inequality or a realization of \(M\) by a primary ideal.

## The cohomology consumed by the history

Consider one step with common small contraction

\[
X_j\xrightarrow{g_j}Z_j\xleftarrow{g_j^+}X_{j+1}.
\tag{AC10}
\]

For corresponding multiples of \(P_j\), the two degree-zero pushforwards agree, since they are the same rank-one reflexive sheaf on the normal \(Z_j\). The new divisor is relatively ample, so relative vanishing makes all of its higher direct images zero. The old contraction has fibers of dimension at most one, and its first higher image is supported at finitely many points. Leray therefore gives

\[
\begin{aligned}
0&\longrightarrow H^1(X_{j+1},kP_{j+1})
\longrightarrow H^1(X_j,kP_j)\\
&\longrightarrow H^0\!\left(Z_j,R^1(g_j)_*\mathcal O_{X_j}(kP_j)\right)
\longrightarrow H^2(X_{j+1},kP_{j+1})\\
&\longrightarrow H^2(X_j,kP_j)\longrightarrow0.
\end{aligned}
\tag{AC11}
\]

Absolute Kawamata–Viehweg vanishing at the nef and big endpoint gives \(H^{i>0}(X_r,kP_r)=0\) for every \(k\ge1\). Backward induction in (AC11) proves

\[
H^2(X_j,kP_j)=0
\qquad\text{for every }j,k.
\tag{AC12}
\]

Consequently the first cohomology groups form a filtration whose successive quotients are precisely the finite first-image spaces in (AC11). Riemann–Roch and the smooth-flop cubic and Chern transformations, with the positive local terms in (AC3), give

\[
\begin{aligned}
\ell\!\left(R^1(g_j)_*\mathcal O_{X_j}(kP_j)\right)
&=\chi(X_{j+1},kP_{j+1})-\chi(X_j,kP_j)\\
&=\sum_{\nu:j(\nu)=j}n_\nu
\frac{(k\delta_\nu)^3-k\delta_\nu}{6}.
\end{aligned}
\tag{AC13}
\]

Thus the complete actual history has

\[
\boxed{
h^1(X,kP)
=\sum_\nu n_\nu\binom{k\delta_\nu+1}{3}
=\frac{k^3}{6}\mathsf V-\frac{k}{6}\mathsf S.
}
\tag{AC14}
\]

Intersecting the filtration from (AC11) with the subspace in (AC9) assigns a filtration to the point-condition space itself. Its successive quotients inject into these actual first-image spaces. No assertion that a point condition is supported at the same point of a common contraction base is made: the injection in (AC9) is global.

Combining (AC7), (AC9) and (AC14) proves the point-colength restriction

\[
\boxed{
\frac{k^3}{6}M^3+\frac{k}{12}c_2(X)M
\le\sum_\nu n_\nu\binom{k\delta_\nu+1}{3}
\qquad(k\ge1).
}
\tag{AC15}
\]

In particular, if \(M\ne0\), at least one local term has \(\delta_\nu\ge2\): otherwise the right side at \(k=1\) is zero. For an entirely ordinary history, at least one old flopping curve must therefore have \(P_jC_j\le-2\). A proposed integral history consisting only of degree-minus-one ordinary flops cannot carry a nonzero absolute point fixed part, even if its aggregate intersection moments satisfy the older conditions.

This is not a denominator-free strict rank-ten charge. If the original rational class was multiplied by \(q\), the conclusion only gives an original local degree of at least \(2/q\). Nor does nonzero line-bundle cohomology force a nonzero ancestral-sheaf charge at that same step.

## The residual first cohomology has the adverse sign

The quotient in (AC9) has the exact dimension

\[
\boxed{
h^1(Y^+,kB)
=\frac{k^3}{6}(\mathsf V-M^3)
-\frac{k}{12}\bigl(2\mathsf S+c_2(X)M\bigr).
}
\tag{AC16}
\]

In addition \(H^2(Y^+,kB)=0\), by (AC6) and (AC12). The previously established [strict cubic escape theorem](general-escape-moment-budget.md#an-exact-cubic-escape-identity) gives \(\mathsf V>M^3\) for nonzero actual \(M\). It is not necessary to prove that theorem again from (AC16).

Nonnegativity of (AC16) gives, at \(k=1\),

\[
2\mathsf S+c_2(X)M
\le2(\mathsf V-M^3).
\tag{AC17}
\]

This is an upper bound on the raw initial-plus-transport term, whereas compensation needs a lower bound after including the endpoint. Larger \(k\) gives no stronger upper bound once the strict cubic gap is known. In particular a negative value of \(2\mathsf S+c_2(X)M\) is compatible with every inequality (AC15): it increases the residual first cohomology in (AC16).

Equivalently, because the target singularities are isolated,

\[
\boxed{
\widehat c_2(Y^+)B
=c_2(X_r)P_r
+2k^2\bigl(\operatorname{vol}(B)-B^3\bigr)
-\frac{12}{k}h^1(Y^+,kB),
}
\tag{AC18}
\]

with \(\operatorname{vol}(B)-B^3=\mathsf V-M^3\). This equality displays why ordinary Riemann–Roch positivity is insufficient: the remaining first cohomology is subtracted. Its nonnegativity supplies no lower bound for the target Chern pairing.

## Why the ancestral charge needs another input

For the actual ancestral reflexive sheaf \(\mathcal W\), put

\[
\operatorname{rk}\mathcal W=10,
\qquad c_1(\mathcal W)=0,
\qquad J=-\operatorname{ch}_2(\mathcal W).
\tag{AC19}
\]

The rank-corrected Riemann–Roch identity on the thickening is

\[
\boxed{
\chi\!\left(kM,\mathcal W|_{kM}\right)
-10\chi(\mathcal O_{kM})
=-kJM.
}
\tag{AC20}
\]

It remains valid if \(\mathcal W\) has isolated nonfree points: multiplication by the equation of \(kM\) is injective on the torsion-free sheaf, and its degree-three character disappears after multiplication by \(1-e^{-kM}\). This is the linear-coefficient phenomenon also retained in [the local-depth calculation](general-local-depth-chern-charge.md#exceptional-colength-polynomial).

Equation (AC20) cannot be inserted into (AC9) by tensoring. Absolute fixedness of a line bundle does not assert

\[
H^0(X,\mathcal W\otimes kP)
=H^0(X,\mathcal W\otimes kL),
\tag{AC21}
\]

and relative vanishing for a line bundle does not give the corresponding higher-image vanishing for \(\mathcal W\).

There is a direct illustration on the same actual \(X\), without changing \(L,P,M\). After a further divisible scaling, the movable linear system \(|P|\) has a section not vanishing identically on a chosen positive-coefficient component of \(M\). The determinant-trivial bundle

\[
\mathcal V=\mathcal O_X(M)\oplus\mathcal O_X(-M)
\tag{AC22}
\]

has a summand \(\mathcal O_X(P)\) in \(\mathcal V\otimes\mathcal O_X(L)\). Such a section of \(P\) does not lie in the image of multiplication by \(M\) from \(\mathcal V\otimes\mathcal O_X(P)\). Hence the analogue of (AC21) already fails for this actual determinant-trivial bundle. It also has \(-\operatorname{ch}_2(\mathcal V)M=-M^3<0\). This bundle is not claimed to be the ancestral cotangent sheaf; it shows that the absolute scalar-section condition and trivial determinant alone do not justify the tensor step.

The outstanding selected-target inequality is still

\[
JM+C_{\mathrm{abs}}+H\ge0,
\qquad C_{\mathrm{abs}},H\ge0.
\tag{AC23}
\]

The new restriction (AC15) controls ordinary line-bundle first images in that same absolute history. It does not identify them with its rank-ten cotangent charges. A successful extension must control the actual maps and higher images after inserting \(\mathcal W\), or use additional geometry of the selected scalar first wall. Relative anti-nefness, structure-sheaf thickening lengths, and positivity of their residual cohomology do not supply that missing comparison. No positivity theorem or counterexample for the remaining non-LCI adjacent target is asserted here.
