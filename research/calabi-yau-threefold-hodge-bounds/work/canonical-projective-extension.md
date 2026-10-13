# Canonical projective structure near an invariant surface

## Result

The divergent case in [Riccati reduction at order-two elliptic monodromy](order-two-riccati-holonomy.md) carries a unique meromorphic transverse projective structure. Its uniqueness follows from a Schwarzian argument and makes it invariant under the entire surface holonomy group. It therefore propagates along the regular embedded part of the invariant surface.

Under an additional, explicit boundary hypothesis, this structure extends to an analytic neighborhood of the whole compact surface. It is enough that the surface be smooth and embedded, that generic transverse singularities along its boundary be reduced, and that the surface not be a weak saddle-node separatrix. A logarithmic Bott connection on its normal line implies the last condition.

This is an extension to a neighborhood, not yet to the whole threefold. If a rational extension to the ambient projective manifold is obtained, its nontrivial Stokes data force a rational pullback from a Riccati foliation on a surface. Smooth embeddedness, reduced transverse singularities, and ambient rational extension are additional hypotheses; none is inferred merely from the rational normalization of a strong separatrix.

The deductions below are complete under their stated hypotheses and await independent review. A final obstruction shows why resolving only the chosen branch does not remove the reduced-slice hypothesis.

## Transverse uniqueness

For a locally univalent developing map \(D(z)\), write its Schwarzian derivative as

