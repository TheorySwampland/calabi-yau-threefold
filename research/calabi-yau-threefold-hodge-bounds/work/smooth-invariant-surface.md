# Smooth invariant surface

## Result

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), and let \(D\) be a nonzero nef rational divisor with \(\nu(D)=1\). The following statement does not require a foliation:

\[
\boxed{
\begin{gathered}
S\subset X\text{ a smooth non-uniruled prime divisor},\\
D\cdot S^2=0
\end{gathered}
\quad\Longrightarrow\quad n(D)\le2.
}
\tag{1}
\]

The proof uses a finite sequence of projective \(D\)-trivial ordinary flops to make \(S\) nef, followed by the fibration associated with \(S\).

Apply this to the residual foliation setting:

\[
N_{\mathcal F}=K_{\mathcal F}=kD,
\qquad
\nu(D)=1,
\qquad
c_2(X)D=0,
\qquad
\kappa(D)=-\infty.
\]

The previously established reduction gives \(n(D)=3\); see [Foliation pullback exclusion](foliation-pullback-exclusion.md). If a smooth prime divisor \(S\) is invariant by \(\mathcal F\), adjunction and the singular-curve degree-zero identity give \(DS^2=0\). Therefore

\[
\boxed{\text{Every smooth invariant prime divisor in the residual case is uniruled.}}
\tag{2}
\]

Equivalently, a smooth invariant divisor of nonnegative Kodaira dimension would force the residual semiampleness alternative. This extends the earlier result for an invariant divisor meeting the singular locus in only finitely many points: \(S\) may now contain singular curves of arbitrary scheme multiplicity.

The subsequent [Singular invariant surface](singular-invariant-surface.md) removes the smoothness assumption: every invariant prime divisor in the residual case has uniruled normalization. The argument below remains a direct proof of the smooth case.

The standalone geometric conclusion is \(n(D)\le2\). Its conversion to semiampleness in the residual setting uses the existing numerical-dimension-one nef-reduction result, rather than a theorem stated only for \(\nu(D)=2\).

## Invariant adjunction

Suppose \(S\) is smooth and invariant. The defining morphism of the foliation factors on \(S\) through its conormal line:

\[
N_{\mathcal F}^*|_S
\longrightarrow N_{S/X}^*.
\]

It is nonzero at the generic point. Its divisor of zeros is an effective divisor \(Z_S\) supported on the divisorial part of \(S\cap\operatorname{Sing}(\mathcal F)\). Thus

\[
N_{\mathcal F}|_S
\simeq N_{S/X}\otimes\mathcal O_S(Z_S)
\simeq\mathcal O_S(K_S+Z_S).
\tag{3}
\]

This factorization proves (3) directly, including the multiplicities of \(Z_S\). No log-canonicity of the surface pair \((S,Z_S)\) is asserted or needed. In particular, a weak saddle-node separatrix can have a coefficient greater than one in \(Z_S\).

Every curve supporting \(Z_S\) is a component of the singular curve of \(\mathcal F\). The existing identity \(D[C]=0\), together with nefness, gives degree zero on each such curve. Intersecting (3) with \(D|_S\) yields

\[
0=kD^2S=DS^2+D|_S\cdot Z_S=DS^2.
\tag{4}
\]

Thus the only foliation input needed for (2) is invariance and the degree-zero condition along its singular curves. The subsequent argument is birational geometry of the ambient threefold and the surface.

## Surface minimalization

Assume the hypotheses of (1), and put \(L=D|_S\). By adjunction,

\[
K_S=S|_S,
\qquad
L\cdot K_S=DS^2=0.
\tag{5}
\]

Since \(S\) is non-uniruled, its smooth minimal model \(p:S\to S_0\) has nef canonical divisor. Write

\[
K_S=p^*K_{S_0}+E,
\]

where \(E\) is effective and has strictly positive coefficients on every \(p\)-exceptional curve. Both terms on the right have nonnegative intersection with the nef class \(L\). Equation (5) therefore implies

\[
L\cdot E_j=0
\quad\text{for every exceptional component }E_j.
\tag{6}
\]

In particular, every \((-1)\)-curve on \(S\) is \(D\)-trivial.

An irreducible curve \(T\subset S\) with \(K_S\cdot T<0\) is necessarily a \((-1)\)-curve. Indeed, if \(T^2\ge0\), then \(T\) is nef, which contradicts pseudoeffectivity of \(K_S\). Thus \(T^2<0\). Adjunction gives

\[
2p_a(T)-2=K_S\cdot T+T^2.
\]

Both terms on the right are negative integers, so \(p_a(T)=0\) and \(K_ST=T^2=-1\). Hence \(T\) is smooth and rational. All such curves belong to the exceptional locus of the surface minimalization, so there are only finitely many at each stage.

## Projective flop

