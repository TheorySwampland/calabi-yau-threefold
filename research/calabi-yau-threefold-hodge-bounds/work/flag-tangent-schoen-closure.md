# Flag tangent model and its small-transition closure

Research date: 2026-10-14. The new deductions in this note are pending independent review. They identify the tangent-bundle two-block Schoen smoothing geometrically, describe all its projective flop models and small contractions, and identify its full forward deformation-class closure. The homogeneous model has infinitely many marked chambers, but at most four abstract minimal models. All its small contractions have 36 nodes, and all their smoothings belong to the bicubic class.

## Result

Let $A=B=\mathbf P^2$, let $F=\mathbf P_A(T_A)$ use the quotient convention, and let $\xi$ be its tautological class. A general section of

\[
\mathcal E=\mathcal O_F(\xi)\boxtimes T_B
\quad\text{on }F\times B
\tag{1}
\]

has a smooth strict Calabi–Yau zero scheme $Y$. It is reached from a general Schoen threefold by 18 projective flops, followed by the contraction and smoothing of the two diagonal blocks of sizes $6\times6$ and $3\times3$. Thus there are 45 nodes in the first contraction, of exceptional rank 16, and

\[
(h^{1,1}(Y),h^{2,1}(Y))=(3,48).
\tag{2}
\]

There is an explicit smooth projective deformation from $Y$ to the triple-trilinear complete intersection

\[
X=\left[\begin{array}{c|ccc}
\mathbf P^2&1&1&1\\
\mathbf P^2&1&1&1\\
\mathbf P^2&1&1&1
\end{array}\right].
\tag{3}
\]

This is an actual deformation construction. It does not use matching Hodge numbers to identify the two models.

For a general fixed $Y$, all projective $\mathbf Q$-factorial terminal minimal models are among four explicitly described flag tensor varieties. Each has three small facets, each contracting 36 disjoint $(-1,-1)$ curves of one numerical class. Two facets on the presentation (1) have determinantal bicubic targets, and the third has a spectral cubic target finite of degree three over $F$. The spectral target also smooths to the bicubic deformation class, by deformation of the Euler extension.

If $\mathcal D$ denotes smooth projective deformation class, the full forward closure under arbitrary smooth projective deformation, projective flops, and forward small-transition smoothings is

\[
\boxed{\{\mathcal D(X^{3,48}),\ \mathcal D(Q^{2,83})\},}
\tag{4}
\]

where $Q\subset\mathbf P^2\times\mathbf P^2$ is a smooth bicubic. The statement is specific to this reached branch, and does not classify every two-block Schoen smoothing or the whole enlarged Schoen closure.

## Tangent-bundle realization of the block

Choose three of the nine base points of a general cubic pencil on $A$. They are noncollinear. There is a section $\sigma_A\in H^0(T_A)$ vanishing transversely at exactly these three points: in coordinates making them the coordinate points, take the projective vector field of a diagonal matrix with three distinct eigenvalues. Its only zero lines are its three eigenlines, and the two tangent eigenvalue differences at each point are nonzero.

Write this three-point scheme as $I_2$, and the other six base points as $I_1$. The regular-section sequence is

\[
0\longrightarrow\mathcal O_A
\xrightarrow{\sigma_A}T_A
\xrightarrow{\sigma_A\wedge(-)}I_{I_2}(3)
\longrightarrow0.
\tag{5}
\]

Since $H^1(\mathcal O_A)=0$, both pencil cubics lift to sections $\tau_0,\tau_1$ of $T_A$. Perform the same construction on $B$, with a $6+3$ partition and sections $\sigma_B,\upsilon_0,\upsilon_1$.

The determinant family and local ruling argument of [schoen-two-block-serre-model.md](schoen-two-block-serre-model.md) apply with these bundles. The hypotheses used there are precisely a rank-two bundle with determinant $\mathcal O(3)$, a regular distinguished section cutting out the smaller block, lifts of the pencil cubics, and global generation of the external tensor product. All hold here. Explicitly, set

\[
\Phi_\epsilon=
\sigma_A\otimes\sigma_B
+\epsilon(\tau_0\otimes\upsilon_1-\tau_1\otimes\upsilon_0)
+\epsilon^2\Chi,
\qquad \Chi\in H^0(T_A\boxtimes T_B).
\tag{6}
\]

