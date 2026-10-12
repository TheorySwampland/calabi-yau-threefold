# Normal-bundle control of projective K3 gluing

Date: 2026-10-12. Scope: fixed smooth projective threefold pairs with anticanonical K3 boundary, and projective smoothings of their two-component normal crossing gluings. The normal class gives finiteness statements without the rational-polyhedral restriction-cone hypothesis in [k3-gluing-cone.md](k3-gluing-cone.md). Its zero case gives an actual K3 fibration on every sufficiently small smoothing.

## Result

Fix pairs \((Y_i,S_i)\), \(i=1,2\), with

\[
S_i\in|-K_{Y_i}|,\qquad
S_i\simeq S,\qquad
H^1(Y_i,\mathcal O_{Y_i})=H^2(Y_i,\mathcal O_{Y_i})=0,
\]

where \(S\) is a projective K3 surface. Set

\[
\Lambda=\operatorname{NS}(S),\qquad
U_i=\operatorname{im}\bigl[N^1(Y_i)_{\mathbf Q}
\longrightarrow\Lambda_{\mathbf Q}\bigr],\qquad
n_i=c_1(N_{S_i/Y_i})\in\Lambda.
\]

Consider \(\phi\in\operatorname{Aut}(S)\) satisfying the normal matching condition

\[
n_1+\phi^*n_2=0.
\tag{1}
\]

For a K3 surface, this numerical condition is the line-bundle matching condition: its Picard group has no connected or torsion part.

The following conclusions hold.

* If \(n_1^2>0\), there are only finitely many such \(\phi\), without any cone or projectivity condition on the gluing.
* If \(n_1\ne0\) and \(\dim U_1,\dim U_2\le2\), only finitely many such \(\phi\) give projective gluings \(Y_1\cup_\phi Y_2\). No rational-polyhedral nef-cone hypothesis is needed.
* If \(n_1=n_2=0\), every sufficiently small strict Calabi–Yau smoothing of a projective gluing carries a basepoint-free K3 pencil. In particular its Picard number is at least two.

Consequently fixed pairs with both restriction-image ranks at most two produce only finitely many deformation classes of projective Picard-one Calabi–Yau smoothings by normal-matched projective gluing. This applies in particular when both building blocks have Picard number at most two, including cases where their nef cones are not known to be rational polyhedral.

For any matched polarization with restrictions \(A_i\), one also has the exact Chern formula

\[
\boxed{c_2(X_t)H=c_2(Y_1)A_1+c_2(Y_2)A_2.}
\tag{2}
\]

The note does not assume positivity of either summand in (2), and does not claim a general lower bound for it.

## Positive normal square

The intersection form on \(\Lambda_{\mathbf R}\) has signature \((1,\rho(S)-1)\). If \(n=n_1\) has positive square, its orthogonal complement is negative definite.

The stabilizer of \(n\) in the integral orthogonal group injects into the orthogonal group of

\[
M_n=n^\perp\cap\Lambda.
\]

This group is finite. Indeed an integral isometry of a negative-definite lattice sends each fixed lattice basis vector to a vector of the same bounded length, and only finitely many such integral vectors exist.

The kernel

\[
K_S=\ker\bigl[\operatorname{Aut}(S)\to O(\Lambda)\bigr]
\]

is finite as well. It fixes an ample line bundle. The corresponding polarized automorphism group is an algebraic group of finite type with tangent space contained in \(H^0(S,T_S)=0\), hence is finite.

If one solution \(\phi_0\) of (1) exists, every other solution differs from it by an automorphism fixing \(n_1\). Thus there are at most

\[
|K_S|\cdot |O(M_{n_1})|
\tag{3}
\]

solutions. The discriminant compatibility needed to extend an isometry of \(M_{n_1}\) to \(\Lambda\) can only reduce this upper bound.

This argument uses the normal class itself as a positive class fixed by the transport problem. It does not require choosing matching ample polarizations or controlling their entire cones.

## Restriction image of rank two

It remains to consider

\[
n=n_1\ne0,\qquad n^2\le0.
\]

Projectivity of \(Z_\phi=Y_1\cup_\phi Y_2\) gives ample line bundles \(A_i\) whose common restriction satisfies

\[
h=r_1(A_1)=\phi^*r_2(A_2)\in\operatorname{Amp}(S).
\tag{4}
\]

