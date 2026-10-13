# A sign obstruction to polarized Calabi–Yau node gluing

Date: 2026-10-13. This gives an elementary classification of the rank-four nilpotent sign, an obstruction to ordinary polarized nodal gluing, and a complete calculation for the standard interval partitions of the [fourteen-puncture tuple](period-conifold-factorization.md). It does not establish a compactness theorem for variations on degenerating bases.

## Nilpotent criterion

Fix a four-dimensional real vector space with nondegenerate alternating form \(S\). Use the convention \(i^{p-q}S(x,\bar x)>0\) and period action \(F(z+1)=e^NF(z)\), as in [the local polarization calculation](period-local-polarization.md). A nilpotent \(N\in\mathfrak{sp}(V,S)\) admits a polarized weight-three nilpotent orbit with Hodge numbers \((1,1,1,1)\) if and only if it has one of the following types and primitive signatures:

| Jordan partition | Nonzero primitive space above weight three | Primitive Hodge type | Required symmetric form |
| --- | --- | --- | --- |
| \([1,1,1,1]\) | None | Pure weight three | No nilpotent sign condition |
| \([2,1,1]\) | \(P_4\), dimension one | \((2,2)\) | \(S_1(x,y)=S(x,Ny)\) positive |
| \([2,2]\) | \(P_4\), dimension two | \((3,1)+(1,3)\) | \(S_1\) negative definite |
| \([4]\) | \(P_6\), dimension one | \((3,3)\) | \(S_3(x,y)=S(x,N^3y)\) positive |

