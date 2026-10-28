# Direct Picard control from the actual small ample model

Date: 2026-10-28. Assigned baseline: `b151f8f`. Status: new construction and direct cohomological bound, with the full argument below; pending separate mathematical review. The estimate applies to the entire high-volume residual nef minimum, including the source classes represented by non-Cartier divisors on its small target. It retains an explicit dependence on the minimum volume and does not use the unadopted October middle-Hodge assertion.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold, and let $H$ be its actual nef representative of the minimum positive integral movable volume in the nonfibred class. Put

$$
V=H^3,\qquad c=c_2(X)H,\qquad \rho=\rho(X)=h^{1,1}(X).
$$

Exclude the inherited alternative $h^{1,1}(X)+h^{2,1}(X)\le42$, and assume $V\ge168^4$. The [small-model theorem](nef-model-hodge-transfer.md) then gives

$$
f:X\longrightarrow Y,\qquad H=f^*A,
\tag{1}
$$

where $f$ is small and crepant, $Y$ is projective with isolated terminal Gorenstein singularities and $K_Y\simeq\mathcal O_Y$, and $A$ is an ample Cartier divisor.

Define

$$
\begin{gathered}
m=\lfloor V^{1/4}\rfloor,\qquad
D_m=m(m+1)(m+2),\qquad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor,\\
k=m-2,\qquad q=1536.
\end{gathered}
\tag{2}
$$

**Theorem.** On the blowup $W$ of $N$ actual very general points of $X$, there is a smooth connected surface $S$ with

$$
\boxed{
\rho+N\le\frac{e(S)-2}{2}
=\frac{q^3(V-Nk^3)+2q^2Nk^2+qc-2}{2}.
}
\tag{3}
$$

In particular, the existing residual feedback $c<48V^{3/4}-36$ implies

$$
\boxed{
\rho+N<\bigl(5q^3+q^2+24q\bigr)V^{3/4}-18q-1,
}
\tag{4}
$$

and therefore

$$
\boxed{
h^{1,1}(X)<18\,121\,789\,440\,V^{3/4}.
}
\tag{5}
$$

The constant is deliberately coarse. The conclusion is a direct sublinear bound for the full source Picard number, rather than a bound for the Cartier rank of $Y$. No torsion-freeness assumption on integral cohomology or on the fundamental group is needed.

Combining this new estimate with the already established [intrinsic Chern inequality on the same small model](small-model-chern-bound.md#result) gives the full Hodge-sum corollary

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)
<36\,243\,581\,184\,V^{3/4}.
}
\tag{5a}
$$

This constant is asserted only in the displayed high-volume residual scope. The existing bounded alternatives are not assigned this numerical constant.

The proof of (3) needs only the small ample presentation (1) and the point-nefness statement (6) below; the minimum-selector and high-volume assumptions are used to produce those hypotheses and the final numerical estimate. The construction also applies when $f$ is an isomorphism.

## The actual point construction on the singular target

