# Fibre parity of an integral anti-divisor

Date: 2026-10-25. Status: new equivariant adjunction argument, pending separate mathematical review. Every low-degree normalization fibration of the actual integral anti-invariant divisor has even carried degree. Consequently its degree is two, and the previously established conductor descent closes every genus-two case. The proof permits nonnormal and noncanonical divisors and does not assume that the degree-one polarization is free.

## Result

Let $(U,L,\iota)$ be the actual smooth strict Calabi–Yau even-scroll cover in [the cover construction](even-scroll-cover-reduction.md), with its quotient-pullback linearization of $L$. Its fixed locus is exactly a smooth rational curve $C$, and the nowhere-vanishing three-form on $U$ is invariant. Let

$$
D=(z=0)\in|L|,
\qquad \iota(z)=-z,
\qquad L^3=2V\ge1460,
\qquad LC=a=4(r-1)>3.
\tag{1}
$$

Assume that the whole divisor $D$ is integral. Let

$$
\rho:S\xrightarrow{\sigma}D^\nu\xrightarrow{\nu}D,
\qquad N=\rho^*(L|_D)
\tag{2}
$$

be the minimal resolution of its normalization. The [effective conductor adjunction](anti-divisor-conductor-genus-bound.md) gives

$$
N\sim K_S+\Theta,\qquad \Theta\ge0,
\tag{3}
$$

where $\Theta$ is an integral divisor consisting of the conductor strict transform and the effective exceptional correction. Let $p:S\to B$ be any of the established connected-fibre fibrations with general fibre $F$ and

$$
e=NF\in\{1,2,3\}.
\tag{4}
$$

Then

$$
\boxed{\iota\text{ acts trivially on }B,\qquad
\Theta F\in2\mathbf Z,\qquad e=2.}
\tag{5}
$$

In particular, outside the accepted fibred-cover branch, the fibre genus is zero or one. Every integral anti-divisor with genus-two fibres enters that bounded branch by [vertical conductor descent](vertical-conductor-pencil-descent.md). The former genus-two degree-three alternative is therefore removed.

The rationality of $B$ is not asserted by (5). A curve on the normalization above $C$ can be a nontrivial finite cover of $C$; the argument needs a pointwise fixed horizontal curve, not a rational one.

## A pointwise fixed curve survives normalization

The line bundle $L$ is pulled back from the quotient. Its stabilizer character is therefore $+1$ at every point of $C$. In particular $z$ vanishes along $C$, so $C\subset D$.

Work at the generic point of $C$, with residue field $k=\mathbf C(C)$. The completed ambient local ring is a two-dimensional regular ring

$$
\widehat{\mathcal O}_{U,\eta_C}\simeq k[[x,y]],
\qquad \iota(x)=-x,\quad\iota(y)=-y.
\tag{6}
$$

The two normal eigenvalues are negative because the fixed locus is the smooth curve $C$. Eigenparameters can be chosen by replacing any normal parameter $w$ by $(w-\iota w)/2$; their linear terms remain independent. There is also an explicit invariant coefficient field here: since $C\simeq\mathbf P^1$, lift a rational coordinate on $C$ to the ambient local ring and average its lift with its involution image. The resulting invariant element embeds $\mathbf C(C)$ into the completion and induces the identity on the residue field. These choices give (6).

Choose a quotient-pullback local frame of $L$. The local equation $f$ of $D$ is anti-invariant:

$$
f(-x,-y)=-f(x,y).
\tag{7}
$$

Thus its multiplicity $m=\operatorname{ord}_{(x,y)}f$ is odd. This includes $m=1$, when $D$ is regular at the generic point of $C$.

After extending the coefficient field to an algebraic closure, factor the reduced plane equation into its geometric branches. Their multiplicities $m_j$ satisfy

$$
\sum_jm_j=m\quad\text{odd}.
\tag{8}
$$

The involution permutes the branches and preserves each multiplicity. Every orbit of size two contributes an even integer to (8). Therefore at least one geometric branch is fixed by the involution.

This supplies a prime curve on $D^\nu$ over $C$ on which the involution acts pointwise. To see the residue-field point explicitly, a geometric branch over a normalization prime is labelled by an embedding of its finite characteristic-zero residue extension $K/k$ into $\overline k$. A nontrivial $k$-automorphism of $K$ fixes no such embedding. A fixed geometric branch consequently has trivial induced automorphism of $K$.

Let $A\subset S$ be the strict transform of this normalization curve. The involution lifts to the minimal resolution and fixes $A$ pointwise. Properness makes the nonconstant map $A\to C$ finite, and projection formula gives

$$
NA=\deg(A\to C)\,LC\ge a>e.
\tag{9}
$$

The curve $A$ is horizontal for $p$. Indeed, if it were a component of a fibre, nefness of $N$ and the effective fibre decomposition would give $NA\le NF=e$, contradicting (9).

No claim that $A\simeq C$ is needed. Its possible higher genus does not affect its pointwise fixed character or its horizontality.

## The fibration is preserved fibrewise

The lifted involution preserves $N$ and takes the general fibre to another moving square-zero curve $F'=\iota(F)$ with $NF'=e$. Nef-big Hodge index gives

