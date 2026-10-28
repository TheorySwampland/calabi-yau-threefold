# Bundle and jet production of a rational map

Date: 2026-10-28. Status: new actual sublinear-degree rational-map production, together with rank-three construction obstructions, with derivations below; pending separate mathematical review. No absolute degree bound for arbitrary Calabi–Yau threefolds is established.

Let $X$ be a smooth connected complex projective threefold with

$$
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
$$

When Picard number one is assumed, $H$ denotes an ample line bundle generating the positive numerical Cartier lattice and $V=H^3$. Torsion twists are retained. The objective is an actual rationally connected lower field of bounded degree, without assuming a bounded common cover.

The strongest new conclusion is independent of Picard rank. Let $H$ be an actual nef representative of the minimum positive integral movable volume in the nonfibred class, and write $V=H^3$. Then

$$
\boxed{
V\ge20^4\quad\Longrightarrow\quad
h^{1,1}(X)+h^{2,1}(X)\le42
\quad\text{or}\quad
\operatorname{irr}(X)\le10V^{3/4}.
}
\tag{A}
$$

The map in the second alternative is constructed from actual sections of $H$ with high multiplicity at very general points. The complete system may have arbitrary base curves and points. This improves the linear-volume projection estimate but still grows with the minimum volume. Its intrinsic extraction support and normal closure are not controlled.

## A generated rank-three bundle produces an actual map

