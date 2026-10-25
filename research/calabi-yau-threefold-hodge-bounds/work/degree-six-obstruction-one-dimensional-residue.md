# A one-dimensional residue for the degree-six obstruction

Date: 2026-10-25. Status: a new intrinsic obstruction bound and conditional integration consequence, pending separate mathematical review. After the degree-six constants vanish, the remaining full-ring obstruction has dimension at most one in the stated range. Primitive cubic-product rows are removed by a sextic correction. The decomposable cubic products leave at most one scalar, and a generic parameter-projection argument transfers this bound to the actual section ring.

## Result

Use the Calabi–Yau, birational finite-base, exact cubic quotient, and residual general-position hypotheses of [degree-seven obstruction vanishing](finite-base-degree-seven-obstruction-vanishing.md). Put

$$
a=h^0(Y,A)-3,\qquad
\beta=\operatorname{length}B>0,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\beta,\qquad
s=\dim E_6=\frac{\beta(\beta+1)}2,
$$

where \(E_6\) is the minimal sextic equation space. Assume

$$
\boxed{
a\ge\max\{M+3,s+2\},\qquad
d=\operatorname{length}\Gamma\ge2a+1.
}
\tag{1}
$$

Let \(\sigma_6\) be the constant-value map on degree-six first syzygies,

$$
\sigma_6:T_R^2(-6)\longrightarrow
\operatorname{Hom}_{\mathbf C}
\bigl(\operatorname{Tor}_2^P(R,\mathbf C)_6,\mathbf C\bigr).
$$

Then

$$
\boxed{\dim\ker\sigma_6\le1.}
\tag{2}
$$

This does not bound the whole group \(T_R^2(-6)\) by one. It bounds precisely the residue left after its degree-six constants vanish.

For the actual primary obstruction, the [primary constant calculation](cubic-primary-obstruction-constant-vanishing.md) gives

$$
\kappa_2(\ker c_3)\subseteq\ker\sigma_6.
\tag{3}
$$

Consequently

$$
\boxed{
\dim\ker c_3\ge2
\quad\Longrightarrow\quad
\text{a nonzero cubic-weight primary zero exists.}
}
\tag{4}
$$

In the recorded canonical Calabi–Yau setting, it integrates to a canonical Gorenstein Fano fourfold extension and satisfies \(27H^3\le V_4\). The hypotheses (1) hold throughout the established smooth-or-cDV branch with \(1\le\beta\le5\), \(H^3\ge366\), and \(0\le c_2(X)H\le2H^3+24\). Neither \(\dim\ker c_3\ge2\) nor the existence of a tangent in that kernel is proved here.

## Fix the Artin reduction and remove the primitive row

Choose three general linear parameters and an invertible quadratic parameter \(\eta\), and let \(Q=R/(S,\eta)\). Write \(V=Q_1=F_1\). Choose a residual point \(p\) whose evaluation does not belong to the dual span of

\[
F_1\longrightarrow H^0(Z_{\mathrm{base}},J_B(A)).
\]

That span has dimension at most \(M<a\), whereas the residual evaluations span \(F_1^*\). There is therefore \(\ell\in F_1\) vanishing on \(Z_{\mathrm{base}}\) with \(\ell(p)\ne0\).

Choose supported primitive cubic lifts \(z_0,\ldots,z_{\beta-1}\) with \(z_0(p)\ne0\), and set

$$
q=\ell^2,\qquad H=qz_0\ne0\text{ in }Q_5,\qquad
\tau(H)=1,\qquad
\mathcal A=(\operatorname{ann}_Q\langle z_0,\ldots,z_{\beta-1}\rangle)_1.
\tag{5}
$$

The supported-lift construction gives \(\dim\mathcal A\ge a-M-1\ge2\). Moreover \(\mathcal A\subseteq\ker(\operatorname{ev}_p)\): if \(x z_0=0\), pairing it with \(\ell\) has only its nonzero residual \(p\)-contribution, and forces \(x(p)=0\).

Let \(N_Q\) be first syzygies modulo equation Koszul syzygies. Consider a homogeneous map

$$
h:N_Q\to Q,\qquad \deg h=-6,\qquad
h((N_Q)_{\le6})=0.
\tag{6}
$$

The notation means that its degree-six constants vanish; lower weights vanish automatically. For a cubic polynomial \(u\), put

$$
A_{u i}=u z_i,\qquad R_{x i}=x z_i,\qquad
V_{x;u i}=x[A_{u i}]-u[R_{x i}],\qquad
f_{u,i}(x)=h(V_{x;u i})\in V
\quad(x\in\mathcal A).
\tag{7}
$$

The products \(A_{u i}\) are sextic relations because \(Q_6=0\). Brackets denote homogeneous expressions in a fixed relation module. Changing an expression for \(A_{u i}\) changes (7) by a linear multiple of a degree-six syzygy; (6) makes its value independent of that choice. The analogous quartic-expression ambiguity also has zero value.

The [symmetric primitive-row theorem](cubic-primary-symmetric-row-residue.md) proves that

\[
f_{z_j,i}(x)=\lambda_{ij}x,\qquad \lambda_{ij}=\lambda_{ji}.
\]

