# Endpoint theta rank-eight charge

Date: 2026-10-23. Status: exact ruling-charge calculation, nef-big transfer of the finite-lci spinor pencil bound, and a rank-six-or-eight dichotomy for every fixed-section family; pending separate mathematical review. The calculation allows a nonreduced curvilinear base and makes no immersion claim.

## Result

Retain the notation and hypotheses of [the theta-pencil construction](endpoint-theta-pencil-rank-eight-family.md). In particular,

$$
V=L^3=3b+6,\qquad
C\subset Z,\qquad A=L|_C,\qquad
E\text{ is a gonality pencil of degree }k\le b+6,
$$

and $T=H^0(C,A\otimes E^{-1})$. Fix $0\ne s\in T$ and choose $t\in T$ for which the lifted determinant quadric $q_{s,t}$ has rank eight. Let $H_q\subset H^0(Z,L)$ be its eight-dimensional support, let $\Xi$ be the complete base scheme of $H_q$ on $Z$, and put $\xi=\operatorname{length}\Xi$. Then

$$
\Xi\subset D_s=(s)_0\subset C,
\qquad \operatorname{length}D_s=V-k.
\tag{1}
$$

More precisely, $\Xi$ is exactly the common zero scheme $G$ of $s,t$ on $C$, including its multiplicities, so $\xi=\deg G$. In particular a general $t$ has $\xi=\deg F_T$, where $F_T$ is the fixed divisor of $T$.

The blowup $\pi:\widetilde Z=\operatorname{Bl}_{\Xi}Z\to Z$ resolves the support map to a smooth quadric

$$
\beta:\widetilde Z\longrightarrow Q^6\subset\mathbf P^7.
$$

Its pushforward cycle has ruling charges

$$
\boxed{\{k,\ V-k-\xi\}.}
\tag{2}
$$

The charges in (2) belong to $\beta_*[\widetilde Z]=\delta[Y]$, where $Y=\beta(\widetilde Z)$ and $\delta$ is the generic degree. If charges are instead assigned to the reduced integral image $Y$, they are

$$
\left\{\frac{k}{\delta},\ \frac{V-k-\xi}{\delta}\right\}.
\tag{3}
$$

In particular one image charge is at most $k$, and $\delta$ divides $k$. Which charge is called the first is a matter of ruling convention.

In fact the complementary charge is the smaller one:

$$
\boxed{\min\{k,V-k-\xi\}=k.}
\tag{3a}
$$

Thus the smaller charge of the reduced image is exactly $k/\delta$.

On the nonfibred minimum-selector branch, the finite-lci spinor argument transfers to the smooth crepant model and gives

$$
\boxed{V\le(k+1)^2,
\qquad \left\lceil\sqrt{3b+6}-1\right\rceil\le k\le b+6.}
\tag{3b}
$$

The lower bound is conditional on the existence of the rank-eight member used here. It is not an absolute volume bound: the available upper bound on $k$ still grows with $b$.

The charge calculation also controls rank seven. For every fixed nonzero $s\in T$, let $D_s^{\mathrm{quad}}\subset I_Z(2)$ be the linear family of lifted determinants, to distinguish it from the zero divisor $D_s$. Then

$$
\boxed{\max_{0\ne q\in D_s^{\mathrm{quad}}}\operatorname{rank}(q)\in\{6,8\}.}
\tag{3c}
$$

The maximum is the generic rank of the family. Special rank-seven members in a family of generic rank eight are not excluded. The rank-seven proof below uses only the finite-base intersection calculation and the Chow groups of a smooth quadric; it does not use the spinor pencil inequality.

## Support and the distinguished plane

Let $\ell_1,\ell_2$ cut out $C$ on $Z$. Use ambient lifts

$$
a|_C=fs,\qquad b_0|_C=gs,\qquad
\alpha|_C=gt,\qquad \gamma|_C=ft,
$$

where $f,g$ generate $E$. The lifted quadratic relation has the form

$$
q_{s,t}=a\alpha-b_0\gamma+\ell_1m+\ell_2n.
\tag{4}
$$

