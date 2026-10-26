# Selection by source dualizing sections

Date: 2026-10-27. Status: an actual equivariant ribbon and a stable universal extension sharpen source selection using the dimension of a dualizing section space. Positive smooth base corrections require curve degree at least approximately \(d/4\); the same ribbon has an exact higher-twist vanishing. These deductions await independent review. They do not give a uniform primitive-volume bound.

## Actual setting

Retain the [determinant-base setting](general-determinant-base-curve-control.md), with
\[
d=H^3>8208,\qquad 0\le c=c_2(X)H\le24.
\]
The smooth strict source \(X\) has Picard number one, and its complete primitive free polarization \(H\) has a symplectic deck involution \(\sigma\). All global sections of \(H\) have positive character. Its fixed locus is a disjoint union of smooth elliptic curves \(C_i\). Write
\[
H_i=H|_{C_i},\qquad h_i=\deg H_i,\qquad
P_i=\Gamma\cap C_i,\qquad n_i=\deg P_i.
\]
The established identities are
\[
\sum_i h_i=\frac{2d+c}{3},\qquad \sum_i n_i=4.
\tag{1}
\]

On the smooth quotient resolution \(Z\), let \(E_i\) be the exceptional ruled surface and retain
\[
L=q^*A,\qquad N=2L-B,\qquad
0\longrightarrow\mathcal O_Z(L-B)\longrightarrow G
\longrightarrow\mathcal I_\Delta(L)\longrightarrow0.
\tag{2}
\]
The [actual exceptional restriction](general-quotient-evaluation-base.md#exceptional-evaluation) is
\[
0\longrightarrow
\pi_i^*H_i(P_i)\otimes\mathcal O_{E_i}(1)
\longrightarrow G|_{E_i}
\longrightarrow\pi_i^*H_i(-P_i)
\longrightarrow0.
\tag{3}
\]
Here \(h_i\ge n_i\), so the last line is nef.

The [normal-instability argument](general-determinant-base-branch-control.md#exceptional-surface-and-source-normal-instability) proves that non-nefness of \(G|_{E_i}\) requires
\[
N_{C_i/X}=A_i\oplus A_i^{-1},\qquad
a_i:=\deg A_i>h_i+n_i.
\tag{4}
\]
The splitting follows because a positive normal line on an elliptic curve has no extension obstruction by its negative-degree quotient. This note uses the involution on the actual source ribbon, rather than taking another ordinary thickening.

## The equivariant ribbon splits

**Proposition.** Let \(C\subset X\) be one fixed elliptic curve, let \(H_C=H|_C\), and write \(h=\deg H_C\). Suppose
\[
N_{C/X}=A\oplus A^{-1},\qquad \deg A=a>0.
\]
There is an actual lci ribbon \(R\subset X\), supported on \(C\), with a canonical retraction \(r:R\to C\) and
\[
\boxed{
r_*\mathcal O_R=\mathcal O_C\oplus A^{-1},\qquad
H|_R=r^*H_C.
}
\tag{5}
\]
The second summand is square-zero. Consequently, for every integer \(t\ge1\),
\[
\boxed{
h^1(R,\mathcal O_R(tH))
=h^0(C,A\otimes H_C^{-t}).
}
\tag{6}
\]

**Proof.** Put \(I=\mathcal I_C\), and form the ideal
\[
J=\ker\!\left(I\longrightarrow I/I^2=N_{C/X}^*
\longrightarrow A^{-1}\right).
\tag{7}
\]
The quotient is a line bundle, so adapted regular generators \(u,v\) of \(I\) give
\[
J=(v,u^2).
\]
Thus \(R=V(J)\) is an embedded local complete intersection. Its ideal over the reduction is a square-zero line:
\[
0\longrightarrow A^{-1}\longrightarrow\mathcal O_R
\longrightarrow\mathcal O_C\longrightarrow0.
\tag{8}
\]

Because \(C\) is fixed and \(\sigma\) acts by minus the identity on its normal bundle, \(J\) is \(\sigma\)-stable. The involution acts negatively on the kernel in (8), and positively on the quotient. Averaging by \((1+\sigma)/2\) makes taking invariants exact. Hence restriction gives an isomorphism of sheaves of algebras
\[
\mathcal O_R^+\xrightarrow{\sim}\mathcal O_C.
\tag{9}
\]
Its inverse is the claimed algebra section and defines \(r\). This proves the first equality in (5), including the algebra structure.

The free line bundle \(H\) has positive character on every fixed fiber: at any fixed point, a nonzero value of a positive global section spans that fiber. Therefore the kernel and quotient in
\[
0\longrightarrow A^{-1}\otimes H_C
\longrightarrow H|_R\longrightarrow H_C\longrightarrow0
\tag{10}
\]
have negative and positive characters, respectively. Taking invariants identifies \((H|_R)^+\) with \(H_C\). Multiplication extends this invariant lift to
\[
r^*H_C\longrightarrow H|_R.
\]
It is an isomorphism modulo the square-zero ideal, hence an isomorphism by Nakayama's lemma. This proves the second equality in (5).

Projection along the finite retraction now gives
\[
r_*\mathcal O_R(tH)
=H_C^t\oplus(H_C^t\otimes A^{-1}).
\tag{11}
\]
Since \(t h>0\), the first summand has no first cohomology. Serre duality on the elliptic curve proves (6). \(\square\)

This splitting uses the actual involution. An arbitrary ribbon with the same conormal line does not come with either algebra splitting or the displayed restriction of \(H\).

## Selection by a space of dualizing sections

The dimension of the dualizing section space gives a stronger source criterion.

**Lemma.** Let \(T\subset X\) be a nonempty pure Cohen–Macaulay curve that is generically a local complete intersection. Suppose an \(u\)-dimensional subspace
\[
U\subset H^0(T,\omega_T(-H)),\qquad u\ge1,
\]
generates \(\omega_T(-H)\) at every generic curve point. Then
\[
\boxed{
d\le\frac{2(u+1)}{u}\,H\cdot T.
}
\tag{U1}
\]

**Proof.** Kodaira vanishing, Serre duality on \(X\), and local duality give
\[
\operatorname{Ext}^1_X(\mathcal I_T(H),\mathcal O_X)
\simeq H^0(T,\omega_T(-H)).
\tag{U2}
\]
The inclusion of \(U\) defines the universal extension
\[
0\longrightarrow U^*\otimes\mathcal O_X
\longrightarrow F
\longrightarrow\mathcal I_T(H)
\longrightarrow0.
\tag{U3}
\]

The sheaf \(F\) is already reflexive; taking a hull is unnecessary. At a generic curve point, the lci ideal has a two-generator presentation. Generic generation in (U2) means that at least one component of the extension vector is a unit in the local dualizing module. The resulting extension is locally free there. At each closed point, \(\mathcal I_T\) has depth at least two because \(T\) is Cohen–Macaulay. The depth lemma applied to (U3) gives depth at least two for \(F\). Away from \(T\), the extension is locally free. Thus \(F\) is torsion-free, locally free in codimension two, and satisfies the depth condition for reflexivity.

We next prove \(H\)-slope stability. Suppose a proper saturated subsheaf \(A\subset F\) destabilizes. Its slope is positive, so primitivity and Picard number one imply
\[
c_1(A)\equiv kH,\qquad k\in\mathbf Z_{\ge1}.
\tag{U4}
\]
It cannot be contained in the trivial subbundle in (U3). Write
\[
K=A\cap(U^*\otimes\mathcal O_X).
\]
The image of \(A\) in \(\mathcal I_T(H)\) has rank one and is of the form \(\mathcal I_S(H-D)\), with \(D\) effective. Since \(K\) is a subsheaf of a trivial bundle, its determinant has nonpositive numerical class. Adding first Chern classes therefore forces
\[
k=1,\qquad D=0,\qquad c_1(K)\equiv0.
\tag{U5}
\]

Moreover, \(K\) is saturated in \(U^*\otimes\mathcal O_X\), because its quotient injects into the torsion-free sheaf \(F/A\). The Plücker map of \(K\) is constant: a nonzero component of the determinant map trivializes its numerically trivial determinant, since a numerically trivial effective divisor is zero. Thus
\[
K=W\otimes\mathcal O_X
\]
for a constant proper subspace \(W\subsetneq U^*\). The induced map \(A/K=\mathcal I_S(H)\to F/K\) splits the pullback of the quotient extension
\[
0\longrightarrow(U^*/W)\otimes\mathcal O_X
\longrightarrow F/K
\longrightarrow\mathcal I_T(H)
\longrightarrow0.
\tag{U6}
\]

This contradicts independence of the classes in \(U\). Indeed, \(\mathcal I_S\subset\mathcal I_T\), and the quotient \(Q=\mathcal I_T/\mathcal I_S\) is supported in codimension at least two. On the smooth threefold,
\[
\operatorname{Ext}^1_X(Q(H),\mathcal O_X)=0:
\]
the sheaves \(\mathcal Hom(Q(H),\mathcal O_X)\) and \(\mathcal Ext^1(Q(H),\mathcal O_X)\) both vanish by the codimension bound. Hence restriction is injective:
\[
\operatorname{Ext}^1_X(\mathcal I_T(H),\mathcal O_X)
\hookrightarrow
\operatorname{Ext}^1_X(\mathcal I_S(H),\mathcal O_X).
\tag{U7}
\]
A nonzero constant quotient of the independent universal extension vector cannot vanish under this injection. Therefore (U6) cannot split after restriction, proving stability.

Finally,
\[
\operatorname{rk}F=u+1,\qquad c_1(F)=H,\qquad c_2(F)=[T].
\]
The rank-\((u+1)\) [Bogomolov inequality, in the form of Langer's Theorem 3.13](https://ems.press/content/serial-article-files/26645#page=11), gives
\[
0\le
\bigl(2(u+1)c_2(F)-u\,c_1(F)^2\bigr)H
=2(u+1)H\cdot T-u d.
\]
This is (U1). \(\square\)

Generic generation is an explicit hypothesis here. For a reducible curve, a section space supported only on some components does not satisfy it. In the applications below, the required section spaces are generically nonzero on every component of the chosen source curve.

## Direct source selection

The accepted [source-curve criterion](general-small-wall-continuation.md#a-source-curve-obstruction) says
\[
T\subset X\text{ pure CM},\qquad
H^0(T,\omega_T(-H))\ne0
\quad\Longrightarrow\quad
d\le4H\cdot T.
\tag{12}
\]
For the actual ribbon in (5),
\[
H\cdot R=2h,\qquad p_a(R)=1+a.
\tag{13}
\]
If \(a>h\), equation (6) gives
\[
h^1(R,H)=a-h>0.
\tag{14}
\]
By [curve duality](https://stacks.math.columbia.edu/tag/0E31), (14) supplies the section required in (12). Therefore
\[
\boxed{
a>h\quad\Longrightarrow\quad d\le8h.
}
\tag{15}
\]
More generally, the same conclusion holds whenever \(H^0(C,A\otimes H_C^{-1})\ne0\), including the degree-zero equality \(A\simeq H_C\).

The full section space in (14) is generically generating on the ribbon. Applying (U1) with \(u=a-h\) strengthens (15) to
\[
\boxed{
d\le4h\left(1+\frac1{a-h}\right).
}
\tag{15a}
\]
For \(a-h\ge2\), the line \(A\otimes H_C^{-1}\) is globally generated on \(C\), so the universal extension is a vector bundle. For \(a-h=1\), it is still reflexive, and (15a) recovers \(d\le8h\).

Combining (4) and (15) proves the actual improvement:
\[
\boxed{
G|_{E_i}\text{ non-nef}\quad\Longrightarrow\quad d\le8h_i.
}
\tag{16}
\]
The older \(48h_i\) bound required a third thickening of a possibly nonsplit ribbon. No such thickening is needed here.

In particular,
\[
h_i<d/8\quad\Longrightarrow\quad G|_{E_i}\text{ nef}.
\tag{17}
\]
The sum in (1) consequently allows at most five exceptional surfaces supporting non-nefness:
\[
\#\{i:G|_{E_i}\text{ non-nef}\}
\le\frac8d\sum_i h_i
=\frac{16}{3}+\frac{8c}{3d}<6.
\tag{18}
\]
This is a consequence of a source curve, but it remains a count rather than a volume bound.

## The bad section and the exact upper normal degree

The location of every exceptional negative curve can be determined without assuming determinant degree four.

**Proposition.** On a fixed exceptional surface with (4), the only integral curve that can carry a negative quotient of \(G\) is the smooth section
\[
s_i:C_i\longrightarrow
E_i=\mathbf P_{C_i}(N_{C_i/X}^*)
\]
defined by the negative quotient
\[
N_{C_i/X}^*\twoheadrightarrow A_i^{-1}.
\tag{19}
\]
Moreover,
\[
\boxed{
N\cdot s_i(C_i)=2h_i-a_i\ge2,\qquad
h_i+n_i<a_i\le2h_i-2.
}
\tag{19a}
\]

**Proof.** Suppress the index and denote the section in (19) by \(S_-\). Its divisor class on \(E=\mathbf P(A\oplus A^{-1})\) is
\[
\mathcal O_E(S_-)=\mathcal O_E(1)\otimes\pi^*A^{-1}.
\]
Consequently the first line bundle in (3) is
\[
\mathcal O_E(S_-)\otimes\pi^*(A\otimes H_C(P)).
\tag{20}
\]
For every integral curve \(D\ne S_-\), the first factor has nonnegative intersection with \(D\). The second factor has positive degree on every horizontal curve; on a ruling fiber the full line in (20) has degree one. Thus (20) is nef on every integral curve other than \(S_-\). Since the quotient line in (3) is nef, so is \(G\) on each such curve, including after finite pullback to a smooth curve. Hence only \(S_-\) can support a negative quotient. This proves (19), regardless of whether \(E\) is a fixed determinant divisor.

The restriction of the full anti-invariant line is
\[
N|_{s(C)}=H_C^2\otimes A^{-1}.
\tag{21}
\]
It is globally generated. A generated degree-zero line on an elliptic curve is trivial and contracts that curve. The [full anti-invariant fiber theorem](general-ulrich-fiber-selection.md#every-positive-dimensional-fiber-is-a-reduced-line) excludes such a contraction: every positive-dimensional scheme fiber is one reduced rational line. A degree-one line bundle on an elliptic curve is not globally generated. Hence (21) has degree at least two, proving (19a). \(\square\)

The same upper bound applies to the negative normal section for any unstable fixed center, independently of whether it occurs in the determinant base. In particular, (6) now gives an exact obstruction to repeating (15) with a higher twist:
\[
\boxed{
H^1(R,tH)=0\qquad(t\ge2).
}
\tag{22}
\]
The original ribbon supplies positive dualizing cohomology precisely at the first twist in the strict instability range relevant here.

## First-jet correction on the elliptic section

The next statement concerns the reduced smooth base model of the [tautological correction calculation](general-determinant-tautological-contraction.md#a-smooth-tautological-base-curve). It is not asserted for arbitrary transverse evaluation ideals.

Let \(C'=s(C)\), let \(Q\) be its negative quotient of \(G|_{C'}\), and put
\[
q=\deg Q<0,\qquad n_C=N\cdot C'=2h-a.
\]
Restriction of (3) gives
\[
0\longrightarrow H_C(P)\otimes A^{-1}
\longrightarrow G|_{C'}
\longrightarrow H_C(-P)
\longrightarrow0.
\tag{23}
\]
The negative quotient cannot factor through the nonnegative right-hand line. Consequently its restriction to the left-hand line is nonzero, and
\[
q\ge h+n-a.
\tag{24}
\]
Since \(n_C\ge2\), the kernel \(K\) of \(G|_{C'}\twoheadrightarrow Q\) has positive degree. On the elliptic curve,
\[
\operatorname{Ext}^1(Q,K)=H^1(K\otimes Q^{-1})=0,
\]
so \(G|_{C'}=K\oplus Q\).

If the full tautological base ideal is the reduced ideal of this smooth section near the entire section, first-jet generation gives
\[
q\ge-n_C.
\tag{25}
\]
The correction from blowing up the corresponding tautological base curve is
\[
\delta=-n_C-2q.
\]
Equations (24)–(25) therefore yield
\[
\boxed{
\delta\le
\min\{\,3a-4h-2n,\;2h-a\,\}
\le\frac{h-n}{2}.
}
\tag{26}
\]
In particular, a positive correction requires
\[
a>\frac{4h+2n}{3},
\tag{27}
\]
in addition to the unconditional source bound \(h\ge d/8\).

The maximum in (26) occurs where the two linear upper bounds meet, at \(a=(3h+n)/2\). Its dependence on \(h\) persists; the first-jet inequality does not make the correction uniformly bounded.

However, (27) gives
\[
a-h>\frac{h+2n}{3}.
\]
The universal-extension estimate (15a) therefore yields the stronger selection
\[
\boxed{
\delta>0\quad\Longrightarrow\quad d<4h+12.
}
\tag{28}
\]
This is stronger than \(h\ge d/8\), although it still gives a lower bound on the selected degree.

## Horizontal source selection

Let \(C\subset Z\) be an integral horizontal non-nef base curve, not a component of \(\Delta\). Use the [branch-control notation](general-determinant-base-branch-control.md)
\[
l=L\cdot C,\qquad b=B\cdot C,\qquad
g=g(\overline C),\qquad z=\deg Z_C.
\]
In the branch alternative \(b>l+z\), the actual finite flat double lift
\[
D=\overline C\times_Z\widetilde X
\]
has a finite birational map to a reduced pure source curve \(R\subset X\), with \(H\cdot R=2l\). Write
\[
\dim U_C=u=h^0\!\left(\overline C,
\omega_{\overline C}\otimes(B-L)|_{\overline C}\right).
\tag{H1}
\]
Pullback to \(D\), followed by the finite-duality injection into \(\omega_R(-H)\), supplies an \(u\)-dimensional section space generically generating on every component of \(R\), whenever \(u>0\). At each generic component, the finite birational map is an isomorphism and a nonzero pulled-back base section is a unit. The reduced source curve is generically lci. Thus (U1) gives
\[
\boxed{
0<u\quad\Longrightarrow\quad
d\le4l\left(1+\frac1u\right),\qquad
g-1+b-l\le u.
}
\tag{H2}
\]
The last inequality is Riemann–Roch on \(\overline C\). This strengthening uses the actual source lift and does not assume that the whole determinant base is smooth.

There is a further consequence when the corresponding tautological base component satisfies the reduced smooth base hypothesis. Its projection is generically the unique negative quotient over \(C\), so this smooth tautological curve is the normalization \(\overline C\). Write \(q\) for its negative quotient degree. Then
\[
q\ge l-b+z,\qquad
\delta=2g-2-(2l-b)-2q.
\tag{H3}
\]
If \(\delta>0\), put \(t=g-1+b-l\). Since \(\delta\) is an integer,
\[
t\ge b-l-1,\qquad
t\ge l-\frac b2+z+\frac12.
\]
Taking one third of the first bound and two thirds of the second gives
\[
0<\frac{l+2z}{3}\le t\le u.
\tag{H4}
\]
Consequently,
\[
\boxed{
\delta>0\quad\Longrightarrow\quad
d\le4l+\frac{12l}{l+2z}\le4l+12.
}
\tag{H5}
\]
The contact alternative has rational normalization and quotient degree minus one, so it has no positive correction in this model and supplies no omitted case.

First-jet generation also gives \(\delta\le-q\), while \(g\ge0\) gives \(q\ge b-2l-2\). Combining these with (H3) yields the useful separate estimate
\[
\boxed{
\delta\le
\min\{b-l-z,\;2l+2-b\}
\le\frac{l-z+2}{2}.
}
\tag{H6}
\]
Neither (H5) nor (H6) is a formula for an arbitrary singular or nonreduced transverse base ideal.

## Fixed divisor and joint degree budget

The stronger ribbon bound also extends the fixed-divisor exclusion to every determinant degree \(r\ge2\).

**Corollary.** If \(r\ge2\), every exceptional divisor fixed by the determinant system is \(G\)-nef.

**Proof.** Write its fixed divisor as \(F_W=\sum_i e_iE_i\), and put \(M=N-F_W\). If \(e_i>0\) and \(G|_{E_i}\) were non-nef, (16) would give \(h_i\ge d/8\). The [nef-intersection volume estimate](general-determinant-base-curve-control.md#fixed-exceptional-divisors-in-degree-four), using \(N^2E_i=4h_i\), would imply
\[
\operatorname{vol}(M)
\le\frac{(MN^2)^3}{(N^3)^2}
\le2d\left(\frac34\right)^3
=\frac{27d}{32}.
\]
On the other hand, the actual finite-image degree estimate gives
\[
\operatorname{vol}(M)\ge r\deg\Sigma
\ge2\deg\Sigma\ge\frac{8d}{9}-30.
\]
Their combination forces
\[
d\le\frac{8640}{13}<665,
\]
contrary to the standing range. \(\square\)

Assume \(r\ge2\) for the joint count below. After removing the determinant fixed divisor, the two-general-members argument in [actual base-curve control](general-determinant-base-curve-control.md#a-horizontal-base-degree-budget) applies to every one-dimensional base component that is not contained in a fixed divisor. This includes every exceptional non-nef section, by the corollary.

Every exceptional non-nef section now has \(L\)-degree at least \(d/8\), just as every unresolved large horizontal component does. They therefore share the same budget
\[
\sum_C L\cdot C\le LM^2\le\frac{10d-c}{6},
\]
and their combined number is at most thirteen. The exceptional contribution is not an additional allowance of five on top of thirteen.

For the reduced smooth base model, (28) and (H5) sharpen the joint selection further: every positive-correction component has \(L\)-degree at least \((d-12)/4\). The same budget bounds their total number by six when \(d>8208\). At most two of them can be exceptional sections, by (1) and (28).

## Remaining requirement

The new mechanism still does not supply an upper bound below \((d-12)/4\) for any of these selected degrees. The ribbon's exact cohomology and (19a) explain why increasing the polarization twist fails. The first-jet bounds (26) and (H6) still permit a correction proportional to \(d\).

For example, take the numerical values \(d=48m\), \(c=12\), and two exceptional centers with
\[
h=16m+2,\qquad a=24m+4,\qquad n=2,\qquad
q=-8m,\qquad n_C=8m.
\]
For \(m\ge1\), these satisfy the fixed-degree sums, the universal-extension inequality, the normal-degree bound, and the first-jet degree inequality. Their total correction is \(d/3\), compatible with the established required correction of asymptotic size \(2d/9\). This is only numerical compatibility, not an asserted compact Calabi–Yau realization.

Thus the actual involution and the stable universal extension substantially strengthen source selection. A global constraint on the selected curve degrees, a covering mechanism, or further control of the determinant evaluation ideal is still needed to bound primitive volume. No such mechanism is proved here.
