# Scroll normalization of the anti-divisor quotient

Date: 2026-10-25. Status: new polarized-normalization theorem, pending separate mathematical review. The normalization of the actual integral anti-divisor quotient is a normal rational scroll with its degree-one polarization. Its complete pullback polarization is free, although the original system on the threefold need not be. This removes the unknown first-cohomology term from the normalization defect and determines the full relative section algebra: its relative model is a finite flat double cover of a Hirzebruch surface with only Du Val singularities. The horizontal conductor still need not preserve the ruling.

## Result

Retain the integral residual anti-divisor and notation of [the quotient-polarization theorem](anti-divisor-quotient-polarization-bound.md):

$$
D=(z=0)\in|L|,\qquad L^3=2V,\qquad
r=\frac V3+\frac m{12}-1,\qquad
a=LC=4(r-1),
\tag{1}
$$

where $V\ge730$, $m\in\{4,8,\ldots,36\}$, and the entire fixed curve is $C\simeq\mathbf P^1$. Outside the accepted fibred-cover branch, let

$$
\rho:S\longrightarrow D^\nu\longrightarrow D,
\qquad N=\rho^*(L|_D),\qquad p:S\longrightarrow\mathbf P^1
\tag{2}
$$

be its minimal normalization resolution and rational ruling. The established identities are

$$
NF=2,\qquad N^2=2V,\qquad
NK_S=a-2V-4<0.
\tag{3}
$$

Then the following stronger conclusions hold.

* The complete system $|N|$ is free, and

$$
\boxed{H^i(S,kN)=0\quad(i>0,\ k\ge0).}
\tag{4}
$$

* The exact normalization defect is

$$
\boxed{
h^0(S,N)=2V+5-2r,\qquad
h^0(S,N)-r=V+8-\frac m4.
}
\tag{5}
$$

* There are integers $n\ge0$ and $b\ge n$ with $2b-n=V$ such that the actual ruling pushforward, with the quotient-pullback linearization of $N$, is

$$
\boxed{
p_*N\simeq
\underbrace{\mathcal O_{\mathbf P^1}(b)\oplus
\mathcal O_{\mathbf P^1}(b-n)}_{\text{invariant}}
\oplus
\underbrace{\mathcal O_{\mathbf P^1}(V+2-2r)}_{\text{anti-invariant}},
\qquad R^1p_*N=0.
}
\tag{6}
$$

* Let $\Sigma=(z=0)$ be the integral anti-divisor on the cover's small ample model, and let $\Delta=\Sigma/\langle\iota\rangle$ be the actual quotient surface in [the conductor algebra](even-cover-conductor-algebra.md). Its polarization is the restriction $P_\Delta$ of the source ample polarization. The normalization

$$
\nu_\Delta:\overline\Delta\longrightarrow\Delta
\tag{7}
$$

is the normal rational scroll of degree $V$ obtained from $\mathbf F_n$ by $|s+bf|$. It is smooth when $b>n$, and is the cone over a rational normal curve when $b=n>0$. With

$$
\mathcal T=(\nu_\Delta)_*\mathcal O_{\overline\Delta}/\mathcal O_\Delta,
\qquad \delta_+=V+2-r,
\tag{8}
$$

one has

$$
\boxed{
h^0\bigl(\Delta,\mathcal T(kP_\Delta)\bigr)=\delta_+k,
\qquad
H^1\bigl(\Delta,\mathcal T(kP_\Delta)\bigr)=0
\quad(k\ge0).
}
\tag{9}
$$

In particular $\chi(\mathcal T)=0$, while its polarization degree is $\delta_+>0$. The module is nonzero and pure of dimension one.

The full relative section model of $(S,N)$ is also a normal finite flat double cover of $\mathbf F_n$, with branch class $2\bigl(s+(b-(V+2-2r))f\bigr)$ and only Du Val singularities. This statement retains the rational ruling; a later absolute contraction of a horizontal null curve is not included in its Du Val assertion.

## A degree-one polarization descends by null contractions

We first prove the surface fact that makes these statements possible. Let

