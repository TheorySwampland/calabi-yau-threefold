# Whole-family mass bounds actual partner models

Date: 2026-10-25. Status: a new finite-sublevel theorem for actual isomorphism classes, with no stability requirement on point images. The deduction awaits independent review and retains the explicitly stated external 2026 stability inputs. No uniform upper bound over all partners is obtained.

The [single-point mass bound](general-partner-conjugacy-bound.md) counted birational classes. Replacing the mass of one point image by the largest mass in its entire Fourier–Mukai family gives finiteness of actual models in every Picard rank. The new geometric ingredient is that a finite-type algebraic space has only finitely many proper open subspaces, even when the ambient space is not separated.

Continuation: [fixed-generator mass control](general-birational-family-mass-control.md) compares the whole-family height with the maximum derived fiber dimension of one inverse-image vector-bundle generator. On birational presentations this dimension is the fixed rank plus twice an integral odd-Ext cost; zero cost is equivalent to a locally free inverse image. An explicit ordinary-flop path estimate is also proved. Neither a uniformly bounded selector nor an optimized unbounded example is obtained.

Further continuation: [generator amplitude finiteness](general-generator-amplitude-finiteness.md) proves finite sublevels of that integer generator height without a stability condition or a Calabi–Yau hypothesis. It uses ordinary cohomology gaps and the finite proper-open lemma below. The mass statements in this note retain their stated assumptions; the generator formulation no longer depends on the external 2026 stability inputs.

## Main theorem

Fix a smooth connected projective complex threefold \(X\) with \(\omega_X\simeq\mathcal O_X\). Fix a numerical Bridgeland stability condition \(\sigma\) with the support property for the full numerical lattice and a mass–Hom bound: for every perfect \(G\),

\[
\dim\operatorname{Hom}(G,E)\le C_Gm_\sigma(E)
\quad\text{for all }E\in D^b(X).
\tag{1}
\]

**Theorem.** For every \(M>0\), only finitely many isomorphism classes of smooth connected projective Fourier–Mukai partners \(Y\) admit an equivalence \(\Phi:D^b(Y)\xrightarrow{\sim}D^b(X)\) satisfying

\[
m_\sigma\bigl(\Phi(\mathcal O_y)\bigr)\le M
\quad\text{for every closed point }y\in Y.
\tag{2}
\]

Point images may be unstable everywhere, their numerical class and amplitude may vary between presentations, and the simple-object moduli space may be nonseparated. No global stable head, regular map to a stable or semistable moduli space, Picard-rank bound, or hypothesis on a spherical tail is required.

