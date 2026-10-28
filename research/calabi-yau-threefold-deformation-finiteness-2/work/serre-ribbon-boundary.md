# The resultant boundary of the ribbon family

Date: 2026-10-28. Status: explicit local and global argument at the stated scope, awaiting independent review. No uniform genus bound is obtained.

## Result

Use the [universal Serre construction](serre-curve-existence.md) on a smooth projective Calabi–Yau threefold \(X\) of Picard number one. Fix the smooth complete intersection \(Z=(s_0=s_1=0)\), where \(s_i\in H^0(X,mH)\), and retain the line-bundle terms of its monad. Let the pair \(q_1,q_2\in H^0(X,(3m-1)H)\) vary over a discrete valuation ring with parameter \(t\). Suppose that the pair is basepoint-free on \(Z\) over the generic point, and that its special restriction is not identically zero. Let \(B\subset Z\) be its special common zero divisor and put \(\ell=\operatorname{length}B>0\).

Then the middle cohomology of the total monad is flat over the discrete valuation ring. Its special fiber \(F\) is stable and torsion-free. If \(R\) denotes the middle cohomology of the specialized monad, there is an exact sequence

\[
0\longrightarrow F\longrightarrow R\longrightarrow T\longrightarrow0,
\qquad \operatorname{length}T=\ell,
\tag{1}
\]

and

\[
F^{**}=R,\qquad
c_2(F)=c_2(R)=2m^2H^2,\qquad
c_3(F)=0,\qquad c_3(R)=2\ell.
\tag{2}
\]

The sheaf \(R\) is stable and reflexive, is locally free outside \(B\), and is singular at every point of \(B\). Both \(F\) and \(R\) have precisely one section up to scalar. Consequently this is an actual boundary in the stable sheaf moduli problem, but its defect is supported only at points. It cannot supply the curve quotient and locally free hull required by the [genus descent criterion](serre-genus-descent.md#a-genuine-boundary-descent-criterion).

The hypotheses retain a fixed smooth support \(Z\), finite special common zero divisor, and the given monad family. Degenerations of the support or a special pair vanishing identically on \(Z\) are not covered.

## Flat cohomology and specialization

Write the total monad on \(X\times\operatorname{Spec}A\), where \(A\) is the discrete valuation ring, as

\[
\mathcal A\xrightarrow{\alpha}\mathcal B\xrightarrow{\beta}\mathcal D,
\qquad
\alpha=(-s_1,s_0,-q_2,q_1)^T,
\qquad
\beta=(q_1,q_2,s_0,s_1).
\tag{3}
\]

Here \(\mathcal A,\mathcal B,\mathcal D\) are the pullbacks of the line-bundle terms in the original construction. Set

\[
\mathcal I=\operatorname{im}\beta,\qquad
\mathcal Q=\operatorname{coker}\beta,\qquad
\mathcal K=\ker\beta,\qquad
\mathcal E=\mathcal K/\alpha(\mathcal A).
\]

The quotient \(\mathcal B/\alpha(\mathcal A)\) is \(A\)-flat. Indeed, if \(t b=\alpha(a)\), reduction modulo \(t\) gives \(\alpha_0(a_0)=0\). The special map \(\alpha_0\) is injective as a sheaf map, since \(s_0,s_1\) are not both identically zero. Therefore \(a=t a'\), and \(b=\alpha(a')\). This proves absence of \(t\)-torsion. Since \(\mathcal E\) is a subsheaf of this quotient, it is also \(A\)-flat.

The sheaf \(\mathcal I\), being a subsheaf of the line bundle \(\mathcal D\), is \(A\)-flat. Tensoring the two sequences defining \(\mathcal I\) and \(\mathcal K\) with \(A/(t)\) gives

\[
0\longrightarrow\mathcal K/t\mathcal K
\longrightarrow\ker\beta_0
\longrightarrow\operatorname{Tor}_1^A(\mathcal Q,A/(t))
\longrightarrow0.
\tag{4}
\]

