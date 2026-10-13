# Genus-one pencil on a rational Kupka separatrix

## Result

An algebraized strong separatrix with rational normalization has more structure than an arbitrary rational invariant surface. Its distinguished elliptic curve generates a genus-one pencil. If the restricted foliation normal bundle is nonzero and nef, it is semiample on the resolution and is proportional to that pencil. The conductor, the cofactor divisor, and every resolution-exceptional curve lie in finitely many fibers. If the strong normal eigenline has torsion order greater than one, the surface cannot return along the weak branch.

This is a derived restriction on the positive-restriction case left open in [Rational normalization of a strong Kupka separatrix](kupka-rational-normalization.md). It does not imply semiampleness of the normal bundle on the threefold. The normal sequence of a general elliptic fiber identifies a specific obstruction to the tempting next step of deforming these curves out of the invariant surface.

The argument is complete under the hypotheses below and remains pending independent review. The last section also gives a small restriction on the irrational ruled alternative.

## Setting

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a nondicritical codimension-one foliation. Suppose that:

* \(C\) is a compact smooth elliptic component consisting entirely of Kupka points, with transverse saddle-node type.
* Its strong semiglobal separatrix algebraizes to an invariant prime surface \(A\).
* Writing \(g:T\to A\subset X\) for the minimal resolution of its normalization, the surface \(T\) is rational.
* The line bundle \(L=g^*N_{\mathcal F}\) is nef, \(L^2=0\), and \(L\cdot C_s=0\), where \(C_s\subset T\) is the distinguished strong lift of \(C\).

The last two numerical equalities hold in the residual setting \(N_{\mathcal F}=kD\), \(\nu(D)=1\), and \(D\cdot[C_{\mathrm{sing}}]=0\). The normalization is smooth near \(C_s\), so the resolution does not change that neighborhood.

The [strong-separatrix construction](kupka-strong-separatrix.md) supplies

\[
C_s\simeq C,\qquad N_{C_s/T}^{\otimes r}\simeq\mathcal O_{C_s}
\]

for some positive integer \(r\). Below, \(r\) denotes the exact order of this normal line bundle. In particular,

\[
C_s^2=0,\qquad K_T\cdot C_s=0.
\tag{1}
\]

The second equality follows from adjunction.

Keep the full adjunction decomposition from [the rational-normalization note](kupka-rational-normalization.md):

\[
M:=g^*\mathcal O_X(A)\simeq\mathcal O_T(K_T+\Gamma),
\qquad
L\simeq\mathcal O_T(K_T+\Theta),
\tag{2}
\]

where \(\Gamma\ge0\) is the conductor plus the exceptional adjunction contribution, \(G\ge0\) is the cofactor divisor on the normalization, and

\[
\Theta=\Gamma+\rho^*G=C_s+E,\qquad E\ge0,
\qquad C_s\not\subset\operatorname{Supp}E.
\tag{3}
\]

The coefficient of the strong lift is exactly one. This remains true if the global surface returns along a weak branch: its contribution on the strong lift is then supplied by the conductor, and the distinct weak lift appears in \(E\) with coefficient at least two. Thus (3) does not assume that \(A\) is normal along \(C\).

## Surface pencil

The following elementary surface statement is the main additional input.

**Lemma.** Let \(T\) be a smooth projective rational surface and let \(C_s\subset T\) be a smooth elliptic curve whose normal line bundle has exact finite order \(r\). Then \(|rC_s|\) is a basepoint-free pencil with connected genus-one fibers, and \(rC_s\) is one of its fibers.

Since \(C_s^2=K_TC_s=0\), surface Riemann–Roch gives

\[
\chi\bigl(T,\mathcal O_T(jC_s)\bigr)=1
\qquad(j\ge0).
\tag{4}
\]

Also \(H^2(T,\mathcal O_T(jC_s))=0\). Indeed, by duality a nonzero such class would give an effective divisor linearly equivalent to \(K_T-jC_s\); adding the effective divisor \(jC_s\) would make \(K_T\) effective, contrary to \(p_g(T)=0\).

For \(1\le j<r\), the restriction \(\mathcal O_{C_s}(jC_s)\) is a nontrivial degree-zero line bundle. It therefore has no section. Inducting in

\[
0\longrightarrow\mathcal O_T((j-1)C_s)
\longrightarrow\mathcal O_T(jC_s)
\longrightarrow\mathcal O_{C_s}(jC_s)
\longrightarrow0
\tag{5}
\]

gives \(h^0(T,\mathcal O_T(jC_s))=1\). Together with (4), this gives \(h^1(T,\mathcal O_T(jC_s))=0\) for \(0\le j<r\).

At \(j=r\), the last term of (5) is trivial. The preceding \(H^1\) vanishes, so restriction is surjective and

\[
h^0(T,\mathcal O_T(rC_s))=2.
\tag{6}
\]

