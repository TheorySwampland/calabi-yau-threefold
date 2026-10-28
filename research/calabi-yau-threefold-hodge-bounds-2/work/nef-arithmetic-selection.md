# Arithmetic selection from a nef eigenplane

Date: 2026-10-28. Status: a new deduction within this research unit from the actual intersection pairing, the divisor Hodge index theorem, and the accepted semiampleness input. No separate mathematical review has been commissioned. The unrestricted Hodge bound remains unresolved.

## Result

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$. Suppose $g\in\operatorname{Aut}(X)$ has first dynamical degree $\lambda>1$ of degree two over $\mathbf Q$.

Then $X$ has a genus-one fibration onto a normal projective surface. In particular, the Hodge sum of every such $X$ is bounded by the same absolute constant $B_{\mathrm{fib}}$ for fibered Calabi–Yau threefolds. There is no Picard-number hypothesis. The construction produces an integral nef divisor $D$ with

$$
D^3=0,\qquad D^2\ne0,\qquad c_2(X)D=0.
\tag{1}
$$

Its forward and backward nef eigenvectors span a rational plane. The interior of their positive cone supplies $D$. The resulting fibration is $g$-equivariant. The quadratic unit $\lambda$ necessarily has norm $1$.

The key spectral lemma below applies more generally whenever $\lambda^{-1}$ is an eigenvalue, in particular when it is a Galois conjugate of $\lambda$. In degree greater than two, however, the same two-dimensional nef eigenplane contains **no nonzero rational point**. Thus this argument identifies exactly where the quadratic selection mechanism stops; it does not claim that the larger Chern-null face lacks rational points.

## Provenance and input

