# Cubic persistence when the first-order detecting image vanishes

Date: 2026-10-16. Status: complete finite source map and zero-image calculation for the zero-head tangent problem. Every homogeneous global deformation through parameter order three whose first-order tangent image lies in the kernel of the seven-dimensional detecting-head map carries the retained degree-23 union. The head-active part of the unrestricted cubic problem remains outside this result.

The head-active problem is resolved by an [explicit Artin cubic departure](flag-coupled-union-cubic-departure.md). It uses a nonzero \(\kappa_A\) component and therefore does not contradict the zero-head persistence theorem proved here.

## Result

Let \(R,J,N\) be the integrated ring and retained union, and let \(T^1\) be the homogeneous global quotient tangent space. The [accepted detecting-head map](flag-coupled-quadratic-union-persistence.md) has seven-dimensional image. Denote its kernel by \(K\subset T^1\), a subspace of codimension seven.

Let \(D\) be a local Artin \(\mathbf Q\)-algebra with \(\mathfrak m_D^4=0\), and let \(\mathscr R/D\) be a flat homogeneous deformation in the standard embedded problem. Suppose its first-order tangent map has image in \(K\). Then the quotient \(N=R/J\) lifts uniquely to a flat quotient of \(\mathscr R\), defined by a moving linear ideal. No residual-torus action on \(D\) is required.

The proof uses a fixed linear choice of tangent representatives. It does not assert that the raw cubic expression vanishes for every representative before ambient normalization, and it does not assert that arbitrary formal families with the same first derivative preserve the union at all later orders.

## Source map

Retain the notation and sign convention of the [cubic source formula](flag-coupled-union-cubic-source.md). Let \(U_J\) be the space of quadratic tail corrections preserving \(J\), let \(H\) extract the two tails on \(xz_1,xz_{18}\), and put

\[
U_0=U_J\cap\ker H,\qquad
Z_0=\ker(d|_{U_0}).
\]

Let \(D_0\subset Z_0\) be the image of ambient linear derivations which preserve \(J\) and whose combined values on both detecting heads vanish. The word “combined” matters: a linear combination of derivations can have zero heads even when its individual summands do not.

For a second-order detecting-head correction \(b_H\), define

\[
G(b_H)=z_1(b_H)_{xz_{18}}-z_{18}(b_H)_{xz_1}.
\]

The allowed head space is \(W_J=J_2\oplus J_2\), of dimension 424. The finite linear map studied here is

\[
\Phi:U_0\longrightarrow\operatorname{Hom}(W_J,Q_0),
\qquad
\Phi(a_0)(b_H)=P\mathcal N_1(a_0)G(b_H).
\tag{1}
\]

Its inputs \(b_H\) are arbitrary \(J\)-preserving quadratic head values. They are not assumed to be realizable second-order companions; allowing all of them makes the vanishing conclusion stronger once the first-order representative has been normalized.

The calculation proves

\[
\boxed{\ \Phi(Z_0)/\Phi(D_0)=0.\ }
\tag{2}
\]

This is an image statement with the correct constrained gauge group. It is not obtained by quotienting by all ambient derivations, which could destroy either \(J\)-preservation or the zero-head condition.

## Finite reduction

For each of the 424 head slots, the [source-map certificate](flag-coupled-union-zero-head-source-calculation.py) centrally reduces its cubic polynomial \(G(b_H)\). Differentiating the recorded reduction steps gives all coefficient functionals of \(a_0\) in (1). Generators \(xz_1,xz_{18}\) are omitted because \(a_0\) has zero heads, and tails violating \(J\)-preservation are omitted.

| Quantity | Count |
| --- | ---: |
| Possible second-order head slots | 424 |
| Head slots with a nonzero raw source functional | 146 |
| Scalar source functionals | 221 |
| First-order coefficient slots occurring | 153 |
| First-order characters occurring | 113 |
| Sum of raw functional ranks over characters | 149 |

All 113 first-order characters have \(E\)-degree zero. Every other character is absent from the raw map (1), independently of tangent compatibility. Thus a global tangent enumeration is unnecessary.

The 113 corresponding full character systems have 16847 coefficient slots in total, at most 466 in one system. The accepted cache inventory is:

| Existing information | Character count | Full coefficient count |
| --- | ---: | ---: |
| Global \(T^1=0\) | 12 | 1295 |
| Full quotient basis already available | 1 | 382 |
| New source-image systems required | 100 | 15170 |

The cached positive character is \((1,0,-1,-1,1)\), with its two core-beta representatives. A cached global \(T^1=0\) character contributes zero to (2): a tangent preserving \(J\) is induced by a \(J\)-preserving derivation, and its zero-head condition then places it in \(D_0\). Here the already established injectivity of the outgoing-translation map, equivalently \(\operatorname{Hom}_R(J,N)=0\), removes an outgoing translation with zero projected motion.

## Constrained image calculation

For each new character, the [image certificate](flag-coupled-union-zero-head-image-calculation.py) solves the global linear compatibility equations with unknowns restricted to \(U_0\). Separately it forms the ambient derivations preserving \(J\), projects them to the two heads, and takes the kernel of that projection by elimination while retaining the full derivative vectors. This produces \(D_0\), including cancellations among derivations.

It then projects \(Z_0\) and \(D_0\) through the explicit coefficient map (1). All 113 quotient images are zero. No nonzero source-image representative remains.

The only positive quotient spaces \(Z_0/D_0\) among these source-supported characters are

\[
(k,0,-k,-1,1),\qquad 1\le k\le15,
\]

each of dimension two. Thus 30 full representatives were exported, all preserving \(J\), with both detecting heads zero and all 221 source functionals zero. This is a statement about the 113 source-supported characters; it is not a claim that the entire kernel \(K\) has dimension 30.

