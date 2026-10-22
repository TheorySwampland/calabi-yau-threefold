# Geometric restriction for a complete quasi-étale double map

Date: 2026-10-23. Status: a uniform bound on finite étale covers of the quotient section and resolution, a ramification identity from the self-dual Ulrich sheaf, and an improved conditional primitive-volume bound. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

Subsequent update: [the Ulrich Chow calculation](general-ulrich-pencil-realization.md) identifies finite-center corank with restricted module length and bounds the resulting rational projection degree by matrix rank. General triple-section degenerations have rank at least \(2s-2\) in the residual range, and full symmetric monodromy obstructs selecting a small subset of their diagonal summands. A special geometric configuration is still needed to realize a bounded pencil.

These arguments use the actual smooth cover and its canonical surface sections. They apply across the residual Chern-pairing range; they do not assume that a quadratic hull exists for every higher quadratic deficit.

## Setting

Retain the [complete quasi-étale double map](general-quasietale-complete-map.md)

\[
f:X\longrightarrow Y=X/\langle\sigma\rangle,
\qquad H=f^*A,
\qquad H^0(Y,A)=H^0(X,H),
\]

where \(X\) is a smooth strict projective Calabi–Yau threefold and \(H\) is ample and globally generated. Set

\[
d=H^3,\qquad c=c_2(X)H,\qquad
s=h^0(X,H)=\frac d6+\frac c{12},\qquad a=d/2.
\tag{1}
\]

The established cover theorem makes \(\sigma\) symplectic. Its fixed locus \(C\) is a nonempty disjoint union of smooth curves. Write

\[
b:W=\operatorname{Bl}_C X\longrightarrow X,
\qquad p:W\longrightarrow Y',\qquad q:Y'\longrightarrow Y,
\]

