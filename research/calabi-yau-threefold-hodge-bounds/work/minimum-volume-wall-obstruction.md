# A numerical minimum does not bound the Wall rank

Date: 2026-10-25. Status: new explicit obstruction to a numerical route, pending separate mathematical review. The full numerical minimum-volume condition is compatible with fixed positive second-Chern degree, zero Euler characteristic, and arbitrarily large rank. The minimum class below is primitive and lies in the interior of the designated cone. This strengthens the earlier fixed-Chern lattice obstruction, whose distinguished fixed-Chern class was not the minimum cube.

No projective Calabi–Yau threefold or geometric movable cone is constructed. Wall realization gives smooth almost-complex manifolds only. A separate graded-algebra construction checks the same Hilbert polynomial; it is not asserted to be the section ring of those manifolds.

## Result

For every odd integer $r\ge3$, there are an integral lattice $\Lambda_r$ of rank $r$, an integral symmetric cubic form $\mu_r$, a closed rational simplicial cone $\mathcal C_r$, a primitive interior class $H_r$, and an integral functional $\gamma_r$, with the following properties:

$$
\boxed{
H_r^3=6r,
\qquad \gamma_r(H_r)=12,
\qquad
H_r=\operatorname*{argmin}_{0\ne D\in\Lambda_r\cap\mathcal C_r}D^3.
}
\tag{1}
$$

The minimizer is unique. Every nonzero class in the entire closed cone has positive cube, including every boundary class. All triple intersections of nonzero cone classes are positive, and each divisor intersection form has signature $(1,r-1)$. The exact mixed minimum also holds:

$$
H_r^2D\ge H_r^3
\qquad(0\ne D\in\Lambda_r\cap\mathcal C_r).
\tag{2}
$$

All Riemann–Roch and Wall congruences hold. These data are realized by simply connected smooth spin six-manifolds with an $SU(3)$ structure and

$$
b_2=r,\qquad b_3=2r+2,\qquad
c_1=0,\quad c_2=\gamma_r,\quad c_3=0.
\tag{3}
$$

In particular, their formal Calabi–Yau Hodge diamond has $h^{1,1}=h^{2,1}=r$. Their distinguished polarization data lie far inside the remaining low-Chern numerical range:

$$
\frac{c_2H_r}{H_r^3}=\frac2r\longrightarrow0,
\qquad
J=\frac{c_2H_r-2H_r^3}{4}=3-3r,
\qquad
c_2H_r\le H_r^3+48.
\tag{4}
$$

Thus the numerical minimum, primitivity, divisor Hodge signature, Wall smooth realization, and fixed Chern and Euler values do not by themselves produce a rank or Hodge-sum bound.

## Lattice and cubic

Let $e_1,\ldots,e_r$ be the standard basis of $\mathbf R^r$, and put

$$
H=\frac1{2r}(e_1+\cdots+e_r),
\qquad
\Lambda=\mathbf Z^r+\mathbf ZH,
\qquad
\mathcal C=\mathbf R_{\ge0}^r.
\tag{5}
$$

The vectors $H,e_1,\ldots,e_{r-1}$ form a lattice basis. In particular $H$ is primitive and interior. The coordinate rays are primitive as well, and their ray lattice has index $2r$ in $\Lambda$.

Define

$$
S(x)=\sum_i x_i,
\qquad \sigma(x)=2S(x),
\qquad
Q(x,y)=r\sum_i x_i y_i-S(x)S(y).
\tag{6}
$$

The functional $\sigma$ is primitive integral, since $\sigma(H)=1$ and $\sigma(e_i)=2$. The form $Q$ is integral on $\Lambda$: it satisfies

$$
Q(H,x)=0,
\qquad Q(e_i,e_j)=r\delta_{ij}-1.
$$

Because $r$ is odd, $Q(x,x)$ is even for every lattice class. On the real vector space, $Q$ is positive semidefinite with kernel $\mathbf RH$, and is positive definite on $\ker\sigma$.

Set

