# A controlled-rank transition for the null base

Date: 2026-10-23. Status: new global construction, pending separate independent mathematical review. Allowing flops before the transition resolves the projective-face and Hodge-cost gap in [reduced-null-base-transition-reduction.md](reduced-null-base-transition-reduction.md). The construction also allows a thick complete base. It removes nonnodal base fibres, rather than claiming that their ramified point bases disappear. The later reflexive-floor transport theorem also preserves the actual carried minimum when the source is nonfibred and that minimum exceeds forty-eight.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let

$$
f:X\longrightarrow Y,\qquad L=f^*H
\tag{1}
$$

be a projective small contraction with $H$ ample Cartier on $Y$. Suppose the complete base scheme $B=\operatorname{Bs}|H|$ is finite; it need not be reduced or a complete intersection. Assume the complete first map is birational and retain the high-Chern selector bound

$$
\beta=L^3-d\le5-j\le5,
\tag{2}
$$

where $d$ is its image degree and $j\ge0$.

Let $P\subset\operatorname{Supp}B$ be the set of singular base points which are not ordinary double points. If $P=\varnothing$, every base curve of $|L|$ already lies over a base node and is an ordinary $(-1,-1)$ curve. Otherwise there is a finite sequence of smooth projective flops over $Y$, followed by one actual projective small transition,

$$
X\dashrightarrow X^+\xrightarrow{g}Z\rightsquigarrow X',
\tag{3}
$$

with the following properties. The smooth strict projective Calabi–Yau endpoint carries an integral nef-big line bundle $L'$ satisfying

$$
\boxed{
(L')^3=L^3,\qquad c_2(X')L'=c_2(X)L,
\qquad h^0(X',L')=h^0(X,L).
}
\tag{4}
$$

Every base curve of $|L'|$ is an ordinary $(-1,-1)$ curve, and these curves are pairwise disjoint. More precisely,

$$
\boxed{
\#\{\text{base curves of }|L'|\}
\le\left\lfloor\frac{\beta}{2}\right\rfloor
\le\left\lfloor\frac{5-j}{2}\right\rfloor\le2.
}
\tag{5}
$$

Writing $S(W)=h^{1,1}(W)+h^{2,1}(W)$, the same construction has uniformly bounded Hodge cost:

