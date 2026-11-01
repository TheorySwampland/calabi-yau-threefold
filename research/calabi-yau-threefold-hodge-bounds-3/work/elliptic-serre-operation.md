# The Serre bundle of an elliptic base witness

Date: 2026-11-01. Fourth-batch continuation from `165f678`. A supplied smooth elliptic degree-one witness produces a rigid, strictly slope-semistable Serre bundle. In the retained quadratic-module scope, both the bundle and its endomorphism bundle have vanishing intermediate cohomology in every polarization twist. The witness and its base point persist under small smooth deformations, including for the semiample nef-big polarization. These are global constraints absent from the formal Ueda construction, but they do not produce a smaller complete source volume. New deductions await separate mathematical review.

## Actual hypothesis

Let $X$ be a smooth strict projective CY threefold, with the actual integral nef-big selector $H$ and finite complete base from the preceding work. Let $C\subset X$ be a supplied smooth elliptic degree-one witness through a reduced complete base point $p$, in the inherited $r=h^0(X,H)\ge10$ range. Retain

$$
HC=1,\qquad H|_C=\mathcal O_C(p),\qquad
N:=N_{C/X}\text{ semistable of degree zero},\qquad
\det N=\mathcal O_C,\qquad H^0(C,N)=0.
\tag{1}
$$

These are the explicit conclusions of the pinned smooth-witness theorem used in [elliptic-torsion.md](elliptic-torsion.md), not consequences of degree one alone. In particular, Riemann–Roch gives $H^1(C,N)=0$ as well.

The all-positive-twist statement below also uses the inherited freeness of $2H$ and $3H$. The endomorphism-bundle statement additionally uses the actual quadratic first-jet theorem in [quadratic-recovery-geometry.md](quadratic-recovery-geometry.md): at this reduced elliptic point, the first forms of $N_2=H^0(X,2H I)$ span the two-dimensional conormal to $T_pC$. These hypotheses do not require that every other base point have an elliptic witness.

## The determinant-zero extension

The local-to-global Ext sequence, $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, and codimension-two lci duality give

$$
\operatorname{Ext}^1_X(I_C,\mathcal O_X)
\simeq H^0(C,\omega_C)\simeq\mathbf C.
$$

A nonzero class has nowhere-zero local extension section on $C$, so its middle term is locally free. It gives the Hartshorne–Serre sequence

$$
\boxed{0\longrightarrow\mathcal O_X\xrightarrow{s}\mathcal E
\longrightarrow I_C\longrightarrow0,
\qquad\det\mathcal E=\mathcal O_X,\quad c_2(\mathcal E)=[C].}
\tag{2}
$$

The section $s$ is regular and has zero scheme exactly $C$. Differentiating it identifies

$$
\mathcal E|_C\simeq N.
\tag{3}
$$

The determinant trivialization identifies $\mathcal E^*\simeq\mathcal E$. The ideal sequence of the connected elliptic curve, followed by (2) and Serre duality, gives

$$
\boxed{(h^0,h^1,h^2,h^3)(X,\mathcal E)=(1,0,0,1).}
\tag{4}
$$

Thus the untwisted bundle has exactly one section up to scalar. It does not supply a new pencil of low-degree zero curves.

### Stability has an exact limitation

For every ample polarization, $\mathcal E$ is slope-semistable because it is an extension of the rank-one slope-zero torsion-free sheaves $\mathcal O_X$ and $I_C$. It is strictly semistable, since the displayed subsheaf has the same slope.

It is Gieseker unstable. For any ample divisor $A$, the reduced Hilbert polynomial of $\mathcal E$ is

$$
\frac{\chi(\mathcal E(mA))}{2}
=\chi(\mathcal O_X(mA))-\frac{m\,AC}{2},
$$

which is smaller than the reduced polynomial of its subsheaf $\mathcal O_X$. Consequently proper moduli or finiteness results for stable bundles cannot be applied to this extension merely from its rank and the charge $HC=1$.

## Endomorphism and deformation rigidity

Tensoring (2) by $\mathcal E$ and using self-duality gives

$$
0\to\mathcal E\to\mathcal End(\mathcal E)\to\mathcal E I_C\to0.
\tag{5}
$$

The sequence

$$
0\to\mathcal E I_C\to\mathcal E\to N\to0
\tag{6}
$$

