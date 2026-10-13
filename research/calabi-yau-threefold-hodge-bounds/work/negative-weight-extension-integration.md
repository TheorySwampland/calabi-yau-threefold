# Integrating a negative-weight extension class

Date: 2026-10-14. Status: a sufficient cohomological criterion with a complete graded construction, pending independent review. The resulting extension is canonical Gorenstein Fano; its smoothness is not asserted.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold and let $L$ be ample. Suppose that

$$
H^1(X,T_X\otimes L^{-1})\ne0,
\qquad
H^1(X,\Omega_X^1\otimes L^k)=0
\quad\text{for every }k\ge2.
\tag{1}
$$

Then $X$ is an ample anticanonical Cartier divisor on a normal canonical Gorenstein Fano fourfold $Y$, with

$$
\mathcal O_Y(X)|_X\simeq L.
\tag{2}
$$

More precisely, every nonzero class in the first group in (1) can be realized as the conormal extension class

$$
\left[0\longrightarrow L^{-1}\longrightarrow\Omega_Y^1|_X
\longrightarrow\Omega_X^1\longrightarrow0\right].
\tag{3}
$$

The ambient variety is smooth near $X$. The conclusion follows from an actual algebraic extension, rather than just a first-order deformation or a prescribed smoothable cone. The [ample-fourfold extension theorem](ample-fourfold-extension.md) therefore puts all threefolds satisfying (1) in an algebraically bounded class. No assumption on Picard rank, primitivity, very ampleness, or generation of the section ring in degree one is needed.

For a primitive rank-one polarization this is a criterion for reaching the established bounded canonical-extension class. It does not produce a smooth Fano extension or an ample-bundle presentation on a smooth ambient variety. The vanishings in (1) are additional hypotheses and have not been proved for an arbitrary Calabi–Yau threefold. For each fixed pair only finitely many of them require checking, by Serre vanishing, but no uniform cutoff is claimed.

## Tangent and obstruction space on the punctured cone

Use the full section ring and its affine cone

$$
R=\bigoplus_{j\ge0}H^0(X,L^j),\qquad C=\operatorname{Spec}R,
\qquad U=C\setminus\{o\}.
$$

The punctured cone is the principal $\mathbf G_m$-bundle of $L^{-1}$, and in particular is smooth. Its projection $\pi:U\to X$ is affine. Kodaira vanishing, Serre duality, and strictness give

$$
H^1(X,L^j)=H^2(X,L^j)=0\quad(j\in\mathbf Z),
\qquad H^1(U,\mathcal O_U)=0.
\tag{4}
$$

The degree-zero part of the tangent sheaf pushed to $X$ is the Atiyah extension

$$
0\longrightarrow\mathcal O_X\longrightarrow E_L
\longrightarrow T_X\longrightarrow0.
$$

In every degree $j$,

$$
(\pi_*T_U)_j\simeq E_L\otimes L^j.
\tag{5}
$$

