# Determinant polarization of the actual point family

Date: 2026-10-28. Status: exploratory deduction, awaiting independent review. The result below is a bounded-volume determinant construction and a precise stability criterion. It does not prove that the criterion is satisfied by every actual source.

## Setting and result

Retain the actual ideal-kernel setting of the pinned [source-presentation theorem][source]. Thus

\[
P=I_{\mathcal Z},\qquad
\Phi_P:D^b(Y)\xrightarrow{\sim}D^b(X),\qquad
\Theta_P:D^b(X)\xrightarrow{\sim}D^b(Y)
\]

are the two transforms with the same ideal kernel. The original projection \(\mathcal Z\to Y\) is a flat nodal-curve family. For the opposite projection \(q:\mathcal Z\to X\), the locus

\[
\Sigma=\{x:\dim\mathcal Z_x\ge2\}
\]

has dimension at most one. On \(U=X\setminus\Sigma\), the objects \(A_x=\Theta_P(\mathcal O_x)\) are ideal sheaves \(I_{D_x}\) of curves in the bounded Hilbert presentation. The bounded parameter-pair hypothesis, including the supplied bound \(b\le49\), remains in force throughout this note.

Choose one of the bounded relative very ample polarizations \(H\) on \(Y\). The curve polynomials are drawn from a finite list

\[
\chi(\mathcal O_{D_x}(nH))=dn-b,
\qquad 1\le d\le K,\quad 1\le b\le49.
\tag{1}
\]

Choose a single integer \(m\) large enough for the corresponding Hilbert embeddings over all of these finitely many parameter families. Define the genuine line bundle

\[
\Lambda_m=
\det Rp_{X*}\bigl(\mathcal O_{\mathcal Z}\otimes p_Y^*\mathcal O_Y(mH)\bigr)
\in\operatorname{Pic}(X).
\tag{2}
\]

**Proposition.** These \(\Lambda_m\) are big and movable, and their volumes are uniformly bounded in the retained source sector. Their nefness is equivalent to nonnegative degree on the finitely many irreducible curve components of \(\Sigma\).

The volume argument uses marked terminal models of the bounded Hilbert presentations. It does not equate the full section ring on \(X\) with the section ring of the possibly nonnormal Hilbert closure.

There is an explicit numerical stability target: a rational Euler functional \(n_m\), determined by bounded parameter data, has Bayer–Macrì divisor exactly \(c_1(\Lambda_m)\) on the actual point family. If all point objects are semistable for a stability condition with this normalized imaginary functional, then \(\Lambda_m\) is nef, and the source collection is bounded. The unresolved issue is producing this stability condition with the prescribed functional and the whole actual family.

## The determinant on the Hilbert open set

The kernel \(\mathcal O_{\mathcal Z}\) is perfect on the smooth product: \(\mathcal Z\) is a codimension-two local complete intersection. Proper pushforward to the smooth \(X\) is perfect, so (2) is defined even where \(q\) is not flat.

Over \(U\), the derived pushforward in (2) is the bundle of sections of \(\mathcal O_{D_x}(mH)\). Its determinant is the pullback of the Grassmannian Plücker bundle defining the Hilbert embedding. If \(Z\) is the reduced closure of the open Hilbert image and \(A\) is this ample bundle, then

\[
\Lambda_m|_U\simeq j^*A.
\tag{3}
\]

Since \(X\setminus U\) has codimension at least two, a line bundle on \(X\) is determined by its restriction to \(U\). Sections pulled back from \(A\) extend across this complement. They generate \(\Lambda_m\) on \(U\), and their rational map is generically injective there. Thus \(\Lambda_m\) is big and has no fixed divisorial component.

Any integral curve not contained in \(\Sigma\) meets \(U\). A section nonzero at a point of that intersection does not vanish identically on the curve, so

\[
\Lambda_m\cdot C\ge0\qquad(C\not\subset\Sigma).
\tag{4}
\]

The only remaining curve tests for nefness are consequently the irreducible one-dimensional components of \(\Sigma\). There are finitely many for each individual source; a uniform bound on their number is not used here.

