# Double cover of a point blowup with no small successor

Research date: 2026-10-14. The deformation and cone calculations below are explicit. The extension to the full deformation class uses the previously established transport input named below; it does not follow from local completeness alone. The combined conclusion is pending independent review.

## Result

Put

\[
B=\operatorname{Bl}_p\mathbf P^3,
\qquad L=H-E,
\qquad -K_B=4H-2E=2(H+L),
\]

where $H$ pulls back a hyperplane and $E$ is the exceptional plane. Let

\[
\pi:Y\longrightarrow B
\]

be the double cover branched over a smooth divisor

\[
R\in|-2K_B|=|8H-4E|.
\]

Then $Y$ is a smooth strict Calabi–Yau threefold with

\[
\boxed{(h^{1,1},h^{2,1})(Y)=(2,132)},
\qquad
\boxed{\operatorname{Nef}(Y)=
\mathbf R_{\geq0}\pi^*H+\mathbf R_{\geq0}\pi^*L}.
\tag{1}
\]

The first boundary ray defines a divisorial contraction, and the second defines a genus-one fibration. Thus $Y$ has no nontrivial projective small contraction and no first projective flop.

Varying the smooth branch divisor is locally complete for the abstract deformations of $Y$. Applying the successor and birational-label transport theorems in [small-deformation-closure.md](small-deformation-closure.md) and [birational-deformation-transport.md](birational-deformation-transport.md), the entire smooth projective deformation class has no forward small-transition successor, even after arbitrary finite chains of projective flops and intervening smooth projective deformations.

## Deformation calculation

Write $M=-K_B$, so that $\pi_*\mathcal O_Y=\mathcal O_B\oplus M^{-1}=\mathcal O_B\oplus K_B$. The canonical-cover formula gives $K_Y\simeq\mathcal O_Y$. Since $B$ is rational, Serre duality gives $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$.

For a smooth double cover, the deck eigenspace decomposition is

\[
\pi_*T_Y\simeq T_B(-\log R)\oplus(T_B\otimes M^{-1}),
\tag{2}
\]

