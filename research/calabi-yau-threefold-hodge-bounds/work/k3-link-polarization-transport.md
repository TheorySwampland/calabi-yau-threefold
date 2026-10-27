# Polarization transport across a K3 link

Date: 2026-10-27. Status: a new exact transport identity for actual ample bundles, pending separate mathematical review. The proof uses endpoint-weight sections and does not require the rational ruling of the link to extend to a morphism.

## Statement

Let \((V,S_0+S_\infty)\) be a smooth projective threefold with two disjoint smooth K3 boundaries and

\[
K_V+S_0+S_\infty\sim0.
\tag{1}
\]

Use the multiplicative-group action and the orbit identification of the two boundaries from [the localization argument](link-localization.md). Write their common K3 surface as \(S\), and put

\[
N_0=N_{S_0/V},\qquad N_\infty=N_{S_\infty/V}.
\tag{2}
\]

The [normal-defect argument](link-divisor-budget.md) supplies an actual effective divisor \(E\) on \(S\) with

\[
N_0+N_\infty\sim-E.
\tag{3}
\]

Let \(P\) be an ample line bundle on \(V\), let \(H_0=P|_{S_0}\), \(H_\infty=P|_{S_\infty}\), and let \(\ell>0\) be its degree on a general orbit closure. There is an effective rational divisor \(W\) on \(S\) such that

\[
\boxed{
H_\infty\sim_{\mathbb Q}H_0-\ell N_0-W,
\qquad 0\le W\le\ell E.
}
\tag{4}
\]

The upper inequality is coefficientwise for the actual defect divisor \(E\). Thus the result controls the support as well as the numerical class of the correction. Rational curves and roots are retained in \(E\); no change of K3 ample chamber is made.

## Open cell and normal transition

The source and sink cells are the full normal line bundles,

\[
U_0\simeq\operatorname{Tot}(N_0),
\qquad
U_\infty\simeq\operatorname{Tot}(N_\infty),
\tag{5}
\]

with normal weights \(+1\) and \(-1\). Let \(u\) and \(v\) be their tautological fiber vectors. On the generic orbit their product is invariant, so

\[
uv=f,
\qquad
f\in\mathbb C(S,N_0\otimes N_\infty)^*,
\qquad
E=-\operatorname{div}(f).
\tag{6}
\]

This is the actual rational section used in the normal-defect note. Its effective negative divisor is fixed by the link, up to multiplication of \(f\) by a nonzero constant.

