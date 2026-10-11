# A global parabolic pairing for the conifold family

Date: 2026-10-12. Status: an exact rational calculation and necessary Hodge conditions. This continues the [fourteen-puncture representation](period-conifold-factorization.md) and its [local polarized models](period-local-polarization.md). No global polarized variation or Calabi–Yau realization is constructed.

## Result

For every parameter \(n\ge1\), the parabolic cohomology of the specified rank-four local system has dimension eight. With the polarization and loop convention below, its Poincaré pairing is positive definite and has the same rational Gram matrix for every \(n\). Thus this global pairing does not bound the unbounded peripheral invariant \(\mu=4n^2\).

It does constrain any hypothetical global polarized variation of weight three and Hodge numbers \((1,1,1,1)\) underlying the representation. If

\[
a=\deg E^{3,0},\qquad b=\deg E^{2,1}
\]

are the degrees of its extended Hodge lines on \(\mathbf P^1\), then

\[
b=a+1,\qquad 1\le a\le5.
\tag{1}
\]

The outer logarithmic Higgs map has precisely thirteen simple zeros, one at each conifold point, and no other zeros. The middle Higgs map has \(10-2a\) zeros counted with multiplicity, all away from the punctures. These are necessary global conditions, stronger than merely fitting separate local nilpotent orbits.

## Tuple and convention

In the basis \((e_1,e_2,f_1,f_2)\), put

\[
J=\begin{pmatrix}0&I_2\\-I_2&0\end{pmatrix},\qquad S=-J,
\qquad \tau_v=I+vv^tJ.
\]

Use the four vectors

\[
a_n=e_1+ne_2,\quad b_n=e_1-ne_2,\quad c=f_1,\quad d=f_2,
\]

and write \(A=\tau_{a_n},B=\tau_{b_n},C=\tau_c,D=\tau_d\). The product-one tuple, expressed as period-map actions, is

\[
(T_1,\ldots,T_{14})
=\bigl(P^{-1},A,C,B,C,B,C,B,C,B,C,B,C,D\bigr),
\qquad P=AB^{-1}D.
\tag{2}
\]

The earlier thirteen-factor identity proves \(T_1\cdots T_{14}=I\).

The local note uses \(F(z+1)=T_iF(z)\) and the positivity convention \(i^{p-q}S(x,\bar x)>0\). The corresponding flat bundle identifies \((z,v)\) with \((z+1,T_iv)\). A constant horizontal vector transported once around the positive loop is therefore identified back to its initial fiber by \(T_i^{-1}\). In the right-row convention of Dettweiler–Wewers, the parallel-transport matrices are

\[
g_i=T_i^{-t}.
\tag{3}
\]

They satisfy \(g_1\cdots g_{14}=I\) and preserve the row pairing \(S(x,y)=-xJy^t\). This passage changes matrix action convention; it does not change the sign of the local polarization.

## Parabolic cocycle calculation

For right actions, the cocycle values \(v_i\) satisfy

\[
v_i\in\operatorname{im}(g_i-I),\qquad
\sum_{i=1}^{14}v_i g_{i+1}\cdots g_{14}=0.
\tag{4}
\]

