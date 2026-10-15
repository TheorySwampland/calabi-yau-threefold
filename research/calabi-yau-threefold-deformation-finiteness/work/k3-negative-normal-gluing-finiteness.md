# Negative-normal gluing finiteness

Date: 2026-10-16. Status: a complete closure of the remaining negative-normal gluing branch in the smooth sequential two-plus-one format with local restriction ranks \((3,2)\). Together with the preceding local bounds and coefficient chambers, this gives finitely many smoothing deformation classes in that format. This is a subclass result for the original Calabi–Yau finiteness problem; the argument has not undergone an independent review.

## Statement

Use the smooth-initial-K3, smooth sequential-center, projective semistable gluing format with smooth total space and a strict Picard-one Calabi–Yau smoothing. The first Picard-rank-one Fano block is blown up along two smooth connected curves \(C_1,C_2\), in that order; the opposite block is blown up along one smooth connected curve \(C_3\). Assume the local restriction ranks are \((3,2)\). Write the anticanonical polarizations on the common K3 surface as \(J,H\), so that

\[
J+H=C_1+C_2+C_3,\qquad
n=J-C_1-C_2=C_3-H.
\tag{1}
\]

**Theorem.** The mixed degree \(JH\) is bounded. Consequently this two-plus-one format gives only finitely many smooth projective smoothing deformation classes.

The [opposite-degree bound](k3-fixed-first-opposite-degree.md) has already bounded both local Gram matrices. The [negative-normal reduction](k3-negative-normal-gluing-reduction.md) handles the rational perpendicular-ray case and the nonnegative opposite pairing. The new argument rules out its last irrational negative-pairing escape. It uses one common geometric fiber, section counts on its anticanonical divisor, and a Mori contraction.

## The hypothetical escape

After passing to a subsequence, fix the nondegenerate Gram matrix of \(J,C_1,C_2\), its determinant \(\Delta\ne0\), and the integers

\[
H^2=g>0,\qquad Hn=B<0,\qquad n^2=k<0.
\tag{2}
\]

Suppose that \(t_i=JH_i\to\infty\). The preceding reduction gives a nonzero future isotropic limit

\[
f=J-pC_1-qC_2,\qquad
p>1>q>0,\qquad f^2=nf=0,
\tag{3}
\]

whose ray is irrational. On the marked first-block divisor space, let \(S\) lift \(n\), and let \(D_0\) lift \(f\). The fixed cubic tensor has the decomposition

\[
\mathcal T(zS+w)
=kz^3+Q(w)\bigl(3z+L(w)\bigr),
\qquad w\in n^\perp,\qquad Q(w)=w^2,
\tag{4}
\]

with a rational linear form \(L\) satisfying \(L(f)>0\). In particular,

\[
D_0^3=D_0^2S=D_0S^2=0,
\qquad D_0^2=\lambda D_0S,
\qquad \lambda=\frac23L(f)>0.
\tag{5}
\]

These are identities of the marked intersection tensor. Their derivation does not assume a common geometric fiber or semiampleness.

## Ample lifts with divergent volume

Let \(T_i\) be the rational first-block lift of \(H_i\). Its coefficients have common denominator \(N=|\Delta|\). The actual common ample class, after rescaling, has the form

\[
A_i=T_i-r_iS,\qquad r_i>0.
\tag{6}
\]

The lift \(T_i\) is itself ample. This is the effective-boundary argument used in the zero-pairing part of the negative-normal reduction, and it is valid for every \(B\): \(T_i=A_i+r_iS\) and \(T_i|_S=H_i\) is ample. Choose a small \(\varepsilon>0\) so that \(H_i-\varepsilon A_i|_S\) is ample. On curves in \(S\), the class \(T_i-\varepsilon A_i\) is positive by restriction; on curves outside \(S\), it is nonnegative because \(S\) is effective. Hence this class is nef, and \(T_i\) is its sum with the ample class \(\varepsilon A_i\).

Set

\[
w_i=H_i-\frac Bk n,\qquad
Q(w_i)=g-\frac{B^2}{k}>0.
\tag{7}
\]

The escaping direction satisfies \(w_i/t_i\to f/(Jf)\). Evaluating (4) on \(T_i\) gives

\[
T_i^3
=k\left(\frac Bk\right)^3
+\left(g-\frac{B^2}{k}\right)
\left(\frac{3B}{k}+L(w_i)\right)
\longrightarrow+\infty,
\tag{8}
\]

because \(L(f)>0\).

## One fixed threefold