The accepted October 3 numerical-semiampleness paper applies to every rational nef divisor in the present class. As explained in [nef-reduction.md](nef-reduction.md#actual-semiampleness), vanishing of $\operatorname{Pic}^0$ and finiteness of the numerical kernel upgrade the numerically semiample representative to semiampleness of the divisor itself. A nonzero rational nef class with cube zero therefore gives a fibration. [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8), supply the uniform Hodge bound for this class.

The old unit already contains the spectral-radius-one construction, the low-rank automorphism consequence, and the Lorentz geometry of a nonbig Chern-null face. Their relevant records are [birational-unipotent-fibration.md](../../calabi-yau-threefold-hodge-bounds/work/birational-unipotent-fibration.md) and [chern-null-face-singular-quadric.md](../../calabi-yau-threefold-hodge-bounds/work/chern-null-face-singular-quadric.md). Those statements are inherited here. In particular, the $\rho\le3$ corollary is not a new contribution of this note.

The additional contribution is the quadratic-dynamical-degree criterion in every Picard rank, using the accepted semiampleness input, together with the precise higher-degree selection obstruction below. This is a provenance distinction within the compared records, not a claim of literature priority. Equality of the first two dynamical degrees under the reciprocal-eigenvalue hypothesis is already [Oguiso–Truong, *Salem numbers in dynamics on Kähler threefolds and complex tori*, version 2, March 2, 2014, Proposition 1(2)](https://arxiv.org/pdf/1309.4851v2#page=4); their Theorem 1(2) specializes to Salem numbers and allows pseudo-automorphisms. The short argument below also records the nefness and square-zero properties needed for the divisor selection, using the stronger assumption of a biregular automorphism.

## The actual cup-product constraint

Set

$$
V=N^1(X)_{\mathbf R},\qquad T=g^*|_V.
$$

The lattice $N^1(X)_{\mathbf Z}$ makes $T$ an integral invertible matrix. Let $S$ be the induced pullback on numerical curve classes. Preservation of the divisor–curve pairing gives

$$
\langle Ta,S\gamma\rangle=\langle a,\gamma\rangle,
\qquad \operatorname{Spec}(S)=\operatorname{Spec}(T)^{-1}.
\tag{2}
$$

The multiplication map $V\times V\to N_1(X)_{\mathbf R}$ is equivariant:

$$
S(ab)=(Ta)(Tb).
\tag{3}
$$

For an ample class $H$, the form

$$
q_H(a,b)=Hab
\tag{4}
$$

is nondegenerate of signature $(1,\rho(X)-1)$. A totally isotropic real subspace for $q_H$ consequently has dimension at most one. Also, if a nonzero isotropic vector is orthogonal to a nonzero nef vector, the two vectors are proportional: a nef vector lies in the closed positive component of this Lorentz form, and the orthogonal complement of a nonzero isotropic vector is negative semidefinite with that vector as its radical.

These are constraints on the actual Calabi–Yau intersection pairing. An arbitrary integral matrix preserving an abstract cone does not provide (2)–(4).

## Reciprocal-eigenvalue lemma

Assume $\lambda>1$ is the spectral radius of $T$ and that $\lambda^{-1}$ is also an eigenvalue of $T$. Let $\mu>1$ be the spectral radius of $T^{-1}$. Cone Perron–Frobenius supplies nonzero nef classes

$$
Tu=\lambda u,\qquad Tv=\mu^{-1}v.
\tag{5}
$$

Here $\mu>1$ follows from $|\det T|=1$ and $\lambda>1$.

Choose a nonzero real vector $u'$ in the $\lambda^{-1}$-eigenspace. Its square, if nonzero, would have eigenvalue $\lambda^{-2}$ for $S$. By (2), this would make $\lambda^2>\lambda$ an eigenvalue of $T$. Therefore

$$
(u')^2=0.
\tag{6}
$$

Now $u'v$, if nonzero, would be an eigenvector of $S$ of eigenvalue $(\lambda\mu)^{-1}$. Equation (2) would then give an eigenvalue $\lambda\mu>\lambda$ of $T$. Hence

$$
u'v=0.
\tag{7}
$$

Apply the Lorentz equality statement after (4) to the nonzero isotropic class $u'$ and the nef class $v$. They are proportional. Comparing their eigenvalues proves $\mu=\lambda$. In particular, the $\lambda^{-1}$-eigenspace is one-dimensional, and its ray is nef after choosing its sign.

Now the spectral radius of $S$ is also $\lambda$, by (2). The product of any two vectors in the $\lambda$-eigenspace has eigenvalue $\lambda^2$ for $S$ and must vanish. That eigenspace is totally isotropic for $q_H$, hence is one-dimensional. We have proved

$$
\boxed{\mu=\lambda,\qquad v\in\mathbf R u',\qquad u^2=v^2=0.}
\tag{8}
$$

When the inverse eigenvalue is supplied by Galois conjugacy, this proves nefness of the conjugate eigenline up to sign by geometry. No general principle that Galois conjugation preserves nefness is used.

## Quadratic arithmetic supplies the divisor

Suppose now that $\lambda$ has degree two. It is an algebraic unit, because both $T$ and $T^{-1}$ are integral. Its norm is therefore $\pm1$.

In fact norm $-1$ is impossible. In that case $-\lambda^{-1}$ is also an eigenvalue of $T$, while $\lambda^2$ is a quadratic unit of norm $1$. The latter remains quadratic: otherwise $\lambda$ would have trace zero and norm $-\lambda^2$, forcing $\lambda=1$. Apply the preceding lemma to $T^2$. Its $\lambda^{-2}$-eigenspace is one-dimensional and generated by a nef class $v$. Since $T$ commutes with $T^2$ and preserves nefness, it acts on this line by $+\lambda^{-1}$. But the $-\lambda^{-1}$-eigenvector of $T$ gives a second independent vector in the same $\lambda^{-2}$-eigenspace of $T^2$, a contradiction.

Thus the minimal polynomial is

$$
p(t)=t^2-at+1\in\mathbf Z[t],\qquad a>2.
\tag{9}
$$

Its roots are $\lambda$ and $\lambda^{-1}$. The preceding lemma makes their eigenspaces the two nef lines $\mathbf Ru$ and $\mathbf Rv$. Both are one-dimensional; the second assertion also follows by conjugating the rank of $T-\lambda I$. Since $p$ is square-free,

$$
W:=\ker p(T)=\mathbf Ru\oplus\mathbf Rv
\tag{10}
$$

is a two-dimensional rational subspace. The open cone

$$
\{au+bv:a,b>0\}\subset W
\tag{11}
$$

contains rational points by density. Choose one and clear denominators to obtain an integral nef class $D$. Equation (8) gives $D^3=0$. The independent nonzero nef classes $u,v$ have $Huv>0$ by Hodge index, so $HD^2>0$. Thus $\nu(D)=2$.

Automorphisms preserve the Chern functional. Since neither eigenvalue equals one, $c_2(X)u=c_2(X)v=0$. This proves (1).

Accepted semiampleness defines a connected-fiber morphism $f:X\to Y$ with $\dim Y=2$. Its general fiber is a smooth connected curve with trivial canonical bundle, hence has genus one. No section is asserted.

There is also equivariance for $g$. For every curve $C$,

$$
DC=0\quad\Longleftrightarrow\quad uC=vC=0,
\tag{12}
$$

because the coefficients in (11) are positive and both classes are nef. The same criterion holds for $g^*D$. Consequently $g$ preserves the curves contracted by $f$, and the uniqueness of the connected-fiber contraction makes it descend to an automorphism of $Y$.

Neither the denominators in (10) nor the multiple making $D$ generated need a uniform bound: the fibered boundedness theorem already bounds the whole resulting class.

## The exact higher-degree obstruction

Keep the reciprocal-eigenvalue hypothesis of the lemma, but suppose $[\mathbf Q(\lambda):\mathbf Q]>2$. Equation (8) still supplies a two-dimensional nef eigenplane

$$
W_{\mathrm{dyn}}=\mathbf Ru\oplus\mathbf Rv,
\qquad u^2=v^2=0,
\tag{13}
$$

whose positive interior has numerical dimension two and zero Chern pairing. Nevertheless,

$$
\boxed{W_{\mathrm{dyn}}\cap N^1(X)_{\mathbf Q}=\{0\}.}
\tag{14}
$$

Indeed, a nonzero rational $z\in W_{\mathrm{dyn}}$ would generate a rational cyclic subspace $\operatorname{span}_{\mathbf Q}\{T^nz:n\ge0\}$ of dimension at most two. Its annihilating polynomial over $\mathbf Q$ would therefore have degree at most two. On the other hand, a nonzero component of $z$ along either eigenline forces that polynomial to vanish at $\lambda$ or $\lambda^{-1}$, whose irreducible minimal polynomial has degree greater than two. This is impossible.

The larger rational subspace $\ker p(T)$ does exist, but its remaining conjugate eigendirections have not been shown nef. Projecting an ample or nef vector to this subspace by a rational polynomial in $T$ generally uses negative coefficients and need not preserve nefness. Likewise, replacing the cyclic group by its algebraic torus closure preserves the cubic equations but need not preserve the nef cone.

Thus (14) is an arithmetic obstruction occurring within the actual geometric spectral data. It is not a construction of a Calabi–Yau counterexample. A rational nef class elsewhere in the full Chern-null face remains possible and would close this branch by the earlier reduction.

The complementary [rank-four dynamic analysis](rank-four-dynamic-cubic.md) identifies a totally real cubic-field normal form. The 2026-10-28 continuation [A geometric escape from the cubic-field sector](cubic-field-geometric-escape.md) places its cyclic residual in the bounded birational $c_2$-contraction sector. Consequently $\rho\le4$ with infinite automorphism group is now covered, pending separate mathematical review; the higher-degree obstruction above remains relevant beyond that rank-four closure.

## The selection gap

This route now removes quadratic dynamical degree, in every Picard rank, from any hypothetical unbounded residual family admitting biregular dynamics. It does not force an infinite automorphism group, does not force a quadratic degree when the group is infinite, and does not address a finite-automorphism threefold of Picard number one.

The inherited [cubic-lattice obstruction](../../calabi-yau-threefold-hodge-bounds/work/cubic-lattice-obstruction.md) already shows why lattice integrality, Riemann–Roch congruences, mixed nef positivity, and the Hodge signature alone cannot provide an absolute small-volume or small-Chern selector. That formal obstruction is not a geometric realization theorem. No new formal lattice is introduced here.

For the full target one still needs an actual geometric production statement: a rational nonbig nef class, a uniformly controlled integral polarization, or a contraction/smoothing with a uniform Hodge budget. In the remaining higher-rank dynamic case, the most precise missing statement is control of the extra conjugate directions in the rational spectral block, or a separate reason why the full Chern-null face has rational span. Semiampleness starts after that selection step.

All statements here concern an actual biregular automorphism of one smooth model. A general birational selfmap need not preserve that model's cubic or second Chern functional. If a smooth birational model satisfies the theorem, its Hodge bound passes to $X$ by birational invariance of the Hodge numbers of smooth Calabi–Yau threefolds.
