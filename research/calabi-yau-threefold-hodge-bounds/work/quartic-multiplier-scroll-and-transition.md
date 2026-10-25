# A quartic multiplier bound and its scroll

Date: 2026-10-25. Status: new quantitative and geometric restrictions on supported-cubic quartic values, pending separate mathematical review. The rectangular multiplier space has dimension at most its source codimension plus one. A nonscalar multiplier forces the residual points onto a rational normal scroll of that codimension. These statements concern restrictions of actual full-ring tangents, but do not prove that those restrictions detect every quartic equation. Changing the supporting residual point leaves a precise transition term in quartic relations involving only the linear and quadratic generators.

## Setting and result

Use the finite-base, exact cubic-quotient and residual-position setting of [quartic detection of a cubic-weight tangent](cubic-weight-quartic-detection.md). Choose three general linear parameters $S\subset R_1$, and write

$$
\mathscr A=R/(S),\qquad Z=Z_{\mathrm{base}}\sqcup\Gamma,
\qquad V=F_1=\mathscr A_1,\qquad a=\dim V,
\tag{1}
$$

$$
\beta=\operatorname{length}B>0,\qquad
M=\operatorname{length}Z_{\mathrm{base}}-\beta,
\qquad d=\operatorname{length}\Gamma.
\tag{2}
$$

Assume $a\ge3$, $d\ge2a-1$, and that the reduced residual points are in linear general position in $\mathbf P(V^*)$. Restriction embeds $V$ into the evaluation space on $\Gamma$. For a nonzero subspace $K\subset V$, put $k=\dim K$, $c=a-k$, and define

$$
\mathcal H(K,V)=
\{A\in\operatorname{Hom}_{\mathbf C}(K,V):
xA(y)=yA(x)\text{ on }\Gamma\text{ for all }x,y\in K\}.
\tag{3}
$$

Let $i:K\hookrightarrow V$ denote inclusion. Then

$$
\boxed{\dim\mathcal H(K,V)\le c+1,
\qquad \dim\bigl(\mathcal H(K,V)/\mathbf C i\bigr)\le c.}
\tag{4}
$$

If $A\in\mathcal H(K,V)$ is not a scalar multiple of $i$, then $c\ge1$ and

$$
\boxed{
\Gamma\text{ lies on a rational normal scroll of dimension }c
\text{ and degree }k=a-c\text{ in }\mathbf P(V^*).
}
\tag{5}
$$

A scroll with zero summands is allowed, so it can be a cone. When $c=1$, it is a smooth rational normal curve of degree $a-1$. Both statements include the values at common zeros of $K$; those values are not discarded.

For an actual weight-minus-three conormal map with zero cubic constants, supported primitive cubic lifts give maps in (3). If $M>0$ and $a>M$, their joint values, modulo cubic translations, lie in a vector space of dimension at most

$$
\boxed{\beta M.}
\tag{6}
$$

If $M=0$, the corresponding joint space for any fixed supporting residual point has dimension at most one modulo translations. In the smooth-or-cDV range $\beta\le5$, the established multiplicity estimate $M\le11\beta$ makes (6) at most $275$. These are bounds for the supported-cubic restrictions, not for $\ker c_3$ itself.

## Dimension of the rectangular space

A nonzero element of $V$ vanishes at at most $a-1$ residual points. Since $d\ge2a-1$, the product of two nonzero elements of $V$ cannot vanish on all of $\Gamma$: their zero sets together have size at most $2a-2<d$.

It follows that every nonzero $A\in\mathcal H(K,V)$ is injective. Indeed, if $0\ne x\in K$ and $A(x)=0$, then

$$
xA(y)=yA(x)=0\quad\text{on }\Gamma
\qquad(y\in K),
$$

so every $A(y)$ is zero by the preceding product property.

Here is a direct dimension argument. Select $k-1$ residual points whose evaluations on $K$ are independent, and choose $0\ne x\in K$ vanishing at those points. Such points exist because residual evaluation on $K$ is injective. At each selected point $p$, some $y\in K$ is nonzero, so the commutator gives $A(x)(p)=0$. Thus evaluation at this fixed $x$ defines

$$
\mathcal H(K,V)\longrightarrow
\{v\in V:v\text{ vanishes at the selected }k-1\text{ points}\}.
\tag{7}
$$

