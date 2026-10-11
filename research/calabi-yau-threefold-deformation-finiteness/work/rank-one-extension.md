# Rank-one tangent restriction and canonical extension

Date: 2026-10-12. Status: a proved geometric restriction theorem, its deformation-theoretic consequences, and an explicit remaining cohomological gap. No upper bound on the primitive degree is proved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with Picard number one. Let \(H\) be a primitive very ample line bundle, and suppose

\[
b=c_2(X)\cdot H=12,\qquad d=H^3>36.
\]

Primitivity means that \(H\) generates the free part of \(\operatorname{Pic}(X)\); torsion is allowed. Put \(q=h^{2,1}(X)\). In the nonrigid sector under consideration, the previously established geometric restriction is \(1\le q\le36\).

For every smooth \(S\in|H|\), the following statements hold.

* Both \(T_X|_S\) and \(\Omega_X^1|_S\) are slope-stable for the polarization \(K_S=H|_S\).
* If \(u_k=h^1(X,T_X(-kH))\), then

    \[
    0\le\cdots\le u_2\le u_1\le q\le36,
    \qquad u_k=0\quad(k\gg0).
    \]

* The deformation space of the pair \((X,S)\) is smooth of dimension \(d/6+q\). Its differential to the deformation space of \(S\) has rank \(d/6+q-u_1\), which is at least \(d/6\).
* In particular, an intrinsic necessary condition on the canonical surface is

    \[
    h^1(S,T_S)\ge\frac d6,
    \qquad
    h^2(S,T_S)\ge\frac d2-10.
    \]

Thus a canonically embedded surface with the required Chern numbers but \(h^1(T_S)<d/6\), equivalently \(h^2(T_S)<d/2-10\), cannot have such a rank-one extension. This criterion assumes neither Brill–Noether generality nor Petri generality.

There is also an exact formula for the first-order canonical-extension group. If \(\sigma\) defines \(S\), set

\[
\delta_1=\dim\operatorname{coker}\left[
H^1(X,\Omega_X^1(H))
\xrightarrow{\cdot\sigma}
H^1(X,\Omega_X^1(2H))\right].
\]

Then

\[
h^1(S,T_S(-K_S))=1+u_1-u_2+\delta_1.
\tag{1}
\]

The bounded Hodge number controls \(u_1-u_2\le36\), but does not, from the arguments available here, control \(\delta_1\). This is the precise gap in this extension-theoretic route.

The subsequent [descent and cotangent-module calculation](rank-one-obstruction.md) excludes primitive \(c_2H=12\) polarizations throughout the ordinary complete-intersection étale-cover class. It also shows that the Picard class is annihilated by every positive-degree section, so it cannot generate the positive cotangent module controlling \(\delta_1\). For the actual divisible degree-108 quotient, that whole module vanishes and the canonical extension invariant is one.

## Stable restriction lemma

The following statement uses only rank-one integral divisor classes, stability, and Bogomolov's inequality.

**Lemma.** Let \(X\) be a smooth projective threefold, with \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\) and \(H\) ample. Let \(E\) be a slope-stable vector bundle of rank three with \(c_1(E)=0\) numerically. Write \(d=H^3\) and \(b=c_2(E)\cdot H\). If \(d>3b\), then \(E|_S\) is slope-stable for every smooth \(S\in|H|\).

**Proof.** Suppose \(E|_S\) is not stable. After replacing \(E\) by \(E^*\) if necessary, there is a torsion-free rank-one quotient

\[
E|_S\twoheadrightarrow Q,\qquad c_1(Q)\cdot H|_S\le0.
\]

Indeed, a saturated destabilizing subsheaf of rank two directly gives such a quotient. A saturated destabilizing subsheaf of rank one gives a rank-one quotient of the dual after taking the image of the dual map; any zero-dimensional discrepancy does not change its degree. Duality preserves stability and the numerical second Chern class.

Let \(i:S\hookrightarrow X\), and form the elementary transform

\[
0\longrightarrow G\longrightarrow E\longrightarrow i_*Q\longrightarrow0.
\]

Then \(G\) is torsion-free of rank three, with \(c_1(G)=-H\) numerically. It is stable. To see this, take a subsheaf \(F\subset G\) of rank \(a=1\) or \(2\). It is also a subsheaf of the stable bundle \(E\), so its determinant has numerical class \(jH\) with integer \(j\le-1\). Therefore

\[
\mu_H(F)=\frac{jd}{a}\le-\frac da< -\frac d3=\mu_H(G).
\]

Set \(z=c_1(Q)\cdot H|_S\le0\). Grothendieck–Riemann–Roch for the divisor inclusion gives

\[
\operatorname{ch}_1(i_*Q)=H,\qquad
\operatorname{ch}_2(i_*Q)\cdot H=z-\frac d2.
\]

Consequently, with \(\Delta(G)=2\operatorname{rk}(G)c_2(G)-(\operatorname{rk}(G)-1)c_1(G)^2\),

