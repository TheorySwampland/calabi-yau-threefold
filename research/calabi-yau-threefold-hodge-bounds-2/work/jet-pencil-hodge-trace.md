# Jet-pencil Hodge trace with a sublinear base correction

Date: 2026-10-28. Status: new actual pencil refinement and exact mixed-Hodge comparison, beyond commit 7e68658; pending separate mathematical review. The construction controls both the normalized original base curve and its full first Betti number. It does not bound every later resolution centre, the trace-surviving variation conductor, or the source Hodge sum absolutely.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold whose smooth flop class has no nontrivial fibration. Let $H$ be its actual integral nef-big minimum positive integral movable-volume selector, and put $V=H^3\ge160000$. No freeness of $|H|$ is assumed.

Keep the point tuple and integers supplied by [selector-volume-deficit.md](selector-volume-deficit.md#published-multipoint-positivity-in-the-required-range):

$$
m=\lfloor V^{1/4}\rfloor,\qquad
D_m=m(m+1)(m+2),\qquad
N=\left\lfloor\frac{V-12}{D_m}\right\rfloor,
\tag{1}
$$

and set $\ell=m-5$. The new pencil imposes order $\ell$ rather than $m$.

**Theorem.** There are two actual sections

$$
s,t\in H^0(X,H\otimes I_Q^\ell)
$$

whose pencil has connected geometric generic fibre and movable trace exactly $H$, with the following properties.

* At each selected point, the base curve $C=(s=t=0)$ has an ordinary complete-intersection singularity of type $(\ell,\ell)$: it has $\ell^2$ smooth branches with distinct tangent directions.
* Old nonreduced base components are permitted. For $D=C_{\rm red}$ and its normalized irreducible components $\widetilde D_j$,

$$
\boxed{
\sum_jg(\widetilde D_j)<25V^{3/4},
\qquad
b_1(D)<50V^{3/4}.}
\tag{2}
$$

* The smooth projective geometric generic surface $S_{\rm gen}$ of the pencil satisfies

$$
\boxed{0<\operatorname{vol}(K_{S_{\rm gen}})<28V^{3/4}.}
\tag{3}
$$

Let $\mathcal G=\operatorname{Bl}_C X$ be the scheme-theoretic pencil graph, which may be singular or nonnormal. Its ordinary cohomology fits into exact sequences of mixed Hodge structures

$$
\boxed{
0\longrightarrow H^k(X,\mathbf Q)
\longrightarrow H^k(\mathcal G,\mathbf Q)
\longrightarrow H^{k-2}(D,\mathbf Q)(-1)
\longrightarrow0.}
\tag{4}
$$

In particular,

$$
\boxed{
\begin{aligned}
b_3(\mathcal G)-b_3(X)&=b_1(D)<50V^{3/4},\\
h^{2,1}\!\operatorname{Gr}^W_3H^3(\mathcal G)
&=h^{2,1}(X)+\sum_jg(\widetilde D_j),\\
H^2(\mathcal G)&\simeq H^2(X)\oplus\mathbf Q(-1).
\end{aligned}}
\tag{5}
$$

The map to $H^3(X)$ obtained by pulling to a smooth resolution and then pushing to $X$ splits the source summand. Thus the bounded correction in (5) is removed by source trace.

This is a bound on the actual reduced original base, and on the ordinary cohomology of the singular pencil graph. It is not a bound for every finite cover of a base component or for arbitrary extra Jacobians introduced on a later resolution.

## Input

The full [entry](../ENTRY.md) and [input authority](../input/README.md) were reread. The inherited minimum-selector and positivity results retain their recorded evidence status.

The existing construction provides the very general points $Q=\{q_1,\ldots,q_N\}$ such that, on the point blowup $a:X_Q\to X$,

$$
P=a^*H-(m-2)\sum_iE_i
\quad\text{is nef}.
\tag{6}
$$

Its proof uses the inherited covering-curve degree theorem and the published multipoint positivity theorem, as recorded in [selector-volume-deficit.md](selector-volume-deficit.md). Those inputs are not re-proved here.

The new step uses Kawamata–Viehweg vanishing to produce actual leading jets after lowering their order by five. The cohomological comparison uses the abstract blowup sequence and mixed-Hodge weights, as in [Deligne, Théorie de Hodge III, Proposition 8.3.9 and §8.3.10](https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf). It does not apply the smooth-centre blowup formula to a singular or nonreduced centre.

## Actual ordinary leading jets

The nef divisor in (6) is big. Indeed,

$$
P^3=V-N(m-2)^3>0,
$$

because $N<V/D_m$ and $D_m>(m-2)^3$.

The canonical divisor of the point blowup is $K_{X_Q}=2\sum E_i$. Since $\ell=m-5$,

$$
\left(a^*H-(\ell+1)\sum E_i\right)-K_{X_Q}
=a^*H-(m-2)\sum E_i=P.
\tag{7}
$$

Kawamata–Viehweg vanishing gives

$$
H^1\!\left(X_Q,a^*H-(\ell+1)\sum E_i\right)=0.
$$

The standard pushforward formula for a blowup of distinct smooth points identifies this with

$$
\boxed{H^1(X,H\otimes I_Q^{\ell+1})=0.}
\tag{8}
$$

The exact sequence between successive powers of the point ideals now makes the actual leading-jet map surjective:

$$
\boxed{
H^0(X,H\otimes I_Q^\ell)
\twoheadrightarrow
\bigoplus_i H|_{q_i}\otimes
\mathfrak m_{q_i}^{\ell}/\mathfrak m_{q_i}^{\ell+1}.}
\tag{9}
$$

In fact (8) also gives surjectivity of the full jet-evaluation map through degree $\ell$. Neither statement asserts global generation of $H\otimes I_Q^\ell$ away from the selected points.

At each point choose two homogeneous degree-$\ell$ forms on the tangent space whose plane curves are smooth and meet transversely. Surjectivity in (9) realizes all these choices simultaneously by $s,t$. Their tangent-cone intersection consists of $\ell^2$ distinct points in the exceptional plane. One point blowup therefore resolves the local base curve into $\ell^2$ smooth branches with distinct tangents. In particular the base curve is reduced near every $q_i$.

The section-atomic property of the actual minimum excludes a common prime divisor of $s,t$. Thus $C$ is a codimension-two lci curve, and the pencil trace is $H$. If its Stein base map had degree $d>1$, then $H\sim dH_0$ for a big integral movable trace $H_0$, contradicting $V=d^3\operatorname{vol}(H_0)$ and minimality. Hence its geometric generic fibre is connected and integral. Since the trace is big and the source has no fibred smooth flop model, its resolved generic surface is of general type, by the inherited generic-fibre criterion.

## The local normalization contribution

At a selected point let $b_i$ be the number of analytic branches and $\delta_i$ the normalization-length invariant. The produced initial forms are a regular sequence of degrees $(\ell,\ell)$, and

$$
b_i=\ell^2.
$$

Their associated graded local ring has Hilbert series

$$
\frac{(1-t^\ell)^2}{(1-t)^3}
=\frac{(1+t+\cdots+t^{\ell-1})^2}{1-t}.
\tag{10}
$$

Put $b(t)=(1+t+\cdots+t^{\ell-1})^2$. Since the one-point blowup resolves the germ, a generic parameter $z$ identifies the stabilized blowup algebra with the normalization. For large $n$, $\mathfrak m^n=z^n\overline{\mathcal O}_C$, so

$$
\operatorname{length}(\mathcal O_C/\mathfrak m^n)
=\ell^2n-\delta_i.
$$

Comparison with (10) gives

$$
\delta_i=b'(1)=\ell^2(\ell-1).
$$

The contribution that remains valid when partial normalization disconnects the curve is therefore

$$
\boxed{
\delta_i-b_i+1=\ell^2(\ell-2)+1=:\kappa_\ell.}
\tag{11}
$$

Using $\delta_i$ alone would overcount the improvement: separating $b_i$ local branches can create as many as $b_i-1$ additional connected components.

## The global base budget, including nilpotents

The Koszul sequence of $s,t$ and nef-big vanishing on the strict Calabi–Yau source give

$$
H^0(C,\mathcal O_C)=\mathbf C.
$$

Riemann–Roch, or adjunction for this complete intersection, gives

$$
\chi(\mathcal O_C)=-V,\qquad p_a(C)=V+1.
\tag{12}
$$

Let $\mathcal N=\ker(\mathcal O_C\to\mathcal O_D)$ be the nilpotent ideal. The reduced curve $D$ is connected. Both spaces of global functions are $\mathbf C$, so $H^0(\mathcal N)=0$. Since $\mathcal N$ is supported on a curve, $H^2(\mathcal N)=0$. Hence

$$
0\longrightarrow H^1(\mathcal N)
\longrightarrow H^1(\mathcal O_C)
\longrightarrow H^1(\mathcal O_D)
\longrightarrow0,
$$

and

$$
\boxed{p_a(D)=V+1-h^1(\mathcal N)\le V+1.}
\tag{13}
$$

Thus old nonreduced structure does not introduce an uncontrolled positive arithmetic-genus correction.

Let $k$ be the number of irreducible components of $D$, and write

$$
G=\sum_jg(\widetilde D_j),\qquad
\beta=\sum_{x\in\operatorname{Sing}D}(b_x-1)-k+1,
$$

$$
L=\sum_{x\in\operatorname{Sing}D}(\delta_x-b_x+1).
$$

Connectedness gives $\beta\ge0$, and each local summand defining $L$ is nonnegative. Normalization and the topological gluing graph give

$$
p_a(D)=G+\beta+L,
\qquad
b_1(D)=2G+\beta.
\tag{14}
$$

The chosen points contribute $N\kappa_\ell$ to $L$, because $D=C$ locally there. Combining (13)–(14) yields the simultaneous budget

$$
\boxed{
h^1(\mathcal N)+G+\beta
\le R:=V+1-N\kappa_\ell.}
\tag{15}
$$

In particular $G\le R$ and $b_1(D)\le2R$. Equivalently, partial normalization at the selected points lowers the available genus by at least $\sum_i(\delta_i-b_i+1)$; later normalization can only improve the bound.

This controls all reduced original base components at once, regardless of their number or of nonreduced components elsewhere. It does not control the genus of a new finite cover of such a component arising during a subsequent operation.

## Explicit sublinear bound

Since $\ell=m-5$,

$$
\kappa_\ell=m^3-17m^2+95m-174,
\qquad
D_m-\kappa_\ell\le20m^2.
$$

Using $N\ge(V-12)/D_m-1$, $\kappa_\ell<D_m$, and $V<(m+1)^4$ gives

$$
\begin{aligned}
R
&\le \frac{D_m-\kappa_\ell}{D_m}V+\kappa_\ell+13\\
&\le \frac{20V}{m}+\kappa_\ell+13\\
&<21m^3+63m^2+215m-81+\frac{20}{m}\\
&<25m^3
\qquad(m\ge20).
\end{aligned}
\tag{16}
$$

This proves (2), as well as $h^1(\mathcal N)<25V^{3/4}$.

For the generic surface, the divisor

$$
P_{\ell-2}=a^*H-(\ell-2)\sum E_i
$$

is nef by convexity between $a^*H$ and (6). Every generic member has multiplicity exactly $\ell$ at the selected points. The normalization-conductor comparison from [selector-volume-deficit.md](selector-volume-deficit.md#canonical-volume-comparison-through-normalization) therefore gives

$$
0<\operatorname{vol}(K_{S_{\rm gen}})
\le V-N\ell(\ell-2)^2.
\tag{17}
$$

This comparison allows all remaining surface singularities and old base curves. With

$$
\lambda_\ell=\ell(\ell-2)^2
=m^3-19m^2+119m-245,
\qquad D_m-\lambda_\ell\le22m^2,
$$

the same calculation gives

$$
\begin{aligned}
V-N\lambda_\ell
&<23m^3+69m^2+251m-145+\frac{22}{m}\\
&<28m^3
\qquad(m\ge20).
\end{aligned}
\tag{18}
$$

This proves (3). The constants are deliberately coarse; no absolute bound follows from their being sublinear in $V$.

## Ordinary cohomology of the actual pencil graph

Because $C$ is a regular codimension-two immersion,

$$
N_{C/X}\simeq H|_C\oplus H|_C,
$$

so the exceptional scheme of $\pi:\mathcal G=\operatorname{Bl}_C X\to X$ is

$$
E_C=\mathbf P(N_{C/X})\simeq C\times\mathbf P^1.
\tag{19}
$$

This statement holds for the nonreduced lci scheme $C$. Rational cohomology depends only on its reduction.

The abstract blowup long exact sequence is a sequence of mixed Hodge structures:

$$
\cdots\to H^k(X)
\to H^k(\mathcal G)\oplus H^k(D)
\to H^k(E_{C,\rm red})
\to H^{k+1}(X)\to\cdots.
\tag{20}
$$

It follows either from the isomorphic relative pairs away from the centre or from cohomological descent. The projective-bundle splitting is

$$
H^k(E_{C,\rm red})
=H^k(D)\oplus H^{k-2}(D)(-1).
$$

Cancel the first summand in (20). The remaining connecting map

$$
H^{k-2}(D)(-1)\longrightarrow H^{k+1}(X)
$$

vanishes: its source has weights at most $k$, whereas the target is pure of weight $k+1$. The preceding connecting map vanishes for the same reason. This proves (4).

For degree three, the weight-one part of $H^1(D)$ is the sum of the $H^1(\widetilde D_j)$, and its weight-zero part has dimension $\beta$. Taking weights in (4) gives

$$
\operatorname{Gr}^W_3H^3(\mathcal G)
\simeq H^3(X)\oplus
\bigoplus_jH^1(\widetilde D_j)(-1)
\tag{21}
$$

as polarizable pure Hodge structures, and

$$
\dim\operatorname{Gr}^W_2H^3(\mathcal G)=\beta.
$$

This proves (5).

For a concrete source projector, take a smooth projective resolution $r:W\to\mathcal G$, and put $a=\pi r$. Then

$$
a_*r^*:H^3(\mathcal G)\longrightarrow H^3(X)
\tag{22}
$$

is a mixed-Hodge morphism and is a left inverse to $\pi^*$. The identity $a_*a^*=\operatorname{id}$ is valid because $a$ is a proper birational morphism between smooth projective threefolds. The map is unchanged after passing to a higher common resolution. Its kernel is therefore isomorphic to the quotient in (4), namely $H^1(D)(-1)$.

A later smooth resolution can contain additional curve Jacobians not present in ordinary $H^3(\mathcal G)$. Their total dimension is not bounded by (2). Equations (4)–(5) avoid those extra resolution terms rather than incorrectly treating them as source cohomology. No equality of ordinary and intersection cohomology of the singular graph is asserted.

## The surviving conductor in a genuinely Lefschetz pencil

The following comparison is conditional on its stated smoothness and Lefschetz hypotheses; it is not silently applied to the original high-jet pencil.

Let $Z$ be a smooth projective threefold, $A$ an ample divisor defining a Lefschetz pencil with smooth base curve $C_0$, and $S$ its smooth general surface. Suppose $q(S)=0$. Let $\widetilde Z=\operatorname{Bl}_{C_0}Z$ and let $\delta$ be the number of nodal singular fibres. Then

$$
H^3(\widetilde Z)=H^3(Z)\oplus H^1(C_0)(-1).
$$

The invariant part of $H^2(S)$ is the image of $H^2(Z)$, and the variable local system has rank

$$
r_{\rm var}=b_2(S)-b_2(Z).
$$

Each Picard–Lefschetz reflection has conductor one, while that variable system has no global invariants. Euler–Poincaré therefore gives the exact identity

$$
\boxed{b_3(Z)+2g(C_0)=\delta-2r_{\rm var}.}
\tag{23}
$$

Equivalently, the Euler characteristic of the pencil and adjunction give

$$
\boxed{
\delta
=4A^3+3K_ZA^2+2c_2(Z)A-e(Z).}
\tag{24}
$$

For a point blowup $Z=X_Q$, $b_3(Z)=b_3(X)$ and $e(Z)=e(X)+2N$. Thus (23) cancels the base-curve correction exactly, but (24) still retains the unknown source Euler characteristic through $-e(X)$.

This explains why small generic-surface data and a small original base-curve correction do not alone bound source $H^3$: the remaining topology can appear in the number of vanishing cycles. A generated smooth high-jet variant may be substituted into these identities only when its actual pencil satisfies the Lefschetz hypotheses. The ungenerated pencil of the main theorem can have additional singular-fibre and normalization contributions.

## Remaining feedback problem

The new construction produces, within the same minimum selector $H$, ordinary selected jets and simultaneous sublinear control of generic canonical volume, normalized reduced base genus, the reduced base's first Betti number, and its nilpotent $H^1$ correction. Equation (4) identifies exactly how the original base enters ordinary graph cohomology.

It leaves $H^3(X)$ itself unchanged. The trace-surviving variation or singular-fibre contribution, and the comparison with intersection cohomology of the relative canonical image, still need a separate bound or a genuine selector-changing operation. The sublinear powers in (2)–(3) are not an absolute Hodge bound, and (23) shows the surviving conductor that such a claim would have to control.
