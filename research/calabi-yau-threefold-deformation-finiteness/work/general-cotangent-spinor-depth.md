# Spinor depth and the orthogonal section obstruction

Date: 2026-10-27. Status: an explicit negative answer to the implication “the quaternion order is MCM, hence its rank-two spinor is MCM,” together with an exact symmetric-power defect calculation and a finite-projective-dimension positive case. These deductions await independent mathematical review. The example has neither actual cotangent origin nor the full harmonic MCM tower, so it does not contradict the proposed all-Schur quotient criterion.

This continues the [quaternion and null-conic formulation](general-cotangent-analytic-rigidity.md). The new example strengthens its punctured-smooth-space example: the rank-three orthogonal bundle and its quaternion algebra are now MCM, while the spinor still has depth two and its null conic still has no section, even after a finite quasi-étale cover.

## Result

There is an isolated Gorenstein canonical, analytically \(\mathbf Q\)-factorial threefold quotient germ \(X\), with a smooth projective crepant resolution, and a rank-two reflexive module \(F\) such that

\[
\det^{[\ ]}F\simeq R,
\qquad F\simeq F^*,
\qquad \operatorname{depth}_R F=2,
\qquad \operatorname{End}_R(F)\text{ is MCM}.
\tag{SD1}
\]

Its rank-three module \(E=\operatorname{End}_0(F)\) has a perfect oriented symmetric form. On the puncture \(U\), its null conic is \(\mathbf P(F|_U)\), which has no section after any finite quasi-étale cover. Its even Clifford algebra is the Brauer-trivial MCM quaternion order \(\operatorname{End}_R(F)\).

The first higher harmonic already fails the MCM condition:

\[
h^1\bigl(U,\operatorname{Sym}^4(F|_U)\bigr)=20.
\tag{SD2}
\]

In particular \(\operatorname{End}_R(E)\) is not MCM. All harmonics beyond \(E\) fail, with the precise formula below. In the positive direction, over any normal Cohen–Macaulay three-dimensional local ring, a nonzero reflexive \(F\) of finite projective dimension with MCM endomorphism module must be free.

## Scalar quotient

Put

\[
S=\mathbf C\{x_1,x_2,x_3\},
\qquad R=S^{\mu_3},
\qquad \zeta\cdot(x_1,x_2,x_3)=(\zeta x_1,\zeta x_2,\zeta x_3).
\tag{SD3}
\]

For \(i\in\mathbf Z/3\mathbf Z\), let \(L_i\subset S\) be the convergent power series whose monomials have total degree congruent to \(i\). Then

\[
S=L_0\oplus L_1\oplus L_2,
\qquad L_0=R,
\qquad (L_i\otimes_RL_j)^{**}\simeq L_{i+j}.
\tag{SD4}
\]

Every \(L_i\) is rank one and MCM: \(S\) is finite and MCM as an \(R\)-module, and (SD4) is a direct-sum decomposition. The action is free away from the origin and lies in \(\mathrm{SL}_3\), so \(X=\operatorname{Specan}R\) is an isolated Gorenstein canonical quotient. The contraction

\[
\operatorname{Tot}_{\mathbf P^2}\mathcal O_{\mathbf P^2}(-3)\longrightarrow X
\tag{SD5}
\]

is the smooth projective crepant resolution of the third Veronese cone. Indeed, the total space has canonical bundle pulled back from \(K_{\mathbf P^2}\otimes\mathcal O(3)\simeq\mathcal O\).

Choose a small invariant ball \(B\subset\mathbf C^3\), write \(U_0=B\setminus\{0\}\), and let \(U=U_0/\mu_3\). Here \(\operatorname{Pic}(U_0)=0\): the exponential sequence, \(H^1(U_0,\mathcal O)=0\), and \(H^2(U_0,\mathbf Z)=0\) prove this. Every line bundle on \(U\) therefore pulls back to a trivial line bundle on \(U_0\). Its descent data are a character of \(\mu_3\): after normalizing units at the origin, their logarithms lie in an additive module whose positive-degree finite-group cohomology vanishes by averaging. Consequently

\[
\operatorname{Pic}(U)\simeq\mathbf Z/3\mathbf Z,
\tag{SD6}
\]

