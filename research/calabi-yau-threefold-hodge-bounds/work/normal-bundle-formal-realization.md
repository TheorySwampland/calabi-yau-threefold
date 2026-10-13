# Formal realization from the normal bundle

Date: 2026-10-14.

Status: derived sufficient criterion, pending review. The main criterion establishes extension through every infinitesimal neighborhood and a section cutting out the original subvariety in the formal completion. A separate final criterion constructs a global defining section when an ample extension bundle is already given. Neither criterion constructs that global bundle.

## Setup

Let \(i:X\hookrightarrow Y\) be a closed embedding of smooth complex varieties, with \(X\) projective. Write

\[
I=I_{X/Y},\qquad N=N_{X/Y},\qquad r=\operatorname{rank}N,
\qquad X_k=V(I^{k+1}),\qquad X_0=X.
\]

Because the embedding is regular,

\[
I^m/I^{m+1}\simeq\operatorname{Sym}^mN^*.
\]

The square-zero thickening \(X_{m-1}\hookrightarrow X_m\) consequently has ideal \(J_m=\operatorname{Sym}^mN^*\), supported on \(X\).

A formal realization means a locally free sheaf \(\widehat E\) of rank \(r\) on \(\widehat Y_X\), an identification \(\widehat E|_X\simeq N\), and a section \(\widehat s\) whose zero subscheme is \(X\), inducing the identity on the normal bundle. Equivalently, the dual section generates the completed ideal \(\widehat I\) and induces the prescribed isomorphism \(N^*\simeq I/I^2\).

## Formal criterion

**Proposition.** Assume

\[
\tag{B_m}
H^2\!\left(X,\operatorname{End}(N)\otimes\operatorname{Sym}^mN^*\right)=0
\qquad(m\ge1),
\]

and

\[
\tag{S_m}
H^1\!\left(X,N\otimes\operatorname{Sym}^mN^*\right)=0
\qquad(m\ge2).
\]

Then \(X\hookrightarrow Y\) has a formal realization.

**Proof: bundle extension.** Suppose \(E_{m-1}\) is a vector bundle on \(X_{m-1}\), identified with \(N\) on \(X\). Its obstruction to extension to \(X_m\) lies in

\[
\begin{aligned}
\operatorname{Ext}^2_{X_{m-1}}
\left(E_{m-1},E_{m-1}\otimes J_m\right)
&=H^2\!\left(X,\operatorname{End}(N)\otimes\operatorname{Sym}^mN^*\right).
\end{aligned}
\]

