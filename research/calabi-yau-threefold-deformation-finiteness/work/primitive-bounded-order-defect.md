# A degree bound from any fixed-order jet defect

Date: 2026-10-14. Status: a derived extension of the quadratic argument to every fixed order. It uses the actual jet filtration, the codimension-one contraction construction in [primitive-characteristic-curve.md](primitive-characteristic-curve.md), and the established [finite-characteristic termination theorem](primitive-characteristic-termination.md). The result does not give an unconditional primitive-degree bound.

Two separate global restrictions are now available: [divisorial fixed loci are excluded](primitive-fixed-divisor-obstruction.md) on this very ample low-Chern ray, and [integral four-cycle periods exclude ALE bubbles](primitive-energy-escape.md) for every strict Picard-one CY threefold. Neither currently supplies a uniform first defective order or an unconditional degree bound.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12.
\tag{1}
\]

Put \(V=H^0(X,H)\), \(d=H^3\), and use the complete linear system. For each integer \(k\ge2\), there is an explicit constant \(B_k\), independent of \(X,H,d\), such that

\[
\boxed{
\operatorname{rank}_{\mathrm{gen}}
\bigl[V\otimes\mathcal O_X\longrightarrow J^k(H)\bigr]
<\binom{k+3}{3}
\quad\Longrightarrow\quad d\le B_k.
}
\tag{2}
\]

One possible bound is given by

\[
\begin{gathered}
m=5k-2,\qquad n=km,\qquad b=k+m-2,\\
D_0=m,\qquad
D_{i+1}=nD_i+b(n+1)+2n\quad(0\le i<n),\\
\boxed{B_k=6nD_n-6.}
\end{gathered}
\tag{3}
\]

For \(k=2\), this recovers the universal bound \(34001038676661445537530\) for generic second-jet rank at most nine. The quadratic analysis gives smaller bounds for several subcases. For \(k=3\), (3) gives

\[
B_3=
784871142656134580249467041151811718599703325455329657835056693844.
\tag{4}
\]

The size of this number is incidental; the uniform dependence on the order is the conclusion. In particular, if a sequence satisfying (1) has \(H^3\to\infty\), then, for every fixed \(k\), its \(k\)-jet evaluations are generically surjective for all sufficiently late members. There is no uniform order in this statement at which an arbitrary member must have a defect.

The geometric hypotheses used in the proof are the primitive divisor lattice, global generation of the actual jet images, and stability of all positive symmetric powers of the cotangent and tangent bundles with first Chern class zero. The strict low-Chern setting (1) has these stability properties by its restricted \(SU(3)\) holonomy, as established in the preceding primitive notes. The value \(c_2H=12\) is used at the last step to convert a section bound into \(d=6\dim V-6\).

## Symbol and inverse system

Write \(K=\mathbf C(X)\), and choose a rational trivialization of \(H\). Let \(I\) be the left ideal of differential operators over \(K\) annihilating the resulting functions representing \(V\). Set

\[
S=K[\xi_1,\xi_2,\xi_3],\qquad
s_j=\begin{cases}\binom{j+2}{2},&j\ge0,\\0,&j<0.\end{cases}
\]

A defect in (2) supplies a nonzero annihilator of order at most \(k\). There is none of order at most one because \(H\) is very ample. Multiplying on the left by an operator of appropriate order gives an annihilator \(P\) of order exactly \(k\), with nonzero principal symbol \(q\in S_k\).

The associated graded ideal \(\operatorname{gr}I\) contains \((q)\). Thus its degree-\(j\) quotient has dimension at most

\[
h_k(j)=s_j-s_{j-k}.
\tag{5}
\]

Let \(W_j\subset\operatorname{Sym}^j\Omega_X^1\) be the saturated sheaf whose generic fiber is the annihilator of \((\operatorname{gr}I)_j\). If

