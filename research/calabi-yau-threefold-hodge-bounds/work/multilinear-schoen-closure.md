# Multilinear Schoen branch and its full small-transition closure

Research date: 2026-10-14. Status: new result, pending independent mathematical review. This note gives a different reached Schoen branch with complete control of projective flops and arbitrary, possibly nonprimitive, small transitions. It uses the accepted deformation-class transport in [birational-deformation-transport.md](birational-deformation-transport.md); it does not classify the full enlarged Schoen closure.

## Result

Let $X$ be the smooth complete intersection of two general divisors of multidegree $(1,1,1,1,1)$ in $(\mathbf P^1)^5$, let $Q$ be a smooth tetraquadric in $(\mathbf P^1)^4$, and let $W$ be a smooth double cover of $(\mathbf P^1)^3$ branched over a divisor of degree $(4,4,4)$. Their Hodge pairs are

\[
X:(5,45),\qquad Q:(4,68),\qquad W:(3,115).
\tag{1}
\]

A general $X$ is reached from the Schoen deformation class by 12 projective section flops and a 40-node small transition of exceptional rank 14. Its full forward closure under arbitrary smooth projective deformation, projective flops, and projective small-transition smoothings is exactly

\[
\boxed{\{\mathcal D(X),\mathcal D(Q),\mathcal D(W)\}.}
\tag{2}
\]

Here $\mathcal D$ denotes smooth projective deformation class. The outgoing small targets on all minimal models of a suitable general representative have the following descriptions.

| Source | Exceptional rank | Node count | Smoothing class |
|---|---:|---:|---|
| $X$ | 1 | 24 | $\mathcal D(Q)$ |
| $X$ | 2 | 72 | $\mathcal D(W)$ |
| $Q$ | 1 | 48 | $\mathcal D(W)$ |
| $W$ | — | — | No small successor or projective flop |

The rank-two contraction from $X$ is essential: it contracts three groups of 24 curves, with numerical classes $e_i$, $e_j$, and $e_i+e_j$. Its existence is not obtained by merely taking the union of the two adjacent primitive exceptional loci.

There are at most six abstract projective minimal models of a general $X$, all in its same complete-intersection family. A general $Q$ has one abstract projective minimal model, with its flop identifications supplied by quadratic root exchange. No finiteness of marked chambers is asserted or needed. At most two forward small transitions occur in (2), and the largest value of $h^{1,1}+h^{2,1}$ in this closure is 118.

## Actual Schoen realization

Take $A=B=\mathbf P^1\times\mathbf P^1$, of del Pezzo degree eight, and put $L_A=\mathcal O_A(1,1)$, $L_B=\mathcal O_B(1,1)$. Use the two-block data

\[
(a_1,b_1)=(6,6),\qquad(a_2,b_2)=(2,2).
\tag{3}
\]

The bundles in the Serre construction can be chosen as

\[
E_A=L_A\oplus L_A,\qquad E_B=L_B\oplus L_B.
\tag{4}
\]

Indeed, two general points of $A$ impose independent conditions on $|L_A|$ and do not lie on a common ruling fiber. The pencil of $(1,1)$ curves through them has those two points as its reduced transverse base locus. A basis of this pencil gives a regular section $\sigma_A$ of (4), with

\[
0\longrightarrow\mathcal O_A\xrightarrow{\sigma_A}E_A
\longrightarrow I_{Z_A}(2,2)\longrightarrow0.
\tag{5}
\]

In particular, $\det E_A=-K_A$, $c_2(E_A)=L_A^2=2$, and $h^0(E_A)=8$. The same holds on $B$. Both anticanonical pencil sections lift through (5), since $H^1(\mathcal O_A)=0$.

The canonical two-block smoothing theorem of [schoen-two-block-host.md](schoen-two-block-host.md) therefore applies. Blow down the eight selected sections of each rational elliptic surface to $A$ and $B$, flop one cross block of size $6\cdot2=12$, and contract the two diagonal blocks. Their total node count and exceptional rank are

\[
N=6\cdot6+2\cdot2=40,
\qquad r=(6+6-1)+(2+2-1)=14.
\]

These degree-eight product surfaces and pencils are among the del Pezzo presentations in that theorem. They give smooth Schoen representatives; the source deformation class is the original Schoen class.

The resulting general incidence is

\[
Z(s)\subset\mathbf P_A(E_A)\times B,
\qquad s\in H^0\bigl(\mathcal O_{\mathbf P_A(E_A)}(1)\boxtimes E_B\bigr).
\]

Since $\mathbf P_A(E_A)=A\times\mathbf P^1$ and its tautological class is $L_A+H_0$, this is exactly two equations of degree one in all five projective-line factors. Varying the tensor varies all 64 equation coefficients. Thus the actual smoothing is the general complete intersection $X$, rather than a variety identified only by Hodge numbers. The transition formula gives $(19-14,19+40-14)=(5,45)$.

