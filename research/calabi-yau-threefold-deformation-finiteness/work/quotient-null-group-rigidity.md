# Group rigidity and the measurable transverse cocycle

Date: 2026-10-16. Status: a new algebraic consequence of the full Green pencil, a precise higher-rank exclusion, and a genuine three-dimensional fixed-point consequence. The transverse projective derivative cocycle is already measurably conjugate to a constant representation. The remaining unitary phase is not automatically a sign cocycle, and equal Lyapunov spectra cannot remove a general measurable central twist. None of these statements supplies a continuous or holomorphic transverse frame.

## Accepted input

Work in the residual projective Calabi–Yau threefold and the one-point continuous-potential-quotient branch. The [full-pencil theorem](quotient-null-full-pencil.md) supplies
\[
L:W\longrightarrow Z^{1,1}(X),\qquad
M:W\xrightarrow{\sim}\operatorname{Sym}_2(\mathbb R),
\]
\[
L(v)_x=A_xM(v)A_x^*,\qquad
\operatorname{rank}_{\mathbb C}A_x=2
\quad\text{for almost every }x\in E.
\tag{1}
\]
The first formula suppresses the coordinate differentials of the corresponding real \((1,1)\)-form. The factors \(A_x\) are measurable and locally \(L^2\), unique up to a common unit complex scalar. The common null tangent line is
\[
\mathcal L_x=\ker A_x^{\mathsf T}.
\tag{2}
\]
The set \(E\) has positive smooth Calabi–Yau volume and is invariant modulo null sets under the chosen countable non-elementary group \(G\).

Accept additionally the [current entropy conclusion](quotient-null-entropy-rigidity-interface.md): the probability measure
\[
\nu=\frac{\mathbf1_E\mu}{\mu(E)}
\tag{3}
\]
is \(G\)-invariant and is a measure of maximal entropy for every loxodromic \(g\in G\), with complex Lyapunov exponents
\[
\left(\frac12\log\lambda_g,\ 0,\ -\frac12\log\lambda_g\right),
\qquad d_1(g)=d_2(g)=\lambda_g>1.
\tag{4}
\]
No ergodicity of \(\nu\), full-volume conclusion for \(E\), or periodic-point exponent statement is assumed. The algebraic cocycle statement below does not require (4).

## The actual group has rank one

