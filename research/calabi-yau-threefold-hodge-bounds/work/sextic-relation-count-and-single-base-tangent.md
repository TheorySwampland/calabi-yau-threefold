# Sextic relation count and a single-base tangent class

Date: 2026-10-23. Status: new exact relation count and full-cone generation statement, pending separate mathematical review. Residual linear general position eliminates a linear annihilator in the mixed Artin reduction. Gorenstein duality then counts the sextic equations exactly in terms of the finite base length. When that length is one, a weight-minus-five tangent class which is zero on every relation of degree at most five is a linear multiple of a weight-minus-six class. No corresponding generation statement for larger base length is asserted.

## Result

Retain the Calabi–Yau, birational finite-base, residual linear general position, and exact cubic quotient hypotheses of [birational finite-base quadratic freeness](birational-finite-base-quadratic-freeness.md#the-exact-cubic-quotient). Write

$$
R=\bigoplus_{n\ge0}H^0(Y,nA),\qquad
r=\dim R_1,\qquad a=r-3,\qquad
\beta=\operatorname{length}B>0.
$$

Assume additionally that

$$
a\ge2,\qquad d=\operatorname{length}\Gamma\ge2a-1,
\tag{1}
$$

where $\Gamma\subset\mathbf P^{a-1}$ is the residual reduced section of three general linear sections. Then the number of minimal sextic equations in a minimal weighted polynomial presentation of $R$ is

$$
\boxed{\beta_{1,6}(R)=\frac{\beta(\beta+1)}2.}
\tag{2}
$$

Here the first subscript denotes the first Tor group of the ring over its polynomial presentation, so counts equations rather than their syzygies. The section ring is generated in degrees at most three and its equations in degrees at most six by the existing [generation and Koszul cancellation result](finite-base-cone-high-weight-koszul-cancellation.md#passage-to-the-actual-cone).

For such a minimal presentation $R=P/I$, define the subspace

$$
K_{-5}=
\left\{\varphi\in T_R^1(-5):
\varphi(I_{\le5})=0\right\}.
\tag{3}
$$

There are no ambient derivations in this weight, so the displayed conormal values are unambiguous. If $\beta=1$, then

$$
\boxed{K_{-5}=R_1\,T_R^1(-6).}
\tag{4}
$$

In particular, in this case $T_R^1(-6)=0$ implies that every nonzero weight-minus-five class takes a nonzero constant value on some quintic relation. This is a statement about the full section ring and all its syzygies, not a lifting assertion from the base scheme.

## The linear annihilator vanishes

Choose three general linear parameters and a quadratic parameter $\eta$ nonvanishing on their finite complete intersection $Z=Z_{\mathrm{base}}\sqcup\Gamma$. Set

$$
Q=R/(s_1,s_2,s_3,\eta).
\tag{5}
$$

The ring $Q$ is Artin Gorenstein with socle degree five. With the restriction notation of the quadratic-freeness argument, one has $Q_1=F_1$ and $Q_2=F_2/\mathbf C\eta$. Evaluation identifies $F_1$ with the full space of linear forms on $\mathbf P^{a-1}$ restricted to $\Gamma$.

Suppose $v\in Q_1$ annihilates $Q_1$. If $v\ne0$, the condition means

$$
vF_1\subseteq\mathbf C\eta\quad\text{inside }F_2.
\tag{6}
$$

Linear general position implies that the nonzero linear form $v$ vanishes at at most $a-1$ points of $\Gamma$. By (1), its nonvanishing locus therefore contains at least $a$ points. Evaluation of $F_1$ on any chosen $a$ such points is an isomorphism. Multiplication by the nonzero values of $v$ preserves its rank, so the restriction of $vF_1$ to those points has dimension $a\ge2$. This contradicts (6). Consequently

$$
\boxed{(\operatorname{ann}_Q Q_1)_1=0.}
\tag{7}
$$

No assumption about the reducedness or local ideal of $B$ enters this argument.

## The top equation count

The following calculation applies to any connected Artin Gorenstein algebra $Q$ with socle degree five, generated in degrees at most three, with $\dim Q_1\ge2$ and (7). Use minimal generators $x_i,y_j,z_k$ of weights one, two, and three. Let $c$ be the number of the $z_k$, and put

$$
U=(\operatorname{ann}_Q Q_1)_2.
$$

The socle pairing identifies

$$
\boxed{U\simeq\bigl(Q_3/(Q_1Q_2)\bigr)^*.}
\tag{8}
$$

Indeed, the annihilator of $Q_1Q_2\subset Q_3$ under $Q_2\otimes Q_3\to Q_5$ consists precisely of the $u\in Q_2$ with $uQ_1=0$. Thus $\dim U=c$, and pairing with the minimal cubics $z_k$ is perfect.

Dualize the weighted variable Koszul complex using the socle trace and the exterior pairing, as in the [dual Koszul description](socle-five-high-syzygy-barrier.md#dual-koszul-description). The dual of its first homology in internal degree six consists of arrays

$$
b_{x_i}\in Q_0,\qquad b_{y_j}\in Q_1,\qquad b_{z_k}\in Q_2,
\tag{9}
$$

satisfying

$$
v b_w-w b_v=0
\quad\text{for every pair of generator variables }v,w.
\tag{10}
$$

There are no boundaries in this strand, since their coefficient space would be $Q_{-1}=0$. The equations for two independent linear generators force every scalar $b_{x_i}$ to be zero. The equations for a linear and a quadratic generator then force $b_{y_j}=0$ by (7). The equations for a linear and a cubic generator say exactly that $b_{z_k}\in U$.

One also has $UQ_2=0$: every element of $UQ_2\subset Q_4$ annihilates $Q_1$, and the pairing $Q_4\otimes Q_1\to Q_5$ is perfect. Hence the equations in (10) for a quadratic and a cubic generator are automatic. The only remaining equations are

$$
z_i b_{z_j}=z_j b_{z_i}\quad\text{in }Q_5.
\tag{11}
$$

Through the perfect pairing (8), these say that the $c\times c$ coefficient matrix is symmetric. Therefore

$$
\boxed{\beta_{1,6}(Q)=\dim\operatorname{Sym}^2\mathbf C^c
=\frac{c(c+1)}2.}
\tag{12}
$$

In the geometric setting, the exact cubic quotient identifies $c=\beta$. Passing from $R$ to $Q$ adds a regular parameter sequence of degrees $(1,1,1,2)$. Tensoring a minimal polynomial resolution of $R$ with its parameter Koszul complex gives a minimal resolution of $Q$ over that same polynomial ring; its new first Tor summands have only degrees one and two. Eliminating the three linear parameter variables and the quadratic parameter variable likewise removes only those summands. The quadratic elimination is legitimate because $\eta$ is nonzero on $B$, whereas every product of linear sections vanishes there, so $\eta$ is an indecomposable quadratic generator. It follows that $\beta_{1,6}(R)=\beta_{1,6}(Q)$, proving (2).

## One sextic and all its syzygies

Assume $\beta=1$. By (2), choose minimal homogeneous generators $F_1,\ldots,F_m,F$ of $I$, where every $F_i$ has degree at most five and $F$ is the unique sextic. A class $\varphi\in K_{-5}$ has the form

$$
\varphi(F_i)=0,\qquad \varphi(F)=\ell\in R_1.
\tag{13}
$$

If $\ell=0$, the class is zero. Otherwise consider any polynomial syzygy

$$
aF+\sum_i a_iF_i=0.
$$

Compatibility of $\varphi$ with that syzygy gives $\overline a\,\ell=0$ in $R$. Since $R$ is a domain and $\ell\ne0$, one has $\overline a=0$. This holds for every syzygy, so the assignment

$$
\psi(F)=1,\qquad\psi(F_i)=0
\tag{14}
$$

is itself a well-defined degree-minus-six conormal homomorphism. It yields a class $\psi\in T_R^1(-6)$, and (13) gives $\varphi=\ell\psi$. Conversely every linear multiple of a degree-minus-six class vanishes on the relations of degree at most five. This proves (4).

## Scope

The relation count holds for arbitrary positive base length under (1), and requires no square-zero condition on the local base ideal. The generation conclusion uses that the count is exactly one when $\beta=1$. For $\beta\ge2$, a linear-valued homomorphism on the several sextic equations need not have a common linear factor; dividing its values by a single section is then unavailable. A proof in that range must use additional global compatibility of the cubic module or its syzygies.

The note does not assert nonvanishing of either tangent weight. It supplies the missing generation statement in the single-base case, so an independently proved weight-minus-six vanishing excludes a weight-minus-five class supported only on sextic equations there.

For the canonical ample model of a smooth strict Calabi–Yau threefold, impose also the Chern ceiling $c_2(X)H\le2H^3+24$. The [cyclotomic restriction](highest-cone-weight-cyclotomic-restriction.md) then gives $T_R^1(-6)=0$ and excludes every weight-minus-five class with a nonzero constant value on a quintic relation. Under the hypotheses of this note and $\beta=1$, equation (4) eliminates the remaining sextic-supported part as well. Consequently $T_R^1(-5)=0$, and the full tangent cutoff improves to $T_R^1(-m)=0$ for every $m\ge5$ in this single-base branch. Weight minus four still has its primary quadratic obstruction; no nonzero direction in that weight is supplied here.

The [later geometric generation theorem](square-zero-base-sextic-tangent-generation.md) proves (4) for arbitrary $\beta$ when its local parameter defect is at most one. It uses reduction by varying general linear parameters to force all actual sextic values to share a single linear factor, followed by the domain argument above. This includes square-zero parameter bases and all curvilinear bases on smooth or cDV points; it does not assert the generation identity for every noncurvilinear base. The [quintic relation calculation](quintic-relation-count-from-residual-position.md) gives the additional exact count $\beta_{1,5}(R)=\beta(\delta_2-1)$ under its stated $a\ge3$ hypothesis.
