# Compact support in a bubble of unbounded primitive degree

Date: 2026-10-14. Status: a proved obstruction for any smooth Kähler bubble of the stated sequence, together with its consequences for a specified end topology and for proper crepant resolutions. No classification of all complete finite-energy bubbles is asserted.

Continuation, 2026-10-16: [the TALE growth bound](primitive-tale-growth-bound.md) constructs a linear-growth Kähler primitive from the support obstruction for a regular circle or ALE end. Ricci-flat TALE decay then makes its curvature energy finite and forces flatness. Thus a nonflat primitive TALE bubble has tangent-cone dimension at most four; existence of such a TALE limit is still a separate question.

## Main conclusion

At tangent-cone dimension four, [period-form rigidity](primitive-tale-period-rigidity.md) and [phase descent](primitive-tale-closed-quotient.md) now classify the nonflat quartic TALE branch with virtual lattice fundamental group and global parallel volume form. The compact-support vanishing is used on the original manifold, never assumed on its finite cover. This is conditional end classification, not general bubble extraction.

Let \(X_i\) be compact Kähler threefolds with

\[
H^2(X_i,\mathbf Z)/\operatorname{tors}
=\mathbf Z H_i,
\qquad
d_i:=\int_{X_i}H_i^3>0,
\qquad d_i\longrightarrow\infty.
\tag{1}
\]

For the primitive strict Calabi–Yau branch, the Picard generator supplies this integral cohomology generator by the exponential sequence and \(H^1(\mathcal O)=H^2(\mathcal O)=0\).

Suppose a smooth six-dimensional Kähler manifold \((M,J,\omega_\infty)\) arises on compact exhaustions through smooth orientation-preserving embeddings \(\Phi_i\) into \(X_i\), with positive rescaling factors \(s_i\), such that

\[
\Phi_i^*J_i\longrightarrow J,
\qquad
\Phi_i^*(s_i\omega_i)\longrightarrow\omega_\infty
\quad\text{smoothly on every compact subset.}
\tag{2}
\]

Then

\[
\boxed{
j:H_c^2(M,\mathbf R)\longrightarrow H^2(M,\mathbf R)
\text{ is the zero map},\qquad
[\omega_\infty]^2=0,\qquad
c_2(TM,J)=0\text{ in }H^4(M,\mathbf R).
}
\tag{3}
\]

The first assertion concerns the map, not the vanishing of its target. In particular, \(M\) contains no compact complex divisor, including singular analytic divisors.

Neither a bound on \(c_2(X_i)H_i\), finite curvature energy, completeness, nor a volume-growth hypothesis is used in this theorem. The rescaling factors can tend to zero, stay bounded, or diverge. The conclusion applies whenever the smooth Kähler convergence (2) exists.

## The integral cubic argument

Fix \(\alpha\in H_c^2(M,\mathbf Z)\). Choose a relatively compact region containing its support and a compactly supported closed real two-form representing its real image. Transport this form by \(\Phi_i\), and extend it by zero to \(X_i\). This gives the real representative of the integral extension-by-zero class

\[
\alpha_i=a_iH_i+\tau_i,
\qquad a_i\in\mathbf Z,\qquad \tau_i\text{ torsion}.
\tag{4}
\]

The compactly supported cubic is a fixed integer:

\[
q_\alpha:=\int_M\alpha^3
=\int_{X_i}\alpha_i^3
=a_i^3d_i.
\tag{5}
\]

For \(d_i>|q_\alpha|\), equation (5) forces \(a_i=0\). Consequently

\[
q_\alpha=0,
\qquad
\alpha_i=0\text{ in }H^2(X_i,\mathbf R)
\quad\text{for all sufficiently large }i.
\tag{6}
\]

Equivalently, the transported compact four-cycle Poincaré dual to \(\alpha\) is zero in real homology in \(X_i\). Its integral homology class may be torsion; the argument does not claim integral null-homology.

Each individual compactly supported real class is a real linear combination of integral classes supported in a sufficiently large compact region. Thus the vanishing statements obtained from (6) extend to \(H_c^2(M,\mathbf R)\), without a finite-type assumption on \(M\). The index after which (6) holds may depend on the class.

## Passage to ordinary cohomology

First fix a compact two-cycle \(A\subset M\). Take the exhaustion region large enough to contain both \(A\) and the support of \(\alpha\). Equation (6), restricted back to this region, gives

\[
\int_A j(\alpha)
=\int_{\Phi_i(A)}\alpha_i=0.
\tag{7}
\]