The fixed local data put the marked first blocks in finitely many finite-type families. Pass to an irreducible stratum containing an infinite subsequence. The [fixed-fiber transfer lemma](k3-fixed-fiber-nef-limit.md) selects one smooth projective threefold \(X\) and its smooth anticanonical K3 surface \(S\) on which both of the following hold:

*    Every marked rational class \(T_i\) is ample, and \(NT_i\) is Cartier for the same \(N\).
*    The limiting class \(D_0\) is nef.

The first assertion follows by intersecting the countably many nonempty ample loci of the marked \(NT_i\). The second follows by adding rational ample approximations to the normalized original sequence to the same countable intersection. No constancy of the full K3 Picard group is required.

The intersection identities (2)–(8) survive unchanged. In particular, \(D_0\) has numerical dimension two, and \(f=D_0|_S\) is an irrational nef isotropic class. The three-dimensional marked restriction space is the full image of \(N^1(X)_{\mathbb Q}\), because two curve blowups of a Picard-rank-one threefold have Picard rank three.

## The two incompatible normal conditions

The [anticanonical section-volume theorem](k3-anticanonical-section-volume.md) now forces

\[
-n\in\overline{\operatorname{Eff}}(S).
\tag{9}
\]

Here is the mechanism. If \(-n\) were not pseudoeffective, finiteness of fixed-degree K3 polarizations up to automorphism, together with the fixed pairing with \(n\), would give finitely many orbits under the subgroup fixing \(n\). The section filtration along \(S\) would then bound \(h^0(X,NT_i)\) and \(h^0(X,2NT_i)\) uniformly. Kodaira vanishing and Riemann–Roch give the exact cancellation

\[
(NT_i)^3
=h^0(X,2NT_i)-2h^0(X,NT_i)
-\frac{N^2g}{2}+1,
\tag{10}
\]

contradicting (8). No sign assumption on \(c_2(X)\) is needed.

On the other hand, the [irrational-boundary Mori obstruction](k3-irrational-boundary-mori-obstruction.md), applied to (3) and (5), proves that \(-n\) is not pseudoeffective. Its steps are as follows.

*    A rational Zariski decomposition of \(-n\) has zero nef part: that part would be a rational nef class orthogonal to \(f\), hence proportional to the irrational ray of \(f\). Thus \(-n\) is represented by an effective rational negative divisor on the K3 surface.
*    One component \(\Gamma\) satisfies \((-n)\Gamma<0\). It has \(D_0\Gamma=0\) and \(K_X\Gamma<0\), so the cone theorem supplies a \(D_0\)-trivial, \(K_X\)-negative extremal ray.
*    A smooth threefold has no small \(K_X\)-negative extremal contraction. For a divisorial contraction with exceptional divisor \(E\), descent of \(D_0\) gives \(D_0^2E=0\). Irrationality in the rank-three restriction space then forces \(E=cS\). Effectivity gives \(c>0\), contradicting \(E\Gamma<0<S\Gamma\) on its extremal ray.
*    For a contraction of fiber type, numerical dimension two forces a surface base and a nef descended class of positive square. The anticanonical divisor has positive degree on a general fiber, so the projection formula gives \(D_0^2S>0\), contrary to (5).

This contradicts (9). The hypothetical sequence \(JH_i\to\infty\) therefore does not exist.

## Finiteness consequence

For a negative-square normal, the preceding reduction covered the rational perpendicular plane and \(B\ge0\); this note covers the remaining \(B<0\) irrational case. A nonzero positive-square normal has bounded mixed degree after fixing the local data, and the [isotropic-normal argument](k3-isotropic-sequential-gluing.md) handles square zero. The normal cannot vanish in the independent first restriction space. Together with the [opposite-Fano chamber](k3-residual-opposite-fano.md) and the [convex coefficient chamber](k3-convex-center-gluing.md), the mixed degree is therefore bounded throughout the stated rank-\((3,2)\) two-plus-one format.

Both local Gram matrices and the mixed degree now range over finite sets. The established bounded Hilbert-family construction for ordered blowups, followed by the [gluing-graph and finite polarization-selection argument](k3-fano-gluing.md#bound-on-the-gluing-graph), gives finitely many smooth projective smoothing deformation classes.

The proof concerns smooth initial anticanonical K3 surfaces and the stated sequential-center gluing model. It does not replace those assumptions by the broader assertion that only the final double surface is a smooth K3, and it does not settle finiteness for arbitrary projective Calabi–Yau threefolds.
