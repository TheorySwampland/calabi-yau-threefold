# The sign of a fixed-vector quotient line

Date: 2026-10-16. This identifies the additional condition needed to turn a rank-four CY-type period map with a fixed real vector into a polarized elliptic quotient map. The condition holds in the positive elliptic ansatz used for the [terminal Eisenstein leaf](period-mum-eisenstein-leaf.md), but need not hold in an arbitrary polarized horizontal CY variation. An explicit local horizontal curve crosses its sign boundary while remaining polarized. Thus extending the positive elliptic ansatz to the distinguished root would impose an extra restriction on the desired gluing.

## Pointwise identity

Let \((V,Q,F^\bullet)\) be a polarized real weight-three Hodge structure of type \((1,1,1,1)\), using the convention

\[
H(v,w)=iQ(v,\overline w),
\]

which is positive on \(H^{3,0}\) and negative on \(H^{2,1}\). Let \(k\in V_{\mathbf R}\) be nonzero. Write its orthogonal Hodge decomposition as

\[
k=k_O+k_M,
\qquad
k_O\in(H^{3,0}\oplus H^{0,3})_{\mathbf R},
\qquad
k_M\in(H^{2,1}\oplus H^{1,2})_{\mathbf R}.
\tag{1}
\]

The complex line

\[
\mathcal G_k=F^2\cap k^\perp
\tag{2}
\]

has a nonzero image in the symplectic quotient \(E_k=k^\perp/\mathbf Rk\). Indeed, \(F^2\) is Lagrangian and contains no nonzero real vector, so the functional \(Q(k,-)|_{F^2}\) is nonzero and \(k\notin F^2\).

Choose vectors \(\Omega\in H^{3,0}\), \(\eta\in H^{2,1}\) with

\[
H(\Omega,\Omega)=1,
\qquad H(\eta,\eta)=-1,
\qquad H(\Omega,\eta)=0.
\]

There are unique complex numbers \(a,b\) such that

\[
k=a\Omega+\overline a\,\overline\Omega
+b\eta+\overline b\,\overline\eta.
\]

For \(\ell(v)=Q(k,v)\), one has

\[
\ell(\Omega)=i\overline a,
\qquad
\ell(\eta)=-i\overline b.
\]

The vector \(v=\ell(\eta)\Omega-\ell(\Omega)\eta\) spans (2), and

\[
\boxed{
H(v,v)=|b|^2-|a|^2
=\frac{\|k_M\|_h^2-\|k_O\|_h^2}{2}.
}
\tag{3}
\]

Here \(h\) is the positive Hodge metric. Since \(Q\) descends to \(E_k\), the same sign is obtained on the quotient line.

Consequently \(\mathcal G_k\) is a negative elliptic Hodge line precisely when \(\|k_O\|_h>\|k_M\|_h\). It is null at equality and positive when the middle part is larger. If \(Q(k,\Omega)=0\), then \(a=0\), and \(\mathcal G_k=F^3\) is positive.

## A flat section and a normalized period

Now let \(k\) be a flat real section on a curve carrying a polarized horizontal CY-type variation. Where a holomorphic generator \(\Omega\) of \(F^3\) has nonzero period \(u=Q(k,\Omega)\), replace it by \(\widehat\Omega=\Omega/u\). Then

\[
Q(k,\widehat\Omega)=1,
\qquad
\nabla\widehat\Omega\in F^2\cap k^\perp.
\tag{4}
\]

Where the outer Higgs arrow is nonzero, this derivative spans \(\mathcal G_k\). At a zero of that arrow, (2) still defines the quotient line independently of the derivative. The line is holomorphic everywhere because the restriction of \(Q(k,-)\) to \(F^2\) never vanishes identically.

Formula (4) alone does not produce a polarized elliptic variation on \(E_k\). The strict inequality in (3) is also necessary. The quotient line may leave the negative half-plane without either the rank-four flag leaving its period domain or the period \(u\) vanishing.

## A polarized local crossing

Use real symplectic coordinates \((z,x,y,u)\) with

\[
Q((z,x,y,u),(z',x',y',u'))
=zu'-uz'+xy'-yx',
\qquad k=(1,0,0,0).
\]

On a sufficiently small disk about \(s=0\), set

\[
\Omega(s)=
\left(-i-is+\frac{s^3}{6},\ s,\ i+\frac{s^2}{2},\ 1\right),
\qquad
V(s)=\Omega'(s)=
\left(-i+\frac{s^2}{2},\ 1,\ s,\ 0\right).
\tag{5}
\]

Directly,

\[
Q(k,\Omega)=1,
\qquad Q(\Omega,V)=0,
\qquad H(V,V)=2\operatorname{Im}s.
\tag{6}
\]

At the origin the Hermitian Gram matrix on \(\langle\Omega,V\rangle\) is

\[
\begin{pmatrix}2&2\\2&0\end{pmatrix}.
\tag{7}
\]

Its determinant is \(-4\), and \(H(\Omega,\Omega)=2>0\). These inequalities persist on a small disk. Thus

\[
F^3=\mathbf C\Omega,
\qquad F^2=\langle\Omega,V\rangle,
\qquad F^1=(F^3)^\perp
\]

defines a polarized CY-type flag there. It is horizontal: the first derivative lies in \(F^2\), and differentiating \(Q(\Omega,V)=0\) gives \(Q(\Omega,V')=0\). The vector \(V\) never vanishes and is independent of \(\Omega\).

The quotient derivative in \(E_k\) is \((1,s)\). Its Hermitian sign in (6) crosses from negative to positive through zero along the imaginary axis. The rank-four flag stays polarized throughout this crossing, and its fixed-vector period remains one. In particular a null quotient derivative is not a violation of rank-four polarization: the nonzero cross term in (7) keeps the full \(F^2\) form nondegenerate.

## Consequence for the null branch

In the [actual null-radical branch](period-null-radical-braid.md), the common fixed vector is \(k=r+d\). The Eisenstein construction uses a negative quotient line throughout its bordered leaf. By (3), it therefore remains in the region \(\|k_O\|_h>\|k_M\|_h\).

At the [residual zero-outer root](period-zero-tree-reduction.md#the-finite-residual-tree-pattern), the standard normalization sends \(r\) to \(\epsilon r\) while retaining \(d\) in the nonconstant middle plane. Hence the direction of \(k=r+d\) tends to the middle direction \(d\), and (3) has the opposite sign near the root core. Any extension of this particular negative-quotient ansatz to that root must therefore cross the sign boundary or cease to use that ansatz. A zero of \(Q(k,\Omega)\) also lies in the positive-sign region, as noted after (3).

The local example (5) shows why this necessary transition does not itself obstruct a polarized horizontal gluing. A global exclusion would need an additional constraint controlling the transition on the actual flat bundle, its original cusps, and its prescribed monodromy. The fixed-vector identity supplies no such constraint by itself.
