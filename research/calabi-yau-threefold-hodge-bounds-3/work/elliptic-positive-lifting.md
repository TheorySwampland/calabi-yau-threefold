# Positive lifting on the third elliptic neighborhood

Date: 2026-11-01. Sixth-batch continuation from `bdfb79b`. Products of actual first-normal lifts prove complete restriction to the third curve neighborhood in every degree at least four. The remaining positive obstruction is confined to three degrees and has decreasing dimension. If the evaluated quadratic-normal image has rank two in the split normal-bundle sector, the whole obstruction is one chain of length at most three. Actual global endomorphism commutators further constrain its longest possibility. No universal vanishing in degree one, smooth-member theorem without an additional geometric gate, or complete CY source-volume decrease is asserted. New deductions await separate mathematical review.

## Actual input and obstruction module

Retain the smooth elliptic degree-one witness $C$, reduced marked base point $p$, and Serre bundle from [elliptic-serre-operation.md](elliptic-serre-operation.md). Write

$$
L=H|_C=\mathcal O_C(p),\qquad N=N_{C/X},\qquad
H^0(N)=H^1(N)=0,\qquad \det N=\mathcal O_C.
$$

The inherited bundle classification makes $N$ semistable of degree zero. Choose an actual degree-one source section restricting to the canonical $\sigma\in H^0(C,L)$. The accepted Serre result gives, in every positive degree, complete first-normal restriction

$$
H^0(X,nH I_C)\twoheadrightarrow H^0(C,N^*\otimes L^n).
\tag{1}
$$

It also gives complete restriction $R_n\twoheadrightarrow H^0(C,L^n)$ and to $V(I_C^2)$, where $R_n=H^0(X,nH)$.

Set

$$
F_n=\operatorname{Sym}^2N^*\otimes L^n,
\qquad
\mu_n:H^0(X,nH I_C^2)\longrightarrow H^0(C,F_n).
$$

The exact symmetric-power calculation in [elliptic-second-threshold.md](elliptic-second-threshold.md) identifies

$$
Q_n:=H^1(X,\operatorname{Sym}^3\mathcal E(nH))
\simeq\operatorname{coker}\mu_n\quad(n\ge0),
\tag{2}
$$

where $Q_0=H^0(C,\operatorname{Sym}^2N^*)$ and the degree-zero source in $\mu_0$ is zero. For positive $n$, $H^2(X,\operatorname{Sym}^3\mathcal E(nH))=0$; self-duality then gives $Q_n=0$ for $n<0$.

Products of actual first-normal lifts in (1) show that $\operatorname{im}\mu_n$ contains

$$
\operatorname{im}\left\{
H^0(N^*L^a)\otimes H^0(N^*L^{n-a})
\longrightarrow H^0(F_n)
\right\},\qquad 1\le a<n.
\tag{3}
$$

The point is that these products belong to the actual source ideal $I_C^2$; they are not formal prescribed jets.

## The evaluation divisor of the first-normal bundle

Put $A=N^*\otimes L$ and $V_A=H^0(C,A)$. One has $\dim V_A=2$, and evaluation at $p$ is an isomorphism because $N^*$ is acyclic. The two sections are generically independent: otherwise their saturated rank-one image would be a degree-at-most-one line subbundle of the semistable degree-two bundle $A$, yet would have two sections, impossible on an elliptic curve.

The determinant of their evaluation has a length-two divisor

$$
D\in|\det A|=|L^2|.
\tag{4}
$$

Let $B$ be the common zero divisor of both sections and write $b=\deg B$. Then $b=0$ except when $N=P^{\oplus2}$ for a nontrivial two-torsion line bundle $P$, in which case $b=1$. Indeed, the split type $P\oplus P^{-1}$ has distinct section zeros unless $P=P^{-1}$; for the indecomposable type the evaluation has rank one, not zero, at its determinant zero. Equivalently, a common zero $q$ would give $h^0(A(-q))=2$, forcing the semistable degree-zero rank-two bundle $A(-q)$ to be trivial.

For $n\ge3$, consider the symmetric multiplication sheaf map

$$
V_A\otimes(N^*L^{n-1})\longrightarrow F_n.
\tag{5}
$$

Its kernel is the line bundle $L^{n-2}(B)$. Locally the relation is $(a_2,-a_1)$ between the two evaluated sections; dividing their common factor gives its saturation. The sheaf cokernel $T_n$ is killed by $I_D$: the adjugate evaluation matrix shows that multiplication by its determinant sends $A$ into the evaluation image, and hence sends every symmetric quadratic into the image of (5).

