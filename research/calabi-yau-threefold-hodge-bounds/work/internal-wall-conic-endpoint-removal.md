# Removal after the first internal conic wall

Date: 2026-10-25. Status: new combination of actual nef-endpoint production, nodal saturation and the conic smoothing theorem, with a direct first-internal-wall degree estimate, pending separate mathematical review. In the stated one-prime, smooth-centre scope, an internal ordinary wall from degree seven or eight necessarily reaches the degree-at-most-four smoothing range. A standard pinch-pair deformation is unnecessary: nodality also controls collided conductor fibres.

## Actual endpoint theorem

Let $f:X\to Z$ be a projective crepant birational morphism from a smooth strict projective Calabi–Yau threefold. Assume that its fibres have dimension at most one, that it has exactly one exceptional prime $E$, and that

$$
B=f(E)\simeq\mathbf P^1
\tag{1}
$$

is smooth as a reduced curve. Assume that $Z$ is smooth off $B$, is locally a canonical hypersurface along $B$, and has generic transverse type $A_1$. The generic fibre of $E\to B$ is assumed smooth and geometrically connected. A resolution of the normalization of $E$ is rational.

Suppose

$$
-E\text{ is nef over }Z,
\qquad d=E^3\le4.
\tag{2}
$$

Finally assume that every projective small crepant target of the current smooth model, over the carried base, is nodal. This is the conclusion of [the weighted rank-two saturation theorem](zero-label-rank-two-nodal-saturation.md), under its stated actual-projectivity and rank-two exposure framework. It is stronger than merely saying that every primitive small ray is a single node.

Then $Z$ has an actual full projective smoothing. In the carried minimum-selector scope it preserves the carried Hilbert polynomial and the actual minimum, and decreases the null-prime count.

More precisely, write the local conic equation of the exceptional divisor of $\operatorname{Bl}_B Z$ as

$$
x^2+t^a y^2+t^b z^2=0,
\qquad 0\le a\le b.
\tag{3}
$$

Let $m$ be the number of nonnormal fibres, let $r$ be the number of those with $a=2$ and $b>2$, let $n_0$ be the number of blowup nodes on the normal part of its conic divisor, and let $\kappa$ be the ADE rank of the normalization of $E$ on the final smooth source. Then every actual smoothing to $T$ satisfies

$$
\boxed{
\Delta S\ge5m+2\kappa+2r+n_0-4\ge-4,
\qquad S=h^{1,1}+h^{2,1}.
}
\tag{4}
$$

If $m\ge1$, the Hodge sum increases. The remaining normal case has cost at most four.

These conclusions retain the off-centre hypothesis. If $Z\setminus B$ has isolated singular points, producing its blowup is still valid, but smoothing those additional points requires a separate argument. No automatic deletion or smoothing of off-centre nodes is included here.

## Production of the model

The [nef exceptional-centre theorem](nef-exceptional-centre-blowup-production.md) gives the equalities

$$
I_B\mathcal O_X=\mathcal O_X(-E),
\qquad f_*\mathcal O_X(-qE)=I_B^q\quad(q\ge0).
\tag{5}
$$

Thus the resulting factorization is

$$
X\xrightarrow{\pi}W=\operatorname{Bl}_B Z
\xrightarrow{g}Z,
\tag{6}
$$

where $\pi$ is small and crepant, $W$ is normal Gorenstein terminal, and its exceptional Cartier divisor $F$ is an integral flat plane-conic bundle with $\pi^*F=E$.

The generation argument in that theorem uses the full, possibly nonreduced fibre scheme. Relative Kawamata–Viehweg vanishing and Cartier adjunction make each fibre a Gorenstein genus-zero curve with nef anticanonical line bundle. The Cohen–Macaulay subcurve criterion of Catanese–Franciosi–Hulek–Reid supplies degree-one generation; vanishing then lifts it to $I_B$. The fibre-dimension bound rules out a zero quadratic form, which would create a plane fibre of the blowup. Consequently (6) is the actual blowup, not just a model with the same numerical data or the normalization of an unverified Rees construction.

