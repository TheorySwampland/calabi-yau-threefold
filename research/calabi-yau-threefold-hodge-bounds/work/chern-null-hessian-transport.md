# Hessian nullity under a Chern-null transition

Date: 2026-10-14. Status: new deduction, pending independent review. The statement concerns actual contractions, flops and smoothings. It neither supplies a common supporting class for individually contractible small rays nor asserts that a small target is smoothable.

## Birational rank formula

Let $f:X\to Z$ be a projective birational morphism of normal projective threefolds, with $X$ $\mathbb Q$-factorial. Let $L$ be a nonzero nef rational Cartier class on $Z$ and put $D=f^*L$. Suppose that every exceptional prime $E_i$ satisfies

$$
D|_{E_i}\equiv0.
\tag{1}
$$

Write

$$
n=\rho(X),\quad k=\rho(X)-\rho(Z),\quad
e=\#\{E_i\},\quad
q_D(A,B)=DAB,\quad r=\operatorname{rank}q_D.
$$

The pullback identifies $N^1(Z)_{\mathbf R}$ with a subspace $W\subset V:=N^1(X)_{\mathbf R}$. Let $R=\operatorname{rad}q_D$ and $\kappa=n-r$. For the Hessian form $q_L$ on $Z$, put $r_Z=\operatorname{rank}q_L$ and $\kappa_Z=\rho(Z)-r_Z$.

Then

$$
\boxed{\operatorname{rad}q_L=R\cap W,\qquad
\kappa_Z=\dim(R\cap W)\le\kappa-e,}
\tag{2}
$$

where the first equality uses the pullback identification. In particular,

$$
\boxed{r-(k-e)\le r_Z\le r.}
\tag{3}
$$

If $Z$ is $\mathbb Q$-factorial, then $k=e$ and

$$
\boxed{r_Z=r,\qquad\kappa_Z=\kappa-e.}
\tag{4}
$$

