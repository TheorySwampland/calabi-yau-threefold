# An isolated center bounds the lifted volume

Date: 2026-10-16. Status: a proof of uniform lifted-volume boundedness for the fixed-family setup below, and of smoothing-deformation finiteness for compatible-lift gluing with any bounded number of opposite disjoint centers. The proof does not require a root coefficient threshold or an irrational limiting ray. It retains the actual ample-lift hypothesis; arbitrary many-plus-many gluing is not covered.

## Isolated center lemma

Let \(S\) be a smooth projective K3 surface, let \(J\) be integral ample, and let \(A\) be reduced effective with \(A^2<J^2\). In particular, the square condition holds whenever \(A^2\le0\). If

\[
N=A-J\quad\text{is pseudoeffective},
\tag{1}
\]

then the negative part of its Zariski decomposition contains a curve \(\Gamma\) satisfying

\[
\Gamma^2=-2,
\qquad J\Gamma=1,
\qquad A\Gamma=-2.
\tag{2}
\]

In particular, \(\Gamma\) is an isolated component of \(A\).

Indeed, write \(N=P+R\), where \(P\) is nef and \(R\) is an effective rational divisor with negative-definite support. Its components are smooth rational curves on the K3. One has

\[
N(A+J)=A^2-J^2<0,
\qquad P(A+J)\ge0.
\tag{3}
\]

Thus some component \(\Gamma\) of \(R\) has \((A+J)\Gamma<0\). If it were absent from \(A\), then both \(A\Gamma\ge0\) and \(J\Gamma>0\), a contradiction. Reducedness gives \(A\Gamma\ge-2\), while integral ampleness gives \(J\Gamma\ge1\). Their sum can be negative only in the case (2). The equality \(A\Gamma=-2\) means that all other components of \(A\) are disjoint from \(\Gamma\).

No integrality of the individual root coefficients, effectivity of \(N\) as an integral divisor, or assumption on \(P^2\) is needed.

## Positivity from an actual ample lift

Let \(X\to V\) be an ordered sequence of blowups of distinct smooth curves on successive strict transforms of a smooth anticanonical K3, with \(V\) a smooth Picard-one Fano threefold. Identify all strict K3 transforms with the original \(S\), and write

\[
J=-K_V|_S,
\qquad A=\sum_{j=1}^{m}C_j,
\qquad n=S|_S=J-A.
\tag{4}
\]

Use total-transform exceptional divisors \(E_j\). An ample rational divisor has the form

\[
T=a\pi^*(-K_V)-\sum_j b_jE_j,
\qquad H=T|_S=aJ-\sum_j b_jC_j.
\tag{5}
\]

Every \(b_j>0\). To see this even when the centers intersect, choose a point of the original \(C_j\) outside its intersections with all other center curves. There are finitely many excluded points, because the curves are distinct and smooth. A fiber of the exceptional divisor above such a point is unaffected by subsequent blowups and avoids the earlier exceptional loci. Its intersection with \(T\) is exactly \(b_j\), which is positive by ampleness. Thus intersecting centers create no exception to this coefficient inequality.

Suppose \(\Gamma=C_r\) is an isolated component as in (2). Restricting (5) to it gives

\[
H\Gamma=a+2b_r>a.
\tag{6}
\]

On the other hand,

\[
JH=aJ^2-\sum_j b_jJC_j\le aJ^2,
\tag{7}
\]

because \(JC_j>0\). In particular \(a>0\), and

\[
\boxed{\frac{H\Gamma}{JH}\ge\frac1{J^2}.}
\tag{8}
\]

This is an inequality for actual ample divisors on the blowup. Membership of \(H\) in the rational restriction span alone would not imply it.

## Uniform volume theorem

Fix bounded marked local families of the above sequential blocks, with finitely many local Gram matrices and formats. Suppose that \(A\) is reduced, \(A^2<J^2\), and that \(J,C_1,\ldots,C_m\) are independent. Fix a common Cartier denominator for ample rational divisors \(T\), and fix the two restriction intersection numbers

\[
H^2=g>0,
\qquad Hn=B,
\qquad H=T|_S.
\tag{9}
\]

Then their cubic volumes \(T^3\) are uniformly bounded above.

Suppose otherwise. Take a sequence with \(T_i^3\to\infty\), and pass to one irreducible smooth stratum of a bounded marked family. The Fano polarization and all total-transform exceptional divisors are global markings. Each fixed Cartier multiple of \(T_i\) is an actual line bundle in these markings, and is ample on a nonempty Zariski-open subset, since it was ample on the fiber where it occurred. A countable intersection of these dense opens is nonempty over \(\mathbf C\). Choose one fiber there.

We now have one fixed smooth sequential blowup \(X\), one fixed smooth anticanonical K3 \(S\), and the same actual ample divisors \(T_i\) in its marked basis. All cubic and restriction intersection numbers are unchanged. This fixed-fiber passage preserves the positivity of every exceptional coefficient in (5); it does not merely preserve a formal cubic tensor. The center sum \(A\) remains an actual reduced sum of distinct smooth curves on \(S\).

