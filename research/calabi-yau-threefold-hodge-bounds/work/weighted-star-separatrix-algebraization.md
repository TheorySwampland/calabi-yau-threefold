# Algebraization from a weighted genus-one star

## Result

A rational star is a case of the weighted genus-one remainder in [The intersection kernel of a resolved strong boundary](strong-boundary-kernel.md) for which algebraization can be proved without first proving torsion on the weighted divisor. A finite cyclic cover turns the star into a smooth elliptic curve with torsion normal bundle. Smooth-curve Ueda theory then supplies the missing analytic alternative.

More precisely, let the smooth normalization of a semi-global separatrix in a projective threefold contain a compact SNC divisor

\[
Z=aC+\sum_{i=1}^{r}a_iE_i,
\qquad a,a_i>0,
\qquad \gcd(a,a_1,\ldots,a_r)=1,
\tag{1}
\]

whose components are rational, with the following incidence and intersection properties:

* Each \(E_i\) meets \(C\) transversely at one point, and those points are distinct.
* The curves \(E_i\) are pairwise disjoint.
* \(Z\cdot C=Z\cdot E_i=0\) for every \(i\), and \(K_V\cdot Z=0\).

Suppose its map to a smooth projective threefold \(X\) has two-dimensional image and that a nef line bundle \(N\) on \(X\) has degree zero on the image of every component of \(Z\). Then at least one of the following holds:

* The surface germ has algebraic surface closure in \(X\).
* \(n(N)\leq 2\).

Consequently, in the residual foliation setting with \(n(N)=3\), such a star forces an actual invariant algebraic prime. This includes the affine \(D_4\) kernel \(2C+E_1+E_2+E_3+E_4\), where all five components have square \(-2\). The result is stronger than a conditional torsion criterion for this configuration: torsion of \(\mathcal O_Z(Z)\) is not assumed and is not claimed in the algebraic-closure alternative.

The derivation below is complete under these stated hypotheses and is pending independent review. It does not prove that every weighted genus-one boundary has this star form, and it does not prove that the resulting prime has nonzero \(N\)-restriction or establishes an Euler sign.

## The cyclic cover

Work in a sufficiently small connected neighborhood \(W\subset V\) of the reduced support

\[
B=C\cup E_1\cup\cdots\cup E_r
\]

which retracts onto \(B\). Write

\[
b=-C^2,
\qquad b_i=-E_i^2.
\]

The componentwise null-intersection conditions give

\[
b_i=\frac{a}{a_i}\in\mathbb Z_{>0},
\qquad
b=\sum_i\frac{a_i}{a}.
\tag{2}
\]

In particular, the divisibility in (2) is supplied by the kernel, rather than imposed as another covering hypothesis.

Since \(B\) is a rational tree and \(\mathcal O_B(Z)\) has degree zero on every component,

\[
\mathcal O_B(Z)\simeq\mathcal O_B.
\tag{3}
\]

Also \(\mathcal O_W(Z)\) is topologically trivial: its first Chern class pairs trivially with all component classes, which generate \(H_2(W,\mathbb Z)\). The exponential sequence permits a holomorphic \(a\)-th root \(A\) of this topologically trivial line bundle. Set

\[
A^{\otimes a}\simeq\mathcal O_W(Z),
\qquad
\mathcal L=\mathcal O_W(-C)\otimes A.
\]

Then

\[
\mathcal L^{\otimes a}\simeq
\mathcal O_W\!\left(\sum_i a_iE_i\right).
\tag{4}
\]

