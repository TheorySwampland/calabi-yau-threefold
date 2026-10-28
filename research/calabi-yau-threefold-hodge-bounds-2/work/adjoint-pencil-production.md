# Admissible subtraction from the adjoint pencil

Date: 2026-10-28. Starting state: 54d1800. Status: a new smooth adjoint-reduction operation, its necessary threshold constraint at an attained minimum, and an exact direct-image limitation; pending separate mathematical review. The existing low-degree pencil theorem is used without transferring source atomicity or discarding canonical intersections.

## Result

Let $(T,L)$ be an admissible smooth model birational to a smooth strict projective Calabi–Yau threefold $X$. Thus

$$
K=K_T^\Omega\ge0,\qquad
L\text{ integral nef and big},\qquad
A=L-K_T\text{ integral nef and big}.
$$

Suppose a moving prime surface gives the actual connected pencil of [adjoint-low-degree-family.md](adjoint-low-degree-family.md). Write

$$
a=A^3,\qquad d=A^2S\le35,\qquad \nu=L^3,
\qquad AS^2=0.
$$

In particular $a>1225$ is within the proved pencil range. The results are:

* For every real $t\ge0$,

    $$
    \boxed{\operatorname{vol}(A-tS)\ge a-3td.}
    \tag{1}
    $$

    Thus $A-S$ is big whenever $a>3d$.

* Put $M=A-S$. If $M$ is nef and big and every $M$-null curve has nonnegative canonical degree, there is an actual smooth projective model $T_*$ birational to $T$, carrying integral nef-big divisors

    $$
    L_*=K_{T_*}+M_*,\qquad L_*-K_{T_*}=M_*,
    $$

    with

    $$
    \boxed{L_*^3=\operatorname{vol}(L-S)<L^3.}
    \tag{2}
    $$

    The model change is a finite sequence of contractions of exceptional planes to smooth points. No singular endpoint or Cartier-index correction is needed.

* If $(T,L)$ attains $\mu_{\rm adj}(X)$, then

    $$
    \boxed{\tau_{\rm nef}(A;S):=\sup\{t\ge0:A-tS\text{ is nef}\}\le1.}
    \tag{3}
    $$

    On the other hand, the big threshold satisfies

    $$
    \boxed{\tau_{\rm big}(A;S)\ge\frac a{3d}.}
    \tag{4}
    $$

    If $A-S$ is nef, it must therefore have a null curve $C$ with $K_TC<0$. Such a curve has $AC=SC>0$ and is not a base curve of the pencil.

These statements produce an admissible smaller class under an explicit positivity condition and locate the obstruction when that condition fails. They do not bound $\theta=K_TA^2/A^3$ universally.

## The big subtraction is an actual divisor calculation

Resolve the pencil by $\pi:W\to T$, with fibre class $F$ and exceptional base divisor $B\ge0$:

$$
\pi^*S=F+B,\qquad P=\pi^*A.
$$

Here $P$ is nef and big and $F$ is nef, with $P^3=a$ and $P^2F=d$. The algebraic Morse inequality gives

$$
\operatorname{vol}(P-tF)\ge a-3td.
$$

Moreover,

$$
P-tF=\pi^*(A-tS)+tB.
$$

An effective exceptional addition changes neither the section spaces of a pulled-back rational Cartier divisor nor its volume. For rational $t$, this follows directly from the prime-divisor test on the normal projective $T$ after clearing denominators. Continuity gives the equality for real $t$. Thus

$$
\operatorname{vol}(A-tS)=\operatorname{vol}(P-tF),
$$

proving (1). This uses the exact exceptional term; it does not identify a moving cube on $W$ with the volume of its naive source trace.

For $M=A-S$ big, $N:=K_T+M=L-S$ is big as well, since $K_T$ is effective. Also

$$
\operatorname{vol}(N)<L^3.
\tag{5}
$$

Indeed, a moving prime $S$ has $L^2S>0$ for nef-big $L$. Differentiability of volume at $L$ gives a strictly negative initial derivative in the direction $-S$. Hence $\operatorname{vol}(L-\varepsilon S)<L^3$ for some small $\varepsilon>0$. Monotonicity under subtraction of the effective divisor $(1-\varepsilon)S$ proves (5).

