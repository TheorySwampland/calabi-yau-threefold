# Normal Hessian of a secant cubic

Date: 2026-10-23. Status: proved normal-Hessian constraint and limitation of the immediate host construction, pending separate mathematical review. This concerns the actual secant cubics supplied by [the conormal torsion bound](conormal-torsion-degree-bound.md). It gives an absolute bound when their transverse quadratic term is everywhere nondegenerate, but leaves an explicit discriminant in the general case.

## Normal Hessian

Let $X\subset\mathbf P^{r-1}$ be the complete very ample embedding of a smooth strict Calabi–Yau threefold by $H$, and set $V=H^3$. Let

$$
0\ne F\in H^0(\mathbf P^{r-1},\mathcal I_X^2(3))
=I(\operatorname{Sec}(X))_3.
$$

Write $N=N_{X/\mathbf P^{r-1}}$ and $e=\operatorname{rk}N=r-4$. The quadratic normal term of $F$ is intrinsically

$$
q_F\in H^0\bigl(X,\operatorname{Sym}^2N^*\otimes\mathcal O_X(3H)\bigr),
$$

or equivalently a symmetric morphism

$$
q_F:N\longrightarrow N^*\otimes\mathcal O_X(3H).
\tag{1}
$$

Adjunction gives $\det N\simeq\mathcal O_X(rH)$, because $K_X\simeq\mathcal O_X$. Taking the determinant of (1) therefore gives

$$
\boxed{\det q_F\in H^0\bigl(X,\mathcal O_X((r-12)H)\bigr).}
\tag{2}
$$

Consequently:

* If $q_F$ is everywhere nondegenerate, then $r=12$ and $V\le72$.
* If $r>12$ and $q_F$ is generically nondegenerate, its degeneracy divisor is a nonempty effective divisor

    $$
    D_F\in|(r-12)H|.
    \tag{3}
    $$

* If $\det q_F$ is identically zero, the normal quadratic form is degenerate at the general point of $X$. This necessarily occurs when $r<12$.

For the first assertion, a nowhere-vanishing determinant trivializes $\mathcal O_X((r-12)H)$. Intersecting its first Chern class with $H^2$ gives $(r-12)V=0$. The bound $V\le6r$ from Calabi–Yau Riemann–Roch and $c_2(X)H\ge0$ then gives $V\le72$. For the second assertion, the determinant of a generically invertible morphism of bundles of equal rank cuts a Cartier divisor; it cannot be empty when its line bundle has positive $H^2$-degree. The last assertion follows from the absence of sections of a negative multiple of $H$.

In particular, if the Jacobian singular scheme of the cubic hypersurface is exactly the smooth threefold $X$ in a neighborhood of $X$, then (1) is everywhere nondegenerate, and the first case applies. Indeed, the tangent space of that singular scheme is the kernel of the Hessian, so smoothness of its three-dimensional component gives Hessian rank $e$ at every point. Merely knowing that the reduced singular locus contains $X$ does not give this hypothesis.

## What the polar rank says

For a point $x$ of the affine cone over $X$, the polar quadric $Q_x=\partial_xF$ belongs to $I_X(2)$. Differentiating $dF=0$ along the cone over $X$ gives

$$
\widehat T_xX\subseteq\ker\operatorname{Hess}_x(F),
\qquad \dim\widehat T_xX=4.
\tag{4}
$$

The matrix of $Q_x$ is a nonzero scalar multiple of this Hessian, and its induced normal form is (1). Hence its rank is at most $r-4$.

Assume now that $I_X(2)$ contains no nonzero quadric of rank at most four. Every nonzero $Q_x$ then has rank at least five. Some $Q_x$ is nonzero: otherwise the Hessian, whose entries are linear forms in $x$, would vanish on the nondegenerate variety $X$, and hence identically, forcing the cubic $F$ to be zero in characteristic zero. Thus the generic normal Hessian rank lies in

$$
5\le\operatorname{rank}q_F\le r-4.
\tag{5}
$$

This is compatible with arbitrarily large $r$. In the generically nondegenerate case, the additional information is precisely the divisor (3), rather than a bound independent of $r$.

## The host limitation

The immediate complete-intersection construction does not produce a Fano fourfold in large ambient dimension. A fourfold complete intersection $W\subset\mathbf P^{r-1}$ containing the nondegenerate $X$ has $r-5$ defining equations, each of degree at least two. Adjunction gives

$$
K_W=\mathcal O_W\left(\sum_{i=1}^{r-5}d_i-r\right),
\qquad
\sum d_i-r\ge r-10.
\tag{6}
$$

If one equation is a secant cubic, the lower bound becomes $r-9$. Thus this construction cannot be Fano when $r\ge10$, or already when $r\ge9$ if it includes a cubic. This only excludes that complete-intersection construction; it excludes neither a different host nor a Fano extension of another form.

Likewise, special cubic classification cannot be invoked just from the existence of $F$. For example, the [Severi-cubic characterization](https://academic.oup.com/imrn/article/2021/4/2763/5898909) assumes a smooth full singular locus, a nonzero Hessian, and a nonzero prolongation of the Lie algebra of infinitesimal linear automorphisms. The space $I_X(2)^{(1)}=I(\operatorname{Sec}(X))_3$ is a prolongation of the quadratic ideal, which is a different construction; those classification hypotheses have not been supplied here.

For an actual minimum-volume selector, (3) also provides no smaller polarization: its class is the positive multiple $(r-12)H$. A useful continuation would have to control this discriminant, the generic radical of (1), or a different host construction using further geometry. No such control, primary-obstruction vanishing, or unrestricted degree bound is established by the present calculation. The cubic space throughout this note is conormal torsion $H^0_{\mathfrak m}(I/I^2)_3$, not the local-cohomology row governing the Jacobi obstruction.
