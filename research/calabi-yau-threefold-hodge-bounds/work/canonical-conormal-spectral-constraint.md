# Canonical conormal spectral constraint

Date: 2026-10-16. Status: new structural deductions, complete in the stated scope and pending separate review. This note studies actual canonical-valued fields, their nilpotent filtration, and their spectral surface. It does not derive a uniform Chern-ratio bound or force a negative tangent class. Earlier notes remain unchanged.

## Setup and result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold with $\operatorname{Pic}(X)=\mathbf ZH$, where $H$ is very ample. Let $S\in|H|$ be a smooth surface with $\operatorname{Pic}(S)=\mathbf ZK$, where $K=K_S=H|_S$. Put

\[
d=K^2=H^3,\qquad c=c_2(X)H,\qquad E=\Omega_X^1|_S,
\qquad \chi_0=\chi(\mathcal O_S)=\frac{2d+c}{12}.
\]

Assume $E$ is $K$-stable. The established [restriction criterion](primitive-elementary-transform-restriction.md) supplies this for $c<d/3$ and very general $S$. The natural conormal sequence is

\[
0\longrightarrow K^{-1}\xrightarrow{v}E
\longrightarrow\Omega_S^1\longrightarrow0.
\tag{1}
\]

Here powers of $K$ denote tensor powers of its line bundle. One has $q(S)=0$, $\det E\simeq\mathcal O_S$, and $c_2(E)=c\ge0$. For

\[
W=H^0(S,\mathcal End_0(E)\otimes K),
\]

the preceding [obstruction-space calculation](primitive-surface-obstruction-space.md) gives

\[
\dim W=h^1(S,\mathcal End_0E)+\frac{4d-16c}{3}.
\]

The new conclusions are as follows.

* Every $\phi\in W$ is an actual stable canonical-valued Higgs pair and admits a Vafa–Witten metric. These equations impose no further existence condition at the fixed stable bundle $E$.
* Every nonzero $\phi:E\to E\otimes K$ has generic rank at least two. In the rank-two case its kernel is $K^{-1}$ and its saturated image has determinant $K$.
* Every nonzero nilpotent $\phi$ is regular nilpotent. The natural line $v$ is cyclic: $v,\phi v,\phi^2v$ are generically independent. Its nilpotent filtration has an exact finite-defect description below.
* If the cubic spectral surface $\pi:T\to S$ is smooth, it carries a line bundle $\mathcal L$ and a nonzero numerical divisor class

\[
\delta=c_1(\mathcal L)-\pi^*K,
\qquad \pi_*\delta=0,\qquad \delta^2=-2(d+c).
\tag{2}
\]

* A very general cubic spectral surface over any regular surface with very ample canonical bundle has Picard group pulled back from the base. Therefore the characteristic-polynomial map $W\to H^0(2K)\oplus H^0(3K)$ is not dominant. The fixed-bundle image is confined to singular spectral surfaces and surfaces with extra divisor classes.

The last assertion is proved here using the canonical ring and the published Ravindra–Srinivas theorem. It is not an invocation of the general rank-at-least-four spectral theorem at rank three.

## Actual equation at a fixed bundle

A canonical-valued field is a section of $\mathcal End(E)\otimes\Omega_S^2$, not a section of $\mathcal End(E)\otimes\Omega_S^1$. It defines an action of the polynomial algebra $\operatorname{Sym}K^{-1}$ on $E$ by iterated powers of $\phi$. With one line-bundle generator there is no additional commutativity equation to impose.

