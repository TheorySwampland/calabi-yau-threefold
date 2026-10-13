# A Picard-one Calabi–Yau with an isotrivial elliptic web

Author: Lacia. Date: 2026-10-14. Status: complete construction under the stated smoothness assumptions, not independently reviewed.

## Result

There exist smooth projective threefolds \(X\) with

\[
K_X\simeq\mathcal O_X,\qquad \pi_1(X)=0,\qquad \operatorname{Pic}(X)=\mathbb ZH
\tag{1}
\]

which carry an isotrivial étale web of embedded elliptic curves. The web has six members through a general point, every smooth member has \(j=0\), and its general member \(C\) satisfies

\[
N_{C/X}\simeq\mathcal O_C^{\oplus2},\qquad H\cdot C=3.
\tag{2}
\]

These examples are smooth complete intersections of two cubics in \(\mathbf P^5\). Their primitive numerical data are

\[
H^3=9,\qquad c_2(X)\cdot H=54,\qquad e(X)=-144.
\tag{3}
\]

In particular, isotriviality, trivial normal bundle, and étaleness along the entire general elliptic member do **not** force a finite étale product cover, even under (1). This closes the previously unresolved existence question in the [Galois-cover note](primitive-isotrivial-galois-obstruction.md): its non-Galois alternative is genuinely realized. The construction does not meet the residual condition \(c_2(X)\cdot H=12\), and gives no unbounded sequence of primitive degrees.

## Construction

Choose cubic forms \(G,F\in\mathbf C[x_0,\ldots,x_4]\) such that

\[
Y=\{G=0\}\subset\mathbf P^4,
\qquad
\{F=0\}\subset\mathbf P^4,
\qquad
D=\{G=F=0\}\subset\mathbf P^4
\]

are smooth. A general pair has these properties. An explicit choice is

\[
G=\sum_{i=0}^4x_i^3,
\qquad
F=\sum_{i=0}^4(i+1)x_i^3.
\tag{4}
\]

For (4), dependence of the two gradients at a common zero would force all nonzero coordinates to have the same coefficient \(i+1\). There could then be only one nonzero coordinate, contradicting \(G=0\). Thus the complete intersection \(D\) is smooth as asserted.

Set

\[
X=\{G(x)=0,\quad w^3=F(x)\}\subset\mathbf P^5_{[x_0:\cdots:x_4:w]}.
\tag{5}
\]

Projection to the \(x\)-coordinates defines a finite flat cyclic cover

\[
\pi:X\longrightarrow Y
\]

of degree three, branched along \(D\in|3H_Y|\). The apparent projection center \([0:\cdots:0:1]\) is not on \(X\). Above \(Y\setminus D\) the cover is étale. At a point above \(D\), smoothness follows either from the local model \(w^3=z_1\), or from independence of \(dG\) and \(dF\). Hence \(X\) is smooth.

Adjunction gives \(K_X=\mathcal O_X(3+3-6)=\mathcal O_X\). To apply Lefschetz through smooth intermediate varieties, use the smooth cubic fourfold \(V=\{w^3=F(x)\}\subset\mathbf P^5\), with \(X\subset V\) the smooth ample divisor cut out by \(G\). The Lefschetz theorem twice gives \(\pi_1(X)=0\) and \(H^2(X,\mathbb Z)=\mathbb ZH\), with \(H=\mathcal O_X(1)\) primitive. The Hodge decomposition and exponential sequence then give \(\operatorname{Pic}(X)=\mathbb ZH\).

## Elliptic member

