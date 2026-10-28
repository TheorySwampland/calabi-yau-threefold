# Sublinear canonical fibre volume from a minimum movable selector

Date: 2026-10-28. Status: new actual pencil construction with a sublinear generic canonical-volume bound, proved below and pending separate mathematical review. The result applies to every actual nef minimum selector in the nonfibred high-volume class, including nonfree selectors. It uses the inherited covering-curve degree bound and published Ein–Küchle–Lazarsfeld and Küchle theorems, with no Nagata-type assumption. The elementary free-selector construction provides the starting argument. The integral movable trace remains the original selector, so this is not yet a strict movable-class descent or a universal Hodge bound.

## Result

Let $H$ be an actual integral nef-big minimum positive integral movable-volume selector on a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Put $V=H^3$. For every $V\ge160000$, there is an actual connected rational pencil with integral movable trace $H$ whose resolved geometric generic surface $Y$ satisfies

$$
\boxed{0<\operatorname{vol}(K_Y)<10V^{3/4}.}
$$

No freeness hypothesis on $|H|$ is required. The construction uses $m=\lfloor V^{1/4}\rfloor$ and $N=\lfloor(V-12)/(m(m+1)(m+2))\rfloor$ very general points, with a nef divisor $a^*H-(m-2)\sum E_i$ and at least two actual sections vanishing to order $m$. Its canonical base threshold satisfies $\tau\le2/m$. The complete derivation is in the final three sections, following the elementary free-selector argument and its normalization comparison.

## Elementary free-selector construction

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, and let $H$ be an actual integral nef-big divisor of minimum positive integral movable volume. Assume $|H|$ is free, its complete map is birational, and it has the inherited section-atomic property

$$
h^0(X,H-D)\le1
\quad\text{for every nonzero effective divisor }D.
\tag{1}
$$

These are the stated free high-volume minimum-selector hypotheses; no assumption about a projected target is added. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},
\qquad N=\left\lfloor\frac{r-2}{10}\right\rfloor.
\tag{2}
$$

Suppose $r\ge12$, as is automatic in the inherited range $V\ge730$ because $c\ge0$.

**Theorem.** There is an actual connected rational pencil on $X$, with integral movable trace $H$, whose resolved geometric generic surface $Y$ is of general type and satisfies

$$
\boxed{0<v:=\operatorname{vol}(K_Y)
\le V-3\left\lfloor\frac{r-2}{10}\right\rfloor<V.}
\tag{3}
$$

In particular,

$$
\boxed{
v\le\frac{19}{20}V-\frac c{40}+\frac{18}{5}
\le\frac{19}{20}V+\frac{18}{5}.}
\tag{4}
$$

Its actual canonical base threshold satisfies $\tau\le2/3$. Thus both the generic canonical volume and the canonical-base threshold leave the equality-compatible canonical-member setting of [the exact relative splitting theorem](relative-canonical-selector-splitting.md).

The theorem guarantees a strict volume deficit, asymptotically at least five percent using only $c\ge0$. It does not make the fibre volume bounded independently of $V$.

## A supply of simple points with a generated blowup divisor

Write

$$
f:X\longrightarrow T\subset\mathbf P^{r-1}
$$

for the complete morphism of $H$. Choose three general sections $s_1,s_2,s_3$ and put

$$
C=(s_1=s_2=0),\qquad Z=(s_1=s_2=s_3=0).
$$

The common three-hyperplane section can avoid the closed complement of the isomorphism locus of $f$, whose dimension in $T$ is at most two. Consequently $Z$ consists of exactly $V$ distinct points in that locus, and the three sections give independent local parameters at every point of $Z$.

The complete-intersection curve $C$ is smooth and connected. Smoothness follows from Bertini for the free system; connectedness follows from its Koszul sequence and nef-big vanishing on the strict Calabi–Yau source. The twisted Koszul sequence also gives

$$
H^0(C,H|_C)
=H^0(X,H)/\langle s_1,s_2\rangle,
\qquad h^0(C,H|_C)=r-2.
\tag{5}
$$

