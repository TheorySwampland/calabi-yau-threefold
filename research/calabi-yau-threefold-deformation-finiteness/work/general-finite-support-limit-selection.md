# Finite-support approximation and Chern-zero selection

Date: 2026-10-27. Status: an abstract extension principle carrying finite-menu compensation identities for rational effective movable classes to the full closed movable cone on a canonical target. It includes a uniform image-curve error, a finite coefficient-cone criterion for equality-to-nef, and a version on a larger degree cone. The proof does not assume continuity of the divisorial negative part or rational approximation inside an annihilator. The geometric menu and its coefficient certificates remain hypotheses to be checked in each application; no unrestricted deformation-finiteness theorem is asserted.

## Setup

Let \(f:X\to Y\) be a smooth projective crepant Calabi–Yau resolution of a projective canonical threefold. Write
\[
\{E_1,\ldots,E_s\}
\]
for its finite set of exceptional prime divisors, and let \(\Gamma_1,\ldots,\Gamma_t\) be their distinct one-dimensional images. Primes mapped to points require no image curve. Put
\[
q(D)=(D\Gamma_1,\ldots,D\Gamma_t),
\qquad H=\ker q,
\qquad c_Y(D)=c_2(X)f^*D.
\tag{FS1}
\]
The functional \(c_Y\) is the intrinsic Cartier Riemann–Roch functional used in the [canonical-target construction](general-canonical-null-selection.md). Only its linearity and the last equality in (FS1) are needed here.

Let \(\mathcal M_{\mathbf Q}\) be the cone of rational effective movable Cartier classes on \(Y\). Its closure is \(\overline{\operatorname{Mov}}(Y)\). For \(D\in\mathcal M_{\mathbf Q}\), use the actual divisorial Zariski decomposition
\[
L_D=f^*D=P_D+N_D,
\qquad N_D=N_\sigma(L_D)=\sum_{i\in F(D)}n_i(D)E_i,
\qquad n_i(D)>0.
\tag{FS2}
\]
Here \(P_D\in\overline{\operatorname{Mov}}(X)\). The support is contained in the displayed finite exceptional set: a moving target system has no fixed prime away from the exceptional locus. The established rational effective-class results supply the rational decomposition, its finite directed smooth-flop history and the [common nef endpoint](general-shared-exceptional-selection.md). Alternatively, those properties may be taken as the rational-class input to this abstract statement.

For each possible support \(F\subseteq\{1,\ldots,s\}\), fix a finite nonempty menu
\[
\{J_{F,a}:a\in A_F\}\subset N_1(X)_{\mathbf R}.
\tag{FS3}
\]
These are intrinsic reflexive-block invariants, normalized so that the ambient \(c_2(X)\) coefficient is **one**. Put \(Q_{F,a}=J_{F,a}-c_2(X)\), and assume its correction is supported on exceptional curves in the sense that
\[
f_*Q_{F,a}=\sum_{j=1}^t\beta_{F,a,j}[\Gamma_j].
\tag{FS4}
\]
The coefficients are fixed once \(F,a\) are fixed. No sign is imposed on them. Define the initial coefficient row
\[
v_{F,a,i}=J_{F,a}E_i\quad(i\in F),
\qquad c_{F,i}=c_2(X)E_i.
\tag{FS5}
\]

For every rational class with support \(F\), assume the chosen invariant has nonnegative total flop cost and nonnegative endpoint contribution. If their sum is \(R_{F,a}(D)\), the exact identity is
\[
\boxed{
c_Y(D)
=v_{F,a}\cdot n(D)+R_{F,a}(D)
-\beta_{F,a}\cdot q(D),
\qquad R_{F,a}(D)\ge0.
}
\tag{FS6}
\]
This formula is obtained before imposing \(D\in H\): split \(L_D=P_D+N_D\), telescope \(J_{F,a}P_D\), and retain
\[
L_D(J_{F,a}-c_2(X))
=D\,f_*Q_{F,a}
=\beta_{F,a}\cdot q(D).
\tag{FS7}
\]
In particular, the last term in (FS6) cannot be discarded on approximants which do not annihilate the image curves. The [general reflexive flop theorem](general-reflexive-flop-compensation.md) supplies the local cost sign for its indicated blocks; the endpoint and initial coefficient calculations are distinct inputs.

