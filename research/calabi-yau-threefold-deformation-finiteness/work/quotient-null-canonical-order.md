# Order rigidity of the canonical assignment

Date: 2026-10-14. Status: an exact reduction for the actual canonical assignment. Order preservation is not established. If it holds even for relative-interior bounded-positive increments, it forces additivity, a linear extension to the Lorentz space, and independence of all normalized canonical squares. Thus a current-valued concavity or monotonicity argument would already prove a substantial rigidity theorem.

## Setting

Use the domain \(\mathscr K_b\), the canonical currents \(\mathsf P_D\), and their homogeneity and automorphism equivariance from [canonical current](quotient-null-canonical.md). The real space
\[
W=\ker(c_2(X)\cdot-)
\]
has dimension three. Write its accepted Lorentz quadratic form in the normalization
\[
v^2=q(v)c_2(X),\qquad
vw=B(v,w)c_2(X),\qquad q(v)=B(v,v).
\tag{1}
\]
It is positive on \(\mathscr K_b\). The actual non-elementary group supplies three independent Green classes \(\alpha_1,\alpha_2,\alpha_3\), with Hölder positive representatives \(T_1,T_2,T_3\). Every positive linear combination of these three classes lies in \(\mathscr K_b\). Every Green class \(\alpha\) has a unique positive representative \(T_\alpha\), and
\[
q(\alpha)=0,\qquad T_\alpha^2=0.
\tag{2}
\]
These are the accepted [Green-ray rigidity](quotient-null-rigidity.md) and null-product statements.

Besides its stability under addition within \(\mathscr K_b\), the domain has the following useful boundary stability:
\[
D\in\mathscr K_b,\quad s\ge0
\quad\Longrightarrow\quad
D+s\alpha\in\mathscr K_b.
\tag{3}
\]
Indeed this sum remains in the relative interior of the nef null face, and \(\mathsf P_D+sT_\alpha\) is a bounded positive representative. No continuity of \(D\mapsto\mathsf P_D\) inside the cone is assumed below.

## Interior order already implies additivity

Consider the following order property:
\[
\mathsf P_E-\mathsf P_D\ge0
\quad\text{whenever}\quad
D,E\in\mathscr K_b,\quad E-D\in\mathscr K_b.
\tag{4}
\]
Thus (4) only tests increments in the stated relative-interior domain. It does not initially test a boundary Green-ray increment.

**Proposition.** Property (4) is equivalent to additivity of the canonical assignment on \(\mathscr K_b\). If either holds, the assignment is the restriction of a linear map
\[
\mathsf L:W\longrightarrow
\{\text{real closed \((1,1)\)-currents with bounded potentials}\},
\tag{5}
\]
and \(\mathsf L(\alpha)=T_\alpha\) for every actual Green class.

**Proof.** Assume (4). Fix \(D\in\mathscr K_b\), a Green class \(\alpha\), and \(s>0\), and set
\[
E=D+s\alpha,\qquad E_\varepsilon=(1+\varepsilon)D+s\alpha.
\]
All these classes belong to \(\mathscr K_b\). Their relevant differences are
\[
E_\varepsilon-E=\varepsilon D,\qquad
(1+2\varepsilon)E-E_\varepsilon
=\varepsilon D+2\varepsilon s\alpha,
\]
which belong to \(\mathscr K_b\) by (3). Order and homogeneity give
\[
0\le\mathsf P_{E_\varepsilon}-\mathsf P_E
\le2\varepsilon\mathsf P_E.
\tag{6}
\]
In particular \(\mathsf P_{E_\varepsilon}\to\mathsf P_E\) weakly; this convergence follows directly from order and the mass bound in (6).

Also \(E_\varepsilon-D=\varepsilon D+s\alpha\in\mathscr K_b\). Hence \(\mathsf P_{E_\varepsilon}\ge\mathsf P_D\), and passage to the limit shows that \(\mathsf P_E-\mathsf P_D\) is positive with class \(s\alpha\). Green-ray uniqueness therefore gives the exact translation rule
\[
\boxed{\mathsf P_{D+s\alpha}
=\mathsf P_D+sT_\alpha.}
\tag{7}
\]

Let \(F=\sum_i b_i\alpha_i\), with all \(b_i>0\). Starting at \(\varepsilon F\in\mathscr K_b\), apply (7) successively to the three increments \(b_i\alpha_i\). Homogeneity gives
\[
(1+\varepsilon)\mathsf P_F
=\mathsf P_{(1+\varepsilon)F}
=\varepsilon\mathsf P_F+\sum_i b_iT_i.
\]
Consequently
\[
\mathsf P_F=\sum_i b_iT_i.
\tag{8}
\]

