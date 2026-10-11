# Numerical route to deformation finiteness

Date: 2026-10-12. Scope: smooth connected complex projective threefolds with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\), with exactly the smooth projective family relation in the input problem. Simple connectedness is not assumed.

## Result

The unrestricted problem is equivalent to bounding the smallest ample cubic attained **somewhere in each smooth deformation class**. In Picard rank one, this becomes the particularly concrete assertion that the cube of the primitive ample generator is uniformly bounded. No independent bound on \(c_2\) is needed for either reduction.

These are deductions, not a proof of the required bound. They identify an obstruction that remains even if the Hodge numbers are bounded: ranks of cohomology do not control the integral cubic form.

## Bounded-volume lemma

For an integer \(D>0\), consider pairs \((X,A)\) in the specified class with \(A\) an ample line bundle and \(A^3\leq D\). Their underlying threefolds lie in finitely many deformation classes for the exact relation of the input problem.

Write

\[
d=A^3,\qquad c=c_2(X)\cdot A.
\]

Riemann–Roch and Kodaira vanishing give, for every integer \(n>0\),

\[
h^0(X,nA)=\chi(X,nA)=\frac{d}{6}n^3+\frac{c}{12}n.
\]

In particular \(c\geq-2d\). This elementary lower bound is sufficient; the stronger known nonnegativity of \(c_2\cdot A\) is not needed here.

