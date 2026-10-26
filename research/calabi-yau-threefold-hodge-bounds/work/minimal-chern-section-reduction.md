# Section geometry of a minimal Chern class

Date: 2026-10-22. Scope corrected: 2026-10-27. Status: deductions from smooth movable termination, the Chern envelope and nef-volume equality, pending separate review. The bounded-volume alternatives and existence of a negative-Chern fixed prime remain unchanged. Restricting that prime's Chern degree to $\{-6,-4,-2\}$ requires an additional floor after [the Type III source correction](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor).

## Result

Work in the residual class of smooth strict projective Calabi–Yau threefolds with $\rho>36$ and with no fibred smooth flop model. Write

$$
\kappa(D)=\min_j c_2(X_j)D_j
$$

for the intrinsic Chern value on an integral closed movable class. Every nonzero such class has a big nef endpoint and a positive even value of $\kappa$. Let

$$
m=\min\{\kappa(D):0\ne D\in\overline{\operatorname{Mov}}^1(X)\cap N^1(X)_{\mathbf Z}\}>0,
\tag{1}
$$

and choose a smooth nef endpoint $Y$ and an integral nef big divisor $L$ realizing $c_2(Y)L=m$. The argument also applies if the minimum is taken over an enlarged collection allowing smooth deformation, provided the selected class still belongs to the stated residual case.

The complete system of $L$ has the following alternatives.

* If $h^0(Y,L)=1$, then $L^3\le5$.
* If $|L|$ has no fixed divisor and is composed with a pencil, then $h^0(Y,L)=2$ and $L^3\le11$.
* If $|L|$ has a nonzero fixed divisor and $h^0(Y,L)\ge2$, some fixed prime $E$ has $c_2(Y)E<0$. If every negative-Chern fixed prime satisfies $c_2(Y)E\ge-6$, its value lies in $\{-6,-4,-2\}$.
* Otherwise $|L|$ has no fixed divisor and its rational map has image of dimension at least two.

The first two alternatives give the existing bounded-volume, hence birational and Hodge-bounded, branch. More generally, $h^0(Y,L)\le2$ already implies $L^3\le11$, whether or not the system has a fixed part. The last two alternatives are the remaining geometric issue; the result does not assert that either is impossible.

## Accepted input and arithmetic minimum

