# Boundary semistability and primitive-ray normalization

Research date: 2026-10-16. Status: complete deductions under the stated assumptions, pending independent review. This note treats semistability of the foliation tangent sheaf itself. It does not infer tangent semistability from semistability of a Serre target.

## Result

Let \(X\) be a smooth projective threefold with \(K_X\simeq\mathcal O_X\), let \(H\) be an integral very ample divisor, and let \(M\) be a nonzero nef line bundle with \(m=c_1(M)\) and \(m^2\equiv0\). Let \(E\) be a rank-two reflexive sheaf with

\[
\det E\simeq M^{-r},\qquad r>0,
\qquad m\,c_2(E)=m\,c_2(X)=0.
\tag{1}
\]

Put

\[
b=mH^2>0,\qquad h=H^3>0,
\qquad k=c_2(E)H\ge0,
\qquad c=c_2(X)H.
\tag{2}
\]

In the foliation application, all these hypotheses hold in the full nef, numerical-dimension-one, Chern-null residual, and \(\lambda=c_3(E)\) is the nonfree defect. The exponent \(r\) need not be bounded.

Consider slope semistability for the curve classes

\[
\alpha_t=mH+tH^2,\qquad t>0.
\]

There is a uniform interval, independent of \(r\), on which the semistability status of \(E\) is constant:

\[
\boxed{
0<t<T,\qquad
T=\begin{cases}
\displaystyle\frac{2b}{4kb^2-h},&4kb^2>h,\\[6pt]
+\infty,&4kb^2\le h.
\end{cases}
}
\tag{3}
\]

Thus semistability at one point of this interval is equivalent to semistability throughout it, and to semistability for a sequence \(t_j\downarrow0\). If this branch occurs, define

\[
s=4kb^2+h,\qquad
A=sM+2bH,\qquad L=3A.
\tag{4}
\]

The divisor \(L\) is very ample, \(E\) is \(L\)-slope-semistable, and

\[
G=E\otimes M^{\lfloor r/2\rfloor}
\]

is \(L\)-slope-semistable with

\[
\boxed{
c_1(G)=-\delta m,\qquad
c_2(G)\equiv c_2(E),\qquad
c_3(G)=c_3(E),\qquad
\delta=r\bmod2\in\{0,1\}.
}
\tag{5}
\]

The numerical parameters for a rank-two semistable third-Chern bound are therefore

\[
\boxed{
\begin{aligned}
L^3&=108b^3(12kb^2+5h),\\
-c_1(G)L^2&=36\delta b^3,\\
c_2(G)L&=6bk,\\
c_2(X)L&=6bc.
\end{aligned}
}
\tag{6}
\]

Every quantity in (6) is independent of the exponent \(r\), apart from its parity. Applying [the explicit semistable third-Chern budget](semistable-reflexive-c3-budget.md) therefore bounds \(\lambda\) by a function of \(b,h,k,c\), uniformly in \(r\). This is a fixed-polarized-numerical bound for the semistable branch, not a universal Hodge bound: the primitive ray degree \(b\), the polarization degree \(h\), and the Chern pairings are not bounded here.

For an actual foliation in the residual, \(k\le c\). The explicit specialization below therefore bounds both nonfree corrections using only \(b,h,c\), with no dependence on \(r\) or the exact tangent second-Chern pairing.

The numerical scope must be distinguished from the proof mechanism: [Serre target budget](serre-target-budget.md) already gives \(\lambda\le c^2+c+2\) in the full residual without semistability, using the global Euler inequality \(e(X)>-6c\). Combined with [the new determinant–Ext estimate](determinant-defect-ext-length.md), it gives \(\lambda+\sum_B\mu_B\deg\Delta_B\le c(c^2+c+2)\). The semistable bound below is independent of that Euler theorem; it is not a stronger fixed-Chern estimate.

## A saturated line and its discriminant

Any rank-one subsheaf relevant to slope semistability may be saturated in \(E\). Such a saturated subsheaf is reflexive and hence a line bundle on the smooth threefold. Write it as \(P\), put \(\ell=c_1(P)\), and write the torsion-free rank-one quotient as

\[
0\longrightarrow P\longrightarrow E
\longrightarrow I_\Gamma\otimes M^{-r}\otimes P^{-1}
\longrightarrow0.
\tag{7}
\]

The depth lemma shows that \(\Gamma\) is empty or a pure Cohen–Macaulay curve, as in [Foliation destabilizer and a curve budget](foliation-boundary-hn-budget.md). In particular, \(H[\Gamma]\ge0\).

Set