Because its rank is eight, the eight displayed linear forms

$$
a,b_0,\ell_1,\ell_2,\alpha,\gamma,m,n
$$

are linearly independent and span $H_q$. Indeed their span has dimension at most eight and contains the support of the quadratic form; rank eight forces equality. Thus the four-dimensional space

$$
W=\langle\ell_1,\ell_2,a,b_0\rangle
\tag{5}
$$

is contained in $H_q$. In the associated $\mathbf P^7$, its equations define a maximal isotropic plane $\Lambda\cong\mathbf P^3$ on $Q^6$.

The complete base of $W$ on $Z$ is exactly $D_s$ by the preceding construction. Since $W\subset H_q$, this proves (1). The support of $\Xi$ is therefore in the smooth locus of $Z$, and its ideal contains the ideal of $C$. Every nonempty local piece of $\Xi$ is consequently a curvilinear local complete intersection.

## Local residual intersection

At a point of $D_s$, use completed regular local coordinates $x,y,z$ on $Z$ with $C=(x,y)$. The ideals of the two base schemes have the forms

$$
I_{D_s}=(x,y,z^m),\qquad
I_{\Xi}=(x,y,z^e),\qquad 0\le e\le m.
\tag{6}
$$

Here $m$ is the multiplicity of the zero of $s$, and $e=0$ means that the point is absent from $\Xi$. These forms follow because $I_{\Xi}$ contains $(x,y)$ and every ideal of the regular curve's local ring is a power of its parameter.

Suppose $e>0$. On the blowup of $(x,y,z^e)$, the $x$ and $y$ charts cannot meet the base of the divided $W$ sections: one of their generators is a unit. The only relevant chart is the $z^e$ chart, with

$$
x=z^eX,\qquad y=z^eY.
$$

This chart is smooth, with coordinates $X,Y,z$. After dividing all support sections by the exceptional generator $z^e$, the ideal supplied by $W$ is

$$
(X,Y,z^{m-e}).
\tag{7}
$$

For $m=e$ it is the unit ideal. For $m>e$ it defines a finite local complete intersection of length $m-e$. At a point with $e=0$, the same residual length is $m$, on the original smooth chart. Summing over $D_s$ gives

$$
\beta^{-1}(\Lambda)\text{ is finite lci},\qquad
\operatorname{length}\beta^{-1}(\Lambda)=V-k-\xi.
\tag{8}
$$

This is a scheme-theoretic inverse image. There is no additional positive-dimensional exceptional component over $\Xi$.

The inverse image in (8) also computes the proper intersection multiplicity with $\Lambda$. Indeed, near any point of $\Lambda$, one of the complementary coordinates in (4) is nonzero. The quadric equation then expresses one of the four $W$ coordinates in terms of the other three. Thus $\Lambda$ is locally cut out on $Q^6$ by three regular equations. Their pullbacks generate (7), or the corresponding ideal with $e=0$, in a smooth three-dimensional chart. The pullback is therefore a proper regular intersection, with multiplicity equal to the length in (8).

## Degree and ruling charge

Write $F_{\Xi}$ for the exceptional divisor and $M=\pi^*L-F_{\Xi}=\beta^*\mathcal O_{Q^6}(1)$. The blowup of a finite regular embedding of length $\xi$ has

$$
(\pi^*L)^2F_{\Xi}=(\pi^*L)F_{\Xi}^2=0,
\qquad F_{\Xi}^3=\xi.
$$

For the last equality, the exceptional divisor is the projective bundle of the rank-three normal bundle over the finite base scheme; its normal line bundle is $\mathcal O(-1)$, and the projective-bundle formula gives degree $\xi$. Hence

$$
M^3=V-\xi\ge k>0.
\tag{9}
$$

The image of $\beta$ is consequently three-dimensional. The two maximal-plane classes on $Q^6$ sum to the cube of its hyperplane class. Therefore the two ruling intersection charges of $\beta_*[\widetilde Z]$ sum to $V-\xi$. The charge obtained by intersecting with the distinguished plane $\Lambda$ is $V-k-\xi$ by (8) and the projection formula. Its complementary charge is exactly

