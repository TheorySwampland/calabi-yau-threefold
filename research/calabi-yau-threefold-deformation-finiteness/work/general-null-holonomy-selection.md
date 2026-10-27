# Contraction rigidity and the lifted null face

Date: 2026-10-23. Status: derived restrictions on actual null curves and projective-bundle contractions; independent mathematical review remains pending. These results narrow the remaining geometry but do not construct a rational selector. Unrestricted deformation finiteness remains unresolved.

Continuation: [collapse-defect selection](general-collapse-defect-selection.md) gives a strictly positive quantized limit for the total second-fundamental-form energy of a fixed proper saturated tangent-tensor subsheaf, even as ambient curvature energy tends to zero. An exactly flat local model still develops determinant concentration, so curvature control alone does not provide the missing analytic implication or a rational selector.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(c_2(X)\ne0\), and let \(\alpha\) be nef of numerical dimension two with

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0.
\tag{1}
\]

Suppose every prime divisor has strictly positive Chern degree. Then:

* No elementary projective contraction is \(\alpha\)-trivial, including a small contraction.
* An \(\alpha\)-null irreducible curve belongs to no positive-dimensional algebraic family of curves on \(X\). This is rigidity in the Chow space, not a claim that its infinitesimal normal deformations vanish.

When also \(c_3(X)=0\), put \(P=\mathbb P(T_X)\), or \(P=\mathbb P(\Omega_X^1)\), and write

\[
\pi:P\to X,
\qquad \xi=c_1(\mathcal O_P(1)),
\qquad A_\lambda=\xi+\lambda\pi^*\alpha,
\qquad \lambda\ge0.
\tag{2}
\]

There is a supporting functional on \(\overline{\operatorname{Eff}}(P)\) strictly positive on every prime, whose zero face contains every pseudoeffective \(A_\lambda\). If \(A_\lambda\) is nef above the threshold \(\lambda_0=(6\kappa)^{-1/2}\), then

\[
\nu(A_\lambda)=4,
\qquad n(A_\lambda)=5,
\qquad A_\lambda^4E>0
\quad\text{for every prime }E\subset P.
\tag{3}
\]

At \(\lambda=\lambda_0\), nefness would instead give \(\nu(A_{\lambda_0})=3\). No nefness assertion at the threshold is made. Thus finite nef attainment on the projective bundle does not itself supply the missing covering null family.

## Rational selection is already excluded by prime-freeness

Under (1), the Chern functional is nonnegative on the entire pseudoeffective cone and its kernel contains no big class. If a nonzero rational nef Chern-zero class existed, accepted numerical semiampleness would produce a nonzero effective divisor in that class. Every prime component would then have Chern degree zero, contradicting the hypothesis.

Consequently the no-rational-endpoint hypothesis of [the uniform stability theorem](general-prime-free-null-selection.md) follows here from prime-freeness and the accepted semiampleness input. Its finite-cover holonomy and tensor-stability conclusions apply.

## No attained small null wall

Suppose an \(\alpha\)-trivial small projective contraction exists, and perform its smooth flop. Identify divisor spaces by strict transform and write \(\eta\) for the primitive class of its original extremal ray. The established flop formulas give

\[
(\alpha^+)^2=\alpha^2,
\qquad
c_2(X^+)=c_2(X)+a\eta,
\qquad a>0.
\tag{4}
\]

The first equality means equality as numerical functionals on the identified divisor spaces. It uses \(\alpha\eta=0\). The class \(\alpha^+\) remains nef, of numerical dimension two, and Chern-zero.

