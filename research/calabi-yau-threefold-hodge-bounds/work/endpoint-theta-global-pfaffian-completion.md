# Endpoint theta global Pfaffian completion

Date: 2026-10-23. Status: conditional theorem for the all-rank-at-most-six theta branch, pending separate mathematical review. Coupling the different theta stars produces one common vertex curve, a common hyperplane factor, and a completed skew matrix of linear forms. Its entry-space bound, together with the companion residual-series theorem, bounds the full positive-dimensional entry-base cycle by degree three. The rank-eight branch and contracted common curves are not excluded.

## Result

Use the notation of [the theta-pencil construction](endpoint-theta-pencil-rank-eight-family.md) and [the fixed-star common-vertex theorem](endpoint-theta-rank-six-common-vertex.md). In particular,

$$
\dim V=b+4,\qquad U=\langle\ell_1,\ell_2\rangle,
\qquad T=H^0(C,A-E),\qquad n=\dim T,
$$

where $k=\deg E\le b+6$, $f,g$ generate the gonality pencil, and $H$ denotes the pullback of $\mathcal O_Z(1)$ to $X$. The unique quadratic lift defines an alternating linear map

$$
q:\bigwedge^2T\longrightarrow I_Z(2),\qquad
q(s,t)|_C=(fs)(gt)-(gs)(ft).
\tag{1}
$$

Assume every $q(s,t)$ has rank at most six and that no rank-six member has finite coordinate base on the smooth source $X$. The established absence of nonzero rank-at-most-four quadrics and the fixed-star theorem apply throughout.

Then there is an integral curve $\Gamma_X\subset X$ in the vertex of every $q(s,t)$, and a fixed line $\mathbf C\ell\subset U$ contained in every general fixed-star compression space $W_0(s)$. Set

$$
J=\ker\bigl(V\longrightarrow H^0(\Gamma_X,H|_{\Gamma_X})\bigr).
$$

There are linear maps $F,G:T\to J$ and an alternating linear map $R:\bigwedge^2T\to J$ such that

$$
F_s|_C=fs,\qquad G_s|_C=gs,
\qquad q(s,t)=F_sG_t-G_sF_t-\ell R(s,t).
\tag{2}
$$

For a basis $t_1,\ldots,t_n$ of $T$, form the skew matrix

$$
M=\begin{pmatrix}
0&\ell&\mathbf F^{\mathsf t}\\
-\ell&0&\mathbf G^{\mathsf t}\\
-\mathbf F&-\mathbf G&(R_{ij})
\end{pmatrix},
\qquad
\mathbf F=(F_1,\ldots,F_n)^{\mathsf t},\quad
\mathbf G=(G_1,\ldots,G_n)^{\mathsf t},\quad
R_{ij}=R(t_i,t_j).
\tag{3}
$$

Every $4\times4$ Pfaffian of $M$ belongs to $I_Z(2)$. If $J_0\subseteq J$ is the span of its entries, then

$$
\dim J_0\ge2n+1,\qquad
2n\le b+2,\qquad
\dim\mathbf P(J_0^\perp)\le b+2-2n.
\tag{4}
$$

Thus the linear entry base $\mathbf P(J_0^\perp)$ containing the common curve's image has dimension at most four when $b$ is even, and at most three when $b$ is odd.

Let $F_T$ be the fixed divisor of $|A-E|$, put $f_T=\deg F_T$, and let $B=V_Z(J_0)$ be the full entry-base scheme. Then

$$
\dim B\le1,\qquad B\cap C=F_T\quad\text{scheme-theoretically},
\qquad \deg[B]_1\le f_T\le3.
\tag{5}
$$

Here $[B]_1$ includes the generic multiplicity of every positive-dimensional component. The final inequality uses [the residual birationality theorem](endpoint-theta-residual-birationality.md), which applies independently to every gonality pencil.

With the pencil-trick defect $\varepsilon=2n+k-2(b+2)\ge0$, the completed family further gives

