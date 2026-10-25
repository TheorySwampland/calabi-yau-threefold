# Near-high-Chern quadratic freeness

Date: 2026-10-25. Status: new extension of the source normal-section range and a freeness consequence, pending separate mathematical review. General source sections remain Du Val when the second-Chern pairing is four or eight below twice the volume. Reider's theorem then makes the doubled source polarization, and the doubled carried polarization on every actual even-scroll cover, base point free. The degree-one base locus need not be finite.

## Result

Retain the source hypotheses of [minimum-volume Castelnuovo descent](minimum-volume-castelnuovo-descent.md): $X$ is a smooth strict projective Calabi–Yau threefold in a nonfibred smooth flop class, and $H$ is its nef-big minimum-volume selector. Put

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
r=h^0(X,H)=\frac{2V+c}{12},\qquad
j=\frac{c-2V}{4}=3r-V.
\tag{1}
$$

Then

$$
\boxed{c\ge2V-8\quad\Longrightarrow\quad
\text{a general }S\in|H|\text{ is normal Du Val},
\quad |2H|\text{ is base point free}.}
\tag{2}
$$

The same Du Val statement holds on the full-ring Cartier ample model. For $j\ge0$, normality is the accepted [nef-big conductor theorem](nef-big-conductor-normality.md). The new normality argument below treats $j=-2,-1$ explicitly.

For the actual [even-scroll cover](even-scroll-cover-reduction.md), write $U=X^{\dagger}$ and $L=H^{\dagger}$. Its established identities give

$$
c^{\dagger}=c_2(U)L=c-2V+12\in\{4,8,\ldots,36\}.
\tag{3}
$$

Consequently every actual cover satisfies

$$
\boxed{|2L|\text{ is base point free}.}
\tag{4}
$$

Neither (2) nor (4) assumes finite base for the degree-one complete system. No volume bound, actual minimum property of $L$, or Hodge bound is asserted.

## The two additional Chern values

