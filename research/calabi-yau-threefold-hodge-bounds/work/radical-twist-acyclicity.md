# Radical twist acyclicity

Research date: 2026-10-14. Status: new deductions from the accepted radical-vanishing and good-model inputs, pending separate independent review. A bounded internal proof check passed after making the two-dimensional Chow-family slice explicit. This note does not repeat the single-direction formal cohomology calculation in [Graded differential cohomology](graded-differential-cohomology.md).

## Setting

Use the prime-free canonical residual of [Vanishing on the canonical Hessian radical](canonical-radical-vanishing.md). Thus \(Y\) is a projective \(\mathbf Q\)-factorial canonical threefold with \(K_Y\sim0\) and \(q(Y)=0\), and

\[
g:X\longrightarrow Y
\]

is a projective smooth crepant resolution with \(X\) simply connected and \(K_X\simeq\mathcal O_X\). The divisor \(D\) is nef and Cartier, with

\[
\nu(D)=2,
\qquad
c_2(X)g^*D=0,
\qquad
\kappa(Y,D)=-\infty.
\]

It is cohomologically \(1\)-ample, and no prime divisor of \(Y\) is \(D\)-trivial. Put

\[
L=g^*D,
\qquad
R=\operatorname{rad}q_D,
\qquad
q_D(A,B)=DAB.
\]

The accepted radical theorem supplies

\[
M^3=0,
\qquad
c_2(X)g^*M=0
\qquad(M\in R).
\tag{1}
\]

All divisor twists below are Cartier, after clearing denominators where necessary. An effective tensor representation of \(\Omega_X^1\) has the meaning used in [Tensor section trigger](tensor-section-trigger.md); its determinant is trivial because \(K_X\simeq\mathcal O_X\).

## Result

Every effective rational Cartier divisor \(A\) on \(Y\) with \(D^2A=0\) is rigid: each Cartier multiple satisfies

\[
\boxed{h^0(Y,\mathcal O_Y(A))\leq1.}
\tag{2}
\]

The analogous assertion holds on \(X\) for \(L^2\)-null effective divisors. In particular, the \(D^2\)-null prime divisors on \(Y\) are finite and numerically independent, with at most \(\rho(Y)\) members. The \(L^2\)-null primes on \(X\) have the analogous bound \(\rho(X)\).

For every fixed Cartier divisor \(F\) on \(X\) with \(L^2F=0\), and every fixed effective tensor representation \(E\) of \(\Omega_X^1\),

\[
\boxed{H^0(X,E\otimes\mathcal O_X(mL+F))=0
\qquad(m\gg0).}
\tag{3}
\]

Consequently every integral Cartier radical class \(M\in R\) satisfies

\[
\boxed{H^q(Y,\mathcal O_Y(mD+M))=0
\qquad(0\leq q\leq3,\ |m|\gg0),}
\tag{4}
\]

and

\[
\boxed{H^q(Y,\Omega_Y^{[1]}\otimes\mathcal O_Y(mD+M))=0
\qquad(0\leq q\leq3,\ m\gg0).}
\tag{5}
\]

The thresholds depend on \(M\), and the threshold in (3) also depends on \(F,E\). No uniform threshold over the radical lattice, and no negative-\(m\) version of (5), is asserted.

There is a numerical singular-support consequence. Let

\[
\mathcal T=R^1g_*\Omega_X^1,
\qquad
Z_{\mathcal T}=\sum_j\ell_j C_j
\tag{6}
\]

be its one-dimensional support cycle, where \(\ell_j\) is the length at the generic point of \(C_j\). Then

\[
\boxed{MZ_{\mathcal T}=0\quad\text{for every }M\in R.}
\tag{7}
\]

This is a statement about the weighted cycle, not a claim that each individual \(C_j\) is annihilated by \(R\).

## Moving null divisor

First suppose that an effective Cartier divisor \(B\ne0\) has a linear system without fixed prime components and satisfies \(D^2B=0\). Two general members meet properly in an effective curve cycle. Nefness of \(D\) gives

\[
DB^2\geq0.
\tag{8}
\]

The form \(q_D\) has at most one positive direction: it is the limit of the Hodge-index forms \(q_{D+\epsilon H}\), for \(H\) ample and \(\epsilon>0\). It has a positive direction because \(DH^2>0\). In the nondegenerate quotient by \(R\), the vector represented by \(D\) is nonzero and isotropic, since

