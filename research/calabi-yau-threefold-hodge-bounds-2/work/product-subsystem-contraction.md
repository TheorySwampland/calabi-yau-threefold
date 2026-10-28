# Extraction in a product subsystem with an actual source contraction

Date: 2026-10-28. Status: new general construction and exact extraction calculation, pending separate mathematical review. The map contracts a genuine ample source divisor. Blowing up its target image recovers that divisor but introduces a mixed exceptional sheet, so the intrinsic extraction dimension remains three. No optimization over all maps of the source is claimed.

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $A$ be very ample Cartier, and put $V=A^3$. Choose general sections

$$
s,a,b\in H^0(X,A),\qquad c,d\in H^0(X,2A).
$$

The actual rational map is

$$
\phi:X\dashrightarrow\mathbf P^3,
\qquad x\longmapsto[sa:sb:c:d].
\tag{1}
$$

## Generic geometric data

Write

$$
D=(s=0),\qquad C=(a=b=0),\qquad P=(s=c=d=0).
$$

The general choices can be taken to satisfy all of the following open conditions.

* $D$ is a smooth irreducible surface, and $C$ is a smooth connected complete-intersection curve.
* $D$ meets $C$ transversely in $V$ points, denoted by $Q_0$.
* The sections $c,d$ have no common zero on $C$.
* $P$ consists of $4V$ distinct transverse points and is disjoint from $C$.
* Both $a$ and $b$ are nonzero at every point of $P$.

Bertini supplies the smoothness and transversality. Two general sections of the generated line bundle $2A|_C$ have no common zero, while two general sections on the surface $D$ meet in $(2A|_D)^2=4V$ reduced points and avoid the fixed curves cut out by $a$ and $b$.

We may additionally assume that the values

$$
t_p=[a(p):b(p)]\in\mathbf P^1\qquad(p\in P)
\tag{2}
$$

are pairwise distinct. For a short incidence argument, first choose $c$ so that the smooth curve $D\cap(c=0)$ avoids $Q_0$. The map $[a:b]$ on this curve is finite. Pairs of distinct points in one fibre form a one-dimensional locus, and vanishing of $d$ at such a pair imposes two independent conditions because $2A$ is very ample. A general $d$ therefore has no such pair in its zero divisor. The intrinsic conclusion below does not require distinctness; it only simplifies the list of target fibres.

## Base ideal and degree

The base ideal of (1) is

$$
I=(sa,sb,c,d).
$$

Away from $D$, a base point would lie in $(a=b=c=d=0)$, which is empty by the condition on $C$. On $D$, the base is exactly $P$. At a point of $P$, either $a$ or $b$ is a unit, so

$$
I=(s,c,d)=\mathfrak m_p.
\tag{3}
$$

Thus the entire base scheme is the reduced set $P$, with no residual curve or embedded structure. Its graph is the ordinary smooth point blowup

$$
\pi:W=\operatorname{Bl}_P X\longrightarrow X,
$$

with exceptional planes $E_p$. The four transformed sections generate

$$
L=2\pi^*A-\sum_{p\in P}E_p
$$

and define a morphism $h:W\to\mathbf P^3$. Point-blowup intersection gives

$$
\boxed{L^3=8V-|P|=4V>0.}
\tag{4}
$$

A generated divisor with positive cube has three-dimensional image. Hence $h$ is dominant and generically finite, and

$$
\boxed{[\mathbf C(X):\mathbf C(\mathbf P^3)]=4V.}
\tag{5}
$$

The morphism is not finite. The strict transform $\widetilde D=\operatorname{Bl}_P D$ maps by the pencil $[c:d]$ onto the line

$$
\ell=(x_0=x_1=0)\subset\mathbf P^3.
\tag{6}
$$

Its general fibre is a curve, so the ample prime $D\subset X$ is genuinely contracted by the rational map.

## Blowing up the target line

Let

$$
\beta:T=\operatorname{Bl}_{\ell}\mathbf P^3\longrightarrow\mathbf P^3
$$

have exceptional divisor $Q\simeq\mathbf P^1\times\mathbf P^1$. Its factors record the point $[c:d]$ on $\ell$ and the normal direction $[a:b]$.

The inverse ideal of $\ell$ on $W$ factors as

$$
I_\ell\mathcal O_W
=\mathcal O_W(-\widetilde D)\,I_C,
\tag{7}
$$

where $C$ is unchanged on $W$ because it is disjoint from $P$. Indeed, the two sections defining that inverse ideal are the common factor defining $\widetilde D$ times the sections $a,b$ of $\pi^*A$.

Blow up the smooth curve:

$$
\gamma:\widehat W=\operatorname{Bl}_C W\longrightarrow W,
$$

with exceptional divisor $F$. The ideal in (7) is now invertible, so the universal property of the blowup gives an actual morphism

$$
g:\widehat W\longrightarrow T
$$

lifting $h$. If $D'$ is the strict transform of $\widetilde D$, then