represented by \(L_i|_U\). In particular \(X\) is analytically \(\mathbf Q\)-factorial, and every line bundle on \(U\) has an MCM reflexive extension.

## Spinor construction

Define

\[
F=\ker\!\left[L_2^{\oplus3}\xrightarrow{(x_1,x_2,x_3)}R\right].
\tag{SD7}
\]

The image of the displayed map is \(\mathfrak m_R\): every nonconstant invariant monomial has positive degree divisible by three and can be divided by one \(x_i\), leaving a monomial of degree congruent to two. Thus

\[
0\longrightarrow F\longrightarrow L_2^{\oplus3}
\longrightarrow R\longrightarrow\mathbf C\longrightarrow0
\tag{SD8}
\]

is exact. On \(U\), it gives a rank-two vector bundle with determinant \(L_2^{[3]}|_U\simeq\mathcal O_U\). The depth lemma gives \(\operatorname{depth}F=2\); the module is locally free off the origin and torsion-free, hence reflexive. Its determinant extends reflexively to \(R\), and the rank-two alternating pairing gives \(F\simeq F^*\).

Taking cohomology of (SD8) on \(U\), using \(H^1(U,L_2)=0\), also gives the precise defect

\[
H^1(U,F|_U)\simeq\mathbf C.
\tag{SD9}
\]

Set \(\mathcal F_0=q^*(F|_U)\), where \(q:U_0\to U\). Its underlying bundle is the Koszul kernel

\[
0\longrightarrow\mathcal F_0\longrightarrow\mathcal O_{U_0}^{\oplus3}
\xrightarrow{(x_1,x_2,x_3)}\mathcal O_{U_0}\longrightarrow0.
\tag{SD10}
\]

For the equivariant convention used below, \(g\cdot f=f\circ g^{-1}\), so coordinates have character \(\chi^{-1}=\chi^2\), where \(\chi(\zeta)=\zeta\). The middle term in (SD10) has fiber representation \(W=(\chi^{-1})^{\oplus3}\). This is the linearization for which its invariant module is \(L_2^{\oplus3}\), and the row of coordinates is equivariant.

## Symmetric defect

For \(n\geq1\), let

\[
F_n=(\operatorname{Sym}^n_RF)^{**},
\qquad
\delta_n=\dim_{\mathbf C}H^1(U,F_n|_U).
\tag{SD11}
\]

Then

\[
\boxed{\displaystyle
\delta_n=
\sum_{\substack{0\leq d\leq n-1\\3\mid(n-1+d)}}
\frac{(n-d)(n+1)(d+1)}2.}
\tag{SD12}
\]

Here is an elementary representation-theoretic derivation, including the scalar character. Introduce auxiliary variables \(y_1,y_2,y_3\) representing \(W\), and put \(D_x=\sum_i x_i\partial_{y_i}\). A local splitting of (SD10) gives an exact sequence

\[
0\longrightarrow\operatorname{Sym}^n\mathcal F_0
\longrightarrow\mathcal O_{U_0}\otimes\operatorname{Sym}^nW
\xrightarrow{D_x}
\mathcal O_{U_0}\otimes\operatorname{Sym}^{n-1}W
\longrightarrow0.
\tag{SD13}
\]

Indeed, in a splitting \(\mathcal O^3=\mathcal F_0\oplus\mathcal O\), the map is differentiation in the final coordinate. Since \(H^1(U_0,\mathcal O)=0\), the first cohomology of the kernel is the finite-length module

\[
D_n=\operatorname{coker}\!\left[
S\otimes\operatorname{Sym}^nW\xrightarrow{D_x}
S\otimes\operatorname{Sym}^{n-1}W\right].
\tag{SD14}
\]

First compute over the polynomial ring. In target \(x\)-degree \(d\), the map is

\[
\operatorname{Sym}^{d-1}W\otimes\operatorname{Sym}^nW
\longrightarrow
\operatorname{Sym}^{d}W\otimes\operatorname{Sym}^{n-1}W.
\tag{SD15}
\]

Both sides decompose multiplicity-freely into two-row Schur representations. For each partition common to the source and target, indexed by \(i\leq\min(d-1,n-1)\), a corresponding highest-weight vector in the source is

