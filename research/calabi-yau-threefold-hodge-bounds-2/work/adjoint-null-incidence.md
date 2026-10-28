# A singular point wall forces attached null incidence

Date: 2026-10-28. Starting state: `b151f8f`. Status: new local-to-global incidence obstruction for the propagated adjoint pencil, with proof below and pending separate mathematical review. It does not audit the earlier point repair or assert automatic generation of the moving divisor.

## Result

Let $T$ be smooth projective and birational to a smooth strict Calabi–Yau threefold. Suppose

$$
M\text{ is integral nef and big},\qquad N=K_T+M\text{ is big},
$$

and the complete system $|S|$ is a connected pencil with no fixed prime divisor. Assume

$$
MS^2=0,
\qquad L:=N+S\text{ has nonnegative degree on every curve not contained in }\operatorname{Bs}|S|.
\tag{1}
$$

The latter is the retained outside-base positivity supplied by the continuation argument; global nefness of $L$ on the propagated base curves is not assumed.

Let $f:T\to Y$ be an actual $N$-negative extremal contraction of type E3, E4, or E5, with exceptional divisor $E$ and image point $p$. Suppose $M$ is trivial on the contracted ray, as in the later point endpoints under consideration.

**Theorem.** There is an integral curve $C\subset T$ such that

$$
\boxed{C\subset\operatorname{Bs}|S|,\qquad C\not\subset E,\qquad
C\cap E\ne\varnothing,\qquad MC=0.}
\tag{2}
$$

In particular,

$$
\boxed{(kM-tE)C=-t(EC)<0\qquad(k>0,\ t>0).}
\tag{3}
$$

Thus every positive exceptional subtraction $kM-tE$ fails nefness, regardless of the multiple $k$. The integral point-repair candidate $M-E$ is already excluded by (3), without a generation hypothesis.

