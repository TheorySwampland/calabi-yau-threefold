# Fixed-divisor reduction to horizontal rational components

Date: 2026-10-28. Status: new deductions in the smooth integral residual-free sector of [source-low-tangent-image.md](source-low-tangent-image.md), awaiting review. This note does not assume a parameter-normal Hessian identity.

## Hypothesis

Let \(S\subset Y\) be the smooth integral divisorial fiber in that note, and let a general actual tangent-limit divisor be

\[
A=M+F,\qquad F=\sum_i n_iC_i,
\qquad d=HA\le K.
\tag{D1}
\]

Here \(M\) is the moving part of the actual tangent subsystem and has no fixed curve component; \(F\) is its full fixed divisor. Retain

\[
\lambda=K_S+A\text{ nef and big},\qquad
\lambda C_i=0,\qquad
\lambda^{\otimes2}|_F\simeq\mathcal O_F.
\tag{D2}
\]

Every \(C_i\) has negative square by Hodge index. The actual limit \(A\) is a proper flat specialization of a smooth integral transposed curve. The moving subsystem has dimension at least one. All intersection numbers below are on the smooth surface \(S\).

## Connectedness of the actual limit

The actual curve \(A\) is connected, even if it is nonreduced. Indeed, let \(\mathscr A\to\operatorname{Spec}R\) be its proper flat arc family over a DVR with fraction field \(K_R\). Its generic fiber is smooth geometrically integral, so

\[
H^0(\mathscr A_{K_R},\mathcal O)=K_R.
\]

