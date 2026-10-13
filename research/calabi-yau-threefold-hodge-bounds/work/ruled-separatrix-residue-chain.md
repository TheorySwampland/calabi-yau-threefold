# Projective propagation through ruled separatrices

## Result

A zero-restriction ruled strong surface can be used to construct further algebraic invariant surfaces, rather than to deform its ruling curves. The construction follows the second separatrix at successive compact elliptic Kupka curves. Its normal Bott residues obey

\[
s_0=0,\qquad
s_{j+1}=\frac1{2-s_j},
\qquad
s_j=\frac{j}{j+1}.
\tag{1}
\]

The different residues distinguish the resulting zero-restriction primes. The finite orthogonal-prime theorem therefore prevents indefinite continuation.

More precisely, combine the zero-restriction classification in [Ruled Bott normality](ruled-bott-normality.md) with the residual setting below. Starting from the irrational ruled strong closure, after at most \(\rho(X)-2\) separatrix-algebraization steps, one obtains either a rational pullback from a projective surface or an invariant prime \(B\) satisfying

\[
N|_B\not\equiv0,\qquad N\cdot B^2=0.
\tag{2}
\]

The notation \(N|_B\not\equiv0\) means nonzero numerical pullback to a resolution of the normalization. The terminal surface \(B\) need not be smooth or normal. In the residual branch where the rational-pullback alternative is already excluded, (2) is the input of [the effective-prime theorem](effective-prime-numerical-dimension-two.md). That theorem gives the established nonnegative-Euler consequence.

The new arguments here are the residue recurrence, the exact semi-global algebraization step, exclusion of a returning branch after that step, distinction of the primes, and the terminal intersection identity. The classification of each zero-restriction closure is supplied by the companion normality note and is not reproved here. The combined deduction remains pending independent review.

## Residual setting

Let \(X\) be a smooth projective threefold with

\[
K_X\simeq\mathcal O_X,\qquad H^1(X,\mathcal O_X)=0.
\]

Let \(\mathcal F\) be a nondicritical codimension-one foliation with nef normal line bundle \(N=N_{\mathcal F}\), and assume

\[
\nu(N)=1,\qquad n(N)=3.
\tag{3}
\]

Retain the previously established residual consequences:

