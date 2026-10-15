# Endpoint truncation of the actual pencil potential

Date: 2026-10-16. Status: a quantitative \(C^{1,1}\) Lusin truncation theorem for order-minus-two potentials of \(L^1\) data, followed by its application to the actual small-excess pencil. The exceptional set has weak-\(L^1\) size, while the potential difference has a stronger \(L^1\) bound. A second-order elliptic parametrix makes the residual and its smooth complement exactly \(dd^c\)-closed. This note supplies the truncation input for the concentration argument; it does not discard its boundary terms.

## Kernel and statement

Work on \(\mathbb R^6=\mathbb C^3\). Let \(K\) be a matrix kernel between two fixed finite-dimensional real vector spaces, smooth away from the origin, satisfying

\[
K(tx)=t^{-4}K(x)\quad(t>0).
\tag{1}
\]

Its distributional second derivatives have the form

\[
D_aD_bK=\operatorname{pv}L_{ab}+c_{ab}\delta_0,
\tag{2}
\]

where \(L_{ab}\) is smooth away from zero, homogeneous of degree \(-6\), and has zero spherical mean. Thus its principal-value convolution is a Calderón–Zygmund operator. Formula (2) follows by differentiating the locally integrable homogeneous kernel; zero spherical mean follows by integrating the ordinary second derivative over an annulus and comparing its two boundary integrals.

Let \(n\in L^1(\mathbb R^6)\) be compactly supported, write

\[
m=\|n\|_1,\qquad \psi=K*n,
\tag{3}
\]

and use the locally integrable representatives of \(\psi\) and its first derivatives. Define the nonnegative control function

\[
\mathcal C n(x)
=M(|n|)(x)+
\sum_{a,b,\text{ matrix entry}}(L_{ab})_*n(x),
\tag{4}
\]

where \(M\) is the centered Hardy–Littlewood maximal operator, and each summand is the absolute maximal truncated singular integral of the indicated scalar kernel and input component. Only finitely many summands occur. The delta terms in (2) are controlled almost everywhere by \(M(|n|)\).

For \(\lambda>0\), set

\[
E_\lambda=\{\mathcal C n>\lambda\},\qquad
G_\lambda=\mathbb R^6\setminus E_\lambda.
\tag{5}
\]

Maximal truncations and \(M\) are weak type \((1,1)\), so

\[
|E_\lambda|\le C m/\lambda.
\tag{6}
\]

**Theorem.** There is a globally defined \(\psi^\lambda\in C^{1,1}(\mathbb R^6)\), componentwise, with

\[
\begin{gathered}
\psi^\lambda=\psi,\qquad D\psi^\lambda=D\psi
\quad\text{on }G_\lambda,\\
\|D^2\psi^\lambda\|_\infty\le C\lambda,
\qquad
\|D^2\psi^\lambda\|_2^2\le Cm\lambda,
\end{gathered}
\tag{7}
\]

where the value assigned to \(D\psi\) on \(G_\lambda\) is the absolutely convergent first-derivative potential \(DK*n\). It agrees with the weak derivative almost everywhere. Moreover,

\[
\boxed{
\begin{aligned}
\|\psi^\lambda-\psi\|_1
&\le C\lambda |E_\lambda|^{4/3}
\le Cm(m/\lambda)^{1/3},\\
\|D(\psi^\lambda-\psi)\|_1
&\le C\lambda |E_\lambda|^{7/6}
\le Cm(m/\lambda)^{1/6},\\
\|\psi^\lambda\|_\infty
&\le Cm^{1/3}\lambda^{2/3}.
\end{aligned}}
\tag{8}
\]

In particular,

\[
\int_{E_\lambda}|\psi^\lambda|
\le Cm^{4/3}\lambda^{-1/3}.
\tag{9}
\]

The exceptional set is bounded, and \(\psi^\lambda-\psi\) has compact support. If \(n\) is supported in a fixed ball and \(\lambda/m\to\infty\), that support lies in any prescribed larger concentric ball for all sufficiently large indices. All constants are uniform for a family of kernels whose smooth spherical seminorms and Calderón–Zygmund constants are uniformly bounded.

