# Weil boundary acyclicity and collar obstruction

Batch-forty-one consequences: the [vector-zero Atiyah map](vector-zero-atiyah-residue.md) uses scalar acyclicity to exclude regular occupied vectors. The [single-collar conormal theorem](single-collar-conormal-cohomology.md) uses a degree-one compact-support class to forbid a global conormal extension from one boundary collar; under two smooth representatives it also excludes a real-analytic semipositive representative of that boundary class. A second smooth boundary class is not needed.

## Result

On the accepted canonical endpoint, let \(B\) be an integral \(\mathbb Q\)-Cartier Weil divisor whose numerical class is a nonzero isotropic boundary point of the nef Lorentz cone. Then

\[
\boxed{
H^q(Y,\mathcal O_Y(mB))=0
\quad\text{for every }m\in\mathbb Z\setminus\{0\}
\text{ and every }q.
}
\tag{1}
\]

These are the actual divisorial sheaves, including every non-Cartier residue modulo the Cartier index. Nonquotient isolated canonical singularities are allowed.

The decisive step is negative first-cohomology vanishing for a reflexive rank-two extension. The required equality theorem already applies to projective klt varieties; no extension of a smooth theorem to a stack is assumed. Local Cohen–Macaulayness makes the extension locally split, so its second \(\mathbb Q\)-Chern class really is zero. Euler periodicity and duality then give (1), with the singular Riemann–Roch correction retained.

Consequently, under the original two-boundary smooth-collar hypothesis, their common projective tangent line cannot extend to a global saturated rank-one reflexive subsheaf of \(T_Y\) on the full active overlap. This removes the boundary determinant exception from the [compact-support obstruction](collar-excision-and-determinant-cohomology.md). It does not construct the smooth collars or a global extension.

The following is a new batch-forty deduction with a complete argument, pending independent review.

## Endpoint input

Let \(g:X\to Y\) be the accepted smooth projective crepant model. The threefold \(Y\) is normal, projective, \(\mathbb Q\)-factorial and canonical, with \(K_Y\sim0\). Thus it is klt, Gorenstein and Cohen–Macaulay. The accepted [augmented-irregularity analysis](canonical-augmented-irregularity.md) supplies

\[
q(Y)=0,
\qquad
\pi_1(Y_{\mathrm{reg}})\text{ is finite}.
\tag{2}
\]

No bound on the order of this group is used.

For the boundary divisor \(B\), the accepted cone geometry gives

\[
B\text{ nef},
\qquad
\nu(B)=1,
\qquad
H^0(Y,\mathcal O_Y(mB))=0\quad(m>0).
\tag{3}
\]

For every irreducible curve \(C\subset Y_{\mathrm{sing}}\), it also gives

\[
B\cdot C=0.
\tag{4}
\]

Choose \(r>0\) with \(A=rB\) Cartier. On \(X\),

\[
(g^*A)^3=0,
\qquad
c_2(X)g^*A=0.
\tag{5}
\]

The accepted scalar theorem for an interior ray is not used to prove (1). It is used only in the final comparison with the previously narrowed collar determinant.

## Local duality for a divisorial sheaf

Every sheaf \(\mathcal O_Y(sB)\), for \(s\in\mathbb Z\), is maximal Cohen–Macaulay. Here is the local reason, including at a nonquotient isolated point.

Near a point, choose an index \(r_0\) and a local trivialization of \(\mathcal O_Y(r_0B)\). The associated normalized cyclic index cover is finite and quasi-étale. Its direct image is

\[
\bigoplus_{j=0}^{r_0-1}\mathcal O_Y(-jB)
\tag{6}
\]

on that neighborhood. The cover is klt and hence Cohen–Macaulay. A finite Cohen–Macaulay algebra of the same dimension is a maximal Cohen–Macaulay module over the base local ring. Each direct summand in (6) is therefore maximal Cohen–Macaulay. Twisting locally by an invertible index multiple covers every integer \(s\).

The base local ring is Gorenstein. Local duality for a maximal Cohen–Macaulay module therefore gives