$$
\begin{aligned}
\mu(x,y,z)
={}&6r\,\sigma(x)\sigma(y)\sigma(z)\\
&-\sigma(x)Q(y,z)-\sigma(y)Q(x,z)-\sigma(z)Q(x,y),\\
\gamma(x)={}&12\sigma(x).
\end{aligned}
\tag{7}
$$

These are integral. Write $F(x)=\mu(x,x,x)$, so

$$
F(x)=6r\sigma(x)^3-3\sigma(x)Q(x,x).
\tag{8}
$$

The Chern functional is strictly positive on every nonzero cone class.

## Exact minimum and Hodge signature

The coordinate triple intersections are

$$
\begin{aligned}
\mu(e_i,e_i,e_i)&=42r+6,\\
\mu(e_i,e_i,e_j)&=46r+6\quad(i\ne j),\\
\mu(e_i,e_j,e_k)&=48r+6\quad(i,j,k\text{ distinct}).
\end{aligned}
\tag{9}
$$

They are all positive. Consequently mixed intersections are strictly positive on nonzero cone classes, and $F$ is strictly increasing under a nonzero coordinatewise increase inside the cone.

Every lattice point has a unique expression

$$
D=z+tH,
\qquad z\in\mathbf Z^r,
\qquad 0\le t<2r.
$$

If $D\in\mathcal C\setminus\{0\}$ and $t=0$, then $D\ge e_i$ for some $i$, and $F(D)\ge42r+6$. If $t>0$, all $z_i\ge0$, so $D\ge tH$ and

$$
F(D)\ge t^3F(H)=6rt^3.
$$

Equality with $6r$ occurs only for $t=1$ and $z=0$. This proves the unique minimum in (1). It also proves that $H$ is indecomposable in the nonzero integral cone monoid: there is no $D$ with $0<D<H$ coordinatewise.

Since $Q(H,-)=0$ and $\sigma(H)=1$,

$$
H^2D=6r\sigma(D)\ge6r,
$$

which proves (2).

For any nonzero $A\in\mathcal C$ and nonzero $z\in\ker\sigma$,

$$
\mu(A,z,z)=-\sigma(A)Q(z,z)<0.
\tag{10}
$$

Thus the divisor form is negative definite on a hyperplane, while $\mu(A,A,A)>0$. It has signature $(1,r-1)$. In particular it is negative definite on the actual primitive hyperplane $\{z:A^2z=0\}$. The argument also applies at every nonzero boundary point of the cone.

## Riemann–Roch and smooth realization

Equation (8) gives

$$
\frac{F(D)}6+\frac{\gamma(D)}{12}
=r\sigma(D)^3-\frac{\sigma(D)Q(D,D)}2+\sigma(D)\in\mathbf Z.
\tag{11}
$$

This verifies Riemann–Roch on every lattice class, not just cone classes. In particular,

$$
P_H(m)=\frac{H^3}{6}m^3+\frac{\gamma(H)}{12}m
=rm^3+m.
\tag{12}
$$

For Wall realization, take $p_1=-2\gamma=-24\sigma$. The two required congruences are

$$
\mu(x,x,y)\equiv\mu(x,y,y)\pmod2,
\qquad
4F(D)\equiv p_1(D)\pmod{24}.
\tag{13}
$$