Take the normalized cyclic cover associated with the canonical section on the right of (4). This is exactly the construction in [Koike, *Ueda theory for compact curves with nodes*, arXiv v1, Section 7.2, Lemmas 7.6–7.7, pp. 23–24](https://arxiv.org/pdf/1507.00109v1#page=23). It gives a connected smooth surface and a finite map

\[
p:\widetilde W\longrightarrow W,
\qquad \deg p=a.
\]

The cover is unramified away from the disjoint arms. Above \(E_i\) there are \(a_i\) rational curves \(\widetilde E_{i,j}\), each mapping isomorphically to \(E_i\), with ramification index \(b_i\). Each has square \(-1\). For example,

\[
p^*E_i=b_i\sum_{j=1}^{a_i}\widetilde E_{i,j},
\qquad
b_i\widetilde E_{i,j}^{\,2}=E_i^2=-b_i.
\]

The reduced inverse image \(\widetilde C=p^{-1}(C)\) is smooth and connected. The monodromies of its cyclic cover of \(C\simeq\mathbb P^1\) are the classes of \(a_i\) modulo \(a\); their generation of \(\mathbb Z/a\mathbb Z\) follows from the primitivity in (1). Thus connectedness is not an additional assumption.

Contract the disjoint \((-1)\)-curves \(\widetilde E_{i,j}\):

\[
q:\widetilde W\longrightarrow\overline W.
\]

The surface \(\overline W\) is smooth, and the image \(\overline C\) of \(\widetilde C\) is smooth and isomorphic to \(\widetilde C\). Each contracted arm meets \(\widetilde C\) once transversely, at a different point. Put

\[
\widetilde Z=\widetilde C+\sum_{i,j}\widetilde E_{i,j}.
\]

The relevant exact divisor identities are

\[
p^*Z=a\widetilde Z,
\qquad
q^*\overline C=\widetilde Z.
\tag{5}
\]

They are the reason to use the full weighted divisor in constructing the cover.

## A smooth elliptic curve with torsion normal

Riemann–Hurwitz for \(\widetilde C\to C\) yields

\[
\begin{aligned}
2g(\widetilde C)-2
&=-2a+\sum_i a_i(b_i-1)\\
&=(r-2)a-\sum_i a_i.
\end{aligned}
\tag{6}
\]

On the original smooth surface, adjunction on each rational component gives

\[
\begin{aligned}
K_V\cdot Z
&=a(b-2)+\sum_i a_i(b_i-2)\\
&=(r-2)a-\sum_i a_i.
\end{aligned}
\tag{7}
\]

The assumed vanishing of (7) therefore implies that \(\overline C\) is elliptic.

More importantly, (5) gives

\[
q^*\mathcal O_{\overline W}(a\overline C)
\simeq p^*\mathcal O_W(Z).
\]

Restrict to \(\widetilde C\simeq\overline C\). Since the right-hand side is the pullback of \(\mathcal O_C(Z)\), which is trivial by degree zero on \(C\simeq\mathbb P^1\), we obtain

\[
\boxed{
N_{\overline C/\overline W}^{\otimes a}\simeq
\mathcal O_{\overline C}.
}
\tag{8}
\]

This is a torsion statement on a new smooth elliptic curve. It makes no inference from \(\mathcal O_B(Z)\) to \(\mathcal O_Z(Z)\).

For the affine \(D_4\) star, the cover has degree two; \(\widetilde C\to\mathbb P^1\) is branched at four points, and (8) says its normal has order dividing two. Other immediate examples of (1)–(7) have central square \(-1\) and coefficients

\[
(a;a_i)=(3;1,1,1),\quad
(4;2,1,1),\quad
(6;3,2,1).
\]

Their arm squares are respectively \((-3,-3,-3)\), \((-2,-4,-4)\), and \((-2,-3,-6)\). These are examples covered by the calculation, not a classification assertion about arbitrary resolved boundaries.

## The analytic alternative

Apply smooth-curve Ueda theory to \((\overline W,\overline C)\). The form needed here is [Pereira, Theorem 7.10 and Remark 7.12](https://arxiv.org/html/2206.09745#S7.SS6): for a square-zero smooth curve with torsion normal, there is either a proper local fibration with central fiber supported on that curve or a strictly plurisubharmonic function on its punctured neighborhood tending to infinity at the curve. The formal alternative with dense unitary periods is excluded by (8).

The same two branches appear directly in [Koike, arXiv v1, Propositions 7.8–7.9, p. 24](https://arxiv.org/pdf/1507.00109v1#page=24). In the infinite-type branch Koike proves that \(\mathcal O_W(Z)\) becomes flat; because \(W\) retracts onto a rational tree, it is then trivial. In the finite-type branch he constructs the required plurisubharmonic function. The argument here uses (8) and smooth Ueda theory, so no general Ueda theorem for arbitrary nonreduced divisors is being invoked.

Let \(h:W\to X\) be the given surface map. In the foliation application this is \(\pi g\), and has rank two away from the exceptional boundary. Suppose its image is not contained in an algebraic surface. Its Zariski closure is then all of \(X\). Pullback is injective on rational function fields, and the finite cover and the contraction give

\[
\mathbb C(X)\hookrightarrow
\mathcal M(\widetilde W)=\mathcal M(\overline W).
\tag{9}
\]

The equality is birational invariance of meromorphic functions for the contraction of these exceptional curves. One may shrink the neighborhoods throughout. An open subgerm of the connected immersed surface has the same Zariski closure, by the analytic identity theorem.

If the plurisubharmonic alternative holds, \(\overline C\) has relatively compact strictly pseudoconcave neighborhoods. Andreotti's theorem bounds the transcendence degree of \(\mathcal M(\overline W)\) by two, contradicting (9), whose left-hand side has transcendence degree three. This is [Pereira, Theorem 7.11](https://arxiv.org/html/2206.09745#S7.SS6). Thus this alternative forces algebraic surface closure.

The argument uses the cyclic cover only on the analytic surface neighborhood. It does not require extending the cover or the contraction to the projective threefold.

## The fibration branch and nef dimension

In the other alternative, after shrinking and taking Stein factorization, let

\[
f:\overline W\longrightarrow\Delta
\]

be a proper map with connected fibers and central fiber \(k\overline C\) for some positive integer \(k\). A general fiber is a smooth elliptic curve: the arithmetic genus of \(k\overline C\) is one, and arithmetic genus is constant in this proper flat family. Pulling back by \(q\) gives a proper family of compact curves in \(\widetilde W\) whose central cycle is \(k\widetilde Z\). The other fibers avoid the contracted arms.

Set \(L=h^*N\). Each component of \(\widetilde Z\) has degree zero for \(p^*L\), by the degree-zero hypothesis on \(Z\). Therefore every nearby fiber \(F_t\) satisfies

\[
(p^*L)\cdot F_t
=k(p^*L)\cdot\widetilde Z=0.
\tag{10}
\]

Its proper pushforward under \(h p\) is a nonzero effective algebraic curve cycle \(\Gamma_t\) in \(X\). It is nonzero because the surface map has rank two and a general fiber cannot be contracted throughout the family. The projection formula gives

\[
N\cdot\Gamma_t=0.
\tag{11}
\]

The images are not asserted to be embedded elliptic curves; that stronger claim is unnecessary. Their effective cycles vary in a germ in a fixed projective Chow variety of \(X\). Take its irreducible Zariski closure \(T\). Intersection with the line bundle \(N\) is constant in this algebraic family, so (11) holds for all cycles parametrized by \(T\). Nefness makes every irreducible component of these effective cycles \(N\)-trivial.

The universal incidence over \(T\) is proper over \(X\), and its image contains the image of an open surface neighborhood swept out by the \(\Gamma_t\). If that surface germ is Zariski dense, the incidence therefore dominates \(X\). Thus a very general point of \(X\) lies on an \(N\)-trivial curve, forcing

\[
\boxed{n(N)\leq2.}
\tag{12}
\]

The defining property of nef reduction used in (12) is [Bauer–Campana–Eckl–Kebekus–Peternell–Rams–Szemberg–Wotzlaw, *A reduction map for nef line bundles*, Theorem 2.1](https://arxiv.org/pdf/math/0106147). The passage from a local compact-curve family to its algebraic parameter-space closure is also the globalization step in [Pereira, proof of Theorem 7.13](https://arxiv.org/html/2206.09745#S7.SS6); the cycle formulation accommodates the finite cover and possible identifications of surface branches.

This proves the announced algebraization-or-nef-dimension alternative. Invariance of the algebraic surface follows when the original germ is a separatrix, because tangency extends from its dense analytic open set. In the resolved Calabi–Yau application the image is a nonexceptional prime in \(X\), by the rank-two hypothesis on \(\pi g\).

## Scope of the new implication

The previous boundary-kernel theorem supplies the null intersections and \(K_V\cdot Z=0\). The additional premise of this note is the star configuration (1). It is also legitimate to use this result after a specified contraction of boundary \((-1)\)-curves to a smooth surface carrying such a star: one must keep the exact pullback equality for the weighted divisor and the degree-zero pullback line. The meromorphic map to \(X\) after contraction causes no problem for the function-field argument, and the nearby compact fibers lift to avoid the contraction centers. No assertion that an arbitrary affine Dynkin tree admits such a smooth star contraction is made here.

There is a real distinction between proving weighted normal torsion and proving this alternative. The explicit projective nef example in [The additive Picard obstruction on a weighted \(D_4\) divisor](weighted-d4-nef-picard-obstruction.md) has \(\mathcal O_B(Z)\simeq\mathcal O_B\) but nontrivial, infinite-order \(\mathcal O_Z(Z)\). The present argument remains applicable: it allows the pseudoconcave, algebraic-closure branch. Consequently neither nefness, rational residues, nor trivial linear monodromy is silently being used to erase the nilpotent Picard class.

The genuinely new global conclusion is that the weighted-star remainder cannot support a Zariski-dense strong separatrix when \(n(N)=3\). Extension to non-star genus-one configurations, and a further argument forcing nonzero \(N\)-restriction or an Euler-sign conclusion from the algebraic prime, remain separate tasks.