First suppose that \(X^+\) has no negative-Chern prime. Its Chern functional is nonzero: if it vanished, (4) would make \(c_2(X)=-a\eta\), impossible after intersecting with an ample class on \(X\). The [full-face product theorem](general-full-chern-face-selection.md#the-full-face-product-structure) therefore gives

\[
(\alpha^+)^2=\kappa_+c_2(X^+),
\qquad \kappa_+>0.
\]

Together with (1) and (4), this forces \(\eta\) to be proportional to \(c_2(X)\). The proportionality coefficient is positive, since both functionals have positive value on an original ample class. Hence \(c_2(X^+)\) is a positive multiple of \(\eta\). But a new ample class has negative intersection with the old flopped ray \(\eta\), contradicting Chern nonnegativity on the nef cone of \(X^+\).

Thus \(X^+\) has a negative-Chern prime \(E^+\). The [negative-prime nullity theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) gives \(\alpha^+|_{E^+}\equiv0\). Pulling back to a common resolution transfers this restriction nullity to the original strict transform \(E\). Equation (1) now yields

\[
c_2(X)E=\frac1\kappa\alpha^2E=0,
\]

again contradicting prime-freeness. This excludes the small contraction.

More generally, without the prime-free hypothesis, the same argument shows that any attained small \(\alpha\)-null wall in the proportional-square branch produces a Chern-zero prime on the original model. The [arbitrary-prime selector](general-singular-null-prime-selection.md) then applies there. This observation does not assert that an arbitrary isolated null curve spans an attained projective wall.

## The other contraction and curve family

An \(\alpha\)-trivial divisorial contraction is also impossible. By the accepted [canonical Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction), the descended nef class has zero degree on each singular curve created by the contraction. Its exceptional prime is therefore fully \(\alpha\)-null, hence Chern-zero by (1).

For a fiber-type contraction \(f:X\to Z\) with \(\alpha=f^*\beta\), numerical dimension forces \(\dim Z=2\). Pull back an ample rational divisor \(B\) on \(Z\). The effective nonzero class \(D=f^*B\) satisfies

\[
\alpha^2D=0,
\qquad c_2(X)D=0,
\]

which again produces a forbidden Chern-zero prime. This proves the first statement of the result.

Now let an algebraic family of \(\alpha\)-null irreducible curves have positive-dimensional image in the Chow space. If its union is a divisor \(E\), pull \(\alpha|_E\) back to a resolution \(T\) of the normalization. Its square is

\[
(\alpha|_T)^2=\alpha^2E=\kappa c_2(X)E>0.
\]

This is a big nef surface class. A Kodaira decomposition shows that every curve of degree zero lies among finitely many fixed prime components: write the class as an ample real divisor plus a finite effective real divisor. Its null curves therefore cannot cover \(T\). If instead the family covers \(X\), the [covering-null-curve selector](general-proportional-square-selection.md) produces a rational nef endpoint, already excluded above. Since a positive-dimensional family of distinct irreducible curves has union of dimension at least two, these cases prove Chow rigidity.

## A supporting functional on the projective bundle

Every numerical divisor class on \(P\) has a unique expression \(b\xi+\pi^*D\). Define

\[
\Lambda(b\xi+\pi^*D)=c_2(X)D.
\tag{5}
\]

This functional is strictly positive on every prime divisor of \(P\). For a vertical prime this is the hypothesis on its base prime. A horizontal prime has class \(b\xi+\pi^*D\) with an integer \(b>0\), and its equation supplies a nonzero section of

\[
\operatorname{Sym}^bE_0\otimes\mathcal O_X(D),
\qquad E_0=T_X\text{ or }\Omega_X^1.
\]

After saturation, this gives a rank-one subsheaf
\(\mathcal O_X(-D+B)\subset\operatorname{Sym}^bE_0\), with \(B\ge0\). The [uniform tangent-tensor stability gap](general-prime-free-null-selection.md#the-determinant-gap), evaluated at \(\alpha^2\), forces

\[
c_2(X)D>c_2(X)B\ge0.
\]

In particular \(\Lambda\ge0\) on the pseudoeffective cone. It is nonzero, and

\[
\Lambda(A_\lambda)=\lambda c_2(X)\alpha=0.
\tag{6}
\]

Every pseudoeffective \(A_\lambda\) is consequently nonbig. The exposed face \(\Lambda=0\) contains no nonzero actually effective divisor. These assertions follow from the supporting functional; a zero top self-intersection alone would not justify them for a merely pseudoeffective class.

## Nef attainment retains the nonabundance obstruction

Assume \(c_3(X)=0\). The projective-bundle pushforward identities used in [the preceding threshold calculation](general-prime-free-null-selection.md#a-necessary-tautological-threshold) give, for every divisor \(D\) on \(X\),

\[
A_\lambda^4\pi^*D=(6\kappa\lambda^2-1)c_2(X)D,
\qquad A_\lambda^4\xi=0.
\tag{7}
\]

The second equality uses \(c_3(X)=c_2(X)\alpha=\alpha^3=0\). Since \(\xi\) and the pullback classes span the divisor space,

\[
A_\lambda^4=(6\kappa\lambda^2-1)\Lambda
\tag{8}
\]

as numerical curve functionals. For an ample \(H\) on \(X\),

\[
A_\lambda^3\pi^*H^2=3\lambda\alpha H^2>0
\quad(\lambda>0).
\tag{9}
\]

If \(A_\lambda\) is nef, (7) forces \(\lambda\ge\lambda_0\). At equality, (8)–(9) give numerical dimension three. Above equality, nonbigness from (6) and positivity in (8) give numerical dimension four and strictly positive fourth intersection with every prime.

In the latter case its nef dimension cannot be four. A four-dimensional nef reduction would have one-dimensional null general fibers. Resolve that almost-holomorphic map and pull back a general ample divisor from its base. Each horizontal prime component maps onto a divisor in the base; the nef class restricted to it has nef dimension at most three, so its fourth power is zero. Pushing forward gives a prime \(E\subset P\) with \(A_\lambda^4E=0\), contradicting (8) and strict positivity of \(\Lambda\). Thus its nef dimension is five, proving (3).

## Ordinary Mori theory sees only the vertical ray

The following argument does not need Euler zero. Since \(\det E_0\) and \(K_X\) are trivial,

\[
K_P=-3\xi.
\tag{10}
\]

Suppose a \(K_P\)-negative extremal ray had a horizontal rational generator \(C\). Normalize it and write \(f:\mathbb P^1\to X\) for its projection. Put \(d=\xi C>0\), and split

\[
f^*E_0=\bigoplus_{i=1}^3\mathcal O_{\mathbb P^1}(a_i),
\qquad \sum_i a_i=0.
\]

The minimum quotient has degree \(a_{\min}\le0\). Its section produces an effective horizontal curve cycle \(Z\) with the same pushforward as \(C\). Since the relative numerical curve space is generated by a fiber line \(l\),

\[
[C]=[Z]+(d-a_{\min})[l].
\tag{11}
\]

The coefficient is positive, and the two summands cannot both lie in the ray of \(C\). This contradicts extremality. The cone theorem therefore has only the vertical fiber-line ray in its \(K_P\)-negative region.

For a nef \(A_\lambda\), a null curve satisfies

\[
K_PC=3\lambda\alpha\pi_*C\ge0.
\]

Also

\[
K_P+tA_\lambda\text{ is nef}
\Longleftrightarrow t\ge3,
\]

because for \(t\ge3\) it is
\((t-3)A_\lambda+3\lambda\pi^*\alpha\), while \(t<3\) gives negative fiber-line degree. At \(t=3\) the class is the pullback of \(3\lambda\alpha\). No semiampleness or new contraction of this irrational boundary class is implied.

## The square-zero comparison

If instead \(\alpha\ne0\) is nef with \(\alpha^2=c_2(X)\alpha=0\), the same fourfold restriction calculation gives

\[
\int_{\mathbb P(E_0|_S)}
\bigl(\xi+\lambda\pi^*(\alpha|_S)\bigr)^4
=-c_2(X)H<0
\]

for every finite \(\lambda\), provided \(c_2(X)\ne0\). Here \(c_2(X)H>0\) follows because the Chern functional is nonnegative on the nef cone and nonzero. Hence no finite tangent or cotangent twist by such a square-zero class is nef. This excludes finite nef twisting as a route from that branch to a nef projective-bundle reduction; it does not exclude pseudoeffective twisting.

The remaining construction problem is therefore unchanged in substance: the original prime-free threefold has no moving null curve and no attained null contraction, while nef twisting, when possible, retains a nonabundant class in higher dimension. A different source of effective geometry is still required. None of these conclusions assumes or constructs a regular foliation.

Continuation on 2026-10-27: [the null Mori-ray theorem](general-null-current-numerical-ray.md) combines the excluded elementary contractions here with the finite klt cone decomposition. The entire closed curve face annihilated by the prime-free proportional-square class is the c₂ ray. Every positive closed null (2,2)-current has that same numerical ray, including concentrated currents; no rational supporting nef divisor follows.
