# A compact Kupka saddle-node forces an Euler sign

## Result

Let \(X\) be a smooth simply connected complex projective threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a nondicritical codimension-one foliation. Suppose its normal line bundle \(N=N_{\mathcal F}\) is nef with

\[
\nu(N)=1,\qquad n(N)=3.
\tag{1}
\]

Assume that \(\mathcal F\) is not a rational pullback of a foliation on a projective surface. If \(\mathcal F\) has a compact smooth elliptic curve \(C_0\) consisting entirely of Kupka points with transverse saddle-node type, then there is an invariant algebraic prime divisor \(B\) such that

\[
N\cdot B^2=0,
\qquad
N|_{\widetilde B}\not\equiv0,
\tag{2}
\]

where \(\widetilde B\) is a resolution of its normalization. The [effective-prime criterion](effective-prime-numerical-dimension-two.md) consequently gives

\[
\boxed{2\le h^{2,1}(X)\le h^{1,1}(X),\qquad e(X)\ge0.}
\tag{3}
\]

Thus a negative-Euler example in the full residual foliation setting has no compact everywhere-Kupka saddle-node component. The zero-restriction irrational ruled strong closure no longer remains an exception to this statement.

The proof combines the new [Bott normality theorem](ruled-bott-normality.md) and [projective residue propagation](ruled-separatrix-residue-chain.md). Its global mechanism is the production of distinct algebraic invariant primes, followed by the finite orthogonal-prime bound. No deformation or smoothing of a contracted threefold is used. The argument is complete under the displayed hypotheses and remains pending independent review.

## Initial algebraic surface

The [strong-separatrix theorem](kupka-strong-separatrix.md) gives a convergent smooth strong surface germ along \(C_0\). Both normal eigenlines of \(C_0\) are torsion: the saddle-node jet makes the weak eigenline torsion, and Calabi–Yau curve adjunction transfers this to the strong eigenline. The scheme-theoretic singular intersection on the strong surface is the reduced curve \(C_0\).

