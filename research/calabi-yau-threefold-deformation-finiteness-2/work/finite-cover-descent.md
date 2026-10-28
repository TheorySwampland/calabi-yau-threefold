# Finite-cover descent and the divisor-action obstruction

Date: 2026-10-28.

## Status

The covering-space route gives a general reduction, but does not settle unrestricted deformation finiteness. For an algebraically bounded collection of strict smooth projective Calabi–Yau threefolds, the orders of all finite automorphism subgroups are uniformly bounded. Their free quotients are bounded whenever the deck group acts trivially on numerical divisor classes. In particular, a bounded collection of Picard-number-one covers cannot produce unbounded free quotients.

For an arbitrary free action, a norm line bundle reduces the remaining volume estimate to one mixed intersection, rather than to three independent orbit classes. The exact formula and bound are proved below. The uncontrolled step is to choose a small polarization with uniformly bounded displacement under the faithful numerical action. A separate universal bound on the simply connected covers is still required.

The arguments below are research deductions with complete proofs at their stated scope; they have not received independent review. No supplied paper is re-proved or independently audited.

## Setup

Let \(\mathcal C\) be the class in the [problem](../input/56-calabi-yau-threefold-deformation-finiteness.md). Write

\[
\eta(Y)=\min\{H^3:H\in\operatorname{Pic}(Y),\ H\text{ nef and big}\}.
\]

The minimum exists because ample integral divisors exist and their positive cubes are integers. Let a finite group \(G\subset\operatorname{Aut}(Y)\) act freely, put \(n=|G|\), and denote the quotient by \(p:Y\to X=Y/G\).

“Bounded” below means algebraically bounded, with every member occurring in a projective family of finite type. After finite stratification, the relevant families may be taken smooth over smooth bases and equipped with relative very ample line bundles.

## Known covering reduction

The Beauville–Bogomolov decomposition implies that a member of \(\mathcal C\) with infinite fundamental group has a finite étale cover by an abelian threefold or by a product of a K3 surface and an elliptic curve. Hashimoto–Kanazawa, [arXiv:1409.7601v3](https://arxiv.org/pdf/1409.7601v3), Theorem 6.4, classify this entire infinite-fundamental-group sector into fourteen deformation types: six of type A and eight of type K. In particular, the two possible groups in their Theorem 6.1 do **not** mean two type-A deformation families.

Only the finiteness consequence is needed here. Their explicit algebraic presentations, together with local algebraization of polarized deformations, put this sector within finitely many classes for the problem's smooth projective relation. The local point is that \(H^2(\mathcal O)=0\) allows a chosen ample line bundle to extend to every sufficiently small deformation, while ampleness is open. Taking a sufficiently high power realizes such a neighborhood in the smooth locus of a projective Hilbert family. Thus the local deformation steps can be replaced by smooth projective ones without inserting singular fibers.

For a member with finite fundamental group, the universal cover is a smooth projective simply connected threefold with trivial canonical bundle. The decomposition theorem shows that it again belongs to \(\mathcal C\): in complex dimension three, a compact simply connected cover has no torus factor and cannot split into lower-dimensional nontrivial factors with trivial canonical bundle. Consequently the remaining covering problem concerns free actions on simply connected strict CY3s.

This removes the infinite-fundamental-group sector uniformly. It does not supply a bound for the simply connected sector.

## Free quotient

**Lemma 1.** Every free finite quotient of a member of \(\mathcal C\) again belongs to \(\mathcal C\).

**Proof.** The quotient is smooth and projective, and \(H^i(X,\mathcal O_X)=H^i(Y,\mathcal O_Y)^G=0\) for \(i=1,2\). Let \(g\ne1\). The holomorphic Lefschetz number of \(g\) on \(\mathcal O_Y\) is zero because \(g\) has no fixed point. Only \(H^0(\mathcal O_Y)\) and \(H^3(\mathcal O_Y)\) contribute, so \(g\) acts trivially on \(H^3(\mathcal O_Y)\), and hence on the one-dimensional space \(H^0(K_Y)\). The nowhere-zero holomorphic volume form therefore descends to \(X\). ∎

Thus no additional volume-form-invariance assumption is necessary for a free action in complex dimension three.

## Uniform finite group bound

**Proposition 2.** If \(\mathcal B\subset\mathcal C\) is algebraically bounded, there is an integer \(D_{\mathcal B}\) such that every finite subgroup of \(\operatorname{Aut}(Y)\), for every \(Y\in\mathcal B\), has order at most \(D_{\mathcal B}\).

**Proof.** Choose finitely many smooth projective families with smooth bases covering \(\mathcal B\), together with relative ample line bundles \(J\). Smooth proper families have locally constant integral cohomology. Their finitely many connected bases therefore give a common bound \(r\) for \(b_2(Y)\), and a common exponent \(t\) killing the torsion subgroup of \(H^2(Y,\mathbb Z)\).

The exponential sequence and \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\) identify \(\operatorname{Pic}(Y)\) with \(H^2(Y,\mathbb Z)\). If an automorphism acts trivially on the free numerical divisor lattice, it sends \(J\) to \(J\) tensored by a torsion line bundle. It therefore preserves \(J^{\otimes t}\) as an actual line bundle. This torsion-killing step is needed when \(Y\) is not simply connected.

