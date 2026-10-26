# An ancestral graph kernel and its exact defect

Date: 2026-10-27. Status: an exact derived Chern identity for transport from a scalar quotient source, an effective curve cycle measuring passage to the target reflexive cotangent tower, and a decomposition of the same first-wall charge into that cycle and the target ADE contribution. A fixed correspondence kernel retains the source Chern functional; taking the reflexive hull changes it by a leading-order term. The remaining sign is an explicit intersection with the actual movable part, rather than an unspecified initial defect. These deductions await independent mathematical review. They do not establish general movable positivity on a nonquotient starting target or real equality-to-nef.

## Result

Let
\[
g:Y\longrightarrow Z\longleftarrow Y^+:g^+
\tag{AK1}
\]
be the selected nontrivial projective small crepant wall. Assume that the projective \(\mathbb Q\)-factorial source \(Y\) has Cartier trivial canonical divisor and only smooth points or isolated scalar \(\frac13(1,1,1)\) points. The target \(Y^+\) may have nonquotient canonical points. Choose a smooth projective crepant resolution
\[
f^+:X^+\longrightarrow Y^+.
\tag{AK2}
\]
For a source divisor \(D\) with \(-D\) relatively ample, write \(B=D^+\), \(L=(f^+)^*B\), and set
\[
\gamma_g(B)=\widehat c_2(Y)D-\widehat c_2(Y^+)B
=\frac1{15}\sum_iq_i(BC_i^+)>0.
\tag{AK3}
\]
The \(q_i\ge0\), not all zero, are the fixed coefficients of the [scalar first-wall theorem](general-scalar-quotient-wall-charge.md). The hats refer to the quotient structure in codimension two.

For every positive multiple \(m\) of three, put
\[
F_m=\operatorname{Sym}^{[m]}\Omega_Y^{[1]},\qquad
r_m=\binom{m+2}{2},\qquad a_m=\binom{m+3}{4}.
\tag{AK4}
\]
These are actual vector bundles with trivial determinant. There is a canonical derived graph transform \(A_m\) on \(X^+\), and its degree-zero reflexive hull \(B_m\), with the following exact properties.

* If \(A\) is any divisor on \(X^+\) and \(D_A\) is its strict pushforward to \(Y\), then

\[
\boxed{-\operatorname{ch}_2(A_m)A=a_m\widehat c_2(Y)D_A.}
\tag{AK5}
\]

* There is an effective integral curve cycle \(Q_m\) on \(X^+\), supported over the selected wall, such that

\[
\boxed{\operatorname{ch}_2(B_m)=\operatorname{ch}_2(A_m)+[Q_m].}
\tag{AK6}
\]

* The reflexive pushforward of \(B_m\) is the actual target cotangent tensor:

\[
\boxed{\bigl(f^+_*B_m\bigr)^{**}
\simeq\operatorname{Sym}^{[m]}\Omega_{Y^+}^{[1]}.}
\tag{AK7}
\]

* There is a fixed-in-\(B\), nonnegative linear ADE charge

\[
E_m(B)=\sum_{C\subset\operatorname{Sing}Y^+}e_{m,C}(BC),
\qquad e_{m,C}\ge0,
\tag{AK8}
\]

such that the same first-wall budget satisfies

\[
\boxed{Q_mL+E_m(B)=a_m\gamma_g(B).}
\tag{AK9}
\]

Every singular curve of \(Y^+\) is contracted by \(g^+\), because the source singularities are isolated and the wall is an isomorphism elsewhere. Hence \(E_m(B)\ge0\) for the relatively ample \(B\) used here. Global nefness of \(B\) is not required. Also \(Q_mL\ge0\): the components of \(Q_m\) push either to the new contracted curves or to points.

For an arbitrary divisor \(N\) exceptional over \(Y^+\), (AK5)–(AK6) give the exact initial pairing
\[
\boxed{-\operatorname{ch}_2(B_m)N=-Q_mN.}
\tag{AK10}
\]
Thus the defect is expressed by the same ancestral curve cycle whose horizontal pushforward occurs in (AK9). Components of \(Q_m\) contracted by \(f^+\) are invisible in (AK9), and pairing against \(N\) need not be controlled by pairing against \(L\). That distinction is retained below.

## The actual scalar tower

On a scalar quotient chart, the action on the cotangent representation is scalar of order three. If \(3\mid m\), the entire representation \(\operatorname{Sym}^m\mathbb C^3\) has trivial stabilizer action. Its covariant module is therefore a free module of rank \(r_m\) on the coarse chart. This proves local freeness of \(F_m\); the volume trivialization proves that its determinant is trivial.

