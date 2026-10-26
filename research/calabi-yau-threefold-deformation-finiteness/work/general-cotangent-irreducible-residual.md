# Irreducible cotangent residual and formal curvature

Date: 2026-10-27. Status: a proposed classification of the formal connection seen by the residual tensor functor. The differential-core collapse is extended to nonisolated klt threefold germs. The remaining special-linear model is flat, and the remaining orthogonal metric model has constant sectional curvature. These conclusions concern the residual formal model, not the original connection on the smooth locus. They do not exclude either residual group or prove the general finite Jacobian detector. Independent mathematical review remains pending.

This continues the [residual-group reduction](general-cotangent-differential-core.md) and uses the covariant Taylor construction of the [Jacobian detector](general-cotangent-tower-stabilization.md). The companion [orthogonal analysis](general-cotangent-orthogonal-residual.md) studies actual metric consequences, while the [exceptional-boundary analysis](general-crepant-exceptional-boundary.md) studies the connection on a crepant resolution.

## Result

Let \((X,p)\) be a locally algebraic complex Gorenstein canonical threefold germ. Work over its analytic local ring \(R\), put \(E=\Omega_X^{[1]}\), and assume that every reflexive cotangent Schur module \(E_{a,b}\) is MCM. Let

\[
F:\mathscr C\longrightarrow\operatorname{Rep}(H),
\qquad
V=F(E),\qquad W=V^*,
\qquad H\subseteq\mathrm{SL}(V)
\tag{IR1}
\]

be the residual tensor functor. Suppose that \(X\) is not a quotient germ.

The preceding reduction gives analytic Q-factoriality and leaves \(H=\mathrm{SL}_3\), \(H=\mathrm{SO}_3\), or \(H=\mu_3\mathrm{SO}_3\). The following additional restrictions hold.

* For every torsion-free volume-preserving connection supplied by the cotangent depth hypothesis, its scalar differential core is
  \[
  I_D=\mathfrak m_p.
  \tag{IR2}
  \]
  No isolatedness assumption is necessary.
* If \(H=\mathrm{SL}_3\), the formal connection obtained from the covariant curvature jets and \(F\) is flat. In particular, for every \(j\geq0\),
  \[
  F(\nabla^j\mathcal R)=0.
  \tag{IR3}
  \]
* In the orthogonal case, pass to the actual finite component cover if necessary and use an actual perfect symmetric cotangent pairing and its Levi-Civita connection. The corresponding formal metric has constant sectional curvature
  \[
  \kappa=\frac{\operatorname{Scal}_g(p)}6.
  \tag{IR4}
  \]
  Its residual curvature is the space-form tensor, and
  \[
  F(\nabla^j\mathcal R)=0
  \qquad(j\geq1).
  \tag{IR5}
  \]
  The companion metric theorem shows that the actual curvature cannot be parallel in a nonquotient case. Thus \(\nabla\mathcal R\neq0\) on the puncture despite all the vanishings in (IR5).

Here the full covariant derivatives may be replaced by their symmetrization in the derivative slots. The two formulations agree for the vanishing assertions by the Ricci commutation identity.

Thus an actual nonquotient example cannot have arbitrary residual curvature data. All its scalar function jets disappear, while its residual affine or metric geometry is maximally symmetric. The missing implication is still the passage from this residual symmetry to an actual flat or locally symmetric connection.

## Differential core without isolatedness

The Jacobian detector constructs

\[
\tau:R\longrightarrow \mathbf C[[W]]^H,
\qquad
\ker\tau=I_D,
\tag{IR6}
\]

where

\[
I_D=\{f\in R:P(f)\in\mathfrak m_p
\text{ for every scalar differential operator }P\}.
\tag{IR7}
\]

Consequently \(I_D\) is prime. The nonquotient assumption and the detector theorem imply \(J_\omega\subseteq I_D\). Since \(J_\omega\neq0\), the prime \(I_D\) is nonzero.

