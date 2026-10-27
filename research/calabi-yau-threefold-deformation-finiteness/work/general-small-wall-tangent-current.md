# A woven tangent current from accumulating small walls

Date: 2026-10-26. Status: actual small-wall accumulation produces a positive closed woven current on the projectivized cotangent bundle, directed by its tautological distribution, with an explicitly determined rational numerical class. The full Chern face also gives a discrete area constraint on curves detected by its rational part. The deductions await independent mathematical review. Neither a holomorphic foliation, a curve-height upper bound, local finiteness of small walls, nor rational selection is proved.

## Result

Retain the smooth strict projective Calabi–Yau residual of [divisorial-wall separation](general-divisorial-wall-separation.md):

\[
\alpha\text{ is nef},\quad
\nu(\alpha)=2,\quad
\alpha^2=\kappa c_2(X),\quad\kappa>0,\quad
c_2(X)E>0\text{ for every prime divisor }E.
\tag{TW1}
\]

Fix an integral ample class \(H\). Suppose distinct primitive small-contraction walls admit nef and big supporting classes \(A_j\) with

\[
A_j\longrightarrow\alpha.
\tag{TW2}
\]

Choose an irreducible contracted curve \(C_j\) on each wall and put \(h_j=HC_j\). Then

\[
h_j\longrightarrow\infty,\qquad
\frac{[C_j]}{h_j}\longrightarrow
\frac{c_2(X)}{Hc_2(X)}
\quad\text{in }N_1(X)_{\mathbb R}.
\tag{TW3}
\]

Use the quotient convention for

\[
\pi:P=\mathbf P(\Omega_X^1)\longrightarrow X,
\qquad \xi=c_1(\mathcal O_P(1)).
\tag{TW4}
\]

Each \(C_j\simeq\mathbf P^1\) has a tangent lift \(\widehat C_j\subset P\), equivalently the lift defined by the quotient \(\Omega_X^1|_{C_j}\twoheadrightarrow\Omega_{C_j}^1\). A subsequence satisfies

\[
\frac{[\widehat C_j]}{h_j}\rightharpoonup\widehat T,
\tag{TW5}
\]

where \(\widehat T\ne0\) is a positive closed current of bidimension \((1,1)\). It is woven and is directed by the rank-three tautological distribution

\[
\mathcal V_1=(d\pi)^{-1}\bigl(\mathcal O_P(-1)\bigr)
\subset T_P,
\tag{TW6}
\]

where \(\mathcal O_P(-1)\subset\pi^*T_X\) is the dual of the universal quotient. Its numerical class is exactly

\[
\boxed{
(b\xi+\pi^*D)\,[\widehat T]
=\frac{c_2(X)D}{Hc_2(X)}
\quad(b\in\mathbb R,\ D\in N^1(X)_{\mathbb R}).
}
\tag{TW7}
\]

In particular,

\[
\xi[\widehat T]=\pi^*\alpha[\widehat T]=0,
\qquad
H[\pi_*\widehat T]=1.
\tag{TW8}
\]

Here *woven* means that locally the current is exhausted by positive averages of integration currents on holomorphic disks; the disks need not be disjoint or define one line field. This is the conclusion called weak laminarity in the primary theorem used below.