One section cuts out \(rC_s\). A second restricts to a nonzero constant on \(C_s\), so its zero divisor is disjoint from \(C_s\). These two sections have no common zero. They define a morphism

\[
f:T\longrightarrow\mathbf P^1.
\tag{7}
\]

Its fibers are connected. In the Stein factorization, the intermediate smooth curve has genus zero because \(H^1(T,\mathcal O_T)=0\). If the finite map of bases had degree \(s>1\), then the line bundle \(\mathcal O_T(rC_s)\) would be pulled back from \(\mathcal O_{\mathbf P^1}(s)\) and would have at least \(s+1>2\) sections, contradicting (6). A general fiber is smooth in characteristic zero and has genus one by (1) and adjunction. This proves the lemma.

The familiar Halphen-surface version appears in [Cantat–Dolgachev, Proposition 2.2 and Remark 2.3](https://arxiv.org/pdf/1106.0930), where the multiple-fiber multiplicity is identified with the order of its normal bundle. The proof here does not assume relative minimality or \(C_s\sim-K_T\), so it applies directly to the normalization resolution used in (2).

## Restricted semiampleness

The irreducible effective curve \(C_s\) is nef: its self-intersection is zero, and its intersection with every different irreducible curve is nonnegative. If \(L\not\equiv0\), then the Hodge index theorem applied to the two nef isotropic classes \(L\) and \(C_s\), together with \(L\cdot C_s=0\), gives

\[
L\equiv aC_s,\qquad a\in\mathbf Q_{>0}.
\tag{8}
\]

For example, \(a=(L\cdot H_T)/(C_s\cdot H_T)\) for any ample divisor \(H_T\), proving rationality. On a rational surface numerical equivalence of line bundles is linear equivalence: its Picard group is a torsion-free lattice and \(\operatorname{Pic}^0(T)=0\). After clearing the denominator and multiplying by \(r\), (8) therefore gives

\[
L^{\otimes b}\simeq f^*\mathcal O_{\mathbf P^1}(d)
\quad\text{for some }b,d>0.
\tag{9}
\]

In particular, \(L\) is semiample and its associated connected fibration is the pencil (7).

The previous rational-normalization note excludes \(L\equiv0\) under these foliation hypotheses. Thus a surviving rational strong-separatrix closure necessarily has the positive restriction (9). This proves semiampleness only after restriction to \(T\); no extension of the sections in (9) to \(X\) has been established.

## Vertical boundary

Intersecting (2)–(3) with \(C_s\) gives

\[
0=L\cdot C_s=(K_T+C_s+E)\cdot C_s=E\cdot C_s.
\tag{10}
\]

Since \(E\) is effective and does not contain \(C_s\), every irreducible component of \(E\) is disjoint from \(C_s\). A curve \(B\) on \(T\) is vertical for \(f\) precisely when

\[
B\cdot(rC_s)=0.
\]

Therefore \(\Theta\), \(\Gamma\), and \(\rho^*G\) are all supported on finitely many fibers. Every resolution-exceptional curve is vertical as well, even if its coefficient in \(\Gamma\) is zero: such a curve \(B\) has \(L\cdot B=0\) because \(L\) is pulled back from \(X\), and (8) implies \(C_s\cdot B=0\).

Consequently a general fiber \(F\) avoids the conductor, the exceptional locus, and the cofactor divisor. Its image in \(A\) is a smooth embedded elliptic curve contained in the smooth locus of \(A\) and the regular locus of \(\mathcal F\). Indeed, there the local cofactor is a unit and a reduced local equation \(u\) of \(A\) has \(du\ne0\), so the ambient defining form is nonzero on \(A\).

These curves cover a dense open subset of the invariant surface. Their foliation normal bundle is actually trivial, since (2) gives

\[
L|_F\simeq K_T|_F\simeq\mathcal O_F.
\tag{11}
\]

The last isomorphism uses the trivial normal line bundle of a smooth fiber and adjunction. The same calculation gives \(M|_F\simeq\mathcal O_F\).

## Returning branch

Suppose that the same global surface \(A\) also returns along the weak separatrix at \(C\). The strong and weak branches give distinct disjoint lifts \(C_s,C_w\subset T\), each isomorphic to \(C\). The weak lift is smooth, and its normal line bundle is the weak normal eigenline. Calabi–Yau curve adjunction identifies that eigenline with the inverse of the strong eigenline. Consequently

\[
N_{C_w/T}\text{ also has exact order }r,
\qquad C_w^2=0.
\tag{12}
\]

The curve \(C_w\) is vertical for \(f\) by the preceding section. In fact its fiber has support exactly \(C_w\). If the connected fiber contained another component, some such component would meet \(C_w\); intersecting the whole fiber with \(C_w\), using \(C_w^2=0\) and nonnegative intersection of different effective curves, would contradict the zero intersection of a fiber with a vertical curve.

Write this fiber as \(sC_w\). Its multiplicity equals the order of \(N_{C_w/T}\), hence \(s=r\). This is the same multiplicity calculation as in the surface-pencil lemma, or [Cantat–Dolgachev, Remark 2.3](https://arxiv.org/pdf/1106.0930).

A rational genus-one fibration over \(\mathbf C\) has at most one multiple fiber. One may first contract the vertical \((-1)\)-curves; these lie away from the two smooth fibers in question. On the relatively minimal rational surface, the canonical bundle formula has base degree

\[
-1+\sum_i\left(1-\frac1{m_i}\right),
\]

where the \(m_i>1\) are the multiple-fiber multiplicities. Two such fibers make this degree nonnegative, forcing nonnegative Kodaira dimension and contradicting rationality. The unique-multiple-fiber description is also recorded in [Cantat–Dolgachev, the discussion following Remark 2.8](https://arxiv.org/pdf/1106.0930).

Thus if \(r>1\), the two distinct fibers \(rC_s\) and \(rC_w\) are impossible. We obtain

\[
\boxed{r>1\quad\Longrightarrow\quad
A\text{ has only its strong branch along }C.}
\tag{13}
\]

In particular, \(A\) is smooth along \(C\) in this case and the conductor has no component above \(C\). The case \(r=1\) is not excluded: the two lifts would be ordinary smooth fibers. This argument uses the rational surface pencil and does not extend unchanged to an irrational ruled normalization.

## Transverse deformation obstruction

For a general fiber, identify \(F\) with its embedded image in \(X\). The ordinary normal sequence becomes

\[
0\longrightarrow N_{F/A}\simeq\mathcal O_F
\longrightarrow N_{F/X}
\longrightarrow N_{A/X}|_F\simeq\mathcal O_F
\longrightarrow0.
\tag{14}
\]

Its extension class lies in \(H^1(F,\mathcal O_F)\simeq\mathbf C\). If that class is nonzero, the connecting map

\[
H^0(F,\mathcal O_F)\longrightarrow H^1(F,\mathcal O_F)
\]

is an isomorphism. Hence

\[
h^0(F,N_{F/X})=1,
\tag{15}
\]

and every first-order embedded deformation is supplied by the existing pencil inside \(A\). In particular, no first-order normal direction out of \(A\) is obtained from the two trivial end terms alone. The nonzero extension is the familiar rank-two degree-zero indecomposable bundle on an elliptic curve, but the cohomology calculation needs no classification theorem.

Even if (14) splits, the resulting extra first-order deformation is not automatically unobstructed. Thus a covering family of null curves on this one divisor has not become a covering family on \(X\). The residual condition \(n(N_{\mathcal F})=3\) only excludes the latter.

A useful next target is therefore to control the extension (14), together with higher obstructions, using the fact that the whole surface is a strong separatrix and the foliation has nef nonabundant normal bundle. The nefness and numerical equalities used in this note do not supply that control.

## Irrational ruled alternative

There is also a short restriction not requiring rationality. Suppose \(T\) is uniruled but irrational. Its ruling extends to a morphism \(\pi:T\to B\) to a smooth curve of positive genus, after choosing a geometrically ruled minimal model. A fiber of this ruling has only rational irreducible components, so the elliptic curve \(C_s\) cannot be contained in a fiber. The finite map \(C_s\to B\) and Riemann–Hurwitz give

\[
g(B)=1,
\qquad
C_s\longrightarrow B\text{ is étale}.
\tag{16}
\]

Thus the irrational alternative is ruled over an elliptic curve, not over a curve of arbitrary genus.

If additionally \(L\equiv0\), let \(\ell\simeq\mathbf P^1\) be a general ruling fiber and let \(d=C_s\cdot\ell\) be the covering degree. Equations (2)–(3) give

\[
0=(K_T+C_s+E)\cdot\ell=-2+d+E\cdot\ell.
\]

Therefore

\[
d\in\{1,2\},\qquad E\cdot\ell=2-d.
\tag{17}
\]

In the bisection case every component of \(E\) is vertical for the ruling; in the section case its horizontal part has total degree one, counting coefficients. These are restrictions at this stage. The subsequent [ruled Kupka bisection exclusion](kupka-bisection-exclusion.md) eliminates the zero-restriction bisection by a surface contraction argument and extension of the normal Bott connection, leaving only the section case. The rational cohomology proof of (7) does not extend to \(q(T)=1\), because the \(H^1\) term in (5) can obstruct the additional section.

## Scope

The rational positive-restriction branch now has an explicit surface fibration and an explicit normal extension to study. The irrational zero-restriction branch has elliptic ruling base and covering degree at most two. Neither result bounds the punctual foliation defect \(\lambda\), handles a merely generically Kupka curve with exceptional non-Kupka points, or proves the requested Hodge bound. In particular, the local family in [Derived defect comparison](derived-defect-comparison.md) remains outside the compact everywhere-Kupka hypothesis used here.
