# Collar Gysin map and virtual Betti bound

## Status

This note gives a new direct topological consequence of the smooth boundary-collar hypothesis. The argument is complete as written and remains pending independent review.

Under the accepted numerical-semiampleness input, any nonzero semipositive form localized in a compact pluriharmonic collar forces a fibration of the threefold over \(\mathbb P^1\). The collar ray need not be assumed rational: the Gysin argument below proves its rationality. If its second-Chern pairing is zero, the general fiber is an abelian surface. Thus this entire subclass has the already established uniform Hodge bound for fibered threefolds. No bound on a basepoint-free multiple is needed.

For every connected regular active collar level \(M\), and every connected finite cover \(\widetilde M\to M\), the result is the absolute componentwise bound

\[
\boxed{\quad
\bigl(b_0,b_1,b_2,b_3,b_4,b_5\bigr)(\widetilde M)
\leq(1,5,10,10,5,1).
\quad}
\tag{1}
\]

Thus the total rational Betti number of each such cover is at most \(32\). No polarization degree, cover degree, diameter, volume, or curvature constant occurs in (1).

The proof also gives a direct replacement for the analytic derivation of the characteristic-class restriction in [Chern restriction on a boundary collar](collar-chern-restriction.md): the relevant Gysin image has rank one by the Hodge index theorem. This proves the restriction statement for every degree-four class annihilating the collar class, and needs no Hermitian–Yang–Mills metric or limiting connection.

The noneffective rational endpoint used by the historical collar notes was already excluded in [Accepted semiampleness and closure of the nonabundant branch](accepted-semiampleness-branch-closure.md). The new global use of the Gysin argument is the removal of the initial rationality assumption, including a criterion from two smooth representatives of an initially real square-zero class. Existence of such a collar or such representatives on every remaining nonfibered threefold is not established.

## Setting

Let \(X\) be a connected smooth projective threefold with

\[
K_X\simeq\mathcal O_X,
\qquad H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0.
\tag{2}
\]

Fix a Kähler form \(\omega\). Let \(h:N\to I\) be a proper pluriharmonic submersion on an open set in \(X\), with connected compact regular level \(M=h^{-1}(s)\). Work in a smaller product collar of this level. Put

\[
\theta=2\partial h,
\qquad \eta=\operatorname{Im}\theta|_M,
\qquad \sigma=\omega|_M.
\tag{3}
\]

The form \(\theta\) is closed, holomorphic, and nowhere zero. The sign of \(\eta\) can be fixed consistently with the collar orientation.

Assume that a nonzero smooth closed semipositive form supported in this collar is

\[
\beta=i\chi(h)\theta\wedge\overline\theta,
\qquad \chi\geq0,
\qquad c_2(X)\cdot[\beta]=0,
\tag{4}
\]

where \(\chi\) has compact support in \(I\). The smooth form extends by zero to \(X\). Its cohomology class is nonzero because

\[
\int_X\beta\wedge\omega^2>0.
\tag{5}
\]

This is the collar package in [Single-collar conormal cohomology](single-collar-conormal-cohomology.md). The results below use only (2)–(4), rather than the additional Lorentz-cone, nonabundance, or canonical-target hypotheses there. The rank-one Gysin and fibration statements do not require the second-Chern equality in (4).

All Betti numbers and unmarked cohomology groups below have rational coefficients, extended to real coefficients when differential forms are used.

## Rank-one Gysin image

Write \(i:M\hookrightarrow X\). The oriented real normal line is trivial. Consequently the Gysin map

\[
i_!:H^1(M,\mathbb R)\longrightarrow H^2(X,\mathbb R)
\tag{6}
\]

has totally cup-isotropic image:

\[
i_!(u)\smile i_!(v)=0
\quad\text{for all }u,v\in H^1(M,\mathbb R).
\tag{7}
\]

Indeed, the self-intersection formula is \(i^*i_!(v)=e(\nu_M)\smile v=0\), and the projection formula gives (7). Equivalently, after extending representatives from \(M\) to the product collar, all Gysin representatives have the common factor \(\rho(h)dh\).

The vanishings in (2) imply \(H^2(X,\mathbb R)=H^{1,1}(X,\mathbb R)\). The Hodge index form

