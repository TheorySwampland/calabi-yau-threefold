# Cotangent cohomology obstruction

Date: 2026-10-12.

Status: a focused test of positivity and ample-surface restriction for the remaining numerical-dimension-one case. The calculation rules out one positivity mechanism and identifies an exact surface criterion for another; it does not prove the desired Euler inequality.

## Result

Use the setup of [nef-dimension-one.md](nef-dimension-one.md): $X$ is a smooth simply connected projective Calabi–Yau threefold, and $D$ is a nonsemiample nef Cartier divisor with $\nu(D)=1$. In particular $D^2\equiv0$, $c_2(X)D=0$, and $n(D)=3$.

The attempted positivity argument fails for a numerical reason:

$$
\Omega_X^1(mD)\text{ is not nef for any integer }m.
$$

This remains true after every smooth deformation retaining the numerical-dimension-one hypothesis. Negative Euler characteristic cannot turn these bundles into nef bundles.

There is nevertheless an exact criterion after restriction. Fix a sufficiently ample smooth surface $S\subset X$, put $K=K_S=S|_S$ and $L=D|_S$, and let

$$
\delta_m:H^0\bigl(S,\Omega_S^1(K+mL)\bigr)
\longrightarrow H^1(S,\mathcal O_S(mL))
$$

be the connecting map of the twisted conormal sequence. For all sufficiently large $m$,

$$
H^2(X,\Omega_X^1(mD))=0
$$

holds if and only if both

$$
H^1\bigl(S,\Omega_S^1(K+mL)\bigr)=0
\quad\text{and}\quad
\delta_m\text{ is surjective}.
$$

Nakano positivity of $\Omega_S^1(mL)$ would give the first condition. The second is an additional extension-class condition with a target whose dimension grows at least linearly in $m$. Neither follows here from taking a general surface or a general deformation. If $e(X)<0$, their combined failure has dimension at least $-e(X)/2$.

## Numerical failure of cotangent nefness

Use the quotient convention

$$
\pi:Y=\mathbb P(\Omega_X^1)\longrightarrow X,
\qquad
\xi=c_1(\mathcal O_Y(1)).
$$

The projective-bundle formula gives

$$
\pi_*\xi^2=1,
\qquad
\pi_*\xi^3=0,
\qquad
\pi_*\xi^4=-c_2(X),
\qquad
\int_Y\xi^5=-e(X).
$$

For any real $t$, set $\xi_t=\xi+t\pi^*D$. Since $D^2\equiv0$, every ample divisor $H$ satisfies

$$
\xi_t^4\cdot\pi^*H=-c_2(X)\cdot H<0.
$$

