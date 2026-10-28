# Primitive cone singularity and its link

Date: 2026-10-28. Status: a conditional primitive-volume bound, an exact singularity-class obstruction, and a correction to automatic link connectivity. The deductions below await independent review. No unbounded family of actual Calabi–Yau threefolds is constructed.

## Result

Let \(X\) be a simply connected smooth strict projective Calabi–Yau threefold with

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad H\text{ ample},
\qquad d=H^3,\qquad c=c_2(X)H.
\]

Retain the primitive section ring and its vertex

\[
R=\bigoplus_{m\ge0}H^0(X,mH),\qquad
C=\operatorname{Spec}R,\qquad o\in C,
\]

and let \(L\) be the analytic link of \(o\).

**Theorem.**

1. If \(C\) is a local complete intersection at \(o\), then
    \[
    \operatorname{embdim}_o C\le8,\qquad
    2d+c\le96,\qquad d\le47.
    \tag{1}
    \]
2. For these cones, Mather–Jacobian log canonicity at \(o\) is equivalent to being a local complete intersection there. In the non-complete-intersection case, the zero-section valuation already has negative Mather–Jacobian log discrepancy.
3. The link satisfies
    \[
    \pi_1(L)=0,\qquad
    \pi_2(L)\simeq\operatorname{Tor}H_2(X,\mathbf Z)
    \simeq\operatorname{Hom}(\operatorname{Br}(X),\mathbf Q/\mathbf Z).
    \tag{2}
    \]
    In particular, it is 2-connected exactly when the Brauer group vanishes.

There are actual simply connected strict CY3s with Picard group \(\mathbf Z\) and Brauer group \(\mathbf Z/2\). Their primitive cones satisfy the original geometric hypotheses but are not local complete intersections. Thus neither the additional condition in (1) nor 2-connectivity can be inferred from simple connectivity and primitive Picard rank one.

The bound (1) is not asserted to be optimal. It uses no classification of weighted equation formats and no rescaling of \(H\).

## The cone extraction