\[
q_\omega(a,b)=\int_Xa\wedge b\wedge\omega
\tag{8}
\]

has signature \((1,b_2(X)-1)\). A totally isotropic real subspace therefore has dimension at most one.

On the collar,

\[
i\theta\wedge\overline\theta
=2dh\wedge\operatorname{Im}\theta.
\tag{9}
\]

The compactly supported Thom-form description of (6) thus puts \([\beta]\) in its image, up to a nonzero scalar. Equation (5) proves

\[
\boxed{\quad
\operatorname{im}i_!=\mathbb R[\beta],
\qquad \operatorname{rank}i_!=1.
\quad}
\tag{10}
\]

The image is defined over \(\mathbb Q\), so the collar ray is automatically rational. This rationality does not imply that \([\eta]\) is rational in \(H^1(M,\mathbb R)\): the kernel of \(i_!\) can contain its irrational component. In particular, (10) does not change the established dense-period obstruction in [Levi collar, divisor incidence, and extension obstruction](levi-collar-divisor-and-extension-obstruction.md).

## Global fibration under the accepted input

**Theorem.** Let \(X\) satisfy (2) and contain the proper regular pluriharmonic collar above. Under the accepted numerical-semiampleness theorem, \(X\) admits a projective morphism

\[
f:X\longrightarrow\mathbb P^1
\]

with connected fibers. If \(c_2(X)[\beta]=0\), the general fiber is an abelian surface.

**Proof.** Choose any nonzero nonnegative compactly supported \(\chi\) and form \(\beta\) as in (4). Equation (10) gives a positive real number \(a\) and a rational divisor class \(D\) with \([\beta]=a\,c_1(D)\). Here the rational \((1,1)\)-class is a rational divisor class by the Lefschetz \((1,1)\)-theorem; a multiple can be made Cartier. The class is nef because \(\beta\) is smooth semipositive. Its square is zero as a differential form, whereas (5) is positive. Thus

\[
D\not\equiv0,\qquad D\text{ is nef},\qquad \nu(D)=1.
\]

Apply the accepted [*Numerical Semiampleness of Nef Adjoint Divisors*, Corollary 1.2](../input/openai/numerical-semiampleness/sections/introduction.tex), the October 3, 2026 source at commit `1581d4cbdd69a0faf34b2089614fe2a814316a6a`. Its exact hypotheses hold for the projective klt pair \((X,0)\), with \(K_X\equiv0\), and the nef rational Cartier divisor \(D\). It provides a semiample rational divisor numerically equivalent to \(D\). Its morphism has image dimension \(\nu(D)=1\). Stein factorization gives a connected-fiber morphism to a smooth projective curve \(C\). The injection \(H^1(C,\mathcal O_C)\hookrightarrow H^1(X,\mathcal O_X)=0\) makes \(C\simeq\mathbb P^1\), proving the asserted fibration.

For a general smooth fiber \(S\), the normal bundle is trivial, and adjunction gives \(K_S\simeq\mathcal O_S\). Its numerical divisor class is a positive multiple of \(D\). The tangent exact sequence on \(S\) gives

\[
\chi_{\mathrm{top}}(S)=\int_Sc_2(S)
=c_2(X)\cdot S=0.
\]

A connected smooth projective surface with trivial canonical bundle is a K3 surface or an abelian surface; the former has Euler characteristic \(24\). Hence \(S\) is abelian. \(\square\)

