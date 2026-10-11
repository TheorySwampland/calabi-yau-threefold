# Link topology and projectivity

## Status

This note studies a chain of smooth projective log Calabi–Yau threefolds with disjoint K3 double surfaces, under the assumption that the chain admits a proper semistable smoothing to a strict projective Calabi–Yau threefold. The conclusions are deductions, with hypotheses and remaining gaps stated below.

* A pure split \(\mathbb P^1\)-bundle insertion changes neither Hodge number of the smooth fibre.
* Every smooth internal link has an **effective integral normal defect**. Zero defect characterizes the split \(\mathbb P^1\)-bundle itself. Therefore nontrivial links cannot cancel one another's normal defects.
* A fixed ample degree of the total defect bounds the number of nontrivial links. The ordinary boundary-blowup argument below gives explicit bounds for that subclass; [link-divisor-budget.md](link-divisor-budget.md) now proves the required estimate for arbitrary smooth links. The complementary conic argument is recorded in [link-conic-bound.md](link-conic-bound.md).
* Arbitrary links can contain additional quotient-resolution topology, as the explicit example below shows. The divisor-budget argument includes these contributions.
* The common ample subsystem and a bound on the number of sections of the final cap normal do not, by themselves, bound the defect degree. For Bini–Favale chains, [boundedness of the final cap](cap-boundedness.md) supplies the stronger geometric input and a uniform degree budget.

The reduction to a chain and the birational structure of an internal link are recorded in [multicomponent-link.md](multicomponent-link.md). The Bini–Favale cap obstruction is recorded in [multicomponent-gluing.md](multicomponent-gluing.md). None of the statements here constructs an unbounded projective Calabi–Yau family.

## Torus action on an internal link

Let \(V\) be a smooth projective threefold, with disjoint smooth K3 divisors \(D_0,D_\infty\), and suppose

\[
K_V+D_0+D_\infty\sim0.
\]

The disconnected-boundary theorem gives a birational ruled presentation over a K3 surface. In particular, the boundaries are birational and hence isomorphic K3 surfaces, \(q(V)=0\), and the generic ruling is a projective line with \(D_0,D_\infty\) as its two rational points. We identify both boundaries with a K3 surface \(S\) by this ruling.

There is a nonzero holomorphic two-form \(\omega\) on \(V\), pulled back rationally from the symplectic form on \(S\). Birational invariance of holomorphic forms makes this a regular form on \(V\). Its restriction to either boundary is nonzero, hence nowhere vanishing. Choose a rational three-form \(\eta\) with divisor \(-D_0-D_\infty\). Contraction with \(\eta\) identifies \(T_V(-D_0-D_\infty)\) with \(\Omega_V^2\), so \(\omega\) defines a regular vector field \(\xi\) vanishing on both boundaries.

On the generic ruling, choose a coordinate \(t\) with zero and pole at the two boundaries. If \(\beta\) is a nonzero two-form on \(S\), then

\[
\eta=c\,\beta\wedge\frac{dt}{t}
\]

for a nonzero constant \(c\). Indeed the coefficient initially belongs to \(\mathbb C(S)^*\), but its residue on \(D_0\) is a holomorphic two-form on a projective K3 surface and therefore a constant multiple of \(\beta\). After rescaling, \(\xi=t\partial_t\).

The complete holomorphic flow thus has period \(2\pi i\) and defines a holomorphic \(\mathbb C^*\)-action. This action is algebraic: since \(q(V)=0\), the connected automorphism group preserves an ample line bundle, and embeds in the projective linear group of a sufficiently high power of that bundle; a holomorphic group homomorphism \(\mathbb C^*\) into a linear algebraic group is algebraic. The action is effective and has normal weights \(+1,-1\) at \(D_0,D_\infty\).

The Białynicki–Birula open cell at either end is an equivariant line bundle over the corresponding boundary, identified with its normal bundle. Write

\[
U_0\simeq\operatorname{Tot}(N_0),\qquad
U_\infty\simeq\operatorname{Tot}(N_\infty),
\qquad N_i=N_{D_i/V}.
\]

