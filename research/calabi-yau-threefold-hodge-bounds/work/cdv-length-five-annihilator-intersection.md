# A length-five cDV annihilator intersection of dimension two

Follow-up: the local dimension-two calculation below is unchanged, but [finite-base multiplicity vanishing](finite-base-multiplicity-sextic-vanishing.md) now removes its obstruction to the global weight-minus-five argument when sufficiently many linear sections are available. Here $M=15-5=10$, so $r\ge15$ and the stated residual-position condition suffice. Its uniform length-at-most-five corollary applies under the Chern ceiling for $V\ge360$.

Date: 2026-10-23. Status: explicit local result with a proof for general parameter choices, supported by one exact computation. At an isolated cDV threefold point, a noncurvilinear quotient of length five can have $\dim(\operatorname{Ann}J\cap J^2)=2$ in its general three-parameter reduction. Thus a uniform bound of one does not follow from colength at most five and the smooth-or-cDV hypothesis alone. The corresponding bound of one is proved below for every noncurvilinear quotient of length three. No global Calabi–Yau realization or nonzero global cone tangent is claimed.

## The local result

Let

$$
A=\mathbf C[[x,y,z,w]]/(w^2+y^2z+x^6+z^6),
\qquad
I=(w,xy,xz,y^2,yz,z^2,x^3)\subset A.
\tag{1}
$$

Then $A/I$ has basis $1,x,y,z,x^2$, Hilbert function $(1,3,1)$, and length five. The quadratic multiplication on its three-dimensional cotangent space has rank one.

