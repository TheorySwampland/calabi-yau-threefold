# Algebraization from a rational SNC chain

## Status

This note proves a conditional global algebraization criterion for the strong separatrix of a generically Kupka curve with finitely many non-Kupka points. The new input is that compact rational curves moving inside the resolved separatrix cannot sweep a projective threefold carrying a nonzero holomorphic three-form.

The criterion applies when the smooth normalization of a resolved semi-global separatrix contains either a reduced rational tree whose divisor has degree zero on every component, or a rational chain with negative semidefinite, nondefinite intersection matrix. The second condition permits a nonreduced generator of the matrix kernel and requires no separate torsion assumption. Its contractions take place in the analytic surface normalization; they are not asserted to be contractions of the ambient threefold.

Resolution and the separatrix theorem supply a smooth normalized semi-global surface and a compact SNC boundary. They do not supply either numerical condition above. In particular, the one or two marked preimages in [the normalized Kupka vector-field note](normalized-kupka-vector-field.md) do not bound branching in the resolved boundary. The conclusion is an algebraic invariant prime; no general extension of the compact everywhere-Kupka result is claimed. The derivation is pending independent review.

## Theorem

Let \(Y\) be a smooth projective threefold with

\[
H^0(Y,K_Y)\ne0.
\]

Let \(S\) be an irreducible locally closed analytic surface in \(Y\), and let \(n:V\to S\) be its normalization. Assume that \(V\) is smooth. It is enough that \(V\) be a smooth surface germ near a compact curve, with its generically immersive normalization map to \(Y\).

Suppose that \(V\) contains a connected compact reduced SNC divisor

\[
B=\sum_{i=1}^r B_i,
\qquad B_i\simeq\mathbb P^1.
\]

Each intersection is transverse, no three components meet, and the dual graph counts every intersection separately. Suppose either:

1. the dual graph of \(B\) is a tree and \(B\cdot B_i=0\) for all \(i\); or
2. the dual graph is a chain and its intersection matrix is negative semidefinite but not negative definite.

Then the Zariski closure of \(S\) is an irreducible algebraic surface. If \(S\) is invariant under an algebraic foliation, its algebraic closure is invariant as well.

The theorem also applies to any smooth projective resolution \(Y\to X\) of a smooth projective Calabi–Yau threefold: the pullback of a nonzero holomorphic three-form on \(X\) is a nonzero holomorphic three-form on \(Y\). If \(S\) contains the transform of a nonexceptional strong separatrix germ, its algebraic closure has an algebraic prime image in \(X\).

## Rational family lemma

We first isolate the global step. Suppose a smooth analytic surface germ \(V\), mapped generically immersively to \(Y\), contains an analytic one-parameter family of compact rational curves whose union contains an open subset of \(V\). Then its image has algebraic surface closure.

Choose a small disk in the parameter away from any singular fiber. The family is a locally trivial family of projective lines, so after shrinking we obtain a holomorphic family of maps

\[
g_t:\mathbb P^1\longrightarrow Y.
\]

The degree relative to a fixed polarization of \(Y\) is constant. Consequently the family determines an analytic disk in a finite-type algebraic scheme \(\operatorname{Hom}_d(\mathbb P^1,Y)\). Let \(T\) be the irreducible Zariski closure of this disk, and let

\[
W=\overline{\operatorname{ev}(\mathbb P^1\times T)}
\subseteq Y.
\]

The local two-dimensional sweep gives \(\dim W\ge2\). If \(W=Y\), a suitable smooth algebraic surface slice \(T'\) of \(T\) makes the evaluation map

\[
\mathbb P^1\times T'\longrightarrow Y
\]

dominant and generically finite. The pullback of a nonzero holomorphic three-form on \(Y\) is then nonzero. But

\[
H^0(\mathbb P^1\times T',K_{\mathbb P^1\times T'})=0:
\]

