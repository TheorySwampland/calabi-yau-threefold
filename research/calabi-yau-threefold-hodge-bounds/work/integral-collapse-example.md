# Integral polarization and collapse

Date: 2026-10-12.

Status: derived examples and local energy calculation, with complete arguments below, pending independent review. The examples have fixed Hodge numbers and infinite fundamental group. They do not challenge Hodge boundedness and lie in an already classified class. Their purpose is to identify an obstruction to extending the bounded-diameter theorem in [near-flat-topology.md](near-flat-topology.md) by integral-polarization arguments alone.

## Result

There is a fixed strict projective Calabi–Yau threefold $X$, with $(h^{1,1},h^{2,1})=(11,11)$, carrying primitive ample integral divisors $H_n$ such that

$$
c_2(X)H_n=12,
\qquad
H_n^3\longrightarrow\infty,
\qquad
E_2(\widehat g_n)\longrightarrow0,
\qquad
\operatorname{diam}(X,\widehat g_n)\longrightarrow\infty.
$$

Here $\widehat g_n$ is the volume-one Ricci-flat metric in the ray of $H_n$. The diameter grows at the precise rate $n^{1/6}$. A primitive very ample version has $c_2H_n=36$.

There is also a family of strict projective Calabi–Yau threefolds with integral polarization, fixed $H^3$ and fixed $c_2H$, having metric balls of one fixed radius whose $L^2$ curvature energy tends to zero even though the balls contain globally nonzero compact holomorphic curves. The curvature in these balls need not tend to zero. Thus integral polarization supplies no positive local energy charge for the presence of second homology in a collapsed ball.

The obstruction persists even when the collapsing direction comes from a compact holomorphic elliptic curve of integral area: a ball can meet only a short-cylinder part of that curve, whose area is arbitrarily small.

## Construction

Let $\pi:S\to B$ be the canonical double cover of an Enriques surface by a projective K3 surface, with deck involution $\iota$. For an elliptic curve $E$ with origin $0$, put

$$
X_E=(S\times E)/\langle(\iota,-1_E)\rangle,
\qquad
q:S\times E\longrightarrow X_E.
$$

The action is free because $\iota$ is free. It preserves the product holomorphic three-form: $\iota$ acts as $-1$ on the K3 two-form, and $-1_E$ acts as $-1$ on the elliptic one-form. Therefore $X_E$ is smooth and projective with trivial canonical bundle. Taking invariants in the Künneth decomposition gives

$$
H^1(X_E,\mathcal O_{X_E})=H^2(X_E,\mathcal O_{X_E})=0.
$$