The assertions are immediate when \(m=0\). In the proof below assume \(m>0\).

## The good-set jet estimate

Each fixed truncation in (4) is continuous in its center: approximate \(n\) in \(L^1\) by smooth functions, noting that the fixed truncated kernel is bounded. The same continuity holds for each fixed-radius average defining \(M\). Consequently \(\mathcal C n\) is lower semicontinuous, \(E_\lambda\) is open, and \(G_\lambda\) is closed.

At any \(x\in G_\lambda\), the bounds

\[
\begin{aligned}
\int_{|x-z|<r}|K(x-z)|\,|n(z)|\,dz
&\le Cr^2 M(|n|)(x),\\
\int_{|x-z|<r}|DK(x-z)|\,|n(z)|\,dz
&\le Cr M(|n|)(x)
\end{aligned}
\tag{10}
\]

follow by summing dyadic annuli. In particular, the value and first-derivative potentials are absolutely defined there.

Take \(x,y\in G_\lambda\), and put \(r=|x-y|>0\). Split the source into \(B_{4r}(x)\) and its complement. The near contribution to the difference of first-derivative potentials is bounded by

\[
Cr\bigl(M(|n|)(x)+M(|n|)(y)\bigr).
\]

For the far contribution, Taylor-expand \(DK\) once at \(x-z\). Its linear term is a truncated second-derivative integral times \(y-x\), bounded by \(Cr\mathcal C n(x)\). The error is bounded by

\[
Cr^2\int_{|z-x|>4r}|z-x|^{-7}|n(z)|\,dz
\le CrM(|n|)(x).
\tag{11}
\]

The same split, now expanding \(K\) to second order and retaining its quadratic term, gives the value remainder. Near terms use (10) at both endpoints; the far quadratic term uses the maximal truncations; the cubic error is bounded by \(Cr^2M(|n|)(x)\). Thus

\[
\boxed{
\begin{aligned}
|D\psi(x)-D\psi(y)|
&\le C\lambda |x-y|,\\
|\psi(x)-\psi(y)-D\psi(y)(x-y)|
&\le C\lambda |x-y|^2.
\end{aligned}}
\tag{12}
\]

These are Whitney first-jet conditions. They concern the assigned values on the good set; no differentiability assertion along arbitrary approaches through the exceptional set is required.

## Whitney extension and local stability

Decompose \(E_\lambda\) into Whitney cubes \(Q\), with side length \(\ell_Q\) comparable to their distance from \(G_\lambda\). Use a subordinate smooth partition of unity with uniformly bounded overlap. Choose \(a_Q\in G_\lambda\) at distance at most \(C\ell_Q\) from \(Q\), and set

\[
L_Q(x)=\psi(a_Q)+D\psi(a_Q)(x-a_Q).
\tag{13}
\]

Define \(\psi^\lambda=\psi\) on \(G_\lambda\) and, on \(E_\lambda\), as the partition-of-unity sum of these affine functions. For neighboring cubes, (12) bounds the difference of their affine functions by \(C\lambda\ell_Q^2\), and the difference of their gradients by \(C\lambda\ell_Q\). Differentiating the partition twice therefore gives \(|D^2\psi^\lambda|\le C\lambda\). The same jet estimates show that its value and gradient extend continuously to the prescribed data on \(G_\lambda\). This proves the \(C^{1,1}\) assertion and the first bound in (7).

For the quantitative \(L^1\) estimate, fix one cube \(Q\), let \(\ell=\ell_Q\), \(a=a_Q\), and split the source into \(B_{C_0\ell}(a)\) and its complement, where \(C_0\) is a fixed sufficiently large constant. The near potential, integrated over \(Q\), satisfies

\[
\int_Q\int_{B_{C_0\ell}(a)}
|K(x-z)|\,|n(z)|\,dz\,dx
\le C\ell^2\int_{B_{C_0\ell}(a)}|n|
\le C\lambda\ell^8.
\tag{14}
\]

