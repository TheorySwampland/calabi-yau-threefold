# Divisor budget for an arbitrary K3 link

Date: 2026-10-12. Status: a derived argument using the automatic multiplicative group action and Białynicki–Birula decomposition. The argument concerns smooth projective links with two disjoint K3 boundaries; it does not address arbitrary Calabi–Yau degenerations.

## Statement

Let \(V\) be a smooth projective complex threefold with disjoint smooth K3 divisors \(D_0,D_\infty\), with

\[
K_V+D_0+D_\infty\sim0,
\]

and suppose \(V\) is birational to a \(\mathbb P^1\)-bundle over a K3 surface. The [automatic action argument](link-localization.md) supplies a faithful \(\mathbb G_m\)-action with these two divisors as source and sink. Its orbit correspondence identifies both boundaries with the same K3 surface \(S\). Write

\[
N_0=N_{D_0/V},\qquad N_\infty=N_{D_\infty/V}.
\]

There is an effective integral divisor

\[
E=\sum_C m_CC\quad\text{on }S,
\qquad
N_0\otimes N_\infty\simeq\mathcal O_S(-E).
\]

Let \(c\) be the number of interior fixed curves, let \(G\) be the sum of their genera, and let \(2p\) be the number of isolated fixed points. Then

\[
\boxed{
c+p\le\sum_Cm_C,
\qquad
G\le\sum_Cm_C\,g(\widetilde C),
}
\]

where \(\widetilde C\) denotes the normalization of the irreducible curve \(C\).

Consequently, for any integral ample divisor \(H\) on \(S\), setting \(T=H\cdot E\) gives

\[
\boxed{
c+p\le T,
\qquad
G\le T+\frac{T^2}{2H^2}.
}
\]

Together with the exact fixed-locus formulas,

\[
b_2(V)=23+c+p,
\qquad
b_3(V)=2G,
\qquad
e(V)=48+2(c+p)-2G,
\]

this bounds the extra topology of the link by the ample degree of its normal defect. No factorization through projective flops or smooth boundary blowups is asserted or needed.

## Two open line bundles

The source and sink have normal weights \(+1,-1\). Their open Białynicki–Birula cells are therefore the full total spaces of the normal line bundles:

\[
U_0\simeq\operatorname{Tot}(N_0),
\qquad
U_\infty\simeq\operatorname{Tot}(N_\infty).
\]

