# The parameter Hessian on a fixed tangent curve

Date: 2026-10-28. Status: new deduction at the actual nodal ideal-kernel scope, awaiting independent review. This note proves the local-to-global statement needed in [source-fixed-tangent-curve.md](source-fixed-tangent-curve.md). It does not identify the source node Hessian with the parameter Hessian.

## Result

Retain the smooth integral residual-free surface \(S\), the source point \(x\), and the actual tangent system from [source-low-tangent-image.md](source-low-tangent-image.md). Write

\[
A=M+F,\qquad \mathcal A=\mathcal O_S(A),\qquad V_0=T_xX.
\tag{H1}
\]

Let \(R\) be a smooth integral component of the full fixed divisor \(F\), with multiplicity one. Assume that the moving tangent subsystem on \(\mathcal O_S(M)\) is basepoint-free. Then there is an intrinsic parameter discriminant Hessian

\[
q_Y:\operatorname{Sym}^2N_{R/Y}\longrightarrow\mathcal A|_R.
\tag{H2}
\]

The following implication is proved below:

\[
\boxed{\qquad q_Y=0\quad\Longrightarrow\quad M\cdot R=0.\qquad}
\tag{H3}
\]

The proof of (H3) uses projectivity and smoothness of \(R\), but not its rationality. If \(R\simeq\mathbf P^1\), then a nonzero \(q_Y\) bounds \(R^2\) below using only the bounded embedded curve family. More explicitly, if \(H\) is induced by an embedding \(Y\subset\mathbf P^N\) and \(e=HR\), then

\[
q_Y\ne0\quad\Longrightarrow\quad
R^2\ge-2(N+1)e-2.
\tag{H4}
\]

If \(q_Y\) has generic rank two, the sharper bound is

\[
R^2\ge-4.
\tag{H5}
\]

If the moving system has square zero, its morphism factors through a curve. In this case (H3) says that a component with zero Hessian is vertical. The bounded-degree full fiber then bounds its negative self-intersection, as explained at the end of the note. Thus one need not force the parameter Hessian to have rank two, or even to be nonzero on every component.

## The two different Hessian

Along \(R\), the source gradient has rank one. The residual-free conormal sequence therefore gives a surjection

\[
\alpha:V_0\otimes\mathcal O_R\longrightarrow B,
\qquad B=\mathcal O_R(S),
\qquad P=\ker\alpha.
\tag{H6}
\]

Here \(P\) is the rank-two tangent plane of the original node at the fixed source point. The source node Hessian is a nondegenerate symmetric form

\[
q_X:\operatorname{Sym}^2P\longrightarrow\mathcal A|_R.
\tag{H7}
\]

Its target is the dual of the kernel of the source conormal gradient, namely \(\mathcal O_R(A)\). Its determinant is the earlier two-torsion identity for \(\lambda|_R\). Form (H7) is always nondegenerate because the original curves are nodal. This does not imply that (H2) is nondegenerate.

To construct (H2), work locally along \(R\). Choose incidence generators \(f,g\) with

\[
f(0,y)=h(y),\qquad g(0,y)=0,
\qquad S=(h).
\tag{H8}
\]

Such generators exist because the full fiber is exactly the smooth divisor \(S\), with empty residual curve. The source derivative of \(f\) is nonzero along \(R\), whereas the entire source derivative of \(g\) vanishes there. Eliminate one source coordinate using \(f=0\). The remaining equation has a nondegenerate critical point in the remaining two source coordinates, so its critical point extends uniquely over a parameter neighborhood. Let \(\Delta(y)\) be its critical value. The original curve has a node in that neighborhood exactly when \(\Delta=0\).

Because \(g(0,y)=0\) identically and \(d_xg=0\) on \(R\), both \(\Delta|_R\) and \(d\Delta|_R\) vanish. Thus \(\Delta\in I_R^2\). Changing the local nodal equation multiplies its smoothing parameter by a unit, whose restriction to \(R\) is precisely the transition function of the node smoothing line \(\mathcal A|_R\). The quadratic class of \(\Delta\) consequently glues as

\[
\Delta\bmod I_R^3\in
H^0\bigl(R,\operatorname{Sym}^2N_{R/Y}^{\vee}\otimes\mathcal A|_R\bigr).
\tag{H9}
\]

