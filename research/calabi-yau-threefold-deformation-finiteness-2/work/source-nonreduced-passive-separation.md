# Passive separation on the full Cartier support

Date: 2026-10-28. Status: deductions in the actual ideal-kernel sector, retaining arbitrary support multiplicities and contained residual curves; awaiting independent review.

## Result

Retain the actual hypotheses and bounded parameter frame of [the passive-support theorem](source-passive-residual.md). At a noncommon nonflat source point, let \(S\) be the full effective Cartier divisorial fiber, \(C\) its full residual lci curve, and \(\lambda\) the actual nef relative-dualizing line on \(S\). The tangent system is

\[
V\subset H^0(S,\mathcal A),
\qquad
\mathcal A=\lambda\otimes\mathcal O_S(-S).
\tag{1}
\]

No regular section on \(S\) is assumed. Let \(D\le S\) be the maximal common divisorial vanishing of this system, with the precise scheme-theoretic definition below, and put \(R=S-D\).

**Theorem.** In the original bounded \((Y,H)\) frame:

* The full effective Cartier divisors \(D\), including all their coefficients, form a bounded family.
* If \(R\ne0\), a general divided tangent section is regular on the full Cartier scheme \(R\). Its zero curve \(A_R\) is a bounded embedded lci curve.
* The full residual degree satisfies \(HC\le K\), without a regular tangent section on \(S\).
* There is one integer \(q\) such that \(S+qH\) is nef for every such actual support, including nonreduced and reducible supports.

The key identities are

\[
\boxed{\gamma=[A_R]+[C]-D^2,}
\qquad
\boxed{b=\frac12\deg(\lambda|_{A_R})+
\frac12\deg\lambda_C,}
\tag{2}
\]

where \(d=H\gamma\le K\), \(1\le b\le49\), and \(\lambda_C\simeq\omega_C(2S)\) is the retained actual residual dualizing line. The first identity is numerical, not a claim that \(-D^2\) is an effective curve cycle. If \(V=0\), take \(D=S\), \(R=0\), and \(A_R=\varnothing\); the identities and conclusions remain valid.

Separating passive vanishing introduces the exact correction

\[
\boxed{\omega_{A_R}\simeq
\lambda|_{A_R}\otimes\mathcal O_{A_R}(-2D).}
\tag{3}
\]

It would be incorrect to discard this twist or declare \(\lambda(-2D)\) nef. Instead, the passive matrix bounds \(D\), and the exact charge identity bounds the corrected curve. All nilpotent layers in both \(D\) and \(R\) are retained.

This theorem does not bound the degree of the remaining \(R\), nor every original passive multiplicity. The common vanishing order can be smaller than the coefficient of that prime in \(S\). The remaining full-support degree problem is stated at the end.

## Retained actual input

The following statements are used at their recorded scope.