Let \(T=F(Y)\) be the Fano surface of lines on the smooth cubic threefold \(Y\). General lines cover \(Y\) and have normal bundle \(\mathcal O_{\mathbf P^1}^{\oplus2}\). These are the standard first-type lines; see [Clemens–Griffiths, *The intermediate Jacobian of the cubic threefold*](https://math.ucsd.edu/~eizadi/207A-2016/ClemensGriffiths.pdf). The same input and the preservation of the normal bundle under finite pullback are used in [Lazić–Peternell, Theorem 4.7 and Example 4.8](https://ahl.centre-mersenne.org/item/10.5802/ahl.38.pdf).

For a general line \(\ell\subset Y\), its three intersections with \(D\) are distinct. Its scheme-theoretic inverse image is the plane cubic

\[
C_\ell=\pi^{-1}(\ell)
=\{w^3=F|_\ell(u,v)\}\subset\mathbf P^2_{[u:v:w]}.
\tag{6}
\]

The binary cubic on the right has three simple zeros, so (6) is smooth and connected. Alternatively, Riemann–Hurwitz for the degree-three map to \(\ell\) gives

\[
2g(C_\ell)-2=3(-2)+3(3-1)=0.
\]

Every unordered triple of distinct points of \(\mathbf P^1\) is equivalent under \(\operatorname{PGL}_2\). After such a coordinate change and a constant rescaling of \(w\), every curve (6) becomes

\[
E_0=\{w^3=uv(u-v)\}.
\tag{7}
\]

Thus the smooth family is isotrivial. The order-three automorphism \(w\mapsto\zeta_3w\) fixes the three ramification points. Taking one as origin makes it an elliptic-curve automorphism of order three, so \(j(E_0)=0\).

Because \(\pi\) is flat and \(\ell\subset Y\) is regularly embedded, base change of its conormal sheaf gives

\[
N_{C_\ell/X}\simeq
(\pi|_{C_\ell})^*N_{\ell/Y}
\simeq\mathcal O_{C_\ell}^{\oplus2}.
\tag{8}
\]

The curve is a plane cubic in the actual projective embedding (5); hence \(H\cdot C_\ell=3\). In particular these are embedded, rather than merely immersed, members.

## Étale web

Let \(q:U\to T\) be the universal line and \(e:U\to Y\) its evaluation. Along a general line \(q^{-1}(t)\), the normal part of the differential of \(e\) is the evaluation map

\[
H^0(\ell,N_{\ell/Y})\otimes\mathcal O_\ell
\longrightarrow N_{\ell/Y}.
\]

It is an isomorphism when \(N_{\ell/Y}=\mathcal O_\ell^{\oplus2}\). Consequently \(e\) is étale on a neighborhood of the **whole** general line. Forming

\[
\mathcal C=X\times_YU
\]

preserves this property: the evaluation \(\mathcal C\to X\) is étale on a neighborhood of the whole general \(C_\ell\). The projection \(\mathcal C\to T\) is a smooth genus-one family on a dense open subset of \(T\).

Exactly six lines pass through a general point of a smooth cubic threefold. One can see the count by writing the equation around the point: directions in \(\mathbf P(T_yY)=\mathbf P^2\) satisfy one quadratic and one cubic equation, giving six transverse points for general \(y\). For a primary reference see [Gounelas–Kouvidakis, *The Fermat cubic and monodromy of lines*, §5](https://www.math.uoc.gr/~kouvid/Articles/article24.pdf). Each lifted line (6) is connected and contains every point above \(y\). Therefore the elliptic web on \(X\) has degree six.

## Product domination

The genus-one family need not have a section over \(T\). This causes no gap in the product domination. Put \(K=\mathbf C(T)\), and choose a basis of the two-dimensional vector space defining the generic line. Over a finite extension \(K'/K\) of degree at most six, all three zeros of the generic binary cubic are individually defined. A projective coordinate change over \(K'\) transforms it, up to a nonzero scalar, to \(uv(u-v)\). Adjoining one cube root of that scalar requires degree at most three. The resulting extension \(K''/K\), of degree \(m\le18\), therefore identifies the generic curve with the constant curve \(E_0\).

Take a smooth projective model \(S\) of \(K''\). The main component of the base-changed genus-one family is birational to \(E_0\times S\), so the degree-six evaluation yields a dominant rational map

\[
E_0\times S\dashrightarrow X,
\qquad \deg=6m\le108.
\tag{9}
\]

This is a coarse existence bound, not a minimality assertion. The first extension has already supplied ramification-point sections, so no unproved triviality of a genus-one torsor is used.

By the [Galois obstruction](primitive-isotrivial-galois-obstruction.md), (9) is non-Galois and every smooth model of its Galois closure is of general type. Thus a general-type closure and the mixed ramification phenomenon in that note are compatible with an actual isotrivial elliptic web.

## Numerical computation

The normal sequence of (5) gives

\[
c(T_X)=\frac{(1+H)^6}{(1+3H)^2}
=1+6H^2-16H^3.
\tag{10}
\]

Since \(\int_XH^3=3\cdot3=9\), equation (3) follows. Also \(h^{1,1}=1\) and \(e=2(h^{1,1}-h^{2,1})\), so \(h^{2,1}=73\). In particular the primitive \(c_2\)-degree is 54, not 12.

## Literature boundary

The existing splitting results cannot turn this example into a contradiction.

* [Lazić–Peternell, Theorem 6.10](https://ahl.centre-mersenne.org/item/10.5802/ahl.38.pdf), requires the absence of rational curves before obtaining a finite étale cover with an elliptic factor. Their Theorem 6.6 instead forces a uniruled divisor on a Calabi–Yau covered by elliptic curves. A singular ample uniruled divisor is compatible with Picard number one.
* [Hwang, Proposition 6.8 and Proposition 6.9](https://arxiv.org/html/1605.05018#S6), make an étale web of smooth curves on a simply connected Picard-one projective manifold pairwise non-integrable and bracket-generating. The web above meets those hypotheses. In particular, constant elliptic modulus does not imply pairwise integrability of its local foliations.
* [Hwang–Weiss, Theorem 1.1](https://arxiv.org/html/1201.2369), concerns Lagrangian tori in a holomorphic symplectic manifold. The symplectic input cannot be replaced by a three-dimensional volume form. Their Proposition 3.10 concerns covers splitting over an entire general web member; étaleness on one distinguished lift is weaker, because other lifts can ramify.

No claim of a globally nonsingular web or of an étale extension of the product trivialization across the discriminant is made. Indeed, (1) precludes any nontrivial connected finite étale cover, while a product \(E_0\times S\) has infinite fundamental group. The remaining research question must therefore use extra numerical or geometric input, such as the residual primitive \(c_2\)-degree, rather than blanket exclusion of isotrivial elliptic webs.