and $H^0(N)=H^1(N)=0$ identify the cohomology of $\mathcal E I_C$ with that of $\mathcal E$. Equations (4)–(6) therefore imply

$$
\boxed{h^0(\mathcal End\mathcal E)=h^3(\mathcal End\mathcal E)=2,
\qquad \operatorname{Ext}^1_X(\mathcal E,\mathcal E)
=\operatorname{Ext}^2_X(\mathcal E,\mathcal E)=0.}
\tag{7}
$$

There is a canonical nonzero nilpotent endomorphism

$$
J:\mathcal E\longrightarrow I_C\hookrightarrow\mathcal O_X\xrightarrow{s}\mathcal E,
\qquad J^2=0.
$$

The identity and $J$ span the two-dimensional endomorphism space, so its algebra is

$$
\operatorname{End}_X(\mathcal E)\simeq\mathbf C[\varepsilon]/(\varepsilon^2).
\tag{8}
$$

The bundle is therefore rigid on fixed $X$, but is not simple. The vanishing of its obstruction group in (7) permits deformation with the ambient threefold; it does not create deformations on a fixed source.

## The curve and its base point persist under smooth deformation

The same conclusion has a direct embedded interpretation. For a small extension of an ambient deformation, local lifts of $C$ exist because the embedding is regular. Their gluing obstruction lies in $H^1(C,N)$, and the ambiguity in an embedded lift lies in $H^0(C,N)$. Both vanish. The relative Hilbert/Douady germ of $C$ over the deformation germ of $X$ is consequently étale at this point. Thus every sufficiently small smooth deformation of $X$ has a unique nearby smooth elliptic curve $C_t$ deforming $C$.

