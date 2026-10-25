# Hilbert geometry of the anti-invariant fiber

Date: 2026-10-25. Status: a global Hilbert decomposition, uniform exclusion of moving anti-invariant fibers in the persistent all-elliptic branch at large volume, and a bound on zero-dimensional scheme fibers. These deductions await independent review. Isolated deformation multiplicities and primitive volume remain uncontrolled.

Continuation: [symbolic fiber bound](general-symbolic-fiber-bound.md) bounds the determinant surface-image branch by \(d\le8208\), using normalized conormal jets of symbolic fiber thickenings. It also gives the exact global smoothing criterion for the anti-invariant target: each nodal incidence column must lie in the span of all other exceptional columns; nonnodal widths impose no additional required coefficient. No uniform isolated count or width, total primitive volume bound, or smooth deformation equivalence of the original source follows from these quotient-smoothing results.

## Setting and scope

Retain the notation and established [linear-fiber theorem](general-ulrich-fiber-selection.md):

\[
H^3=d=2a,\qquad c=c_2(X)H,\qquad
X\xrightarrow{f}Y=X/\sigma,\qquad
q:Z\longrightarrow Y,
\tag{1}
\]

\[
L=q^*A,\qquad
2B=\sum_{i=1}^eE_i,\qquad
N=2L-B.
\tag{2}
\]

The complete primitive ample free \(H\)-map has degree two, its deck involution is symplectic, and \(h^0(X,H)\ge5\). The threefold \(Z\) is the smooth crepant resolution of the quotient's transversal \(A_1\)-curve singularities. The full anti-invariant system \(U=H^0(X,2H)^-\) defines the free birational morphism

\[
\varphi_N:Z\longrightarrow\mathbb P(U^*).
\tag{3}
\]

Every positive-dimensional scheme fiber of (3) is one reduced curve \(C\simeq\mathbb P^1\), with \(L.C=1\). The preceding closed immersion

\[
Z\hookrightarrow
\mathbb P(H^0(X,H)^*)\times\mathbb P(U^*)
\]

also makes

\[
P=L+N
\tag{4}
\]

very ample, by the Segre embedding.

The Hilbert and finite-fiber results below do not require the fixed curves to be elliptic. The uniform moving-family exclusion will explicitly use the all-elliptic persistent branch.

## Conormal generation leaves two normal bundles

**Proposition.** For every positive-dimensional anti-invariant fiber \(C\),

\[
\boxed{
N_{C/Z}\simeq
\mathcal O_{\mathbb P^1}(-1)^{\oplus2}
\quad\text{or}\quad
\mathcal O_{\mathbb P^1}\oplus\mathcal O_{\mathbb P^1}(-2).
}
\tag{5}
\]

**Proof.** Let \(y=\varphi_N(C)\). Since \(C\) is the entire scheme fiber,

\[
\mathcal I_C=\mathfrak m_y\mathcal O_Z
\]

locally over the target. Pulling back generators of \(\mathfrak m_y/\mathfrak m_y^2\) therefore gives a surjection onto \(\mathcal I_C/\mathcal I_C^2\). Thus the conormal bundle \(N_{C/Z}^*\) is globally generated.

Adjunction and \(K_Z\simeq\mathcal O_Z\) give

\[
\det N_{C/Z}=\omega_C=\mathcal O_{\mathbb P^1}(-2).
\]

Both summands of the split conormal bundle are nonnegative, and their degrees sum to two. This gives exactly (5). \(\square\)

In particular,

\[
h^0(N_{C/Z})=0\quad\text{or}\quad1.
\tag{6}
\]

The conclusion uses the scheme-fiber assertion. A reduced support alone would not supply the conormal generation.

## One projective parameter scheme for all positive fibers

Let \(\mathcal H\) be the locus in the projective Hilbert scheme of \(P\)-lines consisting of curves with \(N\)-degree zero. This is a union of connected components: the degree of a fixed line bundle is locally constant in a flat family of curves with fixed Hilbert polynomial. Thus \(\mathcal H\) is projective and of finite type.

A \(P\)-line is a reduced \(\mathbb P^1\). If its \(N\)-degree is zero, the free system \(|N|\) contracts it. The linear-fiber theorem then makes it the entire scheme fiber. Conversely every positive anti-invariant fiber has

\[
P.C=L.C+N.C=1,
\]

so it belongs to \(\mathcal H\).

The tangent space of \(\mathcal H\) at \([C]\) is \(H^0(N_{C/Z})\). Its completed local ring is consequently one of

\[
\boxed{
\mathbb C,\qquad
\mathbb C[[t]],\qquad
\mathbb C[[t]]/(t^m),\quad m\ge2.
}
\tag{7}
\]

