# A global real Hodge construction for the prescribed divisor pattern

Date: 2026-10-12. This continues the necessary condition in [the parabolic-pairing calculation](period-parabolic.md). It constructs global real polarized variations with the required local Hodge types and divisor pattern. It does not identify their monodromy with the prescribed integral representations \(\rho_n\).

The continuation [period-higgs-kernel.md](period-higgs-kernel.md) excludes the degree-five type for every prescribed \(\rho_n\), using its nontrivial kernel and Filip's theorem. All five real constructions below remain valid; only degrees one through four remain candidates for that specific monodromy.

## Result

Let \(C=\mathbf P^1\), let

\[
\Sigma=p_0+p_1+\cdots+p_{13},\qquad U=C\setminus\Sigma,
\]

be any fourteen distinct points, with \(p_0\) designated as the MUM point. For each \(a\in\{1,2,3,4,5\}\) and every effective divisor \(Z\) on \(U\) of degree \(10-2a\), there exists an irreducible real polarized variation of Hodge structure of weight three and Hodge numbers \((1,1,1,1)\) with the following properties:

* Its extended Hodge lines have degrees \((a,a+1,-a-1,-a)\).
* Its outer Higgs maps vanish simply at \(p_1,\ldots,p_{13}\) and nowhere else.
* Its middle Higgs map has divisor \(Z\).
* Local monodromy is unipotent, with Jordan partition \([4]\) at \(p_0\) and \([2,1,1]\) at the other thirteen points. The limiting Hodge types are respectively Hodge–Tate MUM and conifold.
* Its real monodromy is Zariski dense in \(\operatorname{Sp}(4,\mathbf R)\).

Thus the divisor configuration found previously has no further obstruction at the level of existence of a global real polarized VHS. The remaining problem for \(\rho_n\) is an inverse-monodromy problem, with integrality and Calabi–Yau realization still separate requirements.

## Higgs construction

Put

\[
K_{\log}=\Omega_C^1(\log\Sigma)\simeq\mathcal O_C(12),\qquad
L=\mathcal O_C(a),\qquad M=\mathcal O_C(a+1).
\]

Choose nonzero sections

\[
\alpha\in H^0(C,M L^{-1}K_{\log}),\qquad
\beta\in H^0(C,M^{-2}K_{\log})
\]

with

\[
\operatorname{div}(\alpha)=p_1+\cdots+p_{13},\qquad
\operatorname{div}(\beta)=Z.
\tag{1}
\]

Their line bundles have degrees \(13\) and \(10-2a\), so these sections exist and are unique up to nonzero constants. In particular, \(\beta\) is nonzero at every puncture, and \(\alpha\) is nonzero at \(p_0\).

Define

\[
E=L\oplus M\oplus M^{-1}\oplus L^{-1}
=E^{3,0}\oplus E^{2,1}\oplus E^{1,2}\oplus E^{0,3}
\]

and the logarithmic Higgs field

\[
\theta=
\begin{pmatrix}
0&0&0&0\\
\alpha&0&0&0\\
0&\beta&0&0\\
0&0&\alpha&0
\end{pmatrix}.
\tag{2}
\]

All parabolic weights are zero. Here the permitted residue is nilpotent; one does not impose the stronger condition that the residue vanish just because the parabolic filtration has a single weight.

The alternating holomorphic form

\[
Q=
\begin{pmatrix}
0&0&0&1\\
0&0&-1&0\\
0&1&0&0\\
-1&0&0&0
\end{pmatrix}
\tag{3}
\]

uses the natural dualities between the line bundles. Directly,

\[
\theta^tQ+Q\theta=0.
\tag{4}
\]

The grading makes this a system of Hodge bundles. Scaling its four summands by \(t^3,t^2,t,1\) conjugates \(\theta\) to \(t^{-1}\theta\); hence its isomorphism class is fixed by the Higgs-field scaling action.

## Stability

The degree of \(E\) is zero. At the generic point of \(C\), both \(\alpha\) and \(\beta\) are nonzero, so \(\theta\), after trivializing \(K_{\log}\), is a single nilpotent Jordan block of length four.

A single Jordan block has exactly one invariant subspace of each proper nonzero dimension: the corresponding kernel of its power. Consequently every saturated proper \(\theta\)-invariant subbundle is one of the three tails

\[
L^{-1},\qquad M^{-1}\oplus L^{-1},\qquad
M\oplus M^{-1}\oplus L^{-1}.
\]

Their degrees are respectively

\[
-a,\qquad -2a-1,\qquad -a.
\tag{5}
\]