The assumed small-target property now applies to this actual morphism $\pi$, so $W$ has only ordinary double points. There is no new local-to-global exposure assertion in this application: the projective small contraction in (6) has already been constructed.

## Nodality bounds the conic degeneration

Over a small analytic disk in the smooth curve $B$, a primitive generically nondegenerate ternary quadratic form can be diagonalized over the discrete valuation ring. Square roots of analytic units exist after shrinking. Flatness gives a unit coefficient, so the conic has the form (3).

When $a=0$, its singularities are of type $A$. When $a=1$, the rank-one special fibre gives the familiar normal Du Val conic types. Thus $a\le1$ is in the normal-surface scope.

Suppose $a\ge2$. The special conic is a double line, and its whole reduced line is in the nonnormal locus of $F$. Straighten the centre in the ambient fourfold and complete the square in the rank-one normal coordinate. A local equation of the target has

$$
\mathcal F=x^2+t^a y^2+t^b z^2
+G(y,z,t),\qquad G\in(y,z)^3.
\tag{7}
$$

Let $g_3(y,z)$ be the binary cubic in $G(y,z,0)$. In a blowup chart, with exceptional coordinate $s$ and affine double-line coordinate $u$, the equation is

$$
v^2+t^a q(u,t)+s\,g_3(1,u)
+\text{higher terms}=0.
\tag{8}
$$

Along the double line $s=t=v=0$, the singular points of $W$ are exactly the zeros of the cubic. It cannot be identically zero, since that would make $W$ singular along a curve. Every nonzero homogeneous cubic has a zero on $\mathbf P^1$.

If $a\ge3$, at such a zero the quadratic part has the form

$$
v^2+s(\lambda u+\mu t+\eta s).
\tag{9}
$$

Its Hessian has rank at most three: the $u$ and $t$ directions pair only with $s$. The singularity therefore cannot be an ordinary double point. Hence nodality forces

$$
\boxed{a\le2.}
\tag{10}
$$

For $a=2$, the same Hessian calculation makes every zero of $g_3$ simple and disjoint from the zeros of the binary quadratic at $t=0$. There are exactly three ordinary nodes on this nonnormal fibre. If $b=2$, it is the standard two-pinch-point fibre. If $b>2$, the branch points collide; this case is allowed rather than discarded or assumed deformable.

## The collided conductor is also eligible

The [collided-conductor theorem](collided-conic-conductor-smoothing.md) treats every remaining form

$$
x^2+t^2y^2+t^b z^2=0\qquad(b\ge2).
\tag{11}
$$

For $b>2$, normalization has a conductor consisting of two rational fibre components meeting once; it can have an $A_{b-3}$ point there. Nevertheless its normalization quotient on the double line is still $\mathcal O_D(-1)$, and the cotangent torsion on the conic model is still $\mathcal O_D(-3)$. Thus the actual nodal-blowup global lifting proof gives

$$
T\operatorname{Def}(Z)\twoheadrightarrow
H^0\bigl(B,\mathcal O_B(4-d)\bigr).
\tag{12}
$$

The assumption $d\le4$ supplies an integrable section which is a unit at every dissident point. It gives the asserted full projective smoothing. This proves the endpoint theorem without a deformation of the central conic to a more general discriminant.

The same theorem proves

$$
e(X)-e(T)=28-4d+6m+2n_0,
\qquad
\rho(X/Z)\le9-d-m-\kappa-r.
\tag{13}
$$

The collided conductor subtracts one additional dimension from $H_2(E)$ per fibre. Nodes on the normal Du Val part give crepant partial resolutions of that surface and contribute the term $2n_0$ to the Euler difference. Cartier Picard extension gives $h^{1,1}(X)-h^{1,1}(T)\le\rho(X/Z)$, so (13) implies (4).

The composite $X\to Z$ has one exceptional prime with smooth rational centre. The [one-divisor smoothing specialization theorem](single-divisor-smoothing-null-prime-decrease.md) therefore supplies the null-prime decrease, including collided conductor and arbitrary incidence with surviving carried primes.

