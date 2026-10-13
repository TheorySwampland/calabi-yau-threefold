# Ricci-flat energy, harmonic square, and metric acceleration

Date: 2026-10-14. Status: new global rigidity theorem and exact identities for the collapsing Ricci-flat family. They identify a second-variation estimate that would make the harmonic second-Chern representative approach a rank-one form in the varying metrics. They do not prove co-closedness of the positive laminar current.

A single harmonic \((1,1)\)-form whose square is harmonic must be parallel on a compact Ricci-flat Kähler manifold. In the residual threefold this forbids the harmonic representative of a nonzero null nef class from having a harmonic square. The collapsing family supplies a complementary quantitative statement: failure of its metric variation to be a projection is measured, up to an explicit \(O(t^2)\) term, by the variance of its second symmetric eigenvalue function. That variance is exactly the normalized \(L^2\) energy of a second parameter derivative of the Kähler potential.

Update, 2026-10-14: [the actual parameter estimates](quotient-null-ricci-parameter.md) bound logarithmic potential velocity and weak acceleration, and identify exact cancellation of acceleration energy in the cubic moment. [The plaque interpolation](quotient-null-parameter-plaque.md) gives averaged logarithmic-time decay of tangential velocity variance. Neither result bounds the transverse Hessian or forces a projection.

## Setting and normalization

Choose the independently established integral nef class \(D\) in the relative interior of the null face, and an ample class \(H\). The residual identities give
\[
D^3=0,\qquad c_2(X)\cdot D=0,\qquad D^2=\kappa c_2(X),\qquad \kappa>0.
\tag{1}
\]
This choice of \(D\) is independent of any arbitrary sum of Green-current classes. Put
\[
a=D^2H>0,\qquad b=DH^2,\qquad c=H^3,
\]
\[
Q(t)=(D+tH)^3=t(3a+3bt+ct^2),\qquad V_t=\frac{Q(t)}6.
\tag{2}
\]
Let \(\omega_t\) be the Ricci-flat metric in \(D+tH\), for \(t>0\). The family is smooth in \(t\) away from zero. Its normalized volume measure is independent of \(t\):
\[
d\mu=\frac{\omega_t^3}{Q(t)}=\frac{dV_t}{V_t}.
\tag{3}
\]
This follows from the Ricci-flat Monge–Ampère equation with the fixed holomorphic volume form.

All tensor norms below use \(\omega_t\), including norms integrated against the fixed probability measure \(\mu\). Write \(\mathbb E f=\int_X f\,d\mu\).

## A harmonic square forces parallelism

**Theorem.** On a compact Ricci-flat Kähler manifold, let \(\alpha\) be a real harmonic \((1,1)\)-form. If \(\alpha^2\) is harmonic, then \(\alpha\) is parallel.

**Proof.** Let \(A\) be the Hermitian endomorphism associated to \(\alpha\). Kähler identities make \(s=\operatorname{tr}A=\Lambda\alpha\) constant. The contraction identity
\[
\Lambda(\alpha^2)=2(s\alpha-\alpha_{A^2})
\tag{4}
\]
and commutation of \(\Lambda\) with the Laplacian show that the form \(\alpha_{A^2}\) is harmonic, hence closed.

At a point choose a unitary frame diagonalizing \(A\), with eigenvalues \(\lambda_i\), and set \(T_{ki\bar j}=\nabla_kA_{i\bar j}\). Closedness of \(\alpha\) gives \(T_{ki\bar j}=T_{ik\bar j}\). Differentiating \(A^2\) and using its closedness gives
\[
(\lambda_i-\lambda_k)T_{ki\bar j}=0.
\tag{5}
\]
Consequently, for every positive integer \(m\),
\[
\partial_k\operatorname{tr}(A^m)
=m\sum_i\lambda_i^{m-1}T_{ki\bar i}
=m\lambda_k^{m-1}\partial_k\operatorname{tr}A=0.
\tag{6}
\]
The characteristic polynomial is constant, so all eigenvalues and multiplicities are constant.

Moreover,
\[
\nabla_k(A^m)_{i\bar j}
=\left(\sum_{\ell=0}^{m-1}
\lambda_i^\ell\lambda_j^{m-1-\ell}\right)T_{ki\bar j}.
\tag{7}
\]
Equation (5) makes (7) symmetric in \(k,i\); reality supplies the conjugate closedness equation. Thus every \(\alpha_{A^m}\) is closed. Each spectral projection \(P\), being a polynomial in \(A\) with constant coefficients, has a closed associated form \(\alpha_P\).

