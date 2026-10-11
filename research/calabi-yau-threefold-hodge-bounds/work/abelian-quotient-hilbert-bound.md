# Hilbert bound for an abelian quotient

Date: 2026-10-12.

Status: derived construction-class obstruction, with proof below, pending independent review. It uses finite integral holonomy, the vanishing of $H^2(\mathcal O)$, and Picard rank one. It does not prove boundedness for arbitrary canonical Calabi–Yau threefolds. The symbol $\Gamma$ below is a Hilbert coefficient, not an asserted ordinary second Chern number of a singular tangent sheaf.

## Theorem

Let $A$ be an abelian threefold, let a finite group act on $A$, and let $X$ be its quotient. Assume

$$
K_X\simeq\mathcal O_X,\qquad
H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0,\qquad
\rho(X)=1.
$$

Suppose $X$ has canonical singularities, and let $H$ be an ample Cartier divisor whose class generates $\operatorname{Pic}(X)/\operatorname{Pic}(X)_{\mathrm{tors}}$. Then the pairs $(d,\Gamma)$ in

$$
\chi(X,\mathcal O_X(mH))=\frac d6m^3+\frac\Gamma{12}m,
\qquad d=H^3,
$$

range over a finite set. In particular, neither primitive degree nor the Hilbert linear coefficient can be unbounded in this construction class.

Primitivity here has the usual free-lattice meaning. Merely asking that a line bundle not be a tensor power, while ignoring torsion in the Picard group, would be weaker: an element $(p^r,1)$ of $\mathbb Z\oplus\mathbb Z/p$ need not be divisible despite its arbitrarily divisible free component.

The conclusion does not require very ampleness, projective normality, or an arithmetically Gorenstein embedding. Imposing those additional conditions cannot evade the bound.

## Removing translation

For an automorphism $g$ of an abelian variety, write $g=t_{a_g}\circ\ell_g$, with $\ell_g$ fixing the origin. The subgroup $T$ consisting of translations in the original finite group is normal. Pass to the abelian variety $B=A/T$. The residual finite group $F$ acts faithfully on $B$, and its linear-part representation is faithful: an element with trivial linear part would have come from a translation already removed. Thus

$$
X=B/F,\qquad
F\hookrightarrow\operatorname{Aut}(H_1(B,\mathbb Z))\simeq\operatorname{GL}_6(\mathbb Z).
$$

Write $s=|F|$ and $q:B\to X$. The degree of $q$ is $s$. The remaining action can be affine; a common fixed point is not assumed. Translation acts trivially on integral cohomology, so the affine cocycle will not enter the lattice argument.