The rational closed-movable realization theorem in [small-wall-nef-trace-production.md](small-wall-nef-trace-production.md) supplies a smooth nef endpoint. In the present nonfibred residual, its nonzero integral nef class is big: otherwise accepted semiampleness would produce a fibration. Its Chern value is positive, since a big Chern-null nef class belongs to the classified branch with $\rho\le36$, as recorded in [integral-movable-chern-selection.md](integral-movable-chern-selection.md#no-movable-differences-in-the-high-rank-residual).

Riemann–Roch makes every integral Chern degree even. Therefore the nonempty set in (1) consists of positive even integers and has an attained minimum. The envelope is homogeneous and concave, hence superadditive, and its value agrees with $c_2(Y)$ exactly on the nef cone of $Y$ by [chern-envelope-rational-fan.md](chern-envelope-rational-fan.md).

In particular, a minimizing class is an atom of the actual integral movable semigroup: if $L=A+B$ with both $A$ and $B$ nonzero integral closed movable, then

$$
m=\kappa(L)\ge\kappa(A)+\kappa(B)\ge2m,
$$

a contradiction. It is therefore primitive. On any rational nef cone containing it, this is the corresponding Hilbert-basis obstruction to additive decomposition. This observation gives no upper bound on the degree of the atom.

Nef-big vanishing and Riemann–Roch give the stronger section identity

$$
12h^0(Y,L)=2L^3+m.
\tag{2}
$$

Thus the cubic congruence is $L^3\equiv-m/2\pmod6$, but the actual number of sections matters beyond that congruence. If $h^0(Y,L)\le r$, then $m\ge2$ gives

$$
L^3\le6r-1.
\tag{3}
$$

In particular, $h^0=1$ gives $L^3\le5$, and $h^0\le2$ gives $L^3\le11$. These uniform integral volume bounds imply birational and Hodge boundedness by [movable-volume-saturation.md](movable-volume-saturation.md). They do not require a nonpositive cube on the starting model.

## A fixed divisor forces a negative-Chern prime

Suppose $h^0(Y,L)\ge2$, and write the complete linear system as

$$
|L|=|M|+N,
\tag{4}
$$

where $N$ is its effective fixed divisor and $|M|$ has no fixed divisor. The class $M$ is nonzero, integral and movable: the complete system has at least two sections, so it cannot have zero moving part. Multiplication by the fixed section identifies $H^0(Y,M)$ with $H^0(Y,L)$.

By global minimality and the envelope inequality,

$$
c_2(Y)M\ge\kappa(M)\ge m,
\qquad
c_2(Y)N=m-c_2(Y)M\le0.
\tag{5}
$$

Assume every prime component of $N$ has nonnegative Chern degree. Equation (5) forces

$$
c_2(Y)N=0,
\qquad
c_2(Y)M=\kappa(M)=m.
\tag{6}
$$

The exact envelope equality criterion now makes $M$ nef on this same $Y$. It is big in the residual case. Apply nef-big vanishing and Riemann–Roch separately to $M$ and $L$. Their equal section counts and equal Chern degrees yield

$$
M^3=L^3.
\tag{7}
$$

This equality is a consequence of (6) and the section identity; removing the fixed part of a degree-one system does not preserve asymptotic volume in general.

Since $L-M=N$ is effective, volume monotonicity and (7) show that the volume is constant on the segment from $M$ to $L$. Both endpoints are nef and big. The equality case of nef-volume concavity, used in [chern-movable-escape.md](chern-movable-escape.md), implies that they are numerically proportional. Their equal cubes then give $M\equiv L$. A nonzero effective divisor cannot be numerically trivial, since its intersection with the square of an ample divisor is positive. Hence $N=0$.

Consequently, a nonzero fixed part must contain a prime with negative Chern degree. Parity gives the unconditional conclusion

$$
\boxed{N\ne0\Longrightarrow
\text{some prime }E\subset\operatorname{Supp}N
\text{ has }c_2(Y)E\in2\mathbf Z_{<0}.}
\tag{8}
$$

Such an $E$ is not a closed movable class, because the Chern functional is nonnegative on that cone. In particular, it has no movable multiple. Equation (8) selects an actual nonmovable prime from the minimal system; it does not turn that prime into the desired movable selector. If the floor $c_2(Y)E\ge-6$ is available for the selected prime, its value belongs to $\{-6,-4,-2\}$. The [corrected floor proof](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor) covers its specified endpoint class, but arbitrary vertically nonnormal Type III endpoints remain untreated.

If the Chern functional is nonnegative on the entire pseudoeffective cone, this fixed-part alternative is excluded. Divisibility greater than six is sufficient only together with the prime-floor hypothesis on $Y$, as stated in [the corrected divisibility argument](integral-movable-chern-selection.md#divisibility-and-the-prime-floor). The intrinsic minimum $m$ itself is not that divisibility, so the condition cannot be inferred merely from $m>6$.

## A complete pencil has bounded volume

Assume now that $|L|$ has no fixed divisor and its rational map has one-dimensional image. Resolve the base ideal and take Stein factorization. This gives a smooth model $W$ and a morphism with connected fibres $f:W\to C$ to a smooth curve. The moving part of the pulled-back complete system is $f^*A$ for a line bundle $A$ on $C$.

Since $H^1(W,\mathcal O_W)=H^1(Y,\mathcal O_Y)=0$, pullback from $C$ shows that $C\simeq\mathbf P^1$. Write $A\simeq\mathcal O_{\mathbf P^1}(a)$ with $a\ge1$. Completeness and connected fibres give

$$
h^0(Y,L)=h^0(\mathbf P^1,\mathcal O(a))=a+1.
\tag{9}
$$

Pushforward of a general fibre defines a nonzero integral movable class $F$ on $Y$. There is no fixed divisor on $Y$, so the fixed divisor introduced by resolving the base ideal pushes forward to zero. Consequently

$$
L\sim aF.
\tag{10}
$$

Homogeneity and global Chern minimality give

$$
m=\kappa(L)=a\kappa(F)\ge am.
$$

Thus $a=1$, equation (9) gives $h^0(Y,L)=2$, and (2) becomes

$$
\boxed{2L^3+m=24,\qquad L^3\le11.}
\tag{11}
$$

This argument does not claim that the rational pencil is a morphism on a smooth Calabi–Yau flop model. The bounded-volume conclusion follows directly from the complete system and its integral fibre class.

## Remaining geometric requirement

Global positive Chern minimization gives a primitive semigroup atom, but the cubic Riemann–Roch congruence does not bound its section count. The complete system improves the reduction: a small section count or a fixed-divisor-free pencil gives an absolute volume bound, while a fixed divisor forces a negative-Chern prime by (8). The further three-value list is conditional on its floor.

The follow-up [nef-big-pencil-map-bound.md](nef-big-pencil-map-bound.md) narrows the case without fixed divisors: surface image with a **smooth general section** gives a fibred smooth flop model or $L^3\le53$, while a generically finite complete map of degree at least seven gives $L^3\le119$. The remaining map cases have singular general sections or degree at most six.

[negative-chern-prime-short-path.md](negative-chern-prime-short-path.md) restricts a negative prime to four numerical triples and at most two flops only under its specified endpoint hypothesis. Under that hypothesis for the minimizer-directed program, the steps can preserve the nef minimizer except for the tuple $(E\eta,L\eta,N,K)=(-2,1,1,1)$ from the nonnormal cube-one prime. Independently, an already primitive type-II prime of degree seven or eight cannot alone support the entire fixed divisor, at any multiplicity; one fixed plane gives the exchange $(L^3,m)\mapsto(L^3-1,m+2)$.

Multiple fixed supports, higher plane multiplicity, rational type-III endpoints, the nonnormal cube-one exception and the unclassified vertically nonnormal endpoint remain alongside the map cases just specified. No absolute integral selector, high-rank exclusion, or counterexample to the original Hodge statement is obtained.

## Follow-up

For the sufficient bounded-volume objective, [section-preserving volume replacement](section-preserving-volume-replacement.md) now permits a different selector: the minimum positive integral movable volume. Its complete system has no fixed divisor above volume six, with no restriction on the removed fixed support. Removing that support increases the Chern pairing, so this does not solve the intrinsic Chern-minimum problem considered here.
