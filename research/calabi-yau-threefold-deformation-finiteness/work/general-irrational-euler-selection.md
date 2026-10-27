# Euler selection along an irrational nef ray

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: a vanishing and Euler-characteristic criterion for integral approximants to a real nef class, and a rank-two selection-or-contraction consequence. These are new deductions awaiting independent review. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: [growing symmetric differentials](general-symmetric-euler-selection.md) remove the rational-rank restriction. Under ample restriction and nonzero Euler characteristic, the whole minimal rational envelope is spanned by rational nef classes. The [geometric Euler-zero continuation](general-euler-zero-geometry.md) gives separate criteria using a regular line foliation or a smooth Chern-zero prime.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(\alpha\) be nef of numerical dimension two with \(c_2(X)\alpha=0\). Let \(W\) be its minimal rational linear envelope. Suppose

\[
\dim W=2,\qquad \alpha^2W=0.
\tag{1}
\]

**Theorem.** If \(c_3(X)\ne0\) and \(\alpha\) restricts to an ample real class on some smooth ample divisor, then \(W\) contains a nonzero rational nef Chern-zero class. That class has cube zero and gives a fibration under the accepted semiampleness input.

The ample-restriction hypothesis holds if \(\alpha\)-null curves do not cover \(X\) and there is no prime divisor \(E\) with \(\alpha|_E\equiv0\). This assertion concerns real nef classes and does not presume that integral approximants to \(\alpha\) are nef.

Combining the theorem with [the proportional-square selector](general-proportional-square-selection.md) gives a useful consequence. In addition to (1), assume that \(c_2(X)\ne0\), there is no negative-Chern prime, and \(c_3(X)\ne0\). Then either \(X\) has a nonzero rational nef cubic-zero class, or there is an attained \(\alpha\)-trivial crepant divisorial contraction after at most three \(\alpha\)-trivial flops. The latter target can be canonical rather than smooth.

Thus the rank-two proportional-square branch with nonzero Euler characteristic reaches a fibration or an actual canonical reduction. The Euler-zero branch and continuation on that target remain open.

## Twisted differential and pseudoeffectivity

**Lemma.** On a smooth projective variety with numerically trivial canonical class, if

\[
H^0(X,\Omega_X^q\otimes L)\ne0,\qquad 1\le q<\dim X,
\tag{2}
\]

then the numerical class of the line bundle \(L\) is pseudoeffective.

