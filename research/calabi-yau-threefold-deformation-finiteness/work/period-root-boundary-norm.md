# A boundary-curve bound on every positive root conifold

Date: 2026-10-14. Status: a necessary inequality for every actual positive-outer-energy root \((Q,\tau_a,\tau_b,P)\) in the [remaining-root reduction](period-constant-root-pair.md#remaining-root). It applies to both retained conifolds, and to every conjugate of either one inside the root group. It uses the full symplectic boundary curve supplied by Filip's theorem; no projected Fuchsian representation is assumed. The inequality bounds the finite-plane coordinates in terms of the unipotent-plane coordinate, but does not bound that latter coordinate or enumerate the possible roots.

## Statement

Use the split integral symplectic coordinates \((p,r,w,d)\) from [the root calculation](period-root-two-transvection.md#split-coordinate), with

\[
J=J_2\oplus J_2,\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
\omega(v,v')=v^tJv',\qquad
\tau_v=I+vv^tJ.
\]

Then

\[
Q=\begin{pmatrix}1&0\\-1&1\end{pmatrix}
\oplus\begin{pmatrix}1&-1\\1&0\end{pmatrix},
\qquad r=(0,1,0,0)^t,
\qquad Q^6=I+6rr^tJ.
\tag{1}
\]

Suppose this actual root representation underlies a polarized real weight-three VHS with Hodge numbers \((1,1,1,1)\) and positive outer Higgs energy. For either retained vanishing vector

\[
a=(x,z,y,h)^t\in\mathbf Z^4,
\qquad E=E(y,h)=y^2-yh+h^2,
\]

one necessarily has

\[
\boxed{x\ne0,\qquad
E<(|x|-1)^2,\qquad
E\le x^2-2|x|.}
\tag{2}
\]

The known congruence \(3\mid x\) therefore implies \(|x|\ge3\). The same statement holds for every root-group conjugate of either retained transvection, expressed in the fixed coordinates (1).

## Boundary curve at a cusp

The [root reduction](period-constant-root-pair.md#remaining-root) establishes that the middle logarithmic Higgs arrow is an isomorphism. This is [Filip's Assumption A, Definition 2.1.9](https://arxiv.org/html/2110.07533v2#S2.SS1.Thmtheorem9). His [Theorem 2](https://arxiv.org/html/2110.07533v2#Thmtheoremintro2) gives a continuous equivariant map

\[
\xi:S^1=\partial\widetilde U\longrightarrow\mathbf P(V_{\mathbf R}),
\qquad
s\ne t\Longrightarrow\omega(\xi(s),\xi(t))\ne0.
\tag{3}
\]

Here the last expression means nonzero pairing of any nonzero representatives. The domain is the entire boundary circle, including the fixed points of peripheral parabolics; [§4.3.5](https://arxiv.org/html/2110.07533v2#S4.SS3.SSS5) explicitly describes their monodromy-weight flags. Finite covers and elliptic monodromy parts are allowed in [§2.1.16](https://arxiv.org/html/2110.07533v2#S2.SS1.SSS16).

For completeness, one can first remove all finite local parts by a finite cover. Passing to its normal core gives a normal finite-index subgroup \(H\) of the original surface group \(\Gamma\). For \(g\in\Gamma\), the map

\[
s\longmapsto\rho(g)\xi(g^{-1}s)
\]

is another continuous dynamics-preserving \(H\)-boundary map. It agrees with \(\xi\) at the attracting fixed point of every hyperbolic element of \(H\), since that element has a unique attracting projective eigenline. Those fixed points are dense in \(S^1\). Continuity proves agreement everywhere, so the map is equivariant for all of \(\Gamma\).

Write the geometric peripheral presentation as

\[
\Gamma=\langle q,\gamma_a,\gamma_b,p\mid q\gamma_a\gamma_b p=1\rangle,
\qquad
\rho(q)=Q,\quad\rho(\gamma_a)=\tau_a.
\tag{4}
\]

Let \(s_q,s_a\in S^1\) be the distinct cusp fixed points of \(q,\gamma_a\). Then

\[
\xi(s_q)=[r],\qquad \xi(s_a)=[a].
\tag{5}
\]

Here is a direct argument for the cusp identification that does not rely on interpreting the weight flag. Pairwise transversality makes \(\xi\) injective. If a source parabolic \(c\) has monodromy \(T=I+\lambda vv^tJ\), with \(\lambda\ne0\), choose \(s\) different from its cusp. Injectivity and equivariance give \(T\xi(s)\ne\xi(s)\); hence a representative \(u\) has \(\omega(v,u)\ne0\). Consequently

\[
[T^n u]=[u+n\lambda\omega(v,u)v]\longrightarrow[v],
\]

while \(c^n s\) tends to the cusp. Continuity identifies its boundary line with \([v]\). Apply this first to \(q^6\), then to \(\gamma_a\). Since the two cusp points differ, (3) and (5) give

\[
0\ne\omega(r,a)=-x.
\tag{6}
\]

## Cyclic sign

For three pairwise symplectically transverse real lines define

\[
\Theta(\ell_1,\ell_2,\ell_3)
=\operatorname{sign}\bigl(
\omega(v_1,v_2)\omega(v_2,v_3)\omega(v_3,v_1)
\bigr),\qquad 0\ne v_i\in\ell_i.
\tag{7}
\]

This is independent of the representatives: replacing \(v_i\) by \(c_iv_i\) multiplies the product by \((c_1c_2c_3)^2>0\). By continuity and (3), the value of \(\Theta\) on \(\xi\)-images is constant on each of the two connected components of the space of ordered distinct triples in \(S^1\). Thus triples with the same cyclic order have the same sign.

The source triples

\[
(s_q,s_a,q s_a),\qquad (s_q,s_a,q^6s_a)
\tag{8}
\]

have the same cyclic order. Indeed, conjugate the source parabolic to \(t\mapsto t+c\) on \(\mathbf R\cup\{\infty\}\), with \(s_q=\infty\) and \(c\ne0\). The triples become \((\infty,t,t+c)\) and \((\infty,t,t+6c)\), which lie in the same cyclic-order component regardless of the sign of \(c\).

By (5) and equivariance, their image lines are represented by \((r,a,Qa)\) and \((r,a,Q^6a)\). Directly from (1),

\[
\omega(a,Qa)=-x^2+E,\qquad
\omega(a,Q^6a)=-6x^2,
\]

so their pairing products are

\[
\begin{aligned}
\omega(r,a)\omega(a,Qa)\omega(Qa,r)&=x^2(x^2-E),\\
\omega(r,a)\omega(a,Q^6a)\omega(Q^6a,r)&=6x^4>0.
\end{aligned}
\tag{9}
\]

The cyclic-sign equality therefore gives the first strict norm bound

\[
\boxed{E<x^2.}
\tag{10}
\]

## Spectral sharpening

Filip's same theorem supplies constants \(\varepsilon,C>0\) such that the logarithmic singular values satisfy

\[
\mu_1(\rho(\gamma))-\mu_2(\rho(\gamma))
\ge\varepsilon\,d_{\mathbf H}(o,\gamma o)-C.
\tag{11}
\]

For any nonperipheral \(\gamma\), its source translation length \(\ell(\gamma)\) is positive. Apply (11) to powers in the covering subgroup, if a cover was used, and divide by the exponent. If \(|\lambda_1|\ge|\lambda_2|\ge\cdots\) are the eigenvalue moduli of \(M=\rho(\gamma)\), counted with algebraic multiplicity, then

\[
\lim_{n\to\infty}\frac{\mu_1(M^n)-\mu_2(M^n)}n
=\log\frac{|\lambda_1|}{|\lambda_2|}
\ge\varepsilon\ell(\gamma)>0.
\tag{12}
\]

This holds without diagonalizability. Indeed, the exponential growth rates of \(\|M^n\|\) and \(\|\bigwedge^2M^n\|\) are respectively \(|\lambda_1|\) and \(|\lambda_1\lambda_2|\); Jordan blocks contribute only polynomial factors. Thus every nonperipheral word has a unique eigenvalue of largest modulus, counted with multiplicity.

The word \(q\gamma_a\) is nonperipheral. Its homology class in the basis \(([q],[\gamma_a],[\gamma_b])\) is \((1,1,0)\), which is neither zero nor a multiple of any of the four peripheral classes

\[
(1,0,0),\quad(0,1,0),\quad(0,0,1),\quad(-1,-1,-1).
\]

Its monodromy is \(Q\tau_a\), with characteristic polynomial

\[
\chi_{Q\tau_a}(X)
=X^4-(3-x^2+E)X^3+(4-x^2+2E)X^2
-(3-x^2+E)X+1.
\tag{13}
\]

The reciprocal substitution \(Y=X+X^{-1}\) gives

\[
Y^2-(3-x^2+E)Y+(2-x^2+2E)=0,
\]

whose discriminant factors as

\[
\begin{aligned}
\Delta
&=(3-x^2+E)^2-4(2-x^2+2E)\\
&=\bigl(E-(|x|-1)^2\bigr)
\bigl(E-(|x|+1)^2\bigr).
\end{aligned}
\tag{14}
\]

If \(\Delta<0\), the two reciprocal parameters are nonreal conjugates. The four eigenvalues form a nonreal reciprocal-conjugate quartet, with two eigenvalues sharing the largest modulus. If \(\Delta=0\), the characteristic polynomial is the square of a real reciprocal quadratic, so again the largest eigenvalue modulus occurs at least twice, counted with multiplicity. Both cases contradict (12). Therefore \(\Delta>0\).

Since \(x\ne0\), (10) gives \(E<x^2<(|x|+1)^2\). The second factor in (14) is negative, so positivity of \(\Delta\) forces

\[
E<(|x|-1)^2.
\]

Finally, \(E\) and \(|x|\) are integers, and hence

\[
E\le(|x|-1)^2-1=x^2-2|x|,
\]

proving (2).

## Scope

The same argument applies to \(\gamma_b\). It also applies after replacing either peripheral element by an arbitrary conjugate inside \(\Gamma\): its cusp differs from \(s_q\), its monodromy is the transvection in the transported vector, and its homology class is unchanged. Therefore its product with \(q\) remains nonperipheral and the entire proof applies.

For example, \(|x|=3\) permits only Eisenstein norm \(E\in\{0,1,3\}\). The previously constructed mixed order-four root has \(x=3,E=1\), so this necessary condition does not exclude it; its separate [short spectral witness](period-root-spectral-gap.md) remains needed. No estimate here controls the coordinate \(z\), the magnitude of \(x\), or a global monodromy height.

The characteristic polynomial, its factored discriminant, and both products in (9) were checked once by a new symbolic calculation in the four independent variables \(x,z,y,h\). No prior certificate was rerun; the displayed formulas and arguments are the proof.