$$
(V-\xi)-(V-k-\xi)=k,
$$

which proves (2) and (3). In particular the residual divisor $A\otimes E^{-1}$ does not add a term to this complementary charge; its contribution is already accounted for in the intersection with $\Lambda$.

## Exact common zero scheme

Let $G$ be the common zero divisor of $s,t$, with local ideal $(s,t)$ on $C$. The support contains all eight forms displayed in (4). Since $f,g$ generate $E$, the restrictions of $a,b_0,\alpha,\gamma$ to $C$ generate precisely $(s,t)$. It remains to show that the two correction forms $m,n$ do not reduce this common zero scheme further.

At a point of $D_s$, trivialize $L$ and take smooth local coordinates $x=\ell_1,y=\ell_2,z$ on $Z$. The quadric relation holds identically as an equality of local functions:

$$
a\alpha-b_0\gamma+x m+y n=0.
$$

Differentiate in $x$ and restrict to $C=(x,y)$. This gives

$$
m|_C=-\bigl(a_x\alpha+a\alpha_x-(b_0)_x\gamma-b_0\gamma_x\bigr)|_C.
$$

Each summand belongs to the ideal generated on $C$ by $a,b_0,\alpha,\gamma$, which is $(s,t)$. Differentiating in $y$ gives the same conclusion for $n|_C$. Thus the ideal generated by the eight forms is exactly

$$
(x,y,a,b_0,\alpha,\gamma,m,n)=(x,y,G),
\qquad \boxed{\Xi=G,\quad \xi=\deg G.}
\tag{9a}
$$

The calculation can equally be made in the completed regular local ring, where formal differentiation suffices; equality descends by faithful flatness. It therefore retains arbitrary zero multiplicities. The proof also applies to rank seven, because (15) below again identifies the span of the eight displayed forms with the full support.

## Order of the charge

Rank eight implies that $s,t$ are independent. After removing their common zero divisor $G=\Xi$, they generate a basepoint-free pencil of degree

$$
\deg(A\otimes E^{-1})-\deg G=V-k-\deg G.
$$

By the defining minimality of the gonality degree $k$, this degree is at least $k$. Therefore

$$
V-k-\xi=V-k-\deg G\ge k,
$$

proving (3a) for every rank-eight member, without a generality assumption on $s,t$. The other ruling charge is therefore exactly the degree of the residual pencil generated by $s,t$ after removing its common zeros.

## General choice of the second section

There is also a bound on the finite base for a general $t$, whenever the fixed-$s$ family has a rank-eight member. Let $F_T$ be the fixed divisor of the complete linear system $T$, and write $f_T=\deg F_T$. The moving system $A\otimes E^{-1}(-F_T)$ is basepoint-free. A general $t$ has no further common zero with the fixed $s$, so

$$
(s)_0\cap(t)_0=F_T
$$

scheme-theoretically on $C$. Equation (9a) now gives $\Xi=F_T$ and $\xi=f_T$. The condition on $t$ is open and can be imposed simultaneously with rank eight.

Put $r=\dim T$ and $c=\operatorname{Cliff}(C)$. The moving residual line bundle has at least two sections and at least two residual sections, so it contributes to the Clifford index. The pencil estimate from the preceding note gives

$$
\begin{aligned}
c&\le V-k-f_T-2r+2\\
 &\le b+4-f_T-(k\bmod2).
\end{aligned}
$$

Combining this with the Coppens–Martens bound $k\le c+3$, as cited in the preceding note, yields

$$
\boxed{k+\xi\le b+7-(k\bmod2),
\qquad V-k-\xi\ge2b-1+(k\bmod2).}
\tag{10}
$$

If $k=c+2$, replace $b+7$ by $b+6$ in the first inequality. Unlike (10), the exact charge identity (2) holds for every rank-eight member, without making a general choice of $t$.

## Transfer to the smooth nef-big model

