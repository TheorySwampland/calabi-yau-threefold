# A Lorentzian Hessian germ at a smooth cubic point

Date: 2026-10-13. Status: complete algebraic deduction as written, pending independent review. This note concerns the rank-two Hessian locus near a smooth real point of the cubic that has positive norm for a fixed Lorentzian polarization. It neither proves a global contraction finiteness theorem nor asserts realization of its examples by a Calabi–Yau threefold.

## Result

Let $V$ be a finite-dimensional real vector space, let $T\in\operatorname{Sym}^3(V^*)$, and put

$$
F(v)=T(v,v,v),\qquad q_v=T(v,-,-),\qquad
R_2=\{[v]\in\mathbf P(V_{\mathbf C}):\operatorname{rank}q_v\le2\}.
$$

Suppose $q_H$ has signature $(1,\dim V-1)$ for some $H\in V$. Let $0\ne\alpha\in V$ satisfy

$$
F(\alpha)=0,\qquad \alpha^2:=T(\alpha,\alpha,-)\ne0,
\qquad\operatorname{rank}q_\alpha=2,
\qquad q_H(\alpha,\alpha)>0.
\tag{1}
$$

Define the kernel $K=\ker q_\alpha$ and the vertex of the cubic restricted to that kernel by

$$
K_0=\{u\in K:T(u,K,K)=0\}.
\tag{2}
$$

**Theorem.** Exactly one of the following local descriptions applies.

* If $K_0\ne0$, the complex analytic germ of $R_2$ at $[\alpha]$ is the projective linear space $\mathbf P(\mathbf R\alpha\oplus K_0)_{\mathbf C}$. The cubic vanishes identically on this linear space. In particular, every irreducible component of $R_2$ passing through $[\alpha]$ is this linear component.
* If $K_0=0$, the projective Zariski tangent space of $R_2$ at $[\alpha]$ has dimension at most one and intersects $T_{[\alpha]}V(F)$ only at zero. Consequently, every curve component through $[\alpha]$ is smooth there and meets $V(F)$ transversely, and no higher-dimensional component passes through $[\alpha]$.

Thus a nonlinear Hessian component passing through a point satisfying (1) must be a curve that is smooth and transverse to the cubic there. Nonlinear components are possible; an explicit example appears below. No hypothesis on the global singular locus of $V(F)$ is needed.

## Coordinate proof

Write $a=\alpha$. Choose $b\in V$ with $T(a,a,b)=1$. Replacing $b$ by $b-\tfrac12T(a,b,b)a$ makes $T(a,b,b)=0$. Because $T(a,a,a)=0$, this replacement preserves $T(a,a,b)=1$. The restriction of $q_a$ to $\langle a,b\rangle$ is

$$
\begin{pmatrix}0&1\\1&0\end{pmatrix},
$$

and therefore $V=\langle a,b\rangle\oplus K$. In the resulting coordinates $v=xa+yb+z$, $z\in K$, write

$$
F(x,y,z)=3x^2y+A y^3+3y^2\ell(z)+3yQ(z,z)+C(z,z,z),
\tag{3}
$$

where $\ell\in K^*$, $Q\in\operatorname{Sym}^2(K^*)$, and $C=T|_{K^3}$. Set

$$
d=Ay+\ell(z),\qquad b_v=y\ell+Q(z,-),\qquad C_z=C(z,-,-).
$$

The form $q_v$ has block matrix

$$
q_v=
\begin{pmatrix}
y&x&0\\
x&d&b_v\\
0&b_v^{\mathsf t}&yQ+C_z
\end{pmatrix}.
\tag{4}
$$

Near $a=(1,0,0)$, the upper-left two-by-two block is invertible. Its inverse has bottom-right entry $-y/(x^2-yd)$. The Schur-complement condition for rank at most two is consequently

$$
C_z+yQ+\frac{y}{x^2-yd}\,b_v\otimes b_v=0.
\tag{5}
$$

This equation is valid throughout a complex analytic neighborhood of $a$ where $x^2-yd\ne0$.

Write $H=h_xa+h_yb+h_z$. Since $q_H(a,a)=h_y$, hypothesis (1) says $h_y>0$. Every $u\in K$ is $q_H$-orthogonal to $a$, because

$$
q_H(a,u)=T(H,a,u)=0.
$$

The Lorentzian signature and the positive norm of $a$ imply that $q_H|_K$ is negative definite. For $u\in K_0$, the full symmetry of $C$ gives $C(h_z,u,u)=0$, so

$$
0>q_H(u,u)=h_yQ(u,u)\qquad(0\ne u\in K_0).
\tag{6}
$$

In particular $Q|_{K_0}$ is negative definite.

Suppose first that $K_0\ne0$, and fix a nonzero real $u\in K_0$. Evaluating (5) on $(u,u)$ gives

