# Foliation destabilizer and a curve budget

## Result

Keep the smooth simply connected nonabundant residual setting of [Foliation Chern equality and a surface nef trigger](foliation-chern-equality-splitting.md). Write \(F=T_{\mathcal F}\), \(n=c_1(N)\), and fix an integral ample divisor \(H\). Thus

\[
c_1(F)=-n,\qquad n^2=0,\qquad nc_2(F)=0.
\]

Set

\[
a=nH^2>0,\qquad k=c_2(F)H\ge0,\qquad
\alpha_\varepsilon=(n+\varepsilon H)H,
\qquad 0<\varepsilon<\frac2a.
\]

The parameter may be taken rational, so this is an ample multipolarization after clearing denominators. If \(F\) is not slope-semistable for \(\alpha_\varepsilon\), its saturated destabilizing line \(L\subset F\), with \(\ell=c_1(L)\), satisfies

\[
\boxed{
n\ell\equiv0,\qquad
0\longrightarrow L\longrightarrow F
\longrightarrow I_\Gamma N^{-1}L^{-1}\longrightarrow0,
\qquad
n[\Gamma]=0.
}
\tag{1}
\]

Here \(\Gamma\) is either empty or a pure Cohen–Macaulay curve. There is an exact nonnegative budget

\[
\boxed{k=-\ell^2H+H[\Gamma],\qquad
-\ell^2H\ge0.}
\tag{2}
\]

The first term vanishes precisely when \(\ell\in\mathbf Rn\). The punctual defect also has the exact expression

\[
\boxed{\lambda=2\ell[\Gamma]-2\chi(\mathcal O_\Gamma).}
\tag{3}
\]

If \(H\) is very ample and \(k=1\), instability forces \(\Gamma=\varnothing\). Hence \(F\) is locally free and the completed incidence theorem gives \(e(X)\ge0\). In particular,

\[
\boxed{
k=1,\ e(X)<0
\Longrightarrow
F\text{ is }\alpha_\varepsilon\text{-semistable}
\quad\left(0<\varepsilon<\frac2a\right).
}
\tag{4}
\]

More generally, if a destabilizing line has \(\ell\in\mathbf Rn\) and \(\lambda>0\), then

\[
\boxed{k\ge4,\qquad \lambda\le k(k-3).}
\tag{5}
\]

These are complete deductions from the existing residual identities, generic cotangent positivity, and Hodge index, pending independent review. They neither establish ample semistability in general nor exclude the remaining nonfree stable case.

## Saturated quotient

Choose a destabilizing rank-one subsheaf and saturate it in \(F\). A saturated subsheaf of a reflexive sheaf is reflexive, so this rank-one sheaf is a line bundle \(L\). Since \(F\subset T_X\) is saturated, \(L\subset T_X\) is saturated as well.

The torsion-free rank-one quotient \(B=F/L\) has

\[
B^{**}\simeq N^{-1}L^{-1}.
\]

Consequently \(B=I_\Gamma N^{-1}L^{-1}\) for a subscheme of codimension at least two. At a closed point, the depth lemma in

\[
0\longrightarrow L\longrightarrow F\longrightarrow B\longrightarrow0
\]

gives \(\operatorname{depth}B\ge2\), since \(L\) is locally free and \(F\) is reflexive. The ideal sequence then gives \(\operatorname{depth}\mathcal O_\Gamma\ge1\) wherever \(\Gamma\) is nonempty. Thus \(\Gamma\) has no isolated or embedded zero-dimensional part and is pure Cohen–Macaulay of dimension one.

If \(\Gamma\) is empty, the exact sequence is an extension of line bundles, hence \(F\) is locally free. In particular, positive \(\lambda\) requires \(\Gamma\ne\varnothing\).

## The small-parameter constraint

The dual of the saturated inclusion \(L\subset T_X\) is a rank-one quotient of \(\Omega_X^1\) in codimension one. Generic cotangent positivity therefore gives

\[
\ell H^2\le0,\qquad \ell nH\le0.
\tag{6}
\]

For the second inequality, approximate the nef class \(n\) by ample classes \(n+tH\) and pass to the limit. This is the same generic positivity input used in [Foliation Chern defect](foliation-chern-defect.md).

The slope of \(F\) is

\[
\mu_{\alpha_\varepsilon}(F)=-\frac{\varepsilon a}{2}>-1.
\]

If the integer \(\ell nH\) were negative, then (6) would imply

\[
\mu_{\alpha_\varepsilon}(L)
=\ell nH+\varepsilon\ell H^2
\le-1,
\]

contradicting destabilization. Hence

\[
\ell nH=0.
\tag{7}
\]

The remaining slope condition is \(\ell H^2>-a/2\). No formal determinant normalization is used.

## Mixed Hodge index

The quotient sequence gives

\[
c_2(F)=-n\ell-\ell^2+[\Gamma].
\tag{8}
\]

Intersecting with \(n\), and using \(n^2=nc_2(F)=0\), yields

