# Cubic prolongation and polar rank obstruction

Date: 2026-10-23. Status: new algebraic construction with a complete argument, pending independent review. The construction shows that a large cubic prolongation, absence of quadrics of rank at most four, and the Calabi–Yau-shaped Gorenstein Hilbert data do not bound embedding dimension or degree. Its projective schemes are nonreduced; they are not Calabi–Yau threefolds in the research question.

## Result

For every integer $b\ge8$, there is a standard graded Gorenstein $\mathbf C$-algebra $R_b$ of dimension four with

\[
\operatorname{Hilb}_{R_b}(t)
=\frac{1+bt+4bt^2+bt^3+t^4}{(1-t)^4},
\qquad a(R_b)=0.
\tag{1}
\]

Write $P_b=\mathbf C[x_1,\ldots,x_b,t_0,\ldots,t_3]$, $J_b=\ker(P_b\to R_b)$, and $r=b+4$. Then:

* Every nonzero quadric in $(J_b)_2$ has rank at least five.
* The cubic prolongation

    \[
    \mathcal T_b
    :=\{G\in(P_b)_3:\partial_vG\in(J_b)_2
    \text{ for every constant direction }v\}
    \tag{2}
    \]

    satisfies

    \[
    \dim\mathcal T_b\ge\binom{b+2}{3}-4b^2.
    \tag{3}
    \]

    Every nonzero polar quadric of every $G\in\mathcal T_b$ therefore has rank at least five. In particular, the lower bound in (3) is positive for $b\ge21$ and grows cubically.
* The projective scheme $Z_b=\operatorname{Proj}R_b\subset\mathbf P^{b+3}$ is a nondegenerate, arithmetically Gorenstein three-dimensional scheme with $\omega_{Z_b}\simeq\mathcal O_{Z_b}$ and Hilbert polynomial

    \[
    P_{Z_b}(m)=\frac{V_b}{6}m^3+\frac{c_b}{12}m,
    \qquad V_b=6b+2,\qquad c_b=44.
    \tag{4}
    \]

    Thus $0<c_b<V_b$, while degree and codimension are unbounded. Here $c_b$ denotes only the Hilbert linear coefficient; it is not asserted to be a tangent-bundle Chern number.

The reduced support of $Z_b$ is $\mathbf P^3$. In particular, $Z_b$ is nonreduced, not normal, and not integral. This is an obstruction to an argument using only the listed algebraic conditions, not a counterexample to boundedness for smooth Calabi–Yau threefolds.

## Point configuration

Let $U$ be a $b$-dimensional vector space. Put $S=\operatorname{Sym}U$, considered as the ring of constant-coefficient differential operators on $\operatorname{Sym}U^*$. Choose $m=4b$ general points

\[
\Gamma=\{[\ell_1],\ldots,[\ell_m]\}\subset\mathbf P(U^*).
\]

The following three properties hold simultaneously on a nonempty Zariski open subset of the configuration space:

\[
\ell_1,\ldots,\ell_m\text{ span }U^*,
\qquad \ell_1^2,\ldots,\ell_m^2\text{ are linearly independent},
\tag{5}
\]

and no nonzero quadric of rank at most four vanishes on every point of $\Gamma$.

For the independence assertion, $4b\le\binom{b+1}{2}$ when $b\ge7$. The squares of all linear forms span $\operatorname{Sym}^2U^*$: the diagonal squares and the squares $(y_i+y_j)^2$ already span it. Consequently one can select $4b$ independent squares. Independence is open, while spanning $U^*$ is also a nonempty open condition. The configuration space is irreducible, so these conditions can be imposed together.

For the rank assertion, the projective variety of symmetric quadrics of rank at most four in $b$ variables has dimension $4b-7$. Indeed, its rank-four stratum is obtained by choosing a four-dimensional quotient of $U$ and a nondegenerate quadratic form on it, up to scale; its dimension is

\[
4(b-4)+\binom{5}{2}-1=4b-7.
\]

Consider the incidence of a nonzero quadric of rank at most four and $m$ ordered points on its zero locus. Every such zero locus has dimension $b-2$, so the incidence has dimension at most

\[
4b-7+m(b-2)<m(b-1)=\dim\bigl(\mathbf P(U^*)\bigr)^m.
\tag{6}
\]

Its image in the configuration space is closed because the quadric parameter space is projective. Its complement is therefore a nonempty open set, proving the last assertion.

## Apolar algebra

Choose nonzero scalars $a_i$ and set

\[
F=\sum_{i=1}^{m}a_i\ell_i^4,
\qquad A_F=S/\operatorname{Ann}(F).
\tag{7}
\]

The middle catalecticant is

\[
S_2\longrightarrow\operatorname{Sym}^2U^*,
\qquad q\longmapsto q(\partial)F
=12\sum_i a_iq(\ell_i)\ell_i^2.
\tag{8}
\]

The evaluation map $S_2\to\mathbf C^m$ is surjective by the independence in (5), and the final map in (8) is injective because the same squares are independent and all $a_i$ are nonzero. Hence

