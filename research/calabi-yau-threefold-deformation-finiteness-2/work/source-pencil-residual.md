# A fixed tangent curve with a residual correction

Date: 2026-10-28. Status: new reductions in the actual ideal-kernel sector, awaiting independent review. This continuation treats a smooth integral support with a nonempty residual curve. It leaves all frozen notes unchanged. The zero-Hessian case meeting the residual intersection remains explicit below.

## Scope and result

Retain the bounded parameter pair \((Y,H)\), the actual equivalence, and the ordinary smooth integral transposed curves of class \(\gamma\), degree \(d=H\gamma\le K\), and polynomial \(dn-b\), with \(1\le b\le49\). Let \(S\subset Y\) be the **full smooth integral** divisorial fiber at a noncommon source point. First assume that the nonempty residual locally complete-intersection curve \(C\) has no component in \(S\), and that the actual tangent system is nonzero. Put

\[
Z=C\cap S,\qquad \ell=\operatorname{length}Z=SC,
\qquad A=M+F,\qquad a=HA\le K,
\tag{P1}
\]

where \(A\) is an actual Cartier tangent limit, \(F\) the full fixed divisor of the actual tangent subsystem, and \(M\) its moving divisor. The actual identities are

\[
\lambda=K_S+A\text{ nef},\quad
\lambda A=2b_A,\quad b_A=-\chi(\mathcal O_A)\in[0,b],
\quad HA+HC=d,
\quad S\gamma=2b_A-A^2+\ell.
\tag{P2}
\]