\[
n\ell^2=n[\Gamma]\ge0.
\tag{9}
\]

On the other hand, (7) and the nef mixed Hodge index inequality give \(n\ell^2\le0\). The relevant inequality, including a nef divisor, is [Langer, Lemma 2.1, p. 2](https://arxiv.org/pdf/2107.03125v2#page=2). Thus both sides of (9) vanish.

This equality also gives the stronger numerical statement \(n\ell\equiv0\). Indeed, the symmetric form

\[
q_n(D_1,D_2)=nD_1D_2
\]

has at most one positive direction, by approximation with ample divisors, and \(q_n(H,H)=a>0\). Its restriction to \(H^\perp\) is negative semidefinite. The class \(\ell\) belongs to this orthogonal complement by (7) and is null by (9), so it belongs to its radical. It is already orthogonal to \(H\), hence lies in the radical of \(q_n\) on the whole divisor space.

For the ample form \(q_H(D_1,D_2)=HD_1D_2\), the nonzero class \(n\) is isotropic and \(\ell\) is orthogonal to it. The usual Hodge index theorem gives

\[
\ell^2H\le0,
\qquad
\ell^2H=0\Longleftrightarrow\ell\in\mathbf Rn.
\tag{10}
\]

Intersecting (8) with \(H\) proves (2). This budget controls the transverse self-intersection; it does not assert that the radical of \(q_n\) consists only of \(\mathbf Rn\).

## The punctual term

Twisting (1) by \(L^{-1}\) gives a section of the rank-two reflexive sheaf \(F\otimes L^{-1}\) with pure curve zero scheme \(\Gamma\). Its determinant is \(N^{-1}L^{-2}\). The rank-two Serre Chern formula on \(K_X\simeq\mathcal O_X\) gives

\[
\begin{aligned}
c_3(F)
&=2p_a(\Gamma)-2-c_1(F\otimes L^{-1})[\Gamma]\\
&=-2\chi(\mathcal O_\Gamma)+(n+2\ell)[\Gamma].
\end{aligned}
\]

Since \(n[\Gamma]=0\) and \(c_3(F)=\lambda\), this is (3). Equivalently it follows directly by expanding the Chern character of (1). The formula is used only when \(\Gamma\ne\varnothing\); for empty \(\Gamma\), local freeness gives \(\lambda=0\).

If \(\ell\in\mathbf Rn\), then \(\ell[\Gamma]=0\), \(\ell^2H=0\), and \(H[\Gamma]=k\). Thus

\[
\lambda=2p_a(\Gamma)-2.
\tag{11}
\]

For very ample \(H\), the pure Cohen–Macaulay curve genus bound used in [Serre target budget](serre-target-budget.md) gives

\[
\lambda\le k(k-3).
\tag{12}
\]

A nonempty such curve therefore has \(k\ge3\), and \(\lambda>0\) requires \(k\ge4\). This proves (5).

When \(k=1\), the nonnegative integral budget (2) has only two possibilities. If \(H[\Gamma]=1\), then \(-\ell^2H=0\), so (12) would give \(\lambda\le-2\), impossible. Thus \(\Gamma=\varnothing\) and \(-\ell^2H=1\). The sheaf \(F\) is locally free, and [Incidence kernel isotropy](incidence-kernel-isotropy.md) gives \(e(X)\ge0\), proving (4).

The next budget exposes a concrete surviving configuration. If \(k=2\) and \(\lambda>0\), the same argument forces

\[
-\ell^2H=1,\qquad H[\Gamma]=1,\qquad
\Gamma\simeq\mathbf P^1,\qquad
\lambda=2\ell[\Gamma]-2,
\qquad \ell[\Gamma]\ge2.
\tag{13}
\]

The degree-one assertion concerns the embedding by the very ample \(H\); a pure degree-one curve is a reduced line. No exclusion of (13) is proved.

## Exact remaining gap

If \(\ell\in\mathbf Rn\), the primitive generator \(M\) with \(N=M^r\) identifies the line factors with powers of \(M\). However, when \(\Gamma\ne\varnothing\), the quotient in (1) is an ideal-twisted line bundle, not a line bundle. The vanishing of \(H^1(X,M^j)\) therefore does not split this extension. Its extension class can lie in a local-to-global contribution supported on \(\Gamma\), just as in the established Serre construction.

If \(\ell\notin\mathbf Rn\), equation (3) retains the intersection \(\ell[\Gamma]\). Generic cotangent positivity controls degrees on general complete-intersection curves, not the sign of \(\ell\) on this fixed null curve. Neither the Hodge budget nor the line-power acyclicity bounds that intersection. Canonicity of the rank-two foliation does not by itself establish canonicity or abundance of this rank-one subfoliation.

Thus the new conclusions constrain an actual global destabilizer and close its second-Chern-degree-one nonfree branch. They leave both the mixed-polarization semistable nonfree case and the transverse destabilizer configuration (13) available.
