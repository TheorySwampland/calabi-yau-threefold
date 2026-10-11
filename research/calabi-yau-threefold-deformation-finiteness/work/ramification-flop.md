# Ramification surface and absolute flop finiteness

## Result

The degree-two relative algebra gives a general geometric mechanism even when unigonal fibers occur. It is not necessary to identify a global weighted complete intersection with a Cox-ring presentation.

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\), and let \(f:X\to\mathbb P^1\) be a K3 fibration with connected fibers. Suppose that a Cartier divisor \(H\) is relatively ample and has square two on a general fiber. Assume, in addition, that every fiber is integral and its polarized section ring has one of the forms

\[
\mathbb C[x_1,x_2,x_3,z]/(z^2-f_6(x))
\tag{H}
\]

or

\[
\mathbb C[x_1,x_2,x_3,y,z]/
(q_2(x),z^2-g_6(x,y)),
\qquad g_6(0,0,0,1)\ne0,
\tag{U}
\]

where \(\deg x_i=1\), \(\deg y=2\), and \(\deg z=3\). These are fiberwise conditions, not an assumption of one global weighted presentation.

**Theorem.** Under these hypotheses, \(X\) is a Mori dream space. In particular, its entire absolute movable fan has finitely many marked chambers, and its smooth projective birational orbit has finitely many isomorphism classes.

The unigonal divisor \(\tau\) is reduced and satisfies

\[
0\leq t:=\deg\tau\leq4.
\]

There is a smooth irreducible ramification surface \(R\subset X\) with

\[
R^3=K_R^2=27(4-t),\qquad
c_2(X)\cdot R=156-30t,\qquad
\chi(\mathcal O_R)=31-7t.
\tag{1}
\]

The argument has two outcomes.

* If \(R\) is of general type, a finite sequence of ordinary projective flops makes it nef and big. The quotient by the deck involution is then a \(\mathbb Q\)-factorial klt weak Fano threefold. Its Mori dream property passes to the double cover.
* Otherwise \(t=4\), \(R\) is already nef, and \(\operatorname{Nef}(X)=\overline{\operatorname{Mov}}(X)=\langle F,R\rangle\), where \(F\) is the original K3 fiber. Both boundary contractions are fiber type, and \(X\) has a unique smooth projective birational model.

**Actual geometric subclass.** The fiber-ring hypothesis is satisfied if every fiber is a normal K3 surface with at worst Du Val singularities. On its minimal resolution, the pulled-back polarization is nef of square two, and the degree-two K3 section-ring classification gives (H) or (U). Thus the theorem proves absolute orbit finiteness for the whole rank-two degree-two K3-fibered Du Val subclass, including its unigonal fibers.

**Class-level consequence.** The full closure of the class in this theorem under arbitrary finite alternations of smooth deformation and smooth projective birational modification is bounded and contains finitely many smooth deformation classes. The proof below supplies finitely many numerical source pairs, rather than assuming a global finite presentation or a uniform bound on every chamber count.

## Regular deck involution

The generic polarized K3 surface is a double plane. Its deck involution determines a birational involution \(\iota\) of \(X\) over \(\mathbb P^1\). Any birational map between smooth projective Calabi–Yau minimal models is an isomorphism in codimension one, so strict transform gives its action on divisors.

The classes \(F,H\) form a rational basis of \(N^1(X)\). The involution fixes \(F\), and its restriction to the generic K3 fiber preserves \(H\). Consequently

\[
\iota^*F=F,\qquad \iota^*H=H+aF.
\]

The equality \(\iota^2=1\) forces \(a=0\). Thus \(\iota\) acts trivially on \(N^1(X)\). In particular the strict transform of an ample divisor is ample. The small birational map identifies its section ring with that of its transform; taking Proj shows that \(\iota\) is an actual automorphism.