The condition (1) is stronger than being a pullback: a pullback may have positive degree along a curve which is the image of an exceptional surface. For the active Chern-null divisors considered in [chern-null-active-facet.md](chern-null-active-facet.md#chern-localization-on-a-nef-pullback), Chern localization supplies (1). The present theorem retains it explicitly on every model where it is used.

## Lorentz restriction lemma

The form $q_D$ has at most one positive eigenvalue. For a smooth threefold this follows by taking a limit of the ample Hodge-index forms $q_{D+\varepsilon H}$. For a normal projective threefold, pull back to a resolution and restrict the resulting form to the injected Néron–Severi space. It has a positive direction because $DH^2>0$ for an ample $H$ and nonzero nef $D$.

The subspace $W$ also contains a positive direction. If $A$ is ample on $Z$, then $B=f^*A$ is nef and big and

$$
q_D(B,B)=DB^2=LA^2>0.
\tag{5}
$$

Here nonzero nef classes have positive degree against an ample square; this can also be checked after a resolution by the ample Hodge-index theorem.

The following elementary fact is the reason that the usual possible rank loss of twice the codimension improves to once the codimension here. If a symmetric form has exactly one positive eigenvalue and a subspace $W$ contains a positive vector $B$, then

$$
\operatorname{rad}(q|_W)=W\cap\operatorname{rad}q.
\tag{6}
$$

Indeed, the form is negative semidefinite on $B^{\perp_q}$, with radical equal to $\operatorname{rad}q$. If $w\in\operatorname{rad}(q|_W)$, then $q(w,B)=q(w,w)=0$, so this negative-semidefinite equality case places $w$ in the full radical. The reverse inclusion is immediate.

Projection formula identifies $q_L$ with $q_D|_W$, and (6) proves the radical identity in (2).

## Exceptional radical

Put $U=\operatorname{span}\{E_1,\ldots,E_e\}$. Condition (1) gives

$$
U\subset R.
\tag{7}
$$

The exceptional classes are independent modulo $W$. To see this, an exceptional divisor $F=\sum_i a_iE_i$ whose numerical class belongs to $W$ is numerically trivial over $Z$. Both $F$ and $-F$ are relatively nef. Applying the negativity lemma to both signs gives $F=0$, hence every coefficient vanishes. This is the standard negativity-of-contraction statement, for example [Birkar–Cascini–Hacon–McKernan, Lemma 3.6.2](https://www.ams.org/jams/2010-23-02/S0894-0347-09-00649-3/viewer/).

Consequently,

$$
\dim U=e,\qquad U\cap W=0,
\qquad e\le k,
$$

and (7) implies $\dim(R\cap W)\le\kappa-e$. On the other hand, because $W$ has codimension $k$,

$$
\dim(R\cap W)\ge\kappa-k.
$$

Substituting these bounds into

$$
r-r_Z=k-\kappa+\dim(R\cap W)
\tag{8}
$$

proves (3). If $Z$ is $\mathbb Q$-factorial, every rational divisor on $X$ differs from the pullback of its pushforward by an exceptional divisor. Thus $V=W\oplus U$, $k=e$, and (4) follows.

In particular, a primitive divisorial contraction to a $\mathbb Q$-factorial target removes one radical direction and preserves Hessian rank. A small contraction has $e=0$ and can lower Hessian rank by at most its relative Picard number. A non-$\mathbb Q$-factorial target must not be treated as the first case merely because some exceptional divisors are present: its additional rank loss is the term $k-e$.

## Actual small smoothing

Let now $X$ be a smooth strict projective Calabi–Yau threefold and $f:X\to Z$ an actual projective small contraction, of relative Picard number $k$. Suppose a nonzero nef Cartier divisor $D$ annihilates every contracted curve. Assume that $Z$ has a projective smoothing with smooth strict Calabi–Yau general fibre $X_t$.

Then $D$ descends integrally to a line bundle $L$ on $Z$. The integral identity proved in [integral-small-transition.md](integral-small-transition.md#integral-descent), namely

$$
f^*\operatorname{Pic}(Z)
=\{M\in\operatorname{Pic}(X):MC=0
\text{ for every exceptional curve }C\},
\tag{9}
$$

does not use the rank-two assumption of that note's final polarization application. Its proof uses the rational-tree fibres, the integral Leray sequence, rational singularities, and the exponential sequence; hence (9) applies here in arbitrary Picard rank.

After local base change and shrinking, $L$ and a finite basis of $\operatorname{Pic}(Z)$ modulo torsion extend to the smoothing. The specialization map identifies

$$
N^1(X_t)_{\mathbf R}\simeq N^1(Z)_{\mathbf R},\qquad
\rho(X_t)=n-k.
\tag{10}
$$

For clarity, (10) uses the small-transition topology, not a general assertion about smoothings of canonical singularities. The target has isolated cDV hypersurface singularities. Their Milnor fibres have $H^1=H^2=0$ and their links have $H^1=0$. Mayer–Vietoris on the common complement identifies degree-two cohomology of the singular target and smoothing; strict structure-sheaf vanishing identifies it with real divisor classes. The exceptional-curve rank is precisely the lost degree-two rank. See [Rossi, Theorems 4.1 and 4.3, and the proof in §4.1](https://arxiv.org/pdf/1001.0457#page=14).

Flatness and extension preserve every mixed intersection among these line bundles. Under (10), therefore,

$$
q_{D_t}=q_L=q_D|_W,
\qquad W=f^*N^1(Z)_{\mathbf R}.
\tag{11}
$$

Put $r_t=\operatorname{rank}q_{D_t}$ and $\kappa_t=\rho(X_t)-r_t$. Equations (2)–(3), with $e=0$, yield

$$
\boxed{r-k\le r_t\le r,\qquad
\kappa_t\le\kappa.}
\tag{12}
$$

On a common very general smooth fibre, $D_t$ is nef and has the same numerical dimension as $D$. The Hilbert-specialization and mixed-intersection argument is the same as in [chern-null-smoothing-transport.md](chern-null-smoothing-transport.md#extension-and-very-general-nefness): negative-degree curve components cannot dominate the base, and intersection against the extended ample bundle detects the numerical dimension. For a nonbig $D$ this sharpens the first inequality in (12) to

$$
\boxed{\max\{\nu(D),r-k\}\le r_t\le r,\qquad \nu(D)\in\{1,2\}.}
\tag{13}
$$

The numerical-dimension-two lower bound uses the nonsingular $2\times2$ restriction to $\langle D_t,H_t\rangle$; in numerical dimension one, $q_{D_t}(H_t,H_t)>0$ gives rank at least one.

Projection formula, rational singularities and flatness give equality of the Euler polynomials $\chi(X,mD)=\chi(X_t,mD_t)$. Hence $D_t^3=D^3$ and $c_2(X_t)D_t=c_2(X)D$. If every positive power of $D$ has no section, upper semicontinuity preserves that condition on one common very general fibre. Thus Chern-nullity and non-effectivity are retained when present. These facts do not make $D_t$ extremal in the new nef cone or preserve polyhedrality.

## Flop and a minimal radical

For an actual $D$-trivial flop between smooth projective Calabi–Yau threefolds, $D$ descends to the common small target and pulls back nef on both sides. Under the strict-transform identification of divisor spaces,

$$
q_{D'}=q_D,
\qquad r'=r,
\qquad \kappa'=\kappa.
\tag{14}
$$

One can prove the form identity on a common resolution: differences of pulled-back divisors are exceptional over the flopping curves, and the common pullback of $D$ is numerically trivial on those exceptional surfaces. Thus every correction term containing that pullback vanishes. The same descent gives equality of sections and Euler polynomials. No general assertion about a flop of a $D$-positive curve is made; its transform would have negative degree on the flopped ray.

In a chain of actual operations satisfying the stated hypotheses, a $D$-trivial divisorial contraction to a $\mathbb Q$-factorial target decreases $\kappa$ by one, a $D$-trivial smooth flop preserves it, and an actual $D$-null small smoothing cannot increase it. This supplies a finite budget for divisorial rank loss along such a chain, but not for the number of flops or the total rank lost in small smoothings.

Two extremal cases are exact. If $\nu(D)=1$ and $\kappa=1$, then $R=\mathbf R D$. Since $D\in W$, (2) prevents any exceptional prime satisfying (1); a small smoothing has $\kappa_t=1$ and $r_t=r-k$. If $\nu(D)=2$ and $\kappa=0$, the same conclusions hold with $\kappa_t=0$. Thus a minimal radical remains minimal after every available small smoothing, and every rank direction removed there is a nonradical Hessian direction.

## Remaining rank problem

The fixed-face inequalities in [small-ray-null-face-budget.md](small-ray-null-face-budget.md) concern the active small-ray span on a particular model. Equations (12) and (14) preserve or control a different object, the Hessian radical. They do not identify the small-ray span on successive models, and do not give a bound for it in terms of $\kappa$.

In particular, terminalizing a small target restores the original Picard rank, as shown in [small-model-rank.md](small-model-rank.md). A genuine rank decrease needs a smoothing or acceptance of a non-$\mathbb Q$-factorial target, with the separate hypotheses required in each case. This note proves neither a smoothing theorem nor an absolute inequality of the form $\rho\le C+\dim\operatorname{span}(\text{small rays})$.
