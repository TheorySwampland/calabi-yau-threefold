# Finite-model descent of the canonical field

Date: 2026-10-28. Starting state: `7c2b350`. Status: new divisor descent on an actual finite model, with a concrete quadratic Picard-one endpoint and its Cartier-index obstruction; pending separate mathematical review. A finite model is not produced for every remaining cubic or quartic canonical field.

Let $X$ be a smooth strict projective Calabi–Yau threefold, $H$ its actual integral nef-big minimum movable-volume selector, and $V=H^3$. Retain the [actual adjoint section space](jet-adjoint-section-field.md)

$$
U\subseteq A\subseteq H^0(X,H),\qquad
R=\mathbf C(a/a_0:a\in A)\subseteq F=\mathbf C(X).
$$

Section atomicity gives no common prime divisor for $A$. The field extension has finite degree $d$ in the three-dimensional-image branch. The discussion below concerns the remaining low-degree fields, especially $2\le d\le4$; it does not infer that every nonruled generic surface image makes the total field nonuniruled.

## What canonical-form descent supplies

The separate [canonical-core argument](low-degree-canonical-core.md) proves the following consequence of Beauville's positive-geometric-genus case. If the smooth geometric canonical image of the actual generic surface has positive geometric genus, all its canonical forms descend. Writing the residue form as

$$
\omega_a=(a/s_0)\,\Omega_X/dt,
$$

and choosing a downstairs form $\theta$ pulling back to $\omega_{a_0}$, one obtains

$$
\Omega_X=(s_0/a_0)\,dt\wedge\theta,
\qquad t,s_0/a_0\in R.
\tag{1}
$$

Thus the nowhere-zero source three-form descends to a rational three-form of $R$. On any smooth projective model of $R$ it is regular: a negative valuation downstairs would remain negative after finite pullback, because the top-form order becomes $e\,\operatorname{ord}+(e-1)$. Its pullback to a smooth resolution of $X$ is regular.

Consequently the target field has $h^{3,0}=1$ and Kodaira dimension zero, and its good minimal model can be taken with Cartier trivial canonical divisor. These conclusions do not remove ramified divisors exceptional over the original $X$. Such a divisor may dominate a genuine divisor of a chosen target model. Therefore neither quasi-étaleness of its normalization in $F$ nor Kodaira dimension zero of the normal closure follows from (1) alone.

## An actual finite model forces divisor descent

**Proposition.** Suppose the field inclusion $R\subset F$ is realized by a finite surjective morphism

$$
q:X\longrightarrow T
\tag{2}
$$

to a normal projective variety. Then there is an effective integral Weil divisor $B$ on $T$ such that

$$
\boxed{q^*B=\operatorname{div}(a_0),\qquad
dB\text{ is Cartier},\qquad B\text{ is nef and big},\qquad B^3=V/d.}
\tag{3}
$$

Here $q^*B$ first denotes divisorial pullback; the Cartier assertion then makes it the usual rational Cartier pullback. In particular $\mathcal O_X(q^*B)\simeq\mathcal O_X(H)$. The proposition also applies on a smooth Calabi–Yau flop model when (2) is finite there, the transformed subsystem still has trace $H$, and that trace is nef on the chosen model.

**Proof.** Put $D_0=\operatorname{div}(a_0)$ and $f_a=a/a_0\in R$. Fix a prime divisor $P$ of $T$, with prime divisors $E_i$ above it, ramification indices $e_i$, and coefficients $n_i=\operatorname{mult}_{E_i}D_0$. Since $A$ has no fixed prime,

$$
0=\min_{a\in A}\operatorname{mult}_{E_i}\operatorname{div}(a)
=n_i+e_i\min_{a\in A}\operatorname{ord}_P(f_a).
\tag{4}
$$

Hence $n_i/e_i$ is the same nonnegative integer for every sheet above $P$. Define that integer to be the coefficient of $P$ in $B$. Finiteness ensures that every source prime lies over a target prime, so (4) gives $D_0=q^*B$ globally. This proof does not assume Galoisness.

