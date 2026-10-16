# A small decic transition with its full movable spectrum

Batch-thirty-nine extension: [the full section-ring theorem](cube-one-schoen-flop-and-section-ring.md#the-finite-base-case-forces-a-decic-ring) upgrades the finite-base cube-one criterion below to a canonical decic presentation. The same note constructs a compact Schoen cube-one class with two fixed first-system surfaces and a (6,6) weighted ring, showing exactly why the finite-base assumption is extra.

## Result and scope

There is an explicit projective **small** transition

\[
X\xrightarrow{g}Y\rightsquigarrow Z,
\qquad
(h^{1,1},h^{2,1})(X)=(2,86),
\qquad
(h^{1,1},h^{2,1})(Z)=(1,145),
\tag{1}
\]

whose singular target has exactly sixty ordinary double points. Its full integral big movable spectra are

\[
\begin{aligned}
\Sigma_{\mathrm{mov}}(X)
&=\{3a^3+9a^2b+9ab^2+b^3:
a,b\in\mathbb Z_{\geq0},\ (a,b)\ne(0,0)\},\\
\Sigma_{\mathrm{mov}}(Z)&=\{n^3:n\in\mathbb Z_{\geq1}\}.
\end{aligned}
\tag{2}
\]

In particular, both optimized minima are one. More strongly, the source has exactly one integral movable divisor class of volume one, under the natural identification across every smooth Calabi–Yau flop model. Its first system has one reduced base point; blowing up that point gives a genus-two fibration over \(\mathbb P^2\) with a section.

A companion small transition below has the same source Hodge pair \((2,86)\) and optimized minimum two. Thus the full movable minimum distinguishes these two Hodge twins. These constructions do not determine either minimum on the earlier \((20,20)\to(18,21)\) pair, and they do not prove general small-transition monotonicity.

The construction and cone exhaustion below are research deductions pending independent review. The full integral Picard calculation, rather than a selected toric sublattice, is essential to (2).

## The weighted scroll and integral Picard group

Let \(\mathcal B\) be the smooth weighted-projective stack \(\mathbb P(1,1,1,2)\), and let \(V\) be the coarse space of the quotient-convention projective bundle

\[
\mathbb P_{\mathcal B}
\bigl(\mathcal O\oplus\mathcal O(1)\bigr).
\tag{3}
\]

Equivalently, \(V\) is the toric fourfold with Cox coordinates and degree matrix

\[
\begin{array}{c|rrrrrr}
 &r&q&p&T&U&W\\ \hline
H&1&1&1&2&0&-1\\
A&0&0&0&0&1&1
\end{array},
\qquad
(r,q,p,T)\ne0,
\quad
(U,W)\ne0.
\tag{4}
\]

The degree map is surjective with saturated kernel, so the toric divisor sequence gives \(\operatorname{Cl}(V)=\mathbb ZH\oplus\mathbb ZA\). This is a statement about the Weil class group; \(H\) and \(A\) need not be line bundles on all of \(V\).

The only singularities of \(V\) are two isolated points of type \(\frac12(1,1,1,1)\). Indeed the sole orbifold point of the base has a residual involution negating the three base coordinates and acting on the fibre as \([U:W]\mapsto[U:-W]\). Its two fixed points give the stated quotient charts; elsewhere the stabilizer is trivial.

Both \(2H\) and \(2A\) are globally generated Cartier divisors. For \(2A\), explicit generating sections are

\[
U^2,\quad UW r,\ UWq,\ UWp,
\quad W^2r^2,\ W^2rq,\ldots,\ W^2p^2,\ W^2T.
\tag{5}
\]

The morphism given jointly by \(2H\) and \(2A\) is finite: the first identifies the base, while the second is finite on each fibre, including the involution quotient fibre over the orbifold point. Consequently

\[
\mathcal L=\mathcal O_V(2A+4H)
\quad\text{is ample and globally generated},
\qquad
-K_V=2A+4H.
\tag{6}
\]

The canonical formula also follows by adding the six Cox divisor degrees in (4).

Choose general weighted forms \(b_4,a_5,c_6\) in \(r,q,p,T\), of degrees indicated by their subscripts, and set

\[
X=\{b_4U^2+2a_5UW+c_6W^2=0\}\subset V.
\tag{7}
\]

This is the full linear system \(|\mathcal L|\): its three fibre monomials require coefficient degrees four, five and six. Require the coefficients of \(T^2\) in \(b_4\) and of \(T^3\) in \(c_6\) to be nonzero. Then \(X\) avoids both singular points of \(V\). Bertini makes a general such \(X\) smooth. Adjunction gives \(K_X\simeq\mathcal O_X\). The exact anticanonical sequence, toric cohomology \(H^{>0}(V,\mathcal O_V)=0\), and Serre duality give \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\) and connectedness.

