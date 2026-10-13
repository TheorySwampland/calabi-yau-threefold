# A sixth-order determinant condition for the ten-puncture family

Date: 2026-10-14. This note gives a necessary analytic test for a prescribed polarized CY-type realization of the [ten-puncture integral representation](period-mum-content-counterfamily.md). It does not establish a realization or a bound on its integer parameter. The determinant used below is defined even when it vanishes identically on the isomonodromic deformation space; identifying its zero set with a proper Malgrange divisor requires an additional hypothesis.

## Setting

Fix a simply connected local chart \(B\) in the seven-dimensional deformation space of the ordered ten-punctured sphere, and let \(\mathcal V\) be the nilpotent-residue Deligne bundle in the prescribed isomonodromic family. The symplectic form extends nondegenerately to \(\mathcal V\). Write \(V=\mathcal V_0\) at a hypothetical polarized realization.

The [canonical-extension calculation](period-new-filtered-tangent.md#canonical-deligne-bundle) gives

\[
V\simeq
\mathcal O(3)\oplus\mathcal O(1)\oplus\mathcal O(-1)\oplus\mathcal O(-3)
\quad\text{or}\quad
\mathcal O(2)^{\oplus2}\oplus\mathcal O(-2)^{\oplus2}.
\tag{1}
\]

The Hodge filtration has graded lines

\[
\operatorname{gr}_F V=(L,M,M^{-1},L^{-1}),
\qquad L=\mathcal O(1),\quad M=\mathcal O(3),
\tag{2}
\]

in filtration degrees \(3,2,1,0\). Its middle Higgs arrow is a nonzero section

\[
\beta\in H^0(M^{-2}K_C(\Sigma))=H^0(\mathcal O(2)).
\tag{3}
\]

No deformation of this Hodge filtration over \(B\) is assumed.

## A finite matrix test

For any holomorphic family of degree-zero rank-four symplectic bundles on \(\mathbf P^1\), the two equalities

\[
h^0(V(-1))=4,\qquad h^0(V(-2))=2
\tag{4}
\]

characterize exactly the two splitting types in (1). Indeed, a symplectic splitting has degrees \(a,b,-b,-a\), with \(a\ge b\ge0\). The first equality gives \(a+b=4\). If \(b=0\), the second dimension is \(3\), a contradiction. Thus \(b>0\), and the two possibilities are \((a,b)=(3,1)\) and \((2,2)\). They are distinguished by

\[
h^0(V(-3))=1\quad\text{and}\quad h^0(V(-3))=0,
\tag{5}
\]

respectively.

These are finite minor conditions. Choose an auxiliary effective divisor \(A\) of degree five, disjoint from the marked points. Near either splitting in (1), the bundles \(\mathcal V(A-m)\), for \(m=1,2,3\), have vanishing first cohomology. The restriction maps

\[
R_m:\pi_*\mathcal V(A-m)\longrightarrow
\pi_*\bigl(\mathcal V(A-m)|_A\bigr)
\tag{6}
\]

are holomorphic matrices of sizes \(20\times20\), \(20\times16\), and \(20\times12\). Their kernels are \(H^0(V_t(-m))\), and their cokernels are \(H^1(V_t(-m))\). Thus (4) is exactly

\[
\operatorname{rank}R_1=16,\qquad
\operatorname{rank}R_2=14.
\tag{7}
\]

For example, the first equality means that all \(17\times17\) minors vanish and at least one \(16\times16\) minor is nonzero. The ranks of \(R_3\) are \(11\) and \(12\) in the two cases.

Split off an invertible \(16\times16\) block of \(R_1\) at \(0\). Its Schur complement is a holomorphic \(4\times4\) matrix \(D(t)\), with \(D(0)=0\), representing a two-term complex for \(R\pi_*\mathcal V(-1)\). Put

\[
\Delta(t)=\det D(t).
\tag{8}
\]

Changing the auxiliary divisor, the local bases, or the finite reduction multiplies \(\Delta\) by a holomorphic unit. It is the local determinant section of this cohomology complex. This definition permits \(\Delta\equiv0\).

## The first jet

Put \(W=V(-1)\). Its cohomology has dimensions \(h^0(W)=h^1(W)=4\). Moreover

\[
K:=H^0(W)=H^0(F^2V(-1)),\qquad
R:=H^0(F^3V(-1))\simeq\mathbf C,
\qquad K/R\simeq H^0(\mathcal O(2)).
\tag{9}
\]

The last assertion follows from \(H^1(L(-1))=H^1(\mathcal O)=0\); it holds for both extension classes defining \(F^2V\).

The tangent space to \(B\) is \(H^1(T_C(-\Sigma))=H^1(\mathcal O(-8))\). Let \(\kappa\) be such a tangent vector. The linear term \(D_1(\kappa)\) is the cohomological obstruction to extending a section of \(W\) in that isomonodromic direction. Symplectic Serre duality identifies its target with \(K^*\). In this identification its bilinear form, up to an overall sign convention, is

\[
B_\kappa(s,t)
=\langle\kappa,Q(s,\nabla t)\rangle
=\langle\kappa,\beta\,\bar s\,\bar t\rangle,
\tag{10}
\]

where \(\bar s,\bar t\in K/R=H^0(M(-1))\). The pairing on the right is Serre duality between \(H^1(\mathcal O(-8))\) and \(H^0(\mathcal O(6))\).

To see (10), represent \(\kappa\) by a Beltrami differential supported off the punctures. Isomonodromic transport changes the Dolbeault operator by contraction with the flat connection, so its induced map on cohomology is the displayed cup product. Scalar terms from twisting by \(\mathcal O(-1)\) disappear in the symplectic pairing of sections of \(F^2\), because \(F^2\) is Lagrangian. Griffiths transversality leaves only the middle arrow in the second fundamental form of \(F^2\). The resulting form is symmetric, as is also immediate from the final expression.

In a polynomial basis \(1,z,z^2\) of \(H^0(\mathcal O(2))\), the matrix is

\[
D_1(\kappa)=
\begin{pmatrix}
0&0\\
0&H(\ell)
\end{pmatrix},\qquad
H(\ell)=
\begin{pmatrix}
\ell_0&\ell_1&\ell_2\\
\ell_1&\ell_2&\ell_3\\
\ell_2&\ell_3&\ell_4
\end{pmatrix},
\quad
\ell_j=\langle\kappa,\beta z^j\rangle.
\tag{11}
\]

Multiplication by the nonzero section \(\beta\) embeds \(H^0(\mathcal O(4))\) into \(H^0(\mathcal O(6))\). Consequently the map \(\kappa\mapsto(\ell_0,\ldots,\ell_4)\) is surjective. The first-jet image has dimension five, its common radical in \(K\) is exactly \(R\), and \(D_1(\kappa)\) has rank three for a generic tangent vector. The kernel of the entire first-jet map is the two-dimensional annihilator

\[
\bigl(\beta H^0(\mathcal O(4))\bigr)^\perp.
\tag{12}
\]

This is a condition on the bundle splitting locus, not on the existence of a Hodge filtration in nearby fibers. Locally at the hypothetical Hodge point, the locus of the two allowed splitting types is \(D(t)=0\): semicontinuity excludes a jump to \(h^0(V_t(-2))>2\), and a symplectic bundle with \(h^0(V_t(-1))=4\) must then have one of the two allowed types. Its determinantal Zariski tangent space therefore has dimension two. No claim of smoothness or of dimension exactly two follows.

## The sixth-order condition

**Proposition.** At a polarized realization satisfying (2), the determinant section satisfies

\[
\boxed{\Delta\in\mathfrak m_0^6.}
\tag{13}
\]

In particular, all partial derivatives of total order at most five vanish. This assertion includes the possibility that \(\Delta\) is identically zero.

**Proof.** The graded bundles of the filtration on \(W\) are

\[
\operatorname{gr}_F W=
(\mathcal O,\mathcal O(2),\mathcal O(-4),\mathcal O(-2)).
\tag{14}
\]

Their nonzero cohomology occurs only in degree zero for filtration degrees \(3,2\), and only in degree one for filtration degrees \(1,0\). The exact sequences of the filtration are therefore strict on cohomology. In particular, one can choose a contraction of the central Dolbeault complex to its cohomology which preserves the filtration: split the spaces of boundaries and cycles compatibly with their induced finite filtration, then choose compatible representatives for cohomology. The vanishing connecting homomorphisms just noted are what permit these simultaneous choices. Equivalently, one can make the same filtered cancellation in an acyclic Čech resolution. Only a finite Taylor order is needed below.

The filtration weights of bases of the two cohomology spaces are

\[
H^0(W):(3,2,2,2),\qquad H^1(W):(0,1,1,1).
\tag{15}
\]

Use a differentiable marked trivialization of the pointed curve family and isomonodromic transport of the flat bundle. Beltrami representatives may be supported away from the punctures, so the canonical logarithmic lattice introduces no extra boundary term. In this model, every positive-order Taylor coefficient of the perturbation of the Dolbeault operator is a scalar contraction of the central flat connection, together with a scalar differential operator from the twist \(\mathcal O(-1)\). Each such coefficient lowers the central Hodge filtration by at most one. This assertion uses only the central Griffiths transversality, not a filtration on the deformed fibers.

Let \(h\) denote the filtration-preserving central contraction. The usual elimination of the acyclic summand gives the reduced differential as a sum of expressions of the form

\[
P\,\delta\,(h\delta)^j I,
\tag{16}
\]

with an immaterial alternating sign, where \(\delta\) is the positive-order perturbation, \(I\) chooses cohomology representatives, and \(P\) projects onto cohomology. A coefficient of total parameter degree \(r\) in (16) contains at most \(r\) perturbation factors. It therefore lowers the filtration by at most \(r\).

In the bases (15), the resulting formal reduction has block orders

\[
D(t)=
\begin{pmatrix}
O(\mathfrak m^3)&O(\mathfrak m^2)_{1\times3}\\
O(\mathfrak m^2)_{3\times1}&O(\mathfrak m)_{3\times3}
\end{pmatrix}.
\tag{17}
\]

For example, the distinguished section has filtration degree three, so reaching the degree-zero quotient of \(H^1(W)\) requires at least three perturbation factors. Reaching its degree-one part requires at least two. A determinant term either uses the upper-left entry and three lower-right entries, of total order at least \(3+1+1+1=6\), or uses two off-diagonal entries and two lower-right entries, of total order at least \(2+2+1+1=6\). The formal determinant is therefore in \(\mathfrak m^6\). Formal reduction and the holomorphic finite reduction (8) give the same determinant section up to a unit, proving (13). \(\square\)

The order bound is computable from a three-jet of the reduced matrix. Write its initial blocks as

\[
D(t)=
\begin{pmatrix}
c_3+O(\mathfrak m^4)&b_2+O(\mathfrak m^3)\\
a_2+O(\mathfrak m^3)&H_1+O(\mathfrak m^2)
\end{pmatrix},
\tag{18}
\]

where the subscripts are homogeneous degrees, and \(H_1\) is (11). The homogeneous degree-six term is

\[
\Delta_6=c_3\det H_1-b_2\operatorname{adj}(H_1)a_2.
\tag{19}
\]

If this polynomial is nonzero, the multiplicity is exactly six. Neither (13) nor (19) asserts that it is nonzero for the prescribed monodromy.

## Relation with the Malgrange function

Malgrange's original [*Sur les déformations isomonodromiques. I. Singularités régulières*](https://www.numdam.org/item/CIF_1982__17__A2_0.pdf), §5, printed pp. 14–15, defines the divisor by a finite-dimensional reduction of the Toeplitz operator: the local equation is the determinant of that reduction. This is the same determinant construction as (8), since both complexes compute the kernel and cokernel of the Birkhoff factorization problem, equivalently the cohomology of \(V(-1)\). In §6, Theorem 6.4, printed p. 20, Malgrange proves that the Schlesinger logarithmic one-form represents this determinant divisor. Thus, **if the prescribed canonical family has a trivial-bundle fiber**, its usual local isomonodromic \(\tau\) function differs from \(\Delta\) by a unit, and (13) gives \(\operatorname{ord}_0\tau\ge6\).

The qualification matters. Malgrange imposes a trivial initial bundle at the start of §3, printed p. 6. Likewise, [Bertola, *The Malgrange Form and Fredholm Determinants*](https://www.imath.kiev.ua/~sigma/2017/046/sigma17-046.pdf), §1, Assumption 3 on printed p. 1, assumes generically zero partial indices. Those statements do not themselves prove this assumption for our rank-four nilpotent-residue canonical family. Choosing a different logarithmic extension by integer shifts of exponents would change the bundle being tested.

Consequently one may use (4), the finite minors (7), the Hankel first jet (11), and the determinant jet (13) unconditionally as necessary tests at a hypothetical realization. One may not infer a nonzero global \(\tau_n\), a bound on the number of its high-multiplicity points, or a bound on \(n\) from the quoted divisor theorem alone.
