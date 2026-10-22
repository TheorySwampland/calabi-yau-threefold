# Jet-center incidence and multiplicity propagation

Date: 2026-10-22. Status: new deductions with full arguments below, pending independent review. The main result is a scalar section-multiplicity bound on every rank-one threefold in the target class, conditional only on the accepted moving-jet input already used in [accepted-semiampleness-polarization-gap.md](accepted-semiampleness-polarization-gap.md). No absolute primitive-volume or Hodge bound is obtained.

Continuation update: [curve-center propagation](curve-center-multiplicity.md) now proves $\mu(L;x)\leq3e$ for every covering family of degree $e$, without a genus or quasi-finiteness assumption, and closes the genus-two exceptional alternative below. It improves the scalar estimate to $\mu\leq\max\{v+6,rv\}$, where $v=(L^3)^{1/3}$ and $r(r-1)^2=108$, $r>1$. The earlier propagation and conditional reduction remain valid.

## Result

Let $X$ be a smooth projective strict Calabi–Yau threefold with $\rho(X)=1$. Let $L$ be its primitive ample numerical generator, and put $d=L^3$. At a very general point $x$ define

\[
 \mu(L;x)=\sup_{k\geq1,\ 0\ne s\in H^0(X,kL)}
 \frac{\operatorname{ord}_x(s)}k.
\]

Then

\[
 \boxed{\mu(L;x)\leq7d^{1/3}.}
\tag{1}
\]

The additional input that closes the former elliptic alternative is propagation of section multiplicity along a chain of complete normalized curves. It does not assert that a covering elliptic family has a unique member through a general point. Multiple evaluation remains allowed, as in [elliptic-cover-degree-volume.md](elliptic-cover-degree-volume.md).

A more general statement explains the mechanism. Suppose $X$ is a smooth projective $n$-fold of Picard number one and a covering family admits a diagram

\[
 Y\xrightarrow{p}X,\qquad q:Y\longrightarrow T,
 \qquad\dim T=n-1,
\tag{2}
\]

where $T,Y$ are smooth, $q$ is smooth and proper with connected curve fibres, $p$ is dominant and quasi-finite, and $p|_{E_t}:E_t=q^{-1}(t)\to C_t$ is the normalization of its integral image. For any ample line bundle $A$ on $X$, set $e=A\cdot C_t$. Then

\[
 \boxed{\mu(A;x)\leq ne.}
\tag{3}
\]

The family may be restricted to a nonempty parameter open before imposing these hypotheses. The curves remain complete because the restriction is on the parameter, not on the individual fibres.

## Point multiplicity along a complete fibre

**Lemma.** Let $E$ be a smooth connected projective curve embedded in a smooth variety $Y$, with trivial normal bundle. Let $B$ be a line bundle on a neighbourhood of $E$, with $b=\deg(B|_E)\geq0$, and let $s$ be a nonzero section there. If $a\in E$, then

\[
 \operatorname{ord}_E(s)\geq\operatorname{ord}_a(s)-b.
\tag{4}
\]

Here the left side is generic order along $E$. If the right side is negative, the assertion is simply the trivial lower bound.

**Proof.** Put $r=\operatorname{ord}_E(s)$. The first nonzero normal coefficient is a nonzero section

\[
 \overline s\in
 H^0\!\left(E,B|_E\otimes\operatorname{Sym}^rN^*_{E/Y}\right).
\]

The triviality of the normal bundle identifies this with a tuple of sections of the degree-$b$ line bundle $B|_E$. If $m=\operatorname{ord}_a(s)$, every component of this tuple vanishes at $a$ to order at least $m-r$: locally it is the coefficient of a normal monomial of degree $r$. A nonzero section of a degree-$b$ line bundle on a smooth projective curve has vanishing order at most $b$. Hence $m-r\leq b$, proving (4).

The leading coefficient is globally defined: the graded pieces of the ideal of the smooth embedding are $\operatorname{Sym}^rN^*_{E/Y}$, and generic vanishing of a coefficient implies its vanishing on the whole curve. This also justifies using generic order in (4). $\square$

Apply the lemma to a fibre $E_t$ in (2). Its normal bundle is trivial because $q$ is smooth. For $s\in H^0(X,kA)$, the line bundle $p^*(kA)|_{E_t}$ has degree $ke$. Pullback under any morphism cannot lower the order at a point. After discarding parameters whose entire fibre is in the ramification locus, $p$ is unramified at the generic point of every remaining fibre. Thus (4) gives

\[
 \operatorname{mult}_{C_t}(s)
 \geq\operatorname{ord}_x(s)-ke
 \qquad(x\in C_t).
\tag{5}
\]

