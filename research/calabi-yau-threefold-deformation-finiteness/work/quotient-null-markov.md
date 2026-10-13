# A canonical averaged current and neutral tangent direction

Date: 2026-10-14. Status: new derived consequences of the actual automorphism action. The averaged eigen-current is unique under its averaged eigen-equation, not among all positive currents in its class. The tangent estimate does not by itself give a coherent foliation.

The volume-preserving group action supplies a canonical Hölder current in a timelike relative-interior null class after a finite symmetric averaging operator is chosen. Every positive representative of that class converges to this current under normalized averaging, with a uniform exponential estimate for its ambient potential. A separate argument shows that the tangent directions of every positive current on the second-Chern ray are nonexpanding, in exponential rate, for both time directions of every specified automorphism. Neither conclusion is available merely from the section-incidence data of the elliptic suspension example.

## Setting

Retain the residual setting of [quotient-null-foliation.md](quotient-null-foliation.md). In particular, the Chern-null hyperplane \(W\) carries a Lorentz form \(B\) of signature \((1,2)\), and
\[
K=\operatorname{Nef}(X)\cap W
\]
is a closed spanning cone in one future Lorentz cone. The actual automorphism group has a finitely generated non-elementary subgroup \(G\) acting on \(W\). Its action preserves the smooth probability volume \(dV\) induced by a holomorphic volume form. On \(V=H^{1,1}(X,\mathbb R)\), the complementary line \(\mathbb Re\) with \(c_2(X)\cdot e=1\) is fixed.

Choose a finite symmetric generating set \(F\subset G\) containing the identity and positive numbers
\[
p_g=p_{g^{-1}},\qquad \sum_{g\in F}p_g=1.
\]
Use the operators
\[
L=\sum_{g\in F}p_g g^*
\quad\text{on classes and currents},\qquad
A u=\sum_{g\in F}p_g(u\circ g)
\quad\text{on functions}.
\tag{1}
\]
Volume invariance gives
\[
\|Au\|_{L^1(dV)}\le\|u\|_{L^1(dV)},
\qquad \|Au\|_\infty\le\|u\|_\infty,
\qquad \int Au\,dV=\int u\,dV.
\tag{2}
\]

## The interior eigenclass

**Proposition.** The restriction of \(L\) to \(W\) has a simple leading eigenvalue \(\rho>1\) with a timelike eigenvector
\[
\alpha\in\operatorname{relint}K.
\tag{3}
\]
Every other eigenvalue on \(V\) has modulus strictly less than \(\rho\).

**Proof.** Symmetry of the probabilities makes \(L\) self-adjoint for \(B\): the \(B\)-adjoint of \(g^*\) is \((g^{-1})^*\). The operator sends every nonzero future-causal vector into the timelike cone. Indeed, a positive sum of future-causal vectors can be null only when all summands lie on one null ray. Since the identity occurs in the sum, failure of strict positivity would mean that every generator fixes the ray of the input vector. This contradicts non-elementarity.

Normalize the future cone by a positive timelike linear functional. Its resulting compact convex base is preserved after normalizing the output of \(L\), so Brouwer's theorem supplies a positive eigenvector \(\alpha\); strict cone positivity makes it timelike. Its \(B\)-orthogonal complement is negative definite and \(L\)-invariant. On that complement \(L\) is self-adjoint for \(-B\), so it has real eigenvalues and is diagonalizable. Cone preservation bounds their moduli by the eigenvalue \(\rho\) on \(\alpha\). Equality is impossible: a spacelike eigenvector with eigenvalue \(\pm\rho\), combined with \(\alpha\), would produce a null boundary vector whose image is again null, contradicting strict positivity. This also proves simplicity of \(\rho\).

For every \(g\), Lorentzian reverse Cauchy–Schwarz gives
\[
B(\alpha,g^*\alpha)\ge B(\alpha,\alpha),
\]
with equality only when \(g^*\alpha=\alpha\). Consequently
\[
\rho B(\alpha,\alpha)
=\sum p_gB(\alpha,g^*\alpha)
\ge B(\alpha,\alpha).
\]
Equality would make the whole discrete integral group fix a timelike vector and hence be finite. Therefore \(\rho>1\).