Both the domain and the kernel in (5) have vanishing $H^1$. Thus products of global sections fill the global sections of its image sheaf, and the remaining global cokernel is exactly $H^0(T_n)$. Degree calculation gives

$$
\ell(T_n)=3n-\bigl((4n-4)-(n-2+b)\bigr)=2+b.
\tag{6}
$$

This is the complete defect of these particular products, not necessarily the defect of all actual source sections in $\mu_n$.

## Complete lifting in every degree at least four

**Theorem.** In the retained actual source scope,

$$
\boxed{\mu_n\text{ is surjective for every }n\ge4.}
\tag{7}
$$

Consequently

$$
R_n\twoheadrightarrow H^0(V(I_C^3),nH),\qquad
H^1(X,\operatorname{Sym}^3\mathcal E(nH))=0
\quad(n\ge4).
$$

**Proof.** Since $D\sim2L$, the restriction kernels for the two normal bundles of degrees two and $n-2$ are

$$
(N^*L^2)(-D)=N^*,\qquad
(N^*L^{n-2})(-D)=N^*L^{n-4}.
$$

Both have zero $H^1$ for $n\ge4$, by acyclicity at exponent zero and positivity at a positive exponent. Therefore their complete global section spaces restrict onto their entire modules over the finite scheme $D$. Their products consequently surject onto $H^0(D,F_n|_D)$, and hence onto $H^0(T_n)$, since $I_D$ kills $T_n$.

These are actual products of degree-two and degree-$(n-2)$ first-normal lifts by (1). Together with the degree-one and degree-$(n-1)$ products already filling the image sheaf in (5), they fill all of $H^0(F_n)$. This proves (7), and (2) gives the remaining assertions. $\square$

Thus the positive lifting problem is now confined to degrees one, two and three. The proof uses multiplication on the entire elliptic curve and the actual source restriction maps, rather than an unsupported ACM induction for the third symmetric power.

## The defect is decreasing and uniformly finite

For $n\ge2$, the products in (3) with $a=1$ already span the fibre $F_n|_p$. Indeed, evaluation of $H^0(N^*L)$ at $p$ is an isomorphism, and evaluation of $H^0(N^*L^{n-1})$ is surjective there. Subtract such an actual product from any element of $H^0(F_n)$ to make its value at $p$ zero. The remainder is $\sigma$ times a section of $F_{n-1}$. Hence multiplication by the chosen actual source section induces a surjection

$$
\boxed{\sigma:Q_{n-1}\twoheadrightarrow Q_n\qquad(n\ge2).}
\tag{8}
$$

The second symmetric products of the two degree-one normal sections are three independent sections of $F_2$, so $\dim Q_2\le3$. Equation (6) gives $\dim Q_3\le2+b$. Together with (7) and the three-dimensional target of $\mu_1$,

$$
\boxed{3\ge\dim Q_1\ge\dim Q_2\ge\dim Q_3,
\qquad \dim Q_3\le2+b,\qquad Q_{\ge4}=0.}
\tag{9}
$$

The graded obstruction is a module over the complete curve ring

$$
A_C=\bigoplus_{n\ge0}H^0(C,L^n).
$$

Indeed, its representatives in (2) are normal terms of order two. Multiplication by any source section vanishing on $C$ gives order at least three and is zero on $V(I_C^3)$, so the ideal of $C$ annihilates the obstruction module. The complete source ring surjects onto $A_C$ in all degrees, as required for this assertion.

Its total dimension is bounded independently of $V$:

$$
\sum_n\dim Q_n\le
\begin{cases}
9,&N\ne P^{\oplus2}\text{ for nontrivial two-torsion }P,\\
12,&N=P^{\oplus2}\text{ for such }P.
\end{cases}
\tag{10}
$$

This counts the actual cohomological obstruction in its finite degree window. It is not a bound for the Hodge numbers of $X$.

## A rank-two evaluated image leaves one short central chain

Assume now

$$
N^*=P\oplus P^{-1},\qquad P^2\ne\mathcal O_C,
\tag{11}
$$

and assume that evaluation at $p$ of $\operatorname{im}\mu_1$ has rank two. This is an additional actual geometric condition; it has not been proved universally here.

Let $a_+,a_-$ be the unique nonzero sections of $LP,LP^{-1}$, with distinct zeros $q_+,q_-$. Then $D=q_++q_-$ and

$$
\tau=a_+a_-\in H^0(C,L^2)
$$

is nonzero at $p$. The cokernel $T_3$ from (5) is one line at each of $q_+,q_-$, corresponding to the missing pure quadratic direction there.