Finally, for each support \(F\), choose a closed convex cone
\[
K_F\subseteq\mathbf R_{\ge0}^{F}
\tag{FS8}
\]
containing all coefficient vectors \(n(D)\) with that support. The unrestricted choice \(K_F=\mathbf R_{\ge0}^{F}\) always works. A smaller cone may encode proved coefficient relations. It must contain their possible limits, including vectors with some zero coordinates. A relation proved only under \(q(D)=0\) cannot be imposed on these ambient approximants without further justification; it must instead be obtained after taking the limit or accompanied by its own error bound. A finite subdivision into such cones can be included in the finite menu index if needed.

## The positivity certificate and uniform error

Suppose that for every \(F\) there are numbers \(\lambda_{F,a}\ge0\), with \(\sum_a\lambda_{F,a}=1\), such that
\[
\bar v_F:=\sum_a\lambda_{F,a}v_{F,a}\in K_F^*.
\tag{FS9}
\]
Here \(K_F^*\) consists of linear functionals nonnegative on \(K_F\). A single row nonnegative on \(K_F\) is a special case. Put
\[
\bar\beta_F=\sum_a\lambda_{F,a}\beta_{F,a},
\qquad
e(q)=\max\left(0,\max_F\bar\beta_F\cdot q\right).
\tag{FS10}
\]
There are only finitely many supports and menu entries, so \(e\) is a continuous piecewise linear nonnegative function, with
\[
e(q)\le M\sum_{j=1}^t|q_j|
\tag{FS11}
\]
for a fixed finite \(M\). Taking the indicated convex combination of (FS6) gives, for every rational effective movable \(D\),
\[
\boxed{c_Y(D)\ge-e(q(D)).}
\tag{FS12}
\]
Both sides are continuous in \(D\). Consequently (FS12) holds on the **full** closed movable cone, and
\[
\boxed{
c_Y(D)\ge0
\quad\text{for every }D\in
\overline{\operatorname{Mov}}(Y)\cap H.
}
\tag{FS13}
\]
The approximation is in the ambient movable cone. It does not require rational effective classes in \(H\), or a rational relative interior for the intersection with \(H\). More generally, positivity holds wherever \(q(D)\) lies in the closed cone
\[
Q_+=\{q:\bar\beta_F\cdot q\le0\text{ for every }F\}.
\tag{FS14}
\]

The convex-combination condition is exactly the uniform pointwise sign condition supplied by this finite menu on \(K_F\):
\[
\boxed{
\max_{a\in A_F}v_{F,a}\cdot n\ge0\quad(n\in K_F)
\quad\Longleftrightarrow\quad
\operatorname{conv}\{v_{F,a}\}\cap K_F^*\ne\varnothing.
}
\tag{FS15}
\]
One implication follows by evaluating a convex combination. For the other, if the compact convex hull is disjoint from the closed dual cone, strict separation gives a vector \(n\) with \(\sup_a v_{F,a}\cdot n<\inf_{u\in K_F^*}u\cdot n\). Finiteness of the latter infimum forces \(n\in K_F\), and the infimum is zero because the dual is a cone containing zero. This contradicts the left side of (FS15). Thus a selector which chooses a successful row according to \(n\) can be replaced by one fixed convex-combination certificate for each support cone.

## The equality coefficient cone

Define
\[
Z_F=\{n\in K_F:v_{F,a}\cdot n\le0
\text{ for every }a\in A_F\}.
\tag{FS16}
\]
The additional hypothesis for equality-to-nef is
\[
\boxed{c_F\in Z_F^*,
\quad\text{equivalently }c_F\cdot n\ge0\text{ for every }n\in Z_F.}
\tag{FS17}
\]
This is a condition on finitely many initial coefficient functionals and a finite-dimensional cone. It need not force \(n=0\). It only asks that the remaining effective exceptional combination have nonnegative ordinary Chern pairing.

For a polyhedral \(K_F\), (FS17) has the equivalent finite Farkas certificate
\[
\boxed{
\text{there exist }\mu_{F,a}\ge0\text{ such that }
c_F+\sum_a\mu_{F,a}v_{F,a}\in K_F^*.
}
\tag{FS18}
\]
Indeed, the dual of \(K_F\cap\{v_{F,a}\le0\ \forall a\}\) is \(K_F^*+\operatorname{cone}\{-v_{F,a}\}\). Polyhedrality makes this sum closed. For a general closed convex cone, (FS18) remains sufficient, while (FS17) is the exact hypothesis; a closure may be needed in the dual-sum description.