Take a timelike vector \(v\in K\). Spectral decomposition gives
\[
\rho^{-n}L^n v\longrightarrow
\frac{B(v,\alpha)}{B(\alpha,\alpha)}\alpha.
\]
The coefficient is positive. Since \(K\) is closed and preserved by \(L\), it follows that \(\alpha\in K\). The orbit of this timelike vector spans \(W\): otherwise the group fixes a timelike line or a timelike plane and is finite or virtually cyclic. Three independent orbit vectors occur with positive coefficients in \(L^n\alpha=\rho^n\alpha\) for a sufficiently large \(n\); the identity generator permits padding words to a common length. Their positive span has interior in \(W\), proving (3). Finally, the complementary line \(\mathbb Re\) has eigenvalue one. \(\square\)

The class \(\alpha\) need not be rational. This construction therefore does not produce a new integral nef divisor.

## The canonical current

Fix a linear smooth cohomological splitting \(v\mapsto\theta_v\). Let \(\psi\) be the mean-zero smooth function such that
\[
L\theta_\alpha=\rho\theta_\alpha+dd^c\psi.
\]
Define
\[
\varphi=\sum_{j=0}^{\infty}\rho^{-j-1}A^j\psi,
\qquad P=\theta_\alpha+dd^c\varphi.
\tag{4}
\]

**Theorem.** The series (4) defines a positive current with Hölder potentials satisfying
\[
[P]=\alpha,\qquad LP=\rho P,
\qquad P^3=0,
\qquad P^2\ne0.
\tag{5}
\]
It is the only positive current in \(\alpha\) satisfying the averaged eigen-equation. If \(T\) is any positive current with \([T]=\alpha\), then
\[
\rho^{-n}L^nT-P=dd^c u_n,
\qquad \int u_n\,dV=0,
\qquad \|u_n\|_{L^1(dV)}\le C\rho^{-n},
\tag{6}
\]
where \(C\) is independent of \(T\).

**Proof.** Equation (2) gives uniform convergence of (4). If \(M_g\ge1\) bounds the Lipschitz constant of \(g\), choose \(\beta>0\) sufficiently small that
\[
\sum_{g\in F}p_gM_g^\beta<\rho.
\]
The Hölder seminorm estimate for composition then makes (4) converge in \(C^\beta\).

There is a positive current \(T\) in the nef class \(\alpha\). Write \(T=\theta_\alpha+dd^c u\), normalizing \(u\) to have mean zero. Iteration gives
\[
\rho^{-n}L^nT
=\theta_\alpha+dd^c\left(
\sum_{j=0}^{n-1}\rho^{-j-1}A^j\psi
+\rho^{-n}A^nu\right).
\]
The last scalar term tends to zero in \(L^1\), by (2); hence the positive left side converges to \(P\). This proves positivity. The series identity gives \(LP=\rho P\).