\[
D^3=0,
\qquad
D^2H>0.
\]

The elementary Lorentz-signature statement therefore says that \(q_D\) is negative semidefinite on \(\{A:D^2A=0\}\), with kernel \(\mathbf RD+R\). Together with (8), this gives

\[
DB^2=0,
\qquad
B\in\mathbf RD+R.
\tag{9}
\]

The cubic vanishes on \(\mathbf RD+R\): all products containing \(D\) and an element of \(R\) vanish, \(D^3=0\), and (1) handles the remaining cubic. Hence

\[
B^3=0.
\tag{10}
\]

We next show that \(B\) is nef. Choose a sufficiently small positive rational \(\delta\) so that \((Y,\delta B)\) is klt, and run a \(B\)-directed minimal model program. Every \(B\)-negative curve is contained in every member of \(|B|\): otherwise restriction of an effective Cartier member to the curve would have nonnegative degree. In particular, it occurs with positive multiplicity in the intersection of two general members. Equation (9) and nefness of \(D\) imply that every such curve is \(D\)-null.

A divisorial contraction is impossible because its contracted curves would cover a prime contained in the base locus of \(|B|\). A fiber-type contraction is likewise impossible, since its negative curves would cover \(Y\). Thus each step is a \(D\)-trivial, \(B\)-directed canonical flop. Cartier descent preserves nefness of \(D\); the moving linear system remains without fixed prime components under the codimension-one isomorphism. Intersections involving \(D\) are preserved, so the same argument applies at every later step.

