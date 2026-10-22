# Primitive base locus and low-dimensional image

Date: 2026-10-22. Status: a derived boundedness theorem for the low-dimensional image of the complete primitive system; independent review remains pending. The unrestricted deformation-finiteness question is unresolved. No global generation of the primitive polarization is assumed in the theorem.

Subsequent update: the [complete-image degree theorem](general-small-degree-image.md) bounds every generically finite primitive map of degree at least five, including nonfree systems. The subsequent [moving-degree theorem](general-low-degree-pencil.md) also bounds degree four, leaving map degree at most three in an unbounded sequence. In the three-dimensional-image case, the [ambient section theorem](general-conductor-volume-selection.md) also proves that a general section's normalization has rational singularities and preserves all canonical sections; this is an additional conclusion, not a normality assumption in the low-dimensional argument below.

Let \(X\) belong to the smooth strict projective Calabi–Yau threefold class of the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md), with \(\rho(X)=1\). Let \(H\) be an ample line bundle whose class generates the free part of \(\operatorname{Pic}(X)\). Primitivity always means this numerical primitivity; merely being indivisible as a tensor power in a Picard group with torsion would not suffice. Write

\[
d=H^3,\qquad c=c_2(X)H,\qquad s=h^0(X,H).
\tag{1}
\]

Kodaira vanishing, Riemann–Roch and \(c\ge0\) give

\[
s=\frac d6+\frac c{12}>0,
\qquad d\le6s.
\tag{2}
\]

## Bounded branch

**Theorem.** If the rational map defined by the complete system \(|H|\) has image of dimension at most two, then

\[
s\le4,\qquad d\le24.
\tag{3}
\]

If its image is a curve, then \(s=2\) and \(d\le12\). If its image is a point, then \(s=1\) and \(d\le6\).

Consequently the rank-one threefolds satisfying the theorem, together with their entire smooth projective deformation saturation, form an algebraically bounded collection. Indeed, the primitive cube is invariant under the exact deformation relation, and the [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) applies.

The substantive case is a surface image. A general primitive divisor is only known a priori to be semi-log canonical, and the proof below retains its conductor. It does not replace semi-log canonicity by normality or rational singularities.

## Primitive restriction lemma

Every member of \(|H|\) is integral. To see this, a nonzero effective prime divisor has numerical class \(aH\) with \(a\) a positive integer, since its intersection with \(H^2\) is positive. A divisor of class \(H\) cannot be a sum of two such divisors or a multiple of one. In particular, when \(s\ge2\), \(|H|\) has no fixed divisor.

Resolve its base ideal and take the Stein factorization of the resulting morphism. In the surface-image case, resolve the Stein base as well and dominate the fiber product by a smooth variety. We obtain

\[
\pi:W\longrightarrow X,
\qquad
f:W\longrightarrow S,
\qquad
\pi^*H=M+E,
\qquad
M=f^*L,
\tag{4}
\]

where \(\pi\) is a composition of blowups in smooth centers, \(S\) is a smooth projective surface, \(f_*\mathcal O_W=\mathcal O_S\), \(E\ge0\) is \(\pi\)-exceptional, and \(L\) is nef, big and globally generated. More specifically, \(L\) is the pullback of the ample hyperplane line bundle on the normal Stein base. Thus

\[
H^0(S,L)=H^0(W,M)=H^0(X,H),\qquad h^0(S,L)=s.
\tag{5}
\]

Only the moving divisor on \(W\) and its downstairs line bundle are globally generated.

**Restriction lemma.** Suppose a family of integral curves \(Q\subset S\) covers \(S\), and a general member has normalization \(\widetilde Q\). Then

\[
s\le1+h^0(\widetilde Q,L|_{\widetilde Q}).
\tag{6}
\]

In particular, covering rational curves of \(L\)-degree at most \(b\) imply \(s\le b+2\).

**Proof.** For general \(Q\), at least one component of \(f^{-1}(Q)\) is a divisor whose image on \(X\) is a prime divisor \(A\): choose \(Q\) meeting the dense open image of \(W\setminus\operatorname{Exc}(\pi)\). Every section in the kernel of restriction to \(\widetilde Q\) pulls back to a section whose associated member of \(|H|\) contains \(A\). Integrality forces that member to equal \(A\). All such sections are proportional, so the kernel has dimension at most one. This gives (6). \(\square\)

