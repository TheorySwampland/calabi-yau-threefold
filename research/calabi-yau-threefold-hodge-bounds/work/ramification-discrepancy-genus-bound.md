# Controlling exceptional evaluation by branch discrepancy

Date: 2026-10-22. Status: a new conditional deduction with a complete valuation argument, pending independent review. A canonical half-branch pair replaces quasi-finiteness in the ramification inequality. Consequently, a nontrivial evaluation with globally simple-normal-crossing branch has the same absolute genus-to-volume bound even when its complete general fibres meet exceptional divisors. A precise error divisor records the remaining failure. This does not settle the unrestricted rank-one problem.

## Setting and result

Let $X$ be a smooth strict projective Calabi–Yau threefold with $\rho(X)=1$, primitive ample numerical generator $L$, and $d=L^3$. Let

\[
 Y\xrightarrow{p}X,\qquad q:Y\longrightarrow T,
 \qquad \dim T=2,
\tag{1}
\]

be a normalized algebraic covering family: $Y,T$ are smooth and integral, $q$ is smooth and proper with connected curve fibres $F$ of genus $g$, and $p$ is a dominant generically finite morphism. Assume $p|_F$ normalizes its integral image $C$, and put $e=L\cdot C$. Unlike [the preceding ramification note](galois-covering-genus-bound.md), no quasi-finiteness of $p$ along $F$ is assumed.

Let $B\equiv aL$, $a\geq1$, be a prime branch divisor of the finite normalization of $X$ in $\mathbf C(Y)$. Let $U_B$ be the sum of prime divisors on $Y$ that dominate $B$ and have ramification index one. Then

\[
 \boxed{(X,\tfrac12B)\text{ canonical}
 \quad\Longrightarrow\quad
 ae\leq U_B\cdot F+4g-4.}
\tag{2}
\]

Here canonical means that every exceptional divisorial valuation $v$ over $X$ has discrepancy $a(v,X,\tfrac12B)\geq0$. In particular, a smooth $B$ satisfies the condition.

If in addition $U_B\cdot F=0$, then

\[
 \boxed{g\geq2,\qquad e\leq4(g-1),
 \qquad d\leq1728(g-1)^3.}
\tag{3}
\]

This includes a branch divisor of a Galois intermediate cover when that divisor satisfies the half-branch condition. It also gives the following geometric corollary: if $X$ is simply connected, $\deg p>1$, and the reduced branch divisor of the finite normalization is globally simple normal crossing, then (3) holds without quasi-finiteness. Bounded genus therefore gives a bounded family and a uniform Hodge bound in this enlarged class.

Two further deductions below concern the exceptional alternative itself: quasi-finiteness is automatic when $g=1$; and if $p$ is the blowup of finitely many distinct points and $q$ extends over the whole blowup as a fibration to a normal projective surface, then $d\leq(g-1)^3$.

## The valuation calculation

Fix a nowhere-vanishing three-form $\Omega$ on $X$. Its pullback is a regular, generically nonzero three-form on $Y$, with effective divisor

\[
 R=\operatorname{div}(p^*\Omega),\qquad K_Y\sim R.
\tag{4}
\]

This divisor includes the exceptional Jacobian contributions. Since $F$ is a smooth fibre with trivial normal bundle,

\[
 R\cdot F=2g-2.
\tag{5}
\]

Let $E$ be a prime divisor on $Y$. Restriction of its normalized valuation to the finite subfield $\mathbf C(X)$ has the form

\[
 \operatorname{ord}_E|_{\mathbf C(X)}=m_Ev_E,
 \qquad m_E\in\mathbf Z_{>0},
\]

where $v_E$ is a normalized divisorial valuation over $X$. Finite field extension preserves the residue transcendence degree, so the restricted valuation is divisorial. Write $a_E=a(v_E,X)$ and $b_E=v_E(B)$. Then

\[
 \boxed{\operatorname{ord}_E(R)=m_E(a_E+1)-1,
 \qquad \operatorname{ord}_E(p^*B)=m_Eb_E.}
\tag{6}
\]

To see the first identity directly, choose a smooth birational model of $X$ containing the divisor of $v_E$. Near its generic point the pulled-back volume form is a unit times $t^{a_E}\,dt\wedge du\wedge dv$. Under the finite field extension, the transverse parameter has order $m_E$, contributing $m_E-1$ to its differential, while the residue-field extension is separable. The resulting order is $m_Ea_E+m_E-1$. The identity is local at the generic point of $E$ and does not require a proper or quasi-finite map $Y\to X$.

If $E$ dominates $B$, then $a_E=0$ and $b_E=1$. Its coefficient in $R-\tfrac12p^*B+\tfrac12U_B$ is zero for $m_E=1$, and is $m_E/2-1\geq0$ for $m_E\geq2$.

