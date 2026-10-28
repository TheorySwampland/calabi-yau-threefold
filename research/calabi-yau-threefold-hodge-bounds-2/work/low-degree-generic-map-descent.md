# Descent of cubic and quartic canonical deck groups

Date: 2026-10-28. Starting state: `d178348`. Status: new descent criteria and a free-canonical cyclic-quartic application, pending separate mathematical review. Geometric deck transformations are descended explicitly; geometric Galoisness alone is not substituted for a group acting on the threefold function field.

## Setting and result

Let $X$ be a smooth strict projective Calabi–Yau threefold with a rational fibration onto a curve. Put $k=\mathbf C(B)$ and $F=\mathbf C(X)$, where the generic fiber is geometrically connected. Let $S$ be its geometric minimal surface, assumed of general type. Suppose its complete canonical map is generically finite onto a **geometrically uniruled** surface and is geometrically Galois, with deck group $D$.

The deck action on $H^0(S,K_S)$ is scalar, through a nontrivial character

$$
\chi:D\longrightarrow\mathbf C^*.
$$

The following conclusions hold.

1. If $\chi$ is faithful, every geometric deck transformation descends to $k$. The resulting finite subgroup of $\operatorname{Bir}(X)$ has uniruled quotient, so $X$ lies in the inherited uniformly Hodge-bounded quotient class. In particular this applies to geometrically cyclic cubic canonical maps. More generally it applies to prime-degree geometric Galois canonical maps with uniruled image.
2. If $D=C_4$ and $|K_S|$ is base-point-free, then either $\chi$ is faithful or $\chi(\mathcal O_S)\le2$ and $K_S^2\le18$. The first branch descends the whole group; the second enters the inherited bounded-generic-volume theorem. Thus this entire free-canonical cyclic quartic sector is uniformly Hodge bounded. If $\chi(\mathcal O_S)\ge3$, in particular if $q(S)=0$, the character is faithful.
3. For $C_4$ with $\chi$ of order two, or for $C_2^2$, the only possible nontrivial monodromy preserving $\chi$ has order two. An asymmetry between the corresponding pluricanonical traces forces full descent. However, for $C_2^2$ with $q(S)=0$ and free $|K_S|$, the two relevant traces agree in **every** pluricanonical degree. A character-only argument therefore cannot remove that possible twist.

In the nonfaithful quartic-character case, the kernel involution always descends. It preserves the Calabi–Yau volume form, and its quotient is nonuniruled. Descending that involution alone does not enter the uniruled-quotient theorem.

All surface invariants and freeness hypotheses concern the geometric generic surface. They do not follow from $q$ of the normal-closure threefold being zero, or from a free polarization on some other model.

## Provenance

The preceding [relative-image replacement](canonical-orbit-moduli-descent.md) already constructs an actual lower field when the generic canonical image has suitable degree and is uniruled. The [numerical image theorem](relative-surface-image-descent.md) supplies such image geometry in its stated numerical sectors. Those results do not automatically descend the geometric deck group when the generic map has degree greater than two.

