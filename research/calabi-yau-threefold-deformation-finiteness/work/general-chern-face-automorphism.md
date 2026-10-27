# Automorphism finiteness for a Chern face with one irrational direction

Date: 2026-10-27. Status: a new finiteness restriction on the actual automorphism group in the smooth prime-free proportional-square residual. It applies in arbitrary Picard number when the Chern face has one direction modulo its rational part, and hence to both previously classified transverse-rank-two and transverse-rank-three norm branches. The deduction awaits independent mathematical review. It does not prove rational selection or unrestricted deformation finiteness.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold in the residual of the [smooth Euler-zero selection theorem](general-smooth-euler-zero-selector.md). In particular, assume that there is a nef real class \(\alpha\) such that

\[
\nu(\alpha)=2,
\qquad
\alpha^2=\kappa c_2(X),\quad \kappa>0,
\qquad
c_2(X)E>0\quad\text{for every prime divisor }E.
\tag{CA1}
\]

Write

\[
V=N^1(X)_{\mathbb R},\qquad
F=\operatorname{Nef}(X)\cap c_2(X)^\perp,\qquad
U=\operatorname{span}_{\mathbb R}F,
\tag{CA2}
\]

\[
L_{\mathbb Q}=U\cap N^1(X)_{\mathbb Q},\qquad
L=\operatorname{span}_{\mathbb R}L_{\mathbb Q},\qquad
m=\dim U-\dim L.
\tag{CA3}
\]

Assume that \(F\) contains no nonzero rational class. This is the no-selector branch; it also follows from (CA1) and the accepted numerical-semiampleness input, as explained in [prime-free holonomy selection](general-null-holonomy-selection.md).

**Theorem.** If \(m=1\), then

\[
\operatorname{Aut}(X)\text{ is finite}.
\tag{CA4}
\]

Equivalently, an infinite automorphism group in this residual requires at least two directions of \(U\) modulo its rational part. Consequently, if

\[
r=\dim V-1-\dim U
\tag{CA5}
\]

