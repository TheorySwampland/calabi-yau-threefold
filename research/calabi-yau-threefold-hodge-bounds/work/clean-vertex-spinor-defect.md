# Spinor defect at a clean finite vertex intersection

Date: 2026-10-16. Status: new deduction with explicit local models and exact global sequences; pending separate review. This completes the clean finite-intersection calculation proposed after [the vertex persistence argument](rank-six-quadric-vertex-persistence.md). It does not treat a nonreduced or positive-dimensional vertex intersection.

## Statement

Let $X\subset\mathbf P^{r-1}$ be a smooth strict complex projective Calabi–Yau threefold in the complete embedding of a primitive very ample divisor $H$, with $\operatorname{Pic}(X)=\mathbf ZH$. Put

$$
d=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2d+c}{12}.
$$

Suppose a rank-six quadric $Q$ contains $X$ and its vertex meets $X$ in a finite reduced scheme $Z$ of $N$ points. Equivalently, at each intersection point $p$, the affine tangent space satisfies

$$
\widehat T_pX\cap\operatorname{rad}(Q)=\mathbf Cp.
\tag{1}
$$

Let $\pi:Y=\operatorname{Bl}_ZX\to X$, let $D=\sum_{p\in Z}D_p$ be its exceptional divisor, and let $f:Y\to Q^4$ be the morphism resolving projection from the vertex. Set

$$
L=f^*\mathcal O_{Q^4}(1)=\pi^*\mathcal O_X(H)\otimes\mathcal O_Y(-D).
$$

Identify $Q^4$ with $\operatorname{Gr}(2,4)$, with universal subbundle $U$ and quotient bundle $T$, and put

$$
A=f^*U^*,\qquad B=f^*T,\qquad
E=(\pi_*A)^{**},\qquad F=(\pi_*B)^{**}.
$$

The two families of maximal planes on $Q^4$ divide $Z$ into disjoint subsets $Z_+$ and $Z_-$. Choose the labels so that, on $D_p\simeq\mathbf P^2$,

$$
\begin{array}{c|cc}
 & A|_{D_p} & B|_{D_p}\\ \hline
p\in Z_+ & \mathcal O\oplus\mathcal O(1) & Q_{\mathbf P^2}\\
p\in Z_- & Q_{\mathbf P^2} & \mathcal O\oplus\mathcal O(1)
\end{array}
\tag{2}
$$

Here $Q_{\mathbf P^2}$ is the rank-two universal quotient bundle, and $n_\pm=|Z_\pm|$, so $N=n_++n_-$. Then $E,F$ are rank-two reflexive sheaves with determinant $\mathcal O_X(H)$, and

$$
\boxed{
\begin{aligned}
c_2(E)H&=\frac{d+n_--n_+}{2}, & c_3(E)&=n_-,\\
c_2(F)H&=\frac{d+n_+-n_-}{2}, & c_3(F)&=n_+.
\end{aligned}}
\tag{3}
$$

Third Chern classes in numerical formulas mean their degrees. For the positive projective Segre convention

$$
s_3(G)=c_1(G)^3-2c_1(G)c_2(G)+c_3(G),
$$

the resulting numbers and Euler characteristics are

$$
\boxed{
\int_Xs_3(E)=n_+,\qquad \int_Xs_3(F)=n_-,\qquad
\chi(E)=\chi(F)=\frac{c-d}{12}+\frac N4.}
\tag{4}
$$

In particular, $N\equiv d\pmod4$. No global generation of the reflexive hulls $E,F$ is asserted.

## Exceptional restriction

The six linear forms defining projection generate the ideal of $Z$ on $X$. At a point satisfying (1), their first jets span the cotangent space. Consequently the blowup resolves the projection, and $f|_{D_p}$ identifies $D_p$ linearly with a plane in $Q^4$. The tangent isotropy argument in [the persistence note](rank-six-quadric-vertex-persistence.md) shows that this is a maximal isotropic plane.

On the plane of two-dimensional subspaces containing a fixed line, $U^*$ restricts to $\mathcal O\oplus\mathcal O(1)$ and $T$ restricts to $Q_{\mathbf P^2}$. On the plane of two-dimensional subspaces contained in a fixed three-dimensional space, the two restrictions are exchanged. This proves (2).

