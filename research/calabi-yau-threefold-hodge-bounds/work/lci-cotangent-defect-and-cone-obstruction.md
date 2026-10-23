# The cotangent defect along a singular curve

Date: 2026-10-23. Status: a new local-duality calculation and its global obstruction consequences, pending separate mathematical review. The result identifies the difference between ordinary and reflexive differentials with the dual of the pure curve part of the local deformation sheaf. It gives an explicit conditional discriminant bound and a sufficient quadratic-zero criterion. It does not establish the remaining reflexive-cohomology estimates.

## Result

Let $Y$ be a normal integral projective local complete intersection threefold over $\mathbf C$, with $\omega_Y\simeq\mathcal O_Y$. Let $A$ be ample Cartier and assume $H^1(Y,A^n)=H^2(Y,A^n)=0$ for every integer $n$. Put

$$
\Omega=\Omega_Y^1,\qquad F=\Omega_Y^{[1]},\qquad
Q=F/\Omega,
\tag{1}
$$

and let $R=\bigoplus_{n\ge0}H^0(Y,A^n)$ be the full section ring. Write

$$
\mathcal T^1=\mathcal Ext_Y^1(\Omega,\mathcal O_Y),\qquad
P=\text{the maximal zero-dimensional subsheaf of }\mathcal T^1,
\qquad S=\mathcal T^1/P.
\tag{2}
$$

Then $Q$ is zero or a pure Cohen–Macaulay sheaf of dimension one, and there are canonical identifications

$$
\boxed{
P=\mathcal Ext_Y^1(F,\mathcal O_Y),\qquad
S=\mathcal Ext_Y^2(Q,\mathcal O_Y),\qquad
Q=\mathcal Ext_Y^2(S,\mathcal O_Y).
}
\tag{3}
$$

The sheaf $S$ retains the full scheme structure of the Jacobian curve; it is not replaced by a sheaf on its reduced support.

