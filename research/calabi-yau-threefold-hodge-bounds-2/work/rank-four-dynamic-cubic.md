# A cubic-field restriction in Picard rank four

Date: 2026-10-28. Status: new deduction about the actual intersection cubic and numerical automorphism action, with complete arguments below; pending separate mathematical review. This is a necessary form for a remaining sector, not a construction of a Calabi–Yau threefold or an exclusion of that sector.

Continuation, 2026-10-28: [A geometric escape from the cubic-field sector](cubic-field-geometric-escape.md) now places the cyclic residual described below in the uniformly bounded birational $c_2$-contraction sector. Thus $\rho\le4$ with infinite automorphism group belongs to the bounded sector, pending separate mathematical review. The valid conditional norm-form derivation below is retained; its description of the cyclic case as unresolved predates this continuation.

Let $X$ be a smooth strict projective Calabi–Yau threefold in the stated problem, with $\rho(X)=4$. Put

$$
V_{\mathbf Q}=N^1(X)_{\mathbf Q},\qquad
\ell=c_2(X)\cdot-,\qquad
F_2=\operatorname{Nef}(X)\cap\ker\ell .
$$

The [nef reduction](nef-reduction.md) supplies a uniform Hodge bound $B_0$ if $F_2$ contains a nonzero rational class or a big real class, and if an infinite-order automorphism has numerical spectral radius one. Those implications use the accepted October semiampleness input, the fibered boundedness theorem, and the classified birational $c_2$-contraction sector. The earlier [singular-quadric note](../../calabi-yau-threefold-hodge-bounds/work/chern-null-face-singular-quadric.md) already treats the Lorentz structure of a nonbig nef face and the Picard-rank-at-most-three consequence. Neither result is claimed as new here.

The present argument isolates what an infinite automorphism group can still look like at rank four after those bounded sectors are removed. The spectral computation below is self-contained and uses the actual intersection pairing, ample Hodge index, and nef eigenvectors.

## Result

Suppose $X$ lies outside the sectors giving $B_0$, and $\operatorname{Aut}(X)$ is infinite. Then $\operatorname{Aut}(X)$ is virtually infinite cyclic. For every positive-entropy numerical action $T=g^*$, after replacing $g$ by a positive even power, its characteristic polynomial has the form

$$
\boxed{\chi_T(s)=(s-1)p(s),}
\tag{1}
$$

where $p\in\mathbf Z[s]$ is an irreducible cubic with three distinct positive real roots and constant term $-1$.

There is a totally real cubic field $K$, a rational class $w$, and an identification

$$
V_{\mathbf Q}=\mathbf Qw\oplus K
$$

under which

$$
\boxed{
(tw+z)^3=-a t^3+b\,N_{K/\mathbf Q}(z),\qquad
\ell(tw+z)=\kappa t,
\qquad a,b,\kappa\in\mathbf Q_{>0}.
}
\tag{2}
$$

The action fixes $w$ and acts on $K$ by multiplication by a totally positive norm-one algebraic unit $\varepsilon$. In suitable real eigenvectors $e_1,e_2,e_3$, two of which are the forward and backward nef Perron classes, the same cubic is

$$
(tw+x_1e_1+x_2e_2+x_3e_3)^3
=-a t^3+6B x_1x_2x_3,\qquad B>0.
\tag{3}
$$

The residual Chern-null face is exactly

$$
\boxed{F_2=\mathbf R_{\ge0}e_1+\mathbf R_{\ge0}e_2.}
\tag{4}
$$

The third ray $\mathbf R_{\ge0}e_3$ is not nef. The three points $[e_i]$ are precisely the geometric singular points of the projective intersection cubic, each of type $A_2$, and they form one Galois orbit. Every nonzero rational class of $\ker\ell$ has nonzero cube, because the norm of a nonzero field element is nonzero.

Consequently, a rank-four target whose automorphism group is infinite and not virtually cyclic belongs to a uniformly bounded sector. In particular, an automorphism group containing a copy of $\mathbf Z^2$ gives this conclusion. The remaining virtually cyclic cubic-field case is not excluded.