The image of \(\alpha_0\) is contained in the first term. Dividing by that image gives (1), with

\[
F=\mathcal E/t\mathcal E,
\qquad
R=\ker\beta_0/\operatorname{im}\alpha_0,
\qquad
T=\operatorname{Tor}_1^A(\mathcal Q,A/(t)).
\tag{5}
\]

The sheaf \(\mathcal Q\) is supported over finitely many points of the special fiber and is killed by a power of \(t\). Multiplication by \(t\) on this finite-length sheaf has kernel and cokernel of equal length. Its cokernel is

\[
\mathcal Q/t\mathcal Q
=\operatorname{coker}\beta_0
\simeq\mathcal O_B(2mH),
\]

of length \(\ell\). Its kernel is \(T\). This proves the length statement without a transversality assumption on the arc. In particular, the specialized monad cohomology \(R\) is not the flat limit \(F\) when \(B\ne\varnothing\).

## Local reflexive hull

At \(p\in B\), let \(S=\mathcal O_{X,p}\) and choose the regular normal generators \(x=s_0,y=s_1\) for \(Z\). The images of \(q_1,q_2\) in the discrete valuation ring \(S/(x,y)\) have a common generator \(g\), of order \(r=\operatorname{length}_pB\). A local determinant-one change of the two \(q\)-coordinates, accompanied by the same change of the normal coordinates, makes the second \(q\)-coordinate belong to \((x,y)\). Such a change is obtained by selecting a \(q_i\) of minimum vanishing order and subtracting a local multiple of it from the other coordinate. Write the new second coordinate as \(a x+b y\).

The monad is symplectic: with

\[
J=
\begin{pmatrix}
0&0&0&-1\\
0&0&1&0\\
0&-1&0&0\\
1&0&0&0
\end{pmatrix},
\qquad \alpha=J\beta^T.
\]

The coordinate change

\[
(q_1,q_2,x,y)
\longmapsto
(q_1+b x,\ q_2-a x-b y,\ x,y)
\]

preserves this symplectic form. It therefore yields an isomorphic complex with local maps

\[
\beta_0=(g,0,x,y),\qquad
\alpha_0=(-y,x,0,g)^T,
\tag{6}
\]

where the new \(g\) still has order \(r\) modulo \((x,y)\). No assertion that \(g\) itself is a regular parameter is needed.

The kernel of \((g,x,y)\) is generated by

\[
u=(-x,g,0),\qquad
v=(-y,0,g),\qquad
w=(0,-y,x),
\]

with relation \(y u-x v+g w=0\). Thus \(\ker\beta_0=S e_2\oplus\operatorname{Syz}(g,x,y)\), and quotienting by \(\alpha_0=x e_2+v\) eliminates \(v\). It follows that

\[
\boxed{
R_p\simeq\operatorname{coker}
\left(S\xrightarrow{(x^2,y,g)^T}S^{\oplus3}\right).
}
\tag{7}
\]

The ideal \((x^2,y,g)\) has height three. The presentation is torsion-free and has depth two at \(p\), and is free away from its zero set. Hence \(R\) satisfies \(S_2\), is locally free in codimension one, and is reflexive. The presentation at \(p\) is minimal with three generators and rank two, so \(R_p\) is not free. Moreover

\[
\mathcal E\!xt_X^1(R,\mathcal O_X)_p
\simeq S/(x^2,y,g),
\qquad
\operatorname{length}S/(x^2,y,g)=2r.
\tag{8}
\]

For the length, \(x\) is a nonzerodivisor on \(S/(y,g)\), and the filtration by \(x\) of \(S/(x^2,y,g)\) has two factors isomorphic to \(S/(x,y,g)\). Since the quotient in (1) has zero-dimensional support, \(F\) and \(R\) agree away from codimension three, and therefore \(F^{**}=R\). This also proves torsion-freeness of \(F\).

## Chern class and stability

The specialized complex has the extra right cohomology \(\mathcal O_B(2mH)\). Its class in \(K(X)\) gives