[Pereira, *Closed meromorphic 1-forms*, Theorem 7.13](https://arxiv.org/html/2206.09745#S7.SS6) therefore algebraizes this surface germ, since its rational-pullback alternative is excluded. Write its invariant prime closure as \(A_0\). Its distinguished lift to the normalization is smooth with torsion normal. The global closure is not initially assumed normal or smooth.

The [invariant-surface theorem](singular-invariant-surface.md), using nondicriticalness and (1), makes the normalization of every invariant algebraic prime uniruled. If the restriction of \(N\) to a resolution of \(A_0\) is nonzero, the intersection calculation below already gives (2), with \(B=A_0\).

Suppose instead that its restriction is zero. The [rational-normalization exclusion](kupka-rational-normalization.md) removes rational normalization. Thus the normalization is irrational ruled. Its strong section has normal Bott residue zero. The weak branch cannot be another branch of this same prime: its contribution to the adjunction boundary would have coefficient at least two, whereas the entire residual boundary has ruling degree one. This is the single-branch conclusion in [the ruled-section note](kupka-ruled-section-pencil.md).

The new Bott normality theorem consequently applies with \(s_0=0\). It proves that \(A_0\) itself is a smooth geometrically ruled surface over an elliptic curve, with two disjoint smooth elliptic sections

\[
C_0, H_0,
\qquad
N|_{A_0}\simeq\mathcal O_{A_0},
\qquad
K_{A_0}+C_0+H_0\sim0.
\tag{4}
\]

Both section normal bundles are torsion. The normal connection on \(N_{A_0/X}\) has residues \(0,2\) along these sections.

## Classification at each zero-restriction step

The propagation needs the following classification with its hypotheses checked anew at each step. Suppose an invariant prime \(A\) has numerically trivial restricted \(N\), and is smooth and single-branch near an embedded elliptic Kupka curve \(C\). Assume that the normal of \(C\) in that branch is torsion, the cofactor has order one there, and the normal connection has residue

\[
0\le s<1.
\tag{5}
\]

Its normalization is uniruled by the invariant-surface theorem. Rational normalization is excluded as follows. On a minimal normalization resolution \(T\), effective adjunction gives

\[
L=g^*N\simeq\mathcal O_T(K_T+C+E),
\qquad
M=g^*\mathcal O_X(A)\simeq\mathcal O_T(K_T+\Gamma),
\qquad
0\le\Gamma\le E.
\tag{6}
\]

The last inequality uses the single-branch premise, which removes conductor along \(C\). If \(T\) is rational, the residue sequence for \(K_T+C\) supplies an effective divisor \(Z\sim K_T+C\). Numerical triviality of \(L\) gives \(Z+E\equiv0\), hence

\[
Z=E=\Gamma=0,
\qquad
M\simeq\mathcal O_T(-C).
\]

The pulled-back normal connection is holomorphic away from \(C\) and logarithmic along it with residue \(s\). The line-bundle residue identity gives

\[
c_1(M)+s[C]=(s-1)[C]=0,
\]

contradicting (5) and positivity of the effective curve against an ample divisor. Here the residue convention is the normal variational equation \(du+u\alpha=0\), with \(c_1(M)=-[\operatorname{Res}\alpha]\); see [Pereira, Theorem 3.3](https://arxiv.org/html/2206.09745#S3.SS2).

The normalization is therefore irrational ruled. The [Bott normality theorem](ruled-bott-normality.md) applies because \(s\notin\{1,3\}\). It proves that \(A\) is smooth and geometrically ruled, with cofactor divisor \(C+H\) for a disjoint elliptic section \(H\), and no conductor or resolution defect.

The relevant part of that theorem is stronger than merely constructing a pencil. The residue identity makes \([C]\) a rational linear combination of the residual boundary classes. Every ruling \((-1)\)-curve must then avoid \(C\); reconstruction from a minimal ruled model would make the sole remaining boundary section have negative square if any blowup survived, contradicting that class relation. The remaining possible conductor is a single section. Its two paired branches give Cartier-normal residues \(q-1\) and \(q^{-1}-1\); the global degree formula would require both to equal \(1-s\), forcing \(s=1\) or \(3\). This eliminates the conductor in the range (5).

## Propagation and finiteness

On the smooth ruled surface \(A\), its normal bundle is \(K_A\), of degree \(-2\) on a ruling fiber. The degree-residue identity therefore makes the residue along the other section

\[
t=2-s>1.
\tag{7}
\]

Cofactor order one and flatness give, in local coordinates with \(A=(u=0)\) and \(H=(u=y=0)\),

\[
\omega=y\,du+u\theta,
\qquad
\theta|_A=t\,dy+y\gamma.
\]

Consequently \(d\omega|_H=(1-t)dy\wedge du\ne0\) everywhere. Thus \(H\) is an everywhere-Kupka nondegenerate saddle curve. The second analytic separatrix glues along all of \(H\); its normal line for \(H\) is the inverse of the known torsion normal, by Calabi–Yau adjunction. Its singular intersection is reduced. Pereira's theorem again supplies an invariant algebraic prime \(A_{\mathrm{new}}\).

This new prime is locally single-branch along \(H\). A returning branch would have to be the known branch of the globally smooth \(A\), since a nondegenerate saddle has exactly two separatrices. That would identify the two algebraic prime closures, which is impossible because their chosen germs differ. Its incoming residue is

\[
s_{\mathrm{new}}=\frac1{2-s}.
\tag{8}
\]

If its restricted \(N\) is zero, the preceding classification applies again. Starting with \(s_0=0\), induction gives

\[
s_j=\frac{j}{j+1},
\qquad
\operatorname{Res}(A_j)
=\left\{\frac{j}{j+1},\frac{j+2}{j+1}\right\}.
\tag{9}
\]

The zero-restriction primes \(A_j\) are pairwise distinct: each has one cofactor-boundary residue below one and one above one, and the below-one value identifies \(j\). For \(j=0\), the zero residue is a removable connection singularity on the distinguished cofactor section; it is included in the boundary data.

The [orthogonal-prime theorem](nef-dimension-one.md#orthogonal-surface) permits at most \(\rho(X)-2\) prime divisors with numerically trivial restricted \(N\). It follows from the negative-definite Hodge form on \(N^\perp/\mathbf RN\), together with independence of distinct such prime classes. Thus the construction must reach a prime with positive restricted \(N\), after at most \(\rho(X)-2\) transitions from \(A_0\). This is a global projective finiteness argument; no holonomy convergence assertion substitutes for algebraization.

## Positive terminal restriction

Here is a uniform verification of the mixed intersection in (2). It applies both to an initially positive strong closure and to the first positive prime produced by propagation.

Let \(g:T\to B\subset X\) be a minimal normalization resolution, \(C\subset T\) its distinguished incoming elliptic curve, and

\[
L=g^*N,\qquad M=g^*\mathcal O_X(B).
\]

The torsion normal gives \(C^2=K_TC=0\). Kupka differentiation and Calabi–Yau curve adjunction give \(N|_{g(C)}\simeq\mathcal O_{g(C)}\), so \(LC=0\). Effective cofactor adjunction gives

\[
L=K_T+C+E,
\qquad
M=K_T+\Gamma,
\qquad
\Gamma\ge0,
\qquad
\Gamma\le C+E.
\tag{10}
\]

Since \(LC=0\), equation (10) gives \(EC=0\). Every effective divisor has nonnegative intersection with the nef curve \(C\), and \((C+E)C=0\); hence \(\Gamma C=0\) and

\[
MC=0.
\tag{11}
\]

This version retains a possible returning branch of the initial strong closure. At a propagated terminal prime, single-branch smoothness near \(C\) also gives (11) directly.

Both \(L\) and \(C\) are nonzero nef classes with square zero and zero mutual intersection. The equality case of the surface Hodge index theorem therefore gives \(L\equiv aC\), \(a>0\). Projection formula yields

\[
N\cdot B^2=L\cdot M=aC\cdot M=0.
\tag{12}
\]

Nonzero nef restriction also gives \(NBH_X>0\) for every ample divisor \(H_X\) on \(X\). This proves (2). In particular, this final calculation does not require the separate global hypothesis that \(N\) has degree zero on every singular curve of the foliation.

The effective-prime theorem now constructs a rational nef divisor of numerical dimension two after finitely many smooth projective \(N\)-trivial directed flops. Its associated covering curves would contradict \(n(N)=3\) if it were semiample. The established numerical-dimension-two alternative gives (3).

## Residual scope

In the full canonical residual setting, [the rational-pullback exclusion](foliation-pullback-exclusion.md) supplies the pullback hypothesis. Thus a negative-Euler residual foliation cannot have the compact everywhere-Kupka saddle-node curve assumed here, regardless of the normal torsion order or the monodromy of an elliptic pencil on its initial strong surface.

The argument does not establish semiampleness of \(N\). It does not apply to a curve which is Kupka only generically, with exceptional non-Kupka points; those points can obstruct the smooth semi-global algebraization input and the constant two-section residue argument. It also does not remove arbitrary invariant primes with zero restricted \(N\) when no such compact curve is present. The local punctual-defect problem is untouched, and an absolute Hodge bound still requires further control of the residual geometry and the Picard rank.
