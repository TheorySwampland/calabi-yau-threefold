# A bolt residue in the radial homotopy

Date: 2026-11-01. Status: an explicit Ricci-flat model calculation and a complementary exact-cone lemma, awaiting independent review. This is an obstruction on one fixed conical neighborhood, not a counterexample to germwise primitives at a singular GH limit.

## Result

Constant radial trace, volume contraction, and a small primitive harmonic Levi error do not force a local Kähler class to vanish on a GH-conical neighborhood. The product of a shrinking Eguchi–Hanson resolution with \(\mathbf C\) gives an explicit example, with more integrability than the [radial Poisson construction](metric-radial-poisson-weight.md) supplies.

Its inward gradient flow is smooth, has Jacobian \(e^{-6t}\), and gives an absolutely convergent one-form homotopy integral. Nevertheless the pullback of the Kähler form tends to a nonzero two-form supported in the directions of the exceptional sphere. The homotopy produces a primitive of the Kähler form minus that terminal residue.

On an actual six-dimensional cone, in contrast, radial homotopy gives a primitive of every closed \(L^q\) two-form for \(q>3\). The distinction is between an actual contracting geometry and metric approximation by one.

## The Eguchi–Hanson model

Let \(0<a<1/4\), and let \(E_a=T^*\mathbf P^1\) carry the Eguchi–Hanson metric. Use \(r\ge a\) and doubled Maurer–Cartan forms \(\sigma_j\), with orientation fixed by

\[
d\sigma_3=\sigma_1\wedge\sigma_2,
\qquad
\int_{S^2}\sigma_1\wedge\sigma_2=4\pi.
\tag{1}
\]

Write

\[
s=\frac{a^4}{r^4},
\qquad F=1-s,
\qquad
g_{E_a}=F^{-1}dr^2+rac{r^2}{4}
\bigl(\sigma_1^2+\sigma_2^2+F\sigma_3^2\bigr).
\tag{2}
\]

The circle has period \(2\pi\); it collapses smoothly at \(r=a\), leaving the holomorphic bolt \(C_a\simeq\mathbf P^1\). A convenient orthonormal frame off the bolt is

\[
e^0=F^{-1/2}dr,
\quad e^1=\frac r2\sigma_1,
\quad e^2=\frac r2\sigma_2,
\quad e^3=\frac r2F^{1/2}\sigma_3.
\tag{3}
\]

Choose the resolution complex structure and orientation so that

\[
\omega_{E_a}=e^0\wedge e^3+e^1\wedge e^2
=\frac r2dr\wedge\sigma_3
+\frac{r^2}{4}\sigma_1\wedge\sigma_2.
\tag{4}
\]