Choose a rational \(0<\varepsilon<1\). The pair \((X,\varepsilon S)\) is klt. If \(S\) is not nef, the cone and contraction theorem produces a projective contraction of a \((K_X+\varepsilon S)\)-negative extremal ray. We use the ordinary cone and contraction theorem; a primary source is [Fujino, *Fundamental theorems for the log minimal model program*, Theorem 1.1 and §16](https://arxiv.org/abs/0909.4445).

Every contracted curve is contained in \(S\), since an effective Cartier divisor has nonnegative intersection with a curve not contained in it. By adjunction, it is \(K_S\)-negative, hence a \((-1)\)-curve by the preceding paragraph. These curves form a finite set; consequently the contraction is small. Curves contracted in one step are disjoint: the restriction to \(S\) is birational onto its image, so its exceptional curve configuration is negative definite, whereas two intersecting \((-1)\)-curves would give a nonnegative direction.

For each contracted curve \(T\), the normal sequence is

\[
0\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow N_{T/X}
\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow0.
\]

The extension splits because \(H^1(\mathbf P^1,\mathcal O)=0\). Thus

\[
N_{T/X}\simeq\mathcal O(-1)^{\oplus2}.
\]

The ambient flip for \((X,\varepsilon S)\) is the ordinary crepant flop of these curves. Its target \(X_1\) is smooth and projective, and the strict transform \(S_1\) is the smooth surface obtained by contracting them on \(S\). For the projective threefold flop theorem and its local geometry, see [Kollár–Mori, *Birational geometry of algebraic varieties*, Chapter 6](https://www.cambridge.org/core/books/birational-geometry-of-algebraic-varieties/threedimensional-flops/9058C4A4BCB89F8100831A3927FD1F8D).

By (6) the flop is \(D\)-trivial. On the common blowup, the pullbacks of \(D\) and its strict transform \(D_1\) agree; hence \(D_1\) is nef and has the same numerical and nef dimensions as \(D\). On \(S\), the class \(L\) descends to \(D_1|_{S_1}\), and the surface blowdown formula preserves

\[
D_1S_1^2=0.
\]

The same construction can therefore be repeated. Each step strictly decreases the Picard number of the smooth surface. It terminates with a smooth projective Calabi–Yau threefold \(X'\), a nef transform \(D'\), and a smooth non-uniruled divisor \(S'\) such that

\[
S'\text{ is nef},\qquad
D'S'^2=0,\qquad
\nu(D')=1,\qquad
n(D')=n(D).
\tag{7}
\]

This avoids selecting a potentially nonextremal \((-1)\)-curve and assuming its individual flop is projective. Every step comes from an ambient extremal contraction.

## Fibration of the nef surface

The divisor \(S'\) is effective and nef. Threefold log abundance applied to the klt pair \((X',\varepsilon S')\) makes \(S'\) semiample. The primary theorem is Keel–Matsuki–McKernan, *Log abundance theorem for threefolds*, Duke Math. J. 75 (1994), 99–119, with its [published correction represented by Matsuki's preprint](https://arxiv.org/abs/math/0302360).

Let

\[
f:X'\longrightarrow B
\]

be the connected-fiber morphism defined by a sufficiently divisible multiple of \(S'\).

The divisor \(S'\) cannot be big. To see this directly, a big \(S'\) can be written numerically as \(A+G\), where \(A\) is ample rational and \(G\) is effective. Since \(D'\) and \(S'\) are nef,

\[
D'S'^2
=D'S'A+D'S'G
\ge D'S'A
=D'A^2+D'AG
\ge D'A^2>0,
\]

contradicting (7). Since \(S'\) is a nonzero effective divisor, \(\dim B\) is therefore one or two.

If \(\dim B=2\), then \(S'^2\) is a positive multiple of the class of a general complete curve fiber of \(f\). Equation (7) says that these fibers have \(D'\)-degree zero. They cover a dense open subset of \(X'\), so \(n(D')\le2\).

If \(\dim B=1\), a general fiber \(F\) is a smooth projective surface with

\[
K_F\simeq\mathcal O_F.
\]

Thus \(F\) is a K3 or abelian surface. The nef restriction \(D'|_F\) satisfies

\[
(D'|_F)^2=0.
\]

If it is numerically trivial, every curve on \(F\) has degree zero. Otherwise, on a K3 surface a nef rational isotropic class defines an elliptic pencil after taking a multiple. On an abelian surface, its positive-dimensional connected kernel defines an elliptic quotient, and translates of that kernel have degree zero. The latter statement is numerical: a possible \(\operatorname{Pic}^0(F)\) twist does not affect the null curves, and actual semiampleness of that twisted restriction is not needed.

Consequently, in both surface types, through a very general point of \(F\) there is a complete \(D'\)-null curve. Varying \(F\) gives such curves through a very general point of \(X'\), again implying \(n(D')\le2\). This completes the proof of (1).

## Algebraization input

There is also a precise way for a local surface to enter this argument. [Pereira, *Closed meromorphic 1-forms*, Theorem 7.13, p. 33](https://arxiv.org/pdf/2206.09745#page=33), proves that a semi-global separatrix whose normalized singular intersection is a smooth curve with torsion normal bundle is either algebraic or belongs to a foliation pulled back rationally from a projective surface. The latter possibility is already excluded in the residual setting. Thus such a separatrix algebraizes. If its algebraic closure is smooth and non-uniruled, (2) excludes it.

This criterion requires a convergent semi-global separatrix. It does not algebraize an arbitrary formal weak separatrix or ensure that its algebraic closure has non-uniruled normalization. Smoothness of that closure is no longer needed by the subsequent extension.

## Remaining gap

The proof above uses smoothness to identify the normal bundle with \(K_S\), classify the negative curves as \((-1)\)-curves, and preserve smoothness under the ordinary ambient flops. The subsequent singular-surface argument replaces those steps and closes this particular gap.

For a nonnormal invariant surface with normalization \(\nu:\overline S\to S\), the corresponding bookkeeping has the form

\[
\nu^*N_{\mathcal F}=K_{\overline S}+\Delta,
\qquad
\nu^*S=K_{\overline S}+B,
\]

where \(B\) is the conductor divisor and \(\Delta\) is the foliation different. [Singular invariant surface](singular-invariant-surface.md) proves \(\Delta-B\ge0\) using the branchwise GSV inequality, and uses the minimal resolution of the normalization to control every negative curve through the ambient MMP. It does not require the invariant surface itself to become smooth.

Neither this result nor its singular extension bounds the remaining foliation defect. The surviving possibilities are a nonalgebraic separatrix or an invariant divisor with uniruled normalization.
