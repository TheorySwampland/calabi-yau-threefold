# A Hölder-potential estimate for the actual flat pencil

Date: 2026-10-16. Status: an unconditional quantitative estimate on every ball already contained in the actual smooth flat locus. A normalized flat development turns the Hölder oscillation of the positive pencil potential into an \(L^2\) bound for holomorphic developing functions. This gives a polynomial amplitude bound and a logarithmic upper bound for the invariant period density near the rough boundary. It does not produce the first smooth ball, establish integrability of the logarithmic boundary bound, or extend the canonical meromorphic tensor.

## Fixed data and statement

Let \(O\) be an existing smooth nondegenerate invariant carrier of the actual pencil, with flat connection as in [smooth flatness](quotient-null-smooth-flatness.md). Write

\[
\mathcal P=(U,V,C),\qquad P=U+V,
\qquad
U=i\alpha_1\wedge\bar\alpha_1,\quad
V=i\alpha_2\wedge\bar\alpha_2.
\tag{1}
\]

The mixed entry is \(C=i(\alpha_1\wedge\bar\alpha_2+\alpha_2\wedge\bar\alpha_1)\). Fix a holomorphic coordinate chart, a smaller relatively compact chart, and a real potential

\[
P=dd^c u,\qquad dd^c=i\partial\bar\partial,
\qquad [u]_{C^{0,\alpha}}\le H,
\qquad 0<\alpha\le1.
\tag{2}
\]

Such potentials and a common exponent exist for the actual pencil. The potential in (2) is fixed on the original chart; it is not chosen separately after a flat gauge transformation. Coordinate derivatives and norms below are taken in this chart. Let \(B_r(x_0)\subset O\) be a Euclidean ball contained in the smaller chart, with \(0<r\le r_0\le1\).

**Theorem.** For every nonnegative integer \(k\),

\[
\boxed{
\sup_{B_{r/4}(x_0)} |D^k\mathcal P|
\le C_k H r^{\alpha-2-k}.
}
\tag{3}
\]

The constants depend only on \(k\), the fixed coordinates and norm conventions, and the relative radii. They do not depend on a lower bound for the pencil's nonzero eigenvalues, on the condition number of its factors, on the value of the period at \(x_0\), or on a preassigned amplitude bound.

Let \(\Omega\) be the fixed nowhere-vanishing holomorphic volume form. Define the invariant quantities from [the period-density note](quotient-null-period-density.md):

\[
A=\alpha_1\wedge\alpha_2,\qquad
\rho=|A|^2,\qquad
\sigma=i\zeta\wedge\bar\zeta,\qquad
f=\left|\frac{A\wedge\zeta}{\Omega}\right|^2.
\tag{4}
\]

After allowing the constants to depend on the fixed upper and lower coordinate bounds for \(\Omega\),

\[
\boxed{
\sup_{B_{r/4}(x_0)}|\sigma|\le C r^{-2},\qquad
\sup_{B_{r/4}(x_0)}\rho\le C H^2r^{2\alpha-4},\qquad
\sup_{B_{r/4}(x_0)}f\le C H^2r^{2\alpha-6}.
}
\tag{5}
\]

The same statements apply to a ball with a compatible flat continuation atlas and generically independent factors, allowing rank-drop points. Only the flat development and the identity with the actual positive current are used in the estimate.

## A normalized flat development

The ball is simply connected. Its flat affine development gives a holomorphic map \(\lambda:B_r\to\mathbb D\), smooth complex primitives \(a_1,a_2\), and holomorphic functions

\[
W_j=a_j+\lambda\bar a_j,
\qquad
a_j=\frac{W_j-\lambda\bar W_j}{1-|\lambda|^2}.
\tag{6}
\]

Up to the common unit phase, the actual factors are

\[
b_j=\frac{dW_j-\bar a_jd\lambda}
{\sqrt{1-|\lambda|^2}},
\qquad
\alpha_j=e^{i\theta}b_j.
\tag{7}
\]