There is also a linearization of \(\mathcal O_X(H)\). Its transform and itself are isomorphic on the generic fiber, so their difference is a vertical divisor. Every fiber is integral and reduced; hence every vertical prime divisor is a whole fiber. The difference is therefore \(bF\) integrally. Squaring the involution gives \(b=0\), and rescaling the line-bundle isomorphism gives an involutive linearization.

The automorphism acts by \(-1\) on the holomorphic three-form: on a general K3 fiber the double-plane involution is antisymplectic, and it fixes the base. Its fixed locus consists of smooth surfaces and isolated points. Smoothness follows from local linearization of a finite-order automorphism. A fixed curve would have local eigenvalues \((1,-1,-1)\), whose determinant is \(+1\), so is incompatible with this action on the three-form.

There is precisely one fixed surface. Over the generic base point it is the smooth irreducible plane sextic branch curve, so exactly one horizontal component exists. A vertical fixed surface would be a whole fiber. At a general smooth point of a reduced fiber, the base parameter is a local transverse coordinate. Since the involution fixes the base, its transverse eigenvalue would be \(+1\), as would both tangent eigenvalues. Local linearization would then make the automorphism the identity, a contradiction.

Denote the resulting smooth irreducible fixed surface by \(R\). These facts are proved on the given smooth model; no regularity of a merely generic involution has been assumed.

## Relative algebra and ramification class

Put \(\mathcal E_n=f_*\mathcal O_X(nH)\), and write

\[
a=\deg\mathcal E_1,\qquad
t=\ell\operatorname{coker}(\operatorname{Sym}^2\mathcal E_1\to\mathcal E_2).
\]

