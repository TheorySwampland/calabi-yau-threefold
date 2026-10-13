# Small-ray star reduction

Date: 2026-10-14. Status: new deduction, pending independent review.

## Result

Let \(X\) be a smooth projective Calabi–Yau threefold, \(S\) a small extremal ray, and \(E_1,\ldots,E_p\), \(p\geq2\), distinct primitive type-III exceptional primes such that

\[
E_i\cdot S<0,\qquad
\overline{\operatorname{NE}}(X,E_i)
=\operatorname{cone}(R_i,S).
\]

Assume that at least one \(E_i\) is smooth.

**Theorem.** Flopping the actual small contraction of \(S\) produces a smooth projective Calabi–Yau threefold \(X^+\) on which the transformed primes \(E_i^+\) are pairwise disjoint normal del Pezzo surfaces. Each has one-dimensional ambient numerical curve space and admits a primitive type-II contraction. They can be contracted simultaneously, or successively in any order, to give

\[
X\dashrightarrow X^+\xrightarrow{g}Y,
\qquad
\rho(Y)=\rho(X)-p,
\]

where \(Y\) is projective, normal, \(\mathbf Q\)-factorial and canonical, with \(K_Y\sim0\). The exceptional locus of \(g\) is exactly \(\bigcup_iE_i^+\), and their images are distinct points. Their degrees belong to \(\{4,8,9\}\).

If a nef real numerical divisor class \(D\) on \(X\) restricts numerically to zero on every \(E_i\), then its transform \(D^+\) is nef and

\[
D^+=g^*D_Y
\]

for a unique nef numerical class \(D_Y\) on \(Y\). If \(D\) is Cartier, it descends as a Cartier line bundle; for a \(\mathbf Q\)-Cartier \(\mathbf Q\)-divisor, the corresponding statement holds after clearing denominators. The flop and contraction preserve the cubic of \(D\).

This is an actual birational reduction under the smooth-prime hypothesis. It does not bound \(p\), and the output is a canonical model that need not be smooth. The proof is complete under the cited inputs and remains pending independent review.

## Input

The [surface-incidence calculation](small-ray-surface-incidence.md) gives the following facts without further assumptions on the other \(E_i\).

* Every \(E_i\) is normal with at most rational double points.
* All curves contracted by \(S\) are disjoint smooth \((-1,-1)\)-curves \(C_1,\ldots,C_m\), with the same numerical class \(\eta\), and \(m\leq4\).
* Every \(E_i\) is smooth along every \(C_a\), and all pairwise intersections are transverse along
  \[
  E_i\cap E_j=C_1\sqcup\cdots\sqcup C_m.
  \]
* With \(d_i=K_{E_i}^2\), and \(q_i\) the degree of \(C_a\) over the type-III ruling base, the possible triples are
  \[
  (m,q_i,d_i)=(1,1,8),(2,1,6),(4,1,5),(1,2,3).
  \]

For completeness, smoothness of the other primes along the curves follows from their reduced Cartier intersection with a smooth prime: a local defining equation restricts to a local parameter for the curve on that smooth surface, so its differential is nonzero. The same incidence calculation shows reduced intersection for every pair, including when \(p=2\).