All are strictly negative. An unsaturated subsheaf has no larger degree than its saturation. Since all parabolic weights vanish, this proves parabolic stability without any genericity condition on \(Z\), including when points of \(Z\) repeat.

## Global variation and residue

Apply Simpson's correspondence between stable filtered regular Higgs bundles of degree zero and irreducible tame harmonic bundles: [*Harmonic bundles on noncompact curves*, JAMS 3 (1990), theorem on p. 718](https://www.ams.org/journals/jams/1990-03-03/S0894-0347-1990-1040197-8/). The same paper identifies the fixed points with variations of Hodge structure, in its synopsis on p. 722 and §8. The relevant primary text is also available in [the MIT copy](https://math.mit.edu/events/talbot/2011/library/simpson_AMS_harmonic_bundles_noncompact.pdf).

The resulting harmonic metric gives a flat connection on \(U\) and a global complex polarized VHS with the displayed grading. This is an existence theorem for the global differential equation, rather than a collection of local nilpotent orbits.

For the local conjugacy classes, Simpson's residue correspondence on pp. 719–720 and in §7 preserves the nilpotent Jordan partitions. Zero parabolic weights and zero residue eigenvalues give unipotent monodromy. The residue of (2) has rank one and square zero at every \(p_i\), \(i>0\), since only its middle arrow survives. At \(p_0\), all three arrows survive, giving a single length-four Jordan block. Their positions in the Hodge grading give the conifold and Hodge–Tate MUM limiting types. These statements concern conjugacy over \(\mathbf R\) or \(\mathbf C\); they do not assign any integral unit-transvection normalization or value of the integral MUM invariant \(\mu\).

## Real structure and polarization

The real form can be checked directly, so complex VHS existence is not being substituted for real VHS existence.

Let \(h\) be the tame harmonic metric furnished by the correspondence. Its uniqueness up to scalar, together with the unit-circle grading action, makes the four Hodge summands orthogonal. Write its local matrix as

\[
H=\operatorname{diag}(h_0,h_1,h_2,h_3),\qquad h_i>0.
\]

The self-duality (3)–(4) identifies this stable Higgs bundle with its dual. Uniqueness of the harmonic metric allows one constant normalization for which

\[
h_0h_3=h_1h_2=1.
\tag{6}
\]

The bilinear form \(Q\) is flat under the correspondence. The indefinite Hermitian form

\[
K=\operatorname{diag}(h_0,-h_1,h_2,-h_3)
\tag{7}
\]

is also flat: the metric connection preserves the grading, whereas \(\theta\) and its metric adjoint exchange the two signs in (7).

Use the convention that a Hermitian form is linear in its first argument. Define the flat antilinear operator \(\sigma\) by

\[
Q(x,\sigma y)=K(x,y).
\tag{8}
\]

In the chosen frame, \(\sigma y=A\overline y\), where

\[
A=Q^{-1}K=
\begin{pmatrix}
0&0&0&h_3\\
0&0&h_2&0\\
0&h_1&0&0\\
h_0&0&0&0
\end{pmatrix}.
\]

Equation (6) gives

\[
A\overline A=I,\qquad A^tQA=-Q.
\tag{9}
\]

Therefore \(\sigma^2=I\), its fixed part is a rank-four real local system, and \(\sigma(E^{p,q})=E^{q,p}\). The form

\[
S=iQ
\tag{10}
\]

is real on this real local system: the second identity in (9) gives
\(S(\sigma x,\sigma y)=\overline{S(x,y)}\).

For \(x\) in the summand indexed by \(j\in\{0,1,2,3\}\), of type \((3-j,j)\), equations (7)–(10) yield

\[
i^{3-2j}S(x,\sigma x)
=i^{3-2j}\,i\,(-1)^j h(x,x)
=h(x,x)>0.
\tag{11}
\]

This is exactly the normalized positivity convention used in the preceding notes. Hodge orthogonality follows from (3), and the flat connection satisfies Griffiths transversality by construction. Thus this is a real polarized VHS, with monodromy in the real symplectic group. The factor \(i\) in (10) does not require a rational or integral structure: the assertion here is over \(\mathbf R\).

## Density

Here is a short argument for Zariski density. Let \(G\subset\operatorname{Sp}(4,\mathbf C)\) be the complex Zariski closure of the monodromy. Irreducibility makes \(G\) reductive. Every unipotent element belongs to \(G^\circ\), since the Zariski closure of its cyclic subgroup is connected.

