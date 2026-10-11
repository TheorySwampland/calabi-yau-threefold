# A fibration criterion in the Lorentz case

Date: 2026-10-12. Status: new derived criteria with proofs; subject to independent review. The general Lorentz case remains open.

In the residual rank-four factorization \(F=cQ\), a null face spanning \(\ker c\) produces a semiample null divisor when the Euler characteristic is nonzero. An expanding element alone produces an integral nef null class with at most one orthogonal prime divisor; on a full very-general threefold, its remaining obstruction is confined to Euler characteristic \(0\) or \(2\). A separate finite-automorphism criterion eliminates orthogonal primes entirely.

## Setup

Let \(X\) be a simply connected smooth projective strict Calabi–Yau threefold of Picard number four. Write
\[
V=H^2(X,\mathbb R),\qquad F(v)=v^3,\qquad
c(v)=c_2(X)\cdot v,\qquad W=\ker c.
\]
Assume
\[
F=cQ,\qquad q=Q|_W\text{ is nondegenerate of signature }(1,2).
\tag{1}
\]
Here \(Q\) is normalized so that the factorization is exact. Let \(B\) be its symmetric polar form, \(Q(v)=B(v,v)\), and let
\[
K=\operatorname{Nef}(X)\cap W.
\]

For \(l\in W\), polarization gives
\[
l^2\cdot v=\frac{q(l)}3c(v),\qquad
l\cdot e\cdot v
=\frac13\bigl(c(e)B(l,v)+c(v)B(l,e)\bigr).
\tag{2}
\]
In particular, a nonzero nef \(l\in W\) has \(q(l)\ge0\). It has numerical dimension two exactly when \(q(l)>0\), and numerical dimension one when \(q(l)=0\).

If \(q(l)>0\), the covectors \(c\) and \(B(l,-)\) are independent. Thus a prime divisor \(E\) orthogonal to \(l\), meaning \(l|_E\equiv0\), satisfies
\[
c(E)=0,\qquad B(l,E)=0.
\tag{3}
\]
Its class lies in the negative-definite plane \(W\cap l^{\perp_B}\). The Hessian of \(F\) at every point of \(W\) has rank at most two, so the nonsingular-Hessian semiampleness test from [quotient-null-face.md](quotient-null-face.md) cannot apply here.

## A full null face

**Proposition.** If \(K\) spans \(W\), every rational class in the relative interior of \(K\) is semiample when \(e(X)\ne0\).

**Proof.** The rational space \(W\) has dimension three. Choose an integral relative-interior class \(L\). Its \(q\)-value is positive: \(q\ge0\) on \(K\), and a nonzero isotropic vector cannot be an interior point of this Lorentz cone. Thus \(\nu(L)=2\).

If \(L|_E\equiv0\) for a prime divisor \(E\), then for every \(w\in W\), both \(L+\epsilon w\) and \(L-\epsilon w\) are nef for sufficiently small \(\epsilon>0\). Their restrictions to \(E\) sum to a numerically trivial class, so both restrictions are numerically trivial. Hence \(w|_E\equiv0\) for all \(w\in W\). Equation (3) gives \(c(E)=0\), and (2), applied to every \(w\in W\), gives \(B(w,E)=0\). Nondegeneracy of \(q\) forces \([E]=0\), impossible for an effective prime divisor.

Thus there are no orthogonal prime divisors. The published Liu–Svaldi criterion (10) below, with \(r=0\), gives semiampleness precisely under the sufficient condition \(e(X)\ne0\). Scaling proves the statement for every rational relative-interior class. \(\square\)

This proposition concerns the actual nef cone and does not require \(X\) to be very general or an integral cone symmetry to be geometrically realized. If a nonelementary Lorentz subgroup preserves the actual nef cone, three distinct isotropic limit rays span \(W\), supplying its hypothesis.

## An expanding element

Suppose \(g\) is an integral transformation preserving \(F,c\), and the actual nef cone, whose action on \(W\) is hyperbolic. After replacing \(g\) by a positive power, its eigenvalues on \(V\) are
\[
1,\ 1,\ \lambda,\ \lambda^{-1},\qquad \lambda>1.
\tag{4}
\]
Indeed \(g\) preserves \(Q\); the nondegenerate subspace \(W\) has an invariant \(Q\)-orthogonal complementary line, on which preservation of \(c\) forces the identity.

