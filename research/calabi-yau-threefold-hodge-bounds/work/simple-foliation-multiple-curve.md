# Simple foliation multiple curve

## Result

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a codimension-one foliation with **simple singularities at every point**. Write \(N=N_{\mathcal F}\), let \(C\) be its full singular scheme, and assume

\[
c_1(N)[B]=0
\]

for every irreducible reduced component \(B\) of \(C\). Then \(C\) is a pure Cohen–Macaulay curve, \(\mathcal F\) is locally free, and

\[
\boxed{\chi(\mathcal O_C)\le r\le H[C],}
\tag{1}
\]

where \(r\) is the number of irreducible components having generic scheme multiplicity one, and \(H\) is any integral ample divisor. In particular, if every component has multiplicity greater than one, then \(\chi(\mathcal O_C)\le0\).

In the residual setting of [Foliation Chern defect](foliation-chern-defect.md), nefness and \(c_1(N)[C]=0\) supply the componentwise degree-zero hypothesis. The additional hypothesis that all singularities are simple then gives

\[
\lambda=0,
\qquad
h^{2,1}(X)-h^{1,1}(X)
=\chi(\mathcal O_C)
\le r\le H[C]\le c_2(X)H.
\tag{2}
\]

Simple singularities are canonical, but the converse is false. Thus (2) is a conditional result; the available assumptions on the residual foliation do not establish simplicity.

## Local scheme

