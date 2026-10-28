# Descent and obstruction for the parity selector

Date: 2026-10-28. Status: new integral-selector descent and an exact contact obstruction, with proofs below, pending separate mathematical review. The argument uses the actual cubic replacement of [optimized-cover-selection.md](optimized-cover-selection.md). It neither assumes that its third quadratic cover is a cubic normal closure nor produces a relative cubic projection in cases where that projection is not already available.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the cubic replacement setup. Write

$$
f_i=t_i^2\in F=\mathbf C(X),\qquad
f=f_1f_2,\qquad
D_i=(f_i)_\infty,\qquad D=(f)_\infty.
\tag{1}
$$

The preceding result supplies nonzero reduced integral movable $D_1,D_2,D$, with $D_1,D_2$ having no common prime. The third quadratic extension is $M=F(\sqrt f)$. If $D$ is nonbig, the established divisor MMP already gives a fibred smooth Calabi–Yau flop model. Suppose henceforth that $D$ is big, and replace $X$ by a smooth flop model on which $D$ is nef. Divisors and rational functions in (1) are transferred in codimension one.

Write the actual zero divisor as

$$
(f)_0=B_0+2E,
\qquad B_0\text{ reduced},\qquad E\ge0.
\tag{2}
$$

Here $B_0$ consists of the components of odd multiplicity, and $E$ is the coefficientwise integer half of the remaining multiplicity; $B_0$ and $E$ may share components.

**Theorem A: integral descent.** The half-branch line bundle of $M/F$ is the specific integral class

$$
\boxed{A=D-E\sim B_0+E,\qquad
2A\sim D+B_0.}
\tag{3}
$$

It is effective and big. If $E>0$ and $[A]$ is in the movable cone, then it is an actual smaller source selector:

$$
\boxed{0<\operatorname{vol}_X(A)<D^3.}
\tag{4}
$$

Thus this subcase supplies the missing integral divisor, not just a bound for a singular cover's canonical class. Movability is automatic when $\rho(X)=1$.

If $D$ already realizes the minimum positive integral movable volume, the surviving alternative is precise:

$$
\boxed{
E=0\text{ and }A\sim D,
\quad\text{or}\quad
E>0\text{ and }0<N_\sigma(A)\le\tfrac12B_0.
}
\tag{5}
$$

The second alternative confines the obstruction to fractional fixed order on the odd zero components. In Picard rank one only the first, exact-tie alternative can remain.

**Theorem B: contact at one atomic minimum.** Suppose both original polar divisors $D_1,D_2$ belong to the same section-atomic big movable linear system $|H|$. Put $V=\operatorname{vol}(H)$. Then

$$
\boxed{\operatorname{vol}(D)\in\{V,8V\}.}
\tag{6}
$$

Nonzero cross-contact must be an entire member of $|H|$, and at most one such cancellation occurs. It gives $D\sim H$; without cross-contact, $D\sim2H$. In particular, aligning both original orbit divisors with the actual minimum selector does not itself force a smaller minimum through their product. This statement allows reducible input polar divisors.

There is also a bounded subcase without assuming minimum volume: if $D$ is section-atomic, $E>0$, and the class $A$ in (3) is nef, then

$$
A^3\le6,\qquad \operatorname{vol}(D)\le48,
\qquad\mu_{\mathrm{mov}}(X)\le6.
\tag{7}
$$

These are scoped alternatives. They do not prove movability of $A$ in arbitrary Picard rank, remove the reduced-zero tie, or bound a primitive selector's cube.

## Input and convention

This continuation starts from commit `3000d31`; [ENTRY.md](../ENTRY.md) was reread in full. The preceding cubic field replacement supplies the actual functions in (1), the regular canonical forms $\Omega,t_1\Omega,t_2\Omega,t_1t_2\Omega$, and the reduced-pole assertions. No accepted 2026 paper is audited and no new Hodge example is calculated.