The moving divisor descends as an actual Cartier divisor $M=f^*M_0$. Its point Seshadri constant at $p$ is zero. If any positive multiple of $M_0$ is generated, its morphism has a positive-dimensional fiber through $p$. Consequently this actual endpoint fails both the nef subtraction and the isolated-fiber requirements in [positive-charge-repair.md](positive-charge-repair.md#compatibility-with-the-adjoint-wall).

The attached curve need not be the center of the first E1 blowdown. No sign of $K_TC$ is claimed. The conclusion needs only its zero $M$-degree and its incidence with $E$.

## Positivity of the pencil on the exceptional surface

The local data are those of the smooth-threefold contractions already recorded in [the point repair](positive-charge-repair.md#the-point-endpoint-and-its-exact-class):

| Type | $E$ | $\mathcal O_E(E)$ | $K_T|_E$ |
| --- | --- | --- | --- |
| E3 | $\mathbf P^1\times\mathbf P^1$ | $\mathcal O(-1,-1)$ | $\mathcal O(-1,-1)$ |
| E4 | quadric cone | $\mathcal O_E(-1)$ | $\mathcal O_E(-1)$ |
| E5 | $\mathbf P^2$ | $\mathcal O(-2)$ | $\mathcal O(-1)$ |

Here $\mathcal O_E(1)$ in the quadric cases is the hyperplane bundle. The contraction is the blowup of the reduced point ideal, so $I_p\mathcal O_T=\mathcal O_T(-E)$. In type E5 the target germ is the quotient $\mathbf C^3/\{\pm1\}$. These are the standard local models cited in the preceding note from Clemens–Kollár–Mori, §5.5; their classification is used in its stated scope.

Choose a ruling or line $\ell\subset E$ not contained in the pencil base. Such a choice is possible because a pencil without a fixed prime has base dimension at most one. Since $M\ell=0$ and $N\ell=K_T\ell=-1$, (1) gives

$$
s:=S\ell=L\ell-N\ell\ge1.
\tag{4}
$$

On the smooth quadric both rulings lie on the same extremal ray and have equal canonical degree, so the two restriction degrees agree. Thus

$$
S|_E\simeq
\begin{cases}
\mathcal O(s,s),&\mathrm{E3},\\
\mathcal O_E(s),&\mathrm{E4},\\
\mathcal O_{\mathbf P^2}(s),&\mathrm{E5},
\end{cases}
\qquad s\ge1.
\tag{5}
$$

In particular this restriction is ample. This is the point where the retained outside-base positivity is used; the conclusion is not asserted for arbitrary singular point contractions lacking (1).

## The pushed pencil vanishes at the point

Let $D_0,D_1$ be two distinct members generating the original complete pencil, and push them forward to $D_{0,Y},D_{1,Y}$. They are effective divisors in the same Weil divisor class $S_Y=f_*S$. Their common support has no prime divisor, since any such prime would have a strict transform fixed in the source pencil.

Every pushed member contains $p$. Indeed, if $D_{j,Y}$ avoided $p$, its strict transform would be disjoint from $E$. Near $E$, the effective source member would then have the form $nE$ for some $n\ge0$, and its restriction to $E$ would be $\mathcal O_E(nE)$. This is trivial or negative, contradicting the positive restriction (5).

This argument allows special source members that contain $E$. It does not assume that each individual member is the strict transform of its pushforward.

## Cartier descent and the index-one cover

The Cartier Picard descent in [Mori, *Threefolds whose canonical bundles are not numerically effective*, Theorem 3.2](https://annals.math.princeton.edu/1982/116-1/p04) identifies the Cartier classes pulled back from the contraction target with the kernel of degree on its extremal ray. In E3 or E4, the Cartier divisor $S+sE$ has degree zero on that ray. It therefore descends, and its pushforward is $S_Y$. Thus $S_Y$ is Cartier, not merely rational Cartier.

For E5, the Cartier divisor $2S+sE$ has degree zero on the ray, so the same statement shows that $2S_Y$ is Cartier. On the local index-one cover $\mathbf C^3\to Y$, the reflexive sheaf of $S_Y$ becomes a trivial line bundle with one of the two characters of $\{\pm1\}$. The two pushed sections are therefore represented by regular germs of the same character. By the preceding paragraph both germs vanish at the origin. This includes the Cartier-character case as well as the odd-character case.

Applying the same Cartier descent directly to $M$, whose ray degree is zero, gives an actual Cartier divisor $M_0$ with $M=f^*M_0$. Nefness and bigness descend under this birational pullback.

## A common-zero curve survives outside the exceptional divisor

In E3/E4, trivialize the Cartier sheaf of $S_Y$ near $p$. The two pushed sections give regular functions in the maximal ideal of a three-dimensional local ring. The height theorem gives a common-zero set of dimension at least one through $p$. There is no common divisor component, as noted above, so an actual curve component passes through $p$.

In E5, apply the same argument to the two regular germs on the smooth index-one cover. Their common-zero set has a curve through the origin. It is invariant under the involution because both sections have the same character. Its finite image has dimension one and lies in the common-zero locus of the two pushed sections away from $p$. Equivalently, the completed base ideal downstairs has positive-dimensional support; dimension and faithful flatness give an algebraic curve component through $p$. No algebraization of a separately chosen formal branch is required.

Choose such an integral curve $\Gamma\subset Y$ and let $C$ be its strict transform on $T$. Properness gives $C\cap E\ne\varnothing$, and $C\not\subset E$ because its image is a curve. Away from $E$, both original pencil sections vanish on $C$. The base locus is closed, so $C$ is a source base curve.

Two members of a pencil without fixed prime intersect properly in an effective one-cycle. Every base curve occurs in that cycle with positive multiplicity. Nefness of $M$ and $MS^2=0$ therefore imply $MC=0$. This proves (2). Only the original two pushed sections were used; there is no assertion that the full section space of the singular target has stayed unchanged.

Since $E$ is Cartier and $C$ meets it without being contained in it, $EC$ is a positive integer. Equation (3) follows immediately.

## Consequence for repair and generation

Projection gives $M_0\Gamma=MC=0$, with $p\in\Gamma$. Every generated positive multiple of $M_0$ contracts $\Gamma$, so its fiber through $p$ has positive dimension. In particular the finite-fiber hypothesis cannot follow from generation in this continuation branch.

There is also no point-ideal generation certificate at the same multiple. If $I_p\otimes\mathcal O_Y(kM_0)$ were generated, its pullback would generate $kM-E$, contradicting (3). The obstruction persists for every $k>0$; scaling this polarization does not resolve it.

For disjoint point exceptional divisors, the same conclusion applies to any nonzero positive subtraction supported on them. The attached curve for one selected divisor cannot be contained in another disjoint divisor, so all the other exceptional intersections are nonnegative. Thus adding further negative exceptional terms cannot repair the negative intersection already found in (3).

This does not invalidate the positive-charge repair theorem in its actual isolated-fiber sector. It shows that the retained low-degree pencil forces these particular point walls outside that sector. A successful continuation must alter or contract the attached null curve, change the polarization, or use a repair that accounts for the whole connected null support. The lemma does not produce such an operation or a universal Hodge bound.