In the unrestricted coefficient cone \(K_F=\mathbf R_{\ge0}^{F}\), the certificate is simply
\[
c_{F,i}+\sum_a\mu_{F,a}v_{F,a,i}\ge0
\qquad(i\in F).
\tag{FS19}
\]
The sign in this condition is useful to keep explicit: when all \(v_{F,a}\cdot n\le0\), it implies \(c_F\cdot n\ge-\sum_a\mu_{F,a}v_{F,a}\cdot n\ge0\).

For rational coefficient data and a rational polyhedral \(K_F\), these certificates are finite linear feasibility problems and may be chosen rational whenever they exist. This concerns the coefficients of the proof, not the existence of a rational divisor in the constrained movable face.

**Finite-support selection theorem.** Assume (FS2)–(FS9) and (FS17), and use the smooth movable Chern theorem on \(X\): \(c_2(X)P\ge0\) for \(P\in\overline{\operatorname{Mov}}(X)\), with equality implying nefness. Then
\[
\boxed{
D\in\overline{\operatorname{Mov}}(Y)\cap H,
\qquad c_Y(D)=0
\quad\Longrightarrow\quad D\text{ is nef on }Y.
}
\tag{FS20}
\]
Thus the constrained Chern-zero face of the full closed movable cone equals the corresponding face of the nef cone. The smooth input is the [movable Chern-zero theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef), not a continuity assertion for \(N_\sigma\).

## Proof by bounded coefficients

Take arbitrary ambient approximants \(D_\nu\in\mathcal M_{\mathbf Q}\) with \(D_\nu\to D\), and write their actual decompositions as in (FS2). Choose a fixed ample divisor \(A\) on \(X\). Since \(P_\nu\) is pseudoeffective,
\[
0\le A^2N_\nu
\le A^2f^*D_\nu.
\tag{FS21}
\]
Every number \(A^2E_i\) is strictly positive, and the right side is bounded. Consequently all exceptional coefficients are uniformly bounded. This argument uses the positivity of an ample intersection on effective divisors; no regularity of an asymptotic multiplicity function enters.

There are finitely many possible supports. Pass to a subsequence with a fixed support \(F\), and then to a convergent coefficient vector. Put
\[
n_\nu\longrightarrow n_\infty\in K_F,
\qquad
N_\infty=\sum_{i\in F}n_{\infty,i}E_i\ge0,
\qquad
P_\infty=f^*D-N_\infty.
\tag{FS22}
\]
The cone \(\overline{\operatorname{Mov}}(X)\) is closed, so \(P_\infty\) belongs to it. Some coefficients of \(n_\infty\) may vanish. The rows in the next argument remain those of the frozen approximating support \(F\); replacing the menu by that of the smaller limiting support would be unjustified without an additional compatibility statement.

Dropping the nonnegative remainder in (FS6) gives, separately for **every** menu entry,
\[
v_{F,a}\cdot n_\nu
\le c_Y(D_\nu)+\beta_{F,a}\cdot q(D_\nu).
\tag{FS23}
\]
Because \(c_Y(D)=0\) and \(q(D)=0\), taking limits gives \(v_{F,a}\cdot n_\infty\le0\). Hence \(n_\infty\in Z_F\). By (FS17),
\[
c_2(X)N_\infty=c_F\cdot n_\infty\ge0.
\tag{FS24}
\]
On the other hand,
\[
0=c_Y(D)
=c_2(X)P_\infty+c_2(X)N_\infty.
\tag{FS25}
\]
Smooth movable Chern nonnegativity and (FS24) make both terms zero. Its equality theorem therefore gives \(P_\infty\) nef.

Set \(L=f^*D\). If an exceptional prime maps to a point, \(L\) is numerically trivial on it. If it maps to \(\Gamma_j\), projection formula and \(D\Gamma_j=0\) give the same conclusion: a curve on that prime either maps to a point or has degree a positive multiple of \(D\Gamma_j\). Thus
\[
L|_{E_i}\equiv0\qquad(1\le i\le s).
\tag{FS26}
\]
Now let \(C\subset X\) be any irreducible curve. If \(C\subset\operatorname{Supp}N_\infty\), (FS26) gives \(LC=0\). Otherwise every effective Cartier component of \(N_\infty\) has nonnegative intersection with \(C\), and
\[
LC=P_\infty C+N_\infty C\ge0.
\]
Therefore \(L\) is nef. Nefness descends under the surjective projective map \(f\), proving (FS20).

The proof never identifies \(N_\infty\) with \(N_\sigma(f^*D)\). Exactness of the negative part was used for the rational approximants and their compensation identities. At the limit, an effective exceptional divisor and a closed movable remainder suffice.