Both $A$ and $B$ are globally generated vector bundles on $Y$, with determinant $L$. Pulling back the universal sequence and its dual gives

$$
0\longrightarrow A^*\longrightarrow\mathcal O_Y^{\oplus4}\longrightarrow B\longrightarrow0,
\qquad
0\longrightarrow B^*\longrightarrow\mathcal O_Y^{\oplus4}\longrightarrow A\longrightarrow0.
\tag{5}
$$

## Local model

Work near one point $p\in Z$, trivialize $\mathcal O_X(H)$, and write $D_p=D_0$. Denote the regular local ring at $p$ by $R$, its maximal ideal by $\mathfrak m$, and its residue field by $k$. The following two models apply to either pulled-back spinor bundle, which will temporarily be denoted by $C$.

If $C|_{D_0}=\mathcal O\oplus\mathcal O(1)$, global generation supplies a section whose component in the trivial summand is nonzero. It is nowhere zero on $D_0$ and hence, after shrinking the base, throughout its inverse image. Its quotient has determinant $\mathcal O_Y(-D_0)$, so

$$
0\longrightarrow\mathcal O_Y\longrightarrow C\longrightarrow\mathcal O_Y(-D_0)\longrightarrow0.
$$

The extension splits after shrinking to an affine base: $H^1(\mathcal O_Y(D_0))=0$. Thus

$$
C\simeq\mathcal O_Y\oplus\mathcal O_Y(-D_0),\qquad
\pi_*C\simeq R\oplus\mathfrak m,\qquad
(\pi_*C)^{**}\simeq R^2.
\tag{6}
$$

The inclusion into the reflexive hull has cokernel $k$.

If $C|_{D_0}=Q_{\mathbf P^2}$, the image of the generating sections in $H^0(Q_{\mathbf P^2})\simeq\mathbf C^3$ must have dimension three: two sections cannot generate a rank-two bundle with determinant $\mathcal O(1)$. Choose three generating sections whose restrictions form a basis. Their evaluation is surjective near $D_0$ and has line-bundle kernel of determinant $\mathcal O_Y(D_0)$. Hence

$$
0\longrightarrow\mathcal O_Y(D_0)
\xrightarrow{(x,y,z)}\mathcal O_Y^{\oplus3}
\longrightarrow C\longrightarrow0.
\tag{7}
$$

The functions $x,y,z\in\mathfrak m$ have independent first jets: restricting (7) to $D_0$ is the universal sequence $0\to\mathcal O(-1)\to\mathcal O^3\to Q_{\mathbf P^2}\to0$. They therefore form a regular system of parameters. Pushing down gives

$$
\pi_*C\simeq M:=\operatorname{coker}\bigl(R\xrightarrow{(x,y,z)}R^3\bigr).
\tag{8}
$$

This rank-two module is locally free off $p$, has depth two at $p$, and is reflexive. It satisfies

$$
\operatorname{Ext}^1_R(M,R)\simeq k,\qquad
\operatorname{Ext}^j_R(M,R)=0\quad(j\ge2).
\tag{9}
$$

For completeness, the vanishing used here is elementary for the blowup of a smooth point:

$$
\pi_*\mathcal O_Y=\pi_*\mathcal O_Y(D_0)=\mathcal O_X,
\qquad \pi_*\mathcal O_Y(-D_0)=\mathcal I_p,
$$

and all their higher direct images vanish. It follows from the exceptional divisor sequences and $H^j(\mathbf P^2,\mathcal O)=H^j(\mathbf P^2,\mathcal O(-1))=0$ for $j>0$, together with $R^j\pi_*\mathcal O_Y=0$. These facts also justify the splitting in (6). The models (6)–(7) show $R^j\pi_*C=0$ for $j>0$. Dualizing (7) gives

$$
0\longrightarrow C^*\longrightarrow\mathcal O_Y^3\longrightarrow\mathcal O_Y(-D_0)\longrightarrow0;
$$

after pushdown, the last map is the surjection $R^3\to\mathfrak m$. Thus $R^j\pi_*C^*=0$ for $j>0$ as well, and $\pi_*C^*=((\pi_*C)^{**})^*$.

## Global sequence

Off $Z$, the morphism $\pi$ is an isomorphism, so $\det E=\det F=\mathcal O_X(H)$. The local models give

