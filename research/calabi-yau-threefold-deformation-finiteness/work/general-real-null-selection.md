# Rational selection from a real Chern-zero face

**Dependency correction (2026-10-27).** The [type-III Euler correction](general-type-iii-euler-correction.md) restricts the earlier positive-cube and two-flop arguments for a negative-Chern prime. Any conclusion in this note using that shortcut, or the resulting universal negative-prime nullity theorem, is conditional on the required Chern and cubic bounds along its actual program; arbitrary nonnormal terminal type III is not covered by the cited classification. Assertions proved without that dependency retain their stated scope. In particular, no universal bound of two or three null flops is currently justified by that route.

Date: 2026-10-23. Status: three conditional selection criteria and an actual obstruction to positive-current mass, with the deductions below; independent mathematical review remains pending. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: the [null-face realization theorem](general-null-face-realization.md) gives selection and contraction mechanisms without an automorphism hypothesis. Negative-Chern prime divisors are independent and finite; a transverse numerical-dimension-two rational envelope yields a rational null class or an actual divisorial contraction after at most two null flops. In numerical dimension one, saturation by null prime divisors yields a rational big null class. Tangent envelopes and continuation on canonical targets remain unresolved.

## Result

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\) and \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). Write

\[
F_X=\operatorname{Nef}(X)\cap c_2(X)^\perp.
\]

The [movable Chern-zero theorem](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef) identifies this with the Chern-zero face of the closed movable cone. A nonzero rational point in this face is enough for the present reduction: a non-big point gives a fibration under accepted numerical semiampleness, while a big point gives the classified birational \(c_2\)-contraction. Thus rational selection must allow big points.

This note supplies the following sufficient additional hypotheses.

| Additional hypothesis | Selected integral nef class |
| --- | --- |
| A nonidentity unipotent action of a biregular automorphism on \(N^1(X)\) | \(D\ne0\), \(c_2D=D^3=0\) |
| A biregular automorphism whose first dynamical degree is quadratic and greater than one | \(c_2D=D^3=0\), \(D^2\ne0\) |
| A solvable, Zariski-connected action on \(N^1(X)\) of dynamical rank two, with \(c_2(X)\ne0\) | \(c_2D=0\), \(D^3>0\) |

None of these hypotheses has been deduced from the existence of an arbitrary real non-big point of \(F_X\).

There is also a simply connected strict Calabi–Yau threefold with a real nef \(\nu=2\) class \(\alpha\in F_X\) whose positive-current representative is unique and has zero Lelong numbers everywhere. In particular, \(\alpha\) cannot dominate a nonzero effective real divisor. This removes finite fundamental group as a possible justification for a universal positive-mass argument in this branch. The example itself is already in the classified bounded collection and is fibered.

## Unipotent selection

**Proposition.** Suppose \(u\in\operatorname{Aut}(X)\) is biregular and

\[
u^*=I+N\quad\text{on }N^1(X),
\qquad N\ne0\text{ nilpotent}.
\]

Then \(F_X\) contains a nonzero integral class \(D\) with \(D^3=0\).

Choose the largest \(k\ge1\) for which \(N^k\ne0\), and choose an ample integral class \(H\) outside \(\ker N^k\). Set \(D=N^kH\). The binomial expansion gives

\[
\frac{k!}{n^k}(u^n)^*H\longrightarrow D.
\tag{1}
\]

Every term on the left is ample, so \(D\) is nef; it is nonzero and integral by construction. Automorphisms preserve both the cubic and the Chern functional. Therefore

\[
D^3
=\lim_{n\to\infty}\frac{(k!)^3}{n^{3k}}H^3=0,
\qquad
c_2(X)D
=\lim_{n\to\infty}\frac{k!}{n^k}c_2(X)H=0.
\tag{2}
\]

