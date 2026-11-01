# A smooth Fano cover containing the unchanged source

Date: 2026-11-01. This batch continues from `165f678`. In the exact reduced genus-one conductor sector, actual multiplication gives simultaneous monic quadratic relations and compatible partial normalizations. When $H$ is ample and $n=h^0(2H)\ge8\Delta+12$, the same source embeds in a globally smooth finite flat $(\mathbf Z/2)^\Delta$-cover of $\mathbf P^{n-1}$, branched in quartics. Its canonical class is $(2\Delta-n)L$, so the ambient variety is Fano. No disjointness, smoothness, or trace compatibility of the individual conductor components is imposed. New deductions await separate mathematical review; the construction has not yet decreased the complete source volume.

## Actual input

Retain the reduced-base, arithmetic-genus-one witness sector of [the exact normalization theorem](even-normalization-geometry.md). Write

$$
R_m=H^0(X,mH),\qquad
B=R^{(2)},\qquad
S=\operatorname{Sym}R_2,\qquad
C=\mathbf C[R_2],\qquad
W=\operatorname{Proj}C,
$$

$$
n=\dim R_2,\qquad
B=C+\sum_{p=1}^{\Delta}Cq_p,\qquad
\deg q_p=2,\qquad
B/C\simeq\bigoplus_{p=1}^{\Delta}(S/I_{\ell_p})(-2).
$$

The grading assigns degree one to source quadratics. The $\ell_p$ are the actual distinct conductor lines. Their full inverse conductor is the reduced union of the embedded genus-one curves $C_p$, each mapping finite flat of degree two to $\ell_p$. On the individual curve,

$$
\bigoplus_{j\ge0}H^0(C_p,2jH)
\simeq\mathbf C[\ell_p]\oplus\mathbf C[\ell_p](-2).
$$

The quotient map is the actual trace-free restriction map. The ring $B$ is Cohen–Macaulay of dimension four and has self-dual minimal $S$-resolution with terminal twist $n$. These are inputs from the preceding batch, not additional assumptions on the unnormalized image.

The ring constructions below permit a singular normal ample model. The smooth ambient theorem assumes that $H$ is ample, so $\operatorname{Proj}B=X$ is the original smooth threefold. In particular, this includes the retained Picard-one source scope.

## Individual squares and cross products

**Theorem.** The primitive degree-two lifts can be changed by actual elements of $C_2$ so that

$$
\boxed{z_p^2=F_p\in C_4\qquad(1\le p\le\Delta).}
$$

For $p\ne q$, there are actual $a_{pq},b_{pq}\in C_2$ and $f_{pq}\in C_4$ such that

$$
\boxed{z_pz_q=f_{pq}+a_{pq}z_p+b_{pq}z_q.}
$$

Each $z_p$ is trace-free on its own conductor double cover. Its restriction to every other conductor curve is invariant, but need not be zero.

**Proof.** The quotient class of $q_p$ has only a $p$th line component. On $C_j$ for $j\ne p$, its restriction is therefore invariant, and so is its square. Thus the class of $q_p^2$ in $(B/C)_4$ has only a $p$th component. On $C_p$, write its restriction as an invariant quadratic plus a trace-free generator. Squaring gives a trace-free coefficient equal to twice that invariant quadratic.

Every quadratic on the single linear line $\ell_p$ lifts to $C_2$, because it lifts to $S_2$. Choose such a lift $a_p$. Then

$$
q_p^2-a_pq_p\in C_4.
$$

Set $z_p=q_p-a_p/2$. Completing the square proves the first assertion, simultaneously for all $p$; each correction changes no quotient class.

The restriction of $z_pz_q$ is invariant on every $C_j$ with $j\notin\{p,q\}$. On $C_p$, its trace-free coefficient is the invariant restriction of $z_q$; on $C_q$ it is the invariant restriction of $z_p$. Lift these two coefficients separately to $C_2$. Subtracting the corresponding multiples of $z_p,z_q$ leaves an element of $C_4$, proving the second assertion. $\square$