Here the weight filtration is centered at three. The primitive forms and the equivalence between polarized mixed Hodge structures and nilpotent orbits are [Cattani–Kaplan, Definition 1.16 and Theorem 2.3, printed pp. 72 and 74](https://www.numdam.org/item/AST_1989__179-180__67_0.pdf). The following specialization supplies the classification rather than assuming a list of boundary types.

The primitive form on a Jordan block of odd length has alternating parity, so such lengths must have even multiplicity. In dimension four this excludes \([3,1]\), leaving exactly the displayed partitions. For \([2,1,1]\), the one-dimensional real pure weight-four primitive space has type \((2,2)\); its descendant has type \((1,1)\), and the residual primitive weight-three space has types \((3,0)+(0,3)\). For \([2,2]\), the two length-two chains fill \(V\). The primitive types lie between \((3,1)\) and \((1,3)\), since \(F^4=0\). The condition \(\dim F^3=1\) forces exactly \((3,1)+(1,3)\); two copies of \((2,2)\) would give \(F^3=0\). For \([4]\), the single real primitive line has type \((3,3)\), followed by \((2,2),(1,1),(0,0)\).

The Weil factors on these primitive spaces are respectively \(+1,-1,+1\), giving the signs in the table. Conversely, each displayed sign permits a real split polarized mixed Hodge structure: choose the indicated primitive Hodge types and extend by \(N\). In the rank-two case a negative orthonormal real basis determines the conjugate isotropic lines of types \((3,1),(1,3)\); in the rank-one case choose a polarized \((3,0)+(0,3)\) structure on the residual symplectic plane. The primitive decomposition then proves sufficiency.

When \(N^2=0\), the nonzero inertia of the symmetric matrix \(SN\) on \(V\) is exactly the inertia of the primitive form on \(V/\ker N\). When \(N\) is regular, use the rank-one symmetric matrix \(SN^3\) instead. These provide direct matrix tests without first constructing a limiting filtration.

## Inversion and node gluing

For every nonzero allowed \(N\), replacing \(N\) by \(-N\) reverses the relevant symmetric form, since the exponent is one or three. The resulting signature is forbidden in the same row of the table. Consequently:

> With fixed polarization \(S\), a nonzero nilpotent \(N\) and \(-N\) cannot both admit polarized nilpotent orbits of weight three and Hodge numbers \((1,1,1,1)\), even with different limiting filtrations.

The same conclusion holds for opposite conjugate logarithms \(N\) and \(-GNG^{-1}\) with \(G\in\operatorname{Sp}(V,S)\), and for their positive multiples.

Consider an ordinary nodal gluing in which each normalized component carries a pure polarized VHS of this same Hodge type, and the two local systems are identified symplectically across a node. Positively oriented node loops have inverse monodromies. If those monodromies are quasi-unipotent, a common finite cover removes their semisimple parts; the logarithms are opposite under the gluing identification. The preceding obstruction proves that their unipotent parts must be trivial. Thus such a gluing can have only finite-order node monodromy.

This statement is conditional on the stated pure component VHS and symplectic gluing. A sequence of variations on smooth bases does not automatically produce such data: harmonic metrics or Hodge filtrations can escape, and limits may have mixed structures or require conjugacies that fail to converge compatibly. The result therefore does not turn [the shrinking-unipotent-neck theorem](period-unipotent-neck.md) into finiteness without an additional compactness argument.

## A pair of conifold factors

Return to \(S=-J\), \(\omega(v,w)=v^tJw\), and positive transvections \(\tau_v=I+vv^tJ\). Put \(m=\omega(v,w)\) and \(P=\tau_v\tau_w\). Then

\[
\det(xI-P)=(x-1)^2\bigl(x^2-(2-m^2)x+1\bigr).
\tag{1}
\]

For integral \(v,w\), the possibilities are as follows.

* If \(m=0\) and \(v,w\) are independent, then \(\log P=N_v+N_w\) has rank two and square zero. Its primitive form is positive definite, because
  \[
  S(x,(N_v+N_w)x)=\omega(v,x)^2+\omega(w,x)^2.
  \]
  It fails the rank-two CY sign. Its inverse has the correct negative sign.
* If \(v,w\) are proportional, the logarithm has rank one and positive sign, so it passes the nilpotent criterion.
* If \(|m|=1\), then \(P\) has order six: it acts on the symplectic plane \(\langle v,w\rangle\) with eigenvalues primitive sixth roots and fixes its symplectic complement.
* If \(|m|=2\), then \(P^2\) is nontrivial unipotent of rank one, but \(\log P^2\) has negative primitive form. To see the sign directly, in the basis \((v,w)\),
  \[
  P=\begin{pmatrix}1-m^2&m\\-m&1\end{pmatrix},\qquad
  S=-\begin{pmatrix}0&m\\-m&0\end{pmatrix}.
  \]
  At \(m=2\), \(S\log(P^2)=\begin{pmatrix}-8&8\\8&-8\end{pmatrix}\); at \(m=-2\) the nonzero sign remains negative. Such a product fails the nilpotent criterion after the necessary finite cover.
* If \(|m|\ge3\), equation (1) has an eigenvalue off the unit circle, so \(P\) is not quasi-unipotent.

These are local collision obstructions with the specified orientation. A loop around a cluster retained as a new puncture has monodromy equal to the ordered product; the node on the detached bubble has its inverse. The two sides must not be conflated.

## Adjacent pair in the specified tuple

Write

\[
(T,A,C,B,C,B,C,B,C,B,C,B,C,D),\quad
A=\tau_{e_1+ne_2},\ B=\tau_{e_1-ne_2},\ C=\tau_{f_1},\ D=\tau_{f_2}.
\]

For every \(n\ge1\), the adjacent pairs have the following necessary local tests.

| Pair product | Test |
| --- | --- |
| \(AC,CB,BC\) | Finite order six |
| \(CD\) | Rank-two square-zero logarithm, positive primitive form: forbidden for this orientation |
| \(DT\) | Conjugate to the inverse of \(U=AB^{-1}\); rank-two indefinite primitive form: forbidden in both orientations |
| \(TA=D^{-1}B\) | Characteristic polynomial \((x-1)^2(x^2-(n^2+2)x+1)\): not quasi-unipotent |

For \(DT\), in fact \(DT=U^{-1}\) exactly because \(T=(UD)^{-1}\). The indefinite form is the previously calculated \(\begin{pmatrix}0&-2n\\-2n&0\end{pmatrix}\) on the primitive quotient.

## Standard interval partition

The 77 standard cyclic interval partitions can each be represented uniquely by a block of length \(2\le l\le12\) not containing \(T\). There are three cases: an internal block in the alternating eleven-letter word \(W=(C,B)^5,C\), a prefix \(A W_{1:l-1}\), or a suffix \(W_{13-l:11}D\). These do not exhaust all isotopy classes of simple closed curves on the punctured sphere: arbitrary braid images remain a separate issue.

The next table records the nilpotent part after the common cover of degree twelve. The notation \(1+\) or \(1-\) means rank one with positive or negative primitive form; \(2++\) means rank two positive definite; \(2+-\) means rank two indefinite; \(3+\) means regular nilpotent with positive primitive cubic form; \(0\) means finite order. Every nonzero entry is infinite order. A dash means that the length is unavailable.

| Length \(l\) | Internal alternating block | Prefix beginning \(A\) | Suffix ending \(D\), \(n\ge2\) | Suffix ending \(D\), \(n=1\) |
| --- | --- | --- | --- | --- |
| 2 | \(0\) | \(0\) | \(2++\) | \(2++\) |
| 3 | \(0\) | \(1+\) | Not quasi-unipotent | \(1+\) |
| 4 | \(0\) | \(1+\) | Not quasi-unipotent | \(1+\) |
| 5 | \(1-\) | \(2+-\) | Not quasi-unipotent | \(2+-\) |
| 6 | \(0\) | \(1+\) | Not quasi-unipotent | Not quasi-unipotent |
| 7 | \(1+\) | \(2++\) | \(2++\) | \(2++\) |
| 8 | \(0\) | \(1+\) | \(2++\) | \(2++\) |
| 9 | \(0\) | \(1+\) | Not quasi-unipotent | \(1+\) |
| 10 | \(0\) | \(1+\) | Not quasi-unipotent | \(1+\) |
| 11 | \(1-\) | \(3+\) | Not quasi-unipotent | \(3+\) |
| 12 | — | \(2+-\) | Not quasi-unipotent | Not quasi-unipotent |

The signs \(1-\), \(2++\), and \(2+-\) are forbidden for the displayed product to be the monodromy at a new CY-type puncture. The signs \(1+\) and \(3+\) pass the nilpotent criterion, though this alone does not prove global realizability or compatibility with a quasi-unipotent semisimple part. In particular, for \(n\ge2\), no standard interval containing \(D\) but not \(T\) can become a new puncture on a retained pure CY-type component with the specified orientation.

The table is certified by [the exact symbolic calculation](period-node-sign.py). Here is additional algebra making its structure transparent. For the prefixes, whenever the logarithm has rank one, it is \(c_l n^2E_{24}\) after the degree-twelve cover, with

\[
(c_3,c_4,c_6,c_8,c_9,c_{10})=(24,32,48,64,72,96).
\]

For prefix lengths five, seven, and twelve, the nondegenerate restrictions of \(S\log(P^{12})\) are respectively

\[
\begin{pmatrix}-12&12n\\12n&24n^2\end{pmatrix},\qquad
\begin{pmatrix}12&-12n\\-12n&60n^2\end{pmatrix},\qquad
\begin{pmatrix}0&24n\\24n&0\end{pmatrix}.
\]

Their determinants are \(-432n^2,576n^2,-576n^2\). At length eleven, \(S(\log P)^3=4n^2E_{44}\). These prove all nontrivial prefix signs for every \(n>0\).

For the suffixes, the characteristic polynomial is \((x-1)^2(x^2+q_lx+1)\), where

\[
(q_2,\ldots,q_{12})=
(-2,n^2-1,n^2,n^2+1,n^2+2,2,2,1-n^2,-n^2,-1-n^2,-2-n^2).
\]

An integral quadratic of this reciprocal form has all roots roots of unity exactly when \(q_l\in\{-2,-1,0,1,2\}\). For \(n\ge2\), only lengths two, seven, and eight survive. Their nonzero primitive matrices are

\[
12I_2,\qquad
12\begin{pmatrix}2n^2&n\\n&1\end{pmatrix},\qquad
12\begin{pmatrix}2n^2+1&n\\n&1\end{pmatrix},
\]

which are positive definite for all \(n>0\). The finite list of exceptional \(n=1\) entries is also computed exactly by the certificate.

## Remaining use

The sign classification strengthens the previous forbidden-node example to every ordinary pure polarized gluing with nontrivial unipotent part. The interval table gives additional explicit one-sided collision obstructions for the prescribed representations. Neither statement shows that all bounded-energy degenerations have such component limits or that all possible shrinking curves are standard intervals. A compactness theorem controlling those two issues would be needed before these calculations could bound \(n\).

[The companion semisimplification calculation](period-node-semisimplification.md) exhibits the missing rank-loss possibility for the original two-component partition: independent symplectic conjugacies contract both node monodromies to the identity, while the component representations tend to \(\mathrm{SL}_2\)'s standard representation plus two trivial lines on the main component and four trivial lines on the tail. If polarized component limits with smooth convergence on compact subsets exist, they retain energy one, leaving an exact energy defect \(4a\). Thus excluding this explicit escape requires control of lost energy or limiting filtrations beyond the inverse-node sign obstruction.