$$
k-\varepsilon\ge b+2,\qquad
f_T+\varepsilon\le3,\qquad f_T+2\varepsilon\le4.
\tag{6}
$$

If $B$ has a curve component, these strengthen to $2n\le b+1$, $k-\varepsilon\ge b+3$, and $f_T+2\varepsilon\le3$. In that case $f_T=3$ forces $b$ odd, $\varepsilon=0$, $k=b+3$, and the entire entry base $B$ lies in a projective line. The numerical conclusions use the entire Pfaffian completion, rather than only the original decomposable theta quadrics.

A general four-dimensional subspace $W\subset N$ gives a rank-six Pfaffian relation $q_W$. Its six supporting sections generate the full entry ideal at every generic base-curve point on $X$, including null curves. Thus its positive-degree base cycle has total degree at most three. Outside the entry base, it has only finitely many reduced base points, all lying over $Z_{\mathrm{sm}}$. Their exceptional planes all map to the same ruling of $Q^4=\operatorname{Gr}(2,W^*)$. The tautological dual spinor has zero second-Chern degree on every such plane. These assertions use the [general-pencil order cutoff](general-pencil-curve-evaluation-cutoff.md) and are proved below.

## One common curve for every star

For general $s$, the fixed-star theorem gives a three-dimensional space

$$
W_0(s)\subset U+\langle fs,gs\rangle
$$

and an integral common vertex curve of that star on $X$. The image of $W_0(s)$ modulo $U$ is $\langle fs,gs\rangle$, and $W_0(s)\cap U$ is a line. A general rank-six member of the star has support containing $W_0(s)$. The complete base of $W_0(s)$ on $X$ has dimension at most one, by the same divisor restriction used in the fixed-star theorem.

Fix one general $s_0$. For general $t$, the quadric $q(s_0,t)$ has rank six and its support contains $W_0(s_0)$. Every star-$t$ common vertex curve is therefore an integral component of the fixed curve scheme

$$
B_{s_0}=V_X(W_0(s_0)).
$$

There are only finitely many such components. For each component $\Gamma_i$, the condition

$$
\Gamma_i\subseteq\operatorname{Vert}(q(t,u))
\quad\text{for every }u\in T
\tag{7}
$$

is linear in $t$: contraction of the bilinear tensor $q$ and restriction of each resulting polar linear form to $\Gamma_i$ are linear operations. The corresponding linear subspaces of $T$ cover a dense open subset. Over $\mathbf C$, a finite union of proper linear subspaces cannot do this. Consequently (7) holds for every $t$ for at least one component. This component is the required $\Gamma_X$.

This proof does not require an algebraic choice of a common curve in each star, nor does it identify the entire coordinate base with one integral curve.

## One hyperplane and linear determinant lifts

For general $s$, the common vertex property and a general rank-six member of the star imply $W_0(s)\subset J$. Consequently $J\cap U$ contains a line.

It cannot equal $U$. Otherwise $\Gamma_X$ would lie in the smooth double-hyperplane curve $C_X$. Since both are integral curves, it would equal $C_X$, whereas the images $fs,gs$ of $W_0(s)$ do not vanish identically on $C$. This also excludes a contracted curve in $V_X(U)$, because that complete intersection is the smooth curve over which the ample-model morphism is an isomorphism. Hence

$$
J\cap U=\mathbf C\ell,
\qquad W_0(s)\cap U=\mathbf C\ell.
\tag{8}
$$

The projection $J/\mathbf C\ell\to V/U$ is injective. Its image contains $fs,gs$ for general $s$, and hence contains $fT+gT$ by linearity. It therefore gives unique linear lifts of multiplication by $f,g$ to $J/\mathbf C\ell$. Choose a linear splitting into $J$ to obtain $F,G$.

For general $s,t$, the determinant in (1) has rank four. The two planes

$$
E_s=\langle F_s,G_s\rangle\bmod\ell,
\qquad E_t=\langle F_t,G_t\rangle\bmod\ell
$$

in $V/\mathbf C\ell$ are then disjoint. Both star compressions give

