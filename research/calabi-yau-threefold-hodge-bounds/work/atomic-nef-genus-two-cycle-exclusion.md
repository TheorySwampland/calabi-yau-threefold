# Atomic exclusion of a small nef square-zero cycle

Date: 2026-10-27. Status: new exclusion using two actual ideal-power neighborhoods, pending separate mathematical review. Every descended numerically one-connected nef square-zero cycle of canonical degree $e>0$ satisfies $h^0(X,H)\le2e+7$. In particular no effective nef cycle of canonical degree two can occur on the established large-volume canonical resolution, even if it is nonreduced or was not initially known to be fixed. A degree floor follows for every primitive connected effective nef square-zero cycle, without requiring that it move.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be an integral nef-big line bundle with

$$
r=h^0(X,H)\ge2,\qquad
h^0(X,H-B)\le1\quad(B>0\text{ effective}).
\tag{1}
$$

Let $S\in|H|$ be integral normal Du Val, and let

$$
\pi:\Sigma\longrightarrow S,\qquad
K=K_\Sigma=\pi^*(H|_S),\qquad V=K^2=H^3.
\tag{2}
$$

Suppose $A>0$ is an effective nef divisor on $\Sigma$, with $A^2=0$, which is numerically one-connected: every decomposition $A=B+C$ into two nonzero effective divisors satisfies $BC\ge1$. Suppose also that $A$ descends as an actual effective Cartier divisor $\bar A$ on $S$, with $A=\pi^*\bar A$. Then

$$
\boxed{r\le2KA+7.}
\tag{3}
$$

Neither $A\le\operatorname{Fix}|K|$ nor movement of any multiple of $A$ is assumed. The cycle may be nonreduced, and $\bar A$ may pass through Du Val singularities.

If $V>8$ and $r\ge12$, there is consequently no effective nef cycle with

$$
\boxed{A^2=0,\qquad KA=2.}
\tag{4}
$$

In this degree, connectedness, primitivity, numerical one-connectedness and Cartier descent follow from nefness and the numerical data, as proved below. In the actual minimum-selector branch with $V\ge730$, (4) excludes all reduced degree-two selected fixed blocks and every nonreduced nef degree-two cycle produced from a null configuration.

More generally, every primitive connected effective nef square-zero cycle on that canonical resolution satisfies

$$
\boxed{KA\ge\sqrt{V/2}.}
\tag{5}
$$

Here primitive means that the coefficients of the effective cycle have greatest common divisor one. The assertion includes rigid cycles. If a given cycle already descends Cartier, (3) gives the stronger direct lower bound $KA\ge(r-7)/2$.

## Numerical one-connectedness

Let $A=\sum_i m_iC_i$ be connected, effective, nef and square zero. Nefness gives $AC_i\ge0$, while $A^2=\sum m_iAC_i=0$. Hence

$$
AC_i=0\quad\text{for every component }C_i.
\tag{6}
$$

For a subcycle $B=\sum_i b_iC_i$ put $t_i=b_i/m_i$. Eliminating the diagonal intersections by (6) gives

$$
B^2=-\sum_{i<j}m_im_j(C_iC_j)(t_i-t_j)^2.
\tag{7}
$$

Thus $B^2\le0$, with equality only when all $t_i$ are equal, because the support graph is connected. If $A$ is primitive, an integral subcycle $B=\lambda A$ has integral $\lambda$: an integral linear combination of the $m_i$ is one, and applying the same combination to the $b_i$ gives $\lambda\in\mathbf Z$. For $0<B<A$, therefore, $B^2<0$ and

$$
B(A-B)=-B^2\ge1.
\tag{8}
$$

This proves numerical one-connectedness for every primitive connected cycle in (5).

For an effective nef cycle with $KA=2$ and $A^2=0$, the two extra properties are automatic. Each connected component $A_j$ satisfies $A_j^2=0$ by (6), and $KA_j>0$ because a nonzero effective $K$-null divisor has negative square by Hodge index. Adjunction makes $KA_j+A_j^2$ even, so $KA_j\ge2$. Their degrees sum to two, forcing connectedness. If every coefficient of $A$ were divisible by $m>1$, then $m=2$ and $A=2B$ with $KB=1$, $B^2=0$, contrary to the same adjunction parity. Thus $A$ is primitive, and (8) applies.

## A section on a one-connected cycle