Indeed, embedding dimension zero gives \(\mathbb C\). A complete local \(\mathbb C\)-algebra of embedding dimension one is a quotient of \(\mathbb C[[t]]\); its ideal is either zero or \((t^m)\). The normal bundle \(\mathcal O\oplus\mathcal O(-2)\) has one-dimensional tangent space, so its isolated case has \(m\ge2\), not \(m=1\).

It follows that \(\mathcal H\) is a finite disjoint union of smooth projective curves and isolated Artinian points. Curve components have neither embedded structure nor intersections with other components, because their completed local rings are regular one-dimensional rings.

The \((-1,-1)\) case is an isolated reduced Hilbert point of length one. The integer \(m\ge2\) in the isolated \((0,-2)\) case is a Hilbert deformation multiplicity. It is not the scheme length of the anti-invariant fiber: that fiber is the reduced positive-dimensional curve \(\mathbb P^1\).

## Every moving component is a complete smooth ruled divisor

Let \(T\subset\mathcal H\) be a smooth projective curve component, and let

\[
\pi:S_T\longrightarrow T
\tag{8}
\]

be its universal family. It is flat with every geometric fiber a smooth \(\mathbb P^1\), hence is a smooth proper family. Since \(L\) has degree one on each fiber, cohomology and base change and the relative evaluation map give

\[
\boxed{
S_T\simeq\mathbb P_T(\pi_*L).
}
\tag{9}
\]

In particular this is the entire smooth minimal ruled surface, not only an open ruled locus.

**Proposition.** The universal evaluation \(S_T\to Z\) is a closed immersion. Its image \(S\) is a smooth ruled exceptional divisor. Images from distinct curve components of \(\mathcal H\) are disjoint.

**Proof.** Distinct members of \(T\) are distinct scheme fibers of one morphism, hence are disjoint. The evaluation is therefore injective on geometric points.

At every member \(C\), the Hilbert tangent direction is the unique nonzero section of

\[
N_{C/Z}=\mathcal O\oplus\mathcal O(-2).
\]

It is nowhere zero. The differential of evaluation is thus injective: it is injective vertically along \(C\), and the horizontal tangent direction has nonzero image in the normal bundle at every point of \(C\). Hence evaluation is unramified everywhere.

The map is proper and quasi-finite, hence finite. A finite injective unramified map with the same residue fields is a closed immersion. One can see the last step locally: the finite fiber is one reduced point, so Nakayama's lemma makes the finite target module generated by its unit, giving a surjection of local rings.

If images from two different components met, the anti-invariant fiber through an intersection point would be the same member of both components, which is impossible. \(\square\)

The curve \(T\) also embeds in the anti-invariant projective image. Its map is finite and injective; a nonreduced scheme fiber there would pull back through (8) to a nonreduced anti-invariant fiber, contrary to the linear-fiber theorem. Thus the ruling base is smooth even as its image in the anti-invariant target.

Writing \(g=g(T)\), adjunction now gives the exact formula

\[
N_{S/Z}=\omega_S,\qquad
e(S)=4(1-g),\qquad
K_S^2=8(1-g),
\]

\[
\boxed{
c_2(Z).S=e(S)-K_S^2=4(g-1).
}
\tag{10}
\]

There is no correction from blow-ups or singular special fibers: (9) describes the whole exceptional surface.

## At most four elliptic factors can meet a moving divisor

Assume that every original fixed curve \(C_i\) is elliptic. Let \(S\to T\) be a moving exceptional divisor as above, with ruling fiber \(C\).

A contracted \(C\simeq\mathbb P^1\) cannot lie in any original exceptional ruled surface \(E_i\). Every morphism \(\mathbb P^1\to C_i\) is constant, while a curve in the corresponding ruling fiber has \(L\)-degree zero.

Since \(N.C=0\) and \(L.C=1\),

\[
B.C=2,\qquad
\sum_i E_i.C=4.
\tag{11}
\]

Each nonempty intersection \(S\cap E_i\) is a curve. It has no vertical component over \(T\), because such a component would be an entire ruling fiber \(C\subset E_i\), which was excluded. Thus each \(E_i\) meeting \(S\) contributes a positive integer to (11) on a general ruling fiber.

Consequently, for

\[
I(S)=\{i:S\cap E_i\ne\varnothing\},
\]

one has

\[
\boxed{|I(S)|\le4.}
\tag{12}
\]

This bounds the exceptional factors meeting the entire surface, not just the factors encountered by one special fiber.

## Hodge localization bounds the ruling genus

Put

\[
h_\sigma=\dim H^{2,1}(X)^\sigma.
\tag{13}
\]

The blow-up and finite-quotient decomposition gives an orthogonal decomposition of rational Hodge structures