The tangent-space identification for the cone is the one in [Coughlan–Sano, §3.3](https://arxiv.org/pdf/1601.02381): by (4),

$$
T_C^1(j)\simeq H^1(X,E_L\otimes L^j)
\simeq H^1(X,T_X\otimes L^j).
\tag{6}
$$

We use a sufficient obstruction space on the smooth punctured cone, without needing an equality between its cohomology and the intrinsic module $T_C^2$. Equations (4)–(5) give an injection

$$
H^2(U,T_U)_{-k}
=H^2(X,E_L\otimes L^{-k})
\hookrightarrow H^2(X,T_X\otimes L^{-k}).
$$

Serre duality identifies the last group with

$$
H^1(X,\Omega_X^1\otimes L^k)^*.
$$

Thus the hypothesis implies

$$
H^2(U,T_U)_{-k}=0\quad(k\ge2).
\tag{7}
$$

In particular, (1) specifies a nonzero negative-weight tangent and kills the weights in which its successive obstructions live. It does not require vanishing of positive-weight tangent spaces.

## Equivariant formal integration

Choose a nonzero $\eta\in T_C^1(-1)$ and give the deformation parameter $t$ weight $1$. The corresponding first-order deformation of $U$ is equivariant over $\mathbf C[t]/(t^2)$.

Here is the obstruction calculation. Cover $U$ by finitely many invariant affine opens obtained by inverting homogeneous generators of $R$. Their finite intersections are affine and smooth. Infinitesimal deformations of these affine opens are trivial, so a deformation can be represented by transition automorphisms on this cover. Suppose it has been constructed modulo $t^k$, compatibly with the grading. Arbitrarily lift the transition maps modulo $t^{k+1}$. Their failure to satisfy the cocycle condition is a Čech two-cocycle of vector fields multiplied by $t^k$. Equivariance places its coefficient in weight $-k$, so its obstruction class belongs to the group in (7). Vanishing of that group permits correction by a Čech one-cochain of the same weight. The corrected transition maps define the next lift.

This construction is compatible with the earlier choices. Weight components can be taken throughout because $\mathbf G_m$ is linearly reductive over $\mathbf C$. It produces equivariant flat schemes $U_a$ over

$$
B_a=\mathbf C[t]/(t^{a+1})\qquad(a\ge1),
$$

with compatible reductions and initial tangent $\eta$. The equivariant formal deformation framework and homogeneous equation construction are [Pinkham, Proposition 2.3 and its proof](https://www.numdam.org/item/AST_1974__20__1_0.pdf), pp. 17–22. The specific vanishing criterion above is the deduction here.

## Filling the puncture

Put $R_a=\Gamma(U_a,\mathcal O_{U_a})$. The vanishing $H^1(U,\mathcal O_U)=0$ ensures that global sections are exact along each successive small extension. Starting from $\Gamma(U,\mathcal O_U)=R$, this gives

$$
0\longrightarrow t^aR\longrightarrow R_a\longrightarrow R_{a-1}\longrightarrow0.
\tag{8}
$$

The same argument for quotients of the Artin base, or the local flatness criterion applied inductively to (8), shows that $R_a$ is flat over $B_a$ and that global sections commute with reduction. Lift finitely many homogeneous algebra generators of $R$. Nilpotence of $t$ and induction show that their lifts generate $R_a$ over $B_a$, so this is a finite-type affine deformation.

It also recovers $U_a$ as the punctured open of $\operatorname{Spec}R_a$. Indeed, the lift of a principal affine chart of $U$ is a nilpotent thickening of an affine scheme and is affine. Localization of global sections at the corresponding lifted homogeneous function agrees with its coordinate ring. These charts identify the original deformation with the open complement of the closed vertex locus. Thus the original class $\eta$ is preserved; the filling step does not replace it by a different deformation.

All rings $R_a$ have nonnegative grading, with degree-zero part $\mathbf C$. This follows inductively from (8), because $t$ has positive weight and $R$ is nonnegatively graded.

## Positive weights give an algebraic extension

For fixed graded degree $j$, equation (8) shows that $(R_a)_j$ is unchanged once $a>j$. Define

$$
A_j=\varprojlim_a(R_a)_j,\qquad A=\bigoplus_{j\ge0}A_j.
$$

This is an ordinary graded algebra, not just a completed algebra. It satisfies

$$
A/(t)\simeq R,
\qquad A/(t^{a+1})\simeq R_a.
\tag{9}
$$

The element $t$ is a nonzerodivisor. Lift homogeneous generators of $R$ compatibly to $A$. Together with $t$, they generate $A$: reduce a homogeneous element modulo $t$, subtract a polynomial in the chosen lifts, divide by $t$, and induct on degree. Thus $A$ is finitely generated. It is flat over $\mathbf C[t]$: graded positivity and regularity of $t$ imply that no nonzero polynomial in $t$ kills a nonzero element of $A$, so it is torsion-free over that principal ideal domain. The same leading-$t$-order argument, using that $R$ is a domain, shows that $A$ is a domain.

This is the algebraization step that a bare first-order extension lacks. It follows here from obstruction vanishing and positive parameter weight. It is the homogeneous finiteness mechanism in [Pinkham, §4](https://www.numdam.org/item/AST_1974__20__1_0.pdf), with the actual graded lift constructed above.

Let

$$
Y=\operatorname{Proj}A,
\qquad X=(t=0)\subset Y.
\tag{10}
$$

The full section ring identifies this divisor with the original $(X,L)$. As in [the Rees compactification argument](filtered-cone-smoothing.md#rees-compactification), $Y$ is smooth near $X$, $X$ is Cartier, and $\mathcal O_Y(X)|_X=L$. Briefly, a weighted embedding from generators of the full ring has trivial stabilizer along $X$; the quotient by the regular local equation $t$ is smooth there. Off $X$, $t$ trivializes $\mathcal O_Y(1)$. Hence this sheaf is invertible everywhere and ample, and equals $\mathcal O_Y(X)$.

Normality requires a separate check because the affine deformation need not be smooth. Introduce variables $\lambda,u$ and form

$$
\mathcal A=A\otimes_{\mathbf C[t]}\mathbf C[\lambda,u],
\qquad t\longmapsto\lambda u,
\qquad \deg\lambda=0,\quad\deg u=1.
$$

Flatness of $A$ over $\mathbf C[t]$ makes $\mathcal A$ flat over $\mathbf C[\lambda,u]$, hence over $\mathbf C[\lambda]$. Its relative Proj is a projective flat family. The fiber at $\lambda=0$ is the normal projective cone $\operatorname{Proj}R[u]$, and every nonzero fiber is isomorphic to $Y$. Openness of geometric normality in a proper flat family therefore proves that $Y$ is normal.

## Nonconicality and the Fano conclusion

Under (6), the weight $-1$ class is precisely the first-neighborhood class of (10), namely (3). One can see the identification on the transition functions: the coefficient linear in the normal coordinate changes the base coordinates by a cocycle in $T_X\otimes L^{-1}$. The ambiguity in lifting that cocycle from the Atiyah extension disappears because the two line-bundle cohomology groups in (4) vanish. Thus (3) equals the prescribed nonzero $\eta$.

The cone alternative in the ample-extension theorem has zero first-neighborhood class. To see this for the specified boundary, resolve its vertex by

$$
\mathbf P_X(\mathcal O_X\oplus L)\longrightarrow Y.
$$

An anticanonical divisor avoiding the vertex is a section of the projection to the cone base and projects isomorphically to that base. The projection therefore supplies a retraction of a neighborhood onto the boundary. Its conormal sequence splits. This also covers a boundary that is not initially written as the distinguished section.

Consequently (3) excludes the generalized-cone alternative. The [normal ample-extension theorem](ample-fourfold-extension.md) applies and gives

$$
K_Y\sim-X,
\qquad Y\text{ has canonical Gorenstein singularities}.
$$

Since $X$ is ample, $Y$ is Fano, proving the result. Its possible singularities away from $X$ are not removed by this argument.

## Consequence and limitation

The criterion can be used contrapositively. If a polarized strict Calabi–Yau threefold does not admit a nonconical normal ample fourfold extension and

$$
H^1(X,T_X\otimes L^{-1})\ne0,
$$

then

$$
H^1(X,\Omega_X^1\otimes L^k)\ne0
\quad\text{for at least one }k\ge2.
\tag{11}
$$

The same implication holds whenever the numerical data violate the established bounds for canonical Fano extensions. Thus (11) detects a necessary location for an obstruction outside the bounded extension class. It does not assert that every nonzero class in these groups is an actual obstruction.

The formal integration argument itself works for an initial class of weight $-m$, $m>0$, if the groups $H^1(X,\Omega_X^1\otimes L^{km})$ vanish for $k\ge2$: assign $t$ weight $m$. The theorem above is stated for weight $-1$ because then the nonzero class directly supplies the nonsplit first neighborhood and excludes the cone alternative without a higher-neighborhood argument.

Nothing here extracts a negative-weight direction from an unrestricted smoothing. Nothing here makes a nonzero negative tangent automatically unobstructed. The new input is the explicit vanishing in (1), and its output is an actual, potentially singular Fano extension.