The [frozen primitive ring packet](primitive-ring-realization.md#primitive-finite-presentation) gives that \(R\) is normal, Cohen–Macaulay and Gorenstein of dimension four, with \(a(R)=0\). Its punctured spectrum is the multiplicative torsor of \(H^{-1}\), and is smooth. The [section-ring class-group formula](primitive-ring-realization.md#primitive-information-in-a-veronese-ring) gives

\[
\operatorname{Cl}R=\operatorname{Pic}(X)/\mathbf Z[H]=0.
\tag{3}
\]

Thus the algebraic ring is factorial. This is independent of whether the vertex is a complete intersection.

The contraction

\[
q:\operatorname{Tot}(H^{-1})\longrightarrow C
\]

has smooth zero section \(E\simeq X\), with

\[
K_{\operatorname{Tot}(H^{-1})}
=q^*K_C-E.
\tag{4}
\]

Indeed, the canonical bundle of the total space is the pullback of \(K_X+H=H\), while \(\mathcal O(E)\) is the pullback of \(H^{-1}\). Since the pair consisting of the smooth total space and its smooth zero section is log canonical, (4) shows that \(C\) is log canonical. The ordinary log discrepancy of \(E\) is zero. In particular the cone is not canonical or klt.

## The complete-intersection bound

[de Fernex–Ein–Mustaţă, *Shokurov's ACC conjecture for log canonical thresholds on smooth varieties*, arXiv:0905.3775v3, Proposition 6.3, printed p. 18](https://arxiv.org/pdf/0905.3775v3#page=18), proves that a log-canonical local complete intersection of dimension \(n\) has embedding dimension at most \(2n\).

The short argument explains the role of the hypothesis. In a minimal smooth ambient germ of dimension \(N\), the four-dimensional cone has codimension \(k=N-4\) and defining ideal \(I\subset\mathfrak m^2\). Inversion of adjunction makes the ambient pair with ideal exponent \(I^k\) log canonical. The exceptional divisor of the ordinary blowup at the origin then gives

\[
N\ge k\,\operatorname{ord}_o(I)\ge2k=2(N-4),
\]

so \(N\le8\). Local complete intersection is invariant under completion, so the statement also applies when imposed on the analytic vertex germ.

Let \(\mathfrak m=R_+\). Every degree-one section survives in \(\mathfrak m/\mathfrak m^2\), because a product of two positive-degree elements has degree at least two. Hence

\[
h^0(X,H)\le\dim_{\mathbf C}\mathfrak m/\mathfrak m^2
=N\le8.
\]

Kodaira vanishing and Riemann–Roch give

\[
h^0(X,H)=\frac{2d+c}{12},
\tag{5}
\]

which proves \(2d+c\le96\).

Here \(c>0\). For the Ricci-flat metric in the class \(c_1(H)\), the Chern–Weil expression for \(c_2(X)H\) is a positive constant times the squared curvature norm. Equality would make \(X\) flat; a compact flat manifold of positive dimension cannot be simply connected. Finally, (5) makes \(c\) even, so \(c\ge2\) and \(d\le47\).

The condition concerns the section cone. Smoothness of the projective threefold, Cohen–Macaulayness of its full ring, and Gorensteinness do not imply it. No multiplicity conjecture for arbitrary log-canonical complete intersections is used.

## Why the Jacobian condition does not enlarge the class

Let \(\mathfrak d_{1,C}\) be the level-one lci-defect ideal. [de Fernex–Docampo, *Jacobian discrepancies and rational singularities*, JEMS 16 (2014), Definition 2.8 and Proposition 3.4](https://ems.press/content/serial-article-files/31941), gives two exact facts: this ideal vanishes precisely on the non-lci locus, and for a Gorenstein variety

\[
A^{\mathrm{MJ}}_F(C)
=A_F(C)-\operatorname{ord}_F(\mathfrak d_{1,C})
\tag{6}
\]

for every divisorial valuation \(F\).

If the vertex is not a local complete intersection, \(\mathfrak d_{1,C}\) is a proper ideal there. All nonunits have positive order along the zero section, because its valuation is the positive section-ring grading. Combining (4) and (6) gives

\[
A^{\mathrm{MJ}}_E(C)
=-\operatorname{ord}_E(\mathfrak d_{1,C})<0.
\tag{7}
\]

Thus \(C\) fails Mather–Jacobian log canonicity. Conversely, in the lci case Jacobian and ordinary discrepancies agree, and ordinary log canonicity was established above.

Consequently, an approach that replaces the lci assumption by Mather–Jacobian log canonicity controls exactly the same primitive cones. The remaining non-lci case already fails that stronger singularity condition at its natural Calabi–Yau extraction.

## The actual link obstruction

The punctured cone retracts onto the unit circle bundle of \(H^{-1}\), which represents its analytic link. Since \(X\) is simply connected, the Hurewicz theorem gives

\[
\pi_2(X)\simeq H_2(X,\mathbf Z).
\]

The exponential sequence and the strict cohomology vanishings identify \(H^2(X,\mathbf Z)\) with \(\operatorname{Pic}(X)=\mathbf Z[H]\). The universal coefficient theorem therefore makes evaluation by \(H\) a surjection

\[
H_2(X,\mathbf Z)\longrightarrow\mathbf Z
\]

whose kernel is its torsion subgroup. Applying the homotopy sequence to the circle bundle proves the first two assertions of (2).

Also, the exponential sequence identifies the Brauer group with \(\operatorname{Tor}H^3(X,\mathbf Z)\). The universal coefficient theorem identifies this finite group with

\[
\operatorname{Hom}\bigl(\operatorname{Tor}H_2(X,\mathbf Z),
\mathbf Q/\mathbf Z\bigr).
\]

Finite Pontryagin duality gives the final assertion of (2). Primitive \(H\) kills the free degree-two direction; it does not kill this torsion.

The issue occurs in actual rank-one geometry. Hashimoto–Honigs–Lamarche–Vogt, with Addington's appendix, [arXiv:2009.05862v3, Proposition 2.8 and Proposition A.1](https://arxiv.org/pdf/2009.05862v3), treats the smooth double-quintic-symmetroid Calabi–Yau threefolds \(Y\) of Hosono–Takagi. It records \(\pi_1(Y)=0\) in the introduction and appendix and proves

\[
\operatorname{Pic}(Y_{\mathbf C})\simeq\mathbf Z,\qquad
\operatorname{Br}(Y_{\mathbf C})\simeq\mathbf Z/2.
\tag{8}
\]

Choose the ample generator \(H\). Its actual primitive section cone has

\[
\pi_1(L)=0,\qquad \pi_2(L)=\mathbf Z/2.
\tag{9}
\]

Hamm's connectivity theorem makes the link of a complex four-dimensional isolated complete-intersection singularity 2-connected; see the explicit statement in [Massey, arXiv:1402.5276v1, §1](https://arxiv.org/pdf/1402.5276v1#page=2). Thus (9) proves that this cone is not lci. By (7) it is not Mather–Jacobian log canonical either, despite being an actual isolated factorial Gorenstein log-canonical primitive cone.

This example refutes the auxiliary implication to lci or 2-connectivity. It is not an unbounded-degree construction and does not refute deformation finiteness. A hypothetical unbounded primitive sequence must leave the lci sector controlled by (1); the general non-lci sector, including its Brauer-free part, remains unresolved.