\[
[R]=[\mathcal B_0]-[\mathcal A_0]-[\mathcal D_0]
  +[\mathcal O_B(2mH)].
\tag{9}
\]

The first three terms are the class of a general \(E_m\). The last term has only a degree-three Chern character, equal to \(\ell\). Consequently the determinant and \(c_2\) are unchanged, while \(c_3(R)=2\ell\). Equation (1) subtracts a sheaf of the same length, giving \(c_3(F)=0\), in agreement with flatness. These arguments establish (2) independently of a general singularity formula for rank-two reflexive sheaves.

For \(k\ge1\) and any torsion line bundle \(U\), the original section calculation remains valid for \(R\): the exact sequence

\[
0\longrightarrow\mathcal A_0\longrightarrow\ker\beta_0\longrightarrow R\longrightarrow0
\]

and the line-bundle cohomology vanishing give

\[
H^0(X,R(-kH)\otimes U)
\simeq
\ker\left[
H^0(X,(m-k)H\otimes U)^{\oplus2}
\xrightarrow{(s_0,s_1)}
H^0(X,(2m-k)H\otimes U)
\right]
=0.
\tag{10}
\]

The last equality is the Koszul calculation for the fixed regular sequence \(s_0,s_1\). A destabilizing rank-one subsheaf would extend to a nonzero map from a line bundle of numerical class \(kH\), \(k\ge1\), into the reflexive \(R\), contradicting (10). Thus \(R\) is slope-stable. Its same-rank subsheaf \(F\), with the same first Chern class, is slope-stable as well. In particular both sheaves are Gieseker stable.

At \(k=0\), the same calculation gives \(h^0(R)=1\). The vector \((0,0,-s_1,s_0)\) is a section of the total monad kernel and supplies a nonzero section of \(F\); equivalently this follows from semicontinuity and the injection \(F\hookrightarrow R\). Hence \(h^0(F)=1\).

## A realizable one-point boundary

Such arcs occur within the explicit parameter space for the uniform choice \(m=10\). The line bundle \(29H\) is very ample by the same cited positivity input as the original construction, so its restriction to \(Z\) separates first-order jets. Choose a section \(q_1|_Z\) with simple zeros, choose \(q_2|_Z\) vanishing at one selected zero \(p\) of \(q_1|_Z\) and avoiding its other zeros, and perturb \(q_2\) by \(t u\), with \(u(p)\ne0\). The restriction map from \(X\) to \(Z\) is surjective as in [the family calculation](serre-genus-descent.md#a-large-family-at-fixed-chern-data), so these data lift to the required global sections. After passing to the local parameter at \(t=0\), the generic pair is basepoint-free and \(B=p\).

In the projective space of pairs, the incidence condition \(q_1(p)=q_2(p)=0\) has codimension two for a fixed \(p\), while \(p\) varies in the curve \(Z\). The one-point construction shows that the generic incidence fiber over its image is finite. Its image is therefore a divisor.

At \(p\) one can take a local coordinate \(z\) along \(Z\), and the total maps have the model

\[
\beta=(z,t,x,y),\qquad \alpha=(-y,x,-t,z)^T.
\tag{11}
\]

The special reflexive hull is presented by \((x^2,y,z)^T\), has singularity length two in (8), and has \(c_3=2\). The actual flat limit differs from it by a length-one quotient. Thus even a visible divisor in the parameter boundary already supplies singular hulls; mere existence or large dimension of the ribbon family cannot force the different boundary required for genus descent.

For a general allowed \(m\), the one-point construction is asserted when \((3m-1)H|_Z\) has the stated jet separation; the main theorem above does not require that extra condition.

## Scope for further descent

The fixed-support common-zero boundary supplies an explicit compactification direction, a stable sheaf limit, and its full numerical defect. It preserves \(Hc_2=2m^2H^3\), and its hull is singular. A successful genus-descent mechanism must therefore use a different boundary direction, alter the support, or supply a further operation that removes the singular reflexive defect while retaining a section and primitive determinant. No such operation follows from this calculation.