We record the section estimate with the full nonreduced structure retained. Let $T$ be a line bundle on a numerically one-connected effective divisor $A$ of the smooth surface. A nonzero section has an annihilator quotient $\mathcal O_{A'}$ which is a pure Cohen–Macaulay sheaf of dimension one: it embeds in the line bundle $T$ on the Cohen–Macaulay curve $A$. As a codimension-one subscheme of a smooth surface, $A'$ is an effective Cartier divisor. Thus it is an actual subcycle of $A$; write $A=A'+B$.

The local Cartier equation gives

$$
\mathcal Hom_A(\mathcal O_{A'},\mathcal O_A)
\simeq\mathcal O_{A'}(-B).
\tag{9}
$$

Consequently the original section is a section of $T|_{A'}(-B)$ which is a unit at every generic point of $A'$. Its zero scheme is finite, so

$$
\deg(T|_{A'})-A'B\ge0.
\tag{10}
$$

This conclusion does not replace a nonreduced cycle by its reduction. Locally at a generic component, dividing by the annihilating Cartier factor removes exactly the vanishing order of the section, leaving a unit in the quotient local algebra.

If $T$ has degree zero on every component of $A$, a proper subcycle $A'$ contradicts (10) and one-connectedness. Hence $A'=A$, and its generically regular section has zero divisor of total length zero. It trivializes $T$. In particular

$$
\boxed{T\text{ numerically trivial}\quad\Longrightarrow\quad
h^0(A,T)\le1,
\quad h^0(A,T)>0\Longleftrightarrow T\simeq\mathcal O_A.}
\tag{11}
$$

For $T=\mathcal O_A$, every nonzero global function is a unit. Its finite-dimensional complex algebra of global functions is therefore a field, hence $\mathbf C$, proving $h^0(A,\mathcal O_A)=1$ as part of the same argument.

If instead $T=\mathcal O_A(-K)$ with $K$ nef and $KA>0$, (10) is impossible for every $A'$. For a proper subcycle its left side is $-KA'-A'B<0$, and for $A'=A$ it is $-KA<0$. Therefore

$$
\boxed{H^0(A,\mathcal O_A(-K))=0.}
\tag{12}
$$

## Actual Cartier descent

For use when descent was not assumed, let $e=KA>0$ and suppose

$$
2e^2<V.
\tag{13}
$$

Every $\pi$-exceptional prime $R$ is a $(-2)$-curve with $KR=0$. Hodge index applied after projection orthogonal to $K$ gives

$$
(AR)^2\le\left(\frac{e^2}{V}-A^2\right)(-R^2)
=\frac{2e^2}{V}<1.
\tag{14}
$$

Since $AR$ is integral, it is zero. Both $A$ and $-A$ are consequently relatively nef.

For a minimal resolution of rational surface singularities, relative nefness gives relative generation and vanishing of the first direct image; see [Nakayama, Theorem 3.1, printed pp. 320–321](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms140301.pdf#page=28). A relatively generated section of $\mathcal O_\Sigma(A)$ nonzero at one point of an exceptional fibre is nonzero on that whole fibre: its degree-zero restrictions are constant on the rational components, and their intersection tree is connected. Properness then permits shrinking downstairs so that this section trivializes the line bundle on the entire inverse image. These local trivializations descend $\mathcal O_\Sigma(A)$ to a line bundle on $S$. The defining section of $A$ descends using $\pi_*\mathcal O_\Sigma=\mathcal O_S$, so its zero scheme is an effective Cartier divisor $\bar A$ with $\pi^*\bar A=A$.

Relative vanishing for $-A$ and the divisor sequence give

$$
\pi_*\mathcal O_A=\mathcal O_{\bar A},\qquad
R^1\pi_*\mathcal O_A=0.
\tag{15}
$$

The second equality also follows from rationality and the absence of second direct images for a map with fibres of dimension at most one. The same statements hold for every multiple of $A$. This is the full scheme descent proved in [the fixed-chain interface](degree-two-fixed-chain-residual-vanishing.md#cartier-descent), and previously used for [Cartier Francia cycles](even-cover-francia-cycle-character.md#cartier-descent-through-the-actual-du-val-surface).

When Cartier descent is assumed from the outset, $\pi^*\bar A$ already has degree zero on every exceptional curve. The same relative-vanishing argument gives (15) without condition (13).

In particular $\bar A\subset S\subset X$ is an actual codimension-two lci subscheme, since it is Cartier on the Cartier surface $S$. Singularity of $S$ does not change that regular-sequence statement. When $e=2$, condition (13) is exactly $V>8$, supplying the descent required for (4).

## The line-bundle budget on the descended curve

Assume the hypotheses of (3), and write

$$
e=KA=2g-2>0,\qquad g=p_a(A)\ge2,
\qquad L=H|_{\bar A},\qquad T=\mathcal O_{\bar A}(\bar A).
\tag{16}
$$

Adjunction on $\Sigma$ gives the equality $e=2g-2$, because $A^2=0$. Equation (15) preserves $\chi(\mathcal O)$, so $p_a(\bar A)=g$. Adjunction for the lci curve in the Cartier surface gives

$$
\omega_{\bar A}=L\otimes T.
\tag{17}
$$

The pullback of $T$ is $N=\mathcal O_A(A)$. By nefness and (6), $N$ has degree zero on every component. Projection formula, (11) and (12) therefore give

$$
h^0(\bar A,T^j)\le1\quad(j\in\mathbf Z),
\qquad h^0(\bar A,L^{-1})=0,
\qquad h^0(\bar A,\mathcal O_{\bar A})=1.
\tag{18}
$$

Riemann–Roch and duality on the Gorenstein curve now yield

$$
\chi(LT^{-j})=g-1,\qquad
h^0(\bar A,LT^{-j})
=g-1+h^0(\bar A,T^{j+1})\le g.
\tag{19}
$$

No triviality or torsion order of $N$ or $T$ is assumed. Their nonreduced degree-zero sections are controlled by (11), not by a reduced-curve estimate.

## The first actual ideal-power neighborhood

Let $I=I_{\bar A/X}$ and set $F=I/I^2$. Since $\bar A$ is Cartier in $S$, its conormal sequence consists of line bundles:

$$
0\longrightarrow L^{-1}\longrightarrow F\longrightarrow T^{-1}\longrightarrow0.
\tag{20}
$$

Put $E=F\otimes L$. Equations (18)–(20) give

$$
h^0(\bar A,E)\le g+1,\qquad
\chi(E)=\chi(\mathcal O_{\bar A})+\chi(LT^{-1})=0.
\tag{21}
$$

The actual first neighborhood $W_2=V(I^2)\subset X$ has

$$
0\longrightarrow E\longrightarrow\mathcal O_{W_2}(H)
\longrightarrow L\longrightarrow0,
\qquad
h^0(W_2,H)\le2g+1,
\qquad\chi(W_2,H)=g-1.
\tag{22}
$$

Suppose, for contradiction, that $r\ge4g+4$. Its actual ambient restriction rank is at most $2g+1$, so twice that rank is strictly smaller than $r-1$. The [section-atomic scheme theorem](section-atomic-serre-cohomology.md#result) gives

$$
H^1(W_2,H)=0,\qquad h^0(W_2,H)=g-1.
\tag{23}
$$

This uses the full neighborhood defined by $I^2$. It assumes neither that $\bar A$ is fixed nor that ambient sections generate its conormal bundle.

## The second actual ideal-power neighborhood

The regular embedding identifies $I^2/I^3$ with $\operatorname{Sym}^2F$. Put $G=\operatorname{Sym}^2F\otimes L$. The exact line-bundle extension (20) supplies a filtration of $G$ with successive quotients

$$
L^{-1},\qquad T^{-1},\qquad LT^{-2}.
\tag{24}
$$

Equations (18)–(19) give

$$
h^0(\bar A,G)\le g+1,\qquad
\chi(G)=-3(g-1).
\tag{25}
$$

Indeed the three Euler characteristics are $-3(g-1)$, $-(g-1)$ and $g-1$. The actual second neighborhood $W_3=V(I^3)$ has

$$
0\longrightarrow G\longrightarrow\mathcal O_{W_3}(H)
\longrightarrow\mathcal O_{W_2}(H)\longrightarrow0.
\tag{26}
$$

Combining (23), (25) and (26),

$$
\boxed{h^0(W_3,H)\le2g,\qquad
\chi(W_3,H)=-2(g-1)<0.}
\tag{27}
$$

The negative Euler characteristic forces $H^1(W_3,H)\ne0$. But its actual ambient restriction rank is at most $2g$, and $4g<r-1$ under the assumed $r\ge4g+4$. Atomicity forces the opposite vanishing. This contradiction proves $r\le4g+3=2e+7$, which is (3).

The two neighborhoods are actual closed subschemes of the smooth threefold, defined by powers of the ideal of its actual lci curve. No primitive multiple-curve extension, splitting of (20), surjectivity onto intrinsic first jets, or lifting of a formal section enters the proof. The negative Euler characteristic in (27) makes a separate analysis of the connecting map unnecessary.

## The source consequence

For a degree-two nef square-zero cycle, numerical one-connectedness follows from (6)–(8), and $V>8$ supplies actual Cartier descent. Equation (3) then gives $r\le11$. This proves (4).

In the actual minimum-selector range $V\ge730$, Riemann–Roch and Miyaoka nonnegativity give $r=(2V+c_2(X)H)/12\ge V/6\ge12$. Thus no effective nef cycle with $KA=2$, $A^2=0$ exists. The reduced degree-two selected fixed blocks of [the chain classification](degree-two-fixed-chain-residual-vanishing.md#nefness-and-the-chain-structure) are nef and hence excluded, including both the integral and reducible alternatives. The same conclusion applies to any separately constructed nonreduced parabolic degree-two cycle once its nefness and numerical data are established.

Now let $A$ be any primitive connected effective nef square-zero cycle with $0<e=KA<\sqrt{V/2}$. Equations (8) and (13) supply one-connectedness and Cartier descent, so

$$
r\le2e+7<\sqrt{2V}+7.
\tag{28}
$$

For $V\ge730$, one has $\sqrt{2V}\le V/12$ and $7<V/12$, so the right side is strictly below $V/6\le r$. This contradiction proves (5).

The selected fixed forest therefore has canonical degree at most one in each connected reduced component. Every positive component in it has degree and arithmetic genus one, and no two such components can be joined through selected null curves. This does not bound the number of disconnected degree-one blocks, their multiplicities, the remaining negative-definite null configurations, or fixed components with larger intrinsic section spaces. An absolute moving-volume or Hodge bound remains open.