The primary source is [Eguchi–Hanson, *Self-Dual Solutions to Euclidean Gravity*, Annals of Physics 120 (1979), §II, equations (2.25)–(2.33) and pp. 90–92](https://homes.luddy.indiana.edu/hansona/papers/EguchiHanson-AnnPhys1979.pdf#page=9). It gives the complete Ricci-flat metric, its smooth bolt, its Kähler description, and the regular harmonic two-form with a nonzero cohomology class. The formulas below use the doubled forms in (1), and derive the relevant scalar and flow identities directly.

On

\[
M_a=E_a\times\mathbf C_z,
\qquad
g_a=g_{E_a}+|dz|^2,
\qquad
\omega_a=\omega_{E_a}+rac{\sqrt{-1}}2dz\wedge d\bar z,
\]

consider the fixed-size product domain

\[
D_a=\{r<1\}\times\{|z|<1\}.
\tag{5}
\]

The corner of its outer boundary is immaterial to the computation. If the base point is on \(C_a\times\{0\}\), these domains contain a fixed-radius metric ball and lie inside another fixed-radius ball, uniformly as \(a\downarrow0\). The complete spaces are uniformly noncollapsed and converge to \((\mathbf C^2/\{\pm1\})\times\mathbf C\). Thus they test statements based only on one conical metric neighborhood.

## An exact-trace scalar and harmonic error

The real function

\[
\varphi_a=\frac12(r^2+|z|^2)
\tag{6}
\]

is smooth across the bolt. The radial volume density on \(E_a\) is proportional to \(r^3\), so

\[
\Delta_{E_a}\frac{r^2}{2}
=r^{-3}\frac{d}{dr}\bigl(r^3F\cdot r\bigr)
=r^{-3}\frac{d}{dr}(r^4-a^4)=4.
\]

Consequently

\[
\Delta_{g_a}\varphi_a=6,
\qquad
\Lambda_{\omega_a}\sqrt{-1}\partial\bar\partial\varphi_a=3.
\tag{7}
\]

The convention is \(\Delta=2\Lambda_\omega\sqrt{-1}\partial\bar\partial\). With this convention, direct differentiation gives

\[
\sqrt{-1}\partial\bar\partial\frac{r^2}{2}
=\frac14d(r^2F\sigma_3)
=(1+s)e^0\wedge e^3+(1-s)e^1\wedge e^2.
\tag{8}
\]

Define the actual smooth error form

\[
\varepsilon_a
=\omega_a-\sqrt{-1}\partial\bar\partial\varphi_a
=s(e^1\wedge e^2-e^0\wedge e^3).
\tag{9}
\]

It is closed and primitive. On the surface factor it is anti-self-dual, hence coclosed; its pullback to \(M_a\) is again coclosed. Thus \(\varepsilon_a\) is a primitive harmonic \((1,1)\)-form. On the complement of the bolt it can also be written

\[
\varepsilon_a=\frac{a^4}{4}d(r^{-2}\sigma_3).
\tag{10}
\]

The one-form in (10) does not extend smoothly over the bolt and is not a global primitive. Indeed,

\[
\int_{C_a\times\{0\}}\varepsilon_a
=\int_{C_a}\omega_{E_a}=\pi a^2>0.
\tag{11}
\]

The real Hessian of \(\varphi_a\) has eigenvalues

\[
1+s,\ 1+s,\ 1-s,\ 1-s,\ 1,\ 1.
\tag{12}
\]

Thus the Hessian error is uniformly bounded, the value and gradient are uniformly bounded on \(D_a\), and its trace is exactly zero. These bounds do not involve any singular coordinate behavior at the bolt.

The pointwise error norm and radial volume integral are

\[
|\varepsilon_a|^2=2a^8r^{-8},
\qquad
\int_{S^3/\{\pm1\}}dV_{E_a}=\pi^2r^3dr.
\tag{13}
\]

After integrating over the unit \(z\)-disc, for every finite \(q>1\),

\[
\|\varepsilon_a\|_{L^q(D_a)}^q
=\frac{2^{q/2}\pi^3}{4(q-1)}
\bigl(a^4-a^{4q}\bigr).
\tag{14}
\]

In particular \(\|\varepsilon_a\|_{L^q}=O(a^{4/q})\to0\). The \(L^1\) norm also tends to zero, with value \(\sqrt2\pi^3a^4\log(1/a)\). The same finite-exponent smallness holds for \(\nabla^2\varphi_a-g_a\) by (12). The \(L^\infty\) error does not tend to zero.

Equations (7), (9), (11), and (14) show that constant trace, primitive harmonicity, and smallness in all finite \(L^q\) spaces do not kill the class on \(D_a\). There is not even a distributional primitive of \(\omega_a\) there. For a direct distributional argument, pair a proposed identity \(dA=\omega_a\) with a compactly supported closed Thom four-form dual to \(C_a\times\{0\}\). Integration by parts gives zero, whereas the pairing with \(\omega_a\) equals (11). In particular an \(L^2\) primitive cannot exist on this whole domain.

## The terminal two-form

Let \(b_a=-\nabla\varphi_a\), and let \(F_t\) be its forward flow. It preserves \(D_a\). The angular variables stay fixed and

\[
r_t^4=a^4+e^{-4t}(r^4-a^4),
\qquad z_t=e^{-t}z.
\tag{15}
\]

These equations extend smoothly across the bolt. The flow converges to the projection onto \(C_a\times\{0\}\), rather than to a single point. Since \(\operatorname{div}b_a=-6\),

\[
F_t^*dV_{g_a}=e^{-6t}dV_{g_a}.
\tag{16}
\]

However, the two-form pullback is

\[
F_t^*\omega_a
=e^{-4t}\frac{r^2}{r_t^2}\,e^0\wedge e^3
+\frac{r_t^2}{r^2}\,e^1\wedge e^2
+e^{-2t}\omega_{\mathbf C}.
\tag{17}
\]

For each fixed \(a>0\), it converges smoothly and in \(L^2(D_a)\) to

\[
\Theta_a=\frac{a^2}{4}\sigma_1\wedge\sigma_2
=\frac{a^2}{r^2}e^1\wedge e^2.
\tag{18}
\]

This is the pullback of the bolt's area form by the bundle projection. Its exact norm is

\[
\|\Theta_a\|_{L^2(D_a)}^2
=\pi^3a^4\log(1/a),
\qquad
\|\Theta_a\|_2=\pi^{3/2}a^2\sqrt{\log(1/a)}>0.
\tag{19}
\]

The one-form integral in the [weak homotopy criterion](metric-cech-class.md#a-weak-radial-homotopy-production-criterion) does converge. In fact,

\[
|F_t^*(\iota_{b_a}\omega_a)|
\le e^{-2t}\sqrt{r^2+|z|^2},
\tag{20}
\]

so its \(L^2(D_a)\) norm is integrable in time with a uniform bound. To verify (20), its surface component has norm

\[
e^{-4t}\frac{r\sqrt{r^4-a^4}}{r_t^2}
\le e^{-2t}r,
\]

because \(r_t^2\ge e^{-2t}r^2\); its \(\mathbf C\) component has norm \(e^{-2t}|z|\).

Writing \(z=x+\sqrt{-1}y\), the integral can be evaluated explicitly:

\[
A_a=-\int_0^\infty F_t^*(\iota_{b_a}\omega_a)\,dt
=\frac{r^2-a^2}{4}\sigma_3
+\frac{x\,dy-y\,dx}{2}.
\tag{21}
\]

The coefficient of \(\sigma_3\) vanishes to the required order at the bolt, so \(A_a\) is globally smooth. Its surface component has norm

\[
\frac r2\sqrt{\frac{r^2-a^2}{r^2+a^2}}\le\frac r2.
\]

Thus \(A_a\) is uniformly bounded on \(D_a\), but Cartan's identity gives precisely

\[
dA_a=\omega_a-\Theta_a.
\tag{22}
\]

The failed hypothesis is decay of the terminal two-form, not existence of the smooth flow, its volume Jacobian, or integrability of the one-form homotopy term. Volume contraction controls the top exterior power; it does not control the pullback on two-forms.

For any genuine smooth autonomous flow of a vector field \(b\), invariance of \(b\) under its own flow gives

\[
F_t^*(\iota_b\omega)=\iota_b(F_t^*\omega).
\]

Thus, on a domain where \(b\) is bounded, an integrable \(L^2\) bound for \(F_t^*\omega\) already controls the homotopy kernel, without a separate bound for \(dF_t\). In this example \(\iota_{b_a}\Theta_a=0\), so the kernel can remain integrable while the terminal two-form is nonzero. This identity is used only for the actual smooth flow here, not for an arbitrary regular Lagrangian flow without a justified pullback calculus.

## The positive statement on an actual cone

**Lemma 1.** Let \(C(Y)\) be a six-dimensional metric cone whose regular stratum is preserved by radial dilation \(\delta_t(r,y)=(tr,y)\). If \(\alpha\) is a distributionally closed regular two-form with \(\alpha\in L^q(B_R)\), \(q>3\), then it has a weak regular one-form primitive \(H\alpha\in L^q(B_R)\), with

\[
\|H\alpha\|_{L^q(B_R)}
\le\frac{R}{2-6/q}\|\alpha\|_{L^q(B_R)}.
\tag{23}
\]

**Proof.** Let \(V=r\partial_r\). The homothety and volume scaling give

\[
\|\delta_t^*\alpha\|_{L^q(B_R)}
=t^{2-6/q}\|\alpha\|_{L^q(B_{tR})}\longrightarrow0.
\tag{24}
\]

Also

\[
\|\delta_t^*(\iota_V\alpha)\|_{L^q(B_R)}
\le Rt^{2-6/q}\|\alpha\|_{L^q(B_{tR})}.
\tag{25}
\]

The integral

\[
H\alpha=\int_0^1\delta_t^*(\iota_V\alpha)\,\frac{dt}{t}
\tag{26}
\]

therefore converges in \(L^q\), and integration of \(t^{1-6/q}\) proves (23). The ordinary finite-interval Cartan formula on the regular stratum, first for smooth forms and then distributionally, gives

\[
d\int_\epsilon^1\delta_t^*(\iota_V\alpha)\,\frac{dt}{t}
=\alpha-\delta_\epsilon^*\alpha.
\]

Equations (24)–(26) permit passage to the limit, yielding \(dH\alpha=\alpha\). Radial dilation is an actual smooth map of the regular stratum here, so no regular-Lagrangian-flow Cartan assertion is being assumed. ∎

The strict inequality \(q>3\) ensures the time integral in (26) converges from the stated norm alone. The lemma does not require harmonicity. It does require the actual conic radial maps, rather than merely a cone appearing as a tangent or GH approximation.

## Scope

For every fixed \(a>0\), the bolt is a smooth compact curve of positive area. The obstruction concerns the whole conical neighborhood containing it. Smaller neighborhoods of individual points are smooth coordinate neighborhoods and do admit primitives.

As \(a\downarrow0\), the bolt collapses and the limit is the exact quotient-product cone, where the parallel Kähler form has its usual radial primitive. Thus this example does not disprove local \(L^2\) primitiveness at a singular point of an actual GH limit. It shows that the proposed scalar and harmonic-error estimates, even strengthened to all finite integrability exponents, cannot alone remove collapsed topology on one approximating neighborhood. An argument for the actual germ still needs a mechanism operating across scales or some other control of that topology.
