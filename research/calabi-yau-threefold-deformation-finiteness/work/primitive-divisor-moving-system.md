# A moving-system obstruction on a primitive divisor

Date: 2026-10-14. Status: proved by a reflexive elementary transform and Bogomolov–Gieseker. This extends the [generated-system theorem](primitive-divisor-pencil.md) to systems with base points and fixed divisors. It supplies an ambient extension condition, not a uniform threefold degree bound.

## Statement

Let \(X\) be a smooth projective complex threefold with

\[
\operatorname{Pic}(X)/\operatorname{torsion}=\mathbf Z[H],
\qquad H\text{ ample},
\]

and let \(i:S\hookrightarrow X\) be a smooth divisor in \(|H|\). Let \(A\) be any line bundle on \(S\), and let \(V\subset H^0(S,A)\) be a space of independent sections of dimension \(r\ge2\). Write \(D\) for its fixed divisor and \(M=A(-D)\) for its moving line bundle. Then

\[
\boxed{2r\,(H|_S\cdot M)\ge(r-1)H^3.}
\tag{1}
\]

In particular the same inequality holds with \(A\) in place of \(M\). Neither generation at the residual base points nor a Picard-rank condition on \(S\) is required.

For a Calabi–Yau threefold put \(d=H^3=K_S^2\). Every effective line bundle with at least two sections consequently satisfies

\[
K_SA\ge\frac d4.
\tag{2}
\]

If \(a=K_SA<d/2\), the full space of sections satisfies the stronger restriction

\[
h^0(S,A)\le\frac{d}{d-2a}.
\tag{3}
\]

These conclusions hold on special smooth divisors as well as general ones.

## Reflexive elementary transform

After removal of \(D\), the evaluation image is \(M\otimes I_B\), where \(B\subset S\) is zero dimensional. Define \(F\) by

\[
0\longrightarrow F\longrightarrow V\otimes\mathcal O_X
\longrightarrow i_*(M\otimes I_B)\longrightarrow0.
\tag{4}
\]

The target is pure of dimension two. At a closed point of \(B\), it has depth at least one, so the depth lemma gives \(\operatorname{depth}F\ge2\). Away from \(B\), the evaluation is the usual elementary transform along a smooth Cartier divisor and \(F\) is locally free. Thus \(F\) is torsion free and satisfies the reflexive extension condition on the smooth threefold; it is reflexive.

Set \(E=F^\vee\). Then \(E^\vee=F\). The zero-dimensional quotient between \(M\) and \(M\otimes I_B\) affects only the degree-six Chern character on \(X\). The same degree-four calculation as in the generated-system case gives

\[
\operatorname{rk}E=r,\qquad c_1(E)=H,
\qquad c_2(E)=i_*c_1(M).
\tag{5}
\]

Dualizing the inclusion in (4) gives \(V^*\otimes\mathcal O_X\to E\), an isomorphism off \(S\). Hence \(E\) is generically generated. Independence of the original sections gives

\[
H^0(X,E^\vee)=H^0(X,F)=0.
\tag{6}
\]

## Stability and discriminant

Let \(Q\) be a nonzero torsion-free proper quotient of \(E\), of rank \(q<r\). Generic generation gives a nonzero determinant section. If \(c_1(Q)\equiv aH\), effectivity implies \(a\ge0\). If \(a=0\), that section has no zero divisor, because every nonzero effective divisor intersects \(H^2\) positively. In particular its torsion line-bundle factor is trivial. The corresponding \(q\) global sections identify \(Q^{\vee\vee}\) with \(\mathcal O_X^q\) by reflexive extension across codimension at least two. Composing \(E\to Q^{\vee\vee}\) with a suitable coordinate projection contradicts (6).

Therefore \(a\ge1\), and

\[
\mu_H(Q)=\frac{ad}{q}>\frac dr=\mu_H(E).
\]

Thus \(E\) is slope-stable. Bogomolov–Gieseker applies to this reflexive sheaf and yields

\[
\bigl(2r c_2(E)-(r-1)c_1(E)^2\bigr)H\ge0.
\]

Equation (5) proves (1). Equivalently, restrict to a sufficiently high general smooth ample surface avoiding the finite non-locally-free locus, use stable restriction and the surface discriminant inequality, and divide by the restriction degree. The effective divisor \(D\) has nonnegative \(H|_S\)-degree, giving the stated bound for \(A\). Taking two independent sections proves (2); taking all sections and rearranging \(2ra\ge(r-1)d\) proves (3).

## Rational pencil

Suppose \(K_X\simeq\mathcal O_X\). Let a pencil on \(S\) have moving part \(M\), and suppose its rational map to \(\mathbf P^1\) has connected general fiber. Resolve its base points by successive blowups \(\pi:\widetilde S\to S\). Write \(m_j\ge1\) for the multiplicity of a general moving member at each ordinary or infinitely near base point, and \(F\) for the resulting smooth general fiber of genus \(g\). In the total-transform exceptional basis,

\[
F=\pi^*M-\sum_jm_jE_j^*,\qquad
K_{\widetilde S}=\pi^*K_S+\sum_jE_j^*.
\]

Since \(F^2=0\), adjunction gives

\[
K_SM=2g-2-\sum_jm_j.
\]

Consequently (1) for \(r=2\) gives

\[
\boxed{H^3\le8(g-1)-4\sum_jm_j.}
\tag{7}
\]

The empty sum recovers the morphism case. Base points strengthen the necessary inequality. For a strict Calabi–Yau threefold, \(q(S)=0\), so the connected base of any resolved pencil is again \(\mathbf P^1\).

## Remaining question

The argument excludes a primitive Calabi–Yau extension whenever a surface has a moving divisor of canonical degree below \(K_S^2/4\). It does not show that every surface with \(c_2(S)-K_S^2=12\) has such a divisor. The [explicit bidouble-cover comparison](primitive-canonical-surface.md) already supplies excluded examples, but no low-degree system is forced on an arbitrary candidate. The unrestricted primitive degree and the original deformation-finiteness problem remain open.