Only interpolation on one line at a time was used. The theorem does not assert that all traces glue across the union of intersecting lines, or that a primitive generator can be made zero on all other inverse components. In particular, the quadratic relations do not supply a sign-change action on the source itself.

## Actual partial normalizations

For a subset $J\subset\{1,\ldots,\Delta\}$, define

$$
B_J=C+\sum_{p\in J}Cz_p\subset B.
$$

**Corollary.** Each $B_J$ is an actual finite birational subalgebra of $B$, and

$$
\boxed{B/B_J\simeq\bigoplus_{p\notin J}(S/I_{\ell_p})(-2).}
$$

The schemes $\operatorname{Proj}B_J$ form compatible partial normalizations of the same complete double image, with $B_\varnothing=C$ and $B_{\{1,\ldots,\Delta\}}=B$.

**Proof.** Squares remain in $C+Cz_p$, and cross products remain in $C+Cz_p+Cz_q$, by the theorem. Thus the indicated module is closed under multiplication. Its image in the exact direct-sum quotient $B/C$ is precisely the selected set of line summands, giving the quotient formula. Finiteness follows from the displayed finite set of module generators, and all rings have the same fraction field because they lie between the birational image ring and its normalization. $\square$

These are finite birational model operations on the actual source algebra. They preserve the polarization inherited from $\mathcal O(1)$, and do not by themselves furnish a smaller complete divisor on the source.

## The actual double-image ideal is generated through degree four

Assume $n\ge6$, as in the retained high-volume scope, and put $c=n-4$. Self-duality gives

$$
\beta_{1,j}^{S}(B)=\beta_{c-1,n-j}^{S}(B).
$$

For $j=5$, the right side is the degree-zero Koszul strand. It vanishes because $B_0=\mathbf C$, $B_1=S_1$, and the exterior differential is injective in positive homological degree. For $j>5$, the Koszul weight is negative. Thus all first module relations among $1,z_1,\ldots,z_\Delta$ have total degree at most four, without a Picard-one scroll exclusion.

Choose a basis $u_{p,1},\ldots,u_{p,n-2}$ of the linear ideal of $\ell_p$. The exact quotient decomposition gives actual mixed relations

$$
u_{p,i}z_p=f_{p,i},\qquad f_{p,i}\in S_3,
$$

where a polynomial representative of the scalar image has been chosen. These relations generate the projection of the entire module-relation kernel to the $S(-2)^\Delta$ summand. Subtracting their multiples from a set of degree-at-most-four first relations leaves pure scalar relations of degree at most four; let $I_0$ be the ideal generated by those scalar relations.

**Theorem.** The actual homogeneous ideal of $W$ is

$$
\boxed{
I_W=I_0+
\bigl(u_{p,i}f_{p,j}-u_{p,j}f_{p,i}:p,i,j\bigr).
}
$$

In particular $I_W$ is generated in degrees at most four, and $\mathcal I_W(4)$ is globally generated.

**Proof.** Express a scalar relation $(f,0,\ldots,0)$ using the chosen pure and mixed module relations. For each $p$, its mixed coefficients satisfy a syzygy among the independent linear forms $u_{p,i}$. Their syzygy module is generated by the Koszul relations. Taking the scalar components gives exactly the displayed quartics. Conversely every displayed generator annihilates the unit in $B$, so lies in $I_W$. $\square$

The argument concerns the actual ideal and actual lifted relations. It does not infer a bound for ideal generators solely from a regularity label on the normalization quotient.

## A local embedding-dimension bound from the exact quotient

Now assume $H$ is ample, so the normalization is the smooth $X$. Let $w\in W$ be a closed point on $m$ conductor lines. Complete the local image ring and its finite semilocal normalization, writing them as $A_w$ and $\overline A_w$. The latter is a product of regular local rings of dimension three. The exact quotient gives

$$
0\to A_w\to\overline A_w\to
\bigoplus_{i=1}^{m}\widehat{\mathcal O}_{\ell_i,w}\to0.
$$

**Lemma.** At every such point,

$$
\boxed{\operatorname{embdim}\mathcal O_{W,w}\le7m+8\le7\Delta+8.}
$$

**Proof.** Tensor with the residue field. The unit map remains injective, so