* [The actual torsion and Chern calculation](source-passive-residual.md#the-chern-identity-bounds-the-full-coefficients) gives

    \[
    \gamma=\lambda\cdot[S]-S^2+[C].
    \tag{4}
    \]

    Here \(\lambda\cdot[S]\) denotes the pushed-forward first-Chern intersection on the full Cartier surface; an extension of \(\lambda\) to \(Y\) is not assumed.
* The same note's [Euler identity](source-passive-residual.md#the-contained-residual-part-has-zero-node-charge) gives

    \[
    b=\chi(S,\lambda)-\chi(\mathcal O_S)+SC-\chi(\mathcal O_C),
    \qquad
    SC-\chi(\mathcal O_C)=\frac12\deg\lambda_C\ge0.
    \tag{5}
    \]

* A reduced prime \(P\subset S\) on which the whole tangent system vanishes is passive. Its reduced support belongs to a bounded family, \(P\gamma=0\), and the original node Hessian gives

    \[
    (\lambda|_P)^{\otimes2}\simeq\mathcal O_P.
    \tag{6}
    \]

* For the distinct passive primes in one actual fiber, the matrix

    \[
    Q_{ij}=HP_iP_j
    \tag{7}
    \]

    is negative definite. Because the reduced passive configurations are bounded, these matrices range over a finite set. Their principal submatrices therefore satisfy one uniform estimate

    \[
    -u^{\mathsf T}Qu\ge\varepsilon\|u\|^2
    \qquad(\varepsilon>0).
    \tag{8}
    \]

The last assertion is the [global passive discriminant theorem](source-passive-residual.md#the-passive-intersection-matrix-is-negative-definite), not a consequence inferred merely from a local nodal equation.

## The maximal common Cartier vanishing

Write \(S=\sum_i m_iP_i\), with \(P_i\) distinct reduced primes. At the generic point of \(P_i\), the ambient smooth threefold has a discrete valuation ring, and \(\mathcal O_S\) is its quotient by the \(m_i\)-th power of a uniformizer. Trivialize \(\mathcal A\) there. For a tangent section \(s\), let

\[
\operatorname{ord}_i(s)\in\{0,\ldots,m_i\}
\]

be its truncated order, with order \(m_i\) for the zero element in this quotient. Define

\[
\nu_i=\min_{s\in V}\operatorname{ord}_i(s),
\qquad
D=\sum_i\nu_iP_i,
\qquad R=S-D.
\tag{9}
\]

If \(V=0\), every \(\nu_i=m_i\). These orders do not depend on the local frame. A prime occurs in \(D\) exactly when every section restricts to zero on its reduction, so every prime of \(D\) is passive.

Both \(D\) and \(R\) are effective Cartier divisors in smooth \(Y\), even if they share reduced components. The Cartier residual sequence is

\[
0\longrightarrow\mathcal A|_R(-D)
\longrightarrow\mathcal A
\longrightarrow\mathcal A|_D\longrightarrow0.
\tag{10}
\]

Locally the first arrow is multiplication by an equation of \(D\). It is injective also when \(D\) and \(R\) share a prime: cancellation takes place in the regular ambient ring, before passing to the quotient by the equation of \(S=D+R\).

Every member of \(V\) restricts to zero on \(D\). Indeed, it vanishes at every associated generic point with its full truncated order in (9). A Cartier hypersurface is Cohen–Macaulay and has no embedded associated prime, so this generic vanishing is vanishing as a section on \(D\). Equation (10) therefore factors the actual system uniquely through

\[
V_R\subset H^0\bigl(R,\mathcal A|_R(-D)\bigr).
\tag{11}
\]

At every reduced component remaining in \(R\), some divided section has order zero at its generic point, by minimality of \(\nu_i\). Avoiding the finitely many corresponding proper linear subspaces of \(V_R\) gives a section nonzero on every reduced component. Since \(R\) is Cohen–Macaulay, it is a nonzerodivisor on the full \(R\). Let \(A_R\subset R\) be its effective Cartier zero curve, possibly empty. It is lci in smooth \(Y\).

The line it cuts is

\[
\mathcal O_R(A_R)
\simeq\lambda|_R\otimes\mathcal O_R(-S-D)
=\lambda|_R\otimes\mathcal O_R(-R-2D).
\tag{12}
\]

Adjunction proves (3). Thus this construction recovers regularity on a residual Cartier scheme, with a controlled correction still to be proved; it does not produce a regular member of the original system on \(S\).

## The passive defect bounds its own coefficient

As a numerical curve class, the Cartier section in (12) gives

\[
[A_R]=\lambda\cdot[R]-(S+D)R
=\lambda\cdot[R]-R^2-2DR.
\tag{13}
\]

Substitute \(S=D+R\) in (4), retaining the full cycles with multiplicity:

\[
\gamma=[A_R]+[C]+\lambda\cdot[D]-D^2.
\tag{14}
\]

Equation (6) makes \(\lambda\cdot[D]\) numerically zero. This proves the first identity in (2). Intersecting with the original ample divisor gives

\[
\boxed{d=HA_R+HC-HD^2.}
\tag{15}
\]

The first two terms on the right are nonnegative. Write \(\nu\) for the coefficient vector of \(D\) in its passive-prime set. Equations (7)–(8) now give

\[
\varepsilon\|\nu\|^2
\le-HD^2\le d\le K,
\qquad
\boxed{\|\nu\|\le\sqrt{K/\varepsilon}.}
\tag{16}
\]

Since the reduced passive supports are already bounded, this bounds the actual divisors \(D\), not only their numerical classes. An effective Cartier divisor in smooth \(Y\) is determined by its reduced prime components and their integer coefficients; the finitely many bounded coefficients and bounded prime families provide a finite-type family of these divisors.

Equation (15) also yields

\[
\boxed{HA_R+HC=d+HD^2\le K.}
\tag{17}
\]

The argument never compares the common vanishing orders \(\nu_i\) to the separate smoothing orders of the node discriminant. The discriminant supplies the matrix (8); the actual tangent orders enter only through (9) and the Chern identity.

## The complete dualizing charge survives

The Euler calculation retains the two Cartier pieces and their multiplicities. Their exact sequences are

\[
0\to\mathcal O_R(-D)\to\mathcal O_S\to\mathcal O_D\to0,
\]

\[
0\to\lambda|_R(-D)\to\lambda\to\lambda|_D\to0.
\tag{18}
\]

One has

\[
\chi(D,\lambda|_D)=\chi(\mathcal O_D).
\tag{19}
\]

For example, remove the prime components of \(D\) one at a time, retaining each occurrence of a multiple prime. The successive Cartier layers are line bundles on the reduced primes, twisted by earlier layers. Tensoring each layer by \(\lambda|_P\) does not change its Euler characteristic, since (6) is torsion and Riemann–Roch is insensitive to torsion. Adding the layer identities proves (19). This does not assert that \(\lambda|_D\) itself is torsion, or remove its nilpotent gluing data.

On the Gorenstein surface \(R\), Serre duality and (12) give

\[
\chi\bigl(R,\lambda|_R(-D)\bigr)
=\chi\bigl(R,\mathcal O_R(-A_R-D)\bigr).
\]

Using (18)–(19) and the Cartier sequence of \(A_R\),

\[
\begin{aligned}
\chi(S,\lambda)-\chi(\mathcal O_S)
&=\chi\bigl(R,\mathcal O_R(-A_R-D)\bigr)
-\chi\bigl(R,\mathcal O_R(-D)\bigr)\\
&=-\chi\bigl(A_R,\mathcal O_{A_R}(-D)\bigr)\\
&=-\chi(\mathcal O_{A_R})+DA_R.
\end{aligned}
\tag{20}
\]

The curve adjunction formula (3) says

\[
-\chi(\mathcal O_{A_R})+DA_R
=\frac12\deg(\lambda|_{A_R}).
\tag{21}
\]

Substituting (20)–(21) into (5) proves the second identity in (2). Both relative-dualizing lines have nonnegative degrees on their full curve cycles, by the retained actual nodal geometry. Consequently

\[
0\le\deg(\lambda|_{A_R})\le2b,
\qquad
0\le\deg\lambda_C\le2b.
\tag{22}
\]

The divided curve is therefore bounded before \(R\). Since \(D\) is bounded, choose a uniform \(q_0>0\) such that \(q_0H\pm D\) are ample. Equations (3), (17), and (22) give

\[
\chi(\mathcal O_{A_R})
=DA_R-\frac12\deg(\lambda|_{A_R}),
\qquad
-q_0K-b\le\chi(\mathcal O_{A_R})\le q_0K.
\tag{23}
\]

Together with \(HA_R\le K\), this leaves finitely many Hilbert polynomials for the actual lci curves \(A_R\) in the bounded ambient frame. This proves their embedded boundedness. No identification of \(A_R\) with an entire flat limit of ordinary curves is needed: (13)–(23) come from the retained actual point object and the Cartier exact sequences.

## A uniform nef shift without a regular full section

Boundedness of the embedded \(A_R\)'s gives one integer \(q_A\) for which

\[
I_{A_R/Y}(q_AH)
\quad\text{is globally generated}.
\tag{24}
\]

The Cartier quotient on \(R\) gives a generated line

\[
\mathcal O_R(q_AH-A_R).
\]

By (12),

\[
\mathcal O_Y(S+D+q_AH)|_R
\simeq\lambda|_R\otimes\mathcal O_R(q_AH-A_R).
\tag{25}
\]

Both factors on the right are nef on every reduced integral curve of \(R\). Adding the ample \(q_0H-D\) shows that

\[
\bigl(S+(q_A+q_0)H\bigr)|_R
\quad\text{is nef}.
\tag{26}
\]

It remains to include components removed completely from \(R\). Every such prime is passive. For any passive prime, the retained residual-intersection theorem gives the actual effective Cartier curve

\[
D_P=C\cap P,
\qquad \mathcal O_P(S+D_P)\text{ globally generated}.
\tag{27}
\]

Since \(\mathcal O_C\twoheadrightarrow\mathcal O_{D_P}\), equation (17) bounds \(HD_P\le HC\le K\). The [Cartier-line transfer lemma](source-passive-residual.md#bounded-degree-gives-bounded-cartier-line-bundles), applied to the bounded reduced passive-prime family, supplies one \(q_P\) for which

\[
\mathcal O_P(q_PH-D_P)
\quad\text{is globally generated}.
\]

Tensoring with (27) makes \(\mathcal O_P(S+q_PH)\) generated. This includes singular and nonnormal passive primes and contained residual curves.

Take \(q\ge\max\{q_A+q_0,q_P,1\}\). Equations (26)–(27) prove nonnegative degree against every integral curve contained in \(S\). For a curve not contained in its support, effectivity gives nonnegative intersection with \(S\), and the ample twist gives positive intersection. Therefore

\[
\boxed{S+qH\text{ is nef on }Y.}
\tag{28}
\]

For \(R=0\), the already bounded \(S=D\) gives the same conclusion after enlarging \(q\). This proves the theorem.

## What has been separated and what remains

The maximal tangent vanishing \(D\) can be strictly smaller than the full passive part of \(S\). For example, at the generic point of a multiple prime a tangent system can have minimum order \(\nu_i<m_i\). Dividing removes \(\nu_iP_i\), while the residual Cartier scheme \(R\) retains \((m_i-\nu_i)P_i\). Nothing in the proof replaces that remainder by its reduction.

Thus (16) bounds the common vanishing layers, not every support coefficient. The full passive-coefficient theorem still applies once the remaining nonpassive divisors are bounded. Its bounded-residual-degree version is now available automatically by (17), but this is not a proof that the active degree is bounded.

Likewise, (22) bounds dualizing charge and (23) bounds the divided tangent curve; neither identifies the remaining \(R\) as a new actual transformed point support. The original extension, its function algebra and all its nilpotent automorphisms remain attached to \(S\). The extension budget must still use \(H^0(\mathcal O_S)\), rather than substitute \(H^0(\mathcal O_R)\) or the constants.

The universal shift (28) converts a further upper bound for \(S\gamma\) into a full support-degree bound:

\[
H^2S+qH^3\le18d^2(S\gamma+qd).
\tag{29}
\]

The remaining intersections on \(R\), the full residual correction, and any argument bounding the original global-function algebra must therefore be treated with the retained \(D\)-terms. What is now established is that failure of a regular first-order section on the full nonreduced support produces only a bounded Cartier vanishing divisor, a bounded divided tangent curve, and a uniform nef shift. No unrestricted source or CY deformation-finiteness conclusion is claimed.
