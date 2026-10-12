# Finiteness on a linear Hessian locus

Date: 2026-10-12. Status: a complete new deduction for fixed linear subspaces of the rank-two Hessian locus, pending independent review. The projective intersection cubic may be singular. The algebraic dichotomy below is unconditional; its zero-cubic geometric alternative uses strict Chern positivity.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold. Put

$$
V=N^1(X)_{\mathbf R},\qquad
T(a,b,c)=abc,\qquad F(v)=T(v,v,v),\qquad
q_v(a,b)=T(v,a,b).
$$

Thus $\operatorname{Hess}F(v)=6q_v$. Assume

$$
c_2(X)D>0\qquad\text{for every }0\ne D\in\operatorname{Nef}(X)_{\mathbf R}.
\tag{1}
$$

**Theorem.** Let $U\subset V$ be any fixed real linear subspace such that $\operatorname{rank}q_u\le2$ for every $u\in U$. Only finitely many primitive type-III contractions with normal exceptional divisor $E$ satisfy $[E]\in\mathbf P(U)$.

More precisely, if $U$ contains such an exceptional class, at least one of the following alternatives holds:

* There is a fixed codimension-two subspace $K\subset V$ such that every rank-two $q_u$ has kernel $K$. This alternative contributes at most two contraction rays and does not need (1).
* The cubic vanishes identically on $U$. Every exceptional divisor in this alternative has $E^3=0$, and (1) gives a uniform bound on $H^2E$ for any fixed ample integral $H$.

Consequently, if the complex projective locus

$$
R_2=\{[v]\in\mathbf P(V_{\mathbf C}):\operatorname{rank}q_v\le2\}
$$

is a finite union of projective linear subspaces, then all normal primitive type-III contractions on $X$ are finite. More generally, the same conclusion holds for the contractions whose exceptional classes lie in the union of the linear irreducible components of $R_2$.

This controls linear components of every dimension, including ones contained in $V(F)$ with varying Hessian kernels. It does not control a nonlinear component merely because that component is swept out by infinitely many lines.

## Linear system of rank-two quadrics

We first give an elementary linear-algebra statement. Work over $\mathbf C$, or over $\mathbf R$ when the system contains a rank-two form of signature $(1,1)$.

**Lemma.** Let $\mathcal S\subset\operatorname{Sym}^2(W^*)$ be a linear space of forms of rank at most two, containing a rank-two form. Then one of the following holds:

* All forms use only two fixed linear coordinates; equivalently, they have a common codimension-two kernel.
* All forms have one fixed linear factor.

**Proof.** Choose a rank-two member and coordinates $(x,y,z)$ in which its matrix is

$$
A=\begin{pmatrix}J&0\\0&0\end{pmatrix},
\qquad J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

For another member write

$$
B=\begin{pmatrix}C&D\\D^{\mathsf t}&G\end{pmatrix}.
$$

The first-order terms of the three-by-three minors of $A+tB$ give $G=0$. Since its upper-left block is invertible over the formal Laurent-series field, the Schur complement then gives

$$
D^{\mathsf t}(J+tC)^{-1}D=0,
\qquad
D^{\mathsf t}\operatorname{adj}(J+tC)D=0.
\tag{2}
$$

Write the two rows of $D$ as $d,e$. The constant coefficient in (2) is

$$
d^{\mathsf t}e+e^{\mathsf t}d=0.
$$

Equivalently, the product of the two corresponding linear polynomials is zero. Hence $d=0$ or $e=0$.

As $B$ varies, the possible $D$ form a linear space contained in the union of these two row subspaces. A linear space over an infinite field contained in a union of two subspaces lies in one of them. If every $D$ is zero, the entire system uses only $x,y$, proving the first alternative.

Otherwise, exchange $x,y$ if necessary so that every $e=0$ and some $d\ne0$. The coefficient of $t$ in (2) gives $C_{22}d^{\mathsf t}d=0$. Thus $C_{22}=0$ whenever $d\ne0$. Adding a member with nonzero $d$ to any member with $d=0$ shows that $C_{22}=0$ for that member as well. Every matrix in the system now has nonzero entries only in its first row and column. Its quadratic form is divisible by $x$, proving the second alternative. $\square$

This is a statement about the given linear system, rather than about a different bounded-rank system obtained by an unrelated change of parameters. The argument supplies the common kernel or common factor directly.

## Cubic compatibility