\[
\mathcal E xt^j_Y(\mathcal O_Y(sB),\mathcal O_Y)=0
\quad(j>0),
\qquad
\mathcal H om_Y(\mathcal O_Y(sB),\mathcal O_Y)
=\mathcal O_Y(-sB).
\tag{7}
\]

Two consequences will be used. First, the local-to-global Ext sequence gives

\[
\operatorname{Ext}^1_Y(\mathcal O_Y(B),\mathcal O_Y)
\simeq H^1(Y,\mathcal O_Y(-B)).
\tag{8}
\]

Every such extension is locally split as a sequence of coherent sheaves, although \(\mathcal O_Y(B)\) need not be locally free. Second, Serre duality and (7) give genuine cohomological duality for the actual Weil twists:

\[
H^q(Y,\mathcal O_Y(sB))^*
\simeq H^{3-q}(Y,\mathcal O_Y(-sB)).
\tag{9}
\]

In particular, \(\chi(-sB)=-\chi(sB)\). This is not an application of line-bundle duality to a sheaf of unverified depth.

## Negative first cohomology

We prove

\[
H^1(Y,\mathcal O_Y(-mB))=0
\quad(m>0).
\tag{10}
\]

Replacing \(B\) by \(mB\) preserves all assumptions needed for this step, so it suffices to take \(m=1\). If the group were nonzero, (8) would give a nonsplit extension

\[
0\longrightarrow\mathcal O_Y
\longrightarrow\mathscr E
\overset{p}{\longrightarrow}\mathcal O_Y(B)
\longrightarrow0.
\tag{11}
\]

The local splitting from (7) shows that \(\mathscr E\) is reflexive and maximal Cohen–Macaulay.

### Positivity and the second Chern class

The sheaf \(\mathscr E\) is generically nef for every ample polarization. A sufficiently general complete-intersection curve avoids \(Y_{\mathrm{sing}}\), and the restriction of (11) is an extension of a nef line bundle by the trivial line bundle. It is nef: after any finite pullback to a smooth complete curve, a quotient line bundle either receives a nonzero map from \(\mathcal O\), or factors through the pulled-back \(\mathcal O(B)\). In either case its degree is nonnegative.

The determinant is the nef \(\mathbb Q\)-line bundle \(\mathcal O_Y(B)\). The local splitting is also what justifies

\[
\widehat c_2(\mathscr E)=0
\quad\text{numerically},
\qquad
c_1(\mathscr E)^2=B^2=0.
\tag{12}
\]

To compute the first equality, remove a subset of codimension at least three so that the remaining klt space has quotient charts. The rank-one divisorial sheaf is a line bundle on these charts. Reflexive pullback of (11) is exact there because (11) is locally split already on the base. The Whitney formula for this sequence of chart bundles gives \(\widehat c_2=0\). Cutting by a general ample surface computes every intersection \(\widehat c_2(\mathscr E)H\), and avoids the removed subset. Thus no isolated-point correction to an ordinary Riemann–Roch formula is being confused with this second \(\mathbb Q\)-Chern calculation.

### The singular equality theorem