The map is injective by the previous paragraph. Linear general position makes its target have dimension $a-k+1=c+1$, proving (4). Inclusion supplies the stated one-dimensional scalar subspace. No assertion that a rectangular multiplier must be scalar was used.

## The scroll forced by a nonscalar map

Suppose $A$ is nonscalar. Every nonzero member of the pencil $s i+tA$ belongs to $\mathcal H(K,V)$ and is injective. It therefore defines a vector-bundle exact sequence on $\mathbf P^1$,

$$
0\longrightarrow K\otimes\mathcal O_{\mathbf P^1}(-1)
\xrightarrow{s i+tA}
V\otimes\mathcal O_{\mathbf P^1}
\longrightarrow\mathcal E\longrightarrow0.
\tag{8}
$$

The bundle $\mathcal E$ is globally generated, has rank $c$ and degree $k$, and the induced map $V\to H^0(\mathbf P^1,\mathcal E)$ is an isomorphism. The last assertion follows from $H^0(\mathcal O(-1))=H^1(\mathcal O(-1))=0$.

By the splitting theorem for vector bundles on the projective line,

$$
\mathcal E\simeq\bigoplus_{j=1}^{c}\mathcal O(n_j),
\qquad n_j\ge0,\qquad\sum_j n_j=k.
\tag{9}
$$

