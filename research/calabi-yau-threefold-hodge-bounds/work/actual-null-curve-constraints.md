# Actual null curves and the Hessian radical

Research date: 2026-10-14. Status: new deductions from the completed [Radical twist acyclicity](radical-twist-acyclicity.md), without reopening its inputs. These statements concern actual curves and one-dimensional subschemes; the distinction from limiting curve classes is essential.

## Setting and result

Keep the canonical residual setting of the cited note. In particular, $Y$ is a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$, and $D$ is a nef Cartier divisor with $\nu(D)=2$, cohomological $1$-ampleness, and $\kappa(Y,D)=-\infty$. Write

$$
R=\operatorname{rad}q_D,
\qquad q_D(A,B)=DAB.
$$

The input needed below is the scalar mixed acyclicity

$$
H^i\bigl(Y,\mathcal O_Y(mD+M)\bigr)=0
\quad(0\le i\le3,\ m\gg0)
\tag{1}
$$

for every fixed integral Cartier $M\in R$. The threshold may depend on $M$. No uniform threshold is used here.

For every one-dimensional closed subscheme $Z\subset Y$ whose fundamental cycle satisfies $D\cdot[Z]=0$, one has

$$
\boxed{M\cdot[Z]=0\quad(M\in R),\qquad \chi(\mathcal O_Z)\ge0.}
\tag{2}
$$

Consequently every integral $D$-null curve $C$ is individually annihilated by $R$ and has $p_a(C)\le1$. This strengthens the weighted exceptional-cycle annihilation in the input note.

Let

$$
V_{\mathrm{act}}
=\operatorname{span}_{\mathbf R}
\{[C]\in N_1(Y)_{\mathbf R}: C\subset Y\text{ an integral curve},\ DC=0\}.
$$

Then

$$
\boxed{\dim V_{\mathrm{act}}\le \operatorname{rank}q_D-1.}
\tag{3}
$$

In particular, if $\operatorname{rank}q_D=2$, every actual $D$-null curve has numerical class on the ray $\mathbf R_{>0}[D^2]$.

## Restriction to a one-dimensional subscheme

Fix $Z$ as above, an integral Cartier $M\in R$, and an arbitrary integer $k$. The exact sequence

$$
0\longrightarrow\mathcal I_Z(mD+kM)
\longrightarrow\mathcal O_Y(mD+kM)
\longrightarrow\mathcal O_Z(mD+kM)
\longrightarrow0
\tag{4}
$$

contains the cohomology segment

$$
H^1\bigl(Y,\mathcal O_Y(mD+kM)\bigr)
\longrightarrow H^1\bigl(Z,\mathcal O_Z(mD+kM)\bigr)
\longrightarrow H^2\bigl(Y,\mathcal I_Z(kM)\otimes\mathcal O_Y(mD)\bigr).
$$

For this fixed $k$, the first group vanishes by (1), and the last vanishes by cohomological $1$-ampleness. Therefore

$$
H^1\bigl(Z,\mathcal O_Z(mD+kM)\bigr)=0
\qquad(m\gg0).
\tag{5}
$$

The Riemann–Roch formula for a line bundle on a one-dimensional projective scheme is

$$
\chi\bigl(\mathcal O_Z(B)\bigr)
=\chi(\mathcal O_Z)+B\cdot[Z].
$$

It includes nonreduced schemes and embedded zero-dimensional components; the latter do not contribute to the twist-dependent term. Since $D\cdot[Z]=0$, equation (5) gives

$$
0\le h^0\bigl(Z,\mathcal O_Z(mD+kM)\bigr)
=\chi(\mathcal O_Z)+kM\cdot[Z].
\tag{6}
$$

This numerical inequality holds for every integer $k$, because one may choose a different sufficiently large $m$ for each $k$. Its right-hand side is independent of $m$. Letting $k$ range over positive and negative integers forces $M\cdot[Z]=0$, after which $k=0$ gives $\chi(\mathcal O_Z)\ge0$. The radical of the rational intersection form $q_D$ is rational, so integral Cartier radical classes span $R$ over $\mathbf R$. This proves (2) for all $M\in R$.

## Genus and restriction consequences