For a curve image, the same primitive integrality proves the theorem immediately. On a resolution, the moving system is pulled back from a globally generated line bundle on the smooth Stein curve. A general divisor on that curve must have degree one, since two general fibers would push down to two components of a member of \(|H|\). Thus the Stein curve is \(\mathbb P^1\), its line bundle is \(\mathcal O(1)\), and completeness gives \(s=2\). An image of dimension zero means \(s=1\).

## Rationality of the surface base

Assume the image is a surface. The surface \(S\) in (4) is rational.

Indeed, for a general fiber curve \(F\) of \(f\), \(M\cdot F=0\), whereas \(\pi^*H\cdot F>0\), since \(\pi\) is birational and \(H\) is ample. Therefore \(E\cdot F>0\). Some \(\pi\)-exceptional divisor dominates \(S\). Each exceptional divisor of a sequence of blowups of a smooth threefold is uniruled: at its creation it is a projective plane or a ruled surface, and later strict transforms remain birational to it. A dominant image of such a surface is uniruled. Also \(H^1(S,\mathcal O_S)\) injects into \(H^1(W,\mathcal O_W)=0\), using \(f_*\mathcal O_W=\mathcal O_S\). A smooth projective uniruled surface with irregularity zero is rational.

## Local bound over a base curve

[Kawamata, *On effective non-vanishing and base-point-freeness*, Proposition 4.2](https://arxiv.org/pdf/math/0003169v2#page=9) states that for a complete Gorenstein canonical threefold with \(K_X\sim0\) and an ample Cartier divisor \(H\), a general member \(D\in|H|\) has \((X,D)\) log canonical and \(D\) semi-log canonical. The statement requires no freeness of \(H\).

At the generic point of a curve on such a \(D\), its transverse local equation is either smooth or an ordinary node. This controls the moving degree of exceptional ruling curves in the resolution (4).

**Local lemma.** Let \(Z\) be a curve in the base locus of \(|H|\). The base ideal can be principalized so that every exceptional divisor over the generic point of \(Z\) has a general ruling curve \(\ell\) satisfying

\[
0\le M\cdot\ell\le2.
\tag{7}
\]

Further blowups used to resolve the Stein base preserve this bound on the old ruling curves; their new exceptional ruling curves have moving degree zero.

**Proof.** Work in the regular two-dimensional local ring at the generic point of \(Z\), extending its residue field if necessary to split a node. The localized base ideal \(I\) is primary to the maximal ideal because the original system has no fixed divisor. Choose an auxiliary general equation \(g\in I\), which is smooth or nodal by the preceding theorem.

If \(g\) is smooth, take \(u=g\) as one regular parameter. The image of \(I\) in the discrete valuation ring obtained by setting \(u=0\) is generated by a power \(v^r\). Hence

\[
I=(u,v^r).
\tag{8}
\]

Its successive base points have multiplicity one: in the only chart retaining a base point, one blowup replaces (8) by \((u_1,v^{r-1})\).

If \(g\) is nodal, the first blowup has base multiplicity two. Away from the at most two branch points on the exceptional line, the weak transform of \(I\) is the unit ideal. At a branch point the strict transform of \(g\) is smooth and transverse to the exceptional curve. Taking its equation as \(u\), the weak ideal again has the form (8). Thus every later base point has multiplicity one. A nonsplit node gives the same calculation after residue-field extension; degrees of nonrational infinitely near points count with their residue degrees.

For the final strict transform of an exceptional line, the degree of the moving line bundle is its initial base multiplicity minus the nonnegative proximity contributions from subsequent base points. It is therefore at most two, and it is nonnegative because the resolved moving system is free. These finitely many centers spread over a dense open subset of \(Z\); the exceptional lines become the general ruling curves of the exceptional surfaces. Additional blowups after principalization pull back the already free moving line bundle, so new exceptional ruling curves have degree zero. This proves (7). The principalization is chosen from the base ideal before the final general member \(D\) used below. \(\square\)

If an exceptional divisor centered on a curve of \(X\) dominates \(S\), its general ruling curve maps nonconstantly to a rational curve \(Q\) on \(S\), and these curves cover \(S\). By (7),

\[
\deg(\ell\to Q)\,L\cdot Q=M\cdot\ell\le2.
\]

The restriction lemma then gives \(s\le4\). Consequently, in seeking a contradiction from \(s\ge5\), we may assume

\[
\text{every exceptional divisor centered on a curve of }X
\text{ is vertical over }S.
\tag{9}
\]

Exceptional divisors centered at points may still dominate \(S\); they are permitted throughout the argument.

## Conductor and sectional genus

Choose a general smooth curve \(\Gamma\in|L|\). Its inverse image \(D'=f^{-1}(\Gamma)\) is the smooth strict transform of a general integral \(D\in|H|\). The morphism \(D'\to\Gamma\) has connected fibers. From

\[
0\longrightarrow\mathcal O_X(-H)\longrightarrow\mathcal O_X
\longrightarrow\mathcal O_D\longrightarrow0
\]

and Kodaira vanishing with Serre duality, we have

\[
H^1(D,\mathcal O_D)=0.
\tag{10}
\]

We show, under (9), that

\[
g(\Gamma)\le1.
\tag{11}
\]

Let \(\nu:\overline D\to D\) be the normalization, with conductor curves \(C\subset D\) and \(\overline C\subset\overline D\). Semi-log canonicity says that \((\overline D,\overline C)\) is log canonical and \(K_{\overline D}+\overline C\) is \(\mathbb Q\)-Cartier. No separate \(\mathbb Q\)-Cartier assertion about \(K_{\overline D}\) is needed.

First, every curve exceptional in a resolution of \(\overline D\) has geometric genus at most one. Here is a direct adjunction proof. On its minimal resolution \(r:T\to\overline D\), write

\[
K_T+\overline C_T
=r^*(K_{\overline D}+\overline C)+\sum_i a_iE_i.
\tag{12}
\]

The relative canonical divisor \(K_T\) is nef: an exceptional curve with negative canonical intersection would be a smooth rational \((-1)\)-curve, contrary to minimality. The strict conductor has nonnegative intersection with each exceptional curve. Hence the exceptional divisor \(\sum_i a_iE_i\) is relatively nef, so the negativity lemma gives \(a_i\le0\). Log canonicity gives \(a_i\ge-1\). Adjunction now gives

\[
2p_a(E_i)-2
=(a_i+1)E_i^2
+\sum_{j\ne i}a_jE_jE_i
-\overline C_TE_i
\le0.
\tag{13}
\]

Further resolution only introduces rational exceptional curves.

Suppose \(g(\Gamma)\ge2\). The map \(D'\to\Gamma\) is constant on each exceptional curve over \(\overline D\), by (13) and Riemann–Hurwitz. It therefore descends to a morphism

\[
h:\overline D\longrightarrow\Gamma
\tag{14}
\]

with connected fibers. In particular, pullback injects \(H^1(\Gamma,\mathcal O_\Gamma)\) into \(H^1(\overline D,\mathcal O_{\overline D})\).

Every component of the conductor is vertical for (14). Indeed, Bertini makes the general \(D\) smooth outside the fixed base locus. Thus a component of its nonnormal curve lies over a base curve \(Z\) of \(|H|\). Its strict transform on \(D'\) lies in an exceptional divisor centered on \(Z\). Such a divisor is vertical by (9). Choose \(\Gamma\) to contain none of the finitely many curve images of these exceptional divisors and to avoid their point images. The conductor then maps into finitely many points of \(\Gamma\).

The conductor square gives the exact sequence

\[
0\longrightarrow\mathcal O_D
\longrightarrow\nu_*\mathcal O_{\overline D}\oplus\mathcal O_C
\longrightarrow\nu_*\mathcal O_{\overline C}
\longrightarrow0.
\tag{15}
\]

See [Franciosi–Pardini–Rollenske, *Computing invariants of semi-log-canonical surfaces*, §2 and diagram (3.5)](https://arpi.unipi.it/retrieve/e0d6c92c-6190-fcf8-e053-d805fe0aa794/computing_invariants_final_mathZ.pdf#page=5). By (10), its cohomology makes

\[
H^1(\overline D,\mathcal O_{\overline D})\oplus H^1(C,\mathcal O_C)
\longrightarrow H^1(\overline C,\mathcal O_{\overline C})
\tag{16}
\]

injective. But the pullback of \(H^1(\Gamma,\mathcal O_\Gamma)\) restricts to zero on \(\overline C\), since that curve maps into a finite subset of \(\Gamma\). Equivalently, its map factors through an affine open containing that finite subset. This contradicts the injection preceding (15). It proves (11), retaining the full conductor rather than assuming that irregularity is unchanged by normalization.

## Rational surface conclusion

It remains to combine rationality of \(S\) and (11) with primitive integrality. Continue to assume \(s\ge5\).

If \(g(\Gamma)=0\), the exact sequence for \(\Gamma\in|L|\) and \(H^1(S,\mathcal O_S)=0\) give

\[
s=L^2+2.
\tag{17}
\]

The image of the complete \(|L|\) is a nondegenerate surface of degree at least \(s-2=L^2\), while the product of its degree and the map degree equals \(L^2\). Hence the map is birational and its image is a surface of minimal degree. Such a surface is covered by rational curves of hyperplane degree at most two; this is the surface consequence of the minimal-degree structure theorem, for example [Harris, *A bound on the geometric genus of projective varieties*, §3](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=13). Taking strict transforms on \(S\) gives covering rational curves of \(L\)-degree at most two. The restriction lemma yields \(s\le4\), a contradiction.

If \(g(\Gamma)=1\), adjunction and rationality give

\[
E_0\in|K_S+L|,
\qquad E_0\ge0,
\qquad L\cdot E_0=0,
\qquad s=L^2+1.
\tag{18}
\]

If \(E_0\ne0\), the Hodge index theorem gives \(E_0^2<0\), and

\[
K_S\cdot E_0=E_0^2<0.
\]

Some component \(R\) has \(K_S\cdot R<0\). Because \(L\) is nef and \(L\cdot E_0=0\), we have \(L\cdot R=0\); the Hodge index theorem gives \(R^2<0\). Adjunction then forces \(R\) to be a smooth rational \((-1)\)-curve. Contract it. The line bundle \(L\) descends, remains nef, big and globally generated, and the pushforward of \(E_0\) remains an effective member of \(|K+L|\). Repetition terminates on a smooth rational surface \(S_0\) with

\[
L_0=-K_{S_0},\qquad L_0\text{ nef and big}.
\tag{19}
\]

If \(S_0\ne\mathbb P^2\), it has a morphism to \(\mathbb P^1\) with general fiber a rational curve \(R\). To see this, use a rational minimal model: a Hirzebruch surface already has a ruling, while a surface obtained by at least one blowup of \(\mathbb P^2\) has the pencil of lines through the first center, which remains a morphism after subsequent blowups. Adjunction gives \((-K_{S_0})\cdot R=2\). The strict transforms of these fibers on \(S\) therefore cover it with rational curves of \(L\)-degree two. Again (6) yields \(s\le4\).

If \(S_0=\mathbb P^2\), then \(L_0=\mathcal O_{\mathbb P^2}(3)\), so \(s=10\). On the other hand, lines give covering rational curves of \(L\)-degree three, and (6) gives \(s\le5\), also a contradiction.

Both sectional genera are impossible under \(s\ge5\). This completes the surface-image proof and the theorem. \(\square\)

## Consequence for the remaining rational map

If \(d>24\), the complete primitive map is necessarily generically finite, even when \(H\) has a base locus. It also has uniformly bounded degree. On a resolution write \(\pi^*H=M+E\) as before. Now \(M\) is nef and big. Since both \(\pi^*H\) and \(M\) are nef and \(E\ge0\),

\[
M^3\le(\pi^*H)^3=d.
\]

For image degree \(a\) and map degree \(\delta\), nondegeneracy and (2) give

\[
\delta(s-3)\le\delta a=M^3\le d\le6s.
\tag{20}
\]

Here \(d>24\) implies \(s\ge5\), so \(\delta\le15\). As before, \(d>126\) implies \(\delta\le6\).

This reduces an unbounded primitive-volume sequence to generically finite complete maps. It does not make those maps finite morphisms from the original Calabi–Yau threefold: the exceptional canonical divisor on the resolution remains relevant. The [finite-cover theorem](general-primitive-map.md) applies directly when \(H\) is free; extending its divisor-selection argument to the remaining rational maps is a separate step.