\[
x_1^{d-1-i}y_1^{n-i}(x_1y_2-x_2y_1)^i.
\]

Its image is

\[
(n-i)x_1^{d-i}y_1^{n-1-i}(x_1y_2-x_2y_1)^i,
\]

which is nonzero. The sole target representation without a source occurs when \(0\leq d\leq n-1\), at \(i=d\). Therefore

\[
(D_n)_d\simeq
\begin{cases}
\mathbf S_{(n-1,d,0)}W,&0\leq d\leq n-1,\\
0,&d\geq n.
\end{cases}
\tag{SD16}
\]

The polynomial cokernel is finite length, so passage to the convergent local ring preserves this calculation. The Weyl dimension formula and the scalar action give

\[
\dim(D_n)_d=\frac{(n-d)(n+1)(d+1)}2,
\qquad
\mu_3\text{ acts on }(D_n)_d\text{ by }\chi^{-(n-1+d)}.
\tag{SD17}
\]

Taking invariants is exact, and finite étale descent identifies the downstairs cohomology with these invariants. This proves (SD12). For comparison, the total dimension upstairs is

\[
\dim D_n=\frac{n(n+1)^2(n+2)}{12}.
\tag{SD18}
\]

The first downstairs values are

\[
\delta_1=1,
\qquad\delta_2=0,
\qquad\delta_3=8,
\qquad\delta_4=20.
\tag{SD19}
\]

The two summands contributing to \(\delta_4\) have \(d=0,3\), each of dimension ten. For a reflexive module on this isolated Cohen–Macaulay threefold, vanishing of the punctured \(H^1\) is equivalent to the MCM property. Thus \(F_2\) is MCM although \(F_1=F\) is not.

## Quaternion and conic

Because \(\det^{[\ ]}F\simeq R\), the trace decomposition gives

\[
\operatorname{End}_R(F)\simeq R\oplus E,
\qquad E=\operatorname{End}_0(F)\simeq F_2.
\tag{SD20}
\]

Equations (SD19) and (SD20) prove that this quaternion order and \(E\) are MCM. On \(U\), the trace form on \(E\) is perfect and conjugation supplies the oriented \(\mathrm{SO}_3\)-structure. The metric isomorphism \(E\simeq E^*\) extends across the origin since both modules are reflexive. The even Clifford algebra identifies with \(\operatorname{End}(F|_U)\), and its reflexive extension identifies with \(\operatorname{End}_R(F)\). In particular its Brauer class on \(U\) is zero.

A nonzero traceless isotropic endomorphism of a two-dimensional vector space is nilpotent and has equal image and kernel. Consequently the null conic is

\[
Q\simeq\mathbf P(F|_U).
\tag{SD21}
\]

It has no section. A section would yield an exact sequence of vector bundles

\[
0\longrightarrow\mathcal L\longrightarrow F|_U
\longrightarrow\mathcal L^{-1}\longrightarrow0.
\tag{SD22}
\]

By (SD6), both line bundles have MCM reflexive extensions, and \(H^1(U,\mathcal L^2)=0\). Hence (SD22) splits, giving an MCM reflexive extension of \(F|_U\), contrary to (SD9).

The same conic has no section after any finite quasi-étale cover of \(X\). Such a cover restricts to an étale cover of the smooth \(U\), by purity. Its pullback to the universal cover \(U_0\) is trivial as a cover. A section would therefore give a section of \(\mathbf P(\mathcal F_0)\). But \(\operatorname{Pic}(U_0)=0\) and \(H^1(U_0,\mathcal O)=0\) would then force \(\mathcal F_0\simeq\mathcal O^{\oplus2}\), whereas (SD14) for \(n=1\) gives \(H^1(U_0,\mathcal F_0)\simeq\mathbf C\).

The \(j\)-th rank-\((2j+1)\) harmonic of \(E\) is \(M_j\simeq F_{2j}\). For every \(j\geq2\), the interval \(2j-1\leq2j-1+d\leq4j-2\) contains a multiple of three, so (SD12) gives \(\delta_{2j}>0\). Moreover

\[
\operatorname{End}_R(E)\simeq R\oplus E\oplus F_4,
\qquad h^1\bigl(U,\operatorname{End}(E|_U)\bigr)=20.
\tag{SD23}
\]