If $E$ is contracted by $p$, then (6) gives

\[
 \operatorname{ord}_E\bigl(R-\tfrac12p^*B\bigr)
 =m_Ea(v_E,X,\tfrac12B)+(m_E-1).
\tag{7}
\]

Under the canonical half-branch hypothesis this is nonnegative. A nonexceptional prime lying above another target divisor contributes a nonnegative coefficient as well. Thus

\[
 p^*B\leq U_B+2R.
\tag{8}
\]

The general $F$ is contained in none of the finitely many divisors in (8), so intersection preserves the inequality. Projection formula and (5) prove (2). If $U_B\cdot F=0$, positivity of $ae$ gives $g\geq2$ and $e\leq4(g-1)$. The established covering-degree theorem $d\leq27e^3$ proves (3).

For a smooth branch component, the exceptional part is also visible without discrepancy terminology. At the generic point of a contracted prime whose image lies in $B$, choose a coordinate $x$ cutting out $B$ and another local function vanishing on the image. Their pullbacks have positive orders along $E$; their wedge forces the Jacobian order to be at least the order of $p^*x$. Thus those exceptional coefficients satisfy an even stronger inequality than (8).

## An exact exceptional error divisor

For a general prime branch divisor $B$, define the effective integral divisor

\[
 A_B=
 \sum_{\substack{E\subset Y\ \mathrm{prime}\\
                  \operatorname{codim}_X p(E)\geq2}}
 \max\{m_Eb_E-2\operatorname{ord}_E(R),0\}\,E.
\tag{9}
\]

Only finitely many primes occur, because a positive coefficient requires $E$ to occur in $p^*B$. The coefficient comparison is now unconditional:

\[
 \boxed{p^*B\leq U_B+2R+A_B,
 \qquad ae\leq U_B\cdot F+4g-4+A_B\cdot F.}
\tag{10}
\]

The exceptional coefficient before taking its positive part equals

\[
 m_Eb_E-2\operatorname{ord}_E(R)
 =-2m_Ea(v_E,X,\tfrac12B)-2(m_E-1).
\tag{11}
\]

Consequently, $A_B$ is supported over noncanonical centres of $(X,\tfrac12B)$. More precisely, a prime contributes only if

\[
 a(v_E,X,\tfrac12B)<-\frac{m_E-1}{m_E}.
\tag{12}
\]

Thus not every horizontal exceptional divisor creates an error. Only the valuations satisfying (12) do. The criterion in (2) can also be weakened to $A_B\cdot F=0$: noncanonical valuations which are absent from the evaluation model, or whose divisors are vertical over $T$, do not affect the inequality.

If $g\leq G$, $U_B\cdot F=0$, and $d>1728(G-1)^3$, the covering-degree theorem forces $e>4(G-1)$, and (10) gives the quantitative requirement

\[
 \boxed{A_B\cdot F\geq ae-4g+4>0.}
\tag{13}
\]

This requires an actual exceptional divisor on the given family, horizontal over $T$, whose image is a noncanonical centre of the half-branch pair. The abstract presence of a singular branch locus alone is insufficient.

## Genus one makes evaluation quasi-finite

If $g=1$, (5) gives $R\cdot F=0$. Since $R$ is effective and a general $F$ is contained in none of its components, this implies $F\cap R=\varnothing$. The Jacobian determinant is therefore invertible at every point of $F$, so $p$ is étale there, and in particular quasi-finite.

Moreover, $q(R)$ is closed because $q$ is proper, and it does not contain the general point of $T$. After deleting it, $p$ is étale everywhere on the restricted family. Thus the complete-fibre quasi-finiteness hypothesis in the earlier genus-one results is automatic for every diagram (1). No purity assertion about the exceptional locus is needed.

In this genus-one case, $\deg p=1$ is impossible on a rank-one target: the resulting quasi-finite birational evaluation identifies $Y$ with an open subset of $X$, and a divisor pulled back from a compactification of $T$ has zero intersection with the complete general fibre, contradicting $\rho(X)=1$. For simply connected $X$, all the earlier exclusions of Galois intermediate covers, nilpotent monodromy and branch simple normal crossings outside a finite set therefore hold without separately assuming quasi-finiteness or imposing a volume threshold. A horizontal exceptional divisor over an isolated bad branch point cannot provide a genus-one escape.

## A Galois intermediate cover and a canonical normalization

The condition $U_B=0$ still follows from a nontrivial Galois intermediate cover. Indeed, the morphism $p$ factors through the finite normalization associated with every intermediate field: integral functions pull back to regular functions on the normal $Y$. Above a branch component of a Galois intermediate cover, every nonexceptional evaluation ramification index is divisible by the intermediate inertia order, and is therefore at least two.