Use the established stronger multipoint estimate from [crepant-volume-recovery.md, “Nefness of the actual point divisor”](crepant-volume-recovery.md#nefness-of-the-actual-point-divisor). It applies to the reserve $36$ in (2) and $m\ge27$. Choose the points in the open locus where $f$ is an isomorphism and blow up the corresponding tuples on both models:

$$
\begin{array}{ccc}
W=\operatorname{Bl}_QX&\xrightarrow{h}&Z=\operatorname{Bl}_{f(Q)}Y\\
\pi\downarrow&&\downarrow\beta\\
X&\xrightarrow{f}&Y.
\end{array}
$$

The square is the actual base change because the centres lie in the isomorphism locus. Write $E_i$ for the exceptional planes on either model. The inherited estimate is

$$
\boxed{P_W=\pi^*H-m\sum_iE_i\ \text{nef and big}.}
\tag{6}
$$

To recall its precise numerical scope, $N\ge m-3$ follows from

$$
(m-3)D_m=m^4-7m^2-6m\le V-36.
$$

The two terms of the recorded multipoint Seshadri lower bound are at least $m$, since $V\ge27m^3$ and

$$
\frac VN\left(1-\frac1N\right)^2
\ge D_m\left(\frac{m-4}{m-3}\right)^2>m^3.
$$

The last strict inequality is equivalent to

$$
m^3-15m^2+32m+32>0,
$$

which holds for $m\ge27$. Moreover $V-Nm^3>0$. This is the inherited positivity theorem applied to the actual source and actual point tuple; it is not a conclusion from a dimension count of jets.

The morphism $h$ is small, crepant and an isomorphism over the smooth locus of $Z$. The variety $Z$ remains terminal and Gorenstein, with only the isolated singularities inherited from $Y$. Its canonical divisor is

$$
K_Z=2\sum_iE_i,\qquad K_W=h^*K_Z=2\sum_iE_i.
\tag{7}
$$

The Cartier divisor

$$
P_Z=\beta^*A-m\sum_iE_i
$$

pulls back to $P_W$, and hence is nef. Its cube is positive, so it is big. Set

$$
\boxed{
D_Z=P_Z+K_Z=\beta^*A-k\sum_iE_i,\qquad
D_W=h^*D_Z=\pi^*H-k\sum_iE_i.
}
\tag{8}
$$

Here $D_Z$ is **ample**, although $D_W$ need only be nef-big. Indeed, $A$ is ample and $k=m-2<m$ is strictly below the proven multipoint nef threshold. More explicitly, for a sufficiently small positive rational $\epsilon$, the divisor $\beta^*A-\epsilon\sum E_i$ is ample. The divisor $D_Z$ is a convex combination with positive ample coefficient of this divisor and the nef $P_Z$. Thus it is ample. We also have the exact adjoint identity

$$
D_Z-K_Z=P_Z\quad\text{nef and big}.
\tag{9}
$$

There is no claim that $P_Z$ or $D_Z$ is generated in degree one. There is also no replacement of the original $H$ by an unspecified polarization on $Y$.

## A generated even divisor is enough

Apply [Fujino, *Effective base point free theorem for log canonical pairs—Kollár type theorem*, Theorem 1.1 and Remark 1.2, printed p. 475](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1) to $(Z,0)$, the Cartier divisor $D_Z$, and parameter $a=1$. The pair is terminal and hence klt. In the absence of log canonical centres, the required log-bigness is precisely the bigness in (9). The theorem supplies

$$
\boxed{M_Z=qD_Z\ \text{globally generated and ample},
\qquad q=2^4\,4!\,(1+3)=1536.}
\tag{10}
$$

Choose a general member $S_Z\in|M_Z|$. It avoids the finite singular locus and is smooth by Bertini. It is connected: for example, pull back to $W$ and use nef-big vanishing and Serre duality in the restriction sequence. Identify it with

$$
S=h^{-1}(S_Z)\subset W,\qquad
M=h^*M_Z=qD_W.
\tag{11}
$$

The complement $U=Z\setminus S_Z$ is affine. Indeed, a sufficiently large multiple of the ample $M_Z$ is very ample, and the same complement is the complement of the hyperplane defined by the corresponding power of the section of $S_Z$.

Thus a generated ample multiple, rather than a very ample multiple, suffices. The factor $6144$ used for normal generation in other routes is unnecessary here. The even integer $q=1536$ will supply the additional cohomological improvement below.

## Restriction of all source classes

The following argument works with either $\mathbf Q$ or $\mathbf F_2$ coefficients. For a coefficient field $\mathbb F$, put

$$
\mathcal P=Rh_*\mathbb F_W[3].
\tag{12}
$$

This complex is perverse. Away from finitely many points it is the shifted constant sheaf in degree $-3$. Fibres above those points have complex dimension at most one; their additional cohomology is supported at points and can occur only in degrees $-2$ and $-1$. These dimensions satisfy the perverse support inequalities. Proper pushforward and the Verdier self-duality of the shifted constant sheaf on smooth $W$ give the cosupport inequalities. This verifies perversity over $\mathbf F_2$ directly and does not invoke a decomposition theorem with those coefficients.

Let $j:U\hookrightarrow Z$ and $i:S_Z\hookrightarrow Z$. Since $h$ is an isomorphism near $S_Z$,

$$
i^*\mathcal P=\mathbb F_S[3].
$$

Artin vanishing gives $H_c^r(U,j^*\mathcal P)=0$ for $r<0$. The coefficient scope and the required compact-support statement are explicit in [de Cataldo–Migliorini, *The perverse filtration and the Lefschetz hyperplane theorem*, §2 and Theorem 5.1.1, printed p. 11](https://arxiv.org/pdf/0805.4634v2#page=11). Apply this vanishing to the localization triangle

$$
j_!j^*\mathcal P\longrightarrow\mathcal P\longrightarrow i_*i^*\mathcal P.
$$

At degrees $-2$ and $-1$ it gives the actual restriction maps

$$
\boxed{
H^1(W,\mathbb F)\xrightarrow{\sim}H^1(S,\mathbb F),
\qquad
H^2(W,\mathbb F)\hookrightarrow H^2(S,\mathbb F).
}
\tag{13}
$$

Over $\mathbf Q$, the first map shows $b_1(S)=0$, because point blowups preserve $b_1(X)=0$. In particular $q(S)=0$. The second map includes all of $H^2(W)$, not merely the image of ordinary cohomology of $Z$. Consequently it does not lose the source classes corresponding to the class-group defect of the small target.

## The even-class improvement and torsion cancellation

Now use $\mathbb F=\mathbf F_2$. Because $M=qD_W$ with $q$ even, $c_1(M)$ vanishes modulo two. For $\alpha,\gamma\in H^2(W,\mathbf F_2)$, the projection formula gives

$$
\int_S\alpha|_S\,\gamma|_S
=\int_W\alpha\gamma\,c_1(M)=0.
\tag{14}
$$

The injection in (13) therefore has totally isotropic image in the nondegenerate Poincaré pairing on $H^2(S,\mathbf F_2)$. Hence

$$
2\dim_{\mathbf F_2}H^2(W,\mathbf F_2)
\le\dim_{\mathbf F_2}H^2(S,\mathbf F_2).
\tag{15}
$$

It is necessary to keep track of torsion before converting (15) into a rational Betti bound. Put

$$
t=\dim_{\mathbf F_2}H^1(W,\mathbf F_2)
=\dim_{\mathbf F_2}H^1(S,\mathbf F_2),
\tag{16}
$$

using (13). Since $b_1(W)=0$, the integral group $H_1(W,\mathbf Z)$ is finite. The universal coefficient theorem in degree two contributes an $\operatorname{Ext}(H_1(W,\mathbf Z),\mathbf F_2)$ summand of dimension $t$, while the free part of $H_2(W,\mathbf Z)$ contributes $b_2(W)$. Thus

$$
\dim H^2(W,\mathbf F_2)\ge b_2(W)+t.
\tag{17}
$$

On the connected smooth projective surface $S$, Poincaré duality gives mod-two Betti numbers $b_0=b_4=1$ and $b_1=b_3=t$. Euler characteristic is independent of the coefficient field. Since the rational $b_1(S)$ and $b_3(S)$ vanish, it follows that

$$
\dim H^2(S,\mathbf F_2)=e(S)-2+2t=b_2(S)+2t.
\tag{18}
$$

Substitute (17)–(18) into (15). The torsion terms cancel, giving

$$
\boxed{2b_2(W)\le b_2(S)=e(S)-2.}
\tag{19}
$$

The smooth point-blowup formula gives $b_2(W)=h^{1,1}(X)+N$. This proves the first inequality in (3) without assuming that either integral cohomology group is torsion-free.

## Exact adjunction and the sublinear estimate

The Chern class formula for a smooth divisor in a smooth threefold gives

$$
e(S)=M^3+K_WM^2+c_2(W)M.
\tag{20}
$$

In the actual point blowup, $E_i^3=1$, different exceptional planes are disjoint, and $\pi^*H|_{E_i}$ is trivial. Also $c_2(W)E_i=0$: on $E_i\simeq\mathbf P^2$, the tangent-normal sequence has $c_2(T\mathbf P^2)+c_1(T\mathbf P^2)c_1(\mathcal O(-1))=3-3=0$. Pairing $c_2(W)$ with a pullback divisor gives its original pairing on $X$. Consequently,

$$
\boxed{
\begin{aligned}
M^3&=q^3(V-Nk^3),\\
K_WM^2&=2q^2Nk^2,\\
c_2(W)M&=qc.
\end{aligned}}
\tag{21}
$$

Equations (19)–(21) prove the exact formula (3).

For the numerical estimate, put $x=V^{1/4}$, so $m\le x<m+1$. The floor in (2) gives

$$
\frac{V-Nk^3}{x^3}
\le x\frac{D_m-k^3}{D_m}
+\frac{k^3}{x^3}\left(1+\frac{36}{D_m}\right).
$$

Since

$$
D_m-(m-2)^3=9m^2-10m+8\le9m^2,
$$

we obtain

$$
\boxed{
0<V-Nk^3<10V^{3/4}.}
\tag{22}
$$

Indeed the displayed ratio is less than $9m/(m+2)+1+36/D_m<10$. The other point contribution satisfies

$$
\frac{Nk^2}{x^3}
\le\frac{xk^2}{D_m}
<\frac{(m-2)^2}{m(m+2)}<1,
$$

so

$$
\boxed{Nk^2<V^{3/4}.}
\tag{23}
$$

Finally insert (22)–(23) and the inherited $c<48V^{3/4}-36$ into (3). This gives (4), and

$$
5\cdot1536^3+1536^2+24\cdot1536
=18\,121\,789\,440
$$

gives (5).

## Full Hodge-sum corollary on the same model

The already frozen [small-model Chern theorem, equation (9)](small-model-chern-bound.md#result) applies to the same $f:X\to Y$ and the same ample Cartier $A$ in (1). It uses the very ample multiple $16A$ and proves

$$
e(X)+96c\ge0.
$$

Its hypotheses are exactly the projective small crepant resolution, isolated terminal Gorenstein target, smooth strict Calabi–Yau source, and ample Cartier selector already present here. There is no new change of polarization or volume variable. Since $e(X)=2(h^{1,1}(X)-h^{2,1}(X))$, this gives

$$
h^{2,1}(X)\le\rho+48c.
$$

Combine it with (3), writing $s(X)=h^{1,1}(X)+h^{2,1}(X)$. The exact new consequence is

$$
\boxed{
s(X)\le q^3(V-Nk^3)+2q^2Nk^2+(q+48)c-2N-2.
}
\tag{24}
$$

The nonnegative local and refined terms retained in the cited Chern theorem would only improve this bound. Equations (4) and $c<48V^{3/4}-36$ yield

$$
\boxed{
s(X)<(2C+2304)V^{3/4}-2N-57\,026,
\qquad C=18\,121\,789\,440.
}
\tag{25}
$$

Thus $2C+2304=36\,243\,581\,184$ proves (5a). This is a new combination of the direct source Picard estimate with the previously established intrinsic Chern inequality. It uses neither the unadopted October middle-Hodge assertion nor a new audit of that intrinsic theorem.

## Scope of the production

The surface $S$ is an actual generated divisor on the point blowup of the actual small ample model. Its cohomology receives the entire source $H^2$, and the even-class argument strengthens the ordinary Hodge-type restriction estimate to half the surface's second Betti number. The high-volume nef selector is therefore covered at arbitrary Picard rank; no ample minimum on a smooth flop model is assumed.

The combined estimate implies $s(X)/V\to0$ along any hypothetical residual sequence with $V\to\infty$. The $h^{2,1}$ estimate comes from the inherited intrinsic Chern theorem; weak Lefschetz in (13) gives no injection of $H^3(W)$ into the surface cohomology. No step bounds $V$ or produces an absolute Hodge bound. The result is a completed sublinear estimate for the full Hodge sum on the stated high-volume residual class, with the minimum volume still an explicit parameter. The unrestricted Hodge-bound proposition remains unresolved.