Put \(a=\lambda+\lambda^{-1}\). The integral characteristic polynomial gives \(a\in\mathbb Z\), \(a>2\). For any integral ample class \(H\), define
\[
L=(g+g^{-1}-2I)H.
\tag{5}
\]
The spectral limits
\[
u_+=\lim_{n\to\infty}\lambda^{-n}g^nH,\qquad
u_-=\lim_{n\to\infty}\lambda^{-n}g^{-n}H
\tag{6}
\]
are nonzero nef eigenvectors. To see nonvanishing, the corresponding spectral projection maps the whole nef cone into itself; if it vanished at an interior point, linearity and a small ball around that point would force its image to contain both signs of every projected vector, contradicting pointedness.

Both eigenvectors lie in \(W\), are \(q\)-isotropic, and span a Lorentz plane. Equation (5) becomes
\[
L=(a-2)(u_++u_-).
\tag{7}
\]
Consequently \(L\) is integral, nonzero, and nef. Since the sum of these distinct isotropic rays has nonzero \(q\)-value and is nef, (2) makes that value positive. Thus
\[
c(L)=L^3=0,\qquad \nu(L)=2.
\tag{8}
\]
The individual expanding and contracting rays are irrational, but their positive cone contains the explicit integral class (5).

This construction only uses preservation of the actual nef cone. In particular, on a full very-general representative with \(\operatorname{Nef}(X)=C\), it applies to an element of \(\Gamma(C,F,c)\) without requiring that element to be induced by an automorphism.

## The orthogonal divisor bound

**Proposition.** For the class \(L\) in (5), there is at most one orthogonal prime divisor.

**Proof.** If \(L|_E\equiv0\), (7) and nefness imply \(u_+|_E\equiv u_-|_E\equiv0\). One may test this by intersection with an ample divisor on a resolution of \(E\); both restrictions are nef and have nonnegative degree, so their vanishing sum forces each to be numerically trivial. Applying (2) to the two eigenvectors gives
\[
[E]\in W\cap\operatorname{span}(u_+,u_-)^{\perp_B},
\tag{9}
\]
a one-dimensional negative-definite space.

Distinct orthogonal primes cannot have proportional classes in this line. Their classes would be positive multiples, because both have positive intersection with \(H^2\). But for distinct effective primes \(E_1,E_2\),
\[
E_1E_2H\ge0,
\]
whereas proportionality and (2) would give
\[
E_1E_2H=\frac{c(H)}3B(E_1,E_2)<0.
\]
This contradiction proves the assertion. \(\square\)

For any orthogonal prime \(E\), (2) also gives \(E^2H<0\), so no positive multiple of \(E\) can be mobile: intersection of a mobile representative with \(E\) and \(H\) would be nonnegative.