The strict inequality uses $c_2(X)\in\overline{\mathrm{NE}}(X)\setminus\{0\}$, as in [Lazić–Oguiso–Peternell, Proposition 2.1](https://arxiv.org/html/1601.01273#S2). A product of nef divisor classes has nonnegative degree, so $\xi_t$ cannot be nef. Equivalently, for $E_m=\Omega_X^1(mD)$,

$$
\bigl(c_1(E_m)^2-c_2(E_m)\bigr)\cdot H
=-c_2(X)\cdot H<0.
$$

This obstruction does not need nonsemiampleness, $c_2D=0$, or an Euler sign; numerical dimension one already suffices.

The tempting positive top intersection has a different meaning. Under $c_2D=0$,

$$
\xi_m^5=-e(X).
$$

Thus $e(X)<0$ makes this top number positive. If $E_m$ were nef, it would then be big, and [LOP, Lemma 2.11](https://arxiv.org/html/1601.01273#S2.SS3) would give

$$
H^q\bigl(X,E_m\otimes\det E_m\otimes\mathcal O_X((n-4m)D)\bigr)
=H^q(X,\Omega_X^1(nD))=0
$$

for $q\geq1$ and $n\geq4m$. Here $\det E_m=\mathcal O_X(3mD)$. This would contradict the residual Euler equation for large $n$. The negative mixed intersection above proves that the required nefness is impossible. Positive top self-intersection alone does not justify the vanishing theorem or establish bigness.

## Restriction calculation

Choose a very ample divisor $H$ sufficiently positive that

$$
H^i\bigl(X,\Omega_X^1(H+mD)\bigr)=0
\qquad(i>0,\ m\geq0).
$$

This is the uniform nef-twist form of Fujita vanishing; see [Fujino, Theorem 1](https://www.math.kyoto-u.ac.jp/~fujino/fujita-vani3.pdf). Fix a smooth $S\in|H|$ and write

$$
K=H|_S=K_S,
\qquad
L=D|_S,
\qquad
F_m=\Omega_X^1|_S(K+mL),
\qquad
G_m=\Omega_S^1(K+mL).
$$

The restriction sequence

$$
0\longrightarrow\Omega_X^1(mD)
\longrightarrow\Omega_X^1(H+mD)
\longrightarrow F_m\longrightarrow0
$$

gives

$$
H^2(X,\Omega_X^1(mD))\simeq H^1(S,F_m).
$$

For $m\gg0$, $H^3(X,\Omega_X^1(mD))=0$ by the differential-section vanishing and Serre duality in the preceding note. The same sequence then gives $H^2(S,F_m)=0$.

Twisting the conormal sequence by $K+mL$ gives

$$
0\longrightarrow\mathcal O_S(mL)
\longrightarrow F_m
\longrightarrow G_m\longrightarrow0.
$$

Besides $\delta_m$, let

$$
\epsilon_m:H^1(S,G_m)\longrightarrow H^2(S,\mathcal O_S(mL))
$$

be its next connecting map. For sufficiently large $m$, the long exact sequence yields

$$
0\longrightarrow\operatorname{coker}\delta_m
\longrightarrow H^1(S,F_m)
\longrightarrow\ker\epsilon_m\longrightarrow0,
$$

with $\epsilon_m$ surjective and $H^2(S,G_m)=0$.

Set

$$
a=KL=H^2D>0,
\qquad
k=K^2=H^3,
\qquad
c=c_2(X)H>0.
$$

For $m>k/a$, the class $K-mL$ has negative intersection with the ample class $K$. Hence it has no sections, and Serre duality gives

$$
H^2(S,\mathcal O_S(mL))=0.
$$

For $m$ satisfying both this bound and the preceding vanishing threshold,

$$
h^2(X,\Omega_X^1(mD))
=\dim\operatorname{coker}\delta_m+h^1(S,G_m).
$$

Both terms are nonnegative. This proves the criterion in the opening statement. Combining it with

$$
h^2(X,\Omega_X^1(mD))-h^1(X,\Omega_X^1(mD))=-\frac{e(X)}2
$$

shows that, when $e(X)<0$,

$$
\dim\operatorname{coker}\delta_m+h^1(S,G_m)
\geq-\frac{e(X)}2.
$$

## Surface positivity and map rank

Adjunction gives $c_2(S)=k+c$ and

$$
b:=\chi(S,\mathcal O_S)=\frac{2k+c}{12}.
$$

Surface Riemann–Roch yields the exact formulas

$$
\chi(\mathcal O_S(mL))=b-\frac{ma}{2},
$$

$$
\chi(G_m)=\frac{k}{3}-\frac{5c}{6}+2ma,
\qquad
\chi(F_m)=\frac{k}{2}-\frac{3c}{4}+\frac{3ma}{2}.
$$

In particular, once $H^2(\mathcal O_S(mL))=0$,

$$
h^1(\mathcal O_S(mL))
=h^0(\mathcal O_S(mL))-b+\frac{ma}{2}
\geq\frac{ma}{2}-b.
$$

The boundary term cannot be made to vanish for large $m$. A successful restriction argument must prove surjectivity onto it.

An explicit sufficient analytic condition for the other term is that $\Omega_S^1(mL)$ admit a Nakano-positive metric: [Nakano vanishing, stated as Demailly (4.9)](https://www-fourier.ujf-grenoble.fr/~demailly/source_files/pdf/cime1994.pdf) then gives $H^1(S,G_m)=0$. Unlike nefness of the ambient twisted cotangent bundle, this condition is not excluded by the same Segre calculation. In fact

$$
c_1(\Omega_S^1(mL))^2-c_2(\Omega_S^1(mL))=3ma-c.
$$

It does show that $\Omega_S^1$ itself is never nef: at $m=0$ this number is $-c<0$. The change to a positive number for large $m$ is a necessary numerical compatibility, not a proof of positivity.

The connecting map $\delta_m$ is cup product with the conormal extension class

$$
u_S\in\operatorname{Ext}^1(\Omega_S^1,\mathcal O_S(-K))
=H^1(S,T_S(-K)).
$$

Generic nontriviality of $u_S$ does not imply surjectivity of these maps to growing cohomology groups. Semicontinuity only produces the largest rank that occurs in a family; it does not establish that full rank occurs anywhere. A genericity argument would therefore require a new theorem or a fiber on which the required rank and vanishing are actually known.

Nor can Fujita vanishing be reapplied by making $S$ arbitrarily large and assuming that its canonical class meets a uniform threshold for $\Omega_S^1$. The sheaf and the surface both change. Already at $m=0$, the same sequences, $H^1(S,\mathcal O_S)=0$, and the strict Calabi–Yau vanishings give

$$
h^1\bigl(S,\Omega_S^1(K)\bigr)
=h^{2,1}(X)+p_g(S).
$$

Increasing the degree of $S$ does not eliminate this group. For a fixed $S$, eventual vanishing after twists by $mL$ remains an additional issue.

## Limitation of uniform asymptotic vanishing

Even beyond cotangent bundles, a numerical-dimension-one divisor cannot kill all degree-two cohomology after arbitrary fixed coherent twists. Fix an ample divisor $A$. For all sufficiently large $m$,

$$
H^0(X,\mathcal O_X(mD-A))
=H^3(X,\mathcal O_X(mD-A))=0.
$$

The first follows because an effective $mD-A$ would make $D$ big. The second follows by Serre duality: $A-mD$ has negative intersection with a fixed ample complete-intersection curve once $m$ is large.

Riemann–Roch gives

$$
\chi(X,\mathcal O_X(mD-A))
=\frac{mDA^2}{2}-\chi(X,\mathcal O_X(A)).
$$

Consequently

$$
h^2(X,\mathcal O_X(mD-A))
\geq\frac{mDA^2}{2}-\chi(X,\mathcal O_X(A))
\longrightarrow\infty.
$$

A vanishing mechanism for $H^2(\Omega_X^1(mD))$ must therefore use the specific geometry of the cotangent bundle. An argument that only uses nefness and numerical dimension one and purports to kill $H^2$ for every fixed coherent twist cannot work.

The remaining surface mechanism is now explicit: prove positivity strong enough to remove $H^1(S,G_m)$ and prove surjectivity of the conormal connecting maps. The present calculation supplies neither, and does not contradict a hypothetical nonsemiample divisor with $e(X)<0$.
