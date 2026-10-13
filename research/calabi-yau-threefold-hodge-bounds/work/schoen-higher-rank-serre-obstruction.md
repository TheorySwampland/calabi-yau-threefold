# Higher-rank Serre obstruction for a Schoen block smoothing

Research date: 2026-10-14. This is a new structural obstruction, pending independent mathematical review. It explains why increasing the rank in the single-matrix construction of [schoen-two-block-host.md](schoen-two-block-host.md) cannot produce a three-block or four-block smoothing. No higher-block quiver host has been constructed here.

## Setting

Let $k\in\{3,4\}$ and fix smoothable block data

\[
(a_i,b_i)_{i=1}^k,\qquad a_i,b_i\geq2,
\qquad a=\sum_i a_i\leq9,\quad b=\sum_i b_i\leq9.
\tag{1}
\]

The canonical $k$-block first successor has

\[
\begin{aligned}
h^{1,1}_k&=19-a-b+k,\\
h^{2,1}_k&=19-a-b+k+\sum_i a_i b_i.
\end{aligned}
\tag{2}
\]

Its map to a partially smoothed anticanonical hypersurface in the degree-$a$ and degree-$b$ del Pezzo product retains the cross-block nodes, whose number is

\[
M_k=ab-\sum_i a_i b_i.
\tag{3}
\]

The natural higher-rank attempt chooses

\[
Z_A=I_2\sqcup\cdots\sqcup I_k,
\quad n_A=|Z_A|=a-a_1,
\qquad
Z_B=J_2\sqcup\cdots\sqcup J_k,
\quad n_B=b-b_1,
\]

and rank-$r$ Serre extensions, for any $r\geq2$,

\[
\begin{aligned}
0&\longrightarrow\mathcal O_A^{r-1}\longrightarrow E_A\longrightarrow I_{Z_A}(-K_A)\longrightarrow0,\\
0&\longrightarrow\mathcal O_B^{r-1}\longrightarrow E_B\longrightarrow I_{Z_B}(-K_B)\longrightarrow0.
\end{aligned}
\tag{4}
\]

The residual blowups $\operatorname{Bl}_{Z_A}A$ and $\operatorname{Bl}_{Z_B}B$ are del Pezzo of degrees $a_1,b_1\geq2$. Every locally free extension in (4) is therefore globally generated, by the same ideal-generation and lifting argument as in the rank-two note. Its Chern data are

\[
c_1(E_A)=-K_A,\quad c_2(E_A)=n_A,
\qquad c_1(E_B)=-K_B,\quad c_2(E_B)=n_B.
\tag{5}
\]

A tensor section $\Phi\in H^0(E_A\boxtimes E_B)$ defines the square determinant on $A\times B$ and its left-kernel incidence

\[
Y_\Phi=Z(s_\Phi)\subset\mathbf P_A(E_A)\times B,
\qquad
s_\Phi\in H^0\bigl(\mathcal O(1)\boxtimes E_B\bigr).
\tag{6}
\]

When its zero locus is smooth of the expected dimension three, adjunction gives $K_{Y_\Phi}=0$. Increasing $r$ increases both the ambient dimension and the number of equations by the same amount.

## Obstruction

**Proposition.** Every smooth expected-dimensional incidence (6), including one defined by a special constrained tensor, is in the same smooth projective deformation class as the rank-two incidence for the two merged blocks

\[
(a_1,b_1),\qquad(n_A,n_B).
\tag{7}
\]

Consequently

\[
\begin{aligned}
h^{1,1}(Y_\Phi)&=21-a-b,\\
h^{2,1}(Y_\Phi)&=21-a-b+a_1b_1+n_A n_B.
\end{aligned}
\tag{8}
\]

In particular, (6) cannot be the required $k$-block smoothing: its $h^{1,1}$ is smaller by $k-2$. Changing the rank, choosing extension residues which remember the block labels, or restricting the tensor to a special linear subspace does not remove this obstruction while (4) and smoothness of (6) are retained.

The same argument works for arbitrary reduced subsets $Z_A,Z_B$ with del Pezzo residual blowups of degree at least two. Thus, within this class of locally free Serre bundles, changing the two second Chern classes does not change the value $21-a-b$ of $h^{1,1}$.

