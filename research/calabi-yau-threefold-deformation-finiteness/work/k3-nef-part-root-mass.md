# Elliptic root coefficient mass below seven

Date: 2026-10-16. Status: proved. This note treats the nonzero isotropic nef part that was outside the scope of the [fractional root mass lemma](k3-fractional-root-mass.md) and the [integral root mass lemma](k3-integral-root-mass.md), and combines the three cases into one statement. It does not assume that the negative part is an integral class or that the original integral pseudoeffective class has a section.

## Statement

Let \(S\) be a projective complex K3 surface. Let \(J\) be an integral ample class and \(N\in\operatorname{NS}(S)\) an integral pseudoeffective class whose Zariski decomposition is

\[
N=P+R,
\qquad
P\text{ nef},\quad P^2=0,
\qquad
R=\sum_{i=1}^r a_i\Gamma_i,
\tag{1}
\]

where the \(a_i\) are positive rational numbers, the distinct smooth rational curves \(\Gamma_i\) have negative-definite intersection matrix, and \(P\Gamma_i=0\). The case \(P=0\) is allowed. Suppose that \(A=J+N\) has a reduced effective representative, and put

\[
t=\sum_i a_i.
\tag{2}
\]

**Theorem.** If \(t<7\), then

\[
A^2\ge J^2>0.
\tag{3}
\]

The empty negative part is allowed, and is immediate from \(A^2=J^2+2JP\). Thus an independently established bound \(t\le27/4\) excludes \(A^2\le0\) for every nef part of square zero. No restriction to genus-two or genus-three polarizations is needed.

For \(P=0\), the theorem is the combination of the [fractional](k3-fractional-root-mass.md) and [integral](k3-integral-root-mass.md) root mass lemmas. Henceforth assume \(P\ne0\). Since the Zariski decomposition is rational, write \(P=cF\), where \(c\in\mathbf Q_{>0}\) and \(F\) is a primitive integral nef isotropic class. Then \(F\Gamma_i=0\).

## Fractional residue and a coefficient estimate

Set

\[
C_{ij}=-\Gamma_i\Gamma_j,
\qquad
a=u+v,
\qquad
v_i=\lfloor a_i\rfloor,
\qquad
0\le u_i<1.
\tag{4}
\]

For the moment assume \(u\ne0\). Define

\[
U=N-\sum_i v_i\Gamma_i
 =P+\sum_i u_i\Gamma_i,
\quad
q=Cu,
\quad
p=Cv,
\quad
j_i=J\Gamma_i,
\tag{5}
\]

and

\[
k_0=u^TCu=-U^2,
\qquad
t_0=\sum_i u_i,
\qquad
M=\sum_i v_i.
\tag{6}
\]

The class \(U\) is integral, even though \(P\) and \(\sum u_i\Gamma_i\) separately need not be. Since \(P^2=P\Gamma_i=0\), the number \(k_0\) is a positive even integer. Moreover, each \(q_i=-U\Gamma_i\) is integral and

\[
q_i=2u_i-\sum_{h\ne i}(\Gamma_i\Gamma_h)u_h<2.
\]

Consequently,

\[
q_i\le1,
\qquad
2\le k_0=\sum_i u_iq_i\le t_0.
\tag{7}
\]

Reducedness of \(A\) gives \(A\Gamma_i\ge-2\). Since \(P\Gamma_i=0\), this says

\[
j_i-q_i-p_i\ge-2.
\tag{8}
\]

Combining \(j_i\ge1\ge q_i\) with (8) gives the following pointwise bound, with no enumeration of root configurations or coefficient partitions:

\[
p_i+2q_i-2j_i
\le\min(p_i,4-p_i)
\le2.
\tag{9}
\]

The difference to be controlled is

\[
\begin{aligned}
\Delta
&=-N^2-2JN\\
&=k_0-2JU+
\sum_i v_i(p_i+2q_i-2j_i)\\
&\le k_0-2JU+2M,
\qquad
A^2=J^2-\Delta.
\end{aligned}
\tag{10}
\]

