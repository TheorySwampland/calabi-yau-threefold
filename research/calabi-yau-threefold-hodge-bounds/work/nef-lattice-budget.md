# Nef lattice budget at fixed Chern degree

## Result

Let $X$ be a smooth projective Calabi–Yau threefold, meaning $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Let $\Lambda=N^1(X)_{\mathbf Z}$ be its numerical divisor lattice, and let $\rho=\operatorname{rank}\Lambda$. Suppose that its nef cone is rational simplicial, with primitive integral ray generators $D_1,\ldots,D_\rho$. Set

\[
q=[\Lambda:\mathbf ZD_1+\cdots+\mathbf ZD_\rho],
\qquad
z=\#\{i:c_2(X)\cdot D_i=0\}.
\]

For every integral ample divisor $H$, writing $c=c_2(X)\cdot H$, one has

\[
\boxed{\rho-z\le \frac{qc}{2}.}
\tag{1}
\]

Thus a bound for the ray-lattice index and the dimension of the Chern-null face gives a Picard bound at fixed Chern degree. Rational polyhedrality alone does not bound that index. The abstract example below has strictly positive even Chern functional, primitive interior polarization of degree twelve, and $\rho=q\to\infty$.

This is an elementary restriction under the stated cone hypothesis. It is not a theorem asserting that an arbitrary Calabi–Yau nef cone is rational simplicial, nor does it assume that strict positivity of $c_2$ implies rational polyhedrality.

The follow-up [cubic-lattice-obstruction.md](cubic-lattice-obstruction.md) attains equality $\rho=qc/2$ for every fixed positive even $c$, with minimum interior Chern degree exactly $c$. It adds an integral cubic, full Riemann–Roch, mixed-intersection positivity, the divisor Hodge signature, and realization by simply connected smooth almost-complex six-manifolds. A smooth cubic and local formal flop compatibility are also available. No complex or Kähler realization of the designated cone is constructed. These stronger numerical conditions therefore still do not eliminate the index parameter.

## Primary positivity theorem and its quantifier