The flop of a projective small contraction in this setting exists and is again smooth and projective. The ordinary \((-1,-1)\) flop and its cubic formula are recalled in [Wilson, §2, p. 3](https://arxiv.org/pdf/alg-geom/9707008#page=3).

## Surface geometry

Blow up all the curves and write the usual flop diagram as

\[
X\xleftarrow{\pi}W\xrightarrow{\pi^+}X^+.
\]

Each exceptional quadric \(Q_a\simeq\mathbf P^1\times\mathbf P^1\) is contracted in its two different rulings by \(\pi\) and \(\pi^+\). The strict transform \(\widetilde E_i\) is isomorphic to \(E_i\): the centre is a Cartier divisor \(T_i=\sum_aC_a\) on \(E_i\). Its intersection with \(Q_a\) is a section of \(Q_a\to C_a\), which is contracted by the other ruling.

Indeed, \(N_{C_a/E_i}=\mathcal O(-1)\) embeds in \(N_{C_a/X}=\mathcal O(-1)^{\oplus2}\) as a constant line. Distinct surfaces give distinct lines because their intersections are transverse. Thus \(\pi^+|_{\widetilde E_i}\) is exactly the surface blowdown

\[
r_i:E_i\longrightarrow E_i^+
\]

of the disjoint \((-1)\)-curves \(C_a\) to smooth points. Away from these curves the flop is an isomorphism. Consequently \(E_i^+\) is normal with the same rational double points away from these new smooth points.

The distinct sections of each \(Q_a\) map to distinct points of the flopped curve. The transformed surfaces therefore have no common point over the small exceptional locus, and were already disjoint away from it. Hence all \(E_i^+\) are pairwise disjoint.

The canonical formula is

\[
K_{E_i}=r_i^*K_{E_i^+}+T_i.
\]

For any irreducible curve \(B^+\subset E_i^+\), its strict transform \(B\) is not a component of \(T_i\), so

\[
(-K_{E_i^+})B^+
=(-K_{E_i})B+T_iB>0.
\]

Also

\[
K_{E_i^+}^2=d_i+m>0.
\]

Nakai–Moishezon gives ampleness of \(-K_{E_i^+}\). Thus the transformed surfaces are normal del Pezzo surfaces of degrees \(9,8,9,4\) in the four respective cases.

## Numerical rank

Identify \(N^1(X)\) and \(N^1(X^+)\) by strict transform. For an ambient divisor \(L\) and its transform \(L^+\), the blowup pullback formula is

\[
(\pi^+)^*L^+
=\pi^*L+(L\eta)\sum_aQ_a.
\]

Restricting to \(\widetilde E_i\simeq E_i\) gives

\[
r_i^*(L^+|_{E_i^+})
=L|_{E_i}+(L\eta)T_i. \tag{1}
\]

The old restriction image \(W_i\subset N^1(E_i)\) has dimension two and is spanned by \(K_{E_i}\) and \(T_i\). The operation on the right of (1) is the linear projection

\[
P_i:W_i\longrightarrow N^1(E_i),
\qquad
B\longmapsto B+(BC_a)T_i.
\]

It has kernel precisely \(\mathbf R T_i\), since \(T_iC_a=-1\). Pullback under \(r_i\) is injective, so the new restriction image has dimension exactly one. By numerical duality, the image of \(N_1(E_i^+)\) in \(N_1(X^+)\) has dimension one.

The proposed intersection-form identity also holds. If \(u_i\) denotes the numerical class of a whole general ruling fibre on \(E_i\), regarded as a linear functional on ambient divisor classes, then

\[
Q_{E_i}
=\frac{u_i\otimes u_i}{m q_i^2}
+\frac{u_i\otimes\eta+\eta\otimes u_i}{q_i}.
\]

The ordinary flop adds \(m\,\eta\otimes\eta\), because \(E_i\eta=-1\). Therefore

\[
Q_{E_i^+}
=\frac{(u_i+m q_i\eta)\otimes(u_i+m q_i\eta)}
        {m q_i^2}.
\]

This agrees with the geometric rank-one projection. Similarly, the cubic formula gives \(E_i^+E_j^+=m\eta-m\eta=0\) as a numerical curve class, consistent with actual disjointness.

## Contraction

Here is the construction for a collection \(F_1,\ldots,F_p\) of disjoint normal del Pezzo primes on a smooth projective \(K\)-trivial threefold \(Z\), each with one-dimensional ambient numerical curve space. Apply it with \(Z=X^+\), \(F_i=E_i^+\).

Choose an ample Cartier divisor \(A\). For unique rational \(a_i>0\),

\[
A|_{F_i}\equiv-a_iK_{F_i}.
\]

Set

\[
L=A+\sum_i a_iF_i.
\]

Then \(L|_{F_i}\equiv0\). For every irreducible curve \(B\) outside the union of the \(F_i\), effectivity gives \(F_iB\geq0\), and hence \(LB\geq AB>0\). Thus \(L\) is nef, is big as an ample class plus an effective class, and has precisely the desired zero curves.

Choose a sufficiently small rational \(0<\epsilon<1\) so that

\[
\Delta=\epsilon\sum_i a_iF_i
\]

defines a klt pair \((Z,\Delta)\). Then

\[
L-(K_Z+\Delta)\equiv(1-\epsilon)L+\epsilon A
\]

is ample. The basepoint-free theorem makes \(L\) semiample after clearing denominators. Its Stein contraction \(g:Z\to Y\) is birational and contracts exactly the \(F_i\), each to a point. These points are distinct because the fibres are connected and the surfaces are disjoint.

For the theorem and the descent statement used below, see [Fujino, Theorems 1.2 and 1.4(iii)–(iv), p. 2](https://www.math.kyoto-u.ac.jp/~fujino/non-vanishing-jag.pdf#page=2).

Choose a curve \(\ell_i\subset F_i\). The classes \([\ell_i]\) are independent, because their intersections with the \(F_j\) form a diagonal matrix with negative nonzero diagonal. The contracted face is exactly their cone: for curves outside the surfaces, \(L\geq A\) prevents any additional zero classes appearing as normalized limits. This face is \((K_Z+\Delta)\)-negative.

Fujino's contraction descent statement consequently applies to every Cartier divisor numerically trivial on these curves. It follows that the image of

\[
g^*:N^1(Y)\longrightarrow N^1(Z)
\]

is precisely their common annihilator, of codimension \(p\). Hence

\[
\rho(Y)=\rho(Z)-p.
\]

To see \(\mathbf Q\)-factoriality directly, take any Weil divisor \(B\) on \(Y\), with Cartier strict transform \(\widetilde B\) on the smooth \(Z\). Unique rational coefficients \(b_i\) make

\[
\widetilde B+\sum_i b_iF_i
\]

numerically trivial on all \(\ell_i\). A Cartier multiple descends by the preceding contraction theorem. Pushing down shows that the same multiple of \(B\) is Cartier. Thus \(Y\) is \(\mathbf Q\)-factorial.

A nowhere-vanishing rational top form on \(Z\) has zero Weil divisor on \(Y\), since \(g\) is an isomorphism outside finitely many points. Hence \(K_Y\sim0\) is Cartier. For the compatible choices of canonical divisors, \(K_Z=g^*K_Y=0\); resolving further above the smooth \(Z\) gives nonnegative discrepancies, so \(Y\) is canonical.

Each ray \(\mathbf R_{\geq0}[\ell_i]\) is an extremal ray of the contracted face, hence of the whole Mori cone, and its contraction is primitive type II. The simultaneous morphism factors in any order into these \(p\) divisorial contractions. One can also construct the contraction of any selected subset by using \(A+\sum_{i\in I}a_iF_i\). Each resulting target is \(\mathbf Q\)-factorial and canonical by the same argument, and each contraction is an isomorphism near the remaining disjoint surfaces.

## Divisor descent

Suppose \(D\) is nef and \(D|_{E_i}\equiv0\) for all \(i\). Since every \(C_a\subset E_i\), \(D\eta=0\). Thus the flop pullback formula gives

\[
\pi^*D=(\pi^+)^*D^+.
\]

This makes \(D^+\) nef. Formula (1) gives \(D^+|_{E_i^+}\equiv0\), so \(D^+=g^*D_Y\) numerically for a unique class \(D_Y\). The class \(D_Y\) is nef: every curve on \(Y\) has a strict transform on \(X^+\), since the exceptional images are only points.

For Cartier \(D\), its strict transform \(D^+\) is Cartier on the smooth \(X^+\), and the contraction descent theorem gives a Cartier line bundle on \(Y\) whose pullback is \(\mathcal O_{X^+}(D^+)\). Clearing denominators gives the corresponding \(\mathbf Q\)-Cartier statement. This proves line-bundle descent without assuming general nef abundance.

Finally, the flop correction to \(D^3\) is \(-m(D\eta)^3=0\), and pullback through the birational morphism \(g\) preserves the cube. The construction is therefore trivial for \(D\) throughout, while reducing the ambient Picard number by the entire number \(p\) of selected primes.

The [Hessian transport formula](chern-null-hessian-transport.md#birational-rank-formula) gives the corresponding exact rank accounting. The flop preserves \(q_D\); the contraction has \(p\) exceptional primes and relative Picard number \(p\), with \(D^+\) trivial on those primes. Hence \(\operatorname{rank}q_{D_Y}=\operatorname{rank}q_D\), and Hessian nullity decreases by exactly \(p\). This does not imply that the resulting canonical model satisfies the remaining hypotheses of a no-small-contraction rank theorem.