Every singular homology cycle has compact support. Hence all periods of \(j(\alpha)\) vanish, proving the first assertion in (3).

For the Kähler square, (6) gives the exact equality

\[
0=\int_{X_i}\alpha_i\wedge(s_i\omega_i)^2
=\int_M\alpha\wedge\Phi_i^*(s_i\omega_i)^2.
\tag{8}
\]

Only the fixed support of \(\alpha\) enters the last integral. Smooth convergence yields

\[
\int_M\alpha\wedge\omega_\infty^2=0.
\tag{9}
\]

In particular, no estimate on \(s_i\) is needed: the expression before passage to the limit is identically zero. Poincaré duality identifies \(H_c^2(M,\mathbf R)\) with compact four-cycle homology, and the de Rham theorem therefore turns (9) into \([\omega_\infty]^2=0\) in ordinary cohomology.

For the Chern class, the convergent complex structures on each compact region are homotopic for large \(i\). Their tangent bundles consequently have the same restricted Chern classes. Thus

\[
\int_M\alpha\wedge c_2(TM,J)
=\int_{X_i}\alpha_i\wedge c_2(TX_i,J_i)=0.
\tag{10}
\]

Again Poincaré duality and de Rham theory give \(c_2(TM,J)=0\) in ordinary real degree-four cohomology. This is stronger than saying its periods lie in \(12\mathbf Z\).

The same reasoning shows that every compactly supported product and every ordinary characteristic-class pairing detected by these transported four-cycles must vanish. Equations (3), (9), and (10) are the particular consequences needed here.

## Compact divisor and normal-bundle obstruction

If \(D\subset M\) is a nonempty compact complex divisor, its fundamental cycle satisfies

\[
\int_D\omega_\infty^2>0.
\tag{11}
\]

This holds also for singular divisors, using the associated positive integration current. It contradicts \([\omega_\infty]^2=0\). Thus no such divisor exists. More generally, no compact four-cycle calibrated by \(\omega_\infty^2/2\) can occur.

Let \(S\subset M\) instead be an arbitrary compact smooth oriented real codimension-two submanifold, with its oriented normal two-plane bundle \(N_S\). Its compactly supported Poincaré dual restricts to the normal Euler class. Therefore

\[
e(N_S)=j(\operatorname{PD}_c[S])|_S=0
\quad\text{in }H^2(S,\mathbf R).
\tag{12}
\]

In the Calabi–Yau setting \(c_1(TM)=0\) in real cohomology, so \(p_1(TM)=-2c_2(TM)=0\). The splitting \(TM|_S=TS\oplus N_S\) gives

\[
p_1(TS)+e(N_S)^2=0.
\tag{13}
\]

The signature theorem then gives

\[
\sigma(S)=0.
\tag{14}
\]

Thus the normal Euler class itself must vanish over \(\mathbf R\), not just its square or the triple self-intersection.

There is also a useful finite-degree refinement for a smooth compact complex divisor in a candidate bubble. Positivity of its transported \(H_i^2\)-period implies that its class in \(X_i\) is \(a_iH_i\) with \(a_i\ge1\) for large \(i\). Its fixed self-intersection then gives

\[
d_i\le D^3.
\tag{15}
\]

If in addition \(c_2(X_i)H_i=12\), adjunction and Noether's formula on \(D\) give

\[
D^3=K_D^2,\qquad
c_2(M)D+2D^3=12\chi(\mathcal O_D),
\]

and therefore, before using \(d_i\to\infty\),

\[
\chi(\mathcal O_D)=a_i+\frac{a_i^3d_i}{6}>1.
\tag{16}
\]

Every smooth rational or ruled compact exceptional surface is already excluded by (16). For example, the zero section \(\mathbf P^2\subset K_{\mathbf P^2}\) has \((D^3,c_2(M)D)=(9,-6)\), which cannot equal \((a_i^3d_i,12a_i)\) with \(a_i\ge1\).

## Consequence for a specified end topology

Add the hypothesis that \(M\) has a compact core with one smooth product end \(N\times[R,\infty)\), where

\[
N=(S^3/\Gamma\times E)/G
\tag{17}
\]

is a finite smooth quotient, and the action on \(H^1(E,\mathbf R)\) has no invariant vectors. A nontrivial finite elliptic rotation has this property. Assume the action preserves the elliptic orientation, as it does in the holomorphic product models.

Transfer and Künneth give

\[
H^1(N,\mathbf R)=0,\qquad
H^2(N,\mathbf R)=\mathbf R.
\tag{18}
\]

The exact sequence for the compact core and its boundary is