The orthogonal almost complex structure \(J'=J(1-2P)\) has closed fundamental form \(\omega-2\alpha_P\). It is almost Kähler for the same Ricci-flat metric. [Sekigawa's theorem, §1, p.677](https://www.jstage.jst.go.jp/article/jmath1948/39/4/39_4_677/_pdf/-char/en) makes \(J'\), and hence \(P\), parallel. All spectral projections are parallel, proving the claim. \(\square\)

The algebraic setting is related to [Nagy, *On length and product of harmonic forms in Kähler geometry*, §3, Lemma 3.1 and Proposition 3.1](https://arxiv.org/pdf/math/0406341#page=9). Those statements assume geometric 2-formality; the argument above uses only the single harmonic square.

On a Ricci-flat threefold with finite fundamental group, every parallel Hermitian endomorphism is scalar. A nonscalar one has an eigenspace of complex dimension one, or a complementary one-dimensional eigenspace. The compact universal cover would then split off a flat complex line, which is impossible. It follows that
\[
D\ne0,\quad D^3=0
\quad\Longrightarrow\quad
\mathcal H_\omega(D)^2\ \text{is not harmonic}
\tag{8}
\]
for every Ricci-flat metric \(\omega\). No positivity or laminarity hypothesis is needed.

There is a quantitative fixed-metric consequence. Write \(\mathcal H_\omega^k\) for harmonic projection in degree \(k\), and \(\alpha_0\) for the primitive part of a harmonic real \((1,1)\)-form. Then
\[
\|(1-\mathcal H_\omega^4)(\alpha^2)\|_{L^2}
\ge C_\omega\|\alpha_0\|_{L^2}^2,\qquad C_\omega>0.
\tag{9}
\]
Indeed, terms containing the scalar multiple of \(\omega\) have harmonic products, so the defect depends only on \(\alpha_0^2\). By the theorem it never vanishes on the unit sphere of primitive harmonic forms. That sphere is compact.

The scale-invariant coercivity constant is \(C_\omega\sqrt{\operatorname{Vol}_\omega X}\). No uniform lower bound for this quantity through collapse has been established.

## The harmonic variation of the metric

Define the forms and endomorphisms
\[
h_t=\dot\omega_t,\qquad
\alpha_t=\omega_t-th_t,\qquad
b_t=th_t,\qquad
A_t=\omega_t^{-1}\alpha_t,\qquad B_t=\omega_t^{-1}b_t=I-A_t.
\tag{10}
\]
Differentiating (3) gives
\[
\Lambda_t h_t=\frac{Q'(t)}{Q(t)},
\tag{11}
\]
which is constant on \(X\). The form \(h_t\) is closed, so Kähler identities make it harmonic. Thus \(h_t\) and \(\alpha_t\) are the harmonic representatives of \(H\) and \(D\).

Put \(q(t)=3a+3bt+ct^2\). The first three elementary symmetric moments of \(B_t\) are determined exactly:
\[
m(t):=\operatorname{tr}B_t
=\frac{3(a+2bt+ct^2)}{q(t)},
\]
\[
e(t):=\mathbb E e_2(B_t)
=\frac{3t(b+ct)}{q(t)},
\qquad
d(t):=\mathbb E\det B_t=\frac{ct^2}{q(t)}.
\tag{12}
\]
For example, \(b_t^2\wedge\omega_t=2e_2(B_t)dV_t\) and \([b_t]=tH\), giving the second identity. Therefore
\[
\mathbb E\operatorname{tr}B_t^2=m^2-2e\longrightarrow1,
\qquad
\mathbb E\operatorname{tr}B_t^3=m^3-3me+3d\longrightarrow1,
\tag{13}
\]
while \(m\to1\). Correspondingly, \(A_t\) has trace tending to two and mean squared norm tending to two.

These are signed spectral identities; positivity of the harmonic representative \(h_t\) has not been established. The limiting moments alone do not imply a projection. For example, the eigenvalue triples
\[
(3/5,3/5,-1/5),\qquad (-1,-1,3)
\]
with weights \(125/128\) and \(3/128\) have trace one and mean second and third power sums one, but mean \(\operatorname{tr}(B^2-B)^2=6/5\). This is an algebraic test of the moment argument, not a geometric counterexample.

## The harmonic second-Chern form

Let
\[
\beta_t=\mathcal H_t^4(c_2(X)),\qquad \gamma_t=*_{t}\beta_t,
\]
and let \(\eta_t\) be the harmonic representative of \(L_{D+tH}^{-1}(H^2)\), where \(L_{D+tH}\) is the hard Lefschetz isomorphism from degree two to degree four.

**Proposition.**
\[
\boxed{
\kappa\gamma_t
=\left(\frac{3ta}{Q(t)}-1\right)\omega_t
+2b_t-t^2\eta_t,
\qquad
\|\kappa\gamma_t-2b_t\|_{L^2(\mu)}=O(t).
}
\tag{14}
\]

**Proof.** The harmonic representative \(\theta_t\) of \(L_{D+tH}^{-1}(D^2)\) is
\[
\theta_t=\omega_t-2th_t+t^2\eta_t,
\]
because \((D+tH)(D-tH)=D^2-t^2H^2\). The threefold star identity
\[
*(\omega\wedge\theta)=(\Lambda\theta)\omega-\theta
\]
and \(\Lambda\theta_t=3D^2(D+tH)/Q(t)=3ta/Q(t)\) prove the exact formula.

For the estimate, put \(q_0(u,v)=Duv\), \(q_H(u,v)=Huv\), and \(K=\ker q_0\). If \(v\in K\), then \(q_H(D,v)=DHv=0\). Since \(q_H(D,D)=a>0\), Hodge index makes \(q_H|_K\) negative definite. In the \(q_H\)-orthogonal splitting \(K\oplus K^\perp\), the pencil \(q_0+tq_H\) is block diagonal and its inverse has at most a simple pole at zero. Hence \(L_{D+tH}^{-1}(H^2)=O(t^{-1})\). The harmonic norm formula gives
\[
\|\eta_t\|_{L^2(dV_t)}^2
=\frac{3(H^2(D+tH))^2}{2Q(t)}
-H^2L_{D+tH}^{-1}(H^2)
=O(t^{-1}).
\tag{15}
\]
The coefficient of \(\omega_t\) in (14) is \(O(t)\), and \(\|\omega_t\|_{L^2(dV_t)}^2=Q(t)/2=O(t)\). Thus the squared error is \(O(t^3)\) before division by \(V_t\asymp t\), proving (14). \(\square\)

In particular,
\[
\kappa^2\|\beta_t\|_{L^2(\mu)}^2\longrightarrow4,
\qquad
\langle\gamma_t,\alpha_t\rangle_{L^2(dV_t)}=c_2(X)\cdot D=0.
\tag{16}
\]
The cohomological relation \(D^2=\kappa c_2\) therefore identifies the harmonic second-Chern form with the metric variation at leading order. It does not establish positivity or rank one of either form.

There is also an exact link to harmonic multiplication. Set
\[
\Xi_t=\alpha_t^2-\kappa\beta_t.
\]
It is the component of \(\alpha_t^2\) orthogonal to harmonic four-forms. Since \(D^3=0\) and \(\operatorname{tr}A_t\) is constant,
\[
\|\alpha_t^2\|_{L^2(\mu)}^2
=4\mathbb E e_2(A_t)^2.
\]
Consequently
\[
\boxed{
\|\Xi_t\|_{L^2(\mu)}^2
=4\operatorname{Var}_\mu(e_2(B_t))+\mathcal T(t),
\qquad \mathcal T(t)=O(t^2).
}
\tag{17}
\]
Here variance is unchanged on replacing \(B_t\) by \(A_t=I-B_t\), because their second symmetric functions differ by a spatial constant. Explicitly, with \(s(t)=3ta/Q(t)\),
\[
\mathcal T(t)=4s(t)^2-\kappa^2\|\beta_t\|_{L^2(\mu)}^2.
\]
To see its order, use \(\langle\kappa\gamma_t,b_t\rangle_{L^2(\mu)}=2s(t)\) in (14):
\[
\mathcal T(t)
=4\bigl(s(t)^2-2s(t)+\mathbb E\operatorname{tr}B_t^2\bigr)
-\|\kappa\gamma_t-2b_t\|_{L^2(\mu)}^2.
\]
Now \(s(t)-1=O(t)\) and \(\mathbb E\operatorname{tr}B_t^2-1=O(t^2)\). By (8), \(\Xi_t\ne0\) for every \(t>0\).

## Projection defect as metric acceleration

Choose smooth closed representatives and global potentials
\[
\omega_t=\theta_D+t\theta_H+dd^c\varphi_t,\qquad u_t=t^2\ddot\varphi_t,\qquad
G_t=\omega_t^{-1}dd^cu_t.
\tag{18}
\]
Additive normalizations of \(\varphi_t\) do not affect the identities below. Use \(\Delta_t=\Lambda_tdd^c\).

**Proposition.**
\[
\Delta_tu_t
=\operatorname{tr}B_t^2-\mathbb E\operatorname{tr}B_t^2,
\qquad
G_t=t\partial_tB_t-B_t+B_t^2,
\tag{19}
\]
and
\[
\boxed{
\mathbb E|G_t|^2
=\operatorname{Var}_\mu(\operatorname{tr}B_t^2)
=4\operatorname{Var}_\mu(e_2(B_t)).
}
\tag{20}
\]

**Proof.** Differentiate the logarithm of (3) twice:
\[
\Lambda_t\ddot\omega_t-|\dot\omega_t|_t^2
=(\log Q)''.
\]
Since \(\ddot\omega_t=dd^c\ddot\varphi_t\), multiplication by \(t^2\) gives the first identity in (19), after taking its mean to determine the spatial constant. Differentiation of \(B_t=t\omega_t^{-1}\dot\omega_t\) gives the second. Exactness implies
\[
\int_X(dd^cu_t)^2\wedge\omega_t=0.
\]
The \((1,1)\)-form norm identity therefore gives \(\mathbb E|G_t|^2=\mathbb E(\Delta_tu_t)^2\). Finally \(m(t)\) is spatially constant and \(\operatorname{tr}B_t^2=m(t)^2-2e_2(B_t)\). \(\square\)

Cayley–Hamilton now gives an exact projection-defect formula:
\[
\boxed{
\mathbb E|B_t^2-B_t|^2
=\tfrac12\mathbb E|G_t|^2+\mathcal R(t),
}
\tag{21}
\]
where the cohomologically determined term is
\[
\begin{aligned}
\mathcal R(t)
={}&m^2(m-1)^2-2(2m-1)(m-1)e\\
&+(4m-6)d+2e^2\\
={}&\frac{3b^2-2ac}{3a^2}t^2+O(t^3).
\end{aligned}
\tag{22}
\]
Indeed, for a three-by-three matrix,
\[
\operatorname{tr}B^4=m^4-4m^2e_2+2e_2^2+4m\det B.
\]
Subtract \(2\operatorname{tr}B^3\), add \(\operatorname{tr}B^2\), and insert (12).

Thus both the failure of harmonic multiplication in (17) and the failure of projection in (21) are governed by the same acceleration energy. Boundedness of \(\varphi_t\) itself does not control \(t^2\ddot\varphi_t\).

**Conditional estimate.** Suppose \(\|B_t\|_\infty\le M\). Then
\[
\operatorname{Var}_\mu(\operatorname{tr}B_t^2)
\le C M^2
\bigl(\mathbb E|\mathrm{Rm}_t|^2\bigr)^{1/2}
\operatorname{osc}_X(t^2\ddot\varphi_t).
\tag{23}
\]
To prove this, apply the harmonic Bochner formula to \(b_t\). For \(f_t=|B_t|^2\), its pointwise formula and its integrated version give
\[
\mathbb E|\Delta_tf_t|
\le CM^2\bigl(\mathbb E|\mathrm{Rm}_t|^2\bigr)^{1/2}.
\]
Using (19), self-adjointness, and subtraction of a constant from \(u_t\),
\[
\operatorname{Var}(f_t)=\mathbb E(f_t\Delta_tu_t)
=\mathbb E(u_t\Delta_tf_t)
\le\operatorname{osc}(u_t)\,\mathbb E|\Delta_tf_t|.
\]
This proves (23).

The curvature average is bounded by the next identity. Therefore the concrete sufficient conditions
\[
\sup_t\|B_t\|_\infty<\infty,
\qquad
\operatorname{osc}_X(t^2\ddot\varphi_t)\longrightarrow0
\tag{24}
\]
imply \(\mathbb E|B_t^2-B_t|^2\to0\) and \(\|\Xi_t\|_{L^2(\mu)}\to0\). Neither condition in (24) follows from the established uniform bound on \(\varphi_t\).

## Curvature energy and its signed transverse term

Use the full real curvature tensor norm. The Ricci-flat Chern–Weil identity gives
\[
\int_X|\mathrm{Rm}_t|^2\,dV_t
=32\pi^2c_2(X)\cdot(D+tH)
=\frac{32\pi^2a}{\kappa}t.
\tag{25}
\]
Equivalently,
\[
\boxed{
\mathbb E|\mathrm{Rm}_t|^2
=\frac{64\pi^2}{\kappa}
\left(1+\frac ba t+\frac c{3a}t^2\right)^{-1}
\longrightarrow\frac{64\pi^2}{\kappa}>0.
}
\tag{26}
\]
For the normalization, if \(F\) is the unitary tangent-bundle curvature, then \(\operatorname{tr}F=\Lambda F=0\), \(*F=-F\wedge\omega_t\), and \(|\mathrm{Rm}|_{\mathrm{real}}^2=4|F|^2\). Thus \(8\pi^2c_2(\omega_t)\wedge\omega_t=|F|^2dV_t\), proving (25).

There is a more directional global identity. In a unitary frame define the complex curvature norm and positive Hermitian Gram matrix
\[
\mathcal E_t=\sum_{i,j,k,l}|R_{i\bar j k\bar l}|^2
=\tfrac14|\mathrm{Rm}_t|_{\mathrm{real}}^2,
\]
\[
(K_t)_{i\bar j}
=\sum_{k,a,b}R_{i\bar k a\bar b}\,
\overline{R_{j\bar k a\bar b}}.
\tag{27}
\]
Then \(K_t\ge0\), \(\operatorname{tr}K_t=\mathcal E_t\), and the Chern–Weil formula gives
\[
*_{t}c_2(\omega_t)
=\frac1{8\pi^2}\bigl(\mathcal E_t\,\omega_t-2\alpha_{K_t}\bigr).
\tag{28}
\]
For completeness, in a frame diagonalizing a test Hermitian form, its coefficient in the direction complementary to \(i,j\) is
\[
\frac1{4\pi^2}
\left(\|R_{i\bar j\,\cdot\,\bar\cdot}\|^2
-\langle R_{i\bar i\,\cdot\,\bar\cdot},
R_{j\bar j\,\cdot\,\bar\cdot}\rangle\right).
\]
Ricci-flatness gives \(R_{k\bar k\,\cdot\,\bar\cdot}
=-R_{i\bar i\,\cdot\,\bar\cdot}-R_{j\bar j\,\cdot\,\bar\cdot}\), which converts this coefficient to \((\mathcal E_t-2(K_t)_{k\bar k})/(8\pi^2)\). Unitary polarization proves (28).

Pair (28) with the harmonic form \(\alpha_t=\omega_t-b_t\). Its Chern pairing is zero, and its trace is \(3-m(t)\). Hence
\[
\boxed{
\mathbb E\langle K_t,B_t\rangle
=\frac{m(t)-1}{2}\,\mathbb E\mathcal E_t
=O(t).
}
\tag{29}
\]
This uses the global null pairing and the spatially constant harmonic trace. It is stronger than the scalar energy equation, but its left side is signed because \(B_t\) is not known to be semipositive.

Writing \(B_t=B_t^+-B_t^-\), the exact obstruction is
\[
\mathbb E\langle K_t,B_t^+\rangle
=\mathbb E\langle K_t,B_t^-\rangle+O(t).
\tag{30}
\]
Thus small transverse curvature energy requires control of the negative spectral part weighted by the actual curvature.

For example, the additional hypothesis \(B_t\ge0\) would yield concrete estimates:
\[
\mathbb E|B_t^2-B_t|^2=O(t),
\qquad
\mathbb E|\nabla B_t|^2=O(t^{1/2}).
\tag{31}
\]
For the first, \(0\le B_t\le m(t)I\), so \(e_2(B_t)\ge0\), its mean is \(O(t)\), and the mean of \(e_2(B_t)^2\) is also \(O(t)\); apply (21). For the second, the harmonic Bochner formula bounds the gradient energy by the integral of the curvature contraction \(R(B_t,B_t)\). Diagonal Cauchy–Schwarz gives
\[
|R(B_t,B_t)|\le C\,\langle K_t,B_t\rangle^{1/2}
\]
when \(B_t\ge0\) and \(m(t)\) is bounded. Integrating and applying (29) proves (31). Semipositivity of \(B_t\), equivalently monotonicity of this Ricci-flat metric family as forms, is an additional unproved assertion.

## Why vanishing total energy is insufficient

The volume and total squared-curvature energy both vanish to first order. Their ratio (26) has a positive limit. Under constant homothety \(\widehat g=\lambda g\) in real dimension six,
\[
\operatorname{Vol}(\widehat g)=\lambda^3\operatorname{Vol}(g),
\quad
\int|\mathrm{Rm}_{\widehat g}|^2=\lambda\int|\mathrm{Rm}_g|^2,
\quad
\int|\mathrm{Rm}_{\widehat g}|^3=\int|\mathrm{Rm}_g|^3.
\tag{32}
\]
Unit-volume normalization consequently makes the raw \(L^2\) curvature energy \(O(t^{2/3})\), while the critical \(L^3\) energy is unchanged.

A relevant global gap theorem uses the volume-normalized critical norm: [Petersen, *Rigidity and Compactness of Einstein Metrics*, Theorem 4.2, p.225; norm convention on p.222](https://www.math.ucla.edu/~petersen/Papers/37.pdf). After adjusting the dimensional norm constant, Ricci-flatness and
\[
\operatorname{diam}(g)^2
\left(\frac1{\operatorname{Vol}(g)}
\int|\mathrm{Rm}|^3\,dV\right)^{1/3}<\delta_6
\tag{33}
\]
force flatness. Finite fundamental group excludes that conclusion. Hence the residual family obeys
\[
\operatorname{diam}(g_t)^6\,\mathbb E|\mathrm{Rm}_t|^3\ge\delta_6^3.
\tag{34}
\]
The available \(L^2\) identity gives no upper bound for this critical quantity. In particular,
\[
\|\mathrm{Rm}_t\|_\infty
\ge
\frac{\delta_6^3}
{\operatorname{diam}(g_t)^6\,\mathbb E|\mathrm{Rm}_t|^2}.
\tag{35}
\]
A uniform upper diameter bound follows from the bounded cohomological pairing in [Tosatti, *Limits of Calabi–Yau metrics when the Kähler class degenerates*, Theorem 3.1](https://ems.press/content/serial-article-files/31676#page=5). This does not supply a positive lower diameter bound or the missing critical curvature control.

Finally, homothety changes a codifferential by \(d^*_{\lambda g}=\lambda^{-1}d^*_g\), while leaving the harmonic subspace and harmonic projection unchanged. Apparent decay caused solely by rescaling is therefore not co-closedness for a fixed metric.

## Remaining bridge

The genuinely new global constraints are the harmonic-square rigidity theorem, the leading-order identification (14), the acceleration identities (17)–(21), and the signed curvature identity (29). They reduce a possible projection argument to explicit estimates such as (24), or control of the curvature-weighted negative part in (30).

Even those estimates would concern collapsing metrics. A compactness or uniform coercivity theorem would still be required to pass from approximate projections to a parallel splitting. The fixed-metric coercivity in (9) does not provide a uniform constant through degeneration.

There is also no established estimate identifying the positive laminar current \(R\) with the harmonic representatives \(\beta_t\). Their cohomology agrees after normalization, but harmonic projection does not preserve positivity or laminar direction. Thus the missing equation \(d_\omega^*R=0\) for a fixed Ricci-flat metric, isolated in [quotient-null-harmonic.md](quotient-null-harmonic.md), remains unproved. Scalar Chern–Weil energy decay alone cannot supply it.

## Positive action and selected limit

The [positive action](quotient-null-ricci-action.md) gives finite logarithmic-time Dirichlet energy, velocity decay and a boundary maximizing principle. The [fixed-background coercivity theorem](quotient-null-hessian-coercivity.md) then gives a unique normalized boundary potential and strong \(W^{1,2}\) convergence of the whole family. The [full mixed Gauss identity](quotient-null-ricci-mixed.md) cancels the nonharmonic products and does not control the still-missing acceleration Hessian.
