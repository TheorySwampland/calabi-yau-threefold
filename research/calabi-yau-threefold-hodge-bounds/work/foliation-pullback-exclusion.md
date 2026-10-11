# Foliation pullback exclusion

## Status

This note records two deductions for the numerical-dimension-one residual case: the hypothetical foliation cannot be a rational pullback from a surface, and it cannot be defined by a closed rational one-form on the original threefold. The proofs are given below and remain pending independent review. The subsequent [closed form cover exclusion](closed-form-cover-exclusion.md) and [modular exclusion](foliation-modular-exclusion.md) now exclude every singular transversely projective structure. The existence of such a structure for an arbitrary residual foliation remains unproved.

The setting and earlier reduction are in [Tensor section trigger](tensor-section-trigger.md) and [Nef dimension one](nef-dimension-one.md).

## Setting

Let \(X\) be a smooth projective threefold with

\[
K_X\simeq\mathcal O_X,
\qquad
h^1(X,\mathcal O_X)=0.
\]

Let \(D\) be a nonzero nef Cartier divisor satisfying

\[
\nu(D)=1,
\qquad
\kappa(D)=-\infty,
\qquad
c_2(X)D=0.
\]

Suppose a nonzero section of \(\Omega_X^1(kD)\), with \(k>0\), defines a saturated codimension-one foliation \(\mathcal F\). The preceding note proves that this section has no divisorial zero, that the distribution is integrable, and that

\[
N_{\mathcal F}\simeq\mathcal O_X(kD),
\qquad
K_{\mathcal F}\simeq\mathcal O_X(kD).
\]

It also proves that \(\mathcal F\) has canonical, hence nondicritical, singularities and cannot be algebraically integrable. In particular,

\[
H^0(X,K_{\mathcal F})=0.
\]

The previously established nef-reduction result gives

\[
n(D)=3.
\]

Indeed, nef dimension at most two gives numerical semiampleness in this setting, and \(h^1(\mathcal O_X)=0\) upgrades it to semiampleness. Thus there is no covering family of complete curves of \(D\)-degree zero. The new geometric argument below only needs nondicriticalness, nefness of \(N_{\mathcal F}\), and \(n(N_{\mathcal F})=3\); the additional hypotheses enter in excluding the algebraically integrable case and the closed-form case.

## Rational surface pullback

**Proposition.** Let \(X\) be a smooth projective threefold and \(\mathcal F\) a nondicritical codimension-one foliation. Assume \(N_{\mathcal F}\) is nef and \(n(N_{\mathcal F})=3\). Then \(\mathcal F\) cannot be the rational pullback of a foliation with nonalgebraic general leaf on a projective surface.

Here and below, pullback means the saturated pullback foliation. Resolve a hypothetical dominant rational map to obtain

\[
\mu:Y\longrightarrow X,
\qquad
f:Y\longrightarrow S,
\qquad
\mathcal F_Y=f^{-1}\mathcal G,
\]

where \(Y,S\) are smooth projective, \(\mu\) is a sequence of blowups with smooth centres, and \(\mathcal G\) is a rank-one foliation on \(S\). A Stein factorization may be inserted without changing the argument.

### Exceptional fibre tangency

Nondicriticalness implies that every curve contracted by \(\mu\) is tangent to \(\mathcal F_Y\). To see the relevant implication, a contracted curve generically transverse to \(\mathcal F_Y\) would produce, after blowing it up, a noninvariant exceptional divisor whose centre on \(X\) is a point. A further model principalizing that point ideal makes the whole inverse image a divisor while preserving this noninvariant component. This contradicts the definition of nondicriticalness.

