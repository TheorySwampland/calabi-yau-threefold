# A cone criterion for quotient finiteness

Date: 2026-10-12. Status: derived sufficient conditions for algebraic boundedness of all finite free quotients in a fixed covering deformation class. The general cone-stabilizer condition remains open.

## The criterion supplied by chamber folding

Fix one smooth deformation class of simply connected strict Calabi–Yau threefolds. Under parallel transport write

\[
\Lambda=H^2(Y,\mathbf Z),\qquad
F(v)=v^3,\qquad
c(v)=c_2(Y)\cdot v,
\]

and let \(C\subset\Lambda_{\mathbf R}\) be the transported very-general nef cone of the full deformation class. Set

\[
\Gamma=\{\gamma\in\operatorname{GL}(\Lambda):
\gamma(C)=C,\ F\circ\gamma=F,\ c\circ\gamma=c\}.
\tag{1}
\]

The chamber argument in [quotient-cone-action.md](quotient-cone-action.md) proves the following implication:

\[
\begin{gathered}
\text{the realized finite images on }H^2
\text{ have finitely many }\Gamma\text{-conjugacy classes}\\
\Longrightarrow
\text{all corresponding finite free strict quotients are algebraically bounded}.
\end{gathered}
\tag{2}
\]

Here a realized image means the image of a deck group of a member of the fixed covering deformation class. It is sufficient, though stronger than necessary, that all finite subgroups of \(\Gamma\) have finitely many conjugacy classes.

The mechanism is an actual polarization construction. For each representative finite subgroup \(P\), one chooses an integral \(P\)-fixed class in \(\operatorname{int}C\), avoiding the relevant reflection hyperplanes. Equivariant small-Wilson chamber folding makes it ample on every cover carrying that action, with one fixed pair \((H^3,c_2H)\). If the deck order is \(m\), the norm polarization \(A\) on the quotient satisfies

\[
A^3=m^2H^3,\qquad c_2(X)\cdot A=c_2(Y)\cdot H.
\tag{3}
\]

The previously proved deck-order bound then supplies finitely many Hilbert polynomials. No semiampleness assumption for a \(c_2\)-null nef class is used.

## Polyhedral type is sufficient

Write

\[
C^+=\operatorname{Conv}(C\cap\Lambda_{\mathbf Q}).
\]

Suppose there is a rational polyhedral cone \(\Pi\subseteq C^+\) such that

\[
\Gamma\Pi\supseteq\operatorname{int}C.
\tag{4}
\]

This is the polyhedral-type condition. It allows \(\Gamma\) to be infinite and permits the boundary of \(C\) to have irrational rays.

**Proposition.** Condition (4) implies that \(\Gamma\) has finitely many conjugacy classes of finite subgroups. Consequently (2) applies.

**Proof.** The Siegel property gives finiteness of

\[
S_\Pi=
\{\gamma\in\Gamma:
\gamma\Pi\cap\Pi\cap\operatorname{int}C\ne\varnothing\}.
\tag{5}
\]