The obstruction vanishes if and only if a lift exists. When it vanishes, the set of lifts with fixed restriction is a torsor under the corresponding \(H^1\), with automorphisms inducing the identity on the restriction given by the corresponding \(H^0\). These are the usual square-zero deformation groups; see [Stacks, Lemma 91.5.7](https://stacks.math.columbia.edu/tag/08LN) and [Section 91.5](https://stacks.math.columbia.edu/tag/08LG). Local freeness follows from the flat lift and the local criterion for flatness, or directly by lifting transition matrices.

Starting with \(E_0=N\), condition \((B_m)\) therefore constructs compatible bundles \(E_m\) at every order.

**Proof: initial section.** The first extension has a canonical exact sequence

\[
0\longrightarrow N\otimes N^*\longrightarrow E_1\longrightarrow N\longrightarrow0.
\]

Under the chosen identification \(E_1|_X=N\), the identity endomorphism of \(N\) defines a section

\[
s_1\in H^0(X_1,E_1)
\]

through the left injection. This section vanishes on \(X\), and its dual map \(E_1^*\to I/I^2\) induces the identity \(N^*\to N^*\). Thus there is no additional \(H^1\) condition at order one.

**Proof: section extension.** For \(m\ge2\), a chosen bundle extension gives

\[
0\longrightarrow N\otimes\operatorname{Sym}^mN^*
\longrightarrow E_m\longrightarrow E_{m-1}\longrightarrow0.
\]

The obstruction to lifting a specified \(s_{m-1}\in H^0(X_{m-1},E_{m-1})\) is its connecting class in

\[
H^1\!\left(X,N\otimes\operatorname{Sym}^mN^*\right).
\]

Condition \((S_m)\) makes the restriction on sections surjective, giving a compatible \(s_m\). Once \(E_m\) is fixed, its section lifts form a torsor under \(H^0(X,N\otimes\operatorname{Sym}^mN^*)\). For a general normal bundle, this section obstruction depends on the chosen bundle extension; its ambient group is not an independent necessary condition that must vanish identically.

**Proof: formal zero subscheme.** The inverse limit of the compatible locally free sheaves is locally free on \(\widehat Y_X\). This can be checked on affine opens of \(X\), where compatible bases lift inductively across the square-zero thickenings. The sections give \(\widehat s\), and its first-order term is the identity.

The image of \(\widehat E^*\to\widehat I\) therefore generates \(\widehat I/\widehat I^2\). Formal Nakayama gives a surjection onto \(\widehat I\). More explicitly, locally choose regular generators \(t_1,\ldots,t_r\) for \(I\). The components \(f_1,\ldots,f_r\) of \(\widehat s\) satisfy \(f=At\), where \(A\bmod I\) is invertible. The matrix \(A\) is invertible in the completed ring, so the \(f_j\) are another regular generating sequence. Thus \(Z(\widehat s)=X\), with the claimed normal identification.

At finite order, \(s_m\) also has zero subscheme \(X\subset X_m\); it is generally not a regular section on the nonreduced scheme \(X_m\). Regularity here is asserted in the formal ambient completion. \(\square\)

## First obstruction

Let

\[
\eta\in\operatorname{Ext}^1_X(\Omega_X,N^*)
\]

be the class of the conormal sequence

\[
0\longrightarrow N^*\longrightarrow\Omega_Y|_X\longrightarrow\Omega_X\longrightarrow0.
\]

For any vector bundle \(V\) on \(X\), the exact obstruction to extension to \(X_1\) is

\[
\tag{A}
\alpha_V=(\operatorname{id}_V\otimes\eta)\circ\operatorname{At}(V)
\in\operatorname{Ext}^2_X(V,V\otimes N^*).
\]

This is [Arinkin–Căldăraru, Proposition 2.6 and Proposition 2.10](https://arxiv.org/pdf/1007.1671), in the arXiv version, printed pages 15 and 18. In particular, \(N\) extends to \(X_1\) exactly when \(\alpha_N=0\). The equivalent obstruction for \(N^*\) lies in the smaller summand

\[
H^2(X,N\otimes\Lambda^2N^*)
\subset H^2(X,N\otimes N^*\otimes N^*),
\]

by their Proposition 2.14, printed page 19.

Splitting the conormal sequence means \(\eta=0\), which suffices for first-order bundle extension but is stronger than \(\alpha_N=0\). These conditions must not be identified. For example, for a smooth quintic \(X\subset\mathbf P^4\), the normal bundle \(O_X(5)\) extends globally. Nevertheless the tangent sequence does not split: a splitting would give a nonzero map \(O_X(5)\to T_{\mathbf P^4}|_X\), whereas the Euler sequence twisted by \(-5\), together with \(H^1(X,O_X(-5))=0\), gives

\[
H^0(X,T_{\mathbf P^4}|_X(-5))=0.
\]

Thus even a global regular zero-locus realization does not require a first-order retraction onto \(X\) or a splitting of the normal sequence.

## Split normal bundle on a Calabi–Yau threefold

**Corollary.** Suppose \(X\) is a smooth projective threefold with

\[
K_X\simeq O_X,\qquad H^1(X,O_X)=H^2(X,O_X)=0,
\]

and

\[
N\simeq\bigoplus_{j=1}^r L^{a_j},\qquad L\text{ ample},\quad a_j>0.
\]

Then every smooth ambient embedding with this normal bundle has a formal realization.

**Proof.** For every integer \(b\),

\[
\tag{V}
H^1(X,L^b)=H^2(X,L^b)=0.
\]

For \(b>0\), this is Kodaira vanishing using \(K_X=O_X\). For \(b<0\), Serre duality reduces both groups to the positive case. For \(b=0\), it is the stated Calabi–Yau hypothesis.

Writing \(u=(u_1,\ldots,u_r)\) with \(u_j\ge0\) and \(\sum_j u_j=m\), the summands of the bundle-obstruction sheaf have the form

\[
L^{a_i-a_j-\sum_\ell u_\ell a_\ell},
\]

and those of the section-obstruction sheaf have the form

\[
L^{a_i-\sum_\ell u_\ell a_\ell}.
\]

All exponents are integers, so \((V)\) proves every \((B_m)\) and \((S_m)\). It also kills the \(H^1\) group governing the choices of bundle extension, so the bundle extends uniquely up to isomorphism at each order with a fixed preceding restriction. This does not assert uniqueness of the section. \(\square\)

The splitting into powers of a common \(L\) is the precise sufficient assumption. It follows from a splitting into ample line bundles when \(\operatorname{Pic}(X)=\mathbf Z[L]\). The numerical condition \(\rho(X)=1\), by itself, does not identify possible numerically trivial factors with \(O_X\); the proof does not silently discard such factors.

## What ampleness alone gives

Suppose \(N\) is ample on a smooth projective Calabi–Yau threefold, without any splitting assumption. Serre duality and the trace pairing \(\operatorname{End}(N)^*\simeq\operatorname{End}(N)\) give

\[
\begin{aligned}
H^2(X,\operatorname{End}(N)\otimes\operatorname{Sym}^mN^*)^*
&\simeq H^1(X,\operatorname{End}(N)\otimes\operatorname{Sym}^mN),\\
H^1(X,N\otimes\operatorname{Sym}^mN^*)^*
&\simeq H^2(X,N^*\otimes\operatorname{Sym}^mN).
\end{aligned}
\]

Both groups on the right vanish for \(m\gg0\): [Hartshorne, *Ample vector bundles*, Proposition 3.3](https://www.numdam.org/item/10.1007/BF02684806.pdf), printed pages 70–71, gives eventual higher-cohomology vanishing for \(F\otimes\operatorname{Sym}^mN\) with \(F\) fixed and \(X\) proper. Equivalently, use Serre vanishing for \(O_{\mathbf P_X(N)}(1)\), the projective-bundle formula, and the two fixed sheaves \(F=\operatorname{End}(N)\) and \(F=N^*\).

Consequently there is an integer \(m_0=m_0(X,N)\) such that a compatible bundle and first-jet-normalized section already constructed through \(X_{m_0-1}\) extend through every higher neighborhood. For a fixed embedding, all possible cohomological obstructions occur at finitely many low orders. Ampleness alone does not annihilate these low-order classes, and this argument gives no uniform \(m_0\) across all \(X,N\).

## Global section after an ample extension

There is a separate sufficient condition for the section step once the normal bundle has already extended globally.

**Proposition.** Let \(Y\) be smooth, irreducible, and projective, and let \(X\subset Y\) be nonempty, connected, smooth, and of positive dimension. Suppose there is an ample vector bundle \(E\) on \(Y\), of rank \(r=\operatorname{codim}_Y X\), with a specified identification \(E|_X\simeq N_{X/Y}\). If

\[
H^1(Y,I_X^2\otimes E)=0,
\]

then there is a section \(s\in H^0(Y,E)\) with \(Z(s)=X\) scheme-theoretically, and \(s\) is regular.

**Proof.** The exact sequence

\[
0\longrightarrow I_X^2\otimes E
\longrightarrow I_X\otimes E
\longrightarrow N^*\otimes N
\longrightarrow0
\]

makes the map on global sections onto. Lift the identity endomorphism of \(N\) to

\[
s\in H^0(Y,I_X\otimes E)\subset H^0(Y,E).
\]

The normal derivative of \(s\) along \(X\) is the identity. Nakayama's lemma therefore shows that its components generate \(I_X\) on a neighborhood of every point of \(X\). Consequently \(Z(s)\) agrees scheme-theoretically with \(X\) on an open neighborhood, so \(X\) is open and closed in \(Z(s)\).

The zero scheme of a section of an ample rank-\(r\) bundle on an irreducible projective variety is connected when \(\dim Y>r\), by [Fulton–Lazarsfeld, *On the connectedness of degeneracy loci and special divisors*, Theorem 1.1(b)](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6296-11511_2006_Article_BF02392466.pdf). Apply it to the map \(O_Y\to E\). It excludes any remaining component of \(Z(s)\) disjoint from \(X\). Thus \(Z(s)=X\); its smooth codimension-\(r\) ideal is generated by the \(r\) components of \(s\), so the section is regular. \(\square\)

This criterion does not construct the ample extension \(E\). It isolates a genuine sufficient cohomology condition for the remaining global section problem, without assuming the desired defining section.

## Algebraization limit

The infinitesimal obstruction-group criterion concerns \(\widehat Y_X\). By itself, it does not produce a vector bundle on an algebraic neighborhood of \(X\), a section on such a neighborhood, a bundle on all of \(Y\), or an ample extension on \(Y\). These are additional requirements, even after all its displayed obstruction groups vanish. The separate global-section proposition explicitly assumes an ample extension bundle. The formal criterion therefore cannot by itself place an arbitrary polarized Calabi–Yau threefold in the previously studied class of regular zero loci of ample bundles on smooth Fano varieties.

The complementary issue is treated in [Formal root algebraization obstruction](formal-root-algebraization-obstruction.md). That note gives a strict Calabi–Yau counterexample to unrestricted formal-bundle algebraization and a concrete sufficient effective-Lefschetz hypothesis. Combined with the formal criterion above, effective Lefschetz gives a bundle and regular defining section on a Zariski neighborhood of \(X\); it does not by itself give an ample bundle on all of \(Y\). No assertion from the companion is needed for the formal criterion.