The Morse inequality and volume differentiability used here are the same [Boucksom–Favre–Jonsson inputs](https://arxiv.org/pdf/math/0608260) used in the adjoint-minimum construction.

## Smooth adjoint reduction of a nef candidate

The following lemma is independent of the pencil.

**Lemma.** Let $T$ be smooth projective and nonuniruled, and let $M$ be integral nef and big. Assume $K_T+M$ is big and

$$
MC=0\quad\Longrightarrow\quad K_TC\ge0
\tag{6}
$$

for every integral curve $C$. Then a finite sequence of smooth point blowdowns gives a smooth projective $T_*$ and integral nef-big $M_*$ such that $K_{T_*}+M_*$ is nef and big, with

$$
R(T,K_T+M)=R(T_*,K_{T_*}+M_*).
\tag{7}
$$

**Proof.** If $K_T+M$ is not nef, the cone theorem supplies a negative extremal ray, which is also $K_T$-negative. Its contraction is birational, since a fibre-type $K_T$-negative contraction would make $T$ uniruled.

The classification of contractions from a smooth projective threefold, [Mori, *Threefolds whose canonical bundles are not numerically effective*, Theorem 3.3](https://annals.math.princeton.edu/1982/116-1/p04), has minimal anticanonical ray degree one in every birational case except contraction of a plane with normal bundle $\mathcal O_{\mathbf P^2}(-1)$ to a smooth point, where it is two. By (6), $M$ has positive integral degree on the ray. Negativity of $K_T+M$ therefore forces the smooth-point case and degree one for $M$ on a line in the exceptional plane.

For that blowdown $f:T\to T_1$, with exceptional $E$, there is an integral Cartier divisor $M_1$ such that

$$
M=f^*M_1-E,\qquad
K_T=f^*K_{T_1}+2E.
$$

Consequently

$$
K_T+M=f^*(K_{T_1}+M_1)+E.
\tag{8}
$$

The divisor $M_1$ is nef: for the strict transform $\widetilde C$ of any curve $C\subset T_1$,

$$
M_1C=M\widetilde C+E\widetilde C\ge0.
$$

Also $M_1^3=M^3+1>0$, so it is big. If $M_1C=0$, both terms vanish; in particular $C$ avoids the blown-down point and $K_{T_1}C=K_T\widetilde C\ge0$. Thus condition (6) persists.

Equation (8) identifies all adjoint section spaces, since its added divisor is effective and exceptional. Bigness is preserved. The new model remains smooth, projective and nonuniruled, and its Picard number decreases. Repeating terminates with nef $K_{T_*}+M_*$, proving the lemma. $\square$

Applied to $M=A-S$, the lemma produces the admissible pair in (2). Its cube equals the adjoint volume because the final adjoint is nef. Equation (5) makes the decrease strict.

Condition (6) is essential to this argument. An $M$-null $K_T$-negative ray can lead to a curve contraction or a singular point contraction, so the smooth-point proof cannot simply be repeated across it. The separate model-transport work studies additional hypotheses for those cases.

## The nef threshold at an attained minimum

Suppose now that $(T,L)$ attains $\mu_{\rm adj}(X)$. If $M=A-S$ is nef and big, (2) contradicts minimality unless there is an $M$-null curve with $K_TC<0$. Since $L$ is nef,

$$
MC=0,\ K_TC<0
\quad\Longrightarrow\quad
AC=SC\ge-K_TC>0.
\tag{9}
$$

Every base curve has $A$-degree zero by the preceding pencil theorem. Thus the curve in (9) is outside that base-curve list. It lies in the canonical support because an effective $K_T$ has nonnegative degree on curves not contained in it.

There is a stronger consequence not requiring initial nefness of $A-S$. Suppose $A-tS$ were nef for some $t>1$. Then

$$
M=A-S=\frac1t(A-tS)+\left(1-\frac1t\right)A
$$

would be nef and big. Any $M$-null curve would have zero degree against both nef summands. It would therefore satisfy $AC=SC=0$, and hence

$$
K_TC=LC\ge0.
$$

The lemma would again give a smaller admissible pair. This contradiction proves (3). Equation (4) follows from (1), which is positive whenever $t<a/(3d)$.

The resulting separation between the nef and big thresholds is genuine:

$$
\tau_{\rm nef}(A;S)\le1,\qquad
\tau_{\rm big}(A;S)\ge a/(3d).
\tag{10}
$$

For large $a$ and $d\le35$, the integral candidates $A-rS$ remain big for many positive integers $r$, but they cannot pass the nef and smooth-adjoint-reduction tests above. This is a new constraint on an attained minimum, not a transfer of the source selector's section atomicity.

## What the twisted direct image actually controls

The direct-image approach was also tested with all canonical terms retained. On the graph above put

$$
\mathcal E_n=g_*\mathcal O_W(K_W+nP),\qquad n\ge1,
$$

and retain the exact generic-fibre data

$$
P|_Y^2=d,\qquad P|_YK_Y=k=AK_TS.
$$

Relative Kawamata–Viehweg vanishing eliminates the higher direct images for $n\ge1$. Global vanishing gives $H^1(\mathbf P^1,\mathcal E_n)=0$, so every splitting summand has degree at least $-1$. Surface Riemann–Roch gives

$$
r_n:=\operatorname{rank}\mathcal E_n
=\frac d2n^2+\frac k2n+\chi(\mathcal O_Y).
\tag{11}
$$

Put $x=K_TA^2$ and $z=A(K_T^2+c_2(T))$. Threefold Riemann–Roch and vanishing give

$$
\boxed{
\deg\mathcal E_n=
\frac a6n^3+
\left(\frac x4-\frac d2\right)n^2+
\left(\frac z{12}-\frac k2\right)n
-\chi(\mathcal O_Y).
}
\tag{12}
$$

The available splitting inequality $\deg\mathcal E_n\ge-r_n$ cancels $k$ completely. It becomes only

$$
\frac a6n^3+\frac x4n^2+\frac z{12}n\ge0.
$$

It gives no upper bound for $k$ or $\theta=x/a$. At $n=0$, the strict source cohomology yields

$$
g_*\omega_W\simeq
\mathcal O_{\mathbf P^1}\oplus
\mathcal O_{\mathbf P^1}(-1)^{\oplus(p_g(Y)-1)}.
$$

The unique source canonical section therefore does not bound the rank of this bundle. This is an exact failure of the proposed numerical inference, not an assertion that arbitrary splitting data occur for actual sources.

## Remaining production requirement

The pencil now produces actual big integral candidates $A-rS$, and the smooth adjoint-reduction lemma turns the nef candidate into a strictly smaller admissible pair whenever its null curves are not canonical-negative. At a true minimum, a nef threshold at most one or the canonical-negative null locus must obstruct this operation, while the big threshold can be much larger.

No universal bound for $\theta$, no automatic repair of that null locus, and no closure of the $AC\le2$ branch has been obtained. A successful next step must cross this specific nef obstruction on an admissible smooth model, or supply an upper bound for the twisted direct-image slopes that is absent from (11)–(12).
