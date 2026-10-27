# Segre positivity from negative normal directions

Date: 2026-10-27. Status: actual ideal powers give an intrinsic Segre inequality on a rational curve with sufficiently negative normal bundle. This proves the full arbitrary-ideal correction sign for an isolated negative tautological section above a \((-1,-1)\) curve. A finite bundle modification also treats the isolated \((0,-2)\) case. For components that meet other base strata, an exact nonnegative interaction term remains; it is not omitted from the volume comparison.

## An intrinsic inequality for all ideal powers

Let \(Y\) be a smooth projective variety of dimension \(c+1\), let \(C\simeq\mathbf P^1\subset Y\) be a smooth curve, and write
\[
\mathcal E=N_{C/Y}^*.
\]
Suppose
\[
\mathcal E(-\alpha)\text{ is nef}
\qquad\text{for an integer }\alpha\ge1.
\tag{1}
\]
Let \(\mathcal I\subset\mathcal O_Y\) be any coherent ideal whose reduced support is \(C\), allowing arbitrary nilpotents and embedded points. Put
\[
e=e(\mathcal I_{\eta_C},\mathcal O_{Y,\eta_C}).
\]
On the blow-up \(f:\operatorname{Bl}_{\mathcal I}Y\to Y\), denote the exceptional Cartier divisor by \(D\), and define
\[
s_0(\mathcal I,Y)=(-1)^c\int_{\operatorname{Bl}_{\mathcal I}Y}D^{c+1}.
\tag{2}
\]
This is the degree of the zero-dimensional part of the Segre class. Its curve part is \(e[C]\).

**Theorem.** Under (1),
\[
\boxed{s_0(\mathcal I,Y)\ge c\alpha\,e^{\,1+1/c}.}
\tag{3}
\]
The proof uses the actual powers \(\mathcal I^m\). It does not replace them by powers of an initial ideal.

**Proof.** Filter \(\mathcal O_Y/\mathcal I^m\) by powers of \(\mathcal I_C\). Its \(j\)-th graded quotient
\[
\mathcal Q_{m,j}
=
\frac{\mathcal I_C^j}
{\mathcal I_C^{j+1}+(\mathcal I_C^j\cap\mathcal I^m)}
\]
is a coherent quotient of
\[
\operatorname{Sym}^j\mathcal E.
\]
Write \(r_{m,j}\) for its generic rank on \(C\). Then
\[
0\le r_{m,j}\le {j+c-1\choose c-1}.
\tag{4}
\]
Since a nef bundle on \(\mathbf P^1\) splits into line bundles of nonnegative degree, \(\operatorname{Sym}^j\mathcal E(-\alpha j)\) is generated. The same holds for its quotient \(\mathcal Q_{m,j}(-\alpha j)\). In particular, its torsion-free part has no negative splitting summand. Therefore
\[
\chi(\mathcal Q_{m,j})
\ge(\alpha j+1)r_{m,j}.
\tag{5}
\]
Torsion contributes nonnegative length to this inequality.

The generic total length satisfies the ordinary Hilbert–Samuel asymptotic
\[
\ell_m:=\sum_j r_{m,j}
=\frac{e}{c!}m^c+O(m^{c-1}).
\tag{6}
\]
For a given \(\ell_m\), the sum \(\sum_j j r_{m,j}\) is minimized by filling the capacities in (4) in increasing order of \(j\). The cumulative capacity through order \(t\) is
\[
{t+c\choose c}
=\frac{t^c}{c!}+O(t^{c-1}).
\]
Thus the last filled order is \(t=e^{1/c}m+O(1)\), and
\[
\sum_jj r_{m,j}
\ge
\frac{c\,e^{1+1/c}}{(c+1)!}m^{c+1}
+O(m^c).
\tag{7}
\]
Summing (5) gives the same lower bound for \(\chi(\mathcal O_Y/\mathcal I^m)\), multiplied by \(\alpha\).