## The irreducible cubic is forced

An infinite integral linear group contains an infinite-order element, and the numerical action of the automorphism group has finite kernel on this strict Calabi–Yau class; the arguments are recalled in [nef reduction](nef-reduction.md). Spectral radius one would give a fibration, so choose $g$ with spectral radius greater than one. Replace it by its square to arrange $\det T=1$.

The nef Perron theorem for $T$ and $T^{-1}$ supplies nonzero nef classes $u,v$ with

$$
Tu=\lambda u,\qquad Tv=\mu^{-1}v,\qquad \lambda,\mu>1.
\tag{5}
$$

The Chern functional is nonzero: otherwise an ample class would be Chern-null and the bounded identity-contraction sector would apply. Since $\ell T=\ell$, the number $1$ is an eigenvalue of $T$. Thus the four eigenvalues, counted with multiplicity, are

$$
1,\quad\lambda,\quad\mu^{-1},\quad\eta=\mu/\lambda.
\tag{6}
$$

They are all positive. Since $T$ is integral and unimodular, $\chi_T=(s-1)p$ with $p$ monic integral of degree three and constant term $-1$.

If $p$ is reducible over $\mathbf Q$, it has a rational root. The rational-root theorem and positivity make that root $1$. Its other factor is then an irreducible reciprocal quadratic whose roots are $\lambda$ and $\lambda^{-1}$; in particular $\mu=\lambda$. The space

$$
\ker q(T)=\mathbf Ru\oplus\mathbf Rv
$$

is a rational plane. The cone spanned by $u,v$ contains a nonzero rational nef class, and $\ell(u)=\ell(v)=0$ by invariance. This gives the bounded Chern-null sector, contrary to the residual assumption. Hence $p$ is irreducible.

Its three roots are distinct in characteristic zero. In particular $\eta\ne1$, so

$$
\lambda\ne\mu.
\tag{7}
$$

The two nontrivial dynamical degrees are therefore unequal in this residual case. No theorem asserting a geometric consequence merely from that inequality is being assumed.

Set $E_{\mathbf Q}=\ker p(T)$. Invariance of $\ell$ gives $p(1)\ell|_E=0$, so $E=\ker\ell$. The fixed space of $T$ is a rational line complementary to $E$; choose its rational generator $w$ with $\ell(w)>0$.

## The actual cubic becomes a norm

Write the roots of $p$ as $\lambda,\mu^{-1},\eta$, with corresponding real eigenvectors $e_1=u,e_2=v,e_3$. First $e_1^2=0$ in the numerical curve space. Indeed, the action on numerical curves has spectrum reciprocal to (6), by the nondegenerate divisor–curve pairing. If $e_1^2$ were nonzero, $\lambda^2$ would belong to

$$
\{1,\lambda^{-1},\mu,\eta^{-1}\}.
$$

The only possibility is $\lambda^2=\mu$, since $\eta^{-1}=\lambda/\mu<\lambda$. But then $\eta=\lambda$, contradicting the distinctness of the roots of $p$. Thus $e_1^2=0$. Because $p$ is irreducible and the intersection tensor is rational, Galois conjugacy gives

$$
e_1^2=e_2^2=e_3^2=0.
\tag{8}
$$

Here Galois acts on the three eigenlines; their individual normalizations do not affect square-zero.

The only mixed monomials that can survive cubic invariance are those whose three eigenvalues multiply to one. The relations (8) remove every repeated-eigenvector monomial. Also

$$
w^2e_i=0,\qquad we_ie_j=0\quad(i\ne j),
\tag{9}
$$

because the relevant eigenvalues are respectively the nonunit root $a_i$ and $a_ia_j=a_k^{-1}\ne1$. Consequently

$$
(tw+x_1e_1+x_2e_2+x_3e_3)^3
=A t^3+6B x_1x_2x_3,
\quad A=w^3,\quad B=e_1e_2e_3.
\tag{10}
$$

Both constants are nonzero. If $A=0$, (9) would put $w$ in the radical of every ample Hodge-index form, which is impossible. If $B=0$, the same is true for every vector of $E$. Equivalently, the independent nef vectors $u,v$ have $Huv>0$ for every ample $H$, while (9) would make their product zero if $B=0$.