The last inequality uses \(M(|n|)(a)\le\lambda\). At the center \(a\), the near value and near gradient have sizes at most \(C\lambda\ell^2\) and \(C\lambda\ell\), respectively. For the far potential, Taylor expansion at \(a\), including its truncated quadratic term, bounds the difference from its affine Taylor polynomial on \(Q\) by \(C\lambda\ell^2\). Finally, (12) bounds \(\psi^\lambda-L_Q\) by the same quantity throughout \(Q\). Combining these facts gives

\[
\int_Q|\psi^\lambda-\psi|
\le C\lambda\ell_Q^8.
\tag{15}
\]

Using \(DK\) instead of \(K\) gives, in exactly the same split,

\[
\int_Q|D\psi^\lambda-D\psi|
\le C\lambda\ell_Q^7.
\tag{16}
\]

Since the cubes have disjoint interiors,

\[
\sup_Q\ell_Q\le C|E_\lambda|^{1/6},
\qquad
\sum_Q\ell_Q^6=|E_\lambda|.
\]

Summing (15)–(16) proves the first two bounds in (8). These estimates control the actual potential difference, rather than merely its support.

## Supremum, energy, and support

At \(a\in G_\lambda\), split the full potential integral at

\[
R=(m/\lambda)^{1/6}.
\]

The near part is bounded by (10), and the far part by the total source mass. Therefore

\[
|\psi(a)|\le C(\lambda R^2+mR^{-4})
\le Cm^{1/3}\lambda^{2/3},
\tag{17}
\]

and similarly

\[
|D\psi(a)|\le C(\lambda R+mR^{-5})
\le Cm^{1/6}\lambda^{5/6}.
\tag{18}
\]

Every Whitney cube has side at most \(C(m/\lambda)^{1/6}\), by (6). Equations (13), (17), and (18) bound each affine polynomial on its cube by \(Cm^{1/3}\lambda^{2/3}\). The partition-of-unity construction proves the supremum bound in (8), and (6) then gives (9).

For completeness, the almost-everywhere second derivative of this extension on \(G_\lambda\) agrees with the principal-value expression (2) for the potential. One can see the required locality directly from potential differentiation: at a Lebesgue point of \(n\) where the principal values exist, the near/far Taylor split gives a second-order Taylor expansion in averaged \(L^1\), with quadratic coefficient \((\operatorname{pv}L_{ab})*n+c_{ab}n\). Subtract the constant value \(n(x)\) in the near part; its remaining ball averages tend to zero, and the far quadratic term converges by the principal-value assumption. At a density point of \(G_\lambda\) where the \(C^{1,1}\) extension is twice differentiable, equality of values on \(G_\lambda\) forces the same quadratic coefficient. All these properties hold almost everywhere. In particular, if \(dd^c\psi\) is represented by \(L^1\) coefficients on a region, then

\[
dd^c\psi^\lambda=dd^c\psi
\quad\text{a.e. on }G_\lambda
\text{ in that region}.
\tag{19}
\]

The principal-value Hessian, including its delta terms, is weak \(L^1\) with bound \(Cm\), and on \(G_\lambda\) its magnitude is at most \(C\lambda\). Distribution-function integration therefore gives

\[
\int_{G_\lambda}|D^2\psi^\lambda|^2
\le \int_0^{C\lambda}2t\,
\bigl|\{|D^2\psi|_{\rm pv}>t\}\bigr|\,dt
\le Cm\lambda.
\tag{20}
\]

On \(E_\lambda\), the bounded-Hessian estimate and (6) give the same upper bound. This proves the second inequality in (7). No global \(L^1\) integrability of the untruncated real Hessian is being assumed.

If the source is supported in \(B_R\), then, outside any larger concentric ball,

\[
\mathcal C n(x)\le
\frac{Cm}{\operatorname{dist}(x,B_R)^6}.
\tag{21}
\]

Indeed, every maximal-function ball meeting the source has a comparable lower bound on its radius, while every truncated Hessian integral is bounded by the absolute kernel estimate. Thus \(E_\lambda\) is bounded. Equality on its complement makes the difference compactly supported. Equation (21) also proves the more precise support assertion following (9).

## A controlled local potential gauge

We next explain why this theorem applies to the full-pencil normal error with an order-minus-two kernel and with an exactly closed residual.