The map from $C$ to its integral nondegenerate image $C'\subset\mathbf P^{r-3}$ is birational. It may fail to embed at finitely many points, which the chosen $Z$ avoids. Since $Z$ is a divisor of $H|_C$, the kernel of restriction from $H^0(C,H|_C)$ to $Z$ has dimension one. Thus its image points span the hyperplane

$$
\Lambda\simeq\mathbf P^{r-4}.
$$

[Pirola–Schlesinger, *Monodromy of Projective Curves*, arXiv:math/0312375v2, Monodromy Theorem 4.3 and Corollary 4.4](https://arxiv.org/pdf/math/0312375#page=12) apply to the integral curve $C'$, including when it is singular. Their irreducibility statement for incidences of subsets of a general transverse hyperplane section gives linear general position of $Z$ in $\Lambda$. More explicitly, an independent subset of each cardinality at most $r-3$ exists because $Z$ spans $\Lambda$; openness of independence and irreducibility of the corresponding finite subset-incidence make every subset of that cardinality independent for a general section.

Choose any subset $Q\subset Z$ of $N$ points. We have $N\le r-4$ in the stated range. No other point of $Z$ lies in the span of $Q$. The base scheme of the hyperplanes containing that span is contained scheme-theoretically in the reduced three-hyperplane section $Z$, and hence is exactly reduced $Q$ after pullback to $X$. Therefore

$$
H^0(X,H\otimes I_Q)\otimes\mathcal O_X\longrightarrow H\otimes I_Q
\quad\text{is surjective}.
\tag{6}
$$

Blow up the selected points:

$$
a:X_Q=\operatorname{Bl}_QX\longrightarrow X,
\qquad E_i\simeq\mathbf P^2,
\qquad P=a^*H-\sum_{i=1}^N E_i.
$$

Equation (6) proves that $P$ is globally generated, including on every exceptional divisor. In particular it is nef. This statement uses only freeness and birationality of $H$, not very ampleness of $H$ on the whole threefold.

## Producing the noncanonical pencil

At a smooth threefold point,

$$
\operatorname{length}(\mathcal O_{X,q}/\mathfrak m_q^3)=10.
$$

Consequently the actual jet-evaluation kernel satisfies

$$
\boxed{h^0(X,H\otimes I_Q^3)\ge r-10N\ge2.}
\tag{7}
$$

Choose two independent sections in this kernel. By (1) they have no common prime divisor: otherwise both would belong to $H^0(X,H-D)$ for a nonzero effective $D$. Thus their pencil has integral movable trace $H$.

The generic member is integral and the rational pencil has connected generic fibre. To see the possible obstruction explicitly, resolve the graph and take Stein factorization. Its finite map of curve bases has degree $d$. Strictness makes the connected Stein base rational. If $D_0$ is the integral movable trace of a degree-one divisor on that base, pushing the generic fibre divisor down to $X$ gives

$$
H\sim dD_0.
$$

There is no fixed prime term, by (1). Since $H$ is big, $D_0$ is big and

$$
V=d^3\operatorname{vol}(D_0).
$$

Minimality of $V$ excludes $d\ge2$. Thus $d=1$, and the generic member is geometrically integral. The [exact graph field theorem](horizontal-surface-production.md) then makes its smooth generic surface general type, since the trace $H$ has Iitaka dimension three.

Let $S$ denote this integral generic member over the pencil's function field. Its actual multiplicity at $q_i$ is some integer $\mu_i\ge3$. No assertion that the leading cubic is smooth or that $\mu_i=3$ is needed. Every member is non-Du Val at the selected points whenever it is a normal surface there, since a Du Val hypersurface singularity has multiplicity two; a nonnormal member also lies outside the canonical-member hypothesis.

## Canonical-volume comparison through normalization

The strict transform of $S$ in the partial point blowup is the integral Cartier surface

$$
S'\sim a^*H-\sum_i\mu_iE_i.
$$

The threefold $X_Q$ is smooth and $K_{X_Q}=2\sum_iE_i$. Adjunction gives

$$
\begin{aligned}
K_{S'}
&=\left(a^*H-\sum_i(\mu_i-2)E_i\right)\big|_{S'}\\
&=P|_{S'}-\sum_i(\mu_i-3)E_i|_{S'}.
\end{aligned}
\tag{8}
$$

The second term is effective. The surface $S'$ need not be normal or have canonical singularities; it is Gorenstein because it is Cartier in a smooth threefold.

Let $\nu:\overline S'\to S'$ be its normalization and let $b:Y\to\overline S'$ be a smooth projective resolution. At codimension-one points, finite duality identifies the canonical module of the normalization with the conductor times the pullback of the dualizing line bundle of $S'$. The conductor is effective. Hence the canonical divisorial sheaf on the normal surface embeds in $\nu^*\omega_{S'}$; the same inclusion holds for every reflexive tensor power. A pluricanonical section on $Y$ also gives a section of that reflexive power on $\overline S'$, since a resolution is an isomorphism at normal codimension-one points. Equation (8) therefore supplies injections

$$
\boxed{
H^0(Y,nK_Y)
\hookrightarrow
H^0\bigl(\overline S',n\nu^*(P|_{S'})\bigr)
\qquad(n\ge1).}
\tag{9}
$$

This is a pluricanonical comparison, rather than an identification of the raw self-intersection of $K_{S'}$ with the canonical volume of a minimal resolution. It permits arbitrary further base singularities and all normalization-conductor corrections.

The line bundle on the right is nef. Its surface volume equals its square, and finite birational projection preserves that intersection number. Because distinct exceptional planes are disjoint and all mixed intersections with $a^*H$ vanish,

$$
\begin{aligned}
v
&\le\bigl(\nu^*(P|_{S'})\bigr)^2
=P^2S'\\
&=H^3-\sum_i\mu_i
\le V-3N.
\end{aligned}
\tag{10}
$$

This proves (3). Using $N\ge(r-2)/10-1$ and (2) gives

$$
v\le V-\frac{3r}{10}+\frac{18}{5}
=\frac{19}{20}V-\frac c{40}+\frac{18}{5},
$$

proving (4).

## The threshold price and the unchanged trace

For the exceptional divisor of the blowup of $q_i$, the canonical discrepancy over the smooth threefold is two and the pencil base order is $\mu_i$. Thus the actual canonical base threshold satisfies

$$
\boxed{\tau\le\min_i\frac2{\mu_i}\le\frac23.}
\tag{11}
$$

This is a produced threshold deficit as well as a produced fibre-volume deficit. It leaves the one-Du Val-member setting where the previous exact splitting forced $v=V$, $\tau=1$, and relative canonical volume $4V$.

The divisor class on $X$ nevertheless remains $H$: the new pencil consists of two sections of that same line bundle and has no common fixed divisor. The [base-discrepancy comparison](canonical-fibre-volume-selection.md) still requires

$$
3v<V_{\rm current}\tau^2(3-\tau)
\tag{12}
$$

to deduce a strictly smaller integral movable trace. Even substituting the largest threshold allowed by (11) would require $v<28V_{\rm current}/81$, far beyond the upper bound guaranteed by (4); a smaller actual threshold strengthens that requirement further. Since the present trace is already $H$, the construction does not satisfy a strict descent claim for that same trace.

Nor does the smaller canonical image supplied by $|5K_{W/\mathbf P^1}|$ automatically give a movable divisor of its degree on $X$. The missing exceptional valuation inequalities can enlarge the trace's section ring. The previous relative-canonical bounded-embedding theorem continues to apply, but its image remains noncrepant in precisely the issue relevant to a new selector.

## General multiplicity and the next missing step

The same argument allows imposed order $m\ge3$ at $N_m$ selected points whenever

$$
N_m\le r-4,
\qquad N_m\binom{m+2}{3}\le r-2.
$$

It gives the safe conclusion

$$
v\le V-mN_m.
\tag{13}
$$

The guaranteed nef class is still $a^*H-\sum E_i$, so the benefit per jet condition is $m/\binom{m+2}{3}$, which decreases with $m$. A formal expression involving $m(m-2)^2$ is not substituted for (13): the actual canonical divisor need not be nef, and its raw square need not equal its canonical volume.

A stronger multipoint nefness statement for $a^*H-t\sum E_i$ improves the comparison to $v\le V-mN_mt^2$ when $t\le m-2$. The following continuation produces that nefness in a useful range, using the full inherited minimum-selector degree estimates.

## The minimum-selector one-point positivity bound

For this section, let $H$ be the actual nef-big minimum positive integral movable-volume selector on a smooth strict Calabi–Yau threefold whose smooth flop class has no fibration. Freeness of $|H|$ is no longer assumed. Write $V=H^3\ge730$.

The precise inherited input is [minimum-volume birationality](../../calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md), specifically its mixed-intersection minimum inequality, covering-curve theorem, and common-open construction. They give

$$
H^2S\ge V
\quad\text{for every prime surface moving in an algebraic family},
\qquad
V\le27(HC)^3
\quad\text{for every algebraic covering family of integral curves }C.
\tag{14}
$$

The second statement includes exceptional evaluation and does not assume that the curves are fibres. Both statements apply to the actual nef selector at arbitrary Picard rank; no free-selector hypothesis is used.

These family statements give simultaneous pointwise degree conditions away from a fixed countable union of proper closed subvarieties. Indeed, there are countably many Hilbert-family strata of integral curves. Any stratum of curves with $HC<V^{1/3}/3$ has nondominant evaluation by (14), so the closure of its incidence image is proper. Include all these closures in a countable union $B$. Likewise, a positive-dimensional family of distinct prime divisors is a moving divisor family; the first inequality of (14) excludes a moving family with $H^2S<V$. The remaining low-degree prime surfaces are isolated in the relevant Hilbert strata, and their supports can also be included in $B$. Equivalently, the stronger common-open argument in the cited note supplies $HC\ge b+1$ and $H^2S\ge V$ on its open set $U_b$ whenever $V>27b^3$.

It follows that every integral curve or prime surface not contained in $B$ satisfies

$$
HC\ge V^{1/3}/3,
\qquad H^2S\ge V.
\tag{15}
$$

[Ein–Küchle–Lazarsfeld, *Local Positivity of Ample Line Bundles*, J. Differential Geometry 42 (1995), Theorem 3.1, printed p. 208](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf#page=16) applies to a nef line bundle when every $d$-dimensional subvariety outside a fixed countable exceptional union satisfies $H^dZ\ge(d\alpha)^d$, for $1\le d\le3$. For any $0<\alpha<V^{1/3}/3$, (15) gives the curve condition, and

$$
H^2S\ge V>(2\alpha)^2,
\qquad H^3=V>(3\alpha)^3.
$$

Thus the theorem gives $\epsilon(H;x)\ge\alpha$ outside a countable proper union. Taking a countable increasing sequence of such $\alpha$ and excluding the union of all its exceptional loci proves

$$
\boxed{\epsilon(H;1)\ge V^{1/3}/3}
\tag{16}
$$

at very general points. This deduction uses the covering-curve part of (14), not only the surface degree bound. Freeness alone would provide no growing lower bound of this size.

## Published multipoint positivity in the required range

For a nef-big line bundle on a threefold, [Küchle, *Multiple point Seshadri constants and the dimension of adjoint linear series*, Annales de l'Institut Fourier 46 (1996), Theorem 1.1, printed p. 65](https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf#page=4) gives, for each finite $N\ge2$ at very general distinct points,

$$
\epsilon(H;N)\ge
\min\left\{\epsilon(H;1),\frac{V^{1/3}}2,
\frac{V^{1/3}(N-1)^{2/3}}{N}\right\}.
$$

Together with (16), this yields

$$
\boxed{\epsilon(H;N)\ge
\min\left\{\frac{V^{1/3}}3,
\frac{V^{1/3}(N-1)^{2/3}}{N}\right\}.}
\tag{17}
$$

This is a finite-point-count theorem in dimension three, not a conjectural maximal-Seshadri assertion or an asymptotic statement with an uncontrolled threshold depending on $X$. Its nef-big scope includes the present possibly nonfree $H$.

Take integers $m\ge20$, $V\ge m^4$, and set

$$
D_m=m(m+1)(m+2),
\qquad N=\left\lfloor\frac{V-12}{D_m}\right\rfloor.
\tag{18}
$$

The identity $(m-3)D_m=m^4-7m^2-6m$ gives $N\ge m-3\ge m/2$. Also $V\ge27(m-2)^3$: the function $x^4/(x-2)^3$ is increasing for $x>8$, and this inequality holds at $m=20$. Thus the first term of (17) is at least $m-2$. The cube of its second term satisfies

$$
\frac VN\left(1-\frac1N\right)^2
\ge D_m\left(1-\frac2m\right)^2
=\frac{(m+1)(m+2)}m(m-2)^2
\ge(m-2)^3.
$$

Consequently the actual blowup at very general $q_1,\ldots,q_N$ has

$$
\boxed{P_{m-2}=a^*H-(m-2)\sum_iE_i\text{ nef}.}
\tag{19}
$$

Choose the tuple outside the countable exceptional union for (17), the diagonals, and any coordinate exceptional loci used in (16). All these choices are simultaneous on the irreducible complex variety $X^N$. The jet dimension count holds for every such tuple, without a jet-surjectivity assumption:

$$
h^0(X,H\otimes I_Q^m)
\ge r-N\binom{m+2}{3}
\ge\frac V6-\frac{V-12}{6}=2.
\tag{20}
$$

The inherited section-atomicity and minimum argument therefore produce an integral connected generic pencil member exactly as above. Freeness of the original complete system is unnecessary here: its old base curves and any additional base remain allowed in the normalization comparison.

## An actual sublinear generic canonical volume

For the pencil from (20), let $\mu_i\ge m$ be its actual generic point multiplicities. Adjunction gives

$$
K_{S'}\le P_{m-2}|_{S'},
$$

since $\mu_i-2\ge m-2$. Apply the same normalization-conductor and pluricanonical injection as in (9). Nefness (19) gives

$$
\boxed{0<v\le V-(m-2)^2\sum_i\mu_i
\le V-mN(m-2)^2.}
\tag{21}
$$

In particular, for every $V\ge160000$, take $m=\lfloor V^{1/4}\rfloor\ge20$ and $N$ from (18). Since $N\ge(V-12)/D_m-1$,

$$
\begin{aligned}
v
&\le\frac{7m-2}{(m+1)(m+2)}V
+12\frac{(m-2)^2}{(m+1)(m+2)}+m(m-2)^2\\
&\le\frac{7V}{m}+12+m(m-2)^2\\
&<8m^3+24m^2+46m+40+\frac7m
<10m^3.
\end{aligned}
$$

The last two estimates use $V<(m+1)^4$ and $m\ge20$. We have therefore produced

$$
\boxed{\nu_{\rm surf}(X)\le v<10V^{3/4},
\qquad \tau\le\frac2m.}
\tag{22}
$$

This strengthens the free-selector relative deficit to a sublinear generic canonical volume for the entire stated nef minimum-selector class outside fibred smooth flop models. Its additional dependence on the inherited covering-degree theorem (14) is essential and retains that theorem's recorded research-proof status. No new independent audit of it is asserted.

The construction still supplies only nefness of $H-(m-2)\sum E_i$. It does not assert generation of $H-m\sum E_i$, a generically finite higher-jet projection, or an uncorrected degree formula for that projection. Those map-generation questions remain separate from the actual pencil and canonical-volume conclusion (21).

The sublinear volume (22) gives a bounded-degree birational relative-canonical image through the previous $|5K_{\rm rel}|$ theorem, but converting its degree into a comparably small integral movable volume on $X$ remains unresolved. The trace of the constructed pencil is still $H$. Another operation is required to obtain a different integral movable class or iterate the canonical-volume improvement without returning to that trace. No absolute bound follows solely from (22), and the unrestricted Hodge-bound proposition remains unresolved.