Since $p$ is irreducible, $E_{\mathbf Q}$ is one-dimensional over $K=\mathbf Q[s]/(p)$, with $T$ acting by multiplication by $\varepsilon=s\bmod p$. The three eigen-coordinates are the three real embeddings of an element of $K$, up to fixed nonzero scalar factors. Thus the rational cubic $F|_E$ is a nonzero rational multiple of $N_{K/\mathbf Q}$. The integral unimodular action makes $\varepsilon$ an algebraic unit, and (6) gives total positivity and norm one.

This argument obtains the norm form from an assumed actual automorphism of an actual Calabi–Yau threefold. It does not assert that an arbitrary norm form or integral lattice is geometrically realizable.

## Hodge index fixes the sign

Take a rational ample class

$$
H=t_Hw+h_1e_1+h_2e_2+h_3e_3.
$$

Its coefficient $t_H$ is positive, since $\ell(H)>0$ and $\ell(w)>0$. The coefficients $h_1,h_2$ are positive with the chosen nef orientations of $e_1,e_2$, as is seen by normalized forward and backward iterates of $H$. Moreover

$$
He_1e_2=B h_3>0.
\tag{11}
$$

Choose the sign of $e_3$ so that $B>0$; then $h_3>0$. None of these three coefficients vanishes.

The ample Hodge-index form $q_H(D,D')=HDD'$ is the orthogonal sum of the one-dimensional value $At_H$ on $\mathbf Rw$ and the matrix

$$
B
\begin{pmatrix}
0&h_3&h_2\\
h_3&0&h_1\\
h_2&h_1&0
\end{pmatrix}
\tag{12}
$$

on $E_{\mathbf R}$. The latter matrix has determinant $2B^3h_1h_2h_3>0$ and trace zero. It is therefore nondegenerate of signature $(1,2)$. Since $q_H$ has signature $(1,3)$, its remaining summand satisfies $At_H<0$. Hence $A<0$.

For the rational form (2), identify the rational $E$-component of the chosen rational ample $H$ with $1\in K$. Its cube is $6Bh_1h_2h_3>0$, so the norm coefficient $b$ is positive. Put $a=-w^3>0$ and $\kappa=\ell(w)>0$.

There is also a useful obstruction to averaging toward the fixed line:

$$
wH'^2=A\,t_{H'}^2<0
\tag{13}
$$

for every ample $H'$. Thus $w$ is not pseudoeffective. In particular the invariant rational class with positive Chern degree cannot supply a nef divisor. The opposite class has negative Chern degree; its effectivity is not established.

## The third eigenray is the missing nef class

In the residual sector, every Chern-null nef class has cube zero. The convex face contains $e_1,e_2$. If it contained a class with nonzero $e_3$ coordinate, the cubic would not vanish identically on the linear span of that class together with $e_1,e_2$: equation (10) has nonzero coefficient $B$.

But a polynomial that vanishes on a convex cone also vanishes on its linear span, since the cone has relative interior. Therefore

$$
F_2\subseteq\mathbf Re_1+\mathbf Re_2.
$$

For a class $D=xe_1+ye_2$ in that plane, nefness gives

$$
HDe_1=y\,He_1e_2\ge0,\qquad
HDe_2=x\,He_1e_2\ge0.
$$

Equation (11) implies $x,y\ge0$, proving (4).

The projective singular locus of (10) is obtained by setting

$$
3At^2=0,\qquad x_1x_2=x_1x_3=x_2x_3=0.
$$

It consists exactly of $[e_1],[e_2],[e_3]$. In the chart $x_i=1$, the equation near the corresponding point is $A t^3+6B x_jx_k=0$, the usual $A_2$ surface singularity. These are singularities of the projective intersection cubic, not of the smooth variety $X$.

The three points form one Galois orbit because $p$ is irreducible. Their rational span is all of $E$, while the span of the two nef points is an irrational plane. Galois conjugacy of the cubic singularities does not preserve the geometric nef cone and does not make $e_3$ nef.