The precise source is [Looijenga, *Discrete automorphism groups of convex cones of finite type*, Theorem 3.8, preprint pp. 9–10](https://webspace.science.uu.nl/~looij101/semitoriccm.pdf); the proof of Proposition 4.6, p. 11, explicitly uses the form (5). To see why intersection on the boundary of \(\Pi\) causes no difficulty, decompose \(\Pi\) into its finitely many relative interiors of faces. If two such relative interiors meet in \(\operatorname{int}C\), the smallest face of \(C^+\) containing either one is \(C^+\) itself. The pointwise stabilizer appearing in the strengthened Siegel statement is then trivial. There are only finitely many pairs of faces.

For a finite subgroup \(P\subseteq\Gamma\), averaging any point of \(\operatorname{int}C\) gives a \(P\)-fixed point \(x\in\operatorname{int}C\). By (4), some conjugate of \(P\) fixes a point \(x'\in\Pi\cap\operatorname{int}C\). Every element of that conjugate belongs to the finite set \(S_\Pi\). There are only finitely many subsets of \(S_\Pi\), proving finite subgroup-conjugacy finiteness. Apply (2). \(\square\)

The interior condition in (5) matters. No finiteness is asserted for group elements whose translates meet \(\Pi\) only along a boundary ray of \(C\).

## The nef cone conjecture closes the quotient reduction

**Corollary.** Suppose finitely many simply connected covering deformation classes are given. If the nef cone conjecture holds for one representative of each class, all finite free strict Calabi–Yau quotients of their members are algebraically bounded.

**Proof.** The nef cone conjecture is invariant under smooth Calabi–Yau threefold deformation by [Lutz, Theorem 1.1](https://arxiv.org/html/2410.05949v3#S1). It therefore holds for a very-general representative of each class, whose nef cone is \(C\). The image of its automorphism group lies in (1), and its rational polyhedral fundamental domain satisfies (4) for the larger group \(\Gamma\). Apply the preceding proposition and (2), class by class. \(\square\)

This is a conditional reduction, not a claim that the nef cone conjecture is established for every strict Calabi–Yau threefold. It applies whenever that conjecture is already known for the covering class.

## Concrete finite-stabilizer cases

The following independent tests imply finiteness of \(\Gamma\), hence (2).

### A rational polyhedral generic cone

If \(C\) is rational polyhedral, full-dimensional and pointed, it has finitely many extremal rays with primitive integral generators \(v_1,\ldots,v_t\). Every integral automorphism preserving \(C\) permutes these generators. An element in the kernel fixes each \(v_i\); they span \(\Lambda_{\mathbf R}\), so that element is the identity. Therefore

\[
\operatorname{Aut}(\Lambda,C)\hookrightarrow\mathfrak S_t
\]

is finite.

This case permits nonzero \(c_2\)-null faces and does not require any divisor along them to be known semiample.

### A nonsingular intersection cubic

Suppose the projective hypersurface

\[
\{F=0\}\subset\mathbf P(\Lambda_{\mathbf C})
\tag{6}
\]

is nonsingular, with the condition interpreted as the partial derivatives having no common nonzero zero. Then the linear stabilizer of \(F\) is finite, so \(\Gamma\) is finite.

Here is a direct algebraic proof. In coordinates \(x_1,\ldots,x_r\), the quadrics \(F_i=\partial F/\partial x_i\) have common zero only at the origin. They therefore form a regular sequence in \(\mathbf C[x_1,\ldots,x_r]\). An infinitesimal linear symmetry \(A\) of \(F\) would give a syzygy

\[
\sum_{i=1}^r (Ax)_iF_i=0.
\tag{7}
\]

The first syzygies of a regular sequence are the Koszul syzygies. Since the \(F_i\) have degree two, their nonzero homogeneous syzygies have coefficient degree at least two. The coefficients in (7) have degree one, so all vanish and \(A=0\). The algebraic stabilizer has zero-dimensional Lie algebra in characteristic zero and is finite.

Thus a fixed covering deformation class with nonsingular intersection cubic has bounded finite free quotients in every Picard rank. The assumption is on the intersection form, not on an embedding of the threefold as a cubic hypersurface.

### A finite linear stabilizer of the cubic and Chern form

Nonsingularity of (6) is sufficient but unnecessary. Consider the rational linear system in the entries of a matrix \(A\):

\[
\sum_i(Ax)_i\,\frac{\partial F}{\partial x_i}=0,
\qquad
c(Ax)=0.
\tag{8}
\]

If its only solution is \(A=0\), the algebraic group preserving both \(F\) and \(c\) is finite. Hence \(\Gamma\) is finite and (2) applies.

Equation (8) is a finite coefficient calculation and can also succeed for singular intersection cubics. It supplies a test involving only the two topological forms, without calculating the nef cone.

## A null ray can eliminate finite cohomological actions

There is an unconditional cone case that permits a nonzero irrational null face and requires no semiampleness.

**Proposition.** Suppose \(c\ne0\), the generic null face \(C\cap\ker c\) is a nonzero ray \(\mathbf R_{\ge0}v\), and the smallest rational linear subspace containing \(v\) is all of \(\ker c\). Then every finite subgroup of \(\Gamma\) is trivial. All finite free strict quotients of the fixed covering deformation class are therefore algebraically bounded.

**Proof.** Every finite-order \(g\in\Gamma\) preserves the ray and acts on it by a positive scalar. Finite order forces that scalar to equal one. The rational subspace \(\ker(g-I)\) contains \(v\), so it contains the rational envelope \(\ker c\). Thus \(g\) fixes \(\ker c\) pointwise. Since \(c\circ g=c\), it also acts trivially on the one-dimensional quotient \(V/\ker c\). Hence

\[
g=I+N,\qquad N(V)\subseteq\ker c,\quad N(\ker c)=0,\quad N^2=0.
\]

If \(g\) has finite order \(m\), then \(I=g^m=I+mN\), so \(N=0\). Every element of a finite subgroup is therefore the identity. All realized cohomological images are trivial, and the all-Euler kernel corollary in [quotient-cone-action.md](quotient-cone-action.md#the-cohomologically-trivial-kernel) proves boundedness. \(\square\)

In Picard rank three, any irrational ray in the rational plane \(\ker c\) has the required rational envelope. Thus a one-dimensional irrational **generic** null face closes the finite-quotient problem for that covering deformation class. This differs from producing a rational semiample null divisor: the argument instead eliminates every nontrivial finite action on degree-two cohomology. The analogous rationality statement for an **actual** nef cone, together with a semiampleness criterion, is developed in [quotient-null-face.md](quotient-null-face.md).

## What arithmetic marking does and does not supply

The full integral stabilizer

\[
\Gamma_{\mathrm{top}}
=\operatorname{Aut}(\Lambda,F,c)
\]

is arithmetic and has finitely many conjugacy classes of finite subgroups, as established using Borel–Serre in [finite-quotient.md](finite-quotient.md). If the cone stabilizer \(\Gamma\) has finite index in \(\Gamma_{\mathrm{top}}\), it inherits that property and (2) again applies.

Without such an additional condition, arithmetic marking does not establish (2): a single \(\Gamma_{\mathrm{top}}\)-conjugacy class can split into infinitely many conjugacy classes in its subgroup \(\Gamma\). The conjugators needed for the invariant-polarization argument must preserve the common generic nef cone. Preserving only \(F\) and \(c\) is insufficient.

There is also no positivity gain from averaging inside a fixed cone. If a finite group \(P\) preserves the pointed cone \(C\) and the nonnegative linear form \(c\), then

\[
C\cap\ker c\ne\{0\}
\quad\Longleftrightarrow\quad
C^P\cap\ker c\ne\{0\}.
\tag{9}
\]

Indeed, the sum of the translates of any nonzero null vector is fixed and null. It cannot be zero, because a finite sum of nonzero elements of a pointed cone cannot vanish. Thus positivity on the invariant part of the full generic nef cone is equivalent to positivity on the full cone; it does not bypass the null-face case.

The new reduction is the finite-conjugacy condition (2), verified above by polyhedral type or a finite stabilizer. The unresolved general case concerns the realized finite subgroups of an infinite generic-cone stabilizer for which no such finiteness property has been established.
