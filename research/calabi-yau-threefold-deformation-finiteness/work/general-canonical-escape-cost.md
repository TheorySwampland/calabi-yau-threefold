# Asymptotic cotangent transport from a quotient target

Date: 2026-10-27. Status: a derived orbifold Chern comparison for the whole movable cone of an initial quotient Calabi–Yau threefold admitting a smooth strict projective crepant resolution. The proof uses a sequence of universal-cluster transforms, whose initial exceptional contribution grows more slowly than their ambient Chern coefficient, and an exact nonnegative Riemann–Roch charge on a Du Val surface resolution. It includes arbitrary initial quotient groups, singular curves and enhancement points; intermediate smooth flop centers and isolated singularities of the final canonical target are unrestricted. These deductions await independent mathematical review. No equality-to-nef conclusion, extension to arbitrary nonquotient starting singularities, or deformation-finiteness theorem is asserted.

## Result

Let \(Y\) be a projective threefold with only quotient singularities, \(K_Y\sim0\), and a smooth strict projective Calabi–Yau crepant resolution. Choose its global canonical-stack Hilbert resolution \(f:X_H\to Y\), constructed below. Let \(D\) be a rational Cartier divisor with a movable effective multiple, and write

\[
L=f^*D=P_0+N_0,
\qquad N_0=N_\sigma(L).
\tag{AC1}
\]

Use the finite directed smooth-flop history of \(P_0\) beginning on \(X_H\). Its common endpoint can be chosen as

\[
X_H\dashrightarrow X_r\overset{g}{\longrightarrow}T,
\qquad P_r=g^*\beta,
\tag{AC2}
\]

where \(T\) is projective, \(\mathbb Q\)-factorial and canonical, \(K_T\sim0\), and \(\beta\) is rational and nef. The map \(g\) can contract the transforms of **all** original \(f\)-exceptional prime divisors, including those absent from \(N_0\). The induced map \(Y\dashrightarrow T\) is small, and \(\beta\) is the transform of \(D\).

For this history and endpoint, the comparison proved here is

\[
\boxed{\widehat c_2(Y)D\ge\widehat c_2(T)\beta\ge0.}
\tag{AC3}
\]

The hats denote the ordinary orbifold Chern functional, defined using the canonical quotient structure in codimension two. They do not denote a stringy Chern class or the second Chern class of a smooth resolution. In particular the intrinsic statement

\[
\boxed{\widehat c_2(Y)\ge0\quad\text{on }\overline{\operatorname{Mov}}(Y)}
\tag{AC4}
\]

does not depend on a choice of smooth resolution.

For the intrinsic resolution functional \(c_Y(D)=c_2(X)f_X^*D\), where \(f_X:X\to Y\) is any smooth crepant resolution, the existing singular-curve comparison gives

\[
c_Y(D)=\widehat c_2(Y)D+
\sum_{C\subset\operatorname{Sing}Y}
\delta_C\,DC,
\qquad
\delta_C=r_C+1-\frac1{|G_C|}.
\tag{AC5}
\]

Here \(r_C\) is the number of geometric vertices of the generic transverse ADE configuration. Consequently

\[
\boxed{
c_Y(D)\ge\widehat c_2(T)\beta+
\sum_C\delta_C\,DC
\ge\sum_C\delta_C\,DC.
}
\tag{AC6}
\]

Thus \(c_Y\) is nonnegative on the movable cone intersected with the annihilator of the initial singular curves. In particular it is nonnegative on the entire movable cone when the initial singularities are isolated. Any additional retained curve equations remain constraints on the original \(D\). The stronger comparison with a particular endpoint in (AC3) is established for a history beginning on \(X_H\); resolution-independence of the initial functional alone does not establish it for an arbitrarily prescribed other history.

## Keeping the full original exceptional divisor

Let \(E\) be the full reduced exceptional divisor of \(f\). The support of \(N_0\) is contained in \(E\), because \(D\) has no fixed prime divisor downstairs. For every effective \(f\)-exceptional rational divisor \(F\), birational \(\sigma\)-additivity says

\[
\boxed{
N_\sigma(f^*D+F)=N_\sigma(f^*D)+F,
\qquad
P_\sigma(f^*D+F)=P_0.
}
\tag{AC7}
\]