Assume $j=-2$ or $-1$. Let $f:X\to Y$ be the full-ring contraction with $H=f^*A$, and let $D_Y\in|A|$ be general. The initial two sections of [minimum-volume Castelnuovo descent](minimum-volume-castelnuovo-descent.md#the-singular-ample-model-and-its-general-section) establish the following before imposing $c\ge2V$:

* $Y$ is Gorenstein canonical with $K_Y\sim0$, and $A$ is ample Cartier.
* $D_Y$ and its pullback $S=f^*D_Y$ are integral Cartier surfaces. The pairs are log canonical, so the surfaces are Gorenstein slc.
* $H^1(D_Y,\mathcal O_{D_Y})=H^1(S,\mathcal O_S)=0$, and both dualizing sheaves have $r-1$ sections.
* The boundary resolution $q:T\to D_Y$ satisfies $A_T=q^*(A|_{D_Y})=K_T+\Gamma$ with $\Gamma\ge0$ reduced. Its canonical system is birational, and $p_g(T)=r-1$.

The last equality uses the complete ambient restriction and the common reduced boundary: ambient canonical sections vanish on $\Gamma$ and divide to holomorphic canonical forms, while trace gives the reverse inclusion. Its proof uses birationality of $|H|$ and the fact that the noncanonical locus lies in its complete base, not the sign of $j$.

Let $\mu:T\to\Sigma$ be the smooth minimal model, and set

$$
p=p_g(\Sigma)=r-1,\qquad v=K_\Sigma^2,\qquad
P=\mu^*K_\Sigma,\qquad A_T=P+Q,\quad Q\ge0.
\tag{5}
$$

Both $A_T$ and $P$ are nef and big. The accepted birational Castelnuovo inequality and the volume comparison give

$$
3p-7\le v\le V=3p+3-j\le3p+5.
$$

Therefore

$$
\boxed{p\ge242,\qquad 0\le\delta:=V-v\le12.}
\tag{6}
$$

For completeness, the reduced conductor degree $e=A\cdot T_{D_Y}$ is at most three. The same boundary calculation gives

$$
0\le e<V/2,\qquad
v\le\frac{(V-2e)^2}{V},\qquad
\delta\ge4e-\frac{4e^2}{V}.
\tag{7}
$$

The last expression increases for $e<V/2$. If $e\ge4$, it is at least $16-64/V>12$, contradicting (6). The descent below will retain the full conductor sheaf and does not need this numerical component bound.

## Irregularity gives a vertical genus-three pencil

Suppose $q(\Sigma)>0$. Irregular Castelnuovo gives $v\ge3p+q(\Sigma)-7$, hence $q(\Sigma)\le12$. If the Albanese image is a surface, [Pardini's Severi inequality](https://arxiv.org/pdf/math/0403170#page=2) gives

$$
3p+5\ge4\bigl(p-q(\Sigma)+1\bigr),
\qquad p\le4q(\Sigma)+1\le49,
$$

contrary to (6). The Albanese image is therefore a curve. [Konno, Theorem 6.1, printed p. 590](https://www.numdam.org/item/ASNSP_1993_4_20_4_575_0.pdf#page=17), gives

$$
v\ge3\chi(\mathcal O_\Sigma)+10(q(\Sigma)-1)
=3p+7q(\Sigma)-7.
$$

Thus $q(\Sigma)=1$. Since $p\ge242$,

$$
v\le3p+5<\frac{10}{3}p
=\frac{10}{3}\chi(\mathcal O_\Sigma).
$$

The same theorem makes the Albanese map a connected-fibre nonhyperelliptic genus-three fibration over an elliptic curve $B$.

Pull it back to $T$, and let $F$ be its general fibre. Write $a=A_TF$; then $PF=4$ and $a\ge4$. The three-class Hodge-index calculation used in the existing descent theorem gives

$$
V(a-4)^2\le\delta a^2\le12a^2.
\tag{8}
$$

For a direct verification, the Gram determinant of $A_T,P,F$, whose square data are $V,v,0$ and whose fibre degrees are $a,4$, is nonnegative by the Hodge signature. Hence $va^2+16V\le8a(A_TP)$. Since $A_TP=V-A_TQ\le V$, this yields $V(a-4)^2\le(V-v)a^2$.

If $a\ge5$, then $a/(a-4)\le5$, and (8) would give $V\le12\cdot25=300$. Thus

$$
a=4,\qquad QF=0.
\tag{9}
$$

Every component of $Q$, including every boundary component, is vertical. Any $q$-exceptional curve outside $Q$ has $A_TC=0$. Since $P$ is nef and $Q\cdot C\ge0$, one has $PC=QC=0$. It is disjoint from the exceptional divisor of $\mu$ and is a smooth rational $(-2)$-curve. The Hodge-index projection to $A_T^{\perp}$ gives

$$
(FC)^2\le\frac{2a^2}{V}=\frac{32}{V}<1,
$$

so $FC=0$ as well. All resolution exceptions are vertical. The fibration therefore descends to the normalization $\overline D_Y$, with connected fibres, and the inverse image of the entire conductor support maps to finitely many points of $B$.

Apply [scheme-theoretic vertical conductor descent](vertical-conductor-pencil-descent.md#scheme-theoretic-conductor-descent) to $D_Y$. Its hypothesis $H^1(D_Y,\mathcal O_{D_Y})=0$ was recorded above. The theorem descends the map through the actual quotient $\nu_*\mathcal O_{\overline D_Y}/\mathcal O_{D_Y}$, including its infinitesimal structure, and forces $B\simeq\mathbf P^1$. This contradicts the elliptic Albanese base. Therefore

$$
\boxed{q(\Sigma)=0.}
\tag{10}
$$

## Normality on the smooth source

A resolution of the normalization of $S$ is birational to $T$, so its irregularity is zero and its geometric genus is $r-1$. Thus $S$ satisfies every hypothesis of [the general nef-big conductor normality theorem](nef-big-conductor-normality.md#result): it is an integral Gorenstein slc Cartier surface in the smooth Calabi–Yau $X$, its dualizing bundle is nef and big, and its irregularity and geometric genus agree with those of the resolution as required there. That theorem makes $S$ normal Du Val.

As in the ample-model transfer in the same note, rationality of $Y$ gives

$$
(f|_S)_*\mathcal O_S=\mathcal O_{D_Y},
\qquad K_S=(f|_S)^*K_{D_Y}.
$$

Normality descends by Stein factorization, and the crepant identity then makes $D_Y$ Du Val. This proves the new normality range $j=-2,-1$. Together with the accepted $j\ge0$ result, it proves the first assertion of (2).

## Reider gives the free double

More generally, let $H$ be nef and big on a smooth strict Calabi–Yau threefold, and suppose $|H|$ contains a normal Du Val surface $S$ with $H^3\ge5$. On its minimal resolution $\rho:\widetilde S\to S$,

$$
K_{\widetilde S}=\rho^*(H|_S),\qquad
K_{\widetilde S}\text{ is nef},\qquad
K_{\widetilde S}^2=H^3\ge5.
$$

[Reider's base-point theorem](https://annals.math.princeton.edu/1988/127-2/p04), applied to $K_{\widetilde S}+K_{\widetilde S}$, says that a base point of $|2K_{\widetilde S}|$ would give an effective divisor $G$ with

$$
(K_{\widetilde S}G,G^2)=(0,-1)\quad\text{or}\quad(1,0).
$$

Both pairs contradict the adjunction parity $G^2+K_{\widetilde S}G\in2\mathbf Z$. Hence $|2K_{\widetilde S}|$ is free. Normality and the crepant pullback identify all its sections with those of $2K_S$, so $|2K_S|$ is free as well.

Finally, the restriction sequence

$$
0\longrightarrow\mathcal O_X(H)
\longrightarrow\mathcal O_X(2H)
\longrightarrow\mathcal O_S(2K_S)\longrightarrow0
$$

and nef-big vanishing make the restriction on global sections surjective. Thus $|2H|$ is free along $S$. Outside $S$, the square of its defining section is nonzero. This proves global freeness and completes (2).

## Pullback to the actual cover

In the actual cover diagram $X\xrightarrow{g}Z\xrightarrow{h}Y$, $\nu:U\to Z$, one has

$$
H=g^*h^*A,\qquad L=\nu^*h^*A.
$$

Equation (3) implies $c\ge2V-8$, so $|2H|$ is free by (2). Since $g_*\mathcal O_X=\mathcal O_Z$, its complete section space is that of $2h^*A$. A base point of the latter would pull back to a base point upstairs; hence $|2h^*A|$ is free. Pulling its sections back along the finite map $\nu$ proves (4).

Let $\pi:U\to T$ be the small full-ring ample model with $L=\pi^*A_T$. Then $|2A_T|$ is also free. Because $A_T$ is ample, its doubled morphism is finite; because $|L|$ is birational, the doubled morphism is birational onto its image. This supplies a free doubled polarization while preserving the original cover, involution and section cap.

## The remaining degree-one base range

Put $m=c^{\dagger}$, so $j=(m-12)/4$. The accepted [strict endpoint and updated defect](primary-canonical-image-scroll-exclusion.md#the-strict-endpoint-and-updated-defect) gives the following additional conclusions for the degree-one system.

| Cover Chern pairing $m$ | Established base-locus conclusion |
| --- | --- |
| $24,28,32,36$ | $|A_T|$ has finite base on the cover's ample model $T$. |
| $28,32,36$ | $|L|$ has finite base on the smooth cover $U$. |
| $32,36$ | $|L|$ is base point free. |

Indeed, $j\ge3$ leaves no positive-$H$-degree base curve on the source. Hence the source ample system $|A|$ has finite base on $Y$, and the finite map $T\to Y$ makes the base of its invariant pullback finite; the complete system $|A_T|$ has no larger base. For $j\ge4$, the accepted source result excludes all base curves upstairs, including $H$-null ones. In the cover construction, with finite branched map $\widetilde X\to X$ and blowdown $\widetilde X\to U$, the pulled-back $H$ equals the pulled-back $L$. A finite source base therefore has finite preimage and finite image on $U$, so $|L|$ has finite base. Finally $j=5,6$ makes $|H|$ free, which descends and pulls back to make $|L|$ free.

Thus the remaining possibility of positive-dimensional degree-one base on $T$ is restricted to

$$
\boxed{m\in\{4,8,12,16,20\},\qquad |2L|\text{ free in every case}.}
$$

The new quadratic-freeness argument does not itself make the degree-one base scheme finite in these five rows. In particular, the exact cubic-generation theorem requiring finite degree-one base does not follow merely from (4).

The subsequent [quartic-generation theorem](free-double-quartic-generation.md) uses the free double together with an integral moving curve and graded Gorenstein duality to prove that both actual full section rings are generated in degrees at most four, including the rows with possible base curves. It also identifies the precise degree-two annihilator in the $(1,1,2,2)$ Artinian reduction that would have to vanish for cubic generation; neither its vanishing nor finite degree-one base is inferred from the free double.

The [source-base and cover-ramification continuation](source-base-curve-cover-ramification.md) bounds the actual cover defect and isolated base-scheme length by fourteen, the total positive base-curve degree by six, and each such curve's normalization genus by fourteen. It also excludes one covering character along a clean genus-two source base curve. These bounds leave the possible positive-dimensional degree-one base open.

## Subsequent volume closure

The [canonical moving-volume theorem](canonical-moving-volume-bound.md) now uses this actual near-high-Chern Du Val interface, together with an almost-theta moving curve and a direct pencil transfer, to prove $H^3\le254016$ whenever $c_2(X)H\ge2H^3-8$. It allows positive-dimensional base and does not infer that $|H|$ is free. Thus the two added source rows and every established even-scroll-cover source are volume bounded, pending separate review.

The [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) now removes the Chern restriction from this source interface: for the actual minimum selector with $V\ge730$, a general section is normal Du Val and $|2H|$ is free in every row. Vanishing on the resolved free big moving system gives normalization irregularity zero, and adjunction supplies the required canonical-section equality. The earlier threshold and cover statements remain valid special cases.