## Quantitative and larger-cone versions

A stronger initial certificate sometimes gives direct control of all coefficients. If, for some \(\eta>0\),
\[
\bar v_F\cdot n\ge\eta\sum_{i\in F}n_i
\qquad(n\in K_F)
\tag{FS27}
\]
uniformly over the finite support set, then
\[
c_Y(D)+e(q(D))\ge\eta\sum_i n_i(D)
\tag{FS28}
\]
for rational approximants. On a Chern-zero annihilator limit their total negative-part coefficient tends to zero, so \(f^*D\) itself is a closed movable Chern-zero class. This proves nefness directly. Controlling only selected coordinates gives a smaller surviving coefficient cone; (FS17) can then be checked on that cone. The general theorem is stronger than demanding a positive coefficient bound on every exceptional prime.

There is also a useful extension beyond \(H\). Let \(Q\subset\mathbf R^t\) be a closed cone. Suppose the positivity certificate additionally satisfies
\[
-\bar\beta_F\cdot q\ge0\qquad(q\in Q),
\tag{FS29}
\]
and its vanishing forces \(q_j=0\) for every image curve of a prime in \(F\) and every image curve occurring in one of the correction rows \(\beta_{F,a}\). Then (FS12) gives positivity on \(\overline{\operatorname{Mov}}(Y)\cap q^{-1}(Q)\).

For a Chern-zero class in that cone, the limiting convex-combination inequality is
\[
0\ge\bar v_F\cdot n_\infty-\bar\beta_F\cdot q(D)\ge0.
\tag{FS30}
\]
Thus the indicated image degrees vanish. All correction rows vanish on \(q(D)\), so (FS23) again puts \(n_\infty\) in \(Z_F\). The same Chern argument makes \(P_\infty\) nef, and the selected image-degree vanishing makes \(L\) numerically trivial on \(\operatorname{Supp}N_\infty\). The final curve argument is unchanged. No annihilation of image curves outside the frozen support is needed for this strengthened version.

For \(Q=\mathbf R_{\ge0}^t\), a row \(-\bar\beta_F\) with strictly positive coefficients on precisely the relevant image curves supplies the vanishing condition. More general joint conditions can be written on the finite-dimensional cone of pairs \((n,q)\), with rows \((v_{F,a},-\beta_{F,a})\), and checked by the same dual-cone criterion.

## Application and limitation of the coefficient criterion

The [conic initial-defect calculation](general-initial-log-defect-selection.md) supplies the positivity row \(v_1=\Psi_{1/2,F}E_i\ge0\) and a second row \(v_2=\Psi_{3/5,F}E_i\). The [concrete all-genus selection proof](general-conic-null-rational-selection.md) computes
\[
c_i=4(g_i-1)+2d_i,\qquad
v_{2,i}\ge\frac45(1-g_i),
\qquad
\boxed{c_i+5v_{2,i}\ge2d_i\ge0.}
\tag{FS31}
\]
These formulas include normal-crossing self-incidences and arbitrary selected supports. Thus its equality certificate is the single uniform choice \(\mu_2=5\) in (FS19), while its positivity certificate uses \(v_1\). This demonstrates the value of separating the positivity row from the equality coefficient row. The geometry and the sharper image-degree bound belong to that concrete proof; the present theorem only supplies the reusable limiting mechanism.

The criterion also identifies what a menu does not prove. Suppose a residual coefficient ray is generated by an exceptional plane with \(c_i=-6\), while every available initial row on that ray is nonpositive and one row is zero. The positivity certificate may hold, but that ray lies in \(Z_F\) and violates (FS17). No nonnegative combination in (FS19) can repair its negative Chern coefficient. A menu which uniformly excludes conic coefficients but leaves this plane ray therefore proves the closed-cone positivity statement, while this particular equality argument stops at the residual plane cone.

This is a limitation of the finite initial-row data, not a geometric counterexample to equality-to-nef. A further coefficient functional, a quantitative lower bound retained from the endpoint or flop-cost budget, or another geometric argument can remove the residual cone. Any proved linear lower bound from such a budget may be added as an additional row before applying (FS16)–(FS19).

The theorem preserves the original class and all of its pre-existing curve-annihilator equations. It does not produce a rational point in an irrational face or assume one exists. Its role is to extend a verified finite collection of rational compensation identities to real boundary classes, with the exact exceptional-image correction and the necessary equality coefficient condition both visible.