## The first internal wall from degree seven or eight

Now start on a smooth model $X_0$ with an actual contraction $f_0:X_0\to Z$ satisfying the same one-prime, smooth-centre and off-centre assumptions. Suppose $E_0$ is a smooth rational conic surface, and either

$$
d_0=E_0^3=8
\quad\text{or}\quad
d_0=E_0^3=7.
\tag{14}
$$

In the first case the ruling is a $\mathbf P^1$-bundle; in the second it has exactly one simple reducible fibre. Assume the current source has been saturated as above, so the resulting projective directed walls are single ordinary flops.

The [relative movable-cone argument](one-prime-movable-face-production.md#the-negative-surface-program) supplies a finite $(-E)$-directed projective program over the fixed target $Z$. It is small because $-E$ is positive on the generic ruling and there is no other exceptional prime. Smooth flop models retain the same centre, generic fibre and carried data.

At every negative wall, the [unrestricted smooth-centre conductor identity](internal-flop-centre-conductor.md#numerical-budget-without-a-placement-restriction) forces

$$
E_iC_i=1.
\tag{15}
$$

Therefore every wall decreases the divisor cube by one. Before the first internal wall, all walls are outside the divisor. An outside intersection-one curve meets the divisor at one smooth point, transversely. Its ordinary flop replaces the surface by the blowup of that point. Thus before the first internal wall, the current surface is a smooth iterated point blowup of $E_0$ over $B$. No distinct-fibre or distinct-point hypothesis is needed; the points may be infinitely near.

Let $C$ be the first internal flopping curve, after $q$ outside walls. It is a rational component of a ruling fibre, and adjunction on the smooth current surface gives

$$
C^2=-2-K_EC=-3.
\tag{16}
$$

For a degree-eight initial ruling, every original fibre component has square zero. A strict transform needs at least three point blowups on it to reach square $-3$. A component first created by a blowup starts with square $-1$ and needs two further blowups, again at least three in total. Consequently $q\ge3$.

For degree seven, the two original components of its unique reducible fibre start with square $-1$, so they need at least two blowups. Every other possibility needs at least as many. Consequently $q\ge2$.

In both cases, immediately after the first internal wall,

$$
\boxed{E_{q+1}^3=d_0-q-1\le4.}
\tag{17}
$$

Every later directed ordinary wall continues decreasing this cube. The relative-nef endpoint therefore satisfies (2). Its normalization remains rational because all the strict transforms are birational surfaces. The endpoint theorem applies and gives an actual eligible removal.

Thus, in the stated global one-prime scope, the first internal wall cannot leave an unresolved nonnormal high-degree branch. It forces the program into the range where the actual nodal reduced-centre blowup smooths. If a residual model admits no such removal, its directed program has no internal wall and has at most three outside walls from degree eight, or at most two from degree seven. The remaining degrees at least five and the existence of the required one-prime factor in a larger configuration are separate questions.

## Weighted compatibility

The endpoint smoothing is compatible with the potential used for nodal saturation,

$$
\Phi=h^{1,1}+5h^{2,1}.
\tag{18}
$$

Writing $\delta=h^{1,1}(X)-h^{1,1}(T)$ and using (13),

$$
\begin{aligned}
\Delta\Phi
&=70-10d+15m+5n_0-6\delta\\
&\ge16-4d+21m+6\kappa+6r+5n_0\ge0
\qquad(d\le4).
\end{aligned}
\tag{19}
$$

Consequently these removals can be interspersed with the weighted rank-two saturation without decreasing $\Phi$. The prime count decreases at an endpoint removal; the small saturation steps terminate by Picard descent. This is a compatibility statement for the actual permitted transitions, not a uniform bound on the remaining endpoint Hodge numbers.

The smooth-centre and one-prime conditions remain substantive. A singular image curve changes the Stein algebra and the intersection-one argument. With several exceptional primes, $-E$ may be negative on another prime's generic ruling, so its directed program need not remain small. Extra isolated target points away from $B$ need their own global smoothing or factor selection. None of these cases is silently included in the endpoint theorem.
