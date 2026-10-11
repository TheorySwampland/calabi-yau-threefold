# Rank-one descent obstruction and the positive cotangent module

Date: 2026-10-12. Status: a proved exclusion for the ordinary complete-intersection cover class, a classification-dependent sharp degree statement in that class, and a precise failure of the proposed Atiyah-class mechanism. No degree bound for an arbitrary primitive rank-one Calabi–Yau threefold is proved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold. The new conclusions are as follows.

1. If \(X\) admits a finite étale cover by a smooth ordinary projective complete-intersection Calabi–Yau threefold, its primitive ample Picard generator \(L\) cannot satisfy \(c_2(X)L=12\). More strongly, elementary descent, holomorphic Lefschetz, and Riemann–Roch show that every ample \(H\) satisfying \(c_2(X)H=12\) in this class has free Picard class \(3[L]\) and \(H^3\in\{108,432\}\).
2. Hua's classification of free actions on intersections of four quadrics excludes the degree-432 case with a smooth cover. Consequently, in the ordinary complete-intersection cover class, \(c_2(X)H=12\) forces

   \[
   (L^3,c_2(X)L,h^{2,1}(X),H^3)=(4,4,3,108).
   \]

   This assertion fixes numerical invariants; it does not assert uniqueness of the threefold, its deformation family, or its fundamental group.
3. For every rank-one \(X\) and ample \(H\), the graded cotangent cohomology module splits as

   \[
   \bigoplus_{k\in\mathbf Z}H^1(X,\Omega_X^1(kH))
   \simeq \mathbf C[0]\oplus M_+,
   \qquad
   M_+=\bigoplus_{k>0}H^1(X,\Omega_X^1(kH)).
   \]

   Every positive-degree section annihilates the degree-zero Picard summand. Thus generation from the unique Picard class cannot control the multiplication cokernel in [the preceding extension calculation](rank-one-extension.md).
4. For an ordinary complete-intersection étale cover, \(M_+=0\). On the actual degree-108 example from [the quotient construction](rank-one-quotient.md), all the relevant negative tangent groups also vanish. Its canonical hyperplane section has first extension invariant one despite its small \(c_2\)-degree and nonzero deformation dimension.

The first assertion is independent of Hua's classification. The general primitive candidate with \(c_2H=12\) and \(H^3\ge210\) must therefore lie outside the ordinary complete-intersection étale-cover class. The cotangent-module calculation identifies what is still missing for such a candidate.

## Primitive descent index

Suppose \(\pi:Y\to X\) is a finite étale cover and \(Y\subset\mathbf P^{r-1}\) is a smooth ordinary complete-intersection Calabi–Yau threefold. Remove linear equations from its presentation and write \(A=\mathcal O_Y(1)\). Lefschetz gives \(\pi_1(Y)=0\) and \(\operatorname{Pic}(Y)=\mathbf Z[A]\). Therefore \(\pi\) is a quotient by a finite group \(G\), and \(\rho(X)=1\).

Choose an ample line bundle \(L\) generating the free part of \(\operatorname{Pic}(X)\). Set

\[
g=|G|,\qquad \pi^*L=tA,\qquad
a=A^3,\qquad b=c_2(Y)A,
\qquad t>0.
\]

Torsion line bundles on \(X\) pull back trivially. Every deck transformation preserves \(A\) and extends to the ambient projective space through the complete linear system \(|A|\).

**Descent lemma.** One has \(t\mid r\).

Indeed, \(\det T_{\mathbf P^{r-1}}=\mathcal O_{\mathbf P^{r-1}}(r)\) has its natural \(\operatorname{PGL}(r)\)-linearization. Its restriction \(rA\) is therefore \(G\)-linearized and descends to a line bundle on \(X\). Since every pulled-back line bundle has class in \(t\mathbf Z[A]\), this proves the divisibility.

For later use, étale pullback also gives

\[
L^3=\frac{at^3}{g},\qquad
c_2(X)L=\frac{bt}{g}.
\tag{1}
\]

The divisibility \(t\mid r\) uses the primitive free Picard class. For an arbitrary multiple \(H\) of \(L\), its pullback coefficient need not divide \(r\); the intersection formulas themselves remain valid with the corresponding coefficient.

## Character divisibility

There is a further useful consequence of freeness:

\[
g\mid h^0(Y,kA)^2\qquad(k>0).
\tag{2}
\]

