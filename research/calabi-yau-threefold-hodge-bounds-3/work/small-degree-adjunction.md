# Small degree and the role of the global minimum

Date: 2026-11-01. Status: a classical adjunction normalization and a general obstruction to replacing global minimization by degree or local extraction conditions; new deductions await separate mathematical review. No unrestricted Hodge bound or counterexample is obtained.

The bound $M^3\le26$ from [adjoint-cube.md](adjoint-cube.md) does not become a sectional-genus bound by adding bounded $\Delta$-genus, a finite reduced base locus, or nefness of $K_T+2M$. A general construction inside every fixed smooth strict projective CY threefold birational class has all those properties, with $M^3=1$ and $\Delta(T,M)=1$, but arbitrarily large $K_TM^2$. It also rules out a uniform birational multiple of the unmodified nef divisor on these nonminimal models. The missing global minimizing property of $\gamma$ is essential.

## The exact adjunction normalization

Let $T$ be smooth projective and birational to a strict CY threefold, and let $M$ be integral nef-big. Write

$$
a=M^3,\qquad b=K_TM^2,\qquad
g(T,M)=1+a+\frac b2,\qquad
\Delta(T,M)=3+a-h^0(T,M).
$$

[Fujita, *Remarks on quasi-polarized varieties*, Nagoya Math. J. 115 (1989), Theorem 4.2 and proof 4.7, pp.115–117](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/59E13A65017AA877FC23E13E72824E21/S0027763000001562a.pdf/remarks-on-quasi-polarized-varieties.pdf#page=11) produces a birationally equivalent quasi-polarized pair $(T_0,M_0)$ with $\mathbf Q$-factorial terminal singularities such that $K_{T_0}+2M_0$ is nef, unless the pair has $\Delta=0$ or is a scroll over a curve. The equivalence is the strong one in Definition 4.1: on a common birational model the pullbacks of the line bundles coincide. Its proof uses polarization-null contractions and flips.

The exceptional alternatives do not occur here. A scroll over a curve is uniruled. Fujita's $\Delta=0$ theorem gives a morphism to a variety of minimal degree, which is rational over $\mathbf C$; see the same paper, Theorem 1.1 and Remark 1.6. Both contradict $\kappa(T)=0$. Consequently this application supplies

$$
\boxed{K_{T_0}+2M_0\text{ nef},\qquad M_0\text{ an integral nef-big line bundle}.}
\tag{1}
$$

The common-pullback property preserves $a$, $h^0(M)$ and the sectional genus; the last assertion is Fujita's Lemma 1.8. It therefore preserves $b$ and $2a+b$ as well. Smoothness is not preserved, and no uniform Cartier index of $K_{T_0}$ or count of these operations is asserted.

This is a valid change of model, but does not bound $b$. The following construction already has (1) on a smooth model.

## A cube-one net in every fixed CY birational class

**Proposition.** Fix a smooth strict projective CY threefold $X$ and a very ample Cartier divisor $H$. For every positive integer $m$, put $A=mH$ and $N=A^3$. There is a smooth projective $T_m$ birational to $X$ and an integral nef-big divisor $M_m$ with

$$
\boxed{
M_m^3=1,\qquad h^0(T_m,M_m)=3,\qquad
\operatorname{Bs}|M_m|=\{p\}\text{ as a reduced scheme},
}
\tag{2}
$$

and

$$
\boxed{
K_{T_m}M_m^2=2(N-1),\qquad
g(T_m,M_m)=N+1,\qquad
\Delta(T_m,M_m)=1.
}
\tag{3}
$$

Moreover $K_{T_m}+2M_m$ is nef and semiample, and

$$
\boxed{R(T_m,K_{T_m}+M_m)=R(X,A),\qquad
\operatorname{vol}(K_{T_m}+M_m)=N.}
\tag{4}
$$

**Proof.** Choose three general sections $s_1,s_2,s_3$ of $A$. Their common zero scheme $Z$ is a transverse complete intersection of $N$ distinct points. Fix one point $p\in Z$, put $Z'=Z\setminus\{p\}$, and let

$$
\pi:T_m=\operatorname{Bl}_{Z'}X\longrightarrow X,
\qquad E=\sum_{q\in Z'}E_q,
\qquad M_m=\pi^*A-E.
$$

The transformed three sections have no common zero over the blown-up points: locally they generate the maximal ideal, and their restrictions generate $\mathcal O_{E_q}(1)$. Their only common zero is the untouched reduced point $p$. This finite-base subsystem already proves that $M_m$ is nef. For any integral curve, choose one of its sections not vanishing identically on that curve; its effective divisor has nonnegative intersection with the curve. The point-blowup formula gives

$$
M_m^3=A^3-(N-1)=1,
$$

so nefness implies bigness.

The three sections are the entire complete system. The Koszul resolution, twisted by $A$, is

$$
0\longrightarrow\mathcal O_X(-2A)
\longrightarrow\mathcal O_X(-A)^{\oplus3}
\longrightarrow\mathcal O_X^{\oplus3}
\longrightarrow I_Z(A)\longrightarrow0.
$$

Kodaira vanishing and Serre duality, using $K_X\simeq\mathcal O_X$, give $H^1(X,-kA)=H^2(X,-kA)=0$ for $k>0$. Splitting the resolution therefore gives $h^0(X,I_Z(A))=3$.

Cayley–Bacharach gives $H^0(X,I_{Z'}(A))=H^0(X,I_Z(A))$. Precisely, apply [Ein–Lazarsfeld, *Cayley–Bacharach Theorems with Excess Vanishing*, arXiv:1909.08493v2, Theorem 1.2](https://arxiv.org/html/1909.08493v2#S1.Thmthm2) with rank-three bundle $\mathcal E=\mathcal O_X(A)^{\oplus3}$, auxiliary line bundle $2A$, and subset $Z_1=\{p\}$. The evaluation of $2A$ at $p$ is surjective, and $K_X+\det\mathcal E-2A=A$. Thus the theorem's second cokernel is zero. This proves $h^0(T_m,M_m)=3$ and confirms that the full base scheme is exactly the point described in (2).

The canonical divisor from the source volume form is $K_{T_m}=2E$. Since $M_m|_{E_q}=\mathcal O_{\mathbf P^2}(1)$,

$$
K_{T_m}M_m^2=2\sum_{q\in Z'}M_m^2E_q=2(N-1).
$$

Equations (3) follow. Also

$$
K_{T_m}+2M_m=2\pi^*A,
\qquad K_{T_m}+M_m=\pi^*A+E.
$$

The first is generated. For every $q\ge0$, normality of $X$ gives $\pi_*\mathcal O_{T_m}(qE)=\mathcal O_X$. Projection formula identifies the complete adjoint section rings compatibly with multiplication, proving (4). $\square$

This is a construction of polarizations on birational models of one fixed $X$. It does not vary the source Hodge numbers and does not refute their uniform boundedness. Its purpose is to distinguish the global minimum from numerical conditions on an arbitrary candidate.

## A uniform birational multiple is impossible in this scope

The construction has a covering family of smooth curves of high genus and $M_m$-degree one. A general two-dimensional subspace of $\langle s_1,s_2,s_3\rangle$ cuts out a smooth connected complete-intersection curve $C_0$ in $X$. The complete intersections are smooth at $Z$ by the initial transversality and smooth elsewhere by Bertini. Connectedness follows, for example, from the ample complete-intersection sequence and Kodaira vanishing. These curves cover $X$ as the subspace varies.

Its strict transform $C\subset T_m$ is isomorphic to $C_0$. Adjunction on $X$ gives

$$
g(C)=1+A^3=N+1,
\qquad
M_mC=A\cdot A^2-(N-1)=1.
\tag{5}
$$

**Corollary.** If $|qM_m|$ defines a birational map, then

$$
\boxed{N+1\le\frac{(q-1)(q-2)}2,
\qquad
q\ge\left\lceil\frac{3+\sqrt{8N+9}}2\right\rceil.}
\tag{6}
$$

**Proof.** A birational map is an isomorphism on dense open subsets. A general curve in the covering family (5) meets that open set, so the restricted linear series defines a birational map of $C$ to its image. After removing its base divisor, the series has degree at most $q$. A general plane projection of that integral image remains birational and has degree at most $q$. Its arithmetic genus bounds the geometric genus of its normalization, giving the plane genus inequality in (6). A rational or line image would instead force genus zero and cannot occur here. $\square$

Therefore no integer depending only on the fixed cube and $\Delta$-genus makes $|qM|$ birational on all smooth models birational to a strict CY threefold. This failure persists with a single reduced base point and $K_T+2M$ nef. It concerns the nef divisor itself, and does not contradict the inherited uniform birationality theorem for a fixed multiple of the adjoint $K_T+M$.

The distinction agrees with the exact parameter dependence in [Siu, *An effective Matsusaka big theorem*, Ann. Inst. Fourier 43 (1993), Introduction and Theorem 0.1](https://numdam.org/item/10.5802/aif.1378.pdf): even for an ample polarization, the embedding bound retains both the leading and next Hilbert coefficients, hence in dimension three both $M^3$ and $K_TM^2$. That result neither supplies the missing second bound nor applies to an arbitrary nef-big divisor as though it were ample.

## Why the cube-one extraction condition is weak

**Lemma.** Let $M$ be integral nef-big on a smooth projective threefold with $M^3=1$, without assuming $\gamma$-minimality. If $C$ is a smooth curve and

$$
M_w=\pi^*M-wE\qquad(w\in\mathbf Z_{>0})
$$

is nef and big on its blowup, then

$$
MC=0,\qquad\deg N_{C/T}=0,\qquad M_w^3=1.
\tag{7}
$$

**Proof.** Put $d=MC\ge0$ and $n=\deg N_{C/T}$. Nefness on the exceptional surface gives

$$
0\le M_w^2E=2wd-w^2n,
\qquad n\le\frac{2d}{w}.
$$

Thus

$$
0<M_w^3=1-3w^2d+w^3n\le1-w^2d.
$$

All cubes and $d$ are integers, so $d=0$ and $M_w^3=1$. The exact formula then gives $n=0$. $\square$

A point extraction has cube $1-w^3\le0$, so none is nef-big. Consequently the absence of positive-degree smooth-curve or point extractions provides no additional restriction at cube one. The stronger theorem in [adjoint-cube.md](adjoint-cube.md) uses global $\gamma$-minimality to show that any remaining null centre must also be elliptic with $K_TC=0$. The lemma here does not give that genus conclusion.

## What remains for the minimum

For the net models, $2M_m^3+K_{T_m}M_m^2=2A^3$ grows with $m$. They are not claimed to attain $\gamma(X)$. Indeed the unchanged pair $(X,H)$ gives $\gamma(X)\le2H^3$, so the constructed pairs with $m>1$ are explicitly nonminimal.

The global minimizing property, rather than its cube-one local consequences, is therefore the part a general proof must exploit. Possible useful operations include a change of polarization or a simultaneous ideal transformation that decreases the complete invariant. A bound deduced only from $M^3$, $\Delta$, a finite reduced base, nefness of $K+2M$, or the failure of positive-degree smooth-centre extraction would be contradicted by the proposition. This closes that proposed adjunction shortcut while retaining the valid terminal adjoint-nef normalization (1).