The regular unipotent at \(p_0\) forces the action of \(G^\circ\) on \(\mathbf C^4\) to be irreducible: a nontrivial direct-sum decomposition into \(G^\circ\)-modules would give more than one Jordan block. Its connected center is trivial by Schur's lemma and the symplectic condition, so \(G^\circ\) is semisimple.

The proper connected semisimple possibility with an irreducible four-dimensional symplectic representation is \(\operatorname{SL}_2\) acting by \(\operatorname{Sym}^3\). To see the small-dimensional alternatives, rank is at most two and dimension at most ten, excluding \(G_2\); type \(A_2\) has no irreducible four-dimensional representation, and the four-dimensional irreducible representation of \(A_1\times A_1\) is the tensor product of two alternating two-dimensional representations, hence is orthogonal. Type \(C_2\) gives the entire ambient group. But every nontrivial unipotent in \(\operatorname{Sym}^3\operatorname{SL}_2\) has one length-four block, whereas our conifold monodromies have rank one. This excludes the proper possibility. Hence \(G=\operatorname{Sp}(4,\mathbf C)\), and the real Zariski closure is \(\operatorname{Sp}(4,\mathbf R)\).

## Energy constraint

There is also a quantitative necessary condition useful for a future boundary argument. With the metric adjoint denoted by \(\dagger\), normalize the Higgs energy as

\[
\mathcal E=\frac{i}{2\pi}\int_U\operatorname{tr}(\theta\wedge\theta^\dagger).
\tag{12}
\]

This integral is finite and positive. Let \(x\) be the similarly normalized energy of the first outer arrow and \(y\) that of the middle arrow. The last outer arrow has energy \(x\), by (6). The first two diagonal entries of Hitchin's equation \(F_h+[\theta,\theta^\dagger]=0\), integrated over \(U\), give

\[
a=x,\qquad a+1=y-x.
\]

Here parabolic Chern–Weil degree equals ordinary degree because the parabolic weights vanish; the logarithmic metric growth has no residual degree contribution. Consequently

\[
\boxed{\mathcal E=2x+y=4a+1\in\{5,9,13,17,21\}.}
\tag{13}
\]

Thus any realization of \(\rho_n\) by the required VHS, even on a varying marked base, has one of these five energies. Turning this into a bound on \(n\) would require a lower bound for the energy of \(\rho_n\) that remains valid as the base degenerates. No such lower bound is proved here.

## Parameter and prescribed monodromy

For a fixed marked base and fixed \(a\), the construction is parametrized by

\[
\operatorname{Sym}^{10-2a}(U).
\tag{14}
\]

Indeed, the diagonal symplectic gauge transformation with entries \((r,s,s^{-1},r^{-1})\) rescales \(\alpha\) by \(s/r\) and \(\beta\) by \(s^{-2}\). Their two nonzero scalar factors can therefore be removed independently. Their divisors are the remaining data. The five complex dimensions are \(8,6,4,2,0\); the last case gives one isomorphism class of graded Higgs bundle for each marked base.

Conversely, a VHS satisfying the previous note's necessary conditions has precisely these four line bundles on \(\mathbf P^1\). Polarization identifies the two outer maps, and their divisors and the middle divisor have the form (1). Thus, after choosing the line-bundle identifications, its graded Higgs bundle is one of (2).

This gives an explicit necessary and sufficient test for the prescribed real representation \(\rho_n\) on a chosen marked base: its zero-weight tame nonabelian-Hodge transform must be isomorphic to one of the five displayed types, with \(Z\subset U\). It also supplies all the candidate global horizontal filtrations through the corresponding harmonic metrics. The calculation performed here does not solve that harmonic inverse-monodromy test for any \(n\).

Neither the finite-dimensional parameter spaces in (14) nor their projective compactifications imply finiteness of integral monodromy points. In particular, this construction yields no invariant integral lattice, no bound on \(n\), and no Calabi–Yau family. When divisor points approach punctures, local residues can change type; when the punctured base degenerates, one must additionally analyze the new node monodromies and the harmonic metrics. Those boundary questions remain open for the specified sequence.

## A nodal partition and its Hodge obstruction

There is an exact algebraic splitting of the specified \(\rho_n\) in which all dependence on \(n\) moves into the node gluing. It also illustrates a Hodge obstruction that an actual degeneration would have to address.

Retain \(A_n=\tau_{e_1+ne_2}\), \(B_n=\tau_{e_1-ne_2}\), \(C=\tau_{f_1}\), \(D=\tau_{f_2}\), and put

\[
U_n=A_nB_n^{-1}=I+2n(E_{14}+E_{23}),\qquad
T_{0,n}=(U_nD)^{-1}.
\tag{15}
\]

