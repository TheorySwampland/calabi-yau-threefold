# Finite complementary action and exact orbit cancellation

Date: 2026-11-01. Status: new deduction in the proportional remainder of [the Salem orbit theorem](nef-geometry.md), pending independent mathematical review. The result removes all cyclotomic Jordan blocks from that remainder. It also identifies an exact Euler cancellation in the proposed equality-case section argument; it does not produce an effective Chern-null divisor.

## Result

Retain the actual threefold, biregular automorphism, and spectral decomposition from [nef-geometry.md](nef-geometry.md). In the proportional case there is a rational decomposition

$$
N^1(X)_{\mathbf Q}=W\oplus U,
$$

with $W$ the multiplicity-one Salem block and $U$ the cyclotomic generalized eigenspace. Write $\ell=c_2(X)|_U$. The preceding theorem gives a rational Lorentz form $Q$ on $W$ and the full intersection identity

$$
(w+e)^3=3\ell(e)Q(w,w)+G(e),
\qquad w\in W,\ e\in U,
\tag{1}
$$

where $G(e)=e^3$. It uses $W^3=WU^2=0$ and $ab=Q(a,b)c_2(X)$ for $a,b\in W$.

Then

$$
\boxed{T|_U\text{ has finite order}.}
\tag{2}
$$

After replacing $g$ by a positive power, $T$ fixes $U$ pointwise. For every integral ample $H$ and every positive integer $n$, put

$$
D_n=T^nH+T^{-n}H,\qquad A_n=D_n-2H.
$$

There is then an exact identity

$$
\boxed{A_n\in W,\qquad A_n^3=0,
\qquad c_2(X)A_n=0,
\qquad\chi(X,\mathcal O_X(A_n))=0.}
\tag{3}
$$

Thus the leading-order equality is not corrected by a positive Euler term from a hidden Jordan block: the natural subtraction cancels the whole complementary class and its complete Riemann–Roch polynomial.

## A negative-definite Schur complement

Choose an ample real class $H=w_0+e_0$ and set $\ell_0=\ell(e_0)=c_2(X)H>0$. Write $G(e,f,h)$ for the symmetric trilinear polarization of $G$, with $G(e,e,e)=G(e)$. The ample Hodge-index pairing is

