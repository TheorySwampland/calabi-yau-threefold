# Canonical intersection and a sectional-genus minimum

Date: 2026-11-01. Status: new deductions from the accepted adjoint-minimum and point-production results; pending independent mathematical review. The unrestricted Hodge bound remains open.

The canonical contribution to the inherited small-cube frontier can be measured by one nonnegative integer. A mixed-intersection estimate bounds the full adjoint volume by that integer. Minimizing the corresponding sectional genus gives a second, elementary attained birational invariant and preserves the small-cube reduction. At its normalized minimum every nef-big extraction along a smooth curve, with any positive integral exceptional weight, has an elliptic centre of zero polarization and canonical degree and preserves both objective values. No uniform upper bound for the invariant is proved here.

## Canonical intersection controls the full volume

Let $X$ belong to the specified strict projective Calabi–Yau threefold class. Let $T$ be a smooth projective threefold birational to $X$, and let $M$ be an integral nef-big Cartier divisor. The source holomorphic volume form determines an effective canonical divisor $K=K_T^\Omega$. Set

$$
a=M^3\in\mathbf Z_{>0},\qquad b=KM^2\in\mathbf Z_{\ge0},\qquad D=K+M.
$$

**Proposition.** Without assuming that $D$ is nef,

$$
\boxed{a\le\operatorname{vol}(D)\le\frac{(a+b)^3}{a^2}.}
\tag{1}
$$

**Proof.** The lower bound follows from $K\ge0$ and nefness of $M$. Given $\varepsilon>0$, Fujita approximation supplies a smooth modification $\mu:W\to T$ and a decomposition

$$
\mu^*D=A+F,\qquad A\text{ nef-big rational},\quad F\ge0,
\qquad A^3>\operatorname{vol}(D)-\varepsilon.
$$

Write $N=\mu^*M$. Since $N$ is nef and $F$ effective,

$$
AN^2\le\mu^*D\,N^2=a+b,\qquad N^3=a.
$$

The Khovanskii–Teissier inequality for the two nef-big classes gives

$$
A^3a^2\le(AN^2)^3\le(a+b)^3.
$$