The morphism, and hence the uniform Hodge bound for this subclass, use the accepted semiampleness theorem rather than an inference about discrete periods of \(\eta\). The bound follows from the fibered theorem already recorded in [Accepted semiampleness and closure of the nonabundant branch](accepted-semiampleness-branch-closure.md), using [Engel–Filipazzi–Greer–Mauri–Svaldi, Corollaries 1.2 and 8.3](https://arxiv.org/html/2507.00973v1#S8). No complementary-cohomology injection is needed for this implication.

In the historical endpoint, \([\beta]=t\,g^*A\) for the same rational nef square-zero class \(A\) that already occurs in its collar package. Thus this argument does not uncover a new nonabundant rational branch: that branch was closed by the accepted input. Its new content applies when a compact collar is obtained without an initially rational nef ray.

## Two smooth representatives of a real class

**Corollary.** Let \(X\) satisfy (2). Suppose that a nonzero real nef class \(\alpha\) has numerical dimension one and at least two distinct smooth semipositive representatives. Then \(\mathbb R_{>0}\alpha\) is a rational ray. Under the accepted semiampleness theorem, \(X\) is fibered and therefore has the established uniform fibered Hodge bound.

**Proof.** Choose \(\vartheta\in\operatorname{SP}(\alpha)\) and a nonconstant smooth potential \(u\) such that \(\vartheta+i\partial\bar\partial u\) is another semipositive representative. [Koike, *Holomorphic foliation associated with a semi-positive class of numerical dimension one*, Theorem 3.5](https://arxiv.org/html/2110.04864v2#S3) applies to this real class, without a rationality hypothesis. It gives either a global morphism to a curve whose fibers are tangent to \(\vartheta\), or a proper pluriharmonic collar about a connected compact regular level of \(u\).

In the first case, let \(A\) be a fiber class. Then \(A^2=\alpha^2=0\), and tangency gives \(\alpha A[\omega]=0\). Both nonzero classes lie in the same closure of the positive cone for (8). The equality case of Hodge index makes \(\alpha\) a positive multiple of the rational class \(A\).

In the collar case, construct \(\beta\) there. Koike's foliation construction makes \(\vartheta\) annihilate its leaves, so \(\vartheta\wedge\beta=0\). Again \(\alpha^2=[\beta]^2=\alpha[\beta][\omega]=0\), and both classes have positive pairing with \([\omega]^2\). Hodge index gives \([\beta]=t\alpha\) for \(t>0\). Equation (10) makes this ray rational. Applying the preceding theorem gives the fibration. \(\square\)

Consequently an irrational nef square-zero ray on a strict projective Calabi–Yau threefold has at most one smooth semipositive representative. This rationality conclusion does not use the accepted semiampleness theorem. With that theorem, every nonfibered member of the target class has at most one such representative in each real numerical-dimension-one class. This is uniqueness among smooth representatives only; nonrigidity among singular positive currents does not contradict it and has not supplied the needed second smooth representative.

## Degree-four restriction

**Proposition.** For every \(\kappa\in H^4(X,\mathbb R)\),

\[
i^*\kappa=0
\quad\Longleftrightarrow\quad
\int_X\kappa\wedge[\beta]=0.
\tag{11}
\]

In particular,

\[
\operatorname{rank}\bigl(i^*:H^4(X,\mathbb R)\to H^4(M,\mathbb R)\bigr)=1,
\qquad i^*c_2(X)=0.
\tag{12}
\]

**Proof.** For every \(u\in H^1(M,\mathbb R)\), the Gysin pairing gives

\[
\int_Mi^*\kappa\wedge u
=\int_X\kappa\wedge i_!(u).
\tag{13}
\]

By (10), the right side vanishes for all \(u\) precisely when \(\kappa\) annihilates \([\beta]\). Poincaré duality on the closed oriented five-manifold \(M\) proves (11). The restriction map is adjoint to the rank-one Gysin map, so has rank one. Applying (4) proves the last assertion. \(\square\)

This proves rational, as well as real, vanishing of \(i^*c_2(X)\). Integral torsion is not excluded. The stable splitting \(TX_{\mathbb R}|_M=TM\oplus\mathbb R\) also gives \(p_1(TM)=0\) rationally.

The argument is specific to the ambient Hodge-index signature in (8). It is not asserted for an arbitrary Kähler threefold with nonzero \(H^{2,0}\).

## Symplectic fiber

The pair \((\eta,\sigma)\) is cosymplectic: both forms are closed and \(\eta\wedge\sigma^2\) is nowhere zero. To check the tangent-bundle content explicitly, let

\[
\mathcal E=TM\cap JTM=\ker\eta\subset TM.
\tag{14}
\]

This is the underlying real bundle of the complex rank-two bundle \(\ker\theta|_M\). Its restriction of \(\sigma\) is symplectic. The kernel of \(\sigma\) on \(TM\) is a real line transverse to \(\mathcal E\). Choose its generator \(R\) with \(\eta(R)=1\).

The exact sequence of complex bundles on \(M\)

\[
0\longrightarrow\mathcal E
\longrightarrow TX|_M
\xrightarrow{\theta}\underline{\mathbb C}
\longrightarrow0
\tag{15}
\]

gives

\[
c_1(\mathcal E)=0\text{ integrally},
\qquad c_2(\mathcal E)=i^*c_2(X)=0\text{ rationally}.
\tag{16}
\]

We now give the usual rational-approximation proof of the needed circle fibration, so that no classification of the original Levi leaves is assumed. Choose a rational cohomology class sufficiently close to \([\eta]\) and represent the difference from \(\eta\) using fixed smooth closed representatives of a basis of \(H^1(M,\mathbb R)\). This produces a closed form \(\eta'\), arbitrarily close in the smooth topology to \(\eta\), with rational periods and \(\eta'(R)>0\). After a positive rescaling, its cohomology class is primitive integral. Integration modulo \(\mathbb Z\) gives a submersion

\[
f:M\longrightarrow S^1.
\tag{17}
\]

Compactness makes it a smooth fiber bundle. The primitive class makes its fiber connected: if a connected total space has a disconnected fiber with \(k>1\) components, monodromy permutes those components transitively and the induced image in \(\pi_1(S^1)=\mathbb Z\) is \(k\mathbb Z\), contradicting primitivity. This construction is the approximation mechanism of [Tischler, *On fibering certain foliated manifolds over* \(S^1\), Topology 9 (1970), 153–154](https://doi.org/10.1016/0040-9383(70)90037-6).

Let \(F=f^{-1}(z)\). Projection along \(R\) identifies \(TF=\ker\eta'|_F\) with \(\mathcal E|_F\). It is an isomorphism of symplectic bundles: adding a multiple of \(R\) does not change \(\sigma\). Thus \(\sigma|_F\) is symplectic, and transporting the complex structure of \(\mathcal E\) supplies a compatible almost complex structure on \(F\) with

\[
c_1(F)=0\text{ integrally},
\qquad c_2(F)=0\text{ rationally}.
\tag{18}
\]

In particular,

\[
\chi(F)=0,
\qquad \operatorname{sign}(F)
=\frac13\int_F(c_1(F)^2-2c_2(F))=0.
\tag{19}
\]

The fibers of (17) are symplectic four-manifolds, not asserted to be complex submanifolds of \(X\). The perturbed distribution need not be the original Levi distribution.

## Absolute and virtual bound

The sole external four-dimensional input is [Bauer, *Almost complex 4-manifolds with vanishing first Chern class*, Corollary 1.2, p. 25](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/719-JDG-79-1-A2-Bauer.pdf#page=1): a closed symplectic four-manifold with torsion first Chern class satisfies

\[
b_2^+(F)\leq3.
\tag{20}
\]

The signature and Euler equalities in (19) imply

\[
b_2^+(F)=b_2^-(F)=b_1(F)-1.
\tag{21}
\]

Since a symplectic form has positive square, \(b_2^+(F)\geq1\). Hence

\[
2\leq b_1(F)\leq4,
\qquad b_2(F)=2b_1(F)-2\leq6,
\tag{22}
\]

and Poincaré duality gives the componentwise estimate

\[
\bigl(b_0,b_1,b_2,b_3,b_4\bigr)(F)
\leq(1,4,6,4,1).
\tag{23}
\]

If \(T_k\) is the monodromy on \(H^k(F,\mathbb Q)\), the Wang sequence gives

\[
b_k(M)
=\dim\ker(T_k-I)+\dim\operatorname{coker}(T_{k-1}-I)
\leq b_k(F)+b_{k-1}(F).
\tag{24}
\]

Equations (23)–(24) prove (1) for \(M\).

For a connected finite cover \(p:\widetilde M\to M\), pull back \(\eta,\sigma,\mathcal E\). The same cosymplectic condition and the characteristic-class vanishings (16) hold on the cover. Repeating the rational approximation and the four-dimensional argument proves precisely the same bound for \(\widetilde M\), independent of its degree. This establishes the virtual assertion in (1).

In particular, the period group of the original closed transverse form \(\eta\) is generated by at most five real numbers. Nondiscreteness remains possible when its rank is at least two. No classification of the symplectic fiber or its fundamental group is used or obtained.

## Complementary contribution

Since \(b_1(X)=0\), the connected two-sided hypersurface \(M\) separates \(X\). Denote the closures of its two complementary components by \(X_+\) and \(X_-\), and use thickened versions for Mayer–Vietoris. The connecting homomorphism

\[
\delta:H^1(M)\longrightarrow H^2(X)
\tag{25}
\]

is the Gysin map up to the orientation sign. Its rank is exactly one by (10). The beginning of Mayer–Vietoris therefore gives

\[
\boxed{\quad
b_1(X_+)+b_1(X_-)=b_1(M)-1\leq4.
\quad}
\tag{26}
\]

Write \(r_k\) for the rank of the difference-of-restrictions map

\[
H^k(X_+)\oplus H^k(X_-)
\longrightarrow H^k(M).
\tag{27}
\]

Exactness gives the more informative identities

\[
\begin{aligned}
b_2(X)&=1+b_2(X_+)+b_2(X_-)-r_2,\\
b_3(X)&=b_2(M)-r_2+b_3(X_+)+b_3(X_-)-r_3.
\end{aligned}
\tag{28}
\]

Consequently,

\[
b_2(X)+b_3(X)
\leq11+\sum_{\varepsilon\in\{+,-\}}
\bigl(b_2(X_\varepsilon)+b_3(X_\varepsilon)\bigr).
\tag{29}
\]

The constant \(11\) is absolute. Equations (26)–(29) identify exactly what a direct topological transfer controls and what it leaves open. The characteristic-class restriction, the small collar Betti numbers, and the existing divisor-incidence statements do not by themselves bound the second and third cohomology of either complementary region. The accepted semiampleness theorem supplies the alternative global fibration route above, so this missing topological injection is not needed once a collar actually exists.

For a precise version of the purely topological gap, put

\[
k_j=\sum_{\varepsilon\in\{+,-\}}
\dim\ker\bigl(H^j(X_\varepsilon)\to H^j(M)\bigr),
\qquad j=2,3.
\tag{30}
\]

If \(t_j\) is the dimension of the intersection of the two restriction images in \(H^j(M)\), then (28) becomes

\[
b_2(X)=1+k_2+t_2,
\qquad b_3(X)=b_2(M)-r_2+k_3+t_3.
\tag{31}
\]

Since \(r_2\geq t_2\), \(t_2\leq b_2(M)\leq10\), and \(t_3\leq b_3(M)\leq10\), this yields

\[
\boxed{\quad
h^{1,1}(X)+h^{2,1}(X)
\leq15+k_2+\tfrac12 k_3.
\quad}
\tag{32}
\]

Thus uniform bounds on the two kernels in (30) would suffice for a direct topological argument. By the long exact sequence of each pair \((X_\varepsilon,M)\), those kernels are the images of \(H^j(X_\varepsilon,M)\to H^j(X_\varepsilon)\). Divisor incidence only excludes effective prime divisors contained in a side; it does not identify these relative-cohomology images with such divisors, and says nothing comparable about the degree-three kernel. No such support theorem or uniform kernel bound is established here.

The remaining problem for the global Hodge conjecture is therefore existence: a compact pluriharmonic collar, or two smooth semipositive representatives of a real numerical-dimension-one class, has not been produced on every remaining nonfibered threefold. In particular, the rationality mechanism makes these useful sufficient criteria rather than resolving the nonfibered case.

On the rank-one locus of a single smooth semipositive representative, the null foliation need not vary holomorphically. [Kalka–Patrizio, *Locally Monge-Ampère Parabolic Foliations*, Proposition 2.5 and Theorem 3.1](https://arxiv.org/pdf/1311.1226) express the leafwise curvature of its complex normal line as the negative square of the Bedford–Burns twist, and prove holomorphicity when every leaf admits a holomorphic covering by \(\mathbb C^2\). The present hypotheses establish neither that parabolicity nor vanishing of the twist. Although the real Bott partial connection is flat along each leaf, it need not preserve the complex structure of the normal line; it therefore supplies neither a flat complex connection nor vanishing of the complex normal first Chern class. Bott flatness cannot be used to integrate away the twist, and this route has not produced the missing second representative or collar.
