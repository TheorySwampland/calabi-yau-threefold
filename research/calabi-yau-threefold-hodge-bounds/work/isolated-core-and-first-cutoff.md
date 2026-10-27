# Isolated core and first cutoff

Date: 2026-10-27. Status: new exact attachment cases for repeated no-contact cores and the first genuine parameter cutoff, pending separate mathematical review. A general canonical-multidegree line bundle restricts completely to two small test cycles. An obstruction would produce a nef square-zero cycle of canonical degree four, excluded in the actual source. Their full section spaces then bound the actual non-Cartier base-cluster length by the known intrinsic quartic weight.

## Result

Use the actual smooth canonical resolution, with

$$
K=K_\Sigma,\qquad V=K^2\ge730,\qquad
|K|=|M|+Z,\qquad a=KZ\le3V/10+6.
\tag{1}
$$

Let \(F\) be a minimal Francia core, \(E\) its positive prime, and \(m\) the coefficient of \(E\) in \(Z\). Let \(\ell_F\) be the length of the actual complete base cluster of a general line bundle \(G\) of canonical multidegree at its unique general base point on \(E\), as in the [higher-core base-cluster theorem](higher-core-base-cluster-bound.md#the-general-base-ideal-is-curvilinear).

Two further equalities hold with arbitrary positive attachments:

$$
\boxed{
FR=0\text{ for every canonical-null prime }R
\quad\Longrightarrow\quad \ell_F=1
\quad\text{for every }m.
}
\tag{2}
$$

Here the full core may contain null components; “no contact” means that its intersection with the full null locus is zero.

For a trivial-character external \(A_{N-1}\) chain disjoint from the full core, suppose

$$
e_N=2<N,\qquad m>2.
\tag{3}
$$

Then

$$
\boxed{\ell_F\le2=b_F.}
\tag{4}
$$

The cases \(m\le2\) already have full parameter weight. Equations (2) and (4) add these rows to the exact attachment theorem in [the higher-core bound](higher-core-base-cluster-bound.md#result). If every core belongs to its previous exact scope or one of (2)–(3), then

$$
\boxed{Q_4(R)\simeq\mathcal Q(Z)\simeq\mathcal Q(D),
\qquad q_4(R)=w,\qquad 2q_4(R)\le10+V-3r.}
\tag{5}
$$

The still-unresolved equality cases are trivial-character external blocks with \(b_F<m\) outside (3), including overflow when \(e_N=N<m\). The argument does not treat \(D_{N+1}\) as an available truncated cycle.

## A generic restriction obstruction has a numerical cost

Fix an actual subcycle \(A\le Z\). For general \(G\) of canonical multidegree, suppose

$$
H^1(Z-A,G-A)\ne0.
\tag{6}
$$

Choose a coefficientwise minimal nonzero supporting cycle \(B\le Z-A\). The [minimal-support lemma](francia-block-adjoint-contraction.md#a-minimal-cohomology-support-has-one-constant) gives \(h^0(\mathcal O_B)=1\), and any nonzero dual section is generically regular. Write

$$
b=KB,\qquad c=B^2,\qquad x=AB.
\tag{7}
$$

Its finite Cartier zero divisor has length

$$
\delta=\deg\bigl(\omega_B\otimes G^{-1}|_B(A)\bigr)=c+x.
\tag{8}
$$

If \(\delta<p_a(B)=h^1(\mathcal O_B)\), the Abel-divisor dimension argument in the [generic nonspecialness proof](coefficient-one-core-attachment-equality.md#a-general-nonspecialness-variant) places its Picard class in a proper locus. There are finitely many possible \(B\), and restriction of Picard classes is onto, so a general \(G\) avoids every such locus. Necessarily

$$
\boxed{c+2x\ge b+2,\qquad c\ge-b-2.}
\tag{9}
$$

The second inequality follows from \(p_a(B)=h^1(\mathcal O_B)\ge0\). This argument excludes a generically regular dual section on each fixed support directly; it does not assume vanishing on every subcycle of that support beforehand.

For both test cycles used below, \(KA-p_a(A)=2\). The strict fixed-cycle genus inequality applied to \(A+B\) gives

$$
p_a(A)+p_a(B)+AB-1\le K(A+B)-1,
\qquad c+2x\le b+2.
\tag{10}
$$

Thus equality holds in (9). Put \(D'=A+B\) and \(e=KD'\). Then

$$
p_a(D')=e-1,\qquad (D')^2=e-4.
\tag{11}
$$

Since \(e\le a<V/2\), Hodge index gives \(e-e^2/V\le4\). If the integer \(e\) were at least five, monotonicity on this interval would give \(e-e^2/V\ge5-25/V>4\). Hence

$$
\boxed{K(A+B)\le4.}
\tag{12}
$$

## Restriction onto twice a no-contact core

Assume (2) and \(m\ge2\). The actual cycle \(2F\) is contained in \(Z\). To check the null coefficients, write \(F=E+T\), let \(c\) be the coefficients of \(T\), and use the full null Cartan matrix \(C\). The zero-contact condition says that the contact vector of \(E\) is \(Cc\). Antinefness of \(Z\) on the null locus gives \(Cz\ge mCc\); other positive components only increase the right side. The nonnegative inverse Cartan matrix gives \(z\ge mc\), proving \(mF\le Z\).

Take \(A=2F\), so \(KA=2\), \(A^2=-4\), and \(p_a(A)=0\). If (6) held, (12) would give \(b\le2\). Write \(y=FB\), so equality in (9) reads

$$
c+4y=b+2.
\tag{13}
$$

For \(b=0\), one has \(y=0\) by no contact, while \(c<0\), contradicting (13). For \(b=1\), the bounds \(0\le p_a(B)\le1\) give \(c\in\{-3,-1\}\). Equation (13) forces \(c=-1\), \(y=1\), making \(B\) a Francia cycle. If its positive prime is the same as that of \(F\), then \(B=F+N\) with \(N\) null, and \(FB=-1\). If it is different, the Francia separation theorem gives \(FB=0\). Both contradict \(y=1\).

For \(b=2\), the strict fixed-cycle genus bound gives \(0\le p_a(B)\le1\), so \(c\in\{-4,-2\}\). Equation (13) forces

$$
B^2=-4,\qquad FB=2,\qquad
D'=2F+B\text{ connected},\quad KD'=4,\quad (D')^2=0.
\tag{14}
$$

Every component \(C\) of \(D'\) has \(d=KC\le2\) and \(C^2\ge-d-2\). Hodge index gives

$$
\left|D'C-\frac{4d}{V}\right|
\le\frac4V\sqrt{d^2-VC^2}.
\tag{15}
$$

For \(0\le d\le2\), the radius plus the absolute centre is at most \((8+8\sqrt{V+1})/V<1\). Since \(D'C\) is integral, it is zero. Every outside prime meets the effective divisor \(D'\) nonnegatively, so \(D'\) is nef. Its primitive connected reduction is a nef square-zero cycle of canonical degree at most four. This contradicts the actual [primitive nef-cycle floor](atomic-nef-genus-two-cycle-exclusion.md#result), which is \(KA\ge\sqrt{V/2}>4\). Its Cartier descent is already part of that source theorem.

All obstruction cases are impossible. Therefore

$$
\boxed{H^1(Z-2F,G-2F)=0,\qquad
H^0(Z,G)\twoheadrightarrow H^0(2F,G|_{2F}).}
\tag{16}
$$

The target has dimension three by general nonspecialness and Riemann–Roch. On the other hand every multidegree-zero line bundle \(P\) on \(2F\) satisfies

$$
h^0(2F,P)\le
h^0(F,P|_F(-F))+h^0(F,P|_F)\le1+1=2.
\tag{17}
$$

The first line has nef multidegree of total degree one, while the second has degree zero on every component; the full minimal-core line-bundle calculation applies to both.

If the actual base-cluster length were at least two, its local ideal \((x',t^{\ell_F})\) would restrict to a principal Cartier length-two cut \(\zeta\) on \(2F\). All three sections in (16) would vanish on that cut. The line \(G|_{2F}(-\zeta)\) has multidegree zero and would have at least three sections, contradicting (17). This proves (2), with \(m=1\) supplied by the previous theorem.

## Restriction onto the first failed parameter layer

Now assume (3), and use the actual external chain. Since \(m\ge3\) and \(N\ge3\), the numerical inverse-Cartan inequality gives the actual subcycle

$$
A=D_3=3F+2R_1+R_2\le Z,
\qquad KA=3,\quad A^2=-3,\quad p_a(A)=1.
\tag{18}
$$

Suppose (6) held. Equation (12) gives \(b\le1\). If \(b=0\), then \(B\) is a positive null root, with \(c=-2\). The divisor \(A\) has null intersection zero except possibly \(AR_3=1\), when that vertex exists. A positive \(A_n\) root has coefficients one on an interval, so \(AB\le1\), contradicting \(c+2AB=b+2\).

If \(b=1\), again \(c=-1\) or \(-3\). In the first case \(B\) is Francia. A Francia cycle with this same core is a prefix \(F+R_1+\cdots+R_j\): the integer difference identity in the [full-core classification](minimal-core-parameter-weight.md#the-controlling-cycle-and-its-actual-primitive-image) forces precisely one difference equal to one and every internal null correction zero. These prefix cycles are mutually orthogonal of square \(-1\), and \(A\) is the sum of the first three. Thus \(AB\le0\). A Francia cycle with a different core is disjoint from this support. Both alternatives contradict \(c+2AB=b+2\).

The remaining case is \(c=-3\), \(AB=3\). It again gives a connected effective \(D'=A+B\) with \(KD'=4\), \((D')^2=0\), and component canonical degrees at most two. Equations (15) and the same primitive nef-cycle floor exclude it. Thus

$$
\boxed{H^1(Z-D_3,G-D_3)=0,\qquad
H^0(Z,G)\twoheadrightarrow H^0(D_3,G|_{D_3}),\qquad
h^0(D_3,G)=3.}
\tag{19}
$$

The actual partial contraction of the external chain has \(R\sigma_*\mathcal O_{D_3}=\mathcal O_{F_3}\). The ideal-valuation and Euler-characteristic argument proving this in the [weighted divisor construction](minimal-core-parameter-weight.md#the-weighted-divisor-has-a-trivial-dualizing-sheaf) uses only \(\chi(\mathcal O_{D_3})=\chi(\mathcal O_{F_3})=0\), not existence of a parameter at height three. The primitive parameter theorem consequently gives

$$
h^0(D_3,\mathcal O_{D_3})=h^0(F_3,\mathcal O_{F_3})=e_N=2.
\tag{20}
$$

Every multidegree-zero line \(P\) on \(D_3\) has at most three sections by its three prefix layers. More precisely, for the layer \(B_j=F+R_1+\cdots+R_j\), with \(j=1,2\), the line after subtracting the previous prefixes has degree one on \(F\), degree zero on the intermediate tail, and degree \(-1\) on \(R_j\). Sections vanish on the tail and identify with sections of \(P|_F\otimes\mathcal T^j\), a multidegree-zero line on \(F\). Each layer therefore contributes at most one.

If \(h^0(D_3,P)=3\), restriction onto the first layer \(F\) is nonzero. That section is a unit on \(F\). Since \(P\) has degree zero on each external rational component, nonvanishing propagates along the chain. Nakayama makes it a unit on all of \(D_3\), so \(P\simeq\mathcal O_{D_3}\), contrary to (20). Hence

$$
\boxed{P\text{ of multidegree zero on }D_3\quad\Longrightarrow\quad
h^0(D_3,P)\le2.}
\tag{21}
$$

If \(\ell_F\ge3\), restriction of the complete local base ideal to \(D_3\) would give a Cartier length-three cut on which all three sections in (19) vanish. Subtracting that cut produces a multidegree-zero line with three sections, contradicting (21). This proves (4).

## The exact full-scheme consequence

The [torsion-free base-ideal pencil](higher-core-base-cluster-bound.md#a-torsion-free-pencil-bounds-the-quadratic-quotient) gives \(q_4\le\sum_i\ell_{F_i}\). Equations (2) and (4) replace the relevant terms by their exact intrinsic weights. In the combined scope of (5), every term is at most its weight \(b_i\). The independent weighted quotient has dimension \(w=\sum_i b_i\), so the reverse inequality forces equality and the actual restriction map is an isomorphism.

Only the stated test cycles were used. For a higher truncated height, \(KA-p_a(A)\) is larger than two; the argument producing (12) changes. At the endpoint \(e_N=N\), the next truncated prefix cycle is absent. Neither case is covered by the first-cutoff proof.