The complement of \(j(U)\) in \(Z\) can contain divisors. Dropping their divisorial section inequalities can enlarge the section ring. Therefore (3) alone does not establish equality of volumes or a volume upper bound.

## Tracking the polarization through a bounded terminal model

The [generic-model construction](birational-upgrade.md) has the following marked form.

**Lemma.** Suppose pairs \((Z,A)\), with \(Z\) integral projective and \(A\) ample Cartier, belong to finitely many finite-type projective families. Suppose a smooth strict CY threefold \(X\) has a birational identification with \(Z\) that restricts to an open immersion from \(U\subset X\), with \(\operatorname{codim}(X\setminus U)\ge2\). If \(D_X\) is the Cartier extension of \(A|_U\), then \(\operatorname{vol}(D_X)\) has a uniform upper bound.

**Proof.** Perform the geometric-generic resolution, minimal-model construction, spreading, and Noetherian induction of the cited note on the bounded \(Z\)-families. Carry the supplied polarization as well: pull it to the chosen resolution and push its divisor through the finite generic birational map to the terminal \(K\)-trivial model. One may choose an effective representative of \(A\) from its bounded relative linear system; its transform is finite-presentation data on the graph of that map.

After shrinking each stratum and repeating on its smaller-dimensional complement, this produces finitely many terminal model families \((M,D_M)\), with an effective Weil divisor \(D_M\). The associated rank-one reflexive sheaves \(\mathcal O_M(D_M)\) form a finite-type family after the usual flattening and generic base-change strata. This assertion uses an actual chosen generic birational map and its divisor, rather than all possible minimal models. Both the map and the sheaf spread from finite data. Normality, the rank-one reflexive condition on fibers, and compatibility with the divisorial transform hold on a dense open stratum; Noetherian induction treats the complement.

The original \(X\) and the terminal \(M\) are isomorphic in codimension one, since both are terminal and \(K\)-trivial. Their divisors \(D_X,D_M\) agree under this identification: both restrict to the supplied \(A\) wherever the original birational presentations agree, and every prime divisor on \(X\) meets \(U\). Normality then identifies their graded spaces of divisorial sections, hence

\[
\operatorname{vol}_X(D_X)=\operatorname{vol}_M(D_M).
\tag{5}
\]

Choose a relative ample Cartier bundle \(J\) on each of the finitely many terminal families. Uniform relative generation of \(\mathcal O_M(D_M)^\vee(kJ)\), for one sufficiently large \(k\), gives a nonzero homomorphism

\[
\mathcal O_M(D_M)\longrightarrow\mathcal O_M(kJ)
\]

on every fiber. It is injective because its source is torsion-free of rank one. Equivalently, \(kJ-D_M\) is linearly equivalent to an effective Weil divisor. Taking reflexive powers embeds every divisorial section space of \(rD_M\) into that of \(rkJ\). Therefore

\[
\operatorname{vol}(D_M)\le k^3J^3.
\tag{6}
\]

The right side is uniformly bounded on the finite families. Equations (5)–(6) prove the lemma. \(\square\)

Applying the lemma to the bounded polarized Hilbert component families proves the volume assertion for (2). The common bound depends on the bounded parameter-pair sector and the chosen fixed Hilbert index \(m\); it is not claimed effective.

The proof retains the accepted minimal-model and abundance inputs exactly as in the preceding generic-model note. It does not require \(D_M\) to be nef or Cartier, or the birational map from \(X\) to the Hilbert closure to be a morphism.

## Exact numerical charge

Let \(v=[A_x]\in K_{\rm num}(Y)\), independent of \(x\), and put

\[
r_m=\chi\bigl(Y,A_x\otimes\mathcal O_Y(mH)\bigr)
=\chi(Y,\mathcal O_Y(mH))-dm+b.
\tag{7}
\]

The integer \(r_m\) has finitely many possible values because \((Y,H)\), \(d\), \(b\), and \(m\) are bounded. Choose any point \(y\in Y\) and define

\[
u_m=[\mathcal O_Y(mH)]-r_m[\mathcal O_y],
\qquad
n_m(E)=-\chi(Y,u_m\otimes E).
\tag{8}
\]