## Primitive contraction and six-slot flop

Write $H_1,\ldots,H_5$ for the factor classes on $X$. Lefschetz gives $\operatorname{Pic}(X)=\bigoplus_i\mathbf ZH_i$. Fix an index $i$ and project away its coordinate. The two defining equations form a $2\times2$ matrix of sections of

\[
L=\mathcal O_{(\mathbf P^1)^4}(1,1,1,1).
\]

The determinant is a tetraquadric. The four matrix entries vanish transversely at

\[
\int_{(\mathbf P^1)^4}c_4(L^{\oplus4})
=\int(H_1+H_2+H_3+H_4)^4=24
\tag{6}
\]

points. These are its only singularities: transversality to the matrix-rank strata gives the ordinary $2\times2$ determinant node at each rank-zero point and smoothness at rank one. The incidence projection contracts exactly 24 disjoint $(-1,-1)$ curves of degree vector $e_i$. It is the small contraction defined by a divisor with coefficient zero at $H_i$ and positive coefficients at all other factors. Varying the determinant in the full tetraquadric linear system smooths the target to $Q$.

The five families of exceptional curves impose the five reverse inequalities on a nef divisor. The ambient classes are nef, so

\[
\operatorname{Nef}(X)=\sum_{i=1}^5\mathbf R_{\geq0}H_i.
\tag{7}
\]

An interior class is ample by the ambient embedding.

The coefficients of the two equations form a tensor with six two-dimensional slots: five coordinate slots and one equation slot. The opposite small resolution of a determinant replaces the forgotten coordinate slot by the old equation slot. Thus one obtains six varieties, according to the slot regarded as the equation slot. Every one has the same complete-intersection configuration. For a tensor in a common nonempty open set, all six are smooth and have the five determinant contractions just described. Their nef cones are their respective ambient orthants, and every primitive flop moves to another member of this six-model list.