The primary source is [Grothendieck, *Sur la classification des fibrés holomorphes sur la sphère de Riemann*](https://math.berkeley.edu/~nadler/grothendieck.classification.pdf). The complete tautological system of this split bundle has image the rational normal scroll $\Sigma(n_1,\ldots,n_c)\subset\mathbf P(V^*)$. Explicitly, its coordinates in the $j$th block have the form

$$
u_j s^{n_j},\ u_j s^{n_j-1}t,\ \ldots,\ u_jt^{n_j}.
\tag{10}
$$

Its dimension is $c$ and its degree is $\sum n_j=k$. One can compute the degree by the projective-bundle formula; the tautological map is generically one-to-one because some $n_j$ is positive. Zero summands give the possible vertex of the cone.

To locate a residual point $p$, write $v_p\in V^*$ for its evaluation vector. If $i^*v_p\ne0$, the commutator equation says

$$
A^*v_p=\lambda_p i^*v_p
\tag{11}
$$

for some scalar $\lambda_p$. Hence $v_p$ annihilates the pencil member $A-\lambda_p i$, so it lies in the corresponding scroll fibre. If $i^*v_p=0$, it annihilates the member $i$ itself and lies in that fibre instead. This proves (5), including common zeros of $K$.

In particular, a codimension-one nonscalar map forces

$$
\dim\operatorname{span}\{xy|_\Gamma:x,y\in V\}=2a-1.
\tag{12}
$$

The upper bound comes from the rational normal curve, and equality follows because $d\ge2a-1$ distinct points impose independent conditions on its degree-$2a-2$ polynomials. Thus a larger residual quadratic-product rank excludes a nonscalar codimension-one map.

## Supported cubic values before the quadratic quotient

Take an actual $\varphi\in\operatorname{Hom}_R(I/I^2,R)_{-3}$ whose cubic constants vanish. It restricts to the flat linear-parameter quotient $\mathscr A=R/(S)$: the added parameter equations have zero value by degree. Call the resulting conormal map $\varphi_S$. Its value on every relation of weight at most three is zero.

The complete-intersection calculation identifies

$$
\mathscr A_2=F_2,\qquad
\mathscr A_3=F_3=\ker\operatorname{Tr},\qquad
\mathscr A_4=H^0(Z,4A).
\tag{13}
$$

Let $z\in F_3$ be a chosen primitive cubic lift and suppose $Kz=0$ already on $Z$. For polynomial representatives, $xz$ is then a quartic relation of $\mathscr A$ for every $x\in K$. Set

$$
A_z(x)=\varphi_S(xz)\in V.
\tag{14}
$$

The vanishing of the cubic constants makes this independent of a change of the cubic polynomial representative by a relation. Applying $\varphi_S$ to the actual identity $x(yz)-y(xz)=0$ gives

$$
xA_z(y)-yA_z(x)=0\quad\text{in }F_2.
\tag{15}
$$

Thus $A_z\in\mathcal H(K,V)$. No quadratic parameter has been imposed, so (15) has no possible multiple of that parameter to remove. This is why the dimension bound applies even when $\dim K=2$.

For $M>0$, the [base-supported lift construction](finite-base-multiplicity-sextic-vanishing.md#base-supported-cubic-lifts) chooses a linear lift of the whole primitive cubic space $C=H^0(B,3A)$ supported on $Z_{\mathrm{base}}$. A nonzero local residual ideal contains the local socle, so its trace can correct any chosen lift without changing its restriction to $B$. All these lifts have the common annihilator

$$
K=\ker[V\longrightarrow H^0(J_B(A))],
\qquad \operatorname{codim}_V K\le M.
\tag{16}
$$

The joint assignment belongs to $\operatorname{Hom}(C,\mathcal H(K,V))$. A cubic-generator translation changes it by $z\mapsto\ell(z)i$, for $\ell\in C^*$. Quotienting by those translations and applying (4) gives dimension at most $\beta\operatorname{codim}K\le\beta M$, proving (6).

When $M=0$, one has $Z_{\mathrm{base}}=B$. Its trace-zero cubic subspace has dimension $\beta-1$ and is annihilated by all of $V$. Its maps (14) are therefore scalar, by (4) with $K=V$. Normalize them away by a cubic translation. For one remaining primitive class, correct its trace at a fixed $p\in\Gamma$. Its common annihilator is $K_p=\ker\operatorname{ev}_p$, of codimension one. Equation (4) leaves at most one parameter after the remaining scalar translation. A nonscalar remaining map forces the rational normal curve in (12).

In this $M=0$ case, $V$ vanishes on all of $B$, so its quadratic-product rank is entirely residual. Writing $v=H^3$ and $\delta_2=\dim(R_2/R_1^2)$, the equality $\dim F_2=v-a$ shows that a nonscalar codimension-one map forces

$$
\delta_2=v-3a+1.
\tag{17}
$$

This is the maximal value permitted by the residual quadratic-product estimate. Strict inequality in (17) rules out a nonscalar row for each fixed $p$; it does not identify the scalar for different supporting points.

## The transition left by changing support

Continue with $M=0$. Choose a base cubic $b$ of trace one. Let $e_p$ be the residual cubic supported at $p$ with trace one, and define

$$
z_p=b-e_p,\qquad K_p=\ker\operatorname{ev}_p.
\tag{18}
$$

Each $z_p$ has the same primitive class in $C$. For two points,

$$
h_{pq}=z_p-z_q=e_q-e_p\in V F_2,
\tag{19}
$$

where membership follows from the exact cubic quotient: $h_{pq}$ restricts to zero on $B$. Represent $h_{pq}$ by a cubic polynomial in only the linear and quadratic generators. On $K_p\cap K_q$, the exact difference of the two maps is

$$
\boxed{
A_{z_p}(x)-A_{z_q}(x)
=\varphi_S(xh_{pq}),\qquad x\in K_p\cap K_q.
}
\tag{20}
$$

The right-hand side is the value on a quartic relation involving only those lower generators. Zero cubic constants make it independent of the chosen cubic polynomial representative of $h_{pq}$; they do not make it zero.

There is a useful conditional gluing statement. If every transition value in (20) vanishes, then the maps $A_{z_p}$ glue to a single linear map $A:V\to V$. To prove it, glue the maps on two distinct hyperplanes $K_p,K_q$. Any third hyperplane is spanned by its intersections with the first two because the corresponding three evaluation vectors are independent. Linear general position gives this independence, and then also gives agreement for every other hyperplane. The spaces $\bigwedge^2 K_p$ for three such hyperplanes span $\bigwedge^2V$, so (15) makes $A\in\mathcal H(V,V)$. Equation (4) makes $A$ scalar. A single cubic translation then removes these maps simultaneously.

Thus vanishing on the pure linear-and-quadratic quartic transition sector would close this support-gluing step. The subsequent [parameter-base cubic-kernel theorem](parameter-base-cubic-kernel-bound.md) supplies the missing $M=0$ compatibility: an identity using every residual support point makes scalar row constants agree, and localization on the residual Laurent components proves that these rows detect all reduced quartic values modulo translation. Under its explicit size hypotheses, the full-ring kernel has dimension at most three and vanishes when the general residual section is not on a rational normal curve. No such conclusion for $M>0$ is obtained here. The scroll conclusion itself concerns a residual finite section and is not asserted to lift to a scroll containing the threefold image.