**Proposition.** Let $T\in\operatorname{Sym}^3(V^*)$ and let $U\subset V$ be linear. Suppose that the forms $q_u=T(u,-,-)$ have rank at most two and that one has rank two. Under the same field convention as the lemma, either these forms have a common codimension-two kernel or $F|_U=0$.

**Proof.** Only the common-factor alternative of the lemma needs consideration. Write

$$
q_u=\ell\otimes m_u+m_u\otimes\ell,
\tag{3}
$$

where $0\ne\ell\in V^*$ is fixed. The representation makes $u\mapsto m_u$ linear, since multiplication by the nonzero linear polynomial $\ell$ is injective.

The full symmetry of $T$ gives, for every $u,v\in U$,

$$
\ell(v)m_u-\ell(u)m_v
=\bigl(m_v(u)-m_u(v)\bigr)\ell.
\tag{4}
$$

If $\ell|_U\ne0$, fix $v\in U$ with $\ell(v)\ne0$. Equation (4) puts every $m_u$ in the fixed space $\langle\ell,m_v\rangle$. This space has dimension two because a rank-two member exists. Hence all $q_u$ have the fixed codimension-two kernel

$$
K=\ker\ell\cap\ker m_v.
$$

If $\ell|_U=0$, equation (3) instead gives

$$
F(u)=q_u(u,u)=2\ell(u)m_u(u)=0
\qquad(u\in U).
$$

This proves the dichotomy. $\square$

No smoothness, irreducibility, nonconicality, or nondegeneracy assumption on the cubic was used. In the intersection-cubic setting an ample $H$ does provide a nondegenerate $q_H$ by Hodge index. It gives an additional dimension restriction in the common-kernel alternative:

$$
q_H(u,-)=q_u(H,-)\in K^\perp\subset V^*,
$$

and $q_H:V\to V^*$ is injective. Therefore $\dim U\le2$ in that alternative. In particular, a linear Hessian subspace of vector-space dimension at least three that contains a rank-two point must be contained in $V(F)$.

## Contraction geometry

For a normal exceptional divisor $E$ of a primitive type-III contraction, let $p:E\to B$ be the conic ruling and let $g=g(B)$. The ambient restriction image in $N^1(E)$ is two-dimensional. Its basis can be taken to be $K_E$ and a fibre divisor, whose intersection matrix is

$$
\begin{pmatrix}K_E^2&-2\\-2&0\end{pmatrix}.
$$