\[
E_j=\operatorname{im}\bigl(V\otimes\mathcal O_X\to J^j(H)\bigr),
\qquad E_{-1}=0,
\qquad F_j=\ker(E_j\to E_{j-1}),
\]

then the generic fiber of \(F_j\) equals that of \(W_j\otimes H\). Saturation gives a sheaf inclusion

\[
F_j\subset W_j\otimes H,
\qquad \operatorname{rank}F_j=\operatorname{rank}W_j\le h_k(j).
\tag{6}
\]

This concerns the actual full annihilator ideal and actual jet images. It is not the inverse system of a chosen incomplete list of equations.

## Cutting one irreducible characteristic factor

Choose any irreducible factor \(p\) of \(q\) in \(S\), of degree \(e\le k\). Let \(L_p\subset\operatorname{Sym}^eT_X\) be its saturated coefficient line, with reflexive extension across codimension two. Stability and primitivity give

\[
c_1(L_p)=-aH,\qquad a\in\mathbf Z_{\ge1}.
\tag{7}
\]

No algebraic closure of \(K\) is taken: factors irreducible over the function field are the ones relevant to coprimality in \(S\).

At every codimension-one point, the coefficient polynomial of \(p\) is primitive over the local discrete valuation ring. Multiplication by it has torsion-free cokernel: reducing modulo the uniformizer leaves multiplication by a nonzero polynomial in an integral domain. Dualizing gives a surjective contraction there,

\[
\operatorname{Sym}^j\Omega_X^1
\longrightarrow L_p^*\otimes\operatorname{Sym}^{j-e}\Omega_X^1.
\tag{8}
\]

For \(j<e\), the target is zero. Denote the kernel, extended as a saturated sheaf, by \(A_j\). Its rank and first Chern class are

\[
\operatorname{rank}A_j=s_j-s_{j-e},\qquad
c_1(A_j)=-a s_{j-e}H.
\tag{9}
\]

Suppose that every annihilator of order at most \(M\) has principal symbol divisible by \(p\). For every \(j\le M\), this implies

\[
A_j\subset W_j.
\]

The quotient \(Q_j=W_j/A_j\), taken off codimension two, embeds into the target of (8). Write \(r_j=\operatorname{rank}Q_j\). Equation (5) gives

\[
r_j\le h_k(j)-(s_j-s_{j-e})
=s_{j-e}-s_{j-k}.
\tag{10}
\]

After tensoring \(Q_j\) by \(L_p\), it is a subsheaf of \(\operatorname{Sym}^{j-e}\Omega_X^1\). Semistability with first Chern class zero therefore gives

\[
c_1(Q_j)\le a r_jH.
\tag{11}
\]

This inequality includes an equal-rank subsheaf and the exponent-zero case; neither requires a strict stability inequality. Combining (7)–(11),

\[
\begin{aligned}
c_1(W_j)
&\le-a(s_{j-e}-r_j)H\\
&\le-a s_{j-k}H
\le-s_{j-k}H.
\end{aligned}
\tag{12}
\]

Finally, (6) yields the order-by-order estimate

\[
\boxed{c_1(F_j)\le\bigl(s_j-2s_{j-k}\bigr)H
\qquad(0\le j\le M).}
\tag{13}
\]

The degree \(e\) of the chosen factor has disappeared. Residual characteristic components and nonreduced structure only lower the rank in (10); no saturation bound for a residual projective point scheme is needed at this stage.

## A uniform order for coprimality

Add (13). The globally generated sheaf \(E_M\) has nonnegative determinant, whereas persistence of the factor would give

\[
c_1(E_M)
\le\left[\binom{M+3}{3}-2\binom{M-k+3}{3}\right]H.
\tag{14}
\]

At \(M=5k-2\), the bracket is exactly

\[
\binom{5k+1}{3}-2\binom{4k+1}{3}
=-\frac{k^3-k}{2}<0
\qquad(k\ge2).
\tag{15}
\]