**Potential lemma.** If \(Z\) is a real closed \((1,1)\)-form with \(L^1\) coefficients on a fixed coordinate ball \(B_1\), then, on a fixed smaller ball, it has a real potential \(v\) satisfying

\[
dd^cv=Z,\qquad
\|v\|_{W^{1,1}}\le C\|Z\|_{L^1(B_1)}.
\tag{22}
\]

The same statement holds componentwise for a finite triple.

**Proof.** In Euclidean complex coordinates, write \(Z=i\sum Z_{a\bar b}\,dz_a\wedge d\bar z_b\), and use the real Laplacian \(\Delta=4\sum\partial_a\bar\partial_a\). Closedness gives the distributional coefficient identity

\[
\Delta Z=4dd^c(\operatorname{tr}Z).
\tag{23}
\]

Choose a fixed cutoff \(\chi_0\) supported in \(B_1\) and equal to one on a smaller ball. Let

\[
v_0=\Gamma*(4\chi_0\operatorname{tr}Z),
\qquad \Delta\Gamma=\delta_0.
\]

The local integrability of the order-minus-two kernel and its order-minus-one derivative gives

\[
\|v_0\|_{W^{1,1}(B_1)}
\le C\|Z\|_1.
\tag{24}
\]

By (23), \(H=Z-dd^cv_0\) is a harmonic distribution on the ball where \(\chi_0=1\). It is therefore smooth. Its interior \(C^k\) bounds are controlled by \(\|Z\|_1+\|v_0\|_1\): apply the harmonic mean-value identity with a fixed smooth radial averaging kernel, and move the derivatives in \(dd^cv_0\) to that kernel. This gives

