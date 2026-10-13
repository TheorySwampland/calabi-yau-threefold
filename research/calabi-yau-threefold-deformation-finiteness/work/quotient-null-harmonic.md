# A harmonic obstruction for the laminar curve current

Date: 2026-10-14. Status: a new conditional obstruction using compact Ricci-flat geometry. No harmonicity of the residual current is proved.

The [harmonic-square theorem](quotient-null-ricci-energy.md) proves a complementary rigidity statement for a single harmonic real \((1,1)\)-form and identifies the metric-acceleration estimate needed in the collapsing family. The [smooth null-form theorem](quotient-null-smooth.md) and [Sobolev trace criterion](quotient-null-transverse-energy.md) give different conditional routes to the coherent foliation. None proves co-closedness of the actual positive current.

On a compact Ricci-flat Kähler threefold with finite fundamental group, no nonzero positive laminar curve current is harmonic. This gives a precise additional equation that would rule out the residual laminar second-Chern current. It also strengthens the obstruction for a smooth rank-two/rank-one splitting of a Ricci-flat metric: such a splitting is already impossible with finite fundamental group, without a Chern-pairing hypothesis.

## The compact almost Kähler input

The primary theorem is [Sekigawa, *On some compact Einstein almost Kähler manifolds*, J. Math. Soc. Japan 39 (1987), Theorem in §1, p.677](https://www.jstage.jst.go.jp/article/jmath1948/39/4/39_4_677/_pdf/-char/en): a compact Einstein almost Kähler manifold with nonnegative scalar curvature is Kähler. The dimension is arbitrary; in particular the theorem applies in real dimension six and at scalar curvature zero.

Here “almost Kähler” means that an orthogonal almost complex structure has a closed fundamental two-form. Its integrability is a conclusion of the theorem.

## A closed orthogonal splitting is parallel

**Proposition.** Let \((X,J,\omega,g)\) be a compact Ricci-flat Kähler manifold. Suppose a smooth real closed \((1,1)\)-form \(\beta\) corresponds, relative to \(\omega\), to a Hermitian orthogonal projection \(B\). Then \(\beta\) and \(B\) are parallel.

**Proof.** The endomorphism \(B\) commutes with \(J\), is self-adjoint, and satisfies \(B^2=B\). Consequently
\[
J'=J(1-2B)
\]
is an orthogonal almost complex structure for the same Riemannian metric \(g\). Its fundamental form is
\[
\omega'=\omega-2\beta.
\]
This form is closed. It is nondegenerate because its eigenvalues relative to \(\omega\) are \(1\) and \(-1\). Thus \((g,J',\omega')\) is almost Kähler and Einstein with scalar curvature zero. Sekigawa's theorem gives \(\nabla J'=0\). Since \(\nabla J=0\), the formula for \(J'\) gives \(\nabla B=0\), and hence \(\nabla\beta=0\). \(\square\)

In complex dimension three, a projection of complex rank one or two supplies a parallel complex line distribution. The complete simply connected Ricci-flat universal cover splits isometrically and holomorphically with a complex one-dimensional Ricci-flat factor. That factor is the Euclidean complex line. If the fundamental group were finite, the universal cover would be compact, contradicting this Euclidean factor.

**Corollary.** A compact Ricci-flat Kähler threefold with finite fundamental group admits no smooth closed semipositive splitting
\[
\omega=P+\beta,
\qquad \operatorname{rank}_{\mathbb C}P=2,
\qquad \operatorname{rank}_{\mathbb C}\beta=1.
\tag{1}
\]

**Proof.** The two positive summands have complementary kernels. The rank conditions and their sum being \(\omega\) force their \(\omega\)-endomorphisms to be complementary orthogonal projections: if \(A\) represents \(P\), both \(A\) and \(1-A\) are semipositive, with ranks two and one, respectively. Its eigenvalues are therefore \(1,1,0\). Apply the proposition to \(\beta\). \(\square\)

The pairing \(c_2(X)\cdot[P]=0\) is not needed in this corollary. The Chern–Weil identity explored in [quotient-null-continuation.md](quotient-null-continuation.md) can still explain which local curvature components obstruct a compact null splitting, but the global exact splitting (1) already has a stronger compactness obstruction.

## No positive harmonic laminar curve current

Fix a Ricci-flat Kähler metric \(\omega\) on a compact complex threefold. Write \(\Delta_d\) for its Hodge Laplacian, acting on currents by duality.

**Theorem.** If \(S\ne0\) is a positive laminar \((2,2)\)-current and
\[
\Delta_d S=0,
\tag{2}
\]
then \(S\) is parallel and the universal cover has a flat complex line factor. In particular, such an \(S\) cannot exist when \(\pi_1(X)\) is finite.

**Proof.** Elliptic regularity makes the distributional solution (2) smooth. Put
\[
\beta=*_{\omega}S.
\]
The Hodge star commutes with the Laplacian, so \(\beta\) is a smooth harmonic real \((1,1)\)-form. In complex dimension three, the Hodge star identifies the cone of positive \((2,2)\)-forms with the cone of semipositive \((1,1)\)-forms. Thus \(\beta\ge0\).

The Kähler identities make \(\Lambda_\omega\) commute with the Laplacian. Hence \(\Lambda_\omega\beta\) is a harmonic function and is a constant \(c>0\). Positivity and \(S\ne0\) give strict positivity of the constant. In particular the trace measure of \(S\) is a positive constant multiple of the smooth volume and has full support.

A laminar curve current has one tangent line at almost every point for its trace measure: locally it is an integral over compatible curve plaques, and conditional averaging of their positive tangent vectors preserves that line. Thus its polar tangent matrix has rank one almost everywhere. The same is true of the coefficient matrix of \(\beta\). Since \(\beta\) is smooth and has positive constant trace, continuity gives rank one everywhere. Its eigenvalues relative to \(\omega\) are consequently \(c,0,0\).

The closed form \(\widehat\beta=\beta/c\) is therefore an orthogonal projection form. The proposition makes it parallel, and then \(S=*_{\omega}\beta\) is parallel as well. The parallel rank-one distribution gives the stated Euclidean factor. \(\square\)

Apply the theorem to the orbit square in [quotient-null-transversality.md](quotient-null-transversality.md): it is nonzero, positive and laminar, but cannot be harmonic for any Ricci-flat metric on the residual finite-fundamental-group threefold. The same conclusion applies to every nonzero mixed orbit Green product.

This is not a new contradiction, because those currents have only been proved closed. Their missing equation is co-closedness:
\[
d^*_{\omega}S=0.
\tag{3}
\]
For a closed current on a compact manifold, (3) is equivalent to (2).

## Why Hodge projection does not finish the argument

The Hodge representative of \([S]\) exists and is smooth, but taking the Hodge representative does not preserve the positive cone or the rank-one tangent condition. Even a positive harmonic representative of the same cohomology class would not be covered by the theorem unless its rank-one property were established.

The obstruction to a simpler Chern–Weil replacement is explicit in [quotient-null-chern-form.md](quotient-null-chern-form.md): an actual local Ricci-flat Kähler metric can have a second-Chern form which is negative on a complex two-plane despite having a positive scalar trace. A positive curvature-density trace cannot simply be substituted for a closed positive \((2,2)\)-current.

There is also a useful precise limiting criterion. Suppose \(S_n\) are positive closed curve currents of fixed positive mass, directed by a continuous complex line field \(\ell\) on \(X\), and
\[
d^*_{\omega}S_n\longrightarrow0
\quad\text{as distributions}.
\tag{4}
\]
Compactness of positive currents gives a subsequential limit \(S\ne0\). It is closed and co-closed, hence smooth harmonic. Direction by a fixed continuous line field passes to the weak limit, so \(S\) has rank one. The preceding proof rules this out on the residual threefold. Thus even an approximate harmonic construction would suffice if the direction extended continuously and remained fixed through the approximation.

Neither hypothesis in this limiting criterion has been obtained. The available tangent line is defined only on a full trace-measure carrier, and averaging pullbacks does not make a current co-closed for a fixed Ricci-flat metric. This identifies the additional analytic task without replacing trace-almost-everywhere information by ambient regularity.