Coboundaries are the tuples \((u(g_i-I))_i\). Their quotient is \(H^1(\mathbf P^1,j_*\mathbb V)\). This is the model of [Dettweiler–Wewers, *Variation of parabolic cohomology and Poincaré duality*, §1.2](https://arxiv.org/pdf/math/0411119).

For two cocycles \(v,z\), recursively set

\[
w_0(v)=0,\qquad w_i(v)=v_i+w_{i-1}(v)g_i,
\]

and choose \(z'_i\) with \(z'_i(g_i-I)=z_i\). Their Theorem 2.5 gives the pairing in the form

\[
Q(v,z)=\sum_{i=1}^{14}
S\bigl(w_i(v)-w_{i-1}(v),z'_i\bigr).
\tag{5}
\]

The formula is independent of the lifts after imposing (4), and descends through coboundaries.

The local image dimensions are \(3,1,\ldots,1\), totaling sixteen. The relation (4) has rank four, so the parabolic cocycle space has dimension twelve. There are no global invariant vectors; equivalently, the coboundary map has rank four. Thus the parabolic cohomology dimension is eight.

The [exact coefficient script](period-parabolic.py) selects independent rows of each \(g_i-I\), solves (4), and computes (5). It verifies symmetry, rank eight, and equality of the four-dimensional radical with the coboundary space. On a rational complement the resulting Gram matrix is

\[
G=\begin{pmatrix}
2&-1&0&-1&-1&0&-1&1\\
-1&2&1&0&1&-1&0&-1\\
0&1&2&-1&0&-1&-1&0\\
-1&0&-1&2&1&0&1&-1\\
-1&1&0&1&2&-1&0&-1\\
0&-1&-1&0&-1&2&1&0\\
-1&0&-1&1&0&1&2&-1\\
1&-1&0&-1&-1&0&-1&2
\end{pmatrix}.
\tag{6}
\]

There is no \(n\) in this matrix. Its determinant is one, and its exact \(LDL^t\) decomposition has diagonal

\[
2,\quad\frac32,\quad\frac43,\quad1,\quad1,
\quad\frac34,\quad\frac23,\quad\frac12.
\tag{7}
\]

This proves positive definiteness without a numerical eigenvalue approximation. The calculation works over \(\mathbf Q(n)\), and the cocycle basis has denominators only \(1,2,2n\); hence its specialization is valid for every positive integer \(n\).

Although (6) itself is an even unimodular integral matrix, the complement used in this calculation is rational and depends on \(n\). No identification of the natural integral parabolic lattice with the lattice defined by (6) is asserted. The conclusion needed here is constancy and positivity of the rational pairing.

## Hodge consequence

Assume that this local system admits a global polarized variation with the local Hodge types specified in the preceding note. Write \(\Sigma\) for its fourteen punctures. Since all monodromies are unipotent, its logarithmic Hodge bundle has lines

\[
L=E^{3,0},\quad M=E^{2,1},\quad
E^{1,2}=M^{-1},\quad E^{0,3}=L^{-1},
\]

and \(\deg\Omega^1_{\mathbf P^1}(\log\Sigma)=12\). The consecutive Higgs maps include

\[
\alpha:L\longrightarrow M\otimes\Omega^1(\log\Sigma),
\qquad
\beta:M\longrightarrow M^{-1}\otimes\Omega^1(\log\Sigma).
\tag{8}
\]

They are nonzero because the regular MUM point has nonzero residues in all three consecutive positions. Hodge curvature gives \(a=\deg L>0\) for the nonconstant top Hodge line. At each conifold point, the outer residue vanishes and the middle residue does not. Counting zeros of (8) gives

\[
b+12-a\ge13,\qquad 12-2b\ge0,
\quad\text{hence}\quad1\le a<b\le6.
\tag{9}
\]

Parabolic cohomology is then a pure polarized Hodge structure of weight four. Its Hodge numbers follow from [Doran–Harder–Thompson, *Hodge numbers from Picard–Fuchs equations*, Theorems 2.9 and 2.11](https://sigma-journal.com/2017/045/sigma17-045.pdf). The hypotheses in the original [Hollborn–Müller-Stach, Theorem 4.3](https://arxiv.org/pdf/1302.3047), namely irreducibility, nonzero consecutive Higgs maps and positive top degree, hold here. In the present thirteen-conifold, one-MUM case,

\[
(h^{4,0},h^{3,1},h^{2,2},h^{1,3},h^{0,4})
=(a-1,b-a-1,12-2b,b-a-1,a-1).
\tag{10}
\]

The total dimension is eight, agreeing with the direct calculation.

With the normalized positivity convention already fixed, the induced weight-four polarization is precisely \(+Q\) in (5). Here is a direct sign check. By [Zucker, *Hodge theory with degenerating coefficients*, Theorem 7.12](https://www.math.stonybrook.edu/~cschnell/mat690/Zucker.pdf), a class of total type \((P,Q)\) has an \(L^2\) harmonic representative

\[
\alpha=dz\otimes u+d\bar z\otimes v,
\qquad u\in V^{P-1,Q},\quad v\in V^{P,Q-1}.
\]

Put \(h_u=i^{P-Q-1}S(u,\bar u)\) and \(h_v=i^{P-Q+1}S(v,\bar v)\). Local positivity makes these nonnegative, with positive value for a nonzero vector. Then

\[
i^{P-Q}S(\alpha\wedge\bar\alpha)
=i(h_u+h_v)\,dz\wedge d\bar z
=2(h_u+h_v)\,dx\wedge dy.
\]

Integration is positive for every nonzero class. Dettweiler–Wewers use this complex orientation and identify the first argument with its dual by \(x\mapsto S(x,\cdot)\), so (5) is the same positive cup pairing. No further weight-dependent sign is inserted after normalizing \(S\).

For weight four, a polarized real symmetric form has negative directions on types \((3,1)+(1,3)\) and positive directions on the other three types. The positive definite matrix (6) therefore forces

\[
h^{3,1}=0,\qquad b=a+1.
\]

Together with (9), this proves (1). Equivalently, the signature formula \(12-4(b-a)\) must equal eight.

Now \(\deg\operatorname{Hom}(L,M\otimes\Omega^1(\log\Sigma))=13\). The thirteen conifold zeros already account for that whole degree, so every one is simple and there are no other zeros of \(\alpha\). Also \(\deg\operatorname{Hom}(M,M^{-1}\otimes\Omega^1(\log\Sigma))=10-2a\). The middle residue is nonzero at every puncture, so the zeros of \(\beta\) all lie in the open base. This proves the remaining assertions.

## Limitation

There are still five possible Hodge-degree pairs, \((a,b)=(1,2),\ldots,(5,6)\). None is excluded by this calculation, and none is realized here. In particular, rational parabolic polarization does not see the growing integral invariant \(4n^2\).

The next missing step is a global horizontal filtration satisfying (8) with these exact divisors, or an obstruction to such a filtration for large \(n\) as the punctured bases degenerate. Even an affirmative construction of abstract polarized variations would leave the separate Calabi–Yau realization and primitive ample-degree comparison unresolved.