Thus actual small walls realize the [projective-bundle supporting functional](general-null-holonomy-selection.md#a-supporting-functional-on-the-projective-bundle) by limits of tangent lifts of rational curves. In the full-holonomy residual, that functional is strictly positive on every prime divisor of \(P\). The new realization has geometric disk structure and a tautological direction condition; it is not merely a numerical curve functional.

## Smooth rational components and degree escape

For a small crepant contraction from a smooth threefold with trivial canonical bundle, the target has Gorenstein terminal, hence rational, singularities. Therefore \(R^1f_*\mathcal O_X=0\). The reduced exceptional fiber has vanishing \(H^1(\mathcal O)\): by formal functions, the inverse limit of the first cohomology of its infinitesimal thickenings is zero, and the transition maps are surjective since their kernels have one-dimensional support. The same holds for the map to the reduced fiber. Restriction to any irreducible component again surjects on first cohomology. Each integral component consequently has arithmetic genus zero, and is a smooth \(\mathbf P^1\).

This reasoning permits a connected reducible fiber and any of its irreducible components. It does not identify the whole primitive contraction with a single-curve flop. The local moment bounds in [the simple-flop charge note](general-small-flop-local-charge.md) retain that separate restriction.

Normalize \(\gamma_j=[C_j]/h_j\). The slice

\[
\{\gamma\in\overline{\operatorname{NE}}(X):H\gamma=1\}
\tag{TW9}
\]

is compact. Since \(A_jC_j=0\), any limit \(\gamma\) of \(\gamma_j\) satisfies \(\alpha\gamma=0\). The [null Mori-ray theorem](general-null-current-numerical-ray.md#identification-of-the-exposed-face) identifies the only such point of (TW9) as \(c_2(X)/(Hc_2(X))\). Thus the whole numerical sequence converges as in (TW3).

There are only finitely many integral numerical curve classes in the compact truncated cone \(\{\gamma\in\overline{\operatorname{NE}}(X):H\gamma\le M\}\). Distinct primitive walls have distinct contracted extremal rays, so their chosen actual curve classes cannot repeat. This proves \(h_j\to\infty\).

In particular the conclusion supplied by wall accumulation is

\[
\frac{\alpha C_j}{HC_j}\longrightarrow0.
\tag{TW10}
\]

It does not assert \(\alpha C_j\to0\). This distinction remains essential for the tautological and lattice consequences below.

## Compactness of the tangent lift

The quotient defining \(\widehat C_j\) gives

\[
\xi\widehat C_j=\deg\Omega_{\mathbf P^1}^1=-2,
\qquad
\pi^*D\,\widehat C_j=DC_j.
\tag{TW11}
\]

Choose an integer \(a>0\) so large that \(\mathcal O_P(1)\otimes\pi^*\mathcal O_X(aH)\) is ample, and choose a positive representative of its first Chern class. The mass of the normalized tangent lift is

\[
\frac{(\xi+a\pi^*H)\widehat C_j}{h_j}
=a-\frac2{h_j}\longrightarrow a.
\tag{TW12}
\]

Compactness of positive closed currents gives (TW5). Pushforward commutes with weak convergence, and its \(H\)-mass is one, so the limit is nonzero. Pairing (TW11) with smooth representatives and using (TW3) proves (TW7), since every numerical divisor class of \(P\) is uniquely of the form \(b\xi+\pi^*D\).

Every lift \(\widehat C_j\) is tangent to \(\mathcal V_1\). If a local smooth \((1,0)\)-form \(\theta\) annihilates \(\mathcal V_1\), then integration of any nonnegative compactly supported multiple of \(i\theta\wedge\bar\theta\) against \([\widehat C_j]/h_j\) is zero. Passing to the weak limit proves the same statement for \(\widehat T\). This is the asserted direction condition.

## Woven structure from rational parametrization

The additional analytic input is [Dinh, *Suites d'applications méromorphes multivaluées et courants laminaires*, Theorem 5.1, printed p. 16](https://arxiv.org/pdf/math/0309421#page=16): normalized integration currents of holomorphic images of \(\mathbf P^s\) in a projective manifold have weakly laminar cluster limits. In the present case \(s=1\), and \(\widehat C_j\simeq\mathbf P^1\) embeds in the fixed projective manifold \(P\). Its volume in (TW12) is asymptotic to \(ah_j\), so that theorem applies to (TW5).

The direction condition also holds for almost every disk in the local representation. Indeed, the nonnegative integral of \(i\theta\wedge\bar\theta\) over those disks has average zero. Using a local frame of annihilators of \(\mathcal V_1\) shows that almost every disk is tangent to \(\mathcal V_1\). A nonvertical disk therefore projects to a holomorphic curve whose tangent line is the point of \(P\) carried by the lift.

The analogous application directly to \(C_j\subset X\) makes \(T=\pi_*\widehat T\) a woven positive closed \((2,2)\)-current, with numerical class \(c_2(X)/(Hc_2(X))\). No convergence or regularity of the Ricci-flat family is required for either construction.

There is no claim that the woven disks are pairwise disjoint, that their projection specifies a single tangent direction almost everywhere on \(X\), or that the direction extends to a coherent rank-one subsheaf. The theorem's stronger laminar conclusion is for hypersurfaces; these lifted curves have codimension four in \(P\).

## A necessary cotangent-twist threshold

For \(\lambda>0\), set

\[
A_\lambda=\xi+\lambda\pi^*\alpha.
\tag{TW13}
\]

For every smooth rational curve \(C\subset X\), its tangent lift gives the necessary condition

\[
\boxed{
A_\lambda\text{ nef}\quad\Longrightarrow\quad
\alpha C\ge\frac2\lambda.
}
\tag{TW14}
\]

This follows by pairing with \(\widehat C\), whose degree is \(-2+\lambda\alpha C\). Consequently, a sequence of actual rational curves with \(\alpha C_j\to0\), or one actual rational \(\alpha\)-null curve, rules out every finite nef twist of this form. The normalized limit (TW7) alone does not do so: it has \(A_\lambda\)-degree zero for every \(\lambda\), which is compatible with nefness.

Thus (TW14) supplements the earlier [intersection threshold](general-prime-free-null-selection.md#a-necessary-tautological-threshold), while (TW10) explains why small-wall accumulation by itself does not violate it.

## A discrete constraint from the full face

Put \(F=\operatorname{Nef}(X)\cap c_2(X)^\perp\) and \(U=\operatorname{span}_{\mathbb R}F\). The [square-fiber theorem](general-square-fiber-rationality.md) supplies the intrinsic Lorentz form

\[
uv=B(u,v)c_2(X),
\qquad
B\text{ has signature }(1,\dim U-1),
\tag{TW15}
\]

and identifies \(F\) with one closed future cone. Assume the no-selector branch, and let \(L\) be the real span of \(U\cap N^1(X)_{\mathbb Q}\). Then \(B|_L\) is negative definite. Choose a future vector

\[
\alpha_0\in U\cap L^{\perp_B},\qquad B(\alpha_0,\alpha_0)=1.
\tag{TW16}
\]

Such a vector exists by orthogonal projection away from the negative subspace. When \(\dim U-\dim L=1\), its positive ray is canonical. In all cases \(\alpha_0\) is a nef numerical-dimension-two class.

For an effective curve \(C\), let \(\ell_C\in L\) represent its restricted functional by

\[
B(\ell_C,l)=Cl\quad(l\in L).
\tag{TW17}
\]

The restriction of \(C\) to \(U\) is nonnegative on \(F\). Lorentz self-duality, or testing directly against \(\alpha_0+v\) for every \(v\perp_B\alpha_0\) with \(B(v,v)=-1\), gives

\[
\boxed{
(\alpha_0C)^2\ge -B(\ell_C,\ell_C).
}
\tag{TW18}
\]

Choose an integral basis \(l_1,\ldots,l_s\) of the saturated lattice in \(L\), and write \(G=(B(l_i,l_j))\). This is a rational negative definite matrix. For \(z_C=(Cl_1,\ldots,Cl_s)\in\mathbb Z^s\),

\[
-B(\ell_C,\ell_C)=-z_C^{\mathsf T}G^{-1}z_C.
\tag{TW19}
\]

If \(L\ne0\), positive definiteness gives a fixed number

\[
\mu_L=\min_{0\ne z\in\mathbb Z^s}
\left(-z^{\mathsf T}G^{-1}z\right)>0.
\tag{TW20}
\]

Therefore

\[
\boxed{
0\le\alpha_0C<\sqrt{\mu_L}
\quad\Longrightarrow\quad
Cl=0\text{ for every }l\in L.
}
\tag{TW21}
\]

More generally, bounded \(\alpha_0\)-area allows only finitely many restrictions \(C|_{L\cap N^1(X)_{\mathbb Z}}\). This follows from (TW18)–(TW19) and finiteness of lattice points in an ellipsoid. When \(L=0\), the assertion about vanishing on \(L\) is vacuous and no positive lower bound is supplied.

Thus arbitrarily small rational-curve areas, if they obstruct (TW14), eventually become invisible to the entire rational part of the face. The statement concerns actual integral curve classes. It does not bound their components transverse to \(U\), and hence does not bound \(HC\).

## Compatible lift through every jet level

The construction retains all finite orders of tangent information. Define the directed Semple tower by

\[
X_0=X,\quad \mathcal V_0=T_X,\qquad
X_k=\mathbf P(\mathcal V_{k-1}^*),\qquad
\mathcal V_k=(d\pi_k)^{-1}\bigl(\mathcal O_{X_k}(-1)\bigr),
\tag{TW22}
\]

with \(\pi_k:X_k\to X_{k-1}\), and write \(\xi_i\) also for the pullback of the \(i\)-th tautological class to a higher level. Every curve lift \(C_j^{(k)}\simeq\mathbf P^1\) is still an immersion, since its projection to the embedded \(C_j\) is an isomorphism. Inductively,

\[
\xi_i C_j^{(k)}=-2\quad(1\le i\le k),
\qquad
\pi_{k,0}^*H\,C_j^{(k)}=h_j.
\tag{TW23}
\]

An ample class at level \(k\) can be chosen as \(\xi_k\) plus a sufficiently large multiple of a pulled-back ample class at level \(k-1\). Its degree on \(C_j^{(k)}\) is therefore \(a_kh_j-b_k\), with fixed \(a_k>0\) and \(b_k\). Positive-current compactness and a diagonal subsequence give compatible nonzero limits \(T_k\), with \((\pi_k)_*T_k=T_{k-1}\). At each fixed level Dinh's theorem applies again, and the same direction argument gives a woven \(\mathcal V_k\)-directed current. Its complete numerical divisor functional is

\[
\boxed{
\left(\sum_{i=1}^k b_i\xi_i+\pi_{k,0}^*D\right)[T_k]
=\frac{c_2(X)D}{Hc_2(X)}.
}
\tag{TW24}
\]

This is a compatible family of currents on finite projective towers. No convergence of infinite jets, uniform estimate as \(k\to\infty\), or holomorphic line field on \(X\) is asserted. The possible degeneration of the lifted disks in vertical directions is not controlled by (TW24).

## Remaining geometric step

In the high-Picard nonfibered residual, [divisorial-wall separation](general-divisorial-wall-separation.md#the-remaining-small-wall-alternative) supplies sequences satisfying (TW2), so the woven tangent current above must exist. The [local charge theorem](general-small-flop-local-charge.md) separately controls simple-flop Chern and cubic moments and the deformation deficit caused by large pagoda width.

The outstanding step is to use this extra current direction, actual contraction geometry, or a new global bound to control curve height or produce a rational nef class. Woven structure is a local integral representation, not a covering family of compact algebraic curves. The tautological distribution has rank three, not rank one. Neither it nor numerical equality with the Chern ray supplies the missing global foliation.
