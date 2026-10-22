# Birational ramification and bounded small resolution

Date: 2026-10-22. Status: a new extension of [ramified finite-group boundedness](general-ramification-index.md) to finite birational actions, with a compact obstruction to smooth regularization. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

All smooth threefolds belong to the exact strict projective class \(\mathcal C\) in the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). Birational maps between its members are small: they identify open subsets whose complements have codimension at least two.

## Result

Let \(G\subset\operatorname{Bir}(X)\) be finite. For a prime divisor \(E\subset X\), let \(I_E\subset G\) be its inertia subgroup: its elements preserve \(E\) and act trivially on its function field. Define the effective integral divisor

\[
R_{X,G}=\sum_{|I_E|>1}(|I_E|-1)E.
\tag{1}
\]

The sum is finite. Every element of \(G\) is defined and invertible at the generic point of each divisor, so these are the ordinary inertia groups of the divisorial valuations in \(\mathbb C(X)/\mathbb C(X)^G\). Under a small birational change, prime divisors and their inertia groups correspond. Consequently (1), its section ring, its volume and its bigness pass to every smooth minimal model of the same birational class.

**Theorem.** There are constants \(J,V,D\), independent of \(X\) and \(G\), such that if \(R_{X,G}\) is big, then

\[
|G|\le J,
\qquad \operatorname{vol}_X(R_{X,G})\le V,
\qquad \beta(X)\le D.
\tag{2}
\]

More concretely, there is a diagram

\[
X\dashrightarrow W\xrightarrow{f}T\xrightarrow{q}Z=T/G
\tag{3}
\]

such that:

* \(W\in\mathcal C\), and \(X\dashrightarrow W\) is a sequence of smooth threefold flops.
* \(T\) is projective terminal Gorenstein and \(G\mathbb Q\)-factorial, with \(K_T\simeq\mathcal O_T\), and \(G\) acts regularly and faithfully on \(T\).
* \(f\) is a projective small crepant resolution. The action need not lift to \(W\).
* There is an ample Cartier divisor \(A_T\) on \(T\) with \(A_T^3\le D\). Thus \(f^*A_T\) is integral, nef and big on \(W\), with the same bounded cube.

The possible \(T\) are algebraically bounded. All smooth projective crepant resolutions of all these regularized models are algebraically bounded as well. In particular, the theorem constructs bounded **smooth** representatives of the birational classes under consideration.

It does not assert an ample-volume bound on every original \(X\). The first arrow in (3) need not be a morphism, and a big ramification divisor does not guarantee any smooth minimal model on which \(G\) acts regularly.

## Small regularization

**Lemma.** For any finite \(G\subset\operatorname{Bir}(X)\), there is a projective terminal Gorenstein \(G\)-variety \(T\), small birational to \(X\), with

\[
K_T\simeq\mathcal O_T,
\qquad T\text{ is }G\mathbb Q\text{-factorial},
\qquad \pi_1(T_{\mathrm{reg}})\simeq\pi_1(X).
\tag{4}
\]

Here \(G\mathbb Q\)-factorial means that every \(G\)-invariant Weil divisor is \(\mathbb Q\)-Cartier; it does not mean that \(T\) is \(\mathbb Q\)-factorial.

**Proof.** The regularization construction is [Kollár, *Flops*, Proposition 3.6](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=7). Choose an actual effective very ample divisor \(H\) on \(X\), and average its strict transforms:

\[
D=\sum_{g\in G}g_*H.
\tag{5}
\]

This is a big movable integral divisor, invariant as a divisor rather than merely as a numerical class. Its section ring therefore has an honest \(G\)-action. Directed \(D\)-flops and the semiample contraction produce its ample model \(T_0\), with a regular faithful \(G\)-action. Kollár's Theorem 2.4 preserves smoothness through these threefold flops, and his Theorem 3.5 supplies their termination. Equivalently, finite generation follows by applying the big-boundary minimal-model theory to \((X,\epsilon D)\) for sufficiently small rational \(\epsilon>0\).

The contraction is small. Here is a direct reason that retains this essential feature of the construction. For any prime divisor \(E\subset X\), movability supplies an effective divisor

\[
M_E\sim D-H
\]

whose support does not contain \(E\). The subsystem \(s_{M_E}H^0(X,H)\subset H^0(X,D)\) embeds a dense open subset of \(E\). Thus the ample-model map cannot contract \(E\). The directed movable-divisor MMP extracts no divisors either, so \(X\dashrightarrow T_0\) is small. This also follows from the codimension-one comparison of terminal minimal models in Kollár's Lemma 4.3.

The nowhere-vanishing three-form on the common open subset has zero divisor on \(T_0\). Therefore its canonical Weil divisor is zero, in particular Cartier. The small contraction from a smooth model is crepant, and every divisor exceptional over \(T_0\) is exceptional over that smooth model. Its discrepancy is positive. Hence \(T_0\) is terminal and Gorenstein, with trivial canonical bundle.

