# A collided chain with an additional conic fibre

Date: 2026-10-25. Status: new endpoint removal theorem, pending separate mathematical review. A degree-five endpoint obtained by attaching once on a different smooth fibre of a marked degree-six chain is eligible in both numerical cases. Dependence gives a full smoothing with Hodge change $(-2,+3)$. Independence permits a targeted divisor program restoring the degree-six surface and exposing its already-smoothable rank-two target. Outside fibre types are unrestricted.

## Endpoint and conclusion

Let $f:X\to Y$ be the carried projective crepant semismall morphism from a smooth strict projective Calabi–Yau threefold. Assume it has exactly one exceptional prime $E$, and

$$
-E\text{ is nef over }Y.
\tag{1}
$$

Assume that $E$ is a smooth rational surface ruled over $\mathbf P^1$, with cube five and exactly two singular fibres:

* a reduced chain $L_1$–$R$–$L_2$ with self-intersections $(-1,-2,-1)$;
* a simple line pair $A+B$ on a different ruling fibre.

Write $F$ for the general ruling class, $r=[R]$, and $V_0=\langle F,r\rangle$. Retain the marked degree-six geometry of either the [degree-seven smooth-point chain](degree-seven-smooth-point-attachment-chamber.md) or the [unequal repeated degree-eight chain](degree-eight-repeated-attachment-smoothing.md). Equivalently, after relabeling the ends, its classes have the form

$$
[L_1]=F/2-c r,\qquad
[L_2]=F/2-(1-c)r,
\qquad 0\le c<1/2.
\tag{2}
$$

Here $c=0$ is the degree-seven antecedent; $0<c<1/2$ is the unequal degree-eight antecedent. In both cases $F,r$ are independent. Suppose the additional line pair came from an actual ordinary external attachment $\Gamma$ on a different smooth ruling fibre, so its marking is

$$
[A]=-[\Gamma],\qquad [B]=F+[\Gamma].
\tag{3}
$$

Work after [weighted small-transition saturation](zero-label-rank-two-nodal-saturation.md). In particular every primitive small contraction on every allowed flop model is a single ODP, and every projective small target is nodal.

Then there is an actual projective transition removing the carried null prime. More precisely:

* If $[\Gamma]\in V_0$, an exact rank-two target with exceptional locus $E$ has a full projective smoothing with

$$
\boxed{(\Delta h^{1,1},\Delta h^{2,1})=(-2,+3),\qquad \Delta S=1.}
\tag{4}
$$

* If $[\Gamma]\notin V_0$, projective flops produce an exact rank-two collided degree-six target, and its established smoothing gives $\Delta S\ge-1$.

Both branches decrease the carried null-prime count and increase $\Phi=h^{1,1}+5h^{2,1}$ by at least three. The usual carried Hilbert-polynomial and actual-minimum transport applies in its established nonfibred scope. The theorem requires the stated nef endpoint; it does not assume that an arbitrary unfinished negative-divisor program has already reached it.

## Geometry away from the exceptional surface

Every contracted curve outside $E$ has both $ED\ge0$, by effectivity, and $ED\le0$, by (1). It is disjoint from $E$. Connectedness of the fibres then puts its image away from $f(E)$: a fibre over that image curve already contains a ruling fibre in $E$ and cannot acquire a disjoint component.

The actual reduced image of $E$ is a smooth rational curve. Indeed relative Kawamata–Viehweg vanishing applied to $\mathcal O_X(-E)$ makes

$$
\mathcal O_Y\longrightarrow f_*\mathcal O_E
\tag{5}
$$

surjective. The Stein factor of the ruling is $\mathbf P^1$, so (5) identifies that smooth curve with the reduced image. This also verifies the centre hypothesis needed for the [nef exceptional-centre blowup theorem](nef-exceptional-centre-blowup-production.md).

These facts separate all outside fibre geometry from a neighborhood of the two marked ruling fibres. No ordinary-node assumption on the original outside fibres is used in the exposure arguments below.

## The dependent case has an exact target

Suppose $[\Gamma]\in V_0$. Then every vertical curve of $E$ lies in $V_0$, so its vertical ambient span has dimension two. The effective internal curve $R$ satisfies

$$
ER=0,\qquad EF=-2.
\tag{6}
$$

The [one-prime nef-endpoint exposure theorem](one-prime-nef-endpoint-exposure.md) therefore gives, after flops disjoint from $E$, an actual factor