For sufficiently large \(m\), the relative Proj construction of the blow-up gives
\[
f_*\mathcal O(-mD)=\mathcal I^m,
\qquad R^if_*\mathcal O(-mD)=0\quad(i>0).
\]
The leading coefficient of the Euler polynomial of \(\mathcal O(-mD)\) is
\[
\frac{(-D)^{c+1}}{(c+1)!}.
\]
Consequently
\[
\chi(\mathcal O_Y/\mathcal I^m)
=
\frac{s_0(\mathcal I,Y)}{(c+1)!}m^{c+1}
+O(m^c).
\tag{8}
\]
Comparing (7) and (8) proves (3). The relative-Proj and intersection conventions are the standard ones in the [Stacks Project's blow-up construction](https://stacks.math.columbia.edu/tag/085P) and [Euler-characteristic definition of numerical intersections](https://stacks.math.columbia.edu/tag/0DN3). \(\square\)

The same filtration gives the weaker statement
\[
\boxed{\mathcal E\text{ nef}\quad\Longrightarrow\quad s_0(\mathcal I,Y)\ge0.}
\tag{9}
\]
Indeed, all the graded quotients then have nonnegative Euler characteristic, so the leading coefficient in (8) is nonnegative.

These arguments permit unbounded normal order. Every higher initial generator is retained in the actual quotient \(\mathcal O_Y/\mathcal I^m\). No compatibility between \(\operatorname{in}(\mathcal I^m)\) and \(\operatorname{in}(\mathcal I)^m\) is required.

In the threefold case,
\[
N_{C/Y}=\mathcal O(-1)^{\oplus2}
\quad\Longrightarrow\quad
\boxed{s_0(\mathcal I,Y)\ge2e^{3/2}\ge2e.}
\tag{10}
\]
For \(N_{C/Y}=\mathcal O\oplus\mathcal O(-2)\), equation (9) applies, but this argument alone does not improve it to \(s_0\ge2e\).

## The actual negative tautological section

Return to the actual rank-two bundle \(G\) on the smooth quotient resolution \(Z\), with
\[
P=\mathbf P_Z(G),\qquad \xi=\mathcal O_P(1),\qquad \det G=N.
\]
Suppose \(C\simeq\mathbf P^1\subset Z\) is smooth and
\[
G|_C=\mathcal O_C(n+1)\oplus\mathcal O_C(-1),
\qquad n=NC\ge0.
\tag{11}
\]
Let
\[
\gamma=\mathbf P_C(\mathcal O_C(-1))\subset P.
\]
Its normal sequence is
\[
0\longrightarrow\mathcal O_C(-n-2)
\longrightarrow N_{\gamma/P}
\longrightarrow N_{C/Z}
\longrightarrow0.
\tag{12}
\]
If \(N_{C/Z}=\mathcal O(-1)^{\oplus2}\), dualizing and twisting gives
\[
0\longrightarrow\mathcal O_C^{\oplus2}
\longrightarrow N_{\gamma/P}^*(-1)
\longrightarrow\mathcal O_C(n+1)
\longrightarrow0.
\]
An extension of nef bundles is nef, so
\[
N_{\gamma/P}^*(-1)\text{ is nef},
\qquad
\deg N_{\gamma/P}^*=n+4.
\tag{13}
\]
The dimension-four instance of (3) therefore yields, for every ideal \(\mathcal J\) supported on \(\gamma\),
\[
s_0(\mathcal J,P)\ge3e(\mathcal J)^{4/3}.
\tag{14}
\]

**Proposition.** In fact, in the setting (13),
\[
\boxed{s_0(\mathcal J,P)\ge4e(\mathcal J)}
\tag{15}
\]
for every such ideal, including arbitrary embedded points.

**Proof.** If \(e\ge3\), equation (14) is stronger than (15).

It remains to handle \(e=1,2\). Saturate \(\mathcal J\) to remove its zero-dimensional associated components, obtaining a pure curve ideal \(\mathcal J^{\mathrm{sat}}\). The inclusion
\[
\mathcal J^m\subset(\mathcal J^{\mathrm{sat}})^m
\]
has zero-dimensional quotient for every \(m\). Hence
\[
\chi(\mathcal O/\mathcal J^m)
\ge
\chi(\mathcal O/(\mathcal J^{\mathrm{sat}})^m),
\]
and (8) shows that saturation cannot increase \(s_0\).

In the three-dimensional regular local ring transverse to \(\gamma\), a minimal reduction of \(\mathcal J_{\eta_\gamma}\) has colength \(e\). Thus
\[
\operatorname{length}(\mathcal O/\mathcal J_{\eta_\gamma})\le e.
\]
For \(e=1\), the generic ideal is the maximal ideal, and purity makes the saturation exactly \(\mathcal I_\gamma\). Its zero-dimensional Segre degree is \(n+4\ge4\).

For \(e=2\), the generic ideal has colength two and is a parameter ideal: colength one would give the maximal ideal and multiplicity one. Its saturated curve is a ribbon \(B\) on \(\gamma\). More explicitly, purity extends the generic inclusion \(\mathcal I_\gamma^2\subset\mathcal J^{\mathrm{sat}}\) over every point, and
\[
\mathcal I_\gamma/\mathcal J^{\mathrm{sat}}
=\mathcal L
\]
is a line bundle quotient of \(N_{\gamma/P}^*\). Equation (13) gives \(a:=\deg\mathcal L\ge1\). The ribbon is lci and satisfies
\[
\chi(\mathcal O_B)=2+a.
\]
Since \(K_P\gamma=n+2\), adjunction gives
\[
s_0(B,P)
=-\deg N_{B/P}
=2\chi(\mathcal O_B)+K_PB
=2(n+a+4)\ge10>8.
\]
This proves (15). \(\square\)

Now suppose the complete tautological base ideal is supported on this curve, with arbitrary embedded or isolated points. Principalize it:
\[
b:\widehat P\to P,\qquad b^*\xi=M+F,\qquad M\text{ generated}.
\]
The only nonzero pushed exceptional powers are
\[
b_*F^3=e[\gamma],\qquad \int F^4=-s_0.
\]
Using \(\xi\gamma=-1\),
\[
\boxed{M^4-\xi^4=4e-s_0\le0.}
\tag{16}
\]
Thus the actual full ideal has the desired sign in this isolated-support case. There is no rank-one-cokernel, ordinary-power, reducedness, or monomial hypothesis.

## A first-order refinement for the zero normal direction

If \(N_{C/Z}=\mathcal O\oplus\mathcal O(-2)\), equation (12) gives a connecting map
\[
\delta_C:
H^0(\mathcal O_C)\longrightarrow
H^1(\mathcal O_C(-n-2)).
\tag{17}
\]
If \(\delta_C\ne0\), then \(H^0(N_{\gamma/P})=0\): the other quotient \(\mathcal O(-2)\) in (12) has no sections. Every splitting summand of \(N_{\gamma/P}\) is therefore negative, so (13) holds again. Equations (14)–(16) apply unchanged.

The remaining zero-direction case has \(\delta_C=0\), so the negative tautological section itself has a first-order deformation. This is a statement about the section in \(P\), not merely about movement of \(C\) in \(Z\). It does not imply that the first-order deformation extends to an actual family.

## Finite modification for both allowed normal types

The [elementary-transform companion](general-determinant-small-curve-ideal.md) supplies a second, geometric treatment. For either normal bundle allowed by the [small branch selector](general-determinant-curve-multiplicity-selection.md#a-smooth-small-branch-curve-has-no-positive-normal-summand), it constructs a finite sequence of actual bundle transforms
\[
(Z_h,G_h)\longrightarrow\cdots\longrightarrow(Z,G)
\]
with
\[
H^0(Z_h,G_h)=H^0(Z,G),\qquad
\xi_h^4=\xi^4-hn,
\]
and \(G_h\) nef on the whole exceptional inverse image of \(C\). The complete tautological image \(T\) and generic degree \(k\) are preserved.

For the \((-1,-1)\) normal bundle, one transform suffices. For \((0,-2)\), the only possible remaining negative curve is the negative section of the new \(\mathbb F_2\). Earlier exceptional layers become nef and remain so. Finite Reid width terminates this process; in infinite width, the finite order of a nonzero actual determinant section on the moving formal scroll terminates it.

The construction uses
\[
\ker(G\to i_*\mathcal O_C(-1)),
\]
which contains every global section because \(H^0(\mathcal O_C(-1))=0\). It need not equal the actual evaluation image. Thus all arbitrary evaluation-ideal structure, rank-zero points, and vertical base curves over \(C\) remain present and are covered by the eventual exceptional nefness.

Under a genuine isolation hypothesis—no base component whose projection is not contained in \(C\) meets the base supported over \(C\)—this proves nonpositive total correction for the complete base supported over \(C\), for both normal types.

## The exact interaction left by a first blow-up

The distinction between isolated support and the general actual base can be expressed as an intersection identity.

Assume (13). Blow up the reduced tautological section:
\[
b_1:P_1=\operatorname{Bl}_\gamma P\longrightarrow P,
\qquad E_1=\operatorname{Exc}(b_1),\qquad
D_1=b_1^*\xi-E_1.
\]
By (13), \(D_1|_{E_1}\) is nef. The ordinary blow-up formula gives
\[
D_1^4=\xi^4-n.
\tag{18}
\]

Take a common full base resolution \(Y\to P_1\to P\), and use the same symbols for pulled-back line classes. Write
\[
D_0=b^*\xi,\qquad A=D_0-D_1,\qquad
M=D_0-F=D_1-R,\qquad R=F-A\ge0.
\]
Here \(A\) is the total transform of \(E_1\). Split the effective divisor \(R\) into
\[
R=R_\gamma+R_{\mathrm{out}},
\]
where \(R_\gamma\) consists of prime divisors whose original image is contained in \(\gamma\), including those mapping to points of \(\gamma\).

Suppose \(\gamma\) is not contained in a higher-dimensional base component. This holds for the horizontal branch-type curve at its generic rank-one evaluation point. Then
\[
A\,R_{\mathrm{out}}
\]
is an effective surface cycle mapping to finitely many original points of \(\gamma\). On this cycle \(D_0\) is numerically trivial, while \(D_1\) and \(M\) are nef. Define
\[
\boxed{
\mathfrak I_\gamma
=
\int_Y A\,R_{\mathrm{out}}
\bigl(D_1^2+D_1M+M^2\bigr)
\ge0.
}
\tag{19}
\]

Let \(\mathcal L_\gamma\) be the part of the original signed loss
\[
\xi^4-M^4
=\int_YF(D_0^3+D_0^2M+D_0M^2+M^3)
\]
supported on prime exceptional divisors mapping into \(\gamma\). Then
\[
\boxed{
\mathcal L_\gamma
=n+\mathcal R_\gamma-\mathfrak I_\gamma,
\qquad
\mathcal R_\gamma
=
\int_YR_\gamma(D_1^3+D_1^2M+D_1M^2+M^3)
\ge0.
}
\tag{20}
\]

**Proof.** Subtract \(D_1^4\) between \(D_0^4\) and \(M^4\), and use (18). For the divisors in \(R_{\mathrm{out}}\), the difference between the two cubic factors is
\[
\begin{aligned}
&(D_0^3+D_0^2M+D_0M^2+M^3)\\
&\quad-(D_1^3+D_1^2M+D_1M^2+M^3)\\
&=A\bigl(D_0^2+D_0D_1+D_1^2+(D_0+D_1)M+M^2\bigr).
\end{aligned}
\]
The terms containing \(D_0\) vanish after intersection with \(R_{\mathrm{out}}\), because the resulting surface cycle maps to finitely many original points. What remains is exactly (19). All terms defining \(\mathcal R_\gamma\) are nonnegative because the image of \(R_\gamma\) on \(P_1\) lies in \(E_1\), where \(D_1\) is nef. This proves (20). \(\square\)

Equation (20) keeps point valuations as well as curve valuations. It shows precisely why making the exceptional inverse image nef does not alone prove the original aggregate sign. The possible moving-volume gain over this support is
\[
\mathfrak I_\gamma-n-\mathcal R_\gamma.
\]
For isolated support, \(\mathfrak I_\gamma=0\). In general, a sufficient missing estimate is
\[
\mathfrak I_\gamma\le n+\mathcal R_\gamma.
\tag{21}
\]
Neither the normal-bundle selector nor the generic multiplicity budget proves (21).

The contact loss in the companion is the curve-level version of this same term. If another base curve \(\Gamma\ne\gamma\) meets \(\gamma\), its degree after the first blow-up is
\[
D_1\widehat\Gamma
=
\xi\Gamma
-\deg\bigl(\mathcal I_\gamma\mathcal O_{\overline\Gamma}\bigr)^{-1}.
\tag{22}
\]
A formerly nonnegative quotient can therefore become negative. Such a strict transform is not contained in the exceptional inverse image, so the nef-image lemma there does not dispose of it.

## Two further global boundaries

A small flop does not supply an automatic substitute for the interaction estimate. In the determinant-zero case \(n=0\), the companion proves that no vector bundle on the flopped threefold can both agree with \(G\) on the common open set and be nef on the new exceptional fiber. Nefness and determinant degree zero would force its fiber restriction to be \(\mathcal O^{\oplus2}\). Vanishing of the formal conormal cohomology then makes it formally trivial; formal functions give free descent to the contraction base. Reflexive extension across the old codimension-two fiber would force \(G|_C\) to be trivial as well, contradicting (11). A perverse transform must retain either a negative restriction or an additional sheaf or complex defect.

For the large exceptional alternative, the [source-constraint companion](general-determinant-large-source-constraint.md) uses the actual quadratic normalization algebra. If the fixed elliptic center has
\[
H C=h,\qquad N_{C/X}=A\oplus A^{-1},\qquad a=\deg A>h+n_C,
\]
the canonical second-normal tangent extension
\[
0\longrightarrow\mathcal O_C
\longrightarrow\mathcal T_A
\longrightarrow A^2
\longrightarrow0
\]
has nonzero class. Otherwise the relative cotangent sheaf, which becomes generated after twisting by \(2H\), would have a quotient of negative degree \(2h-2a\).

The same companion proves that two independent \(H\)-divisors through this center force \(d\ge6h\). Thus a selected large center with \(d<4h+36\), in the present volume range, satisfies
\[
h^0(\mathcal I_C(H))\le1.
\]
Its image under the complete polarization spans the whole ambient projective space or a hyperplane. These are global restrictions on the actual source, but they neither eliminate the high-span case nor control the interaction in (19).

## Consequence for the remaining volume selector

In the actual range
\[
r\ge2,\qquad k=4,\qquad d>8208,
\]
the [multiplicity selector](general-determinant-curve-multiplicity-selection.md) forces a small rational negative quotient curve with \(LC\le7\), or a negative curve with \(d<4LC+36\).

The results above remove the isolated smooth branch-type curves from the small alternative. More precisely, if all small negative curves are smooth branch-type curves and the complete base supported over each of them is isolated from every base component projecting outside that curve, their aggregate correction is nonpositive. All remaining negative components have \(LC\ge8\); unless one has \(d<4LC+36\), the actual multiplicity argument again gives
\[
2d+163c\le4416,
\]
contradicting the volume range.

Accordingly, failure of the large-degree alternative now requires a small negative curve that is singular, belongs to the selected-line contact case, or interacts with another positive-dimensional base component outside its own inverse image. This is an actual restriction, not a proof that any such configuration exists.

The remaining task is a global bound for the interaction in (19)–(21), or an independent source constraint on the large-degree curve. No universal primitive-volume bound follows yet.
