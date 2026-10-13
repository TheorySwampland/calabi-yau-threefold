# Rank-two defect-symbol exclusion

Date: 2026-10-13. Status: a complete argument excluding the remaining generic rank-two symbol when second-jet evaluation has rank nine everywhere, subject to the research unit's usual separate review. The result uses the nowhere-zero symbol, integral slopes, and the top Chern class of a symmetric-square bundle. It does not establish second-jet spanning or bounded primitive degree.

## Result

Retain the assumptions of [primitive-second-jet-defect.md](primitive-second-jet-defect.md): \(X\) is a smooth strict projective Calabi–Yau threefold,

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12,
\qquad d=H^3>48.
\]

Suppose the evaluation \(j^2:H^0(X,H)\otimes\mathcal O_X\to J^2(H)\) has rank nine at every point. The preceding note gives a nowhere-zero section

\[
\sigma\in H^0\bigl(X,\operatorname{Sym}^2T_X\otimes A\bigr),
\qquad A\equiv aH,
\qquad a\in\{1,2\}.
\]

Its rank-one possibility and its rank-two possibility with saturated image determinant \(-aH\) are already excluded there. The remaining rank-two case has

\[
a=2,\qquad \det F\equiv-H,
\]

where \(F\subset T_X\) is the saturated rank-two image of the tensor. This case is also impossible. Therefore

\[
\boxed{\text{Everywhere-rank-nine evaluation forces }
a\in\{1,2\}\text{ and generic symbol rank three.}}
\tag{1}
\]

The determinant divisor of the symbol consequently has numerical class \(3H\) or \(6H\). There is no remaining constant-evaluation-rank branch with generic symbol rank two.

## Local freeness from the nonvanishing tensor

First consider any nowhere-zero symmetric tensor whose generic image has rank two, and let \(F\subset T_X\) be its saturated image. This \(F\) is reflexive: it is the kernel of a map from the vector bundle \(T_X\) to a torsion-free quotient.

At a point \(x\in X\), locally trivialize \(A\). Since \(\sigma_x\ne0\), contraction with a suitable local covector produces a section \(v\in F\) whose image in the fiber of \(T_X\) is nonzero. Shrinking the neighborhood, choose a local covector \(\lambda\) with \(\lambda(v)=1\). Its restriction splits \(F\):

\[
F=\mathcal O_Xv\oplus\ker(\lambda|_F).
\]

The second summand is reflexive of rank one. A rank-one reflexive sheaf on the smooth \(X\) is a line bundle. Thus \(F\) is locally free at \(x\), and hence is a rank-two vector bundle globally.

On the complement of a subset of codimension at least two, \(F\to T_X\) is a subbundle inclusion. Symmetry and the definition of the image there factor the tensor as a section of \(\operatorname{Sym}^2F\otimes A\). Since that bundle is locally free, the section extends across the complement. Its image in \(\operatorname{Sym}^2T_X\otimes A\) equals \(\sigma\) everywhere. The resulting section

\[
q\in H^0(X,\operatorname{Sym}^2F\otimes A)
\tag{2}
\]

is nowhere zero: a zero of \(q\) would be a zero of \(\sigma\). This reasoning does not require \(F\to T_X\) to have rank two on every fiber.

## Stability and the Chern obstruction

In the remaining case, \(c_1(F)\equiv-H\). The tangent bundle is \(H\)-stable of slope zero by the established holonomy argument in [rank-one-extension.md](rank-one-extension.md). Any rank-one subsheaf \(G\subset F\subset T_X\) therefore has negative degree. Integral Picard rank one strengthens this to

\[
\mu_H(G)\le-d<-\frac d2=\mu_H(F).
\]

Consequently \(F\) is \(H\)-stable.

For a rank-two bundle with formal Chern roots \(x,y\), put \(s=x+y=c_1(F)\), \(p=xy=c_2(F)\), and \(\alpha=c_1(A)\). The three roots of \(\operatorname{Sym}^2F\otimes A\) are \(2x+\alpha,s+\alpha,2y+\alpha\). Hence

\[
\begin{aligned}
c_3(\operatorname{Sym}^2F\otimes A)
&=(s+\alpha)(4p+2\alpha s+\alpha^2)\\
&=(s+\alpha)\bigl(4p-s^2+(s+\alpha)^2\bigr).
\end{aligned}
\tag{3}
\]

Here \(s=-H\) and \(\alpha=2H\) numerically, so

\[
\int_X c_3(\operatorname{Sym}^2F\otimes A)
=4c_2(F)H.
\tag{4}
\]

The nowhere-zero section (2) gives a trivial line subbundle of this rank-three bundle, with locally free quotient of rank two. Its top Chern class therefore vanishes. Equation (4) implies \(c_2(F)H=0\).

On the other hand, the Bogomolov inequality for the stable rank-two bundle \(F\) gives

\[
0\le\bigl(4c_2(F)-c_1(F)^2\bigr)H=-d<0,
\]

a contradiction. This excludes the remaining rank-two case and proves (1). No smoothness or reducedness of the rank-two determinant divisor is required.

## General form

The same calculation gives a useful bundle lemma independent of Calabi–Yau geometry. Let \(F\) be an \(H\)-slope-semistable rank-two vector bundle on a smooth projective complex threefold, and suppose numerically

\[
c_1(F)=-bH,\qquad c_1(A)=aH.
\]

Writing \(\Delta(F)=4c_2(F)-c_1(F)^2\), formula (3) becomes

\[
\int_Xc_3(\operatorname{Sym}^2F\otimes A)
=(a-b)\bigl(\Delta(F)H+(a-b)^2H^3\bigr).
\tag{5}
\]

Bogomolov gives \(\Delta(F)H\ge0\). If \(a\ne b\), the right-hand side is nonzero. Thus

\[
\boxed{H\text{-semistable }F\text{ and a nowhere-zero section of }
\operatorname{Sym}^2F\otimes A\quad\Longrightarrow\quad a=b.}
\tag{6}
\]

The special integral slope gap makes \(F\) stable automatically when its determinant is \(-H\). It does not establish stability for every saturated rank-two image with a more negative determinant.

## Scope

This argument uses a nowhere-zero tensor. Under merely generic rank-nine evaluation, the symbol can vanish on a set of codimension at least two; local freeness of its saturated image and the vanishing of the top Chern class no longer follow from this proof. Such zeros force evaluation rank at most eight somewhere, but the proof gives no bound on their contribution.

The remaining constant-rank problem is the generic rank-three symbol with twist one or two. A varying evaluation rank, a generic evaluation rank at most eight, and a rank-ten evaluation with a proper failure locus remain outside this result.