## Deformation to rank two

For fixed $A,Z_A$, set

\[
K_A^{\mathrm{ext}}=\ker\left(\mathbf C^{n_A}\xrightarrow{\sum}\mathbf C\right).
\]

The extension space in (4) is $(K_A^{\mathrm{ext}})^{r-1}$. At each point $p\in Z_A$, the $r-1$ local residues form a vector in $\mathbf C^{r-1}$. The middle sheaf is locally free exactly when that vector is nonzero. To see this, change basis in the trivial summand near $p$: a nonzero residue vector reduces the extension locally to the standard free rank-two extension of the maximal ideal, plus $r-2$ trivial summands. A zero residue vector leaves a nonfree maximal-ideal summand.

Hence locally free extensions form a nonempty Zariski-open subset $U_A$ of the affine space $(K_A^{\mathrm{ext}})^{r-1}$, obtained by deleting finitely many linear subspaces. It is irreducible. It contains extensions with only one nonzero component, whose residue at every point is nonzero. The associated bundle is

\[
E_A^{(2)}\oplus\mathcal O_A^{r-2}.
\tag{9}
\]

There is a universal extension over the affine extension space; equivalently, one can construct it from a fixed resolution of $I_{Z_A}(-K_A)$ and the universal extension coordinates. Restricting to $U_A$ gives an algebraic family of vector bundles. All have

\[
h^0(E_A)=a_1+r,\qquad H^i(E_A)=0\quad(i>0),
\]

so their spaces of sections form a vector bundle on the parameter space. The same statements hold on $B$.

Over $U_A\times U_B$, take the total space of the tensor-section bundle. This total space is irreducible. The locus where the incidence zero scheme is smooth of dimension three is open. It is nonempty: at the split bundles (9) and its analogue on $B$, choose the tensor matrix

\[
\Phi=\begin{pmatrix}\Phi_2&0\\0&I_{r-2}\end{pmatrix},
\tag{10}
\]

where $\Phi_2$ gives a smooth rank-two incidence. The incidence equations from the identity block set the extra projective coordinates to zero, so (6) is exactly that smooth rank-two threefold. The equations remain regular, with these extra coordinates providing transverse equations.

The smooth incidence locus is therefore a nonempty irreducible open subset of the total parameter space. Its universal incidence is a smooth projective family. Every smooth incidence (6) belongs to that family, and (10) places the rank-two model in the same family. This proves the proposition and (8). This reasoning also covers a special tensor whose determinant has nongeneric singularities, provided its incidence is still smooth of dimension three.

## Node budget

There is a second, compatible obstruction at the determinant itself. A general tensor section is transverse to the matrix rank stratification. Its determinant has ordinary double points at the corank-two locus and is smooth elsewhere. Higher corank is absent, since its expected codimension is at least nine on a fourfold.

The number of corank-two points is independent of $r$. Write $\alpha=c_1(E_A)$, $\beta=c_1(E_B)$, $u=c_2(E_A)$, and $v=c_2(E_B)$, with classes pulled back to $A\times B$. For the virtual bundle $E_B-E_A^*$,

\[
\begin{aligned}
c_1&=\alpha+\beta,\\
c_2&=\alpha^2-u+\alpha\beta+v,\\
c_3&=(\alpha^2-u)\beta+\alpha v.
\end{aligned}
\]

Terms of degree greater than two on either surface vanish. The corank-two degeneracy formula gives

\[
\begin{aligned}
M_r&=\int_{A\times B}(c_2^2-c_1c_3)\\
&=\int_{A\times B}(u\beta^2+\alpha^2v-2uv)\\
&=n_A b+a n_B-2n_A n_B\\
&=a_1n_B+n_A b_1.
\end{aligned}
\tag{11}
\]

Thus the general higher-rank determinant has precisely the cross nodes of the merged two-block model (7). The missing nodes are

\[
\boxed{M_k-M_r
=n_A n_B-\sum_{i=2}^k a_i b_i
=\sum_{\substack{i\ne j\\i,j\geq2}}a_i b_j.}
\tag{12}
\]