The quotient $\det\Phi_\epsilon/\epsilon$ has the original pencil bicubic as its constant term. Its diagonal $6\times6$ and $3\times3$ blocks smooth; its two cross blocks of size 18 persist with the opposite incidence rulings. The local matrix calculations use only (5), so they give the same simultaneous partial-resolution family as in the cited note. Flopping one cross block first and contracting the two diagonal blocks is projective by the established Schoen block construction. The exceptional rank is

\[
(6+6-1)+(3+3-1)=16.
\]

For $\epsilon\ne0$, the left-kernel incidence is the zero scheme (1). For fixed nonzero $\epsilon$, varying $\Chi$ ranges over the full 64-dimensional space $H^0(T_A)\otimes H^0(T_B)$. Hence the general flag tensor variety, rather than a locus specified only numerically, is reached. The extension of an ample bundle across the simultaneous partial resolution is exactly the projectivity argument already proved in the cited construction.

## Flag and matrix presentation

Let $V,W$ be three-dimensional vector spaces, with $A=\mathbf P(V)$ and $B=\mathbf P(W)$. Write points as $x\in\mathbf P(V)$, $y\in\mathbf P(V^*)$, and $b\in\mathbf P(W)$. Then

\[
F=\{y(x)=0\}\subset\mathbf P(V)\times\mathbf P(V^*),
\qquad
\xi=H_x+H_y,
\qquad K_F=-2\xi,
\qquad \xi^3=6.
\tag{7}
\]

The Euler sequence identifies $H^0(T_A)$ with $\mathfrak{sl}(V)$ and $H^0(T_B)$ with $\mathfrak{sl}(W)$. Write the tensor defining (1) as

\[
\Theta=\sum_r A_r\otimes B_r
\in\mathfrak{sl}(V)\otimes\mathfrak{sl}(W).
\]

On the flag variety it gives a traceless matrix

\[
M(x,y)=\sum_r y(A_rx)B_r
\in H^0(F,\mathcal O_F(\xi))\otimes\mathfrak{sl}(W).
\tag{8}
\]

The zero condition for the tangent bundle of $B$ is

\[
Y=\{y(x)=0,\quad M(x,y)b\in\mathbf Cb\}.
\tag{9}
\]

Thus $Y$ parametrizes an eigenline of the matrix $M(x,y)$. Globally the corresponding eigenvalue $z$ is a point of the line bundle $\mathcal O_F(\xi)$, and (9) is equivalently $M b=zb$.

The bundle (1) is globally generated, so a general section is regular and has smooth zero scheme. Its determinant is $2\xi+3H_b=-K_{F\times B}$, giving trivial canonical bundle. The rank-two Koszul resolution gives $H^1(\mathcal O_Y)=H^2(\mathcal O_Y)=0$: its middle term is $\mathcal O_F(-\xi)\boxtimes\Omega_B^1$, which is acyclic because $\mathcal O_F(-\xi)$ is acyclic, and its last term is $K_{F\times B}$. The latter contributes only the one-dimensional top cohomology. Thus $Y$ is connected and strict Calabi–Yau.

## Deformation to the triple-trilinear intersection

Put $s(x,y)=y(x)$ and $L=\mathcal O_{\mathbf P(V)\times\mathbf P(V^*)}(1,1)$. Lift $M$ from $F$ to a matrix $\widetilde M(x,y)$ of sections of $L$. This is possible because restriction of $(1,1)$ forms onto $F$ is surjective. The lift need not be traceless.

Over $\mathbf P(V)\times\mathbf P(V^*)\times\mathbf P(W)$, compactify the total space of $L$ by adding its infinity section. Use homogeneous fiber coordinates $[w:\lambda]$, where $w$ is scalar and $\lambda$ is valued in $L$. Consider the closed projective family

\[
s(x,y)w=t\lambda,
\qquad
\widetilde M(x,y)b\,w=\lambda b.
\tag{10}
\]

There are no points with $w=0$: the second equation would force $\lambda b=0$, whereas both $\lambda$ and $b$ are nonzero there. Thus one may set $w=1$ everywhere on the family.

At $t=0$, (10) is exactly (9), with its uniquely determined eigenvalue. At every point of this central fiber, choose a nonzero coordinate of $b$ and use the corresponding equation to eliminate $\lambda$. The remaining three equations are the flag equation and the two regular equations defining (1). Their differentials have rank three. Equivalently, the four equations in the total-space presentation have the expected independent relative differentials. Consequently (10) is a smooth morphism near its entire central fiber; properness allows one common neighborhood of $t=0$. In particular, it is a smooth projective deformation, with no extra component at infinity.