This is (H2). Equivalently, it is the second derivative of the classifying map to the one-dimensional node deformation space, whose first derivative is zero on \(R\). The standard local deformation equation of a nodal family is recorded in [Stacks, Section 53.20](https://stacks.math.columbia.edu/tag/0C58); the vanishing of its first derivative here is the additional consequence of (H8).

## The zero-Hessian implication

The source gradients define three sections of \(\mathcal A\), all vanishing on \(F\). Since \(R\) occurs with multiplicity one, their first derivatives normal to \(R\) in \(S\) are sections of

\[
\mathcal A(-R)|_R.
\tag{H10}
\]

Let \(D_0\) be their full common zero divisor on the smooth curve \(R\). Dividing by it gives a surjective morphism

\[
\ell:V_0\otimes\mathcal O_R\longrightarrow L,
\qquad L=\mathcal A(-R)|_R\otimes\mathcal O_R(-D_0).
\tag{H11}
\]

The triple in (H10) is not identically zero: otherwise every tangent section would vanish to order at least two along \(R\), contrary to its multiplicity one in \(F\).

Here is the precise local relation between (H11) and (H2). At a point of \(R\), choose parameter-normal coordinates \((h,t)\), with \(S=(h)\) and \(R=(h,t)\). Choose one source coordinate eliminated by \(f\), and let \(z=(z_1,z_2)\) be the remaining source coordinates. The total quadratic part of the eliminated equation has the form

\[
\frac12z^{\mathsf T}Hz+h\,a^{\mathsf T}z+t\,b^{\mathsf T}z+c h^2+dht,
\tag{H12}
\]

where \(H\) is invertible. There is no pure \(t^2\) term: before elimination the equation \(g\) vanishes identically at source zero, and the eliminated source coordinate has first parameter derivative only in the \(h\)-direction. The covector \(b\) is the restriction to \(P\) of the normal derivative of the source gradient of \(g\). Up to a nonzero local scalar, \(d\) is its value on the eliminated source direction, with a fixed minus sign.

Taking the critical value in \(z\) gives the parameter quadratic form

\[
c h^2+dht-
\frac12(ha+tb)^{\mathsf T}H^{-1}(ha+tb).
\tag{H13}
\]

Consequently \(q_Y=0\) implies

\[
b^{\mathsf T}H^{-1}b=0,
\qquad d=a^{\mathsf T}H^{-1}b.
\tag{H14}
\]

These identities retain their force at the zeros of the undivided gradient. Locally on \(R\), divide that gradient by a local equation \(s\) for \(D_0\). Then both \(b\) and \(d\) have the factor \(s\); cancel \(s^2\) in the first identity and \(s\) in the second. The resulting identities hold everywhere because \(R\) is integral. If the normalized \(\ell|_P\) vanished at a point, the second identity would also make its value on the eliminated source direction vanish. That would make \(\ell\) zero, contradicting its surjectivity in (H11). Therefore

\[
\ell|_P:P\longrightarrow L
\quad\text{is surjective everywhere.}
\tag{H15}
\]

The first identity in (H14) says that the line \(K=\ker(\ell|_P)\) is isotropic for the nondegenerate binary form \(q_X\). A nondegenerate binary form in characteristic zero with one isotropic line has a unique other isotropic line. The latter glues globally, yielding

\[
P=K\oplus W,
\qquad \ell|_W:W\xrightarrow{\sim}L.
\tag{H16}
\]

Since \(W\) is a subline bundle of the trivial bundle \(V_0\otimes\mathcal O_R\), its degree is nonpositive. Since \(L\) is globally generated, its degree is nonnegative. Thus

\[
\deg L=0.
\tag{H17}
\]

Now write \(F=R+F'\), where \(F'\) has no \(R\)-component. Every tangent section is the product of the canonical section of \(F\) and a moving section of \(M\). The moving sections generate \(\mathcal O_S(M)\) by hypothesis. On restricting their first normal derivatives to \(R\), their common zero divisor is therefore exactly

\[
D_0=F'|_R.
\tag{H18}
\]

All intersection multiplicities are included. Equations (H11) and (H18) identify \(L\simeq\mathcal O_R(M)\), and (H17) proves (H3).

This proof also shows that the other source node branch has constant tangent direction: \(W\simeq L\) is a globally generated degree-zero line, hence trivial, and its inclusion in a trivial bundle is constant. Over a projective curve the formal coordinate argument then makes this whole source branch constant. This additional conclusion is not needed for the degree bound and does not by itself assert that \(R\) occurs in every higher-order source-arc limit.

## The nonzero-Hessian estimate

Assume \(R\simeq\mathbf P^1\). The retained identity \(\lambda R=0\), together with surface adjunction, gives

\[
\deg\mathcal A|_R=-K_SR=R^2+2.
\tag{H19}
\]

Write the rank-two ambient normal bundle as

\[
N_{R/Y}\simeq\mathcal O_{\mathbf P^1}(a)\oplus
\mathcal O_{\mathbf P^1}(b),
\qquad a\ge b,\qquad a+b=-2.
\tag{H20}
\]

Its splitting degrees are uniformly bounded because the embedded curves \(R\) are bounded. A nonzero morphism (H2) implies

\[
R^2+2\ge2b.
\tag{H21}
\]

One can make this elementary bound depend only on an ambient projective embedding. The normal bundle \(N_{R/\mathbf P^N}\) is globally generated, of degree \((N+1)e-2\). Therefore its largest splitting degree is at most that degree. The injection \(N_{R/Y}\hookrightarrow N_{R/\mathbf P^N}\) implies \(a\le(N+1)e-2\), hence \(b=-2-a\ge-(N+1)e\). Substitution in (H21) proves (H4).

If \(q_Y\) has rank two at the generic point, its determinant is a nonzero section of

\[
(\det N_{R/Y})^{-2}\otimes\mathcal A|_R^{\otimes2}.
\tag{H22}
\]

Since \(\det N_{R/Y}\simeq\omega_R\simeq\mathcal O(-2)\), this line has degree \(8+2R^2\). Its nonnegative degree proves (H5). Rank one is entirely sufficient for (H4).

## The vertical estimate

Suppose the moving tangent subsystem has no fixed curve component and \(M^2=0\). Two general members cannot meet, since their total intersection number is zero. In particular the subsystem has no base point. Its morphism has one-dimensional image; after Stein factorization write

\[
f:S\longrightarrow B,\qquad M=f^*L_B,
\qquad m=\deg L_B\ge1.
\tag{H23}
\]

If \(MR=0\), then \(R\) is contained in a full fiber \(G=\sum_j a_jC_j\). Every full fiber has

\[
HG=HM/m\le HM\le d.
\tag{H24}
\]

Write \(a_R\) for the multiplicity of \(R\) in that fiber. Since \(GR=0\),

\[
-a_RR^2=\sum_{C_j\ne R}a_j(C_jR)
\le(HR)\bigl(HG-a_RHR\bigr)\le d^2.
\tag{H25}
\]

The inequality is the projective intersection-degree bound for distinct curves on the smooth surface, including multiplicities. Thus \(R^2\ge-d^2\). Combined with (H3) and (H4), this bounds every smooth rational multiplicity-one fixed component in the square-zero moving sector.

If instead \(M^2>0\), surface Hodge index already gives \(H^2S\le(HM)^2/M^2\le d^2\), independently of the sign of \(A^2\).

## A local limitation retained

Neither rank two nor nonvanishing of the parameter Hessian follows from nodality alone. In affine coordinates, take

\[
f=u-h,\qquad g=vw+tv+h^{n-1}u,\qquad n\ge2.
\tag{H26}
\]

At source zero the transposed fiber is \(S=(h)\), and its tangent fixed curve is \(R=(h,t)\), with multiplicity one. The original curve has a node at source zero over \(R\). After eliminating \(u\) and replacing \(w\) by \(w+t\), its discriminant is \(\Delta=h^n\). Hence \(q_Y\) has rank one when \(n=2\) and is zero when \(n\ge3\).

Moreover the source arc \((u,v,w)=(\tau,\tau^n,0)\) has, for \(\tau\ne0\), transposed equations \((h-\tau,t+1)\). Its flat limit \((h,t+1)\) omits \(R\). Thus a local persistence claim for every higher-order source arc would be false. This is a local nodal model, not a global ideal-kernel counterexample. The global projectivity and moving-system argument in (H11)–(H18) is the additional mechanism that makes the zero-Hessian case useful.

## Scope

The theorem applies to smooth components occurring with multiplicity one in the fixed tangent divisor, on a smooth integral residual-free source surface. The reduction of all possible escaping fixed components to this case is separate and belongs in [source-fixed-tangent-curve.md](source-fixed-tangent-curve.md). Singular, nonintegral, nonreduced, or residual-bearing source surfaces are not covered. No unrestricted deformation-finiteness conclusion is asserted here.