$$
\boxed{g^*Q=D'+F.}
\tag{8}
$$

The coefficient of each component is one. The curve $C$ is not contained in $\widetilde D$; it only meets it in the transverse set $Q_0$. Thus

$$
D'\simeq\operatorname{Bl}_{P\cup Q_0}D.
$$

## The represented and exceptional sheets over the same divisor

On $D'$, the map to $Q$ is

$$
([c:d],[a:b]).
$$

The two pulled-back ruling classes are

$$
2A|_D-\sum_{p\in P}e_p,
\qquad
A|_D-\sum_{q\in Q_0}e_q.
$$

Their intersection is $2V$, since the two base sets are disjoint. Therefore the image is two-dimensional and

$$
\boxed{\deg(D'\to Q)=2V.}
\tag{9}
$$

For the other sheet, $C$ is the transverse complete intersection of $a$ and $b$, so

$$
N_{C/X}\simeq A|_C\oplus A|_C,
\qquad F\simeq C\times\mathbf P^1.
$$

The map $F\to Q$ is the product of the finite pencil map $[c:d]:C\to\mathbf P^1$, of degree $2A\cdot C=2V$, and the identity in the normal-direction factor. Consequently

$$
\boxed{\deg(F\to Q)=2V.}
\tag{10}
$$

Equations (8)–(10) give two distinct extensions of the same target valuation. Their ramification indices and residue degrees are

$$
(r_D,f_D)=(1,2V),\qquad (r_F,f_F)=(1,2V).
\tag{11}
$$

Their weighted degrees add to $4V$, the whole field degree, so these are exactly the primes above the generic point of $Q$ in the finite normalization. The first is represented by the original prime $D\subset X$; the second is exceptional over the original smooth source, with centre $C$.

This is a mixed sheet configuration. Blowing up $\ell$ recovers the contracted source divisor but does not make that target valuation fully represented.

For reference, the canonical norm coefficient at $Q$ is explicit. The log discrepancies over $X$ are $A_X(D)=1$ and $A_X(F)=2$, so

$$
\boxed{\gamma_Q
=1-\frac{(2V)\cdot1+(2V)\cdot2}{4V}
=-\frac12.}
\tag{12}
$$

The negative coefficient here comes from the actual curve extraction, even though both indices in (11) equal one.

## The point exceptional sheets

At $p\in P$, the regular parameters $(s,c,d)$ identify $E_p$ with their projectivized tangent directions. The leading terms of the four sections give

$$
h|_{E_p}:[S:C:D]\longmapsto[a(p)S:b(p)S:C:D].
$$

Thus $E_p$ maps isomorphically to the plane

$$
\Pi_p=(b(p)x_0-a(p)x_1=0),
$$

which contains $\ell$. Blowing up $\ell$ does not modify this plane as an abstract surface, because $\ell$ is Cartier inside it. Accordingly,

$$
g|_{E_p}:E_p\xrightarrow{\sim}\widetilde\Pi_p.
\tag{13}
$$

The target $T$ has a projection

$$
\rho:T\longrightarrow\mathbf P^1,
\qquad [x_0:x_1:x_2:x_3]\dashmapsto[x_0:x_1],
$$

and $\widetilde\Pi_p$ is its fibre over $t_p$ in (2). Hence the point exceptional images alone now have Iitaka dimension one, rather than being a big union of planes on $\mathbf P^3$.

They are not the full extraction support. The only exceptional primes of $\widehat W\to X$ are $F$ and the $E_p$, and all have surface images under $g$. Factoring $g$ through the finite normalization therefore gives exactly

$$
\boxed{E_T=Q+\sum_{p\in P}\widetilde\Pi_p}
\tag{14}
$$

as a reduced divisor when the $t_p$ are distinct. If values coincide, each distinct fibre is counted once.

Put $H_T=\beta^*\mathcal O_{\mathbf P^3}(1)$ and let $f_T$ be the fibre divisor of $\rho$. Then $Q\sim H_T-f_T$, and (14) gives

$$
E_T\sim H_T+(4V-1)f_T.
\tag{15}
$$

The class is big, since $H_T$ is nef and big and $f_T$ is nef. Even one of the fibre components together with $Q$ has class $H_T$ and is big. Thus the new curve-exceptional sheet restores bigness of the full support after the point-exceptional sector has become vertical.

## Intrinsic obstruction

The calculation is stronger than bigness on one chosen target. The represented source prime $D$ and the exceptional valuation $F$ restrict to the same primitive target valuation by (11). Therefore $D$ belongs to the intrinsic mixed-sheet divisor $D_{\rm mix}$ of [big-extraction-geometry.md](big-extraction-geometry.md#setup). This definition is independent of the target model.

Since $D\sim A$ is ample,

$$
D_{\rm mix}\ge D\quad\Longrightarrow\quad\kappa(X,D_{\rm mix})=3.
$$

The source-boundary identity in the linked theorem consequently proves

$$
\boxed{\kappa_{\rm exc}\bigl(X/\mathbf C(\mathbf P^3)\bigr)=3.}
\tag{16}
$$

No further smooth birational target change can make the full extraction support nonbig. The same mixed pair also excludes a Galois extension: a birational Galois action on a smooth Calabi–Yau preserves the set of represented prime valuations, whereas Galois transitivity on extensions would have to interchange the two types in (11).

The companion [source-contraction family](source-contraction-family.md) embeds (1) into the actual deformation $[sa+tu:sb+tw:c:d]$, records its degree and extraction jump through the reducible graph fibre, and gives the consequent noncanonical normal-closure normalization over the original source. Those deformation and normalization conclusions are not duplicated here.

The product subsystem is therefore an actual family with a source-divisor contraction and intrinsically big extraction. It does not rule out another map or an optimized subfield for the same $X$, and it is not a family with unbounded Hodge numbers.
