# Relative canonical images that replace the lower field

Date: 2026-10-28. Status: new exact field-replacement deduction and generic-surface application, with the hyperelliptic curve consequence inherited from the preceding batch; pending separate mathematical review. The construction produces an actual replacement subfield of the Calabi–Yau function field. The unrestricted existence of a useful relative canonical image remains open.

## Provenance

The completed batch at commit `d8741b3` already contains [covering-family-production.md](covering-family-production.md), whose Result proves uniform Hodge boundedness for the full strict class with a hyperelliptic rational curve fibration. It also gives the canonical-pencil degree $2g-2$ and the stated prime-gonality production bound. Those are inherited results, not new consequences claimed here; their proofs have not been re-audited.

The additional content below is the exact canonical-orbit replacement $R=K_mC^H$, its degree preservation and reduction of the optimized covering degree, and the application to a generic **general-type surface** with a quadratic uniruled canonical image. The surface application is not in the compared covering-curve result. The bound $36$ used later is classical, and is credited separately. This is a comparison with the named preceding result, not a literature-priority claim.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $K\subset F$ have degree $e$ and a rationally connected smooth projective model. Let $L/K$ be the normal closure, with groups $G=\operatorname{Gal}(L/K)$ and $H=\operatorname{Gal}(L/F)$.