The exported basis reused the cached \(k=1\) representatives and solved only the 14 remaining positive spaces for their full vectors. The other 98 characters were skipped using the saved kernel dimensions and ambient gauge ranks. The basis therefore supports later feature projections without repeating those compatibility solves.

## Fixed section and cubic consequence

The earlier simultaneous-normalization lemma identifies the quotient of \(Z_0\) by \(D_0\) with \(K\). Equation (2) permits a linear representative section

\[
\sigma:K\longrightarrow Z_0,\qquad
\Phi\circ\sigma=0.
\tag{3}
\]

Indeed, subtract from each zero-head representative a \(D_0\)-vector with the same source image. Both constraints remain satisfied. Choices may be made characterwise, but the resulting linear identity can be specialized over any Artin base.

Normalize the first-order part \(a\) of the given deformation into \(\sigma(K)\). The accepted unrestricted second-order result supplies the union through order two; straighten that moving ideal by an order-two ambient coordinate change. This does not change \(a\), and the second-order companion \(b\) now preserves \(J\).

The cubic normalized source is

\[
P\mathcal N_2(a,a)G(a)
+P\mathcal N_1(a)G(b)
+P\mathcal N_1(b)G(a).
\tag{4}
\]

Both detecting heads of \(a\) vanish, so \(G(a)=0\), eliminating the first and third terms. The middle term is \(\Phi(a)(H(b))\), which vanishes by (3) for every \(J\)-preserving companion. Thus all three cubic departure coordinates vanish. The remaining projected correction is a linear motion of the ideal, and the retained standard monomials give the flat quotient with the Hilbert function of \(N\).

This proves the result for every actual flat ambient deformation with \(\mathfrak m_D^4=0\) and first-order image in \(K\). It does not assert liftability of arbitrary tangent combinations. It also leaves the cubic forms involving one of the seven head-active tangent directions unresolved.

## Reproduction and retained output

The main stages are

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-zero-head-source-calculation.py
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-zero-head-image-calculation.py --cache-only
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-zero-head-image-calculation.py
~~~

The optional full-basis export uses the already saved dimensions:

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-zero-head-image-calculation.py --basis-plan-only
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-zero-head-image-calculation.py --basis-export
~~~

All records are retained under <code>temp/section-ring/</code>:

* <code>coupled-union-zero-head-source.json</code>: the 221 sparse functionals and 113-character support.
* <code>coupled-union-zero-head-cache.json</code>: accepted cache provenance.
* <code>coupled-union-zero-head-image.json</code>: the constrained source-image calculation.
* <code>coupled-union-zero-head-basis-plan.json</code>: saved quotient dimensions and the 15 positive characters.
* <code>coupled-union-zero-head-basis.json</code>: 30 normalized full representatives.

The raw source stage completed in under one second, the 100 new image systems in about seven seconds, and the 14-space basis export in about four seconds. The cache inventory and basis plan were first executed as separate small metadata/gauge routines and then promoted to the corresponding command modes without repeating the calculations. No old support scan or S-pair family was rerun.

## Remaining cubic coefficient features

The subsequent unrestricted source calculation leaves 70 unresolved coefficient features in 48 characters after substituting the seven head representatives and the 30 saved zero-head representatives. The [targeted feature certificate](flag-coupled-union-cubic-feature-calculation.py) solves precisely these 48 global character systems, with 3743 coefficient slots in total. It retains only tangents preserving \(J\), with zero detecting heads and \(\Phi=0\), and imposes the same conditions on ambient coordinate gauges. It then projects to the complete 70-feature space and quotients its gauge image while retaining full lifts.

Only two quotient feature images survive, each one-dimensional:

| Character | Full normalized kernel dimension | Gauge feature rank | Quotient feature dimension |
| --- | ---: | ---: | ---: |
| \((-18,0,17,1,0)\) | 10 | 3 | 1 |
| \((16,0,-16,-1,1)\) | 2 | 0 | 1 |

The remaining 46 normalized kernels are zero. These are feature-image dimensions, not a claim that the corresponding complete tangent quotients have dimension one.

Write \(\eta\) for the exported representative of the first character. Its nonzero tails are

\[
ac\longmapsto 2uz_1,\qquad
z_0z_j\longmapsto z_{\lfloor j/2\rfloor}z_{\lceil j/2\rceil},\quad 2\le j\le18.
\]

The second character is represented by \(z_1z_j\mapsto Az_{j-1}\) for \(3\le j\le18\). Substitution into the remaining 57 cubic monomials cancels its contribution and gives the normalized source

\[
(U_{3,A},U_{3,B},U_{3,C})=(0,\kappa_A\eta\beta_A,0),
\]

where \(\beta_A\) is the saved character-\((1,0,-1,-1,1)\) representative \(z_iz_{18}\mapsto Az_{i+1}\), \(1\le i\le16\). This is a representative of the cubic source before reduction by the ambient quadratic base ideal. It does not establish an actual cubic departure: the compatibility of the three directions and membership in the linear multiples of that quadratic ideal remain separate questions.

The certificate preserves every original feature ID in <code>temp/section-ring/coupled-union-cubic-feature-image.json</code>, gives its exact linear substitution, and exports both full surviving representatives. The substituted polynomial is <code>coupled-union-cubic-feature-remainder.json</code>. The 48 systems and gauge identities completed in about two seconds; the polynomial substitution was checked separately and then incorporated into the executable without repeating the solves. Reproduction takes the pruned source record as its explicit input:

~~~sh
uv run --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-cubic-feature-calculation.py <pruned-support.json>
~~~