Use the uniform effective very-ampleness theorem that \(10A\) is very ample on every smooth Calabi–Yau threefold. This is Oguiso–Peternell, *On polarized canonical Calabi–Yau threefolds*, Theorem I(3), also recovered in the appendix, Corollary A.1, of the published Gallego–Purnaprajna paper. The published theorem covers the present cohomological definition and does not require simple connectedness. See the [Oguiso–Peternell publication](https://doi.org/10.1007/BF01446628) and the [Gallego–Purnaprajna published scan](https://scispace.com/pdf/very-ampleness-and-higher-syzygies-for-calabi-yau-threefolds-4fj7cj0o0l.pdf).

The embedding by the complete linear system \(|10A|\) has degree \(1000d\) and is nondegenerate in \(\mathbf P^N\), where \(N=h^0(X,10A)-1\). The elementary degree–codimension inequality gives

\[
1000d\geq N-2=h^0(X,10A)-3.
\]

Substitution in Riemann–Roch gives

\[
-2d\leq c\leq1000d+\frac{18}{5},
\qquad N\leq1000d+2.
\]

Thus \(1\leq d\leq D\) permits only finitely many integer pairs \((d,c)\), and hence finitely many embedding dimensions and Hilbert polynomials

\[
P_{10A}(t)=\frac{1000d}{6}t^3+\frac{10c}{12}t.
\]

The associated finite union of Hilbert schemes has finite type. Work in the reduced smooth connected-fiber locus and impose \(h^1(\mathcal O)=h^2(\mathcal O)=0\). The desired smooth Calabi–Yau locus is open there: since \(\chi(\mathcal O)=P(0)=0\), each such fiber has \(h^3(\mathcal O)=h^0(\omega)=1\). Cohomology and base change make \(f_*\omega\) a line bundle. The evaluation \(f^*f_*\omega\to\omega\) is nowhere zero on a fiber exactly when that fiber has trivial canonical bundle. Its zero locus is closed, and its image under the proper universal family is closed. Removing that image yields precisely the required locus. A finite stratification into smooth connected quasi-projective locally closed strata supplies finitely many of the allowed smooth projective families. This proves the lemma for the specified deformation relation, rather than merely for an informal notion of a moduli component.

The constant 10 is deliberately sufficient rather than optimal. The published Gallego–Purnaprajna Corollary 1.10, p. 142, also permits the exact multiple \(8A\) for every positive degree. That would improve the numerical upper bound to \(c\leq640d+9/2\), with no change in the reduction.

## Exact global reduction

For an individual threefold and for a deformation class, respectively, define

\[
\delta(X)=\min\{A^3:A\text{ ample on }X\},
\]

\[
\nu([X])=\min\{\delta(Y):Y\sim_{\mathrm{def}}X\}.
\]

Both minima exist because they are minima of nonempty sets of positive integers.

**Proposition.** The input proposition is equivalent to the existence of an integer \(D\) such that \(\nu([X])\leq D\) for every deformation class.

**Proof.** If there are finitely many classes, choose one ample line bundle on one representative of each and take the maximum of their cubes. Conversely, a bound on \(\nu\) supplies in every class a representative carrying an ample line bundle of cube at most \(D\). By the bounded-volume lemma these representatives occupy only finitely many deformation classes. Every original threefold is equivalent to one of them. ∎

This elementary proof uses only one representative per class. The later [generic-cone argument](quotient-cone-action.md) proves that each entire strict CY deformation class is algebraically bounded. Thus the input proposition is also equivalent to a uniform bound on \(\delta(X)\) for every member, although the elementary argument alone did not establish that equivalence. Neither proof supplies the required universal bound on \(\nu\) or \(\delta\).

## Rank-one reduction

The exponential sequence and the two cohomology vanishings give

\[
\operatorname{Pic}(X)\simeq H^2(X,\mathbf Z),
\qquad \rho(X)=b_2(X).
\]

This statement includes torsion. Assume \(b_2(X)=1\), and choose the primitive generator \(h\) of \(H^2(X,\mathbf Z)/\mathrm{torsion}\) with positive cube. Any lift of \(h\) to a line bundle is ample: an existing ample line bundle has free class \(kh\) for an integer \(k>0\), so a lift of \(h\) is numerically a positive rational multiple of an ample class. Ampleness depends only on numerical equivalence. Define

\[
d(X)=\langle h^3,[X]\rangle\in\mathbf Z_{>0}.
\]

Every ample line bundle has cube \(k^3d(X)\) for some positive integer \(k\); hence \(\delta(X)=d(X)\).

In each allowed smooth family, parallel transport preserves the integral cohomology lattice, torsion, cup product and complex orientation. Since \(b_2=\rho\), a chain starting at a rank-one member stays rank one, even though the definition of the chain does not separately impose that rank. The primitive generator is determined by its positive cube, so parallel transport preserves \(d(X)\). Consequently \(\nu([X])=\delta(X)=d(X)\) in rank one.

**Corollary.** Finiteness of smooth deformation classes in the rank-one subclass is equivalent to a uniform upper bound on the primitive ample cube \(d(X)\).

An actual sequence of strict projective Calabi–Yau threefolds of rank one with unbounded \(d(X)\) would therefore refute the unrestricted proposition. Conversely, proving a uniform rank-one degree bound would settle that entire subclass without requiring a separate \(c_2\) or Hodge-number bound.

For comparison, [Wilson, *Boundedness questions for Calabi–Yau threefolds*](https://arxiv.org/abs/1706.01268), introduction and Theorem 0.3, explicitly obtains boundedness from a fixed cubic and \(c_2\) form in rank two, and explains the simpler fixed-data argument in rank one. Wilson assumes simple connectedness. The bounded-volume argument above is separate and avoids silently imposing that restriction on this problem.

## Arithmetic obstruction

Even in rank one, Hodge dimensions, Riemann–Roch integrality and positivity leave an unbounded numerical direction. Fix any nonnegative integer \(q\), set formal Hodge dimensions \(h^{1,1}=1\), \(h^{2,1}=q\), and, for each \(k\geq1\), set

\[
d_k=6k,\qquad c_k=12.
\]

Then

\[
\frac{d_k}{6}n^3+\frac{c_k}{12}n=kn^3+n
\]

is a positive integer for every positive integer \(n\). The congruence \(2d_k+c_k\equiv0\pmod{12}\), positivity of \(d_k\) and \(c_k\), and the upper and lower bounds used above all hold, while \(d_k\to\infty\). The corresponding formal middle Betti number \(b_3=2q+2\) and Euler number \(2-2q\) remain fixed.

These are formal numerical data, **not constructed projective Calabi–Yau threefolds**. They do not refute the conjecture or the possibility of a deeper implication from Hodge bounds. What they prove is narrower and useful: the displayed rank, positivity and index constraints alone cannot produce the required primitive-volume bound. Any successful passage from uniform Hodge bounds to rank-one deformation finiteness must use additional geometric restrictions on which integral cubics occur.

## Next question

The sharpest remaining test of this route is whether a geometric inequality can bound \(d(X)\) from \(h^{2,1}(X)\), or can bound \(d(X)\) absolutely, in rank one. The present calculations give inequalities in the opposite useful direction—bounded degree controls embedding and deformation type—but no inequality controlling degree from the dimensions of cohomology. Higher rank additionally requires finding an integral ample class or deforming to a representative with bounded ample cube; a bound on the rank of the divisor lattice alone does not supply such a class.