\[
D=2\ell-c_1(E)=2\ell+rm.
\]

The second-Chern identity of (7) is equivalently

\[
4c_2(E)-c_1(E)^2=4[\Gamma]-D^2.
\]

Since \(c_1(E)^2\equiv0\), it gives

\[
\boxed{D^2H=4H[\Gamma]-4k\ge-4k.}
\tag{8}
\]

This inequality applies to every saturated line, not only one that is destabilizing for a previously chosen polarization.

## Hodge index separates the slope wall from the boundary

For the ample intersection form \(q_H(U,V)=UVH\), the classes \(m,H\) span a plane with Gram matrix

\[
\begin{pmatrix}0&b\\b&h\end{pmatrix}.
\]

Its determinant is negative. The orthogonal complement of this plane is negative definite by the Hodge index theorem. Put

\[
u=DmH\in\mathbf Z,\qquad v=DH^2.
\]

The decomposition

\[
D=\left(\frac vb-\frac{uh}{b^2}\right)m+\frac ubH+W,
\qquad WmH=WH^2=0,
\]

therefore gives

\[
\boxed{D^2H\le\frac{2uv}{b}-\frac{u^2h}{b^2}.}
\tag{9}
\]

The slope difference between \(P\) and \(E\), up to the fixed positive factor two, is

\[
D\alpha_t=u+tv.
\]

Suppose this expression vanishes at a positive parameter \(t\) and is not identically zero. Then \(u\ne0\) and \(v=-u/t\). Combining (8) and (9) yields

\[
4k\ge u^2\left(\frac{2}{bt}+\frac h{b^2}\right)
\ge\frac{2}{bt}+\frac h{b^2}.
\tag{10}
\]

Here the final inequality uses the integral fact \(|u|\ge1\). Thus no changing slope wall can occur in (3). If \(u=0\), the sign of \(u+tv\) is constant for \(t>0\); if also \(v=0\), the line has equal slope for every parameter.

No finiteness theorem for walls near a nef boundary is needed. To see constancy directly, if \(E\) were semistable at one parameter in (3) and unstable at another, a saturated line destabilizing at the latter parameter would have a nonconstant affine slope difference that vanishes between the two. This contradicts (10). The same argument applies to a sequence tending to zero.

The parameter \(t_0=b/s\) from (4) lies strictly inside (3), and

\[
A^2=4bs\left(mH+\frac bsH^2\right)=4bs\alpha_{t_0}.
\tag{11}
\]

Thus \(\alpha_{t_0}\)-semistability is ordinary slope semistability for the ample divisor \(A\). This proves the claimed passage to a fixed polarization.

## A very ample divisor without a ray-dependent multiple

For any nef line bundle \(B\), Kodaira vanishing gives

\[
H^i\bigl(X,B+(4-i)H\bigr)=0\qquad(1\le i\le3),
\]

because \(K_X\simeq\mathcal O_X\) and \(B+(4-i)H\) is ample. Hence \(B+4H\) is zero-regular with respect to \(H\) and is globally generated. Tensoring it with the very ample line bundle \(H\) shows that \(B+5H\) is very ample.

For the divisor in (4),

\[
L=3sM+6bH
=\bigl(3sM+(6b-5)H\bigr)+5H.
\]

The first summand is nef, since \(b\ge1\). Thus \(L\) is very ample. Passing from \(A\) to \(3A\) does not change slope semistability.

## The parity normalization

Twisting a rank-two sheaf by \(M^q\) changes its first and second Chern classes by

\[
c_1(E\otimes M^q)=c_1(E)+2qm,
\qquad
c_2(E\otimes M^q)=c_2(E)+qmc_1(E)+q^2m^2,
\]

and leaves its third Chern class unchanged. These identities hold for the resolution-defined Chern classes of a reflexive sheaf. With \(q=\lfloor r/2\rfloor\), the numerical relation \(m^2\equiv0\) proves (5). Twisting also preserves every slope inequality for a fixed polarization.

The formulas in (6) now follow by expanding \(L=3sM+6bH\), using \(m^2\equiv0\) and (1). In particular,

\[
\frac{c_1(G)L^2}{2L^3}
=-\frac{\delta}{6(12kb^2+5h)}\in(-1,0].
\]

Thus the normalized determinant has uniformly small slope, and the original exponent has disappeared from the numerical input to the semistable bound.

## An explicit foliation bound using three polarized integers

Now assume that \(E=T_{\mathcal F}\) is the tangent sheaf of the full canonical nonabundant residual foliation, with primitive \(M\) and \(N=M^r\). The established Chern identity gives

