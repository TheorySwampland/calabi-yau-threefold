# Source production and direct Hodge control

Date: 2026-10-28. Batch baseline: f2a94a1. **The unrestricted Hodge-bound proposition remains unresolved, and the goal is active.** The current batch produces one canonical degeneration to a birationally primitive endpoint, extends direct Hodge control to actual disjoint curve-and-point blowups, and bounds an actual divisor-contracting field sector even when its field is birational. These are source-level constructions. Boundedness of a minimum volume remains one sufficient route, rather than a replacement for the Hodge target.

[ENTRY.md](../ENTRY.md) and [input authority](../input/README.md) govern the work. The preceding [global repair](global-repair-route.md) retains its proved scopes and quantitative estimates. New deductions below await separate mathematical review. No unbounded-Hodge strict projective Calabi–Yau family has been constructed.

## One produced primitive endpoint carries one comparison factor

The [canonical-degeneration theorem](transition-endpoint-production.md) now applies to any actual flat projective family over a smooth curve germ whose central fibre is normal, irreducible, Gorenstein canonical and $K$-trivial, birational to a smooth strict source $X$, and whose general fibre $W$ is smooth strict Calabi–Yau. For the same universal integral-Weil birationality constant $C_3=m_3^3$,
$$
\boxed{\mu(X)\le C_3\mu(W).}
$$
The singular locus need not be isolated and the total space need not be smooth. The actual generic endpoint divisor is extended as a Weil divisor, made rational Cartier on a small total-space factorialization, and transported through a relative nef program. Plt adjunction retains a normal canonical central fibre. Its restricted divisor is integral Weil in codimension one, and the established extraction theorem constructs the integral movable-big source class.

The [Gross endpoint construction](gross-primitive-endpoint-production.md) supplies one such degeneration for every source, after smooth source flops, with a smooth birationally primitive endpoint $B$. Gross's fourfold MMP hypotheses are supplied by the recorded modern algebraic and analytic MMP results. An algebraic Hilbert-curve representative preserves the actual endpoint's smooth deformation type and hence its minimum; primitiveness is not asserted to be deformation invariant. Consequently
$$
\boxed{\text{every }X\text{ has a produced primitive }B
\text{ with }\mu(X)\le C_3\mu(B).}
$$
The factor is applied once to the produced family. No bound on the length of Gross's induction is required for this comparison. This is not compression of an arbitrary prescribed zigzag through special deformation choices to its chosen endpoint.

The primitive endpoint is not proved bounded, and this class is not reduced to Picard number one. In particular every Picard-one source is already primitive. The retained high-volume estimate gives
$$
s(X)<36\,243\,581\,184\,m_3^{9/4}\mu(B)^{3/4}
$$
on its original residual source scope. A bound for $\mu(B)$ would suffice, but the Hodge problem can also be approached through a direct endpoint and crepant-inventory estimate. A hypothetical bound for the endpoint Hodge numbers does not by itself bound its minimum volume.

## An actual disjoint curve-and-point objective directly bounds the source

The [direct-Hodge theorem](direct-hodge-production.md) retains an actual integral nef-big trace $H$ on smooth strict $X$ with a small crepant presentation over an isolated terminal Gorenstein ample model. **The trace need not attain a minimum.** On one blowup of pairwise disjoint smooth curves and points, suppose
$$
L=\pi^*H-\sum_i a_iF_i-\sum_j b_jE_j,
\qquad A=L-K_T
$$
are both integral nef-big. After omitting zero $L$-weight centres, let $N$ count all remaining centres, let $\nu=L^3$, and set
$$
q=1536,\qquad \tau=K_TL^2,\qquad
\eta=\sum_jHC_j,\qquad c=c_2(X)H.
$$
The produced ample contraction of $qL$ is small. The proof includes a curve centre which is itself an old $H$-null rational curve; it does not require every centre to lie in the original ample model's isomorphism locus.

The exact source estimate and its numerical consequence are
$$
s(X)\le q^3\nu+q^2\tau+q\eta+(q+48)c-2N-2,
$$
$$
\tau\le\frac23\nu,\qquad \eta\le\frac12\nu,
\qquad c\le\frac{34}{3}\nu+36,
$$
$$
\boxed{s(X)\le3\,625\,470\,240\,\nu+57\,022-2N.}
$$
The genus of every curve centre is retained. In particular,
$$
H^3(T,\mathbf Q)=H^3(X,\mathbf Q)
\oplus\bigoplus_jH^1(C_j,\mathbf Q)(-1),
$$
so no third-cohomology invariance under a positive-genus blowup is assumed. The surface argument controls source degree two; the original same-model Chern inequality supplies the middle-Hodge comparison.

For every smooth admissible pair on an arbitrary birational model, the separate numerical calculation gives
$$
\boxed{c_2(T)L\le12\nu+36,}
\qquad
e(S)\le(q^3+q^2+12q)\nu+36q
\quad(S\in|qL|\text{ smooth}).
$$
This alone is not a general source Hodge bound: a divisorial ample contraction can lose source degree-two classes. The new theorem proves smallness in its disjoint-centre scope. Overlapping or infinitely near centres, an arbitrary adjoint-minimum presentation, and control by the smaller residual cube $(L-K_T)^3$ alone remain separate.

