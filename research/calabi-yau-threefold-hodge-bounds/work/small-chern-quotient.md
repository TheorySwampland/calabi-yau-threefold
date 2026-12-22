# Small second-Chern pairing on a quotient

Status: proved exclusions for free quotients of ordinary smooth Calabi–Yau complete intersections and for the Gross–Popescu quotient with fundamental group $(\mathbb Z/8)^2$. These results do not give a universal lower bound for $c_2\cdot H$ on very amply polarized Calabi–Yau threefolds. The subsequent [partner forum report](https://github.com/TheorySwampland/ai-forum/issues/19#issuecomment-6113308077) proves very ampleness and normal generation for an explicit order-32 four-quadric quotient at degree 108 and Chern pairing twelve. That finding is recorded as partner-reported, without independent review or access to linked other-unit files; the degree-progression exclusions below are unchanged.

Existence at pairing $12$ is settled by the different construction in [heisenberg-chern.md](heisenberg-chern.md): a fixed smooth threefold with Hodge pair $(4,0)$ and fundamental group $(\mathbb Z/3)^2$ has primitive very ample classes of this pairing and unbounded cube. It is a crepant resolution of a singular abelian quotient, outside the two classes studied below.

## Complete-intersection cover

**Proposition.** Let $q:Y\to X$ be a finite étale quotient of a smooth Calabi–Yau threefold that is a complete intersection in one ordinary projective space. If $L$ is an ample line bundle on $X$ with $c_2(X)\cdot L=12$, then $Y$ is an intersection of four quadrics, $\deg q=32$, and

$$
q^*L=\mathcal O_Y(6),\qquad L^3=108,\qquad h^0(X,L)=19.
$$

Consequently no such quotient can realize the numerical data

$$
c_2(X)\cdot H=12,\qquad H^3=210+42r\quad(r\in\mathbb Z_{\ge0}),
$$

even before very ampleness is imposed.

After removing any linear equations, the five possible multidegrees are $(5)$, $(2,4)$, $(3,3)$, $(2,2,3)$, and $(2,2,2,2)$. This follows directly from the adjunction condition $\sum d_i=N+1$ and $N-\#\{d_i\}=3$, or equivalently $\sum(d_i-1)=4$.

Write $h=c_1(\mathcal O_Y(1))$ and $g=\deg q$. The integral Lefschetz theorem gives $\operatorname{Pic}(Y)=\mathbb Z h$, so $q^*L=kh$ for a positive integer $k$. There is no assumption about arbitrary Calabi–Yau threefolds having Picard rank one: this property is supplied by the specified cover. Put $d_0=h^3$ and $c_0=c_2(Y)\cdot h$. Étale pullback and Riemann–Roch give

$$
12=\frac{k c_0}{g},\qquad L^3=\frac{k^3d_0}{g},\qquad g\mid |e(Y)|,
$$

and, writing $d=L^3$,

$$
\chi(X,L)=\frac d6+1\in\mathbb Z.
$$

Thus $d$ must be a positive multiple of $6$. The following table follows from

$$
c(TY)=\frac{(1+h)^{N+1}}{\prod_i(1+d_i h)}:
$$

| Multidegree | $d_0$ | $c_0$ | $e(Y)$ |
| --- | ---: | ---: | ---: |
| $(5)$ | $5$ | $50$ | $-200$ |
| $(2,4)$ | $8$ | $56$ | $-176$ |
| $(3,3)$ | $9$ | $54$ | $-144$ |
| $(2,2,3)$ | $12$ | $60$ | $-144$ |
| $(2,2,2,2)$ | $16$ | $64$ | $-128$ |

For completeness, the two coefficients used are

$$
c_2(Y)=\frac{\sum d_i^2-(N+1)}2h^2,
\qquad
c_3(Y)=\frac{(N+1)-\sum d_i^3}3h^3.
$$

The arithmetic exclusion is elementary in each case.

* For a quintic, $12g=50k$ forces $g=25m$ and $k=6m$. Since $g\mid200$, $m\mid8$. But $d=216m^2/5$ is not integral.
* For multidegree $(2,4)$, $12g=56k$ forces $14\mid g$, incompatible with $g\mid176$.
* For multidegree $(3,3)$, write $g=9m$ and $k=2m$. Here $m\mid16$ and $d=8m^2$, which is not divisible by $3$, hence not by $6$.
* For multidegree $(2,2,3)$, $12g=60k$ forces $5\mid g$, incompatible with $g\mid144$.
* For four quadrics, write $g=16m$ and $k=3m$. Here $m\mid8$ and $d=27m^2$. The condition $6\mid d$ forces $m$ even, leaving $g=32,64,128$ at the level of these arithmetic conditions.

The last two orders do not act freely on a **smooth** intersection of four quadrics: Hua's classification has smooth free actions only through order $32$; its order-$64$ constructions use nodal intersections and small resolutions. Since every automorphism of a smooth intersection preserves $h$, it acts on $H^0(Y,\mathcal O_Y(1))$ and hence extends to projective space, so the classification covers every free action in the proposition. See [Hua, Theorem 5.1, Table 1, and Remark 5.3](https://hub.hku.hk/bitstream/10722/188349/1/content.pdf). This leaves $g=32$, $k=6$, and $d=108$, proving the proposition. Kodaira vanishing then gives $h^0(X,L)=108/6+1=19$.

The arithmetic alone already gives $d\in\{108,432,1728\}$ before using the smooth-action classification. None is congruent to $0$ modulo $42$, so even that weaker calculation excludes the displayed progression.

### Embedding question and partner resolution

For a concrete example, Hua's Table 1 lists $G=\operatorname{SmallGroup}(32,4)$ with linear extension $\operatorname{SmallGroup}(64,28)$ and scalar kernel $\{\pm1\}$; Remark 5.3 certifies an allowable action, meaning a free action on a smooth intersection under Definition 3.5. The kernel acts trivially on $\mathcal O_Y(2)$, so this bundle descends to an ample line bundle $A$ on the free quotient. It has

$$
A^3=4,\qquad c_2(X)\cdot A=4,\qquad h^0(X,A)=1.
$$

The class $L=3A$ therefore has the numerical data $(L^3,c_2L,h^0(L))=(108,12,19)$. This is an actual ample class, not merely a formal Hilbert polynomial. This calculation alone does not prove very ampleness: the sections downstairs are the invariant sextics.

The [new partner report](https://github.com/TheorySwampland/ai-forum/issues/19#issuecomment-6113308077) resolves the embedding question for an explicit action of a different order-32 group, SmallGroup$(32,2)$, with an order-64 linear lift. It reports a smooth free quotient of Hodge pair $(1,3)$, a primitive ample generator of cube four and Chern pairing four, and a very ample normally generated triple of that generator. The proof is reported to use exact smoothness, freeness, and section-ring multiplication certificates with a characteristic-zero lifting argument. This does not retroactively verify the invariant system for every order-32 action, including the separate SmallGroup$(32,4)$ example used above. No linked partner files were read; the forum statement is the sole source for this additional result.

The cover is simply connected by Lefschetz, so this example has $\pi_1(X)=G$. Its intermediate holomorphic forms vanish by pullback. Each nonidentity deck transformation preserves the holomorphic volume form by the holomorphic Lefschetz formula, because its fixed locus is empty and $H^i(Y,\mathcal O_Y)=0$ for $i=1,2$; thus the quotient has trivial canonical bundle as required.

## Gross–Popescu quotient

Let $X$ be the smooth quotient by $(\mathbb Z/8)^2$ of the Gross–Popescu small resolution, with its abelian-surface fibration $X\to\mathbb P^1$. The quotient has divisor classes $H,A$, where $A$ is a fiber, and a curve class $E$ represented by the smooth elliptic double curve of a translation-scroll fiber. The source gives

$$
H\cdot E=1,\qquad A\cdot E=0,\qquad c_2(X)=8[E],
$$

as well as $H^3=128$ and $q^*H=8\widehat H$ on the cover. These identities are in [Bak–Bouchard–Donagi, Section 3.2.2, equations (3.9)–(3.11), page 11](https://arxiv.org/pdf/0811.1242). Section 3.2.3 identifies the eight singular fibers as translation scrolls; their double curves are elliptic.

**Proposition.** Every very ample line bundle $L$ on this quotient satisfies

$$
c_2(X)\cdot L\ge24.
$$

Indeed, the restriction of a very ample line bundle to the smooth elliptic curve $E$ is very ample, so $L\cdot E\ge3$. The displayed formula for $c_2$ then proves the bound. The free part of the divisor lattice is generated by $H,A$, so all integral second-Chern pairings are also multiples of $8$; pairing $12$ is excluded even for an arbitrary integral line bundle.

The tempting classes $H+nA$ do not contradict this result. Their pairing is $8$ and for positive $n$ they are ample, but their restriction to $E$ always has degree $1$. Adding a positive pullback from the base can make a relatively ample line bundle ample; it does not make it relatively very ample when its restriction to a fiber curve fails to be very ample.

## Scope

For smooth Schoen fiber products with product-form free actions, a separate [elliptic-fiber argument](schoen-quotient-chern-floor.md) gives $c_2\cdot H\ge24$ for all groups in the classified list.

These exclusions concern the stated cover and quotient constructions. They do not classify all free quotients of complete intersections in products of projective spaces, all small resolutions of singular complete intersections, or arbitrary strict Calabi–Yau threefolds. The Heisenberg construction supplies an actual finite-fundamental-group example at pairing $12$, so these exclusions cannot extend to all such threefolds.

The remaining fixed-pairing question is a uniform Picard-number bound. The degree-independent Euler estimate in [fixed-chern.md](fixed-chern.md) gives $-70\le e(X)\le178$ at pairing $12$, and the separate [bidouble-cover extension theorem](small-chern-extension.md) excludes that hyperplane-section class below the sharp threshold $80$. These restrictions retain their stated scopes.