For a possibly singular image, the generic multiplicity in (5) is interpreted at its smooth generic point. The resulting lower bound for point multiplicity holds at every point of $C_t$, since the locus where a section has multiplicity at least a fixed integer is closed. Neither embedded smoothness of the image nor unramifiedness at the chosen junction point is required.

Iterating (5), a chain of $r$ members carries point multiplicity $m$ at its start to multiplicity at least $m-rke$ at its end.

## Three links and Picard number one

The relevant primary chain theorem is [Kollár, *The Lefschetz Property for Families of Curves*, §12, PDF p. 6](https://cims.nyu.edu/~tschinke/books/montreal13/submitted/kollar.pdf#page=6). For an open evaluation morphism, generic chain connectivity is characterized by absence of a positive-dimensional rational quotient constant on the general members. If the family is generically chain connecting, its chain endpoint map is dominant for every length at least $\dim X$. The paragraph cites *Rational Curves on Algebraic Varieties*, IV.4.13. The evaluation fibres need not be irreducible for this open-map chain-length statement; no such condition is imposed here.

We check both hypotheses for (2), including the restriction to good complete fibres. A dominant quasi-finite morphism between smooth varieties of equal dimension is flat by [miracle flatness, Stacks Lemma 10.128.1](https://stacks.math.columbia.edu/tag/00R4), hence open. Set $U=p(Y)$, an open subset of $X$; evaluation onto $U$ is surjective and open.

Every general $C_t$ avoids any fixed codimension-at-least-two closed subset $Z\subset X$. Indeed, quasi-finiteness gives

\[
 \dim p^{-1}(Z)\leq n-2<\dim T.
\]

Properness of $q$ makes $q(p^{-1}(Z))$ closed, so it is a proper subset of $T$.

If there were a positive-dimensional rational quotient $f:X\dashrightarrow B$ constant on the general $C_t$, choose a projective model of $B$. Its indeterminacy locus in the smooth $X$ has codimension at least two. A general $C_t$ avoids that locus. Pulling a general ample divisor on $B$ back to the domain of $f$ and taking its closure gives a nonzero effective Cartier divisor $D$ on $X$ with

\[
 D\cdot C_t=0.
\]

Since $\rho(X)=1$, a nonzero effective divisor is numerically a positive multiple of an ample class, contradicting this equality. Therefore the good family is generically chain connecting on $U$.

Kollár's chain theorem now gives a dominant endpoint map for chains of length $n$ consisting entirely of the good normalized members in (2). For a general starting point $x$, their endpoints are dense in $X$. If a nonzero section of $kA$ had order $m>nke$ at $x$, propagation would make it vanish at every endpoint, hence on a dense subset of $X$, a contradiction. This proves (3). Taking the common very general locus for the countably many spaces of sections yields the asserted quantifier for $\mu$.

This argument never uses a chain containing a singular normalization or a rational degeneration. The rational-quotient obstruction and the chain theorem are applied after the parameter has been restricted to the good complete fibres.

## Elliptic family and the scalar bound

For a covering family of curves of geometric genus one on a smooth projective variety with numerically trivial canonical bundle, take an $(n-1)$-dimensional covering subfamily and its normalized universal graph. The proof of [Lazić–Peternell, *Maps from K-trivial varieties and connectedness problems*, Proposition 5.2, published p. 486](https://www.numdam.org/item/10.5802/ahl.38.pdf#page=14) shows that evaluation is étale in a neighbourhood of a general smooth normalization fibre. Shrinking the parameter gives (2), even if the image curves are singular. Consequently every such elliptic family on a Picard-one $X$ satisfies

\[
 \mu(A;x)\leq n(A\cdot C).
\tag{6}
\]

In dimension three, [the accepted moving-jet deduction](accepted-semiampleness-polarization-gap.md) says that $\mu(L;x)>7d^{1/3}$ would produce an elliptic covering family with

\[
 L\cdot C<d^{1/3}.
\]

But (6) would then give

\[
 \mu(L;x)\leq3(L\cdot C)<3d^{1/3},
\]

a contradiction. This proves (1). It strengthens the former conditional scalar bound by excluding the elliptic alternative through multiplicity propagation, while retaining the existence of other elliptic covering families.

A further consequence for any elliptic covering family is the weaker but general degree–volume estimate

\[
 (A^n)^{1/n}\leq\mu(A;x)\leq n(A\cdot C),
 \qquad
 \boxed{A^n\leq n^n(A\cdot C)^n.}
\tag{7}
\]

The first inequality is the asymptotic point-jet dimension count. The factor $n^n$ is essential to the present argument; it does not reinstate the false coefficient-one inequality discussed in the previous elliptic-cover note. A uniform upper bound for the degree of an elliptic covering member would therefore suffice to bound the least ample volume within that subclass. No such degree bound is supplied here.

## What the jet kernel does and does not select

There is an elementary trapping property. If a complete integral curve $C$ passes through a smooth point $x$ of its image and $A\cdot C=e$, then every section of $kA$ with order at least $m>ke$ at $x$ vanishes along $C$. Otherwise its restriction to the normalization would be a nonzero section of degree $ke$ with a zero of larger order.

Thus all low-degree covering members through a marked point can lie simultaneously in the full high-jet base locus. The accepted common-component construction and ordinary-power containment do not by themselves select a unique incident member. Its finite parameter extension may retain several such choices. The proof above avoids a uniqueness claim: it uses every available good member to propagate vanishing and the open-evaluation chain theorem to reach a dense set.

## The genus-two reduction and follow-up

The following intermediate reduction isolated the non-quasi-finite genus-two case. Its point and curve exceptional images have since both been excluded under the high-jet hypothesis by [curve-center-multiplicity.md](curve-center-multiplicity.md). The conditional Jacobian calculation is retained as part of that reduction.

More precisely, assume $d\geq2$ and

\[
 \mu(L;x)>\left(1+\frac6{\sqrt[3]2}\right)d^{1/3}.
\tag{8}
\]

The accepted moving-jet deduction produces a covering family with geometric genus at most two and

\[
 e=L\cdot C<2^{2/3}d^{1/3}.
\tag{9}
\]

If its normalized evaluation were quasi-finite along its complete general normalization fibre, (3) would give

\[
 \mu(L;x)\leq3e
 <3\cdot2^{2/3}d^{1/3}
 =\frac6{\sqrt[3]2}d^{1/3},
\]

contradicting (8). The general normalization must therefore have genus two, and a generically finite normalized evaluation has a non-quasi-finite locus meeting its general fibre. After resolving the universal graph and shrinking the smooth parameter, this entails a horizontal exceptional divisor: a codimension-two subset of the total threefold cannot dominate the two-dimensional parameter.

There is an exact canonical budget for this remaining locus. On the smooth universal model let $R$ be the effective Jacobian divisor of the generically finite evaluation $p:Y\to X$. Since $K_X\sim0$,

\[
 K_Y=p^*K_X+R\sim R,
 \qquad R\cdot E=2g(E)-2=2
\tag{10}
\]

for a general smooth genus-two fibre $E$ of $q$. Write $R=\sum a_jR_j$. Vertical components miss a general fibre, while each horizontal component has positive integral intersection. Every horizontal exceptional divisor is among these Jacobian components. Consequently its nonzero total contribution satisfies

\[
 1\leq\sum_{R_j\text{ horizontal exceptional}}a_j(R_j\cdot E)\leq2.
\tag{11}
\]

The residual alternative is therefore more specific than an arbitrary genus-two covering: its normalized universal evaluation must have a horizontal exceptional divisor, with total weighted fibre intersection at most two. Finite ramification alone cannot supply the escape, because a quasi-finite evaluation still satisfies (3).

The budget also distinguishes the dimension of its image. If an exceptional divisor $D$ maps to a centre of codimension $c$ in the smooth $X$, its Jacobian coefficient is at least $c-1$. At the generic point of the centre choose $c$ normal parameters whose pullbacks vanish along $D$. In their exterior differential product at most one factor can contribute the differential of a local equation of $D$, so its vanishing order is at least the sum of these $c$ positive orders minus one, hence at least $c-1$.

Consequently a horizontal divisor with point image has coefficient at least two. In the genus-two situation it must have coefficient exactly two and $D\cdot E=1$, and it consumes the whole horizontal Jacobian budget. There is then no other horizontal ramification component. A divisor with curve image has coefficient at least one, and all such contributions are constrained by (11). No classification of the corresponding valuations or assertion that they are ordinary blowups is made.

The subsequent [point-image argument](genus-two-point-evaluation.md) and [curve-image argument](curve-center-multiplicity.md) exclude this configuration under (8)–(9), without classifying its valuations. Equation (11) remains a valid conditional intersection calculation; it is no longer an unresolved branch of the high-jet argument.

## Remaining scope

Both the scalar estimate (1) and its [optimized follow-up](curve-center-multiplicity.md) are uniform only after division by $d^{1/3}$. The ordinary volume lower bound for $\mu$ has exactly the same scale, so these inequalities leave $d$ unbounded. The elliptic and genus-two high-jet alternatives are now closed; an absolute primitive-volume or Hodge-sum bound remains unproved.
