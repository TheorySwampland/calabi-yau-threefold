# Fixed local monodromy does not bound the integral invariant

Date: 2026-10-12. Status: explicit integral symplectic representations and exact symbolic verification; independent review remains pending. No polarized variation of Hodge structure or Calabi–Yau realization is asserted.

## Statement

For every integer \(n\ge1\), there is a representation

\[
\rho_n:\pi_1(\mathbf P^1\setminus S)\longrightarrow\operatorname{Sp}_4(\mathbf Z),
\qquad |S|=14,
\tag{1}
\]

with the following properties.

* The lattice and its unimodular alternating form are fixed.
* One primitive peripheral monodromy \(T_n\) is regular unipotent, with
  \[
  \mu(T_n)=\gcd\{\text{entries of }(T_n-I)^3\}=4n^2.
  \tag{2}
  \]
* The other thirteen primitive peripheral monodromies are unit transvections along primitive integral vectors. They all have the same sign, using one fixed convention for the alternating form, and lie in a single integral symplectic conjugacy class.
* The rational conjugacy class at each of the fourteen punctures is independent of \(n\).
* The image is Zariski dense in \(\operatorname{Sp}_{4,\mathbf Q}\); in particular the rational representation is absolutely irreducible and semisimple.

Thus fixed rank, genus, puncture count, self-duality, quasi-unipotence, semisimplicity, fixed rational local types, and even primitive unit transvections of a common sign at every other puncture do not bound \(\mu\). These are representations on any chosen fixed punctured sphere; they need not be Hodge-theoretic.

The transvection condition is the local linear-algebra pattern of Picard–Lefschetz conifold monodromy. It does not certify the existence of actual nodal degenerations. For the geometric formula and its distinction from maximally unipotent monodromy, see [Almkvist–van Straten, Appendix B](https://link.springer.com/article/10.1007/s10801-023-01272-0).

## A fixed integral lattice

Let \(L=\mathbf Z^4\), with ordered basis \(e_1,e_2,f_1,f_2\), and put

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},
\qquad
\omega(v,w)=v^tJw.
\]

For a column vector \(v\), set

\[
N_v=vv^tJ,\qquad \tau_v=I+N_v.
\tag{3}
\]

Since \(v^tJv=0\), we have \(N_v^2=0\), and direct multiplication gives \(\tau_v^tJ\tau_v=J\). If \(v\) is primitive, unimodularity of \(J\) makes the row \(v^tJ\) primitive as well. Hence \(N_v\) has rank one and its entries have gcd one. Every primitive integral vector extends to a symplectic basis, so all such \(\tau_v\) are conjugate in \(\operatorname{Sp}_4(\mathbf Z)\).

Choose

\[
a=e_1+ne_2,\qquad b=e_1-ne_2,\qquad c=f_1,\qquad d=f_2.
\tag{4}
\]

All four vectors are primitive. Define

\[
P_n=\tau_a\tau_b^{-1}\tau_d
=
\begin{pmatrix}
1&-2n&0&2n\\
0&1&2n&0\\
0&0&1&0\\
0&-1&0&1
\end{pmatrix}.
\tag{5}
\]

For \(A_n=P_n-I\), direct multiplication gives

\[
A_n^4=0,\qquad A_n^3=-4n^2E_{13}.
\tag{6}
\]

In particular \(P_n\) is regular unipotent. Put \(T_n=P_n^{-1}\). Since \(A_n^4=0\),

\[
(T_n-I)^3=-A_n^3=4n^2E_{13},
\]

which proves (2). No base change, nonprimitive loop, lattice rescaling, or varying polarization form is used.

The regular unipotent rational type is also fixed. Namely,

\[
D_n=\operatorname{diag}(n,1,n^{-1},1)\in\operatorname{Sp}_4(\mathbf Q),
\qquad P_n=D_nP_1D_n^{-1}.
\tag{7}
\]

## Replacing the inverse by positive transvections

The vectors \(b,c\) have pairing \(\omega(b,c)=1\). Their span is a unimodular symplectic plane, and the product \(\tau_b\tau_c\) has order six on that plane and is the identity on its symplectic complement. Thus

\[
(\tau_b\tau_c)^6=I,
\qquad
\tau_b^{-1}=(\tau_c\tau_b)^5\tau_c.
\tag{8}
\]

Substitution into (5) yields a factorization into thirteen transvections, all using the convention (3):