$$
\begin{aligned}
0&\longrightarrow\pi_*A\longrightarrow E\longrightarrow\mathcal O_{Z_+}\longrightarrow0,\\
0&\longrightarrow\pi_*B\longrightarrow F\longrightarrow\mathcal O_{Z_-}\longrightarrow0,
\end{aligned}
\tag{10}
$$

where each skyscraper summand is one-dimensional; its identification with the displayed structure sheaf need not be canonical. Moreover,

$$
\pi_*A^*=E^*,\qquad \pi_*B^*=F^*,\qquad
\mathcal E xt^1(E,\mathcal O_X)=\mathcal O_{Z_-},\qquad
\mathcal E xt^1(F,\mathcal O_X)=\mathcal O_{Z_+},
\tag{11}
$$

and the higher sheaf Ext groups vanish. In particular, $E$ is locally free at $Z_+$ and has the reflexive singularity (8) at $Z_-$; the roles reverse for $F$.

Pushing down (5), using the established higher-direct-image vanishing, yields the exact sequences

$$
\boxed{
\begin{aligned}
0&\longrightarrow F^*\longrightarrow\mathcal O_X^{\oplus4}\longrightarrow E\longrightarrow\mathcal O_{Z_+}\longrightarrow0,\\
0&\longrightarrow E^*\longrightarrow\mathcal O_X^{\oplus4}\longrightarrow F\longrightarrow\mathcal O_{Z_-}\longrightarrow0.
\end{aligned}}
\tag{12}
$$

The four canonical sections therefore fail to generate $E$ by a length-one cokernel at every point of $Z_+$, and fail to generate $F$ by a length-one cokernel at every point of $Z_-$. Whether additional global sections remove these cokernels is not addressed by (12).

## Chern calculation

A rank-two reflexive sheaf with determinant $\mathcal O_X(H)$ satisfies $E^*\simeq E(-H)$: the usual determinant isomorphism on the locally free locus extends reflexively. From (11), derived duality in the Grothendieck group gives

$$
\operatorname{ch}(E^*)-[Z_-]
=\operatorname{ch}(E)^\vee,
\tag{13}
$$

where $\vee$ changes the sign of the odd components. Comparing degree-three components of (13) and $E^*\simeq E(-H)$ gives $c_3(E)=n_-$. The same argument gives $c_3(F)=n_+$.

Write $q_E=c_2(E)H$ and $q_F=c_2(F)H$. The degree-two part of either sequence (12) gives $c_2(E)+c_2(F)=H^2$, hence

$$
q_E+q_F=d.
$$

The degree-three part of the second sequence in (12), using the just-computed third Chern classes, gives

$$
\operatorname{ch}_3(E^*)+\operatorname{ch}_3(F)=n_-,
\qquad
\frac{q_E-q_F+n_-+n_+}{2}=n_-.
$$

Thus $q_E-q_F=n_--n_+$, proving (3). Substitution into the stated Segre polynomial proves the first two equalities of (4).

Riemann–Roch applies to the coherent sheaf $E$ and gives

$$
\chi(E)=\frac d6-\frac{q_E}{2}+\frac{c_3(E)}2+\frac c{12}
=\frac{c-d}{12}+\frac{n_++n_-}{4}.
$$

The calculation for $F$ is identical. Finally,

$$
\chi(E)=\chi(F)=r-\frac{d-N}{4},
$$

so integrality gives $N\equiv d\pmod4$.

## Scope

When $N=0$, (12) recovers the globally generated vector-bundle pair used in [the primitive low-rank quadric bound](primitive-low-rank-quadric-bound.md), with $c_2(E)H=c_2(F)H=d/2$ and zero third Segre numbers.

For $N>0$, the two defects are explicit and exchanged: at one chirality the reflexive hull is locally free but the canonical four sections miss one fiber direction; at the other it has the singularity (8). The total number of vertex points contributes $N/4$ to each Euler characteristic, and the two chirality counts give the third Segre numbers. Thus the hypotheses of the vertex-free section argument do not survive automatically.

This note proves the exact defect formula only under the clean finite-intersection hypothesis. It supplies no uniform upper bound for $N$, no global-generation theorem for $E,F$, and no replacement for the vertex-free section bound in the remaining geometric regime.
