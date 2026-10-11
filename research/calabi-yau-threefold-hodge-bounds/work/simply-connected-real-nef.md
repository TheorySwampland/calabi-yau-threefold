# Simply connected obstruction to real nef nonvanishing

## Result

There exist a smooth simply connected projective Calabi–Yau threefold \(X\) and a nef real divisor class \(D\in N^1(X)_{\mathbb R}\) such that

\[
D^3=0,\qquad \nu(D)=2,\qquad c_2(X)\cdot D=12,
\]

but \(D\) is not numerically equivalent to an effective real divisor. Here an effective real divisor means a finite sum of prime divisors with nonnegative real coefficients. The construction below is a complete argument assembled from the cited existence results and the displayed calculations; it remains pending independent review.

More generally, on this fixed \(X\) there is a family \(D_a\), for every \(a>0\), with the same nonvanishing failure and \(c_2(X)\cdot D_a=24a\).

This does not contradict nonvanishing or semiampleness statements for rational nef divisors: every \(D_a\) here is irrational. Moreover, \(c_2(X)\) is not strictly positive on the entire nonzero nef cone. The construction supplies a nonzero nef class \(A\) with \(c_2(X)\cdot A=0\). Thus the result does not settle a variant that assumes global strict positivity of \(c_2(X)\).

## Surface input

Choose a complex unnodal Coble surface \(T\). It is a smooth rational surface with \(K_T^2=-1\), \(|-K_T|=\varnothing\), and a unique smooth rational curve \(B\in|-2K_T|\), with \(B^2=-4\). General Coble surfaces provide such examples. The double cover

\[
p:S\longrightarrow T
\]

branched over \(B\) is a projective K3 surface. Its deck involution \(\iota\) is anti-symplectic and fixes exactly the ramification curve \(R\), a smooth rational curve. These facts, and the inclusion \(W_{10}(2)\subseteq\operatorname{Aut}(T)^*\), are given in [Cantat–Dolgachev, *Rational surfaces with a large group of automorphisms*, §3.1, Remark 3.3, Theorem 3.5, and Remark 3.12](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/jams12.pdf).

Here \(W_{10}(2)\) is the level-two subgroup of the Weyl group of \(K_T^\perp\). We next exhibit a hyperbolic element of this subgroup explicitly, so the required positive entropy automorphism does not depend on an additional existence assertion.

## Hyperbolic element

Use the geometric basis \(e_0,e_1,\ldots,e_{10}\) of \(\operatorname{Pic}(T)\), with intersection form \(\operatorname{diag}(1,-1,\ldots,-1)\), and

\[
K_T=-3e_0+e_1+\cdots+e_{10}.
\]

Set

\[
\alpha=e_0-e_1-e_2-e_3,
\qquad
\beta=5e_0-e_1-e_2-2(e_4+e_5+e_6+e_7+e_8+e_9)-e_{10}.
\]

Then

\[
\alpha^2=\beta^2=-2,\qquad
K_T\cdot\alpha=K_T\cdot\beta=0,\qquad
\alpha\cdot\beta=3.
\]

For a root \(\gamma\), write \(s_\gamma(v)=v+(v\cdot\gamma)\gamma\). The root \(\beta\) belongs to the Weyl orbit of \(\alpha\): successively reflect it in

\[
e_0-e_4-e_5-e_6,\qquad
e_0-e_7-e_8-e_9,\qquad
e_0-e_1-e_2-e_4.
\]

The resulting classes are

\[
\begin{aligned}
&4e_0-e_1-e_2-e_4-e_5-e_6-2e_7-2e_8-2e_9-e_{10},\\
&2e_0-e_1-e_2-e_4-e_5-e_6-e_{10},\\
&e_0-e_5-e_6-e_{10}.
\end{aligned}
\]

Each reflecting root, and the final root, is obtained from \(\alpha\) by permuting exceptional coordinates. Thus \(u=s_\alpha s_\beta\in W_{10}\).

On the ordered basis \((\alpha,\beta)\), its matrix is

\[
u=\begin{pmatrix}8&-3\\3&-1\end{pmatrix},
\qquad
\det(u)=1,\qquad \operatorname{tr}(u)=7.
\]