Let $f:X\to Z$ be the established crepant ample-model morphism, with $X$ a smooth strict Calabi–Yau threefold and $L=f^*\mathcal O_Z(1)$ nef and big. The general curve $C$ lies in the open set over which $f$ is an isomorphism. Thus the eight support sections pull back to eight independent sections on $X$ with precisely the same finite curvilinear lci base $\Xi$. At every base point its ideal has two independent linear terms. There is no additional exceptional base: outside $\Xi$ at least one of the sections is nonzero already on $Z$.

The following is the nef-big version needed from [the finite-lci rank-eight argument](rank-eight-finite-lci-vertex-pencil-bound.md). Its local spinor calculation and full length cancellation remain unchanged. The positivity replacements are supplied here, so ampleness on the smooth $X$ is not being assumed.

The blowup of $X$ along $\Xi$ has moving line bundle $\pi^*L-F_\Xi$, generated by the eight sections. Its cube is $V-\xi>0$ by (9), hence its map to $Q^6$ has three-dimensional image. The pushforward cycle is the same as for $\widetilde Z$, since the two models are birational and have the same function field map. Denote its two ruling charges temporarily by $a_0,b_0$.

General ruling planes give transverse finite inverse images away from the base and the positive-dimensional fibres of the support map. They also avoid the finitely many images of the exceptional planes over $\Xi$. The spinor pairing therefore gives a product subsystem of $|L|$ with finite base consisting of $\Xi$ and the corresponding reduced ruling inverse image. Its local generators have nonzero linear terms at the original base, and generate maximal ideals at the new reduced points. Bertini and these local conditions give a smooth product surface $S\in|L|$ on $X$.

This surface is connected even though $L$ need not be ample. Indeed, Kawamata–Viehweg vanishing and $K_X\sim0$ give

$$
H^1(X,\mathcal O_X(-L))
\cong H^2(X,\mathcal O_X(L))^*=0.
$$

The divisor sequence then gives $H^0(S,\mathcal O_S)=\mathbf C$. A smooth connected surface is integral. Put $H=L|_S$; it is nef and big, with $H^2=V$.

The finite-lci local cancellation in the cited note now supplies a rank-two vector bundle $\mathcal V$ on $S$ satisfying

$$
\det\mathcal V=H,\qquad c_2(\mathcal V)\le a_0,
\qquad H^0(S,\mathcal V(-H))=0,
\tag{11}
$$

and generated outside finitely many points. In particular, the entire length $\xi$ cancels from $c_2(\mathcal V)$; it is not added to the ruling charge. The canonical-section independence used there follows from nondegeneracy of the eight coordinates, not from ampleness of $L$.

Suppose $V>(a_0+1)^2$. The surface instability argument remains valid for the nef-big $H$. Indeed, the positive discriminant gives a destabilizing line subbundle with $2D-H$ in the positive cone for any auxiliary ample polarization. The nef-big class $H$ lies in the same component of that cone, so $(2D-H)H>0$. Writing the quotient divisor as $M=H-D$ and $e=HM$, the argument gives

$$
0<e<V/2,\qquad
a_0\ge e-M^2\ge e-\frac{e^2}{V}.
\tag{12}
$$

Here $M$ moves and is nef; $e=0$ would contradict the Hodge index theorem and effectivity of a nonzero moving divisor. Integrality, (12), and $V>(a_0+1)^2$ give $e\le a_0$ and $M^2=0$. Thus two general members give a free pencil on $S$ whose fibre has $L$-degree

$$
e\le a_0<\sqrt V-1.
\tag{13}
$$

