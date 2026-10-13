# Mori contraction obstruction for the Pfaffian host

Date: 2026-10-14. Status: deductions with complete arguments below, pending independent review. Scope: the corank-five host in [Pfaffian Fano host bound](pfaffian-fano-host-bound.md), under the additional assumption that the host is normal. The corank-nine case is not covered by the exclusion theorem below.

If the normal corank-five host is not klt, its canonical modification has an extremal contraction of the kind used by Beltrametti–Höring–Novelli. Every such contraction is birational. Moreover, a prime divisor exceptional for that contraction cannot have a nonzero $\mathbf Q$-Cartier pushforward to the original host. In particular, if the host is $\mathbf Q$-factorial, every divisorial component contracted by this Mori contraction is already exceptional for the canonical modification. Small contractions and contractions whose divisorial components are all already exceptional remain unresolved. These results do not prove that every host is normal or klt.

## Local singularity

Let $X\subset\mathbf P^{13}$ be the smooth threefold in the corank-five setup, and let $Y\subset\mathbf P^{13}$ be its integral codimension-three host. Put $H=\mathcal O_Y(1)$. The host construction gives

$$
\dim Y=10,\qquad -K_Y=7H.
\tag{1}
$$

Near every point of $X$, the ten residual alternating entries are independent transverse coordinates. Thus $Y$ is locally analytically the product of a smooth three-dimensional germ and the affine Plücker cone

$$
C=\operatorname{Cone}\bigl(\operatorname{Gr}(2,5)\subset\mathbf P^9\bigr).
\tag{2}
$$

In particular, $X$ lies in the singular locus of $Y$, but $Y$ has terminal singularities in a neighborhood of $X$.

Here is the discrepancy calculation for the last assertion. Write $G=\operatorname{Gr}(2,5)$ with its Plücker polarization $\mathcal O_G(1)$. Blowing up the vertex of $C$ gives the smooth total space of $\mathcal O_G(-1)$, with exceptional divisor $G$ and normal bundle $\mathcal O_G(-1)$. Since $K_G=\mathcal O_G(-5)$, adjunction restricts the canonical bundle of the blowup to $\mathcal O_G(-4)$. The cone is Gorenstein, so comparison with the pullback of its canonical divisor gives

$$
K_{\operatorname{Bl}_0C}=\pi^*K_C+4G.
\tag{3}
$$

This is a resolution with one smooth exceptional divisor of positive discrepancy. Further exceptional divisors have positive discrepancies as well, so $C$ is terminal. Taking the product with a smooth germ preserves this property. This local conclusion does not assume that $Y$ is normal away from $X$.

## Canonical modification

Assume now that $Y$ is normal and not klt. Since $Y$ is Gorenstein, its klt locus equals its canonical locus. Let

$$
\mu:W\longrightarrow Y
\tag{4}
$$

be the canonical modification: $W$ is normal with canonical singularities and $K_W$ is $\mu$-ample. It is an isomorphism over the canonical locus of $Y$, hence over a neighborhood of $X$. We identify $X$ with its inverse image in $W$. Put $L=\mu^*H$. Then

$$
K_W=\mu^*K_Y-E=-7L-E,
\tag{5}
$$

where $E$ is a nonzero effective $\mathbf Q$-Cartier divisor, its support is the exceptional locus of $\mu$, and $\mu(E)=\operatorname{Nklt}(Y)$. In particular,

$$
X\cap\operatorname{Supp}E=\varnothing,
\qquad
X\subset\operatorname{Sing}W,
\tag{6}
$$

and $W$ is Gorenstein near $X$.

