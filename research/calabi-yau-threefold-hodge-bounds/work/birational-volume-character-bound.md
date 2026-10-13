# Birational volume character and terminal Riemann–Roch

Date: 2026-10-14. Status: new deduction and application of classical threefold index methods, pending independent review.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, let $G\subset\operatorname{Bir}(X)$ be finite, and write

\[
g^*\Omega=\chi(g)\Omega,\qquad m=|\operatorname{im}\chi|.
\]

If the invariant field $\mathbf C(X)^G$ has a nonuniruled projective model, then

\[
\boxed{m\in\{1,2,3,4,5,6,8,10,12\}.}
\tag{1}
\]

Consequently, the original $X$ is in a uniformly Hodge-bounded class whenever it admits an actual finite birational group whose volume-character order lies outside (1). This follows from the [finite birational uniruled-quotient theorem](birational-quotient-regularization.md). For finite fundamental group that theorem also bounds the group and fundamental-group orders; its rank-one application bounds the primitive ample cube and second-Chern pairing.

This extends the [regular-action character criterion](volume-character-quotient-bound.md). The proof uses a terminal model and orbifold Riemann–Roch, without requiring a smooth equivariant minimal model or a global smoothing of its singularities. It gives no Hodge bound for the orders in (1).

## Regularization and the canonical cover

