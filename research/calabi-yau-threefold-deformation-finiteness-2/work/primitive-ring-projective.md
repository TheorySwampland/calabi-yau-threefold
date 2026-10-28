# Primitive ring and projective projection

## Result

Generic projection and standard adjunction do not turn the fixed \(121H\) embedding into a smaller integral polarization or a smooth embedding of bounded codimension. Projection to \(\mathbb P^6\) carries an explicit double-point defect, while projection to a hypersurface produces a conductor divisor whose class grows with the supplied degree. The usual adjunction reductions are the identity because the relevant adjoints are already ample.

There is also a useful exact tangential calculation: the globally generated twisted normal bundle has Chern classes independent of the growing codimension. Its degree-three Schur inequalities bound \(h^{2,1}\) in terms of the polarization degree and Chern pairing, but do not bound that degree.

These statements concern actual smooth projective threefolds. No abstract ring, lattice, high-Veronese counterexample, or construction catalogue is used. They provide a precise limitation of this projective route, not a proof or disproof of unrestricted deformation finiteness.

## Numerical position of the embedding

Let \(X\) be a strict smooth projective Calabi–Yau threefold with \(\rho(X)=1\), let \(H\) be primitive in the free numerical divisor lattice, and set

\[
m=121,\quad M=mH,\quad
d=H^3,\quad c=c_2(X)H,\quad
v=M^3=m^3d,\quad C=c_2(X)M=mc.
\]

Use the complete fixed-index embedding supplied by [fixed-index-extension](fixed-index-extension.md), and write

\[
X\subset\mathbb P^{e+3},\qquad
e=h^0(X,M)-4,\qquad h=h^{2,1}(X).
\]

Riemann–Roch and \(C\geq0\) give

\[
e+4=\frac v6+\frac C{12},\qquad
v=6e+24-\frac C2\leq6e+24.
\tag{1}
\]

The coordinate ring has regularity \(4\). Its \(h\)-vector is

\[
(1,e,v-2e-2,e,1).
\tag{2}
\]

Here regularity means that of the coordinate ring, equivalently of \(\mathcal O_X\); the homogeneous ideal has regularity \(5\). This convention matters when comparing regularity statements.

A general curve section has degree \(v\), genus \(v+1\), and lies in \(\mathbb P^{e+1}\). Castelnuovo's genus inequality gives

\[
v\geq3e+2.
\tag{3}
\]