To prove it, lift the finite subgroup \(G\subset\operatorname{PGL}(r)\) to its finite inverse image \(\widetilde G\subset\operatorname{SL}(r)\). Let \(Z\) be the scalar kernel. The line bundle \(kA\) is \(\widetilde G\)-linearized. Kodaira vanishing eliminates its higher cohomology. For every lift of a nonidentity element of \(G\), holomorphic Lefschetz gives trace zero on \(H^0(Y,kA)\), since its automorphism of \(Y\) has no fixed point. Every element of \(Z\) acts by a scalar of modulus one. Hence the character norm is

\[
\langle\chi_k,\chi_k\rangle
=\frac{|Z|\,h^0(Y,kA)^2}{|Z|g}
=\frac{h^0(Y,kA)^2}{g}\in\mathbf Z.
\]

This proves (2), without requiring \(A\) itself to descend to \(X\).

The five possible multidegrees and the resulting elementary bounds are listed below. The Chern numbers follow by expanding

\[
c(T_Y)=\frac{(1+A)^r}{\prod_i(1+d_iA)},
\qquad \sum_i d_i=r.
\]

The last column uses (2) for \(k=1,2\).

| Multidegree | \(a\) | \(b\) | \(r=h^0(A)\) | \(h^0(2A)\) | Divisibility of \(g\) |
| --- | ---: | ---: | ---: | ---: | --- |
| \((5)\) | 5 | 50 | 5 | 15 | \(g\mid25\) |
| \((2,4)\) | 8 | 56 | 6 | 20 | \(g\mid4\) |
| \((3,3)\) | 9 | 54 | 6 | 21 | \(g\mid9\) |
| \((2,2,3)\) | 12 | 60 | 7 | 26 | \(g=1\) |
| \((2,2,2,2)\) | 16 | 64 | 8 | 32 | \(g\mid64\) |

## Elementary exclusion at second Chern degree twelve

Suppose an ample line bundle \(H\) on \(X\) satisfies \(c_2(X)H=12\). Write its free Picard class as \([H]=m[L]\), where \(m>0\). Set

\[
\ell=L^3,\qquad \beta=c_2(X)L.
\]

Then \(\beta\) is a positive divisor of 12 and \(m=12/\beta\). Riemann–Roch imposes

\[
\ell\in\mathbf Z_{>0},\qquad
\frac{2\ell+\beta}{12}\in\mathbf Z.
\tag{3}
\]

In particular, \(\beta\) is even. Equations (1)–(3), \(t\mid r\), and the preceding table leave only two numerical possibilities.

For the quintic, \(g\mid25\), \(t\mid5\), and \(\beta=50t/g\mid12\) leave only \((t,g,\beta)=(1,25,2)\), but then \(\ell=1/5\). For \((2,4)\), one has \(\beta\ge56/4=14\). For \((3,3)\), one has \(\beta\ge6t\), so the only possibilities are \((t,g,\beta,\ell)=(1,9,6,1)\) and \((2,9,12,8)\); both violate (3). For \((2,2,3)\), one has \(\beta\ge60\).

For four quadrics, \(t\mid8\) and \(g\mid64\), so \(\beta=64t/g\) is a power of two. Since it is even and divides 12, it equals 2 or 4. If \(\beta=2\), the possibilities \((t,g)=(1,32),(2,64)\) violate integrality of \(\ell\) or (3). If \(\beta=4\), the case \((t,g)=(1,16)\) violates (3), leaving precisely

| \(g\) | \(t\) | \(\ell=L^3\) | \(\beta=c_2(X)L\) | \(m\) | \(H^3\) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 32 | 2 | 4 | 4 | 3 | 108 |
| 64 | 4 | 16 | 4 | 3 | 432 |

This proves, by elementary geometry and arithmetic alone,

\[
\boxed{c_2(X)H=12\Longrightarrow [H]=3[L],\quad H^3\in\{108,432\}.}
\tag{4}
\]

In particular, a primitive ample \(H\) with \(c_2(X)H=12\) cannot occur in this cover class, irrespective of its degree. Equation (4) is not an existence assertion for its degree-432 row.

## Smoothness classification step

