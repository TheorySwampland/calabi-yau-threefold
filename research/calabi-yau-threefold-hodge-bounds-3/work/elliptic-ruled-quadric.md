# Quadratic normal data and the raw exceptional plane

Date: 2026-11-01. Sixth-batch deduction from `bdfb79b`. Normality of the raw first image along its exceptional plane forces two independent quadratic point jets and excludes the doubled two-torsion and indecomposable normal types. The resulting quadratic system on the exceptional ruled surface has a smooth general member except for one explicitly retained order-four pencil. This is actual point-map and ruled-surface geometry; it does not assert that the raw first image is normal in general. New deductions await separate mathematical review.

## Actual setup

Retain the smooth elliptic witness $C\subset X$ through the reduced complete base point $p$, with

$$
L=H|_C=\mathcal O_C(p),\qquad
N=N_{C/X}\text{ semistable of degree zero},\qquad
\det N=\mathcal O_C,\qquad H^0(N)=H^1(N)=0.
$$

Use the ordinary graph $G=\operatorname{Bl}_{B_0}X$, its small morphism $b:G\to Y$ to the normalized first image, and the finite normalization $\nu:Y\to Y_0$ of the raw first image. The exceptional plane $E_p\simeq\mathbf P^2$ maps linearly to $\Pi_p\subset Y_0$. The positive-dimensional fibres of $b$ have finitely many images.

The [first-neighborhood identity](elliptic-plane-projection.md) gives

$$
U_2=H^0(X,HI_C^2)=H^0(X,H\mathfrak m_p^2),
\qquad\dim U_2=r-3.
$$

Its actual quadratic normal map is

$$
\mu:U_2\longrightarrow V_2:=H^0(C,L\otimes\operatorname{Sym}^2N^*),
\qquad\dim V_2=3.
\tag{1}
$$

Let $J_2$ be its evaluation image at $p$. It is exactly the quadratic point-jet space of $U_2$. In local coordinates $(t,x,y)$ with $C=(x=y=0)$, these jets are binary quadratics in $x,y$, without a $t$ term.

## A common quadratic zero forces a nonnormal line

Choose three complete sections with independent linear terms $t,x,y$, and extend them to a basis using $U_2$. On the ordinary point blowup, divide by a local exceptional equation $e$. The three chosen sections give the two coordinates along $E_p$, while the remaining first-map coordinates have the form

$$
e\,q(x/e,y/e)+O(e^2),\qquad q\in J_2,
$$

in the corresponding homogeneous chart. Thus the transverse differential of the raw first map, modulo the tangent plane of $\Pi_p$, is the evaluation of the quadratics in $J_2$.

**Lemma.** Suppose every quadratic in $J_2$ vanishes at a nonzero normal direction $[a:b]\in\mathbf P(N_p)$. Then the entire projective line

$$
\ell_{a,b}=\{[t:x:y]\in E_p:[x:y]=[a:b]\}\cup\{[1:0:0]\}
\tag{2}
$$

maps into the nonnormal locus of $Y_0$.

**Proof.** The transverse differential has rank zero on this line, so the full raw-map differential has rank two there. At a general point of the line, $b$ is an isomorphism because its exceptional images are finite. If $Y_0$ were normal at the corresponding raw point, its normalization would also be an isomorphism there. The raw map would then be an isomorphism to its image followed by a closed immersion, and its differential would have rank three. This contradiction puts a dense open subset of the line in the nonnormal locus. That locus is closed, so it contains the whole line. $\square$

In particular, a single extra first-image fibre through $p$, transverse to $C$, forces such a line: its source curve lies in the base of $U_2$, so its tangent direction annihilates every quadratic point jet. The line joins its tangent point on $E_p$ to the tangent point of $C$. This is a statement about the raw image, not the normal target $Y$.

## Normality excludes two normal-bundle types

Assume the nonnormal locus of $Y_0$ meets $\Pi_p$ in dimension at most zero. The preceding lemma then says that the binary quadratics $J_2$ have no common zero on $\mathbf P(N_p)$.

The inherited acyclic normal-bundle classification has three possibilities. The doubled type $N=P^{\oplus2}$, with nontrivial two-torsion $P$, has $\operatorname{Sym}^2N^*\simeq\mathcal O_C^{\oplus3}$. All its $L$-twisted sections vanish at $p$, so $J_2=0$. It is excluded.

For the indecomposable type $N=\mathscr F_2\otimes P$, with nontrivial two-torsion $P$, the quotient $\mathscr F_2\twoheadrightarrow\mathcal O_C$ induces

$$
L\otimes\operatorname{Sym}^2N^*\twoheadrightarrow L.
$$

