# Cubic vanishing and low-degree rational-center gluing

Date: 2026-10-13. Status: a derived intersection-theoretic restriction on nef limits, an obstruction to matching such limits on both components of a Picard-one smoothing, and a finite gluing subclass with arbitrarily many allowed rational centers. It continues the explicit example in [k3-nef-zero-boundary.md](k3-nef-zero-boundary.md). General varying gluing graphs remain uncontrolled.

## Result

Let \(Y\) be a smooth projective threefold, \(S\subset Y\) a smooth divisor, and \(D\in\operatorname{Nef}(Y)\) a real numerical divisor class. Write

\[
f=D|_S,\qquad n=S|_S.
\]

If \(f\ne0\) and \(f^2=0\), then

\[
D^3>0\quad\Longrightarrow\quad nf<0.
\tag{1}
\]

In particular,

\[
\boxed{f\ne0,\quad f^2=0,\quad nf\ge0
\quad\Longrightarrow\quad D^3=0.}
\tag{2}
\]

No anticanonical, rationality, semiampleness, or K3 hypothesis is needed for this implication.

Now let \(Z=Y_1\cup_S Y_2\) be a projective normal crossing union with smooth K3 double surface, opposite normal classes, and \(H^2(Y_i,\mathcal O_{Y_i})=0\). Suppose nef real classes \(D_i\) have the same nonzero boundary restriction \(f\), with

\[
f^2=0,\qquad n_1f=0.
\tag{3}
\]

Then every sufficiently small smooth projective deformation of \(Z\) has Picard number at least two. The total space need not be smooth for this obstruction, and the \(D_i\) need not be semiample.

Thus the one-block example from the preceding note cannot be completed by a normal-matched second block carrying a nef lift of the same boundary ray if the intended smoothing has Picard number one. This does not exclude a completion with no such nef lift.

There is also a finiteness consequence. In the [disjoint-center Fano format](k3-disjoint-center.md), allow one smooth rational or elliptic center on the first block and any number of disjoint smooth rational centers on the second. If each second-block center has anticanonical degree at most two, then the projective normal-matched gluings have finitely many Picard-one semistable smoothing classes with smooth total space. No separate genus or Hodge bound is needed. The first Fano index is unrestricted; the degree condition automatically restricts the second index to one or two.

## Intersection form

For a nef class \(D\), consider the symmetric bilinear form

\[
q_D(B,C)=DBC
\]