is the transverse Hessian rank, the [conjugate-component bound](general-square-fiber-rationality.md#a-codimension-obstruction-from-complex-conjugation) first gives \(r\ge2\). The [rank-two theorem](general-square-fiber-rationality.md#the-smallest-remaining-codimension) and the [rank-three theorem](general-rank-three-chern-face.md#result) then give

\[
r\in\{2,3\}\Longrightarrow\operatorname{Aut}(X)\text{ is finite},
\qquad
\operatorname{Aut}(X)\text{ infinite}\Longrightarrow r\ge4.
\tag{CA6}
\]

The finiteness in (CA4) is a conclusion, not a premise about a separate birational branch. The group \(\operatorname{Bir}(X)\) is not covered by the argument.

## The intrinsic form on the face

The [full square-fiber theorem](general-square-fiber-rationality.md#result) gives \(u^2\in\mathbb R c_2(X)\) for every \(u\in U\). Polarization therefore defines a real symmetric bilinear form \(B\) by

\[
uv=B(u,v)c_2(X)\quad\text{in }N_1(X)_{\mathbb R}.
\tag{CA7}
\]

It is independent of a polarization. For any ample integral class \(H\),

\[
B(u,v)=\frac{Huv}{Hc_2(X)}.
\tag{CA8}
\]

The denominator is positive by (CA1). The ample Hodge form \(q_H(u,v)=Huv\) has signature \((1,\dim V-1)\), and \(B(\alpha,\alpha)=\kappa>0\). Hence \(B|_U\) is nondegenerate of signature

\[
(1,\dim U-1).
\tag{CA9}
\]

The rational-selector criterion in the [number-field theorem](general-chern-face-number-field.md#rational-selection-by-a-quadratic-form) says that \(B|_L\) is negative definite in the no-selector branch. This also follows directly from the exact Lorentz-cone description of \(F\): a positive or null rational direction in \(L\), after changing sign, would belong to \(F\).

Every actual automorphism \(g\) preserves the nef cone, the rational numerical lattice, and the tangent Chern class. It therefore preserves \(F,U,L\) and the form \(B\). This last assertion uses the actual equality \(g^*c_2(X)=c_2(X)\), together with (CA7).

Put

\[
M=L^{\perp_B}\cap U.
\tag{CA10}
\]

Then \(U=L\oplus M\), and \(B|_M\) has signature \((1,m-1)\). Both summands are invariant under every automorphism.

## One irrational direction excludes expansion

Suppose \(m=1\). The form on \(M\) is positive definite, as is \(-B\) on \(L\). Thus every automorphism acts on \(U=L\oplus M\) with all eigenvalues of absolute value one. In fact, it fixes the positive half-line in \(M\) pointwise, since that half-line belongs to \(F\). In particular,

\[
\rho(g^*|_U)=1
\quad\text{for every }g\in\operatorname{Aut}(X).
\tag{CA11}
\]

If some \(g^*|_V\) had spectral radius \(\lambda>1\), the Perron theorem for the closed salient nef cone would give a nonzero nef class \(\beta\) with

\[
g^*\beta=\lambda\beta.
\tag{CA12}
\]

The same nef-eigenclass input is used in [dynamical tensor reduction](general-dynamical-tensor-reduction.md#two-nef-eigenclasses-produce-a-big-class). Naturality of the tangent Chern class yields

\[
c_2(X)\beta=c_2(X)g^*\beta
=\lambda c_2(X)\beta,
\tag{CA13}
\]

so \(c_2(X)\beta=0\). Thus \(\beta\in F\subset U\), contradicting (CA11). Since \(g^*\) is an integral lattice automorphism, its spectral radius cannot be smaller than one. We have proved

\[
\rho(g^*|_V)=1
\quad\text{for every }g\in\operatorname{Aut}(X).
\tag{CA14}
\]

## Unipotent selection makes the group finite

The established [unipotent selector](general-real-null-selection.md#unipotent-selection) now applies. Its exact implication needed here is that an infinite subgroup of the numerical automorphism group in which every element has spectral radius one supplies a nonzero rational point of \(F\).

For clarity, the implication uses no finite-generation hypothesis. Intersect the numerical group with the principal congruence subgroup of level three. This subgroup is torsion-free and has finite index. If the numerical group were infinite, the intersection would contain a nonidentity element \(a\) of infinite order. All eigenvalues of \(a\) have modulus one: their product has modulus one, while (CA14) bounds each modulus above by one. Every Galois conjugate is another root of the integral characteristic polynomial. Kronecker's theorem therefore makes every eigenvalue a root of unity, and some positive power is a nonidentity unipotent matrix \(I+N\).

Choose the largest \(k\ge1\) with \(N^k\ne0\), and an ample integral \(H\) outside \(\ker N^k\). Then

\[
\frac{k!}{n^k}(I+N)^nH\longrightarrow N^kH\ne0.
\tag{CA15}
\]

The classes on the left are ample. Their Chern degrees tend to zero because the unscaled orbit has constant Chern degree. Hence \(N^kH\) is a nonzero integral nef Chern-zero class, contradicting the no-selector assumption. The numerical image of \(\operatorname{Aut}(X)\) is therefore finite.

Finally, the numerical kernel is finite on a strict Calabi–Yau threefold. It preserves an ample line bundle up to finitely many torsion twists, and the subgroup fixing that line bundle is a polarized automorphism group with zero-dimensional Lie algebra

\[
H^0(X,T_X)\simeq H^0(X,\Omega_X^2)=0.
\tag{CA16}
\]

A polarized automorphism group is of finite type, so this kernel is finite. This completes the proof of (CA4).

## Scope for geometric selection

The hypothesis \(m=1\) concerns the full face and its rational part, not a chosen one-dimensional subcone. It holds for both norm branches already proved in transverse rank two and three, including a nonzero rational negative part. The argument is not limited to those ranks: any residual with \(m=1\) has finite automorphism group.

This removes infinite regular automorphism dynamics as a selection mechanism on those branches. It also means that any infinite collection of contraction walls on such an \(X\) has infinitely many \(\operatorname{Aut}(X)\)-orbits. Finiteness of \(\operatorname{Aut}(X)\) alone gives neither local rational polyhedrality nor a rational nef class. No cone-conjecture input is assumed here, and no effectivity of the exposed \(c_2(X)\) curve ray has been established.
