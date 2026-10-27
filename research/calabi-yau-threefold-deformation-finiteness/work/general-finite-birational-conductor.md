# Finite contraction targets and local threshold collapse

Date: 2026-10-27. Status: a local log-canonical-threshold criterion for eventual incidence boundedness; termination for a tail over one fixed birational target; and termination for a tail contained in one normal rational weak del Pezzo divisor, without assuming normality persists. A separate attained-nef statement makes the infinite positive-Chern contraction-wall residual strictly transverse. These deductions await independent mathematical review. Finite birational group and the Chern-null budgets have not been shown to impose the required threshold bound or prevent horizontal escape; general attainment and deformation finiteness remain unresolved.

## Result

Work in the actual divergent smooth-wall setup of [the logarithmic budget theorem](general-positive-slope-wall-selection.md), with \(\mu(D)=0\) and finite \(\operatorname{Bir}(X)\). Let \(E_1,\ldots,E_k\) be the fixed face primes, and retain

\[
G=F\cap\overline{\operatorname{Mov}}(X),\qquad
S=\operatorname{span}_{\mathbb R}G,\qquad
K=\operatorname{span}_{\mathbb R}\{E_1,\ldots,E_k\}.
\tag{FC1}
\]

The following additional geometric inputs give actual control.

* A uniform positive log-canonical coefficient for each \(E_i\), only near the relevant exceptional locus on the side where its intersection is negative, bounds every late incidence by \(2/\epsilon\). This bypasses a bound on conductor sections. The strong movable moment then gives finite wall support for every \(V\in S\cap K\); full rational rank of \(D\) gives \(S\cap K=0\) and unique linear movable lifts.
* A strictly \(D\)-negative tail which stays over one fixed crepant birational morphism terminates. This requires neither finite birational group nor a Chern-null assumption, and allows arbitrary smooth flop centers and nonnormal boundary transforms.
* A tail whose entire center stays in one normal rational weak del Pezzo prime also terminates. Normality and the weak del Pezzo property propagate through the actual steps. This does not require an initially fixed contraction target or rationality of \(D\).

The first statement controls exceptional lift ambiguity; unlike the latter two statements, it does not itself prove termination. In particular, a residual with no fixed prime is not addressed by a threshold condition on those primes.

The new necessary obstruction under full rational rank is sharper than unbounded conductor alone. If a nonzero \(V\in S\cap K\) survives, there are actual walls of asymptotically zero normalized Chern mass on which, for some fixed prime, both the conductor-section dimension becomes unbounded and the local log-canonical threshold tends to zero. A finite birational group has not yet excluded this behavior.

## A local length bound at one wall

Let

\[
X^-\xrightarrow{f^-}Z\xleftarrow{f^+}X^+
\tag{FC2}
\]

be a rank-one flop between smooth threefolds. Let \(E^\pm\) be corresponding reduced prime divisors, and orient the primitive integral wall class \(\beta\) as effective on \(X^-\). Put \(e=E^-\beta\).

If \(e<0\), assume that \((X^-,\epsilon E^-)\) is log canonical on a neighborhood of its exceptional locus. If \(e>0\), make the same assumption for \((X^+,\epsilon E^+)\). No hypothesis is needed when \(e=0\). Then

\[
\boxed{|e|\le\frac2\epsilon.}
\tag{FC3}
\]

In fact, the same bound holds for the absolute intersection with every reduced irreducible exceptional curve on the chosen negative side.

To prove it, choose that side, denoted by \(X^\circ\), and write \(f^\circ:X^\circ\to Z\). Since \(K_{X^\circ}\equiv_Z0\), the divisor \(-(K_{X^\circ}+\epsilon E^\circ)\) is relatively ample. Shrink \(Z\) around the contraction points so that the pair is log canonical throughout the inverse image; projectivity of \(f^\circ\) permits removing the image of the other non-lc locus.