This numerical functional is independent of the chosen point. Since every \(A_x\) has rank one,

\[
\chi(Y,A_x\otimes\mathcal O_y)=1,
\qquad n_m(v)=0.
\tag{9}
\]

The ideal-kernel hypothesis makes the orthogonalization in (8) especially useful. The original flat family gives

\[
\Phi_P(\mathcal O_y)=I_{\mathcal Z_y},
\qquad \det\Phi_P(\mathcal O_y)\simeq\mathcal O_X.
\tag{10}
\]

The triangle \(P\to\mathcal O_{X\times Y}\to\mathcal O_{\mathcal Z}\) and (10) show

\[
c_1(\Lambda_m)=-c_1\bigl(\Phi_P(u_m)\bigr),
\qquad \operatorname{rk}\Phi_P(u_m)=0.
\tag{11}
\]

For any integral curve \(C\subset X\), the projection formula and Fubini for the two transforms give

\[
\begin{aligned}
n_m\bigl(\Theta_P(\mathcal O_C)\bigr)
&=-\chi\bigl(X,\Phi_P(u_m)\otimes\mathcal O_C\bigr)\\
&=-c_1\bigl(\Phi_P(u_m)\bigr)\cdot C\\
&=\Lambda_m\cdot C.
\end{aligned}
\tag{12}
\]

The second equality is Riemann–Roch for a rank-zero virtual class against a curve. No choice of an inverse generator or a bound on all special Ext dimensions enters this identity.

## Stability criterion

Assume there is a numerical Bridgeland stability condition \(\sigma=(Z,\mathcal P)\) on \(Y\) such that

\[
Z(v)=-1,\qquad \operatorname{Im}Z=n_m,
\tag{13}
\]

and the entire actual family \(\{A_x\}_{x\in X}\) is \(\sigma\)-semistable of phase one. The [Bayer–Macrì positivity theorem, Theorems 1.1 and 4.1][bm], applies to the perfect family \(P\) over the proper \(X\). Its divisor has degree

\[
\ell_{\sigma,P}\cdot C
=\operatorname{Im}\!\left(-\frac{Z(\Theta_P(\mathcal O_C))}{Z(v)}\right)
=n_m(\Theta_P(\mathcal O_C)).
\]

By (12), \(\ell_{\sigma,P}=c_1(\Lambda_m)\), so \(\Lambda_m\) is nef. It is already big and integral with bounded volume. Therefore

\[
\eta(X)\le\Lambda_m^3=\operatorname{vol}(\Lambda_m)\le V,
\tag{14}
\]

and the bounded-volume theorem gives boundedness of every source for which (13) and whole-family semistability hold. It suffices to use a finite set of fixed Hilbert indices \(m\), with the corresponding finite set of Euler functionals.

If all the \(A_x\) are stable, the equivalence makes distinct source points nonisomorphic, so the positivity theorem gives positive degree on every curve. For the boundedness conclusion only semistability is needed, because bigness was established separately. Orthogonality of distinct point objects is not substituted for distinct Jordan–Hölder factors in the semistable case.

This criterion does not follow from the existence of some stability condition making the point family stable. Transporting geometric stability from \(X\), when available, can produce such a condition on \(Y\), but need not produce the prescribed bounded functional (8). Nor does stability of the generic curve ideals establish stability at the nonflat locus.

## The determinant polynomial and its remaining signs

Write \(z_i=\operatorname{ch}_i(\mathcal O_{\mathcal Z})\), so \(z_0=z_1=0\) and \(z_2=[\mathcal Z]\). Relative Grothendieck–Riemann–Roch, using \(\operatorname{td}(Y)=1+c_2(Y)/12\), gives the exact identity in \(N^1(X)_{\mathbf Q}\)

\[
c_1(\Lambda_m)=\frac{m^2}{2}a_H+m b_H+c_H,
\tag{15}
\]

where

\[
\begin{aligned}
a_H&=p_{X*}\bigl([\mathcal Z]p_Y^*H^2\bigr),\\
b_H&=p_{X*}\bigl(z_3p_Y^*H\bigr),\\
c_H&=p_{X*}\bigl(z_4+[\mathcal Z]p_Y^*c_2(Y)/12\bigr).
\end{aligned}
\tag{16}
\]

