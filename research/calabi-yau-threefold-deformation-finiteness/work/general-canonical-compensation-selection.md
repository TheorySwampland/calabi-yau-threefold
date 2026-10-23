# Canonical compensation with reducible flopping fibers

Date: 2026-10-23. Status: derived extension of plane compensation to arbitrary reducible fibers in a finite smooth extremal-flop history. For a rational effective initial class, the required history is obtained from rationality of the negative part and the existing Chern-height descent. This proves movable Chern nonnegativity for a canonical target obtained by contracting one exceptional plane. Multiple fixed exceptional primes remain a separate obstacle. The results remain subject to mathematical review; unrestricted deformation finiteness is unresolved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold and \(E\simeq\mathbb P^2\) a divisor with normal bundle \(\mathcal O_E(-3)\). Suppose

\[
L=P+aE,\qquad N_\sigma(L)=aE,\qquad a>0,
\qquad L|_E\equiv0.
\tag{1}
\]

Put \(b=3a\), so \(P|_E=bh\). Then the following statements hold.

* If \(P\) admits a finite directed sequence of smooth projective extremal flops to a nef class \(P_r\) with \(\nu(P_r)\ge2\), then \(c_2(X)L\ge0\). Every contraction in the sequence may have several exceptional fibers, and each fiber may have several irreducible components.
* The same conclusion holds when \(P_r\) has numerical dimension one and lies on a numerically semiample ray. Under the [accepted numerical-semiampleness input](../input/README.md), rational \(L\) needs no endpoint-dimension restriction.
* If \(L\) is rational and \(\mathbb Q\)-effective, the finite-history hypothesis is unnecessary: its negative part is rational, and its positive part admits the required finite smooth flop sequence.

