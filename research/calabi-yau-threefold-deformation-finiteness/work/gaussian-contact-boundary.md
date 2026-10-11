# Gaussian kernels and the contact boundary

Date: 2026-10-12. Status: a valid jet-bundle formulation, a rank-eight exclusion, and a corrected Chern calculation. The attempted higher-rank obstruction is retracted; no primitive-degree bound follows.

## Setting

Let \(X\) be a smooth strict Calabi–Yau threefold, with a very ample line bundle \(H\) satisfying

\[
\operatorname{Pic}(X)/\mathrm{torsion}=\mathbf Z[H],
\qquad c_2(X)H=12,
\qquad d=H^3>36.
\]

The curve-level constraints remain those proved in [spin-gaussian-immersion.md](spin-gaussian-immersion.md). This note records a separate attempt to exploit the Gaussian map on the actual threefold:

\[
\psi_{X,H}:\bigwedge^2 H^0(X,H)
\longrightarrow H^0(X,\Omega_X^1(2H)),
\qquad s\wedge t\longmapsto s\,dt-t\,ds.
\tag{1}
\]

Put \(V=H^0(X,H)\), \(W=V^*\), and \(K=\ker\psi_{X,H}\). An element \(\omega\in K\subset\bigwedge^2V\) is an alternating form on the ambient vector space \(W\).

## The isotropic jet bundle

Very ampleness makes the first-jet evaluation surjective. Its dual embeds the rank-four bundle

\[
U=J^1(H)^*\hookrightarrow W\otimes\mathcal O_X.
\tag{2}
\]

The dual jet sequence is

\[
0\longrightarrow\mathcal O_X(-H)
\longrightarrow U
\longrightarrow T_X(-H)\longrightarrow0.
\tag{3}
\]

Consequently,

\[
c_1(U)=-4H,
\qquad c_2(U)=6H^2+c_2(X).
\tag{4}
\]

For \(\omega\in K\), the subbundle \(U\) is isotropic for \(\omega\). To see the differential point explicitly, trivialize \(H\) locally and represent the embedding by a vector of functions \(f\). Equation (1) says \(\omega(f,df)=0\). Differentiating gives \(\omega(df,df)=0\). The fiber \(U_x\) is the span of \(f(x)\) and its three tangent derivatives, so the form vanishes on every pair of vectors in \(U_x\).

This uses the actual differential of the embedding. It is not a conclusion about an arbitrary linear kernel with the same dimension. For the Gaussian and jet-bundle framework, see [Aprodu–Farkas–Raicu–Weyman, §5](https://link.springer.com/article/10.1007/s00029-023-00912-4).

## Projection and the corrected symplectic-normal calculation

Write \(R=\operatorname{rad}(\omega)\), and suppose

\[
R\cap U_x=0\qquad\text{for every }x\in X.
\tag{5}
\]

Equivalently, the projective radical avoids the union \(\tau(X)\) of embedded projective tangent spaces. The projection

\[
X\longrightarrow\mathbf P(W/R)
\]

is then defined everywhere and immersive. If \(\operatorname{rank}\omega=2r\), the quotient \(W/R\) is symplectic, \(U\) remains an isotropic subbundle in its trivial bundle, and

\[
F=U^\perp/U
\]

is a symplectic vector bundle of rank \(2r-8\). The two exact sequences

\[
0\longrightarrow U^\perp
\longrightarrow\mathcal O_X^{2r}
\longrightarrow U^*\longrightarrow0,
\]

\[
0\longrightarrow U
\longrightarrow U^\perp
\longrightarrow F\longrightarrow0
\]

give

\[
c(F)=\frac1{c(U)c(U^*)}.
\tag{6}
\]

In particular, the correct sign is

\[
\boxed{
c_1(F)=0,\qquad
c_2(F)=c_1(U)^2-2c_2(U)
=4H^2-2c_2(X),
\qquad c_2(F)H=4d-24.
}
\tag{7}
\]

The expression with the opposite sign is

\[
\operatorname{ch}_2(F)H=24-4d,
\]

because \(c_1(F)=0\). An exploratory argument incorrectly treated this Chern character as \(c_2(F)\), and attempted to deduce instability from its negativity. That argument is invalid and is not used here. For positive-rank \(F\), (7) is compatible with Bogomolov semistability; it supplies no such instability.

## The surviving rank-eight restriction

If \(\omega\) has rank eight and satisfies (5), then \(F=0\). Equation (7) forces

\[
c_2(X)=2H^2,
\qquad 12=c_2(X)H=2d,
\qquad d=6.
\tag{8}
\]

Thus, in the present range \(d>36\),

\[
\boxed{
\text{Every rank-eight }\omega\in K
\text{ has a radical meeting an embedded tangent space of }X.
}
\tag{9}
\]

This is the Legendrian case. It agrees with the Chern identity

\[
c_1(X)^2-2c_2(X)
=2Hc_1(X)-(\dim X+1)H^2
\]

in [Landsberg–Manivel, *Legendrian varieties*, Proposition 3, equation (1)](https://arxiv.org/pdf/math/0407279). Their statement concerns embeddings; the exact-sequence calculation above establishes the needed identity for the everywhere immersive projection as well.

No corresponding assertion for all higher-rank forms follows from (7).

## The missing radical-avoidance input

To turn (9) into a contradiction, one would need a rank-eight element of the actual kernel \(K\) whose radical avoids \(\tau(X)\). Neither its existence nor its radical position has been established.

For clarity, there is a precise sufficient condition for avoidance in an arbitrary linear space of forms. Put \(Y=\tau(X)\), so \(\dim Y\le6\), and for \([v]\in Y\) consider

\[
c_v:K\longrightarrow W^*,
\qquad \omega\longmapsto\omega(v,-).
\]

If

\[
\operatorname{rank}c_v>\dim Y
\qquad\text{for every }[v]\in Y,
\tag{10}
\]

then a general element of \(K\) has radical disjoint from \(Y\). Indeed, the incidence of pairs \(([v],[\omega])\) with \(c_v(\omega)=0\) has dimension strictly smaller than \(\dim\mathbf P(K)\).

The dimension of \(K\) alone does not prove the uniform contraction bound (10). Linear spaces of forms pulled back from \(W/R_0\) can be large while sharing a fixed radical \(R_0\) that meets \(Y\). This is a limitation of a dimension-only argument, not a Calabi–Yau counterexample. Furthermore, (10) by itself would only produce avoidance for a general form; it does not make that form have rank eight. An avoidance statement for a suitable rank-eight locus would be needed to apply (9).

The durable conclusion is therefore limited to the isotropic jet construction, the corrected formula (7), and the rank-eight restriction (9). A general radical-incidence restriction for every Gaussian-kernel form was suggested during exploration and is explicitly retracted.