For any positive \(T\) in \(\alpha\), let \(T-P=dd^c w\) with mean-zero \(w\). The normalized quasi-psh compactness argument in [quotient-null-rigidity.md](quotient-null-rigidity.md#uniform-potential-compactness) bounds \(\|w\|_1\) uniformly. Thus \(u_n=\rho^{-n}A^n w\) proves (6). If \(LT=\rho T\), its left side is the fixed current \(T-P\); (6) makes it zero.

The bounded-potential products in (5) are positive. Their classes are \(\alpha^3=0\) and
\[
\alpha^2=\frac{B(\alpha,\alpha)}3c_2(X)\ne0.
\]
Their masses therefore give the last two assertions. \(\square\)

For every generator, the positive averaged eigen-equation and its inverse-generator counterpart give
\[
\frac{p_{g^{-1}}}{\rho}P
\ \le\ g^*P\ \le\ \frac\rho{p_g}P.
\tag{7}
\]
Consequently \(\operatorname{supp}P\) and \(\operatorname{supp}P^2\) are \(G\)-invariant. For every holomorphic disk, nullness for \(P\) is preserved by \(G\). Unlike the word-length sum in [quotient-null-orbit-support.md](quotient-null-orbit-support.md), this construction satisfies one exact finite averaged eigen-equation; its potential and its convergence rate are intrinsic to the selected averaging operator and class normalization.

For the compact family \(\mathcal C_\alpha\) of positive currents in \(\alpha\), let \(M=\rho^{-1}L\). Equation (6) also gives
\[
\bigcap_{n\ge0}M^n(\mathcal C_\alpha)=\{P\}.
\tag{8}
\]
Thus arbitrary-depth positive backward histories force equality with \(P\); compatibility between the histories at different depths is unnecessary. No surjectivity of \(M\) on \(\mathcal C_\alpha\) has been proved.

Equation (6) does not prove that \(T=P\) before averaging. It also does not imply continuity of restrictions to every disk. The transverse variation left after the plaque constancy theorem in [quotient-null-interior-rigidity.md](quotient-null-interior-rigidity.md) remains a separate issue.

## A neutral tangent estimate on the second-Chern ray

The following consequence uses only positivity, cohomology and the actual derivative action, so it applies to the previously constructed woven products without replacing them by the averaged current.

**Theorem.** Let \(S\ne0\) be any positive closed \((2,2)\)-current on \(X\) with \([S]=a c_2(X)\), \(a>0\). Fix a Kähler metric \(\omega\), and write the polar decomposition
\[
S=\tau(x)\,\sigma,
\qquad \sigma=S\wedge\omega,
\]
where \(\tau(x)\) is a normalized positive Hermitian tangent \((1,1)\)-vector. Let \(E_x\subset T_xX\) be its complex span. For every specified countable group of actual automorphisms, one common full \(\sigma\)-measure set satisfies
\[
\limsup_{n\to\infty}\frac1n
\log\bigl\|D(g^{\pm n})_x|_{E_x}\bigr\|\le0
\quad\text{for every }g\text{ in that group}.
\tag{9}
\]
In particular, when \(S\) is woven, the tangent line of almost every plaque at almost every point satisfies (9).

**Proof.** For a fixed \(g\), put
\[
a_n(x)=\langle\tau(x),(g^n)^*\omega(x)\rangle\ge0.
\]
Every automorphism fixes \(c_2(X)\), so the integral is independent of \(n\):
\[
\int_Xa_n\,d\sigma
=\langle S,(g^n)^*\omega\rangle
=a\,c_2(X)\cdot[\omega].
\tag{10}
\]
For every \(\varepsilon>0\), Markov's inequality bounds the measure of \(\{a_n>e^{2\varepsilon n}\}\) by a constant times \(e^{-2\varepsilon n}\). Borel–Cantelli implies \(a_n(x)\le e^{2\varepsilon n}\) for all sufficiently large \(n\), at almost every \(x\).

At such a fixed point, the restriction of \(\tau(x)\) to its span has a smallest strictly positive eigenvalue \(b(x)>0\). Therefore
\[
\bigl\|D(g^n)_x|_{E_x}\bigr\|^2
\le b(x)^{-1}a_n(x).
\]
The fixed factor disappears after taking logarithms and dividing by \(n\). Intersect the full-measure sets over positive rational \(\varepsilon\), replace \(g\) by \(g^{-1}\), and then intersect over the specified countable group. This proves (9).

In a woven representation, conditional averaging of the positive tangent vectors of the plaques gives \(\tau(x)\). Positivity makes their tangent lines lie in its span for almost every plaque-point pair. Thus (9) passes to those lines. \(\square\)

No invariance of the current \(S\), and no invariance of its trace measure, was assumed in this proof. The estimate is a direct cohomological bound for the derivative integral. It should not be called a zero-Lyapunov-exponent theorem: the trace measure need not be invariant, no Oseledets decomposition has been supplied, and an upper bound in both time directions at the starting point is the precise established statement. It gives no uniform bound in \(n\), normal family of disks, or positive lower bound on plaque radius.

The actual woven common-null disks are thus cyclically nonexpanding in both time directions for every element of the selected group, on a common full-measure set. This is additional dynamical information beyond harmonic restrictions. Turning it into coherent continuation still requires control of the varying plaque size or a theorem identifying the measurable direction with a holomorphic distribution.
