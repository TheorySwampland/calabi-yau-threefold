# Pentagon cubic completion invariant

Research date: 2026-10-13. The smooth fibre of [anticanonical-pentagon-completion.md](anticanonical-pentagon-completion.md) has

\[
(h^{1,1},h^{2,1})=(6,48),\qquad e=-84.
\tag{1}
\]

It admits a very ample integral divisor $J$ with

\[
J^3=99,\qquad c_2\cdot J=114.
\tag{2}
\]

Thus the completed interface gives a concrete strict Calabi–Yau example of Hodge sum $54$. The computation does not produce growth or the proposed charge-twelve model. These are new deductions, pending independent review.

## Intersection calculation

Retain the quotient convention and notation

\[
S=\operatorname{Bl}_4\mathbb P^2,\quad
A=H-E_2,\quad B=2H-E_1-E_3-E_4,\quad
C=A+B=-K_S,
\]

\[
\pi:W=\mathbb P_S(\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B))\longrightarrow S,
\qquad \xi=c_1\mathcal O_W(1).
\]

The four points are in del Pezzo position. Divisors from $S$ are written without pullback symbols. Direct intersection on the blowup gives

\[
A^2=0,\quad B^2=1,\quad AB=2,\quad C^2=5,\quad c_2(S)=7.
\tag{3}
\]

The projective-bundle relation and pushforward formula are

\[
\xi(\xi-A)(\xi-B)=0,\qquad
\pi_*\xi^2=1,\quad \pi_*\xi^3=C,\quad
\pi_*\xi^4=C^2-AB=3.
\tag{4}
\]

The relative Euler sequence, followed by the tangent sequence for $\pi$, yields

\[
\begin{aligned}
c_1(W)&=3\xi,\\
c_2(W)&=3\xi^2+C\xi+c_2(S)-C^2+AB
       =3\xi^2+C\xi+4[\mathrm{pt}],\\
c_3(W)&=3C\xi^2+(3c_2(S)-2C^2)\xi
       =3C\xi^2+11[\mathrm{pt}]\xi.
\end{aligned}
\tag{5}
\]

Here an expression such as $C^2=5$ denotes its degree on $S$; the corresponding codimension-two class is understood in (4)–(5).

Let $X\in|3\xi|=|-K_W|$ be smooth. Adjunction gives

\[
c_2(X)=c_2(W)|_X,\qquad
c_3(X)=(c_3(W)-3\xi c_2(W))|_X.
\]

Consequently

\[
\begin{aligned}
e(X)
&=\int_W\bigl(3\xi c_3(W)-9\xi^2c_2(W)\bigr)\\
&=3C^2-9AB-27(C^2-AB)\\
&=-24C^2+18AB=-84.
\end{aligned}
\tag{6}
\]

The construction note proves that $X$ is connected with $K_X\simeq\mathcal O_X$ and $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$. It remains to compute its second Betti number; ordinary ample Lefschetz cannot be used directly for $3\xi$.

## Semismall morphism

The morphism $\beta:S\to\mathbb P^2$ defined by $B$ contracts the four disjoint curves

\[
F_1=E_2,\qquad F_2=L_{13},\qquad F_3=L_{14},\qquad F_4=L_{34}.
\]

They give the second plane presentation of the same degree-five del Pezzo surface. In this presentation

\[
A=2B-F_1-F_2-F_3-F_4.
\tag{7}
\]

Thus $|A|$ is the pencil of conics through the four images of the $F_i$. Choose generators $q_0,q_1$ of this pencil. Their base scheme consists of four transverse points. The blowup of that base ideal is the graph of the pencil, so the joint morphism defined by $A$ and $B$ embeds $S$ as the smooth bidegree-$(1,2)$ surface

\[
a_0q_0(b_0,b_1,b_2)+a_1q_1(b_0,b_1,b_2)=0
\quad\text{in }\mathbb P^1_a\times\mathbb P^2_b,
\tag{8}
\]

after an invertible change of the two pencil coordinates.

Since $h^0(A)=2$ and $h^0(B)=3$, the six sections of $\mathcal O\oplus\mathcal O(A)\oplus\mathcal O(B)$ define