where the logarithmic tangent sheaf means derivations preserving the ideal of $R$. This is the decomposition in [Cynk–van Straten, §2, Propositions 2.1–2.2](https://arxiv.org/pdf/math/0303329); their notation for this same logarithmic tangent sheaf is $\Theta_B(\log R)$. Its defining sequence is

\[
0\longrightarrow T_B(-\log R)
\longrightarrow T_B
\longrightarrow\mathcal O_R(R)
\longrightarrow0.
\tag{3}
\]

Here

\[
H^1(T_B\otimes M^{-1})
=H^1(T_B\otimes K_B)
=H^1(\Omega_B^2)=0,
\tag{4}
\]

because a point blowup of $\mathbf P^3$ has diagonal Hodge structure. Moreover, $H^1(T_B)=0$. One can obtain this directly from the blowup formula in [Cynk–van Straten, §4, p. 5](https://arxiv.org/pdf/math/0303329): $H^1(T_{\mathbf P^3})=0$, and the evaluation map $H^0(T_{\mathbf P^3})\to T_p\mathbf P^3$ is surjective.

Taking cohomology of (2)–(3) therefore identifies the Kodaira–Spencer space with

\[
H^1(T_Y)
\simeq\operatorname{coker}\left(
H^0(T_B)\longrightarrow H^0(\mathcal O_R(R))
\right).
\tag{5}
\]

This is the actual Kodaira–Spencer map of branch variation, not only a dimension equality. The source $|-2K_B|_{\mathrm{sm}}$ is smooth, and the Calabi–Yau Kuranishi space is smooth by Bogomolov–Tian–Todorov. The surjective differential (5) makes its classifying map a local submersion. Hence every sufficiently small abstract deformation comes from varying $R$ on the fixed $B$.

The branch-space dimension is explicit:

\[
h^0(B,8H-4E)
=\binom{11}{3}-\binom{6}{3}=165-20=145.
\]

The twenty conditions require an octic to vanish to order at least four at $p$. The sequence for $R$ and $H^1(\mathcal O_B)=0$ give $h^0(\mathcal O_R(R))=144$. Also $h^0(T_B)=15-3=12$, the dimension of the stabilizer of a point in $\operatorname{PGL}_4$. There is no kernel in (5): $H^0(T_Y)=H^0(\Omega_Y^2)=0$. Consequently

\[
h^{2,1}(Y)=h^1(T_Y)=144-12=132.
\tag{6}
\]

## Topological calculation

The blowup satisfies

\[
e(B)=6,\qquad c_1(B)^3=56,\qquad c_1(B)c_2(B)=24.
\]

For $R=2c_1(B)$, adjunction gives

\[
\begin{aligned}
e(R)
&=R\bigl(c_2(B)-c_1(B)R+R^2\bigr)\\
&=2c_1(B)c_2(B)+4c_1(B)^3=272.
\end{aligned}
\]

Thus

\[
e(Y)=2e(B)-e(R)=-260.
\]

Together with (6), the strict Calabi–Yau Euler formula gives $h^{1,1}(Y)=2$. In particular, $\pi^*H$ and $\pi^*L$ span $N^1(Y)_{\mathbf R}$: they are independent because pullback by a finite surjective morphism is injective numerically.

## Cone and contraction

Both $H$ and $L$ are globally generated on $B$, hence their pullbacks are nef. To see that they generate the whole nef cone, use two kinds of actual curves.

* If $\ell\subset E\simeq\mathbf P^2$ is a line, any component of $\pi^{-1}(\ell)$ mapping onto $\ell$ has zero $\pi^*H$-degree and positive $\pi^*L$-degree.
* If $F\simeq\mathbf P^1$ is a fiber of the projection $q:B\to\mathbf P^2$ from $p$, any component of $\pi^{-1}(F)$ mapping onto $F$ has positive $\pi^*H$-degree and zero $\pi^*L$-degree.

Testing $a\pi^*H+b\pi^*L$ on these curves forces $a,b\geq0$, proving (1). Any class with both coefficients positive is ample, since $aH+bL$ is ample on $B$ and $\pi$ is finite.

The morphism defined by $\pi^*H$ has as its connected-fiber contraction the Stein factorization of

\[
Y\xrightarrow{\pi}B\longrightarrow\mathbf P^3.
\]

It is birational to its Stein target and contracts the divisor $\pi^{-1}(E)$ to a point (or to finitely many points if that divisor is reducible). Off this divisor the displayed map is finite, so this is a divisorial boundary, never a small one. For a general branch, $R\cap E$ is a smooth plane quartic and $\pi^{-1}(E)$ is a degree-two del Pezzo surface.

The other boundary gives $q\circ\pi:Y\to\mathbf P^2$. Since $(-2K_B)\cdot F=4$, its generic fiber is a connected double cover of $\mathbf P^1$ branched at four points, hence a smooth genus-one curve. Equivalently, connectedness follows from $q_*\pi_*\mathcal O_Y=\mathcal O_{\mathbf P^2}$, because $K_B|_F=\mathcal O_{\mathbf P^1}(-2)$.

There is no third boundary, and the zero face does not define a birational contraction. This excludes primitive and nonprimitive projective small contractions. Any nontrivial birational map to another smooth projective Calabi–Yau model would start with a projective flop; its required small contraction does not exist.

## Deformation-class consequence

The smooth branch locus is connected and locally complete by (5). Choose a representative sufficiently very general for both transport results cited above. The cone calculation applies to it and excludes every first small contraction and every first flop. The transport theorem for birational models then supplies no additional birational deformation-class label anywhere in this deformation class; the successor transport theorem supplies no small-transition successor label. Repeating deformations and flops cannot escape the class, and a forward small transition cannot start.

This last conclusion is conditional on those recorded transport results, whose proofs have not been re-audited here. In particular, no claim is made that the branch presentation itself continues along every global deformation path. The transported objects are birational and successor deformation-class labels, which is exactly the input needed for finite transition closure.