Here the rank-one affine bundle is a line bundle because it has its fixed zero section and scalar action of weight \(\pm1\). For background on the open cells, divisorial source and sink, and the induced birational map between them, see [Occhetta–Romano–Solá Conde–Wiśniewski, Sections 2–3](https://arxiv.org/pdf/1911.12129). The argument producing the action from the log Calabi–Yau relation is the deduction above.

## Integral normal defect

**Proposition.** Under the ruling identification of the two K3 boundaries, there is an effective integral divisor \(E\) on \(S\) such that

\[
N_0\otimes N_\infty\simeq\mathcal O_S(-E).
\tag{1}
\]

Moreover, \(E=0\) if and only if \((V,D_0,D_\infty)\) is the split projective bundle with its two standard sections.

**Proof.** Over the generic point of \(S\), let \(u,v\) be the fibre coordinates on the two open cells. Their weights are \(+1,-1\). Hence

\[
uv=f,
\]

where \(f\) is a nonzero rational section of \(N_0\otimes N_\infty\). The two invariant quotient maps identify the same rational ruling, so their maps to \(S\) agree wherever both are defined.

Let \(C\subset S\) be any prime curve and let \(R=\mathcal O_{S,C}\). Trivialize both line bundles over \(\operatorname{Spec}R\). Suppose \(\operatorname{ord}_C(f)>0\). The formulas

\[
u=1\quad\text{in }U_0,
\qquad
v=f\quad\text{in }U_\infty
\]

then define two morphisms \(\operatorname{Spec}R\to V\). They agree over the fraction field. Separatedness forces them to agree over the closed point as well. The second closed point lies in the zero section \(D_\infty\), whereas the first lies in \(U_0\), which is disjoint from \(D_\infty\). This is impossible. Thus \(\operatorname{ord}_C(f)\le0\) for every prime curve. Consequently \(\operatorname{div}(f)=-E\) with \(E\) effective and integral, proving (1).

If \(E=0\), the rational section \(f\) extends to a nowhere-zero regular section, since \(S\) is smooth. On \(N_0^\times\), the morphism to \(V\) supplied by \(U_0\) and the morphism supplied by \(v=f/u\) in \(U_\infty\) agree generically; separatedness again makes them equal everywhere. Thus the two entire open cells glue by the standard inversion to a \(\mathbb P^1\)-bundle over \(S\). This gives an open immersion of a proper, connected variety into \(V\), whose image is both open and closed, hence all of \(V\). The two disjoint sections split the rank-two bundle. Conversely, a split bundle has inverse normals and zero defect. \(\square\)

This proof uses neither a minimal-model program nor rational discrepancies. In particular, it strengthens the previously available section-transport conclusion to an integral effective identity.

## Defect along a chain

Consider two caps joined by \(k\ge0\) internal links, all boundary K3 surfaces identified with a reference \(S\) through the gluing maps and the ruling isomorphisms. Write \(N_L,N_R\) for the transported cap normal bundles, and \(E_j\) for the internal defects. The inverse-normal condition at each double surface telescopes to

\[
c_1(N_L)+c_1(N_R)=\sum_{j=1}^{k}[E_j].
\tag{2}
\]

This equality is in \(\operatorname{Pic}(S)\), with the right side represented by an effective integral divisor. If the left cap is the Bini–Favale block with normal \(-A\), then the right cap normal is \(A+\sum E_j\).

Fix an ample integral class \(H\) on the identified K3 surface and put

\[
d=H\cdot\bigl(c_1(N_L)+c_1(N_R)\bigr).
\]

Every nonzero defect has positive integral \(H\)-degree. Therefore there are at most \(d\) non-bundle links. If \(d=0\), every link is a split bundle. In particular, a sequence of nontrivial links cannot have total defect zero. This answers the proposed mechanism of completely cancelling normal changes: it cannot add topology.

The hypothesis of a bounded \(d\) is substantial. When gluing automorphisms vary, a fixed ample class on one cap need not agree with a fixed ample class on the other after transport. Existence of some compatible ample bundles for a projective smoothing does not establish a uniform bound for this particular intersection number. For the Bini–Favale construction class, this issue is resolved by choosing \(H\) from the final bounded cap, as explained in the last section; no preservation of a previously fixed polarization through every gluing is required.

## Smoothing formula

Write a chain with \(m\) edges as

\[
X_0=V_0\cup_{S_1}V_1\cup\cdots\cup_{S_m}V_m.
\]

Assume a proper analytic semistable smoothing with smooth total space exists and its smooth fibre is a strict projective Calabi–Yau threefold. Define

\[
\delta:\bigoplus_{i=0}^{m}H^2(V_i,\mathbb Q)
\longrightarrow\bigoplus_{j=1}^{m}H^2(S_j,\mathbb Q)
\]

by differences of restriction maps, incorporating the actual gluing isomorphisms, and put \(\rho=\operatorname{rank}\delta\). Then

\[
h^{1,1}(X_t)=\sum_i b_2(V_i)-\rho-m,
\qquad
e(X_t)=\sum_i e(V_i)-48m,
\tag{3}
\]

and \(h^{2,1}(X_t)=h^{1,1}(X_t)-e(X_t)/2\).

These are ranks on **full rational cohomology**, not just Picard groups. For example, an internal ruled K3 block has \(b_2=23\), even when its Picard rank is much smaller.

One direct derivation generalizes [Hashimoto–Sano, Theorem 2.9 and the proofs of Claims 3.6–3.7](https://arxiv.org/html/1902.01027#S3.SS1). For the Clemens contraction \(c:X_t\to X_0\), the fibre is a point off the double locus and a circle on it. Since the K3 double surfaces are simply connected,

\[
R^0c_*\mathbb Q=\mathbb Q_{X_0},\qquad
R^1c_*\mathbb Q=\bigoplus_j\mathbb Q_{S_j},\qquad
R^{q\ge2}c_*\mathbb Q=0.
\]

The low-degree Leray sequence, using \(H^1(X_t,\mathbb Q)=H^1(S_j,\mathbb Q)=0\), gives

\[
0\longrightarrow\mathbb Q^m\longrightarrow H^2(X_0,\mathbb Q)
\longrightarrow H^2(X_t,\mathbb Q)\longrightarrow0.
\]

Normalization identifies \(H^2(X_0,\mathbb Q)\) with \(\ker\delta\). Euler characteristic subtracts each K3 once more from \(e(X_0)\). This proves (3).

## Bundle insertion

Replace one edge by a split bundle

\[
B=\mathbb P_S(\mathcal O_S\oplus L),\qquad \ell=c_1(L),
\]

with normal matching at both new edges. In the quotient convention,

\[
H^2(B,\mathbb Q)=H^2(S,\mathbb Q)\oplus\mathbb Q\xi,
\qquad
(a+t\xi)|_{S_0}=a,
\quad
(a+t\xi)|_{S_\infty}=a+t\ell.
\]

The old restriction difference \(r_Lx-r_Ry\) becomes

\[
(r_Lx-a,\ a+t\ell-r_Ry).
\]

Row reduction separates a free \(H^2(S)\) coordinate from \(r_Lx-r_Ry+t\ell\). Normal matching gives \(\ell=r_L[S]\), up to the harmless orientation sign. The class \([S]\) restricts to zero on every other boundary of \(V_L\), because those boundaries are disjoint. Thus the extra \(t\ell\) vector already belongs to the global old restriction image. It follows that

\[
\rho_{\mathrm{new}}=\rho_{\mathrm{old}}+22.
\]

Since \(b_2(B)=23\), \(e(B)=48\), and insertion adds one edge, (3) gives

\[
\Delta h^{1,1}=23-22-1=0,\qquad
\Delta e=48-48=0,\qquad
\Delta h^{2,1}=0.
\tag{4}
\]

This includes arbitrary \(L\) and gluing automorphisms, provided the reduced edge uses their composite. It compares the smoothings when both configurations admit them; insertion or deletion alone is not a proof of smoothability or projectivity. Pure expansions and base changes therefore do not supply new Hodge growth merely by increasing chain length.

## Boundary blowup subclass

Suppose each internal link is obtained from a split bundle over its K3 surface by successively blowing up smooth connected curves in either boundary. The boundary surfaces remain isomorphic to the original K3. A blowup with centre \(C\) changes the affected normal by \(-C\), adds one to \(b_2\), adds \(2g(C)\) to \(b_3\), and changes the Euler characteristic by \(2-2g(C)\). The link defect is exactly the sum of all its centres, counting repetitions.

Allow the same kind of blowup on the two initial caps if desired. Let \(R\) be the total number of centres, transported to \(S\). In this subsection, \(d\) is the \(H\)-degree of the sum of the **initial** cap normals, before those blowups; telescoping normal matching identifies this sum with the sum of all centres on caps and links. Then

\[
R\le d,
\qquad
\sum_C g(C)
=R+\frac12\sum_C C^2
\le d+\frac{d^2}{2H^2}.
\tag{5}
\]

The inequality follows from adjunction on the K3 surface, the Hodge index theorem, and \(\sum_C(H\cdot C)=d\). Repeating one centre still consumes its positive degree on every blowup.

For completeness, the chain length cancels even when the individual links have been blown up. If there are \(k\) internal links, the pullbacks of \(H^2(S)\) on these links supply \(22k\) independent directions in the restriction map. Elimination from one end of the chain shows

\[
\rho=22k+\kappa,\qquad 0\le\kappa\le22.
\]

Writing \(B=b_2(Y_L)+b_2(Y_R)\) and \(G=h^{2,1}(Y_L)+h^{2,1}(Y_R)\) for the initial caps, formula (3) becomes

\[
h^{1,1}(X_t)=B+R-\kappa-1,
\qquad
h^{2,1}(X_t)=G+\sum_Cg(C)+21-\kappa.
\tag{6}
\]

Here the caps have \(q=p_g=0\); this follows in the present log Calabi–Yau chain setup, and \(p_g\) denotes \(h^{3,0}\). Combining (5) and (6) bounds the smooth-fibre Hodge numbers independently of the number of pure bundle links:

\[
h^{1,1}(X_t)\le B+d-1,
\qquad
h^{2,1}(X_t)\le G+21+d+\frac{d^2}{2H^2}.
\tag{7}
\]

This derivation concerns the stated subclass and fixed degree budget. The arbitrary-link extension uses the additional valuation argument in [link-divisor-budget.md](link-divisor-budget.md).

## Additional quotient topology

The restriction to boundary blowups is real. Let \(T\) be a projective K3 surface with a symplectic involution \(\sigma\), with its eight fixed points. Set

\[
Y=(T\times\mathbb P^1)/\langle(\sigma,t\mapsto-t)\rangle.
\]

There are sixteen singularities, all of type \(\frac12(1,1,1)\), at the fixed points over \(0\) and \(\infty\). Blow up all sixteen. The result \(b:V\to Y\) is smooth and projective, and each exceptional divisor \(F\) is \(\mathbb P^2\) with normal bundle \(\mathcal O_{\mathbb P^2}(-2)\). The two strict boundary transforms are isomorphic to the K3 surface \(S\), the minimal resolution of \(T/\sigma\). Locally,

\[
K_V=b^*K_Y+\tfrac12\sum F,
\qquad
D_\epsilon=b^*D_\epsilon'-\tfrac12\sum_jF_{j,\epsilon},
\]

so \(K_V+D_0+D_\infty\sim0\). The invariant form \(\beta\wedge dt/t\) also verifies this linear relation directly.

Let \(C_1,\ldots,C_8\subset S\) be the disjoint exceptional \((-2)\)-curves, and let \(B_S=\sum C_j=2\widehat B_S\) be their even divisor. The two normal bundles are both \(\mathcal O_S(-\widehat B_S)\), so the normal defect is the integral divisor \(B_S\). The standard symplectic-involution data, including the even set and invariant cohomology, are described in [van Geemen–Sarti, Sections 1.3–1.4](https://sarti.pages.math.cnrs.fr/home/Nikulininvolutionsjune06.pdf).

Rational cohomology of the quotient gives \(b_2(Y)=14+1=15\), and the sixteen resolutions add sixteen divisor classes. Thus

\[
b_2(V)=31,\qquad b_3(V)=0,\qquad e(V)=64.
\]

This differs from the bundle values \((23,0,48)\). The induced torus action has the two K3 fixed divisors and sixteen isolated fixed points. Hence an argument for arbitrary links must allow isolated fixed-point contributions as well as fixed curves. The example has nonzero defect and does not contradict the zero-defect theorem; it is an internal block, not a claimed complete projective Calabi–Yau smoothing.

## Quantitative extension and scope

For the torus action above, every inner fixed curve has normal weights \((+1,-1)\). Indeed the action preserves the log volume form: its residue on the fixed K3 is invariant. Away from the boundary the log volume form is a nowhere-zero ordinary volume form, so the two nonzero weights at a fixed curve sum to zero; effectiveness makes their common absolute value one. At an isolated fixed point the three nonzero weights sum to zero, hence have the form \((a,b,-a-b)\), or the opposite sign, with positive \(a,b\).

Białynicki–Birula decomposition therefore gives

\[
b_2(V)=23+c+p_1,
\qquad
b_3(V)=2\sum_{j=1}^{c}g(F_j),
\]

where \(c\) is the number of inner fixed curves and \(p_1\) is the number of inner isolated fixed points whose attracting dimension is one. Reversing the action and using Poincaré duality shows that the numbers of isolated points of attracting dimensions one and two agree.

The additional valuation argument in [link-divisor-budget.md](link-divisor-budget.md) proves, for \(E=\sum_Cm_CC\),

\[
c+p_1\le\sum_Cm_C\le H\cdot E,
\qquad
\sum_jg(F_j)\le\sum_Cm_Cg(\widetilde C)
\le H\cdot E+\frac{(H\cdot E)^2}{2H^2}.
\]

It compares divisors with the compactification of the source open cell and counts invariant valuations of zero ordinary discrepancy over that log pair. This includes isolated fixed-point contributions and closes the quantitative gap for arbitrary smooth internal links. [link-conic-bound.md](link-conic-bound.md) gives a complementary route through a conic model with the same boundary neighborhoods. The quotient example remains useful: it demonstrates why an argument restricted to ordinary boundary blowups would leave a gap.

There is a separate limitation on extracting a degree budget from the cap section bound. Let \(A\) be ample and let \(C\) be a \((-2)\)-curve on a K3 surface. Put \(a=A\cdot C>0\). Whenever \(m>a/2\),

\[
(A+mC)\cdot C=a-2m<0,
\]

so \(C\) is a fixed component of \(|A+mC|\), and removing it does not change the space of sections. Consequently

\[
h^0(A+mC)=h^0\bigl(A+\lfloor a/2\rfloor C\bigr)
\quad\text{for every }m\ge\lfloor a/2\rfloor,
\]

while \(A\cdot(mC)=ma\) is unbounded. Thus a transported ample subsystem \(A\subset N_R\), together with a uniform bound on \(h^0(N_R)\), does not by itself bound the effective normal correction.

For the Bini–Favale chains under consideration, the required stronger geometry is supplied by [cap-boundedness.md](cap-boundedness.md). On the final cap \(Z\), choose a very ample integral divisor \(H_Z\) from a bounded family of embeddings and put \(H=H_Z|_S\). With final normal \(M=A+E_{\mathrm{total}}\), boundedness gives a uniform upper bound \(B\) for

\[
H\cdot M=H_Z\cdot(-K_Z)^2.
\]

Since \(A\) is ample,

\[
0\le H\cdot E_{\mathrm{total}}
=H\cdot M-H\cdot A\le B.
\]

This degree budget controls the aggregate topology of all internal links, as well as any ordinary boundary-curve blowups on the left end. Pure bundle links contribute no Hodge growth by (4). Combined with the previously established bound \(n\le17\) and bounded Betti numbers of the caps, the chain smoothing formulas bound both smooth-fibre Hodge numbers for this construction class.

The remaining scope limitation concerns general Calabi–Yau threefolds: there is no reduction of every strict projective Calabi–Yau threefold to a chain of this form. Triple intersections, other double surfaces, singular components, and uncontrolled cap families are outside this conclusion.