\[
\operatorname{rank}\operatorname{Cat}_2(F)=m=4b,
\qquad \operatorname{Ann}(F)_2=I(\Gamma)_2.
\tag{9}
\]

There is no linear annihilator. To check this directly, choose $v\in U$ such that $\ell_i(v)\ne0$ for every $i$. Any relation $\sum_i d_i\ell_i^3=0$ can be differentiated in direction $v$, giving $\sum_i3d_i\ell_i(v)\ell_i^2=0$; (5) forces every $d_i=0$. Thus the cubes are independent. If $w(\partial)F=0$, their independence gives $\ell_i(w)=0$ for every $i$, and spanning in (5) gives $w=0$.

The apolar multiplication pairings

\[
(A_F)_j\times(A_F)_{4-j}\longrightarrow\mathbf C,
\qquad (p,q)\longmapsto(pq)(\partial)F
\]

are perfect by the definition of the annihilator. More explicitly, a nonzero degree-$j$ derivative of $F$ is a nonzero homogeneous polynomial of degree $4-j$, which some differential operator of that degree evaluates nontrivially. Thus $A_F$ is Artinian Gorenstein with one-dimensional socle in degree four, and

\[
h(A_F)=(1,b,4b,b,1).
\tag{10}
\]

Equation (9) and the point-configuration argument show that every nonzero quadratic annihilator has rank at least five. This avoids the mixed rank-two quadrics present in the block apolar constructions of [rank-one apolar block lifting obstruction](rank-one-apolar-block-lifting-obstruction.md).

## Cubic prolongation

First work in $S$. A cubic $G\in S_3$ has every first derivative in $I(\Gamma)_2$ exactly when

\[
dG|_{\ell_i}=0\quad\text{for }i=1,\ldots,m.
\]

These conditions impose at most $mb=4b^2$ linear equations on $S_3$. Therefore

\[
\dim\{G\in S_3:\partial_vG\in I(\Gamma)_2\ \forall v\in U^*\}
\ge\binom{b+2}{3}-4b^2.
\tag{11}
\]

Euler's identity shows that such a cubic also vanishes at every point of $\Gamma$, so this is the space of cubics singular at the points of $\Gamma$. No independence theorem for double-point conditions is needed.

Now put $R_b=A_F[t_0,t_1,t_2,t_3]$. Its defining quadrics are precisely those in (9), with no $t$ variables. A quadric has the same rank when regarded in the larger variable space. Moreover, the prolongation in the larger polynomial ring contains exactly the cubics from (11): if all $t$ derivatives of $G$ lie in $I(\Gamma)_2\subset S_2$, then

\[
G=G_0(x)+\sum_{a=0}^3t_aq_a(x).
\]

The $x$ derivatives must also be independent of $t$, forcing all derivatives of every $q_a$ to vanish. Since each $q_a$ is homogeneous of degree two, $q_a=0$. This proves (3).

For comparison, the general linear-algebra estimate in the full $r=b+4$ variables is

\[
\dim\mathcal T_b\ge\binom{r+2}{3}-r\dim(R_b)_2
=\binom{r+2}{3}-r(V_b+2r),
\tag{12}
\]

because $\dim(R_b)_2=8b+10=V_b+2r$. Thus the exact numerical form of the cubic count for a projectively normal Calabi–Yau threefold is retained. The stronger estimate (3) is also available in this construction.

## Projective scheme and scope

Polynomial extension by four variables gives (1), preserves the Gorenstein property, and changes the $a$-invariant from $4$ to $0$. The ring has depth four and no linear relations. Its projective spectrum is therefore saturated and nondegenerate, of dimension three, with trivial dualizing sheaf. Expanding (1), or using its symmetric numerator and evaluating in degrees one and two, gives (4). Its degree is the numerator evaluated at $t=1$, namely $6b+2$.

Since $A_F$ is a finite-dimensional connected graded algebra, its positive-degree ideal is nilpotent and its reduction is $\mathbf C$. Consequently

\[
(R_b)_{\mathrm{red}}=\mathbf C[t_0,t_1,t_2,t_3],
\qquad (Z_b)_{\mathrm{red}}=\mathbf P^3.
\tag{13}
\]

Nonreducedness persists on each standard projective chart: for example, the degree-zero localization at $t_0$ contains the nonzero nilpotent elements $x_i/t_0$. No normality, integrality, smoothness, or smoothability assertion is made. The construction also does not assert that $J_b$ is generated by quadrics or that an actual minimum polarization exists.

For a smooth integral threefold, cubic prolongation can be interpreted as cubics singular along the threefold and hence as equations of its secant variety. This interpretation must not be transferred to $Z_b$ without the required reduced geometry. In particular, the calculation above does not identify $\mathcal T_b$ with finite conormal torsion, nor supply a negative deformation direction or an extension of a Calabi–Yau threefold.

The conclusion is specific: cubic abundance and the exclusion of rank-at-most-four polar quadrics remain compatible with unbounded degree and embedding dimension even after imposing the displayed standard graded Gorenstein and Hilbert-polynomial identities. A successful bound from these data must use further information about the reduced projective base or another property not shared by this family.
