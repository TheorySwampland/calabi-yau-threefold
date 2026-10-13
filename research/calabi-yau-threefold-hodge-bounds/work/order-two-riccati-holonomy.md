# Riccati reduction at order-two elliptic monodromy

## Result

In the order-two case left open by [Analytic flow in the isotrivial holonomy branch](isotrivial-holonomy-flow.md), actual strong saddle-node holonomy imposes more than abstract reversibility. It forces every Stokes transition to be a homography. The transverse saddle-node is therefore analytically orbitally equivalent to a Riccati saddle-node. It need not be analytically equivalent to its formal normal form.

There is also an exact alternative. Either the common formal holonomy generator converges, or every tangent-to-identity germ commuting with the strong meridian is an integer iterate of that meridian. In the second case the full surface holonomy is virtually cyclic, with an explicit finite-index bound. In particular, its elliptic fiber holonomy factors through an integral character of the fiber lattice.

The argument below is complete under its stated hypotheses and awaits independent review. It isolates the remaining dynamical obstruction; it does not settle its compatibility with the compact projective geometry of the research problem.

## Local statement

Let \(f\ne\mathrm{id}\) be the strong-separatrix holonomy of a germ of holomorphic saddle-node in \((\mathbf C^2,0)\). Write

\[
f(z)=z+a z^{k+1}+O(z^{k+2}),\qquad a\ne0,\quad k\ge1,
\]

and let \(V=\log f\) be its formal infinitesimal generator. Suppose that an analytic germ \(r\in\operatorname{Diff}(\mathbf C,0)\) satisfies

\[
r f r^{-1}=f^{-1}.
\tag{1}
\]

Then the following assertions hold.