Both mixed terms in the first congruence are even: use (7) and the evenness of $Q(x,x)$. The second congruence is precisely (11). Apply the Wall realization criterion in [the earlier cubic-lattice note](cubic-lattice-obstruction.md#smooth-topological-realization), now with $b_3=2r+2$. It produces a simply connected smooth spin six-manifold with torsion-free cohomology and the specified cup products and $p_1$.

Its Euler characteristic is $2+2r-b_3=0$. As in the cited note, the associated $S^7$ bundle of a spin six-manifold has a section by dimension, giving an $SU(3)$ reduction. This supplies an almost-complex structure with $c_1=0$, $c_2=-p_1/2=\gamma$, and $c_3=e=0$, proving (3).

The divisor classes can all be assigned Hodge type $(1,1)$, and the degree-three symplectic space admits the formal polarized Hodge dimensions $(1,r,r,1)$. Nothing here supplies an integrable complex structure or a Kähler form. In particular, the designated cone has not been realized as a nef or movable cone. This is the precise missing geometric input.

## The matching Gorenstein Hilbert series

For every odd $r\ge15$, the same polynomial (12) is compatible with an actual standard graded Gorenstein algebra of dimension four and $a$-invariant zero. The construction below verifies more than individual Macaulay inequalities, but the algebra is nonreduced and is not a Calabi–Yau section ring.

Set $n=r-3$ and $M=4n+16$. Since $n\ge11$,

$$
M\le\binom{n+1}{2}.
$$

Choose linear forms $\ell_1,\ldots,\ell_M$ in $n$ variables that span the linear space and whose squares are linearly independent. Such a choice is explicit: start with all coordinate forms and add $M-n$ distinct forms $x_i+x_j$. Each added square has a distinct cross term, and there are enough pairs because $3n+16\le\binom n2$.

Let $G=\sum_j\ell_j^4$ and take its apolar algebra

$$
A_G=\mathbf C[\partial_1,\ldots,\partial_n]/\operatorname{Ann}(G).
$$

Differentiation gives perfect pairings in complementary degrees adding to four, so this is Artinian Gorenstein of socle degree four. Its middle catalecticant is

$$
q\longmapsto12\sum_j q(\ell_j)\ell_j^2.
$$

Square independence makes the quadratic evaluation map onto $\mathbf C^M$ surjective and the subsequent map to the span of the squares injective. Thus its rank is $M$. The cubes are independent as well: differentiate a putative relation in a direction nonzero on all $\ell_j$ and use square independence. Hence no nonzero first derivative annihilates $G$, and

$$
\operatorname{Hilb}(A_G)=(1,n,M,n,1).
$$

The polynomial extension $R=A_G[z_1,z_2,z_3,z_4]$ consequently has

$$
\begin{aligned}
\operatorname{Hilb}_R(t)
&=\frac{1+(r-3)t+(4r+4)t^2+(r-3)t^3+t^4}{(1-t)^4}\\
&=1+\sum_{m\ge1}(rm^3+m)t^m.
\end{aligned}
\tag{14}
$$

It has multiplicity $6r$ and $a(R)=0$. Thus the fixed-Chern polynomial (12) passes the standard graded Gorenstein Hilbert-series test at arbitrarily large codimension. Its nilpotents are explicit; no reducedness, normality, domain property, or smoothing is inferred. This graded algebra and the Wall manifold are separate realizations of compatible formal data.

## What the obstruction rules out

The [earlier Euler bounds](fixed-chern.md) permit $c_3=0$ at the fixed pairing twelve, so they do not remove this family. The usual smooth-section numerical formulas would give

$$
K_S^2=6r,\qquad p_g(S)=r,\qquad q(S)=0,
\qquad h^{1,1}(S)=4r+10.
$$

The weak Lefschetz rank inequality $r\le4r+10$ and the standard canonical-surface Chern inequalities remain compatible. No such section is constructed on the Wall manifold; these formulas state why the numerical section bounds alone supply no contradiction.

The new point relative to [the previous cubic obstruction](cubic-lattice-obstruction.md) is the unique primitive interior minimum over the whole closed cone, together with the exact mixed minimum. Minimum volume does not numerically bound the cone index: here that index is $2r$. To obtain the original projective Hodge bound, one still needs actual algebraic geometry that cannot be replaced by these lattice, Hilbert, or formal Hodge conditions. This note proves no Calabi–Yau counterexample and leaves the lower-Chern research problem open.

The new [parameterized moving-volume bound](canonical-moving-volume-bound.md) does not numerically contradict this obstruction: its volume grows linearly with $r$, while $-J=3r-3$, so a bound quadratic in the negative gap remains compatible. The [all-Chern normal-section theorem](all-chern-canonical-section-normality.md) concerns actual projective Calabi–Yau selectors and cannot be applied to the almost-complex manifolds constructed here.