For a common Cartier multiple \(L_i=qT_i\), the restrictions have fixed square and fixed normal intersection. The [anticanonical section-volume theorem](k3-anticanonical-section-volume.md) therefore implies from their unbounded volumes that

\[
N=-n=A-J\quad\text{is pseudoeffective}.
\tag{10}
\]

The isolated center lemma supplies one fixed component \(\Gamma\) as in (2), with positive coefficient \(r_\Gamma\) in \(R\). Since \(H_i\) is ample and \(P\) is nef, (8) gives

\[
 -B=H_iN
 =H_iP+\sum_\gamma r_\gamma H_i\Gamma_\gamma
 \ge r_\Gamma H_i\Gamma
 \ge\frac{r_\Gamma}{J^2}JH_i>0.
\tag{11}
\]

Consequently

\[
JH_i\le\frac{J^2}{r_\Gamma}(-B).
\tag{12}
\]

The ample classes \(H_i\) therefore lie in a bounded slice of the K3 positive cone. Indeed, write \(H_i=(JH_i/J^2)J+u_i\) with \(Ju_i=0\); the fixed square \(g\) bounds the negative-definite norm of \(u_i\). Restriction injectivity bounds the coordinates of \(T_i\) in the fixed marked basis, so their fixed cubic form is bounded. This contradicts \(T_i^3\to\infty\) and proves the theorem.

There is no sign assumption on \(n^2\) in this volume theorem. No limiting ray, threefold minimal-model program, cubic factorization, or bound on a root coefficient sum appears in its proof.

## Gluing with any number of opposite centers

Consider actual projective K3 central fibers \(X_1\cup_S X_2\). Assume the first block satisfies the preceding hypotheses and \(n^2<0\), and that the second block is obtained by blowing up \(r\ge1\) disjoint smooth connected curves of a smooth Picard-one Fano threefold. Let \(P_2\) be the pulled-back anticanonical polarization, \(H=P_2|_S\), and \(E'_1,\ldots,E'_r\) its exceptional divisors. Suppose the actual common ample divisor can be chosen with second restriction

\[
L_2=\alpha P_2-\beta\sum_{k=1}^rE'_k,
\qquad \beta>0.
\tag{13}
\]

Assume both marked local blocks range over bounded families with finitely many local data. Normal matching gives \(n=\sum_k C'_k-H\). The argument in [the compatible two-center theorem](k3-two-center-compatible-lift-finiteness.md) works for every such \(r\): since \(n^2<0\), one has \(\alpha>\beta\); the class \(H\) has a unique rational lift \(T\) on the first block; and the effective-boundary argument makes this lift ample. Its Cartier denominator is uniformly bounded by the first Gram determinant.

Both intersection numbers in (9) depend only on the opposite local data. The uniform volume theorem therefore bounds \(T^3\).

For clarity, the compatible polarization construction is also uniform in this format. Disjointness makes \(-\sum_kE'_k\) relatively ample for the opposite blowup. Boundedness of its marked families gives an integer \(k\ge2\) for which \(kP_2-\sum_kE'_k\) is ample throughout the families. If \(qT\) is Cartier, take \(M=q(k+7)\). Then

\[
A_1=MT-S_1,
\qquad
A_2=(M+1)P_2-\sum_{k=1}^rE'_k
\tag{14}
\]

are ample Cartier divisors with the same K3 restriction \(MH-n\). The first ampleness follows from the nefness of \(6qT-S_1=K_{X_1}+6qT\); the second follows from the choice of \(k\). Their volume sum is bounded because

\[
A_1^3=M^3T^3-3M^2H^2+3M(Hn)-n^2
\tag{15}
\]

is bounded and the opposite cube is fixed by its local data. The [bounded-volume gluing criterion](k3-bounded-volume-gluing.md) gives finitely many smooth projective Calabi–Yau deformation classes among the smoothings.

In the strict Picard-one smoothing format, the [higher-rank entry theorem](k3-higher-rank-gluing-entry.md) identifies (13) with the condition that the opposite Fano polarization belongs to the first restriction span; its proximity inequalities force those opposite centers to be disjoint. If both total center sums have nonpositive square, the [nonpositive center-sum theorem](k3-nonpositive-center-sum.md) supplies the local boundedness, negative normal square, and restriction independence. This yields finiteness for that entire compatible-lift subformat, with any number of centers allowed by the center-count bound.

The broader many-plus-many case still need not admit (13), so it need not provide the ample lift with fixed restriction data used above. The local argument does extend to \(0<A^2<J^2\) if the stated local boundedness and other gluing hypotheses are supplied separately. It does not address \(A^2\ge J^2\), prove local boundedness for an arbitrary positive-square center sum, or assert that every Calabi–Yau threefold admits one of these degenerations.