For $t\ne0$, eliminate $\lambda=s/t$. The result is

\[
\bigl(t\widetilde M(x,y)-s(x,y)I\bigr)b=0,
\tag{11}
\]

three equations of multidegree $(1,1,1)$ in $(\mathbf P^2)^3$. Allowing all lifts and all original sections allows $\widetilde M$ to be an arbitrary matrix of bilinear forms. Indeed, scalar matrices represent the Euler-sequence freedom on $B$, while multiples of $s$ represent the freedom in lifting from $F$. For fixed nonzero $t$, the coefficient map $\widetilde M\mapsto t\widetilde M-sI$ is an affine isomorphism of the full matrix coefficient space.

It is enough that (10) gives one smooth nonzero fiber of (3): the smooth locus in the full trilinear coefficient space is connected. Thus $Y$ belongs to the general smooth projective deformation class of (3). Lefschetz on (3), and extension of its three ambient line bundles across (10), give

\[
\operatorname{Pic}(Y)=\mathbf ZH_x\oplus\mathbf ZH_y\oplus\mathbf ZH_b.
\tag{12}
\]

The local completeness calculation below gives $h^{2,1}=48$ directly. This also independently recovers (2).

## Two determinantal contractions

The projection forgetting $y$ is the incidence resolution of

\[
\det\Theta(a,b)=0\subset A\times B,
\tag{13}
\]

where $\Theta$ is viewed as a section of $T_A\boxtimes T_B$. This is a bicubic since $\det T_A=\mathcal O_A(3)$ and $\det T_B=\mathcal O_B(3)$. A general section is transverse to its matrix-rank strata. The rank-zero locus is finite and transverse, the rank-one determinant locus is smooth, and the incidence has a $\mathbf P^1$ precisely over each rank-zero point. Local trivializations give the standard $2\times2$ determinant node and its small resolution.

The number of these points is

\[
\begin{aligned}
\int_{A\times B}c_4(T_A\boxtimes T_B)
&=\int_{A\times B}
\bigl(c_2(T_A)c_1(T_B)^2+c_1(T_A)^2c_2(T_B)
-2c_2(T_A)c_2(T_B)\bigr)\\
&=27+27-18=36.
\end{aligned}
\tag{14}
\]

The omitted terms in the full tensor-product formula vanish because either surface factor would have degree greater than two. These exceptional curves are lines in the $y$-factor, with degrees $(H_x,H_y,H_b)=(0,1,0)$.

The dual flag projection forgetting $x$ gives the same construction on $\mathbf P(V^*)\times\mathbf P(W)$, with the first Lie-algebra factor transposed. It also has exactly 36 nodes and exceptional lines of degrees $(1,0,0)$. Generality is preserved by this linear transformation of the tensor parameter space.

Varying either determinant bicubic in the complete linear system $|\mathcal O(3,3)|$ gives a projective smoothing to a smooth bicubic.

## Spectral cubic contraction

Forgetting $b$ gives the finite eigenvalue cover after Stein factorization:

\[
Y\longrightarrow Z_M\longrightarrow F,
\qquad
Z_M=\{\det(zI-M)=0\}\subset\operatorname{Tot}(\mathcal O_F(\xi)).
\tag{15}
\]

Because the characteristic polynomial is monic, $Z_M\to F$ is finite flat of degree three. Its structure algebra as an $\mathcal O_F$-module is $\mathcal O_F\oplus\mathcal O_F(-\xi)\oplus\mathcal O_F(-2\xi)$. It is projective, and adjunction gives $K_{Z_M}=\mathcal O_{Z_M}$. For traceless $M$, its equation is

\[
z^3-\frac12\operatorname{tr}(M^2)z-\det(M)=0.
\tag{16}
\]

Here is a direct count and local analysis of its singularities. The projective locus of nonregular traceless $3\times3$ matrices is the image of

\[
\mathbf P^2\times\mathbf P^2
\longrightarrow\mathbf P(\mathfrak{sl}_3),
\qquad
[R]\longmapsto\left[R-\frac{\operatorname{tr}R}{3}I\right],
\tag{17}
\]

where $R$ has rank one. Indeed, a nonzero traceless nonregular matrix is either semisimple with eigenvalue multiplicities $(2,1)$ or nilpotent of Jordan type $(2,1)$, and in either case it has this form. Projection from $[I]$ embeds the rank-one Segre variety: $[I]$ is outside its secant variety, consisting of matrices of rank at most two. Thus (17) is a smooth fourfold of degree six in $\mathbf P^7$.