The orthogonal complement of this plane is fixed. The eigenvalues on the plane are \(\lambda_0^{\pm1}\), where

\[
\lambda_0=\frac{7+3\sqrt5}{2}>1.
\]

Modulo two, the span of \(\alpha,\beta\) is nondegenerate, the two root reflections have a product of order three on that span, and their product is the identity on its orthogonal complement. Hence \(u^3\) is the identity modulo two. Since it fixes \(K_T\), this gives \(u^3\in W_{10}(2)\).

The surface input therefore supplies \(g\in\operatorname{Aut}(T)\) with

\[
g^*=u^3,\qquad
\lambda:=\lambda_0^3=161+72\sqrt5>1.
\]

Choose the nef eigenclass \(\ell\ne0\) with \(g^*\ell=\lambda\ell\). For completeness, it can be obtained as the nonzero limit of \(\lambda^{-n}(g^n)^*H_T\), up to normalization, for an ample class \(H_T\). The two eigenvectors for \(\lambda\) and \(\lambda^{-1}\) are the boundary rays of the positive cone of their hyperbolic plane. An ample class has nonzero component in the expanding direction, so this limit is nonzero; it is nef because every approximating class is ample.

Preservation of the intersection form and of \(K_T\) gives

\[
\ell^2=0,\qquad K_T\cdot\ell=0.
\]

The ray \(\mathbb R_{>0}\ell\) is irrational. Indeed, if it contained a nonzero rational class, the integral matrix \(g^*\) would have the irrational eigenvalue \(\lambda\) on a rational eigenvector, which is impossible.

## Surface nonvanishing lemma

Let \(V\) be a smooth projective surface and let \(L\ne0\) be a nef real numerical divisor class with \(L^2=0\). If \(L\) is numerically equivalent to an effective real divisor, then its ray is rational.

To prove this, suppose

\[
L\equiv\sum_{i=1}^r a_i C_i,\qquad a_i>0,
\]

where the \(C_i\) are distinct irreducible curves. Nefness and \(L^2=0\) imply \(L\cdot C_i=0\) for every \(i\). Thus the integral intersection matrix \(M=(C_i\cdot C_j)\) satisfies \(Ma=0\).

The kernel of an integral matrix is defined over \(\mathbb Q\). Its rational points are dense in its real points, so there is a rational vector \(b\in\ker M\) sufficiently close to \(a\) that all \(b_i>0\). The nonzero effective rational divisor \(Q=\sum_i b_iC_i\) consequently satisfies

\[
Q^2=0,\qquad Q\cdot L=0.
\]

For a nonzero nef isotropic class, the intersection form on \(L^\perp\) is negative semidefinite with radical precisely \(\mathbb R L\), by the Hodge index theorem. Hence \([Q]\in\mathbb R L\). Both classes have positive intersection with an ample divisor, so their rays agree. This proves the lemma.

In particular, the irrational class \(\ell\) constructed above is not numerically equivalent to an effective real divisor on \(T\).

## Threefold construction

Every automorphism of \(T\) preserves the unique branch curve \(B\) and lifts to an automorphism of its canonical double cover \(S\). Explicitly, the cover is defined by the algebra \(\mathcal O_T\oplus\omega_T\), whose multiplication uses a section of \(\omega_T^{-2}\) cutting out \(B\). Pullback by \(g\) multiplies this section by a nonzero scalar, which can be absorbed by rescaling the second summand over \(\mathbb C\). Choose a lift \(\widetilde g\). It commutes with the deck involution \(\iota\).

Let \(E\) be any elliptic curve, let \([-1]\) denote inversion, and put \(\tau=\iota\times[-1]\) on \(S\times E\). Its fixed locus is the disjoint union

\[
R\times E[2]
\]

of four smooth rational curves. Blow up these curves:

\[
W=\operatorname{Bl}_{R\times E[2]}(S\times E).
\]