Thus the full harmonic condition and even the first endomorphism condition for \(E\) detect this example. Actual cotangent origin also fails: the pullback of \(T_U\) to \(U_0\) is trivial, whereas the pullback of \(E|_U\) has first cohomology of dimension six by (SD18) for \(n=2\).

## Finite-cover descent

There is a general obstruction to repairing the depth of a spinor by a finite quasi-étale cover.

**Lemma.** Let \(q:Y\to X\) be a finite quasi-étale map of normal Cohen–Macaulay complex threefold germs, and let \(F\) be reflexive on \(X\). If \(q^{[*]}F\) is MCM at every point over the marked point, then \(F\) is MCM there.

**Proof.** On a big open subset where \(F\) is locally free and \(q\) is étale, the unit and normalized trace give

\[
F\longrightarrow q_*q^{[*]}F\longrightarrow F,
\qquad\text{composition }=\operatorname{id}_F.
\tag{SD24}
\]

The finite pushforward of a reflexive module between normal spaces is reflexive, so these maps and their identity extend across the omitted codimension-two set. Thus \(F\) is a direct summand of \(q_*q^{[*]}F\). An MCM module remains MCM under finite pushforward in this setting: a parameter sequence downstairs is a parameter sequence in each local ring upstairs, and is regular on the MCM module. Direct summands are MCM. This proves the lemma.

In particular the \(F\) of (SD7) cannot become MCM or locally free after a finite quasi-étale cover. This is a descent statement; it supplies no ascent theorem for the cotangent Schur tower.

## Finite projective dimension

**Lemma.** Let \(R\) be a normal Cohen–Macaulay local ring of dimension three, and \(F\ne0\) a finite reflexive module of finite projective dimension. If \(\operatorname{End}_R(F)\) is MCM, then \(F\) is free.

**Proof.** The Auslander–Buchsbaum formula and \(\operatorname{depth}F\geq2\) give \(\operatorname{pd}_RF\leq1\). Localizing at a nonmaximal prime, reflexivity makes \(F\) MCM over a ring of dimension at most two. The same formula makes \(F\) free there. If \(F\) is not free, choose its minimal resolution

\[
0\longrightarrow R^{b_1}\xrightarrow{A}R^{b_0}
\longrightarrow F\longrightarrow0,
\qquad b_1>0.
\tag{SD25}
\]

On the punctured spectrum, applying \(\mathcal H om(-,F)\) gives

\[
0\longrightarrow\operatorname{End}(F)
\longrightarrow F^{b_0}\longrightarrow F^{b_1}\longrightarrow0.
\tag{SD26}
\]

Reflexivity identifies the global sections of \(F\) on the puncture with \(F\). Since the MCM hypothesis gives \(H^1(U,\operatorname{End}(F))=0\), (SD26) makes the homomorphism \(F^{b_0}\to F^{b_1}\) surjective. But every entry of \(A\) lies in the maximal ideal, so its image is contained in \(\mathfrak mF^{b_1}\), contradicting Nakayama's lemma. Hence \(F\) is free.

If in addition \(R\) is klt and \(\operatorname{End}_0(F)\simeq T_R\), this lemma makes \(T_R\) free and the germ smooth by [Greb–Kebekus–Kovács–Peternell, Theorem 6.1](https://arxiv.org/abs/1003.2913). No finite-projective-dimension hypothesis has been obtained from the harmonic MCM tower. The example above necessarily has infinite projective dimension over \(R\).

## Remaining implication

The implication \(\operatorname{End}(F)\text{ MCM}\Rightarrow F\text{ MCM}\) fails even with determinant one, a perfect orthogonal adjoint, zero Clifford Brauer class, a finite local fundamental group, analytic \(\mathbf Q\)-factoriality, and a smooth projective crepant resolution. Passing to a finite quasi-étale cover does not repair a non-MCM spinor.

The full question still requires actual cotangent origin and all harmonic modules: whether these together force a conic section, finite projective dimension of a spinor, or actual parallel curvature is not settled here. The calculation (SD23) isolates a concrete constraint supplied by that stronger hypothesis rather than suppressing it.
