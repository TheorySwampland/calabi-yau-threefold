# Local triviality along a singular elliptic curve

Date: 2026-10-16. Status: new deduction from accepted tangent acyclicity and elliptic null-curve geometry, pending separate independent review.

## Result

Keep the canonical endpoint of [Reflexive cotangent duality defect](reflexive-cotangent-duality-defect.md). Its reduced singular locus consists of pairwise disjoint smooth elliptic curves $C_1,\ldots,C_s$ and isolated points. Each $C_i$ is $D$-null, by [Elliptic null curves and separation from singular points](elliptic-null-curve-separation.md). Then every point $p\in C_i$ has an analytic product neighbourhood

$$
\boxed{(Y,p)\simeq(S_i,0)\times(\Delta,0),}
\tag{1}
$$

where $S_i$ is a fixed Du Val surface singularity and $\Delta$ is a disc. In particular, the transverse ADE type is constant along each connected singular curve: there are no exceptional points with an enhanced or nonquotient transverse germ.

There is a projective crepant partial resolution

$$
h:Y^{\sharp}\longrightarrow Y
\tag{2}
$$

that resolves the entire positive-dimensional singular locus and is an isomorphism near every isolated singular point. It satisfies

$$
\boxed{e(Y^{\sharp})=e(Y).}
\tag{3}
$$

The possible nonquotient singularities are therefore confined to the remaining isolated points, whose first-order deformation spaces already vanish. No classification of those points is claimed.

## Tangent restriction

Fix one singular elliptic component $C$ and put $L=\mathcal O_C(D)$. The completed duality argument gives

$$
H^1(Y,\mathcal T_Y(mD))=0\qquad(m\gg0),
\tag{4}
$$

using $\mathcal T_Y\simeq\Omega_Y^{[2]}$. For the inclusion $i:C\hookrightarrow Y$, let $K$ be the coherent kernel of $\mathcal T_Y\to i_*i^*\mathcal T_Y$. Cohomological $1$-ampleness kills $H^2(Y,K(mD))$ for large $m$. The restriction sequence and (4) therefore yield

$$
H^1(C,i^*\mathcal T_Y\otimes L^m)=0\qquad(m\gg0).
\tag{5}
$$

This also holds for every coherent quotient of $i^*\mathcal T_Y$, because a coherent kernel on a curve has no second cohomology.

Every local holomorphic derivation of $Y$ preserves the ideal of $C$. Here is an analytic justification that also applies at a possibly exceptional point on $C$. Embed a small germ of $Y$ into a smooth ambient space. Lift the coefficients of the derivation on ambient coordinates to obtain a holomorphic ambient vector field tangent to the defining ideal. Its local flow preserves $Y$, hence its reduced singular locus. Near $C$ there are no other singular components, so that flow preserves $C$. Differentiating proves the ideal-preservation assertion. The resulting algebraic morphism, equivalently its analytification, is

$$
\theta:i^*\mathcal T_Y\longrightarrow\mathcal T_C\simeq\mathcal O_C.
\tag{6}
$$