The external starting point is [Moretti–Rojas, *Picard bundles and the degree of irrationality of Jacobians*, Lemma 2.2 and Corollary 2.3, arXiv:2605.18469v1](https://arxiv.org/html/2605.18469v1#S2.SS1): if $E$ is a globally generated rank-three vector bundle with

$$
e=\int_Xc_3(E)>0,
$$

then four general sections induce an actual dominant rational map

$$
\boxed{X\dashrightarrow\mathbf P^3\quad\text{of degree }e.}
\tag{1}
$$

The map sends a point where the four evaluations have rank three to their one-dimensional kernel. The cited lemma proves that the zero scheme of a general section avoids the evaluation rank-defect locus; this is what identifies the degree with $c_3(E)$. A numerical Chern class or a merely generically generated sheaf is not substituted for its globally generated, locally free hypothesis.

Thus a uniform supply of such bundles with bounded positive $c_3$ would genuinely produce bounded-degree rational targets. The remaining sections identify two obstructions to proposed supplies of those bundles. They do not assert that every low-degree rational map arises from a globally generated bundle on the original source.

## The point defect survives passage to rank two

Choose a general section of $E$. Its zero scheme $Z$ is finite and regular, of length $e$, and there is an exact sequence

$$
0\longrightarrow\mathcal O_X\longrightarrow E\longrightarrow F\longrightarrow0.
\tag{2}
$$

The quotient $F$ is rank-two reflexive, rather than locally free. At a point of $Z$, the section is a regular sequence $(f_1,f_2,f_3)$, so its cokernel has projective dimension one and depth two. It is torsion free, is locally free outside $Z$, and satisfies $S_2$, hence is reflexive. Dualizing the local resolution gives

$$
\boxed{\mathcal E xt^1_X(F,\mathcal O_X)=\mathcal O_Z,
\qquad c_i(F)=c_i(E),\qquad \int_Xc_3(F)=e.}
\tag{3}
$$

In particular, applying a rank-two discriminant inequality to $F$ does not remove the quantity whose bound is needed: $e$ is exactly its remaining point singularity defect.

There is a global obstruction to repairing this defect after a large twist. For any fixed singular rank-two reflexive sheaf $F_0$ and any ample $H$, Serre duality and Serre vanishing give

$$
\operatorname{Ext}^1_X(F_0(tH),\mathcal O_X)
\simeq H^2(X,F_0(tH))^*=0
\qquad(t\gg0).
\tag{4}
$$

Although $F_0(tH)$ is then globally generated and its third Chern class is unchanged by twisting, every extension by $\mathcal O_X$ splits. Its middle term is $\mathcal O_X\oplus F_0(tH)$ and remains singular. Thus choosing a small point defect and twisting until generation does not yield the bundle required by (1).

For an actual bundle in (1), the necessary cohomology survives quantitatively. Global generation and $e>0$ imply $H^0(X,E^*)=0$: a nonzero map $E\to\mathcal O_X$ composes with some global section to a nonzero constant, splitting off $\mathcal O_X$ and forcing $c_3(E)=0$. Hence $H^3(X,E)=0$. The cohomology sequence of (2) gives

$$
\boxed{h^2(X,F)=h^2(X,E)+1\ge1.}
\tag{5}
$$

Equations (4)–(5) concern extensions of the specified sheaf by $\mathcal O_X$. They do not exclude a suitable moderate twist or a different construction. Twisting an already locally free rank-three bundle instead preserves local freeness but introduces the cubic leading term $t^3H^3$ into $c_3$, so it does not preserve a fixed small degree.

## The residual pencil is the exact curve datum

Let $L=\det E$. Two general sections of a globally generated $E$ give

$$
0\longrightarrow\mathcal O_X^{\oplus2}\longrightarrow E
\longrightarrow I_C\otimes L\longrightarrow0,
\tag{6}
$$

where $C$ is a smooth, possibly disconnected, curve. Transversality to matrix-rank strata gives smoothness of the rank-one degeneracy locus; the rank-zero locus has expected codimension six and is empty. The dual sequence supplies a surjection

$$
\mathcal O_C^{\oplus2}\twoheadrightarrow
N:=\omega_C\otimes L^{-1}|_C.
\tag{7}
$$

These are the [Hartshorne–Serre identities in Arrondo, §1, equations (1)–(2) and Theorem 1](https://arxiv.org/pdf/math/0610015). Comparing Chern characters in (6), using $K_X=0$, gives

$$
\boxed{
[C]=c_2(E),\qquad
2p_a(C)-2=c_1(E)c_2(E)+c_3(E),\qquad
\deg N=c_3(E)=e.
}
\tag{8}
$$

For example, $\operatorname{ch}_3(\mathcal O_C)=\chi(\mathcal O_C)$ on this threefold, and comparison of

$$
\operatorname{ch}_3(E)
=\frac{c_1^3-3c_1c_2+3c_3}{6}
=\frac{c_1^3}{6}-c_1[C]-\chi(\mathcal O_C)
$$

proves (8). If $C$ is connected, (7) is a morphism to $\mathbf P^1$ of degree $e$. For a disconnected curve, the component degrees sum to $e$ and a component of degree zero has constant image. No connectedness is silently assumed.

Conversely, suppose a nonempty local-complete-intersection curve $C$, an ample line bundle $L$, and a generating pair of sections of $N=\omega_C\otimes L^{-1}|_C$ are given, with $\deg N=e>0$ and $I_C\otimes L$ globally generated. Kodaira vanishing and Serre duality give $H^2(X,L^{-1})=0$, so Arrondo's theorem produces a locally free rank-three extension (6). Since $H^1(X,\mathcal O_X)=0$, the quotient's global sections lift, and together with the two sections of the subobject generate $E$. Formula (1) then produces degree $e$.

This is an actual sufficient curve construction. It requires a small residual pencil together with generation of the twisted curve ideal, rather than a bound on the genus of $C$ alone.

## Generated subcanonical curves retain the volume cost

Assume $\rho(X)=1$. The preceding curve construction has a sharp limitation when $C$ is itself the regular zero locus of a generically globally generated rank-two vector bundle $G$. Write

$$
\det G\equiv kH,\qquad L\equiv mH.
$$

For a globally generated $E$ with $c_3(E)>0$, $m\ge1$. Adjunction for $G$ gives $\omega_C\simeq\det G|_C$, and hence

$$
e=(k-m)Hc_2(G).
\tag{9}
$$

The nonempty effective curve has positive $H$-degree. Thus $e>0$ forces $k\ge m+1\ge2$.

We claim

$$
Hc_2(G)\ge(k-1)V.
\tag{10}
$$

If $G$ is slope semistable, the Bogomolov inequality gives $4Hc_2(G)\ge k^2V$, which implies (10). A precise characteristic-zero reference is [Langer, *On boundedness of semistable sheaves*, Theorem 3.13](https://arxiv.org/pdf/2107.03125).

Otherwise its saturated rank-one destabilizer is a line bundle $A\equiv aH$, and

$$
0\longrightarrow A\longrightarrow G\longrightarrow I_T\otimes B\longrightarrow0,
\qquad B\equiv bH,
\qquad a+b=k,\quad a>k/2.
$$

Generic generation supplies a nonzero section of the quotient, so $b\ge0$. If $b=0$, that section trivializes $B$ and forces $T$ to be empty. Since $A$ is ample, $H^1(X,A)=0$; the sequence splits and $c_2(G)=0$, contrary to its nonempty zero curve. Therefore $a,b\ge1$, and

$$
Hc_2(G)=abV+H[T]_1\ge(k-1)V,
$$

where $[T]_1$ is the effective curve cycle. This proves (10), with torsion twists allowed throughout. Combining (9)–(10) yields

$$
\boxed{e\ge(k-m)(k-1)V\ge mV\ge V.}
\tag{11}
$$

Thus standard generated subcanonical curves do not produce a degree independent of the primitive volume by this rank-three construction. In particular, if $C$ is the complete intersection of divisors of numerical classes $aH,bH$, then

$$
e=(a+b-m)abV,
$$

and every positive value is at least $V$. This exclusion does not concern curves outside the stated rank-two construction.

## The jet map comparison

Let $H$ now be an actual integral nef-big minimum movable-volume selector in the nonfibred class. Put $V=H^3$. Freeness of its complete system is not assumed. For distinct points $q_i$ and an integer $m\ge1$, choose a subspace

$$
W\subseteq H^0\left(X,H\otimes\bigcap_{i=1}^NI_{q_i}^{m}\right),
\qquad\dim W\ge6.
\tag{12}
$$

Section atomicity removes a fixed prime divisor. A curve image is impossible: Stein factorization gives a rational curve base, with $H\sim dD$ for an integral movable $D$; minimum volume forces $d=1$, while a degree-one line bundle on the base has at most two sections. For a six-dimensional $W$, a surface image gives $h^{1,1}(X)+h^{2,1}(X)\le42$ by the inherited [surface-projection theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-selector-surface-projection-bound.md). That theorem explicitly allows an arbitrary six-dimensional subsystem and arbitrary coordinate base; it requires neither a quadric relation nor freeness of $H$. Outside that bounded alternative, $W$ therefore has three-dimensional image.

Blow up the selected points, and suppose that

$$
Q=a^*H-t\sum_{i=1}^NE_i
\quad\text{is nef for some }0\le t\le m.
\tag{13}
$$

Resolve the actual base ideal of $W$ further, with moving part $M$. On that common resolution $M$ is free, the pullback of $Q$ is nef, and $Q-M$ is effective. Consequently

$$
\boxed{
M^3\le Q^3=V-Nt^3.
}
\tag{14}
$$

Indeed, $Q^3-M^3=(Q-M)(Q^2+QM+M^2)\ge0$. A general linear projection of the actual three-dimensional image to $\mathbf P^3$ then has composite degree $M^3$. Thus (14) is a degree bound for an actual rational map, even when $a^*H-m\sum E_i$ has additional base curves or fails to be nef.

The jet count

$$
h^0\left(X,H\otimes\bigcap I_{q_i}^{m}\right)
\ge h^0(X,H)-N\binom{m+2}{3}
\tag{15}
$$

alone supplies neither (13) nor generation of the higher-jet ideal. Without (13), the formal number $V-Nm^3$ is not substituted for the moving cube. The following application supplies (13) independently.

## Producing the nef comparison class

The inherited [minimum-selector local-degree theorem](../../calabi-yau-threefold-hodge-bounds/work/minimum-volume-birationality.md) supplies

$$
HC\ge V^{1/3}/3,\qquad H^2S\ge V
\tag{16}
$$

for every integral curve $C$ and prime surface $S$ through a point outside a fixed proper closed subset. The curve assertion comes from the theorem's covering-family inequality $V\le27(HC)^3$ and its bounded-Chow common-open argument: take $b=\lceil V^{1/3}/3\rceil-1$, for which $V>27b^3$, and use its open set $U_b$. This concerns all curves meeting that open set, not just curves appearing as projection images. The surface assertion is the same theorem's exclusion of the finitely many small rigid prime surfaces.

For every $\alpha<V^{1/3}/3$, (16) and $H^3=V$ give $H^rY>(r\alpha)^r$ for dimensions $r=1,2,3$ outside that exceptional set. Hence [Ein–Küchle–Lazarsfeld, *Local positivity of ample line bundles*, Theorem 3.1](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf#page=16), followed by a countable limit, gives

$$
\epsilon(H;1)\ge V^{1/3}/3
\tag{17}
$$

at a very general point. The theorem applies to nef and big line bundles, so no free or ample replacement is required.

For $N\ge2$ very general points, [Küchle, *Multiple point Seshadri constants and the dimension of adjoint linear series*, Theorem 1.1](https://www.numdam.org/article/AIF_1996__46_1_63_0.pdf#page=4) now gives

$$
\epsilon(H;N)\ge
\min\left\{
\frac{V^{1/3}}3,
\frac{V^{1/3}(N-1)^{2/3}}N
\right\}.
\tag{18}
$$

Its additional term $V^{1/3}/2$ is larger than the first displayed term and is therefore redundant here. The same local-positivity application is used for the surface-volume construction in [selector-volume-deficit.md](selector-volume-deficit.md).

Set

$$
m=\lfloor V^{1/4}\rfloor\ge20,
\qquad D_m=m(m+1)(m+2),
\qquad N=\left\lfloor\frac{V-36}{D_m}\right\rfloor.
\tag{19}
$$

Since $V\ge m^4$ and $(m-3)D_m=m^4-7m^2-6m\le V-36$, we have $N\ge m-3\ge m/2$. Also $V\ge27(m-2)^3$ for $m\ge20$. The two terms in (18) are therefore at least $m-2$: for the second, cube it and use

$$
\frac VN\left(1-\frac1N\right)^2
\ge D_m\left(1-\frac2m\right)^2
=\frac{(m+1)(m+2)}m(m-2)^2
\ge(m-2)^3.
\tag{20}
$$

Thus $Q=a^*H-(m-2)\sum E_i$ is nef for the chosen very general points.

On the other hand, nef-big vanishing, Riemann–Roch, and $c=c_2(X)H\ge0$ give

$$
h^0(X,H)=\frac{2V+c}{12}\ge\frac V6.
$$

The actual jet kernel in (15) consequently has dimension at least

$$
\frac V6-N\frac{D_m}{6}\ge6.
\tag{21}
$$

Choose a six-dimensional subspace of this kernel. The preceding dimension gate and (14) yield either the Hodge bound $42$ or an actual rational map to $\mathbf P^3$ with

$$
\boxed{\deg f\le V-N(m-2)^3.}
\tag{22}
$$

For the stated numerical constant, put $x=V^{1/4}$ and $a=m-2$. Since $N\ge(V-36)/D_m-1$,

$$
\frac{V-Na^3}{x^3}
\le x\frac{D_m-a^3}{D_m}
 +\frac{a^3}{x^3}\left(1+\frac{36}{D_m}\right)
\le\frac{(m+1)(9m^2-10m+8)}{D_m}+1+\frac{36}{D_m}
\le10.
\tag{23}
$$

The final inequality is equivalent to $(28m-8)(m+1)\ge36$, valid in the stated range. Equations (22)–(23) prove (A). All additional base curves, nonreduced base structure, and exceptional fixed components remain in the effective difference $Q-M$; no equality between a formal blowup cube and the map degree has been assumed.

## Remaining production requirement

The bundle route now has an exact low-degree input and two proved restrictions: large twists destroy the extension needed to repair a small reflexive point defect, and generated rank-two subcanonical curves force the rank-three degree to be at least the primitive volume. The residual-pencil construction outside these cases remains open.

The jet construction now produces an actual rational map of degree at most $10V^{3/4}$ outside the explicit bounded alternative, with no complete-system freeness hypothesis. It does not make the degree absolute. Reapplying it to the same source keeps the same minimum trace $H$ and the same $V$; no iteration to a bounded degree has been established. Neither construction here proves nonbig extraction support for its new map. Consequently no unrestricted Hodge bound follows from this note.