$$
q_0:Q\longrightarrow\mathbf P^1
\tag{10}
$$

be a connected-fibre fibration from a smooth projective rational surface with smooth general fibre $f\simeq\mathbf P^1$. Let $M$ be an integral nef-big line bundle with $Mf=1$.

A relatively minimal model of a rational fibration is a ruled surface; the original surface is obtained from it by successive point blowups in fibres. Thus every component of a reducible fibre is a smooth rational curve, and every such component has negative square. Write one fibre as

$$
F=\sum_i\mu_iC_i.
$$

Since $MF=1$, nefness and integrality show that there is exactly one component $P$ with positive $M$-degree, and

$$
\mu_P=MP=1,\qquad MC_i=0\quad(C_i\ne P).
\tag{11}
$$

There is an $M$-null $(-1)$-curve in every reducible fibre. Otherwise all null components would have square at most $-2$, so adjunction would give $K_QC_i\ge0$ on them. The remaining component $P$ has negative square and hence $K_QP\ge-1$. Equation (11) would give

$$
-2=K_QF=K_QP+\sum_{C_i\ne P}\mu_iK_QC_i\ge-1,
\tag{12}
$$

a contradiction.

Contract an $M$-null $(-1)$-curve $E$ in such a fibre. The contraction is to a smooth surface and is over the same base. In the usual decomposition of the Picard group of a point blowup, the exceptional coefficient of $M$ is determined by $ME=0$. Hence

$$
M=\beta^*M'
\tag{13}
$$

for an actual integral line bundle $M'$ on the contracted surface. It remains nef and big, and its fibre degree remains one. Repeat (11)–(13). The Picard number decreases at each step, so the process ends with a relatively minimal ruled surface and an exact pullback

$$
\beta:Q\longrightarrow\mathbf F_n,
\qquad
M=\beta^*M_0,
\qquad M_0=s+bf,
\tag{14}
$$

where $s^2=-n$ and $sf=1$. Nefness gives $b\ge n$, and

$$
M^2=2b-n=:V>0.
\tag{15}
$$

No positive-degree exceptional curve is contracted in this construction. In particular the claim is stronger than merely preserving $M^2+MK_Q$ in an arbitrary relative contraction sequence.

The standard split-bundle description of $\mathbf F_n$ gives

$$
(q_0)_*M\simeq\mathcal O(b)\oplus\mathcal O(b-n),
\tag{16}
$$

and, for every $k\ge0$, the pushforward of $kM_0$ is a direct sum of $k+1$ line bundles of degrees $kb-jn$, $0\le j\le k$. All these degrees are nonnegative. Therefore $M_0$, and hence $M$, is free, and

$$
H^i(Q,kM)=0\quad(i>0),\qquad
h^0(Q,kM)=(k+1)\left(\frac{kV}{2}+1\right).
\tag{17}
$$

Here point-blowup pushforward preserves both sections and higher cohomology of a pulled-back line bundle. The complete section ring is generated in degree one: multiplication of sections of nonnegative-degree line bundles on $\mathbf P^1$ is surjective, and the displayed symmetric-power decomposition proves the claim in every degree. Its projective image is the normal rational scroll described after (7).

## Apply the lemma to the actual quotient