$$
X'\xrightarrow{g}Z\longrightarrow Y,
\qquad \operatorname{Exc}(g)=E,
\qquad \rho(X'/Z)=2.
\tag{7}
$$

In particular all outside exceptional curves have been excluded from this factor.

The small contraction defined by $-E$ contracts exactly $R$. Saturation makes its target $W$ a single-ODP target. The centre-blowup theorem identifies it as $W=\operatorname{Bl}_C Z$, where $C\simeq\mathbf P^1$ is the actual reduced image curve. At the chain point the equations are the collided equations

$$
Z:\ xy=z^2(z^2-t^2),\qquad
W:\ UV=z^2-t^2.
\tag{8}
$$

At the other marked point they are the ordinary conic equations $xy=tz^2$, with smooth blowup. Away from the two marked points the transverse type is $A_1$.

## The extra simple fibre removes the obstruction group

Put $h=h^{2,1}(X')$, $n=h^{1,1}(X')$. The cotangent sequence at the collided point is the one calculated in [the collided-target theorem](degree-seven-collided-target-smoothing.md#the-extra-cotangent-contribution). The additional simple conic fibre contributes one further critical point of the surface ruling and no additional small-resolution curve.

More explicitly, write $B_0=\Omega^1_{X'/Z}$, $\mathcal A=\ker(\Omega^1_{X'}\to B_0)$ and $M=g^*\Omega_Z^1$. If $j:E\hookrightarrow X'$ and $i:R\hookrightarrow X'$, the sequences are

$$
0\longrightarrow i_*\Omega_R^1\longrightarrow B_0
\longrightarrow j_*\Omega^1_{E/C}\longrightarrow0,
\qquad
0\longrightarrow G\longrightarrow M\longrightarrow\mathcal A\longrightarrow0,
\tag{9}
$$

$$
G=j_*(\omega_E\otimes p^*\mathcal O_C(1)).
\tag{10}
$$

The exponent in (10) is $d-4=1$. The critical scheme $Q$ of $p:E\to C$ has length three: two nodes of the chain and the node of the other line pair. Thus $P=\mathcal Ext^2(B_0,\mathcal O_{X'})$ fits into

$$
0\longrightarrow\mathcal O_Q\longrightarrow P
\longrightarrow i_*\mathcal O_R\longrightarrow0,
\qquad h^0(P)=4,\quad H^1(P)=0.
\tag{11}
$$

The free deformation line is

$$
L=K_C^2(2p_0+p_1)=\mathcal O_C(-1).
\tag{12}
$$

Consequently $\operatorname{Ext}^1(G,\mathcal O_{X'})=H^0(L)=0$. The ruling boundary and the rank-two divisor-restriction map give the same dimensions $h^1(T')=h$, $h^2(T')=n-1$ and $\dim\operatorname{Ext}^2(\mathcal A,\mathcal O_{X'})=n-2$ as in the collided degree-six calculation. With (11), the local-to-global sequence gives

$$
\boxed{\dim T\operatorname{Def}(Z)=h+4-1=h+3.}
\tag{13}
$$

The finite torsion in $\mathcal T_Z^1$ has no first cohomology, and (12) gives $H^1(\mathcal T_Z^1)=0$. The canonical Calabi–Yau unobstructedness criterion of [Gross, Theorem 2.2 and Remark 2.17](https://arxiv.org/pdf/alg-geom/9506022#page=15) therefore makes $\operatorname{Def}(Z)$ smooth of dimension $h+3$.

The single-node target $W$ has smooth deformation base of dimension $h$. Hence there are reduced arcs of $Z$ outside its blowdown image. The singular-curve argument used in the [collided-target smoothing proof](degree-seven-collided-target-smoothing.md#a-reduced-deformation-leaving-the-curve-blowup-locus) shows that their general targets have only isolated singularities: persistence of the singular curve would give, by blowing it up, a deformation of the actual central blowup $W$.

## The proper partial target cannot absorb the deformation

The projective central partial resolutions can be read from the two disjoint local fibre configurations. The old chain has the four- or six-chamber graph already proved in the cited degree-seven and degree-eight notes. The new simple conic fibre has three local models: the conic model and its two ordinary external-curve models.

All relative curve classes lie in $\langle F,r\rangle$. Normalize a divisor by $DF=1$. Its remaining coordinate $Dr$ makes the projective fan the one-dimensional common refinement of those two local chamber diagrams. This is an actual fan: a rational marked divisor has a projective nef model by the finite relative divisor program. At each marked point the nef condition is exactly the local component-degree condition, so the local choices determine that model.

The new pair has the form $F/2\pm tr$ with $t\ne0$. The nonvanishing follows also from its attachment origin: $t=0$ would make the original effective external curve $[\Gamma]=-F/2$, impossible on a projective ancestor with effective $F$. At the two divisorial boundaries $DF=0$, one component of this pair has negative degree until it is flopped out of the surface. Thus the new fibre is external at either boundary and does not change the endpoint surface degree of the old diagram.

It follows that the only proper divisorial partial targets are primitive degree-seven targets when $c=0$, or primitive degree-eight targets when $c>0$. Both are nonsmoothable by the accepted [degree-seven obstruction](degree-seven-type-iii-obstruction.md) and [maximal-rank degree-eight obstruction](nonprimitive-conic-tangent-rank.md#why-maximal-rank-forbids-every-smoothing-component). Every proper small face has rank one and is a single ODP by saturation. Coincident walls that would contract more than one curve are already excluded by that saturation condition.

Now apply the total-space small factorialization step of [Gross, Lemma 1.6](https://arxiv.org/pdf/alg-geom/9512002#page=12) to the isolated deformation. Its central crepant partial resolution $Z'\to Z$ is smoothable, because its general terminal $\mathbf Q$-factorial fibres are smoothable and versality is open. None of the proper singular partial targets just listed can be $Z'$. A smooth central partial resolution is excluded by the rational Cartier-divisor persistence argument from the collided-target proof: the continued exceptional divisor would map horizontally with central image only a curve.

Therefore $Z'=Z$, and $Z$ itself has a full smoothing. Its ample line bundle extends, making the smoothing projective.

## Exact Hodge change

The surface term of the cotangent class (9) has integrated third Chern character $2d-14=-4$, while $i_*\Omega_R^1$ contributes $-1$. Hence the virtual Euler defect is ten. For every actual smoothing,

$$
e(X')-e(T)=10,\qquad
\delta+\Delta h^{2,1}=5,
\qquad
\delta=h^{1,1}(X')-h^{1,1}(T)\le2.
\tag{14}
$$

Thus $\Delta h^{2,1}\ge3$. Openness of versality and the smooth base dimension (13) give the reverse inequality $h^{2,1}(T)\le h+3$. Equality follows, proving (4) and

$$
\Delta\Phi=-2+5\cdot3=13.
\tag{15}
$$

The [single-divisor specialization theorem](single-divisor-smoothing-null-prime-decrease.md) applies to (7) and its smooth rational centre, giving the required null-prime decrease.

## The independent case uses a targeted program

Suppose instead $[\Gamma]\notin V_0$. Choose a rational divisor class

$$
D\in V_0^\perp,
\qquad D[\Gamma]>0,
\tag{16}
$$

avoiding the annihilator of every extremal-ray class on every projective flop model whose normal is outside $V_0$. There are finitely many such hyperplanes. The positive condition in (16) leaves a nonempty relatively open set because $[\Gamma]\notin V_0$.

The one-prime movable cone is the halfspace $DF\ge0$, so $D$ is movable. Its global directed program consists of projective flops. Over the old chain every component has degree zero; no negative step can change that neighborhood. Over the new simple fibre, (3) gives

$$
DA=-D[\Gamma]<0,\qquad DB=D[\Gamma]>0.
\tag{17}
$$

The local nef endpoint is therefore the ordinary flop of $A$, reversing the absorption of the additional attachment. This restores a smooth degree-six surface with the old chain and leaves the external curve $\Gamma$ with positive $D$-degree. The three-model local conic calculation shows that no further negative step is possible there. Every other possible negative step is over a point away from the image curve, by the earlier separation argument, and hence preserves this surface and its marked chain.

At the global nef endpoint, let $q$ be the contraction of $D$. Its zero curve space is contained in $V_0$ by the generic choice of $D$, and contains $V_0$ because it contains the unchanged ruling and chain. Thus $\rho(q)=2$. Its exceptional prime is the restored degree-six surface.

Any additional zero curve is outside that surface. The one remaining external attachment has positive degree and is not among them; all other outside curves lie over the previously separated off-centre points. Their intersection with the surface is zero. Such a zero curve has class in $V_0$ and is annihilated by $E$, so it is a positive multiple of $r$.

The internal curve $R$ is still present. Since $r^\perp$ meets the one-prime movable interior $DF>0$, [movable multicurve exposure](movable-orthogonal-multicurve-wall.md) would turn $R$ and that outside curve into a primitive small contraction with at least two components. Saturation excludes this. Hence there are no additional zero curves, and

$$
\operatorname{Exc}(q)=E_{\mathrm{restored}},
\qquad \rho(q)=2.
\tag{18}
$$

This is the exact collided degree-six target of the corresponding degree-seven or degree-eight theorem. Its full smoothing gives $\Delta S\ge-1$ and strict null-prime decrease. Its Euler defect is six and its Picard loss is at most two, so $\Delta\Phi\ge3$.

The program (16) is prescribed by the old marked curve span. It does not require following an arbitrary remaining $(-E)$ program or assuming a projective face for the original extra attachment. It also does not require an exact-support hypothesis on the initial carried map.

## A marked degree-six chain cannot stop the program

There is a finite-program consequence without assuming that the degree-six stage is already nef. Suppose an actual carried one-prime factor $f_0:X_0\to Z_0$ has smooth reduced centre $C\simeq\mathbf P^1$, generic transverse type $A_1$, and canonical hypersurface target along $C$. Assume its smooth rational exceptional divisor is one of the marked degree-six rank-two chains in (2), and retain weighted saturation on all flop models. Isolated singularities of $Z_0$ away from $C$ are allowed.

Run the finite projective $(-E)$ program over this fixed target. Its existence is the one-prime movable-cone argument: $-E$ is positive on the generic ruling, and with only one exceptional prime the program has only small steps. If there is no negative wall, the [rank-two nef-endpoint theorem](one-prime-nef-endpoint-exposure.md) and the corresponding collided degree-six smoothing already give the removal.

Otherwise consider its first negative wall. On the current smooth degree-six surface, the marked fibre components have $E$-degrees $0,-1,-1$, while every other ruling fibre has degree $-2$. Hence this wall is external to $E$. It is an ordinary single-curve wall by saturation. The [smooth-centre conductor identity](internal-flop-centre-conductor.md#numerical-budget-without-a-placement-restriction) gives intersection number one, so the attachment is transverse at a smooth point of the surface.

It cannot meet the marked chain. A class dependent on its vertical span is excluded by [dependent-chain attachment exclusion](dependent-chain-attachment-exclusion.md). An independent class gives the actual noncommuting rank-two removal of [extra-chain attachment removal](rank-two-chain-extra-attachment-removal.md), which weighted saturation excludes. These results include attachment at the chain nodes.

The first remaining negative wall therefore meets a different smooth ruling fibre. Its ordinary flop gives exactly the degree-five chain-plus-pair surface of this note.

If the program stops there, the endpoint theorem above removes the prime, whether the attachment class was dependent or independent. If any further negative wall occurs, the same conductor identity gives $E_iC_i=1$ at that wall and every later wall, including internal or nonnormal stages. The ordinary flop formula consequently gives

$$
E_{i+1}^3=E_i^3-1,
\qquad E_{\mathrm{endpoint}}^3\le4.
\tag{19}
$$

The fixed target retains its smooth centre, and the normalization of the transformed divisor remains rational under these birational transforms. The [actual small conic blowup production](nef-exceptional-centre-blowup-production.md) and [removal through a central partial model](off-centre-node-partial-model-removal.md) therefore apply to the finite nef endpoint. They give an actual transition $X'\to P\rightsquigarrow T$ with prime decrease and $\Delta\Phi\ge0$, allowing $P$ to differ from $Z_0$. Weighted saturation supplies the required nodality of the small blowup model, including every off-centre singularity. No full smoothing of $Z_0$ is asserted in this branch.

Thus every outcome of this finite program gives an actual removal. In the stated actual one-prime and smooth-centre scope, reaching a marked rank-two degree-six chain is sufficient; it is no longer necessary to assume in advance that the chain is a nef endpoint. The dependent degree-five branch has $\Delta\Phi=13$, the restored degree-six branch has $\Delta\Phi\ge3$, and the lower-degree endpoint branch has $\Delta\Phi\ge0$ by its proved potential estimate. The combined conclusion is compatible with the same weighted saturation.

## Scope of the new endpoint

The endpoint theorem allows arbitrary outside fibres because it constructs an appropriate factor. The finite-program corollary also allows off-centre singularities: if the degree drops to at most four, the central-partial-model theorem handles them while preserving the weighted estimate. It requires an actual one-prime factor with the stated smooth rational centre and generic hypersurface geometry throughout the fixed-target program.

Several carried exceptional primes and singular image centres remain outside these conclusions. The positive result is an actual removal for the stated degree-five endpoint, and for a marked degree-six chain in the additional fixed-target scope of the preceding corollary.
