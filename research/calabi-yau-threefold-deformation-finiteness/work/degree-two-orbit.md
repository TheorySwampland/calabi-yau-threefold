# Degree-two K3 fibration and absolute birational orbit

## Result

The fiber-ring assumption in [ramification-flop.md](ramification-flop.md) can be removed. The replacement is a holomorphic Lefschetz calculation on the smooth total space, together with a numerical argument that excludes reducible and multiple fibers.

Let \(X\) be a smooth projective strict Calabi–Yau threefold over \(\mathbb C\), with \(\rho(X)=2\). Let

\[
f:X\longrightarrow\mathbb P^1
\]

have connected fibers and smooth general fiber a K3 surface. Suppose that a Cartier divisor \(H\) restricts to an ample divisor of square two on the generic fiber. Write \(F=f^*(p)\) for the fiber class.

**Theorem.** Under these hypotheses, every fiber is integral and reduced, \(X\) is simply connected, and \(X\) is a Mori dream space. In particular, the entire absolute movable fan has finitely many marked chambers, and the smooth projective birational orbit has finitely many isomorphism classes.

The generic double-plane involution extends to a regular automorphism of \(X\). Its fixed locus consists of one smooth irreducible surface \(R\) and \(N\) isolated points, where

\[
0\leq N\leq4.
\]

The fixed surface satisfies

\[
R^3=K_R^2=27(4-N),\qquad
c_2(X)R=156-30N,\qquad
\chi(\mathcal O_R)=31-7N.
\tag{1}
\]

These statements allow arbitrary singular fibers. In particular, no normality, Du Val condition, or specified presentation of their section rings is assumed.

**Class-level consequence.** The class of all such threefolds is bounded. Its full closure under arbitrary finite alternations of smooth deformation and smooth projective birational modification is also bounded and contains finitely many smooth deformation classes.