At a general point of $C$, the threefold is analytically a product of a Du Val surface germ with a disc, so (6) is generically surjective. The needed generic analytic product statement follows from [Greb–Kebekus–Kovács–Peternell, Proposition 9.3 and its proof in Section 9.C.4](https://sites.math.washington.edu/~kovacs/current/papers/Greb_Kebekus_Kovacs_Peternell__Differential_forms_on_log_canonical_spaces.pdf#page=27). Their klt surface factor is canonical in the present Gorenstein canonical setting, hence Du Val.

Consequently the image of (6) is $\mathcal O_C(-A)$ for an effective divisor $A$. It is a quotient of $i^*\mathcal T_Y$, so (5) implies

$$
H^1(C,\mathcal O_C(-A)\otimes L^m)=0\qquad(m\gg0).
$$

Since $C$ is elliptic and $\deg L=0$, Riemann–Roch now gives

$$
0\le h^0(C,\mathcal O_C(-A)\otimes L^m)
=-\deg A.
$$

Thus $A=0$ and

$$
\boxed{\mathcal T_Y|_C\longrightarrow\mathcal T_C
\text{ is surjective everywhere}.}
\tag{7}
$$

This use of tangent acyclicity is additional to the earlier cotangent restriction theorem.

## Integrating the tangent lift

Fix $p\in C$. Choose a local coordinate on $C$ vanishing at $p$ and extend it to a holomorphic function $t$ on $Y$. By (7), a local derivation $\delta$ can be chosen whose restriction to $C$ sends $t$ to $1$. Thus $\delta(t)$ is a unit near $p$. Replacing $\delta$ by $\delta(t)^{-1}\delta$ gives

$$
\delta(t)=1.
\tag{8}
$$

As above, lift this derivation to an ambient holomorphic vector field and take its local complex flow $\Phi_z$. The defining ideal of $Y$ is preserved, and (8) gives $t(\Phi_z(x))=t(x)+z$ on $Y$. Put $S=Y\cap\{t=0\}$. After shrinking, the map

$$
S\times\Delta\longrightarrow Y,\qquad(x,z)\longmapsto\Phi_z(x)
$$

is an analytic isomorphism, with inverse $y\mapsto(\Phi_{-t(y)}(y),t(y))$.

The surface germ $S$ is normal and canonical: these properties descend from a product with a smooth disc, as can also be seen by taking a resolution of $S$ and comparing discrepancies after its product with the disc. A canonical surface singularity is Du Val. This proves (1). The analytic type is locally constant along $C$, hence constant because $C$ is connected.

The argument does not construct a global product neighbourhood of the whole elliptic curve. Transition automorphisms and Dynkin-diagram monodromy may remain.

## Crepant resolution along the curve

Blow up the reduced positive-dimensional singular locus of $Y$, leaving the isolated points untouched. In each product chart (1), this is the product of the blowup of the Du Val point with the disc. Repeat with the reduced positive-dimensional singular locus of the resulting variety.

The standard Du Val point-blowup procedure terminates in its minimal crepant resolution; see [Reid, Theorem 2.1, Section 2.1, and Lemma 2.2](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf#page=6). Every remaining surface singularity after one blowup is again Du Val with a smaller ADE index. Each step in our threefold construction is therefore locally its product with a disc, is crepant, and retains the same product structure. There are finitely many original components and types, so the process terminates globally. It defines the projective morphism (2), smooth over all $C_i$ and unchanged near the isolated points.

Let $r_i$ be the rank of the ADE diagram of $S_i$. The reduced fibre over every point of $C_i$ is a tree of $r_i$ projective lines. Its Euler characteristic is $r_i+1$. The construction is analytically locally a product over $C_i$, so additivity and multiplicativity of Euler characteristic give

$$
e(h^{-1}(C_i))=(r_i+1)e(C_i)=0.
$$

Since $e(C_i)=0$ as well, replacing these strata changes no Euler characteristic. Outside their union, $h$ is an isomorphism. This proves (3).

The exceptional components determine a local system of ADE diagrams on $C_i$. Its monodromy lies in the graph automorphism group, which is trivial or cyclic of order two, except for $D_4$, where it is $S_3$. Since $\pi_1(C_i)\simeq\mathbf Z^2$, its image is abelian. An étale cover of $C_i$ of degree $1$, $2$, or $3$ therefore kills diagram monodromy. This labels the exceptional curves; it need not trivialize the full analytic neighbourhood.

## Scope

The local product conclusion needs the accepted tangent acyclicity, $1$-ampleness, and the elliptic singular-curve theorem. Maximal Cohen–Macaulayness alone was not used as a local classification criterion.

The construction removes the curve singularities without changing the Euler characteristic, but restores exceptional null divisors on the new model. It does not preserve the prime-free normalization used to formulate the endpoint, and no cohomological $1$-ampleness assertion for $h^*D$ is made. Neither the ADE ranks nor the number of isolated rigid singularities is bounded here. The remaining local classification issue is the isolated rigid canonical Gorenstein germ with a smooth crepant source.