\[
c_2(X)=c_2(E)+[C],\qquad
0\le k\le c,
\qquad d:=H[C]=c-k\le c.
\tag{12}
\]

Choose one polarization using the upper bound \(c\):

\[
L_c=3\bigl((4cb^2+h)M+2bH\bigr).
\]

Its slope parameter \(b/(4cb^2+h)\) belongs to the interval (3) for every \(0\le k\le c\). Thus the semistable branch makes \(G\) semistable for this very ample \(L_c\), without knowing \(k\). Put

\[
V=108b^3(12cb^2+5h),\qquad
A_\delta=36\delta b^3,\qquad K=6bc.
\tag{13}
\]

These satisfy

\[
L_c^3=V,\quad -c_1(G)L_c^2=A_\delta,
\quad c_2(G)L_c\le K,
\quad c_2(X)L_c=K.
\]

Define

\[
q_\delta=\left\lfloor
4K+\frac{2A_\delta^2+A_\delta}{2V}
\right\rfloor+1,
\qquad T_\delta=2q_\delta V-A_\delta,
\]

and, for every nonnegative integer \(z\),

\[
B_V(z)=\sum_{j=0}^{\lfloor z/V\rfloor}
(j+1)(z-jV+1).
\]

The upper-bound version of [the semistable third-Chern budget](semistable-reflexive-c3-budget.md) gives the explicit quantity

\[
\boxed{
\Lambda_\delta(b,h,c)
=2\left[
1+B_V(T_\delta)
-\frac{Vq_\delta^3}{3}
+\frac{A_\delta q_\delta^2}{2}
+5bc\,q_\delta
\right],
\qquad
0\le\lambda\le\Lambda_\delta(b,h,c).
}
\tag{14}
\]

If the parity is not retained, take \(\Lambda=\max\{\Lambda_0,\Lambda_1\}\). The use of \(K\) in (14) is legitimate even though the true second-Chern pairing may be smaller: the larger value gives a sufficient effective vanishing twist and increases the final Riemann–Roch upper bound. The equality of the upper bound and the ambient Chern pairing in (13) accounts for the coefficient \(5bc\).

Let \(\Delta_B\) be the horizontal determinant defect in [the exact reflexive incidence formula](reflexive-incidence-euler-correction.md). The new [determinant–Ext length estimate](determinant-defect-ext-length.md) and (12) yield

\[
\boxed{
\sum_B\mu_B\deg\Delta_B\le d\lambda
\le c\Lambda_\delta(b,h,c).
}
\tag{15}
\]

Thus both the point defect and the horizontal determinant penalty are bounded in this semistable branch by the three polarized integers \(b,h,c\), independently of the normal-bundle exponent.

For the simply connected Calabi–Yau residual, the stronger established very-ample persistent-curve bound \(\chi(\mathcal O_C)\le c-3\) from [Serre target budget](serre-target-budget.md), together with \(e(X)=-2\chi(\mathcal O_C)-\lambda\), gives

\[
\boxed{
h^{2,1}(X)-h^{1,1}(X)
\le c-3+\frac{\Lambda_\delta(b,h,c)}2.
}
\tag{16}
\]

If \(\lambda>0\), the same accepted curve budget improves \(c-3\) in (16) to \(c-4\). These are quantitative consequences of the independent semistable route, not improvements over the existing global Euler-based bounds. They make no assertion that the polarized data, or the Picard rank, are absolutely bounded.

## Scope of the consequence

The argument divides the tangent sheaf into two genuine alternatives near the nef boundary: semistability throughout the interval (3), or instability throughout it. The unstable branch remains governed by [the destabilizer curve budget](foliation-boundary-hn-budget.md). This note does not turn its transverse intersection term into a bound.

For the semistable branch, (6) controls the nonfree point defect uniformly in the normal-bundle exponent through a proof independent of the global Euler theorem. Together with [the determinant–Ext length bound](determinant-defect-ext-length.md), it also controls the total horizontal determinant correction. The stronger accepted fixed-\(c\) estimate applies to the entire residual, including its unstable branch, and gives

\[
\sum_B\mu_B\deg\Delta_B\le(c-1)(c^2+c+2),
\qquad
\lambda+\sum_B\mu_B\deg\Delta_B\le c(c^2+c+2).
\]

Neither route supplies the missing positive-term comparison needed for \(e(X)\ge0\). The remaining global issue is that comparison or absolute control of the polarized Chern pairing and Picard rank, not bounded magnitude of the two corrections once \(c\) is fixed.
