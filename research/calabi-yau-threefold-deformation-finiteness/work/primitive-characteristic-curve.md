# A determinant bound for a characteristic curve

Date: 2026-10-14. Status: a proved structural extension of the finite characteristic norm estimate to a plane curve with arbitrary residual finite and embedded structure. In particular it treats one line, two lines, and a double line. This is separate from the direct common-factor argument using the actual annihilator spaces.

## Setting

Let \(X,H\) satisfy the hypotheses of [primitive-characteristic-norm.md](primitive-characteristic-norm.md): \(X\) is a smooth projective threefold, \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\), and every positive symmetric power of \(E=\Omega_X^1\) is slope-stable of slope zero. The symmetric powers of \(T_X=E^*\) are then stable too.

Write \(K=\mathbf C(X)\), \(S=\operatorname{Sym}E_K^*\), and use the convention that \(\mathbf P(E_K)\) parametrizes cotangent lines. Let \(I\subset S\) be a saturated homogeneous ideal defining a nonempty proper scheme with a one-dimensional component. Let \(f\) be the greatest common divisor of its homogeneous elements, of degree \(e\ge1\). There is a factorization

\[
I=fJ,
\tag{1}
\]

where \(J\) is saturated and has no common factor. Thus \(W=\operatorname{Proj}(S/J)\) is a finite scheme, possibly empty; write \(n=\operatorname{length}W\).

Indeed, saturation of \(J\) follows by cancelling \(f\) from the defining saturation condition. Absence of a common factor says that \(J\) has height at least two. If its projective scheme is empty, saturation gives \(J=S\). Points of \(W\) may lie on \(f=0\); the factorization therefore includes embedded points of \(\operatorname{Proj}(S/I)\), without any disjointness assumption.

Let \(G_j(I)\subset\operatorname{Sym}^jE\) be the saturated inverse-system sheaf with generic fiber \((S_j/I_j)^*\). Define \(G_k(J)\) similarly.

## The coefficient line

Saturate the rational line \(Kf\) inside \(\operatorname{Sym}^eT_X\), and call the resulting line bundle \(B\). A saturated rank-one subsheaf of a locally free sheaf on smooth \(X\) is reflexive, hence is a line bundle. Stability gives

\[
\boxed{c_1(B)\equiv-aH,\qquad a\in\mathbf Z_{\ge1}.}
\tag{2}
\]

There is no reducedness assumption on \(f\). For example, the same statement applies when \(f\) is the square of a linear form.

At each prime divisor of \(X\), a local generator of \(B\) gives a primitive polynomial \(f_R\) over the corresponding discrete valuation ring \(R\): at least one coefficient is a unit. The content valuation of a product over a discrete valuation ring is the sum of the content valuations. It follows that

\[
f_R h\in R[\xi_1,\xi_2,\xi_3],\quad
h\in K[\xi_1,\xi_2,\xi_3]
\quad\Longrightarrow\quad
h\in R[\xi_1,\xi_2,\xi_3].
\tag{3}
\]

Consequently the saturated degree-\(j\) ideal lattice of \(I\) is exactly \(B\) times the saturated degree-\((j-e)\) ideal lattice of \(J\), in codimension one. Multiplication by \(f\) introduces no additional divisorial correction.

## The exact determinant formula

First consider the pure curve ideal \((f)\). For \(j\ge e\), multiplication gives an injection

\[
B\otimes\operatorname{Sym}^{j-e}T_X
\longrightarrow\operatorname{Sym}^jT_X
\]

whose quotient is locally free in codimension one, by primitivity of \(f_R\). Dualizing and taking first Chern classes gives

\[
\boxed{
c_1(G_j((f)))
 =-a\binom{j-e+2}{2}H.
}
\tag{4}
\]

In the mixed case, quotienting first by \(fJ\) and then by \(f\) gives, in codimension one,

\[
0\longrightarrow
B\otimes(S/J)_{j-e}
\longrightarrow
(S/fJ)_j
\longrightarrow
(S/f)_j
\longrightarrow0,
\tag{5}
\]

where each generic quotient is extended by its saturated lattice. The content calculation (3) justifies this exact sequence over every height-one discrete valuation ring. Dualizing (5) gives