restriction along each \(\mathbb P^1\)-fiber has the factor \(\mathcal O_{\mathbb P^1}(-2)\). This is a contradiction, even when \(T'\) is not complete. Thus \(\dim W=2\).

The inverse image of \(W\) in the connected smooth surface \(V\) is analytic and contains an open subset, hence equals \(V\). This proves the lemma. The same argument works after any finite sequence of analytic point blowups inside \(V\): nearby fibers avoiding the blowup centers remain compact rational curves on the original surface.

This proof uses projectivity to algebraize the parameter space and the three-form to exclude a dominant rational-curve family. It does not infer ambient deformations from the normal sequence of a single curve.

## Reduced rational tree

Assume condition 1. The normal line bundle of the Cartier divisor \(B\) is

\[
N_{B/V}=\mathcal O_V(B)|_B.
\]

Its multidegree is zero. A degree-zero line bundle on every component of a rational nodal tree is trivial: trivialize on each \(B_i\), then remove the gluing constants successively from the leaves. Thus

\[
N_{B/V}\simeq\mathcal O_B.
\tag{1}
\]

The normalization sequence

\[
0\longrightarrow\mathcal O_B
\longrightarrow\bigoplus_i\mathcal O_{B_i}
\longrightarrow\bigoplus_{p\in\operatorname{Sing}B}\mathbb C_p
\longrightarrow0
\]

gives \(H^1(B,\mathcal O_B)=0\), since a tree has \(r-1\) nodes and the difference map on componentwise constants has rank \(r-1\). Also \(\pi_1(B)=0\).

For a source-verified analytic convergence argument, use [Koike, *Ueda theory for compact curves with nodes*, arXiv v1, Theorem 1.4, p. 3](https://arxiv.org/pdf/1507.00109#page=3). All hypotheses hold: the normal bundle and its pullback to the normalization are torsion, all Ueda obstruction groups \(H^1(B,N_{B/V}^{-m})\) vanish by (1), and

\[
H^1(B,\mathbb C(N_{B/V}^{-m}))
=H^1(B,\mathbb C)=0
\qquad(m\ge1).
\]

Therefore \(\mathcal O_V(B)\) is flat on a sufficiently small neighborhood. Choose that neighborhood to retract onto \(B\). It is simply connected, so the flat line bundle is holomorphically trivial. Its canonical divisor section becomes a holomorphic function \(f\) with

\[
\operatorname{div}(f)=B.
\]

After shrinking around the compact zero fiber, \(f\) gives a proper map to a disk. Its central fiber is reduced and connected. The nearby smooth fibers are connected and have genus

\[
p_a(B)=h^1(B,\mathcal O_B)=0.
\]

They are compact projective lines and fill a neighborhood away from the central fiber. The rational family lemma proves algebraization.

Equivalently, (1) and \(H^1(B,\mathcal O_B)=0\) make the compact Cartier divisor unobstructed in its Douady space; its one-dimensional deformation space smooths the nodes. The argument above records an explicit convergence theorem and does not require extending a merely formal fibration.

The finite-type pseudoconcavity theorem mentioned at the end of Pereira's Section 7.6 is a different result. In the inspected Koike arXiv v1 it is Theorem 1.5, and it requires a nonzero restriction of the Ueda class to every component. That condition cannot hold on a rational component because \(H^1(\mathbb P^1,\mathcal O)=0\). Here the useful result is the infinite-type flatness theorem, with all its extra hypotheses checked.

## Semidefinite rational chain

Assume condition 2. Write \(Q=(B_i\cdot B_j)\), ordered along the chain. The diagonal entries are nonpositive integers; successive off-diagonal entries equal one.

If a diagonal entry is zero and the chain has more than one component, the corresponding two-by-two principal minor is

\[
\det\begin{pmatrix}0&1\\1&-b\end{pmatrix}=-1,
\]

contrary to negative semidefiniteness. Hence either the chain is already one square-zero rational curve, or every self-intersection is at most \(-1\).

If all self-intersections were at most \(-2\), \(-Q\) would be positive definite. For example, for a real vector \(x=(x_1,\ldots,x_r)\),

\[
x^t(-Q)x
=\sum_{i=1}^{r-1}(x_i-x_{i+1})^2+x_1^2+x_r^2
+\sum_i(-B_i^2-2)x_i^2>0
\]

unless \(x=0\). Therefore a \((-1)\)-curve occurs.

Contract this curve analytically to a smooth point. The analytic contraction criterion is recalled explicitly in [Morrison, *The birational geometry of surfaces with rational double points*, first page](https://web.math.ucsb.edu/~drm/papers/birgeoRDP.pdf#page=1), citing Grauert for the analytic case. Because the contracted component has valency at most two, the remaining image is again an SNC rational chain: for an interior component, its two neighbors meet the exceptional curve at distinct points and become transverse branches at the contraction point.

Writing the matrix with the contracted component first as

\[
Q=\begin{pmatrix}-1&v^t\\v&A\end{pmatrix},
\]

the new intersection matrix is the Schur complement

\[
Q'=A+vv^t.
\]

Completing the square shows that \(Q\) is congruent over \(\mathbb R\) to \((-1)\oplus Q'\). Thus \(Q'\) remains negative semidefinite and nondefinite. Repetition terminates with a single smooth rational curve \(B'\) satisfying \((B')^2=0\).

Apply the preceding reduced-tree argument to \(B'\). Pulling its nearby compact rational fibers back through the finitely many point blowups produces compact rational curves on \(V\), filling an open subset. The rational family lemma again applies. This proves the theorem.

The kernel generator of the original matrix need not be reduced. For example, the chain with self-intersections \((-2,-1,-2)\) has primitive positive kernel vector \((1,2,1)\). The contraction proof handles it directly.

## Passage to a simple model

Let \(C\) be a compact generically Kupka saddle-node curve in a projective threefold with a nondicritical foliation. Apply foliation resolution to obtain a smooth projective model \(\pi:Y\to X\) with simple singularities. At a generic point of \(C\), lift the convergent strong branch through the finitely many transverse surface blowups. Whenever such a blowup is needed, its exceptional divisor is invariant by nondicriticalness. Its intersection with the distinct lifted branch is singular for the transformed foliation, since two distinct invariant hypersurfaces cannot meet at a regular point. The resulting singular point lies on a compact singular curve of \(Y\). If the resolution is an isomorphism over the generic point of \(C\), this curve is simply its strict transform.

[Pereira, *Closed meromorphic 1-forms*, Theorem 4.14 and Proposition 7.1](https://arxiv.org/html/2206.09745) supply the resolution and extension: the proof of Proposition 7.1 preserves any chosen convergent transverse separatrix. The paragraph following that proposition gives a smooth normalization and compact SNC singular boundary. These statements give an upstairs semi-global surface containing the lifted strong branch; they do not identify its whole boundary with the total transform of \(C\).

Consequently the theorem above is applicable as soon as a compact divisor satisfying condition 1 or 2 is found in that normalized surface. It need not be the entire singular boundary. Algebraization upstairs descends by the proper algebraic morphism \(\pi\), and the prime image contains the original strong germ.

There is no need here to assert that the analytic surface germ itself pushes down to an embedded semi-global surface at every original non-Kupka point. The algebraic closure, once obtained upstairs, supplies the required algebraic prime downstairs.

## Remaining boundary condition

The parent result [on the normalized Kupka vector field](normalized-kupka-vector-field.md) confines the rational negative-Euler residual to one or two marked preimages, with total vanishing order two. This controls the normalization of the original component. It does not prove that the boundary on the normalized resolved surface is a chain. Exceptional configurations can branch, and the semi-global continuation can meet other compact singular components.

Nor does negative semidefiniteness by itself give the reduced-tree hypothesis. Consider the purely numerical SNC tree with five rational vertices, one central vertex meeting four leaves, every square equal to \(-2\). Its matrix is negative semidefinite with primitive kernel divisor

\[
I=2B_0+B_1+B_2+B_3+B_4.
\]

For the reduced divisor \(B=\sum_{i=0}^4B_i\),

\[
B\cdot B_0=2,
\qquad B\cdot B_i=-1\quad(i>0).
\]

Thus \(\mathcal O_B(B)\) is not even numerically trivial. Moreover adjunction gives \(K_V\cdot B_i=0\) for every component, so

\[
p_a(I)=1+\frac{I^2+K_V\cdot I}{2}=1.
\]

The weighted kernel belongs to a genus-one problem, despite the reduced support being a rational tree. This computation identifies the missing numerical implication; it is not a proposed foliation counterexample.

A negative definite boundary gives analytic contraction, not the rational family used above. No algebraization conclusion for that case is proved here. Likewise, this note does not replace the normal bundle on a full weighted divisor by its multidegree on the reduced support.

The precise next input is therefore a theorem forcing a compact rational chain with a nonnegative direction, or a reduced rational tree with \(B\cdot B_i=0\), inside the resolved strong separatrix. The available normalization and resolution results alone do not yet force either condition.

Even when this note supplies an actual invariant prime \(A\subset X\), it does not prove \(N|_A\not\equiv0\), \(N\cdot A^2=0\), or an Euler-sign conclusion. Those numerical inputs require an additional argument for the algebraized prime with its non-Kupka boundary; the compact everywhere-Kupka propagation theorem cannot be applied to it solely because it now exists algebraically.