\[
H^1(M,\mathbf R)\longrightarrow H^1(N,\mathbf R)
\longrightarrow H_c^2(M,\mathbf R)
\xrightarrow{\,j\,}H^2(M,\mathbf R)
\longrightarrow H^2(N,\mathbf R).
\tag{19}
\]

Since the first boundary group in (18) vanishes and \(j=0\), exactness yields

\[
\boxed{
H_c^2(M,\mathbf R)=0,\qquad
H_4(M,\mathbf R)=0,\qquad
b_2(M)\le1.
}
\tag{20}
\]

This rules out any modification with that end that creates nonzero real compact four-cycle homology or forces \(b_2\ge2\). The assumption (17) is an end-topology hypothesis, not a conclusion drawn from finite curvature energy or quartic volume growth. Without it, (3) does not imply \(H_c^2(M)=0\).

## Exclusion of the proper crepant-resolution branch

Consider

\[
W=(\mathbf C^2/\Gamma\times E)/G,
\qquad \Gamma\subset SU(2),\quad \Gamma\ne1,
\tag{21}
\]

with a finite holomorphic quotient preserving the Calabi–Yau structure. Suppose \(\widetilde W\to W\) is a proper smooth crepant resolution.

The image of \(\{0\}\times E\) is a compact curve. At a generic point of that curve, the transverse singularity is a nontrivial ADE surface quotient. Resolving it creates exceptional curves. Their closures, allowing finite permutation by monodromy, form an exceptional divisor over the compact curve. Properness makes this divisor compact. Therefore \(\widetilde W\) cannot be a bubble satisfying (1)–(2). This includes ruled exceptional surfaces whose cubic and second-Chern periods happen both to vanish: their positive Kähler four-volume still contradicts (3).

An isolated nontrivial quotient singularity \(\mathbf C^3/H\), \(H\subset SL(3,\mathbf C)\), also forces a compact divisor on a smooth crepant resolution. Since the singularity is isolated, a nonidentity element has no eigenvalue one; hence

\[
\operatorname{age}(g)+\operatorname{age}(g^{-1})=3.
\tag{22}
\]

