# A spectral gap excludes the actual mixed order-four root

Date: 2026-10-14. This excludes polarized real CY-type VHS realization of the actual mixed root \((Q,A,B,P_0)\) from [the two-transvection construction](period-root-two-transvection.md), on every marked four-punctured projective line. Its necessary middle logarithmic Higgs arrow is invertible, but the short word \(QP_0^3\) in its peripheral generators has two leading eigenvalues with equal modulus. Filip's log-Anosov estimate forbids this combination. No monodromy kernel is needed.

The same exclusion applies to every integer \(z\) in the explicit family \((Q,\tau_{a_z},\tau_{b_z},P_z)\). It does not exclude all three-conifold branch roots of the constant six-puncture side.

## Forced middle isomorphism

Suppose that the tuple under consideration admits a polarized real weight-three VHS of Hodge numbers \((1,1,1,1)\). Use the existing period-action and polarization conventions. Its two original conifold points have zero parabolic weights. At the mixed punctures \(Q\) and \(P_z\), the top Hodge weights are \(5/6\) and \(1/4\), respectively; the middle weights are zero. These signed local data and absolute irreducibility were established in [the actual root calculation](period-root-two-transvection.md#explicit-mixed-node).

Let \(L=E^{3,0}\), \(M=E^{2,1}\), and write their parabolic degrees as \(A_H,B_H\). Both independent Higgs arrows \(\alpha:L\to M K_{\log}\) and \(\beta:M\to M^{-1}K_{\log}\) are nonzero, and \(A_H>0\). On the four-punctured sphere, \(\deg K_{\log}=2\). The two conifolds give two outer zeros, and the mixed points give outer parabolic orders at least \(1/6\) and \(3/4\). Thus

\[
B_H-A_H+2\ge2+\frac16+\frac34,
\qquad
2-2B_H\ge0.
\tag{1}
\]

Furthermore \(A_H\in\mathbf Z+1/12\), while \(B_H\in\mathbf Z\). Equations (1) force

\[
A_H=\frac1{12},\qquad B_H=1.
\tag{2}
\]

All middle parabolic weights are zero, so \(M\simeq\mathcal O_{\mathbf P^1}(1)\). Therefore the nonzero middle arrow is a section of

\[
M^{-2}\otimes K_{\log}\simeq\mathcal O_{\mathbf P^1},
\]

and is an isomorphism everywhere, including each logarithmic puncture. This recovers the necessary isomorphism directly from the local data; it assumes no prescribed period map or puncture cross-ratio.

## Spectral consequence of the analytic estimate

For a real CY-type VHS whose middle logarithmic arrow is an isomorphism, [Filip, *Uniformization of some weight 3 variations of Hodge structure, Anosov representations, and Lyapunov exponents*, Theorem 2](https://arxiv.org/html/2110.07533v2#S1) gives

\[
\mu_1(\rho(\gamma))-\mu_2(\rho(\gamma))
\ge\varepsilon\,d_{\mathbb H}(x_0,\gamma x_0)-c,
\qquad\varepsilon,c>0,
\tag{3}
\]

where \(\mu_1\ge\mu_2\ge0\) are the positive logarithmic singular values. The logarithmic isomorphism is precisely his Assumption A, [Definition 2.1.9](https://arxiv.org/html/2110.07533v2#S2.SS1).

One may first remove the finite parts of the mixed punctures by a finite cover. In the fundamental-group presentation

\[
\pi_1(U)=\langle q,a,b,p\mid qabp=1\rangle,
\tag{4}
\]

the homomorphism to \(\mathbf Z/12\) defined by

\[
q\mapsto2,\qquad a\mapsto7,\qquad b\mapsto0,\qquad p\mapsto3
\tag{5}
\]

is surjective and respects the relation. The corresponding finite étale cover of \(U\) has cusp degrees six at \(q\), four at \(p\), twelve at \(a\), and one at \(b\). Its local monodromies are unipotent, and the pulled-back middle logarithmic arrow remains an isomorphism. Thus (3) applies on that cover without any finite-part qualification.

Here is a useful consequence of (3). Let \(w\) be a nonperipheral element of \(\pi_1(U)\). It acts hyperbolically on the universal cover, so

\[
d_{\mathbb H}(x_0,w^k x_0)\ge k\ell(w),\qquad\ell(w)>0.
\tag{6}
\]

If a positive power of \(w\) lies in a finite covering subgroup, the same linear lower bound holds there. On the other hand, for a diagonalizable real symplectic matrix with spectrum

\[
\{\lambda,\bar\lambda,\lambda^{-1},\bar\lambda^{-1}\},
\qquad\lambda\notin\mathbf R,\quad |\lambda|>1,
\tag{7}
\]

the gap \(\mu_1(M^k)-\mu_2(M^k)\) stays bounded as \(k\to\infty\). Indeed, a fixed real change of basis puts it into two rotation-dilation blocks, with dilation factors \(|\lambda|\) and \(|\lambda|^{-1}\). Each block has two equal singular values; the fixed change of basis changes each logarithmic singular value by a uniformly bounded amount. Equations (3) and (6) therefore forbid spectrum (7) for a nonperipheral word.

## Exact word

Use the split symplectic basis \((p,r,w,d)\), with \(J=J_2\oplus J_2\) and \(J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\). The known root matrices at \(z=0\) are

\[
Q=\begin{pmatrix}
1&0&0&0\\
-1&1&0&0\\
0&0&1&-1\\
0&0&1&0
\end{pmatrix},
\qquad
P_0=\begin{pmatrix}
7&9&-3&3\\
-4&-5&2&-2\\
2&3&-1&2\\
0&0&-1&1
\end{pmatrix}.
\tag{8}
\]

Their short word is

\[
\boxed{N=QP_0^3=
\begin{pmatrix}
7&9&0&-3\\
-11&-14&0&5\\
0&0&0&-1\\
-2&-3&1&-2
\end{pmatrix}.}
\tag{9}
\]

A direct exact multiplication gives

\[
\boxed{\chi_N(x)=x^4+9x^3+25x^2+9x+1.}
\tag{10}
\]

The reciprocal substitution \(y=x+x^{-1}\) turns (10), after division by \(x^2\), into

\[
y^2+9y+23=0,
\qquad
\Delta=81-92=-11.
\tag{11}
\]

The two values of \(y\) are nonreal. Hence no root \(x\) is real or lies on the unit circle, because either condition would make \(x+x^{-1}\) real. Reality and reciprocity of (10) put its four roots exactly in a quartet (7). They are distinct: the two nonreal \(y\)-values differ, and neither equals \(\pm2\). Thus \(N\) is diagonalizable and has two leading eigenvalues of equal modulus.

The source word \(w=qp^3\) is nonperipheral. Every peripheral monodromy is quasi-unipotent, whereas \(N\) has eigenvalues off the unit circle; a conjugate of a power of a peripheral generator could not have this spectrum. In the explicit cover (5), \(w\) maps to \(11\bmod12\), so \(w^{12}\) lies in its fundamental group. Apply (3) to \(w^{12k}\). Its right side grows linearly in \(k\), while the left side stays bounded by (7), a contradiction.

For comparison, the first word found directly in the three free generators was

\[
q a b q a b a b,
\]

with matrix

\[
\begin{pmatrix}
40&72&-3&27\\
-31&-56&2&-21\\
2&3&-1&1\\
13&24&0&8
\end{pmatrix}.
\tag{12}
\]

Using \(p=(qab)^{-1}\), this word is conjugate to \((qp^3)^{-1}\). Thus it gives exactly the same reciprocal characteristic polynomial. The short form (9) is the complete spectral witness; a search bound is not a premise of the proof.

## Parameter and marking

For the full explicit integer family, put

\[
C_z=I+\frac z3 E_{21}
\]

in the split coordinates. This real symplectic matrix commutes with \(Q\), sends \(a_0\) to \(a_z\) and \(b_0\) to \(b_z\), and hence conjugates the entire root tuple at zero to the tuple at \(z\). In particular,

\[
QP_z^3=C_z(QP_0^3)C_z^{-1}.
\tag{13}
\]

The spectral contradiction therefore holds for every \(z\), regardless of whether this conjugation preserves the displayed integral lattice. It also survives every change of marking: the existence of a nonperipheral word with spectrum (7) is invariant under precomposition by an orientation-preserving mapping class.

Consequently the actual mixed order-four candidate constructed by the 212-move braid cannot occur as an entire pure CY-type root component, even though its local monodromies have the correct polarization signs, its ordinary parabolic cohomology vanishes, and its necessary Hodge degree profile is positive. Further degeneration of this new four-puncture root, and arbitrary other roots produced by three-conifold branches, require separate analysis. No bound on the original ten-puncture parameter follows from this exclusion alone.

## Certificate

The new [exact certificate](period-root-spectral-gap.py) checks the short word, its characteristic polynomial, the negative reciprocal discriminant, the longer-word conjugacy, and the parameter conjugation. It does not rerun the earlier root-braid certificate or any finite-phase calculation.

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-root-spectral-gap.py