For an integral projective curve $C$, one has $\chi(\mathcal O_C)=1-p_a(C)$. Thus (2) gives $p_a(C)\le1$. The same conclusion holds for every connected reduced union of $D$-null curves, since its fundamental cycle is still $D$-null.

For example, if such a connected reduced union is nodal, then

$$
\sum_i g(\widetilde C_i)+b_1(\Gamma)\le1,
$$

where $\widetilde C_i$ are the normalizations of its irreducible components and $\Gamma$ is its dual graph. Thus two elliptic components cannot occur in a connected nodal null configuration, and a rational nodal null configuration has at most one independent cycle in its dual graph.

If $C$ is integral with $p_a(C)=1$, the degree-zero line bundle $\mathcal O_C(D)$ is nontorsion. Indeed, if it had order $a>0$, then

$$
H^1\bigl(C,\mathcal O_C(jaD)\bigr)
=H^1(C,\mathcal O_C)\ne0
$$

for every $j>0$, contradicting (5) with $k=0$. More generally, for every fixed integral radical $M$ and integer $k$,

$$
\mathcal O_C(mD+kM)\not\simeq\mathcal O_C
\qquad(m\gg0).
$$

Here an integral curve of arithmetic genus one has a section of a degree-zero line bundle exactly when that line bundle is trivial: a nonzero section gives an effective zero-dimensional divisor of degree zero. The nontorsion conclusion does not itself contradict nefness.

For $C\simeq\mathbf P^1$, the same exact sequence is consistent with

$$
H^1\bigl(Y,\mathcal I_C(mD+kM)\bigr)\simeq\mathbf C
\qquad(m\gg0),
$$

because $\mathcal O_C(mD+kM)\simeq\mathcal O_C$ and the two adjacent scalar groups on $Y$ vanish. Cohomological $1$-ampleness leaves this degree-one group available; the argument does not exclude rational null curves.

## Normal bundles of smooth null curves

The subscheme statement also constrains a smooth null curve $C\subset Y_{\mathrm{reg}}$. Let

$$
N^*_{C/Y}=\mathcal I_C/\mathcal I_C^2\twoheadrightarrow Q
$$

be a quotient line bundle on $C$. The inverse image of its kernel in $\mathcal I_C$ is an ideal $\mathcal I_Z$ containing $\mathcal I_C^2$. It defines a double structure $Z$ with

$$
0\longrightarrow Q\longrightarrow\mathcal O_Z\longrightarrow\mathcal O_C\longrightarrow0,
\qquad [Z]=2[C].
$$

Apply (2) and curve Riemann–Roch to obtain

$$
\deg Q+2(1-g(C))=\chi(\mathcal O_Z)\ge0.
\tag{7}
$$

Adjunction and $K_Y\sim0$ give $\deg N_{C/Y}=2g(C)-2$.

* If $C$ is elliptic, every quotient line bundle of $N^*_{C/Y}$ has nonnegative degree, while $\deg N^*_{C/Y}=0$. Hence $N^*_{C/Y}$, and therefore $N_{C/Y}$, is semistable of degree zero.
* If $C\simeq\mathbf P^1$, write $N_{C/Y}\simeq\mathcal O(a)\oplus\mathcal O(-2-a)$ with $a\ge-1$. The quotient $N^*_{C/Y}\twoheadrightarrow\mathcal O(-a)$ in (7) gives $a\le2$. Thus the only possible splitting types are $(-1,-1)$, $(0,-2)$, $(1,-3)$, and $(2,-4)$.

These are necessary conditions. No existence, deformation, or contraction assertion is made for any surviving splitting type.

## Numerical rank consequence and its limit

Put $\rho=\rho(Y)$ and $r=\operatorname{rank}q_D=\rho-\dim R$. Since

$$
D^3=0,\qquad D^2H>0
$$

for an ample divisor $H$, one has $D\notin R$. Each actual null curve is annihilated by $R$ by (2), and by $D$ by definition. Therefore

$$
V_{\mathrm{act}}\subseteq(R+\mathbf RD)^\perp\subseteq N_1(Y)_{\mathbf R},
\qquad
\dim(R+\mathbf RD)^\perp=\rho-\dim R-1=r-1,
$$

