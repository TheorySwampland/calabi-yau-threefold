# Chern compensation through an arbitrary simple-flop history

Date: 2026-10-23. Status: derived plane compensation for an arbitrary finite directed history of smooth simple flops, with nef endpoint of numerical dimension at least two or on a numerically semiample ray. The accepted numerical-semiampleness input also gives the result for rational initial classes without an endpoint-dimension restriction. The argument closes the changed-surface double-contact case left in the preceding batch. New results remain subject to mathematical review; general canonical-target positivity and deformation finiteness remain unresolved.

Subsequent update: [reducible-fiber compensation](general-canonical-compensation-selection.md) removes the single-curve restriction from every flop in the history. Restricted-root positivity forces the expensive term itself to be an isolated ordinary Atiyah curve. For rational effective initial classes, rationality of the negative part supplies a finite smooth history; this proves movable Chern nonnegativity for a target obtained by contracting one plane.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, and let \(E\simeq\mathbb P^2\) have normal bundle \(\mathcal O_E(-3)\). Suppose

\[
L=P+aE,\qquad N_\sigma(L)=aE,\qquad a>0,
\qquad L|_E\equiv0.
\tag{1}
\]

Write \(P|_E=bh\), so \(b=3a>0\). Assume that \(P\) admits a finite directed sequence of flops between smooth projective threefolds, that the exceptional locus on each side of every flop is a single smooth rational curve, and that its final transform \(P_r\) is nef with \(\nu(P_r)\ge2\). Then

\[
\boxed{\ c_2(X)L=c_2(X)P-2b\ge0.\ }
\tag{2}
\]

