# Central residue and equality in ordinary-flop compensation

Date: 2026-10-25. Status: a local multiplicity estimate, an extension of logarithmic compensation to centers contained in the support, and an equality-to-nef theorem for the specified histories starting with simple normal crossings support. These are new deductions awaiting independent mathematical review. General histories, arbitrary initial logarithmic defect and unrestricted deformation finiteness remain unresolved.

Continuation: [normal translation](general-normal-translation-compensation.md) proves compensation for every ordinary flop whose center is not contained in the reduced support, including arbitrary contact with the old residue cycle. Together with the contained-center case here, it enlarges the allowed mixed histories while retaining the initial-SNC equality-to-nef conclusion. Contained centers meeting noncentral residue and unrestricted nonordinary histories remain outside that theorem.

## Result

Let \(X\dashrightarrow X^+\) be an ordinary Atiyah flop between smooth projective Calabi–Yau threefolds, with curves \(C\) and \(C^+\). Let \(E\) be a reduced divisor, with strict transform \(E^+\), and use the intrinsic cycle and functional of [logarithmic discriminant compensation](general-log-discriminant-compensation.md):

\[
Z_E=\left[(\Omega_X^1+\mathcal O_Xdf/f)^{**}/(\Omega_X^1+\mathcal O_Xdf/f)\right]_2,
\qquad
\Theta_E=c_2(X)+\frac23E^2-Z_E.
\tag{CR1}
\]

The subscript means the effective codimension-two cycle. Write

\[
Z_E=z_-C+Z_E^{\mathrm{rem}},
\qquad
\operatorname{Supp}Z_E^{\mathrm{rem}}\cap C=\varnothing.
\tag{CR2}
\]

Thus the residue cycle may contain the flop center. The restriction concerns its other components. Put

\[
a=\operatorname{mult}_C(E),\qquad
b=\operatorname{mult}_{C^+}(E^+),\qquad
k=EC=b-a.
\tag{CR3}
\]

For corresponding divisor classes with \(PC=-\delta<0\), one has

\[
\boxed{
\Theta_{E^+}P^+-\Theta_EP
=-\delta\left(2-\frac23(b-a)^2+z_-+z_+\right)\le0,
}
\tag{CR4}
\]

where \(z_+\) is the residue multiplicity along \(C^+\). If \(a,b>0\), the inequality is strict. The only possible zero-cost case has exactly one of \(a,b\) zero and the other a positive multiple of three.

Consequently, take the exact rational shared decomposition

\[
L=P_0+N_0,\qquad
N_0=N_\sigma(L)=\sum_i n_iE_i,\qquad
L|_{E_i}\equiv0.
\tag{CR5}
\]

Suppose a finite directed history makes \(P_0\) nef, all its steps are ordinary Atiyah flops satisfying (CR2) for the current reduced support, and

\[
N_0\Theta_{E_0}\ge0,
\qquad E_0=\operatorname{Supp}N_0.
\tag{CR6}
\]

Then \(c_2(X)L\ge0\). If \(E_0\) has simple normal crossings, there is also the stronger implication

\[
\boxed{c_2(X)L=0\quad\Longrightarrow\quad P_0\text{ and }L\text{ are nef}.}
\tag{CR7}
\]

Disjoint initial exceptional planes satisfy (CR6) with equality. Thus (CR7) strengthens the preceding ordinary-flop theorem in that case. The proof does not assert that every local cost is strictly positive: it follows a residue curve created by a putative zero-cost step to the common contraction endpoint.

## A generic multiplicity bound

Let \(\Gamma\) be any smooth curve generically contained in a reduced divisor \(E\) on a smooth threefold. At its generic point write the completed transverse ring as

\[
R=K[[u,v]],\qquad K=\mathbf C(\Gamma).
\]