The canonical-modification facts and the following extremal-ray construction are those in [Beltrametti–Höring–Novelli, *Fano varieties with small non-klt locus*, Definition 1.9, Remark 1.10, Lemma 1.13 and the proof of Theorem 1.3](https://math.univ-cotedazur.fr/~hoering/articles/a24-lc-fanos.pdf). The author PDF uses these numbers; the arXiv HTML version numbers the definition and lemma differently.

The divisor $L$ is nef and big. A curve with $L\cdot C=0$ is contracted by $\mu$, so $K_W\cdot C>0$. Lemma 1.13 therefore supplies a $K_W$-negative extremal ray $R$ with

$$
L\cdot R>0,\qquad E\cdot R>0.
\tag{7}
$$

Let $\varphi:W\to B$ be its contraction, and define the nefvalue $\tau$ by $(K_W+\tau L)\cdot R=0$. Both $L$ and $E$ are $\varphi$-ample, and (5) gives

$$
\tau=7+\frac{E\cdot R}{L\cdot R}>7.
\tag{8}
$$

All the conclusions below apply to any ray satisfying (7), not just a particular choice in the existence argument.

**Lemma 1.** The restriction $\varphi|_X:X\to B$ is finite onto its image.

**Proof.** If a fiber of this projective morphism had positive dimension, it would contain an integral curve $C\subset X$. Since $E$ is disjoint from $X$, a Cartier multiple of $E$ restricts trivially to $X$, giving $E\cdot C=0$. But $C$ is contracted by $\varphi$, contradicting the relative ampleness of $E$. Thus the restriction is proper and quasi-finite, hence finite. $\square$

## Exclusion of fiber type

**Proposition 2.** The contraction $\varphi$ is birational.

**Proof.** Suppose instead that $\varphi$ is of fiber type. The fiber-dimension inequality used in the proof of [Beltrametti–Höring–Novelli, Theorem 1.3, Section 2](https://math.univ-cotedazur.fr/~hoering/articles/a24-lc-fanos.pdf), citing Andreatta, Theorem 2.1(I,i), gives

$$
\dim F\ge\tau-1>6
\tag{9}
$$

for an irreducible component $F$ of a positive-dimensional fiber. Thus the general fiber has dimension at least seven and $\dim B\le3$. Lemma 1 gives $\dim\varphi(X)=3$, so $\dim B=3$ and $\varphi(X)=B$.

Shrink to a nonempty smooth open subset $B^\circ\subset B$ over which every fiber component has dimension seven. Since $\tau>7$, the projective-bundle conclusion of Andreatta, Theorem 2.1(I,ii), as used in the same proof, makes

$$
\varphi^{-1}(B^\circ)\longrightarrow B^\circ
\tag{10}
$$

a $\mathbf P^7$-bundle, after shrinking again if necessary. Consequently $W$ is smooth over $B^\circ$. But $X$ dominates $B$ and every point of $X$ is singular on $W$, by (6). This is a contradiction. $\square$

Only the local terminal cone and the dimension of $X$ enter this contradiction; no strict Calabi–Yau cohomology vanishing is needed.

## Divisorial obstruction

The intersection result in [Cartier divisor intersection on the Pfaffian host](pfaffian-host-cartier-intersection.md) states that every nonzero effective $\mathbf Q$-Cartier divisor on the normal host $Y$ meets $X$. Its proof uses Peternell's singular Lefschetz theorem to identify $H^2(Y,\mathbf Z)=\mathbf Z\,c_1(H)$.

**Proposition 3.** Let $D\subset W$ be a prime divisor exceptional for $\varphi$. If $D$ is not exceptional for $\mu$, then the effective prime divisor $\mu_*D$ on $Y$ is not $\mathbf Q$-Cartier. In particular, if $Y$ is $\mathbf Q$-factorial, every prime divisor exceptional for $\varphi$ is exceptional for $\mu$.

**Proof.** Put $Z=\varphi(D)$. For a birational contraction the applicable dimension estimate is

$$
\dim F\ge\lfloor\tau\rfloor\ge7
\tag{11}
$$

for every irreducible component $F$ of a positive-dimensional fiber. Since $D$ has dimension nine, its general fiber over $Z$ has dimension at least seven, and hence $\dim Z\le2$.

Suppose that $D$ is not $\mu$-exceptional and that $\mu_*D$ is $\mathbf Q$-Cartier. The divisor-intersection result gives $\mu(D)\cap X\ne\varnothing$. As $\mu$ is an isomorphism near $X$, we have $D\cap X\ne\varnothing$, and $D$ is $\mathbf Q$-Cartier there. The divisor $D$ cannot contain $X$: otherwise Lemma 1 would imply $3=\dim\varphi(X)\le\dim Z\le2$. Restricting a positive Cartier multiple of $D$ to $X$ therefore shows that $D\cap X$ has pure dimension two.

Lemma 1 now gives $\dim\varphi(D\cap X)=2$, so $\dim Z=2$ and $D\cap X$ maps onto $Z$. For a general closed point $z\in Z$, every component of $\varphi^{-1}(z)$ has dimension at most seven. Indeed, a component of dimension at least eight over a dense subset of the two-dimensional $Z$ would make the proper closed subset $\varphi^{-1}(Z)\subset W$ have dimension at least ten. Together with (11), this shows that all components of the fiber over a general $z$ have dimension seven and that $\lfloor\tau\rfloor=7$.


Choose such a general $z$. The fiber meets $D\cap X$, and hence has an irreducible component meeting the Gorenstein locus of $W$. [Beltrametti–Höring–Novelli, Lemma 2.1](https://math.univ-cotedazur.fr/~hoering/articles/a24-lc-fanos.pdf) applies: its hypotheses are that $W$ is canonical, $L$ is nef and big Cartier and $\varphi$-ample, $K_W+\tau L$ is relatively numerically trivial, every fiber component has dimension at most $\lfloor\tau\rfloor$, and one component meets the Gorenstein locus. It gives

$$
\tau=\lfloor\tau\rfloor=7,
\tag{12}
$$

contradicting (8). This proves the proposition. $\square$

The proof requires $\mathbf Q$-Cartierness only for the particular pushforward $\mu_*D$. Global $\mathbf Q$-factoriality of $Y$ is a sufficient hypothesis, not an unconditional property of the host.

## Remaining case

The birational estimate (11) cannot be strengthened to $\dim F\ge\tau$ without additional hypotheses. Beltrametti–Höring–Novelli explicitly correct this inaccurate formulation of Andreatta, Theorem 2.1(II,i), at the beginning of Section 2; Lemma 2.1 supplies a repair under its stated fiber-dimension and Gorenstein hypotheses. In particular, $\tau>7$ alone does not force all birational fibers to have dimension at least eight.

The surviving possibilities are a small contraction, or a birational contraction whose divisorial components are all $\mu$-exceptional, or, without $\mathbf Q$-factoriality, a contraction of a divisor whose pushforward is not $\mathbf Q$-Cartier. Proposition 3 does not exclude these cases. An iteration through flips or further contractions would also need to preserve the relevant Cartier polarization and the local configuration near $X$; no such iteration is established here.

Thus the new conclusion is a restriction on the Mori geometry of a hypothetical normal non-klt corank-five host. It does not close the normality or klt gap in the boundedness route.