A general $M$ identifies the eight-dimensional spaces $H^0(F,\mathcal O_F(\xi))^*$ and $\mathfrak{sl}_3$. Hence its projectivization embeds $F$ by $|\xi|$, followed by a general projective linear transformation. The intersection with (17) is transverse and consists of

\[
\deg(F)\deg(\text{projected Segre})=6\cdot6=36
\tag{18}
\]

points. The trace-zero rank-one sublocus in (17) has dimension three and is avoided by this general threefold in $\mathbf P^7$. Consequently all 36 matrices are semisimple of type $(\lambda,\lambda,-2\lambda)$ with $\lambda\ne0$.

Near such a point, the separated simple eigenvalue splits off analytically. The remaining $2\times2$ block has scalar part plus three transverse traceless coordinates. After shifting the eigenvalue variable, its spectral equation is

\[
u^2-a^2-bc=0.
\tag{19}
\]

This is an ordinary double point. The eigenline incidence is one standard small resolution, with exceptional $\mathbf P^1$; the eigencovector incidence is the other. Away from these points the matrix is regular. Each eigenvalue then has a one-dimensional eigenspace, whose kernel line varies regularly on the spectral hypersurface, so eigenline incidence is an isomorphism there. Since $Y$ is smooth, there are no additional singularities of $Z_M$. In particular, $Z_M$ is normal and is the Stein target in (15).

The 36 exceptional curves are lines in $\mathbf P(W)$, with degrees $(0,0,1)$. The contraction is projective, small, and of relative Picard rank one. Its flop is the eigencovector construction for the transposed matrix, so it is again a flag tangent variety.

## Euler extension and the spectral smoothing

A general monic cubic in the line bundle $\mathcal O_F(\xi)$ gives a smooth deformation of (16). Its coefficients lie in $H^0(F,\mathcal O_F(k\xi))$ for $k=1,2,3$. Smoothness follows from the base-point-free coefficient variation in this total-space hypersurface. The coefficient of $z^3$ remains one, so the cover stays finite flat of degree three and projective.

This smoothing has an explicit deformation to a bicubic. Consider the rank-three extension family on $A$

\[
0\longrightarrow\mathcal O_A\longrightarrow\mathcal V_t
\longrightarrow T_A\longrightarrow0,
\qquad
\mathcal V_0=\mathcal O_A\oplus T_A,
\qquad
\mathcal V_t\simeq\mathcal O_A(1)^{\oplus3}\quad(t\ne0).
\tag{20}
\]

It is obtained by multiplying the Euler extension class by $t$ in $\operatorname{Ext}^1(T_A,\mathcal O_A)=\mathbf C$. Every nonzero class has the middle term of the Euler sequence.

Let $\eta$ be the tautological class on $\mathbf P_A(\mathcal V_t)$. Since $\det\mathcal V_t=\mathcal O_A(3)$, its anticanonical class is $3\eta$. The complement of the quotient section $\mathbf P_A(\mathcal O_A)\subset\mathbf P_A(\mathcal O_A\oplus T_A)$ is naturally $\operatorname{Tot}(\mathcal O_F(\xi))$: the nonzero restriction of a quotient to $T_A$ determines the flag and the image of the $\mathcal O_A$ summand is its eigenvalue coordinate. A monic spectral cubic extends to an anticanonical divisor disjoint from that quotient section.

Every such cubic section lifts across (20). For $k\geq1$, the symmetric Euler sequence gives

\[
0\longrightarrow
\mathcal O_A(k-1)\otimes\operatorname{Sym}^{k-1}\mathbf C^3
\longrightarrow
\mathcal O_A(k)\otimes\operatorname{Sym}^k\mathbf C^3
\longrightarrow\operatorname{Sym}^kT_A\longrightarrow0.
\tag{21}
\]

Thus $H^1(\operatorname{Sym}^kT_A)=0$ and, for $k=0,1,2,3$,

\[
h^0(\operatorname{Sym}^kT_A)=1,8,27,64.
\]

In particular, $H^1(\operatorname{Sym}^3\mathcal V_0)=0$ and $h^0=100$. Cohomology and base change therefore make the relative space of cubic sections locally free and allow any central section to extend. On a nonzero fiber,