Both \(h\) and \(n\) lie in \(U_1\cap\phi^*U_2\). They are independent because \(h^2>0\) and \(n^2\le0\). If both image ranks are at most two, they must both equal two and

\[
U_1=\phi^*U_2
=\mathbf Qh+\mathbf Qn.
\tag{5}
\]

This plane is nondegenerate of signature \((1,1)\), by the Hodge index theorem.

Fix one admissible \(\phi_0\), and put \(W=U_1\). The induced lattice action of \(\phi^*(\phi_0^*)^{-1}\) preserves \(W\), fixes \(n\), and preserves the positive-cone component. Its restriction to \(W\) is the identity.

For \(n^2<0\), the orthogonal line to \(n\) in \(W\) is positive; preserving the chosen positive component fixes that line pointwise. For \(n^2=0\), choose an isotropic \(m\in W\) with \(n\cdot m=1\). An isometry fixing \(n\) must send \(m\) to \(m+an\); preservation of \(m^2=0\) forces \(a=0\). These prove the claim in both cases.

The remaining action is on the negative-definite lattice

\[
M_W=W^\perp\cap\Lambda.
\]

An isometry acting trivially on \(W\) is determined by its restriction to \(M_W\). Therefore the number of admissible gluing automorphisms is bounded by

\[
|K_S|\cdot|O(M_W)|.
\tag{6}
\]

Again, this is a bound by a finite group determined by the fixed lattice data. It is not a claim that every isometry counted in (6) is realized by a K3 automorphism or an admissible gluing.

The positive-square case and (5)–(6) prove the second result. This gives finiteness of actual gluing automorphisms, which is stronger than finiteness modulo automorphisms extending over the two blocks.

## Trivial normal bundle produces a pencil

Suppose now that both normal bundles are trivial. The sequence

\[
0\longrightarrow\mathcal O_{Y_i}
\longrightarrow\mathcal O_{Y_i}(S_i)
\longrightarrow\mathcal O_{S_i}
\longrightarrow0
\]

gives

\[
h^0(Y_i,\mathcal O_{Y_i}(S_i))=2,\qquad
H^1(Y_i,\mathcal O_{Y_i}(S_i))=0.
\tag{7}
\]