The stability input beyond ordinary Bridgeland theory is [Li–Liu–Liu–Macrì–Perry–Stellari–Zhao, Theorem 8.23 and Lemma 8.21](https://arxiv.org/pdf/2607.28411v1#page=55): a numerical condition satisfying (1) is a stability condition over the ground field, and HN phase endpoints in a perfect family are constructible, with the upper endpoint upper semicontinuous and the lower endpoint lower semicontinuous. Their Theorem 7.5 supplies (1) in the distinguished component; [Cheng, Theorem 2.1](https://arxiv.org/html/2608.14540v1), supplies full numerical support. These are external preprint inputs, separate from the unit's accepted papers.

## A finite proper-open lemma

**Lemma.** Let \(\mathcal M\) be an algebraic space of finite type over a field. There are only finitely many open subspaces \(U\subset\mathcal M\) that are proper over that field.

**Proof.** Let \(\mathcal M^{\mathrm{pr}}\) be the union of all such open subspaces. Its underlying space is Noetherian, so this union has a finite subcover

\[
\mathcal M^{\mathrm{pr}}=X_1\cup\cdots\cup X_n,
\qquad X_i\text{ open in }\mathcal M\text{ and proper over the field}.
\tag{3}
\]

For each nonempty \(I\subset\{1,\ldots,n\}\), give the locally closed set

\[
S_I=
\left(\bigcap_{i\in I}X_i\right)
\setminus
\left(\bigcup_{j\notin I}X_j\right)
\tag{4}
\]

its reduced locally closed subspace structure. These finitely many strata partition the underlying space of \(\mathcal M^{\mathrm{pr}}\).

Let \(U\subset\mathcal M\) be any proper open subspace. For a fixed stratum \(S_I\), consider the graph morphism

\[
\Gamma:=U\times_{\mathcal M}S_I
\longrightarrow U\times S_I.
\tag{5}
\]

This is a closed immersion. Indeed, cover its target by \((U\cap X_j)\times S_I\). If \(j\notin I\), its inverse image is empty. If \(j\in I\), both factors map to the separated space \(X_j\), and (5) is the pullback of its closed diagonal. Being a closed immersion is local on the target, including for algebraic spaces; see [Stacks, Lemma 67.12.1](https://stacks.math.columbia.edu/tag/03M4).

The projection \(U\times S_I\to S_I\) is proper. Consequently \(\Gamma\to S_I\) is proper, while it is also the open immersion identifying \(\Gamma\) with \(U\cap S_I\). Its image is therefore both open and closed in \(S_I\).

Each stratum has finitely many connected components, since it is Noetherian; this follows from [Stacks, Lemma 5.9.2](https://stacks.math.columbia.edu/tag/0052). Thus \(U\) is a union of some members of one fixed finite partition: the connected components of all the \(S_I\). An open subspace is determined by its underlying open subset, so there are only finitely many possibilities. \(\square\)

Properness of \(U\) was used after establishing the relative graph's closedness. The proof does not assume that a morphism from a proper space to an arbitrary nonseparated target is proper.

## One shift for the entire family

Choose a norm on \(K_{\mathrm{num}}(X)_{\mathbf R}\) for which every nonzero lattice vector has norm at least one. Full support gives \(c>0\) such that

\[
|Z_\sigma(Q)|\ge c\|[Q]\|\ge c
\tag{6}
\]

for every nonzero semistable object \(Q\). Set

\[
K=\lfloor M/c\rfloor,
\qquad W=2(K-1).
\tag{7}
\]

If \(K=0\), no nonzero family satisfies (2), so assume \(K\ge1\).

Every \(E_y=\Phi(\mathcal O_y)\) is simple and hence indecomposable. The Calabi–Yau phase-gap argument from the single-point note gives

\[
\phi_\sigma^+(E_y)-\phi_\sigma^-(E_y)\le W.
\tag{8}
\]

For completeness, there are at most \(K\) HN factors by (6). A consecutive phase gap greater than two would split the corresponding HN triangle: its extension group is dual, by the Serre functor \([3]\), to a Hom group that vanishes by phase orthogonality. Thus each gap is at most two, proving (8).

The Fourier–Mukai kernel is perfect on \(X\times Y\). By the cited endpoint constructibility, there is a dense open subset of the irreducible \(Y\) on which both endpoints are constant, say \(a^-\le a^+\). Semicontinuity gives at every closed point

\[
\phi_\sigma^-(E_y)\le a^-,
\qquad
\phi_\sigma^+(E_y)\ge a^+.
\tag{9}
\]

Combining (8) and (9) puts every fiber's HN interval inside

\[
[a^+-W,\ a^-+W].
\tag{10}
\]

Shift the whole equivalence once so that \(a^+\in(0,1]\). Because \(a^-\le a^+\), all point images then have all HN phases in the common interval

\[
[-W,1+W].
\tag{11}
\]

This is a single global integral shift. Independently shifting each point image would not produce a morphism from \(Y\) to one bounded part of moduli.

## A bounded open moduli space

Fix a compact generator \(G\) of \(D_{\mathrm{qc}}(X)\). Phase orthogonality applied to (11), and then Calabi–Yau duality, show that

\[
\operatorname{Ext}^j(G,E_y)=0
\quad\text{unless}\quad
\phi_\sigma^-(G)-1-W
\le j\le
\phi_\sigma^+(G)+3+W.
\tag{12}
\]

For every remaining integer \(j\), the mass–Hom bound applied to \(E_y[j]\) gives

\[
\dim\operatorname{Ext}^j(G,E_y)\le C_GM.
\tag{13}
\]

The bounds are independent of \(Y\), \(\Phi\), and \(y\). By [Toën–Vaquié, Proposition 3.20 and Corollary 3.31](https://www.numdam.org/item/10.1016/j.ansens.2007.05.001.pdf), these generator Ext bounds define a finite-type open part of perfect-complex moduli. Restricting to simple universally gluable objects and removing scalar automorphisms gives one finite-type algebraic space \(\mathcal M_M\), by their Corollary 3.22. It contains every normalized fiber in (2).

For any equivalence \(\Phi\), its point family defines an open immersion

\[
Y\lhook\joinrel\longrightarrow\mathcal M_{\mathrm{simp}}(X).
\tag{14}
\]

This is the point-locus argument used in the single-point note: length-one sheaves form the open substack \(Y\times B\mathbf G_m\) in perfect-complex moduli on \(Y\), the equivalence transports that substack to \(X\), and rigidification removes \(B\mathbf G_m\).

All closed points of the image (14) lie in the open \(\mathcal M_M\). The preimage of its complement is closed in \(Y\), so it is empty. Therefore (14) factors as an open immersion into \(\mathcal M_M\). Its image is a proper open subspace isomorphic to \(Y\). The finite proper-open lemma now proves the theorem.

This counts actual models directly in the nonseparated simple-object space. It does not pass through birational classes or require a regular extension to a separated stable-object moduli space.

## An attained height on the original model

For a fixed original partner \(Y\), define

\[
H_\sigma(Y)=
\inf_{\Phi:D^b(Y)\simeq D^b(X)}
\sup_{y\in Y}
m_\sigma\bigl(\Phi(\mathcal O_y)\bigr).
\tag{15}
\]

There is no replacement of \(Y\) by a birational model in this definition. Both the inner supremum and the outer infimum are attained, and \(H_\sigma(Y)<\infty\).

To prove finiteness for a fixed presentation, choose compact perfect generators \(G_X,G_Y\). Their external product generates \(\operatorname{Perf}(X\times Y)\), by [Bondal–Van den Bergh, Lemma 3.4.1](https://arxiv.org/pdf/math/0204218#page=15). Hence the fixed kernel \(P\) is obtained from \(G_X\boxtimes G_Y\) by a finite construction using shifts, finite sums, cones, and direct summands. The total cohomology dimension of \(Li_y^*G_Y\) is uniformly bounded on the quasicompact \(Y\). Accordingly,

\[
m_\sigma\bigl(G_X\otimes Li_y^*G_Y\bigr)
=m_\sigma(G_X)\sum_j\dim H^j(Li_y^*G_Y)
\tag{16}
\]

is uniformly bounded. The mass triangle inequality, shift invariance, and additivity on direct sums propagate a finite bound through the construction of \(P\). Thus each fixed kernel has a uniform finite fiber-mass bound.

Next, full support makes the mass spectrum locally finite. For any \(B>0\), an object of mass at most \(B\) has at most \(\lfloor B/c\rfloor\) HN factors. Their numerical classes lie in the finite set

\[
\{v\in K_{\mathrm{num}}(X):\|v\|\le B/c\}.
\tag{17}
\]

Its mass is a sum of at most \(\lfloor B/c\rfloor\) numbers from the finite list of absolute central charges of these classes. Therefore only finitely many masses occur below \(B\).

The fiber masses of a fixed kernel are thus a nonempty finite set, so their supremum is a maximum. The set of these maxima, as \(\Phi\) varies, is nonempty and contained in the same locally finite positive mass spectrum. It has a least member. This proves both attainment assertions in (15).

Combining attainment with the main theorem gives

\[
\boxed{
\#\{Y/\!\simeq:H_\sigma(Y)\le M\}<\infty
\quad\text{for every }M>0.
}
\tag{18}
\]

Thus any sequence of pairwise nonisomorphic smooth projective partners must have \(H_\sigma(Y)\to\infty\), including a sequence entirely inside one birational class. The conclusion concerns isomorphism classes, so it also bounds the number of deformation classes in each sublevel.

## Separation of different birational models

Use the condition \(\tau\) from the [point-minimum selection obstruction](general-point-minimum-selection-obstruction.md). It has a uniform \(\eta>0\) such that point shifts have mass one and every other nonzero object has mass at least \(1+\eta\).

**Corollary.** For every smooth projective partner \(Y\),

\[
H_\tau(Y)=1\quad\Longleftrightarrow\quad Y\simeq X,
\qquad
Y\not\simeq X\ \Longrightarrow\ H_\tau(Y)\ge1+\eta.
\tag{19}
\]

Indeed, the identity gives \(H_\tau(X)=1\). If \(H_\tau(Y)<1+\eta\), an attaining equivalence sends every point of \(Y\) to a point shift. Openness of the flat length-one sheaf locus makes the shift locally constant; connectedness makes it one global shift. After removing it, the entire family gives an open immersion \(Y\to X\), using (14). As \(Y\) is proper and \(X\) separated, its image is also closed. Connectedness of \(X\) makes the image all of \(X\), so \(Y\simeq X\).

For the nonisomorphic projective flop pair in the cited note, the one-point height is one on both models, while the height in (15) is at least \(1+\eta\) on the other model. Thus the new quantity detects the special fibers that the one-point minimum omits.

## Remaining global step

The fixed-kernel bound obtained from a generator depends on that kernel and on its finite construction. It supplies no common bound as the original model and equivalence vary. The theorem proves finite sublevels, not a bounded set of possible levels.

For a fixed category \(D^b(X)\), actual partner finiteness is now equivalent to a uniform upper bound on \(H_\sigma\): one implication is (18), and the other uses finiteness and the finite value of (15) on each partner. This reformulation accommodates unstable fibers and nonregular minimizing maps on the original model. A successful mass-selection mechanism would have to bound the entire point family after choosing its equivalence.

No such uniform selection bound, and no sequence with unbounded optimized whole-family mass, has been constructed here. The unrestricted deformation-finiteness question remains unresolved.