The usual rank-three symmetric-power identity, checked on a general surface avoiding the isolated source singularities, gives
\[
-\operatorname{ch}_2(F_m)D=a_m\widehat c_2(Y)D.
\tag{AK11}
\]
In particular \(F_3\) is the rank-ten bundle \(W\), with \(a_3=15\). Restricting to degrees divisible by three already provides an unbounded tower with rank \(O(m^2)\) and Chern coefficient of order \(m^4\); no sheaf on a nonquotient target is presumed locally free.

The argument below also applies to every actual determinant-zero source bundle. Thus one may replace \(F_m\) by a Schur representation with trivial central \(\mu_3\)-character, or by a symmetric or Schur construction on \(W\), replacing \(a_m\) by its representation index. More such representations do not change the source-versus-target distinction in (AK5).

## The graph transform

Resolve the rational map \(X^+\dashrightarrow Y\) over \(Z\), choosing a smooth projective graph resolution
\[
\begin{array}{ccc}
&T&\\
{}^h\swarrow&&\searrow^q\\
Y&&X^+.
\end{array}
\tag{AK12}
\]
The morphism \(q\) is proper birational between smooth threefolds. Define
\[
A_m=Rq_*h^*F_m,\qquad
M_m=q_*h^*F_m,\qquad B_m=M_m^{**}.
\tag{AK13}
\]
The first object is a perfect complex on the smooth \(X^+\), with rank \(r_m\). The sheaf \(M_m\) is torsion free, and \(B_m\) is reflexive. Its determinant is trivial: away from the codimension-two image of the exceptional locus of \(q\), it is the determinant of \(h^*F_m\), and line bundles extend uniquely across that omitted set.

This construction does not require a derived equivalence. It is the fixed graph pull-push functor on perfect source objects, and is unital because
\[
Rq_*\mathcal O_T\simeq\mathcal O_{X^+}.
\tag{AK14}
\]
If the graph resolution is refined by a proper birational map \(s:T'\to T\) between smooth varieties, then \(Rs_*\mathcal O_{T'}=\mathcal O_T\). Projection formula shows that \(A_m\), and therefore \(M_m,B_m,Q_m\), are unchanged. Any two graph resolutions have a common refinement, so the derived object is independent of that choice.

The same common-open geometry gives (AK7): on the locus where the wall is an isomorphism and both targets are smooth, the sheaf is the usual symmetric cotangent bundle. Both reflexive pushforwards then extend uniquely across the omitted codimension-two set.

## An Euler annihilator

We use an elementary property of actual vector bundles. Let \(F\) be a rank-\(r\) vector bundle with numerically trivial determinant on a proper variety. If a coherent class \(K\) is supported in dimension at most one, then
\[
\boxed{\chi\bigl((F-r\mathcal O)\otimes^{\mathbf L}K\bigr)=0.}
\tag{AK15}
\]
For point support this is the rank calculation. For curve support, reduce by the support filtration to a sheaf on an integral curve, normalize that curve, and apply curve Riemann–Roch; its only additional term is the degree of \(\det F\), which is zero. The discrepancy between a curve and its normalization is point-supported and is already covered. Additivity proves the assertion for a virtual coherent class.

Let
\[
\alpha_A=\frac{[\mathcal O(A)]-[\mathcal O(-A)]}{2},
\qquad \operatorname{ch}(\alpha_A)=A+\frac16A^3.
\tag{AK16}
\]
After clearing denominators, assume that both \(A\) and its strict pushforward \(D_A\) are Cartier. Put
\[
K_A=Rh_*q^*\alpha_A\in G_0(Y)_{\mathbb Q}.
\tag{AK17}
\]
Over the common open subset of \(Y\) whose complement consists of the old contracted curves and finitely many points, this class agrees with \(\alpha_{D_A}\). The localization sequence for coherent \(K\)-theory therefore expresses
\[
K_A-\alpha_{D_A}
\tag{AK18}
\]
as a class with support of dimension at most one. By (AK15), it is Euler-orthogonal to \(F_m-r_m\mathcal O_Y\).