Choose a rational coordinate \(s\) along the curve. The absolute Jacobian calculation in [the preceding note](general-log-discriminant-compensation.md#the-absolute-residue-cost-of-an-ordinary-flop) gives

\[
z_\Gamma=\ell_R R/(f,f_u,f_v,f_s).
\tag{CR8}
\]

In particular the derivative along the curve is retained. The presentation by one relation in a rank-four free module and finite-length local duality identify this length with the residue multiplicity, even when the transverse tangent cone is not reduced.

Put \(r=\operatorname{ord}_{(u,v)}f\). If \(r=1\), the divisor is generically smooth along \(\Gamma\), and \(z_\Gamma=0\). Suppose \(r\ge2\), and write

\[
e=f-\frac{uf_u+vf_v}{r}.
\]

Euler's identity for the leading homogeneous term shows that the same ideal in (CR8) has four generators of orders at least

\[
r-1,\quad r-1,\quad r+1,\quad r.
\tag{CR9}
\]

The leading form is allowed to vary with \(s\); no constant-leading-form hypothesis is used here. Truncation at degree \(n\ge r-1\) gives

\[
z_\Gamma\ge
\binom{n+2}{2}
-2\binom{n-r+3}{2}
-\binom{n-r+2}{2}
-\binom{n-r+1}{2}.
\tag{CR10}
\]

Terms with upper argument zero or one vanish. This subtracts an upper bound on the dimension of all generator multiples; no regular-sequence or independence assertion is needed. Completing the square rewrites the right side as

\[
\frac23r^2-\frac13r-\frac{23}{24}
-\frac32\left(n-\left(\frac43r-\frac{11}{6}\right)\right)^2.
\tag{CR11}
\]

An integer nearest the center is admissible for every \(r\ge2\). Its loss is at most \(3/8\), so

\[
\boxed{
z_\Gamma\ge q(r):=
\left\lceil\frac{2r^2-r-4}{3}\right\rceil
\qquad(r\ge2).
}
\tag{CR12}
\]

This bound is an absolute residue estimate for arbitrary generic multiplicity. It is weaker than the constant-leading-form bound in the preceding note, but applies to both sides of a contained-center flop.

## Exact transport on the common blowup

Let \(p:\widetilde X\to X\) and \(q:\widetilde X\to X^+\) be the common blowup, with exceptional quadric \(F\simeq C\times C^+\). For the common strict transform \(\widetilde E\),

\[
p^*E=\widetilde E+aF,
\qquad
q^*E^+=\widetilde E+bF.
\tag{CR13}
\]

The normal bundle of \(F\) is \(\mathcal O_F(-1,-1)\). Restricting (CR13) to its two rulings gives \(E^+C^+=-EC\) and \(b-a=EC\), proving (CR3). No sign is prescribed for \(k\).

Away from the flop curves the two pole sheaves and residue cycles agree. Under (CR2), all remaining residue components miss the common exceptional quadric. Their pairings with \(P\) and \(P^+\) are unchanged. The central contributions have opposite divisor degrees, hence

\[
Z_{E^+}P^+-Z_EP
=\delta(z_++z_-).
\tag{CR14}
\]

Together with the ordinary cubic and Chern formulas,

\[
(E^+)^2P^+-E^2P=\delta k^2,
\qquad
c_2(X^+)P^+-c_2(X)P=-2\delta,
\tag{CR15}
\]

this proves the equality in (CR4). Define its cost coefficient by

\[
\kappa(a,b):=2-\frac23(b-a)^2+z_-+z_+.
\tag{CR16}
\]

If \(a,b\ge2\), (CR12) gives the strict bound

\[
\kappa(a,b)\ge\frac{4ab-a-b-2}{3}>0.
\tag{CR17}
\]

If \(a=1,b\ge2\), then \(z_-=0\) and the same estimate gives \(\kappa(a,b)\ge b>0\). The symmetric case has \(\kappa(a,b)\ge a>0\). If \(a=b=1\), the coefficient is exactly two.

It remains to consider a zero multiplicity. If \(a=b=0\), both supports miss the flop curves and \(\kappa=2\). If exactly one multiplicity is zero, let the other be \(r>0\). The divisor on the zero side does not contain its flop curve. Its intersection with the common quadric gives a leading homogeneous form on the other side which is constant along that side's curve. The preceding constant-leading-form estimate therefore gives

\[
z_-+z_+\ge\frac23r^2-2\quad(r\ge2).
\tag{CR18}
\]

For \(r=1\), both central residues vanish and \(\kappa=4/3\). Equation (CR18) proves nonnegativity in every other case. Because the residue length is an integer, zero cost is possible only when

\[
\{a,b\}=\{0,3m\},\qquad
z_-+z_+=6m^2-2>0,
\qquad m\ge1.
\tag{CR19}
\]

This is only a necessary numerical description of equality; existence for every \(m\) is not asserted.

## Compensation along a complete history

Apply (CR4) at every directed step of the history in (CR5). Append the numerically trivial flops of the [common endpoint construction](general-shared-exceptional-selection.md#the-exact-shared-chern-identity). They give a smooth crepant resolution

\[
g:Z\longrightarrow T,\qquad P_Z=g^*\beta,
\]

where \(\beta\) is nef and the transform \(E_Z\) is the entire reduced exceptional divisor. The accepted numerical-semiampleness input is used exactly as in that construction. The appended flops may be arbitrary smooth flops: they preserve \(\Theta_EP\).

The [endpoint calculation](general-log-discriminant-compensation.md#positivity-at-the-common-endpoint) says

\[
\Theta_{E_Z}g^*\beta
=\widehat c_2(T)\beta
+\sum_B\left(\frac23-\frac1{|G_B|}\right)\beta B\ge0,
\tag{CR20}
\]

where \(B\) runs over singular curves, and \(G_B\subset\mathrm{SL}_2\) is the geometric generic transverse group. Every coefficient in the sum is strictly positive.

Since \(L\) is numerically trivial on the initial support, \(L(2E_0^2/3-Z_{E_0})=0\). The telescoping identity is therefore

\[
\boxed{
c_2(X)L=N_0\Theta_{E_0}
+\Theta_{E_Z}g^*\beta
+\sum_j\delta_j\kappa(a_j,b_j).
}
\tag{CR21}
\]

Every term is nonnegative under (CR6), proving compensation. For SNC initial support, the initial term is exactly

\[
N_0\Theta_{E_0}
=\frac13\sum_i n_i
\left[3e(E_i\setminus D_i)-(K_{E_i}+D_i)^2\right],
\qquad D_i=(E_0-E_i)|_{E_i}.
\tag{CR22}
\]

SNC alone does not ensure its sign. For disjoint exceptional planes each bracket is zero, as already computed in the preceding note.

## A created residue curve prevents equality

Assume now that the initial support is SNC and \(c_2(X)L=0\). Equation (CR21) forces zero endpoint contribution and zero cost at every directed step. Suppose that the history has a first step.

An SNC divisor has generic multiplicity at most two along any curve: three distinct components meet only in codimension three. Thus \(a_1\le2\). By (CR19), the first zero-cost step must have

\[
a_1=0,\qquad b_1=3m\ge3.
\tag{CR23}
\]

It creates a residue component \(\Gamma=C_1^+\) with positive coefficient and

\[
P_1\Gamma=\delta_1>0.
\tag{CR24}
\]

Track this curve through the subsequent directed history. If a later center differs from \(\Gamma\), condition (CR2) forces it to be disjoint from \(\Gamma\), because \(\Gamma\) remains a component of the residue cycle. Such a flop preserves the curve, its residue coefficient and its positive \(P\)-degree. A later center cannot equal \(\Gamma\), because every directed center has negative \(P\)-degree. Induction therefore transports \(\Gamma\) to the nef model with the same positive degree.

The appended \(P\)-trivial flops also cannot contract this curve. On a common resolution, their two divisor classes are pullbacks of the same class on the common contraction. Projection formula preserves the positive degree of its strict transform, even if their centers meet it. The final curve \(\Gamma_Z\) lies in \(E_Z\) and satisfies

\[
g^*\beta\cdot\Gamma_Z=\delta_1>0.
\tag{CR25}
\]

Consequently \(g(\Gamma_Z)=B\) is a curve, rather than a point, and \(\beta B>0\). Since \(E_Z\) is exceptional for the crepant resolution, this curve lies in the singular locus of \(T\). Its term in (CR20) is strictly positive. Orbifold Chern nonnegativity and the nonnegativity of every other term imply

\[
\Theta_{E_Z}g^*\beta>0,
\]

contradicting equality in (CR21). There can therefore be no directed step, so \(P_0\) is already nef.

Finally, \(L\) is nef as well. On a curve contained in the initial support its degree is zero by hypothesis. On every other curve its degree is the sum of a nonnegative \(P_0\)-degree and a nonnegative intersection with the effective divisor \(N_0\). This proves (CR7).

The same equality argument only needs initial multiplicity at most two along curves, together with (CR6); SNC is a convenient sufficient geometric hypothesis and makes the initial defect explicit. It also remains valid if extra allowed steps have strictly positive logarithmic cost, since equality excludes those steps before the curve-tracking argument begins.

## Remaining implication

The result permits support-containing ordinary centers and keeps their central residue with the correct sign. It also upgrades positivity to equality-to-nef for complete histories with the stated initial condition. This repairs the gap between possible local zero cost and the global equality argument in the earlier restricted theorem.

The hypothesis excluding contact with a different residue component remains substantive. Such contact changes the degree of that component's strict transform and introduces a new transport term in (CR14). Nonordinary flops and arbitrary negative initial logarithmic defect are separate gaps. With an initial multiplicity of at least three along a curve, a first zero-cost step could remove an existing central residue instead of creating one; the above equality proof does not cover that case. No unrestricted canonical selector or universal volume bound follows.