The Jordan–Zassenhaus theorem gives only finitely many conjugacy classes of finite subgroups of $\operatorname{GL}_6(\mathbb Z)$. Equivalently, the possible finite integral holonomy modules in this fixed dimension form a finite list. One formulation is recorded in [Webb, *Finite Group Representations*, Section 1, Exercise 5](https://www.math.uchicago.edu/~margalit/repthy/Webb%2C%20Finite%20group%20reps%20for%20the%20pure%20mathematician.pdf). In particular $s$ has an absolute upper bound $N_6$.

This step is why arbitrarily large translation subgroups do not create new unbounded holonomy data: their quotient changes the abelian variety first, and its new integral lattice still belongs to the same fixed-rank classification problem.

## The invariant alternating form

Finite pushforward and averaging give

$$
H^2(B,\mathcal O_B)^F=H^2(X,\mathcal O_X)=0.
$$

Its complex conjugate vanishes as well. Consequently every invariant rational class in $H^2(B,\mathbb Q)$ is of Hodge type $(1,1)$. By the Lefschetz $(1,1)$ theorem,

$$
H^2(B,\mathbb Q)^F=\operatorname{NS}(B)^F\otimes\mathbb Q.
$$

Pullback identifies the latter space with $\operatorname{NS}(X)\otimes\mathbb Q$. Injectivity follows from finite pullback; rational surjectivity follows from the norm-and-descent argument in the next section. Therefore

$$
\operatorname{rank}H^2(B,\mathbb Z)^F=\rho(X)=1.
$$

Let $\eta$ be the primitive generator with the sign for which

$$
q^*H=k\eta,\qquad k\in\mathbb Z_{>0}.
$$

The integral class $\eta$ is the first Chern class of a line bundle $P$ on $B$. Since a positive multiple is ample, $P$ is ample. On the marked lattice $\Lambda=H_1(B,\mathbb Z)$, $\eta$ is the primitive invariant alternating form in $\Lambda^2\Lambda^*$. Its cube

$$
u=\int_B\eta^3>0
$$

is determined by the integral representation and the choice of sign. Jordan–Zassenhaus therefore implies that the possible positive integers $u$ belong to a finite set. Let their maximum be $U_6$.

No assertion that the complex structures themselves form a finite set is made. For example, a tetrahedral rotation group acting irreducibly on the three factors of $E^3$ has a one-dimensional invariant second cohomology space while the elliptic modulus can vary. The argument fixes the relevant alternating form and its cube, not the complex structure.

## Uniform descent index

Start with the line bundle $P$ representing $\eta$, and form

$$
N=\bigotimes_{g\in F}g^*P.
$$

Permutation of the factors gives $N$ a canonical $F$-linearization, and $c_1(N)=s\eta$. At a point of $B$, its stabilizer acts on the fiber of $N$ by a character whose order divides $s$. Hence every stabilizer acts trivially on $N^{\otimes s}$. The finite-group descent criterion then produces a line bundle $M$ on the quotient with

$$
q^*M\simeq N^{\otimes s},\qquad c_1(q^*M)=s^2\eta.
$$

This also proves the rational surjectivity used above: the same construction applies to every invariant integral Néron–Severi class, without the rank-one hypothesis.

Since $H$ generates the free Picard group of $X$, one has $M\equiv mH$ for an integer $m>0$. Pulling back and comparing the primitive generator gives

$$
mk=s^2.
$$

Thus $k$ divides $s^2$, independently of the abelian variety, its isogeny presentation, and the affine cocycle. In particular,

$$
\boxed{d=H^3=\frac{k^3u}{s}\le s^5u\le N_6^5U_6.}
$$

The proof deliberately uses the sufficient exponent $s^2$; a sharper descent exponent is unnecessary.

## The Hilbert coefficient

Canonical singularities are rational and Cohen–Macaulay. Since the canonical divisor is Cartier and trivial, Serre duality makes the Hilbert polynomial odd in dimension three. Its leading coefficient is $d/6$, and $\chi(\mathcal O_X)=0$ under the stated cohomology assumptions. This gives the displayed definition of $\Gamma$.

Kawamata–Viehweg vanishing gives $H^i(X,H)=0$ for $i>0$. Pullback injects sections into the ample line bundle on the abelian cover, whose higher cohomology vanishes. Abelian Riemann–Roch therefore yields

$$
0\le h^0(X,H)\le h^0(B,q^*H)
=\frac{(q^*H)^3}{6}
=\frac{sd}{6}.
$$

Using $\Gamma=12h^0(X,H)-2d$, one obtains

$$
\boxed{-2d\le\Gamma\le2(s-1)d.}
$$

Both $s$ and $d$ are bounded, and $\Gamma$ is an integer, proving the theorem. This proof does not identify $\Gamma$ with an ordinary $c_2(X)H$ and does not require an orbifold Riemann–Roch correction formula.

## Consequence for a standard embedding

If $H$ is very ample, its ambient dimension $h^0(X,H)-1$ is bounded by the same argument. Only finitely many Hilbert polynomials and ambient dimensions occur, so these embedded quotients lie in a finite union of projective Hilbert schemes. Thus their embedded deformation tangent dimensions are bounded as well. The restricted Euler sequence, $H^1(X,H)=0$, and $H^2(\mathcal O_X)=0$ give $H^1(X,T_{\mathbb P^N}|_X)=0$. Hence every first-order abstract deformation lifts to a deformation of this embedding, so abstract deformation tangent dimensions are bounded in the very ample subclass too.

For every nonzero integer $m$, vanishing and Serre duality give $H^1(X,mH)=H^2(X,mH)=0$, and the same holds at $m=0$ by hypothesis. Thus a normally generated embedding by $H$ is arithmetically Cohen–Macaulay. Triviality of the dualizing sheaf makes its homogeneous coordinate ring Gorenstein with $a$-invariant zero. These graded-ring properties are compatible with the theorem but do not weaken the lattice obstruction.

## Hodge corollary for a crepant resolution

There is also a direct, very coarse Hodge bound that does not require Picard rank one or the cohomology vanishing in the theorem. Let a finite group $G$ act on an abelian threefold $A$, preserving a holomorphic volume form. If $Y\to A/G$ is a smooth projective crepant resolution, then

$$
\boxed{h^{1,1}(Y),\ h^{2,1}(Y)\le185{,}794{,}505.}
$$

This is a deduction from standard orbifold Hodge theory, not a claimed new general bound for Calabi–Yau threefolds.

As above, remove the translation subgroup and write $A/G=B/F$, with $F\subset\operatorname{GL}_6(\mathbb Z)$. Minkowski's multiplicative bound gives

$$
|F|\le M_6=2^{10}3^4\cdot5\cdot7=2{,}903{,}040.
$$

For the stated constant and theorem, see [Serre, *Bounds for the orders of finite subgroups of $G(k)$*, Section 1.1](https://www.college-de-france.fr/media/jean-pierre-serre/UPL3821667391778701726_6___Bounds_for_the_orders.pdf). No claim that a group of order $M_6$ occurs in this geometric setting is needed.

For a nonidentity $g\in F$, its linear part $\ell_g$ is nontrivial, semisimple, and has complex determinant one. Its fixed tangent space has complex dimension zero or one. The fixed locus $B^g$ is either empty or a translate of $\ker(1-\ell_g)$, so its connected components are points or elliptic curves. Put $L=H_1(B,\mathbb Z)$ and $D=1-\ell_g$ on $L$. The number of these components, when nonempty, is

$$
c_g=|\operatorname{tors}(L/DL)|.
$$

Indeed this torsion group is the quotient of the saturated image lattice $(D L_{\mathbb R})\cap L$ by $D L$, which is the component group of the torus kernel. If $r=\operatorname{rank}D$, Smith normal form identifies $c_g$ with the greatest common divisor of all $r\times r$ minors of $D$. It therefore divides the sum of the principal minors of that size. Since $D$ is semisimple, this sum equals the nonzero product of its nonzero eigenvalues. Each has absolute value at most two; hence

$$
c_g\le\left|\prod_{\lambda\ne0}\lambda(D)\right|\le2^r\le64.
$$

The orbifold Hodge formula computes $H^{p,q}(Y)$ from the $F$-invariant cohomology of $B$ and the age-shifted cohomology of $B^g$, followed by invariants under the centralizer of $g$, for nonidentity conjugacy classes $[g]$. Its identification with the Hodge numbers of a crepant resolution follows, for example, from [Yasuda, *Twisted jets, motivic measures and orbifold cohomology*, Theorem 1.5](https://doi.org/10.1112/S0010437X03000368). The hypotheses apply because volume preservation excludes divisorial stabilizers and makes the quotient Gorenstein.

The identity sector contributes at most $h^{1,1}(B)=h^{2,1}(B)=9$. Each nonidentity sector has integral age one or two. Its contribution to $h^{1,1}$ is at most one per fixed component; its contribution to $h^{2,1}$ is at most one per elliptic component. Centralizer invariants cannot increase these dimensions. Since there are at most $|F|-1$ nonidentity conjugacy classes,

$$
h^{1,1}(Y),\ h^{2,1}(Y)
\le9+64(|F|-1)
\le9+64(M_6-1)
=185{,}794{,}505.
$$

The conclusion is conditional on the existence of the stated smooth projective crepant resolution. It does not identify the deformation tangent space of a singular quotient with that of its resolution.

## Scope

For a finite action preserving a holomorphic volume form on an abelian threefold, local stabilizers lie in $SL_3(\mathbb C)$ and have no nontrivial pseudoreflections. Their quotient singularities are canonical and Gorenstein. The theorem therefore addresses a natural source of actual canonical Calabi–Yau singularities, rather than a numerical surrogate or a noncanonical cone.

Its decisive input is rank one together with $H^2(\mathcal O)=0$. In higher Picard rank, the invariant alternating-form lattice has more than one direction, and primitive ample classes can have arbitrarily large cubes and Hilbert coefficients even on a fixed variety. The canonical condition alone does not prevent that elementary phenomenon.

The result rules out unbounded primitive Hilbert data from strict rank-one finite abelian quotients. It leaves canonical Calabi–Yau threefolds without such a cover, including non-quasismooth weighted constructions, unresolved.

This canonical quotient class is separate from the noncanonical constructions in [quadratic-smoothing-obstruction.md](quadratic-smoothing-obstruction.md) and [gorenstein-hilbert-obstruction.md](gorenstein-hilbert-obstruction.md). In all three notes, $\Gamma$ denotes a Hilbert coefficient; the Hodge corollary above concerns an actual smooth crepant resolution and does not turn $\Gamma$ into an ordinary tangent-bundle Chern number on the singular quotient.