Projection formula, (AK14), and (AK15) now give
\[
\begin{aligned}
\chi_{X^+}\bigl((A_m-r_m\mathcal O_{X^+})\otimes\alpha_A\bigr)
&=\chi_Y\bigl((F_m-r_m\mathcal O_Y)\otimes^{\mathbf L}K_A\bigr)\\
&=\chi_Y\bigl((F_m-r_m\mathcal O_Y)\otimes\alpha_{D_A}\bigr).
\end{aligned}
\tag{AK19}
\]
On the smooth Calabi–Yau \(X^+\), ordinary Riemann–Roch identifies the first line with \(\operatorname{ch}_2(A_m)A\). There is no first-Chern contribution because the insertion has zero degree-two Chern character and the ambient canonical class is zero. On the source, compute the second line on a smooth crepant resolution, using rational singularities and projection formula. Its value is \(\operatorname{ch}_2(F_m)D_A\): the reduced bundle class has rank and first Chern class zero. Equation (AK11) proves (AK5).

Every divisor exceptional over \(Y^+\) is exceptional over \(Y\), since the wall is small. Its strict pushforward \(D_A\) is therefore zero. In particular
\[
\operatorname{ch}_2(A_m)E_i^+=0
\tag{AK20}
\]
for each exceptional prime of \(f^+\). This is an exact identity, stronger than an \(o(a_m)\) exceptional estimate.

## The effective curve correction

Put
\[
T_m=B_m/M_m,\qquad H_m=R^1q_*h^*F_m.
\tag{AK21}
\]
Both sheaves have support of codimension at least two. The second higher direct image \(R^2q_*h^*F_m\) is point-supported: a two-dimensional fiber of a birational threefold map can occur only over a point. Hence the degree-two Chern character of
\[
[B_m]-[A_m]
=[T_m]+[H_m]-[R^2q_*h^*F_m]
\tag{AK22}
\]
is the effective cycle
\[
\boxed{
Q_m=[T_m]_1+[H_m]_1,
}
\tag{AK23}
\]
where the multiplicity at a curve is the length at its generic point. This proves (AK6). The effectivity is an assertion about its curve class; (AK22) is not asserted to be an effective class in the full derived Grothendieck group.

The cycle vanishes wherever the rational map \(X^+\dashrightarrow Y\) is a morphism. Over such an open set, \(h^*F_m=q^*F'\) for a vector bundle \(F'\), and (AK14) makes the transform that same bundle with no higher cohomology or hull quotient. Thus \(Q_m\) is supported over the selected contracted points of \(Z\).

It may contain curves contracted by \(f^+\). Their contribution disappears from \(Q_mL\), but it need not disappear from \(Q_mN\) for an exceptional divisor \(N\). No assertion that all of \(Q_m\) is horizontal over \(Y^+\) is used.

## The same first-wall budget

