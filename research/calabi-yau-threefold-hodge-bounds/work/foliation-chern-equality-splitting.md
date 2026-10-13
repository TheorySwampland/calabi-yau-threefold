# Foliation Chern equality and a surface nef trigger

## Result

Let \(X\) be a smooth simply connected projective complex threefold with \(K_X\simeq\mathcal O_X\). Let \(\mathcal F\) be a saturated codimension-one foliation with normal line bundle \(N\), and assume

\[
N\text{ is nef},\qquad
\nu(N)=1,\qquad
\kappa(N)=-\infty,\qquad
c_2(X)N=0.
\tag{1}
\]

Write \(E=T_{\mathcal F}\), initially only reflexive. Let \(M\) be the primitive positive Picard generator of the rational ray spanned by \(N\), so that

\[
N\simeq M^k,\qquad k>0.
\tag{2}
\]

The following conditions are equivalent.

* For some ample divisor \(H\), \(c_2(E)H=0\).
* There are positive integers \(a,b\) with \(a+b=k\) such that

\[
\boxed{E\simeq M^{-a}\oplus M^{-b}.}
\tag{3}
\]

* The reflexive sheaf \(E^*\) is nef, in the convention that its tautological line bundle on \(\mathbf P_X(E^*)\) is nef.
* For some smooth ample divisor \(S\subset X\) avoiding the finite nonfree locus of \(E\), the vector bundle \(E^*|_S\) is nef.

Whenever these conditions hold,

\[
\boxed{
\dim_{\mathbf C}\bigoplus_{j>0}H^0(X,\Omega_X^2\otimes M^j)=2,
\qquad e(X)\ge2.
}
\tag{4}
\]

Thus even nefness on one ample surface removes the reflexive point singularities and produces the two differential sections needed for the previously completed strict Euler-sign theorem. This is a new geometric trigger, rather than an assumption that two sections already exist.

Equivalently, if \(C\) denotes the full pure singular curve, then the curve-degree saturation

\[
H[C]=c_2(X)H
\tag{5}
\]

for one ample divisor forces (3) and (4). In particular, any residual with \(e(X)\le0\) satisfies

\[
\boxed{c_2(E)H\ge1,\qquad H[C]\le c_2(X)H-1}
\tag{6}
\]

for every integral ample divisor \(H\), and its foliation cotangent bundle is nonnef on every smooth ample surface avoiding its nonfree locus.

The proof below is complete under (1), pending independent review. The earlier Chern-equality result gave local freeness; the new step is global splitting, using the equality filtration together with vanishing of line-bundle extension groups. The primitive grading in (4) is necessary: a coarser grading by \(L=M^r\) need not contain both degrees \(a,b\).

## Primitive line and vanishing

Simple connectedness gives \(H^1(X,\mathcal O_X)=0\). By Serre duality and \(K_X\simeq\mathcal O_X\), it also gives \(H^2(X,\mathcal O_X)=0\). The exponential sequence identifies \(\operatorname{Pic}(X)\) with \(H^2(X,\mathbf Z)\), and the latter has no torsion by the universal coefficient theorem and \(H_1(X,\mathbf Z)=0\). Numerical equivalence and linear equivalence therefore agree for line bundles up to the unique integral lattice identification needed here: a numerically trivial line bundle is trivial. In particular, the intersection of \(\operatorname{Pic}(X)\) with \(\mathbf Q\,c_1(N)\) is a rank-one lattice. This defines \(M\) in (2).

Since \(M^k=N\), the line bundle \(M\) is nef, has numerical dimension one, has \(c_2(X)M=0\), and has no effective positive power. An effective power of \(M\) would give an effective positive power of \(N\).

The established [Negative twist and Bott obstruction](nef-extension-bott.md) gives

\[
H^q(X,M^r)=0\qquad(r\ne0,\ 0\le q\le3).
\tag{7}
\]

For the extension argument, the relevant consequence, including the untwisted case, is

\[
\boxed{H^1(X,M^r)=0\quad\text{for every }r\in\mathbf Z.}
\tag{8}
\]

These vanishings use the global simply connected nonabundant setting. They are not local statements at a singular point.

## Equality filtration

Put \(V=E^*\), so \(\det V=N\). The dual anchor

\[
\Omega_X^1\longrightarrow V
\]

is surjective off a subset of codimension at least two. On general complete-intersection curves it is a quotient of the generically nef cotangent bundle. Consequently \(V\) is generically nef for every ample multipolarization. These facts, as well as

\[
c_2(V)=c_2(E),\qquad
c_2(X)=c_2(E)+[C]\quad\text{in }N_1(X),
\tag{9}
\]

are established in [Foliation Chern defect](foliation-chern-defect.md).