* Every invariant algebraic prime has uniruled normalization, by [the invariant-surface theorem](singular-invariant-surface.md).
* There are at most \(\rho(X)-2\) prime divisors whose pullback restriction of \(N\) is numerically trivial, by [the orthogonal-prime theorem](nef-dimension-one.md#orthogonal-surface).
* A compact elliptic everywhere-Kupka saddle-node curve has an algebraic strong closure \(A_0\), unless the rational-pullback alternative occurs.

Assume that the normalization of \(A_0\) is irrational ruled and that \(N|_{A_0}\equiv0\). Its distinguished strong curve \(C_0\) has torsion normal in the strong surface and normal Bott residue \(s_0=0\).

The classification input used below is the following statement from the companion normality note. An invariant prime with numerically trivial restricted \(N\), irrational ruled normalization, and a smooth single-branch elliptic torsion-normal Kupka curve of cofactor order one and normal Bott residue \(s\in[0,1)\) is a smooth geometrically ruled surface over an elliptic curve. The distinguished curve is a section; the cofactor consists of it and one disjoint smooth elliptic section, both with coefficient one. The short rational-normalization exclusion is given below. The initial strong curve supplies the \(s=0\) case; all later incoming curves are nondegenerate saddles.

For clarity, the next two sections prove the propagation on a smooth geometrically ruled surface directly. Thus they remain usable independently of the full classification input.

## Two sections and their residues

Let \(A\subset X\) be a smooth invariant surface geometrically ruled over an elliptic curve \(E\), with \(N|_A\equiv0\). Suppose \(C\subset A\) is a smooth elliptic everywhere-Kupka curve with torsion normal in \(A\), cofactor order one, and normal Bott residue

\[
0\le s<1.
\tag{4}
\]

We use the connection convention

\[
\nabla e=e\otimes\eta_e,\qquad
\text{parallel transport}=\exp\left(-\int\eta_e\right).
\tag{5}
\]

In a local equation \(u=0\) of the invariant surface, if

\[
\omega=a\,du+u\theta,
\]

then \(\eta_e=(\theta/a)|_A\) in the normal frame dual to \(du\). Equivalently, the normal variational equation is \(du+u\eta_e=0\). This is the connection on \(N_{A/X}\simeq K_A\), rather than an unadjusted connection on \(N_{\mathcal F}|_A\). Its degree-residue formula on a compact curve is

\[
\deg N_{A/X}|_\ell+\sum_p\operatorname{Res}_p\nabla=0.
\tag{6}
\]

All residues below refer to this convention. We use the general connection residue formula in [Pereira, Proposition 3.4](https://arxiv.org/html/2206.09745#S3.SS3), without importing a sign convention for the separately named Camacho–Sad index.

The cofactor relation is

\[
N|_A\simeq\mathcal O_A(K_A+G),
\qquad
G=C+E_0,\quad E_0\ge0,\quad C\not\subset\operatorname{Supp}E_0.
\tag{7}
\]

Since \(C\) is elliptic with \(C^2=0\), adjunction and numerical triviality give \(E_0\cdot C=0\). Thus the two supports are disjoint.

Write \(d=C\cdot\ell\), where \(\ell\) is a ruling fiber. The map \(C\to E\) is finite étale, so \(d\ge1\), and (7) gives

\[
2=d+E_0\cdot\ell.
\tag{8}
\]

If \(d=2\), then \(E_0\) is ruling-vertical. Every nonzero effective ruling-vertical divisor meets \(C\), so \(E_0=0\). The normal Bott connection then has only its two poles at \(\ell\cap C\), each of residue \(s\). Since \(K_A\cdot\ell=-2\), (6) would give \(2s=2\), contradicting (4). Hence \(d=1\), so \(C\) is a section.

Equation (8), together with disjointness from \(C\), now says that \(E_0\) is one section \(H\), with coefficient one and with no ruling fibers:

\[
G=C+H,\qquad C\cap H=\varnothing.
\tag{9}
\]

The section \(H\) is smooth and elliptic. Both sections have self-intersection zero. The ruled surface splits as \(\mathbf P(\mathcal O_E\oplus P)\), where the degree-zero line bundle \(P\) is the normal line of one section, up to inversion. In particular,

\[
N_{H/A}\simeq N_{C/A}^{-1}
\tag{10}
\]

under the identifications with \(E\), so \(N_{H/A}\) is torsion of the same order. One can obtain this without a classification theorem: the two disjoint sections give two everywhere-independent quotient lines of the rank-two bundle defining the ruling; their direct sum identifies that bundle, and the two normal lines are inverse.

The cofactor order one bounds the normal connection by simple poles at \(C\) and \(H\). Its residues are constant along these connected curves. Restricting to \(\ell\) in (6) yields

\[
s+t=2,\qquad t:=\operatorname{Res}_H\nabla.
\tag{11}
\]

Thus

\[
t=2-s\in(1,2].
\tag{12}
\]

No analytic linearization or convergence of a formal holonomy generator enters this calculation.

## The outgoing Kupka curve

The whole curve \(H\), rather than merely its generic point, is Kupka. To see this, take coordinates \((u,y,z)\) with \(A=(u=0)\) and \(H=(u=y=0)\). Cofactor multiplicity one permits a defining form

\[
\omega=y\,du+u\theta.
\tag{13}
\]

The closed normal connection on \(A\) has a simple pole of residue \(t\), so

\[
\left.\theta\right|_A=t\,dy+y\gamma
\tag{14}
\]

with \(\gamma\) holomorphic. Therefore

\[
d\omega|_H=(1-t)\,dy\wedge du\ne0.
\tag{15}
\]

The nonzero factor follows from (12). Its transverse linear foliation is defined by

\[
y\,du+t\,u\,dy,
\tag{16}
\]

with eigenvalues \(t,-1\). It is a nondegenerate saddle with negative real eigenvalue ratio. Such a germ has exactly two smooth transverse analytic separatrices; see [Rosas, *Characteristic curves of holomorphic foliations*, §1, p. 76](https://www.journalofsing.org/volume26/rosas.pdf#page=1). The already known surface \(A\) identifies one of them. Uniqueness identifies and glues the other along all of the compact Kupka curve \(H\), giving a smooth invariant surface germ \(S\) near \(H\).

The two germs meet transversely along \(H\). Hence

\[
N_{H/X}\simeq N_{H/A}\oplus N_{H/S}.
\tag{17}
\]

Calabi–Yau curve adjunction gives \(\det N_{H/X}\simeq K_H\simeq\mathcal O_H\). In combination with (10), this proves that

\[
N_{H/S}\simeq N_{H/A}^{-1}
\tag{18}
\]

is torsion.

The incoming residue on \(S\) is the reciprocal of the outgoing one on \(A\). Indeed, on \(S=(y=0)\), the normal coordinate is \(y\) and the tangent coordinate is \(u\); (16) gives

\[
\frac{dy}{y}=-\frac1t\frac{du}{u}.
\]

Thus the normal connection on \(S\) has residue

\[
s_{\mathrm{new}}=\frac1t=\frac1{2-s}\in[1/2,1).
\tag{19}
\]

These residues are determined by the transverse linear part even when the resonant saddle is not analytically linearizable.

## Projective algebraization

All premises of the relevant semi-global algebraization theorem hold for \(S\):

* \(S\) is a smooth invariant surface germ around the compact smooth curve \(H\).
* Its normal line \(N_{H/S}\) is torsion by (18).
* Its intersection with the foliation singular scheme is exactly the reduced curve \(H\).

For the last assertion, the transverse saddle is nondegenerate, so the two coefficients of a local defining form generate the ideal \((u,y)\). Restriction to either separatrix gives its reduced coordinate ideal. Shrinking a neighborhood of the compact Kupka curve introduces no other singular component.

[Pereira, *Closed meromorphic 1-forms*, Theorem 7.13](https://arxiv.org/html/2206.09745#S7.SS6) now gives the exact alternative:

\[
\mathcal F\text{ is a rational pullback from a projective surface},
\quad\text{or}\quad
\overline S^{\,\mathrm{Zar}}=B
\text{ is an invariant algebraic prime}.
\tag{20}
\]

The theorem requires the smooth torsion-normal singular curve on the normalization of the surface germ. The reduced scheme calculation above verifies that requirement directly. There is no thickened weak-saddle-node singular scheme here.

Suppose the second alternative occurs. Then \(B\ne A\), because their local branches at \(H\) are different and the globally smooth prime \(A\) contains only its known local branch. Moreover \(B\) has no additional returning branch at \(H\). Any such branch would be an invariant separatrix of the transverse saddle; the only other choice is the \(A\)-branch. Containment of that analytic surface germ in \(B\) would force the algebraic primes \(A\) and \(B\) to coincide, a contradiction. Thus

\[
B\text{ is smooth and single-branch near }H.
\tag{21}
\]

Global smoothness of \(B\) has not been assumed or inferred at this step. On the minimal resolution \(g:T\to B\), the distinguished lift of \(H\) is consequently smooth, maps isomorphically to \(H\), has torsion normal, and meets no conductor or exceptional curve. This is exactly the local input needed to apply the companion classification if \(g^*N\equiv0\).

## Rational zero-restriction exclusion

The newly algebraized prime \(B\) cannot have both rational normalization and zero restricted \(N\) when its incoming residue satisfies \(s\ne1\). Indeed, let \(T\) resolve its normalization, let \(C\) be the distinguished elliptic lift, and retain the effective boundary formulas

\[
L=g^*N\simeq\mathcal O_T(K_T+C+E),\qquad
M=g^*\mathcal O_X(B)\simeq\mathcal O_T(K_T+\Gamma),
\tag{22}
\]

where \(E\ge0\), \(\Gamma\ge0\), and \(\Gamma\) is supported in \(E\). The latter assertion uses the single-branch conclusion (21).

If \(L\equiv0\) and \(T\) is rational, then \(L\simeq\mathcal O_T\). The residue sequence for \(K_T+C\), together with \(H^1(T,K_T)=0\), gives a nonzero section of \(K_T+C\). Write its effective zero divisor as \(Z\). Equation (22) gives \(Z+E\sim0\); an effective numerically trivial divisor on a projective surface is zero. Hence

\[
E=Z=\Gamma=0,\qquad M\simeq\mathcal O_T(-C).
\tag{23}
\]

The normal Bott connection pulls back holomorphically away from \(C\), including over isolated normal singularities, by the extension argument already used in [the rational-normalization note](kupka-rational-normalization.md). It has a logarithmic pole of residue \(s\) along \(C\). The connection residue formula gives

\[
c_1(M)+s[C]=0.
\tag{24}
\]

Together with (23), this yields \((s-1)[C]=0\), impossible for \(s\ne1\). Thus every zero-restriction prime reached by (1) has irrational ruled normalization. Its elliptic ruling base follows from Riemann–Hurwitz applied to the distinguished elliptic curve. The companion normality theorem therefore applies at every such stage.

## Finite propagation

Assume the rational-pullback alternative does not occur. Start with \(A_0,C_0,s_0=0\). The zero-restriction classification makes \(A_0\) smooth geometrically ruled. Apply the preceding construction to obtain \(A_1\), and repeat whenever the new prime still has numerically trivial restricted \(N\).

At every such step, the classification again makes the new surface smooth geometrically ruled, so (19) applies. Induction gives (1). The surface \(A_j\) has precisely two cofactor boundary sections, with normal Bott residue set

\[
\left\{\frac{j}{j+1},\,\frac{j+2}{j+1}\right\}.
\tag{25}
\]

For \(j=0\), the first residue is zero and that section is a regular point of the normal connection; it is still distinguished as the strong Kupka section. The outgoing residue is \(2\).

The algebraic primes in this sequence are pairwise distinct. If \(A_i=A_j\), their intrinsic cofactor support and normal connection agree. Each has one boundary residue below one and one above one. Equality therefore identifies the below-one values, giving

\[
\frac{i}{i+1}=\frac{j}{j+1},
\]

and hence \(i=j\). This also excludes closing the chain by returning to an earlier surface with the two boundary labels interchanged.

Every zero-restriction member is an orthogonal prime for \(N\). There are at most \(\rho(X)-2\) such primes. Consequently, after at most that many transitions from \(A_0\), the construction must either enter the rational-pullback alternative or produce an invariant prime \(B\) with nonzero restricted \(N\). Infinite continuation by distinct zero-restriction surfaces is impossible.

## The terminal intersection

Let \(B\) be the first prime with nonzero restricted \(N\), and let

\[
g:T\longrightarrow B\hookrightarrow X,\qquad
L=g^*N,\quad M=g^*\mathcal O_X(B).
\]

Let \(C\subset T\) be its distinguished incoming elliptic curve. By (18) and (21),

\[
C^2=0,\qquad
K_T\cdot C=0,\qquad
M\cdot C=0.
\tag{26}
\]

The last equality is ordinary adjunction near the embedded smooth branch: the conductor and resolution locus are disjoint from \(C\). The Kupka derivative and Calabi–Yau adjunction also give \(N|_{g(C)}\simeq\mathcal O_{g(C)}\), so \(L\cdot C=0\).

The class \(L\) is nef and nonzero, with

\[
L^2=N^2\cdot B=0.
\]

The irreducible curve \(C\) is nef because \(C^2=0\). The equality case of the surface Hodge index theorem therefore gives

\[
L\equiv aC,\qquad a>0.
\tag{27}
\]

Projection formula and (26) now yield

\[
N\cdot B^2=L\cdot M=a\,C\cdot M=0,
\tag{28}
\]

proving (2). This argument uses only smoothness near the incoming curve, not global smoothness, normality, or minimality of \(B\).

## Scope

The mechanism uses projectivity exactly at the algebraization step and the finite orthogonal-prime bound. It does not infer unobstructed elliptic deformation merely from a torsion normal bundle or a type III contraction. The classification of arbitrary zero-restriction closures is an essential companion input; without it, the direct argument above only propagates through smooth geometrically ruled members and stops at an unclassified closure.

Under the full residual input, the terminal positive-restriction prime activates the existing numerical-dimension-two/Euler-sign theorem. This note does not independently prove semiampleness of \(N\), produce a fixed-threefold elliptic fibration, or settle a configuration whose compact saddle-node curve contains non-Kupka points.
