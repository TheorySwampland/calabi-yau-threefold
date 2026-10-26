# Nonnormal type-III conductor and smoothing

Date: 2026-10-16; scope corrected 2026-10-27. Status: new exploration result, pending independent mathematical review. The conductor formula, the Euler formula on every smoothing component, and elliptic neutrality are proved below in the explicit smooth-centre nonnormal conic scope. They are not assertions about every nonnormal primitive Type III divisor.

Batch-thirty-one update: [the formal neighbourhood obstruction](rational-nonnormal-type-iii-obstruction.md) closes the rational nonnormal degree-seven conic residual below: its miniversal formal base is C[[A,B,p,q]]/(A²,B²,pA+qB), and every reduced deformation retains a singular curve. It has no projective smoothing on any component. Together with the normal-conic results, this gives the positive-cost/neutral dichotomy in the specified conic scope; it does not exhaust arbitrary primitive Type III contractions.

The scope restriction is necessary: [Brown–Wemyss, Example 9.13, Proposition 9.14 and Remark 9.17](https://arxiv.org/pdf/2610.31073#page=49) give a smooth crepant blowup with singular centre and generic transverse $A_1$, contradicting the unrestricted historical smooth-centre classification. Their construction is projective over an affine target, not a compact strict Calabi–Yau example.

## Result

Let $f:X\to Y$ be a primitive type-III contraction from a smooth projective strict Calabi–Yau threefold, with nonnormal irreducible exceptional divisor $E$ and image curve $C$. Assume that $C$ is smooth, $f$ is the ordinary blowup of its reduced ideal, and $E\to C$ is a flat plane-conic bundle with generic geometric fibre a line pair. Assume also the normalization and ordinary double-crossing/pinch-point conductor geometry specified in the next section. These are explicit hypotheses, rather than consequences of nonnormality alone. Write

\[
\nu:S\longrightarrow E,
\qquad S\xrightarrow{q}\widetilde C\xrightarrow{\pi}C
\]

for the normalization and its Stein factorization, and set

\[
g=g(C),\qquad \widetilde g=g(\widetilde C),\qquad d=E^3.
\]

Then

\[
\boxed{d=7-4g-3\widetilde g.}
\tag{1}
\]

For every projective smoothing of $Y$ with smooth strict Calabi–Yau fibre $Z$,

\[
\boxed{e(X)-e(Z)=12(\widetilde g-g).}
\tag{2}
\]

Consequently

\[
h^{2,1}(Z)-h^{2,1}(X)
=\rho(Z)-\rho(X)+6(\widetilde g-g)
\ge6(\widetilde g-g)-1.
\tag{3}
\]

If $\widetilde g>g$, every smoothing component has positive gain, in fact at least five. Equality $\widetilde g=g$ occurs only in two cases:

* $(g,\widetilde g)=(1,1)$: the double cover is étale, $d=0$, and **every** smoothing fibre is deformation equivalent to $X$.
* $(g,\widetilde g)=(0,0)$: the double cover has two branch points, $d=7$, and $E\simeq\overline F_{3;2}$ is the standard nonnormal rational exceptional conic surface. The linked formal calculation excludes its projective smoothing.

In particular, there is no degree-eight exceptional divisor in this nonnormal conic scope. The rational degree-seven conic case is its only case outside the positive-gain-or-deformation-equivalence conclusion; arbitrary nonnormal primitive divisors with singular centre are not classified here.

## Geometric input

The assumed conic geometry is as follows. The normalization $S$ is a smooth ruled surface over a connected smooth double cover $\pi:\widetilde C\to C$. The conductor on $S$ is a section $B\simeq\widetilde C$; its image is the smooth double curve $D\simeq C$ on $E$. The cover is branched precisely over the double-line fibres. Away from the branch points, $E$ has an ordinary double crossing along $D$; at the branch points it has ordinary pinch points.

This is the explicit nonnormal conic geometry studied in [Gross, *Primitive Calabi–Yau Threefolds*, Theorem 1.1 and Proposition 1.2, pp. 5–6](https://arxiv.org/pdf/alg-geom/9512002#page=5), and in [Wilson, *Symplectic Deformations of Calabi–Yau Threefolds*, §4, pp. 21–22](https://arxiv.org/pdf/alg-geom/9707007#page=21). Those references do not justify applying the present hypotheses to an arbitrary nonnormal exceptional divisor. The same explicit conic geometry is used in [Wilson, *Flops, Type III Contractions and Gromov–Witten Invariants*, §3, p. 7](https://arxiv.org/pdf/alg-geom/9707008#page=7).

The target has hypersurface singularities along $C$, and the assumed reduced-centre blowup has the coordinate realization used in [Gross, proof of Theorem 1.4, pp. 7–8](https://arxiv.org/pdf/alg-geom/9512002#page=7). The calculations below include the nonnormal exceptional conic bundle in this presentation.

Let $r$ be the number of branch points. Riemann–Hurwitz gives

\[
r=2\widetilde g-4g+2.
\tag{4}
\]

All branch points are simple because $\pi$ is a double cover between smooth curves. In particular, $\widetilde g\ge2g-1$. Connectedness of the cover, together with $\widetilde g\ge0$, shows $\widetilde g\ge g$ except that the same conclusion for $g=0$ is immediate. Equality is possible precisely for the two pairs displayed above.

## Conductor calculation

Blow up the double curve in the smooth threefold:

\[
\beta:W=\operatorname{Bl}_D X\longrightarrow X,
\qquad F=\operatorname{Exc}(\beta).
\]

The strict transform of $E$ is its normalization $S$, and $S\cap F=B$. This follows directly in the ordinary double-crossing and pinch-point charts; it is also the construction used in [Wilson, proof of Lemma 2.3 and the last case of §4](https://arxiv.org/pdf/alg-geom/9707007#page=10). The multiplicity of $E$ along $D$ is two, so

\[
\beta^*E=S+2F,
\qquad K_W=F,
\qquad \nu^*K_E=K_S+B.
\tag{5}
\]

The curve $B\subset F$ is a double section of the ruled surface $F\to D\simeq C$. For any ruled surface over a curve of genus $g$ and any double section of genus $\widetilde g$, the ruled-surface intersection formula and adjunction give

\[
B_F^2=4\widetilde g-8g+4=2r.
\tag{6}
\]

For example, writing $B\equiv2A+bf$ with $A^2=-e$ and $A\cdot f=1$, one has $B^2=4(b-e)$ and $K_F\cdot B=4g-4-2(b-e)$, which proves (6).

Adjunction for $B=S\cap F$ in $W$, using $K_W=F$, gives

\[
2\widetilde g-2=(S+2F)\cdot B
=B_F^2+2B_S^2.
\]

Thus

\[
B_S^2=4g-\widetilde g-3.
\tag{7}
\]

Since $S$ is ruled over $\widetilde C$, its canonical square is $K_S^2=8(1-\widetilde g)$. Adjunction on $S$ and (5) yield

\[
\begin{aligned}
d&=(K_S+B)^2\\
&=8(1-\widetilde g)+2(2\widetilde g-2-B_S^2)+B_S^2\\
&=7-4g-3\widetilde g,
\end{aligned}
\]

proving (1). The normalization-and-conductor exact sequence also gives

\[
\chi(\mathcal O_E)=1-g,
\qquad e(E)=4-2g-2\widetilde g,
\qquad c_2(X)E=6\widetilde g-4g-2.
\tag{8}
\]

The first identity also follows from the conic fibration, since $p_*\mathcal O_E=\mathcal O_C$ and $R^1p_*\mathcal O_E=0$. The Euler identity follows by replacing $B$ in $S$ with $D$, and the last identity is Riemann–Roch on $X$ applied to $E$.

## Cotangent calculation without normality

The all-component Euler argument in [divisorial backward depth](divisorial-backward-depth.md) was stated for normal exceptional divisors. Its determinant extension across the exceptional surface cannot simply be reused on a nonnormal surface. The following local calculation supplies the replacement.

Put $p=f|_E$, $j:E\hookrightarrow X$, and $V=I_C/I_C^2$. Then $V$ is a rank-three vector bundle. There is an exact sequence

\[
0\longrightarrow j_*G\longrightarrow f^*\Omega_Y^1
\longrightarrow\Omega_X^1
\longrightarrow j_*\Omega_{E/C}^1\longrightarrow0,
\qquad
G\simeq\omega_E\otimes p^*R,
\tag{9}
\]

where

\[
R=\det V\otimes K_C.
\tag{10}
\]

Here is a coordinate proof that includes the conductor. Locally write $Y=\{F(x,y,z,t)=0\}$ in a smooth fourfold, with $C=\{x=y=z=0\}$ and $F\in(x,y,z)^2$. On a blowup chart, let $e$ be an equation of $E$. The pulled-back gradient is $e\,v$, where $v$ is a primitive vector of functions on smooth $X$: it has no common divisorial factor. Away from $E$ this follows from smoothness of $Y$; at a general point of every local branch of $E$ it follows from the reduced exceptional conic. Thus the torsion submodule in the pulled-back hypersurface cotangent presentation is generated by $v$ and annihilated exactly by $e$. This is the first term in (9).

The relation line of the hypersurface, restricted to $C$, is $R$ by adjunction and $\omega_Y\simeq\mathcal O_Y$. Dividing its pulled-back relation by $e$ twists it by $\mathcal O_X(E)$. Consequently its torsion line is $\omega_E\otimes p^*R$, including at points of the conductor; no extension from the normal locus is used.

For the last term, in the chart $y=xu$, $z=xv$, relative differentials over $Y$ satisfy $dx=dt=0$ and $x\,du=x\,dv=0$. The remaining relation is the differential, in $u,v$, of the exceptional quadratic equation. This is exactly the presentation of $\Omega_{E/C}^1$. The other charts give the same identification.

The standard relative conic computation gives

\[
V\simeq p_*\omega_E^{-1},
\qquad R^1p_*\omega_E^{-1}=0.
\]

Since $E$ is a Cartier local complete intersection surface and $\chi(\mathcal O_E)=1-g$, Riemann–Roch gives

\[
\deg V=d-2(1-g),
\qquad \deg R=d-4(1-g)=:m.
\tag{11}
\]

The relative cotangent presentation of the reduced conic bundle is left injective, also at its double crossing and pinch point. Hence its ordinary cotangent class equals its perfect virtual class. If $k=c_1(\omega_E)$ and $F_C$ denotes a fibre divisor on $E$, then

\[
k^2=d,\quad kF_C=-2,\quad F_C^2=0,
\qquad \int_Ec_2^{\mathrm{vir}}(E)=12(1-g)-d.
\]

For $A=[\Omega_{E/C}^1]-[G]$, direct expansion gives

\[
\operatorname{ch}_1(A)=(6(1-g)-d)F_C,
\qquad
\operatorname{ch}_2(A)=-c_2^{\mathrm{vir}}(E)-mkF_C.
\]

Grothendieck–Riemann–Roch for the Cartier inclusion $j$ therefore yields

\[
\int_X\operatorname{ch}_3(j_*A)=2d-14(1-g).
\tag{12}
\]

Both cotangent classes in (9) have first Chern class zero. Their degree-three Chern character is minus one half of their tangent Euler class. Thus

\[
e(X)-e_{\mathrm{vir}}(Y)=28(1-g)-4d.
\tag{13}
\]

A smoothing of the local complete intersection $Y$ is a local complete intersection morphism after restricting the base. Its virtual Chern number is constant in the flat family. Hence $e_{\mathrm{vir}}(Y)=e(Z)$ on **every** smoothing component, and substitution of (1) into (13) proves (2). This step does not deform the contraction to nodes and does not select a smoothing component compatible with a deformation of $X$.

For (3), the usual injection of the central Picard group into that of a nearby smooth fibre gives $\rho(Z)\ge\rho(Y)=\rho(X)-1$. The Picard argument is the one used in [primitive transition](primitive-transition.md); it depends on the canonical Calabi–Yau central fibre and primitivity, not on normality of $E$. Combining it with $e=2(\rho-h^{2,1})$ proves (3).

## Elliptic deformation sheaf

Assume now $g=\widetilde g=1$. The cover $\pi$ is connected and étale. Let $\eta\ne\mathcal O_C$ be its order-two line bundle, so $\pi_*\mathcal O_{\widetilde C}=\mathcal O_C\oplus\eta$.

The target has transversal $A_2$ singularities at every point of $C$. Indeed, the normal quadratic form has constant rank two. The parameterized Morse lemma puts a local equation into the form $xy+a(z,t)z^3=0$. The coefficient $a(0,t)$ cannot vanish: the blowup of $C$ would then be singular where the two exceptional lines meet. Taking a holomorphic cube root gives the local product equation $xy+z^3=0$. In particular, there are no additional isolated supports in the deformation sheaf $\mathcal T^1_Y$.

The line bundles in that sheaf can be identified intrinsically. The quadratic relation is a line $R\subset\operatorname{Sym}^2V$. Its rank-two image is a subbundle $Q\subset V$, with line quotient $W=V/Q$. Its discriminant cover gives

\[
\det Q\otimes R^{-1}=\eta.
\]

The nonzero cubic coefficient on the remaining normal direction gives $R=W^{\otimes3}$. On the other hand, (10) gives $R=K_C\otimes W\otimes\det Q$, and hence

\[
W=K_C^{-1}\otimes\eta,
\qquad R=K_C^{-3}\otimes\eta.
\]

In the local equation $xy+z^3$, the deformation module is generated by $1,z$ with $z^2=0$. Its filtration by the reduced singular ideal therefore glues to

\[
0\longrightarrow K_C^{\otimes2}
\longrightarrow\mathcal T_Y^1
\longrightarrow K_C^{\otimes3}\otimes\eta
\longrightarrow0.
\tag{14}
\]

This is a sequence of coherent sheaves on $Y$ with its end terms supported on $C$; the middle term is not asserted to be an $\mathcal O_C$-module. It has no additional point-supported torsion. Since $C$ is elliptic and $\eta$ is nontrivial of degree zero,

\[
h^0(Y,\mathcal T_Y^1)=1.
\tag{15}
\]

The conclusion holds whether or not the extension in (14) splits.

## Elliptic tangent direct image

In this étale case,

\[
f_*T_X=T_Y,
\qquad R^1f_*T_X\simeq\pi_*K_{\widetilde C}.
\tag{16}
\]

Vector fields on $Y$ preserve the reduced singular ideal and lift to its blowup, proving the first identity. To prove the second, use the normalization immersion $\nu:S\to X$. Its normal line is $K_S$. Since $S$ is ruled and the tangent bundle of $S$ has no first fibre cohomology, its normal sequence gives

\[
R^1q_*(\nu^*T_X)\simeq R^1q_*K_S\simeq K_{\widetilde C}.
\]

The normalization sequence for $T_X|_E$ has quotient $T_X|_D\otimes\eta$. At a nodal conic fibre, the evaluation images from the two normalized components span the full tangent space at the node: each image is the plane spanned by the corresponding component tangent and the base tangent. Thus the map to this quotient is surjective after pushing to $C$, and

\[
R^1p_*(T_X|_E)\simeq\pi_*K_{\widetilde C}.
\]

There are no contributions from higher exceptional-adic layers. On either component of a fibre, $T_X$ splits as $\mathcal O(2)\oplus\mathcal O\oplus\mathcal O(-2)$, and $\mathcal O_X(-E)$ has degree one. After twisting by $-nE$, $n\ge1$, first cohomology vanishes on each component. For $n=1$, the two evaluation planes at the node still span the full fibre; for $n\ge2$, each component restriction is globally generated. The normalization sequence therefore gives vanishing on the nodal fibre as well. Formal functions proves (16).

The Hodge restriction calculation in [Gross, Proposition 1.2 and its proof](https://arxiv.org/pdf/alg-geom/9512002#page=5), also written explicitly in [Wilson, §4, p. 21](https://arxiv.org/pdf/alg-geom/9707007#page=21), gives a surjection

\[
H^1(X,T_X)\longrightarrow H^1(S,K_S)
\simeq H^0(\widetilde C,K_{\widetilde C}).
\]

Through the identifications above, this is the Leray edge map to $H^0(R^1f_*T_X)$. Its target has dimension one. Writing $H=h^{2,1}(X)$, Leray and the local-to-global deformation sequence consequently give

\[
h^1(Y,T_Y)=H-1,
\qquad
\dim\operatorname{Ext}^1(\Omega_Y^1,\mathcal O_Y)\le H.
\tag{17}
\]

## Elliptic neutrality on every component

There is a blowdown map $b:\operatorname{Def}(X)\to\operatorname{Def}(Y)$, and $\operatorname{Def}(X)$ is smooth of dimension $H$. The elliptic quasi-ruled deformation result gives deformations for which the blowdown is an isomorphism. This is the $g(\widetilde C)=1$ case in [Gross, proof of Theorem 1.3, p. 6](https://arxiv.org/pdf/alg-geom/9512002#page=6), incorporating Wilson's erratum, and case (a) of [Wilson, §3, p. 7](https://arxiv.org/pdf/alg-geom/9707008#page=7).

At such nearby points, the target family is the same smooth Calabi–Yau family as the source family. Its image in the deformation base therefore has dimension $H$. Hence

\[
\dim\operatorname{Def}(Y)\ge H.
\]

Together with the embedding-dimension bound (17), this proves that $\operatorname{Def}(Y)$ is a smooth irreducible germ of dimension $H$.

Its locus parametrizing smooth fibres is nonempty and connected after shrinking: it is the complement of a proper complex analytic discriminant in a small smooth connected representative. The proper smooth family over that locus therefore places all its fibres in one deformation class. One of them is already a deformation of $X$ by the preceding paragraph. Thus **every** smoothing fibre of $Y$ is deformation equivalent to $X$, and both its Hodge numbers agree with those of $X$.

The compatible smoothing is used only to supply the full-dimensional image. The tangent calculation forces the entire deformation germ to be smooth and irreducible; this is the additional step that reaches every smoothing component.

## Rational residual

If $g=\widetilde g=0$, formula (4) gives two branch points and formula (1) gives $d=7$. Wilson identifies $E$ as the nonnormal generalized del Pezzo surface $\overline F_{3;2}$; its normalization is $\mathbf F_3$, and its double curve has normal bundle $\mathcal O(-1)^{\oplus2}$ in $X$. See [Wilson, §4, final case, p. 22](https://arxiv.org/pdf/alg-geom/9707007#page=22). [Gross, Example 1.5, p. 11](https://arxiv.org/pdf/alg-geom/9512002#page=11) supplies a model and explains its globalization. The case is therefore not removed by the classification.

For any hypothetical smoothing, the exact conclusion supplied here is

\[
e(X)=e(Z),
\qquad h^{2,1}(Z)-h^{2,1}(X)=\rho(Z)-\rho(X)\ge-1.
\tag{18}
\]

This is not a positivity or neutrality theorem. The established [normal degree-seven obstruction](degree-seven-type-iii-obstruction.md) does not apply to this nonnormal divisor. Wilson's deformation of $\overline F_{3;2}$ to a smooth degree-seven del Pezzo surface is a deformation of a neighbourhood followed, for his Gromov–Witten argument, by an almost-complex patching construction. It is not a global holomorphic deformation of the compact Calabi–Yau contraction. Accordingly, it cannot transfer the normal nonsmoothability result to this residual case.

The linked [formal neighbourhood obstruction](rational-nonnormal-type-iii-obstruction.md) now excludes smoothing in this rational conic case. The full compact deformation germ is not identified here. Singular-centre nonnormal contractions lie outside this calculation and remain a separate interface.