Hua distinguishes free actions on smooth intersections of four quadrics from free actions on nodal intersections. His classification puts the order-64 actions only in the latter class; their smooth Calabi–Yau models are obtained by small resolution. The order-64 row in (4) therefore cannot have a smooth ordinary complete-intersection cover. This uses the classification, not merely its group-order divisibilities. See §5, especially Remark 5.3, and §7 of [Hua, *Classification of free actions on complete intersections of four quadrics*](https://arxiv.org/pdf/0707.4339).

Consequently \(g=32\) and \(H^3=108\). Since the four-quadric cover has Euler number \(-128\), étale multiplicativity gives \(e(X)=-4\). Together with \(\rho(X)=1\), this yields \(h^{2,1}(X)=3\).

The [previously established order-32 quotient](rank-one-quotient.md) has \(\pi^*L=2A\), \(L^3=c_2(X)L=4\), and very ample normally generated \(H=3L\). Thus degree 108 really occurs. The small resolutions in Hua's order-64 construction do not satisfy the smooth ordinary-complete-intersection cover hypothesis used above.

## Atiyah-class limitation

Return to an arbitrary smooth strict projective Calabi–Yau threefold \(X\) of Picard number one and an ample line bundle \(H\). Define

\[
R=\bigoplus_{k\ge0}H^0(X,kH),\qquad
M=\bigoplus_{k\in\mathbf Z}H^1(X,\Omega_X^1(kH)).
\]

Kodaira–Akizuki–Nakano vanishing gives \(M_k=0\) for \(k<0\), because \(1+1<3\). Serre vanishing gives \(M_k=0\) for sufficiently large positive \(k\). Finally,

\[
M_0=H^{1,1}(X)=\mathbf Cc_1(H).
\]

For \(k>0\), the first-principal-parts sequence is

\[
0\longrightarrow\Omega_X^1(kH)
\longrightarrow P^1(kH)
\longrightarrow\mathcal O_X(kH)
\longrightarrow0.
\tag{5}
\]

Its connecting homomorphism sends a section \(s\) to \(k\,s\,c_1(H)\), up to the immaterial choice of sign for the Atiyah class. Every global section has a global first jet, so this connecting homomorphism is zero. Hence

\[
s\,c_1(H)=0\quad\text{for every }s\in R_k,\ k>0.
\tag{6}
\]

The first-jet lift is complex-linear, not an \(\mathcal O_X\)-linear splitting of (5); no connection or splitting of the Atiyah extension is asserted.

Equations (5)–(6) prove the graded-module decomposition

\[
\boxed{M\simeq\mathbf C[0]\oplus M_+,\qquad R_+\mathbf C[0]=0.}
\tag{7}
\]

The positive module \(M_+\) has finite length. If \(\sigma\in H^0(X,H)\) defines a smooth hyperplane section, the unresolved term from [the extension note](rank-one-extension.md) is exactly

\[
\delta_1=\dim(M_+/\sigma M_+)_2.
\tag{8}
\]

In particular,

\[
\delta_1\ge
\dim\frac{M_2}{R_1M_1}.
\tag{9}
\]

Every new degree-two generator of \(M_+\) survives multiplication by every choice of \(\sigma\). The untwisted Picard class supplies no positive-degree generators. This proves failure of that proposed mechanism; it does not prove that a geometric bound on \(M_+\) is impossible.

## Normal bundle interpretation

Suppose now that \(H\) is very ample and let \(N_X\) be the normal bundle of the embedding defined by its complete linear system. Put

\[
E=P^1(H)\otimes\mathcal O_X(-H).
\]

The Atiyah sequence and first-jet evaluation give

\[
0\longrightarrow\Omega_X^1\longrightarrow E\longrightarrow\mathcal O_X\longrightarrow0,
\qquad
0\longrightarrow N_X^*
\longrightarrow H^0(X,H)\otimes\mathcal O_X(-H)
\longrightarrow E\longrightarrow0.
\tag{10}
\]

The second sequence is exact because very ampleness separates tangent vectors. Every line-bundle twist \(\mathcal O_X(kH)\) has vanishing \(H^1\) and \(H^2\), including \(k=0\), by strictness, Kodaira vanishing, and Serre duality. The first sequence, together with (6), gives

\[
H^1_*(E)\simeq M_+.
\]

For \(k>0\), the second sequence and Serre duality therefore yield natural isomorphisms

\[
H^1(X,\Omega_X^1(kH))
\simeq H^2(X,N_X^*(kH))
\simeq H^1(X,N_X(-kH))^*.
\tag{11}
\]

Projective normality is not needed for (10)–(11). The same calculation at nonpositive \(k\) gives

\[
H^1(X,N_X(tH))=0\qquad(t\ge0).
\tag{12}
\]

But (12) corresponds precisely to the already-vanishing nonpositive degrees of \(H^1_*(E)\). It supplies no vanishing in the positive module in (7). Multiplication compatibility in (11) gives the exact dual description

\[
\delta_1=
\dim\ker\left[
H^1(X,N_X(-2H))
\xrightarrow{\cdot\sigma}
H^1(X,N_X(-H))\right].
\tag{13}
\]

In particular, unobstructedness of the embedded threefold in degree zero, \(H^1(N_X)=0\), does not supply the negative-twist information required in (13).

## Actual vanishing on the cover class

Let \(Y\) again be a smooth ordinary complete intersection, of multidegree \((d_i)\), and set \(D=\max_i d_i\). Its conormal sequence is

\[
0\longrightarrow\bigoplus_i\mathcal O_Y(-d_iA)
\longrightarrow\Omega_{\mathbf P^{r-1}}^1|_Y
\longrightarrow\Omega_Y^1\longrightarrow0.
\]

The complete-intersection coordinate ring is normally generated and Cohen–Macaulay. The restricted Euler sequence gives \(H^1(\Omega_{\mathbf P^{r-1}}^1|_Y(jA))=0\) for \(j>0\), and every line-bundle twist on \(Y\) has vanishing \(H^2\). Thus

\[
H^1(Y,\Omega_Y^1(jA))=0\qquad(j>0).
\tag{14}
\]

If \(\pi^*H=sA\), finite étale pullback and the trace splitting imply

\[
H^1(X,\Omega_X^1(kH))=0\qquad(k>0).
\tag{15}
\]

This is actual control of the entire positive module, obtained from the cover's conormal geometry.

There is also a useful tangent vanishing. The normal bundle of \(Y\) is \(\bigoplus_i\mathcal O_Y(d_iA)\). Its normal sequence, the restricted Euler sequence, and the same intermediate line-bundle vanishing give

\[
H^1(Y,T_Y(-jA))=0\qquad(j>D).
\tag{16}
\]

Therefore \(H^1(X,T_X(-kH))=0\) whenever \(ks>D\).

For the actual order-32 four-quadric quotient, \(D=2\) and \(\pi^*H=6A\). Consequently, for every \(k\ge1\),

\[
u_k=h^1(X,T_X(-kH))=0,
\qquad
v_k=h^1(X,\Omega_X^1(kH))=0,
\qquad \delta_1=0.
\tag{17}
\]

Let \(S\in|H|\) be smooth. Its canonical embedding has

\[
K_S^2=108,\qquad p_g(S)=18,\qquad q(S)=0.
\]

The tangent restriction and surface normal sequences, using (17), give

\[
h^1(S,T_S)=18+3=21,
\qquad h^2(S,T_S)=47.
\tag{18}
\]

For completeness, \(h^1(T_X|_S)=h^1(T_X)=3\), while \(H^0(T_X|_S)=0\); the normal sequence contributes the 18-dimensional space \(H^0(K_S)\). Surface Riemann–Roch then gives the second value in (18).

More sharply,

\[
h^1(S,T_S(-K_S))=1,
\qquad
h^1(S,T_S(-jK_S))=0\quad(j\ge2).
\tag{19}
\]

Indeed, (17) gives both \(H^0(T_X(-jH)|_S)=0\) and \(H^1(T_X(-jH)|_S)=0\). In the twisted surface normal sequence, the remaining term is \(\mathcal O_S((1-j)K_S)\), whose global section space has dimension one for \(j=1\) and zero for \(j\ge2\).

Because this \(H\) is normally generated, so is the canonical section ring of \(S\). If \(N_S\) denotes the normal bundle of \(S\subset\mathbf P^{17}\), the restricted Euler sequence and degree-two normal generation yield

\[
\alpha(S):=h^0(S,N_S(-K_S))-18=1,
\qquad
H^0(S,N_S(-jK_S))=0\quad(j\ge2).
\tag{20}
\]

These are infinitesimal extension statements. No theorem about uniqueness of a global extension is being invoked.

## Remaining gap

The ordinary complete-intersection étale-cover class now has a complete answer at \(c_2H=12\): a primitive polarization is excluded, and a possibly divisible ample polarization has degree exactly 108 after the smoothness classification step.

For an arbitrary primitive candidate, the finite-length module \(M_+\) remains uncontrolled. The rank-one Picard class, its Atiyah extension, and the nonnegative normal-bundle vanishing cannot generate or bound that module by themselves. The low deformation bound \(h^{2,1}(X)\le36\) still controls the tangent terms in the preceding note, but no estimate of the positive module in (7), or of its quotient in (8), has been obtained here.

The actual degree-108 example shows that \(M_+=0\), \(\delta_1=0\), \(\alpha(S)=1\), and small nonzero deformation dimension can hold simultaneously in the rank-one, \(c_2H=12\) setting. Its polarization is divisible by three, so this example does not settle the primitive problem. The new descent obstruction explains precisely why this successful complete-intersection construction cannot provide a primitive counterexample.
