# Specialization of Galois rational maps from Calabi–Yau threefolds

Date: 2026-10-28. Status: new combination of the cited specialization results, with derivation below, pending separate mathematical review. The result produces favorable field inclusions on special fibers. It does not produce such an inclusion on the very general fiber of an arbitrary deformation class.

## Result

Let $\pi:\mathcal X\to B$ be a smooth projective family over a smooth connected complex curve. Assume every fiber is a connected threefold satisfying

$$
K_{X_b}\simeq\mathcal O_{X_b},\qquad
H^1(X_b,\mathcal O_{X_b})=H^2(X_b,\mathcal O_{X_b})=0,
$$

and assume its fundamental group is finite. This last condition is independent of $b$, by differentiable local triviality of the smooth proper family.

**Theorem.** Suppose the geometric generic fiber admits a dominant rational map

$$
X_{\bar\eta}\dashrightarrow\mathbf P^3_{\bar\eta}
$$

whose function-field extension is Galois of degree $e$. Then every closed fiber admits a Galois dominant rational map

$$
\boxed{X_b\dashrightarrow\mathbf P^3_{\mathbf C}
\quad\text{of degree exactly }e.}
\tag{1}
$$

The group is the same abstract group as the geometric generic Galois group. Equivalently, each fiber has a rational subfield $K_b\subset\mathbf C(X_b)$ for which the extension is Galois of degree $e$. Its normal closure is $\mathbf C(X_b)$ itself, so

$$
\boxed{\kappa\bigl(\operatorname{NormCl}(\mathbf C(X_b)/K_b)\bigr)=0,
\qquad \kappa_{\rm exc}(X_b/K_b)=0.}
\tag{2}
$$