\[
\|H\|_{C^k(B')}
\le C_k\|Z\|_1
\tag{25}
\]

on each further fixed smaller ball \(B'\). The form \(H\) is real, closed, and of type \((1,1)\).

The smooth local \(dd^c\) homotopy now gives a potential \(v_H\) for \(H\), with \(C^1\) norm controlled by the bounds in (25), after one more fixed shrinking. Here this bounded homotopy can also be obtained directly from harmonic analyticity: expand \(H_{a\bar b}\) in its convergent series in \(z,\bar z\), integrate once in each variable, and use the two closedness identities to make the resulting coefficients consistent. Analytic interior bounds on a smaller ball control the integrated series and its first derivatives. Taking its real part preserves \(dd^cv_H=H\). Then \(v=v_0+v_H\) proves (22). \(\square\)

This proof only uses \(L^1\) coefficients; it does not presume that the full real Hessian of \(v_0\) is in \(L^1\).

## The second-order normal parametrix

Let \(P_j\) and \(Q_j\to Q\in\mathcal M\) be the actual small-excess pencils from [the defect decomposition](quotient-null-pencil-defect.md), with

\[
e_j^2=\fint_{B_1}q(P_j-Q_j)\longrightarrow0.
\]

The established mixed-growth and normal estimates give

\[
\|P_j-Q_j\|_1\le Ce_j,\qquad
n_j=N_j(P_j-Q_j),\qquad
\|n_j\|_1\le Ce_j^2,
\tag{26}
\]

where \(N_j\) projects to the normal complement of \(T_{Q_j}\mathcal M\). Apply (22) to choose triple potentials \(v_j\) on a fixed smaller ball, with

\[
dd^cv_j=P_j-Q_j,\qquad
\|v_j\|_{W^{1,1}}\le Ce_j.
\tag{27}
\]

Consider the constant-coefficient second-order operator

\[
A_j=N_j\circ dd^c.
\tag{28}
\]

Its symbol is injective. Indeed, a symbol value \(dd^c(\xi)a\) is a closed-pencil symbol value; if it also belongs to \(T_{Q_j}\mathcal M\), tangent ellipticity forces it to vanish, and injectivity of the scalar \(dd^c(\xi)\) symbol then gives \(a=0\). The left-inverse symbol

\[
\ell_j(\xi)=
\bigl(A_j(\xi)^*A_j(\xi)\bigr)^{-1}A_j(\xi)^*,
\qquad \xi\ne0,
\tag{29}
\]

is smooth and homogeneous of degree \(-2\). Its inverse Fourier kernel \(K_j\) has precisely the form (1)–(2), uniformly as \(Q_j\to Q\).

Choose a fixed smooth cutoff \(\chi\), compactly supported in the domain of (27) and equal to one on a smaller ball. The cutoff equation is

\[
A_j(\chi v_j)=\chi n_j+[A_j,\chi]v_j.
\tag{30}
\]

The commutator is first order and is supported where derivatives of \(\chi\) are nonzero. Applying the left inverse gives, on a still smaller ball separated from that support,

\[
\boxed{
v_j=\psi_j+h_j,\qquad
\psi_j=K_j*(\chi n_j),\qquad
h_j=K_j*([A_j,\chi]v_j).
}
\tag{31}
\]

The first source in (31) is compactly supported and has \(L^1\) norm

\[
m_j=\|\chi n_j\|_1\le Ce_j^2.
\tag{32}
\]

The commutator source has \(L^1\) norm at most \(Ce_j\), by (27). Since its support is separated from the inner ball, all kernel derivatives there are bounded. Hence

\[
\|h_j\|_{C^k(B_{\rm inner})}\le C_ke_j
\quad\text{for every }k.
\tag{33}
\]

In particular, on that inner ball,

\[
\boxed{
P_j-Q_j=dd^ch_j+r_j,\qquad r_j=dd^c\psi_j.
}
\tag{34}
\]

Both terms on the right are exactly closed \((1,1)\)-form triples. The residual \(r_j\) has \(L^1\) coefficients there because of (34), although its full real-potential Hessian need only be weak \(L^1\). The field \(dd^ch_j\) is smooth; it is not asserted to be exactly tangent for each \(j\).

Its normalized smooth limit is tangent. Indeed, \(r_j/e_j\to0\) in distributions by (31)–(32), while \(n_j/e_j\to0\) in \(L^1\). Consequently

\[
N_j(dd^ch_j/e_j)=n_j/e_j-N_j(r_j/e_j)\longrightarrow0
\]

in distributions. Compactness from (33) shows that any smooth limit of \(dd^ch_j/e_j\) lies in \(T_Q\mathcal M\); it is closed by (34).

## The truncation at the excess scale

Apply the theorem to \(\psi_j\) in (31). Choose, for example, \(\lambda_j=e_j^{1/2}\); more generally one may use any \(\lambda_j\downarrow0\) with \(e_j/\lambda_j\to0\). On the inner ball, define

\[
P_j^{\rm tr}=Q_j+dd^ch_j+dd^c\psi_j^{\lambda_j}.
\tag{35}
\]

This is a closed \((1,1)\)-form triple with

\[
\begin{gathered}
\|P_j^{\rm tr}-Q_j\|_\infty\le C(e_j+\lambda_j),\\
P_j^{\rm tr}=P_j\quad\text{a.e. outside }E_{\lambda_j},\\
|E_{\lambda_j}|\le Cm_j/\lambda_j,\qquad
\|D^2\psi_j^{\lambda_j}\|_2^2\le Cm_j\lambda_j=o(e_j^2).
\end{gathered}
\tag{36}
\]

The potential-difference estimates are

\[
\|\psi_j^{\lambda_j}-\psi_j\|_1
\le Cm_j(m_j/\lambda_j)^{1/3}=o(e_j^2),
\qquad
\int_{E_{\lambda_j}}|\psi_j^{\lambda_j}|=o(e_j^2).
\tag{37}
\]

If \(m_j=0\), the residual vanishes and these statements hold with \(\psi_j^{\lambda_j}=0\). The truncated field need not lie on the nonlinear congruence cone; its closedness, uniform proximity to \(Q_j\), and quadratic estimate are the conclusions needed for a subsequent comparison.

The truncation is constructed globally in \(\mathbb R^6\), whereas (31) and (34) are used only on the fixed inner ball. Any current comparison involving the actual pencil must therefore use a smooth test function compactly supported in that inner ball. Compact support of the global potential difference does not by itself say that it is supported inside that inner ball. The weighted boundary product involving the original residual still has to be estimated; the theorem does not set it to zero.