One of these elements has age one. [Ito–Reid, Theorem 1.4, §2.3 and §2.10](https://arxiv.org/pdf/alg-geom/9411010#page=12) identify the resulting junior class with a crepant divisorial valuation, which appears on every smooth crepant resolution; the zero-dimensional fixed locus makes its divisor compact.

Consequently, for finite Calabi–Yau quotient models whose nonempty singular locus is confined to a compact region, proper crepant resolution is excluded whenever its singular curve has generic ADE transverse type or its singularity is an isolated quotient as above. This statement concerns resolution. It does not exclude a smoothing, a free quotient, or a different complete metric on a topology with no compact divisor.

## The free quotient still passes the test

The models already classified in [the closed ALE quotient note](primitive-closed-ale-quotient.md),

\[
U_m=(Y_{A_{m-1}}\times E)/\mu_m,
\qquad m\in\{2,3,4,6\},
\tag{23}
\]

have free action and \(H^2(Y_{A_{m-1}},\mathbf R)^{\mu_m}=0\). They have

\[
b_2(U_m)=1,\qquad H_4(U_m,\mathbf R)=0,
\tag{24}
\]

and their elliptic Kähler class has square zero. They therefore satisfy every obstruction in (3) and (20).

Nevertheless, their complete locally product Ricci-flat metrics are nonflat, have quartic volume growth, and have finite positive curvature cost

\[
\int_{U_m}c_2(g)\wedge\omega
=\operatorname{Area}(E)\left(1-\frac1{m^2}\right).
\tag{25}
\]

Ordinary \(c_2=0\) is compatible with this nonzero differential-form integral because \(M\) is noncompact; the contribution at infinity has not been removed. The new compact-support argument therefore does not force flatness or classify all finite-energy metrics on the surviving topology.

## A global algebraic obstruction for the suspension model

The deformations \(U_t\) in [the elliptic-persistence obstruction note](primitive-elliptic-persistence-obstruction.md) cannot themselves be algebraic open subsets of compact Calabi–Yau threefolds. There is a direct proof, separate from the bubble obstruction.

Recall the finite étale cover \(Z_t=P_t\times^{\mathbf G_a}Y_m\to U_t\). An additive torsor is trivial over a nonempty affine open subset of \(E\), since its class lies in \(H^1(\mathcal O_E)\). Also \(Y_m=\{xy=z^m-1\}\) is rational: on \(x\ne0\), the coordinates \(x,z\) determine \(y\). Hence

\[
Z_t\ \text{is birational to}\ E\times\mathbf A^2.
\tag{26}
\]

Suppose there were a generically finite dominant rational map \(U_t\dashrightarrow X\) to a smooth compact projective threefold \(X\) with \(K_X\cong\mathcal O_X\). Composing with the finite cover and (26) would give a generically finite dominant rational map

\[
E\times\mathbf P^2\dashrightarrow X.
\tag{27}
\]

A nowhere-zero holomorphic three-form on \(X\) pulls back to a nonzero holomorphic three-form on the domain of definition of (27). Properness of \(X\) makes its indeterminacy locus have codimension at least two; Hartogs extension for sections of the canonical bundle extends the pullback over this locus. This is impossible, because

\[
H^0(E\times\mathbf P^2,K_{E\times\mathbf P^2})=0.
\tag{28}
\]

Thus no such rational map exists. In particular, the whole \(U_t\) has no algebraic open embedding into, or algebraic compactification by, a smooth compact \(K\)-trivial threefold. Equivalently, a projective compactification of the suspension is uniruled, which is incompatible with being birational to a compact Calabi–Yau threefold.

This is an algebraic assertion about the entire model. It does not exclude an analytic embedding of a truncated tube, nor the smooth embeddings on exhausting compact subsets required for a metric bubble. The new local countermodels therefore still expose a persistence gap, while their full algebraic spaces do not supply compact Calabi–Yau candidates.

## Completeness alone does not recover an elliptic curve

There is an elementary complete flat model showing why additive monodromy cannot be excluded using completeness, finite curvature energy and a positive integral Kähler two-period alone. Let

\[
E=\mathbf C/(\mathbf Z+i\mathbf Z),\qquad
T_t=(\mathbf C_v\times\mathbf C_w)/\{(v,w)\sim(v+t\overline\lambda,w+\lambda):\lambda\in\mathbf Z+i\mathbf Z\},
\quad t\ne0.
\tag{29}
\]

Projection to \(w\) makes \(T_t\to E\) the nontrivial additive torsor represented by the antiholomorphic cocycle \(t\overline\lambda\). Its two lattice vectors \((t,1)\) and \((-it,i)\) are complex linearly independent. A complex linear change of coordinates therefore identifies \(T_t\) analytically with \((\mathbf C^*)^2\). In particular, \(T_t\times\mathbf C\) is Stein and contains no compact positive-dimensional analytic subset.

For any positive integer \(h\), the translation-invariant Kähler form

\[
\omega_t=\frac{i}{2}\left(dv\wedge d\overline v+(|t|^2+h)\,dw\wedge d\overline w+dz\wedge d\overline z\right)
\tag{30}
\]

descends to \(T_t\times\mathbf C_z\). On the real torus \((v,w)=(t\overline w,w)\), with \(w\) in the unit square, its period is \(-|t|^2+(|t|^2+h)=h\). The form thus has an integral positive generator period. The metric is complete and flat, has quartic volume growth, and has a parallel holomorphic volume form induced by \(dv\wedge dw\wedge dz\). Topologically it is \(T^2\times\mathbf R^4\), so

\[
b_2=1,\qquad H_4=0,\qquad H_c^2=0,\qquad [\omega_t]^2=0,\qquad c_2=0.
\tag{31}
\]

It satisfies the support and period restrictions proved above. It is flat, however, so it does not realize a nonflat curvature bubble. It only disproves the inference from the listed conditions to a holomorphic elliptic family.

The example also identifies the open part of the actual Hamiltonian suspension. On \(x\ne0\) in \(Y_m=\{xy=z^m-1\}\), put \(q=z/x^m\). The Hamiltonian flow in the persistence note sends \(q\mapsto q+s\). Consequently the corresponding open subset of \(Z_t\) is \(\mathbf C^*\times T_t\), analytically \((\mathbf C^*)^3\). The complete-metric question for the full nonflat suspension includes the extension across \(x=0\); the flat torsor construction does not answer it.

Another familiar limitation example is the suspension of a hyperkähler ALE surface \(Y\) by an infinite-image homomorphism from an elliptic lattice into a triholomorphic isometric circle. Its locally product metric is complete, has quartic growth and finite curvature energy, while its monodromy need not become trivial after a finite cover. Such connected circle monodromy acts trivially on the ADE cohomology. The suspension is smoothly a product, and the nonzero map \(H_c^2(Y)\to H^2(Y)\) gives a nonzero map \(H_c^2\to H^2\) on the total space. Thus the new support obstruction excludes this example from an actual unbounded-degree sequence. It supplies no remaining counterexample.

## A finite-energy filter for an exact Kähler form

A separate elementary observation explains why several nonproduct complete examples do not enter the remaining branch. Let \((M^6,g,\omega)\) be complete Ricci-flat Kähler, suppose

\[
\omega=d\eta,\qquad |\eta|_g\le C(1+r),\qquad \int_M|\operatorname{Rm}|^2\,dV_g<\infty.
\tag{32}
\]

Choose compactly supported cutoffs \(\chi_R\) equal to one on \(B_R\), supported in \(B_{2R}\), with \(|d\chi_R|\le C/R\). The closed Chern form satisfies

\[
\int_M\chi_Rc_2(g)\wedge\omega
=-\int_M d\chi_R\wedge c_2(g)\wedge\eta.
\tag{33}
\]

The absolute value of the right side is bounded by \(C\int_{B_{2R}\setminus B_R}|\operatorname{Rm}|^2\), which tends to zero. On a Ricci-flat Kähler threefold, \(c_2(g)\wedge\omega\) is a positive constant multiple of \(|\operatorname{Rm}|^2dV_g\). Dominated convergence in (33) therefore gives \(\operatorname{Rm}=0\). No volume-growth assumption is needed for this implication. Exactness without the controlled primitive is insufficient for this proof, and a nonzero Kähler two-period prevents (32).

For comparison, Yang Li's nonflat metric on \(\mathbf C^3\) has quartic growth but infinite total \(L^2\) curvature, explicitly discussed in [§2.11.2, printed page 56](https://arxiv.org/pdf/1902.08770#page=62). The Taub–NUT metrics of Apostolov–Cifarelli on \(\mathbf C^3\) have growth \(r^5\), by [Theorem 1.4 and Lemma 5.8](https://arxiv.org/pdf/2305.15626#page=28). For their \(\ell=2\) family, the global potential estimates \(\omega=dd^cH\), \(H\asymp r^2\), \(|dH|^2\le CH\) in [Min, Propositions 6.5–6.6](https://arxiv.org/pdf/2411.04553#page=27) imply the controlled primitive condition, so their nonflatness also forces infinite \(L^2\) curvature by (33). These examples do not settle the complete finite-energy case with the surviving elliptic two-period.

## Remaining geometric question

The actual unbounded-degree sequence now has a stronger necessary condition on every smooth Kähler bubble: all compact four-cycle Kähler and second-Chern periods vanish, the compact-support map in degree two is zero, and no compact divisor can occur. These conditions exclude the divisorial resolution mechanisms discussed above and constrain every modification of a specified quotient end.

What remains is a geometric classification or another obstruction for complete finite-energy bubbles on the surviving smoothing topology. Quartic volume growth alone does not supply it, and neither does the compact-support theorem prove the required end topology or extension of an end torus cover. The free models (23) show why the remaining step must use information beyond the vanishing of compact four-cycle periods.

The [Euclidean-growth energy theorem](primitive-euclidean-energy-growth.md) now gives a uniform positive asymptotic quadratic curvature-energy coefficient at fixed noncollapse for every nonflat complete limit with global parallel volume form. It needs neither bounded full curvature nor an asymptotic model. In the quartic TALE case, the [end and Lefschetz theorem](primitive-tale-fundamental-group.md) makes this support map injective, upgrades primitive vanishing to integral \(H_4=0\), and confines the finite-fundamental-group alternative to a specific \(2\)- or \(3\)-primary middle-homology obstruction. These strengthen the consequences of an extracted limit, without supplying extraction.

## Thirty-fourth-batch continuation

The [local-cover transport theorem](primitive-unwrapped-period-transport.md) now permits overlapping local diffeomorphisms from an exhaustion of the actual limit. If the length scale satisfies \(s_i^4/d_i\to0\), ordinary four-cycle pushforward gives \([\omega_Z^2]=c_2(Z)=0\) and excludes compact divisors. If \(s_i\to0\), the Kähler form is exact and compact symplectic surfaces are excluded. Compact-support transfer gives only an averaged overlap relation, so the embedded conclusion \(H_c^2\to H^2=0\) is not asserted for arbitrary covers. With a global parallel volume form, any complete nonflat shrinking full quartic TALE covering limit is nevertheless excluded. Compatible complete-cover extraction and energy control through unbounded multiplicity remain open. The [integral-scale comparison](primitive-integral-scale-collapse.md) has primitive ample degree one and cost ten, but not a very ample polarization, exact cost twelve or divergent degree; its uniform collapse tests only the weaker hypotheses.