The case $a_0=0$ is already impossible by (12). For $a_0>0$, the accepted [nef-big pencil lemma](nef-big-pencil-map-bound.md#result), applied on the smooth ambient $X$, produces a nonzero integral movable divisor of volume zero. The accepted movable realization and semiampleness argument then gives a fibred smooth flop model. It is not necessary to extend the original pencil as a morphism on $X$, nor to descend it through singularities of $Z$.

Consequently, on the nonfibred branch,

$$
V\le\bigl(\min\{a_0,b_0\}+1\bigr)^2.
\tag{14}
$$

Both rulings are treated by the same argument. Equations (2) and (3a) identify the minimum in (14) with $k$, proving (3b). The relevant charge is the pushforward charge $k$, not the smaller number $k/\delta$ attached only to the reduced image.

## Rank-seven charge and the generic-rank dichotomy

Suppose now that a lifted determinant in (4) has rank seven. Let $U$ be the span of its eight displayed forms. It contains the support of $q$, so $\dim U\ge7$. If all eight forms were independent, (4) would be a nondegenerate sum of four products and would have rank eight. Hence

$$
\dim U=7,\qquad U=\operatorname{Supp}(q),\qquad W\subset U.
\tag{15}
$$

In particular, every one of the eight displayed forms belongs to the support. The complete support base $\Xi$ is contained in $D_s$, and its local ideal is again $(x,y,z^e)$ as in (6).

Keep the eight displayed forms as coordinates of an abstract $\mathbf P^7$. Their single linear relation places the image of the resolved support map in a hyperplane $H\cong\mathbf P^6$. The expression (4) is the pullback of the nondegenerate split equation defining an abstract $Q^6\subset\mathbf P^7$. Its restriction to $H$ has rank seven, precisely the rank of $q$. Thus

$$
\beta:\widetilde Z\longrightarrow Q^5=H\cap Q^6\hookrightarrow Q^6,
\qquad Q^5\text{ is smooth}.
\tag{16}
$$

The distinguished plane $\Lambda\cong\mathbf P^3\subset Q^6$ is still defined by the four $W$ coordinates. Its scheme-theoretic inverse image is unchanged: on the only relevant blowup chart it has ideal $(X,Y,z^{m-e})$. Therefore (8) and (9) hold, the map has three-dimensional image, and the two intersection charges of $\beta_*[\widetilde Z]$ as a cycle on $Q^6$ remain

$$
\{k,V-k-\xi\}.
\tag{17}
$$

These charges must now be equal. To see this integrally, write $h_j$ for the hyperplane class of $Q^j$. The split-quadric Chow calculation gives $\operatorname{CH}_3(Q^5)=\operatorname{CH}^2(Q^5)=\mathbf Z h_5^2$, while $h_6^3$ is the sum of the two maximal-plane classes on $Q^6$. See [Karpenko, *Algebro-geometric invariants of quadratic forms*, §2.1, p. 123](https://sites.ualberta.ca/~karpenko/publ/agiqf.pdf#page=5). For the hyperplane inclusion $i:Q^5\hookrightarrow Q^6$, the projection formula gives

$$
i_*(h_5^2)=h_6^3.
$$

Consequently every three-cycle pushed forward from $Q^5$ is a multiple of $h_6^3$, whose intersection with a plane in either ruling is one. Applying this to (16) and (17) proves

$$
\boxed{\xi=V-2k\quad\text{for every rank-seven member}.}
\tag{18}
$$

Now fix $s$ and suppose the maximum rank in $D_s^{\mathrm{quad}}$ were seven. Rank seven is then a nonempty open condition on the family. Choose $t$ in this open set and general enough that the common zero scheme of $s,t$ is the fixed divisor $F_T$. Equations (9a) and (15) give $\Xi=F_T$ and $\xi=f_T$. The Clifford estimate preceding (10) is independent of the rank of the quadric and gives

$$
k+f_T\le b+7-(k\bmod2).
$$

Equation (18) therefore implies

$$
3b+6-k=V-k=k+\xi
\le b+7-(k\bmod2),
\qquad k\ge2b-1+(k\bmod2).
\tag{19}
$$

This contradicts $k\le b+6$ for $b\ge8$, in particular throughout the endpoint range $b\ge242$. Thus the maximum rank cannot be seven. This argument does not exclude a special rank-seven member whose $s,t$ have an additional common zero divisor.

The maximum rank cannot be five either. The established minimum-selector obstruction excludes every nonzero quadric of rank at most four. If the maximum were five, all projective members would have constant rank five. Since $\dim D_s^{\mathrm{quad}}\ge\lceil b/2\rceil-2\ge2$, choose a projective line in this family. Its symmetric matrix defines a constant-rank map

$$
\varphi:\mathcal O_{\mathbf P^1}^{N}
\longrightarrow\mathcal O_{\mathbf P^1}^{N}(1),
\qquad N=h^0(Z,L).
$$

The kernel is a subbundle. Its quotient $\mathcal E$ is a vector bundle of rank five, and symmetry induces a fibrewise nondegenerate pairing $\mathcal E\otimes\mathcal E\to\mathcal O(1)$. Hence $\mathcal E\cong\mathcal E^*(1)$, whose determinant gives $2\deg\mathcal E=5$, impossible. More generally, the same argument rules out a projective line of symmetric forms of any constant odd rank.

Every member has rank at most eight, and nonzero members have rank at least five. Excluding the possible maxima five and seven proves (3c). In the generic-rank-six alternative every member has rank five or six; in the generic-rank-eight alternative the preceding spinor charge bound applies to a general member.

## Scope

The calculation identifies the ruling charge relevant to a theta-generated rank-eight map, retains all finite-base multiplicities, and transfers the spinor pencil inequality to its actual nef-big smooth source. Its rank-seven extension proves the generic-rank-six-or-eight dichotomy (3c). It does not assert that the support map is an immersion or that a rank-eight member must occur. In the rank-eight alternative, the resulting inequality $V\le(k+1)^2$ is compatible with $V=3b+6$ and $k\le b+6$ for arbitrarily large $b$. The continuation below closes the all-rank-at-most-six alternative; an additional restriction is still needed in the rank-eight alternative.

## Continuation

The [residual-birationality theorem](endpoint-theta-residual-birationality.md) strengthens the fixed-divisor estimate to $f_T+\varepsilon\le3$ and $k+f_T+\varepsilon\le b+6$ for every gonality pencil. Thus the exact-base formula here gives $\xi\le3$ for a general rank-eight member, while the bound $V\le(k+1)^2$ still permits growing gonality.

For the all-rank-six alternative, the [global Pfaffian completion](endpoint-theta-global-pfaffian-completion.md) bounds the selected positive-degree base cycle by three and makes all additional isolated points contribute to one ruling only. The fixed hull is locally free on the pure lci part of the original full entry base. This special-family chirality conclusion does not automatically combine with $\gamma=0$ from the [whole-component curve-evaluation cutoff](general-pencil-curve-evaluation-cutoff.md); charge over the original exceptional base locus remains unresolved.

The subsequent [rank-six closure](endpoint-theta-rank-six-closure.md) proves uniform Hodge boundedness of that alternative through two actual regenerations, using the Stein–Serre inequality separately for each resulting relation. It avoids the genericity combination just described. The [entry-plane classification](endpoint-theta-entry-plane-scheme.md), [local planar point-charge bound](endpoint-theta-planar-hull-point-charge.md), and [finite-entry volume bound](endpoint-finite-entry-base-volume-bound.md) supply additional refinements. The remaining endpoint case contains rank-eight theta determinants; special rank-seven members retain the exact balanced-charge identity (18), and are not excluded by the generic-rank dichotomy alone.

## General-star continuation

The [general-star rank gap](endpoint-theta-general-star-rank-gap.md) excludes every rank-seven member after choosing the fixed residual section generally, including special values of the other section. Thus this star has constant rank eight or a rank-at-most-six degeneration. The [fixed-kernel theorem](endpoint-theta-rank-eight-fixed-kernel.md) identifies its actual contraction kernel and proves that it has exactly four sections; the other large halfspinor section space does not supply a fifth kernel section. The [secant calculation](endpoint-theta-rank-eight-secant-condition.md) identifies the fixed projection degree with $k$ and shows that pair separation imposes at most three conditions. These results do not improve $V\le(k+1)^2$ to an absolute bound.