The sheaf \(B_m\) has trivial determinant and the cotangent symbol (AK7). Restrict to the inverse image of a general ample surface on \(Y^+\), avoiding nonquotient points, other special points of the singular curves, and the nonfree points of \(B_m\). The resulting surface resolution is crepant and Du Val. The [exact surface charge](general-canonical-escape-cost.md#a-nonnegative-charge-on-a-du-val-surface-resolution) gives fixed generic coefficients \(e_{m,C}\ge0\) with
\[
-\operatorname{ch}_2(B_m)(f^+)^*A
=a_m\widehat c_2(Y^+)A+\sum_Ce_{m,C}(AC)
\tag{AK24}
\]
for every ample \(A\). Linearity extends this identity to every divisor class, producing (AK8). This extension of the identity does not assert positivity on arbitrary classes. Positivity at the present \(B\) follows because every curve in the sum is contracted by \(g^+\) and \(B\) is relatively ample.

Apply (AK5) with \(A=L\), then subtract (AK24) using (AK6). The result is
\[
a_m\widehat c_2(Y)D
=a_m\widehat c_2(Y^+)B+E_m(B)+Q_mL,
\tag{AK25}
\]
which is exactly (AK9). Equivalently, in numerical curve classes on \(Y^+\),
\[
\boxed{
f^+_*Q_m+\sum_Ce_{m,C}[C]
=\frac{a_m}{15}\sum_iq_i[C_i^+].
}
\tag{AK26}
\]
This is the fixed first-wall charge decomposed into two nonnegative contributions on the target. The value \(a_m\) is the same cotangent representation coefficient on both sides.

If \(Y^+\) has only isolated singularities, including isolated nonquotient singularities, the ADE sum is empty:
\[
\boxed{Q_mL=a_m\gamma_g(B).}
\tag{AK27}
\]
For example, in the already established [nonquotient local wall](general-scalar-flop-nonquotient-example.md), the target has one exceptional curve and an isolated nonquotient point. Formula (AK26) reads \(f^+_*Q_m=4a_m[C^+]\); at \(m=3\), its coefficient is the previously computed sixty. This is a specialization of the exact ledger, not a new example or an additional assumption about a compact realization.

## The actual initial defect

Now suppose that \(B\) is rational and effective movable, and write its actual pullback decomposition
\[
L=P_0+N_0,\qquad N_0=N_\sigma(L).
\tag{AK28}
\]
The negative part is exceptional over \(Y^+\). Set \(J_m=-\operatorname{ch}_2(B_m)\). Equations (AK5)–(AK6) yield
\[
\boxed{
J_mN_0=-Q_mN_0,\qquad
J_mP_0=a_m\widehat c_2(Y)D-Q_mP_0.
}
\tag{AK29}
\]
Combining the first equality with (AK9) gives the alternative exact expression
\[
\boxed{
Q_mN_0+E_m(B)
=a_m\gamma_g(B)-Q_mP_0.
}
\tag{AK30}
\]
This identifies the missing sign precisely. Replacing \(N_0\) by a relative fixed part would change the right side through the pairing with the actual \(P_0\). Effectivity of \(Q_m\) alone does not determine its degree against a movable divisor which is not nef.

If the established finite smooth-flop history of \(P_0\) and full-exceptional common endpoint are used, the general reflexive transport theorem and the same Du Val endpoint comparison give \(J_mP_0\ge0\). No new local sign theorem is needed for that application. Therefore
\[
\boxed{Q_mP_0\le a_m\widehat c_2(Y)D,}
\tag{AK31}
\]
and
\[
\boxed{
Q_mN_0+E_m(B)
\ge-a_m\widehat c_2(Y^+)B.
}
\tag{AK32}
\]
In particular, if the target is isolated and its Chern degree is negative, then
\[
Q_mN_0\ge-a_m\widehat c_2(Y^+)B>0.
\tag{AK33}
\]
There must be a nonzero actual residual fixed part on the target resolution. In the formal zero-source specialization, this reads \(Q_mN_0\ge a_m\gamma_g(B)>0\). For an irrational zero-source limit, (AK31)–(AK33) apply to each rational effective approximant with its own actual decomposition; no finite history of the irrational class is asserted.

For a target with singular curves, the ADE term in (AK32) can itself have leading order \(a_m\). It must be retained, so (AK32) does not by itself force \(N_0\ne0\) in that case.

## What a fixed kernel can and cannot retain

The preceding identity is not special to the chosen graph resolution. Let \(\Phi_K\) be any fixed correspondence functor from the source, or from its smooth canonical stack, to \(X^+\), whose kernel is supported over \(Z\) and restricts to the identity graph over the common open set. Normalize by
\[
\overline A_m=\Phi_K(F_m)-r_m\Phi_K(\mathcal O).
\tag{AK34}
\]
The proof of (AK19) applies verbatim to the kernel pushforward of the odd insertion. Its difference from \(\alpha_{D_A}\) remains supported on old curves and points, so (AK15) gives
\[
\boxed{-\operatorname{ch}_2(\overline A_m)A
=a_m\widehat c_2(Y)D_A.}
\tag{AK35}
\]
For a canonical-stack formulation, one can use the same coarse argument because \(F_m\) descends. Equivalently, the reduced stack class has rank and first Chern class zero, and at every nonidentity inertia point it has zero character when \(3\mid m\). Its orbifold Euler pairing with every class supported in coarse dimension at most one therefore vanishes exactly. This includes a fixed universal-cluster kernel followed by fixed smooth-flop kernels, when those are used.

Since \(r_m/a_m\to0\), an unnormalized fixed kernel also has the source leading Chern functional; its fixed \(\Phi_K(\mathcal O)\) contributes only rank-sized terms. For a directed first wall with \(\gamma_g(B)>0\), it cannot directly satisfy
\[
-\operatorname{ch}_2(\Phi_K(F_m))L
=a_m\widehat c_2(Y^+)B+o(a_m).
\tag{AK36}
\]
The missing leading term is exactly \(a_m\gamma_g(B)\).

Passing to the reflexive cotangent symbol is a nonlinear operation on the derived output. Equations (AK22)–(AK26) identify its leading correction explicitly. At the level of virtual numerical classes one can subtract the first-wall curve class by hand, but that operation does not preserve the actual-sheaf hypotheses needed for the nonnegative surface and smooth-flop charges. Thus the same first-wall charge cannot be counted once as a strict decrement and a second time as a negligible ancestral defect.

The remaining geometric question is the behavior of the actual cycle \(Q_m\) against \(P_0\), including its components contracted by \(f^+\), together with the ADE term when singular curves survive. The identities above make that question precise; they do not supply its needed extra sign or an \(o(a_m)\) bound.