In the cyclically ordered fourteen-puncture tuple, the last puncture \(D\) is adjacent to the first puncture \(T_{0,n}\). Put these two points on a tail component. The two component tuples, with mutually inverse node monodromies, are

\[
\begin{aligned}
\text{main: }&\bigl(A_n,(C,B_n)^5,C,U_n^{-1}\bigr),\\
\text{tail: }&\bigl(D,T_{0,n},U_n\bigr).
\end{aligned}
\tag{16}
\]

Both products are one: \((CB_n)^5C=B_n^{-1}\), and \(D(U_nD)^{-1}U_n=I\). The main component has twelve original punctures and the node; the tail has the MUM puncture, one conifold puncture, and the node. Both pointed rational components are stable.

The symplectic matrices

\[
R_n=\operatorname{diag}(1,n,1,n^{-1}),\qquad
H_n=\operatorname{diag}(n,1,n^{-1},1)
\tag{17}
\]

conjugate the corresponding \(n=1\) main and tail tuples to those in (16), respectively. Indeed, \(R_n\) sends \(a_1,b_1,c\) to \(a_n,b_n,c\); \(H_n\) fixes \(d\) and sends \(U_1\) to \(U_n\). Both matrices send \(U_1\) to \(U_n\). Hence the relative gluing matrix is

\[
K_n=R_n^{-1}H_n
=\operatorname{diag}(n,n^{-1},n^{-1},n),\qquad
K_nU_1=U_1K_n.
\tag{18}
\]

Thus the component representations are exactly constant up to independent real symplectic conjugacy; \(n\) is carried by an unbounded split torus in the node centralizer. This is a representation-theoretic gluing statement, with no analytic plumbing assertion.

For comparison, the terminal pair \((C,D)\) does not have this property. Its node monodromy is \(CD\), and the other component contains \(B_n\), so the conjugacy invariant

\[
\operatorname{tr}(B_nCD)=3-n^2
\]

already diverges on that component.

The successful splitting (16) has a decisive obstruction to ordinary polarized CY-type nodal plumbing. In the period-action convention and with \(S=-J\), its node logarithm is

\[
N_n=\log U_n=2n(E_{14}+E_{23}),\qquad
N_n^2=0,\quad\operatorname{rank}N_n=2.
\]

The monodromy weight filtration centered at three satisfies

\[
W_2=W_3=\ker N_n=\operatorname{im}N_n
=\langle e_1,e_2\rangle,\qquad W_4=V.
\]

The primitive part is all of \(\operatorname{Gr}_4^W\), and its symmetric form, in the quotient basis \((\bar f_1,\bar f_2)\), is

\[
\bigl(S(x,N_ny)\bigr)
=\begin{pmatrix}0&2n\\2n&0\end{pmatrix}.
\tag{19}
\]

Its signature is \((1,1)\), unchanged if the node orientation replaces \(N_n\) by \(-N_n\).

For completeness, a weight-three limiting mixed Hodge structure of CY type \((1,1,1,1)\) with \(N^2=0\) and \(\operatorname{rank}N=2\) must instead have a definite primitive form. The two length-two Jordan chains use all four dimensions, so \(\operatorname{Gr}_3^W=0\), and \(N:\operatorname{Gr}_4^W\to\operatorname{Gr}_2^W\) is an isomorphism of type \((-1,-1)\). The conditions \(F^4=0\), \(F^0=V\), and their conjugates permit only primitive types \((3,1),(2,2),(1,3)\) in weight four. Since \(\dim F^3=1\), the \((3,1)\) dimension is one; conjugation gives one \((1,3)\) dimension. These exhaust the two-dimensional primitive space. Its Weil operator is therefore \(-I\), and the normalized polarization convention requires \(S(x,Ny)\) to be negative definite. This is the primitive-polarization criterion of [Cattani–Kaplan, Definition 1.16, p. 72](https://www.numdam.org/item/AST_1989__179-180__67_0.pdf), specialized by the preceding dimension calculation.

The indefinite form (19) consequently cannot be the node of an admissible polarized weight-three VHS of this CY type, on either component. The algebraic splitting alone therefore neither constructs a bounded-energy VHS degeneration nor disproves an energy-divergence obstruction. It does show that component trace growth cannot supply such an obstruction for this partition: a proof must control the neck, the polarization, or another feature of the degeneration. Proving that every hypothetical bounded-energy realization with \(n\to\infty\) forces this particular forbidden splitting would be a new compactness theorem; it has not been established here. Other splittings and arbitrary global VHS realizations are not excluded.
