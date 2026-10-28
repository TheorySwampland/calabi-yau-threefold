# Diagonal jets and an admissible birational conductor model

Date: 2026-10-28. Starting state: `609cf17`. Status: new deductions from the actual smooth line-conductor source, pending separate mathematical review. The full diagonal jet statement and rational-singularity conclusion are unconditional in that source sector. The smooth admissible repair is conditional on the actual reduced base ideal specified below; that condition is not produced universally.

The degree-one conductor projection need not be discarded merely because its cube is smaller on a noncrepant model. There is a precise operation which makes that same cube admissible if its base ideal has the required form. The operation retains both nef conditions and costs at most eight rational-curve centres. Separately, the real second normal jet gives a necessary test for nefness, and small modifications alone cannot repair the pair while remaining smooth.

## Actual source and divisor

Retain the smooth Picard-one, ample free minimum, one-generator line-conductor hypotheses of [projection-source-production.md](projection-source-production.md#source-and-result), with smooth inverse conductor $D$. Write

$$
V=H^3\ge730,\qquad r=h^0(X,H),\qquad
L_D=H|_D,\qquad N=N_{D/X}.
$$

The retained curve data are

$$
\deg L_D=2,\qquad \det N\simeq\mathcal O_D,
\qquad H^0(D,N)=H^1(D,N)=0.
\tag{1}
$$

Blow up $D$ and set

$$
\pi:W=\operatorname{Bl}_D X\to X,\qquad E=\operatorname{Exc}(\pi),
$$

$$
M=\pi^*H-E,\qquad K_W=E,
\qquad A=M-K_W=\pi^*H-2E.
\tag{2}
$$

The companion proves that $M$ is free and big, $M^3=V-6$, and its Stein birational morphism is small. In this note the projected field degree is **one**, so the normal Stein target $Z$ has function field $\mathbf C(X)$ and

$$
f:W\longrightarrow Z,\qquad M=f^*P,
\tag{3}
$$

for an ample Cartier divisor $P$ on $Z$. The statement that $Z$ has **rational singularities** below says nothing about rationality or rational connectedness of its function field.

The relevant intersection numbers are

$$
M^3=V-6,\qquad A^3=V-24,\qquad
K_WM^2=4,\qquad A^2E=8.
\tag{4}
$$

They follow from $(\pi^*H)^2E=0$, $\pi^*H\,E^2=-2$, and $E^3=0$.

## Every diagonal normal jet is attained

Put $F=N^*\otimes L_D$. The conductor calculation gives a surjection

$$
J_1=H^0(X,\mathcal I_D(H))\twoheadrightarrow H^0(D,F),
\qquad h^0(D,F)=4,
\tag{5}
$$

and the full conductor quotient gives $R_n\twoheadrightarrow H^0(D,L_D^n)$ in every degree, where $R_n=H^0(X,nH)$.

**Lemma.** For every $j\ge0$ and $k\ge1$, multiplication is surjective:

$$
\operatorname{Sym}^jH^0(D,F)\otimes H^0(D,L_D^k)
\twoheadrightarrow H^0(D,\operatorname{Sym}^jF\otimes L_D^k).
\tag{6}
$$

**Proof.** A positive-degree line subbundle of $N$ would have a section, contradicting (1), so $N$ is semistable of degree zero. [Atiyah's degree-zero classification, Theorem 5](https://math.berkeley.edu/~nadler/atiyah.classification.pdf#page=19) gives either $N=Q\oplus Q^{-1}$ with $Q\ne\mathcal O_D$, or $N=F_2\otimes\eta$ with nontrivial two-torsion $\eta$, where $F_2$ is the nontrivial extension of $\mathcal O_D$ by itself.

In the split case, $F$ is a sum of the degree-two pencils $B_1=L_DQ$ and $B_2=L_DQ^{-1}$. Multiply by one pencil at a time. The pencil trick makes the obstruction at the $j$-th step a first-cohomology group of degree $2(j+k-2)$, which vanishes when $j+k\ge3$. At the only remaining step $j=k=1$, the obstruction is $H^1(Q)$ or $H^1(Q^{-1})$, also zero. This proves surjectivity onto each line summand of the target.

In the indecomposable case $F$ is an extension of $B=L_D\eta$ by $B$. Its section sequence is exact, and the symmetric-power filtration has line quotients $B^j$. Twisting by $L_D^k$ gives positive degree, so the section filtration is exact. On associated graded spaces, (6) reduces to the same pencil calculation; the exceptional degree-zero group is $H^1(\eta)=0$. Thus (6) is surjective. $\square$

**Theorem.** For every $n\ge1$,

$$
\boxed{H^0(X,nH)\twoheadrightarrow
H^0\bigl((\mathcal O_X/\mathcal I_D^n)(nH)\bigr),}
\tag{7}
$$

$$
\boxed{h^0\bigl((\mathcal O_X/\mathcal I_D^n)(nH)\bigr)=n^2(n+1),
\qquad H^i(W,nM)=0\quad(i>0).}
\tag{8}
$$

**Proof.** For $0\le j<n$, products $J_1^jR_{n-j}$ vanish to order $j$ along $D$. Their leading normal terms fill

$$
H^0(D,\operatorname{Sym}^jN^*\otimes L_D^n)
$$

by (5)–(6), using $k=n-j\ge1$. They correct the $j$-th jet without changing any lower jet, proving (7) inductively.

The thickening filtration has these same line-filtered vector bundles as quotients. Their first cohomology vanishes and their section dimensions are $2n(j+1)$. Summing gives $n^2(n+1)$ and vanishing of the thickening's first cohomology. Kodaira vanishing on $X$ then gives $H^i(X,\mathcal I_D^n(nH))=0$ for $i>0$. Smooth blowup pushforward identifies these groups with $H^i(W,nM)$, proving (8). $\square$

This theorem is diagonal: the twist and thickening order are both $n$. It does not assert generation of $\mathcal I_D^2(H)$ or surjectivity of the fixed-twist second normal jet.

## The Stein target has rational singularities

**Corollary.** The normal target $Z$ in (3) has rational singularities. The full section ring of $M$ is Cohen–Macaulay. If the full $H$-ring has Hilbert numerator $(1,a,b,a,1)$, then

$$
\boxed{\operatorname{Hilb}_{R(M)}(t)=
\frac{1+(a-2)t+(b-4)t^2+at^3+t^4}{(1-t)^4}.}
\tag{9}
$$

**Proof.** Smallness gives fibres of dimension at most one. For large $n$, Serre vanishing on $Z$ and Leray identify

$$
H^1(W,nM)=H^0\bigl(Z,R^1f_*\mathcal O_W\otimes\mathcal O_Z(nP)\bigr).
$$

Equation (8) forces $R^1f_*\mathcal O_W=0$; higher direct images vanish by fibre dimension. Since $W$ is smooth, this proves rational singularities.

For negative twists, Serre duality and Kawamata–Viehweg vanishing for $K_W+nM$, $n>0$, give $H^1(W,-nM)=H^2(W,-nM)=0$. The zero-twist vanishings follow birationally from $X$. Together with (8), these prove the Cohen–Macaulay assertion for the full semiample section ring.

Subtracting the count in (8) from Riemann–Roch on $X$ gives

$$
h^0(W,nM)=\frac{V-6}{6}n^3-n^2+\frac{c_2(X)H}{12}n\quad(n\ge1),
$$

which gives (9). $\square$

Formal functions also shows that each reduced connected contracted fibre has arithmetic genus zero: the first cohomology of its infinitesimal thickenings surjects onto that of the fibre, and the inverse limit vanishes. Thus each smooth irreducible contracted curve is a rational curve. Neither standard generation nor Gorensteinness of $R(M)$ is inferred from (9).

## A necessary test from the real second normal jet

The first two conductor restriction sequences give

$$
h^0(X,\mathcal I_D^2(H))=r-6.
$$

Consider the actual map

$$
\theta_2:H^0(X,\mathcal I_D^2(H))
\longrightarrow H^0(D,\operatorname{Sym}^2N^*\otimes L_D).
\tag{10}
$$

**Proposition.** If $A=\pi^*H-2E$ is nef, then $\theta_2\ne0$.

**Proof.** Suppose $\theta_2=0$. Choose two source sections lifting $H^0(D,L_D)$, four conductor sections lifting $H^0(D,F)$, and a basis of $H^0(\mathcal I_D^2(H))$. Under the assumption, the last group vanishes to order at least three on $D$.

The degree-two source space is generated by quadratic products of these linear sections and the single primitive quadratic $q$. In order zero, $q$ and the three products of the two pencil sections give all four independent sections of $2L_D$. In normal order one, the eight products of a pencil section and a conormal section are independent: the pencil trick identifies the kernel and cokernel of

$$
H^0(L_D)\otimes H^0(F)\longrightarrow H^0(F\otimes L_D)
$$

with $H^0(N^*)$ and $H^1(N^*)$, both zero. After those lower orders have been cancelled, only products of two of the four conormal sections contribute in order two. Their span has dimension at most ten. Hence the image of $R_2$ on the third thickening has dimension at most

$$
4+8+10=22.
$$

But that thickening has section dimension $4+8+12=24$. If $A$ were nef, then $A^3=V-24>0$ would make it big, and

$$
K_W+2A=2\pi^*H-3E
$$

would have vanishing first cohomology by Kawamata–Viehweg. Its blowup pushforward would make $R_2\to H^0((\mathcal O_X/\mathcal I_D^3)(2H))$ surjective, contradicting the dimension bound. $\square$

Thus a vanishing map (10) is a genuine obstruction to the proposed nef divisor. A nonzero map is only necessary; it does not establish nefness or the required base ideal.

## A small smooth modification cannot supply the repair

For any curve $C$ contracted by $f$, the ampleness of $M|_E$ puts $C$ outside $E$, and

$$
\boxed{K_WC=EC=(\pi^*H)C>0,\qquad AC=-K_WC<0.}
\tag{11}
$$

If $f$ is nontrivial, $K_Z$ is consequently not $\mathbf Q$-Cartier at its exceptional image: otherwise smallness would give $K_W=f^*K_Z$, contradicting (11). Rational singularities do not remove this failure.

**Proposition.** There is no nontrivial small birational modification $W\dashrightarrow W'$ with $W'$ smooth for which the transformed $M'$ and $M'-K_{W'}$ are both nef and big. If $M$ is ample, such a modification is necessarily the identity; it cannot repair a non-nef $A$.

**Proof.** The two nef conditions make a fixed multiple of $M'$ generated by the effective base-point-free theorem used in [adjoint-minimum-production.md](adjoint-minimum-production.md#a-uniform-birational-system). Smallness preserves its full section ring, so this defines a small morphism $f':W'\to Z$ with $M'=f'^*P$.

If $M$ is ample, then $Z=W$ is smooth and factorial. A projective small birational morphism to a factorial variety is an isomorphism, giving the assertion in that case.

Suppose $f$ is nontrivial. Since $\rho(W)=2$, its relative Picard number is one, and the same holds for $f'$. Nefness of $M'-K_{W'}$ makes $K_{W'}$ nonpositive on the contracted ray. If it is negative, $f'$ would be a $K$-negative small contraction from a smooth threefold, excluded by [Andreatta–Wiśniewski, Proposition 4.1 and its proof](https://arxiv.org/pdf/alg-geom/9605013#page=27).

If it is zero, $K_{W'}$ is relatively nef. Relative base point freeness makes it relatively semiample: for a birational morphism it is relatively big, so the usual theorem applies to $2K_{W'}-K_{W'}$. On $W$, equation (11) and relative Picard rank one make $K_W$ relatively ample. The two small models have identical relative canonical section algebras, since their prime-divisor valuations are the same. Thus the relative canonical morphism of $W'$ maps it to $W$. This would again be a projective small birational morphism to the smooth factorial $W$, hence an isomorphism, contradicting the zero versus positive relative canonical degrees. $\square$

An opposite anti-flip, if available, would leave the smooth category. Its relative sign would not by itself prove global nefness. The next operation instead uses an additional divisorial blowup and remains smooth.

## A smooth repair from the actual reduced base ideal

Assume now that the full base ideal of $|A|$ is the reduced ideal of a disjoint union of smooth $M$-null curves

$$
C=C_1\sqcup\cdots\sqcup C_s,
\qquad \mathcal I_C\otimes A\text{ is globally generated}.
\tag{12}
$$

The assertion in (12) is about the actual complete system, including its scheme structure. It is not implied by the number $r-6$ or by $\theta_2\ne0$.

Blow up these curves:

$$
b:T\longrightarrow W,\qquad F_i=\operatorname{Exc}(b)|_{C_i},
\qquad L_T=b^*M.
$$

**Theorem.** Under (12), $T$ is smooth and $(T,L_T)$ is an admissible pair for the birational adjoint minimum. More precisely,

$$
\boxed{L_T^3=V-6,\qquad
L_T-K_T=b^*A-\sum_iF_i\text{ is free and big}.}
\tag{13}
$$

Put $\kappa_i=K_WC_i$. Then

$$
\boxed{
\begin{array}{c|c}
\kappa_i&N_{C_i/W}\\ \hline
1&\mathcal O(-1)\oplus\mathcal O(-2)\\
2&\mathcal O(-2)\oplus\mathcal O(-2)
\end{array}
\qquad \sum_i\kappa_i\le8,
}
\tag{14}
$$

and

$$
\boxed{(L_T-K_T)^3=V-24+2\sum_i(\kappa_i-1)>0.}
\tag{15}
$$

**Proof.** The curves are rational by the rational-singularity result and smoothness in (12). Since $AC_i=-\kappa_i$, global generation in (12) makes

$$
N_{C_i/W}^*\otimes\mathcal O_{\mathbf P^1}(-\kappa_i)
$$

globally generated. If $N_{C_i/W}=\mathcal O(a_i)\oplus\mathcal O(b_i)$, then

$$
a_i+b_i=-2-\kappa_i,\qquad a_i,b_i\le-\kappa_i.
$$

Together with $\kappa_i>0$, these inequalities give exactly the two rows of (14).

Smooth curve blowup gives $K_T=b^*K_W+\sum F_i$. Condition (12) therefore makes the divisor in (13) free. The pullback $L_T$ is nef and big. The blowup cube formula and disjointness give

$$
(b^*A-\sum F_i)^3
=A^3+\sum_i\bigl(-3AC_i+\deg N_{C_i/W}\bigr)
=V-24+2\sum_i(\kappa_i-1).
$$

This is positive, so the free adjoint is big as well. Both divisors are integral Cartier, proving admissibility.

Finally no $C_i$ is contained in $E$, so its strict transform on $T$ is the effective divisor $b^*E$. Nefness of the repaired adjoint gives

$$
0\le (b^*A-\sum F_i)^2\cdot b^*E
=A^2E-\sum_i EC_i
=8-\sum_i\kappa_i.
$$

This proves the weighted bound in (14), and in particular $s\le8$. $\square$

The theorem constructs an actual admissible class when (12) holds. It does not assert that this class attains the globally defined $\mu_{\rm adj}$, and it does not turn the additive decrease of six into an absolute bound. It identifies a concrete base-ideal test and gives a bounded-cost smooth operation once that test is met.

## Remaining selection step

The full diagonal jet theorem does not control the fixed twist in (10). The required base ideal might contain a fixed exceptional divisor, nonreduced structure, intersecting curves, points, or curves which are not $M$-null. None of those cases is included in (12).

The surviving task is to produce this precise reduced base geometry, or another divisorial operation satisfying both nef conditions. The degree-one target remains birational to the original Calabi–Yau and is not replaced by an RC target. No new proper field, fibration, absolute Hodge bound, or global adjoint-minimum bound is claimed here.