We use the formal normal forms in [Cascini–Spicer, Definition 2.8, Lemma 2.9 and the sentence following its proof](https://link.springer.com/article/10.1007/s00222-021-01037-1). Their classification gives the following three kinds of dimension-three point, after permuting coordinates and replacing generators by units. Our scheme and Euler calculations below are direct computations from those forms.

| Kind | Singular ideal | Branch multiplicity | Length lost when separating branches |
| --- | --- | --- | --- |
| \(R\) | \((yz,xz,xy)\) | \(1,1,1\) | \(2\) |
| \(A_m\), \(m\ge2\) | \((yz,x^m z,x^m y)\) | \(1,m,m\) | \(2m\) |
| \(B_{M,N}\), \(M,N\ge2\) | \((yz,xz,x^M y^N)\) | \(N,M,1\) | \(MN+1\) |

The logarithmic form and the second normal form with three initial logarithmic terms give kind \(R\). With one initial logarithmic term, the second normal form is

\[
\omega=yz\,dx+x^m u(x)(\lambda z\,dy+\mu y\,dz),
\qquad u(0)\ne0,
\]

and gives kind \(A_m\). With two initial logarithmic terms it has the shape

\[
\omega=p_1yz\,dx+
\bigl(p_2+\lambda_2\psi(x^{p_1}y^{p_2})\bigr)xz\,dy
+\lambda_3\psi(x^{p_1}y^{p_2})xy\,dz.
\]

Writing \(\operatorname{ord}_0\psi=s\ge1\), this gives kind \(B_{M,N}\) with

\[
M=p_1s+1,\qquad N=p_2s+1.
\]

Dimension-two singularities are products along a smooth curve. Their singular ideal is either reduced or of the form \((v,u^m)\), with \(m\ge2\). The latter is a transverse saddle-node and is Kupka.

All the displayed ideals are perfect of height two. For example, the ideals of kind \(A_m\) and \(B_{M,N}\) are the maximal-minor ideals of

\[
\begin{pmatrix}
x^m&0\\
-y&y\\
0&-z
\end{pmatrix},
\qquad
\begin{pmatrix}
x&0\\
-y&x^{M-1}y^N\\
0&-z
\end{pmatrix},
\]

respectively. The first matrix has minors \(-x^mz,-yz,x^my\), and the second has minors \(-xz,yz,x^My^N\). The same argument with \(m=1\) handles kind \(R\). Hilbert–Burch and faithful flatness of completion give the Cohen–Macaulay and local-freeness assertions. There are no isolated or embedded singular points.

## Branch separation

Let \(P\) be the finite set of dimension-three points. Separate the three branches at every point of \(P\), retaining each branch's primary scheme structure. This gives a finite map

\[
\rho:\widetilde C=\coprod_i C_i\longrightarrow C
\]

and an exact sequence

\[
0\longrightarrow\mathcal O_C
\longrightarrow\rho_*\mathcal O_{\widetilde C}
\longrightarrow Q\longrightarrow0.
\tag{3}
\]

One can construct this analytically: near a dimension-three point take the direct sum of the three local primary quotients, and use \(\mathcal O_C\) off \(P\). These finite algebras agree on punctured neighborhoods, so they glue. The reduced supports \(B_i=(C_i)_{\mathrm{red}}\) are smooth compact curves, including when a global component had more than one branch at a point of \(P\). All numerical statements may be computed analytically or algebraically by GAGA. Incidences below are counted branch by branch.

The last column of the table is the local length of \(Q\). For kind \(A_m\),

\[
(yz,x^mz,x^my)
=(y,x^m)\cap(z,x^m)\cap(y,z).
\]

The two fat branches meet with length \(m\), and their union meets the reduced branch with length \(m\). For kind \(B_{M,N}\),

\[
(yz,xz,x^My^N)
=(z,x^M)\cap(z,y^N)\cap(x,y).
\]

The fat branches meet with length \(MN\), and their union meets the reduced branch with length one. The reduced triple has total correction two. These computations follow from the exact sequence for a union of two subschemes.

## Fat branch

Fix a component \(C_i\) of multiplicity \(m_i=m>1\). Its reduced support \(B_i\) is smooth. Its nilpotent ideal \(J_i\) has invertible first graded piece

\[
L_i=J_i/J_i^2,
\qquad
J_i^j/J_i^{j+1}\simeq L_i^{\otimes j}
\quad(0\le j<m).
\]

This follows locally from \(C_i=(v,u^m)\). Consequently

\[
\chi(\mathcal O_{C_i})
=m(1-g_i)+\frac{m(m-1)}2\deg L_i.
\tag{4}
\]

There are two identities controlling the terms in (4).

First, the transverse trace \(d\omega\) along the immersed smooth curve \(B_i\) defines a section of

\[
K_{B_i}^{-1}\otimes N|_{B_i}.
\]

It has no zero away from \(P\) and has a simple zero at each incidence of a fat branch with a point of kind \(A\) or \(B\), as follows directly by differentiating the displayed forms. Thus

\[
2(1-g_i)=a_i+b_i,
\tag{5}
\]

where \(a_i,b_i\) count those incidences. In particular, a fat component without a dimension-three point has genus one.

Second, the leading saddle-node jet defines a meromorphic section of \(L_i^{m-1}\). To see the transformation rule, take a formal weak coordinate \(u\), normalize the nonzero strong eigenvalue to one, and let \(c\,u^m\) be the first nonzero weak term of the transverse vector field. A change \(u'=bu+\cdots\) gives \(c'=b^{1-m}c\). Thus \(c\,u^{m-1}\) is invariant as a section of \(L_i^{m-1}\). Only a finite jet is involved; convergence of the weak separatrix is unnecessary.

This section is a unit along the Kupka part and at kind \(A\). At a point \(B_{M,N}\), on the multiplicity-\(N\) branch it vanishes to order \(M-1\), while on the multiplicity-\(M\) branch it vanishes to order \(N-1\). Indeed, on the first branch the leading weak coefficient is a unit times \(x^{p_1s}=x^{M-1}\); the other calculation is symmetric. Hence

\[
(m_i-1)\deg L_i
=\sum_{p\text{ of kind }B\text{ incident to }i}
(m_{\mathrm{other},p}-1).
\tag{6}
\]

Equations (5) and (6) express the fat-component Euler characteristic entirely through its dimension-three incidences. This is the restriction missing for an arbitrary ribbon: large positive nilpotent conormal degree requires a neighboring fat branch with correspondingly large multiplicity.

## Euler sum

At a point of kind \(A_m\), equation (5) contributes \(m/2\) from each fat branch to (4), for a total of \(m\); equation (6) contributes zero. Subtracting the local length \(2m\) in (3) leaves \(-m\).

At a point of kind \(B_{M,N}\), the two fat branches contribute

\[
\frac{M+N}{2}
+\frac{N(M-1)+M(N-1)}2
=MN.
\]

Subtracting \(MN+1\) leaves \(-1\). At a point of kind \(R\), all branches are reduced and the correction is \(-2\). Therefore the precise formula is

\[
\boxed{
\chi(\mathcal O_C)
=\sum_{m_i=1}(1-g_i)
-\sum_{p\text{ of kind }A_m}m
-\#\{p\text{ of kind }B\}
-2\#\{p\text{ of kind }R\}.
}
\tag{7}
\]

A reduced component need not be generically Kupka; no trace identity has been used for those components. Each contributes at most one to the first sum. This proves (1), and the previously established Chern identity proves (2).

For a compact component with no dimension-three point, the fat-branch calculation gives \(\deg L_i=0\) and \(\chi(\mathcal O_{C_i})=0\). The stronger scheme-level explanation is recorded in [Kupka scheme adjunction](kupka-scheme-adjunction.md).

## Remaining gap

The normal-form hypothesis is the substantive extra input. For a merely canonical foliation, non-Kupka germs need not be simple, and the local primary structure and weak-jet correction may not have any of the three forms above. The argument establishes no bound for those corrections and no procedure preserving the Calabi–Yau numerical hypotheses while replacing every canonical germ by a simple one. Thus the nonreduced obstruction is controlled on the simple locus and on compact Kupka components, but remains open at genuinely nonsimple canonical points.
