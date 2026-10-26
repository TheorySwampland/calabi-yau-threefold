# Reflexive compensation across every smooth flop

Date: 2026-10-27. Status: a discriminant and second-Chern-character transport theorem for corresponding reflexive sheaves across arbitrary directed smooth threefold flops. Its logarithmic specialization gives a monotone functional and proves that every old flopping curve lies in the support at a zero-cost step. The proof allows nonordinary flops, reducible exceptional loci, singular or nonnormal strict-transform surfaces, and arbitrary reduced divisors. These deductions await independent mathematical review. The global initial-defect and complete-history hypotheses remain separate from this local transport theorem.

## Result

Let
\[
f:X\longrightarrow Y,
\qquad
f^+:X^+\longrightarrow Y
\]
be projective small contractions giving a flop between smooth projective threefolds. Let \(P,P^+\) be corresponding rational divisor classes such that \(-P\) is \(f\)-ample and \(P^+\) is \(f^+\)-ample. Thus every old contracted curve has negative \(P\)-degree. Let \(\mathcal F,\mathcal F^+\) be corresponding rank-\(r\) reflexive sheaves, identified away from the exceptional loci. Write
\[
\mathfrak d_r(\mathcal F)
=c_2(\mathcal F)-\frac{r-1}{2r}c_1(\mathcal F)^2
=\frac1{2r}c_1(\mathcal F)^2-\operatorname{ch}_2(\mathcal F).
\tag{GF1}
\]
Then
\[
\boxed{
\mathfrak d_r(\mathcal F)P
-\mathfrak d_r(\mathcal F^+)P^+\ge0,
}
\tag{GF2}
\]
and, more strongly for the argument below,
\[
\boxed{
-\operatorname{ch}_2(\mathcal F)P
+\operatorname{ch}_2(\mathcal F^+)P^+\ge0.
}
\tag{GF3}
\]
The inequalities for real directed classes follow by approximation inside the two relative ample cones. Their equality consequences also extend: the transport difference is a linear functional nonnegative on this open cone. If it vanishes at an interior real class, it vanishes identically on the cone, hence at a rational directed class to which the equality proof below applies.

For a reduced divisor \(E\) on a smooth threefold with \(K_X\equiv0\), let
\[
\mathcal F_E=
\left(\Omega_X^1+\mathcal O_X\frac{df}{f}\right)^{**},
\qquad
Z_E=[\mathcal F_E/(\Omega_X^1+\mathcal O_Xdf/f)]_2.
\]
The intrinsic Chern calculation gives
\[
c_1(\mathcal F_E)=E,
\qquad
c_2(\mathcal F_E)=c_2(X)+E^2-[Z_E]
\]
numerically. Define
\[
\boxed{
\Psi_E:=-\operatorname{ch}_2(\mathcal F_E)
=c_2(X)+\frac12E^2-[Z_E].
}
\tag{GF4}
\]
For every directed smooth flop and every reduced divisor,
\[
\boxed{\Psi_EP\ge\Psi_{E^+}P^+.}
\tag{GF5}
\]
Moreover,
\[
\boxed{
\Psi_EP=\Psi_{E^+}P^+
\quad\Longrightarrow\quad
\text{every old contracted curve is contained in }E.
}
\tag{GF6}
\]
Equivalently, if even one old flopping curve is not contained in \(E\), the cost in (GF5) is strictly positive. No transversality, normal-cone, residue-contact or multiplicity condition is imposed on \(E\).

## A smooth target surface

Choose an integer \(m>0\) and a sufficiently positive divisor \(H\) on \(Y\) so that
\[
S^+\in|mP^++(f^+)^*H|
\tag{GF7}
\]
is a general smooth integral surface. It can be chosen to avoid the finite nonfree locus of \(\mathcal F^+\), to meet the new exceptional curves transversely at smooth points, and to avoid all old nonfree points outside the exceptional locus under the common isomorphism. Put
\[
V=\mathcal F^+|_{S^+};
\]
this is a vector bundle on the smooth surface \(S^+\).

