# Global balance of the weak jet

## Result

The weak-jet corrections of different generically Kupka components satisfy a global weighted identity without assuming simple boundary points or primitive separated multiple curves. Their weighted sum is bounded by the conductor and embedded conormal defect of the reduced support, together with the generic multiplicities. This does not bound each positive weak-jet order separately or prove an Euler sign for an arbitrary canonical foliation.

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a codimension-one foliation with normal line bundle \(N\). Let \(P\) be a proper pure Cohen–Macaulay subcurve of its singular scheme. Assume:

* Every generic point of \(P\) is Kupka, with either reduced transverse singular scheme or saddle-node transverse scheme of multiplicity \(m_i>1\).
* \(P\) retains the complete generic transverse scheme structure.
* \(N\) has degree zero on each reduced component.
* The persistent class induces an exact sequence

\[
0\longrightarrow\mathcal O_P
\xrightarrow{\sigma}\omega_P\otimes N^{-1}|_P
\longrightarrow Q_\sigma\longrightarrow0,
\qquad q_\sigma=\operatorname{length}Q_\sigma.
\tag{1}
\]

These premises hold for the selected persistent subcurve in [Persistent curve decomposition](persistent-curve-decomposition.md). They do not require every generic component of the full singular curve to be Kupka.

Write \(Y=P_{\mathrm{red}}\), let \(\nu:\coprod_i C_i\to Y\) be its normalization, and let \(m_i\) be the generic length of \(P\) along \(C_i\). For each \(i\), the normalized rotational field has divisor \(D_i\), with

\[
\deg D_i=2-2g(C_i).
\tag{2}
\]

For a fat component \(m_i>1\), put \(k_i=m_i-1\), denote its saturated weak normal eigenline by \(L_{w,i}\), and let \(W_i\) be the rational weak-jet divisor:

\[
L_{w,i}^{-k_i}\simeq\mathcal O_{C_i}(W_i).
\tag{3}
\]

Equations (2) and (3) are established in [Normalized Kupka vector field](normalized-kupka-vector-field.md) and [Eigenline correction at a Kupka boundary](kupka-eigenline-boundary.md).

There are canonically defined nonnegative integers \(q,t\) and effective divisors \(H_i\) on the fat components, described below, such that

\[
\boxed{
\sum_{m_i>1}m_i\deg W_i
+\sum_i m_i\deg D_i
+q_\sigma+2t
=
2q+\sum_{m_i>1}m_i(m_i-1)\deg H_i.
}
\tag{4}
\]

All correction sheaves and divisors in (4) are supported over the non-Kupka boundary. On a rational \(C_i\), their support contains at most two points, but their coefficients need not be small.

The right side admits a bound using only the reduced embedded curve and the multiplicities. Put

\[
\delta_Y=\operatorname{length}(\nu_*\mathcal O_{\coprod C_i}/\mathcal O_Y).
\]

Let \(\mathfrak c_Y\) be the conductor of this normalization, and define its divisor \(A_i\) on \(C_i\) by

\[
\mathfrak c_Y\mathcal O_{C_i}=\mathcal O_{C_i}(-A_i),
\qquad \kappa_i=\deg A_i.
\tag{5}
\]

Let \(\beta_i\) be the embedded conormal defect defined in (15) below. Then

\[
\boxed{
\begin{aligned}
\sum_{m_i>1}m_i\deg W_i
\le {}&
2\delta_Y
+2\sum_i(m_i-1)\kappa_i
+\sum_{m_i>1}m_i(m_i-1)\beta_i\\
&-\sum_i m_i\deg D_i-q_\sigma.
\end{aligned}}
\tag{6}
\]

If all normalizations are rational, the penultimate term is \(-2\sum_i m_i\). This bounds the signed weighted sum; no effectivity of \(W_i\) is assumed.

## Ordinary nilradical filtration

Let \(J\subset\mathcal O_P\) be the nilradical, and put

\[
G_j=J^j/J^{j+1}.
\]

Each \(G_j\) is an \(\mathcal O_Y\)-module. The filtration is finite. At the generic point of component \(i\), the local algebra is \(\mathbf C(C_i)[u]/(u^{m_i})\), so \(G_j\) has rank one there for \(0\le j<m_i\) and rank zero otherwise.

Let \(T_j\) be the maximal subsheaf of \(G_j\) with finite support, and put \(F_j=G_j/T_j\). Define

\[
E_j=\nu^*F_j/\text{torsion}.
\]

On each \(C_i\), the restriction \(E_{ij}\) is a line bundle when \(j<m_i\), and zero otherwise. The natural map \(F_j\to\nu_*E_j\) is injective: it is injective at every generic point, and \(F_j\) has no finite subsheaf. Let its finite cokernel be \(Q_j\), and set