Suppose \(c_2(E)H=0\) for some ample \(H\). Apply [Iwai–Matsumura–Müller, Theorem 3.7, pp. 18–20](https://arxiv.org/pdf/2404.07568v4#page=18) to \(V\), taking its auxiliary ample divisors to be \(H\). It applies because \(V\) is reflexive and generically nef, while \(\det V=N\) is nef with numerical dimension one. Its equality conclusion gives the Harder–Narasimhan filtration for

\[
\alpha_\varepsilon=(c_1(N)+\varepsilon H)H,
\qquad 0<\varepsilon\ll1,
\]

with the following properties: every graded piece is reflexive and numerically projectively flat; its first Chern class is a rational multiple of \(c_1(N)\); and the filtration is locally analytically split. On the smooth base the graded pieces are locally free, by the local quasi-étale freeness statement of their Lemma 2.12 and purity. Thus \(V\), and hence \(E\), is locally free. This last implication is the previously established local-freeness input; the global consequences follow next.

There are only two possible rank patterns for this rank-two filtration.

## One graded piece

If the filtration has one graded piece, \(V\) is numerically projectively flat. The equality criterion makes it projectively flat on the smooth simply connected base. The associated projective monodromy is trivial, so

\[
V\simeq A\oplus A
\tag{10}
\]

for a line bundle \(A\). This is the global simply connected case of [Greb–Kebekus–Peternell, Proposition 3.11, p. 7](https://arxiv.org/pdf/2006.08769v2#page=7); the projective-flatness criterion is Proposition 1.6 of the same paper, or the equality argument used in the Iwai–Matsumura–Müller input.

The determinant gives \(A^2=N\). Since the Picard group is torsion-free, \(A=M^{k/2}\), and \(k\) is even. Hence (3) holds with \(a=b=k/2>0\).

## Two graded pieces

Otherwise the filtration has the form

\[
0\longrightarrow A\longrightarrow V\longrightarrow B\longrightarrow0,
\tag{11}
\]

with line bundles \(A,B\) and numerically

\[
c_1(A)=u\,c_1(N),\qquad
c_1(B)=(1-u)c_1(N),\qquad u\in\mathbf Q.
\]

Since \(B\) is a quotient of a generically nef sheaf, it has nonnegative degree on every general ample complete-intersection curve. Thus \(1-u\ge0\). The strict ordering of the two \(\alpha_\varepsilon\)-slopes gives \(u>1/2\). Using the primitive Picard generator, write

\[
A=M^a,\qquad B=M^b,
\qquad a+b=k,\qquad a>b\ge0.
\tag{12}
\]

The extension class in (11) belongs to

\[
\operatorname{Ext}^1(B,A)
=H^1(X,A\otimes B^{-1})
=H^1(X,M^{a-b})=0
\]

by (8). Thus (11) splits globally.

The possibility \(b=0\) is excluded. It would make \(\mathcal O_X\) a direct summand of \(E=V^*\), and its composite with \(E\hookrightarrow T_X\) would be a nonzero holomorphic vector field. But contraction with a nowhere-zero three-form identifies \(H^0(X,T_X)\) with \(H^0(X,\Omega_X^2)=0\). Therefore \(b>0\), and (3) follows in the two-piece case as well.

This proves that Chern equality manufactures a split tangent sheaf with both weights positive. Conversely, (3) gives

\[
c_2(E)=ab\,c_1(M)^2\equiv0,
\]

so it implies Chern equality for every ample divisor.

## Surface positivity

Assume that a smooth ample divisor \(S\) avoids the finite nonfree locus of \(E\), and that the rank-two bundle \(V|_S\) is nef. On

\[
q:\mathbf P_S(V|_S)\longrightarrow S
\]

with the quotient convention, its tautological class \(\zeta\) is nef. This projective bundle has dimension three, so \(\zeta^3\ge0\). The rank-two projective-bundle formula gives

\[
\int_{\mathbf P_S(V|_S)}\zeta^3
=\int_S\left(c_1(V|_S)^2-c_2(V|_S)\right)
=-c_2(V)S,
\tag{13}
\]

because \(c_1(V)^2=c_1(N)^2\equiv0\). Thus \(c_2(V)S\le0\). Generic nefness and the same Iwai–Matsumura–Müller theorem give \(c_2(V)S\ge0\). Equality follows, and the previous argument proves (3).

The Chern calculation uses [Stacks Project, Section 42.36](https://stacks.math.columbia.edu/tag/02TV) and [Section 42.37](https://stacks.math.columbia.edu/tag/02TZ). It is performed on an ordinary projective bundle on the smooth surface, not on the singular projectivization of a reflexive sheaf on \(X\).

Conversely, (3) makes \(V=M^a\oplus M^b\) nef on all of \(X\), hence on every such surface. If the reflexive sheaf \(V\) is initially assumed nef on \(X\), restriction to any smooth ample surface avoiding its nonfree locus is nef; such surfaces exist by Bertini after replacing an ample divisor by a sufficiently large multiple. This proves all four equivalences in the result.

## Differential and Euler consequence

Dualizing (3) and composing each summand with the anchor gives independent sections

\[
v\in H^0(X,T_X\otimes M^a),
\qquad
w\in H^0(X,T_X\otimes M^b).
\]

Contraction with the Calabi–Yau volume form produces two positive twisted two-forms. The accepted entire graded dimension bound in [Graded two-form splitting](graded-two-form-splitting.md) then gives equality in (4). Their wedge recovers the defining one-form of \(\mathcal F\), with normal bundle \(M^{a+b}=N\).

The foliation is canonical in the nonabundant residual, by [Differential tensor section trigger](tensor-section-trigger.md). The completed [Split foliation Euler sign](split-foliation-euler-sign.md) therefore gives \(e(X)\ge2\) under (1). Its incidence proof is not repeated here. Equation (9) identifies the Chern-equality condition with (5).

Finally, if \(e(X)\le0\), equality is impossible for every ample \(H\). The already established inequality \(c_2(E)H\ge0\) is therefore strict. For integral \(H\) it is a positive integer, giving (6). The surface-nef equivalence also shows that every smooth ample surface disjoint from the finite nonfree locus contains a curve on which the restricted foliation cotangent bundle has a negative quotient after pullback to a smooth curve.

The statement produces no such curve canonically, and no claim that it is an invariant or \(N\)-trivial curve is made. It does not bound the positive integer \(c_2(E)H\), the punctual defect, or the general reflexive Euler correction. Its contribution is the exact passage from Chern saturation or one surface-nef restriction to global splitting and the strict Euler sign.