$$
y\left(Q(u,u)+\frac{b_v(u)^2}{x^2-yd}\right)=0.
\tag{7}
$$

At $a$, the expression in parentheses equals the nonzero constant $Q(u,u)$. It remains nonzero in a sufficiently small complex neighborhood. Hence every point of $R_2$ in that neighborhood has $y=0$. Equation (5) now reduces to $C_z=0$, which is precisely $z\in(K_0)_{\mathbf C}$. Conversely, every vector with $y=0$ and $z\in(K_0)_{\mathbf C}$ has rank at most two by (4), and its cubic value is zero by (3). This proves the first alternative, including equality of the reduced local germs. The global linear space just obtained is contained in $R_2$; equality of the local germs forces it to be the unique irreducible component through $[a]$.

Suppose instead that $K_0=0$. Work in the chart $x=1$. The linearization of (5) at $a$ is

$$
\delta y\,Q+C_{\delta z}=0.
\tag{8}
$$

The map $\delta z\mapsto C_{\delta z}$ is injective, so the solution space of (8) has dimension at most one. Moreover, $dF_a=3\,dy$. A tangent vector also lying in $T_{[a]}V(F)$ has $\delta y=0$, and then injectivity gives $\delta z=0$. A curve through this point therefore has tangent dimension one and is smooth; its tangent is transverse to $V(F)$. This proves the second alternative. $\square$

## Nonlinear example

Consider the irreducible real cubic

$$
F(x,y,z)=3x^2y-3yz^2+z^3,
\qquad H=(1,1,0),\qquad \alpha=(1,0,0).
\tag{9}
$$

Irreducibility follows by viewing $F$ as a primitive linear polynomial in $y$: its coefficient $3(x^2-z^2)$ and constant term $z^3$ are coprime. The matrices are

$$
q_{(x,y,z)}=
\begin{pmatrix}
y&x&0\\
x&0&-z\\
0&-z&-y+z
\end{pmatrix},
\qquad
q_H=
\begin{pmatrix}
1&1&0\\
1&0&0\\
0&0&-1
\end{pmatrix}.
$$

Thus $q_H$ has signature $(1,2)$, $F(H)=3>0$, and $\alpha$ satisfies (1). Here $K$ is the $z$-axis, $C=z^3$, and $K_0=0$. The rank-two locus is the irreducible plane cubic

$$
\det q_v=x^2(y-z)-yz^2=0.
\tag{10}
$$

Near $\alpha$, in the chart $x=1$, it is the nonlinear smooth curve

$$
y=\frac{z}{1-z^2}.
$$

Its tangent has $dy=dz\ne0$, so it meets $F=0$ transversely. The ambient cubic is singular at $[0:1:0]$, where its Hessian has rank two. For every $t>0$, $\alpha+tH=(1+t,t,0)$ has positive cube and Lorentzian Hessian, so $\alpha$ also lies on the boundary of this positive-signature region. This example is purely algebraic; no Calabi–Yau realization or nef-cone realization is claimed.

The same example prevents extending the local linearity alternative to every square-zero real boundary class. Put $\beta=(0,1,0)$. Then $\beta^2=0$, $q_\beta=\operatorname{diag}(1,0,-1)$, and $H^2\beta=1>0$. The vectors $\beta+tH=(t,1+t,0)$ have positive cube and Lorentzian Hessian for $t>0$. Nevertheless, in the chart $y=1$, the Hessian locus near $\beta$ is

$$
x^2(1-z)=z^2,
$$

which has two nonlinear real branches. On either branch,

$$
F=\frac{z^3(4-z)}{1-z}.
$$

Taking $z<0$ and $x>0$ gives $F<0$ and $q_H(v,v)=x^2+2x-z^2>0$ near $\beta$. Thus even the signs expected for a conic exceptional class do not force local linearity at a square-zero boundary point. This statement concerns individual algebraic classes; it does not supply the pairwise intersection inequalities required of several actual exceptional divisors on one threefold.

## Geometric use

For an ample divisor $H$ on a smooth projective Calabi–Yau threefold, $q_H$ has the signature required above. A nonzero nef class $\alpha$ with numerical dimension two has

$$
\alpha^3=0,\qquad H\alpha^2>0.
$$

If it is also an accumulation point of normal exceptional conic classes, its Hessian has rank two, by [the conic accumulation calculation](conic-hessian-accumulation.md). Therefore the theorem applies. Its first alternative lies in the scope of [finiteness on a linear Hessian locus](linear-hessian-contraction-finiteness.md). Its second alternative gives the local transversality previously available under the global exclusion of low-rank singular points in [the singular-cubic finiteness argument](singular-cubic-type-iii-finiteness.md).

This local statement by itself does not supply enough global points at infinity for that argument's application of Siegel's theorem. It also does not apply to numerical-dimension-one classes, where $\alpha^2=0$ and the point of the cubic is singular.