To prove $dB$ Cartier, fix a point of $T$. The Cartier divisor $q^*B$ has a single rational local equation near its finite inverse image: trivialize its invertible sheaf over the corresponding semilocal scheme. The norm of that equation has divisor

$$
q_*q^*B=dB
$$

after shrinking around the target point. Thus $dB$ is Cartier everywhere. Finally, nefness descends under a finite surjection, and the intersection formula gives $V=dB^3$. A nef divisor with positive top self-intersection is big. $\square$

The same valuation calculation makes $A$ the pullback of a section subspace of the reflexive sheaf $\mathcal O_T(B)$. At selected very general points lying in the étale locus of (2), the imposed source jets descend with the same orders to their distinct images. This records compatible geometric data; no further packing contradiction or source-volume bound is asserted here.

The finiteness hypothesis is the substantive gate. A resolution of a rational map need not satisfy it over the original source, and the proof fails exactly when a target prime has extension valuations exceptional over $X$. Replacing (2) by a generically finite rational map would discard those sheets from (4).

## The quadratic Picard-one endpoint

Assume $d=2$ and $\rho(X)=1$. The quadratic field extension has a unique deck involution $\tau\in\operatorname{Bir}(X)$. A smooth Picard-one Calabi–Yau has no projective flop, so its birational self-maps are regular; this is the inherited [Picard-one regularity lemma](incidence-cover-boundedness.md#picard-number-one-on-the-common-cover-produces-a-map). Therefore

$$
q:X\longrightarrow T=X/\langle\tau\rangle
$$

is an actual projective finite quotient with function field $R$. The proposition applies without an additional finite-model assumption.

If (1) holds, $\tau$ preserves $\Omega_X$. It cannot fix a divisor pointwise, since its normal eigenvalue there would be $-1$. Thus the quotient is quasi-étale. Local stabilizers lie in $\operatorname{SL}_3$, so the quotient is Gorenstein canonical and $K_T\sim0$. This produces a genuine finite $K$-trivial endpoint on the new field in the positive-geometric-genus quadratic Picard-one case.

Its polarization still has a necessary index qualification. Formula (3) gives an integral Weil divisor $B$ with

$$
q^*B\sim H,\qquad B^3=V/2,\qquad2B\text{ Cartier}.
\tag{5}
$$

If $B$ is Cartier and a projective crepant resolution $Z\to T$ is available, its pullback is an integral nef-big divisor of volume $V/2$ on the new smooth Calabi–Yau field. That is a genuine integral-volume decrease across fields, not a contradiction to the minimum on the original $X$. It is not the small moving cube on a nonminimal blowup discussed in the previous batch.

If $B$ has Cartier index two, however, the universally available Cartier divisor is $2B$, with

$$
(2B)^3=4V.
\tag{6}
$$

Atomicity excludes fixed prime divisors; it does not make the descended Weil divisor Cartier at quotient curves. Thus (5) alone does not give an integral-volume descent. Nor does this note assert a reverse Hodge comparison from a bounded quotient to its source; that requires the separate quotient and fixed-locus analysis.

## Scope of the global factorization theorem

[Kollár–Larsen, *Quotients of Calabi–Yau varieties*, Theorem 14, Remark 15, and the proof on pp. 7–9](https://arxiv.org/pdf/math/0701466) does not fill the missing cubic or quartic finite-model step. Its source cover is quasi-étale, hence étale for smooth $X$, and its product factorization retains a generically finite map to the target. In equal dimensions the positive-dimensional fibre factor disappears. Its proof first passes to the target normalization relevant to the connected-fibre part, which does not classify the original extension $R\subset F$. Remark 15 explicitly excludes an automatic Galois conclusion.

Thus simply connectedness or finite fundamental group does not convert the stated factorization into a finite quasi-étale model for the original low-degree field. The present concrete endpoint is the quadratic Picard-one case, where the actual deck involution is regular. Beyond that case, and beyond the Cartier subcase of (5), no new source selector or unrestricted Hodge bound has been obtained.