[Oguiso–Peternell, *Calabi–Yau threefolds with positive second Chern class*](https://doi.org/10.4310/CAG.1998.v6.n1.a5), Lemma 1.3 and Corollary 1.4, pp. 156–157, show that, for a **fixed** threefold $X$ on whose entire nonzero real nef cone $c_2(X)$ is strictly positive, there are only finitely many integral nef classes of $c_2$-degree below any prescribed number. Their proof is compactness of the slice of the fixed cone.

Their Main Theorem 1, p. 154, gives finiteness of proper algebraic fibre-space structures on that fixed $X$. Main Theorem 2, p. 155, gives strict positivity for smooth anticanonical threefolds in smooth Fano fourfolds. These statements contain no uniform fixed-$c$ bound while $X$ varies. The introduction, p. 153, explicitly presents rational polyhedrality under strict positivity as a question.

For completeness, compactness follows directly. If a closed pointed cone $C$ and a linear functional $\ell$ satisfy $\ell>0$ on $C\setminus\{0\}$, then $\ell$ has a positive minimum on the compact set $C\cap S^{\rho-1}$. Hence $C\cap\{\ell\le c\}$ is bounded and contains finitely many lattice points. Its size depends on the cone and its lattice.

## Integral coefficient proof

Hirzebruch–Riemann–Roch on $X$ gives, for every integral divisor $D$,

\[
12\chi(\mathcal O_X(D))=2D^3+c_2(X)\cdot D.
\]

In particular $c_2(X)\cdot D$ is even. Miyaoka nonnegativity therefore implies

\[
c_2(X)\cdot D_i\in\{0,2,4,\ldots\}.
\tag{2}
\]

Since $H$ lies in the interior of the simplicial nef cone, it has a unique expansion

\[
H=\sum_{i=1}^{\rho}a_iD_i,\qquad a_i>0.
\]

The finite quotient $\Lambda/\sum_i\mathbf ZD_i$ has order $q$, so $qH$ belongs to $\sum_i\mathbf ZD_i$. Linear independence gives $qa_i\in\mathbf Z_{>0}$, and hence $a_i\ge1/q$. Applying (2),

\[
c=\sum_i a_i(c_2D_i)
\ge \frac1q\sum_{c_2D_i>0}c_2D_i
\ge \frac{2(\rho-z)}q.
\]

This proves (1). Very ampleness is unnecessary for this inequality. When $q=1$, it becomes $\rho\le c/2+z$; under strict positivity, $\rho\le c/2$.

## Why the index needs control

The following is an abstract lattice cone, **not a Calabi–Yau example**.

For any integer $r\ge2$, start with the standard vectors $e_1,\ldots,e_r$ in $\mathbf R^r$ and set

\[
h=\frac1r(e_1+\cdots+e_r),\qquad
\Lambda_r=\mathbf Z^r+\mathbf Zh,\qquad
C_r=\mathbf R_{\ge0}e_1+\cdots+\mathbf R_{\ge0}e_r.
\]

Each $e_i$ is primitive in $\Lambda_r$: a lattice point on its axis has integral coefficient, since all the other coordinate fractions must vanish. The ray lattice is $\mathbf Z^r$, and

\[
[\Lambda_r:\mathbf Z^r]=r.
\]

Define the primitive integral functional

\[
\ell_r(x_1,\ldots,x_r)=x_1+\cdots+x_r,
\qquad \gamma_r=2\ell_r.
\]

It is integral on $\Lambda_r$, and $\ell_r(h)=1$ shows primitivity. Thus $\gamma_r$ has exactly the unavoidable even divisibility exhibited by (2), and it is strictly positive on $C_r\setminus\{0\}$. The primitive interior point $h$ has $\gamma_r(h)=2$.

To obtain the degree twelve relevant to the fixed-Chern problem, use

\[
h_{12}=h+5e_1.
\]

This remains an interior lattice point and satisfies $\gamma_r(h_{12})=12$. It is primitive: in the lattice basis $h,e_2,\ldots,e_r$, its coordinates are

\[
(5r+1,-5,\ldots,-5),
\]

whose greatest common divisor is one. Consequently $c=12$ and $z=0$ coexist with $\rho=r$ and $q=r\to\infty$. This does not realize an intersection form or a Calabi–Yau geometry; it shows precisely why the lattice argument cannot eliminate its index parameter.

## Geometry of the null face

In the simplicial situation the face

\[
F=\operatorname{Nef}(X)\cap c_2(X)^\perp
\]

is generated by the $z$ zero-pairing rays, so $\dim F=z$.

If $F$ contains two independent nef rational classes, it contains a nef rational class of numerical dimension at least two. To see this, clear denominators and call the classes $D,E$. If either has numerical dimension at least two there is nothing to prove. Otherwise $D^2=E^2=0$ numerically. For an ample $A$, the Hodge-index form

\[
Q_A(U,V)=U\cdot V\cdot A
\]

has signature $(1,\rho-1)$. The classes $D,E$ are independent nonzero isotropic vectors in the same closed positive component. Hence $D\cdot E\cdot A>0$, and

\[
(D+E)^2\cdot A=2D\cdot E\cdot A>0.
\]

Also $c_2(D+E)=0$. Thus $z\ge2$ forces a rational Chern-null nef divisor of numerical dimension two or three.

The resulting geometric alternatives are exact:

* Numerical dimension three gives a big nef divisor, and base-point freeness produces a birational $c_2$-contraction. If $\pi_1(X)$ is finite, this contraction is nontrivial: [Oguiso–Sakurai, Theorem 3.4](https://arxiv.org/pdf/math/9909175), refined by [Gleißner–Kotonski, Theorem 1.1](https://arxiv.org/pdf/2204.01414), puts it in the eight classified contraction pairs, with $\rho\le36$. If $\pi_1(X)$ is infinite, the independent bound $\rho\le11$ from [geometric-reduction.md](geometric-reduction.md) applies; this includes the flat type-A case with $\rho\le3$, for which the contraction can be an isomorphism. Thus $\rho\le36$ holds in either case, without asserting that every such $X$ belongs to the eight finite-fundamental-group models.
* Numerical dimension two gives an elliptic fibration **if the divisor is semiample**. No unconditional semiampleness assertion is inserted here.
* A numerical-dimension-one Chern-null divisor gives an abelian-surface fibration **if it is semiample**. Indeed its smooth general fibre has trivial canonical bundle and Euler number zero; the K3 alternative would have $c_2$-degree $24$.

In particular, outside the fibre-space class and the classified birational $c_2$-contraction class, the additional hypothesis that every rational Chern-null nef divisor of numerical dimension two is semiample implies $z\le1$. Under this hypothesis and $q\le Q$, (1) gives

\[
\rho\le \frac{Qc}{2}+1.
\]

The surviving single null ray can have numerical dimension one and fail semiampleness. Without the additional hypothesis, a higher-dimensional null face may instead contain a nonsemiample rational divisor of numerical dimension two.

## Polyhedral fixed-degree reduction

There is also an exact finite-generation statement that does not require a simplicial cone. Let $C$ be any rational polyhedral subcone of the nef cone. Gordan's lemma makes $S=C\cap\Lambda$ a finitely generated monoid. Let

\[
S_0=S\cap c_2^\perp,\qquad S_c=\{D\in S:c_2D=c\}.
\]

Choose monoid generators and divide them into zero- and positive-degree generators. Every coefficient of a positive-degree generator in an expression for an element of $S_c$ is at most $c/2$, by (2). There are therefore finitely many sums $b_1,\ldots,b_m$ of positive-degree generators with degree $c$, and

\[
S_c=\bigcup_{j=1}^{m}(b_j+S_0).
\]

Thus, if a rational polyhedral nef fundamental domain is known for a particular $X$, its fixed-degree integral nef classes, modulo automorphisms, lie in finitely many translates of the corresponding Chern-null monoid. This is conditional on the existence of that domain and applies to that fixed $X$. Neither its number of generators nor its lattice geometry is controlled uniformly by $c$ here.