The older uniform birational-system theorem for a general admissible pair, $|6144L|$ generated and birational, also remains available. Thus bounded actual adjoint volume already suffices for qualitative source Hodge boundedness beyond the point or disjoint-centre presentations. The displayed new result is a direct quantitative estimate in a broader actual geometric scope.

## Every crepant exceptional surface has an exact middle-Hodge cost

For an actual projective crepant resolution $F:X\to Z$ with canonical Gorenstein target, [the full-inventory theorem](global-hodge-inventory.md) identifies the formerly unspecified point contribution:
$$
\boxed{H^3(X,\mathbf Q)\simeq IH^3(Z,\mathbf Q)
\oplus\bigoplus_{E\in\operatorname{ExcDiv}(F)}
H^1(\widetilde E,\mathbf Q)(-1).}
$$
Here $\widetilde E$ resolves the normalization of $E$, and the sum includes point-centred primes. In particular,
$$
\boxed{h^{2,1}(X)=ih^{2,1}(Z)+\sum_Eq_{\rm geom}(E).}
$$
All these exceptional surfaces are birationally ruled. Therefore $q_{\rm geom}(E)=0$ is equivalent to rationality of a smooth model of $E$.

For the actual Wilson endpoint with $\rho(Z)\le13$, the unpaid divisor count is precisely
$$
R_{\rm rat}(F)=\operatorname{def}_{\rm Cl}(Z)
+\#\{E:E\text{ rational}\},
$$
irrespective of the centre dimension, and
$$
\boxed{h^{1,1}(X)\le13+R_{\rm rat}(F)
+h^{2,1}(X)-ih^{2,1}(Z).}
$$
The geometric irregularity here is not the arithmetic $h^1(E,\mathcal O_E)$ used in other directed-flop budgets. No injection of $H^2(E)$ into $H^2(X)$, bound for a surface's second Betti number, bound for the rational-prime count, or bound for target middle intersection cohomology is inferred.

In particular this decomposition is not, by itself, a comparison with the smooth primitive endpoint of a degeneration. The middle intersection-Hodge contribution of a singular central fibre is not replaced by the smooth endpoint's Hodge number without an additional comparison theorem.

## A contracted source prime closes the birational field branch

