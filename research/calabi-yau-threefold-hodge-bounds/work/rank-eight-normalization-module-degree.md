# Rank-eight normalization module degree

Date: 2026-10-25. Status: new graded-module deduction and explicit algebraic obstruction, pending separate mathematical review. For the actual section ring of a smooth strict Calabi–Yau threefold, any basepoint-free eight-dimensional space of sections generates the ring as a module in degrees at most three. The remaining degree-three generators have an exact annihilator description. This gives interpolation on each individual scheme fiber. It does not produce bounded-degree interpolation on the entire normalization quotient, and the Artinian duality data alone do not bound fiber length uniformly.

## The actual section ring

Let $X$ be a smooth strict projective Calabi–Yau threefold, let $H$ be very ample, and let $W\subset H^0(X,H)$ be an eight-dimensional basepoint-free space. Put

$$
R=\bigoplus_{j\ge0}H^0(X,jH),\qquad B=\mathbf C[W]\subset R,
\qquad n=h^0(X,H),\quad V=H^3,\quad c=c_2(X)H.
\tag{1}
$$

The application is a rank-eight quadratic relation supported on $W$, with $H$ the actual minimum selector. The module argument itself does not require that minimum property or the quadratic relation. The complete section ring is used throughout; generation of $R$ as an algebra in degree one is not presumed.

The map $f:X\to\mathbf P(W^*)$ is finite because $H$ is ample. Four general sections in $W$ have no common zero and give a finite surjective map to $\mathbf P^3$. Let $L\subset W$ be their span. The corresponding four degree-one elements form a homogeneous system of parameters for $R$.

Kodaira vanishing, Serre duality and strictness give $H^1(X,jH)=H^2(X,jH)=0$ for every integer $j$. Thus $R$ is Cohen–Macaulay of dimension four. Its canonical module is $R$ because $K_X\simeq\mathcal O_X$. Hence

$$
A=R/(L)
\tag{2}
$$

is an Artinian Gorenstein graded algebra with socle degree four. It has perfect multiplication pairings

$$
A_i\otimes A_{4-i}\longrightarrow A_4\simeq\mathbf C,
\qquad A_j=0\quad(j>4).
\tag{3}
$$

The Hilbert series calculation from Riemann–Roch gives

$$
\bigl(\dim A_0,\ldots,\dim A_4\bigr)
=\bigl(1,n-4,V-2n+6,n-4,1\bigr),
\qquad \operatorname{length}A=V.
\tag{4}
$$

Let $U$ be the image of $W$ in $A_1$. It has dimension four, and

$$
C=R/(WR)=A/(UA)
\tag{5}
$$

records the minimal homogeneous $B$-module generators of $R$.

## Degree three is enough

For any nonzero $u\in U$, the perfect pairing $A_1\otimes A_3\to A_4$ supplies an $a\in A_3$ with $ua\ne0$. Since $A_4$ is one-dimensional, $UA_3=A_4$. Therefore

$$
\boxed{C_j=0\quad(j\ge4),
\qquad R\text{ is generated as a }B\text{-module in degrees }0,1,2,3.}
\tag{6}
$$

The last statement follows by lifting a homogeneous basis of $C$ and inducting on degree. It improves the degree-four bound obtained from the system of parameters alone.

The degree-three remainder is equally explicit. Under the perfect pairing $A_1\otimes A_3\to A_4$, the annihilator of $UA_2\subset A_3$ is

$$
\boxed{
C_3^*\simeq\{x\in A_1:xU=0\text{ in }A_2\}.
}
\tag{7}
$$

Indeed, $\langle x,ua\rangle=\langle xu,a\rangle$ for $u\in U$, $a\in A_2$, and the pairing $A_2\otimes A_2\to A_4$ is perfect. Thus the degree-three generators disappear exactly when multiplication by the four directions in $U$ has no common annihilator in $A_1$.

Writing $g_i=\dim C_i$, the total number of minimal module generators is

$$
g=1+(n-8)+g_2+g_3\le V-5.
\tag{8}
$$

The bound follows directly from (4): passage from $A$ to $C$ removes four independent degree-one elements and the one-dimensional socle, regardless of what happens in degrees two and three.

If one additionally knows that $R$ is generated as an algebra in degree one and $WR_1=R_2$, then $C_j=0$ for every $j\ge2$, so $g=n-7$. Neither extra assertion is inserted silently into (6).

## Interpolation on one fiber

Sheafifying the module generators gives a surjection

$$
\bigoplus_{i=0}^3\mathcal O_{\mathbf P^7}(-i)^{g_i}
\longrightarrow f_*\mathcal O_X.
\tag{9}
$$

For any image point $p$, let $F_p$ be its scheme fiber. Finiteness and base change identify the fiber of $f_*\mathcal O_X$ with $H^0(F_p,\mathcal O_{F_p})$. Thus