$$
\boxed{
S(X)\le S(X')+|P|
\le S(X')+\left\lfloor\frac{5-j}{2}\right\rfloor
\le S(X')+2.
}
\tag{6}
$$

The upper cost can be replaced by the number of points in $P$ whose germ is the suspension of an ordinary plane triple point. If none has that type, $S(X')\ge S(X)$.

The exceptional locus of $g$ need not be supported over $B$. Its additional fibres do not spoil (6), because its **total numerical rank** is controlled by the selected base fibres. This is the difference from contracting the unrestricted maximal smoothable part of $f$.

## A rational face after directed flops

The needed geometric construction works for any finite set $P$ of nonnodal points of a projective small contraction (1), independently of a base locus. Put

$$
V=N_1(X/Y)_{\mathbf Q},\qquad
S_P=\operatorname{span}_{\mathbf Q}
\{[C]:C\text{ is an irreducible component of }f^{-1}(p),\ p\in P\}.
\tag{7}
$$

Write $n_p$ for the number of components over $p$. Then

$$
\dim S_P\le\sum_{p\in P}n_p.
\tag{8}
$$

All smooth small models over the fixed $Y$ have canonically identified divisor spaces by strict transform; use the dual identification for their relative curve spaces. The classes of irreducible exceptional curves on all these models form a finite set $\mathscr R\subset V$.

Here the finiteness is over the **fixed isolated cDV target**, not over the global movable cone of $X$. Locally it is the finite restricted-root chamber arrangement in [Nabijou–Wemyss, *GV and GW invariants via the enhanced movable cone*, §1.1 and §2.3, Remark 2.4](https://www.cambridge.org/core/journals/moduli/article/gv-and-gw-invariants-via-the-enhanced-movable-cone/7C7C3D1B22D45E68286F77F1600E02D9). Its chambers are the relative ample cones of the small models. There are finitely many singular points of $Y$, so the union of the local lists is finite. Global projectivity restricts the possible combinations; it cannot create extra local curve classes.

Choose a rational functional

$$
\ell\in S_P^\perp\subset V^*
$$

such that

$$
\boxed{\ell(\gamma)=0\quad\Longleftrightarrow\quad\gamma\in S_P
\qquad(\gamma\in\mathscr R).}
\tag{9}
$$

This is possible because each $\gamma\notin S_P$ cuts out a proper rational hyperplane in $S_P^\perp$, and there are only finitely many such hyperplanes. If $S_P=V$, take $\ell=0$; the same assertion holds. Represent $\ell$ by a rational Cartier divisor $D$ on $X$ and clear denominators.

Run a strictly $D$-negative relative flop program over $Y$. Such a program reaches a $Y$-nef transform $D^+$ on a smooth projective model $X^+$. To place this in the accepted movable framework, take $k\gg0$ so that $M=D+kL$ is big and has no fixed divisor: $f_*\mathcal O_X(D)$ is coherent, its large ample twists are generated, and the pullback evaluation is surjective away from the one-dimensional exceptional locus. Relative negativity for $M$ is the same as for $D$. The relative effective-boundary program therefore gives the required negative flops. The integral Chern descent of [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md#integral-descent-and-the-finite-certificate), applied to the fixed movable $M$, ensures termination; its argument applies to any sequence of strictly negative primitive flops, including one restricted over $Y$. Smoothness is preserved as in the accepted smooth-flop realization.

No step meets a selected fibre over $P$. Every curve in such a fibre has $D$-degree zero, whereas every flopped curve has strictly negative degree. Inductively those neighbourhoods, their complete exceptional configurations, and their classes in (7) remain unchanged.

Relative base-point-freeness for $D^+$ gives a projective factorization

$$
X^+\xrightarrow{g}Z\xrightarrow{q}Y.
\tag{10}
$$

Relative bigness here is automatic for a divisor over the birational base $Y$. The curves contracted by $g$ are precisely the curves on $X^+$ with $\ell$-degree zero. By (9), their classes all lie in $S_P$. Conversely, every component over every point in $P$ is contracted and these classes span $S_P$. Therefore

$$
\boxed{N_1(X^+/Z)_{\mathbf Q}=S_P,
\qquad \rho(X^+/Z)=\dim S_P.}
\tag{11}
$$

Moreover $q$ is an isomorphism near each $p\in P$: its fibre there is a point, so the proper birational map to the normal $Y$ is locally an isomorphism. Thus $Z$ retains exactly the original cDV germs at these selected points. The construction does not require the original cone generated by their curves to have been a face before the flops.

## Why this particular contraction smooths

The target $Z$ has isolated terminal Gorenstein cDV singularities, and $g$ is a smooth projective small resolution. Let $V_1\subset N_1(X^+/Z)_{\mathbf Q}$ be the span of all components over its nonnodal points. The selected fibres are nonnodal and span $S_P$, while (11) is the full relative curve space. Hence

$$
V_1=N_1(X^+/Z)_{\mathbf Q}.
\tag{12}
$$

Every exceptional node curve is therefore zero in the quotient by $V_1$. The mixed-node full-support smoothing condition is automatic: take any nonzero coefficient on each projected node class. This is exactly the global criterion used in [nodal-coloop-flop-obstruction.md](nodal-coloop-flop-obstruction.md#projective-extraction-of-the-smoothable-part), with no remaining nodal coloop. It supplies an actual smoothing; the first-order strengthening in [reduced-null-base-transition-reduction.md](reduced-null-base-transition-reduction.md#global-nonvanishing) can make the total space smooth at every singular point.

Since $H^2(Z,\mathcal O_Z)=0$, an ample bundle extends and keeps the smoothing projective. Its nearby fibres are smooth strict Calabi–Yau threefolds. This proves existence of the transition in (3), with

$$
r:=\rho(X^+)-\rho(X')=\dim S_P.
\tag{13}
$$

## The polarization and the thick base

The line bundle $L^+=f^{+*}H$ is unchanged by the flops over $Y$, and descends to $L_Z=q^*H$. Extend $L_Z$ to the smoothing. A generated positive multiple stays generated by nef-big vanishing and properness, so its smooth-fibre restriction $L'$ is nef and big. The same vanishing identifies the complete section spaces. Rationality and Riemann–Roch give the identities (4), exactly as in the preceding transition note.

At every selected point $p\in P$, $q$ is an isomorphism. Thus the central complete base on $Z$ near $p$ is a finite scheme, even when its ideal is thick. Upper semicontinuity of fibre dimension makes the nearby base there finite as well. It may persist or split by ramification; no reducedness argument is being applied. In particular, it produces no base curve on $X'$.

Over a base node of $Y$, the only exceptional curve of $f^+$ is ordinary. If $g$ contracts it, the same finite-base argument applies at its image on $Z$. If it is retained, its resolved-node neighbourhood is smooth and locally rigid in the smoothing, and the curve persists uniquely with normal bundle $\mathcal O(-1)^{\oplus2}$. The complete base in that neighbourhood is the inverse image of a finite moving base on the corresponding local node contraction; its only possible curve component is this retained ordinary curve. This is the ordinary-curve persistence used in the preceding note, and does not require the base ideal to be reduced.

Over any point of $Y\setminus\operatorname{Supp}B$, some section is nonzero, so its pullback generates $L_Z$ near the entire compact fibre. This remains so after a small deformation. At smooth isolated base points the nearby base remains finite. These observations exhaust the central base and prove that all base curves of $|L'|$ are among retained ordinary curves over the original base nodes.

Finally, the exact finite-base identity is

$$
\beta=\sum_{y\in\operatorname{Supp}B}e(I_{B,y}).
\tag{14}
$$

For each singular base point, $I_{B,y}\subset\mathfrak m_y$ and multiplicity monotonicity give

$$
e(I_{B,y})\ge e(\mathfrak m_y)=2,
$$

because a cDV hypersurface has multiplicity two. Therefore the total number of singular points supporting $B$, and in particular the number of retained base nodes, is at most $\lfloor\beta/2\rfloor$. This proves (5), as well as $|P|\le\lfloor\beta/2\rfloor$, for arbitrary thick $B$.

## Exact Hodge accounting

Let $A=\operatorname{Sing}Z\setminus P$ denote all auxiliary singular points contracted during (10). For $p\in P$, the numbers $n_p,\mu_p$ are unchanged from the original selected germs. Let

$$
N_P=\sum_{p\in P}n_p.
$$

The actual-transition formula, flop invariance, and (13) give

$$
\boxed{
\begin{aligned}
S(X)-S(X')
&=2\dim S_P-\frac12\sum_{p\in P\cup A}(n_p+\mu_p)\\
&=\sum_{p\in P}\frac{3n_p-\mu_p}{2}
-2(N_P-\dim S_P)
-\frac12\sum_{p\in A}(n_p+\mu_p).
\end{aligned}}
\tag{15}
$$

Both subtracted terms are nonnegative. The [universal cDV root–Milnor theorem](cdv-root-milnor-bound.md) gives $\mu_p\ge n_p^2$. Consequently each selected summand is at most one. Since the selected points are nonnodal, the only positive case is an ordinary-plane-triple suspension, with $(n_p,\mu_p)=(2,4)$. This proves (6) and its sharper version.

Auxiliary fibres of arbitrary number and complexity only subtract in (15). Even auxiliary nodes cannot recreate the unbounded nodal-circuit loss: their numerical rank was already confined to $S_P$ before the transition. No rank bound for the original selected fibres, and no bound on their Milnor numbers, is needed.

## Small ample model at the endpoint

The endpoint can still be taken with a globally small Cartier ample model. Here is the relative argument, keeping exceptional-locus dimension separate from fibre dimension of the whole threefold family.

Let $p:\mathcal Z\to\Delta$ be the smoothing of $Z$, and let $\mathcal L$ extend $L_Z$. The preceding generation argument makes $\mathcal L$ relatively semiample. Nef-big vanishing on every fibre gives locally free, base-changing graded pieces

$$
\mathcal R_m=p_*\mathcal L^m\qquad(m\ge0).
$$

Relative semiampleness makes $\mathcal R=\bigoplus_m\mathcal R_m$ a finitely generated graded algebra. Form

$$
\mathcal Y=\operatorname{Proj}_{\Delta}\mathcal R,
\qquad Q:\mathcal Z\longrightarrow\mathcal Y.
\tag{16}
$$

Formation of Proj and its standard affine charts commutes with base change, so $Q_0=q:Z\to Y$, and $Q_t$ is the full-ring ample-model morphism of $L'_t$. In particular, every $Q_t$ is birational with normal target. The grading is flat over the disc; its localized degree-zero pieces show that $\mathcal Y$ is flat over the disc as well.

The coherent sheaf $\mathcal F=\widetilde{\mathcal R(1)}=Q_*\mathcal L$ is flat over the disc: on a standard Proj chart it is a localized graded piece of the flat module $\mathcal R(1)$. Its central restriction is $H$. It is therefore invertible near the central fibre. Explicitly, at a central local ring lift a generator of $\mathcal F/t\mathcal F$. Nakayama gives a surjection from the local ring onto $\mathcal F$; flatness over the disc makes its kernel reduce to zero modulo $t$, so Nakayama again makes that kernel zero. Properness allows one common shrinking of the disc. The evaluation map $Q^*\mathcal F\to\mathcal L$ is an isomorphism centrally and hence, between invertible sheaves, remains an isomorphism after another shrinking. A positive power of $\mathcal F$ is relatively ample by the Proj construction, so $\mathcal F$ itself is relatively ample. This proves Cartier descent of $L'_t$, rather than merely descent of a multiple.

Let $E\subset\mathcal Z$ be the locus where $Q$ is not quasi-finite. It is closed, since the quasi-finite locus is open, and it is proper over $\Delta$. Its central fibre is the exceptional curve locus of the small morphism $q$, of dimension at most one. Upper semicontinuity applied to the **proper family $E\to\Delta$** gives $\dim E_t\le1$ for small $t$. Thus $Q_t$ cannot have an exceptional divisor. Since $Q_t$ is proper birational with normal target, every failure to be an isomorphism is contained in this non-quasi-finite locus. These standard morphism facts are recorded in [Stacks Project, Section 29.21](https://stacks.math.columbia.edu/tag/01TC) and [Lemma 33.17.3](https://stacks.math.columbia.edu/tag/0BFP).

Consequently

$$
\boxed{Q_t:X'_t\longrightarrow Y'_t\text{ is small},\qquad
L'_t=Q_t^*H'_t,\quad H'_t\text{ ample Cartier}.}
\tag{17}
$$

The target is terminal Gorenstein: the trivial canonical form descends through the small morphism, and discrepancies are computed over the smooth crepant source. Its complete base is finite, because the only base curves upstairs are contracted ordinary curves. Any singular point in this base is a node: its whole exceptional fibre is contained in the base upstairs, whose curve components are pairwise disjoint ordinary curves, and the fibre is connected. Thus no nonnodal base fibre reappears on this nearby ample model.

## Preservation of a high-volume minimum

Assume additionally that $X$ has no fibred smooth birational model and that the original polarization attains the actual positive integral movable-volume minimum,

$$
V=L^3=\mu_{\mathrm{mov}}(X)>48.
\tag{18}
$$

Then the carried endpoint polarization is again an actual minimum:

$$
\boxed{(L')^3=\mu_{\mathrm{mov}}(X')=V.}
\tag{19}
$$

Indeed, the [reflexive-floor transport theorem](reflexive-floor-polarization-transport.md#result) applies to the actual canonical projective smoothing in (3). It is independent of the relative Picard rank, so the possibly nonprimitive face in (11) introduces no additional hypothesis. Flops preserve the source minimum, and that theorem gives

$$
V\le\max\{48,\mu_{\mathrm{mov}}(X')\}.
\tag{20}
$$

The nef-big Cartier line bundle $L'$ supplied by (4) gives the reverse bound $\mu_{\mathrm{mov}}(X')\le V$. Since $V>48$, equality follows. If $P=\varnothing$, the identity endpoint has the same conclusion without a transition.

In particular the high-volume selector range $V\ge730$ retains its actual minimum through this controlled transition, not only its cubic, Chern pairing and section dimension. When the endpoint remains in the nonfibred sector, the minimum-selector mixed-intersection and divisor-section consequences can therefore be applied to $L'$ directly. If the endpoint has a fibred smooth birational model, its separate boundedness input and (6) already give the required comparison to the source.

## Endpoint scope

This gives a reduction with a uniform additive Hodge cost from the globally small pure-null branch to a smooth endpoint whose complete system has at most two ordinary base curves and otherwise only isolated base points. The curves or points can carry nonreduced structure. Under (18), the endpoint retains the actual minimum. The construction does not prove that its degree-one system is free.

The [section-atomicity transport](section-atomicity-deformation-transport.md#controlled-transition-interface) carries useful complete-system properties by an independent openness argument. On the Cartier ample model (17), the [finite-base quadratic theorem](birational-finite-base-quadratic-freeness.md#result) makes $|2H'_t|$ free, and hence makes $|2L'_t|$ free upstairs. A uniform bound for these resulting endpoints would give the original Hodge bound through (6). Divisorial ample-model contractions and nonisolated singular targets remain outside the present transition construction.
