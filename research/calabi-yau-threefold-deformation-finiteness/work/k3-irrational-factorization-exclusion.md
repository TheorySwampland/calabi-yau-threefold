# Irrational factorization exclusion

Date: 2026-10-16. Status: two algebraic exclusions for the negative-normal, rank-three boundary problem. The trace condition below is excluded in arbitrary genus, and the pair of elliptic centers is excluded without a trace assumption. The accompanying [finite certificate](k3-irrational-factorization-certificate.md) closes the remaining geometric branch under its stated intermediate-Fano and normal-square inputs.

## Setup

Use the ordered two-center blowup convention of [Sequential curve centers on a K3 boundary](k3-sequential-center.md). The classes \(J,C_1,C_2\) are independent, their intersection form has signature \((1,2)\), and

\[
J^2=h,\qquad JC_i=d_i,\qquad C_i^2=c_i,\qquad C_1C_2=\kappa>0.
\tag{1}
\]

All these numbers are rational; in the geometric application they are integral, \(c_i\) are even, and \(c_i\ge-2\). Put

\[
n=J-C_1-C_2,\qquad
K=n^2=h-2d_1-2d_2+c_1+c_2+2\kappa<0.
\tag{2}
\]

Let \(S=J-E_1-E_2\) be the anticanonical divisor of the final threefold, where \(E_i\) denotes the total transform of the exceptional divisor. Restriction to the K3 surface identifies the three-dimensional divisor space with \(\langle J,C_1,C_2\rangle\). Write \(T\) for the cubic intersection polynomial on this space. Its polarization satisfies

\[
T(S,A,B)=A|_S\cdot B|_S.
\tag{3}
\]

For

\[
f=J-pC_1-qC_2,
\]

the three equations under consideration are

\[
\begin{aligned}
N(p,q):=fn
={}&h-d_1-d_2-p(d_1-c_1-\kappa)-q(d_2-c_2-\kappa)=0,\\
Q(p,q):=f^2
={}&h-2d_1p-2d_2q+c_1p^2+c_2q^2+2\kappa pq=0,\\
F(p,q):=T(f)
={}&h-3d_1p^2-3d_2q^2+(d_1+c_1)p^3\\
&+(d_2+c_2-\kappa)q^3+3\kappa pq^2=0.
\end{aligned}
\tag{4}
\]

The last equation uses the blowup order \(C_1\) followed by \(C_2\). Reversing this order changes the cubic.

The application asks for a future nef limit with

\[
p>1>q>0,\qquad fC_1>0,\qquad fC_2>0.
\tag{5}
\]

The arguments below concern the irrational branch: the binary quadratic form on \(n^\perp\) is anisotropic over \(\mathbf Q\), meaning that it has no nonzero rational null vector. Since \(K<0\), it has signature \((1,1)\), so its two real null rays are defined over a real quadratic field. If the rational cubic \(T|_{n^\perp}\) vanishes on one ray, it vanishes on its conjugate; equivalently, the binary quadratic form divides that restricted cubic.

## Quadratic parameterization

Suppose that \(p\) is irrational and that \(N=Q=0\). Write

\[
r=p-1=\alpha+\eta,\qquad
\eta^2=\Delta>0,\qquad
e=\alpha^2-\Delta,
\tag{6}
\]

where \(\alpha,\Delta,e\in\mathbf Q\), \(\Delta\) is not a rational square, and \(\eta\) can be either real square root. Thus \(r\) satisfies

\[
r^2-2\alpha r+e=0.
\tag{7}
\]

There are rational numbers \(m,l\) such that

\[
1-q=mr+l.
\tag{8}
\]

Indeed, \(nC_2\ne0\): otherwise \(N=0\) would force \(p\) to be rational, unless \(n\) were orthogonal to all three basis vectors, contradicting \(K<0\). Solving \(N=0\) gives

\[
l=-\frac{K}{nC_2}\ne0,
\qquad
m=\frac{nC_1}{nC_2}.
\tag{9}
\]

Set

\[
V=C_1-mC_2,\qquad U=V^2,\qquad W=n+lC_2.
\tag{10}
\]

Then \(nV=nW=0\) and \(f=W-rV\). Comparing the rational and irrational parts of \(f^2=0\) yields

\[
WV=\alpha U,\qquad W^2=eU.
\tag{11}
\]

Consequently,

\[
\boxed{
\begin{aligned}
nC_2&=-K/l,& nC_1&=-mK/l,\\
c_2&=\frac{K+eU}{l^2},&
\kappa&=mc_2+\frac{\alpha U}{l},\\
c_1&=U+m^2c_2+\frac{2m\alpha U}{l}.
\end{aligned}}
\tag{12}
\]

The remaining original Gram entries can be recovered by

\[
d_1=-\frac{mK}{l}+c_1+\kappa,
\qquad
d_2=-\frac{K}{l}+c_2+\kappa,
\tag{13}
\]

\[
h=K-\frac{2(m+1)K}{l}+c_1+c_2+2\kappa.
\tag{14}
\]

The curve pairings are

\[
fC_2=-\frac{Ur(r-\alpha)}{l},
\qquad
fC_1=-\frac{U(mr+l)(r-\alpha)}{l}.
\tag{15}
\]

For example, the first identity follows from \(lfC_2=fW=U(e-\alpha r)\) and \(e-\alpha r=-r(r-\alpha)\).