For $k>0$, the [Euler-contraction comparison](euler-contraction-cone-obstruction-duality.md#result) identifies

$$
T_R^2(-k)^*\simeq H^1(Y,\Omega(kA)),\qquad
T_R^1(-k)^*\simeq H^2(Y,\Omega(kA)).
\tag{4}
$$

Consequently, writing $\rho_k:H^0(F(kA))\to H^0(Q(kA))$ and $\lambda_k:H^1(F(kA))\to H^1(Q(kA))$, there are exact sequences

$$
\boxed{
0\longrightarrow\operatorname{coker}\rho_k
\longrightarrow T_R^2(-k)^*
\longrightarrow\ker\lambda_k
\longrightarrow0,
}
\tag{5}
$$

$$
\boxed{
0\longrightarrow\operatorname{coker}\lambda_k
\longrightarrow T_R^1(-k)^*
\longrightarrow H^2(Y,F(kA))
\longrightarrow0.
}
\tag{6}
$$

Thus the weight-$-8$ obstruction target has a curve contribution measured by the restriction of global reflexive differentials to $Q(8A)$, and a second contribution measured by $\ker\lambda_8$. Neither contribution is automatically zero.

## Local proof

A normal local complete intersection is generically smooth. In a local complete-intersection embedding, the conormal map is generically injective and its domain is locally free over an integral ring; hence it is injective. Thus $L_Y\simeq\Omega$ and $\Omega$ has local projective dimension at most one.

At a closed point of the threefold, this gives $\operatorname{depth}\Omega\ge2$. At a codimension-two point it gives depth at least one, and at codimension one the variety is smooth. Therefore $\Omega$ is torsion free and injects into its reflexive hull. The quotient $Q$ is supported in codimension at least two. Reflexivity gives depth at least two for $F$ at every closed point; see [Stacks, Tag 0AY6](https://stacks.math.columbia.edu/tag/0AY6). The depth lemma applied to

$$
0\longrightarrow\Omega\longrightarrow F\longrightarrow Q\longrightarrow0
\tag{7}
$$

shows that a nonzero stalk of $Q$ at a closed point has depth at least one. As its support has dimension at most one, $Q$ is pure and Cohen–Macaulay of dimension one. In particular isolated singular points make no contribution to $Q$.

Local duality over the Gorenstein local rings of $Y$ gives

$$
\mathcal Ext_Y^j(F,\mathcal O_Y)=0\quad(j\ge2),
\tag{8}
$$

and $\mathcal Ext_Y^1(F,\mathcal O_Y)$ is supported at finitely many points. At a codimension-two point a reflexive module is maximal Cohen–Macaulay, so its positive Ext groups vanish; at a closed point its depth at least two kills Ext in degrees two and three. The precise duality input is [Stacks, Theorem 47.18.3 and Lemma 47.18.4](https://stacks.math.columbia.edu/tag/0A81).

Because $Q$ is Cohen–Macaulay of codimension two, its only nonzero sheaf Ext into $\mathcal O_Y$ is in degree two. Applying sheaf Hom to (7) therefore gives

$$
0\longrightarrow\mathcal Ext_Y^1(F,\mathcal O_Y)
\longrightarrow\mathcal T^1
\longrightarrow\mathcal Ext_Y^2(Q,\mathcal O_Y)
\longrightarrow0.
\tag{9}
$$

The last term is again pure Cohen–Macaulay of dimension one. Hence the first term is precisely the maximal zero-dimensional subsheaf $P$. Cohen–Macaulay biduality gives the last isomorphism in (3). This proves all assertions without assuming that the singular curve is smooth or reduced.

## Global interpretation

Twist (7) by $A^k$ and take cohomology. Since $Q$ has dimension one, $H^2(Q(kA))=0$. The two consecutive parts of the resulting long exact sequence are exactly (5)–(6), after (4).

Duality for the one-dimensional Cohen–Macaulay sheaf $S$ also gives

$$
H^0(Y,Q(kA))^*\simeq H^1(Y,S(-kA)),\qquad
H^1(Y,Q(kA))^*\simeq H^0(Y,S(-kA)).
\tag{10}
$$

Thus the quotient $\operatorname{coker}\rho_k$ is dual to the part of the local curve obstruction group $H^1(S(-kA))$ that survives the global edge map. This explicitly retains the global restriction condition on a formal-neighborhood obstruction; one cannot replace (5) by the whole local $H^1$ group.

For a canonical $Y$ and a crepant resolution $f:X\to Y$, extension of reflexive differentials gives

$$
F=f_*\Omega_X^1.
\tag{11}
$$

If the resolution is semismall, let $M_1=R^1f_*\Omega_X^1$. The Leray sequence begins

$$
0\longrightarrow H^1(F(kA))
\longrightarrow H^1(X,\Omega_X^1(kH))
\longrightarrow H^0(M_1(kA))
\longrightarrow H^2(F(kA))
\longrightarrow H^2(X,\Omega_X^1(kH)),
\tag{12}
$$

where $H=f^*A$. The [semismall direct-image calculation](semismall-cotangent-direct-image.md) identifies the curve quotient of $M_1$ with finite pushforwards of $\mathcal O_{C_i}$. Equation (12) separates that exceptional contribution from $H^1(F(kA))$. In particular the known nonzero positive-twist tail of $H^1(X,\Omega_X^1(kH))$ does not by itself prove nonvanishing of the intrinsic target in (5), and removing that tail does not supply a bound for $H^1(F(kA))$ at a specified small twist.

## The A1 discriminant formula

Assume now that the positive-dimensional singular locus is one smooth curve $C$, with generic transverse $A_1$ singularity and only the simple $A_2$ enhancement points of the smooth conic-bundle model. Let $D$ be its reduced discriminant divisor. In this setting the [local deformation calculation](a1-discriminant-negative-weight-local-term.md) gives

$$
S=i_*L,\qquad L\simeq\omega_C^{\otimes2}(D),
\tag{13}
$$

where $i:C\hookrightarrow Y$. Finite duality for $i$, together with $\omega_Y\simeq\mathcal O_Y$, turns (3) into

$$
\boxed{Q\simeq i_*\bigl(\omega_C^{-1}(-D)\bigr).}
\tag{14}
$$

For completeness, the discriminant twist in (13) can be recovered intrinsically. Locally embed $Y$ as a hypersurface in a smooth fourfold, and let $N_C$ be the rank-three normal bundle of $C$ in that fourfold. If $L$ is the hypersurface normal line restricted to $C$, Calabi–Yau adjunction gives $L\simeq\omega_C^{-1}\det N_C$. The determinant of the quadratic normal form is a section of $L^3(\det N_C)^{-2}=L\omega_C^{-2}$; its simple zero divisor is $D$, giving (13). Formula (14) is independent of this local embedding.

Suppose further that $C\simeq\mathbf P^1$. Set

$$
a=\deg A|_C>0,\qquad N=\deg D,
\qquad b_k=h^1(Y,F(kA)),\qquad c_k=h^2(Y,F(kA)).
\tag{15}
$$

Then

$$
Q(kA)\simeq i_*\mathcal O_{\mathbf P^1}(ka+2-N),
$$

$$
h^0(Q(kA))=(ka+3-N)_+,\qquad
h^1(Q(kA))=(N-ka-3)_+,
\tag{16}
$$

where $(x)_+=\max(0,x)$. Consequently (5)–(6) give the exact dimension formulas

$$
\dim T_R^2(-k)
=(ka+3-N)_+-\operatorname{rank}\rho_k
+b_k-\operatorname{rank}\lambda_k,
\tag{17}
$$

$$
\dim T_R^1(-q)
=(N-qa-3)_+-\operatorname{rank}\lambda_q+c_q.
\tag{18}
$$

In particular,

$$
\dim T_R^2(-8)\le(8a+3-N)_++b_8,
\tag{19}
$$

$$
\dim T_R^1(-q)\ge(N-qa-3)_+-b_q+c_q.
\tag{20}
$$

The curve contribution to the obstruction bound decreases as the discriminant grows. Its disappearance leaves the reflexive term $b_8$, which is not controlled by this calculation.

## A quadratic-zero criterion and a conditional discriminant bound

In the birational finite-base branch, the [high-weight Koszul cancellation](finite-base-cone-high-weight-koszul-cancellation.md) gives $T_R^2(-m)=0$ for $m\ge10$. Thus a degree-$-4$ class has only its primary quadratic obstruction, in degree $-8$. Combining (19)–(20), the strict inequality

$$
\boxed{
(N-4a-3)_+-b_4+c_4
>(8a+3-N)_++b_8
}
\tag{21}
$$

forces a nonzero zero of the quadratic map $\operatorname{Sym}^2T_R^1(-4)\to T_R^2(-8)$. Indeed a homogeneous quadratic map from a complex vector space of dimension larger than the target dimension has a nonzero zero, by the height bound for its coordinate equations. Every higher obstruction has weight at most $-12$ and vanishes. The [higher-weight integration criterion](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) therefore gives the associated nonconical Fano extension under its stated geometric hypotheses.

For example, $b_8=0$ and $N\ge8a+3$ force the whole weight-$-8$ target to vanish; a nonzero degree-$-4$ tangent then suffices. Neither of those two hypotheses is asserted here.

There is a simpler consequence in weight $-5$. The same cutoff removes every obstruction of a degree-$-5$ class. On any branch where a nonconical Fano extension has already been excluded, the integration theorem therefore forces $T_R^1(-5)=0$. Equation (6) then yields both

$$
c_5=0,\qquad
H^1(Y,F(5A))\twoheadrightarrow H^1(Y,Q(5A)).
$$

Using (16), one obtains the explicit conditional bound

$$
\boxed{N\le5a+3+b_5.}
\tag{22}
$$

This reduces a discriminant bound to control of the degree $a$ and the single reflexive-cohomology dimension $b_5$. It is not an absolute discriminant bound, because neither quantity is bounded here.

## Euler-characteristic cancellation

Retain the one-curve $A_1$ model and assume its smooth crepant conic-bundle resolution is semismall, with one exceptional prime divisor. Let $P_1$ denote the zero-dimensional torsion in $R^1f_*\Omega_X^1$. The semismall direct-image theorem gives

$$
R^1f_*\Omega_X^1\simeq i_*\mathcal O_C\oplus P_1.
$$

Leray and (7) imply

$$
\chi(Y,\Omega(kA))
=\chi(X,\Omega_X^1(kH))
+\chi(C,A_C^k)+\operatorname{length}P_1
-\chi(C,\omega_C^{-1}(-D)\otimes A_C^k).
$$

The two terms linear in $k\deg A_C$ cancel. Hence

$$
\boxed{
\chi(Y,\Omega(kA))
=\chi(X,\Omega_X^1(kH))
+N+2g(C)-2+\operatorname{length}P_1.
}
\tag{23}
$$

For $C\simeq\mathbf P^1$, the correction is $N-2+\operatorname{length}P_1$, independent of $k$. Thus this local comparison places the discriminant contribution in the constant Euler-characteristic term. It does not produce a new bound from the coefficient linear in $k$, and it explains why a direct estimate using only the existing $c_2\cdot H$ coefficient misses this contribution.

The remaining problem is now explicit: estimate the reflexive terms $b_5$ and $b_8$, control the restriction maps in (17)–(18), or show that the particular quadratic obstruction vanishes. The local complete intersection condition and the Euler action alone do not supply those statements.