The affine-line bundles have their boundary divisors as zero sections; an affine-line bundle with a chosen zero section is the corresponding line bundle. The underlying decomposition theorem and these extremal-cell properties are recalled in [Occhetta–Romano–Solá Conde–Wiśniewski, Theorem 2.4 and Remark 3.2](https://arxiv.org/pdf/1911.12129).

Let \(u\) and \(v\) denote the tautological fiber vectors on these two cells. They have weights \(+1\) and \(-1\). The invariant fields of the two presentations of \(\mathbb C(V)\) identify the function fields of the two K3s. A birational map of smooth K3 surfaces is an isomorphism, giving the asserted identification with \(S\).

On the generic orbit, the product of the two fiber vectors is invariant. Hence

\[
uv=f,
\]

where \(f\) is a nonzero rational section of \(N_0\otimes N_\infty\) on \(S\). The equation is intrinsic: after choosing local trivializations it is an equality of rational functions, with the expected changes under a change of frame.

Compactify each open line bundle by its infinity section:

\[
P_0=\mathbb P_S(\mathcal O_S\oplus N_0),
\qquad
P_\infty=\mathbb P_S(\mathcal O_S\oplus N_\infty),
\]

using the projective-bundle convention in which the stated total spaces are the affine charts. The resulting equivariant birational maps from \(V\) are isomorphisms on \(U_0\) and \(U_\infty\), respectively. The opposite boundary of \(V\) gives the infinity section valuation on each compactification.

Every prime divisor of \(P_0\) is consequently also a prime divisor of \(V\): all primes except its infinity section meet the common open \(U_0\), and its infinity section corresponds to \(D_\infty\). The same statement holds with the two ends exchanged. Extra prime divisors on \(V\) are the only divisorial difference between these models.

## Log discrepancy and invariant valuation

Let \(\Omega\) be the logarithmic volume form on \(V\). It is invariant under the action. On \(U_0\), it equals, up to a nonzero constant,

\[
\frac{du}{u}\wedge\omega_S,
\]

where \(\omega_S\) is the holomorphic symplectic form of the K3. Indeed the action and the dimension of the base force this expression, and the residue on the zero section fixes its constant coefficient. This is also the standard logarithmic volume form on \(P_0\), with poles on its zero and infinity sections. The birational identification therefore identifies the logarithmic canonical divisors. In particular, every extra prime divisor of \(V\) has ordinary discrepancy zero over this smooth log pair.

Such a prime cannot have center in \(U_0\), where the models agree. Its center cannot be a point of the infinity section: for a smooth threefold with one smooth coefficient-one boundary, every divisorial valuation centered at a boundary point has log discrepancy at least two, hence ordinary discrepancy at least one. Nor can an exceptional divisor dominate the infinity section. Thus its center is an irreducible curve \(C\) in that section.

Work over the generic point of \(C\). Let \(y\) be a local equation for \(C\) on \(S\), and let \(w=1/u\) be the normal coordinate at the infinity section. The zero-discrepancy valuations of this smooth surface germ with boundary \(w=0\) are precisely

\[
\nu(w)=a\in\mathbb Z_{>0},
\qquad
\nu(y)=1.
\]

Here is a direct surface proof of the classification and uniqueness. Resolve a divisorial valuation by successive point blowups. The first blowup of \(w=y=0\) creates a divisor of ordinary discrepancy zero. At later stages, all exceptional discrepancies are nonnegative. A further blowup can create discrepancy zero only at the intersection of the strict boundary with an existing discrepancy-zero exceptional curve. The boundary meets the exceptional locus at one such point at each stage, so this continuation is unique. Blowing up an interior point of an exceptional curve, or an intersection of exceptional curves away from the boundary, instead creates positive discrepancy. Thus the zero-discrepancy divisors form the unique chain of repeated blowups at the boundary intersection; their monomial weights are \((a,1)\), \(a=1,2,\ldots\).

Equivalently, a monomial valuation of primitive weights \((a,b)\) has ordinary discrepancy \(a+b-1\) over the smooth surface. Subtracting the order \(a\) of the coefficient-one boundary gives

\[
a(\nu;P_0,D_0+D_\infty)=b-1.
\]

Zero discrepancy forces \(b=1\). Extra divisors over a given curve \(C\) are therefore indexed by distinct positive integers \(a\), with

\[
\nu(w)=a,\qquad \nu(y)=1.
\]

These divisors are invariant under \(\mathbb G_m\): the equivariant birational map has finitely many exceptional prime divisors, so the connected group fixes each of them. Their residue fields, with the induced multiplicative action, are

\[
\kappa(\nu)=\mathbb C(C)\bigl(\overline{w/y^a}\bigr),
\qquad
\kappa(\nu)^{\mathbb G_m}=\mathbb C(C).
\]

## Pole order bounds the divisor count

Fix an irreducible curve \(C\subset S\), and trivialize both normal bundles at its generic point. Put \(\ell_C=\operatorname{ord}_C(f)\).

The vertical prime divisor of \(P_0\) above \(C\) persists on \(V\). Its valuation has \(\nu(y)=1\), \(\nu(u)=0\), so the identity \(v=f/u\) gives

\[
\nu(v)=\ell_C.
\]

If \(\ell_C>0\), its center on \(P_\infty\) would lie in the zero section of \(U_\infty\), along \(C\). This is impossible: that entire open set is shared with \(V\), and a divisorial valuation centered on the common open has the same center in both models. Its center on \(V\) is already the generic point of the vertical prime, rather than a boundary curve. Consequently \(\ell_C\le0\) for every \(C\).

It follows that

\[
E=-\operatorname{div}(f)=\sum_Cm_CC\ge0,
\qquad
m_C=-\ell_C,
\]

and \(N_0\otimes N_\infty\simeq\mathcal O_S(-E)\).

Now take an extra divisor over \(C\), with weight \((a,1)\). Since \(v=fw\),

\[
\nu(v)=a-m_C.
\]

The same common-open center argument excludes \(\nu(v)>0\). If \(\nu(v)=0\), the divisor is the vertical divisor of the sink compactification; if \(\nu(v)<0\), its center lies in that compactification's infinity section. In either case,

\[
1\le a\le m_C.
\]

Uniqueness of the invariant valuation for each integer \(a\) proves that there are at most \(m_C\) extra prime divisors above \(C\).

The Picard-rank difference between two smooth projective birational models is the number of prime divisors present only on the first minus the number present only on the second. This follows by taking a common smooth resolution and using independence of the exceptional divisor classes for each birational morphism. Here no divisor of \(P_0\) is lost. Hence

\[
\rho(V)-\rho(P_0)
=\#\{\text{extra prime divisors of }V\}
\le\sum_Cm_C.
\]

Since \(\rho(P_0)=\rho(S)+1\), the fixed-locus identity \(\rho(V)=\rho(S)+1+c+p\) proves the first asserted bound.

## Fixed curve and genus

Let \(F\) be an interior fixed curve. Its normal weights are \(+1,-1\), so its attracting cell for the orientation whose open cell is \(U_0\) is an affine-line bundle over \(F\). Its closure \(W_F\) is an invariant prime divisor.

This divisor is disjoint from \(U_0\). Otherwise the nonempty open subset \(W_F\cap U_0\) would meet the dense attracting cell of \(F\); a point there would have both its limit in \(F\) and its limit in \(D_0\), which is impossible. Also \(W_F\) is not the opposite boundary. It is therefore one of the extra divisors just counted.

Different fixed curves give different divisors: each attracting cell is open dense in its closure, so two such cells cannot be dense open subsets of the same irreducible divisor. If \(W_F\) lies above \(C\), its invariant function field can be computed in two ways:

\[
\mathbb C(W_F)^{\mathbb G_m}
=\mathbb C(F)
=\mathbb C(C).
\]

The first equality follows from its affine-line attracting cell, and the second from the residue-field calculation for \((a,1)\). Thus \(F\) is birational to the normalization of \(C\), and

\[
g(F)=g(\widetilde C).
\]

At most \(m_C\) fixed curves can occur above \(C\), which proves

\[
G\le\sum_Cm_C\,g(\widetilde C).
\]

For an integral ample \(H\), put \(d_C=H\cdot C\ge1\). On the K3,

\[
g(\widetilde C)\le p_a(C)
=1+\frac{C^2}{2}
\le1+\frac{d_C^2}{2H^2}.
\]

Since the \(m_C,d_C\) are nonnegative integers,

\[
\sum_Cm_C\le T,
\qquad
\sum_Cm_Cd_C^2\le
\left(\sum_Cm_Cd_C\right)^2=T^2.
\]

These inequalities give the stated genus and Betti-number bounds.

## Chain consequence

Consider the smooth-component semistable chains of [multicomponent-gluing.md](multicomponent-gluing.md), with a Bini–Favale left end, arbitrary smooth projective two-boundary K3 links, and an arbitrary smooth projective right cap. The smoothing may be proper analytic with smooth total space; the general fiber is assumed to be a strict projective Calabi–Yau threefold. Ordinary boundary curve blowups on the left end are also allowed.

Each internal link now has an effective normal defect \(E_i\). Normal matching makes these defects add, after transporting them through the K3 isomorphisms. The final cap normal is therefore

\[
M=A+E_{\mathrm{left}}+\sum_iE_i,
\qquad A=L_n.
\]

By [cap boundedness](cap-boundedness.md), choose an integral very ample cap divisor \(H_Z\) with

\[
H_Z\cdot(-K_Z)^2\le B
\]

uniformly, and put \(H=H_Z|_S\). Then the total defect degree is at most \(B\). In particular, the total quantity \(\sum_i(c_i+p_i)\), together with the number of left-end blowup centers, is bounded by \(B\); the combined fixed-curve and center genus is at most \(B+B^2/4\), since \(H^2\ge2\).

Restriction \(H^2(V_i)\to H^2(D_0)\) is surjective for each internal link. Indeed the source cell \(U_0\) is a line bundle over \(D_0\), so \(H^2(U_0)\) is pure of weight two. For a smooth projective compactification, the image of \(H^2(V_i)\to H^2(U_0)\) is precisely its weight-two part; see [Deligne, *Théorie de Hodge II*, Corollary 3.2.17](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf). It is therefore the whole group. Thus the restriction difference map for a chain with \(k\) links has rank \(22k+r\), with \(0\le r\le22\), by successive elimination at its leftmost edges.

For a proper analytic semistable smoothing, the same cohomology calculation applies: [Fujisawa, *Limits of Hodge structures in several variables*, Theorem 4.8](https://doi.org/10.1023/A:1000642525573) supplies the Steenbrink mixed Hodge construction when all central components are Kähler. Here they are projective. With no triple intersections and \(H^1\) of each double K3 equal to zero, the degree-two weight spectral sequence is the kernel of the restriction map modulo the image of the double-surface Gysin map. The latter has rank one less than the number of components, giving the formula used below. Thus projectivity of the total space is unnecessary.

Replacing the ordinary blowup count in [link-topology-budget.md](link-topology-budget.md) by

\[
N_{\mathrm{eff}}
=N_{\mathrm{left}}+\sum_i(c_i+p_i)
\]

and its genus sum by the corresponding combined sum gives exactly

\[
b_2(X_t)=b_2(Y_n)+b_2(Z)+N_{\mathrm{eff}}-r-1,
\]

\[
e(X_t)=e(Y_n)+e(Z)-48+2N_{\mathrm{eff}}-2G_{\mathrm{eff}}.
\]

The cap obstruction bounds \(n\le17\), and the initial construction families and final caps have bounded Betti numbers. Hence the smoothings in this entire smooth disjoint-K3 chain class have bounded Hodge pairs, even with arbitrary smooth internal links and arbitrarily many components.

This remains a theorem about a specific construction class. It does not cover triple intersections, other double surfaces, singular components, or a reduction of every strict projective Calabi–Yau threefold to such a chain.
