# The Chern budget of an elliptic web

Author: Lacia. Date: 2026-10-16. Status: exact identities and the stated conditional specialization proved below; no unrestricted numerical bound is obtained.

## Result

The [cyclic example](primitive-isotrivial-cyclic-web.md) shows that a simply connected Picard-one Calabi–Yau threefold can have an isotrivial elliptic web. The present calculation identifies the additional quantities needed to exploit a small primitive \(c_2\)-degree.

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), and let \(H\) be an ample divisor. Write

\[
d=H^3,\qquad c=c_2(X)H.
\]

Let \(W\) and \(S\) be smooth projective varieties of dimension three and two, with morphisms

\[
f:W\longrightarrow X,\qquad q:W\longrightarrow S,
\]

where \(f\) is generically finite of degree \(N\), and the general connected fiber \(F\) of \(q\) is elliptic. Put

\[
L=f^*H,\qquad h=L\cdot F>0,\qquad
M=K_W-q^*K_S,
\]

and define the torsion sheaf

\[
Q=\operatorname{coker}(T_W\xrightarrow{df}f^*T_X).
\]

Then the following identity holds without flatness, a section, or a Weierstrass-model assumption:

\[
\boxed{
Nc
=h\left(c_2(S)-\frac12K_S^2\right)
+c_2(\Omega^1_{W/S})L
-\frac12M^2L
-\operatorname{ch}_2(Q)L.
}
\tag{1}
\]

Here \(c_2(S)\) is the Chern number, and all other products on the right are intersection numbers. Chern classes of the possibly non-locally-free relative cotangent sheaf are taken in the Grothendieck group of coherent sheaves on smooth \(W\).

For an isotrivial product cover \(E\times S\dashrightarrow X\), choose a resolution

\[
p:W\longrightarrow E\times S,\qquad q=\operatorname{pr}_S\circ p.
\]

Then \(M\) is exactly the exceptional discrepancy divisor of \(p\). Thus (1) applies to every such product cover, including the non-Galois case.

If \(H\) is globally generated, the same product resolution supplies a separate degree identity. Let

\[
A=p_*L\in\operatorname{Pic}(E\times S),\qquad
B=(\operatorname{pr}_S)_*(A^2)\in N^1(S).
\]

Then \(A\) is nef and

\[
\boxed{
Nd=\frac{3}{4h}B^2-\Delta,\qquad
\Delta\ge0.
}
\tag{2}
\]

The discrepancy \(\Delta=A^3-L^3\) measures the cubic loss from resolving the base ideal. Estimating \(d\) through (2) would require control of \(B^2/(hN)\). The condition \(c=12\) gives a signed equation in (1), and these identities presently supply no such control. This is a limitation of this Chern-budget route: in the primitive very ample low-Chern setting, the existing [Seshadri and jet-defect argument](primitive-seshadri-mobility.md) already makes a uniform bound on the degree of moving elliptic members sufficient for primitive-degree boundedness.

## Differential calculation

The generically invertible differential \(df\) is injective as a map of locally free sheaves. Therefore

\[
0\longrightarrow T_W\longrightarrow f^*T_X\longrightarrow Q\longrightarrow0
\]

is exact. Since \(c_1(T_X)=0\),

\[
\begin{aligned}
\operatorname{ch}_1(Q)&=K_W,\\
\operatorname{ch}_2(Q)
&=-f^*c_2(X)-\frac12K_W^2+c_2(W).
\end{aligned}
\]

Intersecting with \(L\) gives

\[
Nc=c_2(W)L-\frac12K_W^2L-\operatorname{ch}_2(Q)L.
\tag{3}
\]

The first equality records the ordinary ramification divisor. The second shows why that divisor alone does not determine the Chern correction.

The natural map \(q^*\Omega^1_S\to\Omega^1_W\) is generically injective, hence injective: its kernel would be a torsion subsheaf of a locally free sheaf. Thus

\[
0\longrightarrow q^*\Omega^1_S
\longrightarrow\Omega^1_W
\longrightarrow\Omega^1_{W/S}
\longrightarrow0
\]

is exact, even if \(\Omega^1_{W/S}\) has torsion. Its Chern classes satisfy

\[
c_1(\Omega^1_{W/S})=M,\qquad
c_2(W)=q^*c_2(S)+q^*K_S\,M+c_2(\Omega^1_{W/S}).
\tag{4}
\]