## A second independent unit would close the branch

Let $A(X)$ be the integral numerical image of $\operatorname{Aut}(X)$. Every element preserves the cubic and hence permutes its three geometric singular points. Pass to a subgroup $G$ of finite index fixing all three eigenlines.

The line $\mathbf Rw$ is intrinsically characterized by

$$
\{d\in V_{\mathbf R}:dEE=0\}=\mathbf Rw.
\tag{14}
$$

Thus $G$ preserves that line. Since every element also preserves $\ell$ and $\ell(w)\ne0$, it fixes $w$ itself. On the three eigenlines it is diagonal, with multipliers $r_1,r_2,r_3$. The first two are positive because the corresponding nef rays are preserved. Cubic invariance gives $r_1r_2r_3=1$, so the third is positive too.

The map

$$
\tau:G\longrightarrow
\{(a_1,a_2,a_3)\in\mathbf R^3:a_1+a_2+a_3=0\},
\qquad
\tau(h)=(\log r_1,\log r_2,\log r_3),
\tag{15}
$$

is an injective group homomorphism. Its image is discrete: a sequence of logarithms tending to zero gives integral numerical matrices tending to the identity, so those matrices are eventually the identity. Consequently $G$ is a free abelian group of rank at most two.

If its rank were two, its logarithms would be a full lattice in the plane in (15). Such a lattice meets the nonempty open cone

$$
a_3>\max\{a_1,a_2,0\}.
\tag{16}
$$

Choose $h$ corresponding to a point there. Then $r_3>1$ is its unique largest eigenvalue, and the ample class from (11) satisfies

$$
\frac{h^{n*}H}{r_3^n}\longrightarrow h_3e_3.
\tag{17}
$$

The limit is nef and $h_3>0$. This contradicts (4). Equivalently, all three eigenrays would then be nef, and their cone would contain rational Chern-null big classes, placing $X$ in the bounded birational $c_2$-contraction sector.

It follows that $G$ has rank one, since it contains a power of the chosen infinite-order action. The numerical kernel is finite, so $\operatorname{Aut}(X)$ is virtually infinite cyclic.

No Dirichlet-unit rank theorem is needed for this argument: integrality supplies discreteness, and the open cone (16) supplies the extra nef ray if two independent logarithmic directions exist.

## Exact gap

The remaining configuration has one cyclic arithmetic direction and an irrational two-dimensional nef face inside a rational three-dimensional Chern hyperplane. Its rational cubic is constrained to (2), its fixed positive-Chern direction is not pseudoeffective by (13), and its two nef singular rays span no rational plane.

The argument provides no reason that the third singular ray is nef for a single cyclic action. Positive iterates isolate the largest eigenvalue and negative iterates the smallest; the intermediate eigenvalue is not isolated by either limit. Nor does the norm form supply an effective class, a controlled birational transition, a bounded integral volume, or a bound on $h^{2,1}$.

Thus two concrete ways to close this rank-four dynamic branch remain: prove that its intermediate singular ray becomes nef on an eligible smooth birational model, or produce an additional independent numerical automorphism. Neither has been established here. A rank-four target with finite automorphism group lies outside this dynamic argument altogether.

## Source

* [Nef reduction](nef-reduction.md), for the accepted semiampleness and uniformly bounded target sectors.
* [A singular quadric forced by a nonbig nef face](../../calabi-yau-threefold-hodge-bounds/work/chern-null-face-singular-quadric.md), for the inherited face geometry and earlier Picard-rank-at-most-three result; the rank-four spectral and unit argument above is derived separately.
* V. Lazić, K. Oguiso, and T. Peternell, [Automorphisms of Calabi–Yau threefolds with Picard number three](https://arxiv.org/pdf/1310.8151), §2–3, for the standard nef-eigenvector and invariant-intersection method.
* Z. Li, [On the nef cone and automorphism group of Calabi–Yau threefolds](https://escholarship.org/uc/item/31s7r807), 2020 dissertation, Chapter 4, studies the rank-four spectral setting. No assertion there about nefness of all three eigenlines is used in this note.