A constant flat \(SU(1,1)\) change sends \(\lambda(x_0)\) to zero. The transformation is the one written explicitly in [the canonical-tensor calculation](quotient-null-period-density.md#a-canonical-meromorphic-transverse-tensor). It changes the factors only by a common unit phase, so it preserves the complete fixed pencil \(\mathcal P\), in particular \(P\) and its fixed potential (2). Constant translations of the primitives then arrange \(a_1(x_0)=a_2(x_0)=0\), without changing the factors. Consequently we may assume

\[
\lambda(x_0)=0,\qquad W_1(x_0)=W_2(x_0)=0.
\tag{8}
\]

The entries of the gauge matrix itself need not be uniformly bounded when the original period is close to the disk boundary. No estimate below uses those entries. The potential of the actual invariant pencil controls the developing functions after normalization directly.

Define the real function

\[
Q=\sum_{j=1}^2
\frac{|W_j|^2-\operatorname{Re}(\lambda\bar W_j^2)}
{1-|\lambda|^2}.
\tag{9}
\]

The explicit potential identity in [the shell-extension proof](quotient-null-hartogs-filling.md#shell-extension-theorem) gives

\[
dd^c Q=P,\qquad Q(x_0)=0.
\tag{10}
\]

Moreover,

\[
\boxed{
Q\ge\frac{|W_1|^2+|W_2|^2}{1+|\lambda|}
\ge\frac12(|W_1|^2+|W_2|^2)\ge0.
}
\tag{11}
\]

This lower bound holds even before the period is bounded away from the disk boundary. It is the feature that makes the constants independent of the initial flat gauge.

## The actual ball-average estimate

Because \(dd^c(Q-u)=0\), the distribution \(Q-u\) is a smooth pluriharmonic function on the ball. In particular it has the Euclidean mean-value property. For every \(0<s<r\), equations (8)–(10) therefore give the exact spherical-average identity

\[
\fint_{\partial B_s(x_0)}Q
=\fint_{\partial B_s(x_0)}u-u(x_0).
\tag{12}
\]

The right side is nonnegative because it equals the average of \(Q\), and is at most \(Hs^\alpha\) by (2). Integrating these spherical means in real dimension six yields

\[
0\le\fint_{B_r(x_0)}Q
\le\frac6{6+\alpha}Hr^\alpha.
\tag{13}
\]

One can first use \(s<r\) and pass to the full ball by monotone convergence of the nonnegative integral; no boundary regularity of the flat data at \(\partial B_r\) is required. Combining (11) and (13),

\[
\boxed{
\fint_{B_r(x_0)}(|W_1|^2+|W_2|^2)
\le\frac{12}{6+\alpha}Hr^\alpha.
}
\tag{14}
\]

Thus the control comes from the Hölder seminorm of an actual fixed potential. There is no use of a potential bound for a separately constructed comparison pencil.

## Cauchy estimate

The holomorphic mean-value inequality and Cauchy's estimate, applied after scaling the ball to unit radius, give

\[
\sup_{B_{r/2}(x_0)}|D^kW_j|
\le C_k H^{1/2}r^{\alpha/2-k}
\qquad(k\ge0).
\tag{15}
\]

The Schwarz lemma on every complex line through \(x_0\), using (8), gives

\[
|\lambda(x)|\le\frac{|x-x_0|}{r}.
\tag{16}
\]

In particular \(1-|\lambda|^2\ge3/4\) on \(B_{r/2}(x_0)\). Cauchy's estimate for the bounded holomorphic function \(\lambda\) gives

\[
\sup_{B_{r/2}(x_0)}|D^k\lambda|
\le C_k r^{-k}
\qquad(k\ge1).
\tag{17}
\]

Using (6), (15), and (17) on nested interior balls gives

\[
\sup_{B_{r/4}(x_0)}|D^ka_j|
\le C_k H^{1/2}r^{\alpha/2-k},
\qquad
\sup_{B_{r/4}(x_0)}|D^kb_j|
\le C_k H^{1/2}r^{\alpha/2-1-k}.
\tag{18}
\]

The entries of \(\mathcal P\) are quadratic products of the \(b_j\) and their conjugates. Leibniz's rule proves (3). The unit phase need not be differentiated: it cancels identically in each entry of the fixed pencil.

In this normalized flat gauge,

\[
\sigma=\frac{i\,d\lambda\wedge d\bar\lambda}
{(1-|\lambda|^2)^2}.
\tag{19}
\]

Equations (16)–(18) bound its norm by \(Cr^{-2}\), bound \(\rho\) by \(CH^2r^{2\alpha-4}\), and bound \(f\) by the product of these two bounds times a fixed norm-comparison constant for \(\Omega\). This proves (5).

## Boundary growth and the tensor limitation

Choose finitely many fixed coordinate charts and positive potentials as in (2) on the compact threefold. Fix a smooth background metric, and write

\[
\delta(x)=\min\{r_0,\operatorname{dist}(x,X\setminus O)\}.
\tag{20}
\]

Shrinking by fixed chart-comparison constants supplies a coordinate ball of radius comparable to \(\delta(x)\) centered at every \(x\in O\). Taking the largest Hölder seminorm and norm-comparison constant in the finite atlas gives

\[
|\mathcal P|(x)\le C\delta(x)^{\alpha-2},
\qquad |\sigma|(x)\le C\delta(x)^{-2},
\qquad f(x)\le C\delta(x)^{2\alpha-6}.
\tag{21}
\]

With the convention \(\log0=-\infty\),

\[
\boxed{
\log f(x)\le C+(6-2\alpha)
\log\frac1{\delta(x)}.
}
\tag{22}
\]

This is a quantitative upper bound throughout the already existing smooth locus. In particular, the earlier absence of any derivative estimate for the period can be replaced by the distance-dependent estimate (19)–(21). The bound diverges toward the boundary. No bound for the volume of its distance neighborhoods has been established, so (22) does not imply that \(\log^+f\) is integrable across that boundary or that \(\log f\) has a plurisubharmonic extension.

On the varying-period locus \(\{f>0\}\), the canonical tensor

\[
\mathfrak q=\frac{d\lambda\otimes d\lambda}{J},
\qquad
J=\frac{dW_1\wedge dW_2\wedge d\lambda}{\Omega}
\tag{23}
\]

satisfies, for the natural tensor norms induced by the same Hermitian metric,

\[
\boxed{
\sqrt f\,|\mathfrak q|=|\sigma|.
}
\tag{24}
\]

Fixed alternative normalizations of form norms change only a universal constant. Thus the actual consequence for the tensor is the weighted estimate

\[
\sqrt f\,|\mathfrak q|\le C\delta^{-2}.
\tag{25}
\]

The factor \(f\) can approach zero, including near the existing polar divisor of \(\mathfrak q\). Equations (24)–(25) therefore supply no unweighted \(L^2\) bound for \(\mathfrak q\). Strict divisor positivity excludes a polar divisor only after its continuation to an actual global prime divisor with the required restriction property; the growth estimate does not construct that continuation.

Finally, every estimate above starts with a ball contained in the flat continuation locus. The argument supplies no such ball from the measurable closed-cone pencil alone, and gives no uniform bound for its amplitude on a ball meeting the unknown rough locus. The outstanding initial-patch problem remains the normalized concentration defect identified in [the amplitude analysis](quotient-null-pencil-amplitude-escape.md). The known Hartogs consequence remains Rothstein \(1\)-pseudoconvexity of the maximal continuation domain; no ordinary \(2\)-pseudoconvexity, boundary analyticity, or finite Hausdorff measure follows from (21)–(22).