$$
q(s,t)\bmod\ell\ \in\ (E_s\cdot(V/\mathbf C\ell))
\cap(E_t\cdot(V/\mathbf C\ell))=E_sE_t.
$$

The equality is the degree-two intersection formula for ideals generated by disjoint linear subspaces. In particular this reduced quadric lies in $\operatorname{Sym}^2(J/\mathbf C\ell)$. The injection from (8), and therefore its symmetric square, identifies it uniquely with the determinant $F_sG_t-G_sF_t$. Polynomial continuation gives the same statement for all $s,t$.

The difference is uniquely divisible by $\ell$ in the ambient symmetric algebra, producing the alternating linear map $R$. Since every polar form of $q(s,t)$ vanishes on $\Gamma_X$, the quadric belongs to $\operatorname{Sym}^2J$. Its determinant term belongs there as well. Thus $\ell R(s,t)\in\operatorname{Sym}^2J$, and $R(s,t)\in J$. This proves (2).

## Pfaffian completion

The Pfaffian of (3) on indices $0,1,i,j$ equals

$$
\ell R_{ij}-F_iG_j+F_jG_i=-q(t_i,t_j).
$$

In the function field of $Z$, where $\ell\ne0$, equation (2) gives

$$
R_{ij}=\frac{F_iG_j-F_jG_i}{\ell}.
$$

Therefore $M$ has rank two there. Every $4\times4$ Pfaffian vanishes in the function field and hence in the integral homogeneous coordinate ring of $Z$. Besides the original theta quadrics, this gives

$$
\begin{aligned}
F_iR_{jk}-F_jR_{ik}+F_kR_{ij}&\in I_Z(2),\\
G_iR_{jk}-G_jR_{ik}+G_kR_{ij}&\in I_Z(2),\\
R_{ij}R_{kl}-R_{ik}R_{jl}+R_{il}R_{jk}&\in I_Z(2).
\end{aligned}
\tag{9}
$$

Each is a sum of three products and has rank at most six. Every supporting form belongs to $J_0$, so the completed family still has $\Gamma_X$ in its common vertex. The matrix also defines a rational map $Z\dashrightarrow\operatorname{Gr}(2,n+2)$ through its Plücker coordinates. No extension of that rational map to a locally free sheaf on all of $X$ is needed here.

## The entry map has no decomposable kernel

Let $N=\mathbf C^2\oplus T$ and let

$$
\Phi:\bigwedge^2N\longrightarrow J_0
$$

be the map specified by the entries of $M$. For every nonzero $c=(x,y,t)\in N$, the row $\Phi(c,-)$ spans at least two independent linear forms. If $t\ne0$, its first two entries modulo $U$ are $-ft,-gt$, which are independent. If $t=0$, its entries indexed by $T$ reduce modulo $U$ to multiplication by $xf+yg$, an injective map on the $n$-dimensional space $T$.

Suppose $a,b\in N$ are independent and $\Phi(a\wedge b)=0$. The completed Pfaffians on $a,b,c,d$ show that all $2\times2$ minors of the two rows $\Phi(a,-),\Phi(b,-)$ lie in $I_Z(2)$. Each such minor has rank at most four. The minimum-selector obstruction therefore makes every minor zero as an ambient polynomial.

The two rows are proportional over the fraction field of $\operatorname{Sym}V$. A row spanning at least two independent linear forms has greatest common divisor one. Unique factorization consequently makes the proportionality factor a polynomial, and equality of degrees makes it constant. A nonzero constant combination of $a,b$ would then give a zero row, contradicting the preceding paragraph. Thus

$$
\mathbf P(\ker\Phi)\cap\operatorname{Gr}(2,N)=\varnothing.
\tag{10}
$$

The projective dimension theorem, with $\dim\operatorname{Gr}(2,n+2)=2n$, now gives

$$
\operatorname{rank}\Phi\ge2n+1.
\tag{11}
$$

Since $J_0\subseteq J$ and (8) makes $J$ a proper subspace of $V$, one has $\dim J\le b+3$. This proves (4). If the image of $\Gamma_X$ is a curve, its linear span has dimension at least one, so $\dim J\le b+2$. This gives the stronger inequality $2n\le b+1$ in (6).