Relative vanishing and the calculation in [genus-two-fibration.md](genus-two-fibration.md#relative-multiplication) give

\[
\operatorname{rk}\mathcal E_n=n^2+2,\qquad
H^3=2a+t,\qquad c_2H=8a-2t+36.
\tag{2}
\]

The fiber-ring hypotheses give the local relative presentation with one quadratic relation and one sextic relation. The degree-two relation is \(q_2(x)-u^ry\) near a point of \(\tau\), where \(u\) is a local base parameter. The relative subalgebra generated by degrees one and two will be denoted by \(\mathcal A\).

Choose the linearization so that the \(x_i\) are anti-invariant. The remaining degree-three eigensummand is a line bundle \(L\), locally generated by \(z\), and

\[
\mathcal R=\mathcal A\oplus(\mathcal A[-3]\otimes L).
\tag{3}
\]

Moreover the cokernel of \(\operatorname{Sym}^3\mathcal E_1\to\mathcal A_3\) has length \(3t\). These are the local algebra statements of [Thompson, Lemmas 4.1 and 4.3](https://arxiv.org/html/1101.4763#S4). They follow from the two fiber types and cohomology and base change; they do not assert that the absolute Cox ring is already a polynomial quotient.

Write \(c=\deg L\). Equation (3) yields

\[
\deg\mathcal E_3=10a+3t+c.
\]

On the other hand, threefold Riemann–Roch applied at \(3H\), followed by (2), gives

\[
\deg\mathcal E_3=11a+4t-2.
\]

Therefore

\[
c=a+t-2.
\tag{4}
\]

The local generator \(z\) defines a global section of \(\mathcal O_X(3H)\otimes f^*L^{-1}\). It is not identically zero on any fiber: in (H) and (U) the sextic relation is monic in \(z^2\), and in (U) its specified value at the weighted vertex is nonzero. Its zero divisor is precisely the fixed surface \(R\), with multiplicity one. Thus

\[
R\sim3H-(a+t-2)F.
\tag{5}
\]

Using \(F^2=0\), \(H^2F=2\), \(c_2F=24\), and (2), formula (5) gives the first two identities in (1). Adjunction gives \(K_R=R|_R\), while

\[
c_2(R)=c_2(X)\cdot R+R^3.
\]

Noether's formula now gives the third identity in (1). All the numerical identities here are derived directly from the relative algebra and Riemann–Roch.

The divisor \(\tau\) is reduced. At a unigonal weighted vertex, \(y,z\ne0\), so the ambient local chart is smooth. Solving the sextic relation leaves a local hypersurface of the form

\[
u^r=q_2(x_1,x_2,x_3;u).
\]

Every term on the right has degree at least two in the \(x_i\). If \(r>1\), all first derivatives vanish at the vertex, contradicting smoothness of \(X\). Hence \(r=1\). In particular \(t\) counts actual unigonal fibers in this smooth setting.

## Nonruled ramification

Suppose first that \(\kappa(R)=-\infty\). The surface is birationally ruled or rational, so \(\chi(\mathcal O_R)\leq1\). Formula (1) forces \(t\geq5\), and in fact \(\chi(\mathcal O_R)<0\), so the ruled base has positive genus. For an irrational ruled surface and its blowups,

\[
K_R^2\leq8\chi(\mathcal O_R).
\]

Substituting (1) gives

\[
27(4-t)\leq8(31-7t),
\qquad\text{hence}\qquad 29t\leq140.
\]

This contradicts \(t\geq5\). Therefore \(\kappa(R)\geq0\).

For a smooth projective nonruled surface, \(\chi(\mathcal O_R)\geq0\). Thus (1) now gives \(t\leq4\). The possibilities for the initial ramification surface are

| \(t\) | \(K_R^2\) | \(\chi(\mathcal O_R)\) |
|---:|---:|---:|
| 0 | 108 | 31 |
| 1 | 81 | 24 |
| 2 | 54 | 17 |
| 3 | 27 | 10 |
| 4 | 0 | 3 |

Kodaira dimension zero is excluded as well: a smooth minimal projective surface of Kodaira dimension zero has holomorphic Euler characteristic at most two, whereas all entries in the table are at least three. Consequently \(\kappa(R)\) is either one or two.

The surface facts used here are the classical projective surface classification and the elementary blowup formulas. In particular, the contradiction is not based on assuming the ramification divisor nef.

## Ramification-directed flop

If \(R\) is not nef, choose a negative extremal ray for the klt pair \((X,\epsilon R)\), with \(0<\epsilon\ll1\). A curve outside \(R\) has nonnegative intersection with the effective divisor \(R\), so every contracted curve lies in \(R\).

A fiber-type contraction is impossible because its curves would cover \(X\). A divisorial contraction would have exceptional divisor exactly \(R\); its restricted contraction would cover \(R\) by \(K_R\)-negative rational curves, making \(R\) ruled. This contradicts \(\kappa(R)\geq0\). Therefore the contraction is small.

Every \(K_R\)-negative curve on a smooth nonruled surface is a \((-1)\)-curve. The curves contracted on \(R\) are disjoint: their intersection matrix is negative definite, whereas the \(2\times2\) intersection matrix of two intersecting \((-1)\)-curves is not negative definite. For such a curve \(C\),

\[
0\longrightarrow N_{C/R}\cong\mathcal O_{\mathbb P^1}(-1)
\longrightarrow N_{C/X}
\longrightarrow N_{R/X}|_C\cong\mathcal O_{\mathbb P^1}(-1)
\longrightarrow0.
\]

The extension splits. Thus the extremal contraction consists of disjoint ordinary \((-1,-1)\)-curves, and its projective flop is smooth. The transform of \(R\) is its ordinary surface blowdown along these curves, hence remains smooth and irreducible with the same Kodaira dimension.

Repeating the procedure terminates: each flop decreases \(b_2(R)\) by the number of contracted curves. No uniform threefold termination assertion is needed. At the resulting smooth projective model \(X'\), the transform \(R'\) is nef. Its restriction to itself is \(K_{R'}\), so \(R'\) is the minimal surface model of \(R\).

The involution remains regular through the sequence. It acts trivially on the numerical divisor space and preserves every chosen extremal ray; the contraction and its flop are equivariant. Alternatively, the induced birational involution on the new smooth model again fixes every ample numerical class and hence is regular. Its divisorial fixed locus is exactly the strict transform \(R'\).

There is an optional uniform bound on this preliminary sequence. If \(n\) individual curves have been flopped, then

\[
K_{R'}^2=27(4-t)+n.
\]

The surface Miyaoka–Yau inequality gives \(K_{R'}^2\leq9\chi(\mathcal O_R)\); see, for example, [Zhang, Theorem 1.1](https://arxiv.org/html/2012.14096). Consequently

\[
n\leq171-36t\leq171.
\tag{6}
\]

This bounds only the ramification-directed reduction. It is not a claimed bound on every chamber in the eventual Mori dream fan.

## Big case

If \(\kappa(R)=2\), its smooth minimal model \(R'\) has \(K_{R'}^2>0\). Hence the nef divisor \(R'\subset X'\) is big.

Take the finite quotient

\[
\pi:X'\longrightarrow Y'=X'/\langle\iota\rangle.
\]

The quotient is projective and \(\mathbb Q\)-factorial. Its local singularities are smooth points along the branch surface and quotients of type \(\frac12(1,1,1)\) at isolated fixed points, so it is klt. Since the involution acts trivially on \(N^1(X')\), pullback identifies \(N^1(Y')\) with \(N^1(X')\): for a divisor \(D\), the identity \(\pi^*\pi_*D=D+\iota_*D\) proves surjectivity numerically. In particular \(\rho(Y')=2\).

The ramification formula gives

\[
-\pi^*K_{Y'}=R'.
\]

Therefore \(-K_{Y'}\) is nef and big. A klt weak Fano variety is of Fano type: write \(-K_{Y'}\sim_{\mathbb Q}A+E\) with \(A\) ample and \(E\geq0\), and take a sufficiently small positive multiple of \(E\) as boundary. The resulting negative log canonical divisor is ample.

It follows that \(Y'\) is a Mori dream space by [BCHM, Corollary 1.3.1 in the linked v2](https://arxiv.org/html/math/0610203v2#S1.SS3). The finite-cover criterion proved in [finite-cover.md](finite-cover.md#finite-cover-criterion) now applies to \(X'\to Y'\), since the Picard numbers agree. Thus \(X'\) is a Mori dream space.

Small modifications preserve the Picard group and all divisor section rings. Consequently \(X\) has the same Cox ring as \(X'\), and is a Mori dream space too. This controls the whole absolute birational fan, including chambers unrelated to the original fibration or to the chosen reduction.

## Non-big case

If \(\kappa(R)=1\), then the minimal surface has \(K_{R'}^2=0\). But the original value \(K_R^2=27(4-t)\) is nonnegative, and every surface blowdown increases it. It follows that

\[
t=4,\qquad n=0.
\]

Thus \(R\) was already nef on \(X\), and \(R^3=0\).

The original fiber \(F\) and \(R\) are distinct effective nef non-big classes. They are linearly independent because \(R^2F=18\). Both lie on the boundary of the pseudo-effective cone; its interior is the big cone. In rank two they therefore span that whole cone:

\[
\overline{\operatorname{Eff}}(X)
=\operatorname{Nef}(X)
=\overline{\operatorname{Mov}}(X)
=\langle F,R\rangle.
\]

The divisor \(F\) is semiample. So is \(R\): for small rational \(\epsilon>0\), the klt threefold pair \((X,\epsilon R)\) has nef \(K_X+\epsilon R=\epsilon R\), and threefold log abundance applies. Since \(R^2F>0\) and \(R^3=0\), its contraction has a surface base and is a genus-one fibration. Neither boundary is small.

The rational nef cone is generated by semiample divisors and already covers the movable cone. This is the Mori dream property, with one marked movable chamber. Flop connectivity then gives a unique smooth projective birational model.

## Bounded source and full closure

The hypotheses also give direct control of the source numerical lattice.

First, \(X\) is simply connected. Over the complement \(U\subset\mathbb P^1\) of the finitely many singular values, the smooth K3 fibration has simply connected fibers, so \(\pi_1(X_U)\cong\pi_1(U)\). Every integral reduced fiber has a smooth point, giving a local analytic section over a disk around its base point. These sections kill the meridians around the missing values in \(\pi_1(X)\). Since \(X_U\hookrightarrow X\) induces a surjection on fundamental groups, van Kampen gives \(\pi_1(X)=0\).

Second, \((F,H)\) is an integral basis of \(\operatorname{Pic}(X)\). To see this, write the class of any Cartier divisor \(D\) rationally as \(uF+vH\). On a smooth K3 fiber, its class is \(vH_F\). The degree-two class \(H_F\) is primitive, so \(v\) is integral. Equivalently, the even K3 intersection form and \(D_F^2=2v^2\) force a rational \(v\) to be an integer. After subtracting \(vH\), the line bundle is trivial on the generic fiber. A rational trivialization has vertical divisor; the integral reduced fibers show this divisor is an integral multiple of \(F\). The same argument excludes torsion.

Twisting \(H\) by \(bF\) changes \(a=\deg\mathcal E_1\) by \(3b\), and leaves \(t\) unchanged. Normalize \(a\) to \(0,1,\) or \(2\). The integral cubic and \(c_2\) forms are then

\[
(uF+vH)^3=6uv^2+(2a+t)v^3,
\qquad
c_2(uF+vH)=24u+(8a-2t+36)v.
\tag{7}
\]

There are at most fifteen listed pairs, from \(a\in\{0,1,2\}\), \(t\in\{0,\ldots,4\}\). This is an upper bound on the number of numerical pairs, not a claim that every pair occurs or that numerical pairs distinguish deformation classes.

[Wilson, Theorem 0.3](https://arxiv.org/abs/1706.01268) bounds simply connected rank-two Calabi–Yau threefolds with a fixed integral cubic and \(c_2\) pair. It therefore bounds the entire source class here, and in particular supplies finitely many source deformation classes. Choose actual representatives \(X_1,\ldots,X_s\) from this class.

Each \(X_i\) has a finite absolute birational orbit by the theorem. The commutation of deformation and birational saturation in [rank-two-closure.md](rank-two-closure.md) gives

\[
\mathcal C(\{X_1,\ldots,X_s\})
=\bigcup_{i=1}^s D(B(X_i)).
\]

The right side contains finitely many deformation classes. Every member remains simply connected and of Picard number two; the finite orbit list gives finitely many integral cubic/\(c_2\) pairs for this full closure. A second application of Wilson's theorem bounds the closure itself. There is no iteration of successively worsening degree estimates.

## Scope

Relative finite generation alone does not identify the Cox ring. The latter includes all base twists

\[
\bigoplus_{n\geq0,\ m\in\mathbb Z}
H^0(\mathbb P^1,\mathcal E_n(m)).
\]

Taking sections of a relative presentation can introduce cokernels from \(H^1\) on the base, particularly for negative twists. A local weighted \((2,6)\) presentation is therefore not, by itself, an absolute finite-generation proof.

The ramification argument avoids this step: it constructs a finite cover of a Mori dream quotient after controlled flops, or gives both rational fiber-type boundaries directly.

The theorem has verified geometric content for every rank-two degree-two K3 fibration with a global polarization and all fibers normal Du Val. It also applies to the explicitly stated integral fiber-ring class, which can include worse fibers. It does not prove that every degree-two K3 fibration satisfies that fiber-ring hypothesis, and it does not address higher-genus K3 polarizations without an analogous ramification construction. Those are the remaining inputs needed to cover all rank-two K3-fibered seeds.