\[
P_n=\tau_a(\tau_c\tau_b)^5\tau_c\tau_d.
\tag{9}
\]

Let \(g_0,g_1,\ldots,g_{13}\) be the usual positively oriented primitive peripheral generators for a sphere with fourteen punctures, with \(g_0g_1\cdots g_{13}=1\). Send \(g_0\) to \(T_n\), and the remaining generators in order to the thirteen factors of (9). Their product is the identity, so this defines (1).

All thirteen transvection classes are fixed even integrally. Equation (7) fixes the remaining class rationally. This does not make the full rational representations constant: for example,

\[
\operatorname{tr}(\tau_a\tau_d)=4-n^2.
\tag{10}
\]

The varying value of \(\mu(T_n)\) distinguishes the integral local systems even after allowing a mapping class of the punctured sphere. A homeomorphism must preserve the unique regular-unipotent puncture; it sends its primitive peripheral generator to a conjugate of itself or its inverse, both of which preserve \(\mu\).

## Zariski density

Let \(G_n\) be the rational Zariski closure of the image. Since \(\tau_v^m=I+mN_v\), the powers of each of the four transvections have Zariski closure containing the one-parameter unipotent subgroup \(I+tN_v\). Hence

\[
N_a,N_b,N_c,N_d\in\operatorname{Lie}(G_n).
\]

Write

\[
S_{vw}=(vw^t+wv^t)J.
\]

The bracket identity

\[
[N_v,N_w]=\omega(v,w)S_{vw}
\tag{11}
\]

and the pairings

\[
\omega(a,c)=\omega(b,c)=1,\qquad
\omega(a,d)=n,\qquad \omega(b,d)=-n
\]

give \(S_{ac},S_{bc},S_{ad},S_{bd}\). The two missing cross terms follow from

\[
[S_{ac},N_b]=-S_{ab},
\qquad
[S_{ac},N_d]=nS_{cd}.
\tag{12}
\]

The four vectors \(a,b,c,d\) form a rational basis when \(n\ne0\). Consequently their four squares and six pairwise symmetric products form a basis of \(\operatorname{Sym}^2(\mathbf Q^4)\), identified with \(\mathfrak{sp}_4\) by right multiplication by \(J\). Equations (11)–(12) therefore give

\[
\operatorname{Lie}(G_n)=\mathfrak{sp}_4.
\]

Since \(\operatorname{Sp}_4\) is connected, \(G_n=\operatorname{Sp}_4\). This proves density and absolute irreducibility.

## Verification

The companion [symbolic certificate](period-conifold-factorization.py) verifies, with one symbolic positive integer \(n\), the matrix (5), the order-six identity, the thirteen-factor product, symplecticity, nilpotence orders, the cubic invariant, the rational conjugation, the two extra brackets, the ten-dimensional Lie span, and the trace (10).

Run from the repository root with:

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-conifold-factorization.py

Primitivity is immediate from the coordinates in (4), and the proof above supplies the all-\(n\) geometric interpretation of the symbolic identities.

## Consequence and remaining Hodge condition

The preceding [proper-monodromy bound](period-proper-monodromy.md) reduces an unbounded sequence of \(\mu\) for rank-four polarized integral variations of Calabi–Yau type over bounded \((g,s)\) to dense \(\operatorname{Sp}_4\) monodromy. The present construction shows that the residual dense case cannot be closed by only strengthening the listed local or lattice conditions.

The missing structure includes a holomorphic Hodge filtration satisfying Griffiths transversality and the Hodge–Riemann positivity relations, with the specified Calabi–Yau Hodge numbers. Those constraints are global. Deligne's finiteness theorem for variations over a fixed algebraic base is therefore not contradicted. Indeed it implies that, on any one fixed complex punctured sphere, only finitely many of the pairwise distinct representations above could underlie such variations. Uniform finiteness while the base curve varies is a separate issue; [Engel–Tayou, Introduction, Question 1 and Theorem 1.2](https://arxiv.org/html/2305.00943v2#S1), formulate that question and prove their result for the anisotropic case, which excludes the nontrivial unipotents used here.

No member of (1) is proved to underlie a Calabi–Yau variation, and no relation between its \(\mu(T_n)\) and the primitive ample degree of an actual threefold has been established. Thus this is a precise obstruction to a group-theoretic proof route, not a counterexample to the main deformation-finiteness proposition.