To avoid assuming that the branch divisor on a non-\(\mathbb Q\)-factorial model is \(\mathbb Q\)-Cartier, apply the equivariant terminalization of [Esser–Totaro–Wang, *Calabi–Yau varieties of large index*, Proposition 2.2 and the following paragraph](https://www.math.ucla.edu/~totaro/papers/public_html/largeindex.pdf#page=4). It gives a projective \(G\)-equivariant crepant morphism \(T\to T_0\) with \(T\) terminal and \(G\mathbb Q\)-factorial. Since \(T_0\) is already terminal, a crepant morphism can extract no divisor. Thus this morphism is small and \(K_T\simeq\mathcal O_T\) remains true.

Finally, \(X\) and \(T\) have a common smooth open subset with complements of complex codimension at least two in \(X\) and \(T_{\mathrm{reg}}\). Removing such subsets preserves the fundamental group of a smooth complex variety. This proves the last assertion of (4). \(\square\)

One can choose a projective small \(\mathbb Q\)-factorialization \(f:W\to T\). The source is terminal, \(K_W\simeq\mathcal O_W\), and birational to \(X\). Factorization of terminal threefold minimal models by flops, together with preservation of analytic singularities under flops, makes \(W\) smooth. Birational invariance of \(H^i(\mathcal O)\) for smooth projective varieties makes it strict. Thus this \(W\) has all the geometric properties in (3), before any boundedness claim.

## Quotient and topology

Write \(R_T\) for the strict transform of (1) on the regularized model. It is precisely the ramification divisor of \(q:T\to Z=T/G\). The \(G\mathbb Q\)-factorial refinement makes \(R_T\) \(\mathbb Q\)-Cartier. It also makes \(Z\) \(\mathbb Q\)-factorial: the pullback of any Weil divisor is invariant, and a Cartier multiple descends after taking a further finite group-order multiple.

Let

\[
\Delta=\sum_B\left(1-\frac1{e_B}\right)B
\tag{6}
\]

be the quotient boundary. The canonical formula and smallness give

\[
K_T=q^*(K_Z+\Delta),
\qquad R_T=q^*\Delta,
\qquad \operatorname{vol}_T(R_T)
=\operatorname{vol}_X(R_{X,G})>0.
\tag{7}
\]

Since \(T\) is terminal, \((Z,\Delta)\) is klt. Moreover \(K_Z+\Delta\sim_{\mathbb Q}0\), and \(\Delta\) is big with standard coefficients. The [Hacon–Xu bounded-pair theorem](https://arxiv.org/pdf/1410.8187#page=2) and the finite inertia-label conclusion of global ACC apply exactly as in the [regular-action proof](general-ramification-index.md#bounded-quotient-pair). Thus these quotient pairs belong to the same kind of bounded collection.

The smooth source in the earlier orbifold argument must now be replaced by \(T_{\mathrm{reg}}\). This creates no additional uncontrolled marking. In fact,

\[
q(T_{\mathrm{sing}})
\subset\operatorname{Sing}(Z)
\cup\operatorname{Sing}(\operatorname{Supp}\Delta).
\tag{8}
\]

To prove (8), take a small polydisk around a smooth point of \(Z\) outside the right side. Its branch locus is either empty or one smooth hyperplane. The complement has fundamental group \(0\) or \(\mathbb Z\). Each connected component of a finite cover over that complement normalizes to the smooth local cover \(z_1=w_1^e\), with the other coordinates unchanged. The source cannot be singular there.

Delete the right side of (8), and form the same orbifold group

\[
\Gamma(Z,\Delta)=
\pi_1(Z_{\mathrm{reg}}\setminus\operatorname{Supp}\Delta)
/\langle\!\langle\mu_B^{e_B}\rangle\!\rangle.
\tag{9}
\]

The lifted branch-meridian filling argument now gives

\[
1\longrightarrow\pi_1(T_{\mathrm{reg}})
\longrightarrow\Gamma(Z,\Delta)
\longrightarrow G\longrightarrow1.
\tag{10}
\]

Removing the remaining inverse image of the deleted set only removes codimension-at-least-two subsets of the smooth locus, so does not change the kernel. By (4), it is \(\pi_1(X)\).

The bounded quotient pairs with finitely many coefficient labels yield finitely many possible groups (9), by the compatible topological triviality argument already proved in [the regular-action note](general-ramification-index.md#orbifold-group-and-the-cover). Each realized group is virtually abelian, since its finite-index subgroup \(\pi_1(X)\) is virtually abelian by Beauville decomposition. Also \(H_1(\pi_1(X),\mathbb Q)=0\). The established [normal-subgroup index lemma](general-ramification-index.md#index-bound) therefore supplies a universal bound

\[
|G|\le J.
\tag{11}
\]

Thus singular regularization does not reintroduce an uncontrolled cover degree. The relevant kernel is the fundamental group of the smooth locus of \(T\), identified with that of the original smooth threefold; no general theorem about fundamental groups of arbitrary singular Calabi–Yau spaces is being assumed.

## Bounded polarization and resolution

The bounded quotient family supplies a very ample Cartier divisor \(H_Z\) with a uniform bound \(H_Z^3\le a\). Put

\[
A_T=q^*H_Z.
\]

It is ample Cartier and

\[
A_T^3=|G|H_Z^3\le Ja=:D.
\tag{12}
\]

[Birkar, *Geometry of polarised varieties*, Corollary 1.6](https://arxiv.org/pdf/2006.11238#page=5) bounds the resulting terminal \(K\)-trivial varieties \(T\). On the smooth small resolution in (3),

\[
L=f^*A_T\text{ is integral, nef and big},
\qquad L^3=A_T^3\le D.
\tag{13}
\]

[Martinelli–Schreieder–Tasin, Corollary 10](https://www.pure.ed.ac.uk/ws/portalfiles/portal/77051018/1610.08932.pd.pdf) therefore gives an algebraically bounded collection of such \(W\). The same argument applies to **every** smooth projective crepant resolution of every such \(T\), with the same bound (13). Terminality forces these resolutions to be small.

The strict transform \(M_X\) of \(A_T\) on the original \(X\) is integral, big and movable. Small birational maps preserve its section ring, so

\[
\operatorname{vol}_X(M_X)=A_T^3\le D.
\tag{14}
\]

This proves the \(\beta\)-bound in (2) by constructing its divisor. Finally the Hacon–McKernan–Xu boundary-volume theorem gives a fixed \(V_0\) with \(\operatorname{vol}_Z(\Delta)\le V_0\). Equation (7) and finite pullback imply

\[
\operatorname{vol}_X(R_{X,G})
=|G|\operatorname{vol}_Z(\Delta)
\le JV_0,
\tag{15}
\]

which completes (2).

There is also an actual uniform model count within the resolution sector. Let \(\mathcal A\) consist of the smooth strict threefolds admitting a projective crepant morphism to any \(G\mathbb Q\)-factorial terminal \(K\)-trivial regular \(G\)-model with big ramification, allowing both the model and the finite group to vary. Equations (10)–(13) prove that \(\mathcal A\) is bounded. The [uniform period-count theorem](general-period-count.md#uniform-period-count) supplies a single number \(N\) bounding the number of ordinary isomorphism classes in \(\mathcal A\) inside each smooth birational orbit. This includes resolutions on which \(G\) itself does not act regularly.

## Big ramification without smooth regularization

There is an actual strict Calabi–Yau example showing that the singular model in (3) cannot generally be replaced by a smooth regular \(G\)-model.

Let

\[
X\subset(\mathbb P^1)^4
\]

be a very general smooth hypersurface of multidegree \((2,2,2,2)\). Adjunction and the restriction sequence give the strict Calabi–Yau conditions. Projection omitting the \(j\)-th factor is generically of degree two and defines a nontrivial birational involution \(\iota_j\).

[Cantat–Oguiso, *Birational automorphism groups and the movable cone theorem for Calabi–Yau manifolds of Wehler type*, Theorem 3.3 and Remark 3.5](https://arxiv.org/pdf/1107.5862#page=16) prove that \(\operatorname{Aut}(X)\) is trivial and every minimal model of \(X\) is isomorphic to \(X\). Therefore the group \(\langle\iota_j\rangle\) cannot become regular on **any** smooth projective minimal model of this birational class.

Nevertheless its ramification is big. Write the defining equation as a binary quadratic in the omitted coordinate. Its three coefficients have multidegree \((2,2,2)\) on the base \(B=(\mathbb P^1)^3\), so the discriminant has multidegree \((4,4,4)\). The Stein factorization is a small resolution of a double cover of \(B\). If \(h_k\) are the four ambient hyperplane classes restricted to \(X\), the inertia divisor has class

\[
R_{X,\langle\iota_j\rangle}
\sim2\sum_{k\ne j}h_k.
\tag{16}
\]

It is nef, being pulled back from \(\mathcal O_B(2,2,2)\), and

\[
R^3
=2\left(2H_1+2H_2+2H_3\right)^3_B
=2\cdot48=96>0.
\tag{17}
\]

Thus it is big. The double cover regularizes the involution on a singular model, while the smooth resolutions do not carry that regular involution. The example is an obstruction to smooth regularization; its unmarked model orbit is itself finite, so it is not a counterexample to the original finiteness problem.

## Remaining model issue

Existence of a finite birational action with big divisorial inertia is a birationally invariant property. The theorem therefore bounds smooth representatives of all its birational classes, rather than only those members where the action happens to be regular.

What remains unproved is finiteness of the whole smooth model orbit. The smooth source \(W\) in (3) carries the nef divisor (13), but after an arbitrary further flop its transform may cease to be nef. The new model then need not admit a morphism to \(T\), and the action need not become regular there. Formula (14) still bounds volume; it does not bound the cubic of a chosen ample divisor on that model.

In particular, any infinite unmarked orbit in this sector would eventually leave the entire bounded collection \(\mathcal A\): all but finitely many models would admit no projective crepant morphism to any \(G\mathbb Q\)-factorial terminal regular finite-group model with big ramification. Ruling out that escape, or constructing it, is the remaining geometric task. The Wehler example shows why requiring a smooth regularization cannot supply the missing argument.