\[
t=\sum_j\operatorname{length}T_j,
\qquad
q=\sum_j\operatorname{length}Q_j.
\tag{7}
\]

For \(m_i>1\), set \(\mathcal L_i=E_{i1}\). This is the normalized nilpotent conormal of the **full scheme \(P\)**.

The ordinary power filtration satisfies

\[
E_{ij}\simeq\mathcal L_i^{\otimes j}
\qquad (0\le j<m_i).
\tag{8}
\]

Indeed, multiplication \(G_1^{\otimes j}\to G_j\) is surjective by the definition of \(J^j\). Pullback preserves surjectivity. Any factor supported at finitely many points maps to zero in the torsion-free target \(E_{ij}\). Multiplication therefore factors through a surjective map \(\mathcal L_i^{\otimes j}\to E_{ij}\). Both sides are line bundles, so this map is an isomorphism. There is no extra effective multiplication divisor for this ordinary filtration.

Taking Euler characteristics of the filtration and the normalization sequences, and using Riemann–Roch on the smooth \(C_i\), gives

\[
\boxed{
\chi(\mathcal O_P)
=
\sum_i m_i(1-g(C_i))
+\sum_{m_i>1}\frac{m_i(m_i-1)}2\deg\mathcal L_i
+t-q.
}
\tag{9}
\]

This works when \(P\) is nonprimitive at exceptional points. Neither a finite separation into primitive multiple curves nor a local normal form at those points is required.

## Persistent duality

Serre duality and \(N[P]=0\) give

\[
\chi(\omega_P\otimes N^{-1}|_P)
=-\chi(N|_P)=-\chi(\mathcal O_P).
\]