The boundedness implications here are the inherited [finite birational quotient theorem](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md#result) and [bounded generic canonical-volume theorem](generic-fibre-support-production.md#result), with their recorded review status. The new steps are the character-rigidity descent, the cyclic-quartic Lefschetz alternative, and the exact limitation on the Klein-four graded character. No isolated surface or Calabi–Yau example is constructed.

## The scalar canonical character

Work over an algebraic closure $\bar k$. Every deck transformation of the canonical map acts on the minimal general-type surface and its canonical sections. It fixes the canonical image pointwise. That image is irreducible and nondegenerate in $\mathbf P(H^0(K_S)^*)$.

A finite-order linear transformation fixing every point of an irreducible nondegenerate projective variety is scalar: its projective fixed locus is the union of its projectivized eigenspaces, so the image lies in one eigenspace, and nondegeneracy makes that eigenspace the entire space. Hence the deck action is the character $\chi$ above.

This character is nontrivial. If it were trivial, a nonzero canonical form would be invariant under all of $D$ and would descend to a regular canonical form on a smooth model of the quotient. Invariant top forms have this descent property for a finite quotient of a smooth surface: locally invariance supplies the required ramification zero, and quotient singularities are rational. The quotient is birational to the uniruled canonical image, whose geometric genus is zero. This is a contradiction.

The nontriviality argument uses the geometric uniruledness hypothesis. A geometric canonical cover onto a general-type image can instead have trivial canonical character, and is not included in the conclusion.

## Character rigidity over the base field

Let $\Gamma=\operatorname{Gal}(\bar k/k)$. Because the complete canonical map is defined over $k$, conjugation by $\Gamma$ preserves its geometric deck group. For $\sigma\in\Gamma$ and $g\in D$, semilinear functoriality of canonical sections gives

$$
\chi(\sigma g\sigma^{-1})=\sigma(\chi(g))=\chi(g).
\tag{1}
$$

The last equality uses $\mu_{|D|}\subset\mathbf C\subset k$. Thus all roots of unity occurring in the finite character are fixed by $\Gamma$.

If $\chi$ is injective, (1) gives $\sigma g\sigma^{-1}=g$ for every $g$. The graph of each geometric deck automorphism is Galois invariant, so it descends to a birational automorphism over $k$. Equivalently, its automorphism of $F\bar k$ preserves $F$ and fixes $k$. The descended group still has order $|D|$.

Let $R\subset F$ be the generic canonical image field, retaining $k$. The actual extension has degree $|D|$, and the descended group fixes $R$, so

$$
\boxed{F^D=R,\qquad [F:R]=|D|.}
\tag{2}
$$

The geometric generic surface of a projective model of $R$ is uniruled; its covering rational curves spread over a finite base extension and show that the total threefold is uniruled. The inherited quotient theorem now gives the claimed uniform Hodge bound for $X$.

For a cyclic group of prime order, every nontrivial character is faithful. This proves the cubic case without assuming that a geometric generator already acts over $k$. It also proves the stated prime-degree extension. For $C_4$, the same proof applies when the character has order four.

## A cyclic quartic cover with free canonical source

Assume now $D=\langle g\rangle\simeq C_4$ and $|K_S|$ is base-point-free. Put $p=p_g(S)$ and $q=q(S)$. Since the canonical image is a surface, $p\ge3$.

Suppose the nontrivial character $\chi$ has order two. Then $g$ acts as $-1$ on all canonical sections. At every fixed point of $g$, evaluation from the generated canonical system is nonzero and equivariant, so

$$
\det(dg)=-1.
\tag{3}
$$

There can be no fixed curve. At a general point of a fixed curve, the tangent eigenvalues would be $(1,-1)$ by (3), making the derivative of $g^2$ the identity. Finite-order analytic linearization would then make $g^2$ the identity locally and hence globally, contrary to the order of $g$.

At an isolated fixed point, the only possible tangent eigenvalue pairs are

$$
(i,i)\qquad\text{or}\qquad(-i,-i).
$$

Their local contributions to the holomorphic Lefschetz number of $\mathcal O_S$ are respectively $i/2$ and $-i/2$. Thus the sum of all local contributions is purely imaginary, also allowing an empty fixed locus.

On the other hand, Serre duality gives

$$
L(g,\mathcal O_S)=1-\operatorname{Tr}(g\mid H^1(\mathcal O_S))-p.
\tag{4}
$$

Its real part must vanish. Every eigenvalue on $H^1(\mathcal O_S)$ has absolute value one, so

$$
\operatorname{Re}\operatorname{Tr}(g\mid H^1(\mathcal O_S))=1-p,
\qquad q\ge p-1.
$$

Consequently

$$
\boxed{\chi(\mathcal O_S)=1-q+p\le2,
\qquad K_S^2\le9\chi(\mathcal O_S)\le18.}
\tag{4a}
$$

The last inequality is Bogomolov–Miyaoka–Yau on the geometric minimal surface. The isolated fixed-point formula used here is the classical [Atiyah–Bott holomorphic Lefschetz formula](https://annals.math.princeton.edu/1967/86-2/p07).

If $\chi(\mathcal O_S)\ge3$, the character therefore has order four and character rigidity descends the entire group. This includes $q(S)=0$, since then $\chi(\mathcal O_S)=p+1\ge4$. In the remaining branch, (4a) bounds the intrinsic canonical volume of the generic surface by eighteen, so [the bounded-generic-volume theorem](generic-fibre-support-production.md#result) bounds $X$ without needing descent of the generator. This proves item 2 for every irregularity.

Base-point-freeness is used exactly in (3); fixed points in the canonical base locus would not satisfy that evaluation argument. No assertion is made that the generator descends in the small-volume branch.

## The remaining quartic twist

Suppose $D=C_4$ and $\chi(g)=-1$. The automorphisms of $D$ preserving $\chi$ are the identity and inversion. Therefore the Galois action on the deck group can only send $g$ to $g^{-1}$. The element $g^2$ is fixed and descends automatically.

For any $m\ge1$, the semilinear action on $H^0(S,mK_S)$ preserves the pluricanonical trace. Consequently

$$
\operatorname{Tr}(g\mid H^0(mK_S))
\ne\operatorname{Tr}(g^{-1}\mid H^0(mK_S))
\tag{5}
$$

for one $m$ rules out inversion monodromy and descends all of $D$.

Now suppose $D=C_2^2$. Write $\ker\chi=\{1,a\}$ and denote the other two involutions by $b,c$. The only nonidentity automorphism of $D$ preserving $\chi$ exchanges $b,c$ and fixes $a$. Thus $a$ always descends, and the condition

$$
\operatorname{Tr}(b\mid H^0(mK_S))
\ne\operatorname{Tr}(c\mid H^0(mK_S))
\tag{6}
$$

for one $m$ forces full descent. When this occurs, the whole descended group has the uniruled canonical image as quotient, so the Hodge bound applies. Conditions (5) and (6) are sufficient tests on the actual graded canonical representation; no bounded degree at which an asymmetry must occur is asserted.

## Why the kernel involution is insufficient

In either nonfaithful quartic case, the automatically descended kernel involution acts trivially on all relative canonical forms and fixes the base field $k$. Write the global Calabi–Yau form over the generic base point as a base differential wedged with a nonzero relative canonical form. The kernel involution therefore fixes $\Omega_X$.

The inherited finite birational regularization gives a terminal Gorenstein $K$-trivial model carrying this action regularly. A volume-preserving involution cannot fix a divisor pointwise: at its smooth generic point, the normal eigenvalue would be $-1$, making the volume eigenvalue $-1$. Hence its quotient is quasi-étale. The invariant volume form descends with zero divisor, so the quotient canonical divisor is Cartier and trivial. The finite discrepancy formula gives klt singularities, and Cartier integrality makes them canonical.

A resolution of this quotient has Kodaira dimension zero. In particular the quotient is nonuniruled. One may also see the latter conclusion directly from the descended nonzero holomorphic three-form on a smooth quotient model.

Thus the always-descended involution in the character kernel is specifically outside the uniruled-quotient criterion. This does not prevent the quotient by the entire group from being uniruled when full descent is established.

## The regular free Klein-four character remains symmetric

Assume $D=C_2^2$, $q(S)=0$, and free $|K_S|$. Keep $p=p_g(S)\ge3$. Each of $b,c$ acts as $-1$ on canonical sections. At a fixed point, equivariant evaluation forces determinant $-1$. An isolated fixed point of an involution on a smooth surface has tangent eigenvalues $(-1,-1)$ and determinant $+1$, so there are no isolated fixed points of $b$ or $c$.

For $t\in\{b,c\}$, let $R_t$ be its fixed-curve divisor. The holomorphic Lefschetz–Riemann–Roch formula gives

$$
L(t,\mathcal O_S)=-\frac14K_SR_t=1-p,
\qquad
K_SR_t=4(p-1).
\tag{7}
$$

For transparency, a fixed curve $C$ contributes

$$
\frac{1-g(C)}2+\frac{C^2}4=-\frac14K_SC
$$

by adjunction. For $mK_S$, its contribution is

$$
(-1)^m\left(\frac{1-g(C)}2+\frac{C^2}4+
\frac m2K_SC\right)
=(-1)^m\frac{2m-1}{4}K_SC.
$$

These are the fixed-curve terms of the classical equivariant index formula; see [Atiyah–Singer, *The Index of Elliptic Operators III*](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf). Summing and using (7) gives

$$
L(t,mK_S)=(-1)^m(2m-1)(p-1).
$$

For $m\ge2$, Kawamata–Viehweg vanishing on the minimal general-type surface removes higher cohomology. Therefore

$$
\boxed{\operatorname{Tr}(b\mid H^0(mK_S))
=\operatorname{Tr}(c\mid H^0(mK_S))
=(-1)^m(2m-1)(p-1),\quad m\ge2.}
\tag{8}
$$

The traces also agree in degrees zero and one, where they are $1$ and $-p$ respectively. Thus the entire graded character is invariant under the possible swap of $b,c$ in this scope. This equality does **not** prove that a geometric swap or a nontrivial field twist exists. It proves that pluricanonical characters alone cannot exclude that possible monodromy.

## The dihedral quartic intermediate field

For completeness, a non-Galois quartic extension with geometric normal-closure group $D_8$ has a unique nonidentity geometric deck automorphism: with a point stabilizer $J\simeq C_2$, the deck group is $N_{D_8}(J)/J\simeq C_2$. Its uniqueness makes that involution Galois invariant, so it descends over $k$.

This produces an intermediate field $F^\iota$ of index two, but does not identify it with the original canonical image field, which has index four. If $\iota$ acts trivially on the canonical forms, the preceding argument proves its threefold quotient nonuniruled. If it acts by $-1$, only the vanishing of invariant canonical forms follows; that vanishing does not imply uniruledness. No replacement by a degree-two rationally connected field is claimed from the normalizer calculation alone.

## Remaining scope

The bounded sectors proved here retain geometric uniruledness of the canonical image. The character argument then removes the field-of-definition obstruction for cyclic cubic covers, faithful cyclic quartic covers, and the stated trace-asymmetric quartic covers. The free-canonical cyclic-quartic case needs no trace test: a nonfaithful character gives the independent generic-volume bound (4a).

Non-Galois cubic maps, general dihedral quartic maps, and the possible Klein-four twist with symmetric graded character remain outside these deductions. A canonical map birational onto its image supplies no nontrivial deck group. None of these residual alternatives is asserted to occur for every Calabi–Yau source, and no universal production theorem is proved.
