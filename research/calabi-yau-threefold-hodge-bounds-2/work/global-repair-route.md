# Global repair and source-field control

Date: 2026-10-28. Batch baseline: bd9e8da. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** The new integral-Weil construction gives a uniform minimum-volume comparison across every singular transition covered by the actual rational-transfer theorem. Actual proper fields of degree at most six and fixed section codimension and quadratic-generator count are now Hodge bounded in the smooth Picard-one free-minimum scope. An independent module-growth argument excludes all three-generator surface-incidence components dominating the parameter plane, including rank jumps. The birational-field, growing-generator and general model-production cases remain.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. The preceding [model-production synthesis](model-production-route.md) retains the full-Hodge estimate
$$
s(X)=h^{1,1}(X)+h^{2,1}(X)
<36\,243\,581\,184\,\mu(X)^{3/4}
$$
on its actual high-volume residual scope $\mu(X)\ge168^4$, with the separate bounded alternatives unchanged. New deductions in the present batch await separate mathematical review.

## An integral Weil class gives an actual movable class on the original field

The [movable-extraction theorem](transition-denominator-repair.md#original-field-movable-extraction) applies to an actual projective crepant morphism
$$
g:X\longrightarrow Y
$$
from a smooth strict projective Calabi–Yau threefold to a canonical $K$-trivial target. Its input $A$ is an **integral Weil**, $\mathbf Q$-Cartier nef-big divisor on $Y$. Birkar's dimension-three, $1$-lc birationality theorem supplies one universal $m_3$ for which the reflexive Weil system $|m_3A|$ is birational. It does not require $m_3A$ to be Cartier.

For $P=g^*A$, the actual section comparison is
$$
g_*\mathcal O_X(\lfloor mP\rfloor)=\mathcal O_Y(mA)
\qquad(m\ge0).
$$
The theorem takes $\lfloor m_3P\rfloor$ on the smooth source and removes its fixed divisorial part. The resulting divisor $M$ is integral, big and movable, its section ratios give a birational map, and
$$
\boxed{
M\le m_3P,\qquad
\operatorname{vol}_X(M)\le m_3^3A^3,\qquad
\mu(X)\le m_3^3A^3.
}
$$
Thus the original source minimum applies to a constructed divisor in the original function field.

The input is not an arbitrary small rational nef class. Integrality of the target Weil divisor is essential. Likewise, the result does not substitute the numerical cube of a non-nef strict transform for its complete volume. The round-down and fixed-divisor removal give the actual divisor comparison that controls volume.

## Three-generator dominant-plane surface incidence is excluded

The [module-growth theorem](higher-conductor-repair.md) works with the actual free source minimum, $V\ge730$, $0\le c_2H\le2V$, and
$$
r=h^0(H)\ge122,\qquad
Q=R/\mathbf C[R_1],\qquad
P(-3)^h\longrightarrow P(-2)^g\longrightarrow Q\longrightarrow0.
$$
Here $g=\dim Q_2$ counts primitive quadratic ring generators. For $g=3$, the actual degree-three source budget and the growth of the generic kernel image force
$$
\boxed{r\le82}
$$
whenever the generic parameter kernel is one-dimensional with surface image. Every incidence component with surface image that dominates the full parameter plane has exactly that generic kernel. Thus **no such dominant-plane surface component occurs**, even when the incidence has rank jumps or non-Cohen–Macaulay structure.

Every remaining surface component is birationally ruled over the normalization of a proper integral curve $B\subset\mathbf P^2$ by actual lines of the complete first image. If $b=\deg B$, its reduced surface $Z$ and full inverse divisor cycle $D_X$ satisfy
$$
\boxed{\deg Z\le b(r-2),\qquad
0<H^2D_X=2\deg Z\le2b(r-2).}
$$
The inverse-cycle multiplicities are retained; it is not identified with a thicker conductor scheme. For $b=1$ the cycle has degree below $V$, and for $b=2$ it does so when $c_2H<V+24$, including the high-volume residual range. Each prime then has the inherited individual crepant contraction. At Picard rank one these cycles are impossible, so the remaining high-volume surface parameter curves have degree at least three.

For fixed general $g\ge3$, the same argument gives $r\le(4g-3)^2+1$ only under the stated generic-kernel-one and surface-image hypotheses. It does not bound every normalization defect. Curve or point images, the degree of a surviving parameter curve, and growing $g$ remain uncontrolled. A ruling of the defect surface does not by itself give a fibration of the Calabi–Yau source.

## The constant-kernel contraction retains a conditional Weil consequence

The [conductor Weil theorem](conductor-weil-bound.md) retains precisely the actual source hypotheses of the earlier higher-conductor construction: a free minimum integral movable selector with $V=H^3\ge730$ and $0\le c_2H\le2V$, three primitive quadratic generators, and normalization-module coefficient incidence of constant kernel rank one on **all** of $\mathbf P^2$, with surface image. The source selector is ample, or its established ample model is small with isolated terminal Gorenstein singularities.

The existing construction gives an $H$-trivial smooth flop model and a projective crepant contraction
$$
\beta:X^+\longrightarrow W,\qquad
D^3=8(d-2)^2,\qquad d\ge3,
$$
with $W$ canonical and $K_W\simeq\mathcal O_W$. Its exceptional relation is
$$
H\equiv\alpha D-A,\qquad
\alpha=\frac{d}{2(d-2)},\qquad A\text{ rational and }\beta\text{-exceptional}.
$$
Strictness makes the numerically trivial Cartier class torsion after clearing its denominators upstairs. Hence $H+A\sim_{\mathbf Q}\alpha D$. This rational linear equivalence, rather than a numerical pushforward, supplies the actual descended integral Weil divisors
$$
B=\beta_*H,\qquad D_W=\beta_*D,\qquad
B\sim_{\mathbf Q}\alpha D_W.
$$
The integer combination
$$
\boxed{C=2B-D_W\sim_{\mathbf Q}\frac{2}{d-2}D_W}
$$
is consequently $\mathbf Q$-Cartier and ample, with
$$
\boxed{C^3=\frac{64}{d-2}.}
$$
Its integrality comes from the displayed combination of actual divisors; no arbitrary rational rescaling has been substituted.

Applying movable extraction to this same target gives
$$
\boxed{
V\le\frac{64m_3^3}{d-2}\le64m_3^3.
}
$$
The specified conditional construction is therefore birationally and Hodge bounded. No source covering degree, point-fibre topology injection, smoothability assertion, or common denominator estimate is needed. The earlier positive exceptional prime remains a valid precursor, but an aggregate Hodge-charge inequality is not part of this closure.

The module-growth result above excludes this constant-kernel surface sector when the full actual degree-three source data are imposed. The contraction and Weil deduction remain valid conditional arguments, rather than a separate surviving high-volume branch. Incidence over a proper parameter curve and lower-dimensional defects need not supply the relation with $\alpha=d/[2(d-2)]$; the Weil argument does not close them. The full-Hodge $O(V^{3/4})$ estimate is not needed for its conditional volume bound.

## A singular transition has a uniform reverse volume comparison

The [transition consequence](transition-denominator-repair.md#singular-transition-consequence) applies to the existing rational-transfer output: an actual projective small transition with isolated terminal Gorenstein central model, smooth projective small crepant resolution, and a projective smoothing with smooth total space. The endpoint minimum may be nef only on a smooth flop model.

That construction produces a canonical $K$-trivial central model with an integral Weil $\mathbf Q$-Cartier nef-big divisor whose cube is the chosen endpoint volume $v$. Movable extraction now gives
$$
\boxed{\mu(X)\le m_3^3v.}
$$
In particular, for a transition induced by a source-minimizing polarization,
$$
\boxed{\mu(W)\le\mu(X)\le m_3^3\mu(W).}
$$
This replaces the old uncontrolled $d^3$ factor. It also handles the fixed-divisorial specialization that was outside the earlier effective flop-cost formula.

Every actual projective nodal full transition has an available transverse smoothing representative with the same endpoint spectrum, so the uniform comparison applies to that entire class. No universal smooth-total representative is asserted for nonnodal cDV transitions. No bounded endpoint or uniform transition-chain length is produced.

On the source's recorded high-volume residual scope, the retained Hodge estimate yields the one-step consequence
$$
s(X)<36\,243\,581\,184\,
m_3^{9/4}\mu(W)^{3/4}.
$$
The endpoint volume remains an explicit parameter. This does not turn an arbitrary chain into an absolute Hodge bound.

## Exact-pair Cartier transfer has only point support left

The [Cartier-extension theorem](transition-cartier-extension.md) concerns the particular relative nef model used above. Its final fourfold is $\mathbf Q$-factorial Gorenstein terminal. The non-Cartier locus of the transported integral Weil divisor is finite, and every fractional pullback coefficient is on a point-centred crepant prime above that set. Curve-centred ADE divisors contribute no denominator.

Each possible bad point is non-lci on both the total space and the central fibre. If those point germs are lci, or if no crepant point divisor lies above them, the original rational class is integral and retains the exact endpoint pair $(v,c)$. Otherwise the point-index problem remains. A local vertical flop of a nodal smoothing creates index two, so lci or Cartier preservation cannot be assumed from the original smooth total space.

That local model is not a compact strict Calabi–Yau counterexample and does not prove unbounded indices. The exact-pair question is now separate from volume control: the integral-Weil extraction already gives the universal volume comparison without resolving these point denominators.

## An actual point-adjoint objective directly bounds the Hodge sum

The [weighted point-Hodge theorem](adjoint-hodge-bound.md) starts with an actual small crepant terminal Gorenstein ample presentation of the source minimum $H$, and an actual blowup of distinct points carrying both integral nef-big divisors
$$
A_T=\pi^*H-\sum r_iE_i,\qquad
L_T=A_T+K_T=\pi^*H-\sum(r_i-2)E_i,\qquad r_i\ge2.
$$
Write $\nu=L_T^3$. Weight-two centres can be discarded without changing $\nu$; let $N$ count the remaining centres and put
$$
Q=\sum(r_i-2)^2,\qquad q=1536,\qquad c=c_2(X)H.
$$
The actual point centres avoid the old small exceptional locus, because nefness of $A_T$ would otherwise fail on an old $H$-null curve.

For the normalized unequal-weight target, $L_Z$ is strictly positive on every curve and $L_Z-K_Z$ is nef-big. Effective basepoint freeness therefore makes its generated morphism finite, proving ampleness. This supplies the actual smooth surface needed by the earlier full-source mod-two argument, without assuming that the unequal weights lie on a common interpolation ray.

The resulting exact estimate is
$$
s(X)\le q^3\nu+2q^2Q+(q+48)c-2N-2.
$$
The [point-capacity inequality](point-capacity-repair.md) and the two actual cubes give
$$
c\le10\nu+36,\qquad Q\le\nu/6.
$$
Consequently
$$
\boxed{s(X)\le3\,624\,680\,928\,\nu+57\,022-2N.}
$$
This depends directly on the supplied point-adjoint objective, rather than the larger source minimum cube.

If the supplied point pair attains $\mu_{\rm adj}(X)$, that minimum can replace $\nu$ in the displayed bound. No theorem here supplies such a point presentation for every adjoint minimizer. General curve centres, infinitely near centres and an arbitrary nef selector without the required small ample presentation remain outside this argument. A uniformly bounded actual point objective would now suffice for Hodge boundedness in this scope, but no absolute objective bound is asserted.

## The entire conductor base scheme has a bounded presentation

The [global conductor theorem](global-conductor-repair.md) retains the exact smooth Picard-one, ample free minimum and smooth elliptic inverse-conductor scope of the birational line-conductor model. The entire base scheme $\mathcal B$ of
$$
U_2=H^0(X,\mathcal I_D^2(H))
$$
is now a quotient of the actual full section ring in the fixed weighted space $\mathbf P(1^6,2)$, with equations of weighted degree at most four. This includes nilpotents, additional components and embedded points. Its $2$-Veronese lies in fixed $\mathbf P^{21}$ and is cut by linear and quadratic equations.

Using the monic quadratic equation first gives a finite flat double cover of $\mathbf P^5$. Four actual containing cubics then give the degree bound
$$
\boxed{\deg_{2H}\mathcal B\le324.}
$$
A generic Artin-intersection refinement gives
$$
\boxed{
2k^2+\sum_i\kappa_iw_i\le162,\qquad
k\le9,\qquad \sum_i\kappa_iw_i\le154,
}
$$
where $k\ge2$ is the generic source normal order along $D$, and $w_i$ is the intrinsic width of a reduced irreducible small fibre of canonical degree $\kappa_i\in\{1,2\}$. The coarse width bound $156$, used by the next canonical system, also follows. None requires the first global base ideal to equal the intrinsic relative ideal or the second jet to be nonzero.

Every reduced irreducible full fibre, including every smooth-conic normal type and the rank-one torsor, now has an actual smooth principalization of its intrinsic inverse-canonical ideal with fixed divisor equal to the relative canonical discrepancy. The compact width budget bounds the entire intrinsic operation by $1027$ smooth curve blowups and $25$ point blowups.

Global admissibility still requires equality of the **whole** global and intrinsic base ideals. Under that equality, the pulled-back moving class has cube $V-6$, and its adjoint is generated and big outside the inherited Hodge-$42$ alternative. Its cube is not asserted to remain $V-24$ when conic fibres are included. Reducible or doubled fibres, the rank-one torsor's inverse-square comparison, and global dual generation remain separate requirements.

## The second canonical subtraction gives another controlled source field

The [adjoint-class construction](adjoint-class-repair.md) principalizes the intrinsic inverse-canonical ideal and then takes the complete system
$$
U_3^\sharp=H^0(T,M-2K_T)\subset H^0(X,\mathcal I_D^3(H)).
$$
The superscript retains the infinitely-near discrepancy conditions; this need not be the full third source-jet kernel. Exact inverse-square quotient calculations, together with the global base bound, give
$$
\operatorname{codim}_{H^0(X,H)}U_3^\sharp\le168.
$$
For $V\ge7003$, outside the Hodge-$42$ alternative, its actual generated moving divisor and field satisfy
$$
\boxed{Q^3\le V-30,\qquad
1\le[F:K_3]\le6,\qquad K_3\subseteq K_2\subseteq F.}
$$
This no longer requires the first global base-ideal equality.

The fibre scope is precise: reduced degree-one lines and the proved standard $(-2,-2)$, $(-1,-3)$, and nondegenerate smooth-conic torsor sectors are included. The rank-one conic torsor, reducible conics and doubled fibres still lack the required inverse-square quotient calculation. Principalization of their first inverse-canonical ideal alone is not substituted for it.

In the narrower all-line sector where the first whole base-ideal equality is supplied, the codimension improves to $17$ and $Q^3\le V-48$ throughout $V\ge730$. There is also a big positive-adjoint candidate of volume at most $V-24$, but its nefness is not proved. These systems live on noncrepant blowup models. Their moving cubes cannot be pushed back as equal complete volumes on the original Calabi–Yau, and the integral-Weil extraction theorem does not apply to them without its canonical crepant target.

## A bounded full base closes every proper fixed-codimension field at fixed generator count

The [proper-field theorem](second-conductor-repair.md#the-bounded-codimension-proper-field-theorem) retains the actual smooth Picard-one, ample free minimum and one-generator line-conductor presentation. For fixed $k$, every actual unscaled subsystem $U\subset H^0(X,H)$ of codimension at most $k$, with three-dimensional image and proper field degree between two and six, has uniformly bounded source Hodge sum in terms of $k$.

The whole evaluation base lies in $\mathbf P(1^\ell,2)$ for $\ell\le k$, with bounded weighted equations. Its intrinsic cotangent kernel retains nilpotents and embedded points. The actual conormal section space is uniformly bounded by this intrinsic term and the globally generated rank-three bundle $\Omega_X(4H)|_B$, whose determinant is controlled by $2H|_B$. Thus all Rees-exceptional images lie in one common bounded-dimensional span. For large section count, atomicity excludes every represented source prime above that support, and the full extraction support has Iitaka dimension zero, including target-resolution divisors. The complementary small-section case is already Hodge bounded.

The nonuniruled branch is handled by actual residues, canonical surface volume and faithful cyclic characters of degrees at most six. Consequently **every proper second conductor field is bounded**, with no second-jet rank, generic-normality or global dual-generation hypothesis. The same theorem closes every proper corrected third-field output in the stated codimension-$168$ and codimension-$17$ fibre sectors.

The numerical constants have a narrower role:
$$
s(X)\le553\quad\text{for proper nonuniruled }K_2,
$$
and the corrected third systems have nonuniruled bounds $12169$ and $1297$, respectively. The degree-six second output alone has bound $577$. The all-proper constants also use the bounded-conormal and inherited extraction bounds and are not evaluated numerically.

The [fixed-generator extension](second-conductor-repair.md#a-fixed-quadratic-generator-count) removes the line-conductor hypothesis. Retain the smooth strict Picard-one source with ample free actual minimum, $V\ge730$ and $0\le c_2H\le2V$. Fix $g=\dim(R_2/R_1^2)$. The full ring is generated in weights one and two; its weighted Gorenstein resolution bounds the defining relation degrees by $g+4$. An actual codimension-at-most-$k$ unscaled subsystem therefore has its entire base in
$$
B_U\subset\mathbf P(1^\ell,2^g),\qquad\ell\le k,
$$
with bounded equations depending only on $(k,g)$. The same conormal and whole-extraction argument gives
$$
\boxed{2\le[F:K_U]\le6
\quad\Longrightarrow\quad s(X)\le C(k,g).}
$$
This includes nilpotents, embedded points, all Rees valuations and target-resolution divisors. The constants are existential; no common numerical bound for arbitrary $g$ is supplied. The sharper conductor-order formulas keep their original smooth line-conductor hypotheses.

Actual properness is still unproduced. If $K_2=F$ or $K_3=F$, the bounded extraction span does not turn the Calabi–Yau field into an RC target or lower its original minimum. Neither the fixed-$(k,g)$ theorem nor the dominant-plane exclusion bounds growing $g$. The remaining selection problem is the birational output, the uncontrolled generator count, and an actual global model repair.

## Joint point selection gives a smaller actual objective

The [optimized point construction](point-capacity-repair.md) changes both the equal weight and the point count on the original minimum source. For $x=V^{1/4}\ge1600$, it chooses actual integers $w,n=x+O(\sqrt x)$ and a very-general point blowup with both required integral nef-big divisors and
$$
\boxed{\nu'<8V^{3/4}+32V^{5/8}.}
$$
At an attained point-form adjoint minimum with largest old weight $M$, this forces
$$
M>\frac{6x}{8+32/\sqrt x+48/x}
\ge\frac34x-3\sqrt x-\frac92.
$$
Thus every fixed range $M\le\beta V^{1/4}$ with $\beta<3/4$ is eventually decreased, including balanced near-capacity configurations that the earlier fixed-maximum test missed.

The positivity certificate itself has optimized asymptotic objective $(8+o(1))V^{3/4}$. This is not a lower bound for the actual adjoint minimum. A hypothetical high-weight balanced configuration with bounded residual cube can already have objective $o(V^{3/4})$, so optimizing this certificate cannot exclude that complement.

Combining the constructed objective with the point-Hodge theorem gives, on the same high-volume source scope,
$$
s(X)<28\,997\,447\,424\,V^{3/4}
+115\,989\,789\,696\,V^{5/8}+57\,022.
$$
This is a quantitative refinement of the coefficient. It does not improve the exponent or supply an absolute volume bound.

The [ramification theorem for crossing centres](low-degree-centre-repair.md) addresses another proposed model change. An actual moving incidence family gives
$$
\deg N_{C/T}\ge
(\text{total ramification order}-\text{branch count})
-2\min_i(\text{intersection multiplicity at }q_i).
$$
With at most $3N$ total normalization branches, one positive-weight curve blowup retains asymptotic canonical gap at least $(45/32)V^{3/4}$. A finite disjoint family with at most two branches per active point retains at least $(1/4)V^{3/4}$, allowing arbitrary ramification orders and arbitrarily many centres. These are obstructions to those actual gap-collapse procedures. They do not extend to every overlapping chain or manufacture a smaller admissible pair.

## A cubic fibre makes separated mixed support removable

The [mixed-sheet repair](mixed-sheet-repair.md) uses the actual non-Galois cubic field after finite-duality common-factor division. Its canonical-orbit pencil is now a morphism on the prepared smooth target, with a distinguished fibre satisfying the exact identity
$$
\boxed{F_*=6\Lambda^-+D_0+3D_{\ge1}.}
$$
The two extra terms are the specified reduced transposition supports. Every connected special fibre contains a represented component of $D_0$ with zero coefficient in $C$. Consequently the negative part contains no whole Stein fibre and
$$
\Lambda^-\le F_*/6,\qquad\kappa(Q,\Lambda^-)=0.
$$
The distinguished sheet over each external negative prime is an actual degree-one étale sheet along that entire prime. It identifies the prime with a smooth exceptional ruled divisor on a projective model of the original source.

Write $N_{\rm out}$ for negative support outside $C$. Under the additional actual separation
$$
\operatorname{Supp}C\cap\operatorname{Supp}N_{\rm out}=\varnothing,
$$
the fibre intersection matrix proves that the external part is fixed in the full adjoint system. Thus $\kappa(Q,C+\Lambda^-)=0$, and the ordinary good log MMP gives an effective actual norm boundary
$$
\boxed{\Gamma_0\ge0,\qquad (Q_0,\Gamma_0)\text{ is }1/3\text{-lc},
\qquad3(K_{Q_0}+\Gamma_0)\sim0.}
$$
This extends the previous pure-exceptional sector to separated external mixed sheets. It does not prove canonicality of the finite normalization or eliminate reverse zero components. A Type-B exclusion must still be supplied for the corresponding inherited Hodge-bound application.

When $C$ meets the external support, the extra positive intersection term prevents the fixed-part argument. Negative normal degree alone gives neither an extremal ray nor a projective contraction. The full-fibre rigidity is proved, but rigidity of its sum with the intersecting horizontal divisor remains the actual missing step.

## Projective reverse contact gives an exclusion and a new model

The [ordinary-curve theorem](reverse-contact-repair.md) assumes an ample half-branch bundle $N$, irreducible reduced branch divisor, and an entire resolution by disjoint smooth ordinary singular curves with finite étale direction covers. In this precise global class, at most one curve has multiplicity at least three and its direction cover is connected. The projective monodromy argument excludes reverse type B at every multiplicity; odd multiplicities at least five are impossible.

The normalized double cover over the curve blowup has nef-big Cartier canonical class. If no even curve of multiplicity at least four remains, the original finite normalization is canonical and the inherited cubic quotient theorem bounds the source. If such an even curve remains, the Type-B exclusion gives boundedness once an effective residual model is supplied. The separation theorem above is one source of such an effective model; neither theorem supplies the other's hypotheses automatically.

In a different actual sector, an ordinary quadruple contact along an entire smooth projective curve $C$ on the companion ruled divisor produces
$$
f:X\longrightarrow X_D,
\qquad D=f^*D_0\text{ integral nef-big},
\qquad D_0\text{ ample Cartier},
$$
where $f$ is crepant, is an isomorphism near $D$, and has finite exceptional image. Its exact class and volume relations are
$$
\boxed{3N\sim6D-E,\qquad E\ge0\text{ integral and }f\text{-exceptional},}
$$
$$
\boxed{D^3=g(C)-1,\qquad6D^3<N^3\le8D^3.}
$$
An actual pencil on $\operatorname{Bl}_C X$ also makes $\pi^*D-F_C$ nef of cube zero. That is a fibration on the nonminimal blowup, whose canonical divisor remains $F_C$; it is not yet a fibration of a smooth Calabi–Yau model. Neither the contact genus nor the exceptional point inventory is bounded. The comparison is with the actual half-branch class $N$, which is not asserted to be the source minimum.

## The quartic image has global branch control and bounded coefficient degree

The [quartic branch theorem](ruled-height-repair.md) retains the actual full jet/adjoint field of degree four, with $m=\lfloor V^{1/4}\rfloor\ge51$ and the stated twenty-point reserve. On the normalization of its global image, $B$ is the actual ample Cartier hyperplane class and $w=B^3$. If $\Delta$ is the normalized degree-four ramification divisor and $\mathscr L$ the actual normal-closure field, then
$$
\boxed{4\Delta B^2<65V^{3/4},\qquad w\ge\tfrac72m^3,}
$$
$$
\boxed{\frac{\operatorname{vol}(\mathscr L)}{[\mathscr L:F]}<5740V^{3/4},
\qquad\operatorname{vol}(\mathscr L)<34435V^{3/4}.}
$$
The branch bound includes every divisor of positive $B$-degree, including those vertical for the retained pencil. The canonical-volume estimate allows a noncanonical finite normalization; it uses an injection of regular pluricanonical sections rather than an equality with the resolution's canonical ring.

The actual geometric generic complete canonical image is now normal, projectively normal, Cohen–Macaulay and has rational singularities. Its ideal is generated in degrees at most three. This removes the raw-image normalization problem, while leaving target smoothness and the finite cover's fixed-part defect separate.

The [canonical-table construction](jet-relative-canonical-height.md) supplies the actual generic canonical ring over $\mathbf C(t)$ using splitting-frame variables of canonical weights at most eight. Its multiplication equations have polynomial coefficient degree at most sixteen. The field generators are actual source functions
$$
\frac{\sigma_{n,j}}{s_0^{b_{n,j}}},\qquad
\sigma_{n,j}\in H^0(X,b_{n,j}H),\quad b_{n,j}\le2n\le8,
$$
with auxiliary variables and homogeneous source relations of degree at most sixteen. At each prescribed point their orders retain
$$
\operatorname{ord}\sigma_{n,j}\ge b_{n,j}m-2n,
$$
as well as all inequalities from the full resolved pencil base divisor. The presentation uses at most $84v+8p+7\le88v+23$ variables, where $v$ and $p$ are the generic canonical volume and geometric genus.

Finite-degree vertical torsion is also controlled: the degree-two and degree-three image algebra has total defect at most $11\delta+13p-8\le37v/4+18$, and the full canonical multiplication in degrees five through eight has total defect at most $1022v+52(p+1)$. These are finite-degree statements. They do not establish relative generation in every degree.

The number of variables is not uniformly controlled here. Eliminating a matrix of growing size can create coefficients of unbounded degree even when each original entry has bounded degree. Thus no uniformly controlled rational ruling coordinate is supplied. More fundamentally, neither the normal-closure volume nor its quotient class has yet been transferred to an integral movable divisor on the original source while retaining its exceptional vanishing conditions. The new integral-Weil extraction requires a canonical crepant target and does not automatically apply to this different-field construction.

## Quartic duality produces an actual involution in a larger sector

The [Frobenius repair](quartic-algebra-repair.md) starts with the actual generic degree-four canonical map
$$
h:S\longrightarrow T,\qquad K_S=h^*L+Z,
\qquad P=h_*Z.
$$
Its finite-duality determinant divisor is exactly $P$. Thus $P=0$ permits fixed curves contracted by the map, while recovering a perfect pairing on the finite canonical algebra.

If $T$ is smooth and geometrically a projective plane or Hirzebruch surface, $q(S)=0$, $p_g(S)\ge30$, and $P=0$, the plane case is impossible and there is an actual intermediate field over the original pencil field,
$$
\boxed{R\subset F_1\subset F,\qquad[F:F_1]=[F_1:R]=2.}
$$
Geometric splitting and a minimal-degree polarization are now consequences or unnecessary, rather than extra assumptions. The quotient is RC except possibly for a balanced geometric $\mathbb F_0$ polarization with Galois-exchanged rulings. In that case the invariant third quadratic intermediate still descends, so the actual involution remains available. In the retained jet setting every case has $V<256^4$ by the inherited packing theorem; that conclusion does not require the balanced quotient to be RC.

The actual general image is now known to be normal rational, but a compatible smooth target may still be a blowup rather than a Hirzebruch surface. A target MMP need not retain the same complete section lattice and effective fixed part. Production of the compatible target and control of the nonzero determinant divisor $P$ are the remaining requirements.

## A full-algebra test detects every useful common projection

The [common-projection construction](common-projection-repair.md) retains the actual common quotient, inherited Cartier class, and original four-frame. It uses the full finite graded algebra over that frame, rather than only its Artinian socle quartic. The coefficients of the actual Frobenius Hankel determinant define exactly the finite union of linear subspaces consisting of elements in proper intermediate fields.

Every maximal component $U$ gives an actual normalized finite target with its pulled-back ample Cartier class and full first section space. If $g$ is the complementary degree-one dimension, the sufficient condition
$$
\boxed{2\dim U\ge g-1}
$$
makes its finite degree at most thirty, forces an RC target, and bounds the original source by the existing minimum-cancellation theorem. This allows a growing codimension. Neither a sufficiently large component nor a frame producing one has been constructed for every source. Primitive frame monodromy gives only the zero component, and the Artinian specialization loses the information needed to distinguish it.

A separate smooth-source theorem identifies every nonbirational base-point-free one-point projection of a standard embedding with ideal generated in degrees at most three. It is a monic double or triple cover of a smooth Fano threefold, with
$$
f_*\mathcal O_X=\bigoplus_{j=0}^{e-1}\mathcal O_B(-jA),
\qquad -K_B=(e-1)A.
$$
At Picard rank one with the actual minimum, $V\le44$. The exact Chern values are $c_2H=V+48$ for degree two and $c_2H=2V+36$ for degree three, so no such projection occurs in the residual $c_2H\le2V$ range. This excludes that proposed one-point repair on the smooth standard residual; it does not exclude larger projection centres or apply to every singular common quotient.

## Principalizing the whole null fibre gives an actual admissible pair

The [whole-fibre construction](null-cycle-principalization.md), completed by [global E5 nefness](null-configuration-repair.md), changes the moving series by including every attached curve in the fibre ideal. Its input is an actual generated $M=f^*M_0$ at an E3, E4 or E5 Mori point contraction, a nef target adjoint $N_0=K_Y+M_0$, and the entire reduced scheme fibre
$$
E\cup C_1\cup\cdots\cup C_s,
$$
where the $C_i$ are smooth and pairwise disjoint and meet $E$ transversely. Blowing up all of them gives
$$
Z=g^*E+\sum_iF_i,\qquad
P=g^*M-Z,\qquad
D=K_W+P=g^*(K_T+M-E).
$$
The moving divisor $P$ is generated and the adjoint $D$ is globally nef, including in E5. Once $P$ is big, both are nef-big and
$$
\boxed{D^3=
\begin{cases}
\operatorname{vol}(K_T+M),&\mathrm{E3/E4},\\
\operatorname{vol}(K_T+M)-1/2,&\mathrm{E5}.
\end{cases}}
$$
Thus an actual old objective comparison yields a smaller admissible pair; in E5 a weak old comparison suffices.

Bigness is proved for a birational complete image, for the stated low-contact section-count sectors, or when the actual point ideal twisted by the polarization is generated on the normal Stein model. The last condition is stronger than generation of a point ideal pulled back from the raw image. The full contact budget is at most two in E3/E4 and at most four in E5; the corresponding maximal-contact raw cone exceptions remain when no bigness criterion applies.

This repairs an actual whole reduced transverse fibre, but arbitrary continuation has not produced all its hypotheses. Nonreduced fibres, intersecting attached curves and higher ideal orders have different discrepancy costs. The known Francia cycle fails target-adjoint nefness and therefore does not contradict this new conditional operation.

## Canonical surface unprojection has a precise lifting obstruction

The [canonical-pair construction](canonical-pair-repair.md) keeps the smooth Picard-one, ample free minimum, one-generator elliptic conductor scope. For a general smooth canonical surface $S$ through the conductor $D$, the full log ring
$$
B=R(S,K_S+D)=A[y],\qquad A=R(S,K_S),\quad\deg y=1,
$$
is the actual degree-one unprojection of the full canonical ring. The normal-bundle residue calculation eliminates its primitive quadratic generator, so $B$ is generated in degree one. The contracted normal Gorenstein surface has one simple elliptic point and invariants
$$
K^2=V+2,\qquad p_g=r,\qquad q=0,\qquad\chi=r+1.
$$

There is an explicit flat projective degeneration of $(X,H)$ to its canonical-surface cone, and an actual degree-one unprojection of the central degree-two divisor. That divisor cannot extend as a flat centre across this family, even after finite base change: it would give an effective divisor of $H^2$-degree two on a Picard-one source of minimum cube $V\ge730$.

The degree-two del Pezzo cap and two one-parameter projective surface families are also constructed, with matching Hilbert polynomial and dual normal bundles along $D$. Meeting at the same special fibre does not prove that their deformation directions combine to a smoothing. A compatible threefold extension is still required. These are actual ring and family constructions with an exact obstruction, not a new Calabi–Yau smoothing or a source Hodge bound.

## Remaining global construction

The source-level improvements leave the following precise cases.

1. In the smooth Picard-one free-minimum class, produce a proper field of controlled degree and fixed $(k,g)$, or lower the original minimum in the birational-field case. The theorem supplies boundedness after properness; it does not supply properness or bound growing $g$.
2. For the remaining higher conductor, treat parameter curves of uncontrolled degree, lower-dimensional defect and growing generator count. Dominant-plane surface incidence at $g=3$ is already excluded, so repeating its contraction analysis is unnecessary.
3. Produce the whole global base-ideal equality or a different admissible model in the birational conductor class. The bounded full base and inverse-square calculations are available, but missing fibre sectors and general nefness are not inferred from them.
4. Remove the interaction of the rigid horizontal cubic divisor with external mixed negative support, or produce an alternative effective model. General reverse-contact singularity remains outside the proved ordinary-curve and quadruple sectors.
5. Transfer the actual quartic normal-closure volume to the original source while retaining all exceptional conditions, or produce the compatible target and zero fixed-part determinant needed for the quadratic subfield. Bounded coefficient degree alone does not select bounded-height ruling coordinates.
6. Produce a sufficiently large common-projection component, or another source-field change. One-point projection cannot perform this repair in the smooth standard high residual.
7. Produce whole-fibre and target-nef data for the actual null-configuration repair, or control the high-weight point complement. The point objective is now directly sufficient for Hodge control when its presentation is supplied, but no absolute objective bound is known.
8. Produce a bounded-volume transition endpoint or a uniformly bounded transition chain, or bound the original minimum by another construction. Cartier denominator control is no longer needed for the proved one-step volume comparison; exact endpoint-pair preservation remains a separate local point-index question.

The optional October middle-Hodge premise remains unadopted and unused. No new unbounded-Hodge family, unrestricted uniform bound, or completed global model-selection theorem is claimed.

## Frozen mathematical manifest

| Route | Mathematical path |
| --- | --- |
| Transition and integral Weil class | [transition-denominator-repair.md](transition-denominator-repair.md), [transition-cartier-extension.md](transition-cartier-extension.md), [conductor-weil-bound.md](conductor-weil-bound.md) |
| Whole conductor base and proper field | [global-conductor-repair.md](global-conductor-repair.md), [adjoint-class-repair.md](adjoint-class-repair.md), [second-conductor-repair.md](second-conductor-repair.md) |
| Higher conductor | [higher-conductor-repair.md](higher-conductor-repair.md) |
| Point objective and crossing curve | [adjoint-hodge-bound.md](adjoint-hodge-bound.md), [point-capacity-repair.md](point-capacity-repair.md), [low-degree-centre-repair.md](low-degree-centre-repair.md) |
| Cubic mixed sheet and reverse contact | [mixed-sheet-repair.md](mixed-sheet-repair.md), [reverse-contact-repair.md](reverse-contact-repair.md) |
| Quartic image and canonical algebra | [ruled-height-repair.md](ruled-height-repair.md), [jet-relative-canonical-height.md](jet-relative-canonical-height.md), [quartic-algebra-repair.md](quartic-algebra-repair.md) |
| Common projection | [common-projection-repair.md](common-projection-repair.md) |
| Whole null fibre | [null-cycle-principalization.md](null-cycle-principalization.md), [null-configuration-repair.md](null-configuration-repair.md) |
| Canonical surface | [canonical-pair-repair.md](canonical-pair-repair.md) |

These nineteen mathematical paths, this route, [continuation.md](continuation.md), and [result.md](../output/result.md) form the twenty-two-path batch. The synthesis changes no previous mathematical note. Root owns the scoped commit and synchronization; synthesis makes no commit. Structural artifact checks are distinct from mathematical certification, and the new deductions await separate mathematical review.