$$
\boxed{\operatorname{length}F_p\le g\le V-5.}
\tag{10}
$$

There is also actual interpolation in a fixed degree on this individual scheme fiber:

$$
\boxed{H^0(X,3H)\longrightarrow H^0(F_p,3H|_{F_p})
\text{ is surjective}.}
\tag{11}
$$

To see this, choose $w\in W$ nonzero at $p$. Multiply each module generator of degree $i\le3$ by $w^{3-i}$. On the fiber this multiplies by a unit, so the resulting degree-three sections still span its full algebra. The argument includes nonreduced fibers.

This pointwise result does not establish simultaneous interpolation on all multiple fibers. In particular it does not imply surjectivity of the normalization-quotient map $\gamma_3$ in the [conductor interpolation barrier](rank-eight-conductor-interpolation-barrier.md#the-normalization-quotient). Its target may retain the quadratic-length obstruction recorded there.

## The Artinian data allow unbounded quotient length

The following explicit construction tests the proposed deduction of a constant fiber bound from the preceding Artinian Gorenstein, multiplication and numerical data. It is solely a graded-algebra construction, not a Calabi–Yau threefold construction.

For $m\ge1$, use variables $x_1,\ldots,x_4,y_1,\ldots,y_m$ and set

$$
\begin{aligned}
Q&=x_1x_2+x_3x_4,\qquad P=\sum_{j=1}^m y_j^2,\\
G&=\frac{x_1^3x_2-x_1x_2^3}{6}
+\frac{x_1^2x_3x_4}{2}-\frac{x_3^3x_4}{6},\\
F&=QP+G.
\end{aligned}
\tag{12}
$$

Let $A_F$ be its apolar algebra, the polynomial ring in the constant-coefficient differential operators modulo those annihilating $F$. Let $T\subset(A_F)_1$ be the span of $\partial_{x_1},\ldots,\partial_{x_4}$. This is a standard Artinian Gorenstein algebra of socle degree four, with

$$
\boxed{\operatorname{Hilb}(A_F)
=(1,m+4,4m+6,m+4,1).}
\tag{13}
$$

Here is a direct verification. The $m$ first derivatives in the $y$ variables are $2y_jQ$, of $y$-degree one. The four $x$ derivatives have independent $y$-degree-two coefficients $\partial_{x_i}Q$. Hence all $m+4$ first derivatives are independent. The mixed second derivatives span the $4m$ independent monomials $x_i y_j$. The pure $x$ second derivatives span exactly the following six-dimensional space, disjoint from the mixed one:

$$
\left\langle
x_1x_2,x_3x_4,x_1x_3,x_1x_4,
P+\frac{x_1^2-x_2^2}{2},
P+\frac{x_1^2-x_3^2}{2}
\right\rangle.
\tag{14}
$$

The pure $y$ second derivatives add nothing: off the diagonal they vanish, while $\partial_{y_j}^2F=2Q=2\partial_{x_1}^2F$. This proves the middle entry of (13), and Gorenstein symmetry gives the rest.

Every quadratic product in $A_F$ lies in $T(A_F)_1$: the only products without an $x$ derivative are the pure $y$ products just described. Consequently standard generation gives

$$
(A_F)_2=T(A_F)_1,\qquad
A_F/(T)=\mathbf C[\partial_{y_1},\ldots,\partial_{y_m}]/(\partial_{y_i}\partial_{y_j}:1\le i,j\le m),
\qquad \operatorname{length}A_F/(T)=m+1.
\tag{15}
$$

Moreover

$$
\left(\sum_{i=1}^4\partial_{x_i}^2\right)F=0,
\tag{16}
$$

so the four-dimensional parameter space $T$ supports a nondegenerate rank-four quadratic relation. Matching the Hilbert vector with (4) gives formal numerical values

$$
n=m+8,\qquad V=6m+16,\qquad c=12n-2V=64.
\tag{17}
$$

Thus even at fixed formal $c$, perfect Gorenstein duality, a nondegenerate quadratic relation on the four residual directions, and surjectivity of their degree-two multiplication permit unbounded quotient length. The construction does not lift the rank-four relation to a rank-eight relation in a normal section ring; it supplies no smooth Calabi–Yau source and no actual minimum polarization. It therefore rules out a constant bound from these formal inputs alone, not a bound using additional geometry of the actual source.

## Remaining geometric requirement

The actual source produces the degree-three module presentation and single-fiber interpolation in (6)–(11). A uniform bound for $\operatorname{length}F_p$, or a bounded-degree conductor system with finite base, still requires a further consequence of smoothness and the actual minimum property. The formal construction identifies where an argument using only the Artinian Hilbert vector and self-duality stops. No conductor production or new Hodge bound is claimed.