## The full entry base cuts out the fixed divisor

For general $s$, the three sections $\ell,F_s,G_s$ span $W_0(s)$. Thus $J_0$ contains that space, so its complete base $B$ has dimension at most one. It also lies in the hyperplane $\ell=0$.

The restrictions of all $F_i,G_i$ to $C$ generate precisely the ideal of $F_T$: their ideal is generated by $fT+gT$, and $(f,g)$ is basepoint-free. Every $R_{ij}|_C$ belongs to the same ideal. To check this with multiplicity, work near a point of the smooth curve $C$, trivialize $\mathcal O_Z(1)$, and choose a local derivation $\partial$ with $\partial\ell=1$. This is possible because $\ell$ is part of a regular coordinate system along $C$. Differentiate (2), which is zero in $\mathcal O_Z$:

$$
R_{ij}|_C=
\bigl((\partial F_i)G_j+F_i(\partial G_j)
-(\partial F_j)G_i-F_j(\partial G_i)\bigr)|_C.
\tag{12}
$$

Every term on the right contains the restriction of an $F_i$ or $G_i$, so it belongs to the ideal of $F_T$. Therefore

$$
\mathcal I_B\mathcal O_C=\mathcal I_{F_T},
\tag{13}
$$

proving the scheme-theoretic equality in (5).

Choose $u\in U$ independent of $\ell$. The hyperplane $u=0$ cuts $B$ in the finite scheme $F_T$. It contains no curve component of $B$. The Hilbert-polynomial sequence for multiplication by $u$ gives

$$
\operatorname{length}(B\cap V(u))
=\deg[B]_1+\operatorname{length}(0:_{\mathcal O_B}u)
\ge\deg[B]_1.
\tag{14}
$$

The possible kernel is zero-dimensional, so embedded zero-dimensional terms do not invalidate the inequality. The companion residual theorem gives $f_T\le3$, completing (5). This controls the entire positive-dimensional base cycle, including its generic multiplicity, rather than only one chosen common vertex curve.

## Numerical refinement

The [residual-series theorem](endpoint-theta-residual-birationality.md) gives

$$
\varepsilon=2n+k-2(b+2)\ge0,\qquad
\varepsilon\equiv k\pmod2,\qquad
f_T+\varepsilon\le3,\qquad
k+f_T+\varepsilon\le b+6.
\tag{15}
$$

The bound $2n\le b+2$ from (4) is exactly $k-\varepsilon\ge b+2$. Substitution into (15) gives $f_T+2\varepsilon\le4$.

If $B$ has a curve component, its linear span has dimension at least one. Thus $\dim J_0\le b+2$, so (11) gives $2n\le b+1$. This is $k-\varepsilon\ge b+3$, and now (15) yields $f_T+2\varepsilon\le3$.

If additionally $f_T=3$, the last inequality forces $\varepsilon=0$. The lower bound on $k$ and (15) then force $k=b+3$. Since $\varepsilon\equiv k\pmod2$, $b$ is odd. One has $n=(b+1)/2$ and $\dim J_0=b+2$. Hence $\mathbf P(J_0^\perp)$ is a projective line containing the full entry base $B$.

## Generation by a general four-plane