This deficit is at least $4(k-1)(k-2)$: at least eight nodes for three blocks and at least 24 for four blocks. A special tensor could have additional singularities, so (11) alone would not rule out every constrained construction. The deformation-class proposition supplies the stronger obstruction for all smooth incidences in this family.

For example, the three equal blocks $(3,3)+(3,3)+(3,3)$ require Hodge pair $(4,31)$ and 54 retained cross nodes. The higher-rank construction with the last two blocks combined instead gives $(3,48)$ and 36 general determinant nodes. Four blocks $(2,2)$ on degree-eight surfaces require $(7,23)$ and 48 cross nodes; the same attempt gives $(5,45)$ and 24 nodes.

## Full-basepoint attempt

A different attempt puts all $a$ pencil base points in $Z_A$, and all $b$ in $Z_B$, assigning distinct residue directions to all $k$ blocks. This avoids singling out a first block, but it has a separate elementary obstruction.

For a full anticanonical pencil base locus $Z_A$, the Koszul sequence is

\[
0\longrightarrow\mathcal O_A(K_A)
\longrightarrow\mathcal O_A^2
\longrightarrow I_{Z_A}(-K_A)\longrightarrow0.
\]

Combining it with a rank-$r$ Serre extension yields

\[
0\longrightarrow\mathcal O_A(K_A)
\xrightarrow{h_A}\mathcal O_A^{r+1}
\longrightarrow E_A\longrightarrow0.
\tag{13}
\]

Indeed, the pullback extension of $\mathcal O_A^2$ by $\mathcal O_A^{r-1}$ splits because $H^1(\mathcal O_A)=0$. Local freeness says that the $r+1$ anticanonical entries of $h_A$ have no common zero. Since $H^0(K_A)=H^1(K_A)=0$, all sections of $E_A$ come from the constant sections of $\mathcal O_A^{r+1}$. The same holds on $B$.

Every tensor is consequently induced by a constant $(r+1)\times(r+1)$ matrix $C$. At a point $(x,y)$, its map is the composition

\[
E_{A,x}^*=\operatorname{Ann}(h_A(x))
\lhook\joinrel\longrightarrow(\mathbf C^{r+1})^*
\xrightarrow{C}\mathbf C^{r+1}
\longrightarrow\mathbf C^{r+1}/\langle h_B(y)\rangle.
\tag{14}
\]

If $C$ is invertible, (14) has rank at least $r-1$ everywhere. It therefore has no corank-two locus. Its determinant hypersurface is

\[
h_A(x)^T C^{-1}h_B(y)=0,
\tag{15}
\]

up to the choice of transpose convention and a nonzero scalar. On this hypersurface the kernel is a unique line, so the incidence is isomorphic to (15), with no exceptional curve.

If $C$ has rank $r$, its adjugate has rank one and the determinant factors as a section from $A$ times a section from $B$. Thus the determinant is reducible, unless it vanishes identically. If $\operatorname{rank}C\leq r-1$, the determinant vanishes identically and the incidence covers the four-dimensional base, so it is not an expected-dimensional Calabi–Yau threefold. Consequently this full-basepoint construction cannot give the desired nodal determinant small resolution either.

## Scope and next requirement

The proved obstruction concerns one square tensor between locally free Serre bundles on the two del Pezzo surfaces, with one projective-bundle incidence. In the residual-degree-at-least-two case, it covers every smooth incidence in that family, including specially chosen extension residues and matrices. The full-basepoint case is handled separately by (13)–(15). Mixed boundary cases, arbitrary bundles outside these extension families, flag incidences, and quiver constructions are not classified here.

The $k$-block smoothing has $k-1$ more divisor classes than a smooth anticanonical hypersurface in $A\times B$. The single-incidence interior family contributes only one. A viable higher-block host must therefore retain additional independent divisor classes through its smoothing, for example through several compatible incidence factors or a flag/quiver construction with the required flat local ruling data. Labelled extension residues alone do not suffice. No compatible global matrix family, flat quiver incidence, or bounded family of such higher-block hosts has been proved in this batch.