Its proof uses actual equation-Koszul identities, polarization, and the full common annihilator \(\mathcal A\). A single sextic relation cochain removes these values because \(E_6\simeq\operatorname{Sym}^2 C\). Hence assume from now on that

$$
f_{z_j,i}=0\quad\text{for all }i,j.
\tag{8}
$$

A sextic coboundary has zero value on \(V_{x;u i}\) when \(u\) is decomposable: the minimal sextic class of \(u z_i\) is then zero under the canonical pure-cubic-product identification. Thus the decomposable values studied next are unchanged by this correction.

## Reduce every decomposable cubic to one map

Every decomposable cubic polynomial is a sum of products \(vb\), where \(v\) is linear and \(b\) quadratic. Define

$$
c_i(b)=\tau(bz_i),\qquad
G_{b i}=bz_i-c_i(b)H,\qquad
U_{x;b i}=x[G_{b i}]-b[R_{x i}]+c_i(b)q[R_{x0}].
\tag{9}
$$

The last expression is a degree-six syzygy, so \(h(U_{x;b i})=0\). The relation identity

\[
A_{vb,i}=vG_{b i}+c_i(b)A_{vq,0}
\]

gives, after allowing the harmless degree-six expression ambiguity,

$$
\boxed{
f_{vb,i}(x)=c_i(b)F_x(v),\qquad
F_x(v):=f_{vq,0}(x).
}
\tag{10}
$$

Write

$$
B_i(v,w)=\tau(vwz_i),\qquad
L(v)=B_0(v,\ell),\qquad
f(x)=F_x(\ell).
$$

Since \(B_0(\ell,\ell)=1\), evaluating the same cubic \(v\ell^2\) as either \(v\cdot\ell^2\) or \(\ell\cdot(v\ell)\) gives

$$
F_x(v)=L(v)f(x).
\tag{11}
$$

Similarly, the symmetry of the three linear factors in \(vwt\) gives

$$
B_i(w,t)L(v)f(x)=B_i(v,t)L(w)f(x).
\tag{12}
$$

If \(f\) is not identically zero, choose \(x\) with \(f(x)\ne0\) and compare scalar coefficients. Setting \(w=\ell\) in (12), and using the symmetry of \(B_i\), forces

$$
\boxed{
B_i(v,w)=b_iL(v)L(w)\quad\text{for every }i,v,w,
\qquad b_i=B_i(\ell,\ell).
}
\tag{13}
$$

Thus there is no decomposable residue unless all primitive-cubic linear-pairing forms are scalar multiples of the same rank-one form. If (13) fails, (10)–(12) already make every decomposable \(V\)-value zero.

## The exceptional rank-one residue is a single scalar

Suppose (13) holds. Since \(b_0=1\), perfectness of \(Q_4\otimes V\to Q_5\) gives

\[
(\operatorname{ann}_Q z_0)_1
=\mathcal A=\ker L.
\]

The polynomial identity

\[
z_0V_{x;\ell^3,0}
=R_{x0}[A_{\ell^3,0}]
-A_{\ell^3,0}[R_{x0}]
\]

is an equation Koszul syzygy. Applying \(h\) shows \(z_0f(x)=0\), so \(f(\mathcal A)\subseteq\mathcal A\).

The two-annihilator identity for \(V\), whose error is a cubic multiple of a degree-five syzygy, also gives

\[
x'f(x)=xf(x')\quad\text{in }Q_2
\qquad(x,x'\in\mathcal A).
\]

This endomorphism of \(\mathcal A\) is scalar. Here is the residual argument, including the quadratic-parameter issue. Before quotienting by \(\eta\), its commutator belongs to \(\mathbf C\eta\). Both \(\mathcal A\) and its image under \(f\) vanish at \(p\), while \(\eta(p)\ne0\); hence the coefficient of \(\eta\) is zero. Choose an eigenvalue \(\lambda\) of \(f\), and \(0\ne v\in\ker(f-\lambda\operatorname{id})\). For every \(x\in\mathcal A\), the residual product

\[
v\,(f-\lambda\operatorname{id})(x)=0
\]

vanishes pointwise. Linear general position makes \(v\) nonzero at at least \(a\) residual points, because \(d\ge2a-1\). A section of \(V\) vanishing at those \(a\) points is zero. Therefore \(f=\lambda\operatorname{id}\), and (10)–(11) become

$$
\boxed{
f_{vb,i}(x)=\lambda\,c_i(b)L(v)x.
}
\tag{14}
$$

The scalar \(\lambda\) is unchanged by a sextic coboundary because these are decomposable cubic products. Formula (14) is an upper bound on compatible residues, not a construction of a nonzero one: cubic relations and other syzygies may impose further conditions on \(\lambda\).

## Detection of all degree-seven values

After the primitive correction (8), if \(\lambda=0\), then every value (7) is zero, since arbitrary cubic polynomials split into primitive and decomposable parts. The [degree-seven syzygy identities](finite-base-degree-seven-obstruction-vanishing.md) now remove every degree-seven value.