The pure summands of $F_1$ are $LP^2$ and $LP^{-2}$. Their unique sections do not vanish at $q_+$ and $q_-$, respectively: equality of the relevant degree-one zero divisors would force $P$ trivial. The rank-two evaluated-image assumption says exactly that both pure coefficients can be varied independently. Choose a complete quadratic curve section nonzero at $q_+$ and $q_-$; it lifts to an actual source quadratic. Its product with $\operatorname{im}\mu_1$ fills both lines of $T_3$. Therefore

$$
\boxed{Q_3=0.}
\tag{12}
$$

The kernel of evaluation $H^0(F_1)\to F_1|_p$ is the single central line $\mathbf C\sigma xy$. Thus $Q_1$ is generated by its class and has dimension at most one. The degree-zero space $Q_0$ is the invariant line $\mathbf Cxy$, and multiplication by $\sigma$ surjects onto $Q_1$. Equations (8) and (12) now identify the whole graded obstruction, as a $\mathbf C[\sigma]$-module, with

$$
\boxed{Q\simeq\mathbf C[\sigma]/(\sigma^\ell),\qquad 1\le\ell\le3.}
\tag{13}
$$

The mixed product of the two first-normal sections is $\tau xy$, which belongs to $\operatorname{im}\mu_2$. Thus $\tau$ annihilates the generator $xy$ of this module, and every degree-three curve-ring element annihilates it by (12). This specifies its actual curve-ring action more precisely than a dimension bound.

## Global commutators constrain the longest chain

Continue under (11). If $\mu_1$ is surjective, all positive $Q_n$ vanish by (8). Otherwise its image has dimension two. Choose nonzero sections $A\in H^0(LP^2)$ and $C_-\in H^0(LP^{-2})$. In compatible local frames the image has a basis

$$
f_1=A x^2+\lambda\sigma xy,\qquad
f_2=C_- y^2+\nu\sigma xy,
\qquad\lambda,\nu\in\mathbf C.
\tag{14}
$$

Here the displayed pure components denote the corresponding line summands of $F_1$; their product $AC_-$ is an ordinary section of $L^2$.

Each form in (14) lifts to an actual section of $\operatorname{Sym}^2\mathcal E(H)$ by the Serre sequence, and hence to a trace-free global endomorphism of $\mathcal E$ with twist $H$. The determinant trivialization identifies the commutator of trace-free rank-two endomorphisms with the binary quadratic Poisson bracket, up to a fixed nonzero scalar. Rescaling that actual commutator if necessary, its restriction is

$$
\{f_1,f_2\}
=2\nu\sigma A x^2+4AC_-xy+2\lambda\sigma C_-y^2.
$$

Subtract the restrictions of the actual products $2\nu\sigma f_1$ and $2\lambda\sigma f_2$. The resulting actual degree-two normal form is

$$
\boxed{4(AC_- -\lambda\nu\sigma^2)xy\in\operatorname{im}\mu_2.}
\tag{15}
$$

This is global endomorphism multiplication on $X$, not a formal vector-field construction.

The image of $\mu_2$ already contains the three independent products of $a_+,a_-$ and the two sections $\sigma f_1,\sigma f_2$. These five sections are independent: evaluation at $p$ is an isomorphism on the first three, while the latter two vanish there and are independent. Their missing one-dimensional quotient is represented by the central form $\sigma^2xy$. Since $\tau xy$ is already among the first three, (15) proves

$$
\boxed{AC_- -\lambda\nu\sigma^2\notin\mathbf C\tau
\quad\Longrightarrow\quad Q_2=0.}
\tag{16}
$$

In the order-three torsion case, choose the trivialization of $P^3$ and scale the pure sections so that $AC_- =\tau$. Then

$$
\boxed{P\text{ of order three and }\lambda\nu\ne0
\quad\Longrightarrow\quad Q_2=0.}
\tag{17}
$$

Thus a surviving length-three chain in (13) requires $\lambda\nu=0$ in this case. Equivalently, the actual quadratic-normal pencil contains a nonzero pure quadratic generator in one of the two distinguished normal summands. The converse is not asserted: this degeneracy condition need not make $Q_2$ nonzero.

## Remaining degree-one question

The global product argument completely settles degrees at least four and bounds the remaining actual obstruction. Under the evaluated rank-two condition, degree three is settled as well, and the endomorphism algebra restricts the possible degree-two failure. The map $\mu_1$ itself may still have a one-dimensional central cokernel in that sector.

A rank-two evaluated image can nevertheless suffice for geometric smoothness arguments without full $\mu_1$-surjectivity; that is a separate actual ruled-surface and global-member gate. Without such a gate, neither the uniform finite cohomology window nor the commutator identity proves the existence of a suitable smooth second-subtraction member. The source-recovery and unrestricted Hodge-bound problems remain open.
