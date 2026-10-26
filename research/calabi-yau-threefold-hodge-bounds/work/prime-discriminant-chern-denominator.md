# Prime discriminant and Chern denominator

Date: 2026-10-25. Scope corrected: 2026-10-27. Status: integral consequences of actual prime-divisor geometry, pending separate mathematical review. The actual-plane denominator statement and the explicit normal type-III lattice calculation remain unchanged. The square-discriminant and improved Chern bounds require the endpoint hypothesis of the [corrected prime-rank theorem](nonmovable-prime-intersection-rank.md#result); they are not proved for arbitrary vertically nonnormal Type III endpoints. No integral competitor in every case is produced.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold. Write

$$
\Lambda=N^1(X)_{\mathbf Z},\qquad
B_D(P,Q)=DPQ,
$$

where $\Lambda$ is the lattice of actual line-bundle classes modulo numerical equivalence and torsion.

The first statement concerns a small integral nef-big minimum selector $H$, in the branch with no fibred smooth flop model. Put $V=H^3$, $c=c_2H$, $r=h^0(X,H)$, and $\delta=\max\{1,r-3\}$. Let $F\in\Lambda_{\mathbf Q}$ be the unique class satisfying $HF=c_2$ as linear functionals. If $E\simeq\mathbf P^2$ is an actual prime divisor and $H|_E=\mathcal O_{\mathbf P^2}(m)$, then

$$
\boxed{
\frac{m}{\gcd(m,6)}\mid\operatorname{den}(F),
\qquad
m^2\ge\delta,
\qquad
\operatorname{den}(F)\ge\frac{\sqrt\delta}{6}.
}
\tag{1}
$$

Here $\operatorname{den}(F)$ is the least positive integer $a$ such that $aF\in\Lambda$. Thus this actual geometric configuration can require a growing denominator as the selector volume grows. No existence of an unbounded family with such a plane is asserted.

The second statement does not require a polarization. Here and below, a nonmovable prime means an actual prime divisor $E$ with $[E]\notin\overline{\operatorname{Mov}}^1(X)$; failure of its first complete linear system to move is not sufficient. Assume that its strictly $E$-negative program has an endpoint satisfying the [prime-rank theorem's endpoint hypothesis](nonmovable-prime-intersection-rank.md#result): type II, normal type III, or the explicitly specified smooth-centre semismooth double-cover conic type III geometry. For such a prime, put

$$
r_E=\operatorname{rank}B_E,
\qquad
\Lambda_E=\Lambda/\operatorname{rad}_{\mathbf Z}B_E,
\qquad
\Delta_E=\left|\det(B_E|_{\Lambda_E})\right|.
\tag{2}
$$

The integral radical is saturated, so $\Lambda_E$ is a free lattice and $\Delta_E$ is a positive integer. Then

$$
\boxed{
c_2E=2r_E-8\quad\Longrightarrow\quad
\Delta_E\text{ is a perfect square}.
}
\tag{3}
$$

Consequently the [prime intersection-rank theorem](nonmovable-prime-intersection-rank.md#result) sharpens to

$$
\boxed{\Delta_E\text{ nonsquare}\quad\Longrightarrow\quad
c_2E\ge2r_E-6.}
\tag{4}
$$

Under that endpoint hypothesis, this applies also when $r_E<\rho(X)$; the discriminant in (2) is taken after quotienting by the full integral radical. The hypothesis is needed for the equality classification, not for defining the integral discriminant.

## The Chern-dual denominator

For a small nef-big $H$, the semismall Hard Lefschetz theorem makes

$$
B_H:\Lambda\longrightarrow\Lambda^\vee
$$

injective with finite cokernel. Its use and primary reference are recorded in the [Chern-direction criterion](chern-direction-minimum-criterion.md#the-chern-construction). The precise obstruction to an integral $F$ is

$$
A_H=\Lambda^\vee/B_H\Lambda,
\qquad
\boxed{\operatorname{den}(F)
=\operatorname{ord}_{A_H}([c_2]).}
\tag{5}
$$

Indeed, $aF$ is integral exactly when $a c_2$ belongs to $B_H\Lambda$. Nondegeneracy over $\mathbf Q$ alone does not bound this order. Nor does a rank estimate for the different forms $B_E$ determine the saturation of $B_H\Lambda$.

## Restriction to an actual plane

Let $h=c_1(\mathcal O_{\mathbf P^2}(1))$. Adjunction gives

$$
E|_E=K_E=-3h,\qquad E^3=9.
$$

The tangent-normal sequence gives

$$
c_2(X)|_E=c_2(E)+c_1(E)c_1(\mathcal O_E(E))
=3h^2-9h^2=-6h^2,
$$

so $c_2E=-6$. Conversely, the [corrected negative-prime short-path classification](negative-chern-prime-short-path.md#result) identifies a prime with Chern degree $-6$ with this degree-nine plane case only under its endpoint hypothesis: there is then no negative flop budget left before its type-II contraction. The denominator proof here starts with an actual plane and does not need that converse or an unrestricted prime floor.

Nefness and smallness give $m>0$ in $H|_E=mh$. Write $F|_E=xh$ numerically. Evaluating $HF=c_2$ on $E$ gives

$$
mx=HFE=c_2E=-6,
\qquad
\boxed{F|_E=-\frac6m h.}
\tag{6}
$$

If $aF$ is integral, its degree on a line of $E$ is integral. Thus $m\mid6a$, proving the divisibility in (1). Also

$$
H^2E=m^2\ge\delta
$$

by the [actual minimum prime-degree floor](minimum-selector-positive-prime-degree.md#result). Since $\gcd(m,6)\le6$, this proves the lower bound in (1).

There is a more precise local restriction. Let the image of $\Lambda$ in $\operatorname{Pic}(E)=\mathbf Zh$ be $\nu\mathbf Zh$. Because $E|_E=-3h$, one has $\nu\in\{1,3\}$, and $\nu\mid m$. Integrality of $aF$ then requires its plane degree to lie in $\nu\mathbf Z$, giving

$$
\boxed{\frac{\nu m}{\gcd(\nu m,6)}
\mid\operatorname{den}(F).}
\tag{7}
$$

For the actual Chern direction $U=F-(c/V)H$, formula (6) also gives the necessary local step condition

$$
U|_E=-\frac{6V+cm^2}{mV}h,
\qquad
tU\in\Lambda\quad\Longrightarrow\quad
\frac{t(6V+cm^2)}{mV}\in\nu\mathbf Z.
\tag{8}
$$

This does not identify the first globally integral step. It records one exact restriction congruence; the other divisor directions can impose additional ones. In particular, a large denominator of $F$ alone must not be confused with a lower bound of the same size for the first positive scalar $t$ with $tU$ integral.

## The integral type-III endpoint

We record the lattice calculation needed for (3). Let $f:X_*\to Y$ be a primitive normal type-III contraction, with exceptional prime $E_*\to\Gamma$. Keep the integral divisor lattice $\Lambda$ under the usual strict-transform marking. For a general conic fibre $C$, choose a primitive integral functional $\ell$ such that

$$
DC=\nu\ell(D)\quad(D\in\Lambda).
$$

Since $E_*C=-2$, one has $\nu\in\{1,2\}$. Put $K=\ker\ell$. Every contracted curve is in the same extremal ray, so a class in $K$ has zero degree on every vertical component. On a ruled resolution of $E_*$ its restriction is therefore numerically pulled back from $\Gamma$. Its base degree $d(P)$ is integral: it can be computed by intersection with a section of the ruled surface. Define the positive integer $d_\Gamma$ by

$$
d(K)=d_\Gamma\mathbf Z\subset\mathbf Z.
\tag{9}
$$

The image is nonzero because a pullback of an ample Cartier divisor on $Y$ has positive degree along $\Gamma$. This definition uses restrictions of actual divisors on $X_*$ and does not assume integral Cartier descent from $K$ to $Y$.

Choose $W_0\in K$ with $d(W_0)=d_\Gamma$, and choose $T\in\Lambda$ with $\ell(T)=1$. Intersections on the ruled resolution give

$$
B_{E_*}(P,D)=d(P)\nu\ell(D)\qquad(P\in K).
$$

It follows that the radical is $\ker(d:K\to\mathbf Z)$ and that $W_0,T$ give an integral basis of the rank-two quotient. Its Gram matrix is

$$
G_*=
\begin{pmatrix}
0&\nu d_\Gamma\\
\nu d_\Gamma&b
\end{pmatrix},
\qquad b=E_*T^2\in\mathbf Z,
\qquad
\det G_*=-(\nu d_\Gamma)^2.
\tag{10}
$$

The two Smith invariants are

$$
g,\qquad \frac{(\nu d_\Gamma)^2}{g},
\qquad g=\gcd(\nu d_\Gamma,b).
\tag{11}
$$

Writing $E_*=\alpha W_0-(2/\nu)T$ modulo the radical, with $\alpha\in\mathbf Z$, gives

$$
b=\frac{\nu^2E_*^3}{4}+\nu^2\alpha d_\Gamma.
\tag{12}
$$

In particular, $\nu=1$ forces $4\mid E_*^3$. The endpoint rank and Chern degree retain the genuine restriction-degree index $d_\Gamma$; replacing the form by a rank-two real matrix loses this information.

## Equality in the prime rank bound

Run the strictly $E$-negative flop program to a first primitive divisorial endpoint satisfying the stated endpoint hypothesis. The [rank proof](nonmovable-prime-intersection-rank.md#directed-program) gives integral functionals $\eta_j$, positive integers $a_j$, and nonnegative local flop multiplicities with

$$
\begin{aligned}
B_E&=B_{E_*}-\sum_{j=1}^k a_jK_j\,\eta_j\otimes\eta_j,\\
c_2E-c_2E_*&=2\sum_{j=1}^k a_jN_j,
\end{aligned}
\tag{13}
$$

where $N_j=\sum_dn_{j,d}d\ge1$ and $K_j=\sum_dn_{j,d}d^3\ge1$. Put $r=r_E$ and assume $c_2E=2r-8$.

At a type-II endpoint, equality throughout the rank and Chern-cost estimates forces

$$
c_2E_*=-6,\qquad E_*\simeq\mathbf P^2,
\qquad k=r-1,
\qquad a_jN_j=1\text{ for every }j.
\tag{14}
$$

At a normal type-III endpoint it forces

$$
c_2E_*=-4,\qquad E_*^3=8,
\qquad k=r-2,
\qquad a_jN_j=1\text{ for every }j.
\tag{15}
$$

The normal conic-bundle formula makes the latter endpoint a genus-zero ruled surface with no degeneration contribution. A nonnormal endpoint in the specified semismooth double-cover conic class has Chern floor $-2$ and cannot attain equality in the weaker $-4$ bound. These are the scoped formulas in the [corrected prime Chern-floor proof](pseudoeffective-chern-flop-bound.md#the-prime-divisor-chern-floor), with the degree-nine type-II case being the normal plane. The argument does not exclude equality at a vertically nonnormal endpoint outside that class; that is why (3)–(4) retain the endpoint hypothesis.

Since the factors in $a_jN_j=1$ are positive integers, $a_j=N_j=1$. Thus the only nonzero local multiplicity is $n_{j,1}=1$, and $K_j=1$ as well. Every correction in (13) is consequently a unit negative square. Equality also makes the endpoint coordinate functionals together with the flop functionals linearly independent.

For type II, let the image of restriction to the endpoint plane be $\nu\mathbf Zh$, with $\nu\in\{1,3\}$. The endpoint rank-one quotient has matrix $[\nu^2]$, by the plane calculation. For type III, use the two integral coordinates of (10).

In either case these endpoint coordinates and the $k$ flop functionals form exactly $r$ integral rows. Let $A:\Lambda\to\mathbf Z^r$ be their combined map, and let $Q$ be the block diagonal matrix consisting of $G_*$ followed by $-I_k$. Then

$$
B_E=A^{\mathsf T}QA.
\tag{16}
$$

The rows are independent and $Q$ is nonsingular. Hence $\ker A$ is exactly the radical of $B_E$. After quotienting by that saturated radical, $A$ induces an injective map

$$
\overline A:\Lambda_E\longrightarrow\mathbf Z^r
$$

of finite index $I=|\det\overline A|$. Taking determinants in (16) gives

$$
\boxed{
\Delta_E=
\begin{cases}
(\nu I)^2,&\text{type II},\\
(\nu d_\Gamma I)^2,&\text{normal type III}.
\end{cases}}
\tag{17}
$$

This proves (3), including the case of a nontrivial ambient radical. Finally $c_2E$ is even by Riemann–Roch. If $\Delta_E$ is nonsquare, equality in $c_2E\ge2r_E-8$ is impossible, so the next allowed value is at least $2r_E-6$, proving (4).

## The remaining integral datum

The square root in (17) includes an integral restriction index $d_\Gamma$ and the saturation index $I$ of the endpoint and flop functionals. Counting independent directions and their Chern costs does not remove these factors. The calculation identifies the quantities rather than asserting that they occur with arbitrary size in Calabi–Yau families.

Similarly, the plane calculation (1) shows that an argument seeking a uniform Cartier multiplier for $F$ before bounding $V$ must first exclude or bound this actual prime configuration. It cannot infer such a multiplier from rational Hard Lefschetz or from the real rank of $B_E$.

No universal denominator bound or integral competing divisor has been obtained here. A candidate still has to satisfy every hypothesis of the [corrected Chern-direction criterion](chern-direction-minimum-criterion.md#result), including its current-model floor or independently verified mixed margin and $D^3>0$. The nonsquare-discriminant improvement is available in the specified endpoint class. The actual-plane restriction and the normal type-III lattice calculation remain valid without extending that endpoint classification.