Flatness makes \(H^0(\mathscr A,\mathcal O)\) torsion-free over \(R\), hence a subalgebra of \(K_R\). Properness makes it finite over \(R\). Normality of the DVR therefore gives \(H^0(\mathscr A,\mathcal O)=R\). Stein factorization now makes every geometric fiber connected; see the [Stacks Project, Theorem 37.53.4](https://stacks.math.columbia.edu/tag/03H0).

This argument uses the actual flat family and the established integrality of general transposed curves. Arithmetic genus alone would not imply connectedness.

## Componentwise adjunction

Set

\[
B_i=M+F-n_iC_i,\qquad e_i=HC_i.
\]

The divisor \(B_i\) is effective and has no component \(C_i\). Adjunction and \(\lambda C_i=0\) give the exact identity

\[
\boxed{\quad
(n_i-1)(-C_i^2)=2p_a(C_i)-2+B_iC_i.
\quad}
\tag{D3}
\]

If \(n_i=1\), then \(p_a(C_i)\le1\). The value one would force \(B_iC_i=0\), so that \(C_i\) is disjoint from the support of the rest of \(A\). This contradicts connectedness because \(M\ne0\). Consequently

\[
\boxed{\quad
n_i=1\Longrightarrow C_i\simeq\mathbf P^1,
\qquad B_iC_i=2.
\quad}
\tag{D4}
\]

An integral complex curve of arithmetic genus zero is smooth and rational, since its normalization genus and total delta invariant are nonnegative and sum to its arithmetic genus. The two in (D4) is an intersection length with multiplicities; it need not consist of two distinct transverse points.

In particular, the exact unconditional conclusion is total residual incidence two. It is not automatically \(MC_i=2\): another fixed component can consume part or all of this incidence.

## Every component of multiplicity at least two is bounded

An integral projective curve of degree \(e\) has

\[
2p_a(C)-2\le e^2-3e.
\tag{D5}
\]

For example, a general projection to a plane is finite birational onto a degree-\(e\) plane curve; the inclusion of structure sheaves shows that arithmetic genus cannot increase under this finite birational map. The plane arithmetic genus gives (D5).

Projective Bézout on the smooth surface gives

\[
B_iC_i\le e_i(HB_i)=e_i(d-n_ie_i).
\tag{D6}
\]

Combining (D3)–(D6), for \(n_i\ge2\), yields

\[
\boxed{\quad
-C_i^2\le\frac{e_i(d-3)}{n_i-1}-e_i^2.
\quad}
\tag{D7}
\]

This bound retains the actual multiplicity. In particular, with \((t)_+=\max(t,0)\),

\[
\sum_{n_i\ge2}n_i^2(-C_i^2)
\le2d(d-3)_+,
\tag{D8}
\]

because \(n_i^2/(n_i-1)\le2n_i\) and \(\sum_i n_ie_i\le d\). If such a component exists, the positivity of its left side in (D7) already forces \(d>3\).

Let \(\mathcal R\) denote the multiplicity-one components. Since distinct fixed components have nonnegative intersection,

\[
\boxed{\quad
F^2\ge\sum_{R\in\mathcal R}R^2-2d(d-3)_+.
\quad}
\tag{D9}
\]

Thus an unbounded negative fixed square must occur on smooth rational multiplicity-one components satisfying (D4). Nonreduced fixed components cannot independently carry that escape.

## The moving square can be assumed zero

The same Hodge-index argument used for a positive total square applies to the moving part itself:

\[
M^2>0\Longrightarrow
H^2S\le\frac{(HM)^2}{M^2}\le d^2.
\tag{D10}
\]

This does not require that the actual tangent map have a surface as its image. Therefore any remaining unbounded sequence may be restricted to \(M^2=0\).

Choose two general moving members. They have no common curve and their intersection number is zero, so their local intersection lengths are all zero. Hence the moving subsystem has no base point. Its morphism has curve image, and Stein factorization gives

\[
f:S\to B,\qquad M=f^*L,
\qquad m=\deg L\ge1,
\tag{D11}
\]

with \(B\) smooth and the fibers connected. A scheme-theoretic fiber \(G\) satisfies

\[
HG=\frac{HM}{m}\le d.
\tag{D12}
\]

## A vertical component has bounded negative square

Let \(R\) be any integral component of a fiber \(G\), and let \(a\ge1\) be its multiplicity in that fiber. No reducedness assumption on \(G\) is needed. The pullback fiber divisor has zero intersection with each of its components, so

\[
0=GR=aR^2+(G-aR)R.
\tag{D13}
\]

The effective divisor \(G-aR\) has no component \(R\). Writing \(e=HR\), Bézout therefore gives

\[
\begin{aligned}
-R^2
&\le\frac{e(HG-ae)}a\\
&=e\left(\frac{HG}a-e\right)
\le\frac{(HG)^2}{4a^2}
\le\frac{d^2}{4}.
\end{aligned}
\tag{D14}
\]

This controls the original normal line \(\mathcal O_R(R)\) without passing to a contraction or a different parameter model. In particular, every multiplicity-one rational component with \(MR=0\) is already bounded.

There is also a uniform bound for their sum. The fiber degree \(h=HG=HM/m\) is independent of the fiber. The first line of (D14) gives \(-R^2\le h(HR)\), whence

\[
\boxed{\quad
\sum_{\substack{R\in\mathcal R\\MR=0}}(-R^2)
\le\frac{HM}{m}HF
\le\frac{d^2}{4m}
\le\frac{d^2}{4}.
\quad}
\tag{D14a}
\]

Equations (D9) and (D14) reduce the surface-intersection problem to horizontal multiplicity-one smooth rational curves with

\[
MR\in\{1,2\},\qquad
(F-R)R=2-MR.
\tag{D15}
\]

Their maps to the pencil base show \(B\simeq\mathbf P^1\), and \(MR=m\deg(f|_R)\) forces \(m\le2\). These statements use only (D4) and the pencil morphism.

## Boundary of the result

The argument above establishes connectedness, the multiplicity-one rational reduction, the positive-moving-square bound, and the vertical-component bound independently of any Hessian calculation. A local incidence mechanism that forces \(MR=0\) in the degenerate parameter-Hessian case, together with a lower bound for \(R^2\) in its nondegenerate case, would finish this specific smooth integral residual-free sector.

No implication from a source-variable node Hessian to a parameter-normal Hessian is asserted here. The general support problem and unrestricted smooth-projective Calabi–Yau threefold deformation finiteness remain open in this note.