where \(Y'\) is the smooth crepant quotient resolution. Put

\[
L=q^*A,\qquad 2B\sim E,\qquad N=2L-B.
\tag{2}
\]

Here \(E\) is the reduced branch divisor of \(p\), and \(B\) is the Cartier divisor defined by its anti-invariant eigensheaf. The [Ulrich construction](general-quasietale-deficit.md#ulrich-sheaf-from-the-cover) gives

\[
N\text{ globally generated and birational},\qquad
h^0(Y',N)=a,
\qquad p^*N=2b^*H-F,
\tag{3}
\]

where \(F\) is the exceptional divisor of \(b\), with \(p^*E=2F\).

For a general quotient hyperplane \(T\in|A|\), let \(S\subset Y'\) be its smooth resolution and \(D=f^{-1}(T)\subset X\) its smooth inverse image. Then

\[
K_S=L|_S,\qquad q(S)=0,\qquad
p_g(S)=s-1,\qquad \chi(\mathcal O_S)=s,
\qquad K_S^2=a=3s-c/4.
\tag{4}
\]

The complete canonical system of \(S\) is basepoint free and birational: restriction identifies it with the hyperplane system on the normalization of the complete quotient image. In particular \(s\ge5\), since a canonically birational surface of general type cannot have its image equal to \(\mathbb P^2\).

## Uniform bound on finite étale covers

**Theorem.** Every connected finite étale cover \(u:S'\to S\) of degree \(m\) has birational canonical map and satisfies

\[
\boxed{\frac{mc}{4}+4q(S')\le10.}
\tag{5}
\]

Consequently, if \(c>0\), then

\[
\boxed{
c\,|\pi_1^{\mathrm{alg}}(S)|\le40,
\qquad
c\,|\pi_1^{\mathrm{alg}}(Y')|\le40.
}
\tag{6}
\]

These algebraic fundamental groups are finite. Since \(c\) is divisible by four in the double-cover setting, their orders are at most ten whenever \(c>0\).

**Proof.** Étaleness gives

\[
K_{S'}^2=m(3s-c/4),\qquad
\chi(\mathcal O_{S'})=ms,\qquad
p_g(S')=ms+q(S')-1.
\tag{7}
\]

The pullback of the canonical system of \(S\) is basepoint free. The complete canonical map \(\varphi':S'\to Z\) is therefore also basepoint free and has two-dimensional image. Projection onto the pulled-back canonical sections gives

\[
\operatorname{pr}\circ\varphi'=\varphi_{K_S}\circ u.
\]

Since \(\varphi_{K_S}\) is birational, this induces a dominant generically finite rational map \(Z\dashrightarrow S\). After resolving that map, pullback of two-forms shows \(p_g(Z)\ge p_g(S)>0\).

[Beauville's canonical-image theorem, Theorem 3.1, printed p. 127](https://doi.org/10.1007/BF01390086), now gives \(p_g(Z)=p_g(S')\), and makes the given projective image \(Z\) a canonical surface. The degree estimate for this case, used in Beauville's Proposition 4.1, is

\[
\deg Z\ge3p_g(Z)-7.
\tag{8}
\]

If the canonical degree \(\delta\) of \(S'\) were at least two, basepoint freeness and (7)–(8) would yield

\[
3ms-mc/4=K_{S'}^2
=\delta\deg Z
\ge6ms+6q(S')-20.
\tag{9}
\]

For a nontrivial cover, \(m\ge2\) and \(s\ge5\), so \(ms\ge10\); equation (9) is impossible, using \(c\ge0\). Thus \(\varphi'\) is birational. For \(m=1\), this was already part of (4).

Apply [Debarre, *Inégalités numériques pour les surfaces de type général*, Theorem 3.2, printed p. 326](https://www.numdam.org/item/10.24033/bsmf.1965.pdf#page=9): a minimal surface with birational canonical map satisfies

\[
K_{S'}^2\ge3p_g(S')+q(S')-7.
\]

Substitution of (7) is exactly (5).

When \(c>0\), every connected finite étale cover has degree at most \(40/c\). An infinite profinite group has finite quotients of unbounded order, so \(\pi_1^{\mathrm{alg}}(S)\) is finite and satisfies the first inequality in (6).

Now take a connected finite étale cover \(v:Y''\to Y'\) of degree \(m\). Its pullback \(L''=v^*L\) is nef and big, and \(K_{Y''}\sim0\). The pullback \(S''=v^{-1}(S)\) is smooth. Kawamata–Viehweg vanishing and Serre duality give

\[
H^0(Y'',-L'')=H^1(Y'',-L'')=0.
\]

The divisor sequence consequently gives \(H^0(S'',\mathcal O_{S''})=\mathbb C\). Thus \(S''\to S\) is a connected finite étale cover of the same degree \(m\). The bound just proved applies and gives the second inequality in (6). No fundamental-group Lefschetz theorem for the nef divisor \(S\) is required. \(\square\)

This controls the quotient resolution, not the fundamental group of \(X\). The double map is branched over the quotient's singular locus, and resolving that locus can kill fundamental-group elements. No bound on \(\pi_1(X)\) is inferred from (6).

## A quadric expressing the ramification

Choose four sections of \(H\) which define a finite morphism

\[
\pi:X\longrightarrow\mathbb P^3.
\]

Because all degree-one sections are invariant, \(\pi=g\circ f\) for a finite map \(g:Y\to\mathbb P^3\). Let

\[
\mathcal M=\mathcal O_X(2H),\qquad
V^-=H^0(X,2H)^-,\qquad \dim V^-=a.
\]

**Theorem.** For every such finite projection, there is a nondegenerate constant quadratic form \(Q_\pi\) on the anti-invariant coordinates such that its Jacobian section satisfies

\[
\boxed{\operatorname{Jac}(\pi)=2Q_\pi(s_1,\ldots,s_a)
\quad\text{in }H^0(X,4H).}
\tag{10}
\]

The scalar convention in (10) uses the inverse trace pairing below. On the quotient resolution this gives the effective divisor identity

\[
\boxed{R_{g\circ q}=E+\varphi_N^*(Q_\pi=0),}
\qquad
\varphi_N^*(Q_\pi=0)\in|2N|.
\tag{11}
\]

In particular, the ramification remaining after one copy of the intrinsic exceptional divisor is removed is a quadric section of the anti-invariant birational image.

**Proof.** Both source and target of \(\pi\) are smooth, so the finite map is flat and Gorenstein. Since \(K_X\sim0\),

\[
\mathcal M^{\otimes2}\simeq\omega_\pi.
\]

[Finite duality](https://stacks.math.columbia.edu/tag/0B6X) gives a perfect symmetric pairing

\[
\beta:\pi_*\mathcal M\otimes\pi_*\mathcal M
\longrightarrow\pi_*\omega_\pi
\xrightarrow{\operatorname{Tr}^{\mathrm{GD}}}
\mathcal O_{\mathbb P^3}.
\tag{12}
\]

The chosen trivialization of \(K_X\) is invariant under the symplectic involution. Thus \(\beta\) is invariant, and the two eigensummands are orthogonal. The Ulrich property identifies the anti-invariant summand with

\[
(\pi_*\mathcal M)^-\simeq\mathcal O_{\mathbb P^3}^{\oplus a}.
\]

In a global basis \(s_1,\ldots,s_a\), its restricted pairing has a constant invertible symmetric matrix \(G\). Set

\[
Q_\pi(s)=\sum_{i,j}(G^{-1})_{ij}s_is_j.
\tag{13}
\]

Let \(\tau_\pi\in H^0(X,\omega_\pi)\) be the ordinary trace element, viewed in the relative dualizing sheaf. On a split étale fiber, the points occur in pairs \(x,\sigma x\). Compatible frames at these points have equal pairing weights, say \(\lambda\). The anti-invariant difference of their coordinate vectors has pairing weight \(2\lambda\). Contracting the inverse anti-invariant pairing and evaluating at either point therefore gives \(1/(2\lambda)\); the full trace element gives \(1/\lambda\). Consequently

\[
\tau_\pi=2Q_\pi(s)
\]

on the dense étale locus, hence everywhere. The [different–Jacobian formula, Stacks Lemmas 49.12.4 and 49.12.6](https://stacks.math.columbia.edu/tag/0BWB), identifies this trace element with the determinant of the differential under the relative canonical-bundle identification. This proves (10).

By (3), each anti-invariant section pulls back to its section of \(p^*N\) times the exceptional section of \(F\). Hence (10) gives

\[
b^*R_\pi=2F+p^*\varphi_N^*(Q_\pi=0).
\tag{14}
\]

The two expressions for the ramification of \(\pi\circ b=(g\circ q)\circ p\) are

\[
R_{\pi\circ b}=F+b^*R_\pi
=F+p^*R_{g\circ q}.
\]

Cancel \(F\) and use \(p^*E=2F\) in (14); this proves (11). \(\square\)

The quadric in the ambient anti-invariant projective space is nondegenerate. Its restriction to the birational image need not be smooth or irreducible. For a projection with special tangency, the residual quadric divisor can contain additional exceptional components. Formula (11) retains them; it does not assert that the coefficient of every exceptional component in the full ramification is exactly one. The proof also does not require the original complete image of \(H\) to be normal or projectively normal.

## Improved primitive-volume consequence of a pencil

Suppose now \(\rho(X)=1\) and \(H\) is numerically primitive. The [primitive ample-section pencil bound](general-primitive-pencil-bound.md) gives

\[
H^3\le8(g-1)
\tag{15}
\]

whenever the smooth \(D\in|H|\) carries a rational pencil of genus \(g\). Its proof uses the stable rank-two reflexive kernel associated with the pencil and Bogomolov's inequality; it applies to pencils with base points.

If \(S\) carries a rational pencil of genus at most \(G\), the [Ulrich genus-transfer theorem](general-ulrich-volume-selection.md#genus-transfer) gives an upstairs pencil of genus at most \(6G-5\). Combining with (15) yields

\[
\boxed{H^3\le48(G-1).}
\tag{16}
\]

Thus a genus-two quotient pencil would give \(H^3\le48\), and a genus-three quotient pencil would give \(H^3\le96\), without requiring exceptional curves to be vertical. This improves the earlier quadratic-in-\(G\) bound in the primitive rank-one setting. The previous volume-or-fibration statement remains useful in arbitrary Picard rank.

## Remaining selection problem

The finite-cover bound (6) and the ramification identity (11) are restrictions on actual integral geometry. Neither one currently supplies a low-genus pencil on \(S\), places the acyclic divisor \(L-B\) on the movable boundary, or forces a fourfold containing the complete projective image.

In particular, representing a general primitive multiplication operator by a symmetric matrix does not license a block decomposition of an integral projected determinant. The local-to-global decomposition theorem in [Kerner–Vinnikov, *On the determinantal representations of singular hypersurfaces*, Theorem 3.1 and Proposition 5.3](https://arxiv.org/pdf/0906.3012) assumes a globally reducible hypersurface. Local branches along the conductor of an integral projection do not satisfy that assumption.

The remaining primitive double-map range is \(c\le24\). A uniform genus bound for its quotient canonical sections would finish this branch through (16). The results above sharpen the geometric input available for that step, but do not establish such a uniform genus bound or the unrestricted deformation-finiteness statement.