Let $\varepsilon$ tend to zero. These are the Fujita approximation and mixed-intersection inputs summarized in [Boucksom–Favre–Jonsson, *Differentiability of volumes of divisors and a problem of Teissier*, introduction, pp.3–4](https://arxiv.org/pdf/math/0608260v2). $\square$

In particular,

$$
\boxed{KM^2=0\quad\Longrightarrow\quad\operatorname{vol}(K+M)=M^3.}
\tag{2}
$$

Thus canonical divisors whose total intersection with $M^2$ vanishes cannot increase the adjoint volume. This conclusion does not require a morphism defined by $M$, contraction of those divisors, or semiampleness of $M$ on the nonminimal model $T$.

For an inherited normalized $\beta$-minimizer, $1\le a\le26$, so a bound $b\le C$ gives the safe uniform estimate

$$
\beta(X)\le(26+C)^3.
\tag{3}
$$

The zero-charge case gives the stronger $\beta(X)\le26$. Conversely an unbounded sequence of normalized adjoint volumes must have unbounded $b$, since (1) implies

$$
b\ge a^{2/3}\beta(X)^{1/3}-a.
\tag{4}
$$

If $K=\sum e_iE_i$, then $b=\sum e_iM^2E_i$, with integral $e_i>0$ and $M^2E_i\ge0$. This records weighted positive canonical intersection; it does not bound the number of canonical components with zero intersection.

## An attained sectional-genus invariant

Define the usual sectional-genus expression, whether or not the unscaled linear system has smooth complete-intersection members, by

$$
g(T,M)=1+\frac{(K_T+2M)M^2}{2}=1+a+\frac b2.
$$

The integer $b$ is even. Indeed the threefold Riemann–Roch formula gives

$$
\chi(T,M)+\chi(T,-M)-2\chi(T,\mathcal O_T)=-\frac{KM^2}{2}.
$$

Therefore the following is a positive even integer and its minimum is attained without an appeal to DCC for volumes:

$$
\boxed{
\gamma(X)=\min_{\substack{T\text{ smooth projective birational to }X\\M\text{ integral nef-big}}}
\bigl(2M^3+K_TM^2\bigr)
=2\min_{T,M}g(T,M)-2.
}
\tag{5}
$$

The set is nonempty, and every member is at least two. The definition depends only on the birational class of $X$. For a pair attaining $\gamma$, (1) and $a\ge1$ imply

$$
\boxed{
\beta(X)\le\operatorname{vol}(K+M)
\le\frac{(\gamma(X)-a)^3}{a^2}
\le(\gamma(X)-1)^3.
}
\tag{6}
$$

Here $\beta$ is the accepted [polarized-adjoint minimum](../../calabi-yau-threefold-hodge-bounds-2/work/adjoint-endpoint-generation.md). A universal bound for $\gamma$ would consequently give the required Hodge bound through that input's bounded smooth representative argument. This is a sufficient route to birational boundedness, which is stronger than the original Hodge proposition.

The minimizer in (5) need not minimize $\beta$. No equality between the two objectives, or reverse numerical comparison, is asserted.

There is also an exact interpretation in the first two adjoint section spaces. Birational invariance gives $\chi(T,\mathcal O_T)=0$. Kawamata–Viehweg vanishing and threefold Riemann–Roch therefore give, for every integer $m>0$,

$$
h^0(T,K_T+mM)=\frac a6m^3+\frac b4m^2+
\frac{(K_T^2+c_2(T))M}{12}m.
$$

The unknown linear coefficient cancels in the combination

$$
\boxed{
h^0(T,K_T+2M)-2h^0(T,K_T+M)=a+\frac b2=g(T,M)-1.
}
\tag{6a}
$$

Thus $\gamma/2$ minimizes this exact excess of adjoint sections. The formula does not bound that excess. In the non-effective branch of (9), $H^3(T,M)=0$ as well: an effective $K_T-M$ would make $K_T$ big, contradicting $\kappa(T)=0$. Consequently

$$
\frac b2=h^0(T,K_T+M)+h^1(T,M)-h^2(T,M).
\tag{6b}
$$

The remaining cohomology terms cannot be removed by applying adjoint vanishing to $M$ itself.

## The small-cube frontier survives the new objective

Choose a pair attaining $\gamma(X)$ with least positive cube $a=M^3$. Blow up a smooth point $p$ and put

$$
\pi:T'\longrightarrow T,\qquad M'=\pi^*M-E.
$$

If $\epsilon(M;p)\ge1$ and $a>1$, the new divisor is integral nef-big. The point blowup identities give

$$
a'=a-1,\qquad b'=b+2,\qquad 2a'+b'=2a+b.
\tag{7}
$$

Thus this operation preserves the primary objective (5) and decreases the secondary cube. Consequently

$$
a>1\quad\Longrightarrow\quad\epsilon(M;p)<1
\quad\text{for every }p\in T.
\tag{8}
$$

The accepted [polarized adjoint wall argument](../../calabi-yau-threefold-hodge-bounds-2/work/polarized-adjoint-wall.md) uses precisely this prohibition: if $a\ge27$, the local-positivity alternative yields a moving prime surface of degree at most three; its low-degree pencil and effective residual produce a point with Seshadri constant at least one. The pencil-production part uses $q(T)=0$, nefness and bigness, and $a>d^2$; it does not use a minimal value of the adjoint volume. The same contradiction therefore applies to the minimum (5).

Similarly, the accepted [effectivity point-production lemma](../../calabi-yau-threefold-hodge-bounds-2/work/small-nef-adjoint-volume.md) depends only on an integral effective nef-big $M$, and supplies the forbidden point whenever $a>1$. Hence the new normalization also satisfies

$$
\boxed{
M^3=1\quad\text{or}\quad
2\le M^3\le26,\qquad H^0(T,M)=0.
}
\tag{9}
$$

This transfer imports only the point-production arguments. Other properties of the old cube-first $\beta$-normalization, such as the dimension restriction on its complete first system, are not automatically properties of (5).

The effect of (7) explains why a small nef cube leaves a canonical obstruction: every neutral ordinary-point extraction trades one unit of cube for two units of $KM^2$, preserving sectional genus exactly.

## Nef indecomposability

At a $\gamma$-minimizer there is no numerical decomposition

$$
M\equiv P+Q,
\qquad P\text{ integral nef-big},\quad
Q\text{ integral nef and numerically nonzero}.
\tag{10}
$$

Indeed the change in the objective is

$$
\begin{aligned}
(2M^3+KM^2)-(2P^3+KP^2)
={}&6P^2Q+6PQ^2+2Q^3\\
&+2KPQ+KQ^2>0.
\end{aligned}
$$

Every term is nonnegative because the indicated divisors are nef and $K$ is effective. Strict positivity follows from $P^2Q>0$: write $P\equiv A+F$ with $A$ ample rational and $F\ge0$, and use $P^2Q\ge PAQ\ge A^2Q>0$. The smaller admissible pair $(T,P)$ would contradict (5).

## Smooth-curve extraction at the minimum

Let $C\subset T$ be a smooth integral curve. Write

$$
d=MC,\qquad k=K_TC,\qquad n=\deg N_{C/T}=2g(C)-2-k.
$$

Suppose the actual divisor $M_C=\pi^*M-E$ on $T_C=\operatorname{Bl}_C(T)$ is nef and big. Nefness is a whole-curve condition and is retained as an explicit hypothesis. The standard blowup intersection formulas give

$$
\begin{aligned}
a_C&=a-3d+n,\\
b_C&=b-k+2d-n=b+2d-2g(C)+2,\\
(2a_C+b_C)-(2a+b)&=2g(C)-2-2k-4d.
\end{aligned}
\tag{11}
$$

The curve blowup also preserves the complete adjoint ring because $K_{T_C}+M_C=\pi^*(K_T+M)$, although that fact is not needed to compare the objective (5). Minimality yields

$$
\boxed{2g(C)-2\ge4MC+2K_TC.}
\tag{12}
$$

If equality holds, the secondary cube minimum additionally gives $a_C\ge a$, or $k+d\ge0$ after using (11). For a curve not contained in the canonical support, $k\ge0$. If it also has $d>0$, (12) excludes rational and elliptic centres and requires

$$
g(C)\ge2d+k+1.
\tag{13}
$$

The nefness hypothesis also controls the exceptional surface. Indeed

$$
M_C^2E=2d-n\ge0,
$$

so $n\le2d$. Combining this with (11) gives

$$
0\le(2a_C+b_C)-(2a+b)\le-2d-k.
$$

Thus $k\le-2d$. This already excludes every positive-degree centre outside $\operatorname{Supp}K$, without any genus assumption. The remaining canonical-support possibility can be excluded as well, by using nonuniruledness and the secondary normalization.

**Theorem.** At a $\gamma$-minimizer of smallest cube, let $C\subset T$ be a smooth integral curve and $w\ge1$ an integer. If

$$
M_w=\pi^*M-wE
$$

is nef and big on $\pi:T_C=\operatorname{Bl}_C(T)\to T$, then

$$
\boxed{g(C)=1,\qquad MC=K_TC=\deg N_{C/T}=0.}
\tag{14}
$$

The operation preserves $M^3$ and $2M^3+K_TM^2$.

**Proof.** Direct intersection computation yields

$$
\begin{aligned}
a_w&=a-3w^2d+w^3n,\\
b_w&=b+2wd-w^2(n+k),\\
J_w-J&=(-6w^2+2w)d+(2w^3-w^2)n-w^2k,
\end{aligned}
\tag{15}
$$

where $J=2a+b$. Nefness restricted to $E$ gives

$$
2wd-w^2n=M_w^2E\ge0,\qquad n\le\frac{2d}{w}.
$$

Since $2w^3-w^2>0$, minimality and (15) imply

$$
0\le J_w-J\le-w^2(2d+k),\qquad k\le-2d.
\tag{16}
$$

Adjunction consequently gives

$$
2g(C)-2=k+n\le-2d+\frac{2d}{w}\le0.
$$

It remains to treat rational and elliptic curves.

If $C\simeq\mathbf P^1$, write $N_{C/T}=\mathcal O(u)\oplus\mathcal O(v)$. At least one summand has negative degree. Otherwise $H^1(C,N_{C/T})=0$ and the globally generated normal bundle makes the universal deformation of $C$ cover an open subset of $T$, contradicting nonuniruledness of a variety birational to a Calabi–Yau threefold. The sections of $E=\mathbf P(N_{C/T}^*)$ associated with the two summands have $M_w$-degrees $d-wu$ and $d-wv$. Nefness therefore gives

$$
\max(u,v)\le\frac d w,\qquad
n=u+v\le\frac d w-1.
$$

Substitute $k=-2-n$ into (15). Then

$$
\begin{aligned}
J_w-J
&=(-6w^2+2w)d+2w^3n+2w^2\\
&\le-2w(2w-1)d-2w^2(w-1).
\end{aligned}
$$

This is negative unless $w=1$ and $d=0$. In that last case minimality forces equality and $n=-1$, but then $a_w=a-1$, contrary to the secondary minimum. No rational centre survives.

If $g(C)=1$, then $k=-n$, so (15) and minimality give

$$
\frac{3w-1}{w^2}d\le n\le\frac{2d}{w}.
$$

For $w\ge2$, these inequalities force $d=0$, hence $n=k=0$. For $w=1$, they force $n=2d$; (15) then gives $J_w=J$ and $a_w=a-d$, so the secondary minimum forces $d=0$ once again. This proves (14), and the preservation statements follow from (15). $\square$

The theorem assumes that the weighted extraction actually is nef-big. It does not assert that every smooth curve can be extracted with that property. Its conclusion is stronger than a restriction to low-genus or outside-support centres: every positive-$M$-degree smooth centre is excluded, including one contained in the canonical support.

For comparison, a weight-$w$ ordinary-point extraction has

$$
a_w=a-w^3,\qquad b_w=b+2w^2,\qquad
J_w-J=2w^2(1-w).
$$

Every nef-big point extraction is therefore excluded at this normalization as well: $w=1$ lowers the secondary cube while preserving $J$, and $w\ge2$ strictly lowers $J$.

An alternative retaining the $\beta$ objective is to minimize $2a+b$ among its minimizers and then minimize $a$. Equations (7), (9), and the weight-one case of (14) remain valid for that normalization because the corresponding neutral extractions preserve the complete adjoint ring. The weighted assertions are proved above for the unrestricted minimum (5); its arbitrary weight-$w$ competitors need not preserve $\beta$.

## Remaining step

The inherited frontier now has a precise sufficient canonical parameter: bounded $KM^2$ implies bounded adjoint volume by (1). The independent minimum (5) packages this parameter as an attained even integer and yields the same small-cube frontier. The extraction theorem (14) shows that a descent cannot proceed by another nef-big extraction along a smooth positive-degree curve or a point once this normalization is reached. It still remains to bound that minimum or to find a different operation decreasing it when its sectional genus is large.

The supplied numerical-semiampleness theorem does not remove this step directly. Its Calabi–Yau corollary applies on a klt model with numerically trivial canonical class; the smooth birational model $T$ here usually has $K_T^\Omega>0$. Its general theorem requires the nef divisor to be an adjoint with a nef added part. An arbitrary nef $M$ on $T$, or the cube-zero class obtained from (7) when $a=1$, has not been placed in that scope. Any descent using that theorem must retain the changed nef part and its canonical contribution.

No uniformly bounded canonical intersection or global Hodge bound has been established by this note. The null elliptic centres allowed by (14) do not decrease either objective. A contraction, change of the nef divisor, or extraction of a more general ideal would need separate control of the canonical intersection and the full nef condition.
