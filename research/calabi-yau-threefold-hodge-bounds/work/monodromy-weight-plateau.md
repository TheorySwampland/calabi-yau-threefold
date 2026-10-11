# Monodromy and the surviving weight-two subspace

Date: 2026-10-12.

Status: the geometric statements below are deductions under the stated semistable and comparison hypotheses. The algebra in the final part is a formal obstruction to an inference from those cohomological constraints; it is not a construction of Calabi–Yau threefolds.

## Question and established input

Let \(\mathcal X\to\Delta\) be a projective degeneration whose smooth fiber \(X_t\) is a Calabi–Yau threefold. Write

\[
V=H^1(M,\partial M;L_{\mathbb R}),\qquad
\eta:V\longrightarrow H^2(X_t;\mathbb R),\qquad
S=\operatorname{im}\eta .
\]

The established localization and real-lift statements, including the loss \(\dim\ker\eta\le 2b_0(P')\), are inputs and are not reexamined here. Also take as established that

\[
H^2_{\lim}(X_t)\text{ is pure of type }(1,1),
\qquad N|_{H^2_{\lim}}=0.
\]

For an ample class \(H\), the ambient form \(q_H(a,b)=\int_{X_t}abH\) has signature \((1,h^{1,1}-1)\). It permits a negative-definite supported subspace \(S\) of large dimension. The new [supported Chern-class note](toric-supported-chern-annihilator.md) proves \(c_2(X_t)\cdot S=0\) under its geometric hypotheses.

The question here is whether the degeneration monodromy, the weight spectral sequence, or Clemens–Schmid supplies a further rank bound on the remaining negative-definite part. The deductions below locate the surviving part in matched divisor classes. They do not give a numerical bound on that space.

## Degree-two specialization

Pass to a regular projective semistable model, and let

\[
Y=\mathcal X_0=\bigcup_{i=1}^{m}Y_i
\]

be its reduced simple-normal-crossings central fiber. The \(Y_i\) are the irreducible components. All cohomology in this section has rational coefficients.

**Proposition.** There is an exact sequence of Hodge structures

\[
0\longrightarrow \mathbb Q(-1)
\longrightarrow \mathbb Q(-1)^m
\xrightarrow{\gamma} H^2(Y)
\xrightarrow{\operatorname{sp}}H^2_{\lim}(X_t)
\longrightarrow0.
\tag{1}
\]

In particular, \(H^2(Y)\) is pure of type \((1,1)\), specialization is surjective, and

\[
\dim\ker(\operatorname{sp})=m-1.
\tag{2}
\]

**Proof.** The relevant Clemens–Schmid segment is

\[
H^0_{\lim}\xrightarrow{N}H^0_{\lim}(-1)
\longrightarrow H^2_Y(\mathcal X)
\longrightarrow H^2(\mathcal X)
\longrightarrow H^2_{\lim}\xrightarrow{N}H^2_{\lim}(-1).
\]

The first and last displayed monodromy maps vanish. The fibers are connected, so \(H^0_{\lim}=\mathbb Q\). A sufficiently small total space retracts onto \(Y\), and Poincaré duality with support identifies

\[
H^2_Y(\mathcal X)=H_6(Y)(-4)=\mathbb Q(-1)^m.
\]

Its generators are the component classes. The first map sends the generator to their sum, which gives the one relation from the principal divisor \(\sum_iY_i\). This proves (1) and (2). Both the kernel and target of specialization are pure of type \((1,1)\); strictness of the weight and Hodge filtrations gives the same assertion for \(H^2(Y)\). \(\square\)

For the four-term sequence and its support formulation, see [Doran–Thompson, *The Mirror Clemens–Schmid Sequence*, §4.1](https://arxiv.org/pdf/2109.04849). The displayed short sequence is the degree-two deduction using the established \(N=0\).

The proposition applies to a regular semistable model. A toric log central fiber whose total space is singular should first be treated by its appropriate log comparison or replaced by such a model. No assertion that the resolved components remain toric is needed here.

## Matched divisor description

Put \(Y_{ij}=Y_i\cap Y_j\), including all connected components of each nonempty intersection, and define

\[
D=
\ker\!\left[
\bigoplus_i H^2(Y_i)
\xrightarrow{\rho}
\bigoplus_{i<j}H^2(Y_{ij})
\right],
\qquad
\rho((a_i))_{ij}=a_i|_{Y_{ij}}-a_j|_{Y_{ij}}.
\tag{3}
\]

**Proposition.** Restriction identifies \(H^2(Y)\) with \(D\). Let

\[
G=\operatorname{span}_{\mathbb Q}
\left\{
\left(c_1(\mathcal O_{\mathcal X}(Y_i)|_{Y_j})\right)_j
:1\le i\le m
\right\}
\subset D.
\]

Then

\[
H^2_{\lim}(X_t)\cong D/G,\qquad
\dim G=m-1,\qquad
h^{1,1}(X_t)=\dim D-m+1.
\tag{4}
\]

**Proof.** The proper normal-crossings Mayer–Vietoris spectral sequence has

\[
E_1^{p,q}=H^q(Y^{[p+1]})
\Longrightarrow H^{p+q}(Y),
\]

where \(Y^{[s]}\) is the disjoint union of the \(s\)-fold intersections. Its terms in row \(q\) are pure of weight \(q\), and it degenerates at \(E_2\). Consequently \(\operatorname{Gr}^W_2H^2(Y)\) is the kernel in (3). Since (1) has already shown that \(H^2(Y)\) is pure of weight two, restriction itself is an isomorphism onto this kernel. The component map in (1) is restriction of the indicated component line bundles. Thus \(G=\ker(\operatorname{sp})\), and (4) follows. \(\square\)

The normal-crossings mixed-Hodge construction is part of [Deligne, *Théorie de Hodge III*](https://www.numdam.org/articles/10.1007/BF02685881/). The argument above uses its weight grading to eliminate the lower-weight pieces, rather than assuming that all strata have vanishing odd cohomology.

For distinct indices \(i,j\), the \(j\)-component of the \(i\)-th generator of \(G\) is the class of \(Y_{ij}\). Its \(i\)-component is \(-\sum_{j\ne i}[Y_{ij}]\), because the total fiber is principal. If the \(Y_i\) are toric, their degree-two classes can be expressed through toric divisors. The matching equations in (3) still have to be controlled geometrically.

## Intersection form on the matched space

Choose a relatively ample line bundle on the regular model and let \(H_i\) and \(H_t\) denote its restrictions. For \(a,b\in D\), define

\[
Q_D(a,b)=\sum_i\int_{Y_i}a_i b_i H_i.
\tag{5}
\]

Cup-product compatibility of specialization and specialization of the fundamental cycle give

\[
Q_D(a,b)=\int_{X_t}\operatorname{sp}(a)\operatorname{sp}(b)H_t.
\tag{6}
\]

Since specialization is surjective and the smooth-fiber Hodge form is nondegenerate,

\[
\operatorname{rad}Q_D=G.
\]

Thus the signature of \(Q_D\), listing positive, negative, and zero indices, is exactly

\[
\left(1,\ \dim D-m,\ m-1\right).
\tag{7}
\]

For a negative-definite supported space \(S\subset H^2_{\lim}\), its inverse image \(D_S=\operatorname{sp}^{-1}(S)\) has radical \(G\) and negative index \(\dim S\). Clemens–Schmid accounts for the component relations. It does not turn the surviving negative directions into radical directions.

This gives a concrete remaining target: control \(D_S/G\) using the geometry of the matched component divisors. A bound on \(m\), or on a monodromy nilpotency index alone, does not supply a bound on this quotient without further control of the matched divisor space.

## Weight spectral sequence

For reference, the Steenbrink indexing

\[
E_1^{p,q}
=\bigoplus_{k\ge\max(0,p)}
H^{q+2p-2k}(Y^{[2k-p+1]})(p-k)
\Longrightarrow H^{p+q}_{\lim}
\tag{8}
\]

has differential given by signed restriction and Gysin maps. Its weight-two row in fiber dimension three is

\[
\begin{aligned}
H^0(Y^{[2]})(-1)
&\longrightarrow
H^2(Y^{[1]})\oplus H^0(Y^{[3]})(-1)\\
&\longrightarrow
H^2(Y^{[2]})\oplus H^0(Y^{[4]})(-1)
\longrightarrow H^2(Y^{[3]}).
\end{aligned}
\tag{9}
\]

The middle term at column zero contributes \(E_2^{0,2}=H^2_{\lim}\) under purity. Formula (8), including its restriction/Gysin differential, appears in [*Semistable degenerations of Calabi–Yau manifolds and mirror \(P=W\) conjectures*, §2](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/semistable-degenerations-of-calabiyau-manifolds-and-mirror-pw-conjectures/9A7E93052B2CB9C09A02C48DACF2620D).

The operator \(N\) has bidegree \((2,-2)\), with the Tate twist understood. Purity removes the off-center graded pieces contributing to \(H^2_{\lim}\). It does not require the central cohomology in (9) to vanish or have bounded dimension.

On the Lefschetz-primitive part of \(H^2\), the surviving weight-two Hodge–Riemann condition is precisely the usual negative definiteness of \(\int abH\). The monodromy-primitive block is the whole of this space when \(N=0\). The polarizations involving a positive power of \(N\) concern other weight-graded blocks, which are absent in degree two; they do not impose a new degeneracy on this block. The monodromy-weight and primitive-polarization framework is given in [Schmid, *Variation of Hodge Structure*, §6](https://www.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf).

## Scoped support and radiance observation

This section assumes the Gross–Siebert comparison and the established local relative model for the supported complex. Use the dual-intersection-complex convention \(L=\check\Lambda_{\mathbb R}\). In this convention, the degeneration residue acts by cup product with the radiance class \(c_B\), followed by contraction:

\[
N:
H^q(B,i_*\wedge^pL)
\longrightarrow H^{q+1}(B,i_*\wedge^{p-1}L).
\tag{10}
\]

The harmless nonzero normalization between residue and logarithmic monodromy does not affect the following vanishing statements. This is the monodromy description of [Gross–Siebert, *Mirror Symmetry via Logarithmic Degeneration Data II*, Theorem 5.1](https://arxiv.org/pdf/0709.2290).

For \(p=q=1\), the target of (10) is \(H^2(B;\mathbb R)\). If \(B\) is a rational homology three-sphere, that target is zero. Thus the radiance formula already makes the global degeneration monodromy zero on the entire degree-two affine-cohomology block, independently of its rank or its cup form.

In the relative support model, the corresponding map can be nonzero:

\[
N_{\mathrm{rel}}:
H^1(M,\partial M;L)
\longrightarrow H^2(M,\partial M;\mathbb R).
\tag{11}
\]

Extension of support gives a commuting square between (11) and (10). The lower target maps to \(H^2(B;\mathbb R)=0\). Therefore \(N\eta=0\) does not imply that (11) vanishes, and does not by itself further restrict the surviving image of \(\eta\). For a knot exterior, the relative scalar target has dimension one.

There is one necessary scope condition concerning a possible incoming monodromy map. In the established supported toric model, the total-degree-two terms have weights

\[
\begin{array}{c|c}
\text{weight}&\text{relative term}\\ \hline
4&H^0(M,\partial M;\wedge^2L)\\
2&H^1(M,\partial M;L)\\
0&H^2(M,\partial M;\mathbb R).
\end{array}
\tag{12}
\]

Every connected component of \(M\) under consideration has nonempty boundary. A parallel section vanishing on its boundary vanishes on that component, so the weight-four term in (12) is zero. Hence no incoming \(N:\operatorname{Gr}^W_4\to\operatorname{Gr}^W_2\) can impose an additional annihilation condition on \(V\). The only possible monodromy arrow from this degree-two support block is the outgoing map (11).

This argument is conditional on the stated supported toric comparison. It is not a claim that every limiting compact-support mixed Hodge structure lacks weight four. Also, the degeneration operator \(N\) should not be confused with the logarithms of the rank-three local-system holonomies around loops inside \(M\).

## Formal algebra with arbitrary negative rank

Fix integers \(r\ge1\), \(d\ge1\), and \(k>0\). Let

\[
A^0=\mathbb Z,\quad
A^2=\mathbb Zh\oplus\bigoplus_{i=1}^r\mathbb Ze_i,\quad
A^4=(A^2)^*,\quad
A^6=\mathbb Z\omega,
\qquad A^1=A^5=0.
\]

Define a symmetric integral cubic tensor \(C\) on \(A^2\) by

\[
C(h,h,h)=6d,\qquad
C(h,e_i,e_j)=-2\delta_{ij},\qquad
C(h,h,e_i)=C(e_i,e_j,e_\ell)=0.
\tag{13}
\]

For \(x,y\in A^2\), set \(xy=C(x,y,-)\in A^4\). For \(x\in A^2\) and \(\phi\in A^4\), set \(x\phi=\phi(x)\omega\). Let \(1\) be the unit, and set the remaining products outside these degrees to zero for now. Symmetry of \(C\) proves associativity of triple degree-two products; all other associativity relations in the even algebra are immediate. The degree-two/degree-four pairing is the evaluation pairing, so rational Poincaré duality holds.

Assign Hodge types \((j,j)\) to \(A^{2j}\). Multiplication by \(h\) has matrix

\[
L_h:A^2_{\mathbb Q}\longrightarrow A^4_{\mathbb Q},
\qquad
\operatorname{diag}(6d,-2,\ldots,-2),
\]

and \(h^3=6d\,\omega\ne0\). Thus Hard Lefschetz holds. The primitive degree-two subspace is

\[
P=\ker(h^2:A^2_{\mathbb Q}\to A^6_{\mathbb Q})
=\operatorname{span}_{\mathbb Q}\{e_1,\ldots,e_r\},
\]

with Hodge form

\[
q_h|_P=-2I_r.
\tag{14}
\]

This is exactly the Hodge–Riemann sign for primitive \((1,1)\)-classes. A sufficiently small open cone around \(h\) retains these Lefschetz and positivity properties.

Define the formal second Chern class by its functional on \(A^2\):

\[
c_2(h)=12k,\qquad c_2(e_i)=0.
\tag{15}
\]

For an integral class \(D=ah+\sum_i b_i e_i\), (13) gives

\[
D^3=6d\,a^3-6a\sum_i b_i^2,\qquad
\frac{D^3}{6}+\frac{c_2D}{12}
=d\,a^3-a\sum_i b_i^2+ka\in\mathbb Z.
\tag{16}
\]

Thus the Calabi–Yau threefold line-bundle Riemann–Roch integrality condition holds for every integral \(D\).

In particular,

\[
\dim P=r,\qquad
q_h|_P<0,\qquad
c_2P=0,\qquad
P^3=0,\qquad
c_2h=12k>0.
\tag{17}
\]

These identities are compatible for every \(r\), with \(k\) fixed. Taking \(d=d_r=r+1\) allows the polarization volume \(h^3=6(r+1)\) to grow while keeping the positive \(c_2\)-charge fixed. The formal Hilbert polynomial is

\[
\chi(\mathcal O(mh))=d_r m^3+km.
\]

The variable \(d_r\) matters. Fixing both \(d\) and \(k\) would fix this Hilbert polynomial; actual polarized projective varieties with a fixed Hilbert polynomial are subject to geometric boundedness. The formal algebra supplies no geometric realization, with either fixed or varying \(d\).

## Fixed nontrivial middle monodromy

The preceding algebra can be equipped with nontrivial maximally unipotent degree-three monodromy while \(r\) varies.

Take a fixed rank-two polarized weight-one variation coming from a one-parameter nodal elliptic degeneration, and form its third symmetric power \(U\). It is a rank-four polarized weight-three variation with Hodge numbers

\[
(h^{3,0},h^{2,1},h^{1,2},h^{0,3})=(1,1,1,1).
\]

Its nilpotent operator satisfies \(N^4=0\) and \(N^3\ne0\). Explicitly, if the weight-one operator sends \(v\) to \(u\) and \(u\) to zero, the induced operator sends \(v^3\) to \(3uv^2\), then to \(6u^2v\), then to \(6u^3\ne0\).

Set \(A^3_{\mathbb Q}=U_{\mathbb Q}\), and define the product of two degree-three classes by the alternating polarization of \(U\), with sign chosen for the degree-three Hodge–Riemann convention, valued in \(A^6_{\mathbb Q}\). Products \(A^2A^3\) and \(A^4A^3\) are zero for degree reasons. Associativity remains valid.

Let \(N\) act as this fixed operator on \(A^3\), and as zero in all other degrees. It is a derivation of the graded algebra: the only nontrivial check is

\[
\langle Nx,y\rangle+\langle x,Ny\rangle=0
\qquad(x,y\in A^3),
\]

which holds because monodromy preserves the alternating polarization. The even Hodge structures are constant, their degree-two limit is pure of type \((1,1)\), and their \(N\) is zero. Hard Lefschetz and Hodge–Riemann hold with \(h\), including the fixed polarized primitive \(A^3\).

Consequently, arbitrary \(r\) in (17) is compatible with a fixed nonzero maximally unipotent middle-degree variation. The cup-product derivation identity does not couple its nilpotent length to the number of primitive degree-two directions, because \(A^2A^3=0\).

This is a graded rational Hodge algebra with integral even cup tensor and integral Riemann–Roch values. It is not an assertion of integral monodromy/Poincaré-duality realization by a compact six-manifold, a toric degeneration, or a projective Calabi–Yau threefold. In particular, it proves only the failure of a deduction from the explicitly checked cohomological identities.

## Consequence for the route

The actual geometric output is (4)–(7): every supported negative-definite degree-two class lifts to a matched divisor class, and the only radical forced by degree-two Clemens–Schmid is the component-Gysin relation space. Under the stated toric comparison, the radiance operator supplies no additional incoming weight-four condition on the supported degree-two block.

The formal construction shows that purity, \(N=0\) on \(H^2\), fixed maximally unipotent \(H^3\), the Hodge–Riemann signs, \(c_2S=0\), positive fixed \(c_2h\), and line-bundle Riemann–Roch integrality do not jointly imply a rank bound at the level of Hodge algebras. Any further bound must use a geometric realization condition absent from that list, such as effective/nef divisor behavior, bounded ample volume, or a restriction on the matched divisor space arising from actual toric gluing.