These statements hold for proper Cohen–Macaulay curves, including nonreduced ones; see [Stacks Project, Section 53.4](https://stacks.math.columbia.edu/tag/0E31) and [Section 53.5](https://stacks.math.columbia.edu/tag/0B5B). Taking Euler characteristics in (1) yields

\[
q_\sigma=-2\chi(\mathcal O_P).
\tag{10}
\]

Combining (9), (10), and (2) gives

\[
\sum_{m_i>1}m_i(m_i-1)\deg\mathcal L_i
+\sum_i m_i\deg D_i+q_\sigma+2t
=2q.
\tag{11}
\]

This controls the normalized nilpotent conormals. A comparison is needed before replacing them by the ambient weak conormals.

## Differential comparison

Fix a fat component. Write \(f_i:C_i\to X\) for its normalization map, let \(T_i\subset f_i^*T_X\) be the saturation of its tangent image, and put

\[
\mathcal Q_i=f_i^*T_X/T_i.
\]

Thus \(L_{w,i}\) is a line subbundle of \(\mathcal Q_i\). Let \(I_Y\) and \(I_P\) denote the ambient ideal sheaves. The nilradical is \(J=I_Y/I_P\).

For \(a\in I_Y\), the differential \(da\), pulled back to \(C_i\), annihilates \(T_i\). It belongs to \(\mathcal Q_i^*\), and restriction to \(L_{w,i}\) gives a section of \(L_{w,i}^*\). This construction factors through \(J/J^2\):

* For \(a\in I_P\), the weak restriction of \(da\) vanishes generically, since there the ideal is \((x,y^{m_i})\) and the weak direction is \(\partial_y\). It vanishes everywhere as a holomorphic section of a line bundle.
* For \(a,b\in I_Y\), \(d(ab)|_{C_i}=0\), so \(J^2\) is killed.
* The construction is \(\mathcal O_Y\)-linear, since the extra term in \(d(ha)\) contains \(a|_Y=0\).

Pullback to \(C_i\) and removal of torsion give a nonzero line map

\[
\mathcal L_i\longrightarrow L_{w,i}^*.
\tag{12}
\]

Let \(H_i\ge0\) be its zero divisor. Then

\[
\mathcal L_i\simeq L_{w,i}^*(-H_i),
\qquad
(m_i-1)\deg\mathcal L_i
=\deg W_i-(m_i-1)\deg H_i.
\tag{13}
\]

Substitution into (11) proves (4).

The distinction in (12) is essential. In the already studied local scheme

\[
I_P=(yz,xz,x^M y^N),
\qquad I_Y=(xy,xz,yz),
\]

the full nilradical is generated by \(xy\). On the \(x\)-axis its differential restricts to \(x\,dy\), producing a zero at the meeting point. By contrast, the separated primary curve \((z,y^N)\) has nilradical generated by \(y\) and weak conormal frame \(dy\), with no such zero. The simple-case calculation in [Simple foliation multiple curve](simple-foliation-multiple-curve.md) uses the latter intrinsic separated-primary conormal. Equation (13) concerns the former full-scheme filtration and does not change that calculation.

## Embedded conormal bound

Define the image module

\[
\mathcal M_i=
\operatorname{im}\!\left(
f_i^*(I_Y/I_Y^2)\longrightarrow\mathcal Q_i^*
\right).
\tag{14}
\]

It has rank two and agrees with \(\mathcal Q_i^*\) over the smooth locus of \(Y\). Its cokernel has finite length. Set

\[
\beta_i=\operatorname{length}(\mathcal Q_i^*/\mathcal M_i).
\tag{15}
\]

This number depends only on the embedded reduced curve and its normalization. The image of (12) is exactly the image of \(\mathcal M_i\to L_{w,i}^*\).

At a point of \(C_i\), use the Smith normal form over its discrete valuation ring. In a frame of \(\mathcal Q_i^*\), the submodule \(\mathcal M_i\) is generated by \(t^{a_1}e_1,t^{a_2}e_2\), where \(0\le a_1\le a_2\). The quotient \(\mathcal Q_i^*\to L_{w,i}^*\) is surjective, so at least one of its two coefficients is a unit. Its image on \(\mathcal M_i\) has vanishing order at most \(a_2\), while the conormal cokernel has length \(a_1+a_2\). Summing gives

\[
\boxed{\deg H_i\le\beta_i.}
\tag{16}
\]

No complete-intersection hypothesis on \(Y\) is used.

## Conductor bound

The normalization conductor controls each \(Q_j\). Regard \(F_j\) and \(E_j\) inside their common total quotient module. Since \(E_j\) is generated by \(F_j\) over the normalization ring and

\[
\mathfrak c_Y\cdot\nu_*\mathcal O_{\coprod C_i}
\subset\mathcal O_Y,
\]

one has

\[
\mathfrak c_Y\cdot\nu_*E_j\subset F_j.
\tag{17}
\]

Therefore \(Q_j\) is a quotient of \(\nu_*E_j/(\mathfrak c_Y\cdot\nu_*E_j)\). For \(j\ge1\), its length is bounded by \(\sum_{m_i>j}\kappa_i\), because \(E_{ij}\) has rank one precisely on those components. For \(j=0\), \(F_0=\mathcal O_Y\), \(E_0=\mathcal O_{\coprod C_i}\), and \(\operatorname{length}Q_0=\delta_Y\). Hence

\[
\boxed{
q\le\delta_Y+\sum_i(m_i-1)\kappa_i.
}
\tag{18}
\]

Using (16), (18), and \(t\ge0\) in (4) proves (6).

## Smooth support

Suppose the full reduced support \(Y\) is smooth. Then its normalization is an isomorphism, so every \(Q_j\) vanishes. Its embedded conormal map is surjective, so every \(H_i\) vanishes as well. Connected components can be treated separately.

For a rational fat connected component of multiplicity \(m>1\), (4) becomes

\[
m\deg W+2m+q_\sigma+2t=0.
\tag{19}
\]

Consequently

\[
\deg W\le-2,
\qquad
\deg L_w=-\frac{\deg W}{m-1}>0.
\tag{20}
\]

The weak normal degree is an integer and is therefore at least one. Since the support is smoothly embedded, its saturated normal bundle has degree \(-2\). If \(I\ge0\) is the eigenline collision divisor from [Eigenline correction at a Kupka boundary](kupka-eigenline-boundary.md), then

\[
\deg L_s+\deg L_w=-2-\deg I,
\qquad \deg L_s\le-3.
\tag{21}
\]

Thus a rational fat curve isolated from the other components of the reduced persistent support must have a negative total weak-jet divisor when that support is smooth. This conclusion does not assume primitivity of the thickening. It does not prove that a canonical foliation cannot realize this boundary behavior.

## Scope of the balance

Equation (4) ties the weighted total of the weak-jet orders to the normalized nilradical modules and the persistent duality class. Equation (6) eliminates the nonprimitive module data from the upper bound, at the cost of conductor and embedded conormal terms of the reduced support.

Neither equation makes \(W_i\) effective, bounds its positive part, or shows that the right side is nonpositive. Canonicity supplies the generic transverse classification in the residual application; this proof extracts no further sign from canonicity or nondicriticalness at the boundary.

When every singularity is simple, the sharper local identities, including the reduced-branch determinant calculation, give the Euler sign in [Simple foliation Euler sign](simple-foliation-euler-sign.md). For arbitrary canonical boundary points, the present result identifies a global replacement budget but does not establish the sharper cancellation. It also does not compare these curve defects with the punctual singular-scheme length \(\lambda\).
