# Natural volume inflation through a Calabi–Yau quotient MMP

Date: 2026-10-28. Starting state: f2a94a1. Status: new explicit family and exact scaling threshold, with complete derivation below, pending separate mathematical review. This disproves a uniform volume comparison for the naturally pushed polarization. It does not disprove an existential comparison for the original source minimum.

The [quartic normal-closure construction](ruled-height-repair.md#the-source-transfer-still-required) needs to turn a small canonical volume on a finite cover into a controlled integral class in the original Calabi–Yau field. The following construction shows that a canonical MMP on the quotient, followed by pushforward of its given polarization, cannot provide that comparison solely from bounded group order and a fixed positive log-discrepancy threshold. The quotient and its Calabi–Yau minimal model can both be fixed throughout the family.

## Result

Fix any smooth strict projective Calabi–Yau threefold $X$ and a very ample Cartier divisor $B$, and put $d=B^3$. One may impose finite fundamental group or Picard number one on this fixed source if desired. There is a fixed smooth threefold $W$ with a birational morphism $\pi:W\to X$ such that, for every integer $m\ge3$, there are:

* a smooth projective threefold $Y_m$ with ample canonical divisor;
* a faithful action of $G=\mathbf Z/2$ with $Y_m/G=W$;
* a smooth branch divisor $D_m$ and the $1/2$-lc pair $(W,\Theta_m)$, where $\Theta_m=D_m/2$;
* an ample integral class $L_m\sim_{\mathbf Q}K_W+\Theta_m$.

Here $K_W$ is effective with $\kappa(W)=0$, and

$$
\boxed{
\frac{\operatorname{vol}(K_{Y_m})}{|G|}
=L_m^3=d(15m^2+15m+35),
\qquad
\operatorname{vol}_X(\pi_*L_m)=d(m+3)^3.
}
\tag{1}
$$

Consequently

$$
\boxed{
\frac{\operatorname{vol}_X(\pi_*L_m)}
{\operatorname{vol}(K_{Y_m})/|G|}
=\frac{(m+3)^3}{15m^2+15m+35}
\longrightarrow\infty.
}
\tag{2}
$$

The canonical model of $Y_m$ is $Y_m$ itself. Thus passage to the canonical model of the cover does not alter this example.

There is also an exact failure of a fixed positive scaling threshold:

$$
\boxed{
\inf\{t\ge0:K_W+t\Theta_m\text{ is nef}\}=\frac2m.
}
\tag{3}
$$

For every $t>2/m$, the divisor in (3) is ample. At $t=2/m$, its semiample contraction is precisely $\pi$. Hence no constant $t_0>0$ makes the scaled adjoint nonnef on all of these nonminimal quotients.

## A fixed complete-intersection blowup

Choose three general members of $|B|$ meeting transversely in the reduced zero-dimensional scheme

$$
Z=\{p_1,\ldots,p_d\}.
$$

Let

$$
\pi:W=\operatorname{Bl}_ZX\longrightarrow X,
\qquad E=\sum_{i=1}^dE_i,
\qquad Q=\pi^*B-E.
\tag{4}
$$

Each $E_i$ is a projective plane. The three defining sections generate $\mathcal I_Z(B)$, so their pullbacks generate $Q$. They define a morphism $f:W\to\mathbf P^2$ with $Q=f^*\mathcal O_{\mathbf P^2}(1)$.

More precisely, the surjection from the symmetric algebra of these three generators onto the twisted Rees algebra gives a closed immersion

$$
(\pi,f):W\hookrightarrow X\times\mathbf P^2.
\tag{5}
$$

This follows directly from the [relative-Proj construction of the blowup](https://stacks.math.columbia.edu/tag/01OF): twisting its degree-$j$ term by $jB$ preserves relative Proj, while the three generators give the stated product projective space. Thus, for positive integers $a,b$,

$$
aQ+b\pi^*B
=(\pi,f)^*\bigl(B^{\otimes b}\boxtimes
\mathcal O_{\mathbf P^2}(a)\bigr)
\tag{6}
$$

is very ample. For positive real $a,b$, the same numerical class is ample. This supplies actual ampleness, rather than only positivity on individual curves.

The source volume form gives

$$
K_W=2E,\qquad \kappa(W)=0.
\tag{7}
$$

The intersection identities are

$$
(\pi^*B)^3=d,\qquad E_i^3=1,
\qquad (\pi^*B)^2E_i=(\pi^*B)E_i^2=0,
\qquad E_iE_j=0\quad(i\ne j).
\tag{8}
$$

In particular $Q^3=0$.

## An explicit smooth canonical double cover

Set

$$
H_m=(m+3)B,\qquad
P_m=\pi^*H_m-mE=mQ+3\pi^*B.
\tag{9}
$$

Equation (6) proves that all three integral divisors

$$
\begin{aligned}
P_m&=mQ+3\pi^*B,\\
P_m-K_W&=(m+2)Q+\pi^*B,\\
L_m:=P_m+K_W&=(m-2)Q+5\pi^*B
\end{aligned}
\tag{10}
$$

are very ample when $m\ge3$. In particular, the construction even retains the two nef-big conditions $P_m$ and $P_m-K_W$. It uses the uniform multiple one.

Choose a general smooth $D_m\in|2P_m|$. Such a member exists by [Bertini, Stacks Project Lemma 33.47.3](https://stacks.math.columbia.edu/tag/0FD4), since $2P_m$ is very ample. If $s_m$ is its defining section, the algebra

$$
\mathcal O_W\oplus\mathcal O_W(-P_m),
\qquad z^2=s_m,
\tag{11}
$$

defines a finite flat double cover $q_m:Y_m\to W$. It is smooth along the branch by the local equation $z^2=u$ for a smooth local branch parameter $u$, and étale elsewhere. The nonempty reduced branch also makes the cover connected. This is the degree-two case of the abelian-cover construction in [Pardini, §1, equation (1.3)](https://www.numdam.org/item/ASNSP_1998_4_26_4_719_0.pdf#page=4).

The involution $z\mapsto-z$ has quotient $W$. Adjunction in the total space of the line bundle $\mathcal O_W(P_m)$ gives

$$
K_{Y_m}=q_m^*(K_W+P_m)=q_m^*L_m.
\tag{12}
$$

Indeed the ambient canonical bundle is the pullback of $K_W-P_m$, and the equation in (11) has class $2P_m$. Thus $K_{Y_m}$ is ample. For $\Theta_m=D_m/2$, the pair is log smooth with its sole boundary coefficient $1/2$, so every log discrepancy is at least $1/2$, and

$$
K_W+\Theta_m\sim_{\mathbf Q}L_m.
\tag{13}
$$

All finite-cover, singularity, and positivity hypotheses in the result are therefore present on the actual models.

## The exact volume increase

By (8),

$$
\begin{aligned}
P_m^3
&=d\bigl((m+3)^3-m^3\bigr),\\
L_m^3
&=d\bigl((m+3)^3-(m-2)^3\bigr)\\
&=d(15m^2+15m+35).
\end{aligned}
\tag{14}
$$

Finite pullback in (12) multiplies volume by two. On the other hand,

$$
\pi_*L_m=H_m=(m+3)B.
\tag{15}
$$

This proves (1) and (2). The lost conditions are concrete: sections of $kL_m$ correspond to sections of $kH_m$ vanishing to order at least $k(m-2)$ at every point of $Z$. Pushing the divisor to $X$ discards those conditions. The volume increase occurs with fixed smooth $X$, fixed smooth $W$, fixed group order, and fixed log-discrepancy bound.

The morphism $\pi$ is a sequence of $K_W$-negative point blowdowns. Each exceptional line has $K_W$-degree $-2$, and the exceptional planes are disjoint. Thus (15) is genuinely the pushforward along a canonical MMP ending in the smooth Calabi–Yau $X$, rather than along an unrelated rational map.

## The scaling threshold and its scope

For real $t\ge0$,

$$
K_W+t\Theta_m
\equiv t\pi^*H_m-(tm-2)E
=(tm-2)Q+(3t+2)\pi^*B.
\tag{16}
$$

If $t>2/m$, both coefficients on the right are positive, so (6) makes the class ample. At $t=2/m$ it becomes

$$
K_W+\frac2m\Theta_m
\sim_{\mathbf Q}\frac2m\pi^*H_m,
\tag{17}
$$

which is nef and big and contracts exactly the exceptional planes. If $t<2/m$, its degree on an exceptional line is $tm-2<0$. These three assertions prove (3).

For any fixed $t_0>0$, choosing $m>2/t_0$ therefore makes $K_W+t_0\Theta_m$ ample, even though $W$ is not a minimal Calabi–Yau model. Bounded group order and the $1/2$-lc condition give no positive lower bound for the first scaling value at which the quotient can contract.

The critical scaling itself illustrates the distinction from an existential source-volume bound:

$$
\left(\frac2mH_m\right)^3
=8d\left(1+\frac3m\right)^3\le64d
\quad(m\ge3).
\tag{18}
$$

Moreover, the original source already has the integral very ample class $B$ of volume $d$. Its birational movable-volume minimum $\mu(X)$ is fixed and at most $d$. The classes $H_m$ are nonminimum multiples of $B$.

Consequently this construction does **not** refute

$$
\mu(X)\le C\,
\frac{\operatorname{vol}(K_{Y_{\rm can}})}{|G|},
\tag{19}
$$

nor does it produce unbounded Calabi–Yau Hodge numbers. It refutes the stronger substitute obtained by putting the naturally pushed log polarization in place of $\mu(X)$, and it rules out a uniform positive scaling threshold from the listed quotient hypotheses alone.

The actual quartic construction retains additional normal-closure group action and canonical-section data absent here. A source-transfer theorem may use those data, or select a different integral class after contraction. Either operation needs an argument beyond natural divisor pushforward and the existence of the quotient MMP. The existential comparison (19) remains open in the intended source scope.