\[
\mathbf P_A(\mathcal V_t)\simeq\mathbf P^2\times\mathbf P^2,
\qquad \eta=H_1+H_2,
\]

so the anticanonical divisor is a bicubic. Beginning with a smooth spectral cubic and extending its section gives a smooth projective family after shrinking. One may also vary the extension section generally, since the full 100-dimensional space is available. This proves that every sufficiently general spectral smoothing used above has the bicubic deformation class.

As a numerical check, $e(F)=6$, $\xi c_2(F)=12$, and $\xi^3=6$. A smooth degree-three spectral cover has

\[
e=3e(F)-6\xi c_2(F)-18\xi^3=-162,
\]

which agrees with the bicubic. The Euler jump from $e(Y)=-90$ is $72=2\cdot36$, consistent with the independent node count (18).

## Nef cone and four abstract model

The three ambient classes in (12) are nef. The exceptional lines found above have degree vectors $(1,0,0),(0,1,0),(0,0,1)$, so they impose all three reverse inequalities. Therefore

\[
\operatorname{Nef}(Y)=\langle H_x,H_y,H_b\rangle_{\geq0}.
\tag{22}
\]

A divisor with all three coefficients positive is ample by the ambient embedding. A divisor in the relative interior of a facet gives exactly one of the three small contractions above. An edge class is pulled back from a single $\mathbf P^2$ and has cube zero, so cannot give a birational contraction. Hence there are no additional projective small faces of higher relative rank.

To track all flops, also introduce $c\in\mathbf P(W^*)$ and the four-linear tensor

\[
\mathcal T(x,y,b,c)=\sum_r y(A_rx)c(B_rb).
\tag{23}
\]

There are four varieties, according to which one of $x,y,b,c$ is omitted. If $c$ is omitted, this is (9). If $b$ is omitted, use the eigencovector condition for $M$. If $y$ is omitted, use the flag $c(b)=0$ and require $\sum_r c(B_rb)A_rx$ to be proportional to $x$. If $x$ is omitted, use the corresponding covector condition. These definitions include the natural dual and transposed Lie-algebra actions, whose scalar signs do not affect the zero schemes.

Each variety has three ambient factors and the same flag tangent form. Forgetting any one of them and replacing it by the missing factor gives the opposite small resolution of its contraction. Four edges among these four models are rank-two determinant flops; the other two are the spectral eigenline/eigencovector flops. Their adjacency graph is the complete graph on four vertices. Choose the original tensor in the common open subset where all four models and their displayed contractions have the properties established above.

Every projective flop must cross a facet in (22), and every resulting variety is again one of these four. By [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/pdf/0704.1013), this exhausts all projective $\mathbf Q$-factorial terminal minimal models birational to the general $Y$. There are at most four abstract isomorphism classes; no pairwise nonisomorphism assertion is needed. All the models are smooth.

Every one of their small contractions smooths to the bicubic class, by (13) or (20). Unobstructedness of terminal Gorenstein Calabi–Yau targets makes the local smoothing class unique, as established in [small-smoothing-class.md](small-smoothing-class.md). Thus the explicit smoothings do not omit another smoothing component.

## Infinite marked chamber

The finite list of abstract models does not give a finite list of marked chambers. If a flop replaces the factor class $D_i$ by a new factor class $D_i'$, while retaining $D_j,D_k$, then

\[
D_i'=2D_j+2D_k-D_i.
\tag{24}
\]

For a spectral flop, this follows from the rank-one adjugate of $M-zI$: its entries have class $2\xi$, and it factors as eigenline times eigencovector, so $H_b+H_c=2\xi$. For a determinant flop, the two kernel sublines have classes $3H_x-(H_x+H_y)$ and $3H_b-(H_b+H_c)$. Their tensor product is trivial away from the finite rank-zero locus because it contains the nowhere-zero determinant tensor there. Since that omitted locus has codimension at least two, the divisor identity extends, giving $H_y+H_c=2H_x+2H_b$. The dual case is identical.

Label the missing slot by $0$ and the current three slots by $1,2,3$. The loop of models with successive missing slots $0\to1\to2\to0$ returns to the same abstract variety. In the original basis $(D_1,D_2,D_3)$ its new factor classes are the columns of

\[
M_0=\begin{pmatrix}
-2&-3&0\\
3&4&0\\
6&12&1
\end{pmatrix}.
\tag{25}
\]

