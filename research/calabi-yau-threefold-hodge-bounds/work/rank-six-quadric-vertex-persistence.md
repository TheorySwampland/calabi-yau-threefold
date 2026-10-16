# Persistence of a rank-six quadric vertex intersection

Batch-forty-two advance: [global section regeneration](global-section-quadric-regeneration.md) proves that five sections of a no-subpencil hull produce a genuine rank-six quadric. Its surviving curve support is exactly the full evaluation fixed curve. The Grassmannian example below realizes a rank-five elliptic quartic changing to a rank-six four-point vertex; this does not make the final vertex empty.

Date: 2026-10-16. Status: new deduction with a complete local argument and an explicit example; pending independent review. This note isolates an obstruction to the rank-six-quadric route. It does not establish or disprove the desired uniform bound.

## Local statement

Let $X\subset\mathbf P(V)$ be a smooth complex threefold, let $Q$ be a rank-six quadric containing $X$, and let $R\subset V$ be the radical of its symmetric bilinear form. Suppose that

$$
p\in X\cap\mathbf P(R),\qquad
\widehat T_pX\cap R=\mathbf Cp.
\tag{1}
$$

Here $\widehat T_pX$ denotes the four-dimensional affine tangent space to the cone over $X$. Condition (1) holds whenever the scheme $X\cap\mathbf P(R)$ is reduced and zero-dimensional at $p$.

For every sufficiently small analytic family of rank-six quadrics $Q_t$ containing the fixed $X$ and passing through $Q$, there is a unique nearby point $p(t)$ in the vertex of $Q_t$ and on $X$. The point depends holomorphically on $t$. Thus a clean isolated vertex intersection persists under constant-rank deformations through quadrics containing $X$.

To prove this, the image of $\widehat T_pX$ in $V/R$ is three-dimensional by (1). It is isotropic for the induced nondegenerate quadratic form. Indeed, $Q$ vanishes on $X$ and its differential vanishes at $p$, so the quadratic term along the tangent space vanishes. The image is therefore maximal isotropic in the six-dimensional quadratic space $V/R$.

Locally in the parameter, analytically trivialize the constant-rank quadratic forms and choose linear forms $u_i(t),v_i(t)$ such that

$$
Q_t=\sum_{i=1}^3u_i(t)v_i(t).
\tag{2}
$$

Choose the isotropic splitting so that $du_1(0),du_2(0),du_3(0)$ restrict to a basis of $T_p^*X$. Work in an affine projective chart containing $p$. The implicit function theorem gives a unique nearby $p(t)\in X$ satisfying

$$
u_1(t)(p(t))=u_2(t)(p(t))=u_3(t)(p(t))=0.
$$

The $u_i(t)$ are local coordinates on $X$ near $p(t)$. Because $Q_t|_X=0$, equation (2), expressed in those local coordinates, gives

$$
0=\sum_{i=1}^3 u_i v_i(u,t).
$$

Its linear term at $u=0$ is $\sum_i u_i v_i(0,t)$; hence every $v_i(0,t)$ vanishes. Therefore all six linear forms in (2) vanish at $p(t)$, which says precisely that $p(t)$ belongs to the vertex of $Q_t$. Every nearby vertex point satisfies the three $u_i=0$, so uniqueness follows as well. This is an analytic persistence statement, stronger than a first-order tangent calculation.

## Component consequence

Let $B$ be an irreducible component of the rank-at-most-six locus in $\mathbf P H^0(\mathcal I_X(2))$, with generic rank six. If a smooth point $[Q]\in B$ of rank six has an intersection point satisfying (1), every quadric parametrized by $B$ has a vertex meeting $X$.

The local statement gives a nonempty analytic open subset of $B$ consisting of such quadrics. The bad locus is Zariski closed: it is the image of the projective incidence correspondence