The involution lifts to \(W\), and the quotient \(X=W/\langle\tau\rangle\) is the smooth projective crepant resolution of \((S\times E)/\langle\tau\rangle\). Since the fixed curve is nonempty, \(K_X\simeq\mathcal O_X\) and \(\pi_1(X)=1\), by [Voisin, *Miroirs et involutions sur les surfaces K3*, Lemma 1.3, p. 280](https://numdam.org/item/AST_1993__218__273_0.pdf). Thus \(H^1(X,\mathcal O_X)=0\), and Serre duality gives \(H^2(X,\mathcal O_X)=0\). This is a Calabi–Yau threefold also under the convention requiring simple connectedness.

The two projections induce morphisms

\[
q:X\longrightarrow T=S/\langle\iota\rangle,
\qquad
f:X\longrightarrow E/\langle[-1]\rangle\simeq\mathbb P^1.
\]

For a general fiber \(F\) of \(f\), one has \(F\simeq S\), and \(q|_F\) identifies with \(p:S\to T\). In particular, \(F\) is a nef Cartier divisor with \(F^2\equiv0\).

The automorphism \(\widetilde g\times\operatorname{id}_E\) preserves the blow-up center and commutes with \(\tau\). It therefore induces an automorphism \(g_X\) of this same smooth model \(X\), with

\[
q\circ g_X=g\circ q,\qquad f\circ g_X=f.
\]

## Chern pairing and numerical dimension

Put

\[
A=q^*\ell,\qquad D_a=A+aF\quad(a>0).
\]

Both summands are nef. The restriction \(A|_F=p^*\ell\) is nonzero, so \(A\ne0\). Projection formula and \(\ell^2=0\) imply \(A^2\equiv0\): for every divisor class \(H\) on \(X\),

\[
A^2\cdot H=\ell^2\cdot q_*H=0.
\]

Since \(g_X^*A=\lambda A\) and automorphisms preserve \(c_2(X)\),

\[
c_2(X)\cdot A
=c_2(X)\cdot g_X^*A
=\lambda\,c_2(X)\cdot A.
\]

As \(\lambda>1\), it follows that \(c_2(X)\cdot A=0\). The normal bundle of a smooth fiber \(F\) is trivial, so the tangent sequence restricted to \(F\) gives

\[
c_2(X)\cdot F=\int_F c_2(F)=24.
\]

Consequently

\[
c_2(X)\cdot D_a=24a.
\]

The relations \(A^2\equiv0\) and \(F^2\equiv0\) show \(D_a^3=0\). For an ample divisor \(H\) on \(X\), however,

\[
D_a^2\cdot H
=2a\,A\cdot F\cdot H
=2a\,(p^*\ell)\cdot H|_F
>0.
\]

The last inequality holds because \(p^*\ell\) is a nonzero nef class on the surface \(F\), and \(H|_F\) is ample. Thus \(\nu(D_a)=2\). Choosing \(a=1/2\) gives the asserted Chern degree \(12\).

## Failure of numerical effectivity

Suppose \(D_a\equiv Z\) for an effective real divisor \(Z\) on \(X\). Choose a general smooth fiber \(F\) that is not contained in any component of \(Z\). Then \(Z|_F\) is an effective real divisor and

\[
Z|_F\equiv D_a|_F=p^*\ell.
\]

Push forward under the finite double cover \(p:F\simeq S\to T\). Numerical equivalence is compatible with this pushforward, and it preserves effectivity, so

\[
p_*(Z|_F)\equiv p_*p^*\ell=2\ell
\]

is an effective real representative of \(2\ell\). This contradicts the surface nonvanishing lemma and the irrationality of the ray of \(\ell\). Therefore no \(D_a\) is numerically equivalent to an effective real divisor.

The same restriction and pushforward also show that \(D_a\) cannot have a rational numerical class. All these classes are nevertheless pseudoeffective, since they are nef on a projective variety; the failure concerns representation by a finite effective real divisor, not membership in the closure of the effective cone.

## Consequence for the reduction

Simple connectedness does not permit replacing a rational nef nonvanishing statement by its real analogue, even when the real class has numerical dimension two and strictly positive Chern pairing. The example has \(c_2(X)\cdot D=12\), so a small positive pairing for the individual class does not repair that replacement.

The missing hypothesis in a proposed stronger version could still be global strict positivity of \(c_2(X)\) on the nonzero nef cone: the eigenclass \(A\) makes this example fail that hypothesis. This construction provides no counterexample to rational nef abundance and no unbounded sequence of Hodge numbers.
