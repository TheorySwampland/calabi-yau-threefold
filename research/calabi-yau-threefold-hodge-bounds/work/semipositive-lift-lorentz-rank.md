# A semipositive lift would bound the Lorentz rank

Date: 2026-10-16. Status: a conditional geometric rank theorem, pending separate independent review. The extra analytic hypothesis below is not known at the canonical endpoint; nefness alone is not substituted for it.

## Result

Keep the smooth crepant source $g:X\to Y$ and the rational space $W$ of [The radical nef face is a Lorentz cone](lorentz-radical-nef-face.md). Identify $W$ with its pullback to $H^{1,1}(X,\mathbf R)$. It has a form $Q$ of signature $(1,r)$ and a nef cone

$$
\mathcal C=\{A\in W:Q(A,A)\ge0,\ Q(D,A)\ge0\}.
$$

The accepted identities include $D^3=0$, $D^2\ne0$, and $L^2=0$ for every $L\in\partial\mathcal C$. Suppose there is a real-linear map

$$
\sigma:W\longrightarrow\mathcal A^{1,1}(X,\mathbf R)
\tag{1}
$$

such that $\sigma(A)$ is closed, represents $A$, and is smooth semipositive whenever $A\in\mathcal C$. Then

$$
\boxed{\dim W\le4,\qquad r\le3.}
\tag{2}
$$

Thus a simultaneous positive lift of the full face is sufficient for the exact rank bound suggested by the rational-isotropic threshold. No section of a line bundle, semiample representative, or contraction is assumed in this conditional theorem.

## Pointwise numerical dimension

Choose a Kähler form $\omega$ on $X$. For a nonzero boundary class $L$, semipositivity and $L^2=0$ give

$$
0=\int_X\sigma(L)^2\wedge\omega.
$$

The integrand is a nonnegative smooth density. It therefore vanishes everywhere, so

$$
\operatorname{rank}_{\mathbf C}\sigma(L)_x\le1
\quad\text{at every }x\in X.
\tag{3}
$$

Similarly, $D^3=0$ implies $\operatorname{rank}\sigma(D)_x\le2$ everywhere. Since

$$
\int_X\sigma(D)^2\wedge\omega=D^2[\omega]>0,
$$

there is a point $x$ at which $P:=\sigma(D)_x$ has rank exactly two.

Every $A\in W$ is bounded by a positive multiple of $D$ in the Lorentz cone order: $tD+A$ and $tD-A$ lie in $\mathcal C$ for sufficiently large $t$. Therefore

$$
-tP\le\sigma(A)_x\le tP.
\tag{4}
$$

For Hermitian matrices, (4) implies $\ker P\subseteq\ker\sigma(A)_x$. Indeed, if $v\in\ker P$, the two semipositive forms $tP\pm\sigma(A)_x$ have zero quadratic value on $v$; their Cauchy–Schwarz inequalities make their mixed pairings with $v$ zero. Thus all values of $\sigma$ at $x$ act on the same complex two-dimensional quotient.

It remains to prove that evaluation at $x$ is injective on $W$.

## The determinant remembers the Lorentz form

On the two-dimensional quotient, identify $P$ with the identity by a Hermitian change of basis. Let

$$
T:W\longrightarrow\operatorname{Herm}_2(\mathbf C)
$$

be the resulting evaluation map; then $T(D)=I_2$. By (3), the quadratic polynomial

$$
f(A)=\det T(A)
$$

vanishes on every future isotropic vector of $Q$.

For completeness, no algebraic-geometric divisibility theorem is required. Choose real coordinates $A=(a,z)$ with $D=(1,0)$ and

$$
Q(A,A)=a^2-\|z\|^2.
$$

Write $f(a,z)=\alpha a^2+2a\ell(z)+B(z,z)$. For every unit vector $u$, both $(1,u)$ and $(1,-u)$ are future isotropic. Subtraction gives $\ell(u)=0$, and addition gives $B(u,u)=-\alpha$. Hence $\ell=0$ and $B(z,z)=-\alpha\|z\|^2$. Since $f(D)=\det I_2=1$, one obtains

$$
\det T(A)=Q(A,A).
\tag{5}
$$

This argument also covers $r=1$; if $r=0$, the bound is immediate.

Suppose $T(A)=0$. Polarizing (5), for every $B\in W$ one has

$$
Q(A,B)=\frac12\bigl(\det T(A+B)-\det T(A)-\det T(B)\bigr)=0.
$$

Nondegeneracy of $Q$ gives $A=0$. Thus $T$ is injective. The real vector space $\operatorname{Herm}_2(\mathbf C)$ has dimension four, proving (2).

## What remains unavailable

The hypothesis is stronger than separate smooth semipositivity of individual classes. Representatives selected separately can differ by unrelated $dd^c$ corrections; their sums need not agree with a prescribed representative of the sum class. The theorem needs the linearity in (1) and positivity on the entire cone at once.

Nefness supplies smooth approximations with arbitrarily small negative part. It does not give the simultaneous smooth semipositive map (1), nor a limiting map for which the pointwise rank and determinant argument remains valid. Zero Lelong numbers of positive currents on a rational numerical-dimension-one boundary ray do not by themselves provide such a map: singular currents need not have smooth pointwise matrices, and separate current choices still need not be compatible with addition.

Nor does the Chern equality $c_2(X)g^*A=0$ upgrade positivity to a common smooth lift by a known argument here. The existing ample-polarization flatness criteria do not apply to this nonbig face; see [the canonical reflexive Euler note](canonical-reflexive-euler.md#scope-of-a-flatness-shortcut).

The theorem isolates a concrete geometric target: a simultaneous positive representative construction, even only on a region containing a point where the representative of $D$ has rank two and retaining (3) there, would impose the rank bound. Establishing that target, or replacing it with an appropriate rigorous current-theoretic statement, remains open. The current note does not establish an unconditional bound or nonvanishing.