The published input is [Liu–Svaldi, *Rational curves and strictly nef divisors on Calabi–Yau threefolds*, Theorem 1.3 (= Theorem 4.2)](https://ems.press/content/serial-article-files/26684). If a nef divisor has numerical dimension two, and its orthogonal primes have resolution irregularities \(g_1,\ldots,g_r\), it is semiample provided
\[
\frac{e(X)}2\ne r-\sum_{j=1}^r g_j.
\tag{10}
\]

Assume now that \(X\) is full very general in its deformation class. The preceding non-movability makes an orthogonal \(E\) rigid non-movable in Wilson's terminology. [Wilson, *Boundedness questions for Calabi–Yau threefolds*, §2](https://arxiv.org/html/1706.01268v4#S2) identifies these surfaces birationally with exceptional divisors of type II or type \(\mathrm{III}_0\). Their resolutions have irregularity at most one: the type-II list includes elliptic cones and rational surfaces; type \(\mathrm{III}_0\) is rational.

Together with \(r\le1\), this proves:

**Corollary.** In the full very-general case, the class (5) is semiample whenever \(e(X)\notin\{0,2\}\). More precisely, failure of criterion (10) is limited to
\[
(e,r)=(0,0),\qquad
(e,r,g_1)=(0,1,1),\qquad
(e,r,g_1)=(2,1,0).
\tag{11}
\]
These are remaining cases of this method, not examples of non-semiampleness. Even without the very-general assumption, \(e(X)>2\) suffices, since \(r\le1\) and irregularity is nonnegative.

A semiample class satisfying (8) defines a genus-one fibration and a \(c_2\)-contraction. The existing null-class mechanism in [quotient-c2.md](quotient-c2.md#descent-of-a-null-class) then applies to its finite free quotients.

## A finite automorphism group

There is an actual-fiber criterion that requires no generality assumption.

**Proposition.** Suppose \(K\ne\{0\}\), \(e(X)\ne0\), and a finite group of automorphisms \(P\) has
\[
\dim W^P=1,\qquad q|_{W^P}>0.
\tag{12}
\]
Then \(X\) has a nonzero semiample nef \(c_2\)-null integral class of numerical dimension two.

**Proof.** Average a nonzero element of \(K\) over \(P\). The result is nonzero because the nef cone is pointed, and it lies in \(K\cap W^P\). The fixed line is rational, so it contains a nonzero integral nef class \(L\); (12) gives \(\nu(L)=2\).

If \(E\) were an orthogonal prime, the effective divisor
\[
\sum_{p\in P}p^*E
\]
would have a nonzero invariant class. By (3), its class would belong to \(W^P\cap L^{\perp_B}=\{0\}\), a contradiction. Hence \(r=0\), and (10) gives semiampleness. \(\square\)

For a finite subgroup of the time-orientation-preserving Lorentz group \(O^+(1,2)\), condition (12) holds if its orientation-preserving subgroup is nontrivial. The remaining image types are the trivial group and a group of order two generated by a reflection. The reflection fixes a two-dimensional Lorentz subspace, so averaging alone need not produce a rational null ray.

The proof above needs actual automorphisms to preserve effectiveness of prime divisors. It does not automatically apply to a finite abstract subgroup of \(\Gamma(C,F,c)\).

## The parabolic limitation

A parabolic integral element, after taking a power, has \(g=I+N\) with \(N^3=0\), \(N^2\ne0\). For an integral ample \(H\),
\[
L=N^2H=2\lim_{n\to\infty}n^{-2}g^nH
\]
is a nonzero integral nef class in \(W\), but \(q(L)=0\). Thus \(\nu(L)=1\), and (10) does not apply.

This limitation already occurs for numerical cone data satisfying the Hodge signature. In coordinates \((t,x,y,z)\), let
\[
F=t(xz-y^2),\qquad c=t,\qquad
C=\{t\ge z\ge0,\ x\ge0,\ xz\ge y^2\}.
\tag{13}
\]
The cone is closed, pointed and full dimensional; the Hessian of \(F\) has signature \((1,3)\) on its interior. It is preserved by the integral parabolics
\[
(t,x,y,z)\longmapsto
(t,x+2ny+n^2z,y+nz,z),\qquad n\in\mathbb Z.
\]
Yet \(C\cap\ker c\) is only the ray \(\mathbb R_{\ge0}(0,1,0,0)\), on which \(q=0\). This is a cone example, not a Calabi–Yau realization.

Semiampleness of that numerical-dimension-one class needs additional input. If it were semiample, the null condition would make the resulting surface fibration an abelian-surface fibration; see the \(c_2\)-contraction discussion in [Oguiso–Sakurai, *Calabi–Yau threefolds of quotient type*](https://www.intlpress.com/site/pub/files/_fulltext/journals/ajm/2001/0005/0001/AJM-2001-0005-0001-a005.pdf).

## A failed shortcut

One cannot exclude the orthogonal divisor by asserting that every rigid non-movable surface has \(\chi(\mathcal O_E)=1\). Wilson's equation (2) establishes that identity for an exceptional surface on its contraction model. His flop formula \((1')\) changes \(2E^3+c_2E\); Proposition 2.2(iii) explicitly allows the case \(E^3=c_2E=0\) and discusses its flopping curves.

Contracting an orthogonal surface after \(L\)-trivial flops is the good-model construction already used in Liu–Svaldi's proof. It preserves the semiampleness question and does not itself remove equality in (10). A numerical-dimension-two class on the full very-general nef cone does not automatically remain nef on every special member. Under the non-virtually-cyclic Lorentz hypothesis, [quotient-lorentz-transfer.md](quotient-lorentz-transfer.md) now supplies the missing transfer: local finiteness of Lorentz reflection mirrors transports a full null face into the actual nef cone of every member.

## The Euler-zero obstruction

Even after eliminating every orthogonal prime, the cited theorem supplies no conclusion when \(e(X)=0\). Riemann–Roch gives
\[
\chi(X,\mathcal O_X(mD))
=\frac{m^3D^3}{6}+\frac{m\,c_2(X)D}{12}=0
\]
for every integral \(D\in W\) and every integer \(m\). Varying \(D\) within the full null face, or taking its norm under a finite group, leaves this index zero.

A free quotient does not change this issue: its Euler characteristic is also zero, and the norm of a null divisor descends to a null divisor with zero Riemann–Roch polynomial. Thus the reflection case with \(e=0\) still needs a nonvanishing or semiampleness input beyond averaging, the Lorentz form, and the known criterion. No such input has been established here.
