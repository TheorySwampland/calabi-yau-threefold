# Reflexive projectivization and its third Segre correction

Status: complete under the stated generator bound. [The reflexive incidence formula](reflexive-incidence-euler-correction.md) supplies that bound for a canonical foliation and applies this calculation to its Euler correction.

Let \(X\) be a smooth integral projective threefold, let \(E\) be a rank-two reflexive sheaf, and put \(F=E^*\). This note computes the projectivization used by the tautological incidence construction. Assume that every stalk of \(F\) needs at most four generators. The three-generator presentation in the original local question is included.

Use the quotient convention

\[
P=\mathbf P_X(F)=\operatorname{Proj}_X\operatorname{Sym}F,
\qquad
\pi:P\longrightarrow X,
\qquad
\xi=c_1(\mathcal O_P(1)).
\]

Thus \(\pi^*F\twoheadrightarrow\mathcal O_P(1)\) is the universal quotient; see [Stacks, §27.21](https://stacks.math.columbia.edu/tag/01OA). Every displayed pushforward below is taken against the fundamental cycle \([P]\). Chern classes of coherent sheaves mean their classes obtained from locally free resolutions.

## Main-component calculation

The sheaf \(F\) is locally free away from finitely many points and has projective dimension at most one. At a nonfree point its minimal presentation is

\[
0\longrightarrow R^r\xrightarrow{A}R^{r+2}\longrightarrow F\longrightarrow0,
\qquad r=1\text{ or }2.
\]

The projectivization is cut out by the \(r\) linear equations \(A^{\mathsf t}U=0\) in the smooth scheme \(\operatorname{Spec}R\times\mathbf P^{r+1}\), of dimension \(r+4\). Each irreducible component of this zero scheme has dimension at least four. Over the locally free locus it is a projective-line bundle and hence has exactly one dominant irreducible component. A component supported over a nonfree point would lie in a fiber of dimension \(r+1\le3\), so no such component exists.

Consequently the zero scheme has dimension four everywhere. Its \(r\) equations form a regular sequence by the Cohen–Macaulay dimension criterion, [Stacks, Lemma 10.104.2](https://stacks.math.columbia.edu/tag/02JN). It is Cohen–Macaulay and generically reduced, hence reduced by the \((S_1)+(R_0)\) criterion, [Stacks, Lemma 28.12.4](https://stacks.math.columbia.edu/tag/033P). Therefore \(P\) is integral and is itself the main component. The larger fibers are contained in that component.

In particular, for

\[
0\longrightarrow R\xrightarrow{(a,b,c)}R^3\longrightarrow F\longrightarrow0,
\qquad (a,b,c)\text{ is }\mathfrak m\text{-primary},
\]

one has

\[
P=V(aU+bV+cW)\subset\operatorname{Spec}R\times\mathbf P^2.
\]

The closed fiber is the whole \(\mathbf P^2\), a codimension-two subvariety of the integral fourfold \(P\). It is not a separate component that can be removed from the fundamental cycle. One can also see integrality directly: a regular local ring is a UFD, \((a,b,c)\) has no nonunit common factor, and the displayed polynomial is primitive and linear. For the UFD statement see [Stacks, Lemma 15.123.2](https://stacks.math.columbia.edu/tag/0AG0).

For a four-generator stalk the exceptional fiber is \(\mathbf P^3\), of codimension one in \(P\), and is likewise not an additional irreducible component of \(P\).

## Pushforward formula

Choose a global locally free resolution

\[
0\longrightarrow A\longrightarrow B\longrightarrow F\longrightarrow0,
\qquad \operatorname{rk}A=r,
\qquad \operatorname{rk}B=r+2.
\]

The integer \(r\) in this global resolution may be larger than two: locally its redundant summands cancel, leaving the minimal presentation just considered. Inside \(q:\mathbf P_X(B)\to X\), the scheme \(P\) is the zero scheme of the regular section of

\[
q^*A^*\otimes\mathcal O_{\mathbf P(B)}(1)
\]

induced by \(A\to B\). If \(i:P\hookrightarrow\mathbf P(B)\) is the inclusion and \(H=c_1(\mathcal O_{\mathbf P(B)}(1))\), its fundamental cycle is therefore

\[
i_*[P]
=c_r(q^*A^*\otimes\mathcal O(1))\cap[\mathbf P(B)]
=\sum_{k=0}^{r}(-1)^kq^*c_k(A)H^{r-k}\cap[\mathbf P(B)].
\tag{1}
\]

This use of the regular-section formula is justified by [Stacks, Lemma 42.44.1](https://stacks.math.columbia.edu/tag/0FA8).

Write \(h_j(B)=[c(B^*)^{-1}]_j\), with \(h_j=0\) for \(j<0\). The projective bundle pushforward and Chern relation give

\[
q_*H^{r+1+j}=h_j(B).
\]

For these conventions see [Stacks, §42.36](https://stacks.math.columbia.edu/tag/02TV) and [§42.37](https://stacks.math.columbia.edu/tag/02TZ). Applying this to (1) gives the following formula in integral Chow:

\[
\boxed{
\pi_*\xi^{j+1}
=\sum_{k=0}^{r}(-1)^kc_k(A)h_{j-k}(B)
=\left[\frac{c(A^*)}{c(B^*)}\right]_j,
\qquad 0\le j\le3.
}
\tag{2}
\]

Equivalently, this is the inverse Chern class of the **derived dual** of \(F\), whose class in \(K^0(X)\) is \([B^*]-[A^*]\). Written in terms of the Chern classes \(f_i=c_i(F)\), formula (2) is

\[
\begin{aligned}
\pi_*\xi&=1,\\
\pi_*\xi^2&=f_1,\\
\pi_*\xi^3&=f_1^2-f_2,\\
\pi_*\xi^4&=f_1^3-2f_1f_2+f_3.
\end{aligned}
\tag{3}
\]

Thus there is no extra correction to the formal inverse \((1-f_1+f_2-f_3)^{-1}\). The correction appears when that formal dual is replaced by the actual coherent dual \(E=F^*\).

## Coherent-dual correction

Set

\[
T=\mathcal E xt^1(F,\mathcal O_X),
\qquad
\tau=\sum_{p\in X}\operatorname{length}_{\mathcal O_{X,p}}(T_p)[p].
\]

The higher Ext sheaves vanish and \(T\) is zero-dimensional, so

\[
[\mathbf R\mathcal H om(F,\mathcal O_X)]=[E]-[T].
\tag{4}
\]

For a finite-length sheaf on a smooth threefold,

\[
c(T)=1+2\tau.
\tag{5}
\]

This identity is integral: filter \(T\) by residue fields, apply the codimension-three regular-embedding calculation to each point, and use Whitney multiplicativity. The required point calculation is [Stacks, Lemma 42.55.3](https://stacks.math.columbia.edu/tag/0FEG), where the coefficient is \((-1)^{3-1}(3-1)!=2\).

Combining (2), (4), and (5) gives

\[
\boxed{
\sum_{j=0}^{3}\pi_*\xi^{j+1}
=\frac{c(T)}{c(E)}
=\frac{1+2\tau}{c(E)}.
}
\tag{6}
\]

The sum is interpreted by codimension. In particular,

\[
\boxed{
\pi_*\xi^4
=-c_1(E)^3+2c_1(E)c_2(E)-c_3(E)+2\tau.
}
\tag{7}
\]

The difference from \([c(E)^{-1}]_3\) is exactly \(+2\tau\), supported on the nonfree locus.

For rank two, \(F\simeq E\otimes\det(E)^{-1}\), so

\[
c_1(F)=-c_1(E),\qquad c_2(F)=c_2(E),\qquad c_3(F)=c_3(E).
\]

Consequently (3) also gives the integral identity

\[
\pi_*\xi^4=-c_1(E)^3+2c_1(E)c_2(E)+c_3(E).
\tag{8}
\]

Comparing (7) and (8) gives \(2c_3(E)=2\tau\) in integral Chow. After taking degree, or in rational Chow, this is the familiar equality \(c_3(E)=\tau\). Twisting a finite-length sheaf does not change its cycle, so the cycle of \(\mathcal E xt^1(E,\mathcal O_X)\) is also \(\tau\).

In the three-generator local presentation, dualizing it gives

\[
T_p\simeq R/(a,b,c),
\qquad
\operatorname{length}(T_p)=\operatorname{length}R/(a,b,c).
\tag{9}
\]

This determines the local coefficient of the correction in (7).

## Anchor section

For an anchor \(\varphi:E\to V\) into a vector bundle, dualization and the universal quotient give

\[
\pi^*V^*\xrightarrow{\pi^*\varphi^*}\pi^*F
\longrightarrow\mathcal O_P(1).
\]

This defines a section \(s_\varphi\) of \(\pi^*V\otimes\mathcal O_P(1)\), including over the nonfree locus. Its zero scheme is exactly

\[
Z(s_\varphi)=\mathbf P_X(\operatorname{coker}\varphi^*).
\tag{10}
\]

Indeed, a quotient line of \(F\) is a zero of the section exactly when it annihilates the image of \(V^*\to F\); this is the universal property of the projectivization of the cokernel. This construction does not require identifying the dual of \(\pi^*F\) with \(\pi^*E\).

For the isolated ideal model

\[
E=\ker\bigl((a,b,c):R^3\to R\bigr),
\qquad
\varphi:E\hookrightarrow R^3,
\]

the regular sequence \((a,b,c)\) gives \(F\simeq\operatorname{coker}(R\xrightarrow{(a,b,c)}R^3)\), and \(\varphi^*:R^3\to F\) is the quotient. The tautological section has homogeneous coordinates \((U,V,W)\), so it is nowhere zero, including on the exceptional \(\mathbf P^2\). Thus this fiber contributes to the Segre calculation without contributing an anchor-zero component.

## Scope

The generator bound is used to prove that the defining section is regular and that \(P\) is its entire main component. Without that bound, exceptional fibers can have dimension at least four, and this argument does not identify the fundamental cycle of the projectivization with the top Chern class in (1). This note supplies no positivity assertion for the horizontal restriction of \(\mathcal O_P(1)\); that is a separate question from the calculation of its pushforward.