This parameterization assumes that \(p\) is irrational. It is not a parameterization of a possible branch in which \(p\) is rational and only \(q\) is irrational. The elliptic-pair theorem below explains why that exceptional coordinate branch cannot occur in its setting.

## Trace exclusion

**Theorem.** Under the setup above, suppose that \(p\) is irrational, \(N=Q=F=0\), and

\[
p+\bar p=2.
\tag{16}
\]

Then \(fC_2<0\). In particular, this branch cannot satisfy (5).

**Proof.** Condition (16) is \(\alpha=0\). Hence \(e=-\Delta\), and (12) gives

\[
c_2=\frac{K-\Delta U}{l^2},\qquad
\kappa=mc_2,\qquad
c_1=U+m^2c_2.
\tag{17}
\]

Substitute (13), (14), and (17) into \(F\), using \(r^2=\Delta\) and \(q=1-mr-l\). The rational part of \(F=0\) is

\[
K\bigl((l-1)^2+3\Delta m^2\bigr)+2\Delta Ul=0.
\tag{18}
\]

By (15),

\[
fC_2=-\frac{U\Delta}{l}
=\frac{K\bigl((l-1)^2+3\Delta m^2\bigr)}{2l^2}<0.
\tag{19}
\]

The inequality is strict: the parenthesis could vanish only if \(l=1\) and \(m=0\), whereas (17) and \(\kappa>0\) exclude \(m=0\). This proves the theorem. \(\square\)

No bound on the genera or degrees is used here. The condition is a trace condition in the quadratic field, not the equality \(p=1\).

## Elliptic-pair exclusion

**Theorem.** Suppose that

\[
c_1=c_2=0.
\tag{20}
\]

Then the anisotropic binary quadratic form on \(n^\perp\) does not divide \(T|_{n^\perp}\). Equivalently, no irrational null ray in \(n^\perp\) satisfies \(F=0\). This conclusion does not require (5), a degree bound, or an integral Gram matrix.

**Proof.** A null vector in \(n^\perp\) cannot have zero \(J\)-coefficient: a vector in \(\langle C_1,C_2\rangle\) has square \(2\kappa ab\), so a null vector in that plane lies on one of the rational rays generated by \(C_1\) or \(C_2\). Such a vector in \(n^\perp\) would contradict anisotropy. We may therefore normalize a hypothetical null ray as \(f=J-pC_1-qC_2\).

Also \(nC_2\ne0\), since otherwise \(C_2\) itself would be a rational null vector in \(n^\perp\). Thus \(N=0\) expresses \(q\) as a rational affine function of \(p\). If \(p\) were rational, then \(q\) would be rational as well, again contradicting anisotropy. The parameterization (6)–(15) applies.

Equations (12) and (20) give

\[
l=-2m\alpha,
\qquad U=-2m\kappa,
\qquad K=2m\kappa e.
\tag{21}
\]

All quantities divided by in what follows are nonzero. In fact \(c_2=0\) gives \(K=-eU\), so \(e,U\ne0\). The equation \(c_1=0\) then gives \(l=-2m\alpha\); since \(l\ne0\), both \(m\) and \(\alpha\) are nonzero.

Define

\[
x=-\alpha m,\qquad y=em^2,\qquad
\mu=m^2>0,\qquad z=x^2-y=m^2\Delta>0.
\tag{22}
\]

Substitute (21) into \(F\), and reduce using (7). Vanishing of the two coefficients in the quadratic field is equivalent to

\[
\mu(4x^2-3x-2y+1)+x-y=0,
\tag{23}
\]

\[
\mu(-4x^2y+3xy+y^2)-4x^3+4x^2y+xy-y^2=0.
\tag{24}
\]

Eliminating \(\mu\) by multiplication and subtraction, without dividing by either coefficient, gives

\[
(x-y)P(x,y)=0,
\tag{25}
\]

where

\[
\begin{aligned}
P(x,y)
&=16x^4-12x^3-16x^2y+4x^2+6xy+3y^2-y\\
&=3x^2(x-1)^2+(10x^2-6x+1)z+3z^2.
\end{aligned}
\tag{26}
\]

The coefficient \(10x^2-6x+1\) is strictly positive for real \(x\), and \(z>0\). Therefore \(P>0\), and (25) forces \(x=y\). Equation (23) now becomes

\[
\mu(4x-1)(x-1)=0.
\tag{27}
\]

Hence \(x=1\) or \(x=\tfrac14\). Both contradict \(z=x^2-x>0\). \(\square\)

## Scope

These results exclude two parts of the irrational factorization branch. They do not prove a general mixed-degree bound, and they do not replace the actual threefold ampleness condition by positivity on the K3 surface.

In the remaining chamber, an independently established intermediate-Fano reduction supplies

\[
M=J-C_1,\qquad M^2=h-2d_1+c_1>0,
\qquad MC_2=d_2-\kappa>0.
\tag{28}
\]

The two theorems above do not require (28). For the geometric branch satisfying (28), the [irrational factorization certificate](k3-irrational-factorization-certificate.md) gives a universal coefficient identity, proves a finite range for \(MC_2\), and checks every one of the thirty-one actual first-center markings and every even \(2\le -n^2\le64\). That certificate excludes all irrational cases in this range, including mixed positive genus. A classification-free exclusion for arbitrary rational intersection data is outside the scope of the two theorems proved here.