Apply [Iwai–Matsumura–Müller, Theorem 3.7, pp. 18–20](https://arxiv.org/pdf/2404.07568v4), directly to the reflexive sheaf \(\mathscr E\) on the projective klt variety \(Y\). Its assumptions are generic nefness, nef \(\mathbb Q\)-line determinant and \(c_1^2H=0\). By (12), equality holds in its \(\widehat c_2H\) inequality. For an ample \(H\) and small positive rational \(\varepsilon\), the Harder–Narasimhan pieces for

\[
\alpha_\varepsilon=(B+\varepsilon H)H
\tag{13}
\]

are reflexive, numerically projectively flat, have \(\mathbb Q\)-line determinants, and have first Chern classes rationally proportional to \(B\). The filtration is locally analytically split. In rank two there are only two cases.

### One graded piece

Suppose \(\mathscr E\) is \(\alpha_\varepsilon\)-semistable. To make the projective-flatness criterion use a single ample divisor, put

\[
K=H+\frac{1}{2\varepsilon}B.
\]

It is ample, and \(B^2=0\) gives \(\varepsilon K^2=\alpha_\varepsilon\) numerically. Thus \(\mathscr E\) is slope-semistable for \(K\), with vanishing \(\mathbb Q\)-Bogomolov discriminant against \(K\). The singular projective-flatness criterion, [Greb–Kebekus–Peternell, Proposition 1.6](https://arxiv.org/pdf/2006.08769), shows that \(\mathscr E|_{Y_{\mathrm{reg}}}\) is locally free and projectively flat.

By (2), a finite étale cover of \(Y_{\mathrm{reg}}\) kills its projective monodromy. Normalize \(Y\) in this cover to obtain a finite quasi-étale map \(\pi:Y'\to Y\). On the preimage of \(Y_{\mathrm{reg}}\), the pulled-back projective bundle is trivial, so the pulled-back rank-two bundle is \(M\oplus M\) for a line bundle \(M\). The two summands extend as rank-one reflexive sheaves, and reflexivity gives

\[
\pi^{[*]}\mathscr E\simeq\mathscr M\oplus\mathscr M,
\qquad
\mathscr M^{[2]}\simeq\pi^{[*]}\mathcal O_Y(B).
\tag{14}
\]

The extension of the summands is also the elementary direct-summand argument in GKP, Proposition 3.11: pushforward from the big smooth open is coherent because the direct sum is the restriction of a coherent reflexive sheaf.

The injection in (11), restricted to this open and pulled back, has a nonzero component in \(M\). It extends to a nonzero section of \(\mathscr M\). Its square gives a section of \(\pi^{[*]}\mathcal O_Y(B)\), and a further index power gives a section of \(\pi^*\mathcal O_Y(rB)\). Taking the norm to \(Y\) yields a nonzero section of a positive multiple of \(B\). This contradicts (3). No assertion that \(\pi\) trivializes \(B\) is used.

### Two graded pieces

Otherwise the equality filtration is an exact sequence

\[
0\longrightarrow\mathscr P\longrightarrow\mathscr E
\longrightarrow\mathscr Q\longrightarrow0,
\tag{15}
\]

where \(\mathscr P,\mathscr Q\) are rank-one reflexive \(\mathbb Q\)-line sheaves and

\[
c_1(\mathscr P)=aB,
\qquad
c_1(\mathscr Q)=(1-a)B,
\qquad
a\in\mathbb Q.
\tag{16}
\]

Strict decrease of the two slopes in (13) gives \(a>1/2\). Generic nefness of the quotient \(\mathscr Q\) gives \(a\le1\), by intersecting (16) with \(H^2\).

The composite \(\mathscr P\to\mathscr E\overset{p}{\to}\mathcal O_Y(B)\) is nonzero. If it were zero, \(\mathscr P\) would map nontrivially to \(\mathcal O_Y\); this is impossible because \(aB\cdot H^2>0\). The composite therefore has an effective Weil zero divisor \(F\) with

\[
[F]=(1-a)[B].
\tag{17}
\]

If \(a<1\), clearing the Cartier indices and numerical proportionality in (17) gives a numerically trivial Cartier difference. Since \(q(Y)=0\), a numerically trivial Cartier line bundle is torsion. Clearing this torsion gives an effective divisor linearly equivalent to a positive multiple of \(B\), contradicting (3).

If \(a=1\), then \(F\cdot H^2=0\), so \(F=0\). A morphism between rank-one reflexive sheaves which is an isomorphism in codimension one is an isomorphism. Thus \(\mathscr P\to\mathcal O_Y(B)\) is an isomorphism and splits (11), again a contradiction.

Both cases are impossible, proving (10). This proof extends the rank-two mechanism of [negative twist and Bott obstruction](nef-extension-bott.md) to the actual Weil sheaf. The new points are the local Ext calculation, the \(\mathbb Q\)-Chern equality, and use of the equality theorem in its stated klt scope.

## Euler periodicity with the correction retained

Let \(\tau_Y\) denote the Baum–Fulton–MacPherson Riemann–Roch transformation into rational Chow groups. For \(s\in\{0,\ldots,r-1\}\), define

\[
R_s
=\tau_Y(\mathcal O_Y(sB))
-e^{(s/r)c_1(A)}\tau_Y(\mathcal O_Y).
\tag{18}
\]

The two terms agree on \(Y_{\mathrm{reg}}\), where \(\mathcal O_Y(sB)\) is a line bundle with rational first Chern class \((s/r)c_1(A)\). Chow localization therefore represents \(R_s\) by a class supported on \(Y_{\mathrm{sing}}\), of dimension at most one. Write its dimension-one and dimension-zero parts as \(R_{s,1}\) and \(R_{s,0}\). The latter part is retained without any local quotient assumption.

Since \(\mathcal O_Y(sB+kA)=\mathcal O_Y(sB)\otimes\mathcal O_Y(kA)\), the module property of \(\tau_Y\) gives, for every integer \(k\),

\[
\chi(Y,\mathcal O_Y(sB+kA))
=P(k+s/r)+\deg R_{s,0}+kA\cdot R_{s,1},
\tag{19}
\]

where

\[
P(t)=\deg\bigl(e^{t c_1(A)}\tau_Y(\mathcal O_Y)\bigr).
\]

The polynomial \(P\) is identically zero. For every integer \(k\), rational singularities and the projection formula identify \(P(k)=\chi(Y,\mathcal O_Y(kA))\) with \(\chi(X,\mathcal O_X(kg^*A))\). Smooth Calabi–Yau Riemann–Roch and (5) make all these values zero. A polynomial vanishing at every integer is zero.

Equation (4) makes \(A\cdot R_{s,1}=0\). Hence (19) proves the periodicity

\[
\chi(Y,\mathcal O_Y((s+kr)B))=\deg R_{s,0}.
\tag{20}
\]

This uses the same accepted localization mechanism as [Weil positive-ray periodicity](weil-null-twist-periodicity.md), now with a boundary Cartier index multiple. In particular, one has not replaced the actual Euler characteristic by its smooth rational polynomial.

## Full scalar vanishing

For \(m>0\), (3) gives \(H^0(mB)=0\). Nefness and positive numerical dimension give \(H^0(-mB)=0\). By (9) and (10),

\[
H^2(mB)=H^1(-mB)^*=0,
\qquad
H^3(mB)=H^0(-mB)^*=0.
\]

Consequently

\[
\chi(mB)=-h^1(mB)\le0.
\tag{21}
\]

Choose \(N\) large enough that \(Nr-m>0\). Periodicity and odd duality give

\[
-\chi(mB)=\chi(-mB)=\chi((Nr-m)B)\le0.
\tag{22}
\]

Thus \(\chi(mB)=0\), and (21) gives \(H^1(mB)=0\). Duality now gives the remaining negative-power vanishings. This proves (1).

The inequality in (21) is essential. Periodicity and odd duality alone would allow nonzero opposite residues. Negative first-cohomology vanishing is the new input that forces every residue to vanish.

## Consequence for the collar line

Retain the explicit assumptions of [collar excision and determinant cohomology](collar-excision-and-determinant-cohomology.md): two distinct rational boundary classes each supply the required smooth representatives, and their common projective tangent line is assumed to extend to a global saturated rank-one reflexive \(\mathscr G\subset T_Y\) on every component of the active overlap.

The accepted compact-support construction gives

\[
H^2(Y,\mathscr G)\ne0,
\qquad
c_1(\mathscr G)D^2=0.
\tag{23}
\]

The accepted null determinant analysis writes \(\mathscr G=\mathcal O_Y(-B)\) with \([B]\) nonzero in the future nef cone. Interior determinants were already excluded by positive-ray scalar acyclicity. If \([B]\) is boundary, (1) gives \(H^2(Y,\mathscr G)=0\), contradicting (23). Therefore the assumed global extension cannot exist on any of these canonical endpoints, including the non-Cartier and nonquotient cases.

Using the accepted [analytic-kernel extension criterion](collar-extension-and-analytic-metric-obstruction.md), this has a further conditional consequence: under the same two-boundary smooth-representative hypothesis, no interior cone class on \(X\) has a real-analytic semipositive representative. Such a representative would extend the common line and hence contradict (23) and (1).

The singular determinant loophole in this conditional collar argument is closed. The existence of the original smooth representatives and a mechanism forcing global extension remain open. No radical-rank bound or unconditional exclusion of the canonical endpoint follows here.