The polarization also persists as semiample. The precise new primary input is Bakker–DeVleming–Filipazzi–Laza–Li–Svaldi–Wang–Zhao, [*Deformations of fibered Calabi–Yau varieties*, arXiv:2604.14024v1, Corollary 2.3](https://arxiv.org/abs/2604.14024v1), also in the [author PDF, page 5](https://benjamin-bakker.github.io/fibered_CY.pdf#page=5). It extends a semiample line bundle on a smooth projective $K$-torsion variety with $H^2(\mathcal O)=0$ to a relatively semiample line bundle on the miniversal deformation. Here $H^1(\mathcal O_X)=0$ also makes the extension unique. The given nef-big $H$ is semiample by the basepoint-free theorem, and its positive cube remains constant. Hence $H_t$ is nef-big, with $H_tC_t=1$.

Kawamata–Viehweg vanishing keeps $h^0(X_t,H_t)$ constant. The degree-one bundle $H_t|_{C_t}$ has one section, whose zero is a single smooth point $p_t$. The original restriction map has rank one, so it stays nonzero after shrinking the deformation germ. Every ambient section restricts to a multiple of this curve section. Therefore

$$
\boxed{p_t\in\operatorname{Bs}|H_t|\quad\text{for every sufficiently small deformation}.}
\tag{9}
$$

The reducedness of this point persists after shrinking: three original sections with independent differentials at $p$ extend in the locally free section bundle and retain independent differentials at $p_t$. Their common zero is reduced, and every complete section vanishes there. Finiteness of the nearby complete base follows from upper semicontinuity of fibre dimension if the original complete base is finite.

This persistence statement does not assert that $H_t$ remains a global minimum among all movable integral classes. That minimum property is unnecessary for (9). It shows that generic smooth deformation of the given polarization cannot remove this elliptic base point.

## Complete restriction in every positive degree

Write $R_n=H^0(X,nH)$, $r_n=\dim R_n$, and choose an actual degree-one section restricting to the canonical $\sigma\in H^0(C,\mathcal O_C(p))$. Freeness of $2H$ and $3H$ supplies restrictions nonzero at $p$. Dividing by $\sigma^2$ and $\sigma^3$ gives rational functions on $C$ with exact pole orders two and three at $p$.

For every $n\ge2$, products of these functions have distinct pole orders

$$
0,2,3,\ldots,n.
$$

After multiplying by $\sigma^n$, they are restrictions of actual degree-$n$ source sections. There are $n$ independent restrictions, and $h^0(C,\mathcal O_C(np))=n$. The degree-one map also has full rank one. Thus

$$
\boxed{R_n\twoheadrightarrow H^0(C,nH)\qquad(n\ge1).}
\tag{10}
$$

The Serre sequence, (10), and nef-big vanishing now give

$$
\boxed{h^0(X,\mathcal E(nH))=2r_n-n,
\qquad H^{>0}(X,\mathcal E(nH))=0\qquad(n\ge1).}
\tag{11}
$$

Together with (4), self-duality, and Serre duality, this proves

$$
\boxed{H^1(X,\mathcal E(nH))=H^2(X,\mathcal E(nH))=0
\qquad(n\in\mathbf Z).}
\tag{12}
$$

Thus $\mathcal E$ is arithmetically Cohen–Macaulay with respect to the complete polarization ring, in the cohomological sense of (12). When $H$ is merely nef, no descent of the bundle through its ample-model contraction is implicit in this terminology.

Let $R=\bigoplus_{n\ge0}R_n$ and $M=\bigoplus_{n\ge0}H^0(X,\mathcal E(nH))$. The exact complete restriction gives the graded identity

$$
\operatorname{Hilb}_M(t)=2\operatorname{Hilb}_R(t)
-\frac{1-t+t^2}{(1-t)^2}
=\frac{1+(2r-5)t+(2V-4r+8)t^2+(2r-5)t^3+t^4}{(1-t)^4}.
\tag{13}
$$

The module is over the complete CY section ring. It must not be treated as finite over $\operatorname{Sym}R_1$ while $|H|$ has base points.

## The endomorphism bundle is also ACM

This stronger assertion uses the actual quadratic first-jet statement in the retained finite-base module scope.

**Proposition.** For every $n\ge1$,

$$
H^0(X,\mathcal E(nH))\twoheadrightarrow
H^0(C,N\otimes\mathcal O_C(np)).
\tag{14}
$$

**Proof.** At $n=1$, the quotient $H^0(\mathcal E(H))\to H^0(HI_C)$ is surjective. Its restriction to $C$ is, under the alternating identification $N\simeq N^*$, the first normal derivative map of $HI_C$. Reducedness of $p$ makes its evaluation at $p$ rank two. The target $H^0(C,N(p))$ has dimension two, and its evaluation at $p$ is an isomorphism because $H^0(N)=H^1(N)=0$. Hence (14) holds for $n=1$.

For $n=2$, the actual first forms of $N_2=H^0(2HI)$ span both conormal directions at $p$. Every such section restricts to a multiple of $\sigma^2$ on $C$. Subtract the corresponding multiple of the square of the chosen degree-one section. This kills the restriction to all of $C$ without changing the first derivative at $p$, since that square vanishes to order two there. Therefore $H^0(2HI_C)$ still spans both first normal directions at $p$, and its lifts to $\mathcal E(2H)$ span $N(2p)|_p$.

Multiplication by the chosen degree-one section supplies $\sigma H^0(C,N(p))$, the kernel of evaluation in $H^0(C,N(2p))$. The evaluation target has dimension two and this kernel has dimension two, so the restriction map is surjective for $n=2$.

Inductively, multiplication by that degree-one section supplies the kernel $\sigma H^0(C,N((n-1)p))$ at the next degree. For $n\ge3$, there is an actual $(n-1)H$ section nonzero at $p$, using freeness in degrees two and three and their products. Multiplying it by the degree-one bundle sections already spanning $N(p)|_p$ supplies both remaining fibre values. This proves (14) in every degree. $\square$

Now (6), twisted by $nH$, together with (11) and (14), gives $H^1(\mathcal E I_C(nH))=H^2(\mathcal E I_C(nH))=0$. Applying (5) yields

$$
\boxed{H^1(X,\mathcal End(\mathcal E)(nH))
=H^2(X,\mathcal End(\mathcal E)(nH))=0
\qquad(n\in\mathbf Z),}
\tag{15}
$$

where negative twists follow by self-duality and degree zero was proved in (7). For positive twists the exact dimension is

$$
\boxed{h^0(X,\mathcal End(\mathcal E)(nH))=4r_n-4n.}
\tag{16}
$$

The trace-free summand is $\operatorname{Sym}^2\mathcal E$, so it is ACM as well. A further concrete consequence of its symmetric-power sequence is

$$
\boxed{R_n\twoheadrightarrow H^0(V(I_C^2),nH)\qquad(n\ge1).}
\tag{17}
$$

Indeed, $0\to\mathcal E\to\operatorname{Sym}^2\mathcal E\to I_C^2\to0$ is the actual symmetric sequence of the regular Serre section. Equations (12) and (15) give $H^1(I_C^2(nH))=0$. Thus the full first infinitesimal neighborhood of the curve has complete positive-degree restriction. No analogous surjectivity to every higher neighborhood is proved.

## A precisely scoped cone consequence

Assume in this paragraph that $H$ is ample. Then the punctured spectrum of the complete section ring $R$ is the $\mathbf G_m$-bundle associated to $H^{-1}$, and $M$ is locally free there. Equations (12) and (15), with saturation of complete section modules, make both $M$ and $\operatorname{End}_R(M)$ maximal Cohen–Macaulay of dimension four.

There is no shortcut from degree-zero sheaf Ext to local module Ext. Here the all-twist statement does provide the needed comparison. Localize at the cone vertex and let $U$ be the punctured local spectrum. Apply $\operatorname{Hom}(-,M)$ to a free resolution of $M$. Its terms are copies of the depth-four module $M$, so their first and second cohomology on $U$ vanish and their sections are the original modules. Hypercohomology in degrees one and two therefore identifies

$$
\operatorname{Ext}^i_R(M,M)
\simeq H^i(U,\mathcal End(\widetilde M))
\simeq H^{i+1}_{\mathfrak m}(\operatorname{End}_R(M))=0,
\qquad i=1,2.
\tag{18}
$$

The local module is nonfree. Otherwise a minimal graded presentation would make $M$ graded free, so $\mathcal E$ would split into two polarization twists. Semistability and determinant zero would make both twists trivial, contradicting $h^0(\mathcal E)=1$ and $c_2(\mathcal E)H=1$.

It follows that the vertex cannot be a hypersurface local ring. By [Eisenbud, *Homological algebra on a complete intersection*, Theorem 6.1(ii)–(iii)](https://ssather.people.clemson.edu/fa11/790-3/eisenbud.pdf), a nonfree MCM module over a local hypersurface is stably two-periodic. Its stable identity then supplies a nonzero element of $\operatorname{Ext}^2(M,M)$, contradicting (18). This consequence is deliberately restricted to the stated ample case and does not invoke a complete-intersection rigidity theorem. In the retained large-$r$ sector, embedding dimension already excludes a hypersurface vertex; the useful new object is the nonfree module satisfying (18), not that elementary special-case exclusion.

## Actual positivity and the remaining operation

The companion [Serre nefness note](elliptic-serre-nef.md) uses $\mathcal E(H)$ and the actual subsystem $U=H^0(HI_C)$ to obtain

$$
\mathcal E(H)\text{ nef}
\Longleftrightarrow
HD\ge m_D\text{ for every other curve component }D\subset\operatorname{Bs}(U)
\Longleftrightarrow
\pi^*H-E_C\text{ nef on }\operatorname{Bl}_C X.
$$

Here $m_D$ is the total contact with $C$. The test concerns the actual raw first-map subsystem, including any additional normalized fibres. If $C$ is its only curve component, the curve Seshadri constant is at least one. The companion note proves this isolation automatically when $H$ is ample and the entire complete base consists of the one reduced point $p$. More generally, its genus-saturation theorem gives the same nefness when $H$ is ample, all reduced base points have smooth genus-one witnesses, and the inherited large-volume inequalities hold. It also allows singular other witnesses when the selected smooth curve has normal bundle different from the doubled nontrivial two-torsion type; in particular it covers the odd-index lc normal type in that scope.

At that threshold the actual nef-big transform, when $V>3$, has cube $V-3$, but its adjoint is still $\pi^*H$ because $K_{\operatorname{Bl}_C X}=E_C$. The complete adjoint volume remains $V$. A doubled curve subtraction would require threshold two; neither rigidity, ACM cohomology nor the wedge description supplies it.

Thus the global Serre construction sharpens the obstruction: the untwisted section is unique and persists with the source, while the available twisted section operations retain their polarization cost. No new complete movable divisor of smaller source volume, uniform Hodge bound, or counterexample has been produced.
