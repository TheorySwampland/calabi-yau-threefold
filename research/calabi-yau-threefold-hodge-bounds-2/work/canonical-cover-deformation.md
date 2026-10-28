# Deforming an actual cubic map to canonical normalization

Date: 2026-10-28. Status: new local production criteria and persistence obstructions, with proofs below, pending separate mathematical review. The criteria concern deformations of the actual map and its normalization over the original smooth source. They do not assert that arbitrary branch perturbations are realizable as cubic normal closures.

For a non-Galois cubic field inclusion $K\subset\mathbf C(X)$, its normal closure is quadratic over $\mathbf C(X)$. The [canonical-normalization theorem](cubic-residual-bound.md#the-cubic-branch-criterion) identifies canonicality of the finite normalization over smooth $X$ with

$$
(X,\tfrac12 B)\text{ klt},
\tag{1}
$$

where $B$ is its reduced branch divisor. When the lower field has a rationally connected model, (1) supplies the previously proved uniform source bound. The question here is whether deformation of the actual cubic map can produce (1).

## Actual family and its branch response

Let $T$ be a smooth irreducible parameter space with distinguished point $0$, and let $\pi:\mathcal X\to T$ be a smooth projective family of strict Calabi–Yau threefolds. Suppose the parameter space carries actual non-Galois degree-three rational maps to rationally connected target fields. Assume their normalizations over the original fibres form the finite flat double-cover family

$$
\mathcal Z=
\operatorname{Spec}_{\mathcal X}
\bigl(\mathcal O_{\mathcal X}\oplus\mathcal N^{-1}\bigr),
\qquad z^2=b,
\qquad b\in H^0(\mathcal X,\mathcal N^{\otimes2}),
\tag{2}
$$

and that each fibre is normal and connected. Its branch divisor $B_t=\operatorname{div}(b_t)$ is reduced. These are hypotheses about an actual component of map incidence; they are not consequences of merely deforming a cubic polynomial on a fixed lower field.

Let

$$
C=\operatorname{Nklt}(X_0,\tfrac12B_0)_{\rm red}.
$$

At every point of $C$, the central branch equation and its fibre differential vanish. The total differential of $b$ therefore gives a canonical map of bundles on the reduced bad locus

$$
\boxed{\mathcal O_C\otimes T_0T
\longrightarrow\mathcal N_0^{\otimes2}|_C.}
\tag{3}
$$

Changing a lift of a base tangent vector by a fibre tangent vector has no effect, since $db_0=0$ on $C$. Changing a line-bundle frame has no effect either, since $b_0=0$ there. This is the actual first-order branch response of the map family along its bad locus.

## Production by moving the bad locus

**Theorem.** If (3) is surjective at every point of $C$, then a dense open set of parameters sufficiently near $0$ has canonical normalizations $Z_t$ over the original $X_t$. The maps still have degree three because they belong to the given actual map family.

If $C$ is empty, the same conclusion is simply openness of the klt condition. The nontrivial assertion is that first-order branch responses generating the line bundle along $C$ force the actual family to leave the non-klt locus.

### Proof

The branch divisor $\mathcal B=(b=0)$ is smooth at every point of $C$. Indeed, the derivative of its defining equation in a parameter direction is nonzero there by (3). Let $U\subset\mathcal X$ be an open neighbourhood of $C$ on which $\mathcal B$ is smooth.

Outside $C$ the central pair is klt. Openness of klt singularities in a smooth family of hypersurface boundaries gives an open subset of $\mathcal X$ containing $X_0\setminus C$ on which the corresponding fibre pairs remain klt. Properness of $\pi$ allows the base to be shrunk so that every possible non-klt point of a nearby fibre lies in $U$.

Generic smoothness applied to the smooth total divisor $\mathcal B\cap U\to T$ gives a dense open subset of $T$ over which its fibres are smooth. Components not dominating $T$ are removed by deleting their proper closed images. The remaining fibres have smooth branch in $U$, hence are klt there with coefficient $1/2$; they are already klt outside $U$. Thus (1) holds globally and the canonical-normalization criterion applies. $\square$

The semicontinuity input can be expressed as lower semicontinuity of the local threshold for a holomorphic family of equations; see [Demailly–Kollár, *Semi-continuity of complex singularity exponents and Kähler–Einstein metrics on Fano orbifolds*, Main Theorem 0.2 and §3](https://www-fourier.univ-grenoble-alpes.fr/~demailly/manuscripts/exponent_rev131113.pdf). The argument uses openness after a good local threshold is known. It does not reverse semicontinuity to assert the existence of a good fibre.

Criterion (3) is weaker than dominance onto the complete space of branch sections. It is a finite-dimensional generation test only along the actual non-klt locus. Its failure does not prove that canonicalization is impossible: a deformation can preserve the branch locus there while improving a higher-order term.

## A second-jet alternative

The next criterion permits the branch divisor to retain double points. Let

$$
\sigma=j^2_{\mathcal X/T}(b)
$$

be the relative second-jet section of $\mathcal N^{\otimes2}$. On a threefold its jet bundle has rank $\binom{5}{3}=10$. Let

$$
\mathcal M_3=V(\sigma),
$$

so $(\mathcal M_3)_t$ consists of points where $B_t$ has multiplicity at least three.

**Proposition.** If

$$
\boxed{\operatorname{rank}(d\sigma)\ge4
\quad\text{at every point of }(\mathcal M_3)_0,}
\tag{4}
$$

then the normalizations $Z_t$ of (2) are canonical for parameters in a dense open neighbourhood of $0$.

### Proof

At a zero of a section of a vector bundle its differential is canonically a map from the tangent space to the bundle fibre. Thus (4) is coordinate independent. The rank condition is open. Properness of $V(\sigma)\to T$ permits shrinking the base so that it holds at all zeros over that neighbourhood.

Write $d=\dim T$. The total source has dimension $d+3$. A Jacobian rank of at least four bounds every local component of $V(\sigma)$ by dimension at most $d-1$. Its proper image in $T$ is therefore a proper closed subset. Outside that image every branch germ has multiplicity at most two.

A reduced hypersurface germ of multiplicity two has a nonzero quadratic term. The holomorphic Morse lemma in one nondegenerate direction puts it in the form

$$
s^2+g(u,v).
$$

Reducedness excludes $g=0$. The Thom–Sebastiani threshold formula gives

$$
\operatorname{lct}(s^2+g)
=\min\{1,\tfrac12+\operatorname{lct}(g)\}>\tfrac12.
\tag{5}
$$

Multiplicity-one germs are smooth. Thus every fibre outside the indicated image satisfies (1). The same threshold argument, including nonisolated singularities, is detailed with its primary reference in [cubic-finite-germ-canonical.md](cubic-finite-germ-canonical.md#the-actual-half-branch-threshold). $\square$

The test uses only the central branch's third-order Taylor data and the second jets of actual first-order branch responses. In local product coordinates, the image of $d\sigma$ is spanned by

$$
\partial_{x_i}(j^2b_0)\quad(1\le i\le3),
\qquad j^2\dot b_\xi\quad(\xi\in T_0T).
\tag{6}
$$

If a change of local product structure alters $\dot b_\xi$ by a fibre derivative of $b_0$, the span in (6) is unchanged. Condition (4) is sufficient, not necessary; it can fail even when another deformation smooths the bad locus.

## Exact criterion for a realized linear branch family

There is a useful multiplier-ideal version when actual maps realize a linear system of branch sections. Fix a smooth projective source $X$, a line bundle $N$, and a nonzero vector subspace

$$
\Lambda\subset H^0(X,N^{\otimes2}).
$$

Let $\mathfrak b_\Lambda$ be its full base ideal. Then for a general member $B\in\mathbf P(\Lambda)$,

$$
\boxed{(X,\tfrac12B)\text{ is klt}
\quad\Longleftrightarrow\quad
\operatorname{lct}_X(\mathfrak b_\Lambda)>\tfrac12.}
\tag{7}
$$

To prove this, take a log resolution $f:Y\to X$ of the ideal, with $\mathfrak b_\Lambda\mathcal O_Y=\mathcal O_Y(-F)$. The pulled-back linear system is $F$ plus a basepoint-free system. A general moving member is smooth and transverse to the resolution divisor. Since its coefficient is $1/2<1$, the klt inequalities are exactly

$$
\tfrac12\operatorname{ord}_E(\mathfrak b_\Lambda)<A_X(E)
$$

for the divisors on that resolution. These are precisely the inequalities in (7). Equivalently, the multiplier ideal of a general half-branch equals $\mathcal J(X,\mathfrak b_\Lambda^{1/2})$. The criterion also makes the general branch reduced: a fixed prime of multiplicity at least two would already violate (7), and Bertini handles the moving part.

Suppose an irreducible actual incidence of degree-three rational maps to rationally connected fields has a branch morphism to $\mathbf P(\Lambda)$ and this morphism is dominant. Then (7) produces actual maps with canonical source normalization whenever its threshold is greater than $1/2$. A surjective differential at one smooth incidence point is a sufficient certificate for that dominance. The degree and field realization are retained because the parameters come from the actual incidence.

The reverse obstruction is equally concrete. If a valuation satisfies

$$
\boxed{\operatorname{ord}_E(\mathfrak b_\Lambda)\ge2A_X(E),}
\tag{8}
$$

every reduced branch member in that system remains non-klt at this valuation. For a smooth fixed centre $C$ of codimension $c$, the special case $\mathfrak b_\Lambda\subseteq I_C^{2c}$ gives (8) for the ordinary blowup. Thus fourth-order common vanishing along a smooth curve, or sixth-order common vanishing at a point, prevents this linear branch family from producing canonical normalization.

Conversely, if the complete local base ideal is $I_C^m$, its threshold is $c/m$. The general branch is half-klt when $m<2c$. One must use the actual ideal or its integral closure, not only the set-theoretic base locus.

For a nonlinear branch image, the threshold of the ideal generated by all its sections gives the persistent-valuation obstruction (8), but the forward implication needs care. A nonlinear image can remain inside the non-klt discriminant with bad centres moving with the parameter, even when no one valuation is common to all members. The actual response criterion (3), the jet criterion (4), or dominance onto a suitable linear system supplies information that this base ideal alone does not contain.

## Where a cubic map actually needs improvement

The companion [finite smooth germ theorem](cubic-finite-germ-canonical.md) proves that the normalization of the original source in a cubic normal closure is automatically canonical wherever the full cubic map is finite between smooth threefolds. Its reduced source branch has multiplicity at most two and the half-branch pair is $1/2$-lc.

Consequently all points of $C$ in (3) lie outside the full finite smooth region. In particular, the response test need not repair branch singularities arising solely from an honest finite smooth cubic germ. It must change the complementary indeterminacy, positive-dimensional-fibre, singular-target, or missing-sheet geometry.

The ordinary cubic discriminant on a lower target is not itself the branch section in (2). If a primitive element satisfies

$$
t^3+a t+b=0,
$$

the quadratic extension over the selected source root is represented by

$$
d=-3t^2-4a,
\qquad \dot d=-6t\dot t-4\dot a.
\tag{9}
$$

The full cubic discriminant differs from $d$ by the square factor $(3t^2+a)^2$. At the nonfinite locus, clearing denominators and removing square factors must be followed in the actual normalization family. Treating all coefficients in (9) as independent branch parameters would change the source or the field realization and is not justified.

## A persistence obstruction on a fixed source

Let the source $X$ be fixed, and let an actual family of rational maps vary its lower fields $K_t\subset\mathbf C(X)$. Suppose the intrinsic mixed-sheet divisors from [big-extraction-geometry.md](big-extraction-geometry.md#setup) are accounted for by finitely many divisors $\mathcal D_i\subset X\times T$, flat with geometrically integral fibres. Their effective sum on each fibre is assumed to have exactly the support of $D_{\rm mix,t}$; support collisions and positive multiplicities are allowed.

Since $\operatorname{Pic}^0(X)=0$, the line-bundle class of that effective sum is constant on connected $T$. Divisors with the same effective support have the same Iitaka dimension. Therefore

$$
\boxed{\kappa(X,D_{\rm mix,t})\text{ is constant}.}
\tag{10}
$$

Canonical normalization is incompatible with the value three. Indeed, if the normal closure has Kodaira dimension at most two, the existing comparison gives $\kappa(D_{\rm mix})\le2$. If it has Kodaira dimension three and its normalization over the original $X$ is canonical, the construction in [cubic-residual-bound.md](cubic-residual-bound.md#canonical-rings-and-the-quotient-by-the-source-stabilizer) produces a nonextracting canonical $K$-trivial source model finite over a model of the lower field. Resolving the latter adds only exceptional extraction support, whose Iitaka dimension is zero. Hence in this branch

$$
\kappa_{\rm exc}=\kappa(D_{\rm mix})=0.
$$

Thus a family satisfying (10) with big mixed support cannot improve to canonical normalization anywhere within that stratum. This extends the earlier fixed-target extraction constancy to a relevant fixed-source situation with varying targets. A successful deformation must change the represented mixed-sheet divisor data, rather than only its equations in the same effective divisor class.

The flat-support hypothesis is essential. Extra mixed components can occur only in a special graph or normal-closure fibre; leaving that boundary can remove them. No assertion here rules out that useful mechanism or guarantees that an actual map incidence permits it.

## Relation incidence does not supply free branch variation

The selector criterion in [selector-relation-deformation.md](selector-relation-deformation.md) controls a rank-$k$ quadratic relation $q$ in the kernel of multiplication. It does not calculate the full branch response (3). Its actual incidence tangent must first satisfy

$$
[(d\mu)_\xi(q)]=0
\quad\text{in }H^0(2H)/\mu(U\cdot H^0(H)),
$$

and a chosen first-order lift with base can retain the quadratic second-order condition recorded there. The branch response is a further map from this allowed tangent space, after an actual normalization family has been constructed. Vanishing of the spherical selector's self-Ext groups says nothing about its generation on $C$.

There is also a simple size obstruction to replacing this extra map by automatic dominance onto the full branch linear system. Assume $\rho(X)=1$, let $H$ be the primitive ample generator modulo torsion, and write

$$
V=H^3,\qquad c=c_2(X)H,\qquad r=h^0(H)=V/6+c/12.
$$

For nonzero branch, its trace-zero line bundle has numerical class $N\equiv mH$ with an integer $m\ge1$. Its complete branch space has dimension

$$
h^0(2N)-1=\frac43m^3V+\frac16mc-1.
\tag{11}
$$

The projective variety of rank-six symmetric tensors in $\operatorname{Sym}^2H^0(H)$ has dimension $6r-16$. Any family of maps parametrized only by their rank-six relation has dimension at most this number, even before imposing the multiplication equation. Changes of basis in its six-dimensional support do not add field parameters.

For $m=1$, the difference between (11) and this upper bound is

$$
\frac{V-c}{3}+15.
$$

Since $c\ge0$ and $m\ge1$, it follows that

$$
\boxed{c<V+45
\quad\Longrightarrow\quad
\text{such a rank-six incidence cannot dominate the complete }|2N|.}
\tag{12}
$$

This is an obstruction only to the full-linear-system shortcut. A lower-dimensional actual branch response can still satisfy (3), (4), or dominate a smaller linear system satisfying (7). No nonzero rank for that response is inferred from the dimension count.

## Remaining production problem

The new criteria separate three requirements that had been conflated by an informal generic-perturbation argument:

1. The deformed objects must remain actual degree-three maps with the prescribed original smooth sources and actual normalized double covers.
2. Their allowed branch responses must remove the bad locus, pass the finite-jet test, or dominate a branch system whose full base ideal has threshold greater than $1/2$.
3. Their deformation must escape any stratum where a big intrinsic mixed-sheet divisor persists.

The local finite smooth cubic theorem removes the good region from this problem entirely. What remains is to establish the required response or support change at the nonfinite locus of an actual degree-controlled map. Neither the supplied MMP and abundance theorems, the selector's unique deformation, nor openness of canonical singularities supplies that response. The unrestricted Hodge-bound question remains unresolved.