Thus each missing test on a curve component \(C_i\subset\Sigma\) is a quadratic polynomial in \(m\). The leading class is the incidence divisor obtained by sweeping original curves over a complete-intersection curve in \(Y\). It is movable; refined intersections along an excess locus are not assumed nonnegative.

Equations (4), (15), and (16) isolate the remaining geometric task: control these finitely many signs at one uniformly bounded Hilbert index. Merely increasing \(m\) is not sufficient without control of the leading signs and of the thresholds; changing \(m\) without a uniform bound also changes the volume bound in (14).

## A fixed first-tilt heart already carries a degree bound

There is a concrete obstruction to a common shortcut toward (13). Normalize slope by

\[
\mu_H(E)=\frac{H^2c_1(E)}{H^3\operatorname{rk}E},
\]

and let \(\operatorname{Coh}^{\beta}(Y)=\langle\mathcal F_\beta[1],\mathcal T_\beta\rangle\) be the usual first tilt, where torsion-free HN slopes in \(\mathcal T_\beta\) are strictly greater than \(\beta\).

For \(x\in\Sigma\setminus F\), the actual sheaf has the retained sequence

\[
0\to T_x\to A_x\to I_{C_x}(-S_x)\to0,
\tag{17}
\]

with nonzero divisorial torsion. If this ordinary sheaf belongs to \(\operatorname{Coh}^{\beta}(Y)\), it lies in \(\mathcal T_\beta\). Since that torsion class is closed under quotients, its rank-one quotient gives

\[
\boxed{H^2S_x< -\beta H^3.}
\tag{18}
\]

In particular \(\beta<0\). Generic ideal sheaves also lie in this first-tilt heart without a shift only for \(\beta<0\).

At a common point, write \(E_x\) for the rank-two conormal bundle and \(L_x=(\det E_x)^{-1}\). The two cohomology sheaves of \(A_x\) are \(L_x^{-1}\) in degree minus one and \(E_x\) in degree zero. Membership in the same heart forces

\[
L_x^{-1}\in\mathcal F_\beta,\qquad E_x\in\mathcal T_\beta.
\]

The first condition bounds the line-bundle slope from above, while the second bounds the average slope of \(E_x\) from below. Together they give

\[
\boxed{-\beta\le \frac{H^2L_x}{H^3}<-2\beta.}
\tag{19}
\]

Thus one fixed first-tilt heart containing all the unshifted actual point objects already controls both exceptional support degrees and common-point determinant degrees relative to the original \(H\). This is additional information, not a consequence of generic ideal-sheaf boundedness.

For \(\beta\ge0\), the generic ideals would instead need a shift by one to belong to the first-tilt heart. The impure \(A_x\) cannot be in \(\mathcal F_\beta\), which consists of torsion-free sheaves, so this common shift cannot put the entire family in that first-tilt heart when \(\Sigma\setminus F\ne\varnothing\). More general hearts or an additional tilt require their own analysis; (18)–(19) are not claimed as constraints on every possible Bridgeland stability condition.

## Remaining step

The determinant construction supplies an actual big movable line bundle, a uniform volume bound obtained through marked terminal models, and a prescribed rational Euler functional. It reduces source boundedness to a nefness or whole-family stability statement with fixed numerical data. The missing signs are concentrated on the one-dimensional nonflat locus.

The heart inequalities explain why replacing the missing statement by “take a standard common heart” can hide the same geometric difficulty. No universal common-heart membership, full semistability for (13), or sign control in (15) is proved here. The argument also retains the actual-kernel and bounded-parameter hypotheses and supplies no kernel-existence theorem for arbitrary CY threefolds.

[source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09b2b61bb6bf30c028093dedc8b27f6e213/problem/0056-calabi-yau-threefold-deformation-finiteness/attempt/20261027-contraction-and-flop-inertia/tangent-source-birational.md
[bm]: https://webhomes.maths.ed.ac.uk/~abayer/projectivity.pdf