If \(k_0\ge4\), then (7) gives \(t_0\ge4\), while \(t=t_0+M<7\) gives \(M\le2\). Also \(JU=JP+\sum u_i j_i\ge t_0\). Therefore

\[
\Delta\le k_0-2t_0+2M
\le-t_0+2M\le0.
\tag{11}
\]

Only \(k_0=2\) requires additional geometry.

## Effective vertical residue of square minus two

Assume \(k_0=2\). Since \(U\) is integral and \(U^2=-2\), K3 Riemann–Roch makes one of \(U,-U\) effective. The inequality \(JU>0\) excludes \(-U\). Choose an effective integral divisor \(E\) in the class \(U\).

The primitive nef isotropic class \(F\) defines a genus-one fibration \(\pi:S\to\mathbf P^1\) with fiber class \(F\). No section is required. Its fibers are not multiple: an equality \(F_b=mG\), with \(m>1\) and \(G\) an integral divisor, would make the class \(F\) divisible in \(\operatorname{NS}(S)\).

Because \(FE=FU=0\), every component of \(E\) is vertical. Write the contribution of \(E\) to a fiber as

\[
F_b=\sum_h m_{bh}\Theta_{bh},
\qquad
E_b=\sum_h z_{bh}\Theta_{bh},
\qquad
z_{bh}\in\mathbf Z_{\ge0},
\tag{12}
\]

including zero coefficients for components absent from \(E\). Define

\[
\alpha_b=\min_h\frac{z_{bh}}{m_{bh}},
\qquad
W_b=\sum_h(z_{bh}-\alpha_bm_{bh})\Theta_{bh}.
\tag{13}
\]

Then \(E_b=\alpha_bF_b+W_b\). The residual \(W_b\) is effective and misses at least one component of the fiber, so its support is negative definite. Supports in different fibers are orthogonal. Consequently,

\[
E=\sum_b\alpha_bF_b+\sum_bW_b
\tag{14}
\]

is its Zariski decomposition. On the other hand, \(P+\sum u_i\Gamma_i\) is a Zariski decomposition of the class of \(E\): its nef part is \(P\), the remaining support is negative definite, and the two parts are orthogonal. Uniqueness identifies the negative divisor in (14) with \(\sum u_i\Gamma_i\).

At least one coefficient of this negative divisor is fractional. For that fiber, (13) forces \(\alpha_b\) to be nonintegral. Hence \(\alpha_b>0\), every \(z_{bh}\ge1\), and some \(m_{bh}>1\). Thus \(E\) contains every irreducible component of a fiber which has a component of multiplicity greater than one.

Such a fiber has at least five distinct components. This follows from the Kodaira fiber diagrams; an elementary intersection-matrix proof is also given below. Since \(J\) is integral ample,

\[
JU=JE\ge JE_b\ge5.
\tag{15}
\]

Now (7) gives \(t_0\ge2\), and \(t_0+M<7\) gives \(M\le4\). Substituting (15) into (10) proves

\[
\Delta\le2-2\cdot5+2\cdot4=0.
\tag{16}
\]

This finishes the proof when at least one root coefficient is fractional. In particular, the argument does not assume trivial generic-fiber restriction, a section, or absence of torsion in a Jacobian Mordell–Weil group. Effectivity is deduced only for the square-minus-two residue \(U\), not assumed for \(N\).

## Integral coefficient case

If \(u=0\), then \(a=v\) consists of positive integers, so \(t<7\) implies \(t\le6\). Put

\[
\Delta_R=-R^2-2JR.
\tag{17}
\]

The weighted-graph proof of the [integral root mass lemma](k3-integral-root-mass.md) gives \(\Delta_R\le0\) without alteration. To make this transfer precise, its inputs are exactly:

