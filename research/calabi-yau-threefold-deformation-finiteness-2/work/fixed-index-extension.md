# Fixed index and extension compatibility

## Status

The preceding [canonical-section reduction](section-extension.md) can be strengthened uniformly. For every ample integral \(H\) on every smooth strict projective Calabi–Yau threefold, one has

\[
H^i(X,\Omega_X^1(kH))=0\quad(i>0,\ k\ge81),
\qquad
H^i(X,\Omega_X^2(kH))=0\quad(i>0,\ k\ge121).
\tag{F1}
\]

Consequently, at the fixed index \(m=121\), a smooth \(S\in|mH|\) has exactly one first-order projective extension direction. When \(\rho(X)=1\), its entire canonical affine cone has an unobstructed deformation space, with an explicit tangent spectrum and dimension.

There is also an intrinsic finite test before a smooth extension is supplied: for any regular canonically embedded \(N_2\) surface, the negative-weight extension locus is defined by quadratic and cubic equations. No unspecified higher-order obstruction remains in that construction.

These results do not bound \(H^3\). They identify the unresolved size parameter precisely: the number of equations, syzygies, compatible cone deformations, and entries of the affine smoothness test all grow with a hypothetical unbounded primitive degree. The results have complete argument chains below and await independent review.

The two delegated explorations contributed the quadratic compatibility calculation and the cone deformation calculation. This note integrates them with the uniform vanishing and root-lifting arguments. No construction-family classification is used.

## Source

The previously recorded Gallego–Purnaprajna, Brevik–Nollet and Wahl inputs retain the exact versions and hypotheses in [section-extension.md](section-extension.md). The only numerical ampleness input needed here is that \(10H\) is very ample; multiples at least \(20H\) satisfy \(N_2\).