After replacing \(P\) by a positive power, it admits a \(\mathbb G_m\)-linearization. The standard linearization result for line bundles on normal varieties is recalled in [Brion, *On linearization of line bundles*, introduction and Theorem 2.14](https://arxiv.org/pdf/1312.6267). All formulas below are homogeneous in this replacement, so division by that power recovers the original \(P\).

On each open cell the linearized bundle is the pullback of its restriction to the zero section, with the corresponding fiber character. On a line-bundle total space, a homogeneous section of polynomial degree \(j\ge0\) has the form

\[
u^j a,
\qquad
a\in H^0(S,H_0-jN_0),
\tag{7}
\]

and analogously with \(v,H_\infty,N_\infty\). This follows from the graded algebra

\[
p_*\mathcal O_{\operatorname{Tot}(N)}
=\bigoplus_{j\ge0}N^{-j}.
\tag{8}
\]

Index section weights so that the source weight is zero and polynomial degree on \(U_0\) increases the weight. On the general orbit closure \(\mathbb P^1\), the two endpoint weights of \(P\) differ by \(\ell\). Thus the two endpoint weights of \(P^n\) are \(0\) and \(n\ell\).

## Endpoint section transport

For \(n\) sufficiently large, the bundles \(nH_0,nH_\infty\) are globally generated, and Serre vanishing gives surjective restrictions

\[
H^0(V,P^n)\longrightarrow H^0(S_i,nH_i)
\qquad(i=0,\infty).
\tag{9}
\]

Indeed, \(H^1(V,P^n(-S_i))=0\). These maps are equivariant. Since the group fixes each boundary pointwise, all sections on that boundary have its single endpoint weight. Passing to this weight space in (9) therefore still gives a surjection.

Take a source-weight section \(\sigma_0\). Its descriptions on the two cells have the form

\[
\sigma_0|_{U_0}=s_0,
\qquad
\sigma_0|_{U_\infty}=v^{n\ell}t_\infty,
\tag{10}
\]

where

\[
s_0\in H^0(S,nH_0),
\qquad
t_\infty\in H^0(S,nH_\infty-n\ell N_\infty).
\tag{11}
\]

The source-weight lift is unique: a source-weight section vanishing on \(S_0\) vanishes on all of \(U_0\) by (7), hence vanishes on \(V\). Moreover, ratios of two source-weight sections are invariant rational functions. Under the orbit identification they give the same rational function on the two copies of \(S\). Consequently the transport \(s_0\mapsto t_\infty\) is multiplication by one fixed rational section

\[
a\in\mathbb C\bigl(S,nH_\infty-n\ell N_\infty-nH_0\bigr)^*.
\tag{12}
\]

Global generation of \(nH_0\) makes \(a\) regular. At any point of \(S\), choose a source section that does not vanish there; its transported section is regular, so their quotient has no pole at that point. Therefore

\[
A_0:=\operatorname{div}(a)\ge0,
\qquad
nH_\infty-n\ell N_\infty
\sim nH_0+A_0.
\tag{13}
\]

The sink-weight construction gives sections

\[
\sigma_\infty|_{U_\infty}=s_\infty,
\qquad
\sigma_\infty|_{U_0}=u^{n\ell}t_0,
\tag{14}
\]

and multiplication by a regular rational section

\[
b\in\mathbb C\bigl(S,nH_0-n\ell N_0-nH_\infty\bigr)^*.
\tag{15}
\]

Thus

\[
A_\infty:=\operatorname{div}(b)\ge0,
\qquad
nH_0-n\ell N_0
\sim nH_\infty+A_\infty.
\tag{16}
\]

## Exact divisor bound

Choose nonzero \(\sigma_0,\sigma_\infty\) as above. Their quotient satisfies

\[
\frac{\sigma_\infty}{\sigma_0}
=u^{n\ell}\frac{t_0}{s_0}
=v^{-n\ell}\frac{s_\infty}{t_\infty}.
\tag{17}
\]

Using \(uv=f\), \(t_\infty=a s_0\), and \(t_0=b s_\infty\), cancellation in the common function field gives

\[
ab=f^{-n\ell}.
\tag{18}
\]

Rescaling equivariant frames can multiply both sides by a nonzero constant, which has no effect on their divisors. Taking divisors in (18) and using (6) proves the coefficientwise identity

\[
A_0+A_\infty=n\ell E.
\tag{19}
\]

Now set \(W=A_\infty/n\). Equation (16) gives the line-bundle identity in (4), while (19) gives its two inequalities. Dividing by an initial linearizing power of \(P\), if one was used, proves the statement for the originally given ample bundle.

This proof takes place in the two actual open cells and their common function field. It avoids forming a base change of \(V\) along a rational ruling, which would be unjustified at an indeterminacy curve.

## Path identity

Consider a normally matched K3 path with endpoint normals \(N_-\) and \(N_+\), and internal link defects \(E_1,\ldots,E_k\). Transport the boundary data to one K3 using the actual orbit identifications and gluing maps. Normal matching gives

\[
E:=\sum_{i=1}^k E_i\sim N_-+N_+.
\tag{20}
\]

Let \(H_-\) and \(H_+\) be the two endpoint restrictions of one ample bundle on the whole path. For link \(i\), let \(\ell_i\) be its generic orbit degree and let \(W_i\) be the divisor in (4). Set

\[
L=\sum_{i=1}^k\ell_i,
\qquad
Z=\sum_{i=1}^k\left(\ell_i\sum_{j<i}E_j+W_i\right).
\tag{21}
\]

The incoming normal of link \(i\) is \(-N_-+\sum_{j<i}E_j\). Telescoping (4) therefore gives

\[
\boxed{
H_+\sim_{\mathbb Q}H_-+L N_--Z,
\qquad 0\le Z\le LE.
}
\tag{22}
\]

For example, the coefficient of \(E_j\) in the upper bound obtained from (21) is \(\sum_{i\ge j}\ell_i\le L\). The inequalities retain every root component of every link defect. For a path with no internal link, take \(L=0\), \(E=Z=0\).

If the endpoint normals are nef isotropic classes

\[
N_-=mF,\qquad N_+=nG,
\qquad F^2=G^2=0,
\tag{23}
\]

then nefness and (22) imply the useful monotonicity

\[
F\cdot H_+\le F\cdot H_-,
\qquad
G\cdot H_+\ge G\cdot H_-.
\tag{24}
\]

For the second inequality, use \(G\cdot Z\le L G\cdot E=Lm(F\cdot G)\). These are inequalities between the actual endpoint restrictions; equality of \(H_-\) and \(H_+\) is not assumed.

## Remaining joint problem

The identity (22) makes the polarization available to a simultaneous endpoint analysis. Effective K3 curves are not generally nef, so the effective correction terms in (22) cannot be treated as nef terms in endpoint cancellation. In particular, (22) alone does not bound \(F\cdot G\) in (23), nor the multiplicity of a negative root in \(E\).

The result is a necessary identity for an actual projective path. A uniform topology bound still requires constraints from the two ambient endpoint restriction cones, or another mechanism controlling the total defect.
