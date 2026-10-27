# Type-III finiteness in the positive Hodge sign

Date: 2026-10-13. Scope updated: 2026-10-27. Status: a deduction for every primitive type-III divisor on a fixed smooth strict projective Calabi–Yau threefold, pending independent review. The factorization and square-zero lemma allow arbitrary nonnormal exceptional divisors. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) supplies the required growth condition for all of them. No common smooth-centre classification is used.

## Result

Let $X$ be a fixed smooth strict projective Calabi–Yau threefold and let $H$ be an ample integral divisor. Let $\mathcal F$ be the set of all primitive type-III contractions. The complete numerical bridge gives one constant $C\ge0$, depending on $(X,H)$, such that

$$
-E^3\le C H^2E\qquad(E\in\mathcal F,\ E^3<0).
\tag{G}
$$

Then only finitely many contractions in $\mathcal F$ have exceptional divisor $E$ satisfying

$$
\boxed{HE^2>0.}
\tag{1}
$$

One can take $C=\frac{13}{2}C_0+18$, where $|c_2(X)D|\le C_0H^2D$ on the pseudoeffective cone. Thus positive-sign finiteness holds for all primitive type-III divisors, including vertical and horizontal nonnormality. No strict Chern positivity, intersection-cubic, small-contraction or fibration hypothesis is imposed. The constant is fixed-source, not uniform across different threefolds.

The mechanism is

$$
HE^2>0\ \Longrightarrow\ E^3<0,
\qquad
\text{an infinite sequence}\ \Longrightarrow\
\text{a nef square-zero class of Hessian rank at most two},
$$

followed by the pairwise-effectivity contradiction. The passage to the square-zero limit uses a bounded curve-factor argument and does not require finiteness for bounded fibre degree.

## Factorization without normality

Let $\varphi:X\to Y$ be a primitive type-III contraction, with exceptional prime divisor $E$ and image curve $C$. Let $f$ be the numerical class of its whole general fibre. This is an integral effective one-cycle spanning the contracted extremal ray. The generic conic can be reducible in the nonnormal case; $f$ here is the whole fibre, not a single component.