This is impossible. Therefore, for every irreducible factor \(p\mid q\), there is an annihilator of order at most \(m=5k-2\) whose symbol is not divisible by \(p\).

Choose a linear form \(\ell\) not dividing \(q\). Multiply each of these finitely many operators on the left by an operator with symbol the necessary power of \(\ell\), so that their orders all become \(m\). A general \(K\)-linear combination has principal symbol \(r\) avoiding every irreducible factor of \(q\): the bad choices for each factor form a proper linear subspace, and \(K\) is infinite. Consequently,

\[
\boxed{I\text{ contains operators with coprime symbols of degrees }(k,5k-2).}
\tag{16}
\]

Their projective characteristic intersection is a zero-dimensional complete intersection of length \(n=k(5k-2)\). The finite-characteristic termination theorem already gives a computable section bound from (16).

## The explicit recurrence

For completeness, the smaller complete-intersection recurrence used in (3) follows by the same retained-ring argument as in [the quadratic case](primitive-characteristic-termination.md#an-explicit-complete-intersection-recurrence), with its socle degree replaced by \(b=k+m-2\).

Choose a linear form avoiding the initial characteristic intersection. Then

\[
C=S/(q,r)
\]

is a free graded module of rank \(n=km\) over \(K[\ell]\), with a homogeneous basis in degrees at most \(b\). If a subsequent selected symbol ideal is generated in degrees at most \(D\) and contains \((q,r)\), its image in \(C\) is generated over \(K[\ell]\) by products with that basis. The matrix entries have degrees at most \(D+b\). Its nonconstant Smith factors therefore have total exponent at most \(n(D+b)\). All quotient generators start in degrees at most \(b\), so its vertex torsion vanishes from degree

\[
R=b+n(D+b)
\tag{17}
\]

onward. At those degrees the quotient agrees with the saturated projective scheme, whose current length is at most \(n\).

The characteristic norm lemma and global generation then force a further symbol cutting the current scheme by order \(R+2n\), exactly as in the cited proof. Its early-jet estimate only uses that the complete-intersection Hilbert function never exceeds \(n\), and its final strict inequality uses \(R\ge2n\), which holds here. Thus one may replace \(D\) by

\[
D'=nD+b(n+1)+2n.
\]

At most \(n\) such cuts remove the projective characteristic scheme. A general degree-\(D_n\) element of the resulting symbol ideal avoids all associated primes of \(C\); adjoining it to \((q,r)\) gives an Artinian complete intersection of length \(nD_n\). The resulting finite-rank differential module has at most that many independent local solutions. Hence

\[
\dim_{\mathbf C}V\le nD_n.
\tag{18}
\]

Riemann–Roch and Kodaira vanishing under (1) give \(d=6\dim V-6\), proving (3). The new cubic-order number (4) was evaluated from this integer recurrence with Python through `uv run`; its proof is the displayed recurrence, not a numerical search.

## Remaining issue

Every finite-dimensional complete linear system eventually has a jet defect, since the rank of the jet bundle grows while \(\dim V\) is fixed. Its first defective order can itself increase with \(\dim V\), however. Substituting an order of size \(\dim(V)^{1/3}\) into (3) gives no contradiction and no uniform bound.

Thus (2) replaces the residual generic-full-second-jet branch by a precise stronger condition for any unbounded-degree sequence: it must become generically jet-spanning at every fixed order. To deduce primitive-degree finiteness from this route, one still needs an order bound independent of \(H^3\), or another global obstruction to such an asymptotically jet-spanning sequence. Neither is supplied here.

## Seshadri reformulation

The [local Chern-threshold formulation](primitive-seshadri-mobility.md) identifies the missing uniform first-defect bound with a uniform Seshadri upper bound, up to an additive constant. A fixed covering integral multiple of \(c_2\) would suffice; ordinary pseudoeffectivity does not provide one.
