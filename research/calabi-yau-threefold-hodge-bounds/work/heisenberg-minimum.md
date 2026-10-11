# Minimum Chern degree on the second Heisenberg quotient

Date: 2026-10-12.

Status: complete explicit construction and proof, recorded for subsequent independent review. This is a new deduction in the exploration, not a theorem asserted by the classification source.

## Result

Let $f:Y\to W=T/G$ be the second Heisenberg quotient resolution, namely row 8 of [Gleißner–Kotonski, Theorem 1.1](https://arxiv.org/pdf/2204.01414), with the notation of [heisenberg-chern.md](heisenberg-chern.md). Then

\[
\boxed{\min_{H\ \mathrm{ample}}c_2(Y)\cdot H
=\min_{H\ \mathrm{very\ ample}}c_2(Y)\cdot H=8.}
\]

There are primitive very ample line bundles of Chern degree eight with unbounded cube. The construction uses an honestly $G$-linearized line bundle representing the primitive invariant polarization on $T$, then a flat twist, dualization, and an ample twist from $W$.

The previous degree-twelve construction remains valid. Its earlier interval for the minimum is superseded by this exact result on this particular threefold. No assertion about the minimum on the other Heisenberg model is made here.

## Numerical input

Use

\[
\zeta=e^{2\pi i/3},\quad R=\mathbf Z[\zeta],\quad
t=\frac{1+2\zeta}{3},\quad
\Lambda=R^3+\mathbf Z(t,t,t)+\mathbf Z(t,-t,0).
\]

Set

\[
e=(1,0,0),\qquad s=t(1,-1,0),\qquad w=t(1,1,1).
\]

Then $\Lambda=Re\oplus Rs\oplus Rw$. The affine generators of the Heisenberg group are

\[
g(z)=Pz+a,\qquad h(z)=Dz+b,\qquad k(z)=\zeta z,
\]

where

\[
P(z_1,z_2,z_3)=(z_3,z_1,z_2),\quad
D=\operatorname{diag}(1,\zeta^2,\zeta),\quad
a=te,\quad b=\frac23(1,1,1).
\]

Write $\Theta$ for the positive primitive generator of $\operatorname{NS}(T)^G$. The integral-lattice calculation in [heisenberg-progression.md](heisenberg-progression.md) proves

\[
\Theta^3=18.
\]

It also proves the following formulas for every integral line bundle $L$ on $Y$. If $L|_{B_i}=\mathcal O_{\mathbf P^2}(d_i)$, and the extension to $T$ of its pullback from $W_{\mathrm{reg}}$ has Chern class $q\Theta$, then $q\in\mathbf Z$ and

\[
L^3=\frac{2q^3-\sum_i d_i^3}{3},\qquad
c_2(Y)\cdot L=2\sum_i d_i.
\tag{1}
\]

These hold without assuming that $L$ is ample. In particular, Calabi–Yau Riemann–Roch gives

\[
\chi(Y,L)=\frac{2q^3-\sum_i d_i^3+3\sum_i d_i}{18}\in\mathbf Z.
\tag{2}
\]

The existence of an invariant Chern class alone does not establish a linearization. The next two sections supply that missing step explicitly.

## Semicharacter

Consider the integral alternating form

\[
E(v,v')=2\sqrt3\operatorname{Im}\!\left(\sum_{j=1}^3\overline{v_j}v'_j\right).
\]

This is three times the product principal Riemann form before the degree-nine isogeny $E_\zeta^3\to T$, and represents $\Theta$. Let

\[
\mathcal H(v,v')=2\sqrt3\sum_{j=1}^3v_j\overline{v'_j}.
\]

Thus $\mathcal H$ is positive Hermitian, linear in its first variable, and $\operatorname{Im}\mathcal H=-E$.

Use the ordered real lattice basis

\[
\mathcal B=(e,\zeta e,s,\zeta s,w,\zeta w).
\]

The matrix of $E$ in this basis is

\[
\begin{pmatrix}
0&3&2&-1&2&-1\\
-3&0&-1&2&-1&2\\
-2&1&0&2&0&0\\
1&-2&-2&0&0&0\\
-2&1&0&0&0&3\\
1&-2&0&0&-3&0
\end{pmatrix}.
\tag{3}
\]

For $n=(n_1,\ldots,n_6)\in\mathbf Z^6$, define the quadratic refinement, with all terms interpreted modulo two,

\[
\begin{aligned}
Q(n)={}&n_1+n_2+n_5+n_6+n_1n_2+n_1n_4+n_1n_6\\
&+n_2n_3+n_2n_5+n_5n_6.
\end{aligned}
\tag{4}
\]

Set $\chi(\sum n_i\mathcal B_i)=(-1)^{Q(n)}$. The bilinear part of (4) is exactly (3) modulo two, so

\[
\chi(\ell+\ell')=\chi(\ell)\chi(\ell')(-1)^{E(\ell,\ell')}
=\chi(\ell)\chi(\ell')e^{\pi i\operatorname{Im}\mathcal H(\ell,\ell')}.
\tag{5}
\]

Thus $\chi$ is an Appell–Humbert semicharacter. Its values on $\mathcal B$ are $(-1,-1,1,1,-1,-1)$.

Here is an explicit verification of its linear invariance. In the coordinates $n$ modulo two, the three linear transformations are

\[
\begin{aligned}
\overline P(n)={}&(n_1+n_3,n_2+n_4,n_1,n_2,n_3+n_5,n_4+n_6),\\
\overline D(n)={}&(n_1+n_4+n_6,n_2+n_3+n_4+n_5+n_6,\\
&\hspace{14mm}n_3+n_4+n_5,n_3+n_6,n_6,n_5+n_6),\\
\overline K(n)={}&(n_2,n_1+n_2,n_4,n_3+n_4,n_6,n_5+n_6).
\end{aligned}
\tag{6}
\]

Substituting these expressions into (4), using $n_i^2=n_i$ in $\mathbf F_2$, gives

\[
Q(\overline Pn)=Q(\overline Dn)=Q(\overline Kn)=Q(n).
\tag{7}
\]

Consequently $\chi(P\ell)=\chi(D\ell)=\chi(\zeta\ell)=\chi(\ell)$ for every lattice vector.

Define the line bundle $\mathcal L$ on $T$ by the factors of automorphy

\[
j_\ell(z)=\chi(\ell)\exp\!\left(\pi\mathcal H(z,\ell)+\frac\pi2\mathcal H(\ell,\ell)\right),
\qquad
(z,v)\sim(z+\ell,j_\ell(z)v).
\tag{8}
\]

Equation (5) proves the cocycle identity. The metric

\[
\lVert(z,v)\rVert^2=e^{-\pi\mathcal H(z,z)}|v|^2
\]

descends and has positive Chern form $i\sqrt3\sum dz_j\wedge d\overline z_j$, whose lattice alternating form is $E$. Thus $c_1(\mathcal L)=\Theta$ and $\mathcal L$ is ample. Since $T$ is projective, the bundle is algebraic. The displayed cocycle and metric construct the required bundle directly and fix its sign and fiber-action conventions.

## Honest Heisenberg linearization

For a unitary linear map $U$ preserving $\Lambda$ and $\chi$, and a vector $c$ with $E(c,\Lambda)\subset\mathbf Z$, define

\[
\widehat F_{U,c}(z,v)=\left(Uz+c,
\exp\!\left(\pi\mathcal H(Uz,c)+\frac\pi2\mathcal H(c,c)\right)v\right).
\tag{9}
\]

This descends to an automorphism of $\mathcal L$ covering $z\mapsto Uz+c$. In fact, compatibility with the lattice identification (8) amounts to

\[
\frac{j_{U\ell}(Uz+c)}{j_\ell(z)}
=\exp\!\left(\pi\mathcal H(U\ell,c)\right),
\]

where the ratio of the two sides before simplification is $\exp(-2\pi iE(c,U\ell))=1$. This uses $\chi(U\ell)=\chi(\ell)$ and the integrality hypothesis.

For the actual translation vectors $a,b$, the values on the ordered basis $\mathcal B$ are

\[
\bigl(E(a,\mathcal B_i)\bigr)=(-2,1,0,1,0,1),\qquad
\bigl(E(b,\mathcal B_i)\bigr)=(0,2,0,0,4,-2).
\tag{10}
\]

Therefore (9) defines lifts $\widehat g=\widehat F_{P,a}$ and $\widehat h=\widehat F_{D,b}$. Linear invariance also gives the canonical lift

\[
\widehat k_0(z,v)=(\zeta z,v).
\]

The substantive obstruction check is whether $\widehat k_0$ commutes with both affine lifts. Put $\ell_c=(\zeta-1)c$. Whenever $\ell_c\in\Lambda$, comparison of (9) with the deck transformation from (8) gives, as automorphisms of $\mathcal L$,

\[
\widehat k_0\widehat F_{U,c}\widehat k_0^{-1}
=\chi(\ell_c)^{-1}e^{\pi iE(c,\ell_c)}\widehat F_{U,c}.
\tag{11}
\]

For completeness, the conjugate on the universal cover is $\widehat F_{U,\zeta c}$. On the other hand, the lattice deck transformation for $\ell_c$, followed by $\widehat F_{U,c}$, differs from $\widehat F_{U,\zeta c}$ by the scalar

\[
\chi(\ell_c)\exp\!\left(\pi\mathcal H(c,\ell_c)+\frac\pi2\mathcal H(\ell_c,\ell_c)\right)
=\chi(\ell_c)e^{-\pi iE(c,\ell_c)},
\]

because $\lVert\zeta c\rVert=\lVert c\rVert$. Deck transformations become the identity on $\mathcal L$, giving (11).

The two relevant rows are

\[
\begin{array}{c|c|c|c}
c&\ell_c&\chi(\ell_c)&E(c,\ell_c)\\\hline
a&\zeta^2e&-1&1\\
b&-2\zeta^2w&1&4.
\end{array}
\tag{12}
\]

Both scalars in (11) are one. Hence $\widehat k_0$ commutes with $\widehat g$ and $\widehat h$.

The automorphisms $\widehat g^3$ and $\widehat h^3$ cover the identity of the compact torus, so each is a nonzero constant scalar. Rescale the two lifts to obtain $\widetilde g^3=\widetilde h^3=1$. Their commutator

\[
\widetilde k=[\widetilde g,\widetilde h]
\]

covers $[g,h]=k$. Consequently $\widetilde k$ differs from $\widehat k_0$ by a constant scalar, and is central. The central-commutator identity now gives

\[
\widetilde k^3=[\widetilde g^3,\widetilde h]=1.
\]

Thus

\[
\widetilde g^3=\widetilde h^3=\widetilde k^3=1,
\qquad[\widetilde g,\widetilde k]=[\widetilde h,\widetilde k]=1,
\qquad[\widetilde g,\widetilde h]=\widetilde k.
\]

These are exactly the presentation relations of $G$. They establish an honest linearization of the positive primitive bundle $\mathcal L$. In particular, the argument checks the obstruction rather than inferring linearizability merely from invariance of its Chern class.

## Flat twist and exceptional degree

The bundle $M$ constructed in [heisenberg-chern.md](heisenberg-chern.md) is honestly $G$-linearized, lies in $\operatorname{Pic}^0(T)[3]$, and has local stabilizer exponents $(0,1,2)$ at the three singular-point orbits. Each

\[
\mathcal L_j=\mathcal L\otimes M^j,\qquad j\in\{0,1,2\},
\]

is therefore a linearized ample bundle with Chern class $\Theta$.

Let $(r_1,r_2,r_3)$ be its local stabilizer exponents, chosen in $\{0,1,2\}$. The descent over $W_{\mathrm{reg}}$ extends to a Cartier line bundle on $Y$. Twisting individually by exceptional divisors makes its degrees exactly $d_i=r_i$: the degree has the same residue as the stabilizer exponent, and $\mathcal O_Y(B_i)|_{B_i}=\mathcal O(-3)$.

Apply (2) to this extension, with $q=1$. If $n_a$ is the number of exponents equal to $a$, its numerator is

\[
2-\sum_i r_i^3+3\sum_i r_i=2+2n_1-2n_2.
\]

Since $-2\le1+n_1-n_2\le4$, divisibility by 18 forces $n_2=n_1+1$. With $n_0+n_1+n_2=3$, the only possibilities are

\[
\{r_1,r_2,r_3\}=\{0,0,2\}\quad\text{or}\quad\{1,2,2\}.
\tag{13}
\]

At a singular-point orbit where $M$ has exponent one, varying $j$ makes the exponent of $\mathcal L_j$ run through all three residues. In particular, for some $j$ it equals one. For that $j$, (13) forces the entire unordered triple to be $(1,2,2)$.

Dualize this chosen $\mathcal L_j$. Its Chern class is $-\Theta$ and its local exponents are $(2,1,1)$. Descend off the exceptional divisor and choose the Cartier extension $H_*$ on $Y$ whose exceptional degrees are exactly

\[
(d_1,d_2,d_3)=(1,1,2),
\]

after relabeling. Formula (1) gives

\[
c_2(Y)\cdot H_*=8,\qquad H_*^3=\frac{-2-10}{3}=-4.
\tag{14}
\]

This argument uses integral Riemann–Roch to select the flat twist and avoids any ambiguity between covariant and contravariant conventions in the holomorphic Lefschetz formula.

## Very ample realization and lower bound

The local resolution is $\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)$ over the third Veronese cone. A line bundle of positive exceptional degree $d$ is relatively very ample there: for $d=1$ use the incidence embedding into the cone times $\mathbf P^2$, and for larger $d$ compose with the degree-$d$ Veronese embedding. The relative embedding argument in [heisenberg-chern.md](heisenberg-chern.md) therefore applies to $H_*$, with degrees $(1,1,2)$.

For any ample Cartier line bundle $A$ on $W$,

\[
H_n=H_*\otimes f^*A^{\otimes n}
\]

is very ample for all sufficiently large $n$. It has $c_2H_n=8$, and is primitive since its intersection with a line in either degree-one exceptional plane equals one.

Write the pullback class of $A$ on $T$ as $3m\Theta$, with $m>0$. The divisibility by three follows from the Cartier calculation in [heisenberg-progression.md](heisenberg-progression.md). The inherited coefficient of $H_n$ is $q_n=3mn-1$, so

\[
H_n^3=\frac{2(3mn-1)^3-10}{3}\longrightarrow\infty.
\tag{15}
\]

Finally, positivity on the three exceptional planes gives $c_2H=2\sum d_i\ge6$ for any ample integral $H$. Equality six would force all three degrees to be one. Formula (1) then forces $q=3m$ and $H^3=18m^3-1$. But

\[
\chi(Y,H)=\frac{18m^3-1}{6}+\frac6{12}=3m^3+\frac13
\]

is not integral. Thus six is impossible, and the evenness of $c_2H$ gives the lower bound eight. Together with (14)–(15), this proves the claimed exact minimum for both ample and very ample integral line bundles.

## Source

* C. Gleißner and J. Kotonski, [*Crystallographic Groups and Calabi–Yau 3-folds of Type III₀*](https://arxiv.org/pdf/2204.01414), Theorem 1.1, row 8, for the precise quotient, integral lattice, and affine group action.
* [heisenberg-chern.md](heisenberg-chern.md), for the previously constructed equivariant flat bundle, local character convention, Chern cycle, and relative embedding.
* [heisenberg-progression.md](heisenberg-progression.md), for the primitive invariant integral class and cubic formula for arbitrary integral line bundles on the resolution.