The old strict transform \(S\subset X\) is integral and Cartier, but it need not be smooth or normal. Every old exceptional curve lies in \(S\): its degree against the effective divisor \(S\) is \(mPC<0\). Resolve the rational map \(S^+\dashrightarrow X\) by successive point blow-ups of the smooth surface \(S^+\). This gives
\[
\pi:T\longrightarrow S^+,
\qquad h:T\longrightarrow X,
\qquad h_*[T]=[S],
\tag{GF8}
\]
where \(T\) is smooth and \(\pi\) is a finite composition of point blow-ups. The maps agree with the flop away from the exceptional loci. Every curve in \(T\) lying over an old point at which \(\mathcal F\) is nonfree is \(\pi\)-exceptional: its image on \(S^+\) lies in the finite intersection of \(S^+\) with the new exceptional locus.

No smoothness or normality assertion about \(S\) is needed. The operational Chern projection formula gives
\[
\deg h^*\mathfrak d_r(\mathcal F)
=\mathfrak d_r(\mathcal F)S,
\qquad
\deg \mathfrak d_r(V)
=\mathfrak d_r(\mathcal F^+)S^+,
\tag{GF9}
\]
and the analogous identities for the second Chern character.

## Derived pullback and curve torsion

Set
\[
M=h^*\mathcal F.
\]
This ordinary pullback equals the derived pullback in the Grothendieck group, with no higher Tor sheaf. To see this at an isolated nonfree point \(p\in X\), use a free resolution on a sufficiently small neighborhood,
\[
0\longrightarrow\mathcal O^{a_p}
\xrightarrow{A_p}\mathcal O^{a_p+r}
\longrightarrow\mathcal F\longrightarrow0.
\tag{GF10}
\]
Such a length-one resolution exists because \(\mathcal F\) is reflexive on the smooth threefold and therefore has depth at least two. On the integral surface \(T\), the pulled-back matrix is generically injective: the generic point maps into the locus where \(\mathcal F\) is locally free. Its kernel is a torsion subsheaf of a locally free sheaf, hence zero. Consequently
\[
Lh^*\mathcal F=M,
\qquad
\mathfrak d_r(M)=h^*\mathfrak d_r(\mathcal F),
\qquad
\operatorname{ch}_2(M)=h^*\operatorname{ch}_2(\mathcal F).
\tag{GF11}
\]
The Chern classes of \(M\) are computed using the pulled-back length-one resolution; local freeness of \(M\) is not asserted.

The sheaf \(M\) has depth at least one at every closed point of \(T\). It therefore has no zero-dimensional torsion. Write its torsion subsheaf and torsion-free quotient as
\[
\mathcal T=\bigoplus_p\mathcal T_p,
\qquad B=M/\mathcal T,
\qquad D_p=c_1(\mathcal T_p).
\tag{GF12}
\]
Each \(\mathcal T_p\) is pure of dimension one and is supported on curves mapped by \(h\) to the nonfree point \(p\). The divisors \(D_p\) are effective, mutually disjoint, and \(\pi\)-exceptional. Hence
\[
D_p^2<0\quad\text{if }D_p\ne0,
\qquad
c_1(M)D_p=0.
\tag{GF13}
\]
The second equality holds because \(c_1(M)=h^*c_1(\mathcal F)\) and \(h\) contracts each component of \(D_p\) to a point. Negative definiteness in the first equality follows directly from the point-blow-up factorization of \(\pi\): the total transforms of its exceptional curves give an orthogonal basis with square \(-1\).

## The torsion correction

Over the chosen neighborhood of \(p\), define
\[
K_p=\ker\bigl(\mathcal O_T^{a_p+r}\longrightarrow B\bigr).
\tag{GF14}
\]
This is locally free. Indeed, \(B\) is torsion-free on the smooth surface and has depth at least one; the depth lemma gives depth at least two for its kernel in a free sheaf. The injection in (GF10) gives
\[
0\longrightarrow\mathcal O_T^{a_p}
\longrightarrow K_p
\longrightarrow\mathcal T_p\longrightarrow0.
\tag{GF15}
\]
It identifies \(K_p\) with the trivial rank-\(a_p\) bundle off \(\operatorname{Supp}\mathcal T_p\). Use that identification to glue \(K_p\) to the trivial bundle on the complement of this support in all of \(T\). Denote the resulting vector bundle by \(\widehat K_p\). Its canonical framing gives
\[
c_1(\widehat K_p)=D_p,
\qquad
\operatorname{ch}_2(\widehat K_p)
=\operatorname{ch}_2(\mathcal T_p),
\qquad
(\pi_*\widehat K_p)^{**}
\simeq\mathcal O_{S^+}^{a_p}.
\tag{GF16}
\]
The equalities are relative Chern identities supported on \(D_p\), so they retain the framing in (GF15); no inference from an unframed free resolution on a noncompact surface is used.