\[
0\longrightarrow
G_j((f))
\longrightarrow
G_j(I)
\longrightarrow
B^*\otimes G_{j-e}(J)
\longrightarrow0
\tag{6}
\]

in codimension one.

For \(n>0\), the finite norm lemma applies to \(W\). Its schematic closure is finite flat over a big open subset, and evaluation becomes surjective in degree \(k\ge n-1\). There are integers \(\beta\ge1\), \(\gamma\ge0\) with

\[
\operatorname{rank}G_k(J)=n,
\qquad
c_1(G_k(J))
\equiv-\bigl(\gamma+(k-n+1)\beta\bigr)H
\quad(k\ge n-1).
\tag{7}
\]

Combining (4), (6), and (7) proves the following formula for every \(j\ge e+n-1\):

\[
\boxed{
\begin{aligned}
\operatorname{rank}G_j(I)
  &=e j+\frac{e(3-e)}2+n,\\
c_1(G_j(I))
  &\equiv
  \left[
  -a\binom{j-e+2}{2}
  +a n-\gamma-\beta(j-e-n+1)
  \right]H.
\end{aligned}}
\tag{8}
\]

Thus the first Chern coefficient is exactly quadratic from a uniform starting degree, with second difference \(-a\le-1\). Its leading term is controlled by the stable symmetric power containing the gcd.

The coefficient line and finite flat model may be simultaneously used over a big open subset. Indeed, remove the codimension-at-least-two zero locus of the primitive \(B\)-valued polynomial and the codimension-at-least-two exceptional locus for the finite scheme \(W\). Formula (6) is then a sequence of vector bundles for every \(j\ge e+n-1\). This shows that the starting degree is unaffected by degeneration over divisors.

When \(n=0\), the ideal is simply \((f)\), and (4) holds from \(j=e\). For \(j<e\), one has \(G_j((f))=\operatorname{Sym}^jE\).

## A coefficient-independent upper bound

For \(n\ge1\) and \(j\ge e+n-1\), put \(k=j-e\). Then \(k\ge n-1\), so

\[
\binom{k+2}{2}\ge n.
\]

Both unknown positive parameters in (8) therefore have favorable signs. Using \(a,\beta\ge1\) and \(\gamma\ge0\) gives

\[
\boxed{
c_1(G_j(I))
\le
\left[
-\binom{j-e+2}{2}-(j-e)+2n-1
\right]H.
}
\tag{9}
\]

This is stronger than merely knowing that an arbitrary quadratic polynomial is nonpositive at every integer.

If a jet increment \(F_j\subset\operatorname{Sym}^jE\otimes H\) has the same generic fiber as \(G_j(I)\otimes H\), saturation and equality of rank give

\[
c_1(F_j)\le c_1(G_j(I))+\operatorname{rank}G_j(I)H.
\]

For \(k=j-e\ge n-1\), (8)–(9) imply

\[
\boxed{
c_1(F_j)\le
\left[
-\binom{k+2}{2}
+(e-1)k+\frac{e(e+3)}2+3n-1
\right]H.
}
\tag{10}
\]

In particular, for \(e=1\),

\[
c_1(F_j)\le
\left[-\binom{j+1}{2}+3n+1\right]H.
\tag{11}
\]

For \(e=2\),

\[
c_1(F_j)\le
\left[-\frac{j^2-3j-6n-4}{2}\right]H.
\tag{12}
\]

The equal-generic-fiber condition in this application is essential. A determinant estimate does not, by itself, control a subsheaf of smaller rank.

## A bound from the generator degree

Suppose an unsaturated homogeneous ideal \(I_0\) is generated in degrees at most \(D\), and its saturation is the ideal \(I=fJ\) above. Saturation preserves the gcd. Write

\[
I_0=fJ_0,\qquad J_0^{\mathrm{sat}}=J,\qquad M=D-e.
\]

If \(M=0\), then \(J_0=S\) and the ideal is already the pure curve ideal. Suppose \(M\ge1\). The residual ideal \(J_0\) is generated in degrees at most \(M\) and has gcd one. Its degree-\(M\) subspace also has gcd one: multiplying each generator by every monomial needed to reach degree \(M\) introduces no common factor.