There is also a distinct sufficient condition which controls all exceptional contributions at once. Suppose $X$ is simply connected and there is a nontrivial Galois intermediate normalization $k:W\to X$ with canonical singularities. Write

\[
 \Delta=\sum_i(1-1/n_i)B_i,
 \qquad K_W\sim_{\mathbf Q}k^*(K_X+\Delta).
\tag{14}
\]

The intermediate cover is branched by purity and simple connectedness, so $\Delta\equiv bL$ with $b\geq\tfrac12$. For the induced generically finite map $h:Y\to W$, the same valuation formula gives

\[
 K_Y-h^*K_W\geq0:
\]

each coefficient is $m(a(v,W)+1)-1\geq0$, since $W$ is canonical. A general fibre avoids containment in this effective divisor, and therefore

\[
 2g-2=K_Y\cdot F\geq h^*K_W\cdot F=be\geq\tfrac12e.
\tag{15}
\]

This again proves (3), without any quasi-finiteness assumption. Canonical singularities of the intermediate normalization and canonicity of an individual half-branch pair are separate sufficient criteria; neither is being inferred from the other.

## The branch-crossing corollary

Assume now that $X$ is simply connected and $\deg p>1$. Let $B_{\mathrm{tot}}$ be the reduced branch divisor of the full finite normalization $Z\to X$.

