# A spherical obstruction for a universal curve ideal

Date: 2026-10-22. Status: new geometric and numerical necessary conditions, with proofs. These arguments await independent review. They do not bound all Fourier–Mukai partners or construct infinitely many partners.

## Setup and result

Let \(X,Y\) be smooth connected projective strict Calabi–Yau threefolds. Write \(q:X\times Y\to X\) and \(p:X\times Y\to Y\). Suppose a closed subscheme \(\mathcal Z\subset X\times Y\) gives an equivalence

\[
\Phi=\Phi_{I_{\mathcal Z}}:D^b(Y)\xrightarrow{\sim}D^b(X).
\tag{1}
\]

Assume \(\mathcal Z\to Y\) is a flat family of nonempty one-dimensional schemes \(C_y\), and

\[
h^0(C_y,\mathcal O_{C_y})=1
\quad\text{for every }y\in Y.
\tag{2}
\]

Condition (2) holds, for example, when all fibers are geometrically connected and reduced. Integral fibers are sufficient; a Gorenstein assumption is unnecessary. The arithmetic genus \(g=h^1(C_y,\mathcal O_{C_y})\) is constant by flatness and (2).

The main new conclusion is:

**Theorem.** If \(\rho(Y)=1\), then \(g\ne1\). If, in addition, the general curve \(C_y\) is integral, then \(g\ge2\).

The second assertion uses the incidence-dominance argument from [the preceding kernel analysis](general-derived-realization.md#the-surviving-curve-ideal-mechanism): the general curves cover \(X\), so genus zero would make \(X\) uniruled. The genus-one obstruction proved here comes from the inverse image of the spherical object \(\mathcal O_X\), rather than from a fibration assumed in the construction.

## The inverse spherical object

Cohomology and base change give a vector bundle

\[
V=R^1p_*\mathcal O_{\mathcal Z},
\qquad \operatorname{rank}V=g,
\qquad p_*\mathcal O_{\mathcal Z}=\mathcal O_Y.
\]

Apply \(Rp_*\) to \(0\to I_{\mathcal Z}\to\mathcal O_{X\times Y}\to\mathcal O_{\mathcal Z}\to0\). Since \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), one obtains

\[
\mathcal H^i(Rp_*I_{\mathcal Z})=
\begin{cases}
V,&i=2,\\
\mathcal O_Y,&i=3,\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
\]

The inverse equivalence has kernel \(I_{\mathcal Z}^{\vee}[3]\). Relative duality for the smooth projection \(p\) therefore identifies

\[
E:=\Phi^{-1}(\mathcal O_X)
=Rp_*(I_{\mathcal Z}^{\vee})[3]
\simeq (Rp_*I_{\mathcal Z})^\vee.
\tag{4}
\]