Choose two coprime elements \(u,v\in(J_0)_M\). Such a choice exists over the infinite field \(K\): after choosing nonzero \(u\), choose \(v\) outside the finitely many proper linear subspaces defined by the irreducible factors of \(u\). Their complete intersection contains \(W\), so

\[
\boxed{n\le M^2=(D-e)^2.}
\tag{13}
\]

Thus the geometric determinant formula starts no later than degree \(e+(D-e)^2-1\) when \(n>0\).

There is also an explicit threshold for removing cone-vertex torsion in \(I_0\). The complete-intersection ring

\[
C=K[\xi_1,\xi_2,\xi_3]/(u,v)
\]

is free of rank \(M^2\) over \(K[\ell]\), where \(\ell\) avoids its finite projective scheme. A homogeneous basis has degrees at most \(2M-2\). The image of \(J_0\) in \(C\), as a \(K[\ell]\)-module, is generated by its original generators times this basis. The resulting relation matrix has polynomial entries of degrees at most \(3M-2\).

The Smith-normal-form argument from [primitive-characteristic-termination.md](primitive-characteristic-termination.md) now gives a bound \(M^2(3M-2)\) on the sum of torsion exponents. The graded cyclic generators of \(S/J_0\) have degrees at most \(2M-2\), since their images modulo \(\ell\) are a quotient of \(C/\ell C\). Hence the torsion vanishes in degrees at least

\[
R_{\mathrm{res}}=2M-2+M^2(3M-2).
\]

This number is at least \(n-1\), and the free graded summands have begun by then. Equality of Hilbert functions therefore gives

\[
\boxed{
(I_0)_j=I_j
\quad\text{for all}\quad
j\ge e+2M-2+M^2(3M-2).
}
\tag{14}
\]

This distinguishes the uniform geometric starting degree in (8) from the possibly later starting degree at which the selected differential symbols agree with their projective saturation.

## A quadratic block estimate

There is also a purely numerical answer to the question of arbitrary lower coefficients. Let \(p(j)\) be any real quadratic polynomial satisfying

\[
\Delta^2p=-a,\qquad a\ge1,\qquad p(j)\le0\quad(j\in\mathbf Z,\ j\ge J).
\]

For a block of \(L\) consecutive integers beginning at \(J\),

\[
\boxed{
\sum_{j=J}^{J+L-1}p(j)
\le
-\frac{aL}{24}
\left(L^2-1-3\,\mathbf1_{\{L\text{ even}\}}\right).
}
\tag{15}
\]

To prove it, let \(\mu=J+(L-1)/2\). The quadratic moment identity gives

\[
\sum_{j=J}^{J+L-1}p(j)
=Lp(\mu)-\frac{aL(L^2-1)}{24}.
\]

For odd \(L\), the midpoint is an integer and \(p(\mu)\le0\). For even \(L\), the two adjacent integer values are nonpositive, and their average equals \(p(\mu)-a/8\); hence \(p(\mu)\le a/8\). This proves (15). The estimate is sharp, using a negative quadratic with two central consecutive integer roots.

If jet ranks satisfy \(\operatorname{rank}F_j\le cj+c_0\), then their cumulative determinant over this block is strictly negative whenever

\[
a\left(L^2-1-3\,\mathbf1_{\{L\text{ even}\}}\right)
>
24(cJ+c_0)+12c(L-1),
\tag{16}
\]

provided their generic symbol spaces agree with the sheaves whose determinant coefficient is \(p(j)\). Thus arbitrary affine coefficients cannot indefinitely postpone a negative block sum. An earlier jet determinant contributes an additional fixed term; its bound must also be included when seeking a contradiction to global generation.

The block estimate also holds for any sequence satisfying \(\Delta^2p\le-a\), rather than equality: subtract a quadratic of second difference \(-a\) and apply discrete concavity at the central integer, or at the two central integers for an even block.

The formulas here concern the saturated inverse system of a fixed characteristic curve. The direct common-factor argument can instead use the actual degreewise annihilator spaces and may avoid the saturation threshold altogether.