This is [Liu–Meng–Xie, *Minimal model program for algebraically integrable foliations on klt varieties*, Lemma 2.24(1)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/1CE63FBEDBEA12E752080C415107AB9A/S0010437X25102807a.pdf/minimal-model-program-for-algebraically-integrable-foliations-on-klt-varieties.pdf#page=15), applied with a point as the relative base. For a big downstairs divisor the identity follows from the equality of section spaces after adding an effective exceptional divisor; the stated lemma includes the pseudoeffective boundary case.

Take \(F=E\). Along the existing finite directed history, the positive part stays \(P_j\), while the negative part of the transform of \(L+E\) is \(N_j+E_j\). At the nef model, apply the [common-endpoint theorem](general-shared-exceptional-selection.md#result) to the exact decomposition \(P_r+(N_r+E_r)\). Its appended \(P\)-trivial flops and smooth crepant contraction then contract precisely all the original exceptional divisorial valuations. The nef class \(P_r\) is unchanged.

This is only an auxiliary endpoint construction. The divisor evaluated in (AC3) remains \(D\), and its original pullback remains \(L=P_0+N_0\); the extra divisor \(E\) is not added to that evaluation. The construction removes a support mismatch that would arise if a sheaf were modified along all original exceptional primes but the endpoint contracted only \(\operatorname{Supp}N_0\).

Both \(Y\) and \(T\) are obtained from smooth crepant models by contracting the same exceptional prime valuations. Hence their induced birational map is an isomorphism in codimension one. Pushing the transform of \(L=P_0+N_0\) to \(T\) gives \(\beta\), because \(g_*N_r=0\).

## The universal-cluster bundle

Let \(\mathcal Y\to Y\) be the canonical smooth Deligne–Mumford stack. The chosen resolution is the normalization of the distinguished Hilbert component,

\[
X_H=(\operatorname{Hilb}'\mathcal Y)^{\mathrm n}
\overset{f}{\longrightarrow}Y.
\tag{AC8}
\]

[Chen–Tseng, *A note on derived McKay correspondence*, Theorem 1.1, Lemma 2.2 and Proposition 2.3](https://arxiv.org/pdf/math/0609737) supply the projective global construction, its quotient-chart interpretation, and the compatibility of its universal family with étale base change. Their fiber-product dimension hypothesis is automatic in dimension three: a birational threefold map has fibers of dimension at most one over curves, and two-dimensional fibers only over points, so the fiber product has dimension at most four. Thus \(X_H\) is smooth and crepant. It is a strict Calabi–Yau whenever the given resolution is, by rational singularities and crepancy.

Write the universal family and its projections as

\[
\mathcal Z\subset X_H\times_Y\mathcal Y,
\qquad p:\mathcal Z\to X_H,
\qquad q:\mathcal Z\to\mathcal Y.
\tag{AC9}
\]

For a vector bundle \(\mathcal V\) on \(\mathcal Y\), define

\[
\Phi(\mathcal V)=p_*q^*\mathcal V.
\tag{AC10}
\]

This is a vector bundle of rank \(\operatorname{rk}\mathcal V\), and there are no higher direct images under \(p\). These claims are local on the coarse space. On a quotient chart \([U/G]\), the family is the quotient of a finite flat family of \(G\)-clusters. Before taking invariants, its pushforward is locally free of rank \(|G|\operatorname{rk}\mathcal V\). Taking invariants is an exact projector in characteristic zero. Its rank is locally constant and equals \(\operatorname{rk}\mathcal V\) on the free-orbit locus, hence everywhere on the distinguished component. The morphism \(p\) itself is a tame morphism with zero-dimensional stack fibers; it is not being asserted to be a representable finite morphism.

Set

\[
\mathcal V_m=\operatorname{Sym}^m\Omega_{\mathcal Y}^1,
\qquad
\mathcal B_m=\Phi(\mathcal V_m),
\qquad
r_m=\binom{m+2}{2},
\qquad
a_m=\binom{m+3}{4}.
\tag{AC11}
\]

Because \(K_{\mathcal Y}\sim0\), the splitting principle gives

\[
c_1(\mathcal V_m)=0,
\qquad
\operatorname{ch}_2(\mathcal V_m)
=-a_m\widehat c_2(Y).
\tag{AC12}
\]

In particular \(a_m\) grows as \(m^4/24\), while \(r_m\) grows as \(m^2/2\). Away from \(E\), the universal family is the graph of the identity, so

\[
\mathcal B_m|_{X_H\setminus E}
\simeq\operatorname{Sym}^m\Omega_{X_H}^1|_{X_H\setminus E}.
\tag{AC13}
\]

Here and below any small exceptional locus outside the divisorial exceptional set is removed first; the displayed identification then extends across it by reflexivity. The determinant of \(\mathcal B_m\) is therefore supported on \(E\). The operation in (AC11) applies the universal transform **after** taking the symmetric power on the stack. It is not \(\operatorname{Sym}^m\Phi(\Omega_{\mathcal Y}^1)\); the transform is not a tensor functor.

## An exceptional support growth estimate

The required estimate is

\[
\boxed{
\operatorname{ch}_2(\mathcal B_m)E_i=O(m^3)
\quad\text{for every exceptional prime }E_i.
}
\tag{AC14}
\]

If \(f(E_i)\) is a point, the bound improves to \(O(m^2)\). The constants refer to the fixed geometry and are independent of \(m\). No bound on valence, incidence, quotient-group order or normalization genus is needed.

Here is a support argument which includes enhancement points and global gluing. For any Cartier divisor \(A\) on the smooth threefold, put

\[
\alpha_A=\frac{[\mathcal O_X(A)]-[\mathcal O_X(-A)]}{2}
\in K_0(X)_{\mathbb Q}.
\tag{AC15}
\]

For an effective divisor \(A\), the two divisor sequences give

\[
\alpha_A=\frac{[\mathcal O_A(A)]+[\mathcal O_A]}2,
\qquad
\operatorname{ch}(\alpha_A)=A+\frac16A^3.
\tag{AC16}
\]

Thus \(\alpha_{E_i}\) has support on \(E_i\), including when that prime is singular. On the smooth product \(X_H\times\mathcal Y\), the coherent kernel \(\mathcal O_{\mathcal Z}\) is perfect. Using the product projections in the following derived expression, define the fixed perfect complex

\[
\mathcal W_i=
Rq_*\bigl(\mathcal O_{\mathcal Z}
\otimes^{\mathbf L}p^*\alpha_{E_i}\bigr)
\quad\text{on }\mathcal Y.
\tag{AC17}
\]

Its support has coarse image in \(f(E_i)\), of dimension at most one. Projection formula and equality of Euler characteristics under derived pushforward give

\[
\chi_X(\mathcal B_m\otimes\alpha_{E_i})
=\chi_{\mathcal Y}(\mathcal V_m\otimes^{\mathbf L}\mathcal W_i).
\tag{AC18}
\]

Apply orbifold Riemann–Roch, as stated in [Lim–Rota, *Riemann–Roch coefficients for Kleinian orbisurfaces*, Theorem 2.4 and equation (4)](https://arxiv.org/pdf/2103.10767#page=3), to the proper smooth stack \(\mathcal Y\). On each smooth inertia component, the derived restriction of \(\mathcal W_i\), and each of its eigenpieces, still has support of dimension at most one. Its Chern character therefore vanishes below that support codimension. Only the degree-zero and degree-one weighted Chern characters of \(\mathcal V_m\) can contribute to the Euler characteristic. For a point image, only degree zero can contribute.

The bounds for these weighted characters are elementary. With Chern roots \(x_1,x_2,x_3\) and stabilizer eigenvalues \(\zeta_1,\zeta_2,\zeta_3\), the relevant expression is

\[
\sum_{b_1+b_2+b_3=m}
\zeta_1^{b_1}\zeta_2^{b_2}\zeta_3^{b_3}
\exp(b_1x_1+b_2x_2+b_3x_3).
\tag{AC19}
\]

There are \(r_m\) summands. Each degree-zero coefficient has absolute value at most one, and each degree-one coefficient has absolute value at most \(m\). Thus the degree-zero weighted character is \(O(m^2)\), and every coefficient of its degree-one part is \(O(m^3)\). The finitely many fixed kernels, Todd factors and inertia components do not depend on \(m\). Equation (AC18) is consequently \(O(m^3)\), or \(O(m^2)\) for a point image.

Ordinary Riemann–Roch on the smooth Calabi–Yau threefold gives the exact identity

\[
\chi_X(\mathcal B_m\otimes\alpha_{E_i})
=\operatorname{ch}_2(\mathcal B_m)E_i
+r_m\left(\frac16E_i^3+\frac1{12}c_2(X)E_i\right).
\tag{AC20}
\]

There is no first-Chern term because \(\operatorname{ch}_2(\alpha_{E_i})=0\) and \(c_1(X)=0\). Equations (AC18)–(AC20) prove (AC14). In particular

\[
\boxed{-\operatorname{ch}_2(\mathcal B_m)N_0=O(m^3)=o(a_m).}
\tag{AC21}
\]

When all contributing initial fibers are over isolated quotient points, the same statement has \(O(m^2)\). In that case one can also see the estimate directly: the local representation \(\operatorname{Sym}^m\mathbb C^3\) decomposes into a fixed finite set of irreducibles with total dimension \(r_m\), and the universal transform is a direct sum of their fixed tautological bundles. Additivity of \(\operatorname{ch}_2\), rather than a quadratic expression involving \(c_1^2\), is essential.

## The leading orbifold Chern coefficient

The universal transform also retains the correct initial orbifold functional on an arbitrary downstairs divisor; no singular-curve-annihilator condition is needed here:

\[
\boxed{
-\operatorname{ch}_2(\mathcal B_m)f^*D
=a_m\widehat c_2(Y)D+O(m^2).
}
\tag{AC22}
\]

It suffices to prove this for Cartier \(D\), since a rational divisor can be scaled. Let

\[
\mathcal K=Rq_*\mathcal O_{\mathcal Z}
\quad\text{on }\mathcal Y.
\tag{AC23}
\]

It is a fixed perfect complex and equals \(\mathcal O_{\mathcal Y}\) over the smooth locus of \(Y\). Thus \([\mathcal K]-[\mathcal O_{\mathcal Y}]\) has support of dimension at most one, and on the identity inertia component

\[
\operatorname{rk}\mathcal K=1,\qquad c_1(\mathcal K)=0.
\tag{AC24}
\]

Because the universal family lies in the fiber product over \(Y\), the pullbacks of \(f^*D\) and \(D\) to it agree. With the odd insertion \(\alpha_D\) pulled from the coarse space, projection formula gives

\[
\chi_X(\mathcal B_m\otimes\alpha_{f^*D})
=\chi_{\mathcal Y}
\bigl(\mathcal V_m\otimes\alpha_D\otimes^{\mathbf L}\mathcal K\bigr).
\tag{AC25}
\]

On the identity inertia component, the only term of order \(m^4\) is \(\operatorname{ch}_2(\mathcal V_m)D=-a_m\widehat c_2(Y)D\). The rank terms are \(O(m^2)\), \(c_1(\mathcal V_m)=0\), and \(\operatorname{ch}_3(\mathcal V_m)\) cannot contribute because \(\alpha_D\) has rank zero.

Every nonidentity inertia component has dimension at most one, since the canonical stack has no divisorial stabilizer. Also \(D\) comes from the coarse space, so its stabilizers act trivially on the line bundle: the weighted character of \(\alpha_D\) begins in degree one on every inertia component. Consequently only the degree-zero weighted character of \(\mathcal V_m\), which is \(O(m^2)\), can occur in those contributions. The right side of (AC25) is therefore

\[
-a_m\widehat c_2(Y)D+O(m^2).
\]

Applying the same ordinary Riemann–Roch identity as in (AC20) to its left side proves (AC22). This calculation does not assume \(\mathcal K=\mathcal O_{\mathcal Y}\), and needs only orbifold Riemann–Roch to a point.

## A nonnegative charge on a Du Val surface resolution

The endpoint estimate uses a separate exact lemma. Let \(\pi:\widetilde S\to S\) be the crepant resolution of a projective surface with Du Val singularities. Let \(\mathcal U\) be a rank-\(r\) vector bundle on \(\widetilde S\), and let \(\mathcal V\) be the orbifold bundle corresponding to \((\pi_*\mathcal U)^{**}\) on \(S\). Suppose that \(c_1(\mathcal V)=0\) numerically and \(c_1(\mathcal U)\) is exceptional. Then

\[
\boxed{
-\operatorname{ch}_2(\mathcal U)
+\widehat{\operatorname{ch}}_2(\mathcal V)\ge0.
}
\tag{AC26}
\]

All degree-two expressions in this subsection mean their degrees on the proper surfaces. Write

\[
w=\ell\bigl((\pi_*\mathcal U)^{**}/\pi_*\mathcal U\bigr),
\qquad h=\ell(R^1\pi_*\mathcal U).
\tag{AC27}
\]

The sheaves in (AC27) have finite support, and \(w,h\ge0\). Leray gives
\(\chi(S,(\pi_*\mathcal U)^{**})-\chi(\widetilde S,\mathcal U)=w+h\).
Rational singularities give \(\chi(\mathcal O_{\widetilde S})=\chi(\mathcal O_S)\). Moreover \(K_{\widetilde S}=\pi^*K_S\), so the exceptional determinant has \(c_1(\mathcal U)K_{\widetilde S}=0\).

For a Du Val point with group \(G\subset\mathrm{SL}_2\), the orbifold Riemann–Roch correction of a fiber representation \(V\) is

\[
\delta_G(V)=\frac1{|G|}\sum_{g\ne1}
\frac{\operatorname{tr}(g|V)}{2-\operatorname{tr}(g|\mathbb C^2)}.
\tag{AC28}
\]

This is [Lim–Rota, equation (7) and Proposition 3.6](https://arxiv.org/pdf/2103.10767#page=6), written as a group sum rather than a sum of conjugacy classes with reciprocal-centralizer weights. After making the finite representation unitary, the denominator is \(|1-\lambda_g|^2>0\). Pairing inverse elements, or taking the real part of the whole sum, shows

\[
\delta_G(V)-r\delta_G(\mathbf1)
=\frac1{|G|}\sum_{g\ne1}
\frac{\operatorname{Re}\operatorname{tr}(g|V)-r}
{|1-\lambda_g|^2}
\le0.
\tag{AC29}
\]

Subtract ordinary and orbifold Riemann–Roch, using the vanishing of the determinant–canonical terms. The exact charge is

\[
\boxed{
-\operatorname{ch}_2(\mathcal U)
+\widehat{\operatorname{ch}}_2(\mathcal V)
=w+h+
\sum_{p\in\operatorname{Sing}S}
\bigl(r\delta_{G_p}(\mathbf1)-\delta_{G_p}(V_p)\bigr)
\ge0.
}
\tag{AC30}
\]

This proves (AC26) without a classification of individual representations or ADE diagrams. The surface resolution is ordinary and crepant. No comparison across a nonrepresentable graph map or exceptional root construction is used.

## Applying the charge at the canonical endpoint

Transport each \(\mathcal B_m\) through the smooth flop history by its corresponding reflexive extension, denoted \(\mathcal B_{m,j}\). The transforms need not remain locally free. They remain reflexive, and their nonfree loci on the smooth threefolds are finite. By (AC13), reflexive uniqueness on the complement of the exceptional divisors gives

\[
\mathcal B_{m,r}|_{X_r\setminus E_r}
\simeq\operatorname{Sym}^m\Omega_{X_r}^1|_{X_r\setminus E_r}.
\]

Since \(g\) contracts all of \(E_r\), it follows that

\[
\boxed{
(g_*\mathcal B_{m,r})^{**}
\simeq\operatorname{Sym}^{[m]}\Omega_T^{[1]}.
}
\tag{AC31}
\]

The determinant of \(\mathcal B_{m,r}\) is exceptional over \(T\).

First test against an ample rational divisor \(A\) on \(T\). After scaling, choose a general \(S\in|kA|\) avoiding the finitely many exceptional points of the codimension-two quotient structure and the images of the nonfree points of \(\mathcal B_{m,r}\), and meeting the generic singular curves transversely. The surface \(S\) has only Du Val singularities, \(\widetilde S=g^{-1}S\) is smooth, and \(\widetilde S\to S\) is a crepant surface resolution. The restricted sheaf is a vector bundle. Its reflexive pushforward is the orbifold restriction of (AC31), by agreement away from the finite exceptional points.

The rank-three orbifold cotangent sheaf of \(T\) has zero first Chern class. Equations (AC12) and (AC26) therefore give, after division by \(k\),

\[
-\operatorname{ch}_2(\mathcal B_{m,r})g^*A
\ge a_m\widehat c_2(T)A.
\tag{AC32}
\]

The surface can be chosen separately for each \(m\); no common avoidance statement for infinitely many nonfree loci is needed. Letting ample rational classes approach the nef \(\beta\) and using continuity gives

\[
\boxed{
R_m:=-\operatorname{ch}_2(\mathcal B_{m,r})P_r
-a_m\widehat c_2(T)\beta\ge0.
}
\tag{AC33}
\]

Only the generic codimension-two singularities of \(T\) enter this argument. Its isolated singularities need not be quotient singularities.

## Transport and the limit

Apply the [second-Chern-character part of the general reflexive compensation theorem](general-reflexive-flop-compensation.md#result) to every \(\mathcal B_{m,j}\). Its total directed cost is

\[
Q_m:=\sum_j
\left(
-\operatorname{ch}_2(\mathcal B_{m,j})P_j
+\operatorname{ch}_2(\mathcal B_{m,j+1})P_{j+1}
\right)\ge0.
\tag{AC34}
\]

The appended \(P\)-trivial flops contribute zero. Let the initial bulk error be

\[
\epsilon_m(D)=
-\operatorname{ch}_2(\mathcal B_m)L
-a_m\widehat c_2(Y)D=O(m^2).
\tag{AC35}
\]

Splitting the original \(L=P_0+N_0\) and telescoping gives the exact identity

\[
\boxed{
a_m\bigl(\widehat c_2(Y)D-\widehat c_2(T)\beta\bigr)
=-\operatorname{ch}_2(\mathcal B_m)N_0
+Q_m+R_m-\epsilon_m(D).
}
\tag{AC36}
\]

By (AC21), (AC33)–(AC35), the right side is bounded below by \(-C m^3\) for a constant independent of \(m\). Divide by \(a_m\sim m^4/24\) and let \(m\to\infty\). This proves the first inequality of (AC3). The second is nef orbifold Chern nonnegativity at the canonical Calabi–Yau endpoint, as in the [shared Chern identity](general-shared-exceptional-selection.md#the-exact-shared-chern-identity).

The argument applies to every rational movable effective generator. Linearity and continuity prove (AC4) on the entire closed movable cone. Restricting that established inequality to any original curve-annihilator subspace proves the intrinsic corollary; no effective approximation inside the subspace is assumed.

For a constrained initial class with \(DC=0\) on all initial singular curves, (AC5) and the shared exact identity give in particular

\[
\boxed{
2S+c_2(X_H)N_0+
\sum_{C\subset\operatorname{Sing}T}
\left(r_C+1-\frac1{|G_C|}\right)\beta C\ge0,
}
\tag{AC37}
\]

where \(S\) is the half Chern cost of the smooth directed history beginning on \(X_H\), and the endpoint is the full-original-exceptional endpoint constructed above. This pays the initial defect together with its actual transport and final singular-curve contribution. It does not claim that \(N_0\Theta_A\) is nonnegative for some logarithmic subboundary.

## Orbifold monotonicity at a canonical wall

There is also a wall-level consequence without a complete-intersection presentation. Let

\[
Y\overset{u}{\longrightarrow}Z
\overset{u^+}{\longleftarrow}Y^+
\]

be a projective canonical threefold flop, with the old \(Y\) satisfying the quotient and resolution assumptions of the result. Let \(D,D^+\) be corresponding rational Cartier divisors, with \(-D\) relatively ample on the old side and \(D^+\) relatively ample on the new side. The new \(Y^+\) may have isolated nonquotient canonical singularities. Then

\[
\boxed{\widehat c_2(Y)D-\widehat c_2(Y^+)D^+\ge0.}
\]

Choose an ample divisor \(A\) on the projective common base \(Z\), and \(t\) sufficiently large that \(D^++t(u^+)^*A\) is ample. Its strict transform \(D+t u^*A\) is big and movable. The section rings of these two corresponding divisors agree, since the spaces are normal and the flop is an isomorphism in codimension one. Their common ample model is \(Y^+\).

Run the construction above from the old Hilbert resolution for \(D+t u^*A\). Its nef positive part is big, hence semiample by the basepoint-free theorem, and its morphism is the ample model \(Y^+\). Use this morphism as the base of the full-support endpoint construction. It gives a projective morphism \(\tau:T\to Y^+\), with

\[
\beta=\tau^*\bigl(D^++t(u^+)^*A\bigr).
\]

The morphism \(\tau\) is small. Indeed, every prime it could contract would have discrepancy zero over \(Y^+\), hence over \(Y\), because the original flop is crepant. Every such valuation is already a divisor on the smooth crepant Hilbert resolution: smoothness makes all other exceptional valuations have positive discrepancy. All these original exceptional primes were contracted in the full-support endpoint, so none can remain as a \(\tau\)-exceptional divisor on \(T\).

A small birational morphism of threefolds is an isomorphism away from finitely many points of its target. General divisor sections avoid those points, so orbifold Chern pairings pulled from \(Y^+\) agree on \(T\) and \(Y^+\). Applying (AC3) therefore gives

\[
\widehat c_2(Y)\bigl(D+t u^*A\bigr)
\ge
\widehat c_2(Y^+)\bigl(D^++t(u^+)^*A\bigr).
\]

The two pairings against the common-base class \(A\) are equal: a general representative downstairs avoids the finitely many images of the flopping curves, where the two models are isomorphic. Subtracting them proves the wall inequality. If \(Y^+\) is \(\mathbb Q\)-factorial, the projective small morphism \(\tau\) is in fact an isomorphism, but that stronger assertion is unnecessary.

This is nonnegative orbifold cost for an arbitrary old-quotient canonical wall under the projective hypotheses above. It does not assert strict cost, an intrinsic \(c_Y\) analogue, or a theorem with an arbitrary nonquotient old source.

## Equality and scope

If \(\widehat c_2(Y)D=0\), then (AC3) forces \(\widehat c_2(T)\beta=0\). The exact identity gives

\[
Q_m+R_m=O(m^3),
\tag{AC38}
\]

improving to \(O(m^2)\) when the initial exceptional support is point-centered. Every summand in \(Q_m\) and \(R_m\) is nonnegative, but these growth bounds do not force the individual summands to vanish. A strict lower growth estimate at a nontrivial escape, or a separate descent argument, is needed for equality-to-nef. It is not valid to infer such a conclusion merely by taking the limit in (AC36).

The main proof uses the locally free universal-cluster transform on \(X_H\). One cannot reflexively move it to an arbitrary other crepant resolution and assume that its exceptional pairing still satisfies (AC14). Thus the particular endpoint comparison is tied to the specified initial resolution, while the resulting whole-cone orbifold positivity is intrinsic.

For an initial target with only isolated quotient singularities, there is also an elementary version for any smooth crepant resolution: use
\[
\mathcal F_m=f^{[*]}\bigl(\operatorname{Sym}^{[m]}\Omega_Y^{[1]}\bigr)
\]
instead of \(\mathcal B_m\). Near each point fiber it decomposes into a fixed finite set of reflexive pullbacks of quotient modules, with total multiplicity \(O(r_m)\). Its initial exceptional second-character pairing is therefore \(O(m^2)\). Since every exceptional cycle maps to a point, its pullback-divisor pairing is exactly \(a_m c_Y(D)=a_m\widehat c_2(Y)D\). The same full-support endpoint and surface charge prove the comparison for that resolution's history. The symmetric power here is taken downstairs before reflexive pullback; exchanging those operations would lose the bounded local representation argument.

The quotient hypothesis is imposed at the **initial** target. The proof does not provide a subquartic exceptional estimate at an arbitrary isolated nonquotient canonical singularity. The endpoint is more general because a general surface avoids its isolated bad points.

The entire argument is projective: the odd Euler pairings and surface Riemann–Roch charges are taken on proper spaces. The [relative toric obstruction](general-relative-initial-defect-obstruction.md) remains a valid obstruction to a separate logarithmic initial-sign claim. No global Chern degree is assigned to its nonproper ambient threefold. Likewise, the known unfavorable intrinsic Chern change at a canonical quotient wall is compatible with (AC3), which concerns the orbifold functional and retains the singular-curve correction (AC5).

The mechanism differs from a fixed tensor recipe for one logarithmic sheaf. The sequence \(\Phi(\operatorname{Sym}^m\Omega_{\mathcal Y}^1)\) changes its exceptional extension with \(m\); it has a quartic ambient Chern coefficient but only cubic exceptional growth. This is the information that the fixed-rank initial-sign constructions do not retain.

Continuation on 2026-10-27, thirty-seventh batch: The [isolated conormal theorem](general-nonquotient-cotangent-compensation.md) now proves real equality-to-nef for isolated LCI starts and glues normalized LCI and isolated quotient towers to prove mixed positivity. The [partial-extraction criterion](general-crepant-extraction-compensation.md) gives another extension under its actual stack-surface sign. The quotient theorem above, including its singular-curve scope, is unchanged.
