# Branched period and enhancement reduction

Date: 2026-10-25. Status: full Cartan–Gysin surjectivity, an unramified-cover restriction over elliptic curves, a general rational-base endpoint, and an enhancement exclusion in the all-zero quotient branch. These are new deductions awaiting independent review. Marked rational inertia and the smooth Euler-zero selector remain unresolved.

## Setup and result

Retain the [deformation-transport setup](general-deformation-inertia-reduction.md#setup-and-result): a projective crepant contraction \(q:X\to Y\) from a smooth strict projective Calabi–Yau threefold, a nonzero real nef class \(\beta\) on \(Y\), and
\[
c_2(X)q^*\beta=0,
\qquad Y\text{ has no fully }\beta\text{-null prime}.
\tag{BP1}
\]
The target is Gorenstein canonical with trivial canonical bundle. Assume either
\[
\nu(\beta)=2,
\tag{BP2a}
\]
or
\[
\nu(\beta)=1,
\quad\mathbb R_{>0}\beta\text{ irrational},
\quad W^3=0,
\tag{BP2b}
\]
where \(W\) is the minimal rational envelope. In the first branch no vanishing of \(W^3\) is required for the period exclusions.

The previous transport lemma and [isolated-hypersurface exclusion](general-equidimensional-chern-cover.md#local-defect-becomes-a-global-exclusion) are used as inputs. The following strengthen the preceding genus bound.

* The Cartan–Gysin map realizes all canonical forms on the finite exceptional-component covers, including forms not pulled back from the normalized singular curve.
* If a singular curve has elliptic normalization, every exceptional-component cover of that normalization is étale.
* At a very general deformation of the actual contraction, every curve-exceptional prime has rational normalization base. This last assertion does not require quotient singularities or (BP1)–(BP2); those hypotheses ensure that the useful nef setup also transports to the endpoint.
* In the quotient branch where all tangent-representation Euler indices vanish, every target germ is a hypersurface. Every zero-dimensional stabilizer enhancement must meet a singular curve with rational normalization. Thus, if all singular-curve normalizations are elliptic, the target reaches a smooth Euler-zero target in the same smooth projective deformation class of its source, without an initial no-enhancement hypothesis.

The last two assertions are different reductions. A very general contraction can cease to have quotient singularities, and its tensor indices are not asserted to equal the original orbifold indices.

## The full Cartan local system

Let \(C\) be the normalization of a singular curve and remove a finite set \(F\) containing every enhancement, branch intersection and transverse-type jump. Over \(U=C\setminus F\), the transverse surface singularity has a fixed ADE diagram \(\Delta\). Let
\[
j:U\hookrightarrow C,
\qquad \Lambda\text{ the permutation local system of Dynkin nodes}.
\tag{BP3}
\]
For each monodromy orbit of nodes, resolve the associated normalized exceptional divisor and factor its map to \(C\):
\[
\nu_i:Z_i\to X,
\qquad p_i:Z_i\to C_i,
\qquad \pi_i:C_i\to C.
\tag{BP4}
\]
Here \(Z_i\) is a smooth projective surface, \(p_i\) has connected general fiber \(\mathbb P^1\), and \(\pi_i\) is finite and étale over \(U\). The finite covers may ramify over \(F\).

As constructible sheaves on the compact curve,
\[
\bigoplus_i\pi_{i*}\mathbb Q_{C_i}=j_*\Lambda,
\qquad
\bigoplus_iH^1(C_i,\mathbb Q)=H^1(C,j_*\Lambda).
\tag{BP5}
\]
At a branch point, the stalk on either side consists of the invariant vectors for the local permutation monodromy. Let \(A\) be the negative ADE Cartan operator. It commutes with diagram monodromy and extends to an automorphism of \(j_*\Lambda\).

Define
\[
J((a_i))=\sum_i\nu_{i*}p_i^*a_i,
\qquad
R(\xi)=(p_{i*}\nu_i^*\xi)_i.
\tag{BP6}
\]
The same correspondence calculation as for common-base forms now gives the full identity
\[
RJ=A_*
\quad\text{on }\bigoplus_iH^1(C_i,\mathbb Q).
\tag{BP7}
\]
Over \(U\), this is the ordinary intersection matrix of the minimal ADE resolution. Globally, each composite is represented by a degree-zero algebraic correspondence between component covers. Additional refined-intersection or excess components over \(F\) map to a finite subset of \(C_i\times C_k\); their one-dimensional correspondence pushforward is zero. They therefore have no action on \(H^1\). This also handles vertical blowups and the two normalization branches of an adjacent \(A_{2n}\) fold.

Since \(A_*\) is invertible, restriction and fiber integration is surjective. Taking Hodge pieces and contracting with the volume form gives
\[
\boxed{
H^1(T_X)\longrightarrow\bigoplus_iH^0(K_{C_i})
\text{ is surjective}.
}
\tag{BP8}
\]
No assertion that these forms descend separately to \(C\) is made.

For a Galois diagram cover \(\pi:C'\to C\) with group \(\Gamma\), the realized period space can be written
\[
S=\bigl(H^0(K_{C'})\otimes\mathfrak h\bigr)^\Gamma
\simeq\bigoplus_iH^0(K_{C_i}),
\tag{BP9}
\]
using simple-root coordinates on the Cartan space \(\mathfrak h\). Equivalently it is the section space of
\[
\mathcal P=(\pi_*K_{C'}\otimes\mathfrak h)^\Gamma
\simeq\bigoplus_i\pi_{i*}K_{C_i}.
\tag{BP10}
\]
This bundle includes the extension conditions at branch points. Replacing it by an arbitrary logarithmic period bundle would enlarge the deformation space without justification.

## A regular-period criterion

Define the first-order residual root subsystem
\[
\mathcal R_0=
\{a\in\Delta_{\mathrm{root}}:a(\phi)\equiv0
\text{ for every }\phi\in S\}.
\tag{BP11}
\]
It is monodromy-invariant and closed under root reflections. Indeed, if two root functionals vanish on the entire accessible space, then so do their negatives and any root obtained by an integral linear combination. Since there are finitely many roots, a generic \(\phi\in S\) has exactly \(\mathcal R_0\) as its identically vanishing roots. Thus
\[
\mathcal R_0=\varnothing
\quad\Longleftrightarrow\quad
\text{an accessible period is generically regular}.
\tag{BP12}
\]

**Exclusion criterion.** Under (BP1)–(BP2), it is impossible that \(\mathcal R_0=\varnothing\) and some component cover \(C_i\) has genus at least two.

By (BP8), choose a generic accessible period whose \(i\)-th simple-root coordinate is a general canonical form on \(C_i\). It has simple zeros avoiding \(\pi_i^{-1}(F)\). The same generic choice makes every root period nonidentically zero. Integrate the Kodaira–Spencer direction and extend the actual contraction. Near one such zero the local simultaneous-resolution period map satisfies
\[
b(z,t)=t\phi(z)+O(t^2).
\tag{BP13}
\]
The simple root zero persists for \(t\ne0\); all root zeros remain discrete near it. The resulting target therefore has an isolated singular hypersurface germ. The local surface input is [Szendrői, Proposition 2.5](https://people.maths.ox.ac.uk/szendroi/br_crelle.pdf#page=5); the actual global deformation and the derivative identification are supplied by (BP8) and the preceding deformation-transport construction. At a very general parameter (BP1)–(BP2) persist, contradicting the isolated-hypersurface exclusion. \(\square\)

## An elliptic component has unramified root cover

**Theorem.** If \(C\) is elliptic, every \(\pi_i:C_i\to C\) in (BP4) is étale.

Choose a nowhere-zero \(\omega\in H^0(K_C)\). The diagram-invariant regular vector \(\rho^\vee\), the sum of the fundamental coweights, gives the accessible period
\[
\phi=\omega\otimes\rho^\vee.
\tag{BP14}
\]
Every root evaluates nontrivially on it, so \(\mathcal R_0=\varnothing\). The criterion excludes \(g(C_i)\ge2\). Riemann–Hurwitz gives
\[
2g(C_i)-2=\deg\operatorname{Ram}(\pi_i)\ge0,
\tag{BP15}
\]
so \(g(C_i)=1\) and the ramification divisor is zero. \(\square\)

There is also a numerical form of the result. If \(r=\operatorname{rank}\Delta\), Riemann–Roch for the finite maps and Riemann–Hurwitz give
\[
\deg\mathcal P
=2r\bigl(g(C)-1\bigr)
+\frac12\sum_i\deg\operatorname{Ram}(\pi_i).
\tag{BP16}
\]
Over an elliptic base, positive degree would trigger the contradiction above. Thus the period bundle there has degree zero.

This does not remove effective inertia markings by itself. For transverse \(A_1\), the Dynkin-node cover is already trivial even when a point stabilizer acts nontrivially on the curve axis.

## Rational base at a very general contraction

The next statement concerns the full deformation space of the source, with the big nef supporting bundle \(L=q^*H\) extended. It does not require (BP1)–(BP2).

**Theorem.** At a very general point of a sufficiently small full projective deformation of the strict smooth source, every exceptional prime mapping onto a curve has rational normalization base \(C_i\). Consequently every singular curve of the contracted target has rational normalization.

Work on a smooth algebraic versal chart \(B\) for \(X\), shrinking so that the extended supporting bundle defines the actual contractions \(q_b:X_b\to Y_b\). The strict Calabi–Yau conditions make the polarized deformation space locally complete: every degree-two class extends, while unobstructedness gives all Kodaira–Spencer directions.

Consider a reduced relative Hilbert component whose generic member is a prime Cartier divisor \(E_b\) with
\[
L_b^2E_b=0.
\tag{BP17}
\]
Every support component of such a divisor is \(q_b\)-exceptional: a divisor mapping to a divisor has positive intersection with \(q_b^*H_b^2\). For a fixed Hilbert polynomial, only finitely many effective sums of exceptional primes occur, because an ample degree bounds their multiplicities. Thus this Hilbert component has finite geometric fibers on its Cartier-prime locus. If it dominates \(B\), it is generically finite and, after normalization and shrinking, finite étale over an open subset of \(B\). Components that do not dominate have proper image.

One must persist more than the divisor. Normalize the universal prime divisor over that finite étale parameter space. Shrink so the normalization is fiberwise normal and birational, resolve the total normalization, and shrink again by generic smoothness and properness. This gives a smooth projective family of surfaces with morphisms
\[
\nu_b:Z_b\longrightarrow X_b
\tag{BP18}
\]
resolving the normalized exceptional divisors. The countably many proper excluded images can be avoided simultaneously at a very general point of \(B\). Because the parameter cover is étale, each map (BP18) then deforms in every ambient direction.

Since \(Z_b\) is a surface, the pulled-back volume form vanishes:
\[
\nu_b^*\Omega_{X_b}=0.
\tag{BP19}
\]
Pullback in the smooth families commutes with Gauss–Manin differentiation. Hence for every \(\kappa\in H^1(T_{X_b})\),
\[
\nu_b^*(\kappa\mathbin{\lrcorner}\Omega_{X_b})=0
\quad\text{in }H^{2,1}(Z_b).
\tag{BP20}
\]
The derivative arising from rescaling the volume form also pulls back to zero. Fiber integration consequently makes every map \(R_i\) vanish on all ambient deformation directions. Applied to the full Cartan surjection (BP8) for any singular curve of \(Y_b\), this forces
\[
H^0(K_{C_i})=0,
\qquad g(C_i)=0.
\tag{BP21}
\]
The finite map \(C_i\to C\) then makes \(C\) rational as well. \(\square\)

The normalization-map step is essential. A nonnormal exceptional divisor from an adjacent \(A_{2n}\) orbit can persist while a line-pair fiber deforms to a curve in the sum-root class. Persistence of the prime alone would not force the individual simple-root periods to vanish.

Under (BP1)–(BP2), choose the same very general point to satisfy the existing nef and full-null-free transport lemma. This yields a canonical endpoint with the transported class and rational bases for all curve-exceptional primes. The theorem says nothing about exceptional divisors mapping to points.

## Hypersurface structure in the all-zero quotient branch

Assume for the rest of this section that \(Y\) has quotient singularities and
\[
\chi(\mathcal Y,R(T_{\mathcal Y}))=0
\quad\text{for every algebraic }\mathrm{SL}_3\text{-representation }R,
\tag{BP22}
\]
where \(\mathcal Y\) is its canonical orbifold. The existing [finite representation-index criterion](general-representation-orbifold-selection.md#a-finite-test-for-every-representation) then places every zero-dimensional full stabilizer in \(\mathrm{SO}_3\). This index hypothesis is used before any orthogonal-group conclusion.

**Lemma.** Every local analytic germ of \(Y\) is a hypersurface.

If a stabilizer fixes a nonzero vector, its determinant-one representation splits as a trivial line plus an \(\mathrm{SL}_2\)-representation. The quotient is locally a line times a Du Val surface, or is smooth.

Otherwise the criterion gives a finite group \(G\subset\mathrm{SO}_3\). Let \(R=\mathbb C\{x,y,z\}^G\) and let \(q\) be the invariant nondegenerate quadratic form. The quadric cone is \(\mathbb C^2/\{\pm1\}\); the inverse image \(\widehat G\subset\mathrm{SL}_2\) acts on that double cover. Exactness of finite-group invariants gives
\[
R/(q)
\simeq\bigl(\mathbb C\{x,y,z\}/(q)\bigr)^G
\simeq\mathbb C\{u,v\}^{\widehat G}.
\tag{BP23}
\]
The last ring is a Du Val surface hypersurface. The invariant-quadric and binary-ADE identification is recorded in [Bryan–Gholampour, §1.1](https://arxiv.org/pdf/0803.3766#page=3).

Lift three generators of the surface ring and append \(q\). Then the analytic embedding dimension of \(R\) is at most four. Its dimension is three and it is normal. If it is not already regular, its analytic embedding ideal in a four-dimensional regular local ring is a height-one prime, hence principal. This proves the lemma. \(\square\)

In a flat deformation, the local-complete-intersection property is open. Near the compact central fiber, these local relative embeddings have codimension at most one, so nearby target germs are again smooth or hypersurface. This statement concerns the actual proper family produced by the extended contraction, not only a formal deformation of a local equation.

## Enhancement requires a rational incident curve

We first record the local persistence input.

**Lemma.** A projective smooth crepant resolution of a noncyclic \(\mathrm{SO}_3\) quotient germ has an isolated rational curve over its zero-dimensional enhancement point. At least one nonconstant rational cycle near that fiber persists under every sufficiently small one-parameter smooth projective deformation of the ambient Calabi–Yau threefold.

For the \(G\)-Hilbert crepant resolution, the binary ADE diagram gives such a curve directly. In the bipartite affine D/E diagram, with the trivial representation on the nonbinary color, there is a nontrivial nonbinary leaf. Its unique adjacent binary component is contracted. The normal-bundle formula in [Bryan–Gholampour, Remark 25 and Figure 1](https://arxiv.org/pdf/0803.3766#page=30) gives \(\mathcal O_{\mathbb P^1}(-1)^{\oplus2}\) for its image curve.

For another projective smooth crepant resolution, both models extract the same discrepancy-zero divisors and are isomorphic in codimension one. The analytic flop-connectivity theorem [Fujino, Theorem 1.28](https://www.math.kyoto-u.ac.jp/~fujino/analytic-bchm-ver6.pdf#page=11) applies over a sufficiently small Stein neighborhood, taking the compact set to be the point. If the models differ, the first flop toward \(G\)-Hilb supplies a small exceptional rational-curve configuration on the given model. It lies over the enhancement point: the minimal resolution of the uniform transverse ADE germ along the open curve admits no small change there. A component cannot move as a curve, since its degree against the small contraction's supporting bundle stays zero and that contraction has only finitely many exceptional curves.

For persistence, take the normalization map of an isolated rational curve as a genus-zero stable map. Its reduced central stable-map germ is zero-dimensional. In a one-parameter smooth Calabi–Yau deformation, the relative deformation–obstruction dimension is at least
\[
1+\chi(\mathbb P^1,f^*T_X)-3=1.
\tag{BP24}
\]
Hence a local component cannot be supported only over the central point. Properness of the relative stable-map space gives a branch dominating the parameter disk. Its ample degree is positive and constant, so its nearby cycle is nonconstant. Its degree against the extended contracting bundle remains zero, and it is still contracted. \(\square\)

**Theorem.** Under (BP1), (BP2), and (BP22), every zero-dimensional stabilizer enhancement meets at least one singular curve whose normalization is rational.

Suppose instead that all curve branches incident to an enhancement point \(p\) belong to singular curves with elliptic normalization. On each of those normalizations choose a nowhere-zero canonical form and the invariant regular Cartan vector \(\rho^\vee\). The Cartan–Gysin blocks for distinct singular curves have no cross term on \(H^1\), since their intersections lie over finitely many points. The chosen periods therefore globalize simultaneously. Integrate them and extend the actual contraction.

Choose a small Stein total-space neighborhood of \(p\). On a surrounding compact annulus, the nonzero root-period derivatives remove the old incident curve strata for all sufficiently small nonzero parameters; smoothness is open on the remainder of that annulus. Thus any nearby singular set inside the neighborhood is trapped away from its boundary. A positive-dimensional component would then be a compact positive-dimensional analytic subset of a Stein space, which is impossible. The remaining singularities are isolated.

The persistence lemma makes this singular set nonempty: the transported contraction still contracts a nonconstant cycle near the original fiber. The previous lemma makes each remaining germ a hypersurface. At a very general parameter, (BP1)–(BP2) transport, so the isolated-hypersurface exclusion gives a contradiction. \(\square\)

In particular, if every singular-curve normalization of the original quotient target is elliptic, there are no enhancements. The previous uniform-ADE smoothing construction applies and gives
\[
q_t:X_t\xrightarrow{\sim}Y_t,
\qquad Y_t\text{ smooth with the transported prime-free nef class}.
\tag{BP25}
\]
Its Euler number is zero. Indeed, a nonzero Euler number on this smooth target would give a rational nef span by the established [nonzero-Euler selector](general-orbifold-euler-selection.md#result) in numerical dimension two, or by the [square-zero selector](general-square-zero-surface-selection.md) in branch (BP2b). The product-cover theorem would then give a finite étale product cover with an elliptic or abelian factor, forcing Euler number zero. The conclusion therefore holds without applying the uniform-stratum Euler formula to a target with enhancement points.

## The rational period obstruction

For rational \(C\), the highest root \(\theta\) is diagram-invariant. Applying it to any accessible global period gives an ordinary canonical form on the coarse curve:
\[
\theta(\phi)\in H^0(K_C)=0
\qquad(\phi\in S).
\tag{BP26}
\]
Thus \(\theta\in\mathcal R_0\). Even branched component covers of positive genus, or a positive degree in (BP16), do not supply a generically regular first-order period on a rational coarse curve.

The corresponding obstruction for marked inertia is explicit. If \(\mathcal C\) is an effective orbifold curve with coarse map \(c:\mathcal C\to C\), then
\[
c_*K_{\mathcal C}=K_C,
\qquad H^0(\mathcal C,K_{\mathcal C})=H^0(C,K_C).
\tag{BP27}
\]
For an order-two marking, write \(z=w^2\). An invariant holomorphic form on the covering disk has odd coefficient, so it is \(w\,a(w^2)\,dw=\tfrac12a(z)\,dz\). Thus a positive orbifold canonical degree, such as \(-2+k/2>0\) for a rational curve with more than four order-two markings, does not produce a first-order canonical form. Higher pluricanonical sections do not automatically define Kodaira–Spencer directions.

The subsystem \(\mathcal R_0\) records first-order vanishing only. Without a further global argument, it is not justified to assert that every one of its roots persists to all deformation orders. Conversely, smoothing some roots while an invariant root remains can leave a singular curve through the new special point, so the isolated-hypersurface exclusion cannot simply be applied there.

Combining the very-general endpoint theorem with the hypersurface lemma gives a useful remaining target: starting from the all-zero quotient branch, a very general extended contraction is locally hypersurface, has no isolated singular point under (BP1)–(BP2), and has rational normalization bases for every curve-exceptional prime. Its enhancement germs can be nonquotient. No argument here eliminates that rational configuration or produces the global symmetric differential required for selection.

The continuation [Rational inertia graph and deformation rigidity](general-rational-inertia-graph.md#setup-and-result) assumes that the same target is a Gorenstein quotient, every tangent-representation Euler index vanishes, and every compact exceptional-component cover is rational. It then leaves only rational \(A_1\) curves and \(V_4\) enhancement points, with \(4r=3v\) and \(e(X)=2r\). Its separate semismall quotient deformation theorem gives a locally trivial target locus of codimension \(\sum_i g(C_i)\), so rational component covers make all small source deformations preserve the quotient germs of that contraction. This does not establish quotient persistence during the preceding passage to a rational canonical endpoint. The graph identity controls only the unweighted residue sum; the weighted sign remains open, while the ordinary Chern subcase additionally requires \(d_j\ge2\) for the fixed conic components and a directed smooth-flop history.