\[
\varphi:W\longrightarrow\mathbb P^5_{[u,a_0,a_1,b_0,b_1,b_2]}.
\]

Its image is the cubic fourfold

\[
Z=\{a_0q_0(b)+a_1q_1(b)=0\}.
\tag{9}
\]

Indeed, on the locus with both $a$ and $b$ nonzero, their projective ratios recover the unique point of (8), while $[u,a,b]$ then recovers the quotient of the bundle fibre. This proves generic injectivity and identifies the image by closure.

The same description gives every positive-dimensional fibre:

* Over $p=[1,0,0,0,0,0]$, the fibre is the quotient-$\mathcal O$ section, isomorphic to $S$, of dimension two.
* Over the plane $\Pi=\{b=0\}$ away from $p$, the fibre is a fibre of $S\to\mathbb P^1$ defined by $A$, of dimension one. Reducible members of the conic pencil still have dimension one.
* When $a=0$ and $b\ne0$, the fibre is a fibre of $\beta$. It has dimension one precisely over the four lines joining $p$ to the four base points $[0,0,b]$; elsewhere it is a point.
* When $a\ne0$ and $b\ne0$, the fibre is a point by (8).

Therefore the locus with fibre dimension at least one has dimension two, and the locus with fibre dimension at least two is one point. Since $\dim W=4$, the inequalities

\[
\dim\{z:\dim\varphi^{-1}(z)\ge k\}+2k\le4
\]

hold for every $k\ge1$. Thus $\varphi$ is semismall and $\xi$ is a lef line bundle. Positive powers remain lef by Remark 2.1.4 of de Cataldo–Migliorini. Their Proposition 2.1.5 gives weak Lefschetz for a smooth divisor of a lef line bundle: restriction is an isomorphism in degrees below the dimension of the divisor. [Primary source: de Cataldo–Migliorini, *The Hard Lefschetz Theorem and the topology of semismall maps*, §2.1](https://www.numdam.org/item/ASENS_2002_4_35_5_759_0/).

Applied to $X\in|3\xi|$, this proves

\[
H^2(W,\mathbb Q)\xrightarrow{\sim}H^2(X,\mathbb Q).
\tag{10}
\]

The projective-bundle formula gives $b_2(W)=b_2(S)+1=6$. Since $h^{2,0}(X)=0$, equations (6) and (10) imply

\[
h^{1,1}(X)=6,\qquad
h^{2,1}(X)=h^{1,1}(X)-\frac{e(X)}2=48.
\]

This proof applies to every smooth divisor in $|3\xi|$; it does not require a surjectivity claim for the multiplication map from cubic polynomials in the six tautological sections.

## Very ample polarization

Set $J=(\xi+C)|_X$. The degree-five del Pezzo anticanonical divisor $C$ is very ample. Global generation of the rank-three bundle gives a closed immersion $W\hookrightarrow S\times\mathbb P^5$ whose second coordinate is $\varphi$. Embedding $S$ by $C$ and applying the Segre embedding shows that $\xi+C$ is very ample on $W$, hence that $J$ is very ample on $X$.

Using (4) and (5),

\[
\begin{aligned}
J^3
&=3\int_W\xi(\xi+C)^3
=3(7C^2-AB)=99,\\
c_2(X)\cdot J
&=3\int_W\xi(\xi+C)c_2(W)
=3(7C^2-2AB+c_2(S))=114.
\end{aligned}
\tag{11}
\]

For the ample extension $\mathcal H_m$ constructed in the completion note with $L=\xi+C$, the general fibre polarization is $mJ$. Its total logarithmic Chern charge is therefore exactly $114m$, and its degree is $99m^3$. The existence proof chooses some sufficiently large fixed $m$; it does not show that $J$ itself extends amply across the resolved central fibre.

## Research consequence

The nonaligned pentagon interface now has both a global projective semistable realization and explicitly bounded smooth-fibre topology. The resulting threefold is genus-one fibered over $S$, so it lies in the already bounded fibered class. Any proposed unbounded construction must add a mechanism beyond this fixed cubic bundle and its sequential resolution. In particular, finite-order boundary transport alone has not produced growing Hodge numbers or the previously desired mapping-torus exterior.