This is the convention of Cascini–Spicer, *MMP for co-rank one foliations on threefolds*, Definition 2.10. Their proof of Lemma 2.14 explicitly uses the tangency of the fibres of an exceptional divisor over a curve. The implication from canonical singularities to nondicriticalness is their Theorem 1.6, proved as Theorem 11.3. See the [primary article](https://link.springer.com/article/10.1007/s00222-021-01037-1).

### Exceptional divisor image

Let \(E\) be a \(\mu\)-exceptional prime divisor. If its centre on \(X\) is a point, then \(E\) is invariant. Consequently it cannot dominate \(S\): generically finite dominance would send the two-dimensional tangent space of \(E\) into the one-dimensional distribution \(\mathcal G\).

If the centre is a curve and \(E\) dominates \(S\), then \(f|_E\) is generically finite. The general curve fibres of

\[
E\longrightarrow\mu(E)
\]

are tangent to \(\mathcal F_Y\), so their nonconstant images under \(f\) are algebraic \(\mathcal G\)-invariant curves. They cover \(S\), forcing the general leaf of \(\mathcal G\) to be algebraic. This contradicts the assumption on \(\mathcal G\).

Therefore every \(\mu\)-exceptional divisor is vertical for \(f\).

### Nef reduction contradiction

A general complete curve fibre \(C\) of \(f\) avoids the exceptional locus of \(\mu\). Choose it also away from the singularities of \(\mathcal G\) and the critical values of \(f\). Near this fibre,

\[
N_{\mathcal F_Y}\simeq f^*N_{\mathcal G},
\]

and hence

\[
N_{\mathcal F}\cdot\mu(C)=0.
\]

These curves cover a dense open subset of \(X\), contradicting \(n(N_{\mathcal F})=3\). This proves the proposition. It also proves the intermediate statement that a rational surface pullback with nonalgebraic base foliation would have to be almost holomorphic.

In the residual setting, a surface foliation with algebraic general leaf would make \(\mathcal F\) algebraically integrable, already excluded. Thus **every rational surface pullback is excluded**.

The same argument excludes an algebraically integrable rank-one subfoliation of \(\mathcal F\): its rational quotient has a surface as base, and the containing integrable distribution descends generically to a rank-one foliation on that surface. Together with the absence of algebraic general leaves, this says that \(\mathcal F\) has no positive-rank algebraically integrable subfoliation.

## Closed rational one-form

**Proposition.** In the residual setting, \(\mathcal F\) cannot be defined by a closed rational one-form on \(X\).

This conclusion permits arbitrary orders of poles and arbitrary divisorial zeros of the rational defining form. Suppose, to the contrary, that \(\eta\) is such a form, and let \(P\) be the reduced support of its polar divisor.

### Decomposition on a variety with zero irregularity

A closed rational one-form on a smooth projective variety with \(h^1(\mathcal O_X)=0\) has an expression

\[
\eta=dg+\sum_{j=1}^{r}\lambda_j\frac{df_j}{f_j},
\]

where \(g,f_j\) are rational functions and every \(\operatorname{div}(f_j)\) is supported on \(P\).

Here is the needed justification. The residues satisfy

\[
\sum_i\operatorname{Res}_{P_i}(\eta)[P_i]=0
\quad\text{in }H^2(X,\mathbf C).
\]

The kernel of the divisor-class map from the free group on the finitely many \(P_i\), after tensoring with \(\mathbf C\), is spanned by integral relations. Because \(\operatorname{Pic}^0(X)=0\), each such relation is principal after multiplication by a positive integer. Linear combinations of the corresponding \(df_j/f_j\) therefore match all residues of \(\eta\).

The difference has zero residues. Since \(b_1(X)=0\), its periods on \(X\setminus P\) vanish: the remaining first homology is generated by meridians about the components of \(P\). Its primitive is meromorphic across the generic point of every \(P_i\), because a Laurent expansion with zero residue integrates without a logarithm. It extends meromorphically across codimension two and is rational on the projective variety \(X\). This gives \(g\).

For the residue identity and the zero-residue primitive assertion, see Cousin–Pereira, *Transversely affine foliations on projective manifolds*, Proposition 2.2 and Remark 2.3, published p. 992; [primary preprint](https://arxiv.org/pdf/1305.2175). The principal-relation refinement above is elementary and uses \(\operatorname{Pic}^0(X)=0\).

### Restriction to the foliation

Every component of \(P\) is \(\mathcal F\)-invariant. Indeed, for a closed meromorphic one-form, the leading polar term forces its polar hypersurface to be invariant under the saturated kernel foliation.

Set

\[
\alpha_j=\frac{df_j}{f_j}.
\]

Each \(\alpha_j\) restricts holomorphically to \(\mathcal F^*\) in codimension one. Locally at a generic polar component, write \(f_j=u t^a\); an invariant tangent vector field \(v\) satisfies \(v(t)\in(t)\), so

\[
\alpha_j(v)=\frac{v(u)}u+a\frac{v(t)}t
\]

is holomorphic. The dual sheaf \(\mathcal F^*\) is reflexive, so these restricted forms extend across codimension two.

Two generically independent restrictions would wedge to a nonzero section of

\[
\det\mathcal F^*=K_{\mathcal F},
\]

contradicting \(H^0(X,K_{\mathcal F})=0\). Thus the restrictions of all \(\alpha_j\) have generic rank at most one. Since \(\eta|_{\mathcal F}=0\), the same holds after adjoining \(dg|_{\mathcal F}\).

The annihilator of \(\mathcal F\) in the cotangent space has dimension one. It follows that the full differential span of

\[
\{dg,df_1,\ldots,df_r\}
\]

has dimension at most two. Therefore the rational map

\[
\Phi=(g,f_1,\ldots,f_r):
X\dashrightarrow(\mathbf P^1)^{r+1}
\]

has image of dimension at most two. Its image has positive dimension since \(\eta\ne0\), and \(\eta\) is pulled back from a rational one-form on that image.

If the image has dimension one, \(\mathcal F\) is algebraically integrable. If it has dimension two, resolve the image to obtain a rational surface pullback. Both possibilities have already been excluded. This proves the proposition.

## Transverse classification consequence

The preceding propositions are genuine exclusions within the classification, but they do not supply a transverse structure.

Cousin–Pereira, [Theorem A](https://arxiv.org/pdf/1305.2175), gives the relevant dichotomy for a transversely affine foliation on a projective manifold with \(b_1=0\): a generically finite cover makes the foliation definable by a closed rational one-form, or the foliation is a rational pullback of an affine Riccati foliation on a surface. Our rational surface proposition excludes the second case. [Closed form cover exclusion](closed-form-cover-exclusion.md) excludes the first even for a ramified cover with positive irregularity. Thus no singular transversely affine structure is possible.

Loray–Pereira–Touzet, *Representations of quasi-projective groups, flat connections and transversely projective foliations*, [Theorem D, p. 267](https://www.numdam.org/item/10.5802/jep.34.pdf), gives three possibilities for a transversely projective foliation:

* A generically finite Galois morphism makes the pullback definable by a closed rational one-form.
* The foliation is a rational pullback of a Riccati foliation on a ruled surface.
* The foliation is pulled back from a tautological Riccati foliation associated with a polydisk Shimura modular orbifold.

The second possibility is excluded here. [Closed form cover exclusion](closed-form-cover-exclusion.md) excludes the first by a faithful-character reduction and an equivariant algebraic kernel. [Foliation modular exclusion](foliation-modular-exclusion.md) excludes the third by extending the polydisk tangent metric to a positive current in \(c_1(K_{\mathcal F})\), whose smooth rank contradicts numerical dimension one. These arguments handle ramification and the polar divisor, rather than relying on simple connectedness alone.

A more restrictive holomorphic transverse structure would finish. Biswas–Dumitrescu, *Transversely holomorphic branched Cartan geometry*, [Section 5.2](https://arxiv.org/pdf/1803.06472), proves that on a simply connected compact Kähler manifold with \(c_1=0\), such a structure on a big open subset is flat and induced by a developing map, for the linear groups in their statement. In codimension one, the projective model gives a first integral to \(\mathbf P^1\); the affine model is excluded by Hartogs extension and compactness. A meromorphic transverse projective structure with a polar divisor does not satisfy this holomorphic big-open hypothesis automatically.

## Remaining issue

The missing general implication is

\[
\text{canonical, nondicritical }\mathcal F,
\quad
N_{\mathcal F}=K_{\mathcal F}=kD,
\quad
\nu(D)=1,
\quad
\kappa(D)=-\infty
\quad\Longrightarrow\quad
\text{a transverse structure or nonvanishing}.
\]

Touzet's structure theorem for pseudoeffective conormal bundle does not apply: the conormal here is \(-kD\), with negative degree against an ample complete-intersection curve. A positive current in the nef normal class is not automatically holonomy invariant. Loray–Pereira–Touzet's numerically trivial canonical-class results likewise do not apply to the positive ample degree of \(K_{\mathcal F}=kD\).

The finite-cover proof does not repeat the zero-irregularity decomposition used above. Druel's quasi-Albanese construction for an arbitrary closed rational form produces a deck-invariant algebraically integrable kernel, while nonabundance prevents that kernel from having rank zero. Thus differentials of the second kind on the cover no longer leave a gap. The outstanding implication is the existence of a transverse structure; all three classification alternatives are now excluded if one exists.

The singularity route has a separate, narrower conclusion: [Simple foliation multiple curve](simple-foliation-multiple-curve.md) proves $\lambda=0$ and $\chi(\mathcal O_C)\le c_2H$ when every singularity is simple, and [Kupka scheme adjunction](kupka-scheme-adjunction.md) gives $\chi=0$ for the full nonreduced compact Kupka scheme. These hypotheses have not been deduced from canonicity. [Isolated foliation defect](isolated-foliation-defect.md) gives unbounded local terminal defect and unbounded global defect on a fixed quintic, but the latter examples have ample normal bundle of numerical dimension three. The remaining singularity problem is the nonsimple canonical case with nonabundant nef normal bundle of numerical dimension one.

[Foliation singularity globalization](foliation-singularity-globalization.md) shows that an invariant prime divisor meeting the singular locus only finitely would force semiampleness. [Singular invariant surface](singular-invariant-surface.md) further forces the normalization of every invariant prime divisor to be uniruled. The singular Ricci-flat quotient metric still cannot be semipositive in the residual setting. Local first integrals at isolated points do not supply the missing global divisor, metric, or transverse structure by themselves.