The first two statements extend [the history-compensation theorem](general-exceptional-history-compensation.md#result). The new local ingredient is a positive-root argument: a flop term using more than two thirds of the available local Chern cost must be the unique exceptional curve of an ordinary Atiyah germ. Thus the exceptional step in the existing proof is automatically isolated, even when all other steps have reducible fibers.

As a consequence, let \(f:X\to Y\) contract precisely the plane \(E\), and define the intrinsic Chern functional by

\[
c_Y(D)=c_2(X)f^*D.
\tag{2}
\]

Then

\[
\boxed{\ c_Y(D)\ge0
\quad\text{for every }D\in\overline{\operatorname{Mov}}(Y).\ }
\tag{3}
\]

This includes every subcone obtained by retaining specified curve-annihilator constraints. It does not assert that the pullback of a movable divisor is movable.

## Local cost with several curve components

Consider one exceptional fiber of a smooth threefold flopping contraction. Its local contraction is a crepant resolution of an isolated cDV singularity. Write \(C_1,\ldots,C_s\) for its actual irreducible exceptional curves. These generate the local curve lattice freely. Let \(n_\beta\) denote the local genus-zero GV multiplicity of a positive curve class \(\beta\).

[Nabijou–Wemyss, *GV and GW invariants via the enhanced movable cone*, version 2, Theorem 1.2 and Corollary 3.1](https://arxiv.org/pdf/2109.13289) identifies the support of these multiplicities: \(n_\beta\) is a positive integer exactly when \(\beta\) is a nonzero restricted positive ADE root. Restriction deletes a specified subset of simple-root coordinates; the retained simple roots correspond to the actual curves \(C_i\). In particular

\[
n_{[C_i]}\ge1
\quad\text{for every actual component }C_i.
\tag{4}
\]

The local deformation in §2.6 and Appendix A of the same paper separates the exceptional locus into ordinary \((-1,-1)\)-curves and retains their degrees against divisor classes. Combining this with the local conservation argument in [Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Proposition 2.1 and its proof](https://arxiv.org/pdf/alg-geom/9707008) gives

\[
(D^+)^3=D^3-\sum_\beta n_\beta(D\beta)^3,
\qquad
c_2(X^+)D^+=c_2(X)D+2\sum_\beta n_\beta D\beta.
\tag{5}
\]

The sums are taken over all exceptional fibers and their local classes. For an extremal contraction, this is also a refinement of Wilson's displayed one-ray formulas: one simply keeps the local terms separate before aggregating their images in the global curve lattice. No independence of the global classes \([C_i]\) is required.

For a directed divisor \(P\), put

\[
w_\beta=-P\beta>0,
\qquad s=\sum_\beta n_\beta w_\beta.
\tag{6}
\]

Here \(s\) may refer either to one germ or, with all fibers included, to one whole step. From (4) and the inverse version of (5), the cost of a step satisfies

\[
s\ge -PC_i,
\qquad s\ge P^+C_j^+
\tag{7}
\]

for each forward component \(C_i\) and each inverse component \(C_j^+\). Both right-hand sides are positive. These are the creation and subsequent-contraction estimates needed for the history argument.

## An expensive root is an isolated Atiyah curve

Fix one germ and its cost \(s\). Suppose a local term has degree \(u=w_\beta\) satisfying

\[
u>\frac{2s}{3}.
\tag{8}
\]

First, \(n_\beta=1\), since a multiplicity at least two would give \(s\ge2u\).

Next, \(\beta\) must be one retained simple-root vector. To prove this, choose a positive ADE root \(\alpha\) restricting to \(\beta\). Every nonsimple positive root can be decreased by a simple root while remaining positive, so choose a descending chain to a simple root. If \(\beta\) is not a retained simple-root vector, follow this chain to its first subtraction at a retained node. Earlier subtractions have zero restriction. At that step,

\[
\beta=\gamma+e_i,
\tag{9}
\]

where \(\gamma\ne0\) and both \(\gamma,e_i\) are restricted positive roots. If \(\gamma\ne e_i\), these are two distinct additional positive GV terms and their degrees sum to \(u\). Thus \(s\ge2u\). If \(\gamma=e_i\), the additional term has degree \(u/2\), so \(s\ge3u/2\). Either conclusion contradicts (8).

Write therefore \(\beta=e_i=[C_i]\). If the germ contained another component \(C_j\), take the unique Dynkin path between the corresponding retained nodes. The sum of the simple roots along this path is a positive root. Its restriction contains both \(e_i\) and \(e_j\), so its positive GV term has degree strictly greater than \(u\). Together with the term \(e_i\), it would give \(s>2u\), again impossible. The germ therefore contains only \(C_i\).

Finally, this single curve has degree-one GV multiplicity one. By [Toda, *Non-commutative width and Gopakumar–Vafa invariants*, Definition 2.4](https://arxiv.org/pdf/1411.1505), this multiplicity is the length of the local Hilbert-scheme component at the curve. Length one makes its tangent space zero, so \(H^0(C_i,N_{C_i/X})=0\). Adjunction and splitting on \(\mathbb P^1\) then give

\[
N_{C_i/X}\simeq\mathcal O_{\mathbb P^1}(-1)
\oplus\mathcal O_{\mathbb P^1}(-1).
\tag{10}
\]

Thus (8) forces one ordinary Atiyah germ. This conclusion comes from the complete root configuration, without enumerating contraction formats.

## The history estimate with reducible fibers

For a finite directed history, define the total half Chern cost by

\[
S=\frac{c_2(X)P-c_2(X_r)P_r}{2}
  =\sum_{i,\beta}n_{i,\beta}w_{i,\beta}.
\tag{11}
\]

Keep every irreducible inverse exceptional curve created by earlier steps as a marked curve until it is itself contracted. Degree monotonicity for surviving curves holds for an arbitrary directed flop, by the common-resolution negativity argument. Inequality (7) bounds both the positive creation degree and the magnitude of the negative degree at a later contraction by the corresponding whole-step cost.

Suppose one step has an isolated ordinary Atiyah fiber \(\Gamma\), of cost \(u\), with \(2u>S\). Any other exceptional fibers of that step are disjoint from \(\Gamma\).

If a different surviving marked curve \(D\) meets \(\Gamma\), it cannot be contracted in this same step: every other contracted component belongs to a disjoint fiber. Let \(v\) be its degree immediately after its creation. Just before the Atiyah step its degree is at most \(v\), and the local Atiyah calculation decreases it by at least \(u\). Changes near other fibers can only decrease it further. Since \(v\le S-u<u\), its new degree is negative, at most \(v-u\). It must subsequently be contracted before the nef endpoint, at cost at least \(u-v\). The creation, present, and later steps are distinct, so

\[
S\ge v+u+(u-v)=2u,
\tag{12}
\]

a contradiction.

The Atiyah curve cannot itself be a surviving marked curve. If it were, its positive creation degree must have become negative during the preceding history. Take the last preceding step whose exceptional locus meets it. Properness over the corresponding contraction point forces its new transform to meet at least one inverse exceptional component. Subsequent steps avoid the curve, so this inverse component survives and their intersection persists. It is a different surviving marked curve, contradicting the preceding estimate.

Taking the union of all surviving inverse components therefore gives exactly the same common-isomorphism-open construction as in [the preceding history lemma](general-exceptional-history-compensation.md#the-common-isomorphism-open-set). The expensive Atiyah curve lies entirely in that open set. No ordering or separate analytic flop of the components is used; all intermediate models remain the given projective models.

## Completion of compensation

The mixed-intersection calculation uses only the polarized cubic and Chern formulas (5), so it remains valid with local classes \(\beta\) retained separately. If \(c_2(X)L<0\), it gives

\[
S<b,
\qquad \sum nku^2=b^2,
\qquad \sum nk^2u\le3b.
\tag{13}
\]

The established numerical argument then supplies one local term with

\[
n=1,\qquad k=E_i\beta=2,
\qquad \frac{2b}{3}<u\le\frac{5b}{7}.
\tag{14}
\]

If \(s\) is the cost of its own germ, then \(s\le S<b\), so \(u>2s/3\). The local root lemma proves that this germ is an isolated ordinary Atiyah fiber, whose actual exceptional curve is \(\beta\). The preceding history estimate applies because \(2u>S\).

Consequently the curve lies in the common isomorphism open set with the original model. If it lies inside the transform of \(E\), it returns to a complete plane curve of positive \(P\)-degree, a contradiction. Otherwise, its length-two contact with the transformed plane returns to a length-two subscheme of the original plane. The line through that subscheme survives all preceding steps and has current degree at most \(b\). The Atiyah step decreases this degree by at least \(2u\).

The line cannot be a contracted component in another fiber of this same step because it meets \(\Gamma\). It must be contracted later, at cost at least \(2u-b\). Hence

\[
S\ge u+(2u-b)=3u-b>b,
\tag{15}
\]

contradicting (13). This proves compensation for arbitrary reducible flopping fibers. The numerically semiample dimension-one argument and the rational-initial-class repeated-root argument in [the preceding note](general-exceptional-history-compensation.md#a-rational-initial-class) use only the same formulas, so they apply without change.

## Obtaining the finite history for an effective rational class

Suppose \(L\) is rational and \(\mathbb Q\)-effective. Choose \(G\ge0\) with \(G\sim_{\mathbb Q}L\), and a small rational \(\epsilon>0\) such that \((X,\epsilon G)\) is klt. A terminating three-dimensional LMMP for \(K_X+\epsilon G\) reaches a nef minimal model: this divisor is pseudoeffective, so a Mori fiber outcome is excluded. One may use [Birkar–Hu, *On log minimal models and Zariski decompositions II*, Corollary 1.5](https://arxiv.org/pdf/1302.4015), with polarized summand zero.

On a common resolution \(p:W\to X\), \(q:W\to Z\), write

\[
p^*(K_X+\epsilon G)=q^*A+F,
\tag{16}
\]

where \(A\) is nef and rational, and \(F\ge0\) is a rational \(q\)-exceptional divisor. The exceptional-divisor and pushforward properties of the \(\sigma\)-decomposition, stated in Lemma 4.1 of the same source, give

\[
N_\sigma(L)=\epsilon^{-1}p_*F.
\tag{17}
\]

Thus the coefficient \(a\) in (1) is rational, and \(P\) is a rational closed movable class. Apply the existing [rational Chern-height descent](general-exceptional-selection.md#rational-boundary-descent) to \(P\). It produces a finite directed sequence of smooth projective extremal flops to a nef class. Reducible exceptional fibers are now covered by the compensation theorem above.

This argument uses the nef minimal model and its exceptional pullback formula. It does not infer rationality of a boundary \(\sigma\)-coefficient solely from finite generation of a section ring. No bigness or positive Iitaka dimension is assumed. For a merely pseudoeffective real initial class, the finite-history hypothesis has not been removed here.

## Positivity on the canonical movable cone

Let \(f:X\to Y\) be the contraction in (2). Begin with a rational movable divisor \(D\) having an effective multiple whose linear system has no fixed divisorial component. Its pullback \(L=f^*D\) is \(\mathbb Q\)-effective and satisfies \(L|_E\equiv0\). Any fixed prime of the pullback must be exceptional, since its image otherwise would be a fixed prime of the movable system on \(Y\). Therefore

\[
N_\sigma(L)=aE\qquad\text{for some }a\ge0.
\tag{18}
\]

If \(a=0\), \(L\) is closed movable on \(X\), and smooth movable Chern nonnegativity gives \(c_Y(D)\ge0\). If \(a>0\), the effective-rational result above gives the same conclusion. Linearity then proves nonnegativity on the cone generated by these movable divisors, and continuity gives (3) on its closure. The approximation is performed in the whole movable cone after proving positivity there; it makes no unsupported assertion about effective approximation inside an arbitrary constrained subspace.

In particular, for any collection of actual curve classes \(\Gamma_\lambda\) retained from earlier face descent,

\[
c_Y\ge0\quad\text{on}\quad
\overline{\operatorname{Mov}}(Y)
\cap\bigcap_\lambda\Gamma_\lambda^\perp.
\tag{19}
\]

Those equations remain part of the cone. Neither their removal nor a rational Chern-null selector is inferred from nonnegativity alone. More generally, the argument applies to an individual rational effective pullback under a crepant morphism with additional exceptional primes whenever its actual negative part has the single plane support in (18).

## Why several fixed planes require a new estimate

Suppose instead that the initial fixed part is \(\sum_{i=1}^m a_iE_i\), where the \(E_i\) are pairwise disjoint exceptional planes, and write \(b_i=3a_i\). Then the required compensation is

\[
c_2(X_r)P_r+2S\ge2\sum_i b_i.
\tag{20}
\]

For an endpoint of numerical dimension at least two, orthogonality gives \(P_r^2E_{i,r}=0\) for each fixed component. The full Hodge inequality, applied to their real span, yields the matrix budget

\[
H:=\bigl(P_rE_{i,r}E_{\ell,r}\bigr)_{i,\ell}
=\sum_j n_j u_j k_jk_j^{\mathsf T}
-3\operatorname{diag}(b_1,\ldots,b_m)\ \preceq\ 0,
\tag{21}
\]

where \(k_j=(E_{1,j}\beta_j,\ldots,E_{m,j}\beta_j)\). The quadratic moments are

\[
\sum_j n_j k_{i,j}u_j^2=b_i^2.
\tag{22}
\]

These joint budgets do not force \(S\ge\sum_i b_i\). For example, take two equal values \(b_1=b_2=b\) and one ordinary term with \(u=b\), \(k=(1,1)\). Then (22) holds and

\[
H=b\begin{pmatrix}-2&1\\1&-2\end{pmatrix}\prec0,
\qquad S=b<2b.
\tag{23}
\]

This is a numerical obstruction to adding the single-plane cost estimates, not a counterexample to (20) or a claimed construction of a global threefold. It shows why a shared flop cost must be supplemented by a quantitative contribution from \(c_2(X_r)P_r\).

There is a geometric certificate for such a contribution. Suppose that, after \(P_r\)-trivial smooth flops, there is a canonical contraction \(g:Z\to T\) with \(P_Z=g^*\beta\), and that the relevant exceptional configuration maps to curves or points. The [canonical Chern comparison](general-canonical-null-selection.md#the-singular-curve-correction), together with nef orbifold Chern nonnegativity, gives

\[
c_2(Z)P_Z\ge
\sum_C\left(r_C+1-\frac1{|G_C|}\right)\beta C.
\tag{24}
\]

Here \(C\) ranges over singular curves, \(G_C\) is the transverse finite surface group, and \(r_C\) is the number of exceptional curves on the transverse minimal resolution. Each curve is counted once with its complete transverse configuration. Thus (20) follows if

\[
2\left(\sum_i b_i-S\right)
\le\sum_C\left(r_C+1-\frac1{|G_C|}\right)\beta C.
\tag{25}
\]

The subsequent [shared exceptional theorem](general-shared-exceptional-selection.md) constructs the compatible endpoint contraction for every finite fixed support with rational nef positive part, together with a smooth crepant model. This removes the existence assumption from the shared identity. The total inequality (25) remains unproved. Bounds obtained separately for individual exceptional primes can count the same image curve repeatedly, so they cannot simply be added. The continuation also proves positive orbifold cost for primitive four-weight walls and shows that intrinsic Chern degree need not decrease across such a wall.

The new result therefore removes reducible flopping fibers as an obstacle to the single-plane argument and proves actual canonical movable positivity in that setting. Multiple fixed components, and general constrained rational selection on canonical targets, remain distinct unresolved steps.