The input is [Campana–Păun, *Foliations with positive slopes and birational stability of orbifold cotangent bundles*, Theorem 1.3, pp. 3–4](https://arxiv.org/pdf/1508.02456#page=3): the determinant of a torsion-free quotient of a cotangent tensor power is pseudoeffective when the canonical class is pseudoeffective.

To apply it, saturate the line subsheaf supplied by (2). On the smooth variety its saturation is a line bundle \(\mathcal O_X(-L+B)\), for an effective divisor \(B\). The torsion-free quotient \(Q\) of \(\Omega_X^q\) has

\[
c_1(Q)=c_1(L)-[B],
\tag{3}
\]

because \(c_1(\Omega_X^q)\equiv0\). The exterior-power projection makes \(Q\) a quotient of \((\Omega_X^1)^{\otimes q}\). Its determinant is pseudoeffective by the cited theorem. Adding the effective class \(B\) proves the lemma.

In particular, if

\[
W_{\mathbb Q}\cap\overline{\operatorname{Eff}}(X)=\{0\},
\tag{4}
\]

then every line bundle of nonzero numerical class in \(W\) has no twisted one-forms or two-forms. No simply connectedness assumption is used.

## Vanishing for an approximation with bounded error

The following adaptation of the hyperplane argument is the main new cohomological step. The published integer-ray version is [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, Lemma 3.2 and Theorem 1.7](https://arxiv.org/html/2010.12233#S3). Here the integral approximants need not be nef and need not be multiples of one line bundle.

**Lemma.** Let \(\alpha\) be a nef real class on a smooth projective threefold. Suppose there is a smooth ample divisor \(S\) with \(\alpha|_S\) ample. Let \(L_j\) be line bundles with

\[
[L_j]=t_j\alpha+\delta_j,\qquad
t_j\longrightarrow+\infty,
\tag{5}
\]

where the errors \(\delta_j\) stay in a fixed bounded subset of \(N^1(X)_{\mathbb R}\). For every fixed vector bundle \(\mathcal F\), one has

\[
H^i(X,\mathcal F\otimes L_j)=0
\quad(i\ge2,\ j\gg0).
\tag{6}
\]

**Proof.** Write \(H=[S]\). Choose an integer \(b>0\) so large that \(bH+\delta_j\) is ample for all \(j\). Then the integral classes

\[
N_j=[L_j]+bH=t_j\alpha+(bH+\delta_j)
\]

are nef. Fujita vanishing for \(\mathcal F\) and \(H\) gives a fixed integer \(k>0\) such that

\[
H^i(X,\mathcal F\otimes L_j((b+k)S))=0
\quad(i>0,\ \text{all }j).
\tag{7}
\]

Set \(G=(b+k)S\), viewed as a fixed possibly nonreduced effective Cartier divisor. There is no need to choose a new smooth hyperplane. On the reduction \(S\), the ample class \(t_j\alpha|_S\) eventually dominates both the bounded error and any fixed ample twist. Consequently \(L_j|_G-rH|_G\) is nef for every fixed \(r\) and all large \(j\). Nefness is tested on curves and is unchanged by nilpotent thickening.

Apply Fujita vanishing on the projective scheme \(G\) to the fixed coherent sheaf \(\mathcal F|_G\otimes\mathcal O_G(G)\). It gives

\[
H^i(G,\mathcal F|_G\otimes L_j|_G\otimes\mathcal O_G(G))=0
\quad(i>0,\ j\gg0).
\tag{8}
\]

The exact sequence obtained by restriction to the Cartier divisor \(G\), together with (7)–(8), proves (6). This argument uses bounded error, not nefness of \(L_j\). \(\square\)

## Euler constraint and rank-two selection

Assume (4) and the ample-restriction hypothesis. Choose integral classes in \(W\) by ordinary lattice rounding:

\[
L_j=t_j\alpha+\delta_j,\qquad
\delta_j\in W\ \text{bounded},\qquad t_j\to+\infty.
\tag{9}
\]

They are nonzero for large \(j\). Rationality of the Chern functional and minimality of \(W\) give \(c_2(X)|_W=0\). The first lemma makes \(H^0(X,\Omega_X^q\otimes L_j)=0\) for \(q=1,2\); the vanishing lemma removes all cohomology in degrees at least two. Thus

\[
\chi(X,\Omega_X^q\otimes L_j)
=-h^1(X,\Omega_X^q\otimes L_j)\le0.
\tag{10}
\]

Calabi–Yau Riemann–Roch gives, for an arbitrary line bundle \(L\),

\[
\begin{aligned}
\chi(X,\Omega_X^1\otimes L)
&=\frac{L^3}{2}-\frac34c_2(X)L-\frac12c_3(X),\\
\chi(X,\Omega_X^2\otimes L)
&=\frac{L^3}{2}-\frac34c_2(X)L+\frac12c_3(X).
\end{aligned}
\tag{11}
\]

Therefore every sufficiently large approximant in (9) satisfies

\[
L_j^3\le-|c_3(X)|.
\tag{12}
\]

This is a general necessary cubic bound under (4) and ample restriction; it does not require \(\dim W=2\).

In the rank-two tangent case (1), the [binary-cubic argument](general-tangent-cubic-selection.md#rank-two-boundary) gives \(w^3=0\) for every \(w\in W\). Equation (12) then forces \(c_3(X)=0\). If \(c_3(X)\ne0\), assumption (4) is false. There is a nonzero rational pseudoeffective class in \(W\), and [rank-two pseudoeffective selection](general-rank-two-null-selection.md#one-rational-pseudoeffective-direction) gives a rational nef Chern-zero class there. Its cube is zero by the same binary cubic. Accepted semiampleness supplies the claimed fibration.

The argument does not replace a real nef class by a fictitious nef integral approximation. The approximants can lie outside the pseudoeffective cone; that is precisely what supplies the vanishing in degree zero.

## When a general ample section suffices

**Lemma.** Let \(\alpha\) be nef of numerical dimension two on a smooth projective threefold. Suppose no family of \(\alpha\)-null curves covers \(X\), and no prime \(E\) satisfies \(\alpha|_E\equiv0\). Then \(\alpha|_S\) is ample for a very general smooth member of any very ample linear system.

**Proof.** Fix a very ample \(H\). The restriction to a smooth \(S\in|H|\) is big and nef, since \(\alpha^2H>0\). If it is not ample, it has an actual null curve. For completeness, this surface assertion follows from a Kodaira decomposition \(L=A+B\) of a big nef class: if all curves have positive \(L\)-degree, a sufficiently small subtraction of \(A\) remains nef, because only the finitely many components of \(B\) need separate checking. Hence \(L\) is ample.

The Hilbert scheme has countably many components. If nonampleness occurs for very general \(S\), one family \(T\) of distinct integral \(\alpha\)-null curves has incidence with \(|H|\) dominating that linear system. Containment of a fixed integral curve in a hyperplane imposes at least two linear conditions, by very ampleness. Hence \(\dim T\ge2\).

The curves do not cover \(X\), by hypothesis, so a subfamily of dimension at least two covers one prime divisor \(E\). Resolve its normalization and take the strict transforms of general members. They form a moving family of distinct curves orthogonal to the nef class \(L=\alpha|_{\widetilde E}\). If \(L\) is big, its null curves are confined to the finite support in a Kodaira decomposition, which is impossible. If \(L\ne0\) has square zero, surface Hodge index makes every moving null curve proportional to \(L\), with square zero. Distinct general members are then disjoint. Such a family has parameter dimension at most one: a family of dimension at least two would have a positive-dimensional family of distinct members through a general point of the surface. This is again impossible. Thus \(L\equiv0\), contrary to the assumption on \(E\). \(\square\)

The incidence mechanism is related to [Liu–Svaldi, Proposition 4.3](https://arxiv.org/html/2010.12233#S4), but the proof above treats a real class directly and retains the explicit covering-family alternative.

## A nonzero-Euler endpoint in the proportional-square branch

Assume now (1), \(c_3(X)\ne0\), \(c_2(X)\ne0\), and no negative-Chern prime. The [full-face theorem](general-full-chern-face-selection.md#the-full-face-product-structure) gives

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,
\qquad c_2(X)^\perp\cap\operatorname{Big}(X)=\varnothing.
\tag{13}
\]

If null curves cover \(X\), [the rational nef-reduction argument](general-proportional-square-selection.md) already gives a rational nef cubic-zero class on \(X\). If there is no covering family and no fully null prime, the preceding lemma and the main theorem give that class instead.

It remains to treat a fully null prime \(E\). By (13),

\[
c_2(X)E=\kappa^{-1}\alpha^2E=0.
\tag{14}
\]

If \(E\) is nef, it is a nonzero rational nef class in the Chern-zero hyperplane and cannot be big by (13). Accepted semiampleness again gives a fibration.

If \(E\) is not nef, an \(E\)-negative curve lies inside \(E\), hence is \(\alpha\)-null. The cone theorem for a small klt multiple of \(E\) gives an attained \(\alpha\)-null, \(E\)-negative extremal ray. Its contraction is not of fiber type. A divisorial contraction is already the desired endpoint. If the contraction is small, its smooth flop preserves nefness and Chern-nullity of \(\alpha\), while

\[
c_2(X^+)E^+
=2(E\eta)\sum_{d>0}d\,n_d\le-2.
\tag{15}
\]

The transformed prime is negative-Chern. The [full-null contraction theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) supplies a divisorial contraction after at most two further \(\alpha\)-trivial flops. There are therefore at most three flops in total. This proves the selection-or-contraction statement.

Neither this argument nor the new Euler restriction proves that a rational class on the canonical target returns to the original smooth nef face. The additional curve constraints identified in [canonical face descent](general-canonical-face-descent.md) must be retained. The Euler-zero branch also remains outside the contradiction in (12); positive-dimensional irrational envelopes can have negative cubic approximants consistent with that inequality.