Let $B_X$ denote the entry base on $X$. At the generic point of any integral curve component, its ideal $I$ has finite colength in the two-dimensional regular local ring $R=\mathcal O_{X,\eta_\Gamma}$. It contains $\ell$. The [general-pencil cutoff](general-pencil-curve-evaluation-cutoff.md#result) gives

$$
\operatorname{ord}_{\mathfrak m}I\le2,
\qquad \mu_R(I)\le\operatorname{ord}_{\mathfrak m}I+1\le3.
\tag{16}
$$

The middle inequality is the ideal case of the Hilbert–Burch determinant-order estimate in that note. For positive-image curves, $\ell$ is a regular parameter and $\mu_R(I)=2$.

The following elementary restriction lemma applies. Suppose a skew matrix with entries generating an ideal $I$ has $\mu(I)\le3$. For a general four-plane $W\subset N$, its six restricted entries generate $I$. Indeed, reduction modulo $\mathfrak m I$ gives a surjection

$$
\bigwedge^2N\otimes k(\Gamma)\longrightarrow I/\mathfrak m I.
$$

Failure of the restricted map to be surjective is detected by a nonzero functional $\lambda\in(I/\mathfrak m I)^*$. The corresponding nonzero alternating form $\omega_\lambda$ on $N$ must vanish on $\bigwedge^2W$.

For any nonzero alternating form on $N$, its totally isotropic four-plane locus has codimension at least three in $\operatorname{Gr}(4,N)$. To see the bound, let its rank be $2r$ and let $a$ be the dimension of the image of $W$ in the symplectic quotient by its radical. The stratum with this value of $a$ has codimension

$$
(4-a)(2r-a)+\frac{a(a-1)}2,
\qquad a\le\min(4,r).
\tag{17}
$$

The minimum is three for rank two, five for rank four, and at least six for larger rank. Since the projective parameter space of $\lambda$ has dimension at most two, its union of isotropic loci is a proper closed subset. A general restriction is therefore surjective modulo $\mathfrak m I$, and Nakayama gives equality of the ideals. The resulting nonempty open condition can be imposed on constant complex four-planes and simultaneously for the finitely many base-curve components.

Apply this lemma to $M$. Its Pfaffian on $W$ is a relation of rank at most six. A rank-six restriction exists: take $W=\langle e_0,e_1,s,t\rangle$ from a rank-six member of the original theta family. Rank six is consequently a nonempty open condition on $\operatorname{Gr}(4,N)$. For such a restriction, its six entry forms are independent and span its full support. Hence the selected quadric's full coordinate ideal agrees with the entry ideal at every generic curve point of $B_X$.

The bound in (16) is material. For example, the rank-two matrix represented by

$$
e_0\wedge(x^3e_1+x^2ye_2+xy^2e_3+y^3e_4)
$$

over $\mathbf C[[x,y]]$ has entry ideal $(x,y)^3$ with four generators. Every restriction to a four-plane has at most three independent leading entry classes, so it cannot generate that ideal. The order-two cutoff excludes precisely this type of obstruction here.

## Additional base points and their ruling

Away from $B$, the matrix $M$ has rank two and defines a rank-two quotient $\mathcal E$ of $N\otimes\mathcal O$. The coordinate base of the restricted Pfaffian is the rank-at-most-one locus of

$$
W\otimes\mathcal O\longrightarrow\mathcal E.
\tag{18}
$$

For fixed $z\notin B$, this condition has codimension three in $\operatorname{Gr}(4,N)$. The rank-zero condition has codimension eight. Incidence therefore shows that a general $W$ has at most finitely many additional base points, avoids $\operatorname{Sing}Z\setminus B$, and has no rank-zero point outside $B$.

Those additional points are reduced. On the rank-one stratum, variations of $W$ surject onto the normal space

$$
\operatorname{Hom}\bigl(\ker(W\to\mathcal E_z),
\operatorname{coker}(W\to\mathcal E_z)\bigr),
$$

which has dimension three. Thus the universal rank-one degeneracy locus is smooth over the smooth source in the required transverse directions. Generic smoothness in characteristic zero makes the general zero-dimensional fibre reduced.

Near an additional point $p$, pivot a unit in (18). Its three residual entries $x,y,z$ form regular parameters. After constant changes of bases at $p$, the first-order matrix is

$$
\begin{pmatrix}
1&0&0&0\\
0&x&y&z
\end{pmatrix}.
\tag{19}
$$

The coordinate ideal is the maximal ideal. Blowing up $p$ gives an exceptional $\mathbf P^2$, and the restricted Plücker map sends it isomorphically to

$$
\mathcal A_{\lambda_p}
=\{P\in\operatorname{Gr}(2,W^*):\lambda_p\subset P\},
\qquad
\lambda_p=\operatorname{im}(\mathcal E_p^*\to W^*).
\tag{20}
$$

Every plane in (20) belongs to the same intrinsic ruling: the ruling of two-planes containing a fixed line. This assertion is independent of the point and of local trivializations.

Let $\mathcal S$ and $\mathcal Q$ be the tautological subbundle and quotient on $\operatorname{Gr}(2,W^*)$. On each exceptional image plane,

$$
\mathcal S^*|_{\mathcal A_{\lambda_p}}
\cong\mathcal O\oplus\mathcal O(1),
\qquad
\mathcal Q|_{\mathcal A_{\lambda_p}}
\cong T_{\mathbf P^2}(-1).
\tag{21}
$$

Consequently their second-Chern degrees there are zero and one, respectively. The single global choice $\mathcal S^*$ has zero exceptional-plane contribution over every additional point outside $B$. No assertion about its contribution over the original entry base is made.

There are no other curve components of the selected coordinate base. At each old curve its generic ideal agrees with the entry ideal, so its cycle agrees with $[B_X]_1$. Pushing forward the positive-degree part to $Z$ and using (5) gives total degree at most three; null components have $H$-degree zero.

## The fixed hull at a local complete intersection

Let $\mathcal E_M$ be the reflexive hull of the rank-two image of the completed matrix $M$. At any closed point $p\in X$, suppose its full entry ideal is

$$
I_M=(x,y)\subset\mathcal O_{X,p},
\tag{22}
$$

where $x,y$ form a regular sequence. Then $\mathcal E_M$ is locally free at $p$. The curve defined by (22) may be singular or nonreduced.

Choose two actual entries of $M$ whose classes generate $I_M/\mathfrak m_pI_M$. Their two pairs of section vectors involve at most four vectors; extend their span to a four-plane $W$. Its six restricted entries generate $I_M$ by Nakayama. This generation condition is open in $W$, so it can also be imposed with rank six.

The four-section image has the same reflexive hull as the original image: the two images agree at every height-one prime, because their determinant ideal there is the unit ideal. Apply the accepted [Plücker normal form at a singular point](integral-lci-curve-vertex-degree-bound.md#normal-form-at-a-singular-point). An invertible local congruence puts the six coordinates in the form

$$
(a,b,0,0,0,0),\qquad (a,b)=I_M.
\tag{23}
$$

Both rank-two reflexive hulls of this four-section presentation are free. In particular its image hull, and therefore the fixed completed-matrix hull $\mathcal E_M$, is free at $p$.

Thus the singular support of $\mathcal E_M$ is confined to points where the full entry base is not a pure local complete-intersection curve. Smoothness or reducedness of that curve is unnecessary; the conclusion also applies at null-curve points satisfying (22). No bound on pullback point charges is inferred from the intrinsic complexity of the base on $Z$.

## Continuation

The [rank-six closure](endpoint-theta-rank-six-closure.md) now proves uniform Hodge boundedness for the all-rank-at-most-six endpoint branch, pending separate mathematical review. It uses the fixed completed hull to obtain $k\le Hc_2(E)\le k+f_T$ and many sections, then makes two actual four-section regenerations. The resulting bound $k\le44$ contradicts $k-\varepsilon\ge b+2\ge244$, unless a finite-source or surface-projection case already supplies its Hodge bound. The argument does not combine this special family's chirality statement with whole-component $\gamma=0$, and does not need to eliminate every contracted curve or compare all exceptional point charges.

Further scheme and charge information is recorded in the [entry-plane classification](endpoint-theta-entry-plane-scheme.md), which improves the positive-cycle bound to two, and the [planar hull point-charge lemma](endpoint-theta-planar-hull-point-charge.md). The [finite-entry volume theorem](endpoint-finite-entry-base-volume-bound.md) strengthens general four-plane selection to equality of integral closures near the entire original entry base and gives $H^3\le3984$ when that base is finite on $Z$. The rank-eight theta alternative remains outside the rank-six closure.