Indeed, their alternating-quadratic representative has its \(x\)-multiple expressed using degree-six syzygies, on which (6) is zero. Their quartic-equation representative has its \(x\)-multiple expressed using an equation Koszul syzygy, degree-six syzygies, and the \(V\)'s from (7). All these values are zero. Thus every representative value is annihilated by the whole \(\mathcal A\). It is a linear element of \(Q_1\); a nonzero such element has at most one independent linear annihilator under residual general position, whereas \(\dim\mathcal A\ge2\). The two families span the minimal degree-seven strand by the dual Koszul calculation.

Consequently the space of compatible degree-seven value tuples arising from maps (6), modulo sextic relation coboundaries, has dimension at most one. This statement does not assert a one-dimensional bound for the entire Artin obstruction group, whose higher values have not been identified with full-ring values here.

## Transfer the bound to the full ring

The passage uses a finite-dimensional generic-projection lemma. Let \(V_R\) have dimension \(r\), let \(G\) be any finite-dimensional space, and let

\[
\mathcal L\subseteq\operatorname{Hom}_{\mathbf C}(G,V_R),
\qquad \dim\mathcal L\le r-3.
\]

For a general three-plane \(S\subset V_R\), the map \(\mathcal L\to\operatorname{Hom}(G,V_R/S)\) is injective. To prove this, a nonzero map of rank \(k\le3\) is killed exactly when \(S\) contains its \(k\)-dimensional image. For a fixed image, such three-planes have dimension \((3-k)(r-3)\). The projective family of candidate maps has dimension at most \(\dim\mathcal L-1\). Its incidence image therefore has dimension at most

$$
\dim\mathcal L-1+2(r-3)<3(r-3)
=\dim\operatorname{Gr}(3,V_R).
\tag{15}
$$

Maps of rank greater than three cannot be killed. This proves the lemma.

Suppose now that two independent classes lie in \(\ker\sigma_6\subset T_R^2(-6)\). Represent them by maps \(h_1,h_2\) with zero values through degree six. Let \(G_7\) be the fixed minimal degree-seven syzygy space, and let

\[
\mathcal D\subseteq\operatorname{Hom}(G_7,R_1)
\]

be the degree-seven restrictions of sextic relation coboundaries. Its dimension is at most \(s\). The established full-ring detector through degree seven implies that the restrictions of \(h_1,h_2\) are independent modulo \(\mathcal D\). Hence

\[
\mathcal L=\mathcal D+\operatorname{span}\{h_1|_{G_7},h_2|_{G_7}\}
\]

has dimension at most \(s+2\le a=r-3\). Choose the linear parameters generally enough that the projection lemma applies, in addition to all geometric hypotheses.

The parameter-preserving minimal resolution identifies the sextic equation and degree-seven syzygy spaces of \(R\) with those of \(Q\). The regular-parameter calculation \(N_Q\simeq N_R\otimes_R Q\) reduces the actual maps. Degree-six constants stay zero, and the degree-seven values are their images in \(R_1/S\). Changes of degree-seven syzygy representatives add lower values, which are zero. Every sextic cochain of \(Q\) comes from the corresponding sextic cochain of \(R\), so its degree-seven coboundary space is exactly the projection of \(\mathcal D\).

Injectivity on \(\mathcal L\) preserves the independence of the two reduced degree-seven classes modulo those coboundaries. This contradicts the one-dimensional bound just proved for \(Q\). Therefore (2) holds. No arbitrary Artin class has been lifted, and no unrestricted obstruction base-change injection has been assumed.

## Consequence for the primary quadratic

By (3), the restriction of \(\kappa_2\) to \(\ker c_3\) takes values in a vector space of dimension at most one. It is therefore either zero or a single homogeneous quadratic form, after choosing a basis of that target. Over \(\mathbf C\), a homogeneous quadratic on a vector space of dimension at least two has a nonzero zero. This proves (4).

The established vanishing \(T_R^2(-m)=0\) for \(m\ge7\) removes every subsequent obstruction of a cubic-weight direction, whose later obstruction weights are \(-9,-12,\ldots\). The intrinsic extension theorem therefore gives the asserted Fano extension and \(27H^3\le V_4\).

In the numerical branch \(\beta\le5\), one has \(s\le15\), whereas \(H^3\ge366\) gives \(a\ge58\). Thus the additional projection inequality in (1) is automatic. The remaining alternative is explicit: \(\ker c_3\) may be zero, or it may be a single tangent line on which the surviving scalar primary quadratic is nonzero. The argument does not exclude either alternative and does not prove the unrestricted Hodge bound.

The subsequent [two-point support theorem](degree-six-constant-detection-two-point-support.md) removes the scalar under \(a\ge\max\{M+4,s+1\}\) and \(d\ge2a+1\). Two residual support points give a rank-two socle pairing, contradicting the exceptional condition (13), and actual parameter projection then proves \(\ker\sigma_6=0\). Consequently every cubic-weight class in \(\ker c_3\) integrates, including a nonzero class on a single tangent line. The sufficient numerical threshold becomes \(H^3\ge372\); nonvanishing of the tangent kernel remains unproved.