on \(N^1(Y)_{\mathbf R}\). It has at most one positive eigenvalue. To see this, choose an ample class \(A\). The form \(q_{D+\epsilon A}\) has signature \((1,\rho(Y)-1)\) for every \(\epsilon>0\), by the Hodge index theorem. Passing to the limit cannot create a second positive eigenvalue. The ample statement is the divisor case of the Hodge–Riemann relations; see [Dinh–Nguyên, Theorem A](https://archive.mpim-bonn.mpg.de/id/eprint/3712/2/preprint_2005_31.pdf). Only this classical consequence and continuity are used here.

Assume \(D^3>0\). Then \(D\) is a positive vector for \(q_D\), so \(q_D\) is negative semidefinite on

\[
W=\{B:D^2B=0\}.
\]

The hypothesis \(f^2=D^2S=0\) places \(S\) in \(W\), hence

\[
nf=DS^2=q_D(S,S)\le0.
\]

If equality held, the vector \(S\) would lie in the radical of the negative semidefinite form on \(W\). It is also orthogonal to \(D\), so it would be in the radical of all of \(q_D\). In particular,

\[
DSA=q_D(S,A)=0.
\tag{4}
\]

But \(f\) is a nonzero nef class on the smooth projective surface \(S\). Its intersection with the ample restriction \(A|_S\) is strictly positive, contradicting (4). This proves (1). Since every nef class has nonnegative cube, (2) follows.

The strict inequality is material. Merely applying \((D^2S)^2\ge D^3DS^2\) would only give \(nf\le0\); the radical argument rules out equality whenever the boundary restriction is nonzero.

## Numerical limit across varying blocks

An escaping gluing sequence may vary the threefold block itself. In that situation it would be unjustified to declare its normalized ample classes nef on one fixed threefold. The proof has a numerical version which avoids that claim.

Fix the Fano type and the degrees and genera of the disjoint centers. In the basis consisting of the primitive Fano pullback and the exceptional divisors, the cubic intersection form is then fixed. The intersection form of the restrictions to the K3 surface is fixed as well. Suppose normalized ample classes \(D_k\) converge in this fixed coordinate space to \(D\), and their nonzero boundary limit satisfies \(f^2=nf=0\).

Each \(q_{D_k}\) has one positive eigenvalue, so \(q_D\) has at most one; also \(D^3\ge0\). If \(D^3>0\), the same radical argument forces \(DSB=0\) for every numerical test class \(B\). Taking the Fano pullback gives \(fH=0\), which is impossible if \(f\) is a nonzero future isotropic vector and \(H\) is the fixed positive boundary polarization. Therefore \(D^3=0\) also in this numerical limit. This uses the signatures and cubic forms of the actual ample classes, and does not require compactness of the marked threefold moduli.

## Matched class on a smoothing

Under (3), normal matching also gives \(n_2f=0\). Applying (2) to each component yields

\[
D_1^3=D_2^3=0.
\tag{5}
\]

The matching space

\[
V=\{(B_1,B_2):B_1|_S=B_2|_S\}
\subset N^1(Y_1)_{\mathbf R}\oplus N^1(Y_2)_{\mathbf R}
\]

is defined over \(\mathbf Q\). Every rational point in it, after clearing denominators, is represented by line bundles with isomorphic restrictions to \(S\): the Picard group of a K3 surface has neither a connected part nor torsion. The two line bundles therefore glue on \(Z\). Choosing a rational basis of \(V\) shows that the real pair \((D_1,D_2)\) is a real linear combination of classes of line bundles on \(Z\); rationality of the nef ray is unnecessary.

The structure-sheaf sequence of the union, together with \(H^1(S,\mathcal O_S)=0\) and \(H^2(Y_i,\mathcal O_{Y_i})=0\), gives

\[
H^2(Z,\mathcal O_Z)=0.
\]

Thus those finitely many line bundles extend over any sufficiently small deformation. This is the same Picard deformation argument used in [k3-gluing-cone.md](k3-gluing-cone.md#from-a-fixed-projective-gluing-to-smoothing-classes). Let \(D_t\) be their corresponding real linear combination on a nearby smooth fiber, and extend one ample line bundle \(A\) on \(Z\) as well. Its restriction \(A_t\) remains ample after shrinking.

Flatness and additivity of the central fundamental cycle give

\[
D_t^3=D_1^3+D_2^3=0,
\qquad
D_tA_t^2=D_1A_1^2+D_2A_2^2>0.
\tag{6}
\]

The latter positivity follows because each \(D_i\) is nef and nonzero, and each \(A_i\) is ample. If \(\rho(X_t)=1\), then \(D_t=\lambda A_t\) numerically; the second equality forces \(\lambda>0\), whereas the first would give \(\lambda^3A_t^3=0\). This is impossible. Hence \(\rho(X_t)\ge2\).

No assertion that nefness or a morphism extends to the smooth fiber is made or required. The cubic and mixed intersection already give the contradiction.

## Meaning for an escaping gluing sequence

The preceding example supplies an actual nef ray with \(f^2=nf=0\). Formula (2) now shows that its zero cube is forced by intersection theory, rather than an accidental property of the quadric pencil. A proof which requires a strictly negative limiting cube cannot eliminate any ray satisfying these hypotheses.

The matching obstruction instead requires a single central gluing with nef lifts of the same ray on both blocks. A sequence of different K3 identifications may yield an isotropic limit only after rescaling on one side; it need not give a common nef class for any member of the sequence. Nor does a nef class on the K3 surface automatically lift to a nef class on its threefold block. These are the remaining issues before the obstruction could control unbounded gluing.

In the smooth-total-space Picard-one setting with nonzero negative-square normal class, the earlier restriction-rank argument supplies another explanation for the exact matching obstruction: the common restriction image is the hyperbolic plane spanned by a common ample class and the normal. It contains no nonzero isotropic class perpendicular to the normal. The proof through (6) applies without that rank formula and records the stronger one-block cubic restriction.

## Rational-center finiteness

Assume now the Fano gluing hypotheses stated in the result. Let the first block have the single low-genus center \(C_1\), and let \(R_1,\ldots,R_m\) be the second block's disjoint rational centers. The [degree bound](k3-disjoint-center.md#center-of-genus-at-most-one) bounds the center count and all local numerical data. The [normal exclusion](k3-low-genus-boundary.md#normal-class-outside-the-effective-cone) gives \(n^2=-K\) with \(K\ge4\). Work after fixing this finite local data.

Write \(H_i\) for the primitive Fano boundary polarization and \(\iota_i\) for its index. Put

\[
J=\iota_2H_2,\qquad r_j=JR_j\in\{1,2\},\qquad
n=\iota_1H_1-C_1=-J+\sum_jR_j.
\tag{7}
\]

The classes \(J,R_1,\ldots,R_m\) are independent: the rational centers span a negative-definite subspace, while \(J\) has positive square. They therefore form a basis of the combined restriction image, whose rank is \(m+1\) by the Picard-one semistable formula. In particular \(H_1\) lies in their rational span. Their Gram matrix is nondegenerate with signature \((1,m)\).

Suppose the gluing graph degree \(H_1H_2\) is unbounded. The first block's common ample restriction is

\[
\ell=a_1H_1-b_1C_1
=(a_1-\iota_1b_1)H_1+b_1n.
\]

Projection to \(n^\perp\) shows that \(a_1-\iota_1b_1>0\), since both \(H_1\) and \(\ell\) are future positive vectors. Rescale to

\[
\ell=H_1+bn,\qquad b>0.
\]

The fixed intersection numbers and \(\ell^2>0\) bound \(b\). Consequently \(\ell^2\) and \(n\ell\) are bounded, while \(H_2\ell\to\infty\).

On the second block write

\[
\ell=A J-\sum_j\beta_jR_j,
\qquad A,\beta_j>0.
\]

Since \(H_2\ell\le A H_2J\), necessarily \(A\to\infty\). Positivity of \(H_2\ell\) bounds every \(c_j=\beta_j/A\). Pass to a convergent subsequence, still denoting the limits by \(c_j\ge0\), and set

\[
f=J-\sum_jc_jR_j=-n+\sum_ju_jR_j,
\qquad u_j=1-c_j\le1.
\tag{8}
\]

The fixed coefficient of \(J\) makes \(f\ne0\). The bounded quantities above imply \(f^2=nf=0\). Since \(nR_j=-(r_j+2)\) and \(R_jR_k=-2\delta_{jk}\), these two equations are exactly

\[
\sum_j(r_j+2)u_j=K,
\qquad
\sum_ju_j^2=\frac K2.
\tag{9}
\]

Let \(\widetilde J=-K_{V_2}\) denote the pullback of the anticanonical divisor of the unblown Fano threefold, and let \(\mathcal E_j\) be the exceptional divisors. The normalized ample divisors on the second block tend numerically to

\[
D=\widetilde J-\sum_jc_j\mathcal E_j.
\]

For disjoint rational blowup centers, the cubic is

\[
D^3=v-3\sum_jr_jc_j^2+\sum_j(r_j-2)c_j^3,
\qquad
v=\widetilde J^3=2\sum_jr_j+2m-K.
\]

Substitute \(c_j=1-u_j\) and (9). The result simplifies to

\[
D^3=-K-\sum_j(r_j-2)u_j^3
=-K+\sum_{r_j=1}u_j^3.
\tag{10}
\]

For every real \(u\le1\), one has \(u^3\le u^2\). Hence

\[
D^3\le-K+\sum_ju_j^2=-\frac K2<0.
\tag{11}
\]

This contradicts the nonnegative limiting cube of normalized ample classes. In this particular subclass, ordinary cubic nonnegativity already suffices; the stronger zero-cube result is not needed.

Thus \(H_1H_2\) is bounded. The existing bounded-block, bounded-graph, and finite polarization-selection argument in [k3-fano-gluing.md](k3-fano-gluing.md#bound-on-the-gluing-graph) gives finitely many smoothing deformation classes. Larger anticanonical degrees, more than one first-block center, and unbounded positive genus are not covered by this corollary.
