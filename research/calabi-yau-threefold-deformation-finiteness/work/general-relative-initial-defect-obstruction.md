# A realized relative obstruction to the initial logarithmic sign

Date: 2026-10-27. Status: a smooth toric threefold, projective over an affine base, with trivial canonical bundle, an exact relative negative part, an explicit two-flop directed history, and a simultaneous crepant endpoint. Every reduced-subboundary logarithmic discriminant has strictly negative pairing with that negative part. These deductions await independent mathematical review. The example is noncompact and is not a counterexample to the projective Calabi–Yau problem or to an argument that combines the initial defect with the positive flop costs.

## Result

There is a projective birational morphism \(X\to Z\), with \(Z\) affine and \(X\) smooth, such that \(K_X\simeq\mathcal O_X\) and a Cartier divisor \(L\) has the exact relative decomposition

\[
\boxed{L=P+N,\qquad N=N_\sigma(L;X/Z)=S+2T.}
\tag{RI1}
\]

The divisors \(S\simeq\mathbb F_3\) and \(T\simeq\mathbb P^2\) are proper, intersect transversely in the negative section of \(S\) and a line of \(T\), and satisfy \(L|_{S\cup T}\simeq\mathcal O\). The divisor \(P\) is movable over \(Z\). Two ordinary \(P\)-directed flops make it the pullback of a relatively ample class from a common crepant contraction of the transforms of \(S,T\).

Put \(E=S+T\), and for a reduced subcollection \(A\subseteq E\) use

\[
\Theta_A=c_2(X)+\frac23A^2-[Z_A].
\tag{RI2}
\]

All pairings below are degrees on the proper divisors or their proper intersection cycles. They are well-defined although \(X\) is not proper. The four values are

\[
\boxed{
N\Theta_\varnothing=-16,\qquad
N\Theta_S=-\frac{28}{3},\qquad
N\Theta_T=-6,\qquad
N\Theta_E=-1.
}
\tag{RI3}
\]

