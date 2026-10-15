# Bounded compatible volume gives bounded K3 gluing

Date: 2026-10-16. Batch 34 root argument, awaiting independent review. This note isolates a bounded-volume alternative to proving an absolute bound on the marked gluing matrix. Its hypotheses concern actual compatible ample line bundles on the two blocks. The numerical bounded-volume model in [the higher-rank note](k3-higher-rank-bounded-volume-model.md) does not by itself supply those line bundles.

## Criterion

Fix positive integers \(N\) and a real number \(V>0\). Consider projective simple-normal-crossing threefolds

\[
Z=X_1\cup_S X_2,
\qquad S\subset X_i\text{ smooth},
\qquad K_{X_i}+S\sim0,
\tag{1}
\]

where the \(X_i\) are smooth projective threefolds, the identified divisor \(S\) is a K3 surface, and \(\omega_Z\simeq\mathcal O_Z\). Suppose there are ample rational divisor classes \(L_i\) such that

\[
NL_i\text{ are Cartier},\qquad
\mathcal O_{X_1}(NL_1)|_S\simeq
\mathcal O_{X_2}(NL_2)|_S,\qquad
L_1^3+L_2^3\le V.
\tag{2}
\]

Then the underlying central threefolds \(Z\) form a bounded algebraic family. If also \(H^2(Z,\mathcal O_Z)=0\), all their sufficiently small smooth projective smoothings have finitely many deformation classes.

The normal-matching condition needed for a semistable smoothing is not used to prove boundedness. It may be imposed afterwards. There is no assertion that every larger-center gluing admits the polarizations in (2).

## Uniform generation on each block

The primary input is [Fujino, effective base point free theorem, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/effective6.pdf). For a projective log canonical pair of fixed dimension, a nef Cartier line bundle has a uniformly base-point-free multiple when its difference from the log canonical class is nef and log big. Apply this with the pair \((X_i,S)\), Cartier ample bundle

\[
A_i=NL_i,
\]

and parameter \(a=1\). Since \(K_{X_i}+S\sim0\), all log-bigness conditions follow from ampleness. There is one positive integer \(m\), depending only on dimension three, such that \(|mA_i|\) is base point free on every block.

The bundles \(A_i\), with the chosen restriction isomorphism, glue to a line bundle \(A\) on \(Z\). It is ample because its restriction to every irreducible component is ample. Its top intersection is

\[
A^3=A_1^3+A_2^3
=N^3(L_1^3+L_2^3)\le N^3V.
\tag{3}
\]

It is a positive integer. Hence only finitely many values of \(A^3\) occur.

The linear systems on the blocks extend to the union. Indeed, for every integer \(q\ge1\), the sequence

\[
0\longrightarrow\mathcal O_{X_i}(qA_i-S)
\longrightarrow\mathcal O_{X_i}(qA_i)
\longrightarrow\mathcal O_S(qA_i|_S)
\longrightarrow0
\tag{4}
\]

has

\[
H^1(X_i,qA_i-S)=H^1(X_i,K_{X_i}+qA_i)=0
\tag{5}
\]

by Kodaira vanishing. Thus both restriction maps to \(S\) are onto. Any section on one block has a compatible section on the other, so

\[
H^0(Z,qA)\longrightarrow H^0(X_i,qA_i)
\quad\text{is onto}.
\tag{6}
\]

In particular \(|mA|\) is base point free on \(Z\).

## Apply stable-pair boundedness

Choose a general divisor \(H\in|mA|\). By (6), its restrictions to both blocks are general in the corresponding free systems. Bertini therefore makes each restriction smooth and transverse to \(S\); their common restriction to \(S\) is general as well. The normalization criterion for semi-log-canonicity gives that

\[
(Z,\varepsilon H)\text{ is semi-log-canonical},
\qquad \varepsilon=\frac1{2m}.
\tag{7}
\]

Equivalently, its normalized pairs are \((X_i,S+\varepsilon H|_{X_i})\), which have simple-normal-crossing boundary and coefficients at most one. Since \(K_Z\sim0\),

\[
K_Z+\varepsilon H\sim_{\mathbf Q}\tfrac12 A,
\qquad
(K_Z+\varepsilon H)^3=\tfrac18 A^3.
\tag{8}
\]

The log canonical class is ample, the coefficient set is the singleton \(\{\varepsilon\}\), and its volume belongs to a finite set by (3). The fixed-volume boundedness theorem for semi-log-canonical stable pairs, [Hacon–McKernan–Xu, Theorem 1.1](https://mathweb.ucsd.edu/~jmckerna/Papers/moduli.pdf), applies to each value. Their finite union is bounded. Forgetting the marked divisor proves boundedness of the underlying \(Z\).

This use of the theorem is on the actual glued threefold. It does not infer boundedness of gluing maps merely from boundedness of the unpolarized individual blocks. The compatible ample bundles and the surjectivity (6) supply the missing global polarization.

## Passage to smoothing

For clarity, use the ample Cartier bundle \(\mathcal O_Z(H)=\mathcal O_Z(mA)\), rather than trying to choose roots in a bounded family. In the bounded stable-pair family, stratify the base so that this marked Cartier bundle extends relatively; its powers have finitely many Hilbert polynomials and a common sufficiently large power is relatively very ample. Thus the central objects admit bounded projective embeddings carrying this polarization.

When \(H^2(Z,\mathcal O_Z)=0\), a line bundle on \(Z\) extends over every sufficiently small deformation after the usual local base change: the obstruction to lifting it over a square-zero extension lies in that group. Relative Picard representability and smoothness algebraize the extension locally. Ampleness persists after shrinking. The Hilbert polynomial is constant in the resulting polarized flat family.

There are finitely many central Hilbert polynomials and one sufficiently large embedding multiple for their bounded families. The corresponding projective Hilbert schemes have finite type. Their smooth loci therefore have finitely many connected components, each giving a smooth deformation class. This proves the stated finiteness of small smooth projective smoothings.

In the Fano-derived two-block setting, the vanishing assumption follows from

\[
0\longrightarrow\mathcal O_Z
\longrightarrow\mathcal O_{X_1}\oplus\mathcal O_{X_2}
\longrightarrow\mathcal O_S\longrightarrow0,
\tag{9}
\]

because \(H^1(S,\mathcal O_S)=0\) and \(H^2(X_i,\mathcal O_{X_i})=0\). The criterion does not require every smoothing to retain the individual block divisors.

## Use in the higher-rank problem

The formal higher-rank example has bounded lifted cubic despite unbounded marked gluing data. That invalidates a proposed numerical implication to cubic divergence. It does not invalidate the criterion above or produce infinitely many deformation classes.

A useful division of the actual problem is therefore:

* If the lifted cubic stays bounded, construct compatible ample classes on both blocks with a common Cartier denominator and bounded cubes, then apply this criterion.
* If the lifted cubic diverges, use the anticanonical section filtration to force pseudoeffectivity of the negative normal class, and pursue the geometric contraction argument.

Neither step may replace an actual polarization by a purely numerical cone vector. The passage from one bounded lifted cubic to the two compatible ample bundles in (2) is a separate geometric calculation. In the many-plus-one format, a small fixed anticanonical correction on the first block and a uniform ample blowup class on the single-center block are candidates for that calculation; this note does not assume it has already been completed.