[Fujino, *Cone theorem and Mori hyperbolicity*, Theorem 1.12 and its length formulation in Theorem 1.13](https://www.math.kyoto-u.ac.jp/~fujino/cone-hyperbolic-final.pdf#page=7) apply to a log canonical pair and bound the negative log degree by twice the dimension of the relevant fiber component. Here each positive-dimensional fiber component is a curve. A curve covered by integral curves is itself the relevant integral curve, so every such component \(C\) satisfies

\[
0<-\epsilon E^\circ C\le2.
\tag{FC4}
\]

Write \([C]=d\beta^\circ\), where \(d\ge1\) is an integer and \(\beta^\circ\) is the primitive class on this side. Equation (FC4) gives \(\epsilon d|e|\le2\), proving (FC3). This proof does not replace the flop by an ordinary local model, and does not require the exceptional locus to be irreducible.

For \(e\ne0\), let \(\lambda(E,\beta)\) be the local log-canonical threshold of the reduced prime near the exceptional locus on this negative side. Applying (FC3) for every \(0<\epsilon<\lambda(E,\beta)\) gives the quantitative upper bound

\[
\boxed{\lambda(E,\beta)\,|E\beta|\le2.}
\tag{FC5}
\]

Thus increasingly large incidence forces a deteriorating boundary singularity on a specific adjacent model. A small threshold need not conversely imply large incidence.

If the negative-side boundary pair \((X^\circ,E^\circ)\) is actually log canonical near the exceptional locus, one may take \(\epsilon=1\). A normal Du Val boundary supplies this hypothesis by inversion of adjunction. In particular, the [direct normal-case proof](general-type-iii-singularity-correction.md#the-normal-case-survives) establishes it for a normal exceptional divisor of an actual primitive type-III contraction. In these cases,

\[
|E\beta|\le2.
\tag{FC5a}
\]

This is a singularity condition on the current model. A type-III contraction alone does not supply it: the [Brown–Wemyss example and its transverse calculation](general-type-iii-singularity-correction.md) have a nonnormal exceptional divisor with local threshold \(5/8\). The normal-Du-Val/nonnormal-semismooth dichotomy invoked in the proof of Uehara's Lemma 1.7 is not an unrestricted local theorem. Neither being exceptional on the current model nor being the transform of an exceptional divisor on another model replaces the stated log-canonicity hypothesis.

## Threshold collapse on a sparse family

Suppose the hypotheses of (FC3) hold with one \(\epsilon_i>0\) for each fixed \(E_i\) at every sufficiently late step. All late incidence vectors then lie in a fixed finite subset of \(\mathbb Z^k\). The already established strong moment

\[
\sum_\beta W_\beta h_\beta(V\beta)^2<\infty
\qquad(V\in S),\qquad W_\beta h_\beta\ge1
\tag{FC6}
\]

makes every \(V\in S\cap K\) vanish on all but finitely many walls: its possible pairings form a finite set, whose nonzero values are separated from zero.

The rational-envelope and exceptional-square argument in [the conductor criterion](general-sparse-wall-rigidity.md#from-bounded-incidence-to-a-unique-lift) then applies unchanged. Every rational vector in the rational envelope of \(V\) lies in \(K\), has finite wall support, and has square pairing zero with \(D\) on a late smooth model. Full rational rank of \(D\) makes that square numerically zero, which exceptional-square rigidity excludes. Hence \(V=0\).

Conversely, assume full rational rank and \(0\ne V\in S\cap K\). The set

\[
J_V=\{\beta:V\beta\ne0\}
\]

is infinite, and its incidence vectors escape every fixed finite integral set. After taking a subsequence, one fixed \(E_i\) has \(|e_j|=|E_i\beta_j|\to\infty\). By (FC5),

\[
\lambda(E_i,\beta_j)\le\frac2{|e_j|}\longrightarrow0.
\tag{FC7}
\]

The conductor statement can be located on the same negative-intersection side. Put

\[
\kappa_i^\circ
=h^0\!\left(\nu_*\mathcal O_{\overline E_i^\circ}/
\mathcal O_{E_i^\circ}\right),
\]

and let \(q_i\) be the fixed irregularity of a smooth resolution of the normalization. The exact genus jump and normalization bounds are

\[
h^1(\mathcal O_{E_i^+})-h^1(\mathcal O_{E_i^-})
=\frac{W_\beta e^3-w_\beta e}{6},
\qquad
\kappa_i\le h^1(\mathcal O_{E_i})\le\kappa_i+q_i.
\]

The larger of the two \(h^1\) values occurs on the side with negative \(E_i\)-degree. Therefore

\[
\boxed{
\kappa_i^\circ\ge
\frac{|e|(|e|^2-1)}6-q_i.
}
\tag{FC8}
\]

At the same time, the actual Chern budget gives

\[
\frac{\sum_{\beta\in J_V}w_\beta\min(a_\beta,t h_\beta)}
{\sum_\beta w_\beta\min(a_\beta,t h_\beta)}
\longrightarrow0.
\tag{FC9}
\]

Equations (FC7)–(FC9) identify the geometric degeneration needed for an exceptional lift difference: conductor growth and local threshold collapse, on a family negligible for the normalized Chern tail. They do not assert that threshold collapse is impossible. The weighted logarithmic inequalities still carry the shrinking factors \(\min(a_\beta,t h_\beta)\), and no uniform coefficient \(\epsilon_i\) has been extracted from them.

In particular, whenever \(|e_j|>2\), the negative-side boundary is not log canonical near the relevant exceptional locus. It therefore cannot be a normal exceptional divisor of an actual primitive type-III contraction. This does not prove that the transform loses every possible type-III contraction: actual nonnormal type-III exceptional divisors can fail to be log canonical. Fixed rational normalization type does not supply a positive uniform threshold.

## Finiteness over one birational target

Let \(g_0:Y_0\to T\) be a projective crepant birational morphism from a smooth projective Calabi–Yau threefold. Suppose

\[
Y_0\dashrightarrow Y_1\dashrightarrow Y_2\dashrightarrow\cdots
\tag{FC10}
\]

is a strictly \(D\)-negative smooth flop sequence, and every step is vertical for the current morphism to \(T\). Then the sequence is finite.

The preservation of the target is an actual morphism statement. Write one step as

\[
Y_j\xrightarrow{f_j}Z_j\xleftarrow{f_j^+}Y_{j+1}.
\]

Every irreducible component of a nontrivial \(f_j\)-fiber is vertical for \(g_j\). Since the fibers are connected, \(g_j\) is constant on each fiber. The image of \((f_j,g_j)\) in \(Z_j\times T\) projects properly, quasi-finitely and birationally to the normal variety \(Z_j\); it is therefore isomorphic to \(Z_j\). Hence

\[
g_j=h_j\circ f_j,\qquad
g_{j+1}=h_j\circ f_j^+
\tag{FC11}
\]

are morphisms to the same \(T\). This also preserves the image in \(T\) of each fixed prime.

[Kawamata, *On the cone of divisors of Calabi–Yau fiber spaces*, Theorem 2.5](https://arxiv.org/pdf/alg-geom/9701006#page=8) gives only finitely many marked minimal models over a normal three-dimensional birational base. Each model in (FC10) is one of them. No marked model can repeat, since at every step

\[
c_2(Y_j)D_j-c_2(Y_{j+1})D_{j+1}
=2w_{\beta_j}(-D_j\beta_j)>0.
\tag{FC12}
\]

This proves termination. In particular, every conductor dimension of a fixed prime takes values in a finite set among these models. No normality assumption is needed.

There is a direct contained-tail consequence. Suppose the support is a union of \(g_0\)-exceptional primes, each mapping either to a point or to a curve whose normalization has positive genus. If every later flop center is contained in that support, all its rational curve components are vertical: a rational curve cannot dominate a positive-genus curve. Equation (FC11) preserves this situation inductively, so the tail terminates.

For an arbitrary contained tail, its first escape from this argument must instead dominate a rational image curve of the exceptional locus. After such a horizontal flop, the rational map to \(T\) need not remain a morphism. Keeping the same exceptional valuations is weaker than keeping a morphism to the same target.

## A relative-nef choice of seed

The [simultaneous smooth morphism construction](general-reduced-face-geometry.md#exceptional-square-rigidity) realizes the fixed-face contraction by some \(g:Y\to T\). One may make a further finite seed change so that \(D\) is \(g\)-nef.

For a birational morphism, every divisor is relatively effective, since the generic fiber is a point. The relative class of an absolutely closed movable divisor belongs to the closed relative movable cone. The finite relative chamber decomposition from Kawamata's Theorems 2.3–2.5 covers that cone by relative nef cones; thus finitely many \(D\)-flops over \(T\) reach a \(g\)-nef model. This uses relative effectivity, and does not make \(D\) absolutely effective.

Choose an ample \(H\) on this model. Every \(D+tH\), \(t>0\), is \(g\)-ample. The first flop of its actual selected history is therefore horizontal over \(T\). If that first center is contained in the fixed support, it must dominate a rational exceptional image curve.

This identifies where the fixed-target proof can first fail. It does not transfer an eventual-containment assumption from another history to the newly selected one. Nor does it make any subsequent flop vertical after the first horizontal escape.

## Termination inside a weak del Pezzo prime

There is a contained-tail theorem which does not need a fixed ambient contraction.

**Proposition.** Let \(E_0\) be a normal rational divisor with Du Val singularities on a smooth projective Calabi–Yau threefold. Assume

\[
-K_{E_0}\ \text{is nef},\qquad K_{E_0}^2>0.
\tag{FC13}
\]

Let a strictly \(D\)-negative smooth rank-one flop sequence have every exceptional curve contained in the current strict transform \(E_j\). Then the sequence terminates. The class \(D\) may be real.

The normality assumption is imposed only at the start. We prove its propagation, rather than requiring it throughout.

### The negative step

Inversion of adjunction makes \((X_j,E_j)\) purely log terminal whenever \(E_j\) is normal Du Val. Adjunction gives \(E_j|_{E_j}=K_{E_j}\). Thus (FC13) makes every contained exceptional curve have nonpositive \(E_j\)-degree.

If the wall degree is negative, the ambient flop is the \((K_{X_j}+E_j)\)-flip. It preserves the plt condition, so \(E_{j+1}\) is normal. It is Cartier in a smooth threefold, hence Gorenstein; its klt surface singularities are therefore Du Val.

Here the induced map of surfaces is an actual \(K_{E_j}\)-negative contraction. To justify this, normalize the image of \(E_j\) in the common contraction and call it \(B\). On the crepant resolution \(S_j\to E_j\), the exceptional curves of \(S_j\to B\) have a negative-definite intersection matrix. Those exceptional over \(E_j\) have canonical degree zero; the others have negative canonical degree. Adjunction makes them respectively \((-2)\)- and \((-1)\)-curves. Successively contracting the \((-1)\)-curves leaves a negative-definite ADE configuration. Hence \(B\) is Du Val.

The morphism \(E_{j+1}\to B\) cannot contract a curve. Its canonical divisor would have positive degree on every such curve, whereas

\[
K_{E_{j+1}}-h^*K_B
\]

is effective exceptional over the canonical surface \(B\). If this divisor is nonzero, its square is negative, contradicting positive intersection with every component; if it is zero, all those canonical degrees are zero. Thus \(E_{j+1}\simeq B\).

The contraction preserves nefness of the anticanonical divisor. Indeed, if \(E_j\to B\) has discrepancy divisor \(R\ge0\), then

\[
g^*(-K_B)=-K_{E_j}+R.
\]

Its degree on every uncontracted curve is nonnegative. The cube, equal to \(K_E^2\), increases. All surfaces in this argument remain rational.

Since both endpoint surfaces have \(h^1(\mathcal O_E)=0\), the genus-jump formula gives

\[
e=E_j\beta_j<0
\quad\Longrightarrow\quad
e=-1,\qquad W_{\beta_j}=w_{\beta_j}.
\tag{FC14}
\]

Therefore \(E_{j+1}^3=E_j^3+W_{\beta_j}\ge E_j^3+1\). A rational weak del Pezzo surface with Du Val singularities has degree at most nine: its crepant smooth resolution is rational and has \(K^2=10-\rho\le9\). There are consequently at most

\[
9-E_0^3
\tag{FC15}
\]

negative-degree steps.

### The zero-degree tail

At an \(E_j\)-trivial step, the flop is crepant for the plt pair \((X_j,E_j)\). Both boundary surfaces are crepant partial resolutions of the same Du Val surface near the center. They retain the weak del Pezzo property. Their anticanonical rings agree, so throughout a tail of these steps they have one fixed anticanonical model and one fixed minimal resolution \(S\), with \(K_S^2>0\).

Choose an integral basis \(B_1,\ldots,B_\rho\) for the ambient numerical divisor lattice, transported by strict transform. Pull the restrictions to \(E_j\) back to \(S\), obtaining \(u_{a,j}\in\operatorname{NS}(S)\). The polarized cubic flop formula, with \(E_j\beta_j=0\), preserves

\[
u_{a,j}^2=B_{a,j}^2E_j,\qquad
K_Su_{a,j}=E_j^2B_{a,j}.
\tag{FC16}
\]

Hodge index makes \(K_S^\perp\) negative definite. Fixed square and fixed \(K_S\)-degree therefore allow only finitely many integral \(u_{a,j}\). There are only finitely many tuples of restrictions of the chosen ambient basis, and hence finitely many restrictions \(u_{D,j}\), even when the coefficients of \(D\) in that basis are irrational.

On a common threefold resolution of a directed step, negativity gives

\[
R=p^*D_j-q^*D_{j+1}\ge0.
\]

Restrict to the strict transform of \(E_j\) and push to \(S\). The result is

\[
u_{D,j}-u_{D,j+1}\ge0.
\tag{FC17}
\]

It is nonzero. The strict transform of an old contracted curve on \(S\) has negative degree for the old restriction. Its image on the new surface is either a point, giving degree zero, or a new contracted curve, giving positive degree. Thus the two numerical restriction classes cannot agree.

Pairing (FC17) with a fixed ample class on \(S\) strictly decreases through a finite set of possible values. The zero-degree tail is finite, proving the proposition.

This argument admits reducible flop loci and the general local spectrum. It does not assert that an arbitrary rational conic exceptional surface satisfies (FC13). In particular, positive \(K_E^2\) alone does not imply that \(-K_E\) is nef.

## An attained Chern-null ray and incident divisorial walls

The next statement takes place on one fixed smooth model; it must not be applied to an unattained movable \(D\).

Let \(0\ne\alpha\) be nef with \(c_2(X)\alpha=0\), and let \(E\to C\) be a type-III contraction whose general conic fiber has class \(F\). Suppose

\[
\alpha F=0.
\]

Then

\[
\boxed{\alpha|_E\equiv0.}
\tag{FC18}
\]

Indeed, \(\alpha\) descends through the contraction. Its restriction is pulled back from the base curve, of some degree \(b\ge0\). Hence

\[
\alpha^2E=0,\qquad \alpha E^2=-2b.
\]

Apply the established reduced-divisor logarithmic inequality to \(L_t=\alpha+tH\). Its Chern degree tends to zero. Since \(\alpha^2E=0\), the numerator of the transverse quotient is \(O(t^2)\), while \(L_t^3\) is bounded below by a positive multiple of \(t^2\). Thus that quotient stays bounded, and the logarithmic estimate gives \(\alpha E^2\ge0\). This forces \(b=0\).

If \(X\) itself is nonfibered, only finitely many type-III walls can contain the ray of \(\alpha\). Otherwise [Uehara, Proposition 1.10](https://arxiv.org/pdf/math/0312498) supplies a nonzero nef effective sum of exceptional primes from an infinite collection. Each summand is annihilated by the nonzero pseudoeffective-dual functional \(\alpha H\), by (FC18). The sum is therefore nonbig. Accepted rational semiampleness gives a fibration on \(X\), a contradiction.

This argument uses Uehara's nef sum on the original threefold. A mere numerical dependence among primes would only give a movable class, and its fibration after flops need not be a fibration on \(X\): [nonfiberedness is not birationally invariant](general-semiample-reduction.md#birational-boundary). No Picard-rank numerical bound for the number of incident walls is asserted here.

Thus the infinite-wall alternative in [the high-rank arithmetic theorem](general-arithmetic-null-cone-selection.md), when applied at an attained nef Chern-null ray, must approach through divisorial walls not containing that ray, unless the infinite collection consists of small walls. Finiteness of incident walls does not imply finiteness in a neighborhood.

## The rational-center obstruction

For a normal type-III conic divisor \(E\to\mathbb P^1\), the image of the ambient divisor space in \(N^1(E)\) is spanned by \(K_E\) and the fiber class \(F\). If \(p=DF\), write

\[
D|_E\equiv-\frac p2K_E+bF.
\]

Using \(K_EF=-2\) and \(F^2=0\) gives

\[
\boxed{
ED^2+pE^2D+\frac{E^3}{4}p^2=0.
}
\tag{FC19}
\]

For a horizontal curve \(C'\subset E\), put \(m=FC'>0\) and \(e=EC'\). Then \(DC'=-pe/2+bm\). The two-dimensional image of the curve cone of \(E\) has at most one boundary ray besides the fiber ray. This constrains the first contained horizontal escape from a relatively nef seed, but does not bound \(e\) or \(m\). After that flop, the morphism \(E\to\mathbb P^1\) can be lost, so the same two-ray description cannot simply be iterated.

The available reflection results do not create a missing birational symmetry here. For a Calabi–Yau threefold, the deformation roots in [Lutz, *The Morrison Cone Conjecture under Deformation*, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2410.05949#page=2) come from conic models over positive-genus curves. The October 2026 extension, [*Reflection groups on smooth projective threefolds*, Definition 1.4](https://arxiv.org/pdf/2610.32450#page=4), has the same restriction in the Calabi–Yau case because its obstruction bundle is \(\omega_C\). A rational center has no such sections. These reflection actions therefore do not supply an element of \(\operatorname{Bir}(X)\) from recurrence of rational-center escapes.

## Remaining mechanism

Finite birational group supplies the finite fixed-face support, but does not by itself bound the local thresholds of its transforms. Chern-null logarithmic transport controls weighted charges; it has not converted threshold collapse or conductor growth into a contradiction.

The actual termination statements above leave two separate requirements in the general tail: produce a uniform local boundary coefficient, or prevent repeated horizontal escape from every fixed birational target. A normal exceptional divisor of an actual primitive type-III contraction supplies coefficient one; arbitrary nonnormal type-III divisors do not. Unbounded incidence therefore leaves the normal contraction sector, but loss of every contraction has not been proved. Weak del Pezzo geometry closes one contained-tail case, while rational conic centers without that anticanonical positivity remain possible. Even eliminating exceptional lift ambiguity would still leave the noneffective movable accumulation problem on the reduced target.