Theorem 1 of [Ravindra–Srinivas, *The Grothendieck–Lefschetz theorem for normal projective varieties*](https://arxiv.org/pdf/math/0511134#page=1) applies to a general member of an ample, globally generated Cartier system on a normal projective variety of dimension at least four. Its conclusion is an isomorphism of full divisor class groups. Equations (4)–(7) verify its hypotheses on the coarse variety \(V\), so

\[
\operatorname{Pic}(X)=\operatorname{Cl}(X)
=\mathbb ZA\oplus\mathbb ZH.
\tag{8}
\]

The restrictions of both generators are Cartier because \(X\) is contained in the smooth locus of \(V\). In particular there is no finite-index gap in (8). All subsequent generality conditions are nonempty open conditions in this same complete linear system and can be imposed simultaneously.

## The sixty-node small contraction

Eliminating the fibre coordinate in (7) gives

\[
Y=\{\theta^2=a_5^2-b_4c_6\}
\subset\mathbb P(1,1,1,2,5)_{r,q,p,T,\theta}.
\tag{9}
\]

The morphism \(g:X\to Y\) is explicit. On \(W\ne0\), set \(\theta=a_5+b_4U/W\); on \(U\ne0\), set \(\theta=-a_5-c_6W/U\). Equation (7) makes these expressions agree, and both have weighted degree five. Away from \(a_5=b_4=c_6=0\), the corresponding rank-one matrix recovers a unique fibre coordinate \([U:W]\), so \(g\) is an isomorphism there.

The common zero scheme of these three coefficients is a transverse intersection in the smooth locus of the weighted base. It avoids its orbifold point because \(b_4\) and \(c_6\) are nonzero there. Its length is

\[
N=\frac{4\cdot5\cdot6}{1\cdot1\cdot1\cdot2}=60.
\tag{10}
\]

At each point the coefficients \(a_5,b_4,c_6\) are local parameters. Thus (9) is an ordinary double point, and (7) is its standard smooth small resolution with one exceptional \(\mathbb P^1\). No other singularity occurs, since \(g\) is an isomorphism elsewhere and \(X\) is smooth. Its sixty exceptional curves \(C_i\) satisfy

\[
A\cdot C_i=1,
\qquad
H\cdot C_i=0.
\tag{11}
\]

The contraction is projective and small, and hence crepant. Its relative Picard number is one by (8) and (11).

For a general weighted form \(F_{10}\), an actual flat projective smoothing is

\[
Y_t=\{\theta^2=a_5^2-b_4c_6+tF_{10}\}
\subset\mathbb P(1,1,1,2,5).
\tag{12}
\]

Flatness follows from the equation being monic in \(\theta^2\). Choose \(F_{10}\) nonzero at all sixty nodes, and choose a general nonzero smooth fibre \(Z\). Generality and removal of finitely many parameter values ensure quasismoothness and avoidance of the two ambient singular points. The central fibre already avoids both: its weight-two coefficient is nonzero, and the weight-five point never lies on (9).

Thus \(L=\mathcal O_Z(1)\) is an ample line bundle with \(L^3=1\). The weighted complete-intersection Lefschetz and adjunction results, [Dolgachev, Theorems 3.2.4 and 3.3.4](https://sites.lsa.umich.edu/idolga-new/wp-content/uploads/sites/1467/2024/08/weighted82.pdf#page=21), give the strict Calabi–Yau conditions and \(\operatorname{Pic}(Z)\simeq\mathbb Z\). The cube-one line bundle is necessarily its primitive generator. This proves the target spectrum in (2). The central \(\mathcal O_Y(1)\) is also Cartier, and its pullback is \(H\).

## Exhaustion of the movable cone

The divisor \(A\) on \(X\) is generated by the four sections \(U,Wr,Wq,Wp\). Their only possible common zero would have \(U=0\) over the base orbifold point, which (7) avoids. The divisor \(H\) is nef because \(2H\) is globally generated.

The surface

\[
E=(W=0)\cap X\simeq\{b_4=0\}\subset\mathbb P(1,1,1,2)
\tag{13}
\]

is a smooth degree-two del Pezzo surface. It avoids the orbifold point, and weighted adjunction gives

\[
E=A-H,
\qquad
A|_E=\mathcal O_E,
\qquad
H|_E=-K_E,
\qquad
E|_E=K_E.
\tag{14}
\]

Let \(M=aA+bH\) be an integral movable class. If \(b<0\), a general curve in a positive anticanonical system on \(E\) has negative intersection with \(M\). These curves cover \(E\); therefore every effective representative of every positive multiple of \(M\) contains \(E\), contradicting movability. Consequently every movable class satisfies \(b\geq0\). Equations (11) and (14), together with nefness of \(A,H\), also give

\[
\operatorname{Nef}(X)=\mathbb R_{\geq0}A+\mathbb R_{\geq0}H.
\tag{15}
\]

The double-cover involution \(\theta\mapsto-\theta\) lifts through \(g\) to a birational involution \(\sigma\) of \(X\), which is an isomorphism away from the sixty exceptional curves. Hence it preserves the movable cone and all section spaces under strict transform. Its action is

\[
\sigma^*H=H,
\qquad
\sigma^*A=6H-A.
\tag{16}
\]

To check the second identity integrally, the prime divisor \((U=0)\cap X\), of class \(A\), maps birationally onto \((c_6=0)\) in the base. Its conjugate is the other component of the pullback of that degree-six divisor. The contraction has no exceptional divisor, so the two classes sum to \(6H\).

Applying the inequality \(b\geq0\) to \(\sigma^*M=-aA+(b+6a)H\) gives the second necessary inequality \(b+6a\geq0\). Conversely, \(A\) and \(\sigma^*A\) are movable, and every class satisfying these inequalities is nef either in (15) or in its transform by \(\sigma\). Therefore

\[
\begin{aligned}
\overline{\operatorname{Mov}}(X)
&=\{aA+bH:b\geq0,\ b+6a\geq0\}\\
&=\mathbb R_{\geq0}A+\mathbb R_{\geq0}(6H-A)\\
&=\operatorname{Nef}(X)\cup\sigma^*\operatorname{Nef}(X).
\end{aligned}
\tag{17}
\]

This proves exhaustion, including classes unrelated to the initial polarization. The common wall \(H\) is the sixty-curve flop. Both outer boundary rays contract a divisor on their respective smooth models, so there is no further chamber beyond them.

The rational ambient intersection relations are

\[
A^2=AH,
\qquad
\int_V AH^3=\frac12,
\qquad
[X]=2A+4H.
\tag{18}
\]

Restriction to the smooth \(X\) consequently gives integral intersections

\[
H^3=1,
\qquad
AH^2=A^2H=A^3=3.
\tag{19}
\]

For nonnegative integers \(a,b\), not both zero, the class \(aA+bH\) is nef and big, with cube

\[
\operatorname{vol}(aA+bH)
=3a^3+9a^2b+9ab^2+b^3.
\tag{20}
\]

Every integral movable class is carried to this quadrant by (16), so (20) proves the complete source spectrum (2). Its only value-one class is \(a=0,b=1\), namely \(H\). Since \(\sigma^*H=H\), this uniqueness holds on the entire movable cone and across all smooth flop models. As a consistency check, substituting \((-a,b+6a)\) into the cubic changes it by \(-60a^3\), exactly the ordinary-flop contribution of the sixty curves in (11).

The smooth decic has Euler number \(-288\), from weighted adjunction. Replacing sixty node Milnor fibres by the exceptional curves increases the Euler number by \(120\), so \(e(X)=-168\). Equations (8) and \(e=2(h^{1,1}-h^{2,1})\) give the Hodge pairs in (1).

## An intrinsic finite-base criterion for a cube-one class

The following statement uses an actual hypothesis on the first complete system and does not assume a classification of cube-one polarized threefolds.

**Proposition.** Let \(L\) be a nef line bundle on a smooth projective strict Calabi–Yau threefold \(W\), with \(L^3=1\). Suppose the base scheme of \(|L|\) is finite. Then

\[
h^0(W,L)=3,
\qquad
\operatorname{Bs}|L|=\{p\}\text{ as a reduced scheme},
\qquad
c_2(W)L=34.
\tag{21}
\]

If \(\beta:\widetilde W\to W\) blows up \(p\), its complete transformed system defines a genus-two fibration

\[
f:\widetilde W\longrightarrow\mathbb P^2,
\qquad
\beta^*L-E_p=f^*\mathcal O_{\mathbb P^2}(1),
\qquad
E_p\simeq\mathbb P^2
\text{ is a section of }f.
\tag{22}
\]

**Proof.** The first system cannot have three-dimensional image. Otherwise resolve its base ideal and write the pulled-back divisor as a generated big moving part plus an effective fixed part. Monotonicity of volume bounds the generated part's cube by one. Its map therefore has degree one onto a degree-one threefold, making \(W\) birational to \(\mathbb P^3\), contrary to \(h^{3,0}(W)=1\).

There are at least three sections under the finite-base hypothesis: one or two sections of a nontrivial big line bundle cannot have a nonempty finite common zero scheme, while an empty base with at most two sections would force the cube to vanish. Since the first image has dimension at most two, three general sections have no common zero away from the base scheme. Their intersection length is \(L^3=1\). Thus their ideal is the maximal ideal of one reduced point. The complete base ideal contains this ideal and vanishes at that point, so it is the same maximal ideal.

After blowing up, the complete system is generated. Its restriction to \(E_p\) is the full linear system \(|\mathcal O_{\mathbb P^2}(1)|\), because the three selected first jets are independent. Its image contains a linear \(\mathbb P^2\). The full image has dimension at most two and is irreducible and nondegenerate, so it is exactly this \(\mathbb P^2\), and the complete system has three sections. The exceptional plane maps isomorphically to the base. Its section forces the finite map in the Stein factorization to have degree one, so the fibres are connected.

Put \(B=\beta^*L-E_p\). Then \(B^3=0\), \(E_pB^2=1\), and \(K_{\widetilde W}=2E_p\). A general fibre \(C\) is smooth by generic smoothness, and adjunction gives

\[
2g(C)-2=(K_{\widetilde W}+2B)B^2=2.
\tag{23}
\]

Finally, Kawamata–Viehweg vanishing and Riemann–Roch give \(3=h^0(L)=1/6+c_2(W)L/12\), proving the Chern pairing. \(\square\)

For the unique class \(H\) in the constructed source, the sections \(r,q,p\) have exactly one common point: it lies over the orbifold point of the weighted base, where both \(U,W\) are nonzero and the stabilizer acts freely. The map \(g\) is an isomorphism there. On the \(T=1\) local cover of (9), \(\theta\ne0\), and \(r,q,p\) are local parameters on one sheet; their descended sections cut out that point reduced. Hence the proposition applies to \(H\), as well as to the primitive class on the smooth decic target.

This is a geometric test for cube-one classes with finite first base scheme. It does not assert that every cube-one nef class has finite first base scheme. In particular it does not exclude another cube-one class on the earlier high-rank compact pair, whose relation to this genus-two geometry is still unknown.

## A Hodge twin with minimum two

For comparison, take a general smooth hypersurface

\[
X_8=\{b_4U^2+2a_4UW+c_4W^2=0\}
\subset\mathbb P^1_{U,W}\times\mathbb P^3,
\tag{24}
\]

with \(A=\mathcal O(1,0)|_{X_8}\), \(H=\mathcal O(0,1)|_{X_8}\). Ordinary ample Lefschetz gives the integral Picard group \(\mathbb ZA\oplus\mathbb ZH\). Projection resolves the \(4^3=64\) nodes of the double octic \(\theta^2=a_4^2-b_4c_4\); adding a general degree-eight term smooths it to \(Z_8\), a double cover of \(\mathbb P^3\) branched along a smooth octic.

The same involution argument gives \(\sigma^*A=4H-A\). Here the necessary inequality \(b\geq0\) for a movable class \(aA+bH\) follows by restricting an effective multiple to a general quartic K3 fibre of the projection \(X_8\to\mathbb P^1\). The conjugate inequality is \(b+4a\geq0\). Both \(A,H\) are generated, and the exceptional curves force the nef inequality \(a\geq0\). Thus the two nef chambers exhaust the movable cone exactly as above. Since \(A^2=0\), \(AH^2=4\), and \(H^3=2\), the full big spectrum is

\[
\Sigma_{\mathrm{mov}}(X_8)
=\{12ab^2+2b^3:a\in\mathbb Z_{\geq0},\ b\in\mathbb Z_{\geq1}\},
\qquad
\mu_{\mathrm{mov}}(X_8)=2.
\tag{25}
\]

For completeness, the integral Picard group of the smooth double octic is the pullback of \(\operatorname{Pic}(\mathbb P^3)\) by the smooth ample-branch cyclic-cover Lefschetz theorem, [Lanteri–Struppa, Proposition 1.11](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/AD48945081F3F0A6EC3BCCAFFAB9126C/S0008414X00000547a.pdf/topological-properties-of-cyclic-coverings-branched-along-an-ample-divisor.pdf#page=4), together with the universal coefficient and exponential sequences. Therefore

\[
\Sigma_{\mathrm{mov}}(Z_8)=\{2n^3:n\geq1\},
\qquad
\mu_{\mathrm{mov}}(Z_8)=2.
\tag{26}
\]

The branch octic has Euler number \(304\), so \(e(Z_8)=-296\). The sixty-four-node surgery gives \(e(X_8)=-168\). Consequently

\[
(h^{1,1},h^{2,1})(X_8)=(2,86),
\qquad
(h^{1,1},h^{2,1})(Z_8)=(1,149).
\tag{27}
\]

Thus \(X\) and \(X_8\) have identical Hodge pairs but different full movable minima, one and two. Both displayed transitions are small, and their optimized minima are preserved. The prior divisorial \(8\to1\) counterexample and the unresolved general small-transition question remain separate.
