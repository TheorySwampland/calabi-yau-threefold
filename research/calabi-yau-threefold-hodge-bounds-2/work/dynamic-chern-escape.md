# A Chern escape from unequal dynamical degrees

Date: 2026-10-28. Status: new deduction continuing commit `3000d31`, with proofs below; pending separate mathematical review. The argument enlarges the uniformly bounded dynamic sector beyond Picard rank four. It does not settle the unrestricted Hodge bound.

## Result

Let $X$ be a smooth connected complex projective threefold with $K_X\simeq\mathcal O_X$ and $H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0$, and let $g$ be an actual biregular automorphism. Put

$$
T=g^*|_{N^1(X)_{\mathbf Q}},\qquad
\lambda=\rho(T),\qquad \mu=\rho(T^{-1}).
$$

These are the first and second dynamical degrees of $g$.

There are two conclusions of different strength.

* If $\lambda\ne\mu$ and $c_2(X)\not\equiv0$, there is an effective prime divisor $E$ with $c_2(X)E<0$, in every Picard rank. The inherited negative-prime program reaches a primitive divisorial contraction after at most two smooth flops. That short path alone does not give a uniform Hodge bound.
* Suppose the characteristic polynomial of $T$ has exactly one irreducible noncyclotomic factor $p$, that factor occurs once, and $p$ is nonreciprocal; every other factor is cyclotomic, with arbitrary multiplicity. Then $X$ has a rational nef big divisor $D$ with $c_2(X)D=0$. It therefore lies in the uniformly bounded birational $c_2$-contraction sector, with no Picard-number hypothesis.

Here an irreducible unit polynomial is called reciprocal when its roots are stable under inversion. A nonreciprocal irreducible factor has no pair of roots whose product is one. The hypothesis in the second conclusion concerns the actual numerical action on $X$; no realization of an abstract lattice or cubic is asserted.

A concrete consequence is

$$
\boxed{\rho(X)\le6,\quad\lambda\ne\mu
\quad\Longrightarrow\quad h^{1,1}(X)+h^{2,1}(X)\le B_0,}
\tag{1}
$$

