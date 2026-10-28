# Integrability at a residual contact

Date: 2026-10-28. Status: new deductions inside the actual ideal-kernel sector, awaiting independent review. This note uses the complete proper original nodal family and the actual extension deformation family. It introduces no substitute local incidence model and leaves earlier notes unchanged.

## Scope and result

Retain the actual common-point ideal-kernel equivalence, the smooth integral full divisorial fiber \(S\subset Y\), and a nonempty residual curve \(C\) meeting \(S\) properly. Put \(Z=C\cap S\). Consider the remaining free-pencil case

\[
A=M+F,\qquad M\ne0,\quad M^2=0,
\qquad R\simeq\mathbf P^1\subset F,
\qquad n_R=1,
\tag{I1}
\]

where \(R\) is horizontal, \(j=MR\in\{1,2\}\), and its parameter discriminant Hessian is zero. The source node remains nondegenerate. Use the exact finite-contact data from [the residual pencil note](source-pencil-residual.md):

\[
D_R=C\cap R,\qquad \delta=\deg D_R,
\qquad J=\mathcal O_R(M),
\qquad E\le D_R,\qquad e=\deg E\ge j.
\tag{I2}
\]

Here \(D_R\) is the divisor cut by the residual ideal on \(R\), and \(E\) is the zero divisor lost when the divided tangent covector is restricted to the source node plane. The [exact zero-Hessian calculation](source-pencil-discriminant.md#the-exact-finite-obstruction-on-a-horizontal-rational-component) supplies (I2), retaining contact orders.

**Extension-space conclusion.** If the actual fixed-endpoint extension space has dimension two, then

\[
\boxed{R^2=j-e-2+\delta\ge j-2.}
\tag{I3}
\]

Thus a negative component in this case has \(j=1\) and \(-R^2\le1\). Together with the already bounded fixed-component contributions, this closes the proper-residual free-moving sector when that extension space has dimension two. Any remaining escape in (I1) must have a unique nonsplit extension for its fixed torsion and quotient.

**Constant-branch conclusion.** If \(e=j\), the complementary node branch is an actual fixed source curve \(\Gamma\subset C_y\) for every \(y\in R\), and its residual contact has \(\delta\le2\). It cannot be contained in the actual nonflat locus \(\Sigma\). If it contributes both node branches at \(x\), then \(R^2=\delta-2\), which is already bounded below. Otherwise its generic nearby points are ordinary source points whose transposed curves contain \(R\) as a rational component of multiplicity one. In this last alternative,

\[
\boxed{N_{R/Y}\simeq\mathcal O(-1)\oplus\mathcal O(-1)
\quad\text{or}\quad
\mathcal O\oplus\mathcal O(-2).}
\tag{I4}
\]

The ordinary curves in this alternative are reducible. General ordinary integrality does not exclude a source curve lying in their reducible locus.

## The two source branch lines

Let \(W=T_xX\). The source node plane has exact sequence

\[
0\longrightarrow P\longrightarrow W\otimes\mathcal O_R
\longrightarrow\mathcal O_R(S+D_R)\longrightarrow0.
\tag{I5}
\]

Its quadratic form takes values in \(\mathcal O_R(A-D_R)\) and is nondegenerate. The divided tangent covector gives a surjection \(W\otimes\mathcal O_R\to J\). After removing the zero divisor \(E\) from its restriction to \(P\), the kernel is an isotropic line \(U\). The other isotropic line gives the splitting

\[
P=U\oplus U',
\qquad U'\simeq J(-E).
\tag{I6}
\]

This uses the actual node form; it does not identify the source and parameter Hessians. Its degree consequence is

\[
\deg U'=j-e\le0,
\qquad
\deg P=-SR-\delta=R^2+2-\delta,
\tag{I7}
\]

where the final equality is adjunction on the smooth rational \(R\). If either source branch line is constant, its degree is zero. The arguments below explain when such a line is forced by actual geometric integrability.

## An extension curve supplies the kernel branch

Write the actual point sheaf as

\[
0\longrightarrow T\longrightarrow M_x\longrightarrow Q\longrightarrow0,
\qquad T=i_*\mathcal O_S(-A),\quad Q=I_C(-S).
\tag{I8}
\]

The integral-support extension theorem gives

\[
1\le\rho:=\dim\operatorname{Ext}^1_Y(Q,T)\le2.
\tag{I9}
\]

Assume \(\rho=2\). The open set of the projective extension line near the actual class maps, under the fixed inverse equivalence, to source points. Its image lies in \(\Sigma\), and every point on that image retains the same full torsion support \(S\).

The map is immersed at the actual class. To see the infinitesimal point, take a first-order change of the extension class. If its middle term were a trivial first-order deformation, its trivializing isomorphism would preserve the intrinsic \(Y\)-torsion. Indeed the fixed quotient \(Q\otimes\mathbf C[\epsilon]/(\epsilon^2)\) is torsion-free as an \(\mathcal O_Y\)-module. Thus the isomorphism preserves the two fixed endpoints and changes the extension only by their scalar automorphisms. The tangent vector in projective extension space is then zero. Full faithfulness and the point deformation functor identify this with injectivity of the tangent map to the smooth source \(X\).

Let \(\Gamma_e\) be the resulting immersed source branch and \(v\in W\) its nonzero tangent. Since all its point objects have the same divisorial support, \(\Gamma_e\times S\) lies in the actual incidence. The product is reduced, so the fiberwise containment is scheme-theoretic. Differentiating along \(\Gamma_e\) gives

\[
d_xf(v)=d_xg(v)=0\quad\text{on }S.
\tag{I10}
\]

Hence \(v\in\ker V\), and its divided tangent covector on \(R\) is also zero. On the other hand, \(\Gamma_e\subset C_y\) for every \(y\in R\), so \(v\) is an actual isotropic branch direction of the node. It follows that the line \(U\) in (I6) is the constant line \(\mathbf Cv\otimes\mathcal O_R\).

Therefore \(\deg P=\deg U'=j-e\). Comparing with (I7) proves (I3). This step uses the actual extension family and its first-order classification, rather than just the numerical equality \(\dim\operatorname{Ext}^1(M_x,M_x)=3\).

For the degree consequence, the multiple fixed components, vertical components, and nonzero-Hessian horizontal components are already bounded in [source-pencil-residual.md](source-pencil-residual.md). The only remaining components there satisfy (I1), and (I3) bounds their negative square by one. Their number is bounded by \(HA\le K\). The same aggregate fixed-divisor estimate and the normal nef shift consequently bound \(S\) and its full point objects in the \(\rho=2\), \(M\ne0\) proper-residual sector. This does not address the separate \(M=0\), \(b_A=0\) branch.

## A constant tangent branch is an actual fixed curve

Assume now \(e=j\). Then \(U'\) is a degree-zero subline of the trivial bundle on \(R\simeq\mathbf P^1\), hence is a constant line \(\ell\subset W\).

The original family is proper and nodal at \(x\) for every \(y\in R\). Its two branches form an étale double cover of \(R\); the specified line \(U'\) selects one branch globally. Choose one fixed source coordinate whose derivative is nonzero on \(\ell\). On that branch it is a formal parameter, uniformly over \(R\). The remaining source coordinates are formal power series in it, with coefficients regular on the complete curve \(R\). Each coefficient is constant because \(H^0(R,\mathcal O_R)=\mathbf C\). Thus the entire formal branch is independent of \(y\), not merely its tangent line.

Choose its irreducible algebraic curve component \(\Gamma\) in one original fiber. Every other \(C_y\) has the same formal branch. Two distinct algebraic curves on the smooth source cannot share a one-dimensional formal branch without sharing an irreducible component, so

\[
\Gamma\subset C_y\qquad\text{for every }y\in R.
\tag{I11}
\]

The branch parameter gives an immersed source arc at \(x\). The divided tangent map is nonzero on its tangent line, because it is the complementary line \(U'\) in (I6).

If \(\Gamma\) itself has both branches at the node, then both source tangent lines are constant. The plane \(P\) is then constant and (I7) gives \(R^2=\delta-2\ge-2\). The remaining case is that \(\Gamma\) is smooth at \(x\), with a distinct component of \(C_y\) supplying the other branch.

There is also a first-order contact bound. Let \(v\) span the constant complementary branch. Choose local parameter equations \(S=(h)\), \(R=(h,t)\), and write the special incidence equations as \(ha,hb\). Since \(v\) is tangent to the node branch everywhere on \(R\), both source derivatives lie in \((h,t)\). Write

\[
\partial_vf=h\alpha_1+t\alpha_2,
\qquad\partial_vg=h\beta_1+t\beta_2.
\]

After dividing the tangent determinant by the coefficient-one equation of \(R\), its restriction is

\[
\beta(v)=(a\beta_2-b\alpha_2)|_R
\in(a,b)\mathcal O_R=\mathcal O_R(-D_R).
\tag{I11a}
\]

It is a nonzero section of \(\mathcal O_R(A-R)\), whose degree is two by \(\lambda R=0\) and rational adjunction. Hence \(\delta\le2\). Combined with \(j=e\le\delta\), the constant-complementary-branch case has only the contact pairs \((j,\delta)=(1,1),(1,2),(2,2)\). This bounds the contact but does not bound the negative degree of \(\mathcal O_R(R)\) in the remaining ordinary alternative.

## A branch in the nonflat locus annihilates the tangent system

The following lemma keeps the full multiplicity-one support hypothesis.

**Lemma.** Let an immersed source arc through \(x\) have generic point in \(\Sigma\setminus F\). If the full divisorial fiber at \(x\) is the smooth integral divisor \(S\) with multiplicity one, then the arc tangent belongs to \(\ker V\).

**Proof.** Work over the discrete valuation ring of the normalized source arc. The generic full divisorial fiber is a nonzero effective Cartier divisor on the generic \(Y\). Take its closure \(\mathcal S\) in \(Y\times\operatorname{Spec}A\), retaining all generic multiplicities. The product is regular, so this horizontal Weil divisor is Cartier. It has no vertical component and is flat over \(A\). Properness of \(Y\) makes its special divisor nonempty.

The actual restricted incidence contains \(\mathcal S\), since it contains its generic fiber and is closed. Hence \(\mathcal S_0\subset\mathcal Z_x\). Its divisor cycle is supported on the only divisorial component \(S\), so \(\mathcal S_0=mS\) with \(m\ge1\). At the generic point of \(S\), the actual fiber ideal has order exactly one. Inclusion of \(\mathcal S_0\) therefore gives \(m\le1\). Thus

\[
\mathcal S_0=S
\quad\text{as Cartier schemes}.
\tag{I12}
\]

Locally write its equation as \(h(u,y)\), with \(h(0,y)=h(y)\). Both restricted incidence equations are divisible by it:

\[
f(u,y)=h(u,y)a(u,y),\qquad
g(u,y)=h(u,y)b(u,y).
\]

Differentiating at \(u=0\) cancels the two terms involving \(\partial_uh\), and gives

\[
a\,\partial_ug-b\,\partial_uf=0\pmod h.
\tag{I13}
\]

This is exactly the tangent section of the arc direction. \(\square\)

Apply the lemma to the constant branch in (I11). Its divided tangent map is nonzero, so it cannot lie in \(\Sigma\). This is a conditional support-specialization argument, not a claim that a marked component persists under every higher-order source arc. Properness and the integral multiplicity-one special surface are both essential in (I12).

## The surviving ordinary rational-component alternative

Since \(\Gamma\not\subset\Sigma\), its generic nearby points \(z\ne x\) are ordinary. Their transposed curves \(D_z\) contain \(R\), by (I11). They need not be integral: the retained theorem gives integrality for general ordinary source points, not every point of a curve in the ordinary discriminant locus.

In the present case the generic multiplicity of \(R\) in \(D_z\) is one. Indeed the tangent of \(\Gamma\) gives a nonzero section \(k_v\) on the integral \(S\), since its divided value on \(R\) is nonzero. The actual first-order flat-limit theorem gives cycle \([C]+[A_v]\). The component \(R\) occurs once in \(A_v\), and is not a component of \(C\). A constant generic component of multiplicity \(m\) specializes with at least that multiplicity; hence \(m\le1\).

After shrinking \(\Gamma\) about \(x\), every original \(C_y\), \(y\in R\), is smooth at its points \(z\ne x\) on \(\Gamma\). Here properness is used again. The relative node locus over \(R\) is finite and unramified; the node section at \(x\) is open and closed in it. The other nodes form a proper closed set whose projection to \(\Gamma\) avoids \(x\), so they can be removed by one common source neighborhood.

For such \(z\), the source gradients identify the incidence conormal restricted to \(\{z\}\times R\) with the fixed two-dimensional annihilator of \(T_z\Gamma\):

\[
E_z|_R\simeq\mathcal O_R^{\oplus2}.
\tag{I14}
\]

Since \(D_z\) is an ordinary locally complete-intersection curve and \(R\) has generic multiplicity one in it, its conormal map is generically invertible:

\[
\mathcal O_R^{\oplus2}\simeq N_{D_z/Y}^{\vee}|_R
\longrightarrow N_{R/Y}^{\vee}.
\tag{I15}
\]

The determinant has degree two, because \(\det N_{R/Y}\simeq\omega_R=\mathcal O(-2)\). Dualizing gives an injection

\[
N_{R/Y}\hookrightarrow\mathcal O_R^{\oplus2}
\tag{I16}
\]

with a length-two cokernel. Splitting on \(\mathbf P^1\), both summand degrees are nonpositive and their sum is \(-2\); this proves (I4). Equivalently, the dualizing restriction of \(D_z\) to \(R\) is trivial, and its conductor separating the rational component has length two. Thus the ordinary alternative is a rational two-contact component, not an arbitrary reducible curve configuration.

The remaining issue is actual and specific: a unique-extension point can be approached along an ordinary reducible-curve stratum carrying a fixed rational component of one of the two normal types in (I4). The preceding proof does not show that such a stratum is impossible, nor identify its higher discriminant order with the deformation length of the embedded rational curve. Making that identification would be a new marked-integrability input; it is not a consequence of the unmarked point algebra.

## The narrowed boundary

The full point-object extension condition now excludes the two-dimensional fixed-endpoint extension space from the escaping configuration. A constant complementary branch either already bounds the square, contradicts nonflat-arc tangency, or produces the constrained ordinary reducible alternative (I4). If \(e>j\), the complementary branch has strictly negative tangent-line degree and need not define a fixed source curve; that alternative also remains.

Consequently this note supplies a genuine new boundedness criterion inside the actual sector, while retaining the unique-extension, residual-contact, zero-Hessian mechanism that still needs a further global or mixed categorical constraint. No unrestricted deformation-finiteness conclusion is asserted.