If $B_{\mathrm{tot}}$ is globally simple normal crossing, all its prime components are smooth and ample. [Libgober, Theorem 2.1](https://homepages.math.uic.edu/~libgober/otherpapers/export/homotopygroupsampledivisors.pdf), makes $\pi_1(X\setminus B_{\mathrm{tot}})$ abelian. Thus the actual function-field extension is abelian Galois, as in [the branch-monodromy note](branch-monodromy-genus-bound.md). Its branch divisor is nonempty by purity and simple connectedness. Every branch component has $U_B=0$ and satisfies the canonical half-branch condition. Equation (3) follows.

The evaluation-degree bound $\deg p\leq2^{2g-2}$ from the quasi-finite case is not asserted here. Exceptional valuations can destroy the divisibility identity $a_ie=n_ir_i$ on the complete fibre which supplied that bound. Also, after quasi-finiteness is removed, an evaluation of degree one can occur, so the assumption $\deg p>1$ is essential to this corollary.

More generally, suppose $B_{\mathrm{tot}}$ is simple normal crossing outside a finite set $P$. The surface-section argument in the branch-monodromy note still makes the extension abelian Galois; it concerns the finite normalization and is unaffected by the exceptional locus of $p$. For every prime branch component, the noncanonical centres of its half-branch pair are then contained in $P$.

If $g\leq G$ and $d>1728(G-1)^3$, (13) forces a prime $E$ horizontal over $T$ with

\[
 p(E)=x\in P.
\tag{16}
\]

Every general complete fibre meets this $E$, so every general image curve passes through the same fixed point $x$. Hence, in this branch class, the former quasi-finiteness obstruction reduces to a common point of the covering curves lying in the finite bad branch set and reached through a valuation satisfying (12). If the general family avoids $P$, or no such exceptional divisor is horizontal, the genus-to-volume bound holds.

## A global fibration after point blowup

One class of the common-point alternative admits a separate absolute bound. Suppose now that $p:Y\to X$ is the blowup of finitely many distinct points, with exceptional divisors $E_1,\ldots,E_s\simeq\mathbf P^2$, and that $q:Y\to T$ is a surjective morphism with connected fibres onto a normal projective surface. Thus $q$ is defined on the entire projective blowup, not only on the open family in (1). Let its general fibre be smooth of genus $g$. Then

\[
 \boxed{g\geq2,\qquad d\leq(g-1)^3.}
\tag{17}
\]

In particular, $g=2$ forces $d=1$.

Write $r_i=E_i\cdot F\geq0$. From $K_Y=2\sum_iE_i$ and adjunction,

\[
 \sum_i r_i=g-1.
\tag{18}
\]

At least one $E_i$ dominates $T$. To see this, take any ample Cartier divisor on $T$ and write its nef pullback as $a p^*L-\sum b_iE_i$ numerically, where $a>0$ and $b_i\geq0$ are integers. A morphism from $\mathbf P^2$ to a curve is constant: a nonzero pullback of an ample divisor would have positive square, whereas a pullback from a curve has square zero. Thus if no $E_i$ dominates $T$, all $b_i$ are zero. The cube of the pullback would then be $a^3d>0$, contrary to $\dim T=2$. For a dominating $E_i$, the morphism $f=q|_{E_i}:\mathbf P^2\to T$ is finite, because its ample pullback is a positive multiple of $\mathcal O_{\mathbf P^2}(1)$ and has positive intersection with every curve. Its degree is $r=r_i\geq1$.

A norm supplies a controlled Cartier polarization directly. Since $T$ is normal, the finite map $f$ admits a norm of degree $r$, without a flatness assumption. The norm on line bundles sends ample line bundles to ample line bundles and satisfies $\operatorname{Norm}_f(f^*N)=N^{\otimes r}$; these are [Stacks, Lemmas 31.18.7, 31.18.2 and 31.18.4](https://stacks.math.columbia.edu/tag/0BCX). Put $A=\operatorname{Norm}_f\mathcal O_{\mathbf P^2}(1)$. To determine its pullback, choose any ample line bundle $N$ on $T$ and write $f^*N=\mathcal O(b)$, $b>0$. Then $A^{\otimes b}=N^{\otimes r}$. If $f^*A=\mathcal O(k)$, pulling this identity back gives $kb=br$, hence $k=r$. Therefore

\[
 A\text{ is ample Cartier},\qquad
 f^*A\simeq\mathcal O_{\mathbf P^2}(r),\qquad A^2=r.
\tag{19}
\]

Write

\[
 q^*A\equiv a p^*L-\sum_i b_iE_i,
 \qquad a\in\mathbf Z_{>0},\quad b_i\in\mathbf Z_{\geq0}.
\]

The equality $(q^*A)^2\equiv A^2F$ and restriction to $E_i$ give

\[
 b_i^2=r_i r.
\tag{20}
\]

Finally, the standard point-blowup intersection products give

\[
 0=(q^*A)^3=a^3d-\sum_i b_i^3.
\]

Using (18), (20), $a\geq1$ and $r\leq g-1$,

\[
 d\leq\sum_i b_i^3
 =r^{3/2}\sum_i r_i^{3/2}
 \leq r^{3/2}\Bigl(\sum_i r_i\Bigr)^{3/2}
 \leq(g-1)^3.
\tag{21}
\]

This proves (17) for the stated distinct-point class. [The iterated-blowup extension](iterated-blowup-covering-genus-bound.md) proves the same bound for arbitrary ordinary point blowups, including infinitely near centres and vertical point modifications. It also bounds disjoint smooth curve centres followed by point blowups over $\mathbf P^2$, or over a normal base when a horizontal point exceptional divisor remains; one smooth curve centre followed by points is bounded over any normal projective base. All these results require $q$ on the entire projective blowup. Multiple curve centres without a retained horizontal point over an arbitrary normal base, general later curve centres, and extension from an open family remain unresolved.

## A cusp leaves the unramified term

The half-branch condition controls exceptional evaluation; it does not force $U_B=0$. This is already visible in a local threefold map. In source coordinates $(u,v,w)$ and target coordinates $(u,v,z)$, put

\[
 p(u,v,w)=(u,v,w^3+uw).
\]

The Jacobian divisor, reduced branch divisor and unramified sheet are

\[
 R=(u+3w^2=0),\qquad
 B=(4u^3+27z^2=0),\qquad
 U=(4u+3w^2=0).
\]

The polynomial identity

\[
 4u^3+27(w^3+uw)^2
 =(u+3w^2)^2(4u+3w^2)
\]

gives $p^*B=2R+U$. The restriction of $U$ to $R$ is $2\Gamma$, where $\Gamma=(u=w=0)$. The map $R\to B$ is the cusp normalization, and $2\Gamma$ is its conductor divisor. Thus the unramified sheet meets the ramification surface precisely over the cusp curve, with the conductor multiplicity.

Nevertheless, $(X,\tfrac12B)$ is canonical in this local model. Resolve the transverse plane cusp by three point blowups. The three exceptional divisors have pairs

\[
 (\text{canonical discrepancy},\ \text{branch multiplicity})
 =(1,2),\ (2,3),\ (4,6).
\]

Their discrepancies for the half-branch pair are $0,\tfrac12,1$. On the final resolution the log-pullback boundary has coefficients $\tfrac12,0,-\tfrac12,-1$, with simple normal crossings; further exceptional discrepancies are nonnegative. Taking the product with the $v$-line gives the threefold assertion. The first exceptional divisor also shows that the canonical threshold is exactly $\tfrac12$.

This local calculation gives a concrete geometric residual beyond the permutation-group condition: an ordinary cusp permits an unramified sheet whose contact with the ramification surface is the normalization conductor, even when the exceptional discrepancy error vanishes. It asserts no global Calabi–Yau realization and supplies no uniform bound on $U_B\cdot F$.
