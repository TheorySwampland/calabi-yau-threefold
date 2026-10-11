# Projection along the null face

Date: 2026-10-12. Status: a derived cone criterion with complete proof; subject to independent review. This supplies a sufficient condition for the finite stabilizer mechanism in [quotient-cone-criterion.md](quotient-cone-criterion.md), without a semiampleness assumption on the null face.

## Result

Let \(\Lambda\) be a lattice, \(V=\Lambda_{\mathbb R}\), and \(C\subset V\) a full-dimensional pointed closed convex cone. Let \(0\ne c\in\Lambda^*\) be nonnegative on \(C\). Put
\[
K=C\cap\ker c,\qquad W=\operatorname{span}_{\mathbb R}K,\qquad
\pi:V\longrightarrow V/W.
\tag{1}
\]
Assume:

* \(K\) is rational polyhedral.
* The projected cone \(\pi(C)\) is closed.

**Theorem.** The integral stabilizer
\[
\Gamma(C,c)=
\{g\in\operatorname{GL}(\Lambda):g(C)=C,\ c\circ g=c\}
\tag{2}
\]
is finite.

In particular this applies to a rational null ray in any Picard rank, provided the projected cone is closed. The theorem does not require the whole cone \(C\) to be rational polyhedral, and does not require a cubic form.

For a simply connected smooth strict Calabi–Yau threefold deformation class, take \(C\) to be the full very-general nef cone and \(c=c_2\). Under the two hypotheses above, the subgroup \(\Gamma(C,F,c)\) preserving the cubic is finite. The existing theorem of [quotient-cone-criterion.md](quotient-cone-criterion.md) therefore makes every member of the covering deformation class and all its finite free strict Calabi–Yau quotients algebraically bounded. This conclusion uses the generic cone, so it does not require a null class to stay nef on a special fiber.

## Proof

Every \(g\in\Gamma(C,c)\) preserves \(K\) and \(W\). Rational polyhedrality makes \(W\) rational. Thus
\[
\Lambda_W=\Lambda\cap W,\qquad
\overline\Lambda=\Lambda/\Lambda_W
\tag{3}
\]
are lattices in \(W\) and \(V/W\), respectively; the quotient is torsion free because \(\Lambda_W\) is saturated.

The restriction to \(\Lambda_W\) has finite image. Indeed, \(g\) permutes the finitely many extremal rays of \(K\), and takes each primitive integral ray generator to the primitive generator of its image ray. These generators span \(W\), so their permutation determines \(g|_W\). This argument also covers \(K=\{0\}\), with a trivial restriction group.

The functional \(c\) descends to \(\bar c\) on \(V/W\), and
\[
\bar c(\bar v)>0
\quad\text{for every }0\ne\bar v\in\pi(C).
\tag{4}
\]
For if \(v\in C\) represents \(\bar v\) and \(c(v)=0\), then \(v\in K\subset W\), so \(\bar v=0\).

Closedness of \(\pi(C)\) and (4) imply that its slice \(\bar c=1\) is compact. Otherwise, normalizing an unbounded sequence in that slice would yield a nonzero point of the closed cone where \(\bar c=0\). Consequently the induced integral action on \(\overline\Lambda\) has finite image: choose an integral real basis inside the interior of \(\pi(C)\); each basis vector has only finitely many possible images of its fixed \(\bar c\)-degree.

It remains to show that the homomorphism from \(\Gamma(C,c)\) to these two finite images is injective. An element in its kernel has the form
\[
g=I+N,\qquad N(V)\subset W,\qquad N(W)=0,
\qquad N^2=0.
\tag{5}
\]
For every integer \(n\), \(g^n=I+nN\). Hence, for \(a\in C\), invariance of \(C\) under positive and negative powers and closedness give
\[
Na=\lim_{n\to+\infty}\frac{g^na}{n}\in C,
\qquad
-Na=\lim_{n\to+\infty}\frac{g^{-n}a}{n}\in C.
\tag{6}
\]
Pointedness implies \(Na=0\). Since \(C\) spans \(V\), \(N=0\). Thus the kernel is trivial, proving finiteness. \(\square\)

The same proof works if rational polyhedrality is replaced by the two assumptions that \(W\) is rational and the restriction of the group under consideration to \(\Lambda_W\) has finite image.

## A nonpolyhedral example

Let
\[
V=\mathbb R^k\oplus\mathbb R^{d+1},\qquad
C=\mathbb R_{\ge0}^k\times
\{(t,z)\in\mathbb R\oplus\mathbb R^d:t\ge\|z\|_2\},
\qquad c(x,t,z)=t,
\tag{7}
\]
with the standard lattice and \(d\ge2\).

The cone \(C\) is not polyhedral because the Lorentz factor has a curved boundary. Its null face is
\[
K=\mathbb R_{\ge0}^k\times\{0\},
\]
which is rational polyhedral. Projection along its span is the closed Lorentz cone. Thus the theorem applies even though the full cone is not rational polyhedral. This is a cone example, not a claim that it occurs as a Calabi–Yau nef cone.

More generally, a product of a pointed rational polyhedral cone and a pointed closed cone equipped with a strictly positive rational functional satisfies the criterion.

## Why closedness is needed

Consider the rational Lorentz cone
\[
C=\{(x,y,z)\in\mathbb R^3:x\ge0,\ z\ge0,\ 2xz\ge y^2\},
\qquad c(x,y,z)=z.
\tag{8}
\]
Its null face is the rational ray \(\mathbb R_{\ge0}(1,0,0)\). Projection along that ray's span gives
\[
\pi(C)=\{(y,z):z>0\}\cup\{(0,0)\},
\tag{9}
\]
which is not closed. The missing boundary points invalidate the compact-slice step.

In fact, for every integer \(n\),
\[
g_n(x,y,z)=(x+2ny+2n^2z,\ y+2nz,\ z)
\tag{10}
\]
preserves the lattice, \(C\), and \(c\), and \(g_ng_m=g_{n+m}\). These give an infinite subgroup of \(\Gamma(C,c)\). They also preserve the cubic
\[
F(x,y,z)=z(2xz-y^2),
\]
so imposing cubic preservation does not repair this example.

This example only shows that the finiteness conclusion needs the extra projection hypothesis; it does not claim an obstruction to finiteness of conjugacy classes of finite subgroups. The displayed subgroup is torsion free.

## Scope

The criterion controls the entire integral cone stabilizer, so it implies the stronger bounded-polarization conclusion already established for a finite \(\Gamma(C,F,c)\). It uses neither rationality nor semiampleness of individual nonbig null classes beyond the rational polyhedral structure of the face.

Closedness can equivalently be written as closedness of \(C+W=\pi^{-1}(\pi(C))\). It is a substantive additional geometric hypothesis, not a general property of a closed nef cone or of projection along an exposed face. If the projected cone is not closed, the argument identifies its precise failure: new null directions can appear in the closure of the projection even though the original null face was completely removed.