Assume that the canonical-orbit representation is projectively faithful, and let $T$ be its connected Stein base, with $r=\dim T\in\{1,2\}$. This faithfulness holds for a primitive non-Galois extension by [the canonical representation result](normal-closure-canonical-representation.md#primitive-monodromy-gives-projective-faithfulness). Write

$$
C=\mathbf C(T),\qquad A=C^G,\qquad B=C^H.
$$

Suppose that the geometric generic fiber of the rational map defined by $A\subset K$ admits a generically finite rational map of degree $d$, defined over $A$, with geometrically uniruled image. Let $K_m\subset K$ denote the image field, including $A$. The subscript is appropriate when the map is a complete pluricanonical map; the field argument applies to any such $A$-defined map. Then

$$
\boxed{R=K_mB\subset F,\qquad [F:R]=d,\qquad
R\text{ has an uniruled projective model}.}
\tag{1}
$$

There are two consequences.

* If $d<e$, this is a genuine degree reduction. For finite $\pi_1(X)$, the inherited Kollár–Larsen reduction makes the new target rationally connected. The infinite-fundamental-group source class is already Hodge bounded.
* If $d=2$, the extension $F/R$ is Galois and gives an actual birational involution of $X$ with uniruled quotient. The inherited [birational quotient theorem](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md#result) gives a uniform Hodge bound for all these $X$. The new extension has normal closure $F$ itself, whose canonical volume is zero.

Two intrinsic applications need no extra descent hypothesis on a geometric automorphism.

1. If $r=2$ and the smooth geometric generic curve of $X\dashrightarrow T/H$ is hyperelliptic, its hyperelliptic involution gives (1) with $d=2$. In particular the entire genus-two case is Hodge bounded, independently of the original degree, the horizontal fixed support, and the variation of the family.
2. If $r=1$ and a complete pluricanonical map of the generic surface has degree two and geometrically uniruled image, that map gives (1) with $d=2$.

The quotient boundedness mechanism is inherited. The new step here is constructing the quadratic quotient, or a lower-degree subfield, from the generic fiber of the canonical-orbit map. No smooth extension of that rational map over its base locus is assumed.

## The original extension is itself a base change

Projective faithfulness makes the action of $G$ on $C$ faithful. Galois theory in $L/K$ gives

$$
\operatorname{Gal}(L/KC)=\ker(G\to\operatorname{Aut}C)=1.
$$

Consequently

$$
\boxed{L=KC,\qquad K\cap C=A.}
\tag{2}
$$

The finite extension $C/A$ is Galois with group $G$. Since $[KC:K]=|G|=[C:A]$, the fields $K$ and $C$ are linearly disjoint over $A$. Taking $H$-invariants yields

$$
\boxed{F=KB,\qquad K\cap B=A,\qquad [B:A]=e.}
\tag{3}
$$

Thus the original map from $X$ to a model of $K$ is the generic base change of the degree-$e$ map $T/H\to T/G$. This strengthens the already recorded identity $L=FC$.

The extension $K/A$ is regular. Indeed, the connected Stein construction makes $C$ algebraically closed in $L$. If $a\in K$ is algebraic over $A$, it is algebraic over $C$, hence belongs to $C$; equation (2) then puts it in $A$. Characteristic zero supplies separability. The same argument makes $F/B$ regular. In particular the geometric generic fibers used below are integral.

If $F/K$ is primitive, the base extension $B/A$ is primitive as well. A proper intermediate field $A\subsetneq B'\subsetneq B$ would give $K\subsetneq KB'\subsetneq F$ with the same intermediate degrees, by linear disjointness. A factorization of a coarse moduli map is not, by itself, such an intermediate field.

## Degree is preserved by the finite base change

Take a smooth projective model $S_\eta$ of the regular field extension $K/A$. Let

$$
\varphi_m:S_\eta\dashrightarrow Z_m
$$

be an $A$-defined generically finite map of degree $d$, and let $K_m=A(Z_m)\subset K$. Then $[K:K_m]=d$.

For a complete pluricanonical map, this construction commutes with field extension: the spaces of pluricanonical sections of a smooth proper variety commute with extension of its field of definition, and the subfield generated by their ratios base changes accordingly. Thus the corresponding generic image for $F/B$ has field $R=K_mB$.

Because $K/A$ is regular and $B/A$ is finite, both $K\otimes_A B$ and $K_m\otimes_A B$ are fields, identified with $F$ and $R$ respectively. Associativity gives

$$
K\otimes_{K_m}R
\simeq K\otimes_{K_m}(K_m\otimes_A B)
\simeq K\otimes_A B=F.
\tag{4}
$$

The left side has dimension $d$ over $R$. This proves $[F:R]=d$ with no lost degree after base change.

If $Z_m$ is geometrically uniruled, so is its base change to $B$. A projective model of $R$ is then uniruled: a dominating family of rational curves on the geometric generic fiber is defined after a finite extension of $B$, spreads to an open part of a finite base cover, and supplies a dominating family of rational curves on that total space. Its generically finite image in the original total space is still covering. This proves (1).

In this situation $d\ne1$: otherwise $R=F$ would make the Calabi–Yau source uniruled.

When $d<e$ and $F/K$ is primitive, the fields $R$ and $K$ are incomparable. If $R\subset K$, then $[F:R]\ge e$. If $K\subset R$, primitivity would force $R=K$ or $R=F$, neither compatible with $1<d<e$. The replacement is therefore an actual different rational map, not a factorization already excluded by primitivity.

## The rational-connectedness scope

Geometric uniruledness of the generic image only proves uniruledness of the new threefold target directly. For finite $\pi_1(X)$, rational connectedness follows from the same argument used in [the inherited quotient regularization](../../calabi-yau-threefold-hodge-bounds/work/birational-quotient-regularization.md#from-uniruledness-to-rational-connectedness).

Pass to the finite étale simply connected Calabi–Yau cover $\widetilde X\to X$, and compose its rational map to the new target with the latter's maximal rationally connected fibration. Its nonuniruled base has dimension less than three. The Kollár–Larsen factorization theorem used in that inherited argument would require a nontrivial direct Calabi–Yau factor of $\widetilde X$. There is none in dimension three: a nontrivial product would have a one-dimensional factor, contradicting simple connectedness. The maximal rationally connected base is therefore a point.

For infinite $\pi_1(X)$, the inherited finite étale product-cover reduction already bounds the Hodge numbers, so degree optimization may be restricted to the finite-fundamental-group class. For the quadratic conclusion below, the inherited uniruled-quotient theorem already covers all strict $X$ and no separate rational-connectedness conversion is needed.

## A quadratic generic map gives a global birational involution

More generally, let $B\subset F$ be any regular subfield defining a rational map from $X$ with positive-dimensional generic fiber. Suppose that generic fiber has a degree-two map, defined over $B$, with geometrically uniruled image. Let $R$ be the resulting image field. Then $[F:R]=2$ in characteristic zero, so it is Galois. Its nonidentity field automorphism defines

$$
\iota\in\operatorname{Bir}(X),\qquad\iota^2=1,
\qquad F^{\langle\iota\rangle}=R.
\tag{5}
$$

The quotient field has an uniruled projective model by the generic-fiber argument above. The finite birational quotient theorem applies to this actual group action and supplies the Hodge bound.

This construction tolerates every horizontal exceptional divisor of the original rational map. It uses a function-field involution and the already established regularization theorem, not an assertion that the hyperelliptic or canonical map extends to a morphism on the original smooth $X$.

The replacement also changes the normal-closure invariant concretely. The normal closure of $F/R$ is $F$, so

$$
\kappa(F)=0,\qquad\operatorname{vol}(F)=0.
\tag{6}
$$

Thus a general-type normal closure for the original degree-$e$ map is replaced by a zero-volume closure. No comparison theorem for canonical volumes of arbitrary unrelated extensions is used.

## Inherited hyperelliptic generic curve

Suppose the geometric generic fiber of $X\dashrightarrow T/H$ is a smooth curve of genus at least two and is hyperelliptic. Its hyperelliptic involution is unique over an algebraic closure of $B$, hence invariant under the absolute Galois action and defined over $B$. Its quotient is geometrically a projective line, although it may initially be a nonsplit genus-zero curve over $B$.

The complete canonical map supplies the same quadratic image intrinsically. Formation of that map commutes with $A\subset B$, so in the canonical-orbit setting its image is exactly $R=K_1B$ from (1). Every curve of genus two belongs to this case: its canonical system has dimension one, degree two, and no base point, and therefore gives the required double cover of a genus-zero curve.

No isotriviality assumption is involved. Hyperellipticity at the geometric generic point, even in a varying family, supplies the unique involution and therefore the bounded sector already established in [the inherited covering-family result](covering-family-production.md#result). Here it also identifies the exact replacement field in (1).

Consequently, outside the inherited bounded quotient class, a general-type generic curve in the projectively faithful canonical-orbit setting is geometrically nonhyperelliptic and has genus at least three. Its complete canonical map is birational, so that particular relative image produces $R=F$ rather than a lower-degree target.

## A quadratic canonical image of the generic surface

Suppose $r=1$. The geometric generic fiber is a surface of general type in the remaining general-type normal-closure branch. If its complete canonical map, or any specified complete pluricanonical map, is generically finite of degree two and has geometrically uniruled image, it is defined over $B$ and yields the quadratic extension in (5).

The image must be geometrically uniruled. A degree-two canonical map onto a surface of general type does not give the uniruled quotient required by the inherited theorem. Likewise, a geometric involution chosen only after an uncontrolled field extension cannot be substituted for the $B$-defined map; the complete canonical construction avoids that descent issue.

For a generically finite complete canonical map of degree $d$ onto a geometrically uniruled surface, the same construction gives degree $d$ and reduces the original degree whenever $d<e$. One also has the classical bound $d\le36$. On a smooth minimal surface, with geometric genus $p_g\ge3$, the moving canonical system gives

$$
d(p_g-2)\le K^2\le9\chi(\mathcal O)\le9(p_g+1),
$$

and hence $d\le36$. The displayed proof is recalled in [Lai–Yeung, Proposition 1.1](https://www.math.purdue.edu/~yeungs/papers/surface-max-deg-TJM.pdf). The inequality applies to the geometric generic surface by spreading the finite geometric data to characteristic-zero closed fibers. Thus, in this stated canonical-image branch, an original degree $e>36$ always admits an actual smaller uniruled-target degree. This does not establish boundedness of the residual degrees from three through thirty-six.

## What the moduli map does and does not change

The generic fiber of $F/B$ is the base change of the generic fiber of $K/A$. Therefore a coarse moduli map for its canonical model, whenever defined on a family open set, is pulled back from the corresponding map over a model of $A$. Its function field is a subfield of $A\subset K$. Isotriviality makes this moduli image a point; maximal variation increases its transcendence degree inside $A$. Neither operation by itself adds an element of $F\setminus K$ or gives an intermediate field between $K$ and $F$.

The full relative canonical ring likewise preserves the generic function field: a sufficiently divisible pluricanonical map of a general-type generic fiber is birational. Its full image field is $K$, and after base change it is $F$. The useful step in (1) comes from a particular lower-degree image with uniruled geometry, not merely from replacing a family by its relative canonical model.

A moduli argument could still be useful if it forced such an image or a canonically defined quadratic involution. No implication of that kind follows here from variation or isotriviality alone. The remaining generic nonhyperelliptic curve and nonquadratic surface branches still require an actual degree-lowering map, an independently bounded normalized canonical volume, or another bounded alternative.