Use [finite birational quotient regularization](birational-quotient-regularization.md#a-terminal-model-with-regular-action) to obtain a projective terminal Gorenstein threefold $W$ with $K_W\sim0$, a faithful regular $G$ action, and a smooth small crepant resolution $Z\to W$, where $Z$ is related to $X$ by flops. In particular

\[
H^1(W,\mathcal O_W)=H^2(W,\mathcal O_W)=0,
\tag{2}
\]

and its volume character is $\chi$. The resolution $Z$ need not carry a regular $G$ action.

Put $Y_0=W/G$. In the nonuniruled case, [Kollár–Larsen, Theorem 10](https://math.nyu.edu/~tschinke/.manin/final/kollar/kollar.pdf#page=5) says that $Y_0$ is canonical and $W\to Y_0$ is étale in codimension one. The form $\Omega^{\otimes m}$ descends to a trivialization of $\mathcal O_{Y_0}(mK_{Y_0})$. Conversely, a trivialization of $rK_{Y_0}$ pulls back to a nonzero constant multiple of $\Omega^{\otimes r}$, which is invariant only if $m\mid r$. Thus the exact global canonical index of $Y_0$ is $m$.

Take a projective crepant $\mathbf Q$-factorial terminalization $f:Y\to Y_0$. The existence of this three-dimensional crepant partial resolution is also the reduction used in [Reid, §10.2(3), printed pp. 411–412](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf#page=34). Its global canonical index remains $m$: crepant pullback gives one divisibility, and pushing a principal pluricanonical divisor down gives the other.

Assume $m>1$, and let

\[
\pi:U=\operatorname{Spec}_Y\left(\bigoplus_{j=0}^{m-1}\mathcal O_Y(-jK_Y)\right)\longrightarrow Y
\tag{3}
\]

be the global canonical cover, with multiplication fixed by a trivialization of $mK_Y$. It is connected because $m$ is the exact global index. It is finite and étale in codimension one; terminality ascends under this cover, and $K_U\sim0$ is Cartier.

Let $H=\ker\chi$. The cover (3) has function field $\mathbf C(W)^H$. Indeed, the canonical cover of $Y_0$ is the quotient $W/H$: its group $G/H$ has faithful volume character of order $m$, and the preceding index computation identifies the corresponding cyclic field extension. Taking the normalized base change to $Y$ gives (3).

The variety $W/H$ is canonical. It is nonuniruled, since an uniruled $W/H$ would have uniruled finite quotient $Y_0$; hence the same Kollár–Larsen theorem applies. Exactness of finite-group invariants gives

\[
H^i(W/H,\mathcal O_{W/H})=H^i(W,\mathcal O_W)^H=0
\qquad(i=1,2).
\]

Both $U$ and $W/H$ have rational singularities and are birational, so comparison through a common smooth resolution gives

\[
H^1(U,\mathcal O_U)=H^2(U,\mathcal O_U)=0.
\tag{4}
\]

Thus every canonical reflexive power on $Y$, being a summand of $\pi_*\mathcal O_U$, has vanishing first and second cohomology.

## Euler characteristic detects the global index

Since $K_Y$ is numerically trivial, a canonical power can have a nonzero section only when it is trivial. To see this, an effective nonzero divisor has positive intersection with the square of an ample divisor, whereas $jK_Y$ has intersection zero. Consequently

\[
h^0\bigl(Y,\mathcal O_Y(jK_Y)\bigr)=\boldsymbol1_{m\mid j}.
\]

Serre duality gives $h^3(\mathcal O_Y(jK_Y))=\boldsymbol1_{m\mid(1-j)}$. Together with (4), this yields the exact formula

\[
\chi\bigl(Y,\mathcal O_Y(jK_Y)\bigr)
=\boldsymbol1_{m\mid j}-\boldsymbol1_{m\mid(1-j)}.
\tag{5}
\]

In particular $\chi(\mathcal O_Y)=1$. The cohomology assertion is essential: an arbitrary torsion-canonical threefold need not satisfy (5).

Let $\{r_\alpha\}$ be the indices, counted with multiplicity, of the nontrivial cyclic entries in the Reid basket for $K_Y$. [Reid, Theorem 10.2 and Corollary 10.3(4), printed pp. 411–413](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid3.pdf#page=34) give

\[
\boxed{\sum_\alpha\left(r_\alpha-\frac1{r_\alpha}\right)=24.}
\tag{6}
\]

Here $K_Y\cdot c_2(Y)=0$ because $K_Y$ is numerically trivial. The basket is an additive local Riemann–Roch device. Its entries need not be the actual analytic singularities of $Y$, and (6) assumes no global $\mathbf Q$-smoothing.

For $D=jK_Y$, the polynomial intersection terms in Reid's Riemann–Roch formula vanish. Each local correction depends periodically on $j$ modulo its basket index. If

\[
t=\operatorname{lcm}_\alpha r_\alpha,
\]

every correction for $tK_Y$ is zero, just as it is for $\mathcal O_Y$. Hence

\[
\chi\bigl(Y,\mathcal O_Y(tK_Y)\bigr)=\chi(\mathcal O_Y)=1.
\]

Equation (5) forces $m\mid t$. This proves the needed divisibility without identifying the basket index with the global canonical index or assuming a point with full cyclic stabilizer.

## Exact basket arithmetic

Each summand in (6) is at least $3/2$, and $r-1/r>24$ for $r\ge25$. Thus the basket has at most sixteen entries, all with $2\le r\le24$. The exact rational enumeration in [pure-quotient-basket.py](pure-quotient-basket.py), using its function `enumerate_baskets` before the smooth fixed-point filters, gives all eleven possibilities below. Superscripts denote multiplicities.

| $t$ | Basket index multiset |
| --- | --- |
| $2$ | $2^{16}$ |
| $3$ | $3^9$ |
| $4$ | $2^6,4^4$; $2,4^6$; $2^{11},4^2$ |
| $5$ | $5^5$ |
| $6$ | $2^5,3^4,6$ |
| $8$ | $2^3,4,8^2$ |
| $10$ | $2^3,5^2,10$ |
| $12$ | $2^2,3^2,4,12$; $3^4,4^2,6$ |

This is an exhaustive necessary list: the recursive enumeration subtracts every permitted nonnegative multiple of $r-1/r$ in increasing $r$, so it neither omits nor duplicates a multiset. The set of positive divisors of the displayed $t$ values is exactly the set in (1). Since $m\mid t$, (1) follows. In particular $120K_Y\sim0$ and $120K_{Y_0}\sim0$.

Unlike the smooth purely nonsymplectic calculation, this argument does not discard the three additional multisets using smooth fixed-point counts. It also puts no bound on Gorenstein terminal singularities, which contribute no index entry.

## Attribution and remaining obstruction

The terminal threefold index method is classical. [Oguiso, *A remark on the global indices of $\mathbf Q$-Calabi–Yau 3-folds*, introduction, printed p. 1](https://archive.mpim-bonn.mpg.de/id/eprint/3638/1/preprint_1993_22.pdf#page=3), records Morrison's 1986 universal divisibility bound $120$ for singular terminal $\mathbf Q$-Calabi–Yau threefolds. The original paper is [Morrison, *A remark on Kawamata's paper “On the plurigenera of minimal algebraic 3-folds with $K\equiv0$”*](https://doi.org/10.1007/BF01459136); its bibliographic record, rather than its full text, was checked here. Reid's Euler-characteristic formulas above were checked directly in the scanned primary source. No general-type plurigenus vanishing formula is used.

The contribution to this exploration is the explicit passage from a finite birational action to the strict canonical cover and the character-order criterion (1). For the remaining orders, neither (6) nor bounded global index controls the invariant middle cohomology, the symplectic kernel, or the Gorenstein singularity contribution. Thus this result enlarges the known bounded symmetry subclass and leaves the universal Hodge-bound proposition unresolved.