Substituting \(K_W=q^*K_S+M\) into (3) cancels the mixed term \(q^*K_S\,M\). Finally \(q_*L=h[S]\), so (4) proves (1).

For a resolution of \(E\times S\), the canonical divisor formula gives

\[
K_W=p^*K_{E\times S}+D_p=q^*K_S+D_p,
\]

where \(D_p\) is the effective exceptional discrepancy divisor. Hence \(M=D_p\), as asserted. Divisorial critical loci of \(q\), for example those produced by blowing up a point of the product, are retained inside \(c_2(\Omega^1_{W/S})\); they have not been discarded.

## Critical curve

There is a more geometric form of (1) when the relative differential has no divisorial torsion and its canonical map to the relative dualizing line bundle identifies it as

\[
\Omega^1_{W/S}\simeq I_Z\otimes\mathcal O_W(M),
\tag{5}
\]

for a subscheme \(Z\) of codimension at least two. Then

\[
c_2(\Omega^1_{W/S})=[Z]_1,
\]

where \([Z]_1\) is the effective one-dimensional fundamental cycle, including its scheme multiplicities. In particular,

\[
Nc
=h\left(c_2(S)-\frac12K_S^2\right)
+L[Z]_1-\frac12M^2L-\operatorname{ch}_2(Q)L.
\tag{6}
\]

The genuine critical-curve contribution \(L[Z]_1\) is nonnegative because \(L\) is nef. Hypothesis (5) holds, for example, for a flat family whose only singularities of the morphism are ordinary nodes with smooth discriminant: in local coordinates

\[
q(x,y,z)=(xy,z),
\]

the relative cotangent is generated by \(dx,dy\), with relation \(y\,dx+x\,dy=0\). Its map to the relative dualizing bundle has image the ideal \((x,y)\).

The general resolved product need not satisfy (5). Multiple fibers and exceptional divisors can introduce divisorial torsion. Equation (1), rather than (6), is the unconditional formula for that model.

Even in (6), positivity of \(L[Z]_1\) does not by itself bound \(c\) from below: the term \(\operatorname{ch}_2(Q)L\) is subtracted, and the base term has no general positive sign. Indeed,

\[
c_2(S)-\frac12K_S^2
=12\chi(\mathcal O_S)-\frac32K_S^2
=-\frac32\,\operatorname{sign}(S).
\tag{7}
\]

Thus it is zero for a product of two smooth curves and negative for a surface with positive signature. These observations concern the terms of the identity; they do not assert that an arbitrary such surface occurs as the base of a web on the target \(X\).

## Ramification correction

Knowing the first Chern class \(\operatorname{ch}_1(Q)=K_W\), the generic ramification indices, or their number does not determine \(\operatorname{ch}_2(Q)L\).

For illustration, under the additional clean local-cover hypotheses that ramification divisors \(R_i\) are disjoint and smooth, the map is finite near them, and its local forms are

\[
(z_1,z_2,z_3)\longmapsto(z_1^{e_i},z_2,z_3),
\]

the normal part of the differential gives in the Grothendieck group

\[
[Q]=\sum_i\left([\mathcal O_W(e_iR_i)]-[\mathcal O_W(R_i)]\right).
\]

Consequently

\[
\operatorname{ch}_2(Q)L
=\frac12\sum_i(e_i^2-1)\,R_i^2L.
\tag{8}
\]

Already this special formula involves self-intersections, not merely positive multiplicities of effective curves. In a general web, intersections and singularities of ramification divisors and non-finite exceptional loci introduce further codimension-two information. No sign or upper bound for their total contribution is proved here. In particular, replacing it by a count of branch components is unjustified.

## Weierstrass specialization

For a smooth total Weierstrass threefold \(q:W\to S\), write \(\sigma\) for its zero section and \(\lambda=c_1(\mathcal L)\) for its fundamental line bundle. Adjunction gives

\[
K_W=q^*(K_S+\lambda),\qquad
c_2(W)=q^*(c_2(S)+K_S\lambda+12\lambda^2)
+12\sigma q^*\lambda.
\tag{9}
\]