After discarding the already bounded case where the complete \(|A|\) has surface image, the [residual Ext argument](source-conductor-tangent.md#a-proper-residual-intersection-has-bounded-length) gives \(\ell\le K+2\).

**Proper-residual reduction.** Suppose \(M\ne0\). If \(M^2>0\), then \(H^2S\le K^2\). Otherwise \(M^2=0\), and its moving subsystem is a free pencil. Every negative fixed-component contribution is uniformly bounded except possibly a component satisfying all of the following:

* \(R\simeq\mathbf P^1\) has coefficient one in \(F\).
* \(R\) is horizontal for the free moving pencil, with \(MR\in\{1,2\}\).
* \(R\) meets \(Z\).
* The intrinsic parameter discriminant Hessian on \(R\) is zero.

Thus, if no such component occurs, all supports and actual point objects in this proper-residual sector are bounded. This includes the sector in which every horizontal coefficient-one rational fixed component avoids \(Z\). It allows disconnected \(A\), zero tangent charge \(b_A\), and nonempty \(C\). No nef-big assumption on \(\lambda\) is needed for this reduction.

The separate possibility \(M=0\) forces \(b_A=0\). It is not covered by the free-pencil conclusion. The finite residual intersection does not by itself supply a lower bound for the self-intersection of a horizontal zero-Hessian component or of this zero-charge fixed system.

## The fixed-component identity survives the residual points

Let \(R\) be a reduced integral fixed component. Away from the finite set \(Z\), the residual pair is unimodular. Vanishing of every tangent determinant on \(R\) therefore makes the source gradient have rank at most one. This closed rank condition extends across \(Z\cap R\). Every original curve is nodal, so the rank is exactly one everywhere on \(R\).

The gradient kernel and image are line subbundles on the reduced curve. Its node tangent plane is a rank-two subbundle of the trivial source tangent bundle, and the source quadratic form is nondegenerate at every point. Taking its determinant gives

\[
\lambda^{\otimes2}|_R\simeq\mathcal O_R,
\qquad \lambda R=0.
\tag{P3}
\]

This calculation uses the kernel of the source gradient itself. It does not identify that kernel with the restricted torsion line at the residual points.

Write \(F=\sum_i n_iR_i\), \(e_i=HR_i\), and \(B_i=A-n_iR_i\). Since \(S\) is smooth, all these curves are Cartier. Adjunction and (P3) give

\[
(n_i-1)(-R_i^2)=2p_a(R_i)-2+B_iR_i.
\tag{P4}
\]

For \(n_i\ge2\), the projective genus bound and the intersection-degree bound for distinct curves imply

\[
2p_a(R_i)-2\le e_i^2-3e_i,
\qquad B_iR_i\le e_i(a-n_ie_i).
\]

Summing only the negative self-intersections therefore gives

\[
\sum_{n_i\ge2}n_i^2(-R_i^2)_+
\le2a(a-3)_+.
\tag{P5}
\]

No bigness of \(\lambda\) is required: positive self-intersections can simply be omitted from this lower-bound calculation.

For \(n_i=1\), equation (P4) gives

\[
p_a(R_i)\le1,
\qquad (A-R_i)R_i=2-2p_a(R_i).
\tag{P6}
\]

If \(p_a(R_i)=0\), the curve is smooth rational and the intersection in (P6) equals two. If \(p_a(R_i)=1\), that intersection is zero. In particular \(MR_i=0\), regardless of whether \(A\) is connected.

The actual flat limit is \(\Gamma=A\cup C\), with \(A\cap C=Z\), and it is connected. This does not make \(A\) connected. In fact each connected component of \(A\) must meet \(Z\), so there are at most \(\ell\) such components. The argument above avoids using connectedness to exclude a genus-one fixed component; it treats that component as vertical instead.

## The moving and vertical part

If \(M^2>0\), Hodge index gives \(H^2S\le(HM)^2/M^2\le a^2\). Assume \(M\ne0\) and \(M^2=0\). Two general moving members have no common component and total intersection zero. The moving subsystem is therefore basepoint-free, and Stein factorization gives

\[
f:S\longrightarrow B,\qquad
M=f^*L,
\qquad m=\deg L\ge1.
\tag{P7}
\]

Every fixed component with \(MR=0\), including the arithmetic-genus-one case of (P6), lies in a full fiber \(G\) of degree \(HG=HM/m\). If its coefficient in \(G\) is \(r\), then

\[
0=GR=rR^2+(G-rR)R.
\]

Projective intersection bounds yield \((-R^2)_+\le(HR)(HG)\). Summing over coefficient-one vertical fixed components gives

\[
\sum_{R\text{ vertical},\ n_R=1}(-R^2)_+
\le\frac{HM}{m}\,H(F_{\mathrm{vert,red}})
\le\frac{a^2}{4}.
\tag{P8}
\]

This includes singular arithmetic-genus-one curves and multiple full fibers. A coefficient-one horizontal fixed component must consequently be smooth rational. Since \((A-R)R=2\), its moving degree is one or two.

## The exact finite correction to the smoothing line

Let \(R\simeq\mathbf P^1\) be a coefficient-one fixed component. Let \(E\) be the rank-two restricted incidence conormal bundle on \(S\). At the residual intersection the conormal sequence has quotient \(I_Z(-S)\), rather than a line bundle. Define the effective divisor on \(R\)

\[
D_R=V((a,b)\mathcal O_R),
\qquad \delta_R=\deg D_R\le\ell,
\tag{P9}
\]

using the residual pair from \((ha,hb)\). The inequality follows from the quotient \(\mathcal O_Z\twoheadrightarrow\mathcal O_R/(a,b)\mathcal O_R\).

The canonical torsion map \(\mathcal O_R(-A)\to E|_R\) is locally the column \((-b,a)\). It factors into the kernel line \(K_R\) of the rank-one source gradient. Since a local generator of that kernel is unimodular in \(E|_R\), its zero divisor is exactly \(D_R\). Hence

\[
K_R\simeq\mathcal O_R(-A+D_R),
\qquad
G_R\simeq\mathcal O_R(-S-D_R),
\tag{P10}
\]

where \(G_R\) is the gradient image. The source node plane and smoothing line are therefore

\[
P_R=\ker\bigl(T_xX\otimes\mathcal O_R
\twoheadrightarrow\mathcal O_R(S+D_R)\bigr),
\qquad
\mathcal T_R^1=K_R^{-1}
\simeq\mathcal O_R(A-D_R).
\tag{P11}
\]

The map is surjective because the gradient has rank one everywhere. The source node quadratic form is nondegenerate with target \(\mathcal T_R^1\).

The intrinsic nodal critical value has zero first normal jet along \(R\). It has this property on \(R\setminus Z\) by the residual-free local calculation, and its first jet is a section of the vector bundle \(N_{R/Y}^{\vee}\otimes\mathcal T_R^1\); vanishing on the dense open set makes it zero everywhere. Its second jet consequently glues to a regular map

\[
q_Y:\operatorname{Sym}^2N_{R/Y}
\longrightarrow\mathcal O_R(A-D_R).
\tag{P12}
\]

There is no pole in (P12). The finite correction changes the target line; retaining the old target \(\mathcal O_R(A)\) as an equality would lose that correction. The construction is the intrinsic node-deformation construction in [the parameter-Hessian note](source-fixed-tangent-hessian.md#the-two-different-hessian), applied to the actual gradient kernel (P10).

## The nonzero Hessian remains sufficient

For this rational \(R\), equation (P3) and adjunction give \(AR=R^2+2\). In a common embedding \(Y\subset\mathbf P^N\), the ambient normal-bundle estimate from the fixed-tangent proof gives a smallest splitting degree of \(N_{R/Y}\) at least \(-(N+1)HR\). Therefore a nonzero map (P12) implies

\[
R^2+2-\delta_R\ge-2(N+1)HR,
\qquad
(-R^2)_+\le2(N+1)HR+2.
\tag{P13}
\]

The residual correction improves this numerical implication; it does not weaken it.

If \(R\cap Z=\varnothing\), the neighborhood of the complete projective curve \(R\) is residual-free. Every step of the [zero-Hessian lemma](source-fixed-tangent-hessian.md#the-zero-hessian-implication) is then valid there, and gives

\[
q_Y=0\Longrightarrow MR=0.
\tag{P14}
\]

Thus a horizontal coefficient-one component disjoint from \(Z\) has nonzero Hessian. The lemma is not applied across \(D_R\) by assertion: its normalized divided gradient must then be compared with the corrected plane and target in (P11).

If every horizontal coefficient-one rational fixed component has nonzero Hessian, summing (P5), (P8), and (P13) gives

\[
A^2\ge F^2\ge-B(a),
\qquad
B(a)=2a(a-3)_++\frac{a^2}{4}+2(N+2)a.
\tag{P15}
\]

The [normal nef shift](source-normal-residual.md#conversion-to-support-degree), valid here because \(S\) is smooth, gives

\[
H^2S+3H^3
\le18d^2\bigl(3d+2b_A-A^2+\ell\bigr).
\tag{P16}
\]

Outside the already bounded complete-system case, \(\ell\le K+2\). Equations (P15)–(P16) prove the stated boundedness conclusion, for example with

\[
H^2S\le\max\!\left\{
K^2,\ 18K^2\bigl(3K+2b+K+2+B(K)\bigr)
\right\}.
\tag{P17}
\]

The full support-degree criterion then bounds the actual point objects.

## What the finite correction has not yet proved

When \(q_Y=0\) and \(R\) meets \(Z\), the corrected calculation in [the discriminant continuation](source-pencil-discriminant.md#the-exact-finite-obstruction-on-a-horizontal-rational-component), equations (J26)–(J29), gives an exact finite defect. The divided tangent quotient is \(J=\mathcal O_R(M)\). Its restriction to the source node plane loses a zero divisor \(E\le D_R\), and the other isotropic branch gives a subline \(J(-E)\) of the trivial source tangent bundle. Hence

\[
q_Y=0,\ MR>0
\quad\Longrightarrow\quad
1\le MR\le\min\{2,\delta_R\}.
\tag{P14a}
\]

If \(\delta_R=1\), this forces \(MR=1\), \(E=D_R\), and a constant other node tangent line in \(T_xX\). These conclusions do not bound \(R^2\): the dangerous horizontal cases already have moving degree at most two. One still needs actual verticality, a further map controlling \(R^2\), or a uniformly bounded nonzero higher normal jet. The finite length \(\delta_R\le\ell\le K+2\) does not supply one of these conclusions by itself.

If \(M=0\), all components of \(A\) are fixed, and (P3) gives \(\lambda A=0\), hence \(b_A=0\). Conversely positive \(b_A\) forces \(M\ne0\) in this proper-residual setting. The fully fixed zero-charge case has no free moving pencil with which to declare a component vertical; it is a separate remaining case. Neither connectedness of \(\Gamma\) nor a nef-big assumption on \(\lambda\) has been silently inserted to remove it.

## A stronger contained-Cartier numerical reduction

There is a separate improvement when the **whole** residual curve \(C\subset S\) is effective Cartier on a normal integral full support, as in [source-contained-cartier.md](source-contained-cartier.md). This does not assume that every contained ambient locally complete-intersection curve is Cartier on \(S\).

Retain its notation \(D=A-C\), \(b_C=SC-\chi(\mathcal O_C)\), and the proved identities

\[
2SC=DC,\quad
SC\le\frac{K^2}{16},\quad
b=b_A+b_C,\quad 0\le b_C\le b_A.
\tag{P18}
\]

Adjunction on \(C\) gives one more exact identity:

\[
SC+C^2=-2\chi(\mathcal O_C)
\quad\Longrightarrow\quad
\boxed{C^2=2b_C-3SC.}
\tag{P19}
\]

Since \(C\le A\), one has \(HC\le d/2\le K/2\). Hodge index and (P19) therefore give a lower bound for \(SC\) independent of \(A^2\):

\[
SC\ge\frac{2b_C-(HC)^2}{3}
\ge-\frac{K^2}{12}.
\tag{P20}
\]

Consequently

\[
\boxed{-\frac{K^2}{12}\le SC\le\frac{K^2}{16},
\qquad C^2\ge-\frac{3K^2}{16}.}
\tag{P21}
\]

The Hilbert polynomial of \(C\) is bounded without any lower bound for \(A^2\), because \(\chi(\mathcal O_C)=SC-b_C\) and \(0\le b_C\le49\). Combining \(A=D+C\), \(DC=2SC\), and (P19) yields

\[
\boxed{A^2=D^2+2b_C+SC.}
\tag{P22}
\]

Thus the negative tangent square in this contained-Cartier sector is exactly a negative square of \(D=A-C\), up to a uniformly bounded correction. This is stronger than bounding \(SC\) only after assuming a lower bound for \(A^2\). It does not yet transfer the parameter-Hessian argument to every fixed component of \(D\): residual components themselves need not consist of source nodes, and their overlap with the fixed divisor must be retained.

The Cartier addition sequence \(0\to\mathcal O_C(-D)\to\mathcal O_A\to\mathcal O_D\to0\) and \(CD=2SC\) also give

\[
\boxed{\chi(\mathcal O_D)=SC-b_A+b_C.}
\tag{P23}
\]

Together with \(HD=HA-HC\le K\), this bounds the Hilbert polynomial of \(D\) independently of \(A^2\). Thus all three embedded curves \(A,C,D\) are bounded even before the remaining support surface is bounded.

## The contained residual conormal data are bounded

The preceding conclusion also controls the line \(\mathcal O_C(S)\), rather than only its total degree. Use the normal nef-shift theorem: \(S+3H\) is nef on \(Y\). Consequently

\[
L=\mathcal O_C(S+3H)
\quad\text{is nef on every reduced component of }C,
\qquad
0\le\deg L=SC+3HC\le\frac{K^2}{16}+\frac{3K}{2}.
\tag{P24}
\]

Every component degree is nonnegative, and their sum with the positive generic multiplicities of \(C\) is the total degree in (P24). Thus the component degrees are uniformly bounded.

We use the following elementary boundedness fact, including nonreduced curves. On a bounded family of projective Cohen–Macaulay curves over \(\mathbf C\), invertible sheaves with bounded degrees on every reduced component form a bounded family. Here is a proof that retains the nilpotent structure. After finite stratification and finite covers of the strata, the reduced curves, their normalizations, and the successive nilpotent layers occur in finite-type families: form these objects over the generic points, spread them out, and repeat on the proper closed complement. There are finitely many strata by Noetherian induction.

On each smooth normalization component, bounded line-bundle degree and bounded genus give a uniform globally generated twist with vanishing \(H^1\); the corresponding finite-type Quot family bounds the pulled-back lines. If \(\nu:\widetilde C_{\mathrm{red}}\to C_{\mathrm{red}}\) is the normalization and \(L_0\) is invertible, then

\[
0\longrightarrow L_0\longrightarrow\nu_*\nu^*L_0
\longrightarrow L_0\otimes
\bigl(\nu_*\mathcal O_{\widetilde C_{\mathrm{red}}}/\mathcal O_{C_{\mathrm{red}}}\bigr)
\longrightarrow0.
\tag{P25}
\]

The quotient has uniformly bounded normalization-defect length. A relative Quot scheme therefore bounds the kernel \(L_0\). Finally, for the nilradical \(\mathcal N\subset\mathcal O_C\), the filtration by \(\mathcal N^jL\) has factors

\[
(\mathcal N^j/\mathcal N^{j+1})\otimes L|_{C_{\mathrm{red}}}.
\tag{P26}
\]

The filtration length and its coherent layers are bounded after the stated stratification. The factors in (P26) are consequently bounded, and finite-type relative extension spaces bound \(L\). This proves the fact without replacing a nonreduced curve by its reduction.

Apply it to (P24), using the already bounded Hilbert polynomials of \(C\). Twisting back by \(-3H\) bounds \(\mathcal O_C(S)\) and its dual. Since \(C\) is locally complete intersection in the bounded smooth \(Y\), its conormal bundle also varies in a bounded family. The actual regular-immersion sequence is

\[
0\longrightarrow\mathcal O_C(-S)
\longrightarrow N_{C/Y}^{\vee}
\longrightarrow\mathcal O_C(-C)
\longrightarrow0.
\tag{P27}
\]

Its inclusion lies in finite-type relative Hom families between the two bounded bundles. Hence the embedded residual curve, the normal line of \(S\) along it, and the actual conormal inclusion are controlled simultaneously. The next consequence bounds the surface when its fixed tangent components all lie in that controlled curve.

## Closure when the fixed part is contained in the residual curve

Continue to assume that the full \(S\) is normal integral, \(V\ne0\), and the whole \(C\subset S\) is effective Cartier. Smoothness of \(S\) is unnecessary for this section. The exact contained-Cartier identity and adjunction give

\[
\boxed{\mathcal O_C(A)
\simeq\mathcal O_C(C+2S)
\simeq\omega_C\otimes\mathcal O_C(S).}
\tag{P28}
\]

The curves \(C\) are bounded and locally complete intersection, so their dualizing lines are bounded. The preceding section bounds \(\mathcal O_C(S)\). Therefore \(\mathcal O_C(A)\) is bounded, and its restrictions to every reduced component \(R\subset C\) have uniformly bounded degrees. In particular, there is one \(T\ge0\) such that

\[
AR\ge-T\qquad\text{for every reduced }R\subset C.
\tag{P29}
\]

All actual tangent sections lie in \(I_C\), so the Cartier divisor \(C\) is contained in the full fixed divisor \(F\), with its multiplicities. No node-Hessian assertion is needed on a component of \(C\).

**Contained-fixed-part theorem.** If \(\operatorname{Supp}F\subset\operatorname{Supp}C\), then the full \(S\) and its actual point objects are bounded in the original parameter frame.

Indeed, use Mumford numerical intersection on the normal surface. The moving Weil divisor \(M\) has \(M^2\ge0\), since two general moving members have no common component. Distinct effective prime curves have nonnegative intersection, so \(AM=M^2+FM\ge0\). Writing \(F=\sum_R n_RR\), one obtains

\[
A^2=AM+\sum_Rn_R AR
\ge-T\sum_Rn_R\ge-TK,
\tag{P30}
\]

because \(\sum_Rn_R\le HF\le HA\le K\). The normal shift, (P18), and the ordinary-curve pairing now give, for example,

\[
H^2S\le18K^2\left(3K+2b+\frac{K^2}{16}+TK\right).
\tag{P31}
\]

The whole support-degree criterion bounds the actual extension objects. This includes a completely fixed tangent system when all its components lie in \(C\).

There is a sharper explicit conclusion if \(F=C\) as divisors. Then \(D=A-C=M\) has nonnegative square. Equation (P22) already gives \(A^2\ge-K^2/12\). More strongly, substitution into the ordinary-curve pairing cancels the residual term exactly:

\[
\boxed{S\gamma=2(b_A-b_C)-D^2.}
\tag{P32}
\]

This identity holds throughout the contained-Cartier sector. When \(F=C\), it gives \(S\gamma\le2b\), and hence

\[
\boxed{H^2S\le18K^2(3K+2b).}
\tag{P33}
\]

The remaining contained-Cartier issue is therefore carried by fixed components outside \(C\); their contributions can be combined with the intrinsic symbolic-discriminant criterion in [source-pencil-discriminant.md](source-pencil-discriminant.md). The proper-residual zero-Hessian alternatives in (P14a), the fully fixed proper-residual zero-charge case, and contained residual curves that are not Cartier on \(S\) are not removed by this theorem.