[Kollár, *Flops*, Theorem 6.2, printed p. 31](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf#page=17) terminates this effective directed sequence. Its endpoint \(B_N\) is nef. We retain

\[
D_NB_N^2=0.
\]

Since \(D_N\) is nonzero and nef, this excludes bigness of \(B_N\): a nef and big divisor has strictly positive square pairing with every nonzero nef divisor, as proved in the accepted radical-vanishing note. Therefore \(B_N^3=0\). But the strict cubic-change statement from that note makes the cube of the directed divisor increase at every nontrivial flop. Starting from (10) and ending with cube zero prohibits every step. Thus \(B\) was already nef.

The nef effective divisor \(g^*B\) on the smooth Calabi–Yau threefold is semiample by threefold log abundance. Its numerical dimension is one or two. If it is two, its general curve fibers have zero \(L\)-degree by \(LB^2=0\). If it is one, let \(S\) be a smooth connected general surface fiber. Then

\[
K_S\simeq\mathcal O_S,
\qquad
(L|_S)^2=0.
\]

Such a surface is a K3 or an abelian surface. A nef class of square zero on a K3 surface is numerically semiample; the corresponding assertion on an abelian surface follows from the connected kernel of the associated homomorphism to its dual. If the class is zero, all curves are null. Thus, in every case, irreducible \(L\)-null curves cover the general surface fiber.

These curves supply a covering family on \(X\): among the countably many projective Chow components parametrizing the null curves, one has universal family dominating \(X\). Otherwise their closed images would be a countable union of proper closed subsets containing an open subset of the complex variety. One can choose a component whose general cycle is irreducible, by starting with irreducible curves. Its dimension is at least two. If it is larger, take a general complete-intersection surface in the parameter space: the locus of curves through a general point of \(X\) is projective of complementary dimension and meets this surface, so the restricted family still dominates \(X\). This supplies the compact two-dimensional family needed by [Lazić–Oguiso–Peternell, Theorem 2.7(ii)](https://arxiv.org/pdf/1601.01273#page=7). Since \(\nu(L)=2\), that theorem makes \(L\), and hence \(D\), semiample. This contradicts the setting.

We conclude that no nonzero moving effective \(D^2\)-null divisor exists.

## Finite null support

If an effective Cartier \(A\) with \(D^2A=0\) had two independent sections, remove the fixed prime components of its complete linear system. Its nonzero moving part \(B\) satisfies \(D^2B=0\), because nefness of \(D\) makes the intersection with each effective component nonnegative. After a Cartier multiple, this is the situation just excluded. This proves (2), also for rational Cartier divisors after clearing denominators.

Let \(E_1,\ldots,E_s\) be distinct \(D^2\)-null primes on \(Y\). A numerical dependence among their rational classes has a rational dependence. It must have coefficients of both signs, because an effective nonzero divisor has positive degree against the square of an ample divisor. Splitting the signs gives nonzero effective rational divisors \(A_+,A_-\) with disjoint prime supports and

\[
A_+\equiv A_-.
\]

After clearing Cartier denominators, \(q(Y)=0\) makes a further multiple of this numerical equivalence a linear equivalence. The two different effective members contradict (2). Thus every finite collection is numerically independent, and there can be at most \(\rho(Y)\) such primes in total.

For an effective Cartier divisor \(A\) on \(X\), rational functions give an injection

\[
H^0(X,\mathcal O_X(A))
\hookrightarrow
H^0(Y,\mathcal O_Y(g_*A)).
\tag{11}
\]

If \(L^2A=0\), the projection formula gives \(D^2g_*A=0\). The right-hand side has dimension at most one by (2), also when \(g_*A\) is merely a \(\mathbf Q\)-Cartier Weil divisor: two independent sections would give two independent sections of a Cartier multiple. If \(g_*A=0\), the right-hand side is \(H^0(Y,\mathcal O_Y)\). Thus (2) holds upstairs as well. The same numerical-dependence argument, using \(q(X)=0\), proves finiteness and independence of the \(L^2\)-null primes on \(X\).

## Tensor section vanishing

Fix \(F,E\) as in (3), and suppose that nonzero sections exist for an infinite strictly increasing sequence of positive integers \(m\). Choose rational trivializations of \(\mathcal O_X(L)\) and \(\mathcal O_X(F)\). Their generic values then lie in the common vector space \(E_\eta\) over the function field of \(X\). Let \(V\subset E_\eta\) be their span, of dimension \(r\), and let \(\mathcal V\subset E\) be its saturation.

Put \(A=\det\mathcal V\). Generic semipositivity gives

\[
-c_1(A)\text{ pseudoeffective}.
\tag{12}
\]

Indeed, \(E/\mathcal V\) is torsion-free, its determinant is \(A^{-1}\) because \(\det E\simeq\mathcal O_X\), and it is a quotient of a cotangent tensor power. The required determinant positivity is [Lazić–Oguiso–Peternell, Theorem 2.10](https://arxiv.org/pdf/1601.01273#page=9), equivalently the cotangent-tensor generic semipositivity input already used in [Tensor section trigger](tensor-section-trigger.md). If \(r=\operatorname{rank}E\), saturation gives \(\mathcal V=E\), and (12) is immediate.

Choose \(r\) of the sections whose generic values form a basis of \(V\), with twist integers \(m_1,\ldots,m_r\). For any further nonzero section of twist \(m\), wedging with all but one of these basis sections is nonzero for at least one omitted index. There are only finitely many indices, so pass to an infinite subsequence with one fixed omitted index \(i\). Set \(c=\sum_{j\ne i}m_j\).

The resulting wedges are nonzero sections of the line bundle

\[
A\otimes\mathcal O_X\bigl((m+c)L+rF\bigr).
\]

They define effective divisors \(A_m\), possibly zero, with

\[
A_m\sim c_1(A)+(m+c)L+rF.
\tag{13}
\]

This uses the saturated generic span: every chosen section maps into \(\mathcal V\), and the exterior product maps into its determinant line after reflexive hull.

Every divisor in (13) is \(L^2\)-null. The full reason is

\[
L^2A_m=L^2c_1(A),
\qquad
L^2c_1(A)\leq0\text{ by (12)},
\qquad
L^2A_m\geq0\text{ by effectivity}.
\tag{14}
\]

The first equality uses both \(L^3=0\) and the assumed \(L^2F=0\). Thus equality holds throughout. Each prime component of \(A_m\) is also \(L^2\)-null by nefness of \(L\).

By the preceding section, all these divisors are supported on one fixed finite list \(T_1,\ldots,T_t\). Write

\[
A_m=\sum_{j=1}^t a_{m,j}T_j,
\qquad a_{m,j}\in\mathbf Z_{\geq0}.
\]

Keep the subsequence ordered by strictly increasing \(m\). Dickson's lemma for \(\mathbf Z_{\geq0}^t\) gives two positions \(m<m'\) with \(a_{m,j}\leq a_{m',j}\) for every \(j\). Subtracting (13) gives

\[
0\leq A_{m'}-A_m\sim(m'-m)L.
\]

This is a nonzero section of a positive power of \(L\), including when the effective divisor on the left is zero. It contradicts \(\kappa(X,L)=\kappa(Y,D)=-\infty\). This proves (3).

## Two-parameter Euler characteristic

For \(M\in R\) and any integer \(m\), put \(B=mD+M\). Equation (1) and the radical identity give

\[
B^3=0,
\qquad
c_2(X)g^*B=0.
\tag{15}
\]

Smooth Riemann–Roch and rationality of the singularities therefore give

\[
\chi(Y,\mathcal O_Y(B))=0,
\qquad
\chi(X,\Omega_X^1\otimes\mathcal O_X(g^*B))=-\frac{e(X)}2.
\tag{16}
\]

For the reflexive cotangent sheaf there is initially a possible linear correction. The accepted good-model result [Reflexive Euler obstruction](canonical-reflexive-euler.md) gives

\[
g_*\Omega_X^1=\Omega_Y^{[1]},
\qquad
\chi(Y,\Omega_Y^{[1]})=0.
\tag{17}
\]

It also records that \(\mathcal T=R^1g_*\Omega_X^1\) has support of dimension at most one, \(\mathcal U=R^2g_*\Omega_X^1\) has finite support, and all curve components in the support of \(\mathcal T\) are \(D\)-null. The zero Euler input in (17) is [Liu–Svaldi, published Lemma 4.3, proof (ii)–(iii), pp. 1592–1593](https://ems.press/content/serial-article-files/26684?nt=1#page=12).

For a sheaf supported in dimension at most one, the one-dimensional Riemann–Roch formula is

\[
\chi(Y,\mathcal T\otimes\mathcal O_Y(B))
=\chi(Y,\mathcal T)+B Z_{\mathcal T}.
\tag{18}
\]

This follows by devissage on its curve components and the usual degree formula on their normalizations. Finite-support terms do not change on tensoring by a line bundle. Hence the same tensoring leaves \(\chi(\mathcal U)\) unchanged.

Leray, (16)–(18), and the case \(B=0\) now give the exact identity

\[
\boxed{
\chi\bigl(Y,\Omega_Y^{[1]}\otimes\mathcal O_Y(mD+M)\bigr)
=MZ_{\mathcal T}.
}
\tag{19}
\]

In particular, replacing \(M\) by \(kM\) multiplies this Euler characteristic by \(k\). Before the tensor-vanishing argument, a positive value would force mixed twisted one-form sections for \(m\gg0\), by cohomological \(1\)-ampleness.

Apply (3) to \(E=\Omega_X^1\) and \(F=g^*M\). By (17) and the projection formula, the degree-zero group in (19) vanishes for \(m\gg0\). Cohomological \(1\)-ampleness kills its groups in degrees at least two. Therefore

\[
MZ_{\mathcal T}
=-h^1\bigl(Y,\Omega_Y^{[1]}\otimes\mathcal O_Y(mD+M)\bigr)
\leq0.
\]

Apply the same argument to \(-M\). It gives the opposite inequality, proving (7). Equation (19) is consequently zero for every integer \(m\) and every integral radical \(M\), and the remaining \(H^1\) also vanishes for \(m\gg0\). This proves (5).

For (4), apply (3) with the trivial tensor representation and \(F=g^*M\). Its sections identify with the scalar sections downstairs. The first identity in (16) and \(1\)-ampleness then prove acyclicity for \(m\gg0\). Since \(Y\) is Gorenstein Cohen–Macaulay with \(K_Y\simeq\mathcal O_Y\), Serre duality reduces \(m\ll0\) and offset \(M\) to the positive case with offset \(-M\).

## Scope

The decisive new input is cubic vanishing on the full radical. It removes moving \(D^2\)-null divisors, makes the effective null support finite, and allows the determinant-and-Dickson argument to handle a fixed radical offset. This is stronger than comparing the untwisted Euler polynomials alone.

The result does not force a global twisted differential; it proves asymptotic vanishing along every fixed radical offset. It also gives the singular-cycle restriction (7). If all exceptional images are points, that cycle is already zero, so the new content there is finite null support and mixed acyclicity.

The number of null primes is bounded by the Picard rank of the fixed variety, not by an absolute constant. The offsets range over a discrete lattice, and the vanishing thresholds have not been bounded uniformly over it. Neither a bound on \(\dim R\), a contradiction to the residual setting, nor an unrestricted Hodge bound follows from the present argument.
