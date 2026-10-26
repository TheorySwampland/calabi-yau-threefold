# The nonquotient kernel obstruction

Date: 2026-10-27. Status: a precise limitation of replacing the universal-cluster source by a fixed noncommutative crepant resolution. The nonexistence statement below is established in the cited literature; the cotangent-module and transform calculations are derived here. These are obstructions to this categorical mechanism, not counterexamples to movable Chern nonnegativity. They remain compatible with a direct argument using a saturated cotangent lattice at an isolated local complete intersection point.

## Result

The [quotient-source argument](general-canonical-escape-cost.md) uses actual bundles on a smooth canonical stack. Its point-local inputs are positive sums of a fixed finite set of representations, and their universal transforms have exceptional second Chern character of order at most their rank. An arbitrary canonical starting singularity does not have an automatic replacement with these properties.

There are three distinct issues.

* A three-dimensional isolated canonical hypersurface can admit a smooth projective crepant resolution and admit no noncommutative crepant resolution, abbreviated NCCR.
* Even when an NCCR exists, the reflexive symmetric cotangent tower at a singular isolated hypersurface cannot come from projective modules over one fixed NCCR. Its minimal number of generators grows cubically while its rank grows quadratically.
* Allowing general modules restores derived transforms, but no unrestricted positivity follows from the module heart. For reflexive inputs in dimension three there is a useful improvement: a tilting-bundle inverse produces a coherent sheaf. In the normalized hypersurface cotangent construction this sheaf is exactly the ordinary pullback, with the original torsion and saturation problem still present.

Thus neither NCCR existence nor an abelian equivalence with actual bundles can be assumed in a general extension of the quotient theorem. A perfect or differential graded replacement remains possible only with additional control of its actual sheaf lattice and exceptional correction.

## Nonexistence of an NCCR

Let

\[
R=\mathbb C[[x_0,x_1,x_2,x_3]]/
\bigl(x_0^4+x_1^3+x_2^3+x_3^3\bigr).
\tag{NK1}
\]

This is a singular isolated three-dimensional hypersurface. Its ordinary blowup at the closed point is a smooth crepant resolution. To see smoothness explicitly, in the \(x_0\)-chart write \(x_i=x_0u_i\) for \(i=1,2,3\). The strict transform is

\[
x_0+u_1^3+u_2^3+u_3^3=0,
\tag{NK2}
\]

which is smooth. In the \(x_1\)-chart the equation is

\[
x_1u_0^4+1+u_2^3+u_3^3=0.
\tag{NK3}
\]

