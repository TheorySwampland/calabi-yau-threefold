# Obstruction to transferring a rational conic contraction

Research date: 2026-10-12. Let $f:X\to Z$ be a primitive type-III contraction of a smooth strict projective Calabi–Yau threefold, with normal exceptional divisor $E$ and image $C\simeq\mathbf P^1$. This note records why two proposed reductions do not turn this case into a smooth ruled bundle or a collection of independent small contractions:

* The divisor persists under small deformations of the smooth source, and its image remains a curve under the continued supporting contraction.
* In the smooth conic-bundle case, flopping a component of a singular fibre while retaining the general fibres cannot produce a projective threefold.

The singular-fibre complexity therefore cannot simply be reassigned to independent small rays by these operations. This is an obstruction to the proposed methods, not a proof or disproof of a fixed-Chern rank bound.

## Persistence

The normal surface $E$ is a rational conic bundle with rational double points. Hence

\[
H^1(E,\mathcal O_E)=H^2(E,\mathcal O_E)=0.
\]

Because $E$ is Cartier in a smooth threefold with trivial canonical bundle, it is Gorenstein and

\[
N_{E/X}\simeq\omega_E.
\]

Serre duality gives

\[
H^0(E,N_{E/X})=H^1(E,N_{E/X})=0.
\tag{1}
\]

For a Cartier embedding, these groups govern respectively the relative tangent space and obstruction to extending the embedded divisor through a deformation of the ambient variety. Thus the relative Hilbert space is étale at $[E]$: after shrinking a small deformation base, $E$ extends uniquely as a flat Cartier divisor $E_t\subset X_t$. Nearby divisors remain integral. This argument allows rational double points on $E$.

[Gross, *Primitive Calabi–Yau threefolds*, immediately before Theorem 1.4, p. 7](https://arxiv.org/pdf/alg-geom/9512002#page=7), explicitly records that the exceptional divisor always deforms with the resolution when the image curve is $\mathbf P^1$.

The supporting contraction also retains its divisorial-to-curve feature. Choose an integral nef big supporting divisor $L=f^*A$, with $A$ ample on $Z$, and choose an integral ample $H$ on $X$. The vanishings $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$ allow both line bundles to extend after shrinking the deformation base. For a fixed sufficiently large $m$, the bundle $mL$ is globally generated and has vanishing higher cohomology by Kawamata–Viehweg vanishing. Base change and openness of generation therefore continue its morphism on nearby fibres; the extended $H_t$ remains ample. The resulting semiample $L_t$ is big because its cube is constant and positive.

The intersection numbers satisfy

\[
L_t^2E_t=L^2E=0,
\qquad
L_tH_tE_t=LHE>0.
\tag{2}
\]

For the contraction defined by $L_t$, the first equality prevents $E_t$ from having a surface image, while the second prevents a point image. Its image is therefore still a curve. In particular this continued contraction is neither small on $E_t$ nor a contraction of $E_t$ to a point.

Whenever this family is described again by normal conic bundles, their base genus is still zero because $h^1(\mathcal O_{E_t})=0$. Their weighted singular-fibre number is consequently fixed:

\[
N_t=8-K_{E_t}^2=8-E_t^3=8-E^3=N.
\tag{3}
\]

The weighted definition, allowing singular surfaces and double fibres, is [Wilson, Lemma 3.2](https://arxiv.org/pdf/alg-geom/9707008#page=8). Thus a positive $N$ does not disappear into a smooth $\mathbf P^1$-bundle merely by deforming the smooth threefold.

## Numerical ray

Now suppose $E$ is smooth and has an ordinary reducible fibre $F=C_1+C_2$. Each $C_i$ is a $(-1)$-curve on $E$. Adjunction gives

\[
E\cdot C_i=K_E\cdot C_i=-1,
\qquad E\cdot F=-2.
\]

Primitivity puts all contracted curves on one numerical ray. The preceding intersections determine the proportionality:

\[
\boxed{[C_i]=\tfrac12[F]\quad\text{in }N_1(X).}
\tag{4}
\]

For every integral divisor $H$, the fibre degree $H\cdot F$ is therefore even. All components of all such singular fibres have the same numerical class. Increasing the number of these fibres increases the number of curves, while the primitive contracted numerical space still has dimension one.

## Component flop

The normal sequence of $C_i$ gives

\[
0\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow N_{C_i/X}
\longrightarrow\mathcal O_{\mathbf P^1}(-1)
\longrightarrow0.
\]

The extension splits, so $N_{C_i/X}=\mathcal O(-1)^{\oplus2}$. Although its local analytic neighbourhood has an Atiyah flop, such a local operation cannot yield a projective global model while a general ruling fibre is unchanged.

Indeed, suppose that the operation gave a projective $X'$ with flopped curve $C_i'$, and choose an ample divisor $A'$ on $X'$. Let $A$ be its strict-transform divisor on $X$. The usual flop intersection identity and an unchanged general fibre $F'$ give

\[
A\cdot C_i=-A'\cdot C_i'<0,
\qquad
A\cdot F=A'\cdot F'>0,
\]

contradicting (4). The same argument applies to a simultaneous local flop of finitely many disjoint components, since a general ruling fibre avoids them. This prevents the proposed reduction from starting as a sequence of projective flops of fibre components; it does not classify arbitrary birational modifications involving other exceptional loci.

## Deformation invariant

Wilson supplies a compatible published obstruction. For a rational conic bundle with $N$ ordinary singular fibres, his curve-counting numbers are

\[
n_1=2N,\qquad n_2=-2.
\]

For a genuine small contraction, the corresponding local numbers are nonnegative. The formulas are proved in [Wilson, Theorems 3.5 and 4.1, pp. 9 and 13](https://arxiv.org/pdf/alg-geom/9707008#page=9). His [Corollary 5.1, p. 19](https://arxiv.org/pdf/alg-geom/9707008#page=19) uses this distinction to preserve the types I, II, and rational type III of corresponding big nef faces for symplectically deformation-equivalent threefolds that are general in complex moduli. The genus-zero local splitting argument uses an almost-complex deformation globally; it does not give a global algebraic replacement by a small contraction.

Smoothing the singular target is a different operation. [Gross, Theorem 0.4](https://arxiv.org/pdf/alg-geom/9512002#page=4) gives smoothability outside the rational cases $E^3=7,8$. Such a topology-changing transition does not contradict persistence of $E$ in a deformation of the smooth source, and supplies no identification of its fibre components with independent small rays.

## Remaining input

The unresolved fixed-Chern problem needs a mechanism controlling the number of independent rational type-III rays while allowing their singular-fibre complexities $N$ to vary. Neither source deformation, local component flops, nor the curve count $2N$ provides that mechanism. A target-smoothing argument would additionally need quantitative control of the descended polarization and of independent relative numerical rank across successive transitions; those controls are not supplied by the persistence and smoothability theorems above.

For the smooth rational conic setting here, [the mixed Hodge calculation](rational-conic-mixed-hodge.md) identifies the missing intrinsic divisor directions precisely:

\[
0\longrightarrow\mathbf Q(-1)^N\longrightarrow H^3(Y)
\longrightarrow H^3(X)\longrightarrow0.
\]

They appear in weight two of the singular target's ordinary cohomology, rather than as a forced subspace of the smooth source's third cohomology. The same note constructs an actual compact primitive example with $N=22$ and restriction rank two from a Picard-rank-$24$ exceptional surface. This confirms that large intrinsic restriction kernels are globally possible, while supplying neither an unbounded family of rays nor a bound in terms of a prescribed very ample $c_2H$.