There is no restriction on how the transform of \(E\) changes during the sequence. It can acquire exceptional curves, undergo contractions, or become nonnormal. Flops of greater length and width are allowed. The sole exceptional numerical candidate supplied by the previous [mixed-intersection argument](general-constrained-canonical-selection.md#one-exceptional-weighted-term) is an ordinary Atiyah flop; the new argument controls its entire preceding history.

The same conclusion holds when \(\nu(P_r)=1\) and \(P_r\) is a positive real multiple of a numerically semiample rational class. Moreover, under the numerical-semiampleness theorem explicitly [accepted by this unit](../input/README.md), it holds whenever \(L\) is rational, with no extra assumption on \(\nu(P_r)\). The proof of this additional statement is given below and is separated from the preceding unconditional geometric argument.

The geometric input is a general estimate for curves created by earlier flops. A sufficiently expensive Atiyah step cannot meet any such surviving curve. It cannot itself be a surviving inverse-flop curve either: its last interaction with another flop would produce a different surviving curve meeting it. Consequently the expensive step occurs entirely in an open set which is still isomorphic to an open set of the original threefold.

## Cost and curve transport

Write the directed sequence as

\[
X_0=X\dashrightarrow X_1\dashrightarrow\cdots\dashrightarrow X_r,
\qquad P_i\in N^1(X_i)_{\mathbb R}.
\tag{3}
\]

At step \(i\), let \(C_i\subset X_i\) and \(C_i^+\subset X_{i+1}\) be the forward and inverse exceptional curves. Thus

\[
P_iC_i<0,\qquad P_{i+1}C_i^+>0.
\]

Define the half Chern cost of this step and the total cost by

\[
s_i=\frac{c_2(X_i)P_i-c_2(X_{i+1})P_{i+1}}2,
\qquad S=\sum_{i=0}^{r-1}s_i.
\tag{4}
\]

The local Chern formula used in the [preceding calculation](general-constrained-canonical-selection.md#the-mixed-intersection-budget), applied on both sides, gives

\[
s_i=(-P_iC_i)\sum_{d\ge1}d\,n_{i,d}
    =(P_{i+1}C_i^+)\sum_{d\ge1}d\,n^+_{i,d}.
\tag{5}
\]

The degree-one multiplicity on each side is at least one; see [Toda, *Non-commutative width and Gopakumar–Vafa invariants*, Remark 1.4 and Definition 2.4](https://arxiv.org/pdf/1411.1505). Therefore

\[
s_i\ge -P_iC_i>0,
\qquad s_i\ge P_{i+1}C_i^+>0.
\tag{6}
\]

The inverse formula is useful here: no identification of primitive lattice generators, and no assertion that the actual curve degrees on the two sides have equal absolute value, is needed.

Two standard transport properties will be used.

* If an irreducible curve survives a directed flop, its degree against the transformed divisor cannot increase. On a common resolution, the old pullback minus the new pullback is effective and exceptional over the old model. The strict transform of a surviving curve is not contained in this effective divisor, which proves the inequality. If the curve is disjoint from the flopping locus, the degree is unchanged.
* If a surviving curve meets the forward exceptional curve, its new strict transform meets the inverse exceptional curve. Indeed, its image in the common contraction passes through the contracted point. Properness forces its new strict transform to meet the fiber over that point, which is the unique inverse exceptional curve.

For an ordinary Atiyah flop of a curve \(\Gamma\) with \(P_j\Gamma=-u<0\), the common blowup gives the more precise formula

\[
P_{j+1}D^+=P_jD-mu
\tag{7}
\]

for every distinct surviving irreducible curve \(D\), where \(m\ge0\) is its total intersection multiplicity with the blowup center. In particular \(m\ge1\) when \(D\) meets \(\Gamma\). At an ordinary Atiyah step, \(s_j=u\).

## An expensive step cannot meet a surviving inverse curve

Call an inverse exceptional curve created by an earlier step, and subsequently carried by strict transform without itself being contracted, a surviving inverse curve. Its positive degree immediately after its creation will be denoted by \(v\). By (6), its creation cost is at least \(v\).

Consider an ordinary Atiyah step \(j\), with curve \(\Gamma\), cost \(u\), and

\[
2u>S.
\tag{8}
\]

We first claim that \(\Gamma\) cannot meet a different surviving inverse curve \(D\). Suppose it does, and let \(s_h\) be the cost of the step creating \(D\), so \(h<j\). Its degree just before step \(j\) is at most its creation degree \(v\). Furthermore

\[
v\le s_h\le S-u<u.
\]

Equation (7) gives

\[
P_{j+1}D^+\le v-u<0.
\tag{9}
\]

As long as this curve survives subsequent directed flops, its degree cannot increase. Since \(P_r\) is nef, it must be contracted at a later step \(k>j\). The forward inequality in (6) then yields

\[
s_k\ge u-v.
\]

The creation step, step \(j\), and this later contraction are distinct. Consequently

\[
S\ge s_h+s_j+s_k\ge v+u+(u-v)=2u,
\tag{10}
\]

contradicting (8). This argument permits arbitrary intervening simple flops; it does not require that \(D\) remain smooth during the intervening history.

## The expensive curve cannot be an old inverse curve

Suppose next that \(\Gamma\) is itself a surviving inverse curve. Its degree immediately after its creation is positive, whereas its degree just before step \(j\) is \(-u<0\). Hence some intervening flop must meet its strict transform: steps disjoint from it preserve its degree.

Choose the last intervening step \(t<j\) that meets its strict transform. The curve \(\Gamma\) is not contracted at step \(t\), by the definition of its survival. The second transport property shows that its new strict transform meets the inverse exceptional curve \(D_t=C_t^+\).

Every subsequent step before \(j\) is disjoint from the current transform of \(\Gamma\). It is therefore an isomorphism on a neighborhood of that curve, so the intersection with the transform of \(D_t\) persists. Moreover, \(D_t\) cannot be contracted during these steps: a step contracting it would meet \(\Gamma\), contrary to the choice of \(t\). Thus \(D_t\) is a different surviving inverse curve meeting \(\Gamma\) at step \(j\).

This contradicts the preceding estimate. Therefore an Atiyah step satisfying (8) is neither a surviving inverse curve nor incident to one.

## The common isomorphism open set

Let \(B_i\subset X_i\) be the finite union of the surviving inverse curves created before reaching \(X_i\). Then

\[
X_i\setminus B_i\ \simeq\ V_i\subset X_0
\tag{11}
\]

for an open subset \(V_i\), through the specified sequence of inverse birational maps. This follows inductively. At the next step, remove the new inverse exceptional curve, carry the old surviving components by strict transform, and discard an old component if it is the forward flopping curve. On the complement, the new inverse flop is an isomorphism into the previous complement. The resulting image in \(X_0\) is open.

The preceding two sections show that an Atiyah curve satisfying (8) is entirely contained in \(X_j\setminus B_j\). In particular it corresponds to a complete curve on \(X_0\), and divisor degrees on that curve agree under (11).

This is the history-control statement needed below. It supplies actual common neighborhoods of the relevant points and curves. It does not assert that a limiting curve cycle is reduced or attempt to count two independently chosen paths through a resolution.

## Compensation for the plane

Assume, for contradiction, that (2) fails. The preceding [mixed-intersection theorem](general-constrained-canonical-selection.md#the-mixed-intersection-budget) gives

\[
S<b,
\qquad \sum nku^2=b^2,
\qquad \sum nk^2u\le3b.
\tag{12}
\]

Its [exceptional-term analysis](general-constrained-canonical-selection.md#higher-flop-length-cannot-supply-the-exceptional-term) then supplies a unique ordinary Atiyah step \(j\), with

\[
E_j\Gamma=2,
\qquad P_j\Gamma=-u,
\qquad \frac{2b}{3}<u\le\frac{5b}{7}.
\tag{13}
\]

In particular \(2u>S\), so the whole curve \(\Gamma\) lies in the common isomorphism open set (11).

If \(\Gamma\subset E_j\), its image \(\Gamma_0\) in \(X_0\) is a complete curve in the original plane. Correspondence of line bundles on the open set gives

\[
P_j\Gamma=P_0\Gamma_0=b\deg_h(\Gamma_0)>0,
\]

contrary to (13). This also handles the possibility that a positive-incidence flopping curve is contained in the already transformed surface. Such containment cannot be excluded merely from \(E_j\Gamma>0\) on an arbitrary surface.

We may therefore assume \(\Gamma\not\subset E_j\). Its intersection with \(E_j\) is a scheme \(Z\) of length two. Since \(\Gamma\) lies in the common open set, so does \(Z\); under (11), it corresponds to a length-two subscheme \(Z_0\) of the original plane. Choose the line \(\ell\subset E\) containing \(Z_0\). This includes both distinct-point contact and tangency at a single point.

The line has a strict transform through every preceding model. Indeed, its nonempty intersection with the common open set could not survive if the line itself had previously been contracted. The monotonicity of surviving curve degrees gives

\[
P_j\ell_j\le P_0\ell=b.
\tag{14}
\]

Near \(Z\), the strict transform \(\ell_j\) contains the same length-two contact scheme, so the intersection multiplicity in (7) is at least two. Consequently

\[
P_{j+1}\ell_{j+1}\le b-2u<0.
\tag{15}
\]

This line transform must be contracted at a later step before the nef endpoint. That step costs at least \(2u-b\), by degree monotonicity and the forward inequality in (6). Including step \(j\),

\[
S\ge u+(2u-b)=3u-b>b,
\tag{16}
\]

contradicting (12). This proves (2).

## A numerically semiample endpoint of dimension one

Suppose instead that \(\nu(P_r)=1\) and that \(P_r\) is a positive real multiple of a numerically semiample rational class. Its semiample morphism, after Stein factorization, has connected fibers over a projective curve. Write

\[
f:X_r\longrightarrow B,\qquad P_r\equiv\lambda F,
\qquad \lambda>0,
\tag{17}
\]

where \(F\) is the numerical class of a general fiber. We claim that

\[
P_rE_r^2\le0.
\tag{18}
\]

If this fails, the effective divisor \(D=E_r|_F\) on a smooth general fiber has \(D^2>0\). Adjunction gives \(K_F\sim0\), and surface Riemann–Roch makes \(D\) big: its Euler characteristic grows quadratically, while \(h^2(F,mD)=h^0(F,-mD)=0\) for \(m>0\).

This relative bigness implies that \(E_r+MF\) is big for some \(M>0\). One can see this directly by choosing an ample divisor \(A\) on \(X_r\). For some integer \(m>0\), the restriction of \(mE_r-A\) to the generic fiber has a section. The corresponding nonzero direct-image sheaf acquires a global section after a sufficiently positive twist from \(B\). Thus \(mE_r+kf^*H-A\) is effective for some ample \(H\) on \(B\) and \(k>0\), making \(mE_r+kf^*H\) big. Dividing by \(m\) gives the asserted \(M\).

Since \(E_r\) is effective, convexity of the big cone with the pseudoeffective cone now shows that \(E_r+\epsilon F\) is big for every \(\epsilon>0\). For \(0<\epsilon<M\), use

\[
E_r+\epsilon F
=\frac{\epsilon}{M}(E_r+MF)
 +\left(1-\frac{\epsilon}{M}\right)E_r;
\tag{19}
\]

larger \(\epsilon\) follow by adding a nef multiple of \(F\). In particular \(L_r=P_r+aE_r\) would be big. But the divisorial Zariski decomposition and flop invariance of volume give

\[
\operatorname{vol}(L_r)=\operatorname{vol}(P_r)=0,
\tag{20}
\]

a contradiction. This proves (18).

The only place where the earlier argument needed \(\nu(P_r)\ge2\) was the inequality \(P_rE_r^2\le0\). Equation (18) therefore restores exactly the same mixed budget \(\sum nk^2u\le3b\). All subsequent numerical and history estimates apply unchanged, proving (2) in the case (17). This extension needs no rationality of \(a\) or \(\lambda\).

## A rational initial class

Now assume that \(L\in N^1(X)_{\mathbb Q}\), retaining the finite smooth simple-flop hypothesis. The case \(\nu(P_r)\ge2\) is already proved. The nef endpoint cannot have numerical dimension zero: its class would then be zero, as would its strict transform \(P\), contradicting \(P|_E=bh\) with \(b>0\).

Thus only \(\nu(P_r)=1\) remains. If \(P_rE_r^2\le0\), the required budget is already available. Suppose otherwise. Consider the rational cubic

\[
q(t)=(L_r-tE_r)^3\in\mathbb Q[t].
\tag{21}
\]

At \(t=a\), numerical dimension one gives

\[
q(a)=P_r^3=0,
\qquad q'(a)=-3P_r^2E_r=0,
\qquad q''(a)=6P_rE_r^2>0.
\tag{22}
\]

Hence \(q\) is nonzero and \(a\) is a double root. A nonzero rational polynomial of degree at most three cannot have an irrational double root: its minimal polynomial would have degree at least two, and its square would divide \(q\), forcing degree at least four. Therefore \(a\in\mathbb Q\), and

\[
P_r=L_r-aE_r\in N^1(X_r)_{\mathbb Q}.
\tag{23}
\]

Apply Corollary 1.2 of the accepted October 3, 2026 [numerical-semiampleness input](../input/openai/numerical-semiampleness/sections/introduction.tex), with boundary zero on \(X_r\). It supplies a numerically equivalent semiample rational divisor. Consequently \(P_r\) has the fiber description (17), and (18) contradicts \(P_rE_r^2>0\). This proves the budget and hence (2) for rational \(L\).

This use of the accepted input has the same hypotheses as the existing [rational nef reduction](general-semiample-reduction.md#numerical-equivalence-and-torsion). No rationality of the fixed coefficient was assumed: it was forced precisely in the only case where a new semiample representative was needed. If the cubic in (21) vanishes identically, (22) already gives \(P_rE_r^2=0\), so there is no exceptional case hidden by the repeated-root argument.

## Scope

The new result closes the arbitrary-history gap in the preceding plane-compensation theorem. In particular, there is no need to assume that the exceptional surface remains a plane at the expensive step, that its normalization is obtained only by point blowups, or that every relevant curve stays outside it.

For a crepant contraction of this plane, (2) proves nonnegativity of the intrinsic Chern functional on any divisor whose pullback has the decomposition (1) and whose movable part admits the stated smooth simple-flop sequence, provided one of the endpoint hypotheses above holds. Under the accepted input, rational initial classes need no further endpoint hypothesis. The previously known failure of movable crepant pullback is compatible with this conclusion: its fixed exceptional component is paid for by the flop cost.

The remaining dimension-one case has irrational initial class, is not known to lie on a numerically semiample ray, and has \(P_rE_r^2>0\); the second mixed budget is not established there. The proof also does not establish the required finite smooth simple-flop sequence for every real movable class, and it does not cover steps with several exceptional curves. Finally, the starting exceptional configuration here is one plane with the single fixed component in (1); this does not by itself give positivity for arbitrary exceptional configurations on a canonical target.

The [effective inverse-flop curve constraints](general-canonical-face-descent.md#result) in canonical face descent remain relevant. The compensation theorem supplies positivity in the stated case; it neither discards those constraints nor proves the global deformation-finiteness statement.