This is a deduction in this note. The cited fixed-point formula supplies the new input; the final geometric reduction uses the mechanism established in [ramification-flop.md](ramification-flop.md#ramification-directed-flop).

## Integral fiber

The classes \(F,H\) form a rational basis of \(N^1(X)\), since \(F^2=0\) and

\[
H^2F=2,\qquad c_2(X)F=24.
\tag{2}
\]

The relative numerical divisor space has dimension one. Since \(H\) is ample on the generic fiber, its relative numerical class is a positive multiple of that of an ample divisor. Thus \(H\) is \(f\)-ample.

Every vertical prime divisor \(D\) is numerically proportional to \(F\). Indeed, write \(D\equiv aF+bH\) and intersect with \(HF\), using a general fiber disjoint from \(D\). This gives \(2b=0\).

Suppose that a fiber had two distinct irreducible components \(D_i,D_j\) which meet. They are Cartier because \(X\) is smooth. Their intersection is a nonzero effective curve cycle, so

\[
D_iD_jA>0
\]

for any ample divisor \(A\). This contradicts their numerical proportionality to \(F\), which gives \(D_iD_jA=0\). Connectedness of the fiber therefore forces its support to be irreducible.

Consequently every scheme-theoretic fiber is \(mS\), where \(S\) is a prime Cartier divisor. Here \(mS\sim F\); there are no embedded components because a fiber is a Cartier divisor on the smooth threefold.

Threefold Riemann–Roch and the exact sequences for \(S\) give

\[
\begin{aligned}
\chi(\mathcal O_S)
&=\chi(\mathcal O_X)-\chi(\mathcal O_X(-S))
=\frac{c_2S}{12}
=\frac2m,\\
\chi(\mathcal O_S(H))
&=\chi(\mathcal O_X(H))-\chi(\mathcal O_X(H-S))\\
&=\frac{H^2S}{2}+\frac{c_2S}{12}
=\frac3m.
\end{aligned}
\tag{3}
\]

Both are integers, so \(m\) divides both two and three. Hence \(m=1\). Every fiber is therefore integral and reduced.

This argument concerns the total-space numerical lattice and does not require a classification of singular K3 fibers.

## Regular involution

An ample degree-two polarization on a smooth K3 surface gives a finite double cover of \(\mathbb P^2\), branched along a smooth sextic. In the standard degree-two K3 description, the alternative unigonal case is excluded by ampleness; see [Thompson, Proposition 2.7](https://arxiv.org/html/1101.4763#S2). Thus the generic fiber has a deck involution, giving a birational involution \(\iota\) of \(X\) over \(\mathbb P^1\).

A birational map between smooth projective Calabi–Yau minimal models is small. The action on divisors therefore satisfies

\[
\iota^*F=F,\qquad \iota^*H=H+aF
\]

numerically. Squaring the involution gives \(a=0\). It acts trivially on \(N^1(X)\), and in particular takes every ample divisor to an ample divisor. The small map identifies the corresponding section rings. Taking Proj shows that \(\iota\) is a regular automorphism.

The line bundle \(\mathcal O_X(H)\) itself is invariant. Its transform is isomorphic to it on the generic fiber, so their difference is represented by a vertical divisor. The preceding section shows that every vertical prime is an entire reduced fiber; hence

\[
\iota^*H-H\sim bF
\]

for an integer \(b\). Applying \(\iota\) again gives \(2bF\sim0\), and therefore \(b=0\). Rescaling a chosen isomorphism equips \(\mathcal O_X(H)\) with an involutive linearization.

Choose the linearization whose restriction to the generic double plane is the natural pullback linearization from \(\mathcal O_{\mathbb P^2}(1)\). All generic sections of \(H\) and \(2H\) then have eigenvalue \(+1\).

The involution acts by \(-1\) on the holomorphic three-form: it is antisymplectic on the generic K3 fiber and fixes the base. Its fixed locus is smooth, by local linearization of a finite-order automorphism. Its components have dimension two or zero. A fixed curve would have tangent eigenvalues \((1,-1,-1)\), with determinant \(+1\), contradicting the action on the three-form.

Exactly one fixed surface dominates the base, because the generic fixed curve is a smooth irreducible plane sextic. There is no vertical fixed surface. Such a surface would be a whole fiber; at a general smooth point of that reduced fiber, its tangent eigenvalues would be \(+1,+1\), and the transverse eigenvalue would also be \(+1\), since the base parameter is invariant. Local linearization would make the involution the identity.

Write \(R\) for the resulting smooth irreducible fixed surface, and \(P_1,\ldots,P_N\) for the isolated fixed points. On the generic fiber, the ramification curve has class \(3H\). The vertical-divisor argument therefore gives an integral equality

\[
R\sim3H+bF
\tag{4}
\]

for some integer \(b\). The chosen linearization has weight \(+1\) on \(\mathcal O_X(H)|_R\): this is true along the generic branch curve, and the weight is constant on the connected fixed surface.

## Lefschetz calculation

Let \(\epsilon_j\in\{+1,-1\}\) be the linearization weight on \(H|_{P_j}\), and put

\[
N_-=\#\{j:\epsilon_j=-1\},\qquad
p=H^3,\quad c=c_2H,\quad q=H^2R.
\]

For an equivariant line bundle \(L\), write

\[
\Lambda(\iota,L)=
\sum_k(-1)^k\operatorname{Tr}
\bigl(\iota\mid H^k(X,L)\bigr).
\]

The required fixed-point formula is [Atiyah–Singer, *The index of elliptic operators: III*, equation (4.4), printed page 565](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf#page=21), equivalently the holomorphic form of their Theorem 4.6. Its contribution from a fixed component is the equivariant Chern character times its Todd class, divided by the equivariant Chern character of the alternating exterior powers of the conormal bundle.

Here put \(h=H|_R\) and \(r=R|_R=K_R\). The normal eigenvalue along \(R\) is \(-1\). Its contribution to \(\Lambda(\iota,nH)\) is therefore

\[
\int_R
\frac{e^{nh}\operatorname{Td}(R)}{1+e^{-r}}.
\tag{5}
\]

To degree two on the surface,

\[
\operatorname{Td}(R)
=1-\frac r2+\frac{r^2+c_2(R)}{12},
\qquad
\frac1{1+e^{-r}}=\frac12+\frac r4+0\cdot r^2.
\]

The degree-one terms cancel. Consequently (5) equals

\[
\frac{n^2H^2R}{4}
+\frac{c_2(R)-2K_R^2}{24}
=
\frac{n^2q}{4}
+\frac{c_2(X)R-R^3}{24}.
\tag{6}
\]

At an isolated fixed point the tangent action is \(-I\), so its contribution is \(\epsilon_j^n/8\). Thus

\[
\Lambda(\iota,nH)
=\frac{n^2q}{4}
+\frac{c_2(X)R-R^3}{24}
+\frac18\sum_{j=1}^N\epsilon_j^n.
\tag{7}
\]

For \(n=0\), strictness and the action on \(H^3(X,\mathcal O_X)\) give \(\Lambda(\iota,\mathcal O_X)=2\). Hence

\[
c_2(X)R-R^3+3N=48.
\tag{8}
\]

Subtracting this constant case from (7) gives

\[
\Lambda(\iota,nH)
=2+\frac{n^2q}{4}
+\frac{\sum_j\epsilon_j^n-N}{8}.
\tag{9}
\]

For \(n>0\), relative Kawamata–Viehweg vanishing gives

\[
R^kf_*\mathcal O_X(nH)=0\quad(k>0).
\]

The sheaves \(\mathcal E_n=f_*\mathcal O_X(nH)\) are locally free on \(\mathbb P^1\). The involution is the identity on \(\mathcal E_1\) and \(\mathcal E_2\), since this is true generically and these sheaves are torsion free. It is consequently the identity on their cohomology as well. Therefore

\[
\Lambda(\iota,H)=\chi(\mathcal O_X(H)),\qquad
\Lambda(\iota,2H)=\chi(\mathcal O_X(2H)).
\tag{10}
\]

Riemann–Roch, equations (9)–(10), and \(q=3p+2b\) give

\[
\begin{aligned}
\frac p6+\frac c{12}
&=2+\frac{3p+2b}{4}-\frac{N_-}{4},\\
\frac{4p}{3}+\frac c6
&=2+3p+2b.
\end{aligned}
\tag{11}
\]

Solving,

\[
p+2b=4-N_-,
\qquad
c=4p+36-6N_-.
\tag{12}
\]

Equations (2), (4), and (12) now imply

\[
R^3=27(4-N_-),\qquad
c_2(X)R=156-30N_-.
\]

Substitution into (8) forces \(N=N_-\). Thus every isolated point has weight \(-1\) on \(H\), and the preceding formulas are the first two identities in (1). Adjunction and Noether's formula give the third:

\[
\chi(\mathcal O_R)
=\frac{2R^3+c_2(X)R}{12}
=31-7N.
\]

The use of \(H\) and \(2H\), in addition to the structure sheaf, is essential here. No local algebra of a singular fiber enters this calculation.

## Surface bound

Suppose that \(\kappa(R)=-\infty\). The smooth projective surface \(R\) is rational or birationally ruled, so \(\chi(\mathcal O_R)\leq1\). Formula (1) gives \(N\geq5\), hence \(\chi(\mathcal O_R)<0\). For an irrational ruled surface and its blowups,

\[
K_R^2\leq8\chi(\mathcal O_R).
\]

Substituting (1) gives

\[
27(4-N)\leq8(31-7N),
\qquad\text{so}\qquad29N\leq140.
\]

This contradicts \(N\geq5\). Therefore \(\kappa(R)\geq0\).

A smooth projective nonruled surface has \(\chi(\mathcal O_R)\geq0\). It follows that \(N\leq4\). In fact the possibilities are

| \(N\) | \(K_R^2\) | \(\chi(\mathcal O_R)\) |
|---:|---:|---:|
| 0 | 108 | 31 |
| 1 | 81 | 24 |
| 2 | 54 | 17 |
| 3 | 27 | 10 |
| 4 | 0 | 3 |

Kodaira dimension zero is also impossible: its minimal surface has holomorphic Euler characteristic at most two. Thus \(\kappa(R)\) is one or two.

## Absolute orbit

For completeness, the geometric reduction from the preceding numerical conclusion is recorded here. Its detailed local flop argument is given in [ramification-flop.md](ramification-flop.md#ramification-directed-flop); that argument requires only the smooth nonruled fixed surface and trivial numerical involution action, both now established without fiber restrictions.

If \(R\) is not nef, run a negative extremal contraction for the klt pair \((X,\epsilon R)\), with \(0<\epsilon\ll1\). All its contracted curves lie in \(R\). It cannot be fiber type, because these curves do not cover \(X\). It cannot be divisorial: the exceptional divisor would be \(R\), and the induced contraction would cover \(R\) by \(K_R\)-negative rational curves, contradicting \(\kappa(R)\geq0\).

The contraction is therefore small. Every contracted curve on \(R\) is a \((-1)\)-curve, and the negative-definite intersection matrix forces the curves in this contraction to be disjoint. Their normal bundles in \(X\) are \(\mathcal O(-1)^{\oplus2}\), by the split normal sequence for \(C\subset R\subset X\). Their projective ordinary flop is smooth, and the transform of \(R\) is its smooth surface blowdown.

Repeat until \(R'\) is nef on a smooth model \(X'\). This terminates because each step decreases \(b_2(R)\). The involution remains regular: its numerical action is still the identity, so the induced small birational involution fixes an ample class and is regular by the section-ring argument. The surface \(R'\) is still its only divisorial fixed locus.

If \(\kappa(R)=2\), the nef surface divisor \(R'\) satisfies

\[
(R')^3=K_{R'}^2>0.
\]

Thus it is big. The finite quotient \(Y'=X'/\langle\iota\rangle\) is projective, \(\mathbb Q\)-factorial, and klt. Locally it is smooth along the fixed surface and has only singularities of type \(\frac12(1,1,1)\) at isolated fixed points. Pullback identifies its numerical divisor space with that of \(X'\), because

\[
\pi^*\pi_*D=D+\iota_*D\equiv2D.
\]

In particular \(\rho(Y')=2\). The ramification formula says

\[
-\pi^*K_{Y'}=R',
\]

so \(Y'\) is weak Fano. A klt weak Fano variety is of Fano type, and hence a Mori dream space by [BCHM, Corollary 1.3.1 in v2](https://arxiv.org/html/math/0610203v2#S1.SS3). The equal-Picard-number finite-cover criterion of [finite-cover.md](finite-cover.md#finite-cover-criterion), deduced from [Okawa, Theorem 3.1](https://arxiv.org/html/1104.1326), makes \(X'\) a Mori dream space. Small modifications preserve its Cox ring, so \(X\) is a Mori dream space too.

If \(\kappa(R)=1\), the minimal surface has square zero. The initial square \(27(4-N)\) is nonnegative, and every surface blowdown increases it. Thus \(N=4\), no flop was needed, and \(R\) was already nef with \(R^3=0\). The two independent effective nef non-big classes \(F,R\), with \(R^2F=18\), are the two pseudo-effective boundary rays. Therefore

\[
\overline{\operatorname{Eff}}(X)
=\operatorname{Nef}(X)
=\overline{\operatorname{Mov}}(X)
=\langle F,R\rangle.
\]

Both generators are semiample: this is immediate for \(F\), and follows from threefold log abundance for \((X,\epsilon R)\) for \(R\). Their contractions are respectively a K3 fibration and a genus-one fibration. There is no small wall. This is the Mori dream property with a single movable chamber and a unique smooth projective birational model.

In both cases the conclusion concerns the full absolute movable fan. It is not limited to modifications over the original \(\mathbb P^1\).

## Multiplication defect

The degree-two multiplication map remains useful even with arbitrary singular fibers:

\[
\mu:\operatorname{Sym}^2\mathcal E_1\longrightarrow\mathcal E_2.
\]

It is an isomorphism on the generic double-plane fiber, so it is injective between vector bundles of rank six and has torsion cokernel \(T\). Write \(a=\deg\mathcal E_1\). Relative vanishing and Riemann–Roch give

\[
\deg\mathcal E_n
=\frac{n^3p}{6}+\frac{nc}{12}-n^2-2.
\tag{13}
\]

Since \(\deg(\operatorname{Sym}^2\mathcal E_1)=4a\),

\[
\ell(T)=\frac{4p-c+36}{6}=N.
\tag{14}
\]

Also (12)–(13) give

\[
p=2a+N,\qquad c=8a-2N+36.
\tag{15}
\]

Thus the multiplication defect has length at most four without assuming a local fiber-ring classification. Equation (14) is an equality of total numbers. It does not, in this generality, identify its support or local lengths with a list of unigonal fibers or with the individual isolated fixed points.

## Bounded source and closure

Every source \(X\) is simply connected. Remove the finitely many singular values to obtain a smooth K3 bundle \(X_U\to U\). Its simply connected fibers give \(\pi_1(X_U)\cong\pi_1(U)\). Each removed fiber is integral and reduced, so it has a point where \(f\) is smooth; a local analytic section over a disk kills the corresponding meridian in \(\pi_1(X)\). The inclusion \(X_U\hookrightarrow X\) is surjective on fundamental groups, and the meridians generate \(\pi_1(U)\). Hence \(\pi_1(X)=1\).

The pair \(F,H\) is an integral basis of \(\operatorname{Pic}(X)\). Write the numerical class of any divisor \(D\) as \(uF+vH\), with rational coefficients. On a smooth K3 fiber, the class is \(vH_F\), and the even intersection form gives \(v^2=D_F^2/2\in\mathbb Z\). Rationality forces \(v\in\mathbb Z\). The line bundle \(D-vH\) is trivial on the generic fiber. A rational trivialization then has vertical divisor, which is an integral sum of reduced fibers, so \(u\in\mathbb Z\). The same argument excludes torsion.

Twisting \(H\) by \(bF\) preserves its generic polarization and changes \(a=\deg\mathcal E_1\) by \(3b\). Normalize \(a\) to \(0,1,\) or \(2\). Equations (2) and (15) give the integral forms

\[
(uF+vH)^3=6uv^2+(2a+N)v^3,
\]

\[
c_2(uF+vH)=24u+(8a-2N+36)v,
\qquad
a\in\{0,1,2\},\quad N\in\{0,\ldots,4\}.
\tag{16}
\]

There are at most fifteen numerical pairs in this list. It is not asserted that all occur or that distinct pairs correspond to distinct deformation classes.

[Wilson, Theorem 0.3](https://arxiv.org/html/1706.01268v8) bounds simply connected rank-two Calabi–Yau threefolds with fixed integral cubic and \(c_2\) forms. Thus (16) bounds the whole source class and supplies finitely many source deformation classes. Choose actual representatives \(X_1,\ldots,X_s\) from the class.

Each \(X_i\) has a finite absolute birational orbit by the theorem. The deformation/birational commutation proved in [rank-two-closure.md](rank-two-closure.md) gives

\[
\mathcal C(\{X_1,\ldots,X_s\})
=\bigcup_{i=1}^s D(B(X_i)).
\]

The right side contains finitely many smooth deformation classes. Simple connectedness and Picard number two persist through both allowed operations. This finite orbit list therefore gives finitely many integral cubic/\(c_2\) pairs on the entire closure; a second application of Wilson's theorem bounds it.

The number fifteen counts only source numerical pairs. No bound of fifteen on source deformation classes, absolute chamber counts, or closure deformation classes is claimed.

## Scope

The required degree-two polarization is an actual line bundle on the generic K3 surface over \(\mathbb C(\mathbb P^1)\), or equivalently a global Cartier divisor after taking its closure on the smooth \(X\). A generic Cartier divisor extends in this way, and the rank-two argument makes the extension relatively ample.

The theorem does not assume that the relative double-plane map extends to an everywhere finite map to a \(\mathbb P^2\)-bundle. The example in [genus-two-fibration.md](genus-two-fibration.md#actual-obstruction) shows why that stronger presentation can fail. Instead the regular involution produces a different finite quotient, which becomes weak Fano after the ramification-directed flops.

No assertion is made here that an arbitrary geometric degree-two class descends to the generic field. Nor is the argument a finiteness theorem for higher-degree K3 polarizations, abelian-surface fibrations, or arbitrary rank-two Calabi–Yau threefolds. For the explicitly polarized degree-two K3-fibered class, however, the former condition on every singular fiber has been removed.