The second equality uses the intrinsic extraction-support comparison from [non-general-type-normal-closure.md](non-general-type-normal-closure.md#comparison-with-the-intrinsic-extraction-support). Thus the favorable condition is reproduced as actual map data on every special fiber; it is not merely a transfer of an already established Hodge bound.

The hypothesis can be phrased using very general fibers instead of the geometric generic fiber, through the standard countable-field argument used in Chen–Stapleton, Lemma 1.3, and Chen–Esser's proof of Theorem 1.2. It cannot be replaced here by the existence of a favorable map on one arbitrary special fiber.

## Primary specialization input

[Chen–Stapleton, *Fano hypersurfaces with arbitrarily large degrees of irrationality*, Theorem 1.1 and Proposition C](https://arxiv.org/pdf/1908.02803) prove two relevant statements. A degree bound for a dominant rational map to a ruled variety survives specialization in a normal projective family over a DVR, with the stated geometric-integrality condition for passage from geometric generic fibers. Their Proposition C upgrades the specialized ruled target to a rational target for smooth families of surfaces with $q=0$, and for **simply connected** $K$-trivial threefolds. The latter fundamental-group hypothesis must be retained when citing that proposition directly.

[Chen–Ji–Stapleton, *Fano hypersurfaces with no finite order birational automorphisms*, Proposition 1.4(5) and Proposition 2.1(3)](https://arxiv.org/pdf/2208.07396) give specialization of birational automorphisms under sustained ruled-modification hypotheses, with preservation of finite order in residue characteristic zero. These imply injectivity on a finite birational group in the smooth nonuniruled situation used below.

[Chen–Esser, *Group actions and irrationality in surface families*, Theorem 1.2](https://arxiv.org/html/2410.18427v1#S1) is a theorem for klt **surface** families. Its proof regularizes the generic finite group action, specializes it, and applies the ruled-specialization theorem to a quotient family. The same quotient-family step works in dimension three; the rationality of its special quotient then needs a separate argument. The finite-fundamental-group argument below supplies that step for the present source class.

## A ruled target of a finite fundamental group source

We first establish the geometric fact needed in (1).

**Lemma.** Let $X$ be a smooth strict projective Calabi–Yau threefold with finite fundamental group. If $X$ admits a generically finite dominant rational map to a ruled threefold $Q$, then $Q$ is rational.

**Proof.** Write $Q\sim_{\rm bir} Z\times\mathbf P^1$ for a smooth projective surface $Z$, and consider its maximal rationally connected quotient $Z\dashrightarrow C$.

If $\dim C=0$, then $Z$ is a rationally connected surface and hence rational, proving the conclusion. If $\dim C=1$, the curve $C$ has positive genus. Dominant pullback of a one-form along a resolution of $X\dashrightarrow C$ contradicts $H^0(X,\Omega_X^1)=0$.

Suppose $\dim C=2$. Then $Z$ is nonuniruled, and $\kappa(Z)\ge0$. Resolve $X\dashrightarrow Z$ and take Stein factorization, followed by resolution of the base, to obtain an algebraic fiber space $W\to Z'$ with general smooth curve fiber $F$, where $W$ is birational to $X$ and $Z'$ is generically finite over $Z$. Since $\kappa(W)=0$, its effective canonical divisor cannot have negative degree on the moving general curve $F$. Thus $g(F)\ge1$. Subadditivity of Kodaira dimension in dimension three, contained in [Birkar's theorem on $C_{n,m}$ for $n\le6$](https://arxiv.org/abs/0806.4413), gives

$$
0=\kappa(W)\ge\kappa(F)+\kappa(Z')\ge\kappa(Z)\ge0.
$$

Therefore $\kappa(Z)=0$. Replace $Z$ by its smooth minimal model. The classification of Kodaira-dimension-zero surfaces supplies a finite étale cover $Z^{\sharp}\to Z$ with a nonzero holomorphic two-form.

Let $\widehat X\to X$ be the finite universal étale cover. It is smooth, projective, simply connected, and has trivial canonical bundle. The [Beauville–Bogomolov decomposition](https://math.univ-cotedazur.fr/~beauvill/pubs/jdg.pdf) in dimension three implies

$$
H^0(\widehat X,\Omega^1_{\widehat X})=
H^0(\widehat X,\Omega^2_{\widehat X})=0:
$$

there is no torus factor because $\widehat X$ is simply connected, and no product with a positive-dimensional one-dimensional factor. Resolve the rational map $\widehat X\dashrightarrow Z$. Its smooth resolution is still simply connected, so the map lifts through $Z^{\sharp}\to Z$. Pullback of the nonzero two-form on $Z^{\sharp}$ is then a nonzero two-form on that resolution, contradicting birational invariance of $H^{2,0}$ and the displayed vanishing. This rules out $\dim C=2$. $\square$

This extends the rational-target step of Chen–Stapleton from simple connectedness to finite fundamental group. It uses no bound for the size of that group. It makes no claim about the degree of irrationality in the infinite-fundamental-group branch.

## Proof of the Galois specialization theorem

Fix a closed point $0\in B$. After a finite base change of the curve, the geometric generic Galois map and its finite group $G$, of order $e$, are defined over the generic field of the base. Such a base change does not change the complex special fiber. We work over the resulting DVR near a point above $0$.

The group acts birationally on the generic fiber and, by closure of its graphs, birationally on the total family over the DVR. The total space of this smooth family has sustained ruled modifications: after every finite DVR base extension it is still smooth over a regular DVR, and exceptional divisors over its regular total space are birationally ruled. The special fiber is nonuniruled because its canonical bundle is trivial.

The specialization theorem of Chen–Ji–Stapleton consequently defines

$$
\operatorname{sp}:G\longrightarrow\operatorname{Bir}(X_0).
$$

Every nonidentity element has finite order invertible in the characteristic-zero DVR. Proposition 2.1(3) preserves that order under specialization. Thus

$$
\boxed{\operatorname{sp}\text{ is injective}.}
\tag{3}
$$

Regularize the finite action by a projective equivariant resolution $\mathcal Y\to\mathcal X$. Let $D_0\subset\mathcal Y_0$ be the strict transform of the original special fiber. It is birational to $X_0$, and the specialized action makes it $G$-invariant. One can also see the invariance because it is the unique special component that is nonuniruled; all exceptional components of this modification of the smooth total space are ruled.

The finite quotient

$$
\mathcal Q=\mathcal Y/G
$$

is normal, proper, and flat over the DVR. Its generic fiber is rational, because its function field is the fixed field of the generic Galois map. Its special fiber has a component $Q_0$ birational to $X_0/G$.

Apply Chen–Stapleton, Theorem 1.1(1), to $\mathcal Q$, using the degree-one rational map from its generic fiber to a rational, and hence ruled, variety. It follows that $Q_0$ is ruled. The faithful specialized action gives a generically finite rational quotient map

$$
X_0\dashrightarrow Q_0
$$

of degree exactly $|G|=e$. The lemma makes $Q_0$ rational. Composing with a birational map $Q_0\dashrightarrow\mathbf P^3$ proves (1), preserving the Galois function-field extension and the group $G$.

The argument can be performed at each closed point. Since a Galois extension is its own normal closure and $\kappa(X_0)=0$, the first equality in (2) follows. The comparison $\kappa_{\rm exc}\le\kappa$ of the normal closure, together with the nonnegative convention for effective extraction support, gives the second equality. $\square$

## Ordinary degree bound without the Galois assumption

The same ruled-target lemma also gives the following extension of Chen–Stapleton's Proposition C:

$$
\boxed{\operatorname{irr}(X_{\bar\eta})\le d
\quad\Longrightarrow\quad
\operatorname{irr}(X_b)\le d\quad\text{for every }b\in B,}
\tag{4}
$$

for the smooth finite-fundamental-group strict Calabi–Yau families above. Apply their Theorem 1.1 to obtain a degree-at-most-$d$ map of $X_b$ to a ruled threefold, and then apply the lemma.

Statement (4) controls the existence of a rational map and its degree. It does not specify its finite normalization, its full extraction divisor, its branch behavior, or the Kodaira dimension of its normal closure. The construction may replace the generic target by a different component of a birationally modified target family. Those data must not be inferred from degree preservation alone.

The Galois theorem supplies the missing normal-closure control in its narrower class because the same finite group remains faithful and the specialized fixed field is rational. In the non-Galois setting, specializing a normal-closure model would require additional control of its special components and their Kodaira dimensions; the cited degree theorem supplies no such assertion.

## Direction and production limit

These results go from geometric generic or very general fibers **to** special fibers. They do not extend a chosen map on one special fiber to neighboring general fibers. In particular, finding a Galois map on a special member of a deformation family does not meet the hypothesis of (1).

A usable production program is therefore to construct a bounded-degree Galois rational map on the geometric generic source of each relevant deformation class. Once that is done, (1) produces compatible favorable subfields, in the existential sense, on every fiber. The theorem gives neither the initial construction nor a uniform degree across different deformation classes.

The Hodge boundedness of a class already known to satisfy the normal-closure criterion can also be transferred through smooth deformation by the inherited movable-volume theorem. That older conclusion is distinct from the present map-production statement and is not counted here as new progress.