\[
H^3(Z,\mathbb Q)
=
H^3(X,\mathbb Q)^\sigma
\oplus
\bigoplus_i H^1(C_i,\mathbb Q)(-1).
\tag{14}
\]

The exceptional summands are the Gysin images from the \(E_i\).

For the inclusion \(\iota:S\hookrightarrow Z\), the map

\[
\iota_*\pi^*:
H^1(T,\mathbb Q)(-1)\longrightarrow H^3(Z,\mathbb Q)
\tag{15}
\]

is injective. Indeed, for \(\alpha,\beta\in H^1(T)\), the self-pairing of their images is

\[
\int_S\pi^*(\alpha\beta)c_1(N_{S/Z})
=
\int_S\pi^*(\alpha\beta)K_S
=
-2\int_T\alpha\beta.
\tag{16}
\]

The pairing on \(H^1(T)\) is nondegenerate.

If \(i\notin I(S)\), disjointness makes (15) orthogonal to the exceptional factor \(H^1(C_i)(-1)\). Taking \((2,1)\)-dimensions in the remaining orthogonal summands of (14), and using (12), yields

\[
\boxed{
g(T)\le h_\sigma+\sum_{i\in I(S)}g(C_i)
=h_\sigma+|I(S)|
\le h_\sigma+4.
}
\tag{17}
\]

This estimate is independent of the total number of elliptic fixed curves.

## Moving fibers force a bounded source volume

The established quotient intersection identities in the all-elliptic case are

\[
c_2(Z)L=d+c,\qquad c_2(Z)E_i=0.
\tag{18}
\]

Write the class of the prime divisor \(S\) as

\[
[S]=xL+\sum_i y_iE_i
\quad\text{in }\operatorname{NS}(Z)_\mathbb Q.
\tag{19}
\]

Here \(x\) is a positive integer. To see integrality, pull back through the double cover of the blow-up and push forward to \(X\). The resulting effective divisor has numerical class \(xH\), so primitivity makes \(x\) integral. It is positive because \(S\) is not one of the original exceptional \(E_i\).

Combining (10), (17) and (18) gives

\[
\boxed{
x(d+c)=4(g(T)-1)
\le4(h_\sigma+3),\qquad x\ge1.
}
\tag{20}
\]

In the persistent all-elliptic residual branch, the established symplectic trace relation gives \(h_\sigma=1\). Equivalently, persistence makes the action on the deformation space trivial, while the elliptic fixed locus gives trace one on \(H^{2,1}(X)\). Thus:

**Theorem.** In that branch, any moving anti-invariant fiber family forces

\[
\boxed{d+c\le16.}
\tag{21}
\]

In particular, when \(d>48\), every positive-dimensional anti-invariant fiber is isolated. Since \(\mathcal H\) is projective and zero-dimensional, there are finitely many such fibers.

After taking the Stein normalization of the anti-invariant image, the remaining birational contraction is small and crepant, with this finite union of exceptional curves. Its normal target is terminal Gorenstein. No simultaneous deformation of those singularities is asserted.

The source-lift theorem from the preceding note applies to every one of these curves when \(d>48\): its inverse image in the blow-up is isomorphic to a reduced degree-two genus-one curve on \(X\), allowing singular or reducible curves.

## Every zero-dimensional scheme fiber has length at most four

This bound holds for the general symplectic degree-two setting, without the all-elliptic or persistence assumptions.

Choose a finite projection

\[
q_0:Y\longrightarrow\mathbb P^3
\tag{22}
\]

defined by four complete \(A\)-sections. The established [finite-projection splitting](general-elliptic-bundle-projection.md) gives

\[
\mathcal A=q_{0*}\mathcal O_Y
=\bigoplus_{k=0}^4\mathcal O_{\mathbb P^3}(-k)^{\oplus b_k},
\qquad
q_{0*}\mathcal M(2A)=\mathcal O_{\mathbb P^3}^{\oplus a}.
\tag{23}
\]

Only the twist range matters here.

The finite-map projectivization lemma identifies

\[
Z=\mathbb P_Y(\mathcal M(2A))
\hookrightarrow
\mathbb P^3\times\mathbb P(U^*)
\tag{24}
\]

with quotient lines whose kernels are stable under the algebra \(\mathcal A\).

Fix a nonzero quotient row \(\alpha:U\to\mathbb C\). A local basis element \(b\) of a summand \(\mathcal O(-k)\) acts on \(\mathcal O^a\) by a matrix \(M_b(x)\) with homogeneous entries of degree \(k\). Stability of \(\ker\alpha\) is precisely

\[
\alpha M_b(x)|_{\ker\alpha}=0.
\tag{25}
\]

These equations have degree at most four. They are sufficient scheme-theoretically: a stable kernel gives an induced unital \(\mathcal A\)-action on the quotient line, and therefore the required point of \(Y\) together with a line quotient of \(\mathcal M(2A)\). No extra multiplication relations are missing, since the matrices already form the actual algebra representation.