The hypersurface in (1) has an isolated singularity: its gradient forces $w=x=0$, $yz=0$, and $y^2+6z^5=0$, hence $y=z=0$. Its hyperplane section $z=x$ has equation $w^2+xy^2+2x^6=0$, which is Du Val of type $D_7$ after rescaling; compare [Reid's Du Val normal-form table, p. 5](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf#page=5). Thus (1) is a cDV germ, using the hypersurface characterization recalled in [Prokhorov, Section 2, p. 3](https://arxiv.org/pdf/math/0312012#page=3).

Choose three sufficiently general elements of the displayed generating space of $I$, let $\mathfrak q$ be their ideal in $A$, and put $D=A/\mathfrak q$ and $J=I/\mathfrak q$. Then

$$
\boxed{
\operatorname{length}D=15,\qquad
\dim_{\mathbf C}J^2=2,\qquad J^3=0,\qquad
\dim_{\mathbf C}(\operatorname{Ann}_D J\cap J^2)=2.
}
\tag{2}
$$

In particular, the intersection in (2) is larger than the one-dimensional socle of $D$.

## The general parameter curve

Only $w$ has a nonzero linear term among the generators of $I$. After row operations, a general parameter triple first eliminates $w$ as an element of

$$
I_0=(xy,xz,y^2,yz,z^2,x^3)\subset\mathbf C[[x,y,z]],
\tag{3}
$$

and leaves two general elements $g_1,g_2\in I_0$. Set $C=\mathbf C[[x,y,z]]/(g_1,g_2)$ and let $L$ be the image of $I_0$ in $C$. Write $F\in C$ for the image of the hypersurface equation after eliminating $w$. Thus $D=C/(F)$ and $J=L/(F)$.

The quadratic initial forms of $g_1,g_2$ are general conics through $p_0=[1:0:0]\in\mathbf P^2$. Their intersection consists of four distinct points in linear general position. The other three points can be chosen off $yz=0$. Consequently $C$ is a reduced curve with four smooth branches and distinct tangent directions, one tangent to the $x$-axis. These assertions follow either from the formal implicit-function theorem on the blowup or from the regular initial complete intersection. They are open conditions on the parameter triple.

Let $t_0$ parametrize the distinguished branch, and let $t_1,t_2,t_3$ parametrize the other branches. Its normalization and conductor are

$$
\overline C=\bigoplus_{i=0}^3\mathbf C[[t_i]],
\qquad
\mathfrak c=\bigoplus_{i=0}^3 t_i^2\mathbf C[[t_i]],
\qquad
\dim_{\mathbf C}(\overline C/C)=4.
\tag{4}
$$

Here is a direct justification of (4). Constants of a function on $C$ agree on all four branches. Its four first-order coefficients form the three-dimensional evaluation space of linear forms on the four tangent directions; linear general position makes this a hyperplane containing no coordinate vector. Evaluation of quadrics on these four points is surjective. The same is true in every degree at least two, by multiplying by a linear form nonvanishing at all four points. Successively correcting homogeneous terms and using completeness therefore realizes every tuple of branch series of order at least two. This proves the conductor formula and gives normalization colength $(4-1)+(4-3)=4$.

On the distinguished branch, $y,z$ have order at least two, so every generator in (3) has order at least three. On each other branch every generator has order at least two. Therefore $L$ is contained in the following ideal, already contained in $C$ by (4):

$$
K=t_0^3\mathbf C[[t_0]]\oplus\bigoplus_{i=1}^3t_i^2\mathbf C[[t_i]].
\tag{5}
$$

The colength of $K$ in $C$ is $(3+2+2+2)-4=5$. Since $C/L\simeq\mathbf C[[x,y,z]]/I_0$ also has length five, the inclusion is an equality: $L=K$.

The generic branch orders of $F$ are

$$
\bigl(\operatorname{ord}_{t_0}F,\operatorname{ord}_{t_1}F,
\operatorname{ord}_{t_2}F,\operatorname{ord}_{t_3}F\bigr)=(6,3,3,3).
\tag{6}
$$

On the other three tangent directions, the cubic term $y^2z$ is nonzero. On the distinguished branch, $w$ has order at least three, $y,z$ have order at least two, and $x$ has order one. Thus every term of $F$ has order at least six there, and its coefficient of order six is generically nonzero. The explicit parameter choice below demonstrates that this last nonvanishing condition is nonempty. All conditions used above consequently hold on a nonempty open set of parameter triples. In particular, $F$ is a nonzerodivisor of $C$.

## The conductor calculation

The length of $C/(F)$ is the sum of the four branch orders in (6), hence fifteen. This usual length identity also follows by applying multiplication by $F$ to $0\to C\to\overline C\to\overline C/C\to0$: the finite last module has kernel and cokernel of equal length.

By (5),

$$
L^2=t_0^6\mathbf C[[t_0]]\oplus\bigoplus_{i=1}^3t_i^4\mathbf C[[t_i]],
\qquad
\operatorname{length}(C/L^2)=18-4=14.
\tag{7}
$$

Equation (6) gives $F\notin L^2$, whereas $F\mathfrak m_C\subseteq L^2$. The image of the principal ideal $(F)$ in $C/L^2$ therefore has dimension one. It follows that

$$
\operatorname{length}\bigl(C/(L^2+(F))\bigr)=13,
\qquad \operatorname{length}_D J^2=15-13=2.
\tag{8}
$$

Finally, every element of $L^3/F$ in the normalization has branch orders at least $(3,3,3,3)$. It belongs to the conductor (4), hence to $C$. Thus $L^3\subseteq(F)$ and $J^3=0$. Consequently $J^2\subseteq\operatorname{Ann}_D J$, proving (2).

This calculation is about general parameter reductions. It does not rely on a special choice with larger-than-generic length or intersection.

## An exact parameter check

The parameter triple

$$
w-x^3,\qquad xy+z^2,\qquad xz+y^2
\tag{9}
$$

gives

$$
D=\mathbf C[[x,y,z]]/(xy+z^2,xz+y^2,2x^6+y^2z+z^6).
\tag{10}
$$

The first two equations define the four lines described above: the $x$-axis and three lines with $yz\ne0$. On the axis, the final equation has order six and leading coefficient two; on each other line it has order three. Thus this choice verifies the required open nonvanishing conditions.

The supporting [Macaulay2 script](cdv-length-five-parameter.m2) works over $\mathbf Q$, adds $\mathfrak m^{12}$ to isolate the origin, and confirms

| Quantity | Value |
| --- | --- |
| $\operatorname{length}D$ | $15$ |
| $\operatorname{length}D/J$ | $5$ |
| $\operatorname{length}J^2$ | $2$ |
| $\operatorname{length}J^3$ | $0$ |
| $\operatorname{length}\operatorname{Ann}J$ | $5$ |
| $\operatorname{length}(\operatorname{Ann}J\cap J^2)$ | $2$ |

The computed lengths of $\mathfrak m_D^0,\ldots,\mathfrak m_D^8$ are $(15,14,11,7,4,3,2,1,0)$. The truncation does not affect the formal local algebra: the displayed vanishing modulo $\mathfrak m^{12}$ gives $\mathfrak m^8\subseteq(10)+\mathfrak m^{12}$, and Nakayama's lemma gives $\mathfrak m_D^8=0$ in the untruncated local quotient. The conductor proof, rather than the computation, establishes the general-parameter assertion.

## The valid length-three bound

Let $I$ instead have a noncurvilinear quotient of length three in a smooth threefold germ or a multiplicity-two hypersurface threefold germ. For three general parameters, put $D=\mathcal O/\mathfrak q$ and $J=I/\mathfrak q$ as above. Then

$$
\boxed{\dim_{\mathbf C}(\operatorname{Ann}_D J\cap J^2)\le1.}
\tag{11}
$$

Indeed, the quotient has Hilbert function $(1,2)$ and is isomorphic to $\mathbf C[[x,y]]/(x,y)^2$. In a smooth threefold, $I=(z,(x,y)^2)$ after a formal coordinate choice. A general triple eliminates $z$ and leaves two general binary quadrics. Thus the associated graded ring of $D$ is a complete intersection of degrees $(2,2)$, and $J=\mathfrak m_D^2$ has square zero.

For a multiplicity-two hypersurface, use ambient coordinates with $I=(z,w,(x,y)^2)$. A general triple eliminates $z,w$ as series of order at least two and leaves a general binary quadratic initial equation $g_2$. Substituting into the hypersurface equation gives a second equation whose general initial order $d$ satisfies $2\le d\le4$. If the ambient quadratic form restricts nontrivially to the $(x,y)$-plane, then $d=2$. Otherwise a mixed quadratic term or a nonzero cubic restriction gives $d=3$. If both vanish, the nonzero quadratic form in the eliminated directions contributes a nonzero quadratic polynomial in their general quadratic substitutions at degree four; cubic and higher ambient terms contribute only linear or constant dependence on those substitution coefficients at that degree, so cannot cancel it identically. Hence $d=4$ in the remaining case.

The binary initial forms of degrees two and $d$ are coprime for general parameters. For degrees two and three, a general quadratic avoids the fixed exceptional directions, and the substitution coefficients vary freely at its two roots. In the degree-four case, the nonzero quadratic form in the eliminated directions again allows nonvanishing at both roots. Thus $\operatorname{gr}D$ is a complete intersection of degrees $(2,d)$, and $J=\mathfrak m_D^2$.

For $d\le3$, one has $\mathfrak m_D^4=0$. For $d=4$, the subspace $\mathfrak m_D^4$ is the one-dimensional socle and $\mathfrak m_D^5=0$. Since $J^2=\mathfrak m_D^4$, this proves (11). The bound is attained, for example, by the cDV germ $zw+x^4+y^4=0$ with ideal $(z,w,(x,y)^2)$.

## Scope

For any proper ideal $J$ in a local Artin Gorenstein algebra, the proposed condition $\operatorname{Ann}J\cap J^2=0$ is equivalent to $J^2=0$: every nonzero ideal contains the one-dimensional socle, and that socle annihilates $J$. The useful distinction is therefore between small positive dimensions of this intersection.

The [square-zero global generation theorem](square-zero-base-sextic-tangent-generation.md) remains valid. The present result prevents extending it to all length-at-most-five bases solely by claiming a local bound of one under the smooth-or-cDV hypotheses. It does not prove that the two-dimensional local intersection maps into the global product space, that the resulting global cubic quotient has maximal residual dimension, or that a weight-minus-five cone tangent exists. Additional global restrictions may still exclude the local configuration or reduce its contribution.