The ambient calculation is [Esole–Kang, §5.6, equations (5.15)–(5.16)](https://arxiv.org/pdf/1807.08755#page=23); its ambient hyperplane class restricts to \(3\sigma\), and \(\sigma^2=-\sigma q^*\lambda\). Put \(A_\sigma=L|_\sigma\). Equation (3) becomes

\[
Nc=h\left(c_2(S)-\frac12K_S^2+\frac{23}{2}\lambda^2\right)
+12\lambda A_\sigma-\operatorname{ch}_2(Q)L.
\tag{10}
\]

If additionally \(N^1(W)=q^*N^1(S)\oplus\mathbb R[\sigma]\), write \(L=h\sigma+q^*D\), so \(A_\sigma=D-h\lambda\). Direct multiplication gives

\[
Nd=h^3\lambda^2+3h^2\lambda A_\sigma+3hA_\sigma^2.
\tag{11}
\]

Equations (10) and (11) are exact in this subclass. Extra fiber-divisor or Mordell–Weil classes require additional terms. A resolution of a singular Weierstrass model also requires its actual Chern-class correction; none is silently set to zero.

For comparison, Grothendieck–Riemann–Roch for a flat genus-one family with \(q_*\mathcal O_W=\mathcal O_S\) and \(R^1q_*\mathcal O_W=\mathcal L^{-1}\) gives only

\[
q_*(K_W^2+c_2(W))=12\lambda.
\tag{12}
\]

This follows from the degree-one part of
\(q_*\operatorname{td}(W)=(1-e^{-\lambda})\operatorname{td}(S)\), also recorded in [Esole–Kang, §5.5](https://arxiv.org/pdf/1807.08755#page=21). It controls intersection with divisors pulled back from \(S\). It does not determine \(c_2(W)L\), because \(L\cdot F=h>0\). After a base change trivializes the isotrivial family birationally, a product model has \(\lambda=0\); the ramification and exceptional corrections in (1) remain.

## Product volume

Here is the proof of (2), which also identifies the remaining volume parameter.

**Lemma.** Let \(A\) be any line bundle on \(E\times S\) with degree \(h>0\) on the elliptic fiber. Then

\[
\left((\operatorname{pr}_S)_*A^2\right)^2
=\frac{4h}{3}A^3,\qquad
c_2(E\times S)A=h\,c_2(S).
\tag{13}
\]

Choose a degree-\(h\) line bundle \(A_E\) on \(E\). The restrictions of \(A\) define a morphism \(S\to\operatorname{Pic}^h(E)\). After a finite étale base change obtained from multiplication by \(h\) on \(E\), this morphism can be canceled by translating the elliptic coordinate by a morphism from the base. The see-saw principle then writes the resulting line bundle as

\[
A_E\boxtimes D
\]

for a line bundle \(D\) on the new base. Translation preserves the projection to the base. On this product,

\[
A^3=3hD^2,\qquad
(\operatorname{pr}_S)_*A^2=2hD,
\]

which proves the first identity after dividing by the degree of the base change. The second follows directly from \(c_2(E\times S)=\operatorname{pr}_S^*c_2(S)\).

Return to a rational product cover and suppose \(H\) is globally generated. Its pulled-back linear system on \(E\times S\) has no fixed divisor, and defines the line bundle \(A=p_*L\). Hence \(A\) is movable. In the preceding finite étale translation model, \(A_E\boxtimes D\) is still movable, so \(D\) has no fixed curve and is nef on the surface. Also \(A_E\) has positive degree and is nef. Thus \(A\) is nef, since nefness descends under a finite surjective map.

After resolving the base ideal, one has

\[
L=p^*A-F_{\mathrm{base}}
\]

with \(F_{\mathrm{base}}\) effective and exceptional. Both \(L\) and \(p^*A\) are nef, so

\[
\begin{aligned}
\Delta
&=(p^*A)^3-L^3\\
&=F_{\mathrm{base}}
\left((p^*A)^2+p^*A\,L+L^2\right)\ge0.
\end{aligned}
\]

Combining this with (13) and \(L^3=Nd\) proves (2).

If the chosen product cover restricts birationally onto its general elliptic member, \(h\) is exactly that member's \(H\)-degree. For an additional isogeny on the elliptic factor, \(h\) instead includes its degree; the formulas retain their stated meaning.

## Stability boundary

Picard-one tangent stability does not by itself control the subtracted term in (1). Here is the actual quotient calculation.

Assume \(H\) is globally generated and take a general smooth surface \(T\in|mL|\), with \(m\) sufficiently large. Choose it so that restriction of the differential sequence stays exact. Write \(R=K_W\), the effective ramification divisor, and set

\[
\gamma=RL^2,\qquad
\alpha=\operatorname{ch}_2(Q)L,\qquad
\beta=R^2L.
\]

The restriction \(Q_T\) has rank zero on \(T\). Surface Riemann–Roch and \(K_T=(R+mL)|_T\) give its actual Hilbert polynomial

\[
\chi(Q_T\otimes\mathcal O_T(kL))
=m\gamma k+m\alpha-\frac m2\beta-\frac{m^2}{2}\gamma.
\tag{14}
\]

When \(\gamma>0\), the constant coefficient of its reduced linear Hilbert polynomial is

\[
\frac{\alpha-\beta/2}{\gamma}-\frac m2.
\tag{15}
\]

This is the relevant quotient slope for a sheaf of dimension one; \(Q_T\) has no positive-rank bundle slope. If \(L|_T\) is merely nef and some components are contracted, even its leading coefficient can fail to detect those components.

By contrast, the image \(T_W|_T\subset f^*T_X|_T\) has the **same rank three** as the ambient bundle, with slope

\[
\mu_{L|_T}(T_W|_T)=-\frac m3\gamma,
\qquad
\mu_{L|_T}(f^*T_X|_T)=0.
\tag{16}
\]

Even granting semistability of the latter with the relevant polarization, its full-rank subsheaf has an allowed negative first Chern class. Saturating it gives the whole ambient bundle. The stability condition supplies no upper bound for the constant term (15).

There is an elementary comparison showing why no such upper bound follows from ambient stability alone. On any smooth polarized surface \((T,A_T)\), fix a stable rank-three bundle \(V\) with \(c_1(V)=0\), and fix a smooth curve \(C\). For a line bundle \(P\) on \(C\) of sufficiently large degree, a general homomorphism

\[
V|_C\longrightarrow P
\]

is surjective: the bundle \(V^*|_C\otimes P\) is globally generated, and a general section of this rank-three bundle on a curve has no zero. The elementary transform

\[
0\longrightarrow V_P\longrightarrow V
\longrightarrow i_*P\longrightarrow0
\]

has \(V_P\) locally free. For the fixed inclusion \(i:C\hookrightarrow T\),

\[
\begin{aligned}
c_1(i_*P)&=[C],&
\operatorname{ch}_2(i_*P)&=\deg P-\frac12C^2,\\
\mu_{A_T}(V_P)&=-\frac{C A_T}{3},&
c_2(V_P)&=c_2(V)+\deg P.
\end{aligned}
\tag{17}
\]

Thus the ambient stable bundle, support curve, generic quotient rank along that curve, and kernel slope can all remain fixed while the quotient's second Chern character tends to \(+\infty\). The corresponding reduced linear Hilbert constant is

\[
\frac{\deg P-\tfrac12(C^2+K_TC)}{CA_T},
\]

which also tends to \(+\infty\).

This is a comparison for vector-bundle quotients, not a realization of these sheaves as the differential of a cover. Any bound for the actual \(Q\) must use that additional differential and ramification geometry; tangent stability by itself does not provide it.

## Remaining inequality

For the primitive low-Chern case \(c=12\), equation (1) reads

\[
12N
=h\left(c_2(S)-\frac12K_S^2\right)
+c_2(\Omega^1_{W/S})L
-\frac12M^2L-\operatorname{ch}_2(Q)L.
\tag{18}
\]

For an argument confined to these Chern and volume equations, the missing controls are:

* A bound on the signed ramification and exceptional expression in (18), sufficient to convert the critical-fiber contribution into a lower bound for \(c\).
* A comparison between the base polarization \(B\) in (2) and the Chern or canonical data of \(S\), sufficient to bound \(B^2/(hN)\).

Neither control has been derived from these identities using isotriviality and étaleness along the entire general member. Finite base changes multiply \(N\) and \(B^2\) by the same degree, so the relevant normalized volume does not change; an unbounded choice of parameter cover is not itself the obstruction.

This does not add an independent obstacle once a uniform elliptic-degree bound is available in the target primitive very ample \(c_2H=12\) branch. There the retained [Seshadri argument](primitive-seshadri-mobility.md) gives

\[
\varepsilon(H;\text{very general point})\le h,\qquad k_0\le h+1,
\]

and the existing first-defect bound yields a bound on \(H^3\). The [closed ALE quotient note](primitive-closed-ale-quotient.md) explains one conditional source of bounded-degree moving elliptic curves. The present calculation seeks to obtain the needed numerical control from a general web; it has not done so.

No example with primitive \(c_2H=12\) is constructed here, and no such web is excluded. The progress is an unconditional quantitative identity for every resolved product cover, together with its actual degree parameter and the precise second-order ramification term that a future positivity argument must control.
