# An adjoint minimum without a nef endpoint

Date: 2026-10-28. Starting state: 8620a6a. Status: a new attained birational invariant, actual volume-preserving point normalization, and a stronger low-degree alternative; pending separate mathematical review. This supplies a different sufficient route to source Hodge boundedness. It does not claim a smaller admissible pair for the previous invariant $\mu_{\mathrm{adj}}$.

The generation problem cannot be filled uniformly in the original pencil branch: fibre degree one already rules out unscaled generation. Instead, polarized-pair volume theory permits retaining a nef integral divisor while dropping nefness of its adjoint. The resulting minimum has a direct boundedness interpretation and can be used before the unresolved singular endpoint.

## The attained polarized adjoint volume

For a smooth strict projective Calabi–Yau threefold $X$, define
$$
\boxed{
\beta(X)=\min\left\{
\operatorname{vol}_T(K_T+M):
\begin{array}{l}
T\text{ smooth projective and birational to }X,\\
M\text{ integral Cartier, nef and big}
\end{array}
\right\}.}
\tag{1}
$$
Choose $K_T=K_T^\Omega\ge0$ from the transported source volume form. Thus every adjoint in (1) is big, and
$$
\operatorname{vol}_T(K_T+M)\ge M^3\ge1.
\tag{2}
$$

**Attainment.** Birkar's [*Boundedness and volume of generalised pairs*, arXiv:2103.14935v3, Theorem 1.1](https://arxiv.org/pdf/2103.14935v3#page=5) gives DCC for big generalized-lc adjoint volumes when boundary and nef-part coefficients belong to a fixed DCC set, and the nef part is a sum of nef Cartier divisors with those coefficients. Apply it with dimension three, identity nef data on smooth $T$, zero boundary, and the single nef Cartier term $M$ of coefficient one. The relevant coefficient set is $\{0,1\}$.

The set in (1) is nonempty and belongs to this DCC set. It therefore has a least element, attained by an actual smooth model and integral divisor. Neither global generation of $M$ nor nefness of $K_T+M$ is an assumption of the cited theorem.

The invariant is birational by definition. An admissible pair for the old minimum has $M=L-K_T$, so
$$
\boxed{1\le\beta(X)\le\mu_{\mathrm{adj}}(X).}
\tag{3}
$$
No equality or linear reverse comparison is asserted. In particular, a lower value in (1) must not be described as an admissible $\mu_{\mathrm{adj}}$ descent.

## Direct relevance to the Hodge target