\[
\Delta(G)\cdot H
=c_1(G)^2\cdot H-6\operatorname{ch}_2(G)\cdot H
=6b-2d+6z
\le6b-2d<0.
\]

This contradicts Bogomolov's inequality for the stable torsion-free sheaf \(G\). ∎

The elementary-transform strategy is the one used in effective restriction theory; [Langer, *Semistable sheaves in positive characteristic*, §5](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf) gives the general framework. The sharper threshold here comes from the integral slope gap \(c_1(F)=jH\) in Picard rank one. It does not follow by dropping a factor from a general restriction bound.

## Application to the tangent bundle

The [very-ample Chern obstruction](quotient-polarization.md) shows that \(c_2(X)\cdot H=12\) forces finite fundamental group. The universal cover is therefore a compact simply connected Calabi–Yau threefold. Its Beauville decomposition cannot have a torus factor or a lower-dimensional product decomposition, so its restricted Ricci-flat holonomy is \(SU(3)\). The induced Hermitian–Einstein connection on the tangent bundle is irreducible. Hence \(T_X\), and its dual, are slope-stable. The holonomy description for the simply connected cover is also recorded in [Balaji–Kollár, *Holonomy Groups of Stable Vector Bundles*, Proposition 10 and §5](https://ems.press/content/serial-article-files/41033?nt=1); stability descends because a destabilizing subsheaf would pull back to one on the cover.

Applying the lemma to \(T_X\) gives stability on every smooth \(S\in|H|\) once \(d>3\cdot12=36\). In particular,

\[
H^0(S,T_X|_S(-kH))=0\qquad(k\ge0).
\]

At \(k=0\), a nonzero section would supply a subsheaf of nonnegative slope in a stable bundle of slope zero. Positive \(k\) makes the ambient slope negative. The exact sequences

\[
0\longrightarrow T_X(-(k+1)H)
\xrightarrow{\cdot\sigma}T_X(-kH)
\longrightarrow T_X(-kH)|_S\longrightarrow0
\]

therefore give injections

\[
H^1(X,T_X(-(k+1)H))\hookrightarrow H^1(X,T_X(-kH)).
\]

For \(k=0\), the right-hand dimension is \(h^{2,1}(X)=q\), using the volume-form isomorphism \(T_X\simeq\Omega_X^2\). Serre duality identifies \(u_k\) with \(h^2(X,\Omega_X^1(kH))\), which vanishes for sufficiently large \(k\) by Serre vanishing. This proves the entire decreasing sequence above. No normal-generation assumption is used.

The rank-one hypothesis is essential to this argument. The [rigid Picard-four example](low-chern-polarization.md) has unbounded very ample degree at the same Chern pairing; its divisor classes do not have the integral slope gap used in the lemma.

Primitivity must also be retained. The parallel [rank-one quotient construction](rank-one-quotient.md) gives a nonrigid rank-one threefold with primitive \(L^3=4\), \(c_2\cdot L=4\), and \(h^{2,1}=3\), whose very ample normally generated class \(H=3L\) has \(H^3=108\) and \(c_2\cdot H=12\). That example shows that the low-Chern, nonrigid rank-one sector itself is nonempty. The proof above is specifically about a very ample class that generates the integral divisor lattice.

## Deformation of the pair

Adjunction and the divisor sequence give

\[
K_S=H|_S,\quad K_S^2=d,\quad
p_g(S)=d/6,\quad q(S)=0,\quad
\chi(\mathcal O_S)=d/6+1.
\]

Write \(\mathcal T=T_X(-\log S)\), the sheaf of vector fields tangent to \(S\). The normal sequence is

\[
0\longrightarrow\mathcal T\longrightarrow T_X
\longrightarrow K_S\longrightarrow0.
\]

Here \(H^0(T_X)=0\) and \(H^1(K_S)=0\). Thus

\[
h^1(X,\mathcal T)=p_g(S)+q=d/6+q.
\]

The dual logarithmic residue sequence is

\[
0\longrightarrow\Omega_X^1\longrightarrow\Omega_X^1(\log S)
\longrightarrow\mathcal O_S\longrightarrow0.
\]

Its connecting map sends \(1\) to \(c_1(H)\). Since \(H^1(\Omega_X^1)\) has dimension \(\rho(X)=1\), this is an isomorphism. Also \(H^0(\Omega_X^1)=0\) and \(H^1(\mathcal O_S)=0\). Therefore

\[
H^0(\Omega_X^1(\log S))=H^1(\Omega_X^1(\log S))=0.
\]

Serre duality, with \(K_X\simeq\mathcal O_X\), gives

\[
H^2(X,\mathcal T)=H^3(X,\mathcal T)=0.
\]

In particular the deformation functor of the smooth pair is unobstructed, and its local deformation space has the dimension stated above.

The second exact sequence

\[
0\longrightarrow T_X(-H)\longrightarrow\mathcal T\longrightarrow T_S\longrightarrow0
\]

identifies the differential of the forgetful map to surface deformations. Since \(K_S\) is ample, \(H^0(T_S)=0\), and we obtain

\[
0\longrightarrow H^1(T_X(-H))\longrightarrow H^1(\mathcal T)
\longrightarrow H^1(T_S)\longrightarrow H^2(T_X(-H))\longrightarrow0.
\tag{2}
\]

Put \(v_1=h^1(X,\Omega_X^1(H))\). By Serre duality, the last space has dimension \(v_1\). Hence

\[
h^1(T_S)=\frac d6+q-u_1+v_1.
\tag{3}
\]

The same sequence gives the useful exact identification

\[
H^2(T_S)\simeq H^3(T_X(-H))
\simeq H^0(\Omega_X^1(H))^*.
\tag{4}
\]

Surface Riemann–Roch says

\[
\chi(T_S)=2K_S^2-10\chi(\mathcal O_S)=\frac d3-10.
\]

Combining this with (3) gives

\[
h^2(T_S)=\frac d2-10+q-u_1+v_1
\ge\frac d2-10.
\tag{5}
\]

Equations (2)–(5) explain why bounded ambient deformation dimension does not alone bound the degree. Moving the hyperplane already produces at least \(d/6\) independent surface-deformation directions, while the surface obstruction space has dimension at least \(d/2-10\). The latter is an obstruction *space*; its large dimension does not assert that all of those obstructions are realized.

## Canonical-extension group

Twist the tangent-normal sequence on \(S\) by \(-K_S\):

\[
0\longrightarrow T_S(-K_S)
\longrightarrow T_X(-H)|_S
\longrightarrow\mathcal O_S\longrightarrow0.
\]

Stability gives \(H^0(T_X(-H)|_S)=0\), and \(H^1(\mathcal O_S)=0\). Thus

\[
0\longrightarrow\mathbf C\longrightarrow H^1(T_S(-K_S))
\longrightarrow H^1(T_X(-H)|_S)\longrightarrow0.
\tag{6}
\]

In particular the normal extension class is nonzero. The restriction sequence between \(T_X(-2H)\) and \(T_X(-H)\) gives

\[
0\longrightarrow\operatorname{coker}\big[H^1(T_X(-2H))\to H^1(T_X(-H))\big]
\longrightarrow H^1(T_X(-H)|_S)
\longrightarrow\ker\big[H^2(T_X(-2H))\to H^2(T_X(-H))\big]
\longrightarrow0.
\]

The first dimension is \(u_1-u_2\). Serre duality identifies the last space with the dual of the cokernel defining \(\delta_1\). This proves (1).

If the canonical embedding of \(S\) is projectively normal, its usual extension invariant

\[
\alpha(S)=h^0(N_{S/\mathbf P^{p_g-1}}(-1))-p_g
\]

equals \(h^1(T_S(-K_S))\). Indeed the Euler sequence gives \(h^0(T_{\mathbf P^{p_g-1}}|_S(-1))=p_g\); its first cohomology vanishes because the dual map is the surjective multiplication \(H^0(K_S)\otimes H^0(K_S)\to H^0(2K_S)\). The tangent-normal sequence in projective space then gives the asserted equality. Surjectivity of this degree-two multiplication is enough for this step.

Consequently, under that additional hypothesis,

\[
\alpha(S)=1+u_1-u_2+\delta_1\le37+\delta_1.
\]

Even the special case \(\delta_1=0\), which would give \(\alpha(S)\le37\), is not a degree bound: no lower estimate for \(\alpha(S)\) growing with \(d\) has been proved here. Bounded \(h^{2,1}\) also does not imply that the displayed twisted-cotangent multiplication map is surjective.

## Remaining gap

The continuation [rank-one-positive-module.md](rank-one-positive-module.md) closes the multiplication-cokernel gap for a general smooth section under these same primitive hypotheses: all negative tangent groups vanish, all positive multiplication maps are surjective, and \(\alpha(S)=1\) without assuming projective normality. The remaining degree problem is the degree-one positive cotangent module and its length, or a further geometric restriction on the actual extension.

The statements above impose concrete geometric requirements on every rank-one candidate: stable restricted tangent bundle, a uniformly bounded decreasing negative-tangent cohomology sequence, sufficiently large intrinsic surface deformation space, and the exact canonical-extension formula. They are compatible with \(d\to\infty\).

To turn this route into an exclusion after the continuation, one would need a degree-sensitive restriction on canonical surfaces with \(K_S^2=6p_g(S)\), \(c_2(S)-K_S^2=12\), and the now-forced extension invariant one. Controlling \(\delta_1\) alone is no longer a remaining task. Generality in a Brill–Noether or Petri moduli space is not available. The elementary surface Chern inequalities also do not provide the missing input.

The proof and numerical constants in this note come from the explicit derivations above. The external inputs used here are finite fundamental group from the already established unit result, Ricci-flat holonomy and tangent stability, Bogomolov's inequality, standard logarithmic deformation theory, and Riemann–Roch.