The factor calculation uses $Ef=-2$ and relative Picard number one, as in [Uehara, notation (v) and Fact (iii), pp. 4, 6](https://arxiv.org/pdf/math/0312498). It does not use a nef correction. The universal assertion $E+4H$ nef in his Lemma 1.7 was proved using semismoothness in the nonnormal case; that classification premise does not cover the new vertical nonnormal geometry. An independent correction after finite discard is supplied below.

Write $V=N^1(X)_{\mathbf R}$, $q_v(A,B)=vAB$, and $k=E^3$. Choose an ample Cartier divisor $A_Y$ on $Y$ and put

$$
D=\varphi^*A_Y,\qquad a=\deg(A_Y|_C)>0.
$$

Intersecting $A_Y$ with $C$ and applying the projection formula gives

$$
q_E(D,-)=a f,\qquad q_E(D,D)=0,
\qquad q_E(E,D)=-2a.
\tag{2}
$$

Every divisor class on $X$ is a sum of a multiple of $E$ and a pullback from $Y$, since $\rho(X/Y)=1$ and $Ef\ne0$. Pullback classes restrict numerically on $E$ through their degree on $C$. Thus the image of $q_E:V\to V^*$ has dimension at most two. The matrix on $\langle E,D\rangle$ is

$$
\begin{pmatrix}k&-2a\\-2a&0\end{pmatrix},
$$

so $q_E$ has rank exactly two and signature $(1,1)$. This proof only uses Cartier intersection on $X$ and pullback from the image curve; it does not require a normal exceptional surface or a surface-resolution calculation.

Define

$$
\gamma_E=-2E^2-\frac{k}{2}f\in V^*.
\tag{3}
$$

Checking on $E$ and pullback classes using (2) gives the identity

$$
\boxed{q_E=\frac14(f\otimes\gamma_E+\gamma_E\otimes f),
\qquad f(E)=-2,\qquad\gamma_E(E)=-k.}
\tag{4}
$$

For every ample real divisor $A$, effectiveness of $E$ and $f$ gives $A^2E>0$ and $Af>0$. Evaluating (4) on $(A,A)$ therefore yields

$$
\gamma_E(A)=\frac{2A^2E}{Af}>0.
\tag{5}
$$

Consequently $\gamma_E$ is a nonzero member of the closed Mori cone, by duality with the nef cone. Also

$$
\gamma_E\in\tfrac12\Lambda^*,
\qquad\Lambda=N^1(X)_{\mathbf Z}/\mathrm{tors},
$$

because $E^2$, $f$, and $k$ have integral pairings with integral divisor classes. This fixed discrete lattice is sufficient below; the sharper integrality from the normal conic calculation is unnecessary.

Set

$$
m=H^2E>0,\qquad s=HE^2,\qquad d=Hf>0,
\qquad j=H\gamma_E>0.
$$

Equation (4) gives

$$
2m=dj,\qquad 4s=-2j-kd,
\qquad \boxed{mk+2js+j^2=0.}
\tag{6}
$$

In particular, $s>0$ forces $k<0$, without any Chern assumption.

## Bounded factor

For every fixed real $J$, only finitely many contractions with $E^3<0$ satisfy $H\gamma_E\le J$. The proof of [the fixed-factor bound](integral-conic-factor.md) depends only on (4), the discrete lattice, and the sign $\gamma_E(E)=-E^3>0$, so it extends to nonnormal divisors. Here is the argument in full.

Fix $0\ne\gamma\in V^*$. Let

$$
U_\gamma=\{u\in V:q_u=\tfrac14(\gamma\otimes\eta_u+\eta_u\otimes\gamma)
\text{ for some }\eta_u\in V^*\}.
$$

This is a linear subspace, and $\eta_u$ is unique and varies linearly with $u$. Symmetry of the cubic tensor gives, for $u,v\in U_\gamma$,

$$
\gamma(v)\eta_u-\gamma(u)\eta_v
=\bigl(\eta_v(u)-\eta_u(v)\bigr)\gamma.
\tag{7}
$$

If $e$ is one exceptional class with $\gamma_e=\gamma$ and $e^3<0$, then $\gamma(e)>0$ and $\eta_e=f_e$. Taking $v=e$ in (7) puts all the covectors $\eta_u$ in the fixed two-dimensional space $\langle\gamma,f_e\rangle$. In particular, all the ruling rays with this same $\gamma$ lie in that space. Each is an extremal ray of the full Mori cone and therefore an extremal ray of its intersection with this space. A pointed closed cone of dimension at most two has at most two extremal rays. Thus each fixed $\gamma$ contributes at most two contractions.

The set

$$
\{\gamma\in\overline{\operatorname{NE}}(X):0<H\gamma\le J\}
$$

is bounded, since $H$ is ample. It contains only finitely many points of $\tfrac12\Lambda^*$. The two-ray bound for each such point proves the assertion. Hence, along any sequence of distinct negative-cube contractions,

$$
j_i=H\gamma_{E_i}\longrightarrow\infty.
\tag{8}
$$

## Square-zero lemma for every type-III divisor

**Lemma.** Fix a nonzero real nef class $\alpha$ such that

$$
\alpha^2=0,\qquad \operatorname{rank}q_\alpha\le2.
\tag{9}
$$

There are at most three primitive type-III contractions, allowing nonnormal exceptional divisors, with $HE^2>0$.

**Proof.** Every such divisor has $K_E:=-E^3>0$ by (6), and its two factors satisfy (4). The notation $K_E$ in this proof is a positive number, not a surface canonical class. Both factors are in the Mori cone, so

$$
0=E\alpha^2=\tfrac12 f_E(\alpha)\gamma_E(\alpha)
$$

has nonnegative factors. They cannot both vanish. Indeed, $q_H$ is Lorentzian, $E$ is a positive vector in the component containing $H$, and $\alpha$ is a nonzero null vector in the closure of that component. Here $H^2E>0$, $HE^2>0$, and $H^2\alpha>0$ fix the component. Therefore $q_H(E,\alpha)>0$, whereas vanishing of both factors would make that mixed pairing zero by (4).

Partition the contractions into two cases:

$$
\begin{array}{ll}
\mathrm{A}:& f_E(\alpha)=0,\quad\gamma_E(\alpha)>0,\\
\mathrm{B}:& \gamma_E(\alpha)=0,\quad f_E(\alpha)>0.
\end{array}
$$

In case A,

$$
q_\alpha(E,-)=\frac{\gamma_E(\alpha)}4f_E.
$$

All these contracted rays lie in the fixed space $\operatorname{im}q_\alpha$, of dimension at most two. Its intersection with the Mori cone has at most two extremal rays, so case A contributes at most two contractions.

In case B, $q_\alpha$ has at most one positive eigenvalue because it is a limit of the Lorentzian forms $q_{\alpha+\varepsilon H}$. Since $q_\alpha(H,H)=H^2\alpha>0$ and its rank is at most two, the form on the quotient by its radical has signature $(1,1)$ or $(1,0)$. Moreover,

$$
q_\alpha(E,E)=\frac{K_E f_E(\alpha)}4>0,
\qquad
q_\alpha(H,E)=\frac{f_E(\alpha)\gamma_E(H)}4>0.
$$

Thus case-B classes are positive vectors in the same component, and the reverse Cauchy inequality applies to them.

Suppose $E_i\ne E_j$ are two case-B divisors. Write

$$
a=f_i(E_j),\quad b=f_j(E_i),\quad
u=\gamma_i(E_j),\quad v=\gamma_j(E_i),\quad
K_i=-E_i^3,\quad K_j=-E_j^3.
$$

One has $a,b\ge0$. To include nonnormal divisors explicitly, a distinct prime divisor meets $E_i$ in a proper subset of dimension at most one. Only finitely many fibres can have a component contained in that subset: such a component would be a vertical irreducible component of the fixed intersection. Hence no component of a general whole fibre is contained in $E_j$, and its intersection with the effective Cartier divisor $E_j$ is nonnegative. The same argument applies with $i,j$ exchanged.

Symmetry and the reverse Cauchy inequality give

$$
q_\alpha(E_i,E_j)=\frac{f_i(\alpha)u}{4}
=\frac{f_j(\alpha)v}{4}>0,
\qquad uv\ge K_iK_j.
\tag{10}
$$

In particular $u,v>0$. Computing $E_i^2E_j$ and $E_j^2E_i$ from the two factorizations gives

$$
K_i a=2u+2bv,\qquad K_j b=2v+2au.
\tag{11}
$$

These identities force $a,b>0$. Multiplication yields

$$
K_iK_jab=4(u+bv)(v+au)>4abuv,
$$

contradicting (10). There is therefore at most one case-B divisor. For a fixed negative-cube divisor, the two factors of its rank-two quadratic form are independent, and only the factor $f$ is negative on $E$; the normalization $f(E)=-2$ determines it uniquely. Such a divisor supports at most one contracted ruling ray. Case B contributes at most one contraction, proving the lemma. $\square$

This is the proof of [the normal square-zero lemma](nef-square-zero-contraction-finiteness.md) with its normality-dependent factor input replaced by (2)–(5). Pairwise effectivity remains essential.

## Uniform nef correction after finite discard

[Uehara, Lemma 1.6, p. 8](https://arxiv.org/pdf/math/0312498#page=8) gives, for all but finitely many primitive type-III contractions on the fixed $X$,

$$
\overline{\operatorname{NE}}(X)
=\overline{\operatorname{NE}}(X)_{E\ge0}
+\mathbf R_{\ge0}[f_E].
\tag{T}
$$

Its proof uses the two-dimensional ambient curve cone, the finiteness of the exceptional contraction-incidence cases, and a surface-section argument for a common small ray. It precedes and does not use the semismoothness-based proof of Lemma 1.7. For an ample integral $H$, one has $Hf_E\ge1$ and $Ef_E=-2$. Thus (T) gives

$$
E+2H\text{ is nef}
\tag{N}
$$

on this tail: it is nonnegative on the $E$-nonnegative part and on the displayed fibre ray. No uniform log-canonical threshold or universal $E+4H$ assertion is needed for the accumulation argument.

## Accumulation and contradiction

Suppose that infinitely many contractions in $\mathcal F$ satisfy (1), and choose distinct exceptional divisors $E_i$, after discarding the finitely many exceptions to (N). This is possible since a fixed divisor of negative cube has at most one type-III ruling ray, as just shown. Put

$$
m_i=H^2E_i,\qquad s_i=HE_i^2>0,\qquad k_i=E_i^3<0.
$$

The nef correction (N) and compactness of the nef slice $H^2D=1$ imply that bounded $m_i$ permits only finitely many integral numerical classes. A fixed numerical exceptional class cannot be represented by two distinct exceptional prime divisors: intersection with a general fibre would be both negative by numerical equality and nonnegative by effectivity. Thus $m_i\to\infty$. After passing to a subsequence,

$$
\frac{E_i+2H}{m_i+2H^3}\longrightarrow\alpha,
\qquad
\frac{E_i}{m_i}\longrightarrow\alpha,
\qquad
\alpha\text{ nef},\quad H^2\alpha=1.
\tag{12}
$$

Hypothesis (G) supplies the required bound

$$
\frac{-k_i}{m_i}=O(1).
\tag{13}
$$

The unrestricted verification appears below through the complete numerical bridge. Uehara's fixed-model bound for the semismooth conic model is not being applied to a vertically nonnormal divisor. No strictly positive lower bound for the Chern functional is used.

By the bounded-factor result, $j_i\to\infty$. Equation (6) now gives

$$
0<\frac{s_i}{m_i^2}
=\frac{-k_i}{2j_i m_i}-\frac{j_i}{2m_i^2}
\le\frac{-k_i}{2j_i m_i}
\longrightarrow0.
\tag{14}
$$

Consequently $H\alpha^2=0$. Since $\alpha$ is nef, the class $\alpha^2$ belongs to the closed Mori cone; an ample divisor is positive on every nonzero class of that cone. Hence $\alpha^2=0$. Every $q_{E_i/m_i}$ has rank two, and closedness of the rank-at-most-two condition gives $\operatorname{rank}q_\alpha\le2$.

We have obtained one fixed nonzero nef class satisfying (9). The square-zero lemma allows at most three of the contractions in our infinite sequence, a contradiction. This proves the theorem.

## Verifying the growth condition

Compactness of the pseudoeffective slice $H^2D=1$ gives $C_0\ge0$ with $|c_2(X)D|\le C_0H^2D$ for every pseudoeffective $D$. The [complete numerical bridge](complete-type-iii-numerical-bridge.md#fixed-source-cube-growth) combines the full vertical conductor estimate and horizontal gluing theorem to give

$$
(-E^3)_+\le\left(\frac{13}{2}C_0+18\right)H^2E
$$

for every primitive type-III divisor. This proves (G) in the full scope of the theorem. The following stronger comparisons for particular geometric classes remain useful, but are not required for this unrestricted verification.

Normal conic divisors, the full semismooth double-cover model, and the exact marked-germ model satisfy the comparison

$$
-E^3\le2c_2(X)E.
\tag{15}
$$

For a normal conic divisor, put $g=g(C)$ and let $N\ge0$ be the weighted singular-fibre charge. The [normal formula](smooth-cubic-type-iii-finiteness.md#geometric-input) gives

$$
E^3=8(1-g)-N,\qquad c_2(X)E=4(g-1)+2N,
\qquad 2c_2(X)E+E^3=3N\ge0.
\tag{16}
$$

For the full semismooth double-cover model, the [specified formula](nonnormal-type-iii-budget.md#geometric-setup) instead gives

$$
2c_2(X)E+E^3=9g'-12g+3\ge0.
\tag{17}
$$

For $g=0$ the right side is at least three; for $g\ge1$, Hurwitz gives $g'\ge2g-1$, so it is at least $6g-6$.

Finally, in the exact marked-germ setup, write $b$ for the number of marked Brown–Wemyss germs and $N\ge0$ for the other normal-conic charge. The [conductor calculation](ce6-singular-centre-conductor-charge.md#a-conditional-compact-charge) gives

$$
E^3=8(1-g)-N-17b,\qquad c_2(X)E=4(g-1)+2N+10b,
\qquad 2c_2(X)E+E^3=3(N+b)\ge0.
\tag{18}
$$

This last case requires those exact analytic germs and the stated normal-conic geometry elsewhere, not merely a cE label or Kollár length three.

On the tail (N), compactness of the normalized nef slice bounds the linear functional $c_2(X)E/(H^2E)$ above by a constant depending on $X,H$. Equation (15) therefore gives a separate proof of (G) for these geometric classes whenever $E^3<0$. The finitely many omitted divisors can be included by increasing the constant. The unrestricted vertical case uses the complete bridge's coefficient $\frac{13}{2}$ and additive term instead; (15) is not asserted for that whole class.

## Scope

The theorem controls the positive Hodge sign for all primitive type-III contractions on the fixed smooth source. The sign $HE^2\le0$ requires the separate [Chern-sector](chern-sector-contraction-finiteness.md) or [infinite-family fibration](infinite-contraction-fibration.md) argument. The theorem gives neither an explicit count nor a uniform bound over different threefolds, and it does not establish normality or smoothability.

Its proof uses actual exceptional prime divisors, the contraction pullback, and their covering fibre cycles. An arbitrary collection of integral vectors satisfying the individual cubic and factor identities would not have the pairwise-effectivity input (11). No conclusion about the unrestricted Hodge-number boundedness question is asserted here.