Here $(M_0-I)^3=0$ but $(M_0-I)^2\ne0$. Thus the loop is a birational self-map of infinite order on the divisor lattice. An automorphism can only permute the three primitive nef generators in (22), whereas no nonzero power of $M_0$ acts as such a permutation. Its powers therefore give infinitely many marked nef chambers. A finite Weyl-$S_3$ chamber interpretation is unavailable, even though abstract model and smoothing-class control are finite.

## General trilinear model and full deformation space

The flag construction is not assumed to fill the local deformation space. The explicit family (10) moves to the complete-intersection family (3), which does fill it.

Set $P=(\mathbf P^2)^3$ and $L=\mathcal O_P(1,1,1)$. Koszul gives

\[
h^0(L|_X)=27-3=24,
\qquad
h^0(N_{X/P})=3\cdot24=72,
\]

and ambient equation variations surject onto the normal sections. In the tangent-bundle Koszul resolution, $T_P(-L)$ and $T_P(-2L)$ are acyclic by Künneth. The last term is $T_P\otimes K_P$, whose cohomology, by Serre duality, is nonzero only in degree five. It follows that

\[
H^1(T_P|_X)=0,
\qquad h^0(T_P|_X)=3\cdot8=24.
\]

The tangent-normal sequence gives a surjective polynomial Kodaira–Spencer map of rank $72-24=48$. Together with unobstructedness of the Calabi–Yau deformation germ, this proves local completeness at every smooth complete intersection (3). Lefschetz gives $h^{1,1}=3$.

A general such complete intersection also has a direct four-model description. Regard its coefficients as a tensor in four three-dimensional slots, with three coordinate slots and one equation slot. Forgetting a coordinate slot gives a $3\times3$ matrix of bilinear forms in the two retained factors. Its determinant is a bicubic, with transverse rank-one locus of length

\[
c_2(\mathcal O(1,1)^{\oplus3})^2
-c_1(\mathcal O(1,1)^{\oplus3})c_3(\mathcal O(1,1)^{\oplus3})
=6(H_1+H_2)^4,
\]

whose integral is 36. There are no rank-zero points. The original and transposed kernel incidences give the flop, replacing the forgotten coordinate slot by the previous equation slot. This is the Type 1 construction in [Brodie–Constantin–Lukas–Ruehle, *Flops for Complete Intersection Calabi–Yau Threefolds*, §4.1–§4.3, especially Theorem 4.4 and Proposition 4.6](https://arxiv.org/pdf/2112.12106); only their explicit incidence and equal-multidegree conclusion are used, not their terminology equating deformation type with isomorphism.

Each of the four choices of equation slot gives a smooth complete intersection of the same configuration. Each has nef cone equal to the ambient orthant, because its three determinant contractions have exceptional lines dual to the three generators. Its edges have cube zero and its three facets are exactly those contractions. Flopping only changes which tensor slot is the equation slot, so there are at most four abstract models. Kawamata's theorem again exhausts all projective minimal models. Every small target smooths to a bicubic. Thus the sufficiently general member of the full deformation family has exactly one small-successor class even after arbitrary finite flop chains.

## Whole-class closure

A smooth bicubic $Q\subset\mathbf P^2\times\mathbf P^2$ has Picard rank two. Its two hyperplane classes are nef and its two covering families of plane-cubic fibers force its nef cone to be the ambient orthant. Both boundary rays are fiber-type. It has no projective small contraction, and hence no first flop or other projective minimal model.

Its polynomial family is locally complete by the hypersurface tangent-normal sequence: $H^1(T_{\mathbf P^2\times\mathbf P^2}|_Q)=0$, $h^0(N)=100-1=99$, and $h^0(T_{\mathbf P^2\times\mathbf P^2}|_Q)=16$. Therefore $h^{2,1}(Q)=83$, and the polynomial Kodaira–Spencer map is surjective.

Apply [birational-deformation-transport.md](birational-deformation-transport.md), equations (1)–(2), to the two locally complete families. For the $(3,48)$ class, every birational model class available anywhere in the class is already represented by one of the four general trilinear models, all belonging to that same class. Every forward small successor after flops is therefore the bicubic class. For the bicubic class, the general representative has no small successor even after flops, so the whole class has no such successor. Arbitrary deformation and flop interleavings cannot introduce another class. This proves (4).

The result gives finite class branching in the presence of infinitely many marked chambers. It depends on the explicit tangent-bundle geometry, the deformation (10), and the four-slot incidence structure. It does not extend automatically to stable rank-two Serre bundles with different second Chern class.