$$
\{(x,[Q'])\in X\times B: Q'(x,-)=0\}\longrightarrow B.
$$

An analytic open subset of an irreducible complex algebraic variety is Zariski dense, so the closed bad locus is all of $B$. This argument includes special members of lower rank.

In particular, a positive dimension estimate for the rank-six locus does not imply the existence of a vertex-free member. Removing a clean vertex point by varying a quadric within its component is impossible in this situation.

## Calabi–Yau example

Let $W$ be a five-dimensional complex vector space and let

$$
G=\operatorname{Gr}(2,W)\subset\mathbf P(\wedge^2W)=\mathbf P^9.
$$

Write $H$ for the Plücker class. The Plücker quadrics form a five-dimensional vector space, parametrized by

$$
P_v(x)=v\wedge x\wedge x\in\det W,
\qquad v\in W.
\tag{3}
$$

For $v\ne0$, this quadratic form has rank six and radical $v\wedge W$. Thus its vertex is a $\mathbf P^3$ contained in $G$. The identification (3) and rank-six assertion appear in [Iliev–Manivel, *Fano manifolds of degree ten and EPW sextics*, §2.1](https://www.numdam.org/item/10.24033/asens.2146.pdf). The complete-intersection construction and component calculation below are deductions here.

Choose a general hyperplane $H_0=\mathbf P(\ker\omega)\subset\mathbf P(\wedge^2W)$, where $\omega\in\wedge^2W^*$ has rank four, and choose two general quadrics $Q_1,Q_2$ in $H_0\simeq\mathbf P^8$. Set

$$
X=G\cap H_0\cap Q_1\cap Q_2\subset\mathbf P^8.
\tag{4}
$$

Bertini gives smoothness. Since $K_G=-5H$, adjunction gives $K_X=0$. Weak Lefschetz gives $h^1(\mathcal O_X)=h^2(\mathcal O_X)=0$, and the Picard restriction theorem gives $\operatorname{Pic}(X)=\mathbf ZH$. Hence (4) is a smooth strict Calabi–Yau threefold with primitive very ample polarization. Its degree and section count are

$$
d=H^3=5\cdot1\cdot2\cdot2=20,
\qquad r=h^0(X,H)=9.
$$

Consequently $c=c_2(X)H=12r-2d=68$. In the notation $a=r-4$ and $d=3a+t$, the example has $(a,t)=(5,5)$ and $c>2d$.

Write $\ker\omega=\mathbf Cv_0$. For $[v]\ne[v_0]$, the hyperplane $H_0$ cuts the radical $v\wedge W$ in a three-dimensional vector space. Therefore $P_v|_{H_0}$ still has rank six, with vertex

$$
\mathbf P^2_v=\mathbf P(v\wedge W)\cap H_0\subset G\cap H_0.
$$

Its intersection with $X$ is cut out by the two quadrics $Q_1|_{\mathbf P^2_v}$ and $Q_2|_{\mathbf P^2_v}$. It is always nonempty; for general $v,Q_1,Q_2$ it consists of four reduced points. Every such point satisfies (1).

At the exceptional parameter $[v_0]$, the radical $v_0\wedge W$ is contained in $H_0$. The induced hyperplane in the nondegenerate six-dimensional quotient is nonisotropic because the induced alternating form on $W/\mathbf Cv_0$ is nondegenerate. The restriction $P_{v_0}|_{H_0}$ has rank five and vertex $\mathbf P^3$; its intersection with $X$ is generally a smooth intersection of two quadrics in $\mathbf P^3$. Thus the Plücker parameter space $\mathbf P(W)\simeq\mathbf P^4$ is generically rank six, with one rank-five member.

This $\mathbf P^4$ is an actual irreducible component of the rank-at-most-six locus, not merely a subfamily. Indeed, the space of quadratic equations of $X$ in $H_0$ has dimension seven:

$$
H^0(\mathcal I_{X/H_0}(2))
=\langle P_v|_{H_0}:v\in W\rangle
\oplus\langle Q_1,Q_2\rangle.
\tag{5}
$$

At a general rank-six Plücker quadric with radical $R_v$ of dimension three, the tangent condition for a quadratic form $B$ to preserve rank at most six to first order is

$$
B|_{R_v\times R_v}=0.
\tag{6}
$$

All five Plücker quadrics restrict to zero on $R_v$, since $\mathbf P(R_v)\subset G$. The restrictions of general $Q_1,Q_2$ to $R_v$ are linearly independent. Thus the kernel of (6) inside the seven-dimensional space (5) is exactly the five-dimensional Plücker subspace. The projective Zariski tangent space to the rank locus consequently has dimension four. Since it contains the displayed $\mathbf P^4$, the rank locus is smooth of dimension four at this point and the displayed $\mathbf P^4$ is an irreducible component.

This example therefore supplies a component of rank-at-most-six quadrics, generically rank six, every member of which has its vertex meeting a smooth strict Calabi–Yau threefold with Picard group $\mathbf ZH$.

## Remaining gap

The example disproves the assertion that the general member of an arbitrary known rank-six component must have vertex disjoint from $X$. It does not show that all rank-six components for (4) have this property, and does not rule out vertex-free quadrics in another component. Its fixed degree also gives no obstruction to a uniform bound.

For the [primitive low-rank quadric bound](primitive-low-rank-quadric-bound.md), the missing global input is the existence of at least one component containing a vertex-free quadric, or a separate construction that controls the contribution of a vertex meeting $X$. An expected-dimension lower bound for the whole rank locus, even a bound growing with the embedding dimension, does not by itself supply either input. A clean isolated vertex intersection can persist throughout a whole component, as both the local lemma and (4) demonstrate. The [clean finite-intersection spinor calculation](clean-vertex-spinor-defect.md) identifies the precise sheaf and Chern-class defects in that case, without bounding their size.
