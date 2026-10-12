# Isolated involution data under a flop

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold with \(\rho(X)=2\), equipped with a K3 fibration whose ordinary generic fiber has a free Enriques involution over \(\mathbb C(\mathbb P^1)\). Suppose that the induced involution \(\iota\) has no fixed divisor. The regular extension and fixed-point calculation in [enriques-involution.md](enriques-involution.md#the-zero-divisor-case-is-real) give precisely sixteen isolated fixed points on every smooth marked birational model.

This note tests whether their local data can replace the fixed-surface budget used when a fixed divisor exists.

**Local obstruction.** There are projective threefold flops over an affine base, with smooth source and target and an anti-symplectic involution, for which:

* The flopping curve contains two isolated fixed points on each side.
* The two quotient singularities are \(\frac12(1,1,1)\) on each side.
* Every local equivariant line bundle has the same unordered pair of fixed-point characters before and after the flop.
* The local flop multiplicity is an arbitrarily large positive even integer.

These are explicit even-width Reid pagodas. Thus neither avoidance of the isolated fixed points nor their consumption by a flop is a valid general argument. Even the complete line-bundle character data at these points can remain unchanged while a nontrivial flop occurs.

Globally, line-bundle Lefschetz gives useful parity restrictions, but no upper bound on a chain follows from those restrictions. The local construction is not a compact rank-two infinite-orbit example. No finiteness or bounded-closure theorem for the remaining sixteen-point class is established here.

## Global line-bundle identity

Let \(L\) be an \(\iota\)-linearized line bundle on a smooth marked model, and write \(D=c_1(L)\). There are two choices of linearization once the underlying invariant line bundle is fixed. No assertion that every line bundle is invariant in the presence of torsion in \(\operatorname{Pic}(X)\) is needed. Sufficiently divisible multiples of numerical classes admit invariant representatives and linearizations.

Let \(h(L)\) be the number of fixed points at which the chosen fiber character is \(-1\). All tangent eigenvalues at an isolated fixed point are \(-1\). The holomorphic Lefschetz formula, [Atiyah–Singer III, equation (4.4), printed page 565](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf#page=21), gives

\[
\Lambda(\iota,L^n)
=\frac18\sum_{P\in\operatorname{Fix}(\iota)}\epsilon_P^n
=\begin{cases}
2,&n\text{ even},\\
2-h(L)/4,&n\text{ odd}.
\end{cases}
\tag{1}
\]

The two eigenspace Euler characteristics are integers. Consequently

\[
h(L)\in\{0,4,8,12,16\},\qquad
h(L)\equiv4\chi(X,L)\pmod8.
\tag{2}
\]

There are also numerical consequences. Formula (1) for \(L^2\) implies that \(\chi(X,L^2)\) is even. Threefold Riemann–Roch gives

\[
\chi(X,L^2)=2\chi(X,L)+D^3,
\qquad
12\chi(X,L)=2D^3+c_2(X)D.
\]

Therefore

\[
\boxed{D^3\in2\mathbb Z,\qquad c_2(X)D\in4\mathbb Z.}
\tag{3}
\]

These are restrictions for linearized line bundles, not bounds on the magnitudes of the intersection numbers.

If \(L\) is ample, Kodaira vanishing identifies its eigenspace Euler characteristics with eigenspace dimensions:

\[
h^0(X,L)^\pm
=\frac{\chi(X,L)\pm(2-h(L)/4)}2.
\tag{4}
\]

The difference of these two dimensions lies between \(-2\) and \(2\). Their sum can be arbitrarily large. Positivity in (4) supplies a lower bound, not an upper bound, for \(\chi(X,L)\).

### Relative positive bundle

The same limitation is visible directly on the original fibration. Suppose that \(H\) is an \(\iota\)-linearized relatively ample line bundle, and put \(d=H^2F\). Relative vanishing and base change give vector bundles

\[
E_n=f_*\mathcal O_X(nH)=E_n^+\oplus E_n^-\qquad(n>0).
\]

On the generic K3, the involution is free. Its line-bundle Lefschetz trace is zero, while higher cohomology of \(nH\) vanishes. Hence

\[
\operatorname{rk}E_n^+
=\operatorname{rk}E_n^-
=1+\frac{n^2d}{4}.
\tag{5}
\]

In particular \(d\) is divisible by four. Riemann–Roch on \(\mathbb P^1\) and (1) give

\[
\deg E_n^+-\deg E_n^-
=\begin{cases}
2,&n\text{ even},\\
2-h(H)/4,&n\text{ odd}.
\end{cases}
\tag{6}
\]

This controls a degree difference. It does not control the sum. For example, twisting \(H\) by \(f^*\mathcal O_{\mathbb P^1}(b)\) adds \(nb\operatorname{rk}E_n^\pm\) to both degrees, preserving (6). Any argument using the total degree still needs an additional normalization and an independent bound after that normalization.

### Quotient Euler correction

Let \(\pi:X\to Y=X/\langle\iota\rangle\), and let \(\mathcal F_\pm=(\pi_*L)^\pm\). Since \(\pi\) is finite and taking eigenspaces is exact in characteristic zero,

\[
\chi(Y,\mathcal F_\pm)
=\frac{\chi(X,L)\pm(2-h(L)/4)}2.
\tag{7}
\]

Locally at a quotient point, \(\mathcal F_+\) is the trivial character module when \(\epsilon_P=+1\), and the nontrivial character module when \(\epsilon_P=-1\); the roles are reversed for \(\mathcal F_-\). Thus (7) already records the local character correction that an orbifold Riemann–Roch calculation would see. If \(L=\pi^*M\) for a Cartier line bundle downstairs with its natural linearization, all characters are positive and

\[
\chi(Y,M)=\frac12\chi(X,\pi^*M)+1.
\tag{8}
\]

These identities do not produce a growing contribution attached to the sixteen-point basket.

## Ordinary curve restriction

There is a genuine local restriction, but it does not extend to all flops.

**Lemma.** An involution on a smooth threefold whose fixed locus is zero-dimensional cannot preserve a curve \(C\simeq\mathbb P^1\) with normal bundle \(\mathcal O(-1)\oplus\mathcal O(-1)\).

If the involution fixes \(C\) pointwise, the fixed locus is already positive-dimensional. Otherwise it acts nontrivially on \(C\) and has two fixed points \(p,q\). The tangent character on \(C\) is \(-1\) at both points. Because both points are isolated in the ambient fixed locus, both normal characters must be \(-1\) at each point.

Twist the equivariant normal bundle by an equivariant \(\mathcal O(1)\). The resulting underlying bundle is trivial, so its linearization is a constant two-dimensional representation. For the nontrivial involution of \(\mathbb P^1\), the characters of \(\mathcal O(-1)\) at \(p,q\) have opposite signs. Therefore the normal character multiset at \(q\) is the negative of that at \(p\). It cannot be \(\{-1,-1\}\) at both points. This proves the lemma.

Consequently, if an equivariant wall consists of disjoint ordinary \((-1,-1)\) curves, the involution exchanges them in pairs, and the exceptional locus avoids its fixed points. Such paired flops leave the local fixed-point characters unchanged. This statement is restricted to a disjoint ordinary exceptional locus; it does not classify a general flopping contraction.

## An invariant pagoda through fixed points

Fix an even integer \(k\geq2\), and set

\[
Z_k=\{xy=z^2-t^{2k}\}\subset\mathbb A^4.
\tag{9}
\]

Consider the two projective small resolutions

\[
\begin{aligned}
X_k^-:
&\quad xu=(z-t^k)v,\qquad (z+t^k)u=yv,\\
X_k^+:
&\quad xU=(z+t^k)V,\qquad (z-t^k)U=yV,
\end{aligned}
\tag{10}
\]

inside \(Z_k\times\mathbb P^1\). The two maps are isomorphisms away from the origin, and their exceptional loci are single copies \(C^\pm\simeq\mathbb P^1\). These are the two resolutions in the Reid pagoda flop. For the standard pagoda description, see [Bondal–Orlov, §3](https://www.mi-ras.ru/~orlov/papers/pq1.pdf); all the involution calculations below follow directly from (10).

On the chart \(u=1\), put \(w=v/u\). The coordinates \((y,w,t)\) are free, and

\[
z=yw-t^k,\qquad x=yw^2-2t^kw.
\tag{11}
\]

On the chart \(v=1\), put \(r=u/v\). The coordinates \((x,r,t)\) are free, and

\[
z=xr+t^k,\qquad y=xr^2+2t^kr.
\tag{12}
\]

Thus \(X_k^-\) is smooth. The target resolution has the same description with the signs of \(t^k\) reversed, so it is smooth as well. The maps are small and crepant. Along \(C^-\), the linear normal transition for \(k\geq2\) is

\[
x=w^2y,\qquad t=t,
\]

giving \(N_{C^-/X_k^-}\simeq\mathcal O(-2)\oplus\mathcal O\). The usual relative hyperplane class has degree one on the exceptional curve and changes sign under the birational map, which is its flop.

Define the involution on the base by

\[
\iota(x,y,z,t)=(-x,-y,z,-t).
\tag{13}
\]

Evenness of \(k\) makes (13) preserve both factors \(z\pm t^k\). It lifts to (10) by

\[
[u:v]\longmapsto[u:-v],\qquad
[U:V]\longmapsto[U:-V].
\tag{14}
\]

On the two affine charts (11)–(12), the actions are respectively

\[
(y,w,t)\longmapsto(-y,-w,-t),\qquad
(x,r,t)\longmapsto(-x,-r,-t).
\tag{15}
\]

Each chart therefore has one isolated fixed point, the origin. They are distinct points of \(C^-\), and there is no fixed divisor or fixed curve. The same calculation holds on \(X_k^+\). Local volume forms change sign, so the involutions are anti-symplectic.

The quotients \(X_k^\pm/\langle\iota\rangle\) have exactly two terminal quotient singularities of type \(\frac12(1,1,1)\). The quotient maps to \(Z_k/\langle\iota\rangle\) remain projective and small and have numerically trivial relative canonical class. Thus the construction also gives a terminal index-two local flop with the same quotient basket on both sides.

### Every line character is preserved as a multiset

Write \(M_\pm\) for the pullbacks of \(\mathcal O_{\mathbb P^1}(1)\) from (10), with the linearizations induced by (14). The two affine charts and their overlap show that \(\operatorname{Pic}(X_k^\pm)\cong\mathbb Z\), generated by \(M_\pm\). The characters of \(M_-\) at the two fixed points are \((+1,-1)\).

On the common open complement of the exceptional curves, the Segre coordinates satisfy

\[
[uU:uV:vU:vV]=[y:z-t^k:z+t^k:x].
\tag{16}
\]

The character pattern on the left is \((+,-,-,+)\), while on the right it is \((-,+,+,-)\). The nowhere-zero coordinate vector on the right trivializes the product line bundle on that complement with an additional sign character. Consequently strict transform identifies equivariant line bundles by

\[
M_-\longmapsto M_+^{-1}\otimes\operatorname{sgn}.
\tag{17}
\]

An arbitrary linearized line bundle has the form \(M_-^d\otimes\sigma\), with \(d\in\mathbb Z\) and \(\sigma\in\{+1,-1\}\). Its pair of fixed-point characters, and the pair for its transform, are

\[
\bigl(\sigma,\sigma(-1)^d\bigr)
\quad\longmapsto\quad
\bigl(\sigma(-1)^d,\sigma\bigr).
\tag{18}
\]

The two characters are merely exchanged. In particular, every power of every local line bundle has the same sum of local Lefschetz contributions on both sides. This statement concerns the local fixed-point contributions; the varieties here are not proper, and no global cohomological Lefschetz number for them is being asserted.

### Arbitrarily large multiplicity

Replace \(t^k\) in (9)–(12) by an even polynomial \(P(t)\) of degree \(k\), chosen near \(t^k\) with \(k\) distinct nonzero roots. The involution still acts as in (13)–(15). There is one ordinary double point at each root of \(P\), and the resolutions contain \(k\) disjoint ordinary flopping curves. The involution exchanges the curves at roots \(a\) and \(-a\).

The isolated fixed points persist: downstairs they are

\[
x=y=t=0,\qquad z=\pm P(0).
\]

For \(P(0)\ne0\), both are smooth points away from the exceptional curves. Thus the invariant central pagoda deforms equivariantly to ordinary curves exchanged in pairs, while retaining its two isolated fixed points.

In the local deformation multiplicity used in [Wilson, §1, equation (1)](https://arxiv.org/html/1706.01268v8#S1), this has

\[
n_1=k,\qquad n_d=0\quad(d>1).
\tag{19}
\]

All these deformed curves have degree one against the relative hyperplane class. Since \(k\) can be any positive even integer, the local multiplicity is unbounded while the fixed-point number and every character multiset remain unchanged.

If such a local flop occurs in a compact threefold and a Cartier divisor has degree \(a\) on the exceptional curve, its contribution to the global transformation formulas is

\[
\Delta D^3=-ka^3,\qquad
\Delta(c_2D)=2ka,\qquad
\Delta\chi(D)=-\frac{k(a^3-a)}6.
\tag{20}
\]

For even \(k\), these changes preserve the parity restrictions (2)–(3): the cubic change is even, the \(c_2\) change is divisible by four, and the Euler change is even. Thus the global integrality tests do not exclude this local behavior.

## Remaining global question

The earlier fixed-surface argument had a bounded integer that strictly increased along every forward wall. Isolated fixed-point data provide no corresponding integer here. Ordinary paired flops are invisible to these data, and even an invariant curve passing through the fixed points can be invisible to all local line characters.

The quotient Euler correction, the positive-bundle trace, and the full local character multiset therefore do not by themselves bound the absolute chamber chain. This is a precise limitation of these proposed mechanisms, not a proof that some other global invariant cannot exist.

The compact sixteen-point rank-two example in [enriques-involution.md](enriques-involution.md#the-zero-divisor-case-is-real) is already in a controlled complete-intersection class. The local pagodas constructed here do not establish arbitrary-width embeddings in that example, an infinite compact orbit, or the failure of bounded closure. A general solution for the residual free-Enriques class still requires a global restriction beyond the isolated quotient basket and its line-bundle characters.