A klt threefold has quotient singularities away from a closed subset of codimension at least three. After shrinking the germ, every point other than \(p\) is therefore a quotient point. The precise quotient-puncture input is [Greb–Kebekus–Kovács–Peternell, Proposition 9.3](https://www.numdam.org/item/10.1007/s10240-011-0036-0.pdf#page=24).

Scalar differential operators localize, and finite smooth quotients are differentially simple, as proved in the detector note. Hence at any point \(x\neq p\), the localization of the nonzero differential ideal \(I_D\) is the unit ideal: it remains nonzero because the local rings in question are localizations of a domain. Thus the support of \(R/I_D\) is contained in \(\{p\}\). A prime with that support is \(\mathfrak m_p\). This proves (IR2), and therefore

\[
\tau(f)=f(p)
\qquad\text{for every }f\in R.
\tag{IR8}
\]

The argument uses the quotient structure of the puncture, rather than smoothness of that puncture. It therefore also applies when singular curves pass through \(p\).

## Formal connection from covariant jet

The required formal model can be constructed without evaluating \(F\) at an ordinary point of \(X\). For a tensor section \(s\), write

\[
\mathcal T(s)(v)
=\sum_{j\geq0}\frac1{j!}F(D^js)(v,\ldots,v)
\in \mathbf C[[W]]\otimes F(M),
\tag{IR9}
\]

where \(D^j\) denotes the symmetrized covariant derivative. The formal solder matrix \(\mathcal E(v)\), with \(\mathcal E(0)=1\), is already constructed from the curvature jets in the detector note. Its recurrence is the coefficient form of the Jacobi equation; see also [Gavrilov, the theorem and Lemma 3](https://arxiv.org/pdf/1205.2868#page=4).

For clarity, the rest of the formal connection is also recoverable from universal tensor expressions. In the radial parallel frame, use \(\mathcal T(\mathcal R)\) and \(\mathcal E\) to form the coordinate curvature two-form

\[
\widehat{\mathcal F}_v(u,w)
=\mathcal T(\mathcal R)(v)
   \bigl(\mathcal E(v)u,\mathcal E(v)w\bigr).
\tag{IR10}
\]

The radial-gauge connection form is

\[
\mathcal A_v(w)
=\int_0^1 t\,\widehat{\mathcal F}_{tv}(v,w)\,dt.
\tag{IR11}
\]

The integral is coefficientwise formal integration: on each homogeneous coefficient it only divides by a positive integer. Passing from the parallel frame to the coordinate frame gives

\[
\widehat\Gamma
=\mathcal E^{-1}\bigl(d\mathcal E+\mathcal A\mathcal E\bigr).
\tag{IR12}
\]

At an ordinary smooth point these are the usual exponential-coordinate constructions. The radial-gauge identity follows directly from the curvature equation and contraction with the Euler vector field. Every fixed-order coefficient in (IR10)–(IR12) is a universal rational tensor expression in finitely many curvature derivatives. The identities for an ordinary connection therefore hold as identities of tensor sections on the smooth locus, extend reflexively, and remain true after applying \(F\).

It follows that \(\widehat\Gamma\) defines a torsion-free formal connection on the formal vector space \(W\). It is \(H\)-invariant, because every construction above is tensorial. Its curvature and its covariant derivatives at the origin agree with the images under \(F\) of the original curvature derivatives. The same procedure transfers a parallel metric or a parallel volume form to the formal model.

This construction never defines differentiation on the trace quotient. It applies \(F\) separately to genuine tensor sections before assembling the resulting formal coefficients.

## Special-linear model

Assume \(H=\mathrm{SL}(W)\). The homogeneous degree-\(k\) Christoffel coefficient of an invariant torsion-free formal connection is an invariant tensor in

\[
\operatorname{Sym}^kW^*
\otimes\operatorname{Sym}^2W^*\otimes W.
\tag{IR13}
\]

Equivalently it is an equivariant map

\[
\operatorname{Sym}^kW\otimes\operatorname{Sym}^2W
\longrightarrow W.
\tag{IR14}
\]

There is no such nonzero map for any \(k\geq0\). Indeed, the Pieri decomposition of the source has partitions with at most two rows. A polynomial \(\mathrm{GL}(W)\)-representation restricting to the standard \(\mathrm{SL}(W)\)-representation has partition

\[
(r+1,r,r)
\tag{IR15}
\]

for some \(r\geq0\). For \(r\geq1\) this has three nonzero rows. For \(r=0\), its degree is one, whereas the source of (IR14) has degree \(k+2\geq2\). Thus it cannot occur.

Every coefficient of \(\widehat\Gamma\) vanishes. The formal connection is the ordinary flat connection, proving (IR3). This conclusion concerns any of the actual torsion-free volume connections, not a specially chosen connection whose curvature was assumed to vanish.

In particular, any scalar complete contraction of a positive product of covariant curvature derivatives, using the volume tensor and its inverse, has value zero at \(p\). This is a necessary constraint on an actual \(\mathrm{SL}_3\) residual germ; it is not a proof that those scalar functions vanish on a neighborhood.

## Orthogonal model

In the \(H=\mathrm{SO}_3\) case, the tensor section lifts the invariant quadratic form to an actual perfect symmetric pairing of the reflexive cotangent and tangent modules. In the \(\mu_3\mathrm{SO}_3\) case, first use the finite component cover from the preceding note. It is tensor generated, so the cotangent Schur-MCM hypothesis ascends along that cover. A quotient cover would already make the original germ a quotient.

Normalize the metric by an analytic unit so that its metric volume agrees with the chosen generator of \(\omega_X\), and use its Levi-Civita connection. On the quotient puncture this is an ordinary metric and connection on the canonical smooth stack: in finite quotient charts the metric and its inverse extend across codimension two. Thus the connection and Taylor constructions used above apply.

Let \(g_0=F(g)\), and put

\[
q=g_0(v,v).
\tag{IR16}
\]

The transferred formal metric in exponential coordinates is

\[
\widehat g(v)
=\mathcal E(v)^*g_0\mathcal E(v).
\tag{IR17}
\]

It is \(\mathrm{SO}(g_0)\)-invariant. The invariant symmetric tensors on one vector give its form

\[
\widehat g
=A(q)g_0+B(q)\,v^\flat\otimes v^\flat,
\qquad A(0)=1.
\tag{IR18}
\]

The formal Gauss lemma gives \(\widehat g(v,-)=g_0(v,-)\), so

\[
A(q)+qB(q)=1.
\tag{IR19}
\]

The scalar curvature is a scalar contraction of the metric curvature. Tensor compatibility of \(\mathcal T\) and the universal normal-coordinate construction give

\[
\operatorname{Scal}_{\widehat g}
=\tau(\operatorname{Scal}_g)
=\operatorname{Scal}_g(p)
=6\kappa.
\tag{IR20}
\]

The middle equality is exactly the general differential-core collapse (IR8).

To solve this formal radial metric, write \(q=r^2\) and

\[
\psi(r)=r\sqrt{A(r^2)}
=r+O(r^3).
\tag{IR21}
\]

Equation (IR19) puts the metric into the formal polar form \(dr^2+\psi(r)^2g_{\mathbf S^2}\). Its scalar-curvature equation is

\[
-4\frac{\psi''}{\psi}
+2\frac{1-(\psi')^2}{\psi^2}
=6\kappa.
\tag{IR22}
\]

This identity may be checked after adjoining \(r\) and inverting \(r\); the resulting equations are identities of formal power series and are independent of a choice of analytic polar coordinates.

Multiplication by \(\psi^2/2\) shows that

\[
\frac{d}{dr}
\left[\psi\bigl(1-(\psi')^2-\kappa\psi^2\bigr)\right]
=0.
\tag{IR23}
\]

The expression in brackets has zero constant term, so it is zero. Since the formal series ring is a domain and \(\psi'\) is a unit, differentiation now gives

\[
\psi''+\kappa\psi=0,
\qquad
\psi(0)=0,\quad \psi'(0)=1.
\tag{IR24}
\]

Consequently

\[
\psi(r)=
\sum_{n\geq0}
\frac{(-\kappa)^n r^{2n+1}}{(2n+1)!},
\qquad
A(q)=
\left(
\sum_{n\geq0}
\frac{(-\kappa)^n q^n}{(2n+1)!}
\right)^2.
\tag{IR25}
\]

This is the formal metric of constant sectional curvature \(\kappa\), including the flat case \(\kappa=0\). Its curvature is parallel. The curvature-jet comparison following (IR12) proves (IR4)–(IR5).

Only constancy of the transferred scalar curvature was needed. No positivity of a holomorphic metric, analytic convergence of the residual formal model, or classification of actual locally homogeneous metrics is assumed.

## Actual obstruction and remaining gap

The [companion orthogonal analysis](general-cotangent-orthogonal-residual.md#parallel-curvature) proves that actual parallel Ricci, equivalently actual parallel curvature in dimension three, forces quotient uniformization. Its proof splits an actual isotropic metric flag using the rank-one MCM cohomology vanishings, and treats the scalar-Ricci case by an affine space-form developing map whose volume yields a reflexive coframe. It also forces every generic transverse du Val singularity to have type \(A\); the possible degree-three component character is nontrivial transversely only at \(A_2\).

Those are consequences of the actual symmetric pairing, distinct from the formal calculation above.

The [exceptional-boundary theorem](general-crepant-exceptional-boundary.md#result) also gives an actual geometric restriction using only \(E\) MCM. For an isolated germ admitting a smooth projective crepant resolution, a single exceptional prime forces the scalar \(\mu_3\) quotient, even if that divisor was initially allowed to be singular or nonnormal. No connection hypothesis is needed for this conclusion. Q-factoriality identifies the resolution with the ordinary blow-up; relative vanishing makes its exceptional Cartier scheme reduced. A local deformation bound transfers cotangent-depth rigidity to the exceptional del Pezzo surface, forcing it to be smooth. The punctured-Picard torsion theorem and the link sequence then give \(b_2(D)=1\), so \(D=\mathbf P^2\); its normal bundle and formal neighborhood give the scalar quotient.

Thus in this geometric setting a nonquotient residual germ requires at least two exceptional prime divisors. The same companion supplies a conditional pole estimate for a crossing boundary and residue compatibility on double strata. The residual formal model does not replace those actual pole estimates.

The distinction matters because

\[
F(s)=0
\quad\Longleftrightarrow\quad
\phi(s)\in\mathfrak m_p
\text{ for every tensor contraction }\phi:M\to R
\tag{IR26}
\]

for a section \(s:R\to M\). This condition is weaker than \(s=0\). Applying it to every curvature derivative does not create an ordinary vanishing jet at a smooth point of \(X\), and it supplies no developing map on the original puncture.

Nor can one use ordinary analytic uniqueness to infer actual flatness from (IR3) or actual local symmetry from (IR5). The formal coordinates live on \(W\), and the function homomorphism from the actual germ is the constant homomorphism (IR8). They are not a system of formal coordinates for \(R\).

The narrowed missing implication is therefore concrete. In the special-linear case, an actual nonzero curvature tensor would have every covariant derivative invisible under the residual tensor functor. In the orthogonal case, actual nonparallel curvature is necessary, while every positive covariant curvature derivative is invisible. Showing that such behavior contradicts cotangent depth or the actual crepant exceptional geometry would finish the quotient step. The present formal classification does not establish that contradiction.

Continuation on 2026-10-27, thirty-seventh batch: The [orthogonal section analysis](general-cotangent-analytic-rigidity.md) gives an actual quaternion order and harmonic conic cohomology formulation, and distinguishes Brauer triviality from a conic section. [Crepant-model rigidity](general-crepant-partial-extraction.md) adds a geometric constraint for isolated projectively crepant-resolvable germs without identifying formal curvature with actual curvature.