“Big movable” has the cone meaning used in the inherited [movable-volume spectrum](../../calabi-yau-threefold-hodge-bounds/work/movable-volume-saturation.md): an integral class in $\overline{\operatorname{Mov}}(X)\cap\operatorname{Big}(X)$. The system $|A|$ need not itself be movable and may have only one section. In particular every integral nef-big class is already an admissible selector.

The source minimum is

$$
\mu_{\mathrm{mov}}(X)
=\min\{\operatorname{vol}(L):L\text{ integral, big, and movable}\}.
$$

On the nonfibred residual class, the actual minimum has the inherited [section-atomicity property](selector-extraction-bridge.md#atomicity-gives-the-geometric-condition)

$$
h^0(X,H-C)\le1\quad\text{for every nonzero effective }C.
\tag{8}
$$

The strict comparison in (4) uses the accepted [strict movable-volume decrement](../../calabi-yau-threefold-hodge-bounds/work/negative-chern-prime-short-path.md#a-strict-decrement-of-movable-volume): if $L$ is nef-big, $P$ is big movable, and $L-P$ is nonzero effective, then $\operatorname{vol}(P)<L^3$. Its nef equality input is [Boucksom–Favre–Jonsson, *Differentiability of volumes of divisors and a problem of Teissier*, Theorem D](https://sebastien.boucksom.perso.math.cnrs.fr/publis/BFJ_differentiability.pdf).

## The integral half-branch class

From (2) one has the literal rational-function divisor identity

$$
\operatorname{div}(f)=B_0+2E-D.
\tag{9}
$$

The reduced branch divisor of the normalization of $X$ in $F(\sqrt f)$ is

$$
B=D+B_0.
$$

Choose the integral divisor $A=D-E$. Then

$$
\operatorname{div}(f)+2A=B,
\tag{10}
$$

so $f$ is the branch section of $\mathcal O_X(2A)$ in this rational trivialization. This determines the actual half-branch line bundle, including any possible torsion ambiguity that would be lost by specifying only $2A\sim B$. Equation (9) also gives $A\sim B_0+E$, proving effectivity in (3).

Since $2A\sim D+B_0$ with $D$ big and $B_0\ge0$, $A$ is big. If it is movable and $E>0$, its difference from the nef selector candidate is the nonzero effective divisor

$$
D-A=E.
$$

The strict-decrement result proves (4). Monotonicity also gives a useful interval

$$
\frac18D^3\le\operatorname{vol}(A)<D^3.
\tag{11}
$$

Both volumes are positive integers in the movable spectrum, so the decrement is at least one. Taking a nef smooth flop model of $A$ makes this a concrete replacement in the existing selector process.

At Picard rank one, the nonzero effective big class $A$ is a positive multiple of the ample ray, hence ample. Therefore a nonreduced zero divisor always supplies this descent. If $D$ was already the minimum, the zero divisor must be reduced and $A\sim D$. This conclusion does not bound that remaining primitive ample class.

Nothing in this proof asserts canonical singularities for the finite normalization in $M$. The replacement is the integral divisor $A$ on smooth $X$ itself.

## Where the descent can fail

Suppose $D$ is the actual minimum and $E>0$. Theorem A says that $A$ cannot belong to the movable cone. Its divisorial Zariski negative part is consequently nonzero.

For every prime $P$ on the chosen smooth model, homogeneity and subadditivity of asymptotic fixed order give

$$
\begin{aligned}
2\sigma_P(A)
&=\sigma_P(D+B_0)\\
&\le\sigma_P(D)+\sigma_P(B_0)\\
&\le\operatorname{mult}_P(B_0).
\end{aligned}
\tag{12}
$$

Here $\sigma_P(D)=0$ because $D$ is movable, and the effective representative $B_0$ bounds its own asymptotic fixed order. Thus

$$
0<N_\sigma(A)\le\tfrac12B_0.
\tag{13}
$$

In particular no fixed component can occur outside the odd zero support, and every fixed coefficient is at most one half. The even part $E$ is not by itself the stable fixed support that blocks descent. If $B_0=0$, (13) forces $A$ movable, so that case always descends when $E>0$.

The bounds in (13) do not make $A-N_\sigma(A)$ integral. Clearing denominators can destroy a volume decrement. Likewise, contracting the fixed divisors can produce a singular model on which the pushed half-branch class is only $\mathbf Q$-Cartier. A proof that removes these particular odd components while retaining an integral source selector would extend Theorem A; it is not supplied here.

When $E=0$, equation (3) instead reads $A\sim D$ and $N_\sigma(A)=0$. There is no hidden integral half-class to extract. This is the exact endpoint of the present operation.

## An absolute bound for the atomic nef subcase

Assume only that $D$ is section-atomic as in (8), rather than that it attains the volume minimum. Suppose $E>0$ and $A$ is nef. Equation (3) and atomicity give

$$
1\le h^0(X,A)=h^0(X,D-E)\le1.
$$

The class is nef-big, so Kawamata–Viehweg vanishing and Calabi–Yau Riemann–Roch yield

$$
1=h^0(X,A)=\frac{A^3}{6}+\frac{c_2(X)\cdot A}{12}.
\tag{14}
$$

The second term is nonnegative by [Miyaoka, *The Chern classes and Kodaira dimension of a minimal variety*, Theorem 1.1](https://mast.queensu.ca/~mikeroth/NotesForSeminars/Miyaoka-Chern-classes-and-Kodaira-dimension.pdf), applied to smooth $K$-trivial $X$ and extended from ample to nef classes by continuity. Hence $A^3\le6$. Since $D\le D+B_0\sim2A$,

$$
\operatorname{vol}(D)\le8A^3\le48.
\tag{15}
$$

Moreover $A$ itself is an integral nef-big selector, so $\mu_{\mathrm{mov}}(X)\le6$. This proves (7) and gives the inherited Hodge bound in this geometric subcase.

If $D$ was assumed to be the actual minimum, the hypotheses $E>0$ and nef $A$ are already excluded by (4). The bounded subcase above is therefore a statement about a produced section-atomic candidate before minimum selection, not a purported nonempty exception to that strict decrement.

## The exact contact divisor

Return to the two original functions. Put

$$
Z_i=(f_i)_0,\qquad
C_1=D_1\wedge Z_2,\qquad
C_2=D_2\wedge Z_1.
$$

The minimum is coefficientwise. Each $C_i$ is reduced because $D_i$ is reduced. The absence of a common prime between $D_1,D_2$ gives the exact identity

$$
\boxed{D=D_1+D_2-C_1-C_2.}
\tag{16}
$$

Indeed, at a prime of $D_1$, the first function has order $-1$ and the second has order at least zero. The product retains a simple pole exactly when the second order is zero. The same argument applies to $D_2$; there are no other poles.

This records actual cross-contact, not merely the common branch support. Common ramification may lie in two zero divisors and contribute no polar cancellation at all. Conversely an even zero of one function also cancels a pole of the other, although it is unramified for that individual quadratic cover.

## Atomic contact gives a tie or enlargement

Assume $D_1,D_2\in|H|$ and $H$ satisfies (8). Then $Z_1,Z_2\in|H|$ as well.

If $C_1>0$ and $D_1\ne Z_2$, the two distinct members $D_1,Z_2$ give two independent sections of $H-C_1$, contradicting atomicity. Thus

$$
C_1>0\quad\Longrightarrow\quad Z_2=D_1,
\qquad C_1=D_1.
\tag{17}
$$

Similarly, $C_2>0$ forces $Z_1=D_2$ and $C_2=D_2$. Both equalities cannot hold: they would make $\operatorname{div}(f_1f_2)=0$, hence $f$ constant, contrary to the independent canonical forms defining the third cover.

Consequently (16) has only the following outcomes:

| Contact | Actual parity pole divisor | Volume |
| --- | --- | --- |
| $C_1=C_2=0$ | $D_1+D_2\sim2H$ | $8V$ |
| $C_1=D_1$, $C_2=0$ | $D_2\sim H$ | $V$ |
| $C_2=D_2$, $C_1=0$ | $D_1\sim H$ | $V$ |

This proves Theorem B. No normality of a member of $|H|$, reducedness of $Z_i$, or freeness of the complete system is needed.

Thus the natural attempt to align both original canonical-orbit polar divisors with one minimum selector does not yield a strict source-volume decrement merely from contact. Atomicity converts contact into whole cancellation, which gives a tie. No contact gives an enlargement by a factor of eight.

The half-branch operation can still remove an even zero part from the enlarged parity divisor. For example, if the two zero divisors coincide, their contribution to $(f)_0$ is even. Equation (3) then makes the half-branch class linearly equivalent to $H$. This returns to the old selector; it does not by itself bound $V$.

## A common-nef comparison without one linear class

There is a related obstruction when the two inputs need not be linearly equivalent. Suppose $D_1,D_2$ are irreducible, their classes are nef-big on the same smooth model, and

$$
D_1^3=D_2^3=V.
\tag{18}
$$

If $C_1>0$, irreducibility gives $D_1\le Z_2$. Hence $D_2-D_1$ is linearly equivalent to an effective divisor. Nefness and the Khovanskii–Teissier inequality give

$$
V=(D_2^3)^{2/3}(D_1^3)^{1/3}
\le D_2^2D_1\le D_2^3=V.
$$

Equality forces $D_1,D_2$ to be numerically proportional, and their equal cubes make them numerically equal. The effective divisor $Z_2-D_1$ is then numerically trivial, so it is zero: a nonzero effective divisor has positive intersection with the square of an ample divisor. Thus $Z_2=D_1$ as actual divisors and $D_2\sim D_1$. The same argument applies to $C_2$.

It follows that nonzero contact again gives a whole cancellation and volume $V$. Otherwise

$$
D=D_1+D_2,
\qquad D^3\ge\bigl(V^{1/3}+V^{1/3}\bigr)^3=8V.
\tag{19}
$$

The inequality is strict if the two nef classes are not numerically proportional. This result requires a common nef model and irreducible polar divisors; those conditions are not inferred for arbitrary cubic replacements.

## What happens to the generic fibre

If the produced $D$ is an actual minimum selector, the existing [selector-pencil theorem](selector-pencil-support.md) applies to the pencil $\langle1,f\rangle\subset H^0(X,D)$. Its resolved connected generic surface is of general type. The map from the third cover to the $r$-line, where $r^2=f$, is its finite base change, so the geometric generic surface remains of general type. The two regular canonical forms on $M$ therefore do not force a nonbig horizontal support on that surface.

There is a second exact field observation. Relative to the original base field $\mathbf C(f_2)$, the covers

$$
F(\sqrt{f_1})\quad\text{and}\quad F(\sqrt{f_1f_2})
$$

become identical after adjoining $\sqrt{f_2}$ to that base. Their geometric generic fibres over this original pencil are therefore birationally the same. Parity replacement can change divisorial extension and global volume data, but it does not lower the geometric canonical volume of these generic fibres merely by this quadratic twist.

One must not replace this field statement with a claim that all contact corrections pull back vertically on a pencil resolution. Full pullbacks of source contact divisors can acquire horizontal exceptional components over pencil base curves. Those components are precisely part of the existing generic-surface obstruction.

## Remaining production requirement

The parity divisor now has an actual integral descent operation: remove the even zero part to obtain its half-branch class. It works whenever that class is movable, automatically in Picard rank one. If the operation reaches a minimum, either the zero divisor is reduced and the operation ties, or its failure is localized to nonzero fractional fixed order on the odd zero support, bounded coefficientwise by one half.

The atomic-contact calculation gives a separate decisive limitation: two original poles in the same minimum linear system produce a tie or an eightfold enlargement, not an automatic decrease. Their generic selector surface also remains of general type.

Further progress requires a new argument that makes the specific half-branch class movable, removes its odd fixed components while preserving integrality, or produces a relative projection outside the unchanged selector pencils. No such uniform argument, relative degree bound, or bound for the reduced-zero minimum is established here. The unrestricted Hodge-bound proposition remains unresolved.