where $B_0$ is the bounded-sector constant in [nef-reduction.md](nef-reduction.md#main-reduction). The already established statement $\rho\le4$ with infinite automorphism group remains stronger in its rank range, since it also covers equal dynamical degrees.

## Input and scope

The rank-four orbit-sum construction and surface section estimate are in [cubic-field-geometric-escape.md](cubic-field-geometric-escape.md). This note replaces its special-coordinate growth calculation by an exact identity valid for every automorphism, and replaces its one-dimensional fixed-line correction by a correction along a whole fixed rational subspace.

The boundedness conclusion from a rational nef big Chern-null divisor is inherited from [nef-reduction.md](nef-reduction.md#the-second-chern-face), including its nonsimply connected scope and its citation to [Oguiso–Sakurai, Theorems 3.3 and 3.4](https://arxiv.org/pdf/math/9909175). The case $c_2(X)\equiv0$ is already in that bounded class and may be removed at the outset.

The reciprocal-eigenvalue lemma and quadratic-degree fibration are used from [nef-arithmetic-selection.md](nef-arithmetic-selection.md). Equality of the first two dynamical degrees when the inverse first eigenvalue occurs is also [Oguiso–Truong, version 2, Proposition 1(2)](https://arxiv.org/pdf/1309.4851v2#page=4).

The negative-prime short-path statement below is inherited from the old unit, with its recorded status and endpoint qualifications. It is not needed for the new bounded spectral criterion. No independent audit of those inputs is performed here.

## An exact orbit-volume identity

Choose an integral very ample divisor $H$ and put

$$
D_n=T^nH+T^{-n}H\qquad(n\ge1).
\tag{2}
$$

Every $D_n$ is integral and ample. Invariance of the cubic gives the exact identity

$$
\boxed{D_n^3=2H^3+3H^2(T^{2n}+T^{-2n})H.}
\tag{3}
$$

For example, $(T^nH)^2T^{-n}H=H^2T^{-2n}H$. Thus the dominant cubic term does not have to be guessed from a formal list of eigenvalue triples.

Set $R=\max\{\lambda,\mu\}$. A nef Perron eigenvector $u\ne0$ for the appropriate choice of $T$ or $T^{-1}$ has eigenvalue $R$. Since $H$ is ample, $H-\epsilon u$ is ample for sufficiently small $\epsilon>0$. Applying the corresponding even powers and intersecting with $H^2$ shows from (3) that

$$
D_n^3\ge cR^{2n}
\tag{4}
$$

for some $c>0$. The other mixed nef terms in (3) are nonnegative.

Let $S_g$ denote the action on numerical curve classes. The divisor–curve pairing identifies its spectrum with the reciprocals of the spectrum of $T$, and the cup product is equivariant. Consequently, for any fixed divisor $A$,

$$
\begin{aligned}
(T^nH)^2A&=O(n^k\mu^n),\\
(T^{-n}H)^2A&=O(n^k\lambda^n),\\
(T^nH)(T^{-n}H)A&=O(n^k(\lambda\mu)^n),
\end{aligned}
$$

for a sufficiently large fixed integer $k$. These estimates are ordinary finite-dimensional operator-norm bounds; polynomial factors allow arbitrary Jordan blocks. Hence

$$
D_n^2A=O(n^k(\lambda\mu)^n),\qquad
D_nA^2=O(n^kR^n).
\tag{5}
$$

If $\lambda\ne\mu$, then

$$
R^2>\lambda\mu.
\tag{6}
$$

This strict inequality is the growth gap used below. When $\lambda=\mu$, including the reciprocal Salem case, the rates $R^2$ and $\lambda\mu$ agree. Neither (3) nor this proof supplies a strict gap in that case.

## An effective divisor with negative Chern degree

Fix a smooth divisor $S\in|mH|$ for an integer $m>2$. Adjunction gives $K_S=S|_S$, which is very ample. Set $L_n=D_n|_S$. A nonzero section of $2K_S$, Kodaira vanishing for $K_S+(L_n+K_S)$, and surface Riemann–Roch give

$$
h^0(S,L_n)
\le\frac12D_n^2S+\frac32D_nS^2+S^3+\chi(\mathcal O_S).
\tag{7}
$$

On $X$, Kodaira vanishing and Riemann–Roch give

$$
h^0(X,D_n)=\frac16D_n^3+\frac1{12}c_2(X)D_n,
\qquad c_2(X)D_n=2c_2(X)H.
\tag{8}
$$

Equations (4)–(7) imply

$$
h^0(X,D_n-S)
\ge h^0(X,D_n)-h^0(S,L_n)>0
\qquad(n\gg0).
\tag{9}
$$

If $c_2(X)\not\equiv0$, its nonnegativity on the nef cone and positivity on the interior give $c_2(X)H>0$. But

$$
c_2(X)(D_n-S)=(2-m)c_2(X)H<0.
\tag{10}
$$

An effective representative of $D_n-S$ therefore has a prime component $E$ with $c_2(X)E<0$. This proves the first production statement without a Picard-rank or factorization hypothesis.

The old [negative-Chern prime short-path theorem](../../calabi-yau-threefold-hodge-bounds/work/negative-chern-prime-short-path.md#the-negative-prime-program) then provides an actual effective-divisor program with at most two smooth negative flops before a primitive divisorial endpoint. Its numerical possibilities are

$$
(E^3,c_2(X)E,\chi(\mathcal O_E))
\in\{(9,-6,1),(8,-4,1),(7,-2,1),(1,-2,0),(-5,-2,-1)\}.
\tag{11}
$$

The inherited statement retains the possible nonnormal vertical endpoint of cube $-5$; it does not assert its realization or smoothability. Planes, the degree-eight Hirzebruch exception, and type-III endpoints prevent treating the short path as a universal smoothing or Hodge-budget theorem. The new input here is production of the negative prime from unequal dynamical degrees.

## One nonreciprocal irreducible block

Assume the spectral hypothesis in the second result. Both nef Perron eigenvalues $\lambda$ and $\mu^{-1}$ lie in the single noncyclotomic factor $p$. They cannot be reciprocal: otherwise irreducibility would make $p$ reciprocal. Thus $\lambda\ne\mu$. Reverse $g$ if necessary so that $\lambda>\mu$.

We may take a positive power killing the cyclotomic roots while retaining a single irreducible nonreciprocal block. Here is the needed arithmetic justification. The real sum of the generalized eigenspaces of modulus $\lambda$ is totally isotropic for an ample Hodge-index form: any product of two vectors in its complexification has spectral modulus $\lambda^2$ on numerical curves, which is impossible because $\lambda^2>\mu$. The ample Hodge-index form has Witt index one. Hence $\lambda$ is the unique eigenvalue of modulus $\lambda$, and its generalized eigenspace has dimension one.

For every positive integer $r$, the field $\mathbf Q(\lambda^r)$ equals $\mathbf Q(\lambda)$. A strict field drop would give another conjugate $\zeta\lambda$, with $\zeta^r=1$, of the same modulus as $\lambda$. Thus the noncyclotomic block remains irreducible after the chosen power. It remains nonreciprocal as well: an inverse eigenvalue after a power would force equality of the two dynamical degrees by the reciprocal-eigenvalue lemma, contrary to $\lambda\ne\mu$.

For this power write

$$
V=N^1(X)_{\mathbf Q}=W\oplus U,
\tag{12}
$$

where $T|_W$ is unipotent and $T|_U$ has irreducible nonreciprocal characteristic polynomial. The cubic has no mixed terms between these two summands:

$$
W^2U=0,\qquad WU^2=0.
\tag{13}
$$

Indeed, the tensor action on $W\otimes W\otimes U$ has no eigenvalue one. Neither does the action on $W\otimes\operatorname{Sym}^2U$, since no two roots of the irreducible nonreciprocal polynomial multiply to one. An invariant cubic functional on either space is therefore zero, also when the unipotent action on $W$ has Jordan blocks.

Thus

$$
F(w+z)=G(w)+F_U(z).
\tag{14}
$$

Write an integral ample class as $H=w_H+z_H$. The nef Perron vectors $u,v$ lie in $U$, are independent, and satisfy $Huv>0$. Consequently $q_H|_U$ has a positive direction. Since (13) makes the full ample Hodge-index form an orthogonal sum, it follows that

$$
q_H|_W=q_{w_H}^G\text{ is negative definite}.
\tag{15}
$$

If $W=0$, the invariant Chern functional vanishes identically and the bounded identity-contraction case already applies. In the following assume $W\ne0$.

## The complementary action is actually fixed

Define the closed cone

$$
\mathcal C=\{w\in W_{\mathbf R}:q_w^G\text{ is negative semidefinite}\}.
\tag{16}
$$

It has nonempty interior by (15). For every nonzero $w\in\mathcal C$,

$$
G(w)<0.
\tag{17}
$$

To see this, $G(w)=q_w^G(w,w)\le0$. Equality would imply $q_w^G(w,-)=0$ by negative semidefiniteness. In particular $q_{w_H}^G(w,w)=0$, contradicting (15).

Continuity on $\mathcal C$ intersected with a unit sphere shows that every negative level set of $G$ in $\mathcal C$ is compact. The action $T|_W$ preserves both $G$ and $\mathcal C$. Choose a basis of $W$ inside the interior of $\mathcal C$; every vector in this basis has bounded orbits. Thus the powers of $T|_W$ are bounded. A unipotent matrix with bounded powers is the identity, so

$$
\boxed{T|_W=I.}
\tag{18}
$$

This uses the actual cubic and Hodge signature, rather than assuming semisimplicity of the cyclotomic part.

## A prime outside the fixed space uses the positive direction

The curve class $\gamma=uv$ is nonzero. It annihilates $W$ by (13), and on $U$ it satisfies

$$
\gamma(Tz)=\frac{\mu}{\lambda}\gamma(z).
\tag{19}
$$

Its rational kernel in $U$ is a $T$-invariant rational subspace. Irreducibility of $U$ and $\gamma\ne0$ therefore give

$$
\{z\in U_{\mathbf Q}:\gamma(z)=0\}=\{0\}.
\tag{20}
$$

Let $E=w_E+z_E$ be any effective prime divisor. If $z_E\ne0$, then $uvE>0$: it is nonnegative because $u,v$ are nef, and it cannot be zero by (20). Hence $q_E|_U$ has a positive direction, for example $u+v$.

For an integral prime surface, $q_E$ has positive index at most one. This follows by pulling divisor restrictions to a resolution of its normalization and applying surface Hodge index; singular and nonnormal primes are included. The orthogonal decomposition (13) then implies

$$
\boxed{z_E\ne0\quad\Longrightarrow\quad q_{w_E}^G\le0.}
\tag{21}
$$

No sign condition on the Chern degree of this individual prime is needed.

## The effective orbit sum supplies a basis of prime divisors

Use (9) with $m=3$, for the power of $g$ fixed above, and choose an effective divisor

$$
A_n\sim D_n-3H.
$$

Its $W$ component is $-w_H$, by (18). Separate the prime components of $A_n$ whose numerical classes lie in $W$, writing their sum with multiplicities as $Z$, from the remaining components. Equation (21) gives

$$
q_Z^G=-q_{w_H}^G-
\sum_{z_E\ne0}\operatorname{mult}_E(A_n)q_{w_E}^G,
\tag{22}
$$

which is positive definite on $W$ by (15).

The distinct primes $E_1,\ldots,E_s$ in $Z$ span $W$. Otherwise choose a nonzero $a\in W$ orthogonal to their span for the negative-definite form $q_H|_W$. Then $HE_i a=0$. Surface Hodge index on each $E_i$, using $H^2E_i>0$, gives $E_i a^2\le0$. Summing with their positive multiplicities contradicts $Za^2>0$ from (22).

They are also linearly independent. A nontrivial relation with both signs could be written as $P\equiv Q$, where $P,Q$ are nonzero positive combinations with disjoint prime supports. Distinct effective primes have nonnegative intersection against $H$, so $HPQ\ge0$. But $P\in W\setminus\{0\}$ gives $HP^2<0$ by (15), a contradiction. A relation with only one sign is excluded by $H^2E_i>0$.

Thus

$$
\boxed{E_1,\ldots,E_s\text{ form a rational basis of }W.}
\tag{23}
$$

## Positive correction and a big Chern-null divisor

Let

$$
M_{ij}=-HE_iE_j,\qquad b_i=H^2E_i>0.
\tag{24}
$$

The matrix $M$ is positive definite, and its off-diagonal entries are nonpositive. Since $H=w_H+z_H$ and all mixed terms vanish, the coefficients in

$$
-w_H=\sum_i a_iE_i
\tag{25}
$$

satisfy $Ma=b$. They are rational and strictly positive. Indeed, writing $a=a^+-a^-$ with disjoint nonnegative supports, a nonzero negative part would give

$$
(a^-)^{\mathsf T}b
=(a^-)^{\mathsf T}Ma^+-(a^-)^{\mathsf T}Ma^-<0,
$$

contrary to $b>0$. Thus $a\ge0$. If $a_i=0$, then $b_i=\sum_{j\ne i}M_{ij}a_j\le0$, also impossible.

Define the rational divisor class

$$
\boxed{D=H+\sum_i a_iE_i=H-w_H=z_H\in U_{\mathbf Q}.}
\tag{26}
$$

For every $E_i$, mixed-term vanishing gives $DHE_i=D^2E_i=0$. Surface Hodge index implies $D|_{E_i}\equiv0$. On a curve outside their union, (26), ampleness of $H$, and effectivity of all $E_i$ give strictly positive degree. Hence $D$ is nef.

Furthermore,

$$
D^3=H^3-G(w_H)>0,
\tag{27}
$$

because (15) gives $G(w_H)<0$. The Chern functional is invariant and $T-I$ is invertible on $U$, so $c_2(X)D=0$. Thus $D$ is nef and big. A divisible integral multiple defines a birational $c_2$-contraction, mapping the selected prime divisors to points. The bounded-sector theorem applies.

This proves the all-rank spectral criterion. It supplies an actual rational nef divisor on the original smooth model; no smoothing or preservation of the cubic across flops is required.

## A low-rank consequence

Assume $\rho\le6$, $c_2\not\equiv0$ and $\lambda\ne\mu$, reversing $g$ so that $\lambda>\mu$. The irreducible factor containing $\lambda$ has degree at most five, because the invariant Chern functional supplies an eigenvalue one. It occurs once by the peripheral simplicity argument above.

Degree two gives a fibration by the quadratic theorem. In degrees four or five, the remaining factors are cyclotomic, so the all-rank criterion applies. Degree three has the same conclusion unless a second, quadratic noncyclotomic factor is present. That last spectrum cannot occur on the actual threefold, as follows.

After an even power killing the cyclotomic roots, let $K$ be the irreducible cubic summand, with positive norm-one roots $a_1,a_2,a_3$, and let the quadratic summand have roots $b,b^{-1}>0$. No mixed cubic term couples $K$ to its complement:

* A product involving one cubic root and at most two quadratic roots would identify a degree-three number with a number of degree at most two.
* A product of two distinct cubic roots is $a_i a_j=a_k^{-1}$, so coupling it to a quadratic root is equally impossible.
* A square $a_i^2$ still has degree three, so it cannot be the inverse of a quadratic root.
* Products with a root from the unipotent eigenvalue-one part give the same exclusions.

The cubic therefore splits as a nonzero norm form on $K$ plus a cubic on the complementary summand. The norm coefficient cannot vanish, since then every ample Hodge form would have a radical containing $K$. Its Hessian has trace zero and is nondegenerate at an ample class, so it has a positive direction. Full Hodge index makes the complementary Hessian negative definite.

The compact-level argument (16)–(18), applied to that complementary cubic, forces bounded powers of its action. This contradicts the quadratic eigenvalue $b>1$. Thus the extra quadratic block is impossible, completing the proof of (1).

The square of a cubic unit cannot become rational: that would make its degree at most two. More generally its degree stays three under the powers used here, by the peripheral argument when it carries $\lambda$, or directly by the prime degree of its field and the fact that no positive power of a nontrivial unit is rational. Hence no unmentioned loss of the cubic summand occurs in this reduction.

## Remaining dynamic obstruction

For arbitrary rank, unequal dynamical degrees now supply an actual negative-Chern prime and a short route to a divisorial endpoint. The single irreducible nonreciprocal block gives the additional geometry needed to turn that production into a big Chern-null nef divisor.

With several genuinely interacting noncyclotomic factors, the cubic may have mixed terms whose eigenvalue products equal one. The orthogonal decomposition (13) can then fail, and the rational annihilator of $uv$ need not be zero on all nonfixed directions. A produced prime is not thereby forced into the subspace removed by the correction (26). The short flop program also need not preserve a biregular action or supply a smoothable target with a uniform Hodge budget.

Conversely, if an actual cubic splits into two invariant orthogonal summands and one already contributes its positive Hodge direction, the other has negative-definite ample Hessian. The compact-level argument forces finite numerical dynamics on that other summand. Thus multiple expanding blocks require actual mixed cubic coupling; mere existence of several algebraic eigenvalues is insufficient.

Equal-degree dynamics, including a reciprocal Salem block, remains separate: (6) fails, and cubic and surface growth can have the same leading exponential rate. Finite-automorphism varieties remain outside this production argument. No uniform Hodge estimate is claimed for these remaining sectors.