This is the Enriques Calabi–Yau threefold. The quotient construction, the invariant K3 lattice of rank ten, and the surrounding classification appear in [Hashimoto–Kanazawa, *Calabi–Yau Threefolds of Type K (I): Classification*, §2.2 and §3](https://arxiv.org/abs/1409.7601). The rank-ten invariant lattice is of type $(1,1)$; Künneth and invariants then give $h^{1,1}=10+1=11$ and $h^{2,1}=11$. The same source, Theorem 1.2, places all strict Calabi–Yau threefolds with infinite fundamental group in fourteen deformation classes. Hence the present examples are outside the unresolved finite-fundamental-group case.

The projection to $S$ induces a smooth elliptic fibration $f:X_E\to B$. Its zero section is

$$
D=q(S\times\{0\})\simeq B,
\qquad
q^*D=S\times\{0\}.
$$

Fix an ample integral divisor $L$ on $B$, put $\ell=L^2>0$, and write $F=f^*L$. For integers $n,b\ge1$, define

$$
H_{n,b}=nF+bD.
$$

Its pullback is the exterior tensor-product polarization

$$
q^*H_{n,b}
=n\operatorname{pr}_S^*\pi^*L
+b\operatorname{pr}_E^*[0].
$$

It is ample, so $H_{n,b}$ is ample. The finite étale cover gives the exact numerical identities

$$
\boxed{H_{n,b}^3=3bn^2\ell,\qquad c_2(X_E)H_{n,b}=12b.}
$$

Indeed, $(\pi^*L)^2=2\ell$, $q$ has degree two, and the only nonzero term in the cube upstairs is the product with two surface factors and one elliptic factor. Also $q^*c_2(X_E)=\operatorname{pr}_S^*c_2(S)$ and $\int_Sc_2(S)=24$.

For $b=1$, $H_{n,1}$ has degree one on a fiber of $f$, so it is primitive. This proves the polarization assertion with pairing twelve.

## Very ample version

The line bundle $\mathcal O_{X_E}(3D)$ is relatively very ample over $B$: after the étale base change $S\to B$, this is the usual degree-three embedding of $E$ by $\mathcal O_E(3[0])$. More explicitly,

$$
f_*\mathcal O_{X_E}(3D)\simeq
\mathcal O_B^{\oplus2}\oplus K_B.
$$

To see this, the involution acts on $H^0(E,\mathcal O_E(3[0]))$ with even basis $1,x$ and odd basis $y$ in a Weierstrass model. The anti-invariant summand of $\pi_*\mathcal O_S$ is $K_B$. Evaluation gives a closed immersion into the projective bundle of this rank-three vector bundle.

For all sufficiently large $n$, the line bundle $\mathcal O(1)\otimes p^*L^n$ on that fixed projective bundle is very ample. Restricting it shows that $H_{n,3}=3D+nF$ is very ample. The threshold depends only on $(B,L)$, and is independent of the elliptic modulus, since the vector bundle above is independent of $E$.

Choose $L$ primitive in $\operatorname{Num}(B)$. Such an ample class exists by dividing any ample integral numerical class by its divisibility. If $3\nmid n$, then $H_{n,3}$ is primitive: a divisibility factor must divide its fiber degree three, whereas restriction to $D\simeq B$ has numerical class $nL$, which is not divisible by three. Here adjunction gives $\mathcal O_D(D)\simeq K_B$, so $D|_D$ is numerically trivial.

Thus a fixed $X_E$ has primitive very ample polarizations along an infinite sequence of $n$ with

$$
c_2H_{n,3}=36,\qquad H_{n,3}^3=9n^2\ell.
$$

## Exact metric scaling

Let $g_S$ be the Ricci-flat Kähler metric with Kähler class $\pi^*L$. It is $\iota$-invariant by uniqueness and descends to a metric $g_B$ on $B$. Let $g_{E,b}$ be the flat metric on $E$ with area $b$. The product metric

$$
ng_S+g_{E,b}
$$

descends to the Ricci-flat metric $g_{n,b}$ in the class $H_{n,b}$. Its Riemannian volume is

$$
\operatorname{Vol}(X_E,g_{n,b})=\frac{bn^2\ell}{2}=\frac{H_{n,b}^3}{6}.
$$

Put

$$
\lambda_{n,b}=\left(\frac{2}{bn^2\ell}\right)^{1/3},
\qquad
\widehat g_{n,b}=\lambda_{n,b}g_{n,b}.
$$

Then $\widehat g_{n,b}$ has volume one. In the normalization $E_2(g)=A\,c_2(X)\cdot[\omega_g]$ with a fixed $A>0$,

$$
E_2(\widehat g_{n,b})=12Ab\lambda_{n,b}=O(n^{-2/3}).
$$

The projection $f:(X_E,g_{n,b})\to(B,ng_B)$ is a Riemannian submersion, and the quotient map from the product is distance nonincreasing. Hence, for fixed $E$ and $b$,

$$
\sqrt{\lambda_{n,b}n}\,\operatorname{diam}(B,g_B)
\le\operatorname{diam}(X_E,\widehat g_{n,b})
\le
\sqrt{\lambda_{n,b}}
\sqrt{n\operatorname{diam}(S,g_S)^2+\operatorname{diam}(E,g_{E,b})^2}.
$$

Both bounds are positive constant multiples of $n^{1/6}$. This proves the claimed diameter divergence. The elliptic fiber area, after volume normalization, is $b\lambda_{n,b}\to0$, while the surface factor expands.

## Small local energy with integral curve area

Fix $n,b$, and vary the elliptic modulus. Use the flat elliptic curve

$$
E_\varepsilon
=\mathbb C/(\varepsilon\mathbb Z+i(b/\varepsilon)\mathbb Z),
\qquad
g_{E_\varepsilon}=dx^2+dy^2.
$$

Its area is $b$, so the metric class remains the integral class $b[0]$. Its shortest circle has length $\varepsilon$, while the transverse circle has length $b/\varepsilon$. The classes $H_{n,b}$ on the resulting threefolds $X_\varepsilon$ have fixed degree and fixed second-Chern pairing. If desired, take $b=3$ and a sufficiently large $n$ not divisible by three; the polarizations are then all primitive and very ample by the preceding uniform projective-bundle argument.

For a fixed $R>0$, let

$$
C_\varepsilon
=\{(x,y)\in E_\varepsilon:
|y-b/(4\varepsilon)|<R\}.
$$

For sufficiently small $\varepsilon$, the strip and its negative are disjoint. The quotient therefore embeds

$$
U_\varepsilon=q(S\times C_\varepsilon)
\simeq S\times S^1\times(-R,R)
$$

holomorphically and isometrically. Its intrinsic diameter is bounded by

$$
\sqrt{n\operatorname{diam}(S,g_S)^2+4R^2+\varepsilon^2/4},
$$

and $b_2(U_\varepsilon)=22$. Every compact holomorphic curve $C\subset S$, placed at the middle of the strip, gives a compact holomorphic curve in $U_\varepsilon$ with

$$
H_{n,b}\cdot(C\times\{e\})
=n(\pi^*L\cdot C)\in\mathbb Z_{>0}.
$$

In particular its class is nonzero in the homology of the whole threefold. More precisely, the image of $H_2(S;\mathbb R)$ in $H_2(X_\varepsilon;\mathbb R)$ has rank ten, as follows by restricting $f^*H^2(B;\mathbb R)$ to the embedded K3 fiber and using the invariant K3 lattice.

Write

$$
\mathcal K_S=\int_S|\operatorname{Rm}_{g_S}|^2\,dV_{g_S}>0.
$$

The four-dimensional integral is unchanged under $g_S\mapsto ng_S$. The flat factor contributes only its area, and therefore

$$
\boxed{E_2(U_\varepsilon,g_{n,b})=2R\varepsilon\mathcal K_S\longrightarrow0.}
$$

At the same time,

$$
\sup_{U_\varepsilon}|\operatorname{Rm}|=
\frac1n\sup_S|\operatorname{Rm}_{g_S}|>0
$$

is independent of $\varepsilon$. The nonflatness follows already from $c_2(S)=24$.

This phenomenon occurs in metric balls, not just chosen domains. Fix $s_0\in S$, take $e_\varepsilon$ at the middle of the strip, and choose one radius $R_0>\sqrt n\operatorname{diam}(S,g_S)+1$. Then

$$
q(S\times\{e_\varepsilon\})
\subset B(q(s_0,e_\varepsilon),R_0).
$$

The inverse image of this ball is contained in the union of the radius-$R_0$ balls about the two lifts of its center. Each projects in $E_\varepsilon$ to a set of area at most $2R_0\varepsilon$ when $\varepsilon$ is small. Dividing the resulting upstairs integral by the covering degree two gives

$$
E_2(B(q(s_0,e_\varepsilon),R_0),g_{n,b})
\le2R_0\varepsilon\mathcal K_S\longrightarrow0.
$$

Thus even a ball containing a globally nonzero holomorphic curve of positive integral area can have arbitrarily small curvature energy. Volume normalization multiplies the metrics here by one fixed constant, because $n,b,\ell$ are fixed, so it does not change this conclusion.

This disproves a positive local energy charge based only on integral polarization and second homology. It does not, by itself, disprove an estimate of the weaker form $\sup|\operatorname{Rm}|\le K R_0^{-2}$ with an unspecified fixed $K$: the displayed curvature is fixed rather than divergent. No such stronger claim is needed for the obstruction.

## Complete torus versus local cylinder

There is a useful positive calculation when a local model contains the entire elliptic factor. Let $M$ be a nonflat hyperkähler ALE surface with group at infinity $\Gamma\subset SU(2)$, and let $E$ be a flat elliptic curve. For the product Kähler metric,

$$
\int_{M\times E}c_2\wedge\omega
=\operatorname{Area}(E)\int_Mc_2.
$$

The four-dimensional Chern–Gauss–Bonnet formula with its ALE boundary term gives

$$
\int_Mc_2=\chi(M)-\frac1{|\Gamma|}.
$$

For a minimal ADE resolution, $\chi(M)=1+b_2(M)$. If $[\omega]$ is integral on the product, the compact holomorphic curve $\{p\}\times E$ has integral area $m\ge1$, and hence

$$
\int_{M\times E}c_2\wedge\omega
=m\left(1+b_2(M)-\frac1{|\Gamma|}\right)
\ge b_2(M)+\frac12.
$$

The ALE characteristic-number formula is also recorded in [Atiyah–LeBrun, *Curvature, cones and characteristic numbers*, §5](https://www.math.stonybrook.edu/~claude/atlebcam.pdf). This calculation gives a genuine transverse topology charge for a full product with a compact elliptic factor. Truncating the ALE end introduces its boundary correction and must be handled quantitatively before using the formula for an embedded finite region.

The preceding counterexample identifies the missing hypothesis in applying this charge to metric balls: the whole elliptic curve need not fit inside any uniformly bounded ball. Integrality bounds its total area but does not bound its aspect ratio, diameter, or shortest-circle length. On a cylinder $S^1_\varepsilon\times(-R,R)$, the relevant area is $2R\varepsilon$, and there is no closed elliptic curve on which to apply the integral-area lower bound.

## Consequence

Bounded $c_2H$ does not imply a bounded volume-normalized Ricci-flat diameter, even for primitive very ample polarizations. Integral polarization also cannot replace the noncollapse assumption in a local topology-to-energy charge argument by itself. A collapse analysis must control complete collapsing fibers or an equivalent global transverse quantity; counting arbitrary balls with nontrivial second homology cannot use a fixed positive energy cost.

The examples retain bounded Hodge numbers. For the original research problem, the unresolved part is still to control the topology of varying finite-fundamental-group threefolds or to establish a suitable global charge in their collapsed regions.