Every $\phi$-invariant proper subsheaf of $E$ already has slope less than zero, because $E$ is stable. Hence $(E,\phi)$ is a stable canonical-valued pair for every $\phi\in W$. [Tanaka, Theorem 1.4, printed p.4](https://arxiv.org/pdf/1312.2673#page=4) gives a Hermitian metric solving the Vafa–Witten equation for each such pair. Trivial determinant and trace-free $\phi$ give the corresponding special-unitary setting. The scalar normalization of the metric is immaterial here.

Thus the nonlinear metric equation itself does not eliminate any of these fields. An additional requirement tying a field to a deformation of the actual cotangent/conormal geometry would have to be proved separately. In particular, no Simpson $\Omega_S^1$-valued Higgs field or its integrability equation is obtained merely by writing $\phi\in W$.

The spectral correspondence used below is [Tanaka–Thomas, Proposition 2.2, printed p.14](https://arxiv.org/pdf/1702.08487#page=14). Their §1.9 also explains the relation with the dual obstruction sheaf. These references supply the pair/spectral interpretation; the numerical and filtration deductions below are made here.

## Primitive rank constraint

For every proper saturated rank-one or rank-two subsheaf $F\subset E$, stability and $\operatorname{Pic}(S)=\mathbf ZK$ give

\[
\det F=K^a\quad\text{with }a\le-1.
\tag{3}
\]

Suppose $\phi:E\to E\otimes K$ has generic rank one. Its kernel is a saturated rank-two subsheaf with determinant $K^b$, $b\le-1$. Therefore its image has first Chern class $-bK\ge K$. But a saturated line subsheaf of $E\otimes K$ has first Chern class at most zero, by (3). The effective divisorial difference between image and saturation gives a contradiction.

Now suppose $\phi$ has generic rank two. Write its kernel as $K^a$, $a\le-1$, and its saturated image as $G\otimes K$, where $G\subset E$ is saturated of rank two with determinant $K^b$, $b\le-1$. Its image has first Chern class $-aK$, whereas its saturation has first Chern class $(b+2)K$. Thus

\[
-a\le b+2,\qquad a,b\le-1.
\]

It follows that $a=b=-1$, and equality of these first Chern classes rules out any divisorial image defect. Kernels and saturated subsheaves occurring here are locally free on the smooth surface by reflexivity.

## Nilpotent filtration and cyclic conormal line

Let $\phi\ne0$ be nilpotent. Generic rank one is excluded, so its generic Jordan type is a single block of size three. Put

\[
L=\ker\phi\simeq K^{-1},\qquad G=\ker\phi^2.
\]

The rank constraint gives $\det G=K^{-1}$ and identifies the saturated image of $\phi$ with $G\otimes K$. There are zero-dimensional schemes $Z_1,Z_2\subset S$ such that

\[
0\longrightarrow K^{-1}\longrightarrow G
\longrightarrow\mathcal I_{Z_1}\longrightarrow0,
\qquad
0\longrightarrow G\longrightarrow E
\longrightarrow\mathcal I_{Z_2}\otimes K\longrightarrow0.
\tag{4}
\]

The induced graded maps are nonzero maps

\[
\mathcal I_{Z_1}\longrightarrow\mathcal O_S,
\qquad
\mathcal I_{Z_2}\longrightarrow\mathcal I_{Z_1}.
\]

After taking double duals both become multiplication by nonzero constants. Hence $Z_1\subset Z_2$ scheme-theoretically. Writing $z_i=\operatorname{length}Z_i$, Chern classes in (4) give

\[
\boxed{z_1+z_2=d+c,\qquad z_1\le z_2.}
\tag{5}
\]

Moreover, $G$ is stable: each line subsheaf has degree at most $-d$, strictly below $\mu(G)=-d/2$. Bogomolov–Gieseker gives

\[
\boxed{z_1\ge\frac d4,\qquad
\frac{d+c}{2}\le z_2\le\frac{3d}{4}+c.}
\tag{6}
\]

The kernel inclusion $\lambda:K^{-1}\to E$ has a finite zero scheme of length $z_2$. To see the length precisely, set $Q=E/L$. The map induced by $\phi$ identifies $Q^{**}$ with $G\otimes K$, with finite cokernel of length

\[
c_2(Q)-c_2(G\otimes K)=(c+d)-z_1=z_2.
\]

Dualizing the presentation $0\to K^{-1}\to E\to Q\to0$ identifies $\mathcal E xt^1(Q,\mathcal O_S)$ with the structure sheaf of the zero scheme of $\lambda$, up to tensoring by $K$. Local duality identifies its length with $\operatorname{length}(Q^{**}/Q)$. In particular, the nilpotent kernel cannot be a nowhere-vanishing section of $E\otimes K$.

Since $\phi^2$ has image in $L\otimes K^2$, it factors as

\[
\phi^2=(\lambda\otimes K^2)\circ\mu,
\qquad 0\ne\mu:E\longrightarrow K.
\tag{7}
\]

The composite $f=\mu v$ is a nonzero section of $K^2$. Indeed, if it vanished, $\mu$ would factor through $\Omega_S^1$, whereas

\[
\operatorname{Hom}(\Omega_S^1,K)
=H^0(S,T_S\otimes K)
=H^0(S,\Omega_S^1)=0.
\]

Thus $\phi^2v\ne0$. For a single nilpotent Jordan block, this is exactly the condition that $v,\phi v,\phi^2v$ be generically independent.

There is also an exact divisorial constraint. The cyclic map

\[
K^{-1}\oplus K^{-2}\oplus K^{-3}
\xrightarrow{(v,\phi v,\phi^2v)}E
\tag{8}
\]

has determinant in $H^0(6K)$. Up to a nonzero constant it is $f^3$, so its degeneracy divisor is three times the divisor of $f\in H^0(2K)$. This follows in a local basis adapted to (4): the two successive off-diagonal maps on the rank-one graded pieces are the nonzero constants above; the determinant of the cyclic matrix is a nonzero constant times the cube of the last coordinate of $v$. Equality away from finitely many points gives equality of the global sections.

These statements constrain any nilpotent field that exists. They do not prove that $W$ contains a nonzero nilpotent field.

## Smooth spectral surface

For trace-free $\phi$, write its characteristic polynomial as

\[
u^3+a_2u+a_3,
\qquad a_i\in H^0(S,K^i).
\]

Let $T\subset\operatorname{Tot}(K)$ be its spectral surface and suppose $T$ is smooth. Its finite flat projection $\pi:T\to S$ has

\[
\pi_*\mathcal O_T=\mathcal O_S\oplus K^{-1}\oplus K^{-2}.
\tag{9}
\]

Since $H^0(T,\mathcal O_T)=\mathbf C$, smoothness makes $T$ connected and integral. The spectral sheaf is a line bundle $\mathcal L$ with $\pi_*\mathcal L=E$. Indeed, it has generic rank one on $T$, and local freeness of its pushforward makes it maximal Cohen–Macaulay; on the smooth surface $T$ it is therefore locally free.

Put $P=\pi^*K$ and $\ell=c_1(\mathcal L)$. The determinant formula for the finite flat norm gives

\[
\operatorname{Nm}(\mathcal L)=K^3,
\qquad \pi_*\ell=3K,
\qquad \ell P=3d,
\qquad P^2=3d.
\tag{10}
\]

The total space of $K$ has trivial canonical bundle, so adjunction gives $K_T=3P$. Also,

\[
\chi(\mathcal O_T)=3\chi_0+4d,
\qquad \chi(\mathcal L)=\chi(E)=3\chi_0-c.
\]

Riemann–Roch on $T$ now yields

\[
\ell^2=d-2c.
\tag{11}
\]

For $\delta=\ell-P$, equations (10)–(11) prove (2). Since $d+c>0$, this is a nonzero numerical class orthogonal to $P$. In particular, $\mathcal L$ cannot be pulled back from $S$: a pullback with norm $K^3$ would be numerically $P$.

The natural conormal map $v$ supplies more data. It corresponds to a nonzero section of $\mathcal L\otimes\pi^*K$, with an effective Cartier zero divisor $D\subset T$. One has

\[
D\equiv\ell+P=2P+\delta,\qquad DP=6d,
\qquad D^2=10d-2c,\qquad p_a(D)=1+14d-c.
\tag{12}
\]

Pushing forward its section sequence and quotienting by the natural conormal summand gives

\[
0\longrightarrow K^{-2}\oplus K^{-3}
\longrightarrow\Omega_S^1
\longrightarrow\pi_*(\mathcal L|_D)\longrightarrow0.
\tag{13}
\]

The determinant divisor of (13) is the norm divisor $\pi_*D\in|6K|$. Thus the extra spectral class is accompanied by an effective divisor and an actual presentation of the cotangent sheaf, not merely an abstract negative lattice vector.

## Picard group of a very general cubic cover

The following statement uses only a smooth complex surface $S$ with $q(S)=0$ and very ample $K_S=K$:

\[
\boxed{\pi^*:\operatorname{Pic}(S)\xrightarrow{\sim}\operatorname{Pic}(T)
\quad\text{for a very general cubic spectral surface }T.}
\tag{14}
\]

Here is a proof keeping track of the complete section ring, so projective normality of the canonical embedding is not assumed.

Let

\[
R=\bigoplus_{n\ge0}H^0(S,K^n).
\]

Kodaira vanishing, Serre duality, and $q(S)=0$ give $H^1(S,K^n)=0$ for every integer $n$. Thus the full section ring is Cohen–Macaulay of dimension three. Its graded canonical module is $R(1)$, so it is Gorenstein with $a$-invariant one.

Choose three general degree-one parameters and let $A$ be the resulting Artinian reduction. It is Gorenstein with socle in degree four. Very ampleness of $K$ implies $p_g(S)\ge4$, so $\dim A_1=p_g-3>0$. The perfect pairing $A_1\otimes A_3\to A_4$ is therefore surjective. Lifting through the linear parameters proves

\[
R_4=R_1R_3.
\]

Since $A_n=0$ for $n>4$, it also gives

\[
\boxed{R_{n+1}=R_1R_n\quad(n\ge3).}
\tag{15}
\]

In particular, the ideal $R_{\ge2}$ is generated by $R_2$ and $R_3$.

Put $B=R[t]$ with $\deg t=1$, and let $C=\operatorname{Proj}B$ be the normal projective cone. The tautological sheaf $Q=\mathcal O_C(1)$ is an invertible globally generated ample sheaf: near the vertex $t$ trivializes it, and away from the vertex this is the usual line-bundle description over the canonically embedded surface. Equation (15) implies $B_{n+1}=B_1B_n$ for $n\ge3$, hence the third Veronese ring is generated in degree one and $Q^3$ is very ample.

The standard resolution of the vertex is

\[
\rho:Y=\mathbf P_S(\mathcal O_S\oplus K^{-1})\longrightarrow C.
\]

Let $D_\infty$ be the exceptional section, with normal bundle $K^{-1}$, and let $p:Y\to S$. Then

\[
M:=\rho^*Q=\mathcal O_Y(D_\infty)\otimes p^*K,
\qquad \omega_Y=\mathcal O_Y(-2D_\infty).
\tag{16}
\]

For $n\ge2$, the projective-bundle formula gives

\[
H^0(Y,\omega_Y\otimes M^n)
=\bigoplus_{j=2}^n R_j\,t^{n-j}.
\tag{17}
\]

Consequently the Grauert–Riemenschneider canonical sheaf $\rho_*\omega_Y$ on $C$ is the sheaf associated to the homogeneous ideal

\[
J=R_{\ge2}B\subset B.
\]

This is the Grauert–Riemenschneider sheaf, not an unsupported replacement by the dualizing sheaf of the singular cone. Since $J$ is generated in degrees two and three, $\widetilde J\otimes Q^3$ is globally generated; the degree-two generators use global generation of $Q$.

Apply [Ravindra–Srinivas, *The Noether–Lefschetz theorem for the divisor class group*, Theorem 1, printed p.3374](https://www.cs.umsl.edu/~girivaru/dcg.pdf#page=2) to the embedding given by $Q^3$. Its stated hypothesis is global generation of the Grauert–Riemenschneider canonical sheaf after this twist. It gives

\[
\operatorname{Cl}(C)\xrightarrow{\sim}\operatorname{Pic}(T)
\]

for a very general smooth member. Such a member avoids the vertex. The cone resolution identifies

\[
\operatorname{Cl}(C)=\operatorname{Pic}(Y)/\mathbf Z[D_\infty]
\simeq\operatorname{Pic}(S).
\]

The monic spectral surfaces form an open subset of this complete linear system. Translation of the fibre coordinate by a section of $K$ removes the quadratic coefficient, so the same very-general statement holds for the trace-free spectral family. This proves (14).

For comparison, [Su–Wang, Theorem 1.4 and Remark 2.27–Theorem 2.28](https://arxiv.org/pdf/2409.10296#page=11) state a general surface result for spectral degree at least four and explain the Grauert–Riemenschneider global-generation criterion in characteristic zero. Their rank-three warning concerns arbitrary very ample twisting line bundles. The canonical-ring calculation (15) verifies the missing positivity here; their theorem is not silently applied outside its stated range.

## Consequence and limit

Equations (2) and (14) show that a smooth spectral surface of a field on the stable bundle $E$ cannot be very general. More precisely, the polynomial characteristic map

\[
W\longrightarrow H^0(S,2K)\oplus H^0(S,3K)
\]

is not dominant. If it were dominant, its constructible image would contain a nonempty open subset and would meet the very-general locus (14), contradicting the nonzero class $\delta$. Its image closure is therefore a proper algebraic subset.

This yields two concrete structural alternatives for a nonzero field: a singular spectral surface, or a smooth spectral surface carrying the specified extra class and divisor (2), (12), and (13). The nilpotent case has the more restrictive filtration (4), charge (5), and triple cyclic divisor (8).

No argument here forces the characteristic map to meet the very-general locus, forces a nonzero nilpotent field, or excludes the allowed extra divisor class. Vafa–Witten solvability supplies no such argument because all fields on the fixed stable bundle already satisfy its existence criterion. A uniform Chern bound would require new control of these special spectral data or an additional equation genuinely attached to deformation of the natural conormal sequence.
