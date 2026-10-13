# Positive deformation weight and a cone obstruction

## Result

Let \(X\) be a smooth strict complex projective Calabi–Yau threefold and \(L\) an ample line bundle. Let \(C(X,L)\) denote the affine cone defined by the full section ring. Its graded first-order deformation space satisfies

\[
\boxed{T^1_{C(X,L)}(j)\simeq H^1(X,T_X\otimes L^j)\quad(j\in\mathbf Z).}
\tag{1}
\]

Two consequences are useful.

* If \(T^1_C(j)=0\) for every \(j>0\), and \(C(X,L)\) has an actual smoothing, a small polarized deformation of \((X,L)\) is a smooth anticanonical divisor on a smooth Fano fourfold. In particular, such smoothable pairs belong, up to deformation, to the bounded class in [filtered-cone-smoothing.md](filtered-cone-smoothing.md).
* For each fixed \((X,L)\), the cone \(C(X,L^q)\) has only conical deformations, and hence is not smoothable, for all sufficiently large \(q\). The threshold here depends on the pair.

Consequently, if \(\rho(X)=1\) and \(L^3>625\), or if \(L=M^q\) with \(q\ge6\) in any Picard rank, smoothability of \(C(X,L)\) requires a nonzero positive-weight space \(T^1_C(j)\). The same necessity holds when \(\pi_1(X)\ne0\). This is a necessary condition, not a sufficient smoothing criterion.

These applications are deductions here from the cited deformation statements, pending independent review. The eventual conical behavior itself is the standard high-Veronese consequence of those statements.

## Deformation space

Kodaira vanishing and Serre duality, including strictness at degree zero, give

\[
H^1(X,L^j)=H^2(X,L^j)=0\qquad(j\in\mathbf Z).
\tag{2}
\]

The cone calculation uses the Atiyah extension

\[
0\longrightarrow\mathcal O_X\longrightarrow E_L
\longrightarrow T_X\longrightarrow0.
\tag{3}
\]

[Coughlan–Sano, §3.3](https://arxiv.org/pdf/1601.02381#page=5) identifies \(T^1_C(j)\) with \(H^1(X,E_L\otimes L^j)\) when the first vanishing in (2) holds in every degree. Twisting (3) and using both vanishings gives (1).

Serre vanishing gives \(H^1(X,T_X\otimes L^j)=0\) for \(j\gg0\). For \(j\ll0\), Serre duality identifies its dual with \(H^2(X,\Omega_X^1\otimes L^{-j})\), which again vanishes. Choose \(q_0\) greater than every absolute nonzero weight at which (1) can be nonzero. For \(q\ge q_0\),

\[
T^1_{C(X,L^q)}(j)
\simeq H^1(X,T_X\otimes L^{qj})=0
\qquad(j\ne0).
\tag{4}
\]

Coughlan–Sano's Proposition 5.2(ii) says that vanishing in every nonzero weight leaves only conical deformations. Their Proposition 5.2(i) says that vanishing in positive weights makes the map from the weighted projective cone's embedded deformation functor to the affine cone's deformation functor formally smooth. Both statements allow full section rings with generators of unequal weights. These are the deformation-functor inputs used below.

## Compactifying an actual smoothing

Choose homogeneous generators of \(R(X,L)\), of weights \(w_i\), and consider the projective cone in \(\mathbf P(w_0,\ldots,w_N,1)\), with last coordinate \(u\). The hyperplane \(u=0\) is \((X,L)\), and the chart \(u\ne0\) is the affine cone.

Suppose the positive-weight spaces vanish and an actual affine smoothing is given. Proposition 5.2(i) lifts its deformation germ to the weighted projective Hilbert functor. One can take finite-dimensional analytic versal spaces for the isolated affine singularity and the projective Hilbert scheme; formal smoothness is smoothness of the induced local analytic morphism, so a smoothing germ lifts after the usual local base change. Equivalently, the compatible formal embedded lift is effective in the projective Hilbert family. This uses the complete deformation functor, not merely a first-order lift.

The intersection with \(u=0\) is a small smooth polarized deformation \((X_t,L_t)\), after shrinking the parameter space. Near the original boundary, the weighted ambient space has trivial stabilizers by the full-ring argument in [filtered-cone-smoothing.md](filtered-cone-smoothing.md), and this remains so in the nearby family. Hence the general compactified fiber \(Y_t\) is smooth near its boundary. It is smooth on \(u\ne0\) because that chart is the prescribed affine smoothing. Its boundary \(X_t\) is an ample Cartier divisor with normal line bundle \(L_t\).

Smooth polarized deformations of a strict Calabi–Yau threefold remain strict Calabi–Yau: the Hodge numbers and topological canonical class persist, and a nonzero canonical section cannot have a nonempty numerically trivial effective divisor on a projective variety. Adjunction and Picard restriction, or the ample-extension theorem, give

\[
-K_{Y_t}=X_t.
\]

Thus \(Y_t\) is a smooth Fano fourfold. The index, volume, and fundamental-group consequences of [filtered-cone-smoothing.md](filtered-cone-smoothing.md) apply to \((X_t,L_t)\). They transfer to \((X,L)\): intersection numbers and fundamental group are constant in a smooth proper family, and integral divisor divisibility is unchanged because \(H^1(\mathcal O)=H^2(\mathcal O)=0\) identifies Picard groups with the integral second-cohomology local system.

## Scope

The high-Veronese threshold in (4) comes from pair-dependent Serre vanishing; it is not uniform over all Calabi–Yau threefolds. The independent cutoff \(q\ge6\) from the preceding note excludes negatively graded smoothings, and here forces positive-weight tangent directions for an unrestricted smoothing. Neither assertion says that all affine cone smoothings are negatively graded.

The bounded Fano conclusion requires actual smoothability and the stated positive-weight vanishing. A negative-weight tangent class may be obstructed, and a positive-weight tangent class need not integrate to a smoothing. No integration is supplied by (1).