Thus $q_E$ has rank two and real signature $(1,1)$, and its kernel is the kernel of ambient restriction. These are precisely the numerical inputs in [Uehara, Fact (iii), arXiv p. 6](https://arxiv.org/pdf/math/0312498#page=6); see also the geometric-input section of [smooth-cubic-type-iii-finiteness.md](smooth-cubic-type-iii-finiteness.md). Hence the real version of the preceding algebra applies whenever $U$ contains an actual exceptional class.

If the common-kernel alternative holds, every ruling ray annihilates $K$. These rays lie in the fixed two-dimensional space $K^\perp\subset N_1(X)_{\mathbf R}$. The closed cone

$$
\overline{\operatorname{NE}}(X)\cap K^\perp
$$

is pointed and has at most two extremal rays. An extremal ray of the full curve cone lying in this subspace remains extremal in the intersection. This proves the asserted bound of two contraction rays.

Now suppose $F|_U=0$. Adjunction and threefold Riemann–Roch give

$$
2E^3+c_2(X)E=12\chi(\mathcal O_E)=12(1-g).
$$

It follows that

$$
c_2(X)E=12(1-g)\le12.
\tag{5}
$$

Fix a very ample integral $H$ and write $h=H^3$, $c=c_2(X)H$. Assumption (1), applied to the compact nef slice $H^2D=1$, supplies $\varepsilon>0$ such that

$$
c_2(X)D\ge\varepsilon H^2D\qquad(D\text{ nef}).
$$

[Uehara, Lemma 1.7, arXiv p. 8](https://arxiv.org/pdf/math/0312498#page=8) gives $E+4H$ nef. Combining this with (5) yields

$$
\varepsilon\bigl(H^2E+4h\bigr)
\le c_2(X)E+4c
\le12+4c,
$$

and therefore the uniform degree bound

$$
\boxed{H^2E\le\frac{12+4c}{\varepsilon}.}
\tag{6}
$$

Bounded degree contains only finitely many exceptional divisors on fixed $X$, by [Uehara, Lemma 1.8(ii), arXiv p. 8](https://arxiv.org/pdf/math/0312498#page=8). Each fixed normal exceptional divisor has at most two contraction rays by the same common-kernel cone argument applied to that divisor. This proves the theorem.

For a complex linear component $\mathbf P(U_{\mathbf C})$ of $R_2$, all real exceptional classes lie in the real linear subspace $U_{\mathbf C}\cap V$. Apply the theorem to that subspace. No assumption that each complex component is itself defined over $\mathbf R$ or $\mathbf Q$ is needed. There are only finitely many irreducible components, proving the stated consequence for the linear components.

## Varying kernel with the ample signature

The common-kernel conclusion by itself is false even for irreducible nonconical cubics admitting the ample Hessian signature. The failure can also occur in the remaining positive sign $HE^2>0$.

For any integer $s\ge1$, consider

$$
F=x(y_1^2-y_2^2)+\sum_{j=1}^s z_j^3
\tag{7}
$$

in $n=s+3$ real variables. It is irreducible over $\mathbf C$: viewed as a polynomial in $x$, its coefficient $y_1^2-y_2^2$ and constant term $\sum z_j^3$ are coprime, so it is a primitive linear polynomial over the fraction field of the remaining variables.

Choose $b>0$ with $b^2>s$ and put

$$
H=(1,b,0,-1,\ldots,-1).
$$

Then $F(H)=b^2-s>0$, and the Hessian at $H$ is the block diagonal matrix

$$
\begin{pmatrix}
0&2b&0\\
2b&2&0\\
0&0&-2
\end{pmatrix}
\oplus(-6I_s).
$$

Its first two-by-two block has negative determinant. Therefore $q_H$ is nondegenerate of signature $(1,n-1)$; in particular $F$ is nonconical.

Let

$$
U=\{x=z_1=\cdots=z_s=0\}.
$$

For $E=(0,a_1,a_2,0,\ldots,0)\ne0$, the Hessian has the only nonzero block

$$
\begin{pmatrix}
0&2a_1&-2a_2\\
2a_1&0&0\\
-2a_2&0&0
\end{pmatrix}.
$$

It has rank two and signature $(1,1)$, while

$$
\ker q_E=\{x=0,\ a_1y_1-a_2y_2=0\}
$$

varies with $[a_1:a_2]$. Moreover,

$$
q_H(E,E)=\frac{a_1^2-a_2^2}{3}>0
\qquad\text{when }a_1^2>a_2^2.
$$

Thus the positive Hodge sign does not restore a common kernel. Its expected consequence still holds: $\ker q_E\subset E^{\perp_{q_H}}$ is negative definite for these positive vectors. Nevertheless $F|_U=0$, exactly as the dichotomy requires.

For clarity, the whole rank-two locus of (7) is also elementary. The first three-by-three Hessian block has determinant $8x(y_1^2-y_2^2)$ and has rank at least two whenever $(x,y_1,y_2)\ne0$. Hence $R_2$ consists of the three lines

$$
z_1=\cdots=z_s=0,
\qquad x=0\ \text{or}\ y_1=y_2\ \text{or}\ y_1=-y_2,
$$

together with the coordinate points and lines in the $z$-space supported on at most two coordinates. The cubic has the two singular points $[0:1:1:0:\cdots:0]$ and $[0:1:-1:0:\cdots:0]$, both of Hessian rank two. Thus this family lies outside the hypothesis excluding singular points of $F$ from $R_2$.

This is an algebraic family, not an assertion that its members occur as Calabi–Yau intersection forms. If one did occur with strict Chern positivity, the theorem would control all its normal primitive type-III contractions, since its $R_2$ is a finite union of linear subspaces.

## Remaining scope

The argument removes varying kernels on a fixed linear Hessian component as a source of infinitely many contractions under (1). It does not make the Hessian kernels constant in general, and it does not require the binary restriction of the cubic to be squarefree.

Without (1), the common-kernel alternative still contributes at most two rays, but bounded $c_2(X)E$ in the zero-cubic alternative need not bound $H^2E$. With (1), nonlinear positive-dimensional components of $R_2$ remain outside this result. No bound uniform over Calabi–Yau threefolds, and no general realization claim for (7), is made.

Only this new work note was created. Existing notes and summaries were not changed.