This is the explicit kernel/cokernel incidence construction of [Brodie–Constantin–Lukas–Ruehle, §4](https://arxiv.org/abs/2112.12106), specialized here so that the two equation multidegrees agree. The argument controls abstract models; compositions returning to the same model can change its marking. By [Kawamata, *Flops connect minimal models*, Theorem 1](https://arxiv.org/abs/0704.1013), all projective terminal $\mathbf Q$-factorial minimal models are obtained by these elementary flops. Therefore the six models exhaust them, and all are smooth.

## Rank-two small face

Fix two omitted coordinates $u,v$ and retain the other three, with base

\[
B_0=(\mathbf P^1)^3,\qquad L_0=\mathcal O_{B_0}(1,1,1),\qquad l=c_1(L_0).
\]

The projection $p:X\to B_0$ has fibers given by two $(1,1)$ equations in $\mathbf P^1_u\times\mathbf P^1_v$, with their eight coefficients being general sections of $L_0$. Its generic fiber consists of two points. The connected-fiber contraction associated with the nef face is its Stein factorization

\[
X\xrightarrow{f}Z\xrightarrow{\pi}B_0.
\tag{8}
\]

The map $\pi$ is a finite flat double cover, with branch class $4l$. One direct calculation uses the relative Koszul resolution of $X$. The middle term $\mathcal O(-1,-1)\boxtimes L_0^{-1}$ is acyclic on the two omitted factors, while $\mathcal O(-2,-2)\boxtimes L_0^{-2}$ has only its second direct image, equal to $L_0^{-2}$. Hence

\[
p_*\mathcal O_X\simeq\mathcal O_{B_0}\oplus L_0^{-2},
\qquad R^jp_*\mathcal O_X=0\quad(j>0).
\tag{9}
\]

The splitting of the two summands can also be chosen by the trace map. The quadratic multiplication is a section of $L_0^4$, proving the branch assertion. The Stein target is normal because $X$ is normal. The map $f$ is birational.

It is important to use (8), not to discard the nef face because $p$ itself has degree two. The complete section ring of a pulled-back ample divisor on $B_0$ contains the second summand in (9) in sufficiently high degree, and its contraction is the birational map $f$.

### Exceptional fiber

At a base point the pair of bilinear forms is a tensor in a product of three two-dimensional spaces, indexed by the equation, $u$, and $v$. Two bilinear forms have a positive-dimensional common zero scheme exactly in the following cases, outside their smaller degeneracy strata.

* They have a common factor in $u$. The fiber is a line in the $v$ direction, of class $e_v$.
* They have a common factor in $v$. The fiber is a line in the $u$ direction, of class $e_u$.
* They are proportional, with common smooth $(1,1)$ equation. The fiber is a smooth rational curve of class $e_u+e_v$.

Each case is the rank-one locus of one of the three $2\times4$ flattenings of this tensor. Projectively it is a Segre $\mathbf P^1\times\mathbf P^3$ of dimension four and degree four in $\mathbf P^7$. The coefficient map embeds $B_0$ as a general projective transform of the Segre $(\mathbf P^1)^3$, of dimension three and degree six. Thus each locus meets the base transversely in

\[
4\cdot6=24
\tag{10}
\]

points. Equivalently, its Thom–Porteous class is $c_3(L_0^{\oplus4})=4l^3$, whose integral is 24.

The intersection of any two of the three flattening rank-one loci is the fully decomposable Segre $(\mathbf P^1)^3$ of dimension three in $\mathbf P^7$. A general transformed base avoids this locus. It also avoids the smaller strata, including a reducible common form in the proportional case. Consequently the three sets of 24 points are disjoint, and these are all positive-dimensional fibers. There are 72 pairwise disjoint smooth rational curves in total.

### Local contraction

All these curves have normal bundle $\mathcal O(-1)^{\oplus2}$. Here is a direct check that includes the mixed numerical class. For a proportional pair of equations, cancel the common equation in the normal sequence of its smooth $(1,1)$ curve $C$. The remaining sequence is

\[
0\longrightarrow N_{C/X}\longrightarrow\mathcal O_C^{\oplus3}
\longrightarrow\mathcal O_C(2)\longrightarrow0.
\tag{11}
\]

Transversality to the rank-one flattening says that the three first-order base directions span $H^0(\mathcal O_C(2))$. Hence $H^0(N_{C/X})=0$, and its degree is $-2$, forcing $N_{C/X}=\mathcal O(-1)^{\oplus2}$.

For a ruling line, the normal sequence is

\[
0\longrightarrow N_{C/X}\longrightarrow\mathcal O_C^{\oplus4}
\longrightarrow\mathcal O_C(1)^{\oplus2}\longrightarrow0.
\tag{12}
\]

The extra trivial summand is the normal direction in the omitted product surface. Its derivative, together with the three base directions, spans the four-dimensional space of sections on the right precisely by transversality to the relevant flattening locus. Again $H^0(N_{C/X})=0$ and degree $-2$ give the same normal bundle. The standard contraction of such a curve is an ordinary double point.

Away from these fibers, $f$ is an isomorphism, by properness, quasi-finiteness, and normality of the Stein target. It is therefore a small resolution of exactly 72 nodes. Both classes $e_u$ and $e_v$ occur, and all exceptional curves lie in their span, so its exceptional numerical rank is two.

Varying the branch section in $|L_0^4|$ smooths $Z$ to $W$. The transition formula gives $(h^{1,1},h^{2,1})=(5-2,45+72-2)=(3,115)$.

## Exhaustion of the small face

A divisor in (7) with exactly four positive coefficients has the primitive determinant contraction. One with exactly three positive coefficients has the rank-two contraction (8). With at most two positive coefficients, it is pulled back from a product of at most two projective lines and has cube zero, so it is not big and cannot define a birational contraction. All five positive coefficients give an ample divisor.

This exhausts every projective small contraction from each of the six models, including contractions of arbitrary relative Picard rank. The same generality conditions can be imposed simultaneously on all six models and all ten choices of omitted coordinate pair, since there are only finitely many such conditions. Every small target is nodal and has the displayed smoothing. The local smoothing class is unique by the accepted terminal Calabi–Yau deformation result in [small-smoothing-class.md](small-smoothing-class.md), so no other smoothing component produces a further class.

## Tetraquadric descendant

Let $Q\subset(\mathbf P^1)^4$ be general of degree $(2,2,2,2)$. Lefschetz gives its four factor classes as a Picard basis. Projecting away one coordinate writes its equation as

\[
a u_0^2+b u_0u_1+c u_1^2=0,
\qquad a,b,c\in H^0\bigl((\mathbf P^1)^3,\mathcal O(2,2,2)\bigr).
\tag{13}
\]

The Stein factor is a double cover with branch $b^2-4ac$ of degree $(4,4,4)$. The three coefficients vanish transversely at

\[
\int_{(\mathbf P^1)^3}\bigl(2H_1+2H_2+2H_3\bigr)^3=48
\tag{14}
\]

points. At these points the entire omitted $\mathbf P^1$ is contracted. In the three coefficient coordinates the double cover has equation $z^2=b^2-4ac$, an ordinary double point. The 48 exceptional curves have normal bundle $\mathcal O(-1)^{\oplus2}$ and one numerical class.

Each of the four directions provides such curves, so $\operatorname{Nef}(Q)$ is its ambient orthant. Every facet gives one of (13); any smaller face maps to a base of dimension at most two and is not big. Thus these are all small contractions.

Exchanging the two roots of (13) supplies the opposite small resolution as the same abstract tetraquadric. Every primitive flop therefore returns to $Q$, and Kawamata's theorem exhausts all projective minimal models. This is also the threefold instance of the explicit Wehler geometry studied by [Cantat–Oguiso, *Birational automorphism groups and the movable cone theorem for Calabi–Yau manifolds of Wehler type*](https://arxiv.org/abs/1107.5862). The present argument needs the root-exchange description and cone calculation, not a finite marked chamber claim.

Varying the branch divisor smooths each target to $W$. Formula (14) gives the Hodge change $(4,68)\to(3,115)$.

## Terminal double-cover class

Let $\pi:W\to B_0=(\mathbf P^1)^3$ be a smooth double cover branched along a smooth $R\in|\mathcal O(4,4,4)|$. Its covering line bundle is $\mathcal O(2,2,2)=-K_{B_0}$. Consequently $K_W=0$, and

\[
\pi_*\mathcal O_W=\mathcal O_{B_0}\oplus K_{B_0}
\]

gives $h^1(\mathcal O_W)=h^2(\mathcal O_W)=0$ and $h^3(\mathcal O_W)=1$.

The double-cover deformation splitting of [Cynk–van Straten, Proposition 2.1–2.2](https://arxiv.org/abs/math/0303329) is

\[
H^1(T_W)=H^1\bigl(T_{B_0}(-\log R)\bigr)
\oplus H^1(T_{B_0}\otimes K_{B_0}).
\tag{15}
\]

The second summand is $H^1(\Omega^2_{B_0})=0$. The base is rigid, so the first summand consists exactly of branch deformations modulo base automorphisms. Its dimension is

\[
h^0\bigl(\mathcal O_{B_0}(4,4,4)\bigr)-1-h^0(T_{B_0})
=125-1-9=115.
\tag{16}
\]

In particular, the smooth branch family is locally complete. Its Euler number is

\[
e(W)=2e(B_0)-e(R)=16-240=-224.
\tag{17}
\]

For the branch surface, $c_1(B_0)=2\sum H_i$, $c_2(B_0)=4\sum_{i<j}H_iH_j$, and $R=4\sum H_i$; adjunction gives $e(R)=\int_{B_0}R(c_2(B_0)-c_1(B_0)R+R^2)=240$. Equations (16)–(17) yield $h^{1,1}(W)=3$.

The three pulled-back factor classes therefore span $N^1(W)$. Fixing two base coordinates gives a genus-one curve over the remaining projective line, with degree vector twice the corresponding coordinate vector. These three families force the reverse nef inequalities. Hence the nef cone is exactly the orthant generated by the pulled-back factor classes. Every boundary class factors through a base of dimension at most two and has cube zero. There is no big boundary face, hence no projective small contraction and no first projective flop.

## Full deformation-class scope

The two complete-intersection families are locally complete. For $X$, put $P=(\mathbf P^1)^5$ and $L=\mathcal O_P(1,1,1,1,1)$. Koszul gives $h^0(L|_X)=32-2=30$, hence $h^0(N_{X/P})=60$. The terms $T_P(-L)$ are acyclic, while $T_P(-2L)$ has cohomology only in degree four. The tangent Koszul sequence consequently gives

\[
H^1(T_P|_X)=0,\qquad h^0(T_P|_X)=15.
\]

Thus polynomial equation variations surject onto $H^1(T_X)$, with dimension $60-15=45$. Lefschetz gives $h^{1,1}=5$. The polynomial Kodaira–Spencer map is surjective at every smooth member.

For the tetraquadric, the hypersurface tangent-normal sequence gives $H^1(T_{(\mathbf P^1)^4}|_Q)=0$, $h^0(N)=81-1=80$, and $h^0(T_{(\mathbf P^1)^4}|_Q)=12$. Hence its polynomial family is locally complete with $h^{2,1}=68$, and Lefschetz gives $h^{1,1}=4$. Equation (15) proves local completeness of the double-cover family as well. Unobstructedness turns these surjective Kodaira–Spencer maps into full local deformation charts.

Choose sufficiently general representatives in these complete families. The finite list of model and contraction constructions above gives every projective small-successor class after arbitrary finite flop chains. Apply the whole-class birational and small-transition transport from [birational-deformation-transport.md](birational-deformation-transport.md). Every such successor available from any member of $\mathcal D(X)$ is already represented by either $Q$ or $W$; every successor from any member of $\mathcal D(Q)$ is $W$; and $\mathcal D(W)$ has none. All birational model classes represented along the way remain within the same listed source class.

The explicit arrows realize every class in (2). Iterating the transported statements proves the asserted full forward closure, with no assumption that a special member retains its displayed ambient presentation. The conclusion is a closed Schoen descendant branch, not a claim that the other two-block host types or the three-/four-block descendants enter it.