* The formal residue \(\operatorname{Res}_0(dz/V)\) vanishes.
* Every Martinet–Ramis transition is a homography; the saddle-node is analytically orbitally equivalent to a Riccati saddle-node.
* Either \(V\) converges, or

    \[
    \{g\in\operatorname{Diff}(\mathbf C,0):g'(0)=1,\;gf=fg\}
    =\langle f\rangle.
    \tag{2}
    \]

Thus in the divergent case there is no analytic nonintegral time map \(\exp(tV)\), including no proper analytic tangent-to-identity root of \(f\).

## Stokes transition

Taking formal logarithms in (1) gives \(r_*V=-V\). For \(\alpha=dz/V\), this implies \(r^*\alpha=-\alpha\). Formal coordinate invariance of residue gives \(\operatorname{Res}\alpha=-\operatorname{Res}\alpha\), proving its vanishing. Equivalently, the saddle-node's formal residue parameter is zero.

Choose sectorial Fatou coordinates \(W_j\) for \(f\), normalized by

\[
W_j\circ f=W_j+1.
\]

The orbit coordinate is \(c_j=\exp(2\pi iW_j)\). There are \(k\) pairs of alternating Stokes transitions. Strong saddle-node holonomy has the special property that, on one side, the transitions are arbitrary tangent-to-identity germs at \(c=0\), whereas on the other side they have the form

\[
T_j(c)=c+A_j
\qquad\text{near }c=\infty.
\tag{3}
\]

This is the holonomy realization restriction in [Martinet–Ramis, Chapter V, Lemma 2.2.2, Proposition 2.3, and Remark 3.4, pp. 134–138](https://www.numdam.org/item/PMIHES_1982__55__63_0.pdf#page=73). The restriction concerns the orbit coordinate: (3) becomes \(u\mapsto u/(1+A_ju)\) in \(u=1/c\).

The reverser exchanges attracting and repelling sectors. In compatible Fatou coordinates it has the form

\[
W\longmapsto-W+B_j,
\qquad
c\longmapsto\frac{K_j}{c},\quad K_j\ne0.
\tag{4}
\]

Indeed, its formal action reverses the primitive of \(dz/V\), and the normalized sectorial conjugacies have that common asymptotic expansion. Equivalently, uniqueness of normalized sectorial Fatou coordinates gives the additive constant in (4).

Conjugating the transitions by (4), with inverses if the overlap orientation is reversed, exchanges the two families. Every zero-side transition is therefore a composition of inversions, scalings, and a translation, hence is a homography. Their tangent-to-identity normalization gives the form

\[
U_j(c)=\frac{c}{1+B_j'c}.
\tag{5}
\]

The homographic modulus is exactly the Riccati subspace of the saddle-node modulus: [Martinet–Ramis, Chapter VI, §2, Theorems 2.1 and 2.3, pp. 142–144](https://www.numdam.org/item/PMIHES_1982__55__63_0.pdf#page=81), constructs the Riccati realization. Its strong holonomy has the same modulus as \(f\); Chapter V, Corollary 3.3 then gives analytic orbital equivalence. The same implication is recorded explicitly in [Touzet, the proof following Proposition II.4.3, p. 828](https://www.numdam.org/item/10.5802/aif.1961.pdf#page=15): unramified homographic saddle-node cocycles give a Riccati equation.

If every \(A_j\) in (3) vanishes, (4) makes every zero-side transition a scaling. Since these transitions are tangent to the identity, all are the identity. The Fatou-coordinate derivatives therefore glue, and \(V\) converges. Consequently

\[
V\text{ divergent}\quad\Longrightarrow\quad A_j\ne0
\text{ for at least one }j.
\tag{6}
\]

Conversely, a nonzero \(A_j\) is a nontrivial horn transition and prevents analytic flow embeddability.

## Integral time obstruction

Let \(g\) be an analytic tangent-to-identity germ commuting with \(f\). Formal one-variable centralizer theory gives

\[
g=\exp(tV)\qquad\text{for a unique }t\in\mathbf C.
\tag{7}
\]

For completeness, \(\log g\) commutes with \(V\). Two nonzero commuting formal vector fields in one variable are constant multiples of one another, giving (7).

On each normalized Fatou sector, \(g\) acts as \(W_j\mapsto W_j+t\). This follows also from the Abel equation: its displacement is 1-periodic, and its asymptotic value along an attracting or repelling orbit is the common formal time \(t\), so the displacement is constant. On the orbit coordinate it consequently acts by

\[
c\longmapsto q c,\qquad q=\exp(2\pi it).
\]

It must commute with every horn transition. If \(A_j\ne0\) in (3), then

\[
q(c+A_j)=qc+A_j
\quad\Longrightarrow\quad q=1
\quad\Longrightarrow\quad t\in\mathbf Z.
\tag{8}
\]

Combining (6) and (8) proves (2). The denominator that can occur in a general parabolic centralizer disappears here because a nonzero saddle-node translation already supplies the first Fourier harmonic.

## Surface holonomy consequence

Return to the hypotheses of [the isotrivial holonomy note](isotrivial-holonomy-flow.md), with finite elliptic monodromy of order two and surviving elliptic fiber holonomy. Let \(f=h_s\) be the actual strong meridian of a transverse saddle-node, transported to the chosen transversal. Assume it centralizes fiber holonomy, as it does in the strong Kupka neighborhood used in the companion argument. The formal logarithm of \(f\) spans the common infinitesimal line, and an order-two base-monodromy lift reverses it. Thus (1) holds.

If \(\log f\) converges, the analytic flow reduction applies to this order-two case as well; the [weak algebraization argument](isotrivial-weak-algebraization.md) also applies when its remaining global hypotheses hold. If it diverges, (2) gives

\[
\rho(v)=f^{n(v)},\qquad
n:\pi_1(F)=\mathbf Z^2\longrightarrow\mathbf Z
\text{ a nonzero additive character}.
\tag{9}
\]

The kernel of \(n\) is a primitive rank-one subgroup, and the fiber image is infinite cyclic. The image can be a proper subgroup of \(\langle f\rangle\); surjectivity of \(n\) is not asserted.

Let \(H\) be the full surface holonomy group containing \(f\). Every element \(h\in H\) satisfies \(h_*V=\pm V\). Comparison of leading terms gives

\[
h'(0)^{-k}\in\{1,-1\},\qquad h'(0)\in\mu_{2k}.
\]

If \(h'(0)=1\), it centralizes \(f\), so (2) implies \(h\in\langle f\rangle\). Conversely every power of \(f\) has derivative one. Hence derivative induces an injection

\[
H/\langle f\rangle\hookrightarrow\mu_{2k},
\qquad
[H:\langle f\rangle]\le2k.
\tag{10}
\]

The quotient is cyclic, and the subgroup \(\langle f\rangle\) is normal because every element sends \(f\) to \(f\) or \(f^{-1}\). This proves virtual cyclicity, strengthening the earlier virtual-abelian conclusion. A single nonintegral analytic time relative to the strong meridian therefore excludes the divergent branch.

## Nontrivial reversible modulus

The exceptional branch really occurs for actual saddle-node strong holonomy. Consider the polynomial Riccati equation

\[
\omega_a=x^2\,dy-(y+ax-axy^2)\,dx=0,
\qquad a=\tfrac12.
\tag{11}
\]

At \((0,0)\), its vector field has eigenvalues \(0,1\) and strong separatrix \(x=0\). On the regular part \(x=0,\ y\in\mathbf C^*\), the map

\[
R(x,y)=(-x,1/y)
\]

satisfies the directly verifiable identity

\[
R^*\omega_a=-y^{-2}\omega_a.
\tag{12}
\]

It fixes the basepoint \((0,1)\), acts on the transversal \(y=1\) by \(r(x)=-x\), and changes the loop \(y=e^{2\pi it}\) to its inverse. The resulting actual strong holonomy \(f\) satisfies \(rfr^{-1}=f^{-1}\). Transport along the strong leaf identifies it with the local strong holonomy near the saddle-node at the origin; exchanging the singular endpoints \(y=0,\infty\) causes no gap in this argument.

For the larger family \(x^2dy-[y(1+\lambda x)+ax-bxy^2]dx\), [Martinet–Ramis, Chapter VI, §5.1 and equation (5.2.3), pp. 154–155](https://www.numdam.org/item/PMIHES_1982__55__63_0.pdf#page=93), computes the Stokes product. At \(\lambda=0\), it is

\[
\mu\nu=-4\sin^2(\pi\sqrt{ab}).
\]

With \(a=b=1/2\), this is \(-4\), so its modulus is nontrivial and \(\log f\) diverges. This verifies that the Möbius restriction does not force all Stokes constants to vanish.

The example is a transverse dynamical model. No compact rational genus-one separatrix, projective Calabi–Yau ambient variety, or nef nonabundant normal bundle is asserted for it.

## Remaining question

Order-two monodromy now leaves a specific alternative: either an analytic flow and the established weak-algebraization consequence, or a Riccati transverse saddle-node with nonzero Stokes data and virtually cyclic surface holonomy of the form (9)–(10). To exclude the latter one must use geometry beyond reversibility, for example a condition forcing a fiber period to be nonintegral relative to the strong meridian. Local projective structure has not been extended through the global compactification boundary, and no global rational-pullback or Hodge bound follows from this note alone.