The [contracted-prime theorem](birational-divisor-production.md#the-contracted-source-prime-theorem) retains the smooth strict Picard-one source with ample free actual minimum, $V\ge730$, $0\le c_2H\le2V$, fixed quadratic-generator count $g$ and fixed source codimension $k$. An actual unscaled subsystem of degree one through six has a uniformly Hodge-bounded source whenever its rational map contracts a genuine source prime to a curve or point.

The proper field branch was already bounded. The new birational argument uses the complete reduced supports $B_X$ and $B_Y$ of the contracted and extracted prime valuations. Their actual pole rings agree:
$$
\boxed{\bigcup_nH^0(X,\mathcal O_X(nB_X))
=\bigcup_nH^0(Y,\mathcal O_Y(nB_Y)),
\qquad \kappa(B_X)=\kappa(B_Y).}
$$
This is a statement about the same rational functions; it requires neither normality of a contracted divisor nor rational Cartierness of a boundary. At large section count, the bounded-conormal theorem makes the whole extraction support rigid. A nonzero contracted support on a smooth Picard-one source is ample and big, contradicting the equality.

Writing $r=h^0(H)$, an actual birational contraction consequently forces
$$
\boxed{r\le C_{\rm con}(k,g)+k+1,\qquad
s(X)\le72\bigl(C_{\rm con}(k,g)+k+1\bigr)+1.}
$$
A birational subsystem which contracts no source prime is not covered. The pole-ring identity does not produce a contraction by itself.

## The three-generator surface remainder is one nonnormal primitive prime

The [parameter-degree theorem](conductor-parameter-production.md) uses the actual degree-three module budget and simultaneous evaluation on all reduced surface-producing parameter curves. For $g=3$, the growth is at most nine, and its function-field rank reduction discards at most 36 complex dimensions. It proves
$$
\boxed{b_{\rm tot}\le7.}
$$
This bounds the total reduced parameter degree; it does not replace the thick determinantal scheme by its reduction in the source module calculation.

For total degree five through seven, the reduction produces an actual codimension-at-most-36 source subsystem which contracts at least one source prime to a curve. Outside the inherited Hodge-$42$ alternative, it has degree at most six for $V>1638$. The contracted-prime theorem above therefore bounds the **entire** such sector in the ample Picard-one scope, including birational outputs and nonnormal primes. No regular or crepant contraction is inferred from the produced rational map.

There is a separate exclusion for a normal inverse prime $D\equiv aH$ with $a=1$ or $2$. Its actual rational parameter pencil gives a generated fractional sheaf on normal $D$ and a rank-two reflexive sheaf on $X$. Semistability and Bogomolov's inequality force
$$
\boxed{a^2V\le4e b_i\le56,\qquad e\le2.}
$$
This contradicts $V\ge730$, without extending the ruling to a line-bundle pencil. The condition $c<4V/7+24$ makes every inverse prime have $a\le2$ and hence makes this exclusion apply to every normal one. No such fractional-sheaf Chern calculation is used unchanged on a nonnormal prime.

Combine the parameter-degree-five-through-seven closure with the earlier line and conic exclusions. In a hypothetical unbounded Picard-one residual with a surface defect, exactly one parameter curve remains, of degree three or four. When $c<V+24$, its full inverse divisor cycle has degree below $2V$, so the actual cycle is
$$
\boxed{D_X=D\equiv H,\qquad D\text{ reduced and nonnormal},
\qquad [\mathbf C(D):\mathbf C(Z)]=2.}
$$
Both Chern-ratio conditions hold eventually along the recorded $c/V\to0$ residual. The cycle multiplicity is retained: generic degree two follows only after the whole-cycle bound forces coefficient one.

The smooth ruled incidence surface $S\to\widetilde B$ has parameter genus $p\le3$ and maps birationally to $Z$. If the finite map $D\to Z$ lifted to a morphism $D\to S$, that lift would automatically be finite and flat: properness and the finite fibres over $Z$ give finiteness, and $D$ is a Cohen–Macaulay Cartier surface while $S$ is smooth. The actual tautological class would pull back to $H|_D$. The resulting double-cover Riemann–Roch identity is
$$
\boxed{c=4V+36(1-p),}
$$
which forces $V\le36$ under $c\le2V$. More generally an actual finite-flat lift for $D\equiv aH$ gives
$$
c=a(a+3)V+\frac{12(a+2)}a(1-p).
$$
The morphism lift from the nonnormal $D$ is unproduced. Replacing $D$ by its normalization changes the conductor and dualizing data and does not meet this theorem's input.

For growing $g$, the same rank argument only gives
$$
r-1>\binom{4g-3}{2}
\quad\Longrightarrow\quad
\sum_i\deg B_i\le4g-5
$$
for curve-parameterized surface components. Higher-dimensional proper parameter loci, lower-dimensional defects, and failure of this explicit growth threshold remain outside it. The separate full divisorial conductor budget is $\sum n_ja_j\le g$ at Picard rank one; it retains the whole conductor orders and does not bound its embedded curve or point structure.

## A bounded whole base admits bounded principalization data

The following synthesis lemma strengthens the structural use of the bounded whole base. It concerns the actual ideal, including nilpotents and embedded components, rather than replacing it by its reduced support.

**Lemma.** Fix an algebraically bounded family of projective schemes $B$, of dimension at most one, each embedded as a closed subscheme in some smooth projective threefold $X$. There are constants $n_0$ and $m_0$, depending only on that bounded family, such that the ideal of each actual embedding admits a projective principalization
$$
\pi:T\longrightarrow X,\qquad
\mathcal I_B\mathcal O_T=\mathcal O_T(-Z)
$$
by at most $n_0$ successive stages of blowups in smooth centres, with
$$
\boxed{Z=\sum b_EE,\qquad K_{T/X}=\sum a_EE,
\qquad 0<b_E\le m_0,\qquad0<a_E\le m_0.}
$$
A stage may have a disconnected centre. No bound for the whole global ambient formal neighbourhood is asserted.

**Proof.** Put the bounded schemes in one fixed projective space $\mathbf P^N$, increasing $N$ to at least three. After finite flattening stratification, their ideals have generators of uniformly bounded degree. At a point of a scheme which embeds in a smooth threefold, its local embedding dimension is at most three. The differentials of its ambient ideal therefore contain at least $N-3$ independent normal directions. Choose $N-3$ of the bounded-degree equations with independent differentials at that point. Their common zero locus is a smooth three-dimensional germ containing the whole scheme germ.

Letting these equations and their coefficients vary gives one finite-type family of smooth three-dimensional containing germs and their full closed subschemes. Every original completed pair germ occurs in this family up to isomorphism. Indeed, two surjections from regular complete local rings of dimension three to the same completed quotient ring are related by an automorphism of the power-series ring: lift a cotangent-space isomorphism compatible with the quotient, then use the formal inverse-function theorem. The automorphism carries one full kernel ideal to the other.

Use the good principalization algorithm of [Encinas–Nobile–Villamayor, Theorem 1.16 and §5](https://arxiv.org/pdf/math/0010228). Its differential-ideal and transform constructions are local and compatible with étale morphisms; §1.17 explicitly includes completed smooth local rings and identifies their induced derivations. Thus completed pair isomorphisms retain the algorithmic data. Alternatively, apply Artin approximation to the finite diagram of ideal generators and their two inclusions to obtain an ideal-preserving common étale neighbourhood. The underlying approximation statement is [Artin, Corollary 2.6](https://www.numdam.org/article/PMIHES_1969__36__23_0.pdf#page=6); keeping the generator equations gives the pair version.

Finite algorithmic equiresolution stratification is [Encinas–Nobile–Villamayor, Theorem 4.8](https://arxiv.org/pdf/math/0010228#page=21), and allows nonreduced ideals. Only a finite partition is needed here. For the open containing germs, spread the generic algorithmic sequence, shrink until its centres and their exceptional intersections are smooth over the parameter stratum, and use the fibre compatibility in §1.13(5). Noetherian induction treats the complement. This gives a finite collection of relative algorithmic sequences even though those containing germs need not be proper.

Across this finite family, only finitely many local resolution stages, invariant values and total-ideal coefficients occur. A global algorithm on $X$ uses these same local data; stages empty at a point are omitted. Its successive maximum invariant values strictly decrease, so their finite union gives a common stage bound. The ideal coefficients are bounded by the same finite data. Relative canonical coefficients are bounded as well: every genuine centre has codimension two or three and has normal crossings with the old exceptional boundary, so a new coefficient is at most two plus the sum of at most three old coefficients. For $n_0$ stages, $3^{n_0}-1$ is a sufficient upper bound for these coefficients. Increasing $m_0$ proves the lemma. $\square$

Apply the lemma to the full base scheme of a fixed-codimension subsystem at fixed generator count. Its weighted presentation places it in the required bounded family, so the actual global base ideal has a principalization with uniform stage and coefficient bounds depending on $(k,g)$. This conclusion is weaker than bounding its entire formal embedding, but stronger than merely knowing the reduced base support.

The two coefficient sets need not agree. The lemma does not imply $Z=K_{T/X}$, equality with the intrinsic inverse-canonical ideal, generation of the required adjoint, or nefness after principalization. It also does not bound the global normal-bundle data or the Hodge contribution of the centres. The retained-section lower bound below prevents treating a fixed-codimension principalization as a global adjoint-minimum descent merely because its coefficients are controlled.

## Fixed source codimension cannot compete at the global adjoint minimum

The leading theorem of [third-system-descent.md](third-system-descent.md#a-minimum-requires-growing-source-codimension) is a general obstruction. Let an actual codimension-$k$ subsystem $U\subset H^0(X,H)$ have three-dimensional image. Any big Cartier class $D$ on a model of the same field which retains those sections and their ratios satisfies
$$
\boxed{\operatorname{vol}(D)\ge r-k-3\ge V/6-k-3.}
$$
Resolve the subsystem: its generated moving divisor has cube equal to map degree times image degree, and the latter is at least $r-k-3$. Volume monotonicity then applies to the complete $D$.

Since the available point construction has
$$
\mu_{\rm adj}(X)\le8V^{3/4}+32V^{5/8}
\qquad(V^{1/4}\ge1600),
$$
a competitor at that minimum retaining $U$ must have
$$
\boxed{k\ge V/6-8V^{3/4}-32V^{5/8}-3.}
$$
Thus a fixed-codimension higher conductor system cannot become a global adjoint-minimum competitor at large $V$, even if its positive adjoint is made nef without changing the retained section space. This is stronger than a missing nefness argument. A useful global-minimum operation must discard a growing number of source sections or change the class so that the subsystem is no longer retained.

The higher systems below remain actual proper-field selectors and improvements of nonminimal conductor presentations. The distinction also applies to the bounded-principalization lemma above.

## The conductor adjoint is big and movable in a bounded multiple

The [global conductor theorem](conductor-global-generation.md) retains the smooth Picard-one, ample free minimum, one-generator elliptic line-conductor source. On its actual blowup,
$$
M_W=\pi^*H-E,\qquad A=M_W-K_W=\pi^*H-2E.
$$
The whole base theorem gives a minimum generic normal order $2\le k\le9$. With $C_k=\pi^*H-kE$, the complete $|C_k|$ has no fixed prime and
$$
\boxed{(k-1)A=(k-2)M_W+C_k.}
$$
Products of the actual sections therefore make a multiple of $A$ of degree at most eight movable. The full normal-jet calculation, without restriction surjectivity, gives
$$
\boxed{V-24\le\operatorname{vol}(A)\le V-6.}
$$
Thus $A$ is big throughout this source scope. This is a complete-volume statement; no nef cube is substituted for it. It supplies neither a nef smooth model nor global generation of the unscaled first adjoint.

For the rank-one smooth-conic torsor, the actual Rees algebra is normal, so every discrepancy power satisfies
$$
b_*\mathcal O_T(-jF)=\mathfrak c^j\qquad(j\ge1).
$$
The exact intrinsic evaluation ideal of $-2K_W$ is still a different object. The containment
$$
\mathcal I_C^{w+1}\subseteq\mathfrak c
$$
and an actual finite-jet restriction bound suffice to control the section loss without computing that evaluation ideal. The corrected third system now covers **every reduced irreducible full fibre**, including the previously missing rank-one conic.

Its source codimension has one fixed bound
$$
K_{\rm red}\le166+50\cdot77^3.
$$
Outside the Hodge-$42$ alternative and $V\le42K_{\rm red}-54$, it gives degree at most six and generated moving cube at most $V-30$. Every proper output is Hodge bounded. Whole global base-ideal equality, reducible or doubled fibres, global generation and actual properness remain unproduced.

## Every fixed canonical order gives an actual field selector

On the intrinsic principalization supplied for reduced irreducible fibres, [the higher-system construction](third-system-descent.md) has
$$
M^3=\mu_0=V-6,\qquad M^2K_T=4,
\qquad B_j=M-jK_T,
\qquad U_j^\sharp=H^0(T,B_j).
$$
The complete source space retains every infinitely near discrepancy condition. For each fixed $j$, its codimension is bounded. One coarse bound valid for all reduced irreducible fibres is
$$
k_j=(j+1)(j+2)+154\,p(155j),
\qquad p(N)=\frac{N(8N^2+3N-5)}6.
$$
The all-line sector has the sharper exact width quotient with
$$
h_{2a}=\frac{a(a+1)(4a-1)}6,\qquad
h_{2a+1}=\frac{a(a+1)(4a+5)}6,
$$
and codimension at most $(j+1)(j+2)+154h_j$.

Fujita approximation controls the **complete** volume:
$$
\boxed{\operatorname{vol}(B_j)
\le\Phi_j(\mu_0):=\frac{(\mu_0-4j)^3}{\mu_0^2}.}
$$
If $\mu_0>48j^2$, the actual generated moving divisor has cube
$$
Q_j^3\le V-6-12j.
$$
Its positive adjoint has multiplicative section-ring injections into $R(T,B_{j-1})$, hence
$$
\operatorname{vol}(K_{Y_j}+Q_j)\le\Phi_{j-1}(\mu_0).
$$
This is not section-ring equality or a nefness assertion.

At the stated fixed-order volume threshold, the field degree is between one and six, and every proper output is bounded. The fields are nested; in a range where all degrees are at most six, at most two strict field drops can occur. No bounded order forces a drop. An order-dependent Hodge constant cannot be applied uniformly after allowing the order to grow with $V$.

In the narrower all-line sector with the whole first base-ideal equality, the actual fourth source system has
$$
\boxed{\operatorname{codim}U_3^\sharp\le41,\qquad
V\ge1417\Longrightarrow [F:\mathbb K_3]\le6,\quad Q_3^3\le V-72}
$$
outside the inherited Hodge-$42$ alternative. If still birational, its positive adjoint is big with complete volume below $V-47$. By the preceding codimension theorem, even a nef repair retaining these sections would not lower the global adjoint minimum for sufficiently large $V$.

## Source incidence removes cubic mixed sheets meeting the horizontal divisor

The [horizontal-sheet construction](horizontal-sheet-production.md) no longer requires separation from the horizontal rigid divisor $C$. For each external negative prime $D$, retain its distinguished exceptional source valuation with centre $Z_D$ and its full source trace
$$
T_D=\pi_*q^*D.
$$
This trace includes represented primes over higher target centres. Put an arrow $D\to D'$ exactly when $Z_D$ lies in $\operatorname{Supp}T_{D'}$, allowing self-arrows. Repeatedly remove vertices having no outgoing arrow to the remaining graph; let $N_{\rm ret}$ be the negative part on the surviving vertices.

Every actual pole must lead to another actual pole in this graph. Consequently, for sufficiently divisible $m$,
$$
\boxed{H^0(Q,m(C+\Lambda^-))
=H^0(Q,m(\widehat C+N_{\rm ret})).}
$$
The deleted part is an actual asymptotic fixed divisor and is contracted by the ordinary effective-pair good MMP. This is a genuine target operation even if some cycle remains.

If the graph is acyclic, the remaining section ring is constant, and that MMP produces
$$
\boxed{\Gamma_0\ge0,\qquad
(Q_0,\Gamma_0)\text{ is }1/3\text{-lc},
\qquad3(K_{Q_0}+\Gamma_0)\sim0.}
$$
Thus acyclic source incidence supplies an effective norm model despite arbitrary intersections with $C$. Canonicality of its finite normalization and reverse-zero control remain separate conclusions.

The graph also has an actual source location. For the orbit function
$$
u=\frac{(\Omega_2-\Omega_3)^2}{\Omega_1^2}\in F,
\qquad P=(u-1)_0,
$$
every trace $T_D$ is supported in $P$, whereas the distinguished valuation has negative value on $u$. An arrow therefore forces its source centre into the indeterminacy locus of $u$. Every surviving vertex lies in that base locus. Regularity of the source orbit map at every such centre would make the graph empty, but no source flop or other Calabi–Yau operation resolving that base is produced. A cycle alone does not prove that the residual adjoint is big.

## The exact global ordinary quadruple contact is excluded

The [contact-source theorem](contact-source-transfer.md) excludes the complete hypothesis of the preceding ordinary-quadruple repair in the actual non-Galois cubic RC field: the half-branch class $N$ is ample, the companion $D$ is an actual reverse type-B divisor, and the four transverse normal directions stay distinct at every point of the entire smooth connected projective contact curve.

The actual pencil makes the strict branch vertical. Its generic half-branch line is both two- and three-torsion and therefore trivial, so the double extension comes from the connected base curve. In the rational alternative the full fibres at the two special values are triple fibres. In the elliptic alternative, exact cubic contact exhausts those fibres of the degree-three standard map. The $S_3$ action transports the divisibility to the full pole fibre.

On the original smooth source, however,
$$
u=s^2/b
$$
is nonconstant and has a nonempty reduced pole divisor, because $b$ is reduced. The corresponding valuation of $t$ with $t^2=u$ has pole order one, contradicting divisibility by three. The argument retains the separate exceptional point inventory and unrelated branch singularities.

An intermediate canonical-form argument gives
$$
\mu(X)\le D^3\le12,\qquad h^0(X,D)=2,\qquad
g(C)\le13,\qquad N^3\le96,\qquad\operatorname{vol}(L)\le96.
$$
These are consequences inside an alternative subsequently contradicted; they are not a surviving nonempty bounded sector. The old repair remains a correct conditional construction. Generic quadruple contact with collisions elsewhere, higher common tangents, higher odd contact and nonample half-branch classes remain outside the new exclusion.

## The intrinsic quartic fixed part has an actual singular-target algebra

The [quartic fixed-part theorem](quartic-fixed-part-production.md) works on the actual normal complete canonical image $T_0$, rather than insisting on a smooth Hirzebruch target. Its intrinsic pushed fixed part is
$$
P_0=(q_0)_*\sigma_*Z.
$$
If $P_0>0$, it stays represented on every compatible generated smooth target. If $P_0=0$, the actual finite normalization $Y_0$ is Gorenstein canonical with
$$
\omega_{Y_0}\simeq q_0^*L_0,
$$
and is the canonical model of the generic surface. Fixed curves exceptional over $T_0$ cause no defect in this singular-target algebra.

Finite duality gives an actual reflexive decomposition
$$
\mathcal A_0\simeq\mathcal O_{T_0}\oplus\mathcal N_0\oplus\mathcal E_0,
\qquad \operatorname{rk}\mathcal E_0=2,
\qquad\mathcal E_0\simeq\mathcal Hom(\mathcal E_0,\mathcal N_0).
$$
The nondegenerate binary form yields a target discriminant cover of degree at most two, étale over the smooth locus. It need not already be a quadratic intermediate in the original quartic field. After that cover, the algebra splits into four rank-one reflexive summands. Vanishing of the specified multiplication coefficient
$$
\gamma_i:\mathcal L_i^{[2]}\longrightarrow\mathcal L_{3-i}
$$
makes one isotropic summand a quadratic subalgebra. The resulting intermediate descends to the original quartic extension by the four-letter block-system argument. In the retained jet scope, the actual involution then gives $V<256^4$.

Neither $P_0=0$ nor $\gamma_i=0$ is universally produced. The obstruction on a positive fixed part is exact: no finite order in the same field can perfect the retained pairing; a genuine scalar absorption $h^*D\le Z$ forces
$$
|L+D|=D+|L|,
$$
and therefore loses generation when $D\ne0$. Contracting a target $(-1)$-curve of positive $L$-degree $d$ enlarges the complete section space by $d(d+1)/2$, so this is not a free change of the retained canonical frame. These statements retain all source valuations, including those over target points.

## A normal-closure divisor now reaches the original source with an explicit loss

The [normal-closure transfer](normal-closure-source-transfer.md) constructs an actual integral movable-big divisor $D_X$ on the original smooth source, with birational complete system. It starts from the complete $m_3$-canonical moving system on an equivariant resolution of the actual normal closure. Orbit products descend a generated Cartier class $D$ to a quotient $W$ with a birational morphism to $X$; its canonical divisor is visibly effective and exceptional over $X$.

A finite relative $K_W$-MMP ending in $X$ has an actual positive compatibility number
$$
\tau=\min\left(\{1\}\cup
\left\{\frac{-K_{W_i}C_i}{D_iC_i}:D_iC_i>0\right\}\right).
$$
For $0<t<\tau$, the same steps preserve the full section ring of $K_W+tD$. Thus, with $h=[\mathscr L:F]$,
$$
\boxed{\mu(X)\le\operatorname{vol}(D_X)
\le(\tau^{-1}+hm_3)^3\frac{\operatorname{vol}(\mathscr L)}h.}
$$
This retains the exceptional vanishing conditions that bare divisor pushforward discards.

In the actual quartic branch, $h\le6$ and the existing normal-closure bound gives
$$
\boxed{V\le5740^4(\tau^{-1}+hm_3)^{12}.}
$$
A lower bound $\tau\ge cV^{-\alpha}$ with fixed $c>0$ and $\alpha<1/12$ would suffice for this volume route. None is produced.

The companion [quotient-MMP construction](quotient-mmp-volume-transfer.md) gives smooth canonical double covers of a fixed point blowup of a fixed source, with
$$
\frac{\operatorname{vol}(K_{Y_m})}{2}
=d(15m^2+15m+35),\qquad
\operatorname{vol}(\pi_*L_m)=d(m+3)^3.
$$
The natural pushforward ratio diverges, and the scaling threshold is $2/m$. The orbit-product construction also has collapsing compatibility number on this broader class. Since the source is fixed and these trace polarizations are not minima, this does not refute an existential source-minimum comparison or Hodge boundedness. It prevents deletion of the explicit factor using only bounded group order and the listed quotient singularities.

## A weighted nodal null fibre gives a larger actual admissible repair

The [whole-fibre principalization](null-fibre-ideal-production.md) and [global repair](null-fibre-production.md) extend the preceding reduced transverse operation to the actual connected point-fibre ideal
$$
I_z\mathcal O_T=\mathcal O_T(-E)\mathcal J,
$$
where $E$ still has multiplicity one and the residual curves have local ideals
$$
(x,y^{w_i}),\qquad(x,y^{w_i}z^{w_j})
$$
at smooth support and ordinary nodes. There are no omitted embedded components. Curves are allowed to meet one another or to be attached through other components rather than meeting $E$ directly.

Successive smooth residual curve blowups principalize the entire ideal with
$$
\mathcal J\mathcal O_W=\mathcal O_W(-K_{W/T}).
$$
Hence the actual point projection has generated moving divisor and exact adjoint
$$
P=g^*M-g^*E-K_{W/T},\qquad
D=K_W+P=g^*(K_T+M-E).
$$
The weighted contact satisfies $\sigma=\sum_iw_iEC_i\le2$ in E3/E4 and $\sigma\le4$ in E5. The normal-degree inequality retains the full weighted node valency. The actual image-point blowup gives $Z^3=\deg(\phi_M)\operatorname{mult}_z(V)>0$, excluding the sole additional E5 rounding possibility.

Under the actual generated $M=f^*M_0$ and nef target adjoint $K_Y+M_0$, the resulting $D$ is globally nef, including E5. The proved birational-image, point-ideal or contact/section-count criteria make $P$ big. In these sectors,
$$
\boxed{D^3=
\begin{cases}
\operatorname{vol}(K_T+M),&\mathrm{E3/E4},\\
\operatorname{vol}(K_T+M)-1/2,&\mathrm{E5}.
\end{cases}}
$$
An actual preceding comparison below the adjoint minimum then gives strict admissible descent; E5 already improves a weak comparison. The retained two-section pencil does not produce the full fibre ideal, unscaled generation or target-adjoint nefness. Higher multiplicity of $E$, nonplanar or embedded residual structure, and failure of those global hypotheses remain outside the operation.

## A ramified finite target has at most thirty-nine first sections

The [ramified-target theorem](ramified-target-section-bound.md) requires an actual finite morphism from a smooth strict Picard-one source with its ample integral minimum:
$$
h:X\longrightarrow S,\qquad H=h^*A,
\qquad A\text{ ample generated Cartier}.
$$
Finite norm makes the normal target rationally factorial and klt. The effective ramification divisor has numerical class $mH$ for an integer $m\ge0$. If it is nonzero, an actual cyclic quasi-étale index cover produces a canonical Gorenstein Fano threefold with
$$
-K_{S'}\sim mA',\qquad
\boxed{m^3\ell A^3\le72,\qquad1\le m\le4.}
$$
The first section bounds for $m=1,2,3,4$ are respectively $39,11,5,4$. In particular,
$$
\boxed{h^0(S,A)\le39}
$$
is independent of the finite degree from $X$. That independence concerns the target sections; the theorem alone still has $H^3\le72\deg(h)/(m^3\ell)$.

For an actual common-frame projection, let $r=h^0(T,A_T)$ be the **common quotient's** section count, let $n$ be the retained subsystem dimension and $k=r-n$. If the composite map from the original smooth source is ramified, then
$$
n\le39,\qquad r\le k+39,\qquad w=A_T^3\le6(k+39).
$$
For a supplied half-dimension component this improves to $r\le75$ and $w\le450$. A projection degree $e$ also gives the independent ramified bound $w\le72e/(m^3\ell)$.

If the composite is quasi-étale, the target can have noncanonical singularities and still be uniruled. That case has no Fano cover and is outside the new section bound. The combined estimate $r\le\max\{k+39,2k+2\}$ therefore requires **ramified composite or nonuniruled target**. The existing existential bound for a supplied useful component remains available in its old scope; $450$ is not substituted in the quasi-étale noncanonical uniruled case. No successful frame is produced.

## Ordinary valuations persist but their weights require a separate hypothesis

The [point-supported replacement theorem](high-weight-point-production.md) first proves that any normal projective compactification of the prescribed punctured source $X\setminus P$, with $P$ finite, has an actual birational morphism back to $X$. If it is smooth and nontrivial over a point, it represents the ordinary point-blowup valuation. No morphism to the original ordinary blowup is assumed or concluded.

For an old point pair with weights $r_i$, smaller cube $\omega$, and a new smooth point-supported admissible model, let $S$ be the retained old point set and $b_i$ the new ordinary $L_Y$-weights. The actual ordinary-order constraint is
$$
\boxed{\sum_{i\in S}\bigl[b_i-(r_i-2)\bigr]r_i^2
\le\omega+\sum_{i\notin S}r_i^3.}
$$
Thus an isolated high-weight midpoint cannot be repaired locally while retaining its increased ordinary weight. Deleting its ordinary valuation forces the local modification to disappear rather than replacing it by another nontrivial smooth point modification.

There is also an unconditional gap bound in terms of the **new** model's actual weights:
$$
\boxed{L_Y^3-(L_Y-K_Y)^3
\ge\sum_{p\in P_Y}\bigl((b_p+2)^3-b_p^3\bigr).}
$$
It uses the divisorial maximal-ideal pullbacks, the source curve multiplicities of general complete intersections, and the full canonical discrepancy bound. Tangencies and multiple branches are included.

Comparison with the old gap requires both retention of every old point and
$$
b_{p_i}\ge r_i-2\quad\text{for every old point}.
$$
Only under these additional inequalities does $\delta_Y\ge\delta_{\rm old}$ follow, and then $L_Y^3\ge\nu_{\rm old}-\omega_{\rm old}+1$. For $\omega_{\rm old}\le728$, the objective can decrease by at most $727$ in this class; for $\omega_{\rm old}=1$, it cannot decrease. Valuation persistence alone proves neither weight dominance nor a $V^{3/4}$ gap floor. Point deletion, relocation, decreased weights and positive-dimensional source support remain distinct possibilities.

## An actual nodal overlap model retains a positive canonical gap

The [overlap-centre construction](overlap-centre-production.md) starts from the recorded point packing and allows a finite nodal union of smooth curve centres, with no triple point and no component inside an old exceptional plane. Each source component has at most two normalization branches over each active packed point, with arbitrary ramification. The positive extraction weight is constant on each intersection-connected union; different disjoint unions may have different weights.

Successive component blowups resolve the actual ideal blowup of each union. At a node, the ideal is $(x,yz)$ and its blowup has an ordinary threefold node. The smooth ordered construction is a small crepant resolution. Both final Cartier classes descend to that canonical ideal model, so only their **final** nef-big conditions are required.

The exact normal-degree identity is
$$
n_Z=\sum_{C_i\subset Z}n_i+2I,
\qquad I\ge\#\{C_i\subset Z\}-1.
$$
Its node term compensates the componentwise ramification errors. Uniformly in the component count, graph, weights and ramification,
$$
\boxed{\liminf_{V\to\infty}
\frac{L_Y^3-(L_Y-K_Y)^3}{V^{3/4}}\ge\frac14.}
$$
Thus this actual overlapping class cannot collapse the objective below that scale. Cycles of the nodal graph are allowed and no smoothing of its union is assumed. Unequal weights within a connected block, nonnodal or triple intersections and infinitely near nonreduced centres remain outside the argument.

## Remaining source construction

The new conclusions leave the following concrete tasks while keeping the target as Hodge boundedness.

1. Control the produced birationally primitive endpoint class, or obtain direct Hodge control of the rational exceptional inventory, class-group defect and target middle intersection cohomology. The one-family comparison removes the chain-length factor; it does not bound these quantities.
2. Produce the morphism from the remaining nonnormal primitive inverse prime to the smooth ruled incidence surface, or another source-field construction in the degree-three/four parameter sector. Treat lower-dimensional defects, higher-dimensional parameter loci and growing quadratic-generator count separately.
3. Force a useful proper field in the birational conductor remainder, or change the source class substantially. Every fixed canonical order is constructed, but neither bounded-order properness nor a global-minimum competitor is produced. Fixed codimension itself now obstructs the latter.
4. Remove the directed mixed-sheet cycles at the actual cubic source-pencil base, or change that source field with controlled geometry. The exact global ordinary quadruple contact is already excluded; more singular or merely generic contact remains.
5. Control the intrinsic quartic fixed part and its multiplication coefficient, or the actual source-transfer number $\tau$, using the source minimum and retained group/section data. A smooth target change, finite-order change, or natural divisor pushforward does not supply these controls.
6. Produce the whole weighted fibre ideal and nef target adjoint needed by the actual null-fibre repair. For point and curve replacements, allow only the changes not already excluded by the explicit ordinary-weight or nodal-overlap gap theorems, and verify both final nef-big conditions.
7. Find a useful actual common frame or another finite target. The ramified target section count is now explicit, but the quasi-étale noncanonical uniruled target is distinct and no frame is universally produced.

The independent smooth standard-source direction produced no new artifact or bounded sector. Its very-general Noether–Lefschetz observation does not apply to special ruling divisors, and a low-rank quadric without controlled vertex and secant incidence is not an actual field or model operation.

The optional October middle-Hodge premise remains unadopted and unused. No unrestricted uniform bound, unbounded-Hodge family, or universal admissible-model selection is claimed.

## Frozen mathematical manifest

| Route | New mathematical path |
| --- | --- |
| Canonical degeneration and primitive endpoint | [transition-endpoint-production.md](transition-endpoint-production.md), [gross-primitive-endpoint-production.md](gross-primitive-endpoint-production.md) |
| Direct Hodge and crepant inventory | [direct-hodge-production.md](direct-hodge-production.md), [global-hodge-inventory.md](global-hodge-inventory.md) |
| Contracted prime and parameter degree | [birational-divisor-production.md](birational-divisor-production.md), [conductor-parameter-production.md](conductor-parameter-production.md) |
| Conductor evaluation and higher system | [conductor-global-generation.md](conductor-global-generation.md), [third-system-descent.md](third-system-descent.md) |
| Cubic mixed sheet and contact | [horizontal-sheet-production.md](horizontal-sheet-production.md), [contact-source-transfer.md](contact-source-transfer.md) |
| Quartic algebra and source transfer | [quartic-fixed-part-production.md](quartic-fixed-part-production.md), [normal-closure-source-transfer.md](normal-closure-source-transfer.md), [quotient-mmp-volume-transfer.md](quotient-mmp-volume-transfer.md) |
| Weighted null fibre | [null-fibre-ideal-production.md](null-fibre-ideal-production.md), [null-fibre-production.md](null-fibre-production.md) |
| Point replacement and overlapping centre | [high-weight-point-production.md](high-weight-point-production.md), [overlap-centre-production.md](overlap-centre-production.md) |
| Ramified finite target | [ramified-target-section-bound.md](ramified-target-section-bound.md) |

These are eighteen new mathematical paths. The only authorized old mathematical-file change is the missing backslash before the left delimiter in equation (20) of [low-degree-centre-repair.md](low-degree-centre-repair.md). Together with this route, [result.md](../output/result.md), and [continuation.md](continuation.md), the exact batch has twenty-two paths. The bounded-principalization lemma is contained in this synthesis and creates no extra mathematical path.

The older primitive-endpoint-production.md is not part of this batch; the new Gross construction has the distinct filename in the table. There is no canonical-surface or frame-component-production artifact. Root owns the scoped commit and synchronization; synthesis makes no commit. The single aggregate artifact pass is structural and does not certify the mathematical deductions.