The [null nonvanishing note](quotient-null-nonvanishing.md#small-reflection-group-and-special-fiber) records the finite kernel on \(N^1(X)\): an automorphism in that kernel fixes an ample class, and \(H^0(X,T_X)=0\). The same note explains why restriction to \(W\) determines the full cohomological action: the normalized orthogonal complementary vector is fixed. Thus
\[
\varrho:G\longrightarrow O(W,q)\simeq O(1,2)
\tag{5}
\]
has finite kernel and discrete integral image. Discreteness and the finite-kernel formulation are also used explicitly in [the dynamics note](quotient-null-dynamics.md#the-regular-surface-fibration-exclusion).

After passing to a subgroup of finite index, the image lies in
\[
SO^+(1,2)\simeq PSL_2(\mathbb R).
\tag{6}
\]
Non-elementarity means that this discrete rank-one group does not preserve a finite subset of the boundary. It does not give a lattice in a real-rank-two group.

There is a stronger obstruction to importing property (T). By [Faraut–Harzallah, *Distances hilbertiennes invariantes sur un espace homogène*, Corollary 7.4, pp. 205–206](https://www.numdam.org/article/AIF_1974__24_3_171_0.pdf#page=35), hyperbolic distance on \(\mathbb H^2\) is a conditionally negative definite kernel. Consequently
\[
\psi(g)=d_{\mathbb H^2}(o,\varrho(g)o)
\tag{7}
\]
is conditionally negative definite and defines an affine isometric Hilbert-space action whose displacement squared is \(\psi\). The function is proper on \(G\): bounded displacement lies in a compact subset of the isometry group, which meets the discrete image in finitely many elements, and each has finitely many lifts.

If a subgroup \(H\le G\) had property (T), this affine Hilbert-space action restricted to \(H\) would have a fixed point and hence bounded displacement. Properness forces \(H\) to be finite. The same argument applies to the image of any homomorphism from a property-(T) group. Therefore
\[
\boxed{\text{Every property-(T) subgroup of }G\text{ is finite.}}
\tag{8}
\]
This is a direct consequence of (5) and the cited negative-type kernel, rather than an unverified assumption that the dynamical group is a higher-rank lattice.

Likewise, the centralizer of a loxodromic element in the discrete image of (6) is cyclic: it lies in the one-dimensional diagonal subgroup, and a discrete subgroup of that group is cyclic. Restoring finite kernels and finite indices gives
\[
\boxed{C_G(g)\text{ is virtually cyclic for every loxodromic }g.}
\tag{9}
\]
Thus a commuting \(\mathbb Z^2\) of independent positive-entropy automorphisms cannot be extracted from \(G\).

## The precise higher-dimensional lattice theorem

[Cantat–Zeghib, *Holomorphic actions, Kummer examples, and Zimmer program*, Main Theorem, pp. 449–450](https://www.numdam.org/item/10.24033/asens.2170.pdf#page=4), treats a lattice \(\Gamma\) in an almost simple real Lie group \(H\) acting with infinite image on a compact Kähler \(n\)-fold, \(n\ge3\). When \(\operatorname{rank}_{\mathbb R}H=n-1\), a finite-index subgroup either acts through \(\operatorname{Aut}(X)^0\), with the indicated Lie-group extension, or the action is of Kummer type.

For \(n=3\), this requires real rank two. In the residual case \(\operatorname{Aut}(X)^0\) is trivial, so an action satisfying that premise would lie in the Kummer alternative. But the required lattice cannot have infinite image inside the present \(G\): higher-rank almost-simple lattices have property (T), as recalled in the same paper, Section 3.1.2, and (8) applies. The additional common measure (3) does not change this group-theoretic obstruction.

## Projective constancy from the pencil

Use left group actions, and now define the genuine cohomological representation by
\[
R(g)=(g^{-1})^*:W\to W.
\tag{10}
\]
Restrict to the orientation-preserving subgroup in (6). Its spin representation is projective: choose matrices \(S_g\in SL_2(\mathbb R)\), defined up to sign, so that
\[
M(R(g)v)=S_gM(v)S_g^{\mathsf T}.
\tag{11}
\]
The projective classes \([S_g]\) form a homomorphism.

In holomorphic coordinates let \(J_g=Dg_x\). Equivariance \(g^*L(v)=L(R(g)^{-1}v)\) and (1) imply, for every \(H\in\operatorname{Sym}_2(\mathbb R)\),
\[
J_g^{\mathsf T}A_{gx}H A_{gx}^*\overline{J_g}
=A_xS_g^{-1}HS_g^{-\mathsf T}A_x^*.
\tag{12}
\]
The uniqueness of the factor in (1) gives
\[
J_g^{\mathsf T}A_{gx}
=\zeta(g,x)A_xS_g^{-1},
\qquad |\zeta(g,x)|=1.
\tag{13}
\]
Because \(G\) is countable, all these formulas can be imposed simultaneously on one invariant conull subset of \(E\).

Let
\[
\mathcal Q_x=T_xX/\mathcal L_x,\qquad
q_x=A_x^{\mathsf T}:\mathcal Q_x\xrightarrow{\sim}\mathbb C^2.
\tag{14}
\]
Transposing (13) proves
\[
\boxed{
q_{gx}D\bar g_xq_x^{-1}
=\zeta(g,x)S_g^{-\mathsf T}.
}
\tag{15}
\]
Here \(D\bar g\) denotes the induced derivative on the measurable quotient bundle. Thus its projectivization is measurably conjugate to the constant representation
\[
g\longmapsto[S_g^{-\mathsf T}]\in PSL_2(\mathbb R).
\tag{16}
\]
This is an actual consequence of the pencil and its equivariance. No theorem converting Lyapunov spectra into a constant cocycle is needed for (16). Conversely, (16) supplies no regularity of \(q_x\) and does not make the measurable bundle \(\mathcal Q\) holomorphic.

If the projective representation admits an honest \(SL_2(\mathbb R)\) lift on a chosen subgroup, the scalars \(\zeta\) satisfy the ordinary \(U(1)\)-cocycle identity. Such a lift is available on a free subgroup by choosing lifts of its free generators. Without a chosen honest lift, (16) remains the unconditional statement and the signs in products of the \(S_g\) must be retained.

## Phase and determinant

The phase in (15) cannot be replaced unconditionally by a sign. Suppose, additionally, that the quotient derivative in some measurable trivialization is an \(SL_2(\mathbb C)\)-valued cocycle \(K(g,x)\), and that the spin representation has an honest lift. Write \(d(x)=\det q_x\), choose a measurable square root \(r(x)^2=d(x)\), and set
\[
\widehat q_x=r(x)^{-1}q_x.
\]
Then
\[
\widehat q_{gx}K(g,x)\widehat q_x^{-1}
=\varepsilon(g,x)S_g^{-\mathsf T},
\qquad
\varepsilon(g,x)=\zeta(g,x)\frac{r(x)}{r(gx)}.
\tag{17}
\]
Taking determinants gives \(\varepsilon^2=1\). Hence the extra determinant trivialization reduces the phase to a \(\{\pm1\}\)-cocycle.

A holomorphic volume form on \(X\), together with a zero center exponent, does not provide this transverse determinant trivialization. The full determinant relates the center line and its rank-two quotient; a zero exponent is an asymptotic modulus statement, not an equivariant complex trivialization. Even an invariant norm on the center line would leave a unitary phase to be controlled.

## A spectral obstruction for general measurable cocycles

The following elementary example separates projective constancy from linear constancy. It is not a holomorphic derivative example.

Let \(\Gamma=F_2=\langle a,b\rangle\), let \(\rho:\Gamma\to SL_2(\mathbb R)\) be a Schottky representation, and let
\[
\Omega=\{\pm1\}^{\Gamma}
\]
carry its product probability measure and the Bernoulli action \((gx)_h=x_{g^{-1}h}\). Define
\[
\varepsilon(a,x)=x_e,\qquad \varepsilon(b,x)=1.
\tag{18}
\]
The free-group property extends these assignments uniquely to a measurable central cocycle, using
\[
\varepsilon(gh,x)=\varepsilon(g,hx)\varepsilon(h,x),
\qquad
\varepsilon(s^{-1},x)=\varepsilon(s,s^{-1}x)^{-1}.
\]
Put
\[
C(g,x)=\varepsilon(g,x)\rho(g).
\tag{19}
\]
For every \(g,n,x\),
\[
\boxed{C(g^n,x)=\pm\rho(g)^n.}
\tag{20}
\]
All singular-value sequences, and therefore every Lyapunov spectrum, agree exactly with those of the constant representation. The projectivization of \(C\) is constant.

Nevertheless \(C\) is not measurably cohomologous to any constant representation, even allowing a \(GL_2(\mathbb C)\)-valued transfer. We give the elementary fact needed for this assertion.

**Lemma.** Let \(T\) be an invertible weakly mixing probability-preserving transformation, \(V\) a finite-dimensional complex vector space, \(L\in GL(V)\), and \(F:\Omega\to V\) measurable. If \(F(Tx)=LF(x)\), then \(F\) is almost everywhere constant.

**Proof.** The measure \(F_*\mu\) is \(L\)-invariant. Poincaré recurrence on a countable Euclidean base makes almost every vector in its support recurrent under \(L\). Jordan normal form then confines these vectors to
\[
V_c=\bigoplus_{|\lambda|=1}\ker(L-\lambda I).
\]
Expanding or contracting components, and nontrivial Jordan directions, cannot recur. Choose a Hermitian norm on \(V_c\) making \(L\) unitary. The norm of \(F\) is \(T\)-invariant, hence is one finite constant almost everywhere. Its coordinates are therefore in \(L^2\) and span a finite-dimensional invariant subspace of the Koopman operator. Weak mixing makes every vector in that subspace constant. \(\square\)

Suppose
\[
C(g,x)=B(gx)\sigma(g)B(x)^{-1}
\tag{21}
\]
for a constant representation \(\sigma\) and a measurable invertible matrix \(B\). The \(b\)-equation is
\[
B(bx)=\rho(b)B(x)\sigma(b)^{-1}.
\]
The restriction of the Bernoulli action to \(b\) is mixing: its sufficiently large powers separate any two prescribed finite coordinate sets. Apply the lemma on \(M_2(\mathbb C)\) to obtain \(B=B_0\) almost everywhere. The \(a\)-equation then reads
\[
x_e\rho(a)=B_0\sigma(a)B_0^{-1},
\]
contradicting the two equally likely values of \(x_e\).

Thus even exact singular-value data for all powers of all elements does not remove a measurable central twist. This does not disprove removal for the actual holomorphic derivative, whose geometric constraints are stronger. It does show that spectral equality alone cannot be that removal argument. Nor can finite \(\pi_1(X)\) by itself identify a dynamical measurable cocycle with a topological local system.

## A genuine threefold fixed-point consequence

[Cantat–Paris-Romaskevich–Xie, *Free actions of large groups on complex threefolds*, Theorem A](https://arxiv.org/pdf/2002.00494#page=1), proves that a smooth compact Kähler manifold of complex dimension at most three admitting a nonamenable subgroup of automorphisms acting freely at every point must be a three-dimensional complex torus.

The residual \(X\) is not a torus. Therefore every nonamenable subgroup \(H\le G\) contains some nonidentity element having a fixed point. In particular, choose a purely loxodromic Schottky subgroup in the non-elementary Lorentz image and lift its free generators to actual automorphisms. No nontrivial reduced word lies in the finite kernel, so the lifted subgroup is free and every nonidentity element is loxodromic. The cited theorem gives
\[
\boxed{
\text{Some loxodromic }g\in G\text{ has }\operatorname{Fix}(g)\ne\varnothing.
}
\tag{22}
\]
This is a global fixed-point consequence; it gives neither a fixed point in \(E\) nor its derivative spectrum.

The distinction between global and almost-everywhere freeness is essential here. For any nonidentity holomorphic automorphism, its fixed locus is a proper analytic subset. Since \(G\) is countable,
\[
N=\bigcup_{g\ne1}\operatorname{Fix}(g)
\tag{23}
\]
is \(G\)-invariant and \(\nu(N)=0\). Thus the action on \(E\setminus N\) is automatically free, whatever nonempty fixed loci occur elsewhere. Applying Theorem A after removing \(N\) would lose its compact-manifold hypothesis. The same issue remains even if \(E\) eventually proves to have full smooth volume.

## The remaining rigidity interface

There are rank-one cocycle rigidity theorems with substantially different input. For example, [Moraschini–Savini, *A Matsumoto–Mostow result for Zimmer's cocycles of hyperbolic lattices*, Theorem 1.5](https://arxiv.org/pdf/1909.00846#page=8), requires a closed surface group, a probability-preserving standard Borel action, a circle-homeomorphism cocycle with an essentially unique boundary map, and maximal Euler number. It gives measurable cohomology to a hyperbolization in the circle-homeomorphism category. The current group need not be a closed-surface lattice; (4) does not compute this Euler number; and the conclusion would not make the spatial frame \(q_x\) regular.

The actual measurable projective constancy (16) is therefore the appropriate established endpoint. To obtain a geometric classification one still needs spatial regularity or integrability of that frame, a holomorphic realization of the common line, or an argument controlling fixed loci and the derivative there. The exact higher-dimensional theorems above isolate sufficient extra input and give (22), while the phase example explains why another equality of Lyapunov spectra cannot by itself bridge the remaining gap.