$$
\ell(\overline A_w/\mathfrak m_{A_w}\overline A_w)=m+1.
$$

Multiplicity additivity identifies the multiplicity of $A_w$ with that of the finite normalization module, since the quotient has dimension one. On every regular normalization branch, Lech's inequality gives multiplicity at most $3!$ times the colength. Summing gives

$$
e(A_w)\le6(m+1).
$$

The precise inequality used is [Huneke–Ma–Quy–Smirnov, *Asymptotic Lech's inequality*, Theorem 1.1, arXiv:1907.08344v2](https://arxiv.org/pdf/1907.08344v2): $e(J)\le d!e(R)\ell(R/J)$ for an $\mathfrak m$-primary ideal in a Noetherian local ring. Here every normalization branch is regular, with $d=3$ and $e(R)=1$.

Choose a general superficial linear element $l$ that restricts to a parameter on every conductor line. It is a nonzerodivisor on the image and normalization, and reduction of the exact sequence gives

$$
0\to A_w/lA_w\to\overline A_w/l\overline A_w
\to\mathbf C^m\to0.
$$

The middle module is Cohen–Macaulay of dimension two. Thus

$$
H^1_{\mathfrak m}(A_w/lA_w)\simeq\mathbf C^m,
\qquad H^0_{\mathfrak m}(A_w/lA_w)=0.
$$

Choose a second general superficial nonzerodivisor $v$ on $A_w/lA_w$. Since the maximal ideal kills the displayed first-cohomology module,

$$
H^0_{\mathfrak m}(A_w/(l,v))\simeq\mathbf C^m.
$$

After dividing out this finite-length ideal, the remaining one-dimensional local ring is Cohen–Macaulay and has multiplicity $e(A_w)$. Its embedding dimension is at most its multiplicity: quotient by a general parameter has length equal to the multiplicity and retains at least one fewer independent cotangent direction. Adding back the finite-length ideal increases embedding dimension by at most $m$, and restoring the two parameters increases it by at most two. Therefore

$$
\operatorname{embdim}A_w\le e(A_w)+m+2\le7m+8.
$$

This proves the lemma. $\square$

Outside the conductor, $W$ is isomorphic to the smooth source and has embedding dimension three. The lemma requires no forest or nodality assertion about the conductor configuration, and no Cohen–Macaulay assumption on $W$.

## A globally smooth multiquadratic ambient cover

Choose quartic polynomial lifts $\widetilde F_p\in S_4$ of the actual square relations. For arbitrary

$$
G_p\in H^0(\mathbf P^{n-1},\mathcal I_W(4)),
$$

define

$$
Y_G=\operatorname{Proj}
\frac{S[z_1,\ldots,z_\Delta]}
{(z_p^2-\widetilde F_p-G_p)_{p=1}^{\Delta}},
\qquad\deg z_p=2.
$$

All these schemes contain the unchanged $X$ as a closed subscheme: the perturbations vanish on its actual double image, and the same source algebra satisfies every displayed equation.

The ambient algebra is free over $S$, with the squarefree monomials in the $z_p$ as basis. Consequently $Y_G\to\mathbf P^{n-1}$ is finite flat of degree $2^\Delta$. It avoids the singular weighted-coordinate locus where all weight-one coordinates vanish, since its equations would then force all $z_p$ to vanish as well.

**Theorem.** If

$$
\boxed{n\ge8\Delta+12,}
$$

then a general choice of the quartic perturbations makes $Y_G$ globally smooth. It is connected and Fano, and with $L=\pi^*\mathcal O_{\mathbf P^{n-1}}(1)$ one has

$$
\boxed{
K_{Y_G}=(2\Delta-n)L,\qquad L|_X=2H.
}
$$

**Proof.** At $w\in W$, the space of conormal linear differentials supplied by $\mathcal I_W(4)$ has dimension at least

$$
n-1-\operatorname{embdim}\mathcal O_{W,w}
\ge n-7\Delta-9.
$$

Global generation of $\mathcal I_W(4)$ supplies this entire conormal space independently for every branch equation. Let $J$ be the set of indices with $\widetilde F_p(w)=0$. This set is independent of all perturbations, since they vanish on $W$. For indices outside $J$, the cover Jacobian already has a nonzero independent $dz_p$ entry. For the $|J|$ active equations, rank failure means a nontrivial linear combination of the varying branch gradients is zero. For any fixed projective combination, this imposes the full conormal dimension of linear conditions; varying the combination costs at most $|J|-1$ dimensions. Thus the bad-parameter locus at a fixed $w$ has codimension at least

$$
n-7\Delta-9-|J|+1\ge n-8\Delta-8\ge4.
$$

Incidence over the three-dimensional $W$ therefore cannot dominate the parameter space. For a general tuple, all active branch gradients are independent over every point of $W$. Every point of the multiquadratic cover over the same $w$ has the same set of vanishing root coordinates; changing signs of nonzero roots does not change Jacobian rank. Hence the cover is smooth over all of $W$, not only along its embedded source.

Off $W$, the ideal system $\mathcal I_W(4)$ has no base point. For each subset of the branch equations, their universal common zero scheme over $(\mathbf P^{n-1}\setminus W)$ and the parameter space is smooth: the values of their independent parameter directions supply independent equation differentials. In characteristic zero its generic fiber is smooth, and generic smoothness supplies a dense open set of parameters on which all nonempty intersections for that subset are smooth of the expected codimension. Intersect these finitely many open sets over all branch subsets. The branch divisors then meet transversely off $W$, proving smoothness there as well.

The free squarefree-monomial basis gives

$$
\pi_*\mathcal O_{Y_G}
=\bigoplus_{J\subset\{1,\ldots,\Delta\}}
\mathcal O_{\mathbf P^{n-1}}(-2|J|).
$$

Thus $H^0(Y_G,\mathcal O)=\mathbf C$, so the smooth cover is connected. Adjunction for its degree-four equations in the smooth locus of the weighted ambient gives $K_{Y_G}=(2\Delta-n)L$. The numerical hypothesis makes $n>2\Delta$, so $-K_{Y_G}$ is ample. $\square$

The inherited condition $r-9\Delta\ge2$ already supplies the required room in the nonempty-base case: since $n=V+2r$,

$$
n\ge V+18\Delta+4>8\Delta+12
\qquad(V\ge1,\ \Delta\ge1).
$$

The second inherited inequality $V-\Delta>8\Delta$ is not needed for this ambient theorem. Neither is the genus-zero conductor-configuration conclusion. The essential additional geometric requirement here is that the normalization itself be smooth, supplied by ample $H$ on the original source.

## What the operation supplies

The construction gives the same source inside an explicit smooth Fano variety, with independently adjustable quartic equations, a finite flat ambient map, and an ambient sign-change group. It extends the previous one-generator double-cover construction to the full actual line-conductor inventory, including intersections and singular genus-one witnesses. It also gives a compatible family of finite birational partial normalizations before selecting the smooth ambient representatives.

The sign-change group acts on $Y_G$, and its orbit contains exactly $2^\Delta$ distinct copies of $X$. Indeed, a group element preserving $X$ would induce an automorphism over $W$, but $X\to W$ is birational, so that automorphism would be the identity on the function field. On an affine weight-one chart, changing the sign of any primitive $z_p$ changes a nonzero source function, which contradicts that identity. Thus the source stabilizer is trivial. The construction supplies neither a new degree-two source field nor a quotient of the original CY by this ambient group. It retains the complete polarization $2H$ and its volume $8V$.

There is no automatic positivity conclusion for the twisted source normal bundle. Its rank is $n-4$ and adjunction gives

$$
\det\bigl(N_{X/Y_G}\otimes\mathcal O_X(-2H)\bigr)
=\mathcal O_X\bigl((4-2\Delta)\,2H\bigr).
$$

For $\Delta\ge3$ this determinant is anti-ample, so the twisted normal bundle cannot be nef. Thus smoothness and the Fano property cannot be substituted for the missing normal-bundle or source-deformation argument. A further operation must use the actual mixed cubic relations, the complete source embedding, or its deformations to change the source polarization or produce an independently bounded invariant.