A point on the exceptional divisor at which all first derivatives vanish would have \(u_0=u_2=u_3=0\), contradicting (NK3); the other two charts are identical. The hypersurface has multiplicity three in a smooth fourfold, so adjunction gives discrepancy \(3-3=0\). These are the standard blowups in [Lin, *On crepant resolution of some hypersurface singularities and a criterion for UFD*, Theorem A and Section 3](https://www.math.ntu.edu.tw/~linhw/papers/TransAMS-crepant.pdf#page=2).

The same ring is factorial. Indeed, Lin's Theorem B reduces this to the absence of integers

\[
1\le n_0\le3,\qquad 1\le n_i\le2\quad (i=1,2,3),
\]

satisfying

\[
\frac{n_0}{4}+\frac{n_1+n_2+n_3}{3}=2.
\tag{NK4}
\]

Multiplication by twelve and reduction modulo four would give \(3n_0\equiv0\pmod4\), which is impossible. The canonical condition in that theorem holds because \(1/4+1/3+1/3+1/3=5/4>1\). See [Lin, Theorem B](https://www.math.ntu.edu.tw/~linhw/papers/TransAMS-crepant.pdf#page=3).

[Dao, *Remarks on non-commutative crepant resolutions of complete intersections*, Theorem 3.1(1)](https://arxiv.org/pdf/0911.4541#page=6) rules out an NCCR for a singular three-dimensional isolated equicharacteristic hypersurface with torsion divisor class group. In particular (NK1) has no NCCR.

Consequently smooth crepant resolvability does not imply the existence of an ordinary NCCR source. The algebraic blowup realizing this completed germ cannot admit a tilting complex inducing an equivalence with an ordinary ring: [Iyama–Wemyss, *Singular derived categories of Q-factorial terminalizations and maximal modification algebras*, Theorem 1.5(2)](https://arxiv.org/pdf/1108.4518#page=3) would make that ring an NCCR, whose localization and completion would contradict Dao's theorem. This does not rule out a differential graded generator or a categorical resolution.

The example is local. No compact strict Calabi–Yau realization, unfavorable global Chern pairing, or failure of the [single-fiber positivity result](general-single-fiber-chern-selection.md) is claimed.

## The symmetric cotangent module

Let \((R,\mathfrak m)\) be the complete local ring of a singular isolated three-dimensional hypersurface over \(\mathbb C\):

\[
R=\mathbb C[[x_1,x_2,x_3,x_4]]/(f),
\qquad f\in(x_1,x_2,x_3,x_4)^2.
\tag{NK5}
\]

Assume that \(R\) is a normal domain. Differential modules over the complete ring mean continuous differentials, equivalently the completion of the algebraic differential module in the algebraizable case. Put

\[
U=\operatorname{Spec}R\setminus\{\mathfrak m\},\qquad
M_m=\operatorname{Sym}^{[m]}\Omega_R^1.
\tag{NK6}
\]

For every \(m\ge1\), there is a minimal free resolution

\[
0\longrightarrow R^{b_m}
\xrightarrow{\ell}
R^{a_m}
\longrightarrow M_m\longrightarrow0,
\qquad
a_m=\binom{m+3}{3},\quad b_m=\binom{m+2}{3}.
\tag{NK7}
\]

Here the map is multiplication, in polynomial degree \(m\), by

\[
\ell=\sum_{i=1}^4 f_i t_i,
\qquad f_i=\frac{\partial f}{\partial x_i},
\tag{NK8}
\]

from \(R[t_1,t_2,t_3,t_4]_{m-1}\) to \(R[t_1,t_2,t_3,t_4]_m\).

For completeness, the conormal presentation identifies \(\operatorname{Sym}\Omega_R^1\) with \(R[t_1,t_2,t_3,t_4]/(\ell)\). Multiplication by the nonzero polynomial \(\ell\) is injective because \(R[t_1,t_2,t_3,t_4]\) is a domain. All matrix entries in (NK7) lie in \(\mathfrak m\), so the presentation is minimal and its cokernel has projective dimension one. Auslander–Buchsbaum gives depth two. It is locally free on \(U\); any torsion would therefore have finite length, which depth two excludes. The cokernel is torsionfree and satisfies \(S_2\), hence is reflexive. Thus the ordinary symmetric power already equals the reflexive power in (NK6), proving (NK7).

In particular

\[
\operatorname{depth}_R M_m=2,
\qquad
\mu_R(M_m)=\binom{m+3}{3},
\qquad
\operatorname{rk}_R M_m=\binom{m+2}{2},
\tag{NK9}
\]

and

\[
\frac{\mu_R(M_m)}{\operatorname{rk}_R M_m}
=\frac{m+3}{3}\longrightarrow\infty.
\tag{NK10}
\]

The module is perfect over the singular ring, but it is never maximal Cohen–Macaulay. These are compatible facts: its projective dimension is one, not zero.

## The finite projective obstruction

Fix finitely many nonzero reflexive \(R\)-modules \(G_1,\ldots,G_s\), with ranks \(r_i>0\), and define

\[
C_G=\max_i\frac{\mu_R(G_i)}{r_i}.
\tag{NK11}
\]

Every positive direct sum \(G=\bigoplus_iG_i^{\oplus n_i}\) satisfies

\[
\mu_R(G)\le C_G\operatorname{rk}_R G.
\tag{NK12}
\]

By (NK10), \(M_m\) cannot be such a sum once \((m+3)/3>C_G\). Since the ring is complete local, Krull–Schmidt applies to a fixed finite module \(G\); consequently the same conclusion holds for the additive category \(\operatorname{add}(G)\) consisting of summands of finite sums of \(G\).

Now let \(A=\operatorname{End}_R(G)\) be a fixed NCCR, and suppose a projective right \(A\)-module \(P_m\) is proposed as the noncommutative lift of \(\operatorname{Sym}^m\Omega_U^1\). Under reflexive Morita equivalence its associated \(R\)-module is

\[
(P_m\otimes_A G)^{**}\in\operatorname{add}(G).
\tag{NK13}
\]

If its restriction to \(U\) is \(\operatorname{Sym}^m\Omega_U^1\), uniqueness of reflexive extension forces it to be \(M_m\). Equations (NK10)–(NK13) rule this out for all sufficiently large \(m\). The equivalence between projective \(A\)-modules and \(\operatorname{add}(G)\) is also stated explicitly in [Dao, Construction 2.8](https://arxiv.org/pdf/0911.4541#page=4).

If \(G\) is a generator, meaning \(R\in\operatorname{add}(G)\), the obstruction holds for every \(m\ge1\). Indeed, the NCCR condition makes \(A\) maximal Cohen–Macaulay; then \(G\), a summand of a finite sum of copies of \(A\) as an \(R\)-module, is maximal Cohen–Macaulay too. Every object of \(\operatorname{add}(G)\) has depth three, whereas \(M_m\) has depth two.

This issue occurs even where NCCR existence is not in doubt. The cone over a smooth cubic surface is an isolated canonical hypersurface, its vertex blowup is crepant, and it has an NCCR by [Van den Bergh, *Non-commutative crepant resolutions*, corrected version, Section 7 and Proposition 7.3](https://arxiv.org/pdf/math/0211064#page=14). It still satisfies (NK7)–(NK10).

The conclusion concerns projective input over a fixed algebra, or positive sums of finitely many fixed tautological modules. It does not prohibit a sequence of new sheaves, a projective resolution with cancellation, or a geometric saturation construction on the crepant resolution.

## What reflexive input does provide

An NCCR has finite global dimension; unbounded projective dimension is therefore not the obstruction here. In dimension three one has a stronger statement. If \(A\) is a three-dimensional NCCR and \(P\) is reflexive as an \(R\)-module, then

\[
\operatorname{pd}_A P\le1.
\tag{NK14}
\]

This is [Iyama–Reiten, *Fomin–Zelevinsky mutation and tilting modules over Calabi–Yau algebras*, Proposition 8.4(1)(i)](https://arxiv.org/pdf/math/0605136#page=45); it follows from their Auslander–Buchsbaum formula \(\operatorname{pd}_A P+\operatorname{depth}_R P=3\), Proposition 2.3.

Suppose further that a smooth integral crepant resolution \(f:X\to\operatorname{Spec}R\) has a tilting vector bundle \(\mathcal T\), with \(A=\operatorname{End}_X(\mathcal T)\), inducing the usual equivalence

\[
\Psi(-)=(-)\otimes_A^{\mathbf L}\mathcal T.
\tag{NK15}
\]

Resolve a reflexive \(P\) by \(0\to P_1\to P_0\to P\to0\). Each \(\Psi(P_i)\) is a vector bundle \(\mathcal T_i\). The map \(\mathcal T_1\to\mathcal T_0\) is injective at the generic point, where the equivalence is ordinary Morita equivalence. Its kernel is a rank-zero subsheaf of a vector bundle on an integral scheme and is therefore zero. Hence

\[
\Psi(P)\simeq
\operatorname{coker}(\mathcal T_1\longrightarrow\mathcal T_0)
\quad\text{in degree zero}.
\tag{NK16}
\]

This is a genuine coherent sheaf. It need not be locally free or torsionfree. Removing its torsion and taking its reflexive hull can change its exceptional second Chern character. A bound on projective dimension alone controls neither those changes nor the multiplicities in the two projective terms.

## The normalized cotangent transform is ordinary pullback

For the isolated hypersurface of (NK5), suppose that \(G\) is a maximal Cohen–Macaulay NCCR generator containing \(R\), and that the chosen tilting bundle contains \(\mathcal O_X\), with the summands corresponding under the equivalence. Set

\[
P_R=\operatorname{Hom}_R(G,R),
\qquad
P_m=\operatorname{Hom}_R(G,M_m).
\tag{NK17}
\]

The first module is projective. Since \(R\) is Gorenstein and \(G\) is maximal Cohen–Macaulay, local duality gives \(\operatorname{Ext}_R^1(G,R)=0\). Applying \(\operatorname{Hom}_R(G,-)\) to (NK7) is therefore exact:

\[
0\longrightarrow P_R^{b_m}
\xrightarrow{\ell}
P_R^{a_m}
\longrightarrow P_m\longrightarrow0.
\tag{NK18}
\]

The normalized equivalence sends \(P_R\) to \(\mathcal O_X\), and its \(R\)-linearity sends the matrix in (NK18) to the same pulled-back gradient matrix. Consequently

\[
\Psi(P_m)
\simeq
\left[\mathcal O_X^{b_m}
\xrightarrow{f^*\ell}
\mathcal O_X^{a_m}\right]
\simeq f^*M_m.
\tag{NK19}
\]

The last complex has no negative cohomology: multiplication by the nonzero linear polynomial \(f^*\ell\) is injective over the smooth integral local rings of \(X\). Its degree-zero sheaf can have torsion along exceptional divisors, exactly as ordinary pullback can.

There is also a formal version of this observation. A \(\operatorname{Perf}(R)\)-linear functor from a categorical resolution, whose distinguished unit maps to \(\mathcal O_X\), sends any perfect input induced from \(R\) to its derived pullback. For a perfect \(K\), the compatibility is

\[
\Phi(K\otimes_R^{\mathbf L}\mathbf1)
\simeq Lf^*K\otimes_X^{\mathbf L}\Phi(\mathbf1)
\simeq Lf^*K.
\tag{NK20}
\]

Thus replacing the ambient category does not by itself alter the hypersurface cotangent lattice. A different extension must be an additional choice, and its torsion, hull, and exceptional pairing must be controlled geometrically. Equation (NK20) applies to a normalized perfect-linear construction; it is not an assertion about every conceivable kernel or every differential graded module.

## Why the full module heart has no Chern sign

The reflexivity restriction in (NK14) matters. Consider the small resolution of the ordinary double point

\[
X=\operatorname{Tot}_{\mathbb P^1}
\bigl(\mathcal O(-1)\oplus\mathcal O(-1)\bigr),
\qquad C\simeq\mathbb P^1,
\tag{NK21}
\]

with projection \(p:X\to\mathbb P^1\), inclusion \(j:C\hookrightarrow X\), and tilting bundle \(\mathcal T=\mathcal O_X\oplus p^*\mathcal O(1)\). This is the elementary NCCR in [Van den Bergh, *Three-dimensional flops and non-commutative rings*, the introduction and Theorem A](https://arxiv.org/pdf/math/0207170#page=2).

The relevant transforms can be checked directly:

\[
R\operatorname{Hom}_X(\mathcal T,j_*\mathcal O_C)
=(\mathbb C,0)=S_0,
\tag{NK22}
\]

\[
R\operatorname{Hom}_X
\bigl(\mathcal T,j_*\mathcal O_C(-1)[1]\bigr)
=(0,\mathbb C)=S_1.
\tag{NK23}
\]

Indeed \(H^*(\mathbb P^1,\mathcal O(-1))=0\), while \(H^1(\mathbb P^1,\mathcal O(-2))=\mathbb C\). The right sides are the ordinary simple modules at the two vertices. Therefore

\[
\Psi(S_0)=j_*\mathcal O_C,
\qquad
\Psi(S_1)=j_*\mathcal O_C(-1)[1].
\tag{NK24}
\]

Their second Chern characters have opposite signs:

\[
\operatorname{ch}_2\Psi(S_0)=[C],
\qquad
\operatorname{ch}_2\Psi(S_1)=-[C].
\tag{NK25}
\]

Both modules are supported at the singular point and disappear on the regular locus. Thus the smooth-locus restriction, generic rank, a fixed kernel, and finite projective dimension do not bound the exceptional Chern contribution: adding \(q_m\) copies of either simple changes it by \(\pm q_m[C]\), with arbitrary growth of \(q_m\).

These added summands are not reflexive, so this example does not contradict (NK16), and it does not obstruct a specifically selected reflexive cotangent module. It shows why an unrestricted derived or perverse-heart replacement cannot inherit the [actual reflexive-sheaf transport inequality](general-reflexive-flop-compensation.md) merely by additivity in a Grothendieck group.

## The full neighborhood of the scalar quotient

The scalar quotient \(\tfrac13(1,1,1)\) supplies a useful positive test for a mixed construction. Write

\[
S=\mathbb C[x_1,x_2,x_3],\qquad R=S^{\mu_3},\qquad
f:X=\operatorname{Tot}_{\mathbb P^2}\mathcal O(-3)
\longrightarrow Y=\operatorname{Spec}R,
\tag{NK26}
\]

and let \(p:X\to\mathbb P^2\) be the bundle projection and \(E\) the zero section. Then, on the entire total space,

\[
\mathcal B:=(f^*\Omega_Y^1)^{**}
\simeq p^*\mathcal O_{\mathbb P^2}(2)\otimes\mathbb C^3.
\tag{NK27}
\]

This is true whether \(\Omega_Y^1\) denotes Kähler differentials or their reflexive hull. In particular it proves projective triviality on the full analytic or formal neighborhood of \(E\), rather than merely on \(E\).

Here is an explicit calculation for Kähler differentials. On the chart of \(X\) over the projective coordinate chart \(x_i\ne0\), use coordinates

\[
t_i=x_i^3,\qquad u_j=x_j/x_i\quad(j\ne i).
\]

The symbols \(x_i\) themselves are used only on the scalar cover; \(t_i,u_j\) are genuine coordinates on \(X\). The invariant forms

\[
b_j^{(i)}=x_i^2\,dx_j
\tag{NK28}
\]

are regular on this chart, since

\[
b_i^{(i)}=\tfrac13dt_i,\qquad
b_j^{(i)}=\tfrac13u_jdt_i+t_i\,du_j\quad(j\ne i).
\tag{NK29}
\]

They span a free rank-three submodule of \(\Omega_X^1\): their coefficient determinant in the coordinate differential basis is \(\pm t_i^2/3\), a nonzero element. Each belongs to the image of \(f^*\Omega_Y^1\), because

\[
b_i^{(i)}=\tfrac13d(x_i^3),\qquad
b_j^{(i)}=d(x_i^2x_j)-\tfrac23u_jd(x_i^3).
\tag{NK30}
\]

Conversely, the ring \(R\) is generated by cubic monomials. The differential of every cubic monomial \(g\) is a combination of the \(b_j^{(i)}\): its coefficient at \(b_j^{(i)}\) is \(x_i^{-2}\partial g/\partial x_j\), a quadratic polynomial in the ratios \(x_k/x_i\). Hence the image of \(f^*\Omega_Y^1\to\Omega_X^1\) is exactly their span. The kernel is precisely the torsion, since the map is an isomorphism at the generic point and \(\Omega_X^1\) is torsionfree. Thus the torsionfree pullback is already this vector bundle.

On the overlap of the \(i\)- and \(k\)-charts the ordered frames satisfy

\[
b_j^{(k)}=(x_k/x_i)^2b_j^{(i)}
\quad\text{for every }j.
\tag{NK31}
\]

These are scalar transition matrices for \(p^*\mathcal O(2)\), with no dependence on the fiber coordinate. This proves (NK27). Equivalently, the reflexive differential module is \(M_2\otimes\mathbb C^3\), where \(M_2=\bigoplus_{n\ge0}S_{3n+2}\); its pullback line module is \(p^*\mathcal O(2)\). Since it is generated by quadratic monomials, this reflexive input gives the same local frames (NK28).

The scalar factors in (NK31) cancel exactly in the determinant-normalized cubic symmetric power:

\[
\mathcal W
:=(\operatorname{Sym}^3\mathcal B\otimes(\det\mathcal B)^{-1})^{**}
\simeq\mathcal O_X^{\oplus10}.
\tag{NK32}
\]

There is no need for a reflexive hull in (NK32), since all its factors are vector bundles. The freeness holds globally on \(X\), and therefore on every infinitesimal neighborhood of \(E\).

To compare with the downstairs symmetric differential, the group \(\mu_3\) acts trivially on \(\operatorname{Sym}^3\langle dx_1,dx_2,dx_3\rangle\), so

\[
\operatorname{Sym}^{[3]}\Omega_Y^1
\simeq\mathcal O_Y\otimes
\operatorname{Sym}^3\langle dx_1,dx_2,dx_3\rangle.
\tag{NK33}
\]

After the invariant volume form \(\sigma=dx_1\wedge dx_2\wedge dx_3\) trivializes \(\omega_Y\), (NK32) identifies with the ordinary pullback of (NK33). Explicitly, a cubic product of frame vectors has numerator \(x_i^6\,dx_a dx_b dx_c\), while the determinant frame is \(x_i^6\sigma\); their ratio is \(dx_a dx_b dx_c/\sigma\), independent of the chart. Multiplication by \(\sigma\) gives the indicated identification. Before choosing a volume trivialization, the intrinsic comparison includes the factor \(\omega_Y^{-1}\).

The determinant itself is not trivial: \(\det\mathcal B=p^*\mathcal O(6)=\mathcal O_X(-2E)\). Its inclusion into \(\omega_X\) vanishes to order two along \(E\), as (NK29) also shows. The cancellation in (NK32), including this exceptional order, is what makes the normalized bundle trivial.

## Implication for the general mechanism

The universal NCCR replacement is unavailable for the concrete crepant hypersurface (NK1). Where an NCCR is available, projective input cannot supply the entire symmetric cotangent tower, and the natural normalized reflexive input recovers ordinary pullback. These conclusions identify a limitation of the categorical shortcut while preserving the direct geometric route.

To use a more general fixed perfect kernel, one still needs an actual reflexive sheaf agreeing with the cotangent construction on the regular locus and an estimate on its exceptional second Chern character after the required torsion and hull operations. A virtual rank-three perfect class, finite homological dimension, or derived equivalence alone does not give that estimate. For isolated local complete intersection points, a saturated conormal flag and relative nefness can supply geometric information unavailable from the categorical formalism alone; the resulting compensation must be proved in that geometric setting.