The [accepted semiampleness reduction](general-semiample-reduction.md#numerical-equivalence-and-torsion) now gives a fibration. This part of the argument constructs the rational class explicitly; it does not require rationality of a preselected limiting ray. \(\square\)

In particular, the proposition applies whenever a biregular automorphism has infinite-order action on the numerical divisor lattice and all its eigenvalues have modulus one. Its eigenvalues are algebraic units whose conjugates also have modulus one, so they are roots of unity. A power is unipotent, and infinite order ensures that this power is nonidentity.

More generally, an infinite subgroup of the numerical lattice automorphism group in which every element has spectral radius one contains such an element. Intersect with the finite-index principal congruence subgroup of level three, which is torsion-free; any nonidentity element in that intersection has infinite order. For the present strict Calabi–Yau threefold, the kernel of the numerical representation of \(\operatorname{Aut}(X)\) is finite: it preserves an ample class up to finitely many torsion twists, and the resulting polarized automorphism group is zero-dimensional because \(H^0(X,T_X)=H^2(X,\mathcal O_X)=0\). Thus an infinite group consisting entirely of null-entropy automorphisms also supplies (1).

## Quadratic entropy selection

**Proposition.** Suppose a biregular automorphism \(f\) of \(X\) has quadratic first dynamical degree \(d_1(f)>1\). Then there is a nonzero integral nef divisor \(D\) such that

\[
c_2(X)D=D^3=0,
\qquad D^2\ne0.
\tag{3}
\]

Consequently the accepted semiampleness input gives a genus-one fibration over a surface.

Replace \(f\) by \(g=f^2\), and put \(\lambda=d_1(g)\). The action on the numerical divisor lattice is an integral lattice automorphism. Its quadratic eigenvalue is an algebraic unit; after squaring, its other conjugate is \(\lambda^{-1}\). Let \(q\in\mathbb Q[t]\) be the quadratic minimal polynomial of \(\lambda\). Thus \(\lambda^{-1}\) also occurs in \(g^*\).

For an automorphism of a compact Kähler threefold, occurrence of \(d_1(g)^{-1}\) on \(H^{1,1}\) implies \(d_1(g)=d_2(g)\), by [Oguiso–Truong, Proposition 1(2), §2.3](https://arxiv.org/pdf/1309.4851v2). Hence

\[
d_1(g)=d_2(g)=\lambda>1.
\tag{4}
\]

The strict inequality \(d_1(g)^2>d_2(g)\) makes the first dynamical degree an algebraically simple eigenvalue on \(H^{1,1}\), by [Truong, Theorem 1](https://arxiv.org/pdf/1212.1091v1). Biregular automorphisms satisfy the required stability condition. Apply this also to \(g^{-1}\), whose two nontrivial dynamical degrees are again \(\lambda\). Choose nonzero nef Perron eigenvectors \(v_+,v_-\) with

\[
g^*v_+=\lambda v_+,
\qquad g^*v_-=\lambda^{-1}v_-.
\]

Since both eigenvalues are simple,

\[
W=\mathbb Rv_++\mathbb Rv_-=
\ker\bigl(q(g^*):N^1(X)_{\mathbb R}\to N^1(X)_{\mathbb R}\bigr)
\tag{5}
\]

is a two-dimensional rational subspace. Here \(H^2(X,\mathcal O_X)=0\) identifies the real \((1,1)\)-space with the real numerical divisor space, so no transcendental eigenspace is being omitted.

Chern invariance gives \(c_2(X)v_+=c_2(X)v_-=0\). Moreover, \(v_+^2=0\): a nonzero square would be an eigenvector on \(H^{2,2}\) with eigenvalue \(\lambda^2>d_2(g)\). Apply the same argument to \(g^{-1}\) to get \(v_-^2=0\).

The relatively open sector

\[
\mathbb R_{>0}v_++\mathbb R_{>0}v_-\subset W
\]

contains a rational point because \(W\) is rational. Scale one to an integral class \(D=av_++bv_-\), with \(a,b>0\). This class is nef and Chern-zero. The two vanishing squares give \(D^3=0\). For an ample divisor \(H\), the Hodge index form \(H(-)(-)\) is Lorentzian, and distinct nonzero nef isotropic rays have positive pairing. Thus

\[
HD^2=2abHv_+v_->0,
\]

which proves (3). \(\square\)

The rational plane in (5) is the decisive extra information. Merely knowing that an irrational nef eigenvector has cube zero would not supply a rational point of the cone.

## Maximal dynamical rank

Suppose \(c_2(X)\ne0\) and \(G\le\operatorname{Aut}(X)\) has solvable, Zariski-connected image on \(N^1(X)\). Assume its null-entropy subgroup \(N(G)\) satisfies

\[
G/N(G)\simeq\mathbb Z^2.
\tag{6}
\]

Then \(F_X\) contains a big integral class. This is a corollary extracted from the proof of [Keum–Oguiso–Zhang, Lemma 5.2, pp. 13–14](https://arxiv.org/pdf/math/0703103), rather than from the lemma's stated dichotomy alone. Their second case has entropy quotient of rank at most one. Under (6), their first case supplies three nef Chern-zero classes with positive triple intersection. Their sum \(B\) is big and nef, with \(c_2(X)B=0\). Local rational polyhedrality of the nef cone inside the big cone, intersected with the rational supporting hyperplane \(c_2(X)^\perp\), supplies a nearby rational big point of \(F_X\); clear denominators.

The resulting big semiample divisor yields the actual classified birational \(c_2\)-contraction described in [the preceding boundary note](general-chern-null-boundary.md#a-movable-chern-zero-class-is-nef). For finite fundamental group this enters the already established bounded endpoint. This mechanism deliberately permits big classes, as the Klein example requires.

## A simply connected obstruction to positive mass

Let

\[
E=\mathbb C/(\mathbb Z+\mathbb Z\zeta),\qquad
\zeta=e^{2\pi i/3},\qquad A=E^3,
\]

and let \(X_3\) be the crepant resolution of \(Y=A/\langle\zeta I\rangle\). This is a smooth projective strict Calabi–Yau threefold with \(\pi_1(X_3)=1\); it is the Calabi source in [Oguiso–Sakurai, Theorem (3.4)(2-0)](https://arxiv.org/pdf/math/9909175).

Use the real Hermitian matrix

\[
v=(1,\sqrt2,\sqrt3),\qquad
M=I-\frac{vv^*}{6}.
\tag{7}
\]

It is semipositive of rank two, with complex kernel \(\mathbb Cv\). Let \(\omega_M\) be its constant real \((1,1)\)-form on \(A\). The complex multiplication of \(E\) gives \(\rho(A)=9=h^{1,1}(A)\), so its class belongs to \(N^1(A)_{\mathbb R}\). Scalar multiplication by \(\zeta\) preserves it. Invariant numerical divisor classes descend over \(\mathbb R\) through a finite quotient, for example by the norm construction after clearing denominators for rational classes. Let \(\beta\in N^1(Y)_{\mathbb R}\) be the descended class and put \(\alpha=p^*\beta\), where \(p:X_3\to Y\) is the resolution.

Nefness is detected by finite pullback. Thus \(\beta\) and \(\alpha\) are nef. Rank two gives \(\alpha^3=0\) and \(\alpha^2\ne0\). More explicitly, the finite quotient diagram below pulls \(\alpha\) back to the pullback of \([\omega_M]\), whose square is nonzero and whose cube is zero.

Blow up the 27 scalar fixed points of \(A\). There is a finite degree-three quotient map

\[
\widetilde A=\operatorname{Bl}_{27}A
\overset{q}{\longrightarrow}X_3,
\qquad
\widetilde A\overset{b}{\longrightarrow}A,
\qquad q^*\alpha=b^*[\omega_M].
\tag{8}
\]

This is the quotient-resolution construction of [Filippini–Garbagnati, §1](https://arxiv.org/pdf/1102.1854). Their computation on p. 8 gives

\[
c_2(X_3)=2\sum_{i=1}^{27}[\ell_i],
\tag{9}
\]

where \(\ell_i\) is a line in an exceptional plane. Since \(\alpha\ell_i=0\), we have \(c_2(X_3)\alpha=0\).

### Rigidity on the torus

The leaves of the kernel foliation of \(\omega_M\) are translates of \(\mathbb Cv\), and they are dense in \(A\). To see this, write a point of \(A\) in real coordinates \(x_j+\zeta y_j\). On the complex line \(\mathbb Cv\), the six coordinates are

\[
(x_1,x_2,x_3)=s(1,\sqrt2,\sqrt3),
\quad
(y_1,y_2,y_3)=t(1,\sqrt2,\sqrt3).
\]

An integral character vanishing on the line would give an integral relation among \(1,\sqrt2,\sqrt3\) for each of \(s\) and \(t\). Their rational linear independence makes the character zero. The character criterion for a dense subgroup of a real torus proves the claim.

For a translation-invariant holomorphic foliation with dense leaves, a closed semipositive form that vanishes exactly along the foliation has a unique positive-current representative in its class. Apply [Sibony–Soldatenkov–Verbitsky, Proposition 1.2](https://arxiv.org/pdf/2303.11362) to obtain

\[
\{S\ge0:S\text{ closed},\ [S]=[\omega_M]\}
=\{\omega_M\}.
\tag{10}
\]

### Transfer to the resolution

Let \(T\) be any positive closed \((1,1)\)-current representing \(\alpha\). Such a current exists because \(\alpha\) is nef. Finite pullback is defined using local plurisubharmonic potentials. The current \(b_*q^*T\) is positive and represents \([\omega_M]\); by (10), it equals \(\omega_M\).

Consequently \(q^*T=b^*\omega_M\) away from the exceptional divisors of \(b\). Their difference is a closed current of order zero supported on those divisors. The support theorem writes it as a real linear combination of their integration currents. Its cohomology class is zero, and the 27 exceptional divisor classes of a point blowup are independent. Therefore

\[
q^*T=b^*\omega_M
\tag{11}
\]

everywhere. Pullback by a finite surjective map is injective on these currents, so the representative \(T\) is unique.

The right side of (11) is smooth. Locally, a plurisubharmonic potential of \(T\) pulls back to a smooth function up to a pluriharmonic term, and is therefore locally bounded after finite pullback. Properness and surjectivity of the finite map make the original potential locally bounded as well. Hence

\[
\nu(T,x)=0\qquad\text{for every }x\in X_3.
\tag{12}
\]

The current on \(X_3\) is not asserted to be smooth: the finite map is branched, and bounded descended potentials need not be smooth.

If \(\alpha-E\) were pseudoeffective for a nonzero effective real divisor \(E\), a positive current in \(\alpha-E\), added to \([E]\), would represent \(\alpha\) and have positive generic Lelong number along a component of \(E\). This contradicts (12). Thus

\[
\alpha-E\notin\overline{\operatorname{Eff}}(X_3)
\quad\text{for every nonzero effective real divisor }E.
\tag{13}
\]

In particular, \(\alpha\) is not the class of an effective real divisor. This also shows that its ray is irrational under the accepted rational semiampleness input.

The threefold \(X_3\) itself is fibered: a coordinate projection \(A\to E\) induces a morphism \(X_3\to E/\langle\zeta\rangle\simeq\mathbb P^1\), with connected general abelian-surface fiber. It also has the classified birational contraction \(p\). Equations (10)–(13) obstruct a method for extracting divisorial mass from the particular real class, not the existence of a different rational class or a boundedness reduction for this threefold.

## Strength of square-zero selection

Even restricting the input to \(\nu=1\) retains every positive-entropy automorphism case. Indeed, let \(f\) be such an automorphism, and put

\[
a=d_1(f)>1,\qquad b=d_2(f)=d_1(f^{-1})>1.
\]

At least one of \(a^2>b\) and \(b^2>a\) holds. Replace \(f\) by \(f^{-1}\) if necessary so that the first inequality holds, and choose its nef Perron class \(\gamma\ne0\). Then

\[
f^*\gamma=a\gamma,
\qquad c_2(X)\gamma=0,
\qquad\gamma^2=0.
\]

The last equality follows because a nonzero square would give the eigenvalue \(a^2\) on \(H^{2,2}\), exceeding the spectral radius \(b\).

Thus a theorem selecting a nonzero rational point of \(F_X\) from any nonzero real square-zero point would, together with unipotent selection, answer [Oguiso's Question 0.9](https://arxiv.org/html/2407.17297v1): whether an infinite automorphism group of a simply connected strict Calabi–Yau threefold forces a nonzero rational nef Chern-zero class. This is an implication identifying the strength of the missing step, not a claim that the question has been answered. The rational class's semiampleness is already supplied by the input accepted in this research unit.

## Remaining scope

The Chern-zero face can therefore contain a real class with no divisorial mass even on a simply connected strict Calabi–Yau threefold. Contraction of null divisors does not manufacture that mass. Conversely, the additional automorphism hypotheses above provide arithmetic structure that really does select rational nef classes, with either a fibered or a birational endpoint.

The unresolved step is to obtain a rational point of \(F_X\), or a separately controlled polarization, from the available geometry of an arbitrary real non-big nef class. No argument here constructs the automorphisms required in the first three sections. The positive-Chern \(\nu=1\) branch remains covered by [the preceding rationality theorem](general-null-envelope-geometry.md); the general real \(\nu=2\) branch, including positive Chern degree, is not settled by this note.