Every global section of the quotient vanishes at $p$. Hence all evaluated quadratics vanish on the fixed normal direction dual to that quotient. They have a common zero and are excluded as well. This argument only uses the actual unipotent filtration; it does not assume a splitting of $\mathscr F_2$.

Consequently

$$
\boxed{N=P\oplus P^{-1},\qquad P\ne\mathcal O_C,qquad P^2\ne\mathcal O_C.}
\tag{3}
$$

Choose generators

$$
a\in H^0(LP^{-2}),\qquad \sigma\in H^0(L),\qquad
c\in H^0(LP^2).
$$

Their corresponding quadratic sections form a basis

$$
A=a x^2,\qquad B=\sigma xy,\qquad D=c y^2
\tag{4}
$$

of $V_2$. The sections $a,c$ are nonzero at $p$, whereas $\sigma(p)=0$. Thus $J_2\subset\langle x^2,y^2\rangle$. A space of dimension at most one has a common zero over $\mathbf C$. The lemma therefore gives

$$
\boxed{J_2=\langle x^2,y^2\rangle,qquad
\dim\operatorname{im}\mu\in\{2,3\}.}
\tag{5}
$$

This conclusion does not assert surjectivity of $\mu$. If its image has dimension two, it is necessarily the graph pencil

$$
\operatorname{im}\mu=
\langle A+\lambda B,\ D+\eta B\rangle
\tag{6}
$$

for constants $\lambda,\eta$ after scaling the basis in (4).

## General quadratic members on the ruled exceptional surface

Now blow up the curve $C$, with exceptional ruled surface $E=\mathbf P_C(N^*)$. The restrictions to $E$ of the strict second-subtraction system are precisely the sections in $\operatorname{im}\mu$ of

$$
\mathcal O_E(2)\otimes\pi_E^*L.
\tag{7}
$$

Let $q_+$ and $q_-$ be the zero points of $a$ and $c$, respectively. Both are different from $p$. If $\operatorname{im}\mu=V_2$, the base of (7) consists of the two points $(q_+,[1:0])$ and $(q_-,[0:1])$. At each point, one diagonal coefficient has a simple derivative along the base curve. Hence a general member is smooth there; Bertini gives smoothness elsewhere.

For the graph pencil (6), its generators in local frames are

$$
x(a x+\lambda\sigma y),\qquad
y(c y+\eta\sigma x).
\tag{8}
$$

At a common zero with $xy\ne0$ and $a,c\ne0$, their fibre derivatives cannot both vanish. Such points lie over the zero divisor of

$$
ac-\lambda\eta\sigma^2\in H^0(C,L^2),
\tag{9}
$$

which is nonzero because its value at $p$ is $a(p)c(p)\ne0$. At the axis points, the simple base derivative of $a$ or $c$ is available. If one of $a,c$ vanishes at an additional common zero with $xy\ne0$, the other polynomial in (8) has a simple fibre zero, unless both diagonal sections vanish there and $\lambda=\eta=0$.

Thus the pencil has only finitely many base points and admits a section with nonzero differential at each of them, except in the following precise case:

$$
\boxed{P\text{ has order four},\qquad
\operatorname{im}\mu=\langle A,D\rangle.}
\tag{10}
$$

Indeed $q_+=q_-$ exactly when $P^4=\mathcal O_C$; under (3) this means order four. If also $\lambda=\eta=0$, both diagonal coefficients vanish at the common point $q_0$, and the whole fibre over $q_0$ is fixed. If at least one of $\lambda,\eta$ is nonzero, (8) cuts only the two axis points on that fibre and their simple base derivatives still apply.

Outside (10), a general member of the image system on $E$ is smooth by Bertini and the preceding finite base-point calculation. Therefore a general actual member $S\in|\pi^*H-2E|$ is smooth along $E$: whenever its restriction to $E$ has nonzero differential, the ambient divisor does too. This implication requires no information about third normal coefficients.

In case (10), the fixed fibre can meet the residual quadratic at two points. Smoothness of the ambient surface then depends on the next normal derivative. No automatic smoothness or non-smoothness is claimed there. The fixed fibre has positive degree for $\pi^*H-2E$, so its presence does not itself obstruct nefness.

## Scope of the resulting improvement

The [surface-existence note](elliptic-surface-existence.md) combines (5) with the actual first-normal evaluation and genus-saturated fibre geometry. It proves the second nef threshold when the raw nonnormal locus meets $\Pi_p$ in dimension at most zero. Under normality near the whole plane, it also combines the ruled-surface calculation above with the remaining global Bertini argument to produce a smooth integral second-subtraction member outside (10).

Thus normality controls actual quadratic jets and removes a previously independent lifting hypothesis in that sector. It does not prove normality of the raw image. Positive-dimensional nonnormal loci, including the explicit lines in (2), remain the geometric location of the unresolved wall and source-recovery problem.
