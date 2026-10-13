# Anticanonical degree-six cover

Date: 2026-10-14. Status: a construction and a conditional node bound with complete derivations; pending independent review.

There is a smooth connected Fano fourfold whose complete anticanonical morphism is a finite flat cover of $\mathbb P^4$ of degree six. Thus degree four is not a general upper bound for finite anticanonical morphisms of smooth Fano fourfolds. Nevertheless, for nodal anticanonical hypersurfaces in this example, a projective small resolution with a one-dimensional whole relation space has at most three exceptional curves. No actual three-node circuit is constructed here.

## Construction

Let

\[
W=\mathbb P^2\times\mathbb P^2,\qquad
A=\mathcal O_W(1,1).
\]

Then $-K_W=3A$ and $A^4=6$. Five general sections of $A$ have no common zero and define a morphism

\[
\pi:W\longrightarrow P=\mathbb P^4.
\]

The line bundle $\pi^*\mathcal O_P(1)=A$ is ample, so $\pi$ has no positive-dimensional fiber. It is therefore finite and surjective, of degree six. It is flat because its source and target are smooth of the same dimension.

Choose a finite quadratic endomorphism $g_0:B=\mathbb P^4\to P$, for example the coordinate-square map. Its pullback of $\mathcal O_P(1)$ is $\mathcal O_B(2)$. Replace it by $g=a\circ g_0$ for a general $a\in\operatorname{PGL}_5$, and set

\[
V=W\times_{P} B,\qquad
q:V\to W,\quad p:V\to B.
\tag{1}
\]

Since $W$ and $B$ are smooth, [Kleiman's transversality theorem for maps to a homogeneous space](https://www.numdam.org/item/CM_1974__28_3_287_0.pdf) makes $V$ smooth of dimension four for general $a$. The theorem explicitly applies to fiber products of maps, not only intersections of embedded subvarieties. The projection $p$ is finite flat of degree six by base change.

Write $L=p^*\mathcal O_B(1)$. The fiber-product identity is

\[
q^*A=p^*g^*\mathcal O_P(1)=2L.
\]

Transversality gives the exact tangent sequence

\[
0\to T_V\to q^*T_W\oplus p^*T_B
\to p^*g^*T_P\to0.
\]

Taking determinants gives

\[
K_V=q^*K_W+p^*K_B-p^*g^*K_P
=-6L-5L+10L=-L.
\tag{2}
\]

Since $p$ is finite, $L$ is ample. After establishing connectedness below, this proves that $V$ is a smooth Fano fourfold.

## Complete linear system

Put $F=\pi_*\mathcal O_W$, a rank-six vector bundle on $P$. For every integer $m$, the finite projection formula gives

\[
H^i(P,F(m))=H^i(W,\mathcal O_W(m,m))=0,
\qquad 1\leq i\leq3.
\]

The last equality follows from Künneth: on $\mathbb P^2$, only $H^0$ and $H^2$ of a line bundle can be nonzero, and the equal twists cannot contribute one of each. By [Horrocks' splitting criterion](https://doi.org/10.1112/plms/s3-14.4.689), $F$ splits as a sum of line bundles. Its splitting degrees are determined by

\[
\sum_{m\geq0}h^0(W,\mathcal O_W(m,m))t^m
=\sum_{m\geq0}\binom{m+2}{2}^2t^m
=\frac{1+4t+t^2}{(1-t)^5}.
\]

Writing the splitting as $F=\bigoplus_j\mathcal O_P(-a_j)$, every $a_j$ is nonnegative because $H^0(P,F(-1))=0$. Hence

\[
\pi_*\mathcal O_W
\cong\mathcal O_P\oplus\mathcal O_P(-1)^{\oplus4}\oplus\mathcal O_P(-2).
\]

Finite flat base change in (1) now yields

\[
p_*\mathcal O_V
\cong\mathcal O_B\oplus\mathcal O_B(-2)^{\oplus4}\oplus\mathcal O_B(-4).
\tag{3}
\]

In particular, $h^0(V,\mathcal O_V)=1$, so $V$ is connected. Its smoothness then implies irreducibility. Moreover,

\[
H^0(V,-K_V)=H^0(V,L)=H^0(B,\mathcal O_B(1)),
\qquad h^0(V,-K_V)=5.
\]

Thus $p$ itself is the morphism of the complete anticanonical system. Also $L^4=6$. Riemann–Roch gives the consistent mixed Chern value $c_2(V)L^2=36$.

## Node multiplicity

**Lemma.** Let $f:T\to B$ be a finite flat morphism of degree $d$ between smooth varieties of equal dimension. Let $D\subset B$ be a divisor smooth at $b$. Then every singular point of $f^{-1}(D)$ lying over $b$ contributes at least two to the length of the fiber $f^{-1}(b)$. Consequently there are at most $\lfloor d/2\rfloor$ such points.

**Proof.** If a point $x\in f^{-1}(b)$ contributes length one, then the local fiber ring is the residue field. Hence

\[
\mathfrak m_x=\mathfrak m_b\mathcal O_{T,x}.
\]

The induced map on cotangent spaces is surjective. Their dimensions agree because $T$ and $B$ are smooth of the same dimension, so the differential is an isomorphism. Thus $f$ is étale at $x$, and the pullback of the smooth divisor $D$ is smooth there. Contraposition proves the assertion; summing fiber lengths gives the bound.

Now let $Z\in|-K_V|$ be nodal, and suppose a projective small resolution $X\to Z$ has a one-dimensional space of relations among all exceptional curves. By the [anticanonical evaluation argument](embedded-node-budget.md#one-circuit-restriction), all nodes have the same image under $p$. Every anticanonical member here is $Z=p^{-1}(H)$ for a hyperplane $H\subset\mathbb P^4$, which is smooth at that image. The lemma with $d=6$ gives

\[
N\leq3,\qquad \rho(X/Z)=N-1\leq2.
\tag{4}
\]

More generally, (4) with $3$ replaced by $\lfloor d/2\rfloor$ holds whenever the complete anticanonical map is finite flat of degree $d$ onto projective space. The same local bound holds over any point where the image hyperplane section is smooth.

## Scope

The construction establishes degree six, not a maximal possible degree. The node bound depends on smoothness of the image hyperplane section. In the existing four-node Schoen construction the image is a Segre product, and the relevant hyperplane section is singular at the common image of the nodes. Its four distinct étale preimages therefore do not contradict the lemma.

This gives a concrete obstruction to producing a six-node whole circuit merely by increasing the degree of an anticanonical cover onto $\mathbb P^4$. It does not bound circuits contained in a larger relation space or provide a uniform rank estimate from $c_2(X)H$.