which proves (3). In rank two, the nonzero class $D^2$ belongs to this one-dimensional annihilator, and its pairing with an ample divisor is positive. Every actual effective null curve has positive ample degree, so its proportionality coefficient with $D^2$ is positive.

If the actual null curve classes span $D^\perp$, then (3) gives

$$
\rho-1\le\rho-\dim R-1,
\qquad\text{hence }R=0.
\tag{8}
$$

A sufficient geometric situation for this span condition is that $\mathbf R_{\ge0}D$ is an extremal nef ray and, near a nonzero point of this ray, the nef cone is cut out by finitely many inequalities coming from actual curve classes. The active curve classes then span the annihilator of the one-dimensional face. The requirement that those inequalities come from actual curves is part of this conditional statement.

The proved inclusion does not automatically extend to the whole closed null face

$$
\overline{\operatorname{NE}}(Y)\cap D^\perp.
$$

Normalized classes of curves with strictly positive $D$-degree can converge to this face. The argument above gives no control of their pairings with $R$. As a convex illustration, the cone generated by $(1,0,0)$ and the integral vectors $(1,n,0)$, $(1,0,n)$ for $n\ge1$ has closure $\mathbf R_{\ge0}^3$. Every listed generator has positive first coordinate, while the closed face with first coordinate zero is two-dimensional. This is an illustration of the limiting obstruction, not a claimed geometric realization.

Thus the new result bounds the rank of the span of actual null curves and constrains their genera and normal bundles. An absolute bound on $\dim R$ still requires information forcing sufficiently many independent actual null curve classes, or a separate argument controlling the limiting face.

## Curves contracted by a projective morphism

Added 2026-10-16. This deduction combines the actual-curve annihilation above with the completed $D^2$-null divisor rigidity in [Radical twist acyclicity](radical-twist-acyclicity.md).

Let $f:Y\to Z$ be a morphism to a projective variety with positive-dimensional image, and define

$$
V_{\mathrm{act}}(f)
=\operatorname{span}_{\mathbf R}
\{[C]:C\subset Y\text{ an integral curve},\ DC=0,\ \dim f(C)=0\}.
$$

Then

$$
\boxed{\dim V_{\mathrm{act}}(f)\le\operatorname{rank}q_D-2.}
\tag{9}
$$

To prove this, replace $Z$ by the image of $f$ and choose an ample Cartier divisor $A$ on that image. The pullback $H=f^*A$ is nef and semiample. Nefness gives $D^2H\ge0$. If equality held, a sufficiently divisible multiple $nH$ would have an effective representative and at least two independent sections, because the image has positive dimension. This contradicts rigidity of every effective $D^2$-null divisor. Consequently

$$
\boxed{D^2H>0.}
\tag{10}
$$

Put $W=(R+\mathbf RD)^\perp\subseteq N_1(Y)_{\mathbf R}$. The preceding section proves $\dim W=r-1$, where $r=\operatorname{rank}q_D$, and $D^2$ is a nonzero element of $W$. Each curve entering $V_{\mathrm{act}}(f)$ is annihilated by $R$ and $D$, and is annihilated by $H$ because $f$ contracts it. Thus

$$
V_{\mathrm{act}}(f)\subseteq W\cap H^\perp.
$$

Equation (10) says that the functional defined by $H$ is nonzero on $W$. Its kernel there has dimension $r-2$, proving (9).

In particular, if $\operatorname{rank}q_D=2$, no actual $D$-null curve can be contracted by any morphism from $Y$ to a projective variety with positive-dimensional image. Indeed, (9) makes the span of such contracted classes zero, whereas an actual integral curve has strictly positive degree against an ample divisor and hence a nonzero numerical class. This includes every nonconstant projective birational contraction, even if some of its other contracted curves have positive $D$-degree.

This statement does not exclude the existence of actual $D$-null curves. It excludes their contraction by the specified morphisms. It gives no bound on $\dim R$, no local finiteness assertion for contraction walls, and no extension of actual-curve annihilation to the entire closed null face: positive-$D$-degree curve classes can still approach that face.