Moreover, \((NE_iE_j)_{E_i,E_j\in\{S,T\}}\) is positive definite. Hence all partitioned mixtures from [the logarithmic-bundle construction](general-partitioned-log-bundle.md), and all further nonnegative combinations of negative divisor squares from [the quadratic correction cone](general-subboundary-schur-invariant.md#the-quadratic-correction-cone), still have strictly negative initial pairing. The obstruction uses an actual negative part and a complete relative history, rather than unconstrained numerical weights.

## The quotient and its resolution

Let \(\mathbb G_m\) act on \(\mathbb A^4\) with coordinates \((x,y,z,w)\) and weights

\[
(1,5,-2,-4).
\tag{RI4}
\]

Let \(Z=\operatorname{Spec}\mathbb C[x,y,z,w]^{\mathbb G_m}\), and take the positive GIT quotient

\[
Y_+=\{(x,y)\ne(0,0)\}/\mathbb G_m.
\tag{RI5}
\]

The coarse quotient \(Y_+\) is projective and birational over \(Z\). Its \(x\ne0\) chart is smooth. Its \(y\ne0\) chart is \(\mathbb A^3/\mu_5\), with weights \((1,3,1)\) in \((x,z,w)\). It has a unique singular point. In the ordered coordinates \((x,w,z)\), use the lattice

\[
\Lambda=\mathbb Z^3+\mathbb Z\frac{(1,1,3)}5,
\]

and the rays

\[
a=(1,0,0),\quad b=(0,1,0),\quad c=(0,0,1),
\quad d=\frac{(-1,4,2)}5,
\]
\[
s=\frac{(1,1,3)}5,\qquad t=\frac{(2,2,1)}5.
\tag{RI6}
\]

The quotient fan has maximal cones \(\langle a,b,c\rangle\) and \(\langle b,c,d\rangle\). The relation \(a+5d=4b+2c\) recovers (RI4). All six rays lie on the integral height-one hyperplane, so both the quotient and all the subdivisions below are Gorenstein, with trivial canonical class.

Subdivide \(\langle a,b,c\rangle\) first at \(s\), then at \(t\). The resulting resolution \(\pi:X\to Y_+\) has maximal cones

\[
acs,\quad bcs,\quad ast,\quad bst,\quad abt,\quad bcd,
\tag{RI7}
\]

where a string denotes the cone spanned by its rays. Each cone has ordinary determinant of absolute value \(1/5\), equal to the covolume of \(\Lambda\). Thus \(X\) is smooth. Star subdivisions are projective, and all inserted rays have height one, so \(\pi\) is a projective crepant resolution. Let \(S,T\) be its exceptional divisors for \(s,t\), respectively. Both map to the one singular point of \(Y_+\), so they are proper.

The star of \(t\) has three rays, giving \(T\simeq\mathbb P^2\). The star of \(s\) has four rays. The relations

\[
c+t=2s,\qquad a+b=3t-s
\tag{RI8}
\]

show that \(S\simeq\mathbb F_3\), with \(S\cap T\) its section of square \(-3\). On \(T\), this intersection is a line. The smooth toric boundary is SNC, so \(S\) and \(T\) meet transversely.

## The exact relative fixed part

The character \(-20\) descends to a Cartier line bundle \(D=\mathcal O_{Y_+}(-20)\): its character is trivial on every stabilizer, whose only nontrivial order on this chamber is five. Set \(L=\pi^*D\). Since \(S,T\) map to a point, \(L\) restricts trivially to each.

For \(m\ge1\), every section of \(mD\) is a polynomial semi-invariant of weight \(-20m\). Indeed, the complement of the stable open set in \(\mathbb A^4\) has codimension two, so every regular function on that open set extends to a polynomial. Thus the section module is spanned by

\[
x^u y^v z^p w^q,
\qquad u,v,p,q\ge0,
\qquad u+5v-2p-4q=-20m.
\tag{RI9}
\]

On the \(y\ne0\) chart, use the local frame \(y^{-4m}\) of \(mD\). The exceptional vanishing orders of a monomial section are

\[
\begin{aligned}
\operatorname{ord}_S&=\frac{u+3p+q}{5}
=m+\frac{u+v+2p}{4}\ge m,\\
\operatorname{ord}_T&=\frac{2u+p+2q}{5}
=2m+\frac{u+v}{2}\ge2m.
\end{aligned}
\tag{RI10}
\]

The section \(w^{5m}\) attains both minima simultaneously. Cancellation in a linear combination can only increase a divisorial valuation, so (RI10) bounds every section. Meanwhile \(z^{10m}\) and \(w^{5m}\) have no common divisor downstairs: their common zero set is the zero-section curve \(z=w=0\). Since \(\pi\) has exactly the two exceptional divisors \(S,T\), no other prime divisor is fixed upstairs. Therefore, for every positive integer \(m\),

\[
\boxed{\operatorname{Fix}_{\rm div}|mL|=mS+2mT.}
\tag{RI11}
\]

The base \(Z\) is affine, so these global section modules also compute the relative base ideals. The morphism \(X\to Z\) is birational; in particular \(L\) is big over \(Z\). For a relatively big divisor the relative \(\sigma\)-multiplicity is the asymptotic normalized fixed multiplicity. One precise formulation is [Hashizume, *Minimal model program for normal pairs along the log canonical locus*, Definition 2.8, Definition 2.9 and Remark 2.10, pp. 9–10](https://resolve.cambridge.org/core/services/aop-cambridge-core/content/view/AFC5DDA522721613C05418E1B52275A2/S2050509425100923a.pdf/minimal-model-program-for-normal-pairs-along-log-canonical-locus.pdf#page=9). Definition 2.8 measures fixed multiplicity by the largest subtraction of a prime divisor that leaves the relative section module unchanged, then takes the normalized limit; Remark 2.10 identifies this construction with Nakayama's definition when the source is smooth. Applying it to (RI11) proves (RI1). After subtracting \(mN\), every resulting system has no fixed prime divisor, so \(P=L-N\) is movable over \(Z\).

Writing \(D_b\) for the prime toric divisor of ray \(b\), the section \(w^5\) also gives

\[
L\sim5D_b+S+2T,\qquad P\sim5D_b.
\tag{RI12}
\]

Thus the negative part is determined by the complete section module. It is not a chosen effective combination subject only to numerical inequalities.

## The complete directed history

There are two successive ordinary toric flops. First replace the wall \(bc\) by \(sd\), using the parallelogram relation

\[
b+c=s+d.
\tag{RI13}
\]

This replaces the cones \(bcs,bcd\) by \(bsd,csd\). Then replace the wall \(bs\) by \(td\), using

\[
b+s=t+d.
\tag{RI14}
\]

This replaces \(bst,bsd\) by \(btd,std\). Both fans before and after each replacement are smooth, and both relations have all four coefficients one. Hence each operation is an ordinary \((-1,-1)\) flop. In each old wall relation the coefficient of \(b\) is \(-1\) in the curve-intersection convention, so (RI12) gives

\[
P_jC_j=-5\qquad(j=0,1).
\tag{RI15}
\]

The transformations are therefore directed by the actual movable part.

The final maximal cones are

\[
acs,\quad csd,\quad ast,\quad std,\quad abt,\quad btd.
\tag{RI16}
\]

They refine the two cones \(\langle a,b,d\rangle\), \(\langle a,c,d\rangle\) of the opposite GIT quotient

\[
Y_-=\{(z,w)\ne(0,0)\}/\mathbb G_m.
\tag{RI17}
\]

Let \(g:X_2\to Y_-\) be this refinement. It is crepant, and its full reduced exceptional divisor is \(S_2+T_2\). The ray \(t=(a+d)/2\) is over the singular curve, and \(s=(c+t)/2\) is over a distinguished point on it. The negative character \(-20\) gives a Cartier divisor \(D_-=\mathcal O_{Y_-}(-20)\), ample over \(Z\). On the \(w\ne0\) chart its section \(w^5\) is a frame; the pullback section has divisor \(5D_{b,2}\), with no exceptional component. Hence

\[
\boxed{P_2=g^*D_-.}
\tag{RI18}
\]

This is the required simultaneous relative endpoint. Projectivity of the two intermediate contractions can also be checked directly. On the initial fan, the toric divisor \(-3S-2T+3D_d\) has degree zero exactly on the wall \(bc\), and degrees \(4,15,4,3,3,3\) on the other internal walls \(as,cs,bs,st,at,bt\). On the intermediate fan, \(-3S_1-2T_1-D_{d,1}\) has degree zero exactly on \(bs\), and degrees \(4,11,4,3,3,3\) on \(as,cs,sd,st,at,bt\). The toric wall criterion makes these divisors relatively nef and semiample, giving precisely the two small projective contractions. The two diagonals of each contracted parallelogram give its projective small resolutions. All models therefore remain projective over the affine quotient.

Initially the restrictions of the movable part are already nef on the entire negative support:

\[
P|_S=5f,\qquad P|_T=5H,
\tag{RI19}
\]

where \(f\) is a ruling fiber on \(\mathbb F_3\), and \(H\) a line on \(\mathbb P^2\). Thus the example does not begin with a negative curve contained in the support that could be removed by a preliminary contained flop. The first directed center is the wall \(bc\), outside the support and meeting it at one point.

## The intersection and Chern calculation

Put \(\Gamma=S\cap T\). Since \(K_X=0\), adjunction gives \(S|_S=K_S\) and \(T|_T=K_T\). From \(S\simeq\mathbb F_3\), \(T\simeq\mathbb P^2\), and the description of \(\Gamma\),

\[
S^3=8,\qquad T^3=9,\qquad S^2T=1,\qquad ST^2=-3.
\tag{RI20}
\]

For any smooth proper divisor \(V\subset X\), the tangent sequence gives \(c_2(X)V=e(V)-K_V^2\). Therefore

\[
c_2(X)S=-4,\qquad c_2(X)T=-6,
\qquad c_2(X)N=-16.
\tag{RI21}
\]

For the actual \(N=S+2T\), the exceptional intersection matrix is

\[
\boxed{
Q_N=
\begin{pmatrix}
NS^2&NST\\
NST&NT^2
\end{pmatrix}
=\begin{pmatrix}10&-5\\-5&15\end{pmatrix}.
}
\tag{RI22}
\]

Its determinant is \(125>0\), and \(N^3=50>0\). Thus it satisfies, strictly, the general positive-semidefinite constraint imposed by an actual history.

The singleton boundaries \(S,T\) are smooth, so their residue cycles vanish. The full boundary is SNC, with \(Z_E=ST=\Gamma\). Consequently

\[
NE^2=10+2(-5)+15=15,
\qquad NZ_E=-5.
\tag{RI23}
\]

Equations (RI21)–(RI23) give all four values in (RI3). In particular

\[
\boxed{\max_{A\subseteq E}N\Theta_A=-1<0.}
\tag{RI24}
\]

More generally, replacing \(2/3\) in (RI2) by any \(\alpha\le2/3\) cannot increase a score: \(NA^2\ge0\) by (RI22). For a partitioned logarithmic bundle, its normalized discriminant is a convex combination of subset scores minus a nonnegative combination of squares of differences of subsets. The latter squares also pair nonnegatively with \(N\) by (RI22). Thus every such initial score is at most \(-1\). Subtracting any additional \(\sum_k\lambda_kD_k^2\), with \(D_k\) supported on \(E\) and \(\lambda_k\ge0\), can only lower it further.

## The compensating flop cost

The example obstructs a separate nonnegative initial-sign claim. It does not obstruct a ledger that retains the positive local costs. Each of the two ordinary flops has \(\delta=-P_jC_j=5\), so its local second-Chern transport is \(2\delta=10\). The combined local second-Chern transport plus the compact initial contribution is

\[
20+c_2(X)N=20-16=4>0.
\tag{RI25}
\]

This is a compactly supported difference calculation; no degree for \(c_2(X)L\) on the nonproper threefold is being assigned.

For the full-boundary discriminant, the first center has \(SC=1\), \(TC=0\); the second has \(SC=-1\), \(TC=1\). Across an ordinary flop, the old-minus-new triple intersection is \((D_1C)(D_2C)(D_3C)\). Since the residue cycle is \(ST\) on each smooth toric model, the two local \(\Theta_E\)-costs are respectively

\[
10+\frac23(-5)-0=\frac{20}{3},
\qquad
10+\frac23(0)-5=5.
\tag{RI26}
\]

Their sum \(35/3\) is positive despite the initial score \(-1\). A useful general improvement could therefore couple the initial defect to the unavoidable first support-crossing costs. Positivity of the initial term alone is not forced by the relative geometric data in this example.

## Scope

The construction has an actual relative \(N_\sigma\), an exact movable remainder, support-nullness of \(L\), smooth crepant models, two directed ordinary flops, and a common exceptional endpoint. It proves that those relative conditions, the positive-semidefinite intersection constraint, and the entire subset-logarithmic correction family do not by themselves force a nonnegative initial score.

No projective compact Calabi–Yau realization of this configuration is supplied. Compactness, absolute pseudoeffectivity, and the global endpoint Chern inequality can impose additional restrictions not detected by this affine toric model. In particular, the example does not decide the original finiteness problem or disprove a compact theorem. Its precise role is to identify where a successful general argument must use global information or combine the negative initial term with positive transport.