After a common further power, \(J^{\otimes t}\) is relatively very ample and defines a projective embedding. Its polarized automorphism scheme is a finite-type stabilizer in the appropriate projective linear group. Every geometric fiber has tangent space

\[
H^0(Y,T_Y)\cong H^0(Y,\Omega_Y^2)=0,
\]

where contraction with the volume form gives the isomorphism. Hence this stabilizer has finite fibers. A finite-type morphism with finite fibers has a uniform bound on their lengths, by Noetherian induction and generic finiteness on each stratum. Denote a common bound by \(C\).

For a finite group \(G\), let \(K\) be the kernel of its action on the free numerical divisor lattice. Then \(|K|\le C\). The image is a finite subgroup of \(\mathrm{GL}_{r}(\mathbb Z)\). The principal congruence subgroup modulo three is torsion-free, so the image injects into \(\mathrm{GL}_{r}(\mathbb F_3)\). In particular,

\[
|G|\le C\,|\mathrm{GL}_{r}(\mathbb F_3)|\le C3^{r^2}.
\]

Taking the maximum over the finitely many families proves the claim. ∎

This is the bounded-family form of the finite-subgroup mechanism in Prokhorov–Shramov, [arXiv:1307.1784v4](https://arxiv.org/pdf/1307.1784v4), Theorem 1.8(i) and the discussion after Question 9.4. The proof above makes the uniformity and the Picard-torsion issue explicit. It bounds orders, not conjugacy classes of finite actions.

## Norm estimate

Let \(H\) be an integral nef and big divisor on \(Y\), and set

\[
A=\sum_{g\in G}g^*H,
\qquad d=H^3>0,
\qquad q(H,G)=\max_{g\in G}H^2g^*H.
\]

**Proposition 3.** The norm line bundle \(L=\operatorname{Nm}_p(H)\) is integral, nef and big on \(X\), and

\[
\begin{aligned}
p^*L&\simeq\bigotimes_{g\in G}g^*H,\\
L^3&=\frac{A^3}{n}=HA^2,\\
L^3&\le\frac{(H^2A)^2}{H^3}
=\frac{\left(\sum_{g\in G}H^2g^*H\right)^2}{d}
\le\frac{n^2q(H,G)^2}{d}.
\end{aligned}
\tag{1}
\]

If \(H\) is ample, \(L\) is ample.

**Proof.** The norm construction supplies a line bundle on the quotient, not merely an invariant numerical class; thus no unproved linearization is being used. Its pullback has numerical class \(A\). The latter is nef and big, and these properties descend under a finite surjective map. Ampleness descends as well when all summands are ample.

The class \(A\) is \(G\)-invariant. Therefore

\[
A^3=\sum_{g\in G}(g^*H)A^2=nHA^2.
\]

The middle inequality in (1) is the Hodge-index, equivalently Khovanskii–Teissier, inequality

\[
(H^2A)^2\ge H^3(HA^2).
\]

For ample \(H\), it follows by restricting to a smooth surface in \(|mH|\). The nef and big case follows by ample approximation and continuity. ∎

For all free quotients, pullback also gives

\[
\eta(Y)\le n\eta(X).
\tag{2}
\]

Equations (1) and (2) identify the missing estimate precisely: bounded cover volume and bounded group order do not, by themselves, bound the mixed intersections \(H^2g^*H\).

## Trivial divisor action

**Corollary 4.** Suppose \(G\) acts trivially on \(N^1(Y)\). Then

\[
\frac{\eta(Y)}{n}\le\eta(Y/G)\le n^2\eta(Y).
\tag{3}
\]

For any algebraically bounded collection \(\mathcal B\subset\mathcal C\), all free quotients of its members whose deck actions on \(N^1\) are trivial form an algebraically bounded collection. They consequently give finitely many classes for the exact smooth projective deformation relation in the problem.

**Proof.** For a minimum-volume nef-big \(H\), one has \(A\equiv nH\), so the norm has cube \(n^2H^3\). This proves the upper bound; (2) gives the lower bound. A bounded family supplies a uniform upper bound for \(\eta(Y)\), and Proposition 2 bounds \(n\). Apply Martinelli–Schreieder–Tasin, Corollary 10 of the [October 1, 2018 author manuscript](https://www.mathematik.uni-muenchen.de/~schreied/MinModBdd.pdf), to the resulting integral nef-big volume bound on the smooth quotients. Finite smooth stratification of the bounded projective families then gives the precise deformation-finiteness assertion. ∎

In particular, every automorphism of a Picard-number-one variety fixes its positive numerical ray. Thus a volume bound for simply connected Picard-number-one covers also controls **all** of their free quotients. This does not cover a Picard-number-one quotient whose universal cover has larger Picard number.

The same argument removes the numerical kernel in higher rank. Let \(K\triangleleft G\) be the kernel of the action on \(N^1(Y)\). The intermediate quotients \(Y/K\) are bounded when the original sources \(Y\) are bounded. Moreover,

\[
p_K^*:N^1(Y/K)_{\mathbb Q}\xrightarrow{\sim}N^1(Y)_{\mathbb Q}^{K}
=N^1(Y)_{\mathbb Q}.
\]

Hence \(G/K\) acts faithfully on the numerical divisor space of \(Y/K\). The remaining quotient problem can therefore be restricted to faithful finite numerical actions on a bounded source collection.

## Cyclic divisibility

**Lemma 5.** Let a cyclic group of order \(m\) act freely on \(Y\), and suppose the line bundle \(H\) itself is invariant. Put \(d=H^3\) and \(c=c_2(Y)H\). Then

\[
m\mid\gcd\!\left(d,\chi(Y,H)\right)
=\gcd\!\left(d,\frac{2d+c}{12}\right).
\tag{4}
\]

**Proof.** An invariant line bundle for a cyclic group linearizes: choose an isomorphism for a generator; its \(m\)-fold product is a scalar, which can be made one by rescaling the isomorphism. Thus \(H\) descends to the étale quotient. Étale Riemann–Roch gives \(m\mid\chi(Y,kH)\) for every integer \(k\). On a strict CY3,

\[
\chi(Y,kH)=\frac{dk^3}{6}+\frac{ck}{12},
\qquad
\chi(Y,2H)-2\chi(Y,H)=d.
\]

These imply (4). Conversely, the identity

\[
\chi(Y,kH)=k\chi(Y,H)+d\frac{k^3-k}{6}
\]

shows that the two displayed divisibilities contain all the divisibility information from this Hilbert polynomial. ∎

For a simply connected Picard-number-one cover, the primitive ample generator is invariant as an actual line bundle, so (4) applies to every cyclic subgroup. For a general noncyclic group it controls element orders; it does not assert that the full group order divides the same gcd, because invariant line bundles need not linearize for the full group.

## Fixed-polarization obstruction

Even fixed lattice data and group order do not control displacement of an arbitrarily fixed ample class. The following integral cone model records the precise issue without claiming a CY3 realization.

Use coordinates \((x,y,z)\), the cubic

\[
F(x,y,z)=6z(x^2-2y^2),
\]

and the cone \(z>0,\ x>\sqrt2|y|\). Let

\[
T=\begin{pmatrix}3&4\\2&3\end{pmatrix},
\qquad S=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\qquad S_k=T^kST^{-k},
\]

acting on \((x,y)\) and fixing \(z\). Every \(S_k\) is an integral involution preserving both \(F\) and the cone. For \(H=(1,0,1)\), write \(S_kH=(a_k,c_k,1)\). Then

\[
H^3=6,\qquad a_k^2-2c_k^2=1,\qquad H^2S_kH=4a_k+2\longrightarrow\infty.
\]

The corresponding norm cube is

\[
\frac{(H+S_kH)^3}{2}=12(1+a_k)\longrightarrow\infty.
\]

Yet \(H_k=T^kH\) has cube six and is fixed by \(S_k\); using \(H_k\) gives the constant norm cube \(24\). All the involutions are conjugate in the ambient integral symmetry group.

Thus an unbounded degree of the graphs of the actions, or of the norm of one prescribed polarization, need not indicate distinct quotients or distinct deformation types. A useful bound must permit changing the polarization or conjugating the action by an actual automorphism of the variety. Ambient lattice conjugacy alone is insufficient, because its conjugating operators need not be realized geometrically.

## Remaining target

A sufficient next statement is:

> For a bounded collection of simply connected strict CY3s and every free finite group action, choose an integral nef-big \(H\) with uniformly bounded \(H^3\) and uniformly bounded \(H^2g^*H\) for all deck transformations \(g\).

Propositions 2 and 3 would then bound all free quotients. It is enough to prove this after passing to the bounded intermediate quotients by the numerical kernel. The remaining group action is faithful on a bounded-rank lattice, but that does not yet provide an invariant small divisor inside the actual nef cone.

This is a global equivariant selector problem. It avoids enumerating quotient constructions, and separates the two unresolved issues: bounding simply connected covers in the first place, and controlling finite numerical actions on those bounded covers. Neither issue is supplied by numerical semiampleness alone.

## Source

| Source | Exact use |
| --- | --- |
| Hashimoto–Kanazawa, [arXiv:1409.7601v3](https://arxiv.org/pdf/1409.7601v3), February 4, 2016, Theorems 1.1 and 6.4, Proposition 6.2 | Known complete finite classification of the infinite-fundamental-group sector; algebraic quotient presentations. |
| Prokhorov–Shramov, [arXiv:1307.1784v4](https://arxiv.org/pdf/1307.1784v4), May 11, 2014, Theorem 1.8(i), Lemma 5.2, discussion after Question 9.4 | Finite-subgroup mechanism and its bounded-family context. Proposition 2 gives the specialized uniform argument. |
| Martinelli–Schreieder–Tasin, [author manuscript](https://www.mathematik.uni-muenchen.de/~schreied/MinModBdd.pdf), October 1, 2018, Corollary 10; published in *Ann. Sci. Éc. Norm. Supér.* 53 (2020) | Converts the descended integral nef-big volume bound into algebraic boundedness. |

The norm identity, the single mixed-intersection estimate, the numerical-kernel reduction, and the cyclic Hilbert-polynomial calculation are derived in this note. No claim of unrestricted finiteness or an actual counterexample is made.
