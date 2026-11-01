# The root-collapse sign cannot survive an integral smoothing

Date: 2026-11-01. Eighth-batch deduction from `32a76b3`. The explicit root-collapse family preserves the source Hilbert polynomial, but its special-fibre sign involution cannot extend as a fibrewise polarized involution in any flat deformation with integral generic fibre. The obstruction is the degree of the anti-invariant Hilbert polynomial. This excludes a specific route to the ambient involution required for the CY quotient construction; it does not exclude unrelated involutions or degenerations. New deductions await separate mathematical review.

## The actual collapse algebra

Use the single partial-normalization step in [ambient-source-descent.md](ambient-source-descent.md). Write $B$ for the complete even source ring and $A\subset B$ for the partial normalization omitting one primitive root. Then

$$
Q=B/A\simeq\mathbf C[\ell](-2)
$$

is a nonzero graded module supported on an actual projective conductor line. The flat root-collapse algebra is

$$
\mathscr B=A[t]+tB[t]\subset B[t],
$$

whose nonzero fibres are $B$ and whose special fibre is the square-zero idealization

$$
D_0=A\ltimes Q.
\tag{1}
$$

The special fibre has the actual polarized involution

$$
\sigma_0(a,q)=(a,-q).
\tag{2}
$$

Its invariant part is the whole three-dimensional reduced partial-normalization scheme. Its anti-invariant part is the one-dimensional conductor module. The distinction in dimension is the obstruction below.

## An equivariant Hilbert-polynomial obstruction

**Theorem.** There is no projective flat family over an integral pointed complex base, with a relatively ample linearized line bundle and a fibrewise involution, satisfying all of the following:

* its special polarized fibre and involution are $\operatorname{Proj}(D_0)$ and (2);
* the generic fibre is integral;
* the involution acts trivially on the base.

In particular, (2) cannot be extended by this method to a polarized involution on a smooth CY generic fibre.

**Proof.** Shrink the base around the distinguished point. For all sufficiently large integers $m$, relative Serre vanishing makes the direct image of the $m$-th polarization power a vector bundle and gives fibrewise section base change. The order-two action splits it into invariant and anti-invariant direct summands by the idempotents $(1\pm\sigma)/2$. Their ranks are locally constant. Therefore the two eigenspace Hilbert polynomials agree on the special and generic fibres.

It suffices to use sufficiently large even powers $m=2n$, eliminating any overall sign ambiguity of the line-bundle linearization. On the special fibre, the anti-invariant polynomial is precisely that of $Q_{2n}$, and hence has degree one with positive leading coefficient. In the present line-module case its eventual dimension is $2n-1$.

Suppose the involution on the integral generic fibre $X_\eta$ is nontrivial. Let

$$
q:X_\eta\longrightarrow Z_\eta=X_\eta/\langle\sigma\rangle
$$

be its finite quotient. This is generically of degree two. The square of the linearized polarization has trivial stabilizer character and descends to an ample line bundle $M$ on $Z_\eta$. The eigenspace decomposition has the form

$$
q_*\mathcal O_{X_\eta}=\mathcal O_{Z_\eta}\oplus\mathcal F,
$$

where $\mathcal F$ is a rank-one coherent anti-invariant sheaf on the integral quotient. Consequently

$$
H^0(X_\eta,L_\eta^{2n})^-
=H^0(Z_\eta,\mathcal F\otimes M^n).
$$

Its Hilbert polynomial has degree three and the same positive leading coefficient as that of $M^n$ itself. Equivalently, it has half the leading coefficient of the total generic-fibre section polynomial. This contradicts the degree-one special anti-invariant polynomial.

If the generic involution is the identity on the integral variety, its action on the polarization is a constant character. Every even power then has trivial action, and the anti-invariant section space is zero. This also contradicts the nonzero special anti-invariant polynomial. These two cases exhaust the generic action and prove the theorem. $\square$

The proof only needs the odd summand to have nonzero Hilbert polynomial of degree strictly below the dimension of the generic fibre. Thus the same obstruction applies to a square-zero module supported on any proper lower-dimensional closed subset of an integral projective reduction. It does not apply when the odd summand has full-dimensional support, as in an ordinary flat double-cover degeneration.

## What happens in the known root-collapse family

The actual family $A[t]+tB[t]$ does carry an involution covering $t\mapsto-t$, obtained by that substitution in the ambient ring $B[t]$. On the special idealization its action is exactly (2): the class of a first-order term $tb$ modulo $t\mathscr B$ changes sign.

This is not a fibrewise involution over the identity of the base. It sends the fibre at $t$ to the fibre at $-t$. On the punctured base the family is the original constant source after its natural identification with $B[t,t^{-1}]$; the substitution acts identically on $B$. Thus the known family does not supply the missing nontrivial ambient involution of the original source.

The theorem shows that this distinction cannot be repaired by merely choosing another equivariant smoothing of the same polarized special sign algebra. A different central action, an altered eigenspace Hilbert polynomial, or a different degeneration would be required.

## Relation to the reflected union

The reflected two-copy union from [ambient-source-descent.md](ambient-source-descent.md) has a different involution: it exchanges two full-dimensional source components. Its anti-invariant Hilbert polynomial has degree three, so the present dimension obstruction does not apply. But that exact union and its $S_2$-repair have negative structure-sheaf Euler characteristic, excluding a proper flat smoothing to a strict CY threefold.

Thus the two actual boundary constructions fail for different proved reasons. The root collapse has the correct total Hilbert polynomial but the wrong equivariant Hilbert polynomial for a fibrewise integral smoothing. The reflected union has the appropriate full-dimensional exchange action but the wrong Euler characteristic for a CY smoothing. Neither currently produces the ambient polarized involution used in [primitive-trace-geometry.md](primitive-trace-geometry.md).

The CY quotient construction remains valid whenever its actual involution is supplied. This note narrows a proposed existence mechanism; it does not turn an intrinsic ruled-surface symmetry into an ambient one, and it does not prove or disprove the unrestricted Hodge bound.