For the general adjoint-kernel formula, see [Huybrechts, *Fourier–Mukai transforms*](https://homepage.mi-ras.ru/~akuznet/homalg/Huybrechts_Fourier-Mukai_transforms.pdf); here the canonical bundles are trivial. Equation (4) is relative duality applied directly to this formula.

Both cohomology sheaves in (3) are locally free. Put \(W=V^\vee\) and \(F=E[-2]\). The truncation triangle is

\[
\mathcal O_Y[1]\longrightarrow F\longrightarrow W
\xrightarrow{\alpha}\mathcal O_Y[2],
\qquad
\alpha\in H^2(Y,V).
\tag{5}
\]

The object \(F\) is spherical, because it is a shift of the inverse image of \(\mathcal O_X\):

\[
\operatorname{Ext}^i(F,F)=
\begin{cases}
\mathbf C,&i=0,3,\\
0,&\text{otherwise}.
\end{cases}
\tag{6}
\]

If \(g>0\), both \(\mathcal O_Y\) and \(W\) are nonzero. Consequently

\[
\alpha\ne0.
\tag{7}
\]

Otherwise (5) splits and \(\operatorname{End}(F)\) has dimension at least two.

## Exclusion of genus one

Suppose \(g=1\), so that \(V\) is a line bundle.

If \(V\) is numerically nontrivial and \(\rho(Y)=1\), then either \(V\) or \(V^\vee\) is ample. Kodaira vanishing, together with Serre duality and \(K_Y\simeq\mathcal O_Y\), gives

\[
H^2(Y,V)=0
\]

in either case. This contradicts (7).

If \(V\) is numerically trivial, then \(\operatorname{ch}(V)=1\) in rational cohomology. Equation (5) gives

\[
[E]=[W]-[\mathcal O_Y]=0
\quad\text{in }K_{\mathrm{num}}(Y).
\tag{8}
\]

This is also impossible. An equivalence preserves the Euler pairing, whereas \(\mathcal O_X\) is numerically nonzero since

\[
\chi(\mathcal O_X,\mathcal O_x)=1.
\]

Thus \(g\ne1\), including when \(\operatorname{Pic}(Y)\) has torsion. This proves the theorem.

The proof uses (2) for every fiber. A family with only generically integral fibers can have jumping \(h^0(\mathcal O_{C_y})\) at the boundary; then (3) need not consist of two vector bundles, and the genus-one conclusion has not been proved by this argument.

## A restriction on the cohomology bundle

For every \(g>0\), sphericality gives more than the nonvanishing in (7):

\[
\boxed{
H^0(Y,V)=H^1(Y,V)=0,\qquad
\operatorname{End}(W)\xrightarrow{\ \sim\ }H^2(Y,V),
\quad b\longmapsto\alpha\circ b.
}
\tag{9}
\]

To see this, use the cohomology-sheaf hyper-Ext spectral sequence

\[
E_2^{a,b}
=\bigoplus_i
\operatorname{Ext}^a\bigl(\mathcal H^iF,\mathcal H^{i+b}F\bigr)
\Longrightarrow
\operatorname{Ext}^{a+b}(F,F).
\]

Its \(b=-1\) row is \(H^a(Y,V)\), and only the rows \(b=-1,0,1\) occur. The entries \(H^0(V)\) and \(H^1(V)\) survive: the former must vanish because \(\operatorname{Ext}^{-1}(F,F)=0\); the latter contributes to \(\operatorname{End}(F)\), which already contains the surviving scalar identity from bidegree \((0,0)\). Hence both groups vanish.

The relevant differential is

\[
\mathbf C\oplus\operatorname{End}(W)\longrightarrow H^2(Y,V),
\qquad
(a,b)\longmapsto a\alpha-\alpha b.
\tag{10}
\]

Its cokernel survives to \(\operatorname{Ext}^1(F,F)=0\), while its kernel is the one-dimensional scalar identity in \(\operatorname{End}(F)\). These two statements imply the asserted isomorphism in (9).

In particular,

\[
h^2(Y,V)=h^0(Y,\mathcal End(V))\ge1.
\tag{11}
\]

If \(V\) is simple, the extension direction is unique up to scale. Riemann–Roch and Serre duality also give

\[
\int_Y\left(
\operatorname{ch}_3(V)+\frac{c_1(V)c_2(Y)}{12}
\right)
=h^0(Y,\mathcal End(V))-h^0(Y,V^\vee).
\tag{12}
\]

These are constraints on an actual vector bundle associated to the universal curve, not merely on a point-object numerical class. They presently give no bound on \(g\), \(c_1(V)\), or the degree of a fiber curve. Semipositivity of \(V^\vee\) is not assumed: the flatness and connectedness hypotheses above alone do not justify the strongest Hodge-bundle positivity statements for singular families.

## A mixed Chern-character identity

Now assume \(\rho(X)=\rho(Y)=1\), and choose primitive ample generators \(H_X,H_Y\) of the free parts of their Picard groups. Set

\[
d_X=H_X^3,\qquad d_Y=H_Y^3,\qquad
L_X=\frac{H_X^2}{d_X},\qquad L_Y=\frac{H_Y^2}{d_Y}.
\]

Thus \(\int_XH_XL_X=\int_YH_YL_Y=1\). Suppress pullbacks in product expressions. The degree-four Künneth decomposition of the incidence class is

\[
[\mathcal Z]=
\delta_XL_X+mH_XH_Y+\delta_YL_Y,
\tag{13}
\]

where \(\delta_X\) and \(\delta_Y\) are the curve degrees for the two projections at a general fiber. The integral coefficient \(m\) is well defined after discarding torsion. Write the indicated even Künneth components as

\[
\begin{aligned}
\operatorname{ch}_3(I_{\mathcal Z})
&=\cdots+q_3L_XH_Y+w_3H_XL_Y+\cdots,\\
\operatorname{ch}_4(I_{\mathcal Z})
&=\cdots+t_4L_XL_Y+\cdots.
\end{aligned}
\tag{14}
\]

The omitted odd-by-odd component of \(\operatorname{ch}_3\) does not enter the even-cohomology calculation. Then

\[
\boxed{\;
m(t_4-\delta_X\delta_Y)+q_3w_3=1.
\;}
\tag{15}
\]

Here is a direct derivation that fixes the signs. In the Mukai basis \((1,H,L,[\mathrm{pt}])\), the Euler pairing is

\[
\langle(r,c,a,s),(r',c',a',s')\rangle
=rs'-ca'+ac'-sr'.
\tag{16}
\]

Put \(k_X=c_2(X)H_X/24\), \(k_Y=c_2(Y)H_Y/24\), \(a_X=k_X-\delta_X\), and \(a_Y=k_Y-\delta_Y\). The kernel Mukai class is

\[
v(I_{\mathcal Z})=
\operatorname{ch}(I_{\mathcal Z})(1+k_XL_X)(1+k_YL_Y).
\]

Let \(T:H^{\mathrm{even}}(Y,\mathbf Q)\to H^{\mathrm{even}}(X,\mathbf Q)\) be the induced transform. Its relevant columns have the form

\[
\begin{aligned}
T(H_Y)&=(a_Y,w_3,v_4,*),\\
T(L_Y)&=(0,-m,q_3,*),\\
T([\mathrm{pt}]_Y)&=(1,0,a_X,*),
\end{aligned}
\]

where

\[
v_4=t_4-\delta_Xk_Y-\delta_Yk_X+k_Xk_Y.
\]

Pairing the last two columns forces the last coordinate of \(T(L_Y)\) to be \(ma_X\). Pairing the first two columns then gives

\[
ma_Xa_Y-q_3w_3-mv_4=-1.
\]

Since \(v_4-a_Xa_Y=t_4-\delta_X\delta_Y\), this is exactly (15).

If \(\mathcal Z\) is integral, the nef divisor restrictions \(A=H_X|_{\mathcal Z}\) and \(B=H_Y|_{\mathcal Z}\) also satisfy

\[
AB^3=\delta_Xd_Y,\qquad
A^2B^2=md_Xd_Y,\qquad
A^3B=\delta_Yd_X.
\]

The central Khovanskii–Teissier inequality yields

\[
\boxed{\quad
m^2d_Xd_Y\ge\delta_X\delta_Y,\qquad m>0
\quad}
\tag{17}
\]

when both projections have positive-degree curve fibers. This uses the inequality on an integral fourfold, or on a resolution; see [Lazarsfeld, *Positivity I*, §1.6](https://www.math.stonybrook.edu/~roblaz/Reprints/Laz.PAG.Chapt1.pdf). It is not automatically valid for an arbitrary reducible incidence cycle.

Equations (15)–(17) do not bound \(d_X\) or \(d_Y\). The higher mixed Chern coefficients in (15) remain uncontrolled, while (17) supplies a lower bound on their product relative to the curve degrees. The arithmetic genera cancel from (15). These relations therefore identify a missing geometric bound rather than supplying one.

## Consequence for an iterative construction

There is a simple reason that composing curve-ideal equivalences immediately leads beyond normalized rank-one kernels. Suppose \(P\) on \(X\times Y\) and \(Q\) on \(Y\times Z\) are normalized ideal kernels, and at a general pair \((x,z)\) the restrictions to the intermediate threefold \(Y\) are ideals of curves \(C_x,D_z\) of arithmetic genera \(g_C,g_D\). The convolution kernel has generic rank

\[
\begin{aligned}
\operatorname{rank}(Q\circ P)
&=\chi_Y(I_{C_x}\otimes^{\mathbf L}I_{D_z})\\
&=g_C+g_D-2.
\end{aligned}
\tag{18}
\]

Indeed, on a Calabi–Yau threefold

\[
\operatorname{ch}(I_C)=1-[C]+(g_C-1)[\mathrm{pt}],
\]

and Riemann–Roch gives (18); no disjointness assumption is needed for the derived tensor product. Thus, whenever the relevant genera are at least two, the composite cannot be a rank-one ideal kernel, even after a shift and tensoring by line bundles.

This does not rule out an infinite chain of threefolds. It shows that a fixed-source analysis of such a chain must eventually control higher-rank kernels or genuine complexes. As with the earlier spherical-twist example, growth of the kernel rank is not evidence that the target geometry changes.

The remaining problem is to construct infinitely many smooth projective target moduli components, or to bound these components by controlling their actual universal incidence and cohomology bundle. The present calculation excludes the genus-one rank-one case under (2), but leaves the higher-genus mechanism exemplified by the Pfaffian–Grassmannian pair open.