For arbitrary \(D\in\mathscr K_b\), write \(D=\sum_i d_i\alpha_i\). Choose \(a_i>0\) so that \(b_i=d_i+a_i>0\). Equation (7), followed by (8), gives
\[
\mathsf P_D+\sum_i a_iT_i
=\mathsf P_{\sum_i b_i\alpha_i}
=\sum_i b_iT_i.
\]
Thus
\[
\boxed{\mathsf P_D=\sum_i d_iT_i.}
\tag{9}
\]
This defines the linear map (5), proves additivity, and in fact gives Hölder potentials for every canonical current under hypothesis (4).

For a Green class not among the chosen basis, apply (7) once more and compare it with the linear formula on \(D+s\alpha\) and \(D\). This yields \(\mathsf L(\alpha)=T_\alpha\).

Conversely, if the canonical assignment is additive and \(E-D\in\mathscr K_b\), then
\[
\mathsf P_E-\mathsf P_D=\mathsf P_{E-D}\ge0.
\]
This proves (4). \(\square\)

## The forced common square

**Proposition.** Under the equivalent properties above there is one positive closed current \(\mathsf R_*\), of class \(c_2(X)\), such that
\[
\boxed{\mathsf L(v)\wedge\mathsf L(w)=B(v,w)\mathsf R_*
\quad\text{for every }v,w\in W.}
\tag{10}
\]
In particular,
\[
\frac{\mathsf P_D^2}{q(D)}=\mathsf R_*
\quad(D\in\mathscr K_b).
\tag{11}
\]
The current \(\mathsf R_*\) is invariant under the actual automorphism group, has locally moderate trace, and is laminar by the accepted geometric result for mixed Green products.

**Proof.** Products of values of \(\mathsf L\) are defined by bilinearity from the bounded positive currents \(T_i\). For any smooth test \((1,1)\)-form \(\zeta\),
\[
v\longmapsto
\langle\mathsf L(v)^2,\zeta\rangle
\]
is a real quadratic form on \(W\). It vanishes at every Green class by (2) and the preceding proposition. The actual non-elementary group has infinitely many distinct Green eigenrays on the projective null conic \(q=0\). A quadratic form vanishing on this infinite subset is proportional to \(q\): two distinct plane conics cannot have more than four intersection points unless they share a component, and the nondegenerate conic \(q=0\) is irreducible.

Fix \(D_0\in\mathscr K_b\) and put
\[
\mathsf R_*=\mathsf P_{D_0}^2/q(D_0).
\]
The preceding test-form argument gives \(\mathsf L(v)^2=q(v)\mathsf R_*\) as currents. Polarization proves (10). Positivity and the class statement follow from the definition using \(D_0\).

Take the attracting and repelling Green classes of one hyperbolic automorphism. Since \(B(\alpha_+,\alpha_-)>0\), equation (10) gives
\[
\mathsf R_*=
\frac{T_+\wedge T_-}{B(\alpha_+,\alpha_-)}.
\tag{12}
\]
The local moderation and laminarity here follow from this equality with the actual Hölder Green product, using the accepted [moderation](quotient-null-moderate.md) and [transverse geometric approximation](quotient-null-transversality.md). They are not transferred merely from the class \(c_2(X)\).

Naturality on the nonempty open subset \(\mathscr K_b\) gives
\[
g^*\mathsf L(v)=\mathsf L(g^*v)
\quad(v\in W).
\]
The group preserves \(q\), so (10) or (11) implies \(g^*\mathsf R_*=\mathsf R_*\). \(\square\)

## Scope of a concavity argument

Current-valued superadditivity would state
\[
\mathsf P_{D+E}\ge\mathsf P_D+\mathsf P_E.
\tag{13}
\]
Its difference is a positive closed current of zero cohomology class. Its mass against a Kähler square is therefore zero, so the difference vanishes. Subadditivity has the same consequence. More generally, any current-valued concavity or convexity inequality on segments is automatically equality because both sides have the same class. For a linear smooth background splitting and smooth-volume mean-zero potentials, a pointwise concavity inequality likewise integrates to equality and cannot yield a weaker conclusion.

Thus ordinary concavity language cannot supply a nontrivial intermediate positivity estimate here. Order preservation would already give the linear formula (9), the common square (11), and the actual Green-product identification (12). None of these stronger statements follows at present from homogeneity, approach independence, or equivariance alone. The arguments above neither establish order preservation nor promote the resulting measured lamination to a coherent holomorphic foliation.
