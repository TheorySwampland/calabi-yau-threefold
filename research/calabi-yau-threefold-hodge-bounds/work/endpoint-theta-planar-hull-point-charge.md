# Endpoint theta planar hull point charge

Date: 2026-10-23. Status: new local bound for the fixed completed-matrix hull at smooth points of the ample model; pending separate mathematical review. The bound includes original isolated and embedded entry-base points. It does not bound a pullback defect over a singular point of the ample model.

## Result

Retain the completed skew matrix $M$, its entry space $J_0$, and its full entry base

$$
B=V_Z(J_0)\subset\Lambda=\mathbf P(J_0^\perp)
$$

from [the global Pfaffian completion](endpoint-theta-global-pfaffian-completion.md). Let $\mathcal E_M$ be the rank-two reflexive hull of its image on the smooth crepant source. At a point $p\in Z_{\mathrm{sm}}$, identify that source with $Z$ locally and put

$$
\tau_p=\operatorname{length}H^0_{\mathfrak m_p}(\mathcal O_{B,p}).
$$

If the entry ideal has a nonzero linear term at $p$, then

$$
\boxed{\operatorname{length}
\operatorname{Ext}^1_{\mathcal O_{Z,p}}
((\mathcal E_M)_p,\mathcal O_{Z,p})\le\tau_p.}
\tag{1}
$$

In particular the hull is free wherever the entry base is pure of dimension one and has such a linear term. The base curve need not be smooth or reduced.

When $\dim\Lambda\le2$, the required linear term is automatic at every smooth point of $B$. Combining (1) with [the entry-plane scheme classification](endpoint-theta-entry-plane-scheme.md) gives the following bounds in the branch where $B$ has a curve component:

* The case $f=3$ is impossible.
* If $f=2$, then $\Lambda=\mathbf P^2$, and the total point defect of $\mathcal E_M$ over $Z_{\mathrm{sm}}$ is at most four. If the plane curve part has degree two, the bound improves to one; if a nonzero restricted quadric occurs in that subcase, the entire smooth-locus point defect is zero.
* If $f=1$ and $\dim\Lambda\le2$, the same total bound four holds. If $\Lambda$ is a line, the hull is free over every smooth point of $B$.

These are bounds for the fixed hull's local first-extension lengths. They do not automatically bound every exceptional intersection contribution on a resolution, identify a selected four-plane's chirality globally, or control null fibres over $Z_{\mathrm{sing}}$.

## A local determinant lemma

Let $(R,\mathfrak m)$ be a regular local ring of dimension three over $\mathbf C$. Let $E$ be a rank-two reflexive $R$-module with a finite collection of sections $\sigma_1,\ldots,\sigma_N$. Choose a trivialization of $\det E=(\bigwedge^2E)^{**}$, and let

$$
I=(\sigma_i\wedge\sigma_j)_{i,j}\subset R.
$$

Assume $\dim R/I\le1$ and $I\not\subset\mathfrak m^2$. Then

$$
\boxed{\operatorname{length}\operatorname{Ext}^1_R(E,R)
\le\operatorname{length}H^0_{\mathfrak m}(R/I).}
\tag{2}
$$

The assertion is immediate when $E$ is free. Otherwise reflexivity and the Auslander–Buchsbaum formula give a minimal presentation

$$
0\longrightarrow R^q\xrightarrow{D}R^{q+2}
\longrightarrow E\longrightarrow0,
\qquad q\ge1.
\tag{3}
$$

The determinant images of the presentation generators are, up to signs and a common unit, the complementary maximal minors of $D$. This follows by taking determinants of the exact sequence over the fraction field and then extending over the height-one primes, where $E$ is free. Thus

$$
\operatorname{im}\left(\bigwedge^2E\longrightarrow\det E\right)
=I_q(D)\subseteq\mathfrak m^q.
$$

Since $I$ lies in this image and contains an element with nonzero linear term, $q=1$. We may therefore write

$$
E=\operatorname{coker}\left(R\xrightarrow{(h_1,h_2,h_3)}R^3\right).
\tag{4}
$$

The ideal $K_3=(h_1,h_2,h_3)$ is $\mathfrak m$-primary: a reflexive module on a regular three-dimensional local scheme is free at every nonmaximal prime. In particular the three entries form a regular sequence. Dualizing (4) gives

$$
\operatorname{Ext}^1_R(E,R)=R/K_3.
\tag{5}
$$

Lift the given sections to a $3\times N$ matrix $C$ over $R$. Their determinants are contractions of $(h_1,h_2,h_3)$ with the $2\times2$ minors of $C$. If $C\bmod\mathfrak m$ had rank at most one, all those minors would lie in $\mathfrak m$, giving $I\subset\mathfrak m^2$. Thus the residue rank is two or three.

If it is three, the lifted columns generate $R^3$ and the given sections generate $E$. Consequently $I=K_3$, and (2) is an equality.