By the linear-presentation theorem, the same anti-invariant fiber embeds in a point or a line in the complete-\(H\) ambient space. The finite four-section projection cannot collapse a line contained in the complete image. Its restriction is therefore an isomorphism from that line to a line in \(\mathbb P^3\).

If the fiber is zero-dimensional, at least one equation in (25) restricts nontrivially to that line. It has degree at most four, so its zero scheme has length at most four. The actual fiber is a closed subscheme of that zero scheme. Hence

\[
\boxed{
\operatorname{length}\varphi_N^{-1}([\alpha])\le4
\quad\text{whenever the scheme fiber is zero-dimensional}.
}
\tag{26}
\]

The point case has length at most one.

If there are no positive fibers, \(N\) is ample and (3) is finite birational with the bound (26). This gives no bound on \(N^3\) or \(H^3\).

The integer in (26) and the isolated Hilbert multiplicity \(m\) in (7) measure different phenomena. Bound (26) gives no bound on \(m\).

## Numerical classes of isolated positive fibers

In the all-elliptic branch, every isolated positive fiber avoids being contained in the \(E_i\). Thus

\[
\beta_i=E_i.C\in\mathbb Z_{\ge0},\qquad
\sum_i\beta_i=4,\qquad L.C=1.
\tag{27}
\]

The classes \(L,E_i\) span \(\operatorname{NS}(Z)_\mathbb Q\). Their pairings therefore determine the rational homology class of \(C\). There are at most

\[
\boxed{\binom{e+3}{4}}
\tag{28}
\]

possible vectors in (27), and hence at most that many rational homology classes of positive anti-invariant fibers.

This is not a bound on the number of fibers in each class or on their isolated Hilbert multiplicities. Repeated classes provide actual homology relations, but need not provide a relation with nonzero coefficient on every exceptional curve of the entire contraction.

The Hodge localization proving (17) does not control isolated multiplicity: a small smooth neighborhood of an isolated exceptional \(\mathbb P^1\) retracts to that curve and has no \(H^3\). The multiplicity belongs to deformation data of the contracted target, rather than to the positive-genus Gysin summand used above.

## The determinant surface image has fiber genus at least two

The preceding note proves that the determinant subsystem \(W\subset H^0(X,2H)\) has no fixed divisor for \(s\ge8\). If its rational image is a surface and \(d>351\), its covering general integral fiber closures satisfy

\[
H.C\le12,\qquad p_a(C)\le13.
\tag{29}
\]

There is a further unconditional restriction in this branch.

Resolve the rational map and take its Stein factorization:

\[
\pi:\widehat X\longrightarrow X,\qquad
g:\widehat X\longrightarrow T.
\tag{30}
\]

A general fiber \(F\) is a smooth projective curve and maps birationally to the normalization of its closure \(C\subset X\). Since \(X\) is smooth with trivial canonical bundle,

\[
K_{\widehat X}=E
\tag{31}
\]

where \(E\) is effective with positive coefficients on every \(\pi\)-exceptional divisor. On a general fiber,

\[
2g(F)-2=E.F\ge0.
\tag{32}
\]

Suppose \(g(F)=1\). Each exceptional divisor then has intersection zero with \(F\), so \(F\) avoids the entire exceptional locus.

On the other hand, because \(W\) has no fixed divisor on \(X\), resolving its base ideal gives

\[
\pi^*(2H)=g^*Q+E_W,
\tag{33}
\]

where \(Q\) is the pullback of the image hyperplane bundle to the Stein base, and \(E_W\) is effective and \(\pi\)-exceptional. Both terms on the right have zero intersection with \(F\). Thus

\[
2H.\pi(F)=0,
\]

contradicting ampleness. Genus zero was already excluded by (32). Therefore the bounded surface-image fibers satisfy the sharper range

\[
\boxed{
H.C\le12,\qquad
2\le g(\widetilde C)\le p_a(C)\le13.
}
\tag{34}
\]

The base locus is consequently essential to this rational fibration. It has not been removed or bounded, and no fibration on a smooth minimal model is inferred.

## Remaining obstruction

In the persistent all-elliptic branch at large volume, the full anti-invariant map has no ruled exceptional divisor. Its exceptional set consists of finitely many isolated reduced lines, with normal bundle and local Hilbert ring described by (5) and (7). Its zero-dimensional fibers have the independent uniform length bound (26).

No bound has been obtained on isolated Hilbert multiplicity, the number of exceptional fibers, or primitive volume. Neither isolatedness nor repeated curve classes gives automatic global simultaneous smoothing. The determinant surface-image alternative now has general normalization genus between two and thirteen, but retains an uncontrolled base locus.