As in [the quotient-polarization construction](anti-divisor-quotient-polarization-bound.md#the-quotient-identity), blow up the isolated fixed points of the involution on $S$. Write the result as $\widetilde S$, with pulled-back polarization $\widetilde N$. The smooth quotient is a finite flat double cover

$$
q:\widetilde S\longrightarrow Q,
\qquad \widetilde N=q^*M,
\qquad Mf=1,\quad M^2=V.
\tag{18}
$$

The ruling and the quotient map commute over $\mathbf P^1$. The line bundle $M$ is the actual pullback of $P_\Delta$ through the quotient morphism; its existence is not inferred merely from invariance of a numerical class.

The morphism $Q\to\Delta$ is birational: the rational function field of $Q$ is the invariant subfield of that of $D$, and $\Delta$ is the actual finite quotient of the corresponding integral ample-model divisor. It factors through $\overline\Delta$. The resulting proper birational morphism to the normal surface $\overline\Delta$ has direct image of its structure sheaf equal to $\mathcal O_{\overline\Delta}$. Consequently

$$
\bigoplus_{k\ge0}H^0(Q,kM)
=\bigoplus_{k\ge0}H^0\bigl(\overline\Delta,k\nu_\Delta^*P_\Delta\bigr).
\tag{19}
$$

The line bundle on the right is ample. Taking Proj and applying (14)–(17) identifies $\overline\Delta$ with the normal rational scroll, proving (7). This is a statement about the normalization of the full quotient surface; it does not identify the quotient with its degree-one image before normalization.

Since $|M|$ is free, the invariant sections pulled back from $Q$ already generate $\widetilde N$. The complete system $|N|$ is therefore free on $S$ as well: if it had a base point, all its pulled-back sections would vanish on the inverse image of that point. The blowup adds no sections to a pulled-back line bundle.

## Vanishing and the exact defect

The surface $S$ is rational, so $H^1(S,\mathcal O_S)=H^2(S,\mathcal O_S)=0$. For every $k\ge1$, the free big system $|kN|$ has a smooth integral general member $C_k$. The divisor sequence gives

$$
H^1(S,kN)\simeq H^1(C_k,kN|_{C_k}).
\tag{20}
$$

Adjunction and Serre duality identify the dual of the right-hand side with

$$
H^0(C_k,K_S|_{C_k}).
$$

Its line bundle has degree $kNK_S<0$ by (3), so this space is zero. Also $H^2(S,kN)=0$, since $(K_S-kN)N<0$ and $N$ is nef. This proves (4).

Riemann–Roch now has no correction term:

$$
h^0(S,kN)
=Vk^2+\left(V+2-\frac a2\right)k+1
=Vk^2+(V+4-2r)k+1.
\tag{21}
$$

At $k=1$ this gives the first identity in (5). Subtracting the $r$ actual sections of $L|_D$ and using (1) gives the second. This sharpens the earlier formula $V+8-m/4+h^1(S,N)$, without adding a freeness hypothesis on $L$.

## The ruling eigensplitting

Every fibre $F_b$ of the rational ruling has $H^1(F_b,\mathcal O_{F_b})=0$ and $h^0(F_b,\mathcal O_{F_b})=1$. One way to retain the nonreduced fibres in this statement is to factor the ruling through a ruled surface and point blowups: higher direct image of the structure sheaf vanishes for each point blowup and for the ruled projection, and cohomology and base change gives the fibre statement.

The restriction $N|_{F_b}$ is generated because $N$ is free on $S$. Choose a section which does not vanish identically on any irreducible component of $F_b$. The fibre is a Cartier divisor in a smooth surface, hence Cohen–Macaulay, so this section is a nonzero divisor. It yields an exact sequence

$$
0\longrightarrow\mathcal O_{F_b}
\longrightarrow N|_{F_b}\longrightarrow\mathcal Z_b\longrightarrow0,
\tag{22}
$$

with zero-dimensional cokernel. Thus $H^1(F_b,N|_{F_b})=0$. Cohomology and base change gives $R^1p_*N=0$ and makes $p_*N$ a rank-three vector bundle.

The invariant summand is (16). The anti-invariant summand has rank one, so write it as $\mathcal O(t)$. Computing its degree from $\chi(S,N)=\chi(\mathbf P^1,p_*N)$, together with (21) and $2b-n=V$, gives

$$
t=V+2-2r.
\tag{23}
$$

The actual range gives

$$
t\ge\frac V3-2>0.
\tag{24}
$$

This proves (6), and in particular

$$
h^0(S,N)^+=V+2,\qquad
h^0(S,N)^-=V+3-2r.
\tag{25}
$$

All actual sections of $L|_D$ are invariant: the unique anti-invariant section $z$ is removed by restriction to its divisor. Hence none of the anti-invariant space in (25) descends to $D$. The invariant and anti-invariant contributions to the total degree-one normalization defect are respectively $V+2-r$ and $V+3-2r$.

## The quotient normalization module

The actual quotient ring $G$ is Cohen–Macaulay of dimension three, with the full section function

$$
h^0(\Delta,kP_\Delta)
=\frac V2k(k-1)+(r-1)k+1
\quad(k\ge0),
\tag{26}
$$

and $H^1(\Delta,kP_\Delta)=0$ in every degree; these are [the conductor-algebra identities](even-cover-conductor-algebra.md#hilbert-function-and-necessary-higher-generator). Also $H^0(\Delta,\omega_\Delta)=0$. For $k\ge0$, multiplication by the $k$th power of a nonzero degree-one section injects $H^0(\omega_\Delta(-kP_\Delta))$ into $H^0(\omega_\Delta)$, because $\Delta$ is integral and its canonical module is torsion-free. Surface duality therefore gives

$$
H^2(\Delta,kP_\Delta)=0\quad(k\ge0).
\tag{27}
$$

The scroll has rational singularities: it is smooth, or the standard rational cone resolved by its negative section. Alternatively its degree-one generated section ring and the splitting in (17) calculate its higher cohomology directly. Thus (17) gives the same higher-cohomology vanishing for $\overline\Delta$ and its ample pullback polarization.

Tensor the normalization sequence by $\mathcal O_\Delta(kP_\Delta)$. Equations (17), (26), and the first-cohomology vanishing make its global-section cokernel exactly

$$
\begin{aligned}
h^0\bigl(\Delta,\mathcal T(kP_\Delta)\bigr)
&=(k+1)\left(\frac{kV}{2}+1\right)
-\left[\frac V2k(k-1)+(r-1)k+1\right]\\
&=(V+2-r)k.
\end{aligned}
\tag{28}
$$

The remaining cohomology sequence and (27) give $H^1(\mathcal T(kP_\Delta))=0$, proving (9). Both $\Delta$ and its finite normalization are Cohen–Macaulay surfaces. The depth lemma makes their quotient have depth at least one at every closed point. Since it is generically zero and has positive one-dimensional polarization degree, it is pure of dimension one. In particular no unrecorded zero-dimensional summand accounts for (28).

## The full relative quadratic model

Put

$$
\mathcal E=\mathcal O(b)\oplus\mathcal O(b-n),
\qquad \mathcal T_1=\mathcal O(t),
\qquad t=V+2-2r.
\tag{29}
$$

The same fibre argument as (22), applied to every $kN$, gives $R^1p_*(kN)=0$ and makes $p_*(kN)$ a vector bundle of rank $2k+1$. Its invariant part is exactly $\operatorname{Sym}^k\mathcal E$, by (14), (18), and point-blowup pushforward. Equations (21) and (29) give

$$
\begin{aligned}
\deg p_*(kN)&=Vk^2+tk,\\
\operatorname{rank}\bigl(p_*(kN)^-\bigr)&=k,\\
\deg\bigl(p_*(kN)^-\bigr)&=\frac{Vk(k-1)}2+kt.
\end{aligned}
\tag{30}
$$

Multiplication of actual sections defines

$$
\mathcal T_1\otimes\operatorname{Sym}^{k-1}\mathcal E
\longrightarrow p_*(kN)^-
\qquad(k\ge1).
\tag{31}
$$

On the general rational fibre, the involution quotient is a double cover of $\mathbf P^1$, and $N$ has degree two. The ordinary degree-two section algebra has two invariant linear generators and one anti-invariant linear generator; its anti-invariant degree-$k$ part is the latter generator times the invariant degree-$(k-1)$ part. Thus (31) is an isomorphism at the generic point of the base.

Both sides of (31) have rank $k$ and degree $Vk(k-1)/2+kt$. A generically invertible map between vector bundles of the same rank and degree on a smooth projective curve has torsion cokernel of degree zero and is therefore an isomorphism. Consequently the entire relative section algebra is

$$
\boxed{
\mathcal A:=\bigoplus_{k\ge0}p_*(kN)
=\operatorname{Sym}^{\bullet}\mathcal E
\oplus
\bigl(\mathcal T_1\otimes
\operatorname{Sym}^{\bullet-1}\mathcal E\bigr).
}
\tag{32}
$$

The first summand is invariant and the second is anti-invariant. Multiplication in the second summand is determined by the actual map $\mathcal T_1^{\otimes2}\to\operatorname{Sym}^2\mathcal E$. Locally on the base this is the monic quadratic presentation

$$
\mathcal A\simeq
\operatorname{Sym}(\mathcal E\oplus\mathcal T_1)/
\bigl(y^2-q_2(x_0,x_1)\bigr),
\tag{33}
$$

where every displayed generator has degree one. The monic relation and the degreewise isomorphisms (31) prove (33) as an algebra, not merely as a Hilbert-function identity.

It follows that the relative full-section model is a finite flat double cover

$$
\boxed{
Z=\operatorname{Proj}_{\mathbf P^1}\mathcal A
\xrightarrow{\;\pi\;}
\mathbf P_{\mathbf P^1}(\mathcal E)\simeq\mathbf F_n,
\qquad
\pi_*\mathcal O_Z=
\mathcal O_{\mathbf F_n}\oplus\mathcal O_{\mathbf F_n}(-B),
}
\tag{34}
$$

with

$$
B=M_0-tf=s+(b-t)f,
\qquad
\operatorname{Br}(\pi)\in|2B|,
\qquad
M_0B=V-t=2r-2=\frac a2.
\tag{35}
$$

The surface $Z$ is normal. Indeed $\mathcal A$ is the full relative section algebra of a line bundle on the normal surface $S$; on every affine base open its homogeneous elements are regular rational sections on the inverse image, and the corresponding valuation conditions make the full section algebra integrally closed. Its Proj is therefore normal. Relative generation gives a proper morphism $\gamma:S\to Z$, and on the general fibre this is the complete degree-two embedding of $\mathbf P^1$ as a conic. Hence $\gamma$ is birational and is a resolution of $Z$.

Finally $Z$ has only Du Val singularities. The finite double cover is Gorenstein, and the ruled-surface intersection calculation gives

$$
B(B+K_{\mathbf F_n})=-2,
\qquad
\chi(\mathcal O_Z)
=2\chi(\mathcal O_{\mathbf F_n})
+\frac{B(B+K_{\mathbf F_n})}{2}
=1.
\tag{36}
$$

The rational surface $S$ also has $\chi(\mathcal O_S)=1$. Since $Z$ is normal, $\gamma_*\mathcal O_S=\mathcal O_Z$, while $R^1\gamma_*\mathcal O_S$ is supported at finitely many points. The Leray Euler identity therefore gives

$$
0=\chi(\mathcal O_Z)-\chi(\mathcal O_S)
=h^0(Z,R^1\gamma_*\mathcal O_S).
\tag{37}
$$

Thus the singularities are rational. A normal Gorenstein rational surface singularity is canonical and hence Du Val; the rational-Gorenstein implication is recalled with proof in [Bernasconi–Martin, Corollary 2.7](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/bounding-geometrically-integral-del-pezzo-surfaces/9FCDDEAB54D232BE1CE78FE2B57C0BC7). The branch divisor need not be smooth: singular branch configurations producing ADE surface singularities are allowed.

The model $Z$ retains the ruling. If $b=n$, its polarization $\pi^*M_0$ can still contract curves above the negative section when taking the absolute ample model. Accordingly (34) does not assert that the normalization of the ample-model anti-divisor itself is a double cover of a smooth scroll with only Du Val singularities after those additional horizontal contractions.

## Remaining scope

The scroll structure and complete-system freeness belong to the normalization. They do not make $|L|$ free on the threefold, make $\Delta$ normal, or make the rational ruling descend through its conductor. In fact the explicit positive defect $\delta_+=V+2-r$ proves that the quotient itself is nonnormal in this branch.

The normalization has many new sections of both characters. Their precise dimensions and the vanishing in (4) remove a cohomological uncertainty; they do not show that enough of those sections satisfy the conductor gluing conditions. No volume bound, threefold fibration, or absolute Hodge bound is inferred from this theorem.