If the residue rank is two, invertible changes of the free presentation and of the given section generators put the lifted columns in the form

$$
e_1,\ e_2,\ c_3e_3,\ldots,c_Ne_3,
\qquad c_i\in\mathfrak m.
$$

Writing $L=(c_3,\ldots,c_N)$, the determinant ideal becomes

$$
I=(h_3,h_1L,h_2L).
\tag{6}
$$

All generators in the last two summands have order at least two. Therefore $h_3$ is a regular parameter; put $x=h_3$ and $S=R/(x)$. The ideal

$$
K=(\overline h_1,\overline h_2)\subset S
$$

is primary to the maximal ideal of the regular local surface $S$. The image $\overline L$ is nonzero, since otherwise $I=(x)$ would have a divisorial zero locus. Factor its common height-one part in the factorial ring $S$:

$$
\overline L=aJ,
$$

where $a\ne0$ and $J$ is either the unit ideal or primary to the maximal ideal. Then

$$
R/I=S/(aKJ),\qquad
\operatorname{length}\operatorname{Ext}^1_R(E,R)
=\operatorname{length}S/K.
\tag{7}
$$

If $a$ is a unit, the whole quotient is zero-dimensional. Otherwise the exact sequence

$$
0\longrightarrow S/KJ\xrightarrow{\cdot a}S/(aKJ)
\longrightarrow S/(a)\longrightarrow0
$$

identifies $S/KJ$ with the maximal zero-dimensional submodule, because the hypersurface ring $S/(a)$ has depth one. In both cases

$$
\operatorname{length}H^0_{\mathfrak m}(R/I)
=\operatorname{length}S/KJ
\ge\operatorname{length}S/K.
$$

Together with (7), this proves (2). The proof allows an arbitrary number of canonical sections; it does not depend on a choice of four of them.

## Applying the determinant lemma to the completed matrix

The fixed entry ideal is the determinant ideal of the completed matrix's canonical column sections in its rank-two image hull, up to a unit. Here is the local scalar check.

Over the fraction field a rank-two skew matrix is a decomposable bivector. Its column wedges are proportional to its entries. At a height-one prime the entry ideal is the unit ideal, because the full entry base has dimension at most one. A unit entry gives a free rank-two direct summand, and the proportionality factor is a unit there. The reflexive hull is the saturated image in codimension one. Since a regular local ring is factorial, the scalar has valuation zero at every height-one prime and is a unit of $R$. Hence the determinant ideal used in (2) is precisely the full entry ideal.

This is a local identification for the intrinsic completed-matrix hull. It does not require a globally compatible choice of chirality for all four-plane restrictions.

If $p\in Z_{\mathrm{sm}}\cap\Lambda$ and $\dim\Lambda\le2$, not every defining linear form of $\Lambda$ can have zero differential on $T_pZ$. Such vanishing would imply

$$
T_pZ\subseteq T_p\Lambda,
$$

contrary to $\dim T_pZ=3>\dim\Lambda$. Thus the entry ideal has a nonzero linear term. The local determinant lemma proves (1) throughout this smooth locus.

In the plane classification, write the restricted homogeneous ideal as $P\cdot J$, with $P$ its common curve factor, and put $\Sigma=\operatorname{Proj}(S/J)$. The exact sequence

$$
0\longrightarrow\mathcal O_\Sigma(-\deg P)
\longrightarrow\mathcal O_B
\longrightarrow\mathcal O_{V(P)}\longrightarrow0
$$

identifies $\mathcal O_\Sigma(-\deg P)$ with the maximal zero-dimensional subsheaf. Therefore summing (1) over the smooth points gives

$$
\sum_{p\in B\cap Z_{\mathrm{sm}}}
\operatorname{length}\operatorname{Ext}^1((\mathcal E_M)_p,\mathcal O_{Z,p})
\le\operatorname{length}\Sigma.
\tag{8}
$$

The companion note bounds this length by four for a line curve part, and by one for a conic curve part. If $\Sigma$ is empty, all the indicated local hulls are free.

## The remaining space and null locus

The positive-dimensional $f=1$ case can still have $\Lambda=\mathbf P^3$. Its curve cycle is one reduced line, and the companion note bounds the entire intrinsic isolated and embedded part by twenty. Inequality (1) applies at every smooth point where the entry ideal has a linear term, giving total point defect at most twenty on that locus.

A smooth point not covered by this argument must satisfy $T_pZ=T_p\Lambda$ and must lie in the finite isolated or embedded part: at a pure line point the local base ideal is generated by two regular parameters. The argument does not bound the first-extension length at those remaining tangent points.

Finally, the classification concerns the scheme $B\subset Z$. Above a singular point of $Z$, its pullback entry ideal on $X$ can acquire null curves and additional point structure. Neither the plane embedding dimension nor the intrinsic length of $\Sigma$ is substituted for a bound on that pullback structure. The growing zero-dimensional-entry-base branch is also outside the result here.