\[
\mathscr S(D)=\frac{D'''}{D'}-\frac32\left(\frac{D''}{D'}\right)^2.
\]

A meromorphic transverse projective connection on a disk is represented by a meromorphic germ \(s(z)\), with developing maps satisfying \(\mathscr S(D)=s\). Multivalued developing maps are allowed, with projective monodromy. Pullback by an analytic germ \(h\) is

\[
h^*s=(s\circ h)(h')^2+\mathscr S(h).
\tag{1}
\]

Thus the difference of two projective connections is a meromorphic quadratic differential.

**Lemma.** Let \(f\ne\mathrm{id}\) be tangent to the identity and suppose \(V=\log f\) diverges. Then at most one meromorphic projective connection at \(z=0\) is invariant under \(f\).

Suppose \(s_1,s_2\) are invariant and put \(q=s_1-s_2\). Equation (1) gives

\[
q(f(z))f'(z)^2=q(z).
\tag{2}
\]

Work temporarily with formal Laurent series. Since \(f=\exp V\), (2) implies vanishing of the Lie derivative of \(q(z)dz^2\). This passage is legitimate because the Lie derivative raises Laurent order and \((\exp L_V-1)/L_V\) is an invertible formal operator. Writing \(V=v(z)\partial_z\), we obtain

\[
v q'+2v'q=0,
\qquad
qv^2=C\in\mathbf C.
\tag{3}
\]

If \(q\ne0\), then \(C\ne0\). If \(v\) has order \(k+1\), (3) makes \(q\) have order \(-2k-2\). Its leading power is even, and a meromorphic square root of its analytic unit exists. Therefore

\[
v=\sqrt{C/q}
\]

is convergent, contradicting the hypothesis. Hence \(q=0\), proving uniqueness.

The meromorphic-at-zero condition matters. No uniqueness among arbitrary projective structures on a punctured disk is asserted.

## Existence and transport

Assume that \(f\) is the divergent actual strong saddle-node holonomy from the order-two note, and that the surface holonomy group \(H\) normalizes \(\langle f\rangle\), sending \(f\) to \(f\) or \(f^{-1}\). The Riccati realization there supplies a meromorphic transverse projective connection \(s\) invariant under \(f\).

Here meromorphicity includes the transverse origin. A Riccati equation comes from a meromorphic rank-two connection; restrict its projective structure to a transverse disk through a regular point of the strong separatrix. The developing function is a ratio of solutions of a scalar second-order equation with meromorphic coefficients, so its Schwarzian is meromorphic at the origin. The analytic orbital equivalence used in the Riccati realization preserves this property.

For \(h\in H\), the connection \(h^*s\) is again invariant under \(f\), because \(hfh^{-1}=f^{\pm1}\). The lemma gives

\[
h^*s=s\qquad(h\in H).
\tag{4}
\]

Let \(S^\circ\) be a connected smooth embedded invariant surface on which the foliation is regular. Transport \(s\) between local transversals along paths in \(S^\circ\). Different paths differ by holonomy, so (4) proves that the transported germs agree. Flow boxes then give a meromorphic transverse projective structure as a germ of neighborhood of \(S^\circ\), with a possible pole along \(S^\circ\). After shrinking local transverse radii, the germs are represented on an open neighborhood of \(S^\circ\). Embeddedness and local closedness are used here; a normalization map with unidentified branches is insufficient.

One can express this gluing without choosing a global developing map. Choose rational preprojective data \((\omega_0,\omega_1)\) on the ambient projective manifold, with \(\omega_0\) defining the foliation and

\[
d\omega_0=\omega_0\wedge\omega_1.
\]

A projective structure then has a unique representative \(\omega_2\), relative to this fixed pair, satisfying

\[
d\omega_1=2\omega_0\wedge\omega_2,
\qquad
d\omega_2=\omega_1\wedge\omega_2.
\tag{5}
\]

This normalization and its change-of-triple formulas are given in [Claudon–Loray–Pereira–Touzet, Appendix A, equation (A.2), preprint p. 44](https://arxiv.org/pdf/1512.06623#page=44). Thus \(\omega_2\) is a single meromorphic one-form on the neighborhood just constructed.

## Boundary proposition

**Proposition.** Let \(X\) be a smooth projective threefold, \(\mathcal F\) a codimension-one foliation, and \(S\subset X\) a smooth connected compact embedded invariant surface. Suppose that:

* There are a reduced curve \(B\subset S\) and a finite set \(Z\subset S\) such that \(\mathcal F\) is regular on \(S^\circ=S\setminus(B\cup Z)\).
* The holonomy of \(S^\circ\) contains a divergent actual strong saddle-node germ \(f\), and normalizes \(\langle f\rangle\) by \(f\mapsto f^{\pm1}\).
* Outside finitely many points of \(B\), either \(\mathcal F\) is regular, or a smooth surface slice transverse to the boundary curve cuts \(\operatorname{Sing}(\mathcal F)\) in an isolated point and has a reduced singular foliation. In the saddle-node case, its branch cut out by \(S\) is the strong separatrix.

Then the canonical projective structure extends meromorphically to an analytic neighborhood of all of \(S\). Relative to any fixed rational preprojective pair, its coefficient \(\omega_2\) extends meromorphically there.

Here “reduced” means either a nondegenerate singularity whose eigenvalue ratio is not a positive rational number, or a saddle-node. No reduction-of-singularities theorem for this threefold is being asserted.

### Infinite boundary holonomy

First work on a transverse surface slice. Let \(\Lambda\) be the branch of \(S\) through its reduced singularity, and \(h\) its meridian holonomy. The group calculation from the order-two note gives

\[
H/\langle f\rangle\hookrightarrow\mu_{2k},
\qquad
f(z)=z+a z^{k+1}+\cdots.
\tag{6}
\]

In particular, every multiplier in \(H\) is a root of unity. If \(h\) has infinite order, some positive power is \(h^q=f^n\) with \(n\ne0\). Its formal logarithm is divergent.

The transported structure gives a meromorphic projective triple near \(\Lambda\setminus\{0\}\). [Camacho–Scárdua, Remark 2(ii), preprint pp. 12–13](https://arxiv.org/pdf/1010.1315#page=12), explains that Touzet's local Riccati realization requires only such a neighborhood of a classifying separatrix: either separatrix for a resonant nondegenerate singularity, and the strong separatrix for a saddle-node. It produces a meromorphic projective structure on a whole neighborhood of the singularity.

This existence statement alone would not identify the produced structure with the one being transported. Both restrict to \(h\)-invariant meromorphic projective connections on a regular transversal. Their difference is invariant under \(h^q=f^n\), so the uniqueness lemma makes them equal. Flow-box continuation then identifies the structures on their overlap. This proves extension of the specified structure, not merely existence of some local structure.

### Finite boundary holonomy

Suppose instead that \(h\) has finite order. A strong saddle-node meridian is nontrivial parabolic and has infinite order, so this case is a reduced nondegenerate singularity. Its finite multiplier forces a negative rational eigenvalue ratio. Periodic holonomy analytically linearizes this resonant saddle, by the classifying-holonomy theorem recalled in the preceding source. In suitable analytic coordinates it has a primitive holomorphic first integral

\[
u=x^p y^q,\qquad p,q\in\mathbf Z_{>0},\quad\gcd(p,q)=1,
\qquad \Lambda=\{y=0\}.
\tag{7}
\]

Choose a transversal and coordinate \(t\) with \(u=t^q\). Its holonomy is generated by \(t\mapsto\zeta t\), with \(\zeta\) a primitive \(q\)-th root of unity. Let \(s(t)\) be the meromorphic projective connection already specified on that transversal. Its invariance gives \(s(\zeta t)\zeta^2=s(t)\). Therefore

\[
A(t^q):=
\frac{s(t)-\mathscr S(t^q)}{q^2t^{2q-2}}
\tag{8}
\]

is invariant under \(t\mapsto\zeta t\). Its Laurent series is a meromorphic germ in \(t^q\), so \(A(u)\) is meromorphic at \(u=0\).

Pull back the projective connection \(A(u)\) by the holomorphic first integral (7). The Schwarzian chain rule and (8) identify it with the specified transverse structure. The resulting projective triple is meromorphic across the singularity. Possible critical points of \(u\) are allowed in a meromorphic triple. Positivity of both exponents in (7) is essential: this argument does not replace a reduced saddle by a dicritical meromorphic-first-integral model.

### Ambient extension

At a generic boundary point, the projective structure now exists on a full transverse surface slice. [Claudon–Loray–Pereira–Touzet, Lemma A.2, preprint p. 45](https://arxiv.org/pdf/1512.06623#page=45), extends it uniquely to the ambient germ when the slice is not invariant and cuts the singular set in codimension two. Those are exactly the slice hypotheses in the proposition. At regular points, their Lemma A.1 gives the same conclusion.

These extensions agree with the existing structure near \(S^\circ\), and hence glue. They give a meromorphic \(\omega_2\) on a neighborhood of \(S\setminus Z'\) for a finite set \(Z'\).

To fill a point \(p\in Z'\), use smoothness of \(S\) to choose coordinates \((x_1,x_2,z)\) with \(S=\{z=0\}\). A compact Hartogs figure in the punctured \((x_1,x_2)\)-bidisk is contained in the established neighborhood. Compactness gives a uniform small \(z\)-disk over that figure. Meromorphic Hartogs extension, with \(z\) as a parameter, extends the coefficients of \(\omega_2\) to a neighborhood of \(p\). Equations (5) continue by the identity principle. Repeating at the finite exceptional set proves the proposition.

This final Hartogs argument uses a figure inside the two-dimensional smooth surface after extension over its boundary curves. It does not claim that an arbitrary narrowing neighborhood of a punctured separatrix already contains a punctured ambient neighborhood.

## Bott pole criterion

The no-weak-branch hypothesis in the proposition follows from a logarithmic Bott connection on \(N_{S/X}\), provided the generic transverse singularities are reduced.

Indeed, along the weak separatrix of a saddle-node, choose coordinates with \(S\) cut out on the transverse slice by \(y=0\). A vector field defining that slice foliation has the form

\[
a(x)\partial_x+y b(x,y)\partial_y,
\qquad
\operatorname{ord}_0a=k+1\ge2,
\qquad b(0,0)\ne0.
\]

Its normal variational equation is

\[
\frac{dy}{y}=\frac{b(x,0)}{a(x)}\,dx.
\tag{9}
\]

Thus its Bott connection has a pole of order \(k+1\), and a meromorphic change of line-bundle frame adds only a logarithmic derivative. The irregular part cannot be removed. Consequently a Bott connection having at most simple poles along the boundary excludes a weak saddle-node branch there.

Finite meridian holonomy by itself does not give this conclusion. For \(x^2\partial_x+y\partial_y\), the weak branch \(y=0\) has identity holonomy but double-pole Bott form \(dx/x^2\). Transport from \(x=x_0\) uses the first integral

\[
t=y\exp(1/x-1/x_0).
\]

If a transverse Schwarzian has leading term \(b t^{-2k-2}\), its coefficient in the \(y\)-coordinate has leading term

\[
b\exp\bigl(-2k(1/x-1/x_0)\bigr)y^{-2k-2},
\]

which has essential growth at \(x=0\). This explains the specific extension failure that the logarithmic Bott hypothesis prevents.

## Resolution limitation

It is tempting to replace the reduced-slice hypothesis by finite separatrix holonomy and a logarithmic Bott connection. Blowing up along that branch preserves regular singularity of its Bott connection, since the normal-frame correction is a logarithmic derivative. At the final point of the strict transform, a weak saddle-node is then excluded; finite holonomy also excludes a strong saddle-node. Nevertheless, extension at that one point is not extension along the entire exceptional divisor.

There is an explicit obstruction for an arbitrary planar germ. Consider the radial foliation

\[
x\partial_x+y\partial_y,
\qquad \Lambda=\{y=0\}.
\tag{10}
\]

Its separatrix holonomy is the identity and its Bott form is \(dx/x\). In a tube of \(\Lambda\setminus\{0\}\), the transverse first integral is \(t=y/x\). Any meromorphic germ \(s(t)\) specifies a meromorphic transverse projective structure there.

If that structure extends meromorphically over the origin, blow up the origin. The lifted radial foliation is regular and transverse to the full exceptional curve \(E\simeq\mathbf P^1\). The projective structure induces a meromorphic projective connection on \(E\), so its Schwarzian coefficient in the affine coordinate \(t\) must be rational. Thus any nonrational meromorphic germ \(s(t)\) obstructs extension of the specified structure.

This obstruction can use the canonical nonflow structure relevant here. For the symmetric Riccati equation with \(a=1/2\) in the [order-two note](order-two-riccati-holonomy.md), a meromorphic linear system is

\[
Y'=\begin{pmatrix}
1/(2t^2)&1/(2t)\\
1/(2t)&-1/(2t^2)
\end{pmatrix}Y.
\]

The difference \(w=Y_1-Y_2\) satisfies

\[
w''+\frac2t w'+\left(\frac1{4t^2}-\frac1{4t^4}\right)w=0.
\]

On the Riccati section \(y=1\), a developing map is a ratio of two independent such solutions, up to a homography. Its Schwarzian is therefore

\[
s_0(t)=-\frac1{2t^4}+\frac1{2t^2}.
\tag{11}
\]

The underlying strong holonomy has divergent logarithm by its nonzero Stokes product, so (11) is its unique meromorphic projective connection. Change transverse coordinate by \(\phi(t)=e^t-1\). The conjugated strong holonomy is still an actual divergent saddle-node holonomy, with canonical connection

\[
s(t)=e^{2t}s_0(e^t-1)-\frac12.
\tag{12}
\]

This function has a fourth-order pole at every \(t=2\pi i n\), \(n\in\mathbf Z\), and is not rational. Using (12) as the transverse structure in (10) gives identity boundary holonomy and logarithmic Bott connection, while the specified canonical projective structure does not extend over the origin.

The radial singularity is dicritical, so this is not a counterexample within the original nondicritical Calabi–Yau setting. It disproves the unrestricted planar extension shortcut and identifies what its proof omits: compatibility over the whole resolution divisor, rather than just the point reached by one branch. No extension theorem for an arbitrary nonreduced nondicritical boundary is proved here.

## Conditional global consequence

Suppose the canonical structure extends further as a rational transverse projective structure on all of \(X\). Its projective rank-two connection restricts near the original strong saddle-node to the canonical Riccati structure, by uniqueness. In particular, it has an irregular singularity with nontrivial Stokes data: the divergent strong holonomy in the companion note has a nonzero translation Stokes parameter. The restriction to a regular transversal of the strong surface records those same Riccati Stokes transitions.

[Loray–Pereira–Touzet, Theorem E and the paragraph immediately following it, preprint p. 6](https://arxiv.org/pdf/1402.1382#page=6), states that a flat meromorphic rank-two connection on a projective manifold with nontrivial Stokes projectively factors through a curve. Applying this to the rational projective connection gives a Riccati foliation over a curve. The section defining \(\mathcal F\) then gives a rational map from \(X\) to its ruled surface, pulling that Riccati foliation back to \(\mathcal F\).

This step is conditional on rational extension over the whole ambient variety. The cited theorem begins with a global meromorphic connection; it cannot be applied merely to the connection on a neighborhood of \(S\).

## Scope of the extension source

The standard extension statements leave distinct requirements.

* The separatrix-tube argument above uses local Riccati realization and the new uniqueness lemma. It does not assume the tube is a fundamental domain. Camacho–Scárdua's Theorem 2 instead starts on the full complement of the separatrices and requires extension to a fundamental domain, including a strong-separatrix annulus at a saddle-node.
* [Loray–Pereira, Proposition 2.4](https://w3.impa.br/~jvp/minimal5.pdf) extends an equivalence between two structures already meromorphic across a divisor. It does not supply existence from a tube.
* The global conclusion in [Claudon–Loray–Pereira–Touzet, Corollary A.3](https://arxiv.org/pdf/1512.06623#page=45) uses a general hyperplane section. An invariant rational surface is not such a section.

For the Calabi–Yau route, the regular embedded locus therefore has a canonical projective structure already. In the smooth relatively minimal setting, [Bott connection on the pencil base](isotrivial-bott-descent.md) supplies logarithmic Bott poles at the minimal order-two boundary cost. It also shows that the multiplicity-two central components of the \(I_0^*\) fibers have nonreduced generic transverse type, under its stated slice condition. Thus the reduced-boundary proposition above does not by itself cover that residual case.

Extending through such a nonreduced boundary requires compatibility over its full resolution divisor. An immersed or nonnormal boundary additionally needs branch compatibility. Even after obtaining a full compact-surface neighborhood, the passage to a rational structure on the threefold remains unproved.