A general formulation with precisely the applicable hypotheses is Park, [*Some remarks on smooth projective varieties of small degree and codimension*, arXiv:2405.11933v1](https://arxiv.org/pdf/2405.11933), §2.1 and Lemma 2.1: intermediate cohomology vanishes, the embedding is linearly normal, and \(K_X=0\). These hold here.

Thus the universal numerical range is

\[
3e+2\leq v\leq6e+24.
\tag{4}
\]

It is linear in the codimension, but has unbounded excess over minimal degree. In particular the delta genus is

\[
\Delta(X,M)=v+3-h^0(X,M)=v-e-1\geq2e+1.
\tag{5}
\]

Consequently a bounded-\(\Delta\) theorem does not apply when the codimension grows. Likewise, the regularity estimate \(\operatorname{reg}\mathcal O_X\leq\Delta+1\) from Kwak–Park, [*A bound for Castelnuovo–Mumford regularity by double point divisors*, arXiv:1406.7404v2](https://arxiv.org/pdf/1406.7404), Theorem A/B, reads \(4\leq v-e\). It supplies a lower bound, not an upper bound on degree. Its extremal cases do not occur in an unbounded-codimension sequence satisfying (4).

## Projection to six-dimensional projective space

A general linear projection

\[
f:X\longrightarrow\mathbb P^6
\]

is an immersion with finitely many ordinary transverse double points. Let \(\delta\) be their number, counting unordered pairs of preimages. The self-intersection or double-point formula gives

\[
2\delta=v^2-\int_Xc_3(f^*T_{\mathbb P^6}-T_X).
\tag{6}
\]

For this smooth-threefold application, see Beltrametti–Sommese, [*On the dimension of the adjoint linear system for threefolds*](https://www.numdam.org/item/ASNSP_1995_4_22_1_1_0.pdf), §0.5, Theorem 0.5.1. The formula uses the virtual normal bundle of the projection; it does not assume that its image is smooth.

Since \(c_1(X)=0\),

\[
c(f^*T_{\mathbb P^6}-T_X)
=\frac{(1+M)^7}{1+c_2(X)+c_3(X)}.
\]

Its degree-three term integrates to \(35v-7C-e(X)\). As \(\rho(X)=1\),

\[
e(X)=2-2h.
\]

Therefore

\[
\boxed{\quad
2\delta=v^2-35v+7C+2-2h.
\quad}
\tag{7}
\]

The necessary inequality is

\[
h\leq\frac{v^2-35v+7C+2}{2}.
\tag{8}
\]

For large \(v\) its right side grows quadratically. This does not exclude large degree. Setting \(\delta=0\) would add the unsupported assertion that the projection has no secant identifications. Smoothness of the source does not imply that assertion.

Projection to \(\mathbb P^7\) can instead be chosen to be an embedding, but it is generally not linearly normal: the intrinsic section space still has dimension \(e+4\). Projective normality and the original Cohen–Macaulay coordinate presentation therefore cannot be transferred to that smaller ambient space. In particular, finite classifications in fixed linearly normal codimension cannot be applied to the projected image merely because its underlying variety is smooth.

## Conductor and inner projection

For a general outer projection onto a hypersurface,

\[
\pi:X\longrightarrow Y\subset\mathbb P^4,
\]

the map is finite and birational. The hypersurface \(Y\) has degree \(v\), so \(\omega_Y\simeq\mathcal O_Y(v-5)\). Its conductor pulled back to the normalization defines the double-point divisor \(D_{\mathrm{out}}\), and finite duality gives

\[
\omega_X\simeq\pi^*\omega_Y\otimes\mathcal O_X(-D_{\mathrm{out}}).
\]

Hence

\[
D_{\mathrm{out}}\sim(v-5)M
=m(v-5)H.
\tag{9}
\]

Kwak–Park, §1, records this general outer-projection formula and the base-point-freeness of its linear system. The class is large and positive. Its cube is

\[
D_{\mathrm{out}}^3=(v-5)^3v,
\]

so the whole conductor divisor is not a smaller integral ample selector.

The corresponding inner-projection divisor class from the same source is

\[
D_{\mathrm{inn}}\sim-K_X+(v-3-e-1)M
=(v-e-4)M.
\tag{10}
\]

Even this improved coefficient satisfies

\[
v-e-4\geq2e-2
\]

by (3). The whole divisor again grows with the presentation size.

These formulas do not rule out a separate theorem finding a small prime component or another divisor from the geometry of the double locus. They show that the standard conductor or double-point class itself does not provide that theorem. Effectivity alone does not select such a component or control its coefficient in the primitive lattice.

## Adjunction reduction

For the polarized threefold \((X,M)\),

\[
K_X+2M=2M,\qquad K_X+M=M
\]

are ample. The first adjunction reduction in Beltrametti–Sommese, §0.3, contracts only curves on which the first displayed adjoint has degree zero. There are no such curves. The second reduction is defined by a sufficiently large multiple of \(K_X+M\), which is already ample, and hence is also an isomorphism.

Thus the standard first and second adjunction reductions leave the pair at the same model. They do not replace \(M\) by a divisor of smaller primitive cube. In particular, appealing to the existence of adjunction reductions without exhibiting a nontrivial contraction does not address the rank-one degree problem.

## Twisted normal bundle

There is a tangential constraint which retains actual smoothness. Let

\[
E=N_{X/\mathbb P^{e+3}}\otimes M^{-1}.
\]

The Euler sequence makes \(T_{\mathbb P^{e+3}}(-1)\) globally generated, so its quotient \(E\) is globally generated. Its Chern classes are

\[
\begin{aligned}
c_1(E)&=4M,\\
c_2(E)&=10M^2-c_2(X),\\
c_3(E)&=20M^3-6M\,c_2(X)-c_3(X).
\end{aligned}
\tag{11}
\]

For example, these follow by combining the normal sequence with the Euler sequence; equivalently \(E\) is dual to the kernel of the first-jet evaluation map. The rank is \(e\), but the displayed Chern expressions are independent of \(e\).

The standard Schur nonnegativity for globally generated bundles applies. It follows directly from their Grassmannian classifying maps and effective Schubert cycles; the general positivity framework is Fulton–Lazarsfeld, [*Positive polynomials for ample vector bundles*](https://www.math.stonybrook.edu/robert.lazarsfeld/Reprints/Fulton.Laz.PPAVB.pdf), 1983. In degree three, the relevant expressions are

\[
\begin{aligned}
\int_Xc_3(E)&=20v-6C-e(X)\geq0,\\
\int_X\bigl(c_1(E)c_2(E)-c_3(E)\bigr)
&=20v+2C+e(X)\geq0,\\
\int_X\bigl(c_1(E)^3-2c_1(E)c_2(E)+c_3(E)\bigr)
&=4v+2C-e(X)\geq0.
\end{aligned}
\tag{12}
\]

In particular,

\[
3C-10v+1\leq h\leq10v+C+1.
\tag{13}
\]

The degree-two inequality additionally gives \(C\leq10v\). These are genuine necessary inequalities for an actual embedded smooth Calabi–Yau threefold. Their scale is still linear in \(v\); they do not supply an upper bound on \(v\). The final expression in (12) is also the degree of the dual discriminant, linking this calculation to the pencil count in [canonical-extension-period](canonical-extension-period.md#lefschetz-discriminant).

The determinant \(\det E=4M\) likewise gives a larger multiple of the supplied class. Tangential or Gauss-map positivity by itself has not produced a new integral divisor with smaller cube.

## Remaining projective condition

The global calculations retain both the primitive class \(H\) and its fixed embedding multiple \(121H\). They show where the projective methods leave a genuine gap:

* Fixed regularity does not fix the growing codimension; the actual numerical range is (4).
* A small target projective space comes with either projection singularities or loss of linear normality.
* The natural conductor and adjunction classes remain large multiples of \(M\).
* Twisted-normal-bundle positivity gives relative Chern and Hodge inequalities, not a uniform degree bound.

A substantive improvement would therefore need an additional geometric conclusion: bounded codimension for the complete fixed-index embedding, a controlled containing variety that genuinely interacts with the primitive class, or a construction selecting a smaller integral ample divisor. None follows from the displayed projection formulas or the cited regularity and adjunction theorems.