The [surface-chain discriminant formula](general-reflexive-flop-discriminant.md#a-chain-of-surface-blow-ups) now yields
\[
\alpha_p:=\deg\mathfrak d_{a_p}(\widehat K_p)
=\frac{D_p^2}{2a_p}
-\deg\operatorname{ch}_2(\mathcal T_p)
\ge0.
\tag{GF17}
\]
If \(\mathcal F\) is nonfree at \(p\), the local resolution has \(a_p>0\); points where \(\mathcal F\) is free contribute no torsion term.

Use \(c_1(B)=c_1(M)-\sum_pD_p\), additivity of the second Chern character, disjointness of the \(D_p\), and (GF13). The exact correction is
\[
\begin{aligned}
\deg\bigl(\mathfrak d_r(M)-\mathfrak d_r(B)\bigr)
&=\sum_p\left(
-\frac{D_p^2}{2r}
-\deg\operatorname{ch}_2(\mathcal T_p)
\right)\\
&=\boxed{
\sum_p\left(
\alpha_p-\frac{a_p+r}{2a_pr}D_p^2
\right)\ge0.
}
\end{aligned}
\tag{GF18}
\]
Every nonzero curve-torsion divisor makes its summand strictly positive. This is the correction that is lost if one replaces the pulled-back reflexive sheaf by a vector bundle without keeping its torsion.

## The complete surface charge

The torsion-free sheaf \(B\) agrees with \(\pi^*V\) away from the exceptional locus, so \((\pi_*B)^{**}=V\). Apply the surface-chain formula to \(B\). With its notation, let \(\ell_0=\ell(B^{**}/B)\), let \(w_i,h_i\) be the normalized width and height at its successive point blow-ups, and let \(d_i\in\{0,\ldots,r-1\}\) be the exceptional determinant residues. Then
\[
\begin{aligned}
Q_r
&:=\deg\bigl(\mathfrak d_r(M)-\pi^*\mathfrak d_r(V)\bigr)\\
&=\boxed{
\ell_0+
\sum_i\left(w_i+h_i+\frac{d_i(r-d_i)}{2r}\right)
+\sum_p\left(
\alpha_p-\frac{a_p+r}{2a_pr}D_p^2
\right)\ge0.
}
\end{aligned}
\tag{GF19}
\]
All isolated nonfree defects and all curve-torsion corrections occur explicitly. This proves surface positivity for the operational pullback of an arbitrary reflexive sheaf, even when the old strict surface is nonnormal.

There is also a useful strictness statement. If \(\mathcal F\) is nonfree at an old exceptional point \(p\), choose (GF10) minimal at \(p\). All entries of \(A_p\) then lie in the maximal ideal of \(p\). If \(D_p\ne0\), the last sum in (GF19) is strictly positive. If \(D_p=0\), then \(\mathcal T_p=0\), and the pulled-back presentation at any point over \(p\) has zero matrix on the residue field. Thus \(M=B\) is nonfree there. A torsion-free nonfree sheaf on a smooth surface has nonzero finite quotient by its locally free reflexive hull, so \(\ell_0>0\). Therefore
\[
Q_r=0\quad\Longrightarrow\quad
\mathcal F\text{ is locally free along every old exceptional curve}.
\tag{GF20}
\]
Here every old exceptional curve lies in \(S\), so no old exceptional point is omitted by the surface construction.

Equality in (GF19) forces every \(D_p\) and every finite defect to vanish. The equality case of the surface-chain formula then gives
\[
M=B\simeq\pi^*V\otimes L,
\tag{GF21}
\]
where \(L\) is a line bundle trivial away from the \(\pi\)-exceptional locus.

## The second Chern character and its equality case

The determinant difference
\[
\Lambda=c_1(M)-\pi^*c_1(V)
\tag{GF22}
\]
is an integral divisor supported on the \(\pi\)-exceptional curves. Its square is nonpositive, and it has zero intersection with \(\pi^*c_1(V)\). Consequently
\[
\begin{aligned}
Q_\infty
&:=\deg\bigl(-\operatorname{ch}_2(M)
+\pi^*\operatorname{ch}_2(V)\bigr)\\
&=\boxed{Q_r-\frac{\Lambda^2}{2r}\ge0.}
\end{aligned}
\tag{GF23}
\]
If \(Q_\infty=0\), negative definiteness gives \(\Lambda=0\), and \(Q_r=0\). In (GF21) one has \(r c_1(L)=\Lambda=0\). In particular \(L\) has degree zero on every exceptional component, so
\[
\boxed{
Q_\infty=0
\quad\Longrightarrow\quad
h^*\mathcal F|_\Gamma\simeq\mathcal O_\Gamma^{\oplus r}
\quad\text{for every irreducible }\pi\text{-exceptional curve }
\Gamma\simeq\mathbb P^1.
}
\tag{GF24}
\]
This conclusion uses the determinant square in (GF23); normalized-discriminant equality alone only gives the possible exceptional twist in (GF21).

## Projection to the directed flop

The Chern classes of corresponding reflexive sheaves agree off the exceptional loci. Their pushforwards as curve classes to \(Y\) therefore agree: their difference is supported on curves contracted to points. Pairing with a divisor pulled back from \(Y\) gives the same number on both sides. Combining (GF7), (GF9), (GF11), (GF19) and (GF23), one obtains
\[
\begin{aligned}
Q_r
&=m\left(
\mathfrak d_r(\mathcal F)P
-\mathfrak d_r(\mathcal F^+)P^+
\right),\\
Q_\infty
&=m\left(
-\operatorname{ch}_2(\mathcal F)P
+\operatorname{ch}_2(\mathcal F^+)P^+
\right).
\end{aligned}
\tag{GF25}
\]
This proves (GF2) and (GF3). The construction and projection formula include every old exceptional component, without a separate ordinary-flop decomposition or a cubic transport formula.

## Logarithmic strictness

Apply the theorem to \(\mathcal F_E\) and its corresponding reflexive transform. They agree off the flop curves. Equation (GF4) turns (GF3) into (GF5).

Suppose the cost is zero. Let \(C\) be any old contracted irreducible curve. Since \(C\subset S\), some curve \(\Gamma\subset T\) maps onto \(C\) under \(h\). Its image under \(\pi\) lies in the finite intersection of \(S^+\) with the new exceptional locus, so \(\Gamma\) is an exceptional \(\mathbb P^1\). Equation (GF24) gives
\[
h^*\mathcal F_E|_\Gamma\simeq\mathcal O_\Gamma^{\oplus3}.
\tag{GF26}
\]
If \(C\not\subset E\), the determinant degree of (GF26) gives \(EC=0\). Effectiveness then implies \(E\cap C=\varnothing\): its pullback to the normalization of the complete curve is an effective divisor of degree zero. Hence \(\mathcal F_E=\Omega_X^1\) near \(C\). The nonconstant map \(h|_\Gamma:\mathbb P^1\to C\subset X\) has a nonzero differential in characteristic zero,
\[
h^*\Omega_X^1|_\Gamma\longrightarrow
\Omega_\Gamma^1\simeq\mathcal O_{\mathbb P^1}(-2).
\]
This contradicts (GF26), since there is no nonzero morphism from \(\mathcal O_{\mathbb P^1}^{\oplus3}\) to \(\mathcal O_{\mathbb P^1}(-2)\). Thus every old exceptional curve lies in \(E\), proving (GF6).

## Scope

The theorem removes the local compensation obstruction for arbitrary directed smooth flops and arbitrary reduced logarithmic support. Its proof keeps the isolated singularity contribution of the reflexive sheaf, the curve torsion of its pullback, every intermediate surface width and height, and the exceptional determinant square. A reduced or smooth exceptional normal cone, a smoothing to ordinary flops, and normality of the old transverse surface are unnecessary.

The coefficient \(1/2\) in \(\Psi_E\) differs from the coefficient \(2/3\) in the rank-three normalized discriminant \(\Theta_E\). Both are monotone by this theorem, but the zero-cost conclusion (GF6) is established here for \(\Psi_E\). Any complete-history application must use the same functional in its initial defect, endpoint calculation and telescoping identity. Those global requirements are not replaced by the local argument.

Continuation (2026-10-27): [zero-wall descent](general-reflexive-zero-wall-descent.md) characterizes vanishing negative-second-character cost exactly by local freeness of the common reflexive pushforward. The [canonical plane-history theorem](general-scalar-cotangent-rigidity.md) uses that descent and equality of rational cotangent lattices to recover the original nef target, despite individual noncontaining zero steps.