The two sections generate \(\mathcal O_{Y_i}(S_i)\): the section defining \(S_i\) is nonzero away from \(S_i\), while a lift of \(1\in H^0(S_i,\mathcal O_{S_i})\) is nonzero along \(S_i\). Thus \(|S_i|\) is a basepoint-free anticanonical pencil. This elementary description also appears in [Lee, §4](https://arxiv.org/html/2608.07694v1#S4).

On the glued space \(Z=Y_1\cup_\phi Y_2\), form the line bundle

\[
Q|_{Y_1}=\mathcal O_{Y_1}(S_1),\qquad
Q|_{Y_2}=\mathcal O_{Y_2},
\tag{8}
\]

using the trivial restrictions along \(S\). Its restriction sequence and (7) give

\[
h^0(Z,Q)=2,\qquad H^1(Z,Q)=0.
\tag{9}
\]

It is globally generated. If \(\sigma\) defines \(S_1\) and \(\tau|_S=1\), its two global sections are explicitly

\[
(\sigma,0),\qquad(\tau,1).
\]

The structure-sheaf sequence for \(Z\) gives \(H^1(Z,\mathcal O_Z)=H^2(Z,\mathcal O_Z)=0\). Therefore \(Q\) extends across any sufficiently small deformation, by the same line-bundle extension argument used in [k3-gluing-cone.md](k3-gluing-cone.md#from-a-fixed-projective-gluing-to-smoothing-classes). Equation (9) lifts its two generators and gives base change for global sections. Surjectivity of their evaluation map persists after shrinking, because its failure locus is closed and the family is proper.

Hence every nearby smooth fiber has a globally generated line bundle \(Q_t\) with \(h^0(Q_t)=2\), defining a nonconstant morphism

\[
f_t:X_t\longrightarrow\mathbf P^1.
\tag{10}
\]

Its Stein factorization has intermediate base of genus zero, since \(H^1(X_t,\mathcal O_{X_t})=0\). If the finite map from that base to \(\mathbf P^1\) had degree \(a\), then \(Q_t\) would pull back \(\mathcal O_{\mathbf P^1}(a)\), giving \(h^0(Q_t)=a+1\). Equation (9) therefore forces \(a=1\), so the fibers of (10) are connected.

The general fiber is K3. One way to see this directly is to choose a smooth member of the anticanonical pencil on \(Y_1\) other than the gluing fiber. It lies in the smooth locus of \(Z\), and the extended map deforms its smooth K3 neighborhood. Alternatively adjunction gives trivial canonical bundle on a general fiber of (10), while the Chern calculation below gives Euler number 24.

For a relatively ample bundle \(H\), with restriction \(A_1\) on the first block and \(h=A_1|_S\), the central intersection products give

\[
Q_t^3=0,\qquad
Q_t^2H=0,\qquad
Q_tH^2=h^2>0.
\tag{11}
\]

Thus \(Q_t\) is nonzero and cannot be proportional to an ample class. This proves \(\rho(X_t)\ge2\) without using a general Picard-rank formula for semistable degeneration or assuming a smooth total space.

A useful immediate consequence is that if both normal classes are nef, normal matching forces both to be zero: pair (1) with any ample class on \(S\). Consequently such pairs cannot yield projective Picard-one smoothings. This applies, in particular, when both anticanonical divisors are nef on their building blocks.

## Chern pairing under matching

Let \(A\) be any line bundle on \(Z\), with restrictions \(A_i\) and common K3 restriction \(h\), and extend it to a smoothing. For a smooth threefold with \(c_1(Y_i)=S_i\), Riemann–Roch is

\[
\chi(Y_i,mA_i)
=\frac{A_i^3}{6}m^3
+\frac{S_iA_i^2}{4}m^2
+\frac{(S_i^2+c_2(Y_i))A_i}{12}m
+\chi(\mathcal O_{Y_i}).
\]

Subtract

\[
\chi(S,mh)=\frac{h^2}{2}m^2+2
\]

using the structure-sheaf restriction sequence. Since \(S_iA_i^2=h^2\), the quadratic terms cancel. The normal matching condition gives

\[
S_1^2A_1+S_2^2A_2
=n_1h+(\phi^*n_2)h=0.
\]

Comparing the linear coefficient with the Calabi–Yau Riemann–Roch formula proves (2). This holds for all matched line bundles, not just ample ones.

Also

\[
c_2(Y_i)S_i=\int_{S_i}c_2(TY_i|_{S_i})
=\int_{S_i}c_2(TS_i)=24,
\tag{12}
\]

because \(c_1(TS_i)=0\). For the class \(Q\) in (8), formulas (2) and (12) give

\[
c_2(X_t)Q_t=24.
\tag{13}
\]

Together with (11), this is the numerical signature of its K3 pencil. In particular it cannot be hidden inside a Picard-one fiber with \(c_2(X_t)H=12\): the free Picard relation would have to be \(Q_t=2H\), contradicting \(Q_t^3=0<H^3\).

For nonzero normal class, (2) translates the value \(c_2(X_t)H=12\) into a concrete condition on matching ample classes of the fixed blocks. No general nonnegativity theorem for \(c_2(Y_i)\) has been assumed here. The equality alone does not provide a bound.

## Deformation consequence and remaining case

For the finite lists of projective gluings above, the fixed-gluing deformation argument of [k3-gluing-cone.md](k3-gluing-cone.md#from-a-fixed-projective-gluing-to-smoothing-classes) applies unchanged: \(H^2(Z,\mathcal O_Z)=0\) extends one chosen ample line bundle, and a fixed finite-type Hilbert scheme has only finitely many relevant smooth deformation pieces. No bound on all possible polarizations is needed.

Combining that argument with the zero-normal exclusion proves finiteness of projective Picard-one smoothing classes for fixed pairs with both restriction-image ranks at most two. The positive-normal-square conclusion works at arbitrary image rank.

The remaining fixed-pair case is therefore narrower: a nonzero normal class of square at most zero, with at least one restriction image of rank at least three, whose restricted ample cone is not already controlled by the earlier cone criterion. Varying the building blocks and allowing nonprojective central gluings are separate possibilities not bounded by this note. No unrestricted Calabi–Yau finiteness or flag-length bound follows.