$$
4e^2=\bigl(N(F+F')\bigr)^2
\ge N^2(F+F')^2
=2N^2(FF').
\tag{10}
$$

Since $N^2\ge1460>2e^2$ and $FF'$ is a nonnegative integer, one has $FF'=0$. Hence the two connected-fibre fibrations coincide: a general fibre of one has zero degree against a fibre of the other and is therefore contracted by it. Their Stein factorizations identify the bases and give an induced involution on $B$.

The curve $A$ in (9) is pointwise fixed and dominates $B$. Its image shows that the induced involution of $B$ is the identity. Thus $\iota$ acts on each general smooth fibre. It is nontrivial there, since $D$ is a surface whereas the fixed locus of the ambient involution is only the curve $C$.

There is already a direct proof of the degree conclusion. Write $L=\nu_U^*L_Z$ for the actual quotient map $\nu_U:U\to Z$ and its Cartier line bundle $L_Z=h^*A_Y$. The map $F\to U\to Z$ is invariant, hence factors through the smooth curve quotient $q_F:F\to\overline F=F/\langle\iota\rangle$. Therefore $N|_F=q_F^*\overline N$ for an actual line bundle $\overline N$ on $\overline F$, and

$$
e=\deg(N|_F)=2\deg\overline N.
$$

This proves $e=2$ from (4), and adjunction then gives the evenness of $\Theta F$. The following residue argument additionally gives coefficientwise parity on every fixed boundary curve; it does not rely on global generation of $N$.

## Even coefficient on every fixed boundary curve

Let $G\subset S$ be any curve fixed pointwise by the involution, and write

$$
b_G=\operatorname{coeff}_G\Theta.
\tag{11}
$$

Its image under $\rho$ is contained in $C$, whether it is a curve or a point. Near that image choose an invariant local frame of $L$, and let $f$ again denote the anti-invariant equation of $D$. If $\Omega$ is the invariant volume form on $U$, then the local dualizing generator

$$
\eta=\operatorname{Res}_D\frac{\Omega}{f}
\tag{12}
$$

is anti-invariant. Its pullback to $S$ is a meromorphic two-form. The same conductor adjunction that gives (3) says that its order along $G$ is $-b_G$.

At a general point of the fixed curve $G$, choose smooth local coordinates $(u,v)$ with $G=(u=0)$ and

$$
\iota(u)=-u,\qquad\iota(v)=v.
$$

The negative normal eigenvalue follows from the nontrivial finite-order action on the smooth surface. Write

$$
\eta=u^{-b_G}g(u,v)\,du\wedge dv,
\qquad g(0,v)\ne0.
$$

Comparing the leading coefficient under $\iota$, the character of this form along $G$ is $(-1)^{b_G+1}$. Equation (12) has character $-1$, so

$$
\boxed{b_G\in2\mathbf Z.}
\tag{13}
$$

This also applies to fixed conductor branches and to fixed exceptional curves over singular points. It requires no Du Val or log-canonical assumption. The invariant frame character is essential; it is supplied here by the actual quotient-pullback polarization.

## Even fibre degree

The adjunction divisor $\Theta$ is invariant. Choose the smooth fibre $F$ generally, avoiding vertical boundary components, intersections of distinct horizontal boundary components, branch points of their maps to $B$, and any isolated fixed points of the surface involution.

On this fibre, nonfixed points of the invariant divisor $\Theta|_F$ occur in pairs with equal coefficients. A fixed point of its support lies on a pointwise fixed horizontal boundary curve: a nonfixed horizontal boundary curve can meet the fixed locus only over finitely many excluded base points. Its coefficient is even by (13). Therefore

$$
\deg(\Theta|_F)=\Theta F\in2\mathbf Z.
\tag{14}
$$

Adjunction on the smooth fibre and (3) now give

$$
e=NF=2g(F)-2+\Theta F\in2\mathbf Z.
\tag{15}
$$

The interval (4) forces $e=2$, proving (5).

The earlier conductor-genus theorem already gives $g(F)\le2$. At genus two, (15) gives $\Theta F=0$ and the full hypotheses of the integral genus-two degree-two descent theorem. Hence that entire genus enters the accepted fibred-cover branch.

## Remaining scope

For a residual integral anti-divisor, the only possibilities are now

$$
(g(F),NF,\Theta F)=(0,2,4)
\quad\text{or}\quad(1,2,2).
\tag{16}
$$

The base need not be rational from parity alone, the vertical part of $\Theta$ is not bounded, and a fibration of the normalization need not descend through horizontal conductor. The subsequent [quotient-polarization theorem](anti-divisor-quotient-polarization-bound.md) combines the lower-genus conductor budget with the actual quotient line bundle: it makes the base rational and excludes the genus-one alternative as well. Thus only the rational degree-two case remains for an integral anti-divisor. Reducible and mixed nonreduced anti-divisors are not treated by this parity proof; the quotient theorem gives a separate generic-fixed-curve restriction when all their components have lower-genus rulings. No absolute carried-volume or Hodge bound follows here.