* The positive-definite root matrix \(C\), integral positive weights \(a_i\) of total mass at most six, and positive integers \(j_i\).
* The intersection bounds \(A\Gamma_i=j_i-(Ca)_i\ge-2\).
* In the exceptional adjacent pair of weights \((3,3)\), the fact that \(A\Gamma_1=A\Gamma_2=-2\) would force both curves to occur in the reduced divisor \(A\), contradicting their positive intersection.

All three statements hold here because \(P\Gamma_i=0\). The proof does not require a reduced representative of \(J+R\). Its reduced divisor is the actual divisor \(A=J+P+R\), which has the same intersections with every \(\Gamma_i\). Therefore

\[
A^2=J^2+2JP-\Delta_R
\ge J^2+2JP>0.
\tag{18}
\]

Together with (11) and (16), this proves the theorem.

## Fiber component bound without classification

For completeness, let \(F_b=\sum_{h=1}^s m_h\Theta_h\) be a connected fiber, with primitive multiplicity vector \(m\). If \(s=1\), primitivity gives \(m_1=1\). If \(s\ge2\), each component is a smooth rational curve of square \(-2\): the Hodge index theorem and connectedness give \(\Theta_h^2<0\), and adjunction on the K3 surface gives \(\Theta_h^2=-2\) and arithmetic genus zero.

Write \(B_{hk}=\Theta_h\Theta_k\) for \(h\ne k\), with zero diagonal. The fiber equation is

\[
(2I-B)m=0.
\tag{19}
\]

The matrix \(2I-B\) is positive semidefinite with one-dimensional kernel generated by \(m\), and every proper principal submatrix is positive definite. One can see this directly from the weighted graph identity

\[
x^T(2I-B)x
=\sum_{h<k}B_{hk}m_hm_k
\left(\frac{x_h}{m_h}-\frac{x_k}{m_k}\right)^2.
\tag{20}
\]

If \(s=2\), (19) forces \(B_{12}=2\) and \(m_1=m_2\), hence both multiplicities are one. If \(s\ge3\), positivity of the two-by-two proper principal submatrices gives \(B_{hk}\in\{0,1\}\). Thus \(B\) is the adjacency matrix of a connected simple graph with spectral radius two.

For at most four vertices, such a graph must be a cycle. Indeed, the trees on at most four vertices are paths or the three-leaf star, all with spectral radius strictly below two. A graph containing a cycle has spectral radius at least two, and any additional vertex or edge raises it strictly, by Perron–Frobenius. On a cycle the positive kernel vector of \(2I-B\) is constant, so primitivity again makes all multiplicities one. Therefore a primitive fiber with any \(m_h>1\) has \(s\ge5\), as used in (15).

The standard fiber diagrams give the same conclusion: the nonmultiple fibers with nonreduced components are of type \(I_n^*,IV^*,III^*,II^*\). See Schütt–Shioda, [*Elliptic Surfaces*, Section 4.4 and Figure 4 on PDF page 13](https://arxiv.org/pdf/0907.0298). The proof above supplies the required component bound directly and does not assume that the genus-one fibration has a section.

## Why the quotient shortcut alone fails

One cannot simply assert that the saturation of the selected negative root support has no new roots in \(F^\perp/\mathbf ZF\). For an \(I_0^*\) fiber,

\[
F=2Z+E_1+E_2+E_3+E_4,
\qquad
\frac12\sum_{i=1}^4 E_i=\frac12F-Z.
\tag{21}
\]

The four outer components form a negative-definite \(4A_1\) configuration. Their half-sum has square \(-2\), and modulo \(F\) it is the integral root \(-[Z]\). This is exactly the additional \(k_0=2\) possibility handled by the effective vertical residue argument. Keeping the nef part and the degree cost of the entire fiber is essential.

The theorem excludes the nonpositive reduced-divisor configuration once the root-mass upper bound is known. It does not independently assert a general threefold volume bound or complete a broader deformation-finiteness argument.