By [Birkar–Zhang, *Effectivity of Iitaka fibrations and pluricanonical systems of polarized pairs*, Theorem 1.3](https://www.numdam.org/item/10.1007/s10240-016-0080-x.pdf#page=3), there is a universal positive integer $b_3$ such that
$$
|b_3(K_T+M)|
\quad\text{defines a birational map}
\tag{4}
$$
for every pair in (1). Here the underlying pair $(T,0)$ is smooth, the nef Cartier index is one, and the adjoint is big. The theorem does not require it to be nef.

Resolve this complete system and remove its fixed part. Its generated moving divisor has cube at most
$$
b_3^3\operatorname{vol}_T(K_T+M).
$$
The integral nondegenerate birational image consequently has degree at most this number and ambient dimension at most this number plus two. Therefore
$$
\boxed{\beta(X)\le B\quad\Longrightarrow\quad
\text{the source fields are birationally bounded}.}
\tag{5}
$$
The accepted [bounded smooth representative/Hodge transfer](generic-fibre-support-production.md#boundedness-consequence) then bounds the source Hodge numbers. No assertion is made that all chosen smooth models $T$ have bounded topology.

Thus a uniform upper bound for (1) suffices for the original Hodge problem. Birkar's [Theorem 1.2](https://arxiv.org/pdf/2103.14935v3#page=5) also directly supplies bounded log-smooth birational models for a bounded range of these volumes. The new application is the minimum and its operations below, not a new boundedness theorem.

Conversely, on a birationally bounded collection of these sources, the accepted bounded smooth flop representatives permit bounded ample polarizations, and hence bounded $\beta$. This is an equivalence with birational boundedness, not with the weaker Hodge-bound proposition.

## Secondary normalization and an actual point operation

Among the pairs attaining $\beta(X)$, choose one minimizing the positive integer
$$
a=M^3.
\tag{6}
$$
This secondary minimum is attained independently of whether $\beta$ is integral.

Let $\pi:T'\to T$ be the blowup of a smooth point, with exceptional plane $E$, and set
$$
M'=\pi^*M-E.
\tag{7}
$$
Whenever $\epsilon(M;x)\ge1$ and $a>1$, this is an integral nef-big divisor and
$$
(M')^3=a-1,\qquad
K_{T'}+M'=\pi^*(K_T+M)+E.
\tag{8}
$$
For every positive integer $m$,
$$
\pi_*\mathcal O_{T'}(mE)=\mathcal O_T.
$$
Indeed a rational function with a pole supported only over a codimension-three point extends on the normal target. Projection formula gives an equality of the complete adjoint section rings:
$$
\boxed{
R(T',K_{T'}+M')=R(T,K_T+M).}
\tag{9}
$$
The new pair therefore still attains $\beta$, while its nef cube is smaller. This contradicts (6).

Consequently the normalized minimizer satisfies
$$
\boxed{a>1\quad\Longrightarrow\quad
\epsilon(M;x)<1\text{ at every point }x\in T.}
\tag{10}
$$
No assumption that $x$ avoids the canonical divisor is needed. The positive exceptional term in (8) is retained; its section-ring effect is exactly (9), rather than a formal cubic comparison.

A smooth-curve analogue is also exact. For $\pi:T_C\to T$ the blowup of a smooth curve $C$, let $M_C=\pi^*M-E$. If this actual class is nef-big, then
$$
K_{T_C}+M_C=\pi^*(K_T+M),\qquad
M_C^3=a-3MC+\deg N_{C/T}.
\tag{11}
$$
Secondary minimality therefore requires
$$
3MC+K_TC\le2g(C)-2
\tag{12}
$$
for every curve on which this nef-big extraction is possible. The canonical term has not been dropped.

## A stronger moving-family alternative

Suppose $a\ge27$ and no moving family of prime surfaces has $M^2S\le3$. At a very general point, all relevant prime surfaces then have $M^2S\ge4$. Also every covering family of integral curves has positive $M$-degree, hence degree at least one: write $M\equiv A+F$ with $A$ ample rational and $F\ge0$, and take a general curve outside $F$.

Apply [Ein–Küchle–Lazarsfeld, Theorem 3.1](https://www.math.stonybrook.edu/~roblaz/Reprints/Ein.Kuchle.Laz.LPALB.pdf#page=16) with a countable sequence $\alpha<1$ tending to one. Outside the usual countable union of nondominating low-degree loci, its hypotheses follow from
$$
MC\ge1,\qquad M^2S\ge4,\qquad M^3\ge27.
$$
It gives $\epsilon(M;x)\ge1$ at very general points, contradicting (10). Thus
$$
\boxed{
M^3<27
\quad\text{or}\quad
\exists\text{ a moving prime-surface family with }M^2S\le3.}
\tag{13}
$$

This replaces the old minimum's $729/2/35$ alternative by $27/3$ for the new normalized invariant; no covering degree-zero branch survives.

When $a\ge27$, the [inherited low-degree-family argument](adjoint-low-degree-family.md) applies because $a>d^2$ for $d=M^2S\le3$. Since $q(T)=0$, it gives an actual complete connected pencil $|S|$, with
$$
\boxed{1\le d\le3,\qquad h^0(T,S)=2,\qquad MS^2=0.}
\tag{14}
$$
Every pencil base curve is $M$-null. Freeness of this pencil is not asserted by (14).

## Global nef indecomposability

The new minimum has a model-independent restriction that did not require repairing the old adjoint endpoint.

**Lemma.** On a $\beta$-minimizing smooth model, there is no numerical decomposition
$$
M\equiv P+Q
\tag{15}
$$
with $P$ integral nef-big and $Q$ integral nef, numerically nonzero.

**Proof.** Let $D=K_T+P$, which is big. The positive intersection product satisfies
$$
\langle(D+tQ)^2\rangle Q\ge P^2Q>0
\qquad(0\le t\le1).
$$
The first inequality follows from $K_T+tQ$ being pseudoeffective and from the definition of the positive product. For strict positivity, a decomposition $P\equiv A+F$ with $A$ ample rational and $F\ge0$ gives
$$
P^2Q\ge PAQ\ge A^2Q>0.
$$
By [Boucksom–Favre–Jonsson, Theorem A](https://arxiv.org/pdf/math/0608260#page=2),
$$
\operatorname{vol}(K_T+M)-\operatorname{vol}(K_T+P)
=
3\int_0^1\langle(D+tQ)^2\rangle Q\,dt>0.
\tag{16}
$$
The nef divisor $P$ is therefore a smaller candidate in (1), a contradiction. $\square$

In particular, if $S$ is a nonzero free pencil class and $M-S$ is integral nef-big, then
$$
\operatorname{vol}(K_T+M-S)<\operatorname{vol}(K_T+M).
\tag{17}
$$
No nefness of the smaller adjoint is required. In the situation $MS^2=0$, the same proof gives the concrete decrease at least $3M^2S$.

For the previously propagated $\mu_{\mathrm{adj}}$ pencil, the original smooth model before its first contraction already has this smaller polarized-adjoint candidate. It may be used in the $\beta$ route immediately. The singular-point target, its whole fibre ideal, and unscaled generation are not needed to validate that candidate. At a normalized $\beta$ minimum, this nef-subtraction case is excluded by (16); the remaining first wall is a genuine failure of nefness of the subtracted nef part.

## The unscaled first system is necessarily small

There is also an exact generation conclusion, in the opposite direction to the proposed universal endpoint-generation gate:
$$
\boxed{\dim\phi_{|M|}(T)\le2
\quad\text{at the normalized minimum}.}
\tag{18}
$$
The statement includes the possibility that $|M|$ is empty.

Suppose instead that the complete system has three-dimensional image. Resolve its entire base ideal by $g:W\to T$ and write
$$
g^*M=P+F,\qquad P\text{ generated and big},\quad F\ge0.
$$
Then
$$
K_W+P=g^*(K_T+M)+K_{W/T}-F.
$$
Pushforward of pluricanonical sections gives an injection into the corresponding sections of $K_T+M$, because
$$
g_*\mathcal O_W(mK_{W/T}-mF)
\subseteq g_*\mathcal O_W(mK_{W/T})=\mathcal O_T.
$$
Hence
$$
\operatorname{vol}(K_W+P)\le\beta(X).
\tag{19}
$$
Bigness of $P$ and effectivity of $K_W^\Omega$ make this a valid candidate in (1), so equality holds.

Both $P$ and $g^*M$ are nef-big, and $F$ is effective, so $P^3\le M^3$. The secondary minimum forces equality. Thus $(W,P)$ is itself a normalized minimizer, and it is generated. No assertion about strict cube loss from every base correction is needed.

At a very general point of $W$ where the $P$-map is finite, a hyperplane through the image point bounds the multiplicity of every curve through that point, so $\epsilon(P;x)\ge1$. Apply the point operation to this generated normalized minimizer. Equation (10) forces $P^3=1$. Its map then has degree one onto a degree-one projective threefold, hence makes $W$ rational. This contradicts $\kappa(W)=0$, proving (18).

Thus the new normalization does not hide unscaled generation as an unproved input. It proves that its complete first system cannot be generically finite. Higher multiples may still be birational; (4) concerns the adjoint, not $M$.

## The original fibre-generation test

For clarity, the direct test on the original free-pencil branch is independent of the new normalization. Let $Y$ be its smooth geometric generic surface. The transported volume form gives a nonzero canonical section on $Y$, so it is nonuniruled.

If the complete restriction of $M$ to $Y$ is generated and $M_Y^2=1$, its map would be birational onto a plane, impossible. If $M_Y^2=2$, the birational quadric possibility is likewise impossible. The only remaining possibility is a degree-two map onto a plane, and the complete restricted section space has dimension three.

Over $\mathbf C(\mathbf P^1)$ this is the actual three-dimensional vector space, so its target is a split plane. Consequently it gives
$$
\mathbf C(t,u,v)\subset\mathbf C(X),\qquad
[\mathbf C(X):\mathbf C(t,u,v)]=2.
\tag{20}
$$
The intrinsic quadratic involution yields the inherited bounded quotient sector. No geometric-deck descent or uniruled-to-rational replacement is needed. These facts do not produce generation in degree two or a replacement class in degree one.

## What the new route removes and retains

The new route has three actual ingredients: DCC-attained polarized adjoint volume, an adjoint-ring-preserving point operation that minimizes its nef cube, and direct source boundedness from an upper bound for that volume. It removes the need to finish a smooth globally nef adjoint endpoint merely to use a nef-part subtraction.

It does not produce an absolute upper bound for $\beta$. In (13), small $M^3$ is not a bound for $\operatorname{vol}(K_T+M)$: the canonical contribution can remain uncontrolled. The low-degree pencil in (14) still has an unresolved nef wall. The first-system restriction (18) makes clear why a universal unscaled-generation assertion would be false at this normalization.

The [fixed-codimension obstruction](third-system-descent.md#a-minimum-requires-growing-source-codimension) remains in force because $\beta\le\mu_{\mathrm{adj}}$. Any candidate retaining a codimension-$k$ three-dimensional source subsystem still has adjoint volume at least $V/6-k-3$. No fixed-order conductor system is promoted here to a high-volume global-minimum competitor.

The weighted null-fibre repair remains valid in its accepted scope. No old theorem is revised. This note supplies a different global reduction of the Hodge target, and isolates its new residual: bounded nef cube with uncontrolled canonical volume, or a degree-at-most-three moving surface pencil whose integral nef subtraction is unavailable.