$$
\begin{aligned}
H(w+e)(w'+e')
={}&\ell_0Q(w,w')
+\ell(e)Q(w_0,w')
+\ell(e')Q(w_0,w)\\
&+G(e_0,e,e').
\end{aligned}
\tag{4}
$$

Its restriction to $W$ is the nondegenerate Lorentz form $\ell_0Q$. Completing the square in (4), or applying inertia additivity to its Schur complement, shows that

$$
B(e,e')=G(e_0,e,e')-
\frac{Q(w_0,w_0)}{\ell_0}\ell(e)\ell(e')
\tag{5}
$$

is negative definite on $U_{\mathbf R}$. The reason is that the full Hodge-index form has precisely one positive direction, already contained in its $W$ block, and no zero direction.

Define the cubic on $U_{\mathbf R}$

$$
J(e)=G(e)-\frac{Q(w_0,w_0)}{\ell_0^2}\ell(e)^3.
\tag{6}
$$

Both $G$ and $\ell$ are preserved by $T|_U$, so $J$ is preserved. Its polarized quadratic form at $e_0$ is exactly (5):

$$
J(e_0,e,e')=B(e,e').
$$

In particular, $J$ has a negative-definite polarized Hessian at an actual point. No assertion that the entire cubic $G$ is definite is required.

## Compactness of the negative-Hessian slice

The needed properness follows directly from the preceding definiteness. For any real homogeneous cubic $J$ on a finite-dimensional vector space, set

$$
\mathcal C=\{e:J(e,-,-)\text{ is negative definite}\}.
$$

In the present situation $e_0\in\mathcal C$. Because $e\mapsto J(e,-,-)$ is linear and the cone of negative-definite symmetric forms is convex, $\mathcal C$ is a nonempty open convex cone. Every invertible linear map preserving $J$ preserves $\mathcal C$ in both directions.

For every nonzero $v\in\overline{\mathcal C}$, the form $J(v,-,-)$ is negative semidefinite. Consequently $J(v)=J(v,v,v)\le0$. Equality is impossible. If equality held, the standard radical property of a semidefinite form would give

$$
J(v,v,e_0)=0.
$$

Symmetry instead identifies this value with $J(e_0,v,v)$, which is strictly negative by $e_0\in\mathcal C$. Hence

$$
-J(v)>0\qquad
\text{for every }0\ne v\in\overline{\mathcal C}.
\tag{7}
$$

Choose any Euclidean norm on $U_{\mathbf R}$. The intersection of its unit sphere with the closed cone $\overline{\mathcal C}$ is compact. Equation (7) and homogeneity therefore give a constant $a>0$ such that

$$
-J(v)\ge a\|v\|^3
\qquad(v\in\overline{\mathcal C}).
\tag{8}
$$

This proves the required properness, including at the boundary of the cone. In particular every fixed-$J$ slice inside $\mathcal C$ is bounded.

Choose a basis $e_1,\ldots,e_m$ of $U_{\mathbf R}$ inside the open cone $\mathcal C$. Every positive and negative iterate $T^ne_i$ remains in $\mathcal C$ and has the fixed value $J(e_i)$. Equation (8) bounds all these iterates. Thus all powers of $T|_U$ form a bounded set of linear maps.

The space $U$ is rational and $T$ preserves the full lattice $U\cap N^1(X)_{\mathbf Z}$. A bounded set of integral matrices is finite, so two powers coincide and $T|_U$ has finite order. This proves (2) without assuming semisimplicity at the outset.

## The equality-case Euler calculation

Replace $g$ by a power acting trivially on $U$, and write $H=w+e$. Then

$$
A_n=(T^n+T^{-n}-2)w\in W.
$$

Equation (1) gives $A_n^3=0$, and $c_2(X)W=0$. Threefold Riemann–Roch therefore gives (3) exactly. For large $n$, $A_n\ne0$ and $H^2A_n>0$, since its leading normalized class is a positive linear combination of the two nef eigenvectors. In particular $-A_n$ is not effective and $H^3(X,\mathcal O_X(A_n))=0$. The Euler identity then reads

$$
h^0(X,A_n)+h^2(X,A_n)=h^1(X,A_n).
\tag{9}
$$

It does not force $h^0(X,A_n)>0$.

More generally, for a fixed integral divisor $S=s_W+s_U$ with $c_2(X)S=2c_2(X)H$, one has

$$
D_n-S=w_n+e_S,
\qquad e_S=2e-s_U\in U\cap\ker\ell.
$$

The full Riemann–Roch value is independent of $n$:

$$
\boxed{\chi(X,D_n-S)=\frac16G(e_S).}
\tag{10}
$$

Indeed, both mixed terms in (1) vanish when $\ell(e_S)=0$. Thus even a different fixed equality subtraction has no exponentially or polynomially growing Euler advantage. A positive constant in (10), if available, would still need higher-cohomology control to force a section.

## A precise continuation criterion

There is a conditional way to use a nonzero constant in (10). Suppose one can choose a smooth very ample $S$ at the equality $c_2(X)S=2c_2(X)H$ such that

$$
G(e_S)>0
$$

and the real nef leading class $\alpha u+\beta v$ restricts to an ample class on $S$. Then $(D_n-S)|_S$ is ample for large $n$, by convergence after dividing by $\lambda^n$ and openness of the ample cone. Surface Kodaira vanishing gives $H^1(S,D_n|_S)=0$. The restriction sequence and $H^{>0}(X,D_n)=0$ then imply $H^2(X,D_n-S)=H^3(X,D_n-S)=0$. Equation (10) consequently forces

$$
h^0(X,D_n-S)\ge\chi(X,D_n-S)>0.
$$

This would produce an actual nonzero Chern-null effective divisor. The two additional requirements are not established here. When $\dim U=1$, $U\cap\ker\ell=0$, so this particular positive-constant mechanism cannot occur at all. The simplest spectral remainder therefore still requires a genuinely geometric nonvanishing argument beyond orbit Euler counts.