For cones, the primary source is Di Natale–Fatighenti–Fiorenza, [*Hodge Theory and Deformations of Affine Cones of Subcanonical Projective Varieties*, arXiv:1512.00835v4](https://arxiv.org/abs/1512.00835v4), 24 August 2017. Lemma 2.2, Theorem 2.5 with Corollary 2.6, and §2.3 equation (3) give the all-weight tangent and obstruction sequences; Theorems 1.1 and 2.8 identify distinguished Hodge pieces.

Pinkham's [*Deformations of algebraic varieties with \(G_m\) action*](https://www.numdam.org/item/AST_1974__20__1_0.pdf), Astérisque 20 (1974), §7.6(iii), supplies the standard sweeping interpretation. His Theorem 1.8 requires absence of positive-weight tangent directions, a hypothesis that the canonical surface cone here fails. The arguments below do not apply that theorem.

## Uniform vanishing

We first record an elementary projective-bundle form of Griffiths vanishing.

**Lemma.** If \(E\) is a globally generated vector bundle of rank \(r\) on a smooth projective variety \(Z\), and \(A\) is ample, then

\[
H^i(Z,K_Z\otimes E\otimes\det E\otimes A)=0
\qquad(i>0).
\tag{F2}
\]

**Proof.** Use the convention \(\pi_*\mathcal O_{\mathbf P(E)}(1)=E\). Then

\[
K_{\mathbf P(E)}
=\mathcal O_{\mathbf P(E)}(-r)\otimes
\pi^*(K_Z\otimes\det E).
\]

Global generation embeds \(\mathbf P(E)\) in \(Z\times\mathbf P^N\). Hence \(\mathcal O_{\mathbf P(E)}(r+1)\otimes\pi^*A\) is ample. Kodaira vanishing on \(\mathbf P(E)\), followed by projection and \(R^j\pi_*\mathcal O(1)=0\) for \(j>0\), proves (F2). ∎

Put \(L=10H\), which is very ample. The bundles \(\Omega_{\mathbf P^N}^1(2)\) and \(\Omega_{\mathbf P^N}^2(3)\) are globally generated; their restrictions surject onto the corresponding twisted differential bundles on \(X\). Thus

\[
E_1=\Omega_X^1(2L),\qquad E_2=\Omega_X^2(3L)
\]

are globally generated, both of rank three. Since \(K_X\simeq\mathcal O_X\),

\[
\det E_1\simeq\mathcal O_X(6L),
\qquad
\det E_2\simeq\mathcal O_X(9L).
\]

Apply (F2) first with \(A=(k-80)H\), then with \(A=(k-120)H\). This proves (F1). The constants are convenient uniform choices, not claimed optimal.

Fix \(m=121\), \(M=mH\), and a smooth \(S\in|M|\). Serre duality and \(T_X\simeq\Omega_X^2\) now imply

\[
H^i(X,T_X(kM))=0
\qquad(i=1,2;\ k\in\mathbf Z\setminus\{0\}).
\tag{F3}
\]

In particular all the large-section hypotheses previously obtained only from an \(X\)-dependent Serre threshold hold at this one fixed multiple. The normal sequences from the preceding note give

\[
H^1(S,T_S(-K_S))\simeq\mathbf C,
\qquad
\operatorname{Def}(S)\simeq\operatorname{Def}(X,S),
\qquad
h^1(T_S)=h^{2,1}(X)+p_g(S).
\tag{F4}
\]

The normal class generates the first group. Wahl's extension theorem makes \(X\) the universal projective extension of this canonical embedding. The deformation-germ assertion concerns marked local deformations and follows from the vanishing of \(H^1(T_X(-S))\) and \(H^2(T_X(-S))\).

For very general \(S\), Brevik–Nollet applied to \(10H+111H\) gives \(\operatorname{Pic}(X)\simeq\operatorname{Pic}(S)\). If \(\rho(X)=1\) and \(H\) is numerically primitive, then

\[
\rho(S)=1,\qquad
\operatorname{div}(K_S)=121,\qquad
K_S^2=121^3H^3=1771561\,\eta(X).
\tag{F5}
\]

Thus every rank-one member has a presentation at one fixed canonical divisibility with a one-dimensional extension space. This improves the earlier fixed-index reduction by supplying uniform extension rigidity.

## Finite compatibility calculation

This calculation applies to any smooth regular canonically embedded surface \(S\subset\mathbf P^{p-1}\) satisfying \(N_2\), where \(p=p_g(S)\). Write

\[
P=\mathbf C[x_1,\ldots,x_p],\qquad I_S=(f_1,\ldots,f_a),
\]

with \(f=(f_1,\ldots,f_a)\) a row basis of the quadratic generators. Let \(r\) be an \(a\times b\) matrix whose columns minimally generate the linear syzygies, so \(fr=0\). Since \(N_2\) holds, these columns generate the entire first syzygy module over \(P\).

A one-step extension, with added homogeneous coordinate \(t\), has equations

\[
F=f+t g+t^2h,
\qquad
g\in P_1^a,\quad h\in\mathbf C^a.
\tag{F6}
\]

Its lifted degree-three relations have the form \(r+tU\), with \(U\in\operatorname{Mat}_{a\times b}(\mathbf C)\). Flatness over \(\mathbf C[t]\) is equivalent to

\[
fU+gr=0,\qquad gU+hr=0,\qquad hU=0.
\tag{F7}
\]

**Necessity.** If \(t\) is regular modulo \(J=(F)\), then for each column \(r_j\), write \(Fr_j=tQ_j\). Since \(Q_j\) is homogeneous quadratic and belongs to \(J\), it is a constant linear combination of the independent quadrics \(F_i\). This supplies a lifted relation \(r_j+tU_j\). Expanding its product with \(F\) gives (F7).

**Sufficiency.** Suppose \(F(r+tU)=0\), and \(ta=Fb\) in \(P[t]\). Reducing modulo \(t\) gives \(fb_0=0\), so \(b_0=rc_0\). Subtracting \((r+tU)c_0\) from \(b\) makes it divisible by \(t\). Cancelling \(t\) in the polynomial ring then proves \(a\in J\). Thus \((J:t)=J\). Positive grading shows that a polynomial in \(t\) with nonzero constant term is also regular: a nonzero element's lowest homogeneous term survives multiplication. Hence the quotient is torsion-free, and therefore flat, over \(\mathbf C[t]\). There is no later syzygy condition.

Elimination is also finite and scheme-theoretic. Define the linear space \(G\subset P_1^a\) by \(gr\in(I_2)^b\). Because \(f\) is a basis of \(I_2\), the first equation uniquely determines \(U=U(g)\), linearly. The linear map

\[
\rho:\mathbf C^a\longrightarrow P_1^b,\qquad h\longmapsto hr
\]

is injective. Indeed, a vector in its kernel would give a degree \(-2\) normal homomorphism, which vanishes by the elementary \(N_2\) argument in the preceding note. Choose a constant linear left inverse on \(\operatorname{im}\rho\), extended to the target. The second equation determines \(h\) quadratically in \(g\), with quadratic equations expressing membership in \(\operatorname{im}\rho\). The final equation is cubic in \(g\).

Translations \(x\mapsto x+tv\) remove the linear subspace \(D=\{df(v):v\in\mathbf C^p\}\). Choose a fixed linear complement \(V\) of \(D\) in \(G\). The normal and Euler sequences identify

\[
V\simeq H^1(S,T_S(-K_S)).
\]

Every translation orbit meets this slice once; restriction preserves the degrees of the equations. Therefore the extension scheme \(E\subset V\) is cut out by homogeneous quadrics and cubics.

In particular, if \(\beta=\dim V=1\), then

\[
E\simeq\mathbf A^1,\quad
\operatorname{Spec}\mathbf C[a]/(a^2),\quad\text{or}\quad
\operatorname{Spec}\mathbf C[a]/(a^3).
\tag{F8}
\]

A nonzero projective extension exists exactly when both finite obstructions vanish. In that case all nonzero parameters give the same extension up to rescaling \(t\). This is integrability; that extension can still be singular.

## Smoothness and size

Every flat extension of a smooth surface is smooth along its hyperplane section. Locally, regularity of the quotient by the regular hyperplane equation forces regularity of the ambient local ring. Therefore all remaining singular points lie in the chart \(t=1\), where the extension is

\[
f(x)+g(x)+h=0\subset\mathbf A^p.
\tag{F9}
\]

It is smooth precisely when the Jacobian has rank \(p-3\) everywhere on this affine threefold. Any singular locus is finite: it is projectively closed and disjoint from an ample hyperplane, so it cannot contain a positive-dimensional complete subvariety.

The extension ring is Cohen–Macaulay and Gorenstein: the canonical surface ring has these properties, and the regular element \(t\) lifts them. Its \(a\)-invariant is zero, so the projective threefold has trivial dualizing sheaf. Regularity away from finitely many points and Cohen–Macaulayness imply normality. None of these facts makes its isolated singularities canonical or smooth.

The sizes in (F7) are determined explicitly by \(p\) and \(v=K_S^2\). Kodaira vanishing on \(S\) gives

\[
h^0(2K_S)=v+p+1,\qquad h^0(3K_S)=3v+p+1.
\]

Hence

\[
a=\binom{p+1}{2}-(v+p+1),
\qquad
b=(p-3)\left(\frac{p^2-1}{3}-v\right).
\tag{F10}
\]

For an actual Calabi–Yau extension, put \(c_M=c_2(X)\cdot M\). Then

\[
p+1=\frac v6+\frac{c_M}{12},\qquad c_M\ge0,
\]

and therefore

\[
a\ge\frac{(p+1)(p-14)}2,\qquad
b\ge\frac{(p-3)(p+1)(p-19)}3.
\tag{F11}
\]

Hypothetical unbounded primitive degree at the fixed index forces unbounded matrix sizes. The Jacobian minors in (F9) have size \(p-3\). Bounded obstruction order consequently does not supply a bounded presentation or a uniform smoothness exclusion.

## Full cone deformation

There is a stronger statement for the uniformly chosen actual presentation with \(\rho(X)=1\). Let

\[
R=R(X,M),\qquad B=R/(s)=R(S,K_S),
\qquad M=121H.
\]

The rings are standard graded and Cohen–Macaulay; their affine cones have isolated singularities. Write \(T^i_R\) for cotangent cohomology.

The all-weight cone sequences cited above, together with the vanishing of \(H^1(X,kM)\) and \(H^2(X,kM)\), give

\[
(T^1_R)_k\simeq H^1(X,T_X(kM)),
\qquad
(T^2_R)_k\simeq
\ker\!\left[H^2(T_X(kM))\longrightarrow H^3(\mathcal O_X(kM))\right].
\tag{F12}
\]

For \(k\ne0\), (F3) kills both groups. At \(k=0\), the tangent space is \(H^{2,1}(X)\), while the obstruction kernel is primitive \(H^{1,1}(X)\), which is zero because \(\rho(X)=h^{1,1}(X)=1\). Thus

\[
T^1_R=H^{2,1}(X)\text{ in weight }0,
\qquad T^2_R=0.
\tag{F13}
\]

Here the computed \(T^2\) is a complete cotangent obstruction space. On the four-dimensional Cohen–Macaulay cone, the negative homology of the cotangent complex is supported at the vertex; depth four makes its Ext contributions vanish in the degrees under consideration. Thus the differential-module computation agrees with low cotangent cohomology.

**Lemma.** If \(R\) is an isolated singularity with \(T^2(R,R)=0\), and \(B=R/(s)\) is an isolated hypersurface section by a nonzerodivisor, then \(B\) is unobstructed.

**Proof.** Cotangent transitivity gives

\[
B\longrightarrow T^1_B\longrightarrow T^1(R,B)\longrightarrow0,
\]

with the grading shift \(B(1)\) in the present situation. The coefficient sequence \(0\to R\xrightarrow{s}R\to B\to0\) makes \(T^1(R,R)\to T^1(R,B)\) surjective because \(T^2(R,R)=0\). Thus ambient deformations and perturbations of the equation span \(T^1_B\).

Take a smooth miniversal base for \(R\), lift \(s\), and add finitely many equation perturbations representing the remaining tangent directions. Quotient the flat ambient family by this lifted regular equation. The result is flat over its smooth parameter base and is tangent-surjective for deformations of \(B\). A tangent-surjective map from a smooth formal base to a miniversal hull forces the hull to be smooth: restrict to a tangent-isomorphic formal slice and apply the formal inverse function theorem to its presentation \(\mathbf C[[z_1,\ldots,z_n]]/I\). The resulting invertible formal substitution forces \(I=0\). ∎

Applying the lemma to (F13) proves that the full canonical cone of \(S\) is unobstructed. This does not assert \(T^2_B=0\); it asserts that the actual obstruction maps vanish.

The entire tangent spectrum can be computed. For a regular canonically embedded \(N_2\) surface, the cone sequence gives \((T^1_B)_k=H^1(T_S(kK_S))\) except at \(k=1\), where the primitive kernel is taken. Canonical projective normality supplies the needed Euler multiplication surjections. Serre duality pairs \(k\) with \(2-k\), and the \(N_2\) normal vanishing kills \(k\le-2\), hence also \(k\ge4\). In our uniform presentation,

\[
\dim(T^1_B)_k=
\begin{cases}
1,&k=-1,3,\\
h^{2,1}(X)+p_g(S),&k=0,2,\\
h^{1,1}(S)-1,&k=1,\\
0,&\text{otherwise}.
\end{cases}
\tag{F14}
\]

In particular,

\[
\dim T^1_B=v+c_M+2h^{2,1}(X)-1.
\tag{F15}
\]

The positive-weight piece is large:

\[
\dim(T^1_B)_1=\frac23v+\frac56c_M-1.
\tag{F16}
\]

It does not create a missing mixed obstruction with the negative smoothing line. The proof of the lemma realizes those directions simultaneously by varying the ambient cone and its regular equation. The miniversal base is smooth despite its degree-growing dimension.

## Root and affine cover

Fixed divisibility adds no finite-order obstruction near the canonical section. Suppose an actual line bundle \(A\) on \(S\) comes with \(A^{\otimes m}\simeq K_S\), and a nilpotent thickening carries an extension of \(\mathcal O_S(1)=K_S\). Then the chosen root lifts through every order. For a square-zero step with ideal \(J\), the obstruction and ambiguity groups lie in \(H^2(J)\) and \(H^1(J)\); multiplication by \(m\) is invertible over \(\mathbf C\). The existence of the lifted \(m\)-th power kills the root obstruction and determines the compatible root uniquely up to the corresponding isomorphism. Induction gives the formal claim.

For a singular projective extension, a root can still fail to extend globally at a singular point away from \(S\). The cone itself illustrates this distinction. No global root is inferred from numerical divisibility alone.

In the forward construction \(S\in|mH|\), an actual root is available. Form the smooth cyclic cover \(\pi:Y\to X\) of degree \(m\), branched along \(S\), with ramification divisor \(D\simeq S\). Let

\[
U=X\setminus S,\qquad F=Y\setminus D.
\]

Then \(F\to U\) is a free \(\mu_m\)-cover. Since

\[
\pi_*\mathcal O_Y=\bigoplus_{j=0}^{m-1}\mathcal O_X(-jH),
\]

one has \(H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0\). The divisor \(D\) is ample. When \(S\) has Picard number one, Lefschetz gives \(b_2(Y)=\rho(Y)=1\). Gysin and affine Lefschetz then give rational cohomology of \(F\) and \(U\) only in degrees \(0\) and \(3\).

Writing \(d=H^3\), \(c=c_2(X)H\), and \(h=h^{2,1}(X)\), Euler characteristics yield

\[
b_3(U)=m^3d+mc+2h-1,
\qquad
b_3(F)=m\,b_3(U)-m+1.
\tag{F17}
\]

The equivariant Euler characteristic of the finite free cover gives

\[
H^3(F,\mathbf C)\simeq
\mathbf C\oplus
\bigl(m^3d+mc+2h-2\bigr)\mathbf C[\mu_m].
\tag{F18}
\]

This is a statement about rational cohomology and an actual linear root; numerical divisibility alone does not construct this cover. At fixed \(m\), all nontrivial character multiplicities can grow together with the hypothetical primitive degree. Fixed monodromy order supplies no rank bound. In the sweeping interpretation, (F15) equals \(b_3(U)\).

Finally, the canonical surface cone is outside klt or canonical singularity boundedness: the zero-section resolution \(\operatorname{Tot}(K_S^{-1})\) has discrepancy \(-2\). Its positive-weight tangent piece (F16) also prevents using Pinkham's negative-grading hypothesis to identify all smoothings with projective extensions.

## Residual target

The task is now sharper at a fixed index. Every rank-one strict Calabi–Yau has a canonical surface presentation at index \(121\) with one projective extension direction, a unique smooth projective extension, and an unobstructed full cone deformation space. The negative-weight extension equations have only quadratic and cubic compatibility conditions.

A degree bound therefore cannot come from a presumed unbounded obstruction order, a generic absence of cone smoothings, formal lifting of the canonical root, or fixed cyclic monodromy. For an intrinsic candidate surface, the available finite test consists of the quadratic/cubic extension conditions followed by the affine Jacobian test (F9). What remains unproved is a uniform geometric reason that the smooth extension locus is empty when the primitive degree exceeds a constant. The calculations identify its growing matrix and deformation dimensions but do not bound them.
