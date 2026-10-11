# Gorenstein node circuit

Date: 2026-10-12. Status: a proved consequence of the node-postulation theorem of Dimca–Sticlaru and Artinian Gorenstein duality, with a sharp compact determinantal realization. The complete-intersection hypothesis on the node scheme can be replaced by the weaker hypothesis that it is arithmetically Gorenstein. This note does not assert that general nodal anticanonical hypersurfaces have this property.

## Quintic statement

Let $Z\subset\mathbf P^4$ be a quintic threefold with precisely $N>0$ ordinary double points, whose reduced node scheme $\Sigma$ is **arithmetically Gorenstein**. Suppose

\[
f:X\longrightarrow Z
\]

is a projective small resolution. For its exceptional curves $C_1,\ldots,C_N$, write

\[
R=\ker\left(\mathbf C^N\longrightarrow H_2(X,\mathbf C),\quad
(u_i)\longmapsto\sum_i u_i[C_i]\right),\qquad
k=\dim\langle[C_i]\rangle,\qquad r=\dim R=N-k.
\]

**Theorem.** The Artinian reduction of the homogeneous coordinate ring of $\Sigma$ has socle degree six, and

\[
\boxed{N\le50,\qquad k=1,\qquad r=N-1.}
\tag{1}
\]

Every pair of distinct exceptional curves supports a minimal relation, and there are no other minimal circuits. The node bound is sharp: a general $5\times5$ linear determinantal quintic has $50$ nodes forming an arithmetically Gorenstein scheme that is not a complete intersection, and it has a projective small resolution.

In particular, a nodal quintic with a projective small resolution of rank $k>1$ cannot have an arithmetically Gorenstein **entire** node scheme. This rules out the proposed type of counterexample; it does not rule out Gorenstein subsets inside a larger node configuration.

## Postulation input

For a finite reduced set $\Sigma\subset\mathbf P^4$, define its degree-$q$ evaluation defect by

\[
\delta_q(\Sigma)
=N-\operatorname{rank}\left(H^0(\mathbf P^4,\mathcal O(q))
\longrightarrow H^0(\Sigma,\mathcal O_\Sigma(q))\right).
\]

For the node set of a degree-$d$ nodal hypersurface in $\mathbf P^4$, the needed primary theorem is

\[
\boxed{\delta_q(\Sigma)=0\qquad(q\ge2d-4).}
\tag{2}
\]

This is [Dimca–Sticlaru, *On the syzygies and Alexander polynomials of nodal hypersurfaces*, Corollary 2.2(ii)](https://arxiv.org/pdf/1111.1533), with their $n=4$ and $n_1=2$. Their convention uses $n$ for the ambient projective dimension. In particular, for a quintic, the threshold is **six**, not five. Their equation (2.5) also identifies the usual threefold defect as $b_4(Z)-1=\delta_{2d-5}(\Sigma)$.

No Gorenstein assumption or small resolution is needed for (2). It is the geometric restriction supplied by nodality that was missing from a purely formal evaluation-code argument.

## Degree convention

Put

\[
S=\mathbf C[x_0,\ldots,x_4],\qquad
B=S/I_\Sigma.
\]

Choose a linear form $\ell$ whose hyperplane misses $\Sigma$. Then $\ell$ is a non-zero-divisor on the one-dimensional graded ring $B$. The quotient

\[
Q=B/\ell B
\]

is an Artinian standard graded algebra. If $B$ is Gorenstein, so is $Q$. Write

\[
h_i=\dim_\mathbf C Q_i,\qquad
e=\max\{i:h_i\ne0\}.
\]

The Gorenstein multiplication pairing $Q_i\times Q_{e-i}\to Q_e$ is perfect, so

\[
h_0=h_e=1,\qquad h_i=h_{e-i}.
\tag{3}
\]

The exact sequence induced by multiplication by $\ell$ gives

\[
\dim B_q=\sum_{i=0}^{q}h_i,\qquad
N=\sum_{i=0}^{e}h_i,
\]

and therefore

\[
\delta_q(\Sigma)=\sum_{i>q}h_i.
\tag{4}
\]

Thus evaluation first becomes surjective at $q=e$, while its last nonsurjective degree is $e-1$, with defect exactly one there. In these conventions,

\[
\operatorname{reg}B=e,\qquad
a(B)=e-1,\qquad
\operatorname{reg}I_\Sigma=e+1.
\]

The Cayley–Bacharach index is $s=e-1$. Consequently the quintic result has socle degree $e=6$, $a$-invariant and Cayley–Bacharach index $s=5$, and ideal regularity seven. These integers must not be interchanged.

## General degree consequence

**Proposition.** Let $Z\subset\mathbf P^4$ be a degree-$d$ nodal hypersurface, with $d\ge3$, whose entire reduced node scheme is arithmetically Gorenstein. If $Z$ has positive defect, equivalently $\delta_{2d-5}(\Sigma)>0$, then

\[
\boxed{e=2d-4,\qquad \delta_{2d-5}(\Sigma)=1,\qquad
N\le\frac{d^2(d^2-1)}{12}.}
\tag{5}
\]

**Proof.** Equations (2) and (4) give $e\le2d-4$. Positive defect means $e>2d-5$, so $e=2d-4$. The defect in that degree is the single final coefficient $h_e=1$.

Since $Q$ is a quotient of the polynomial ring $S/(\ell)$ in four variables,

\[
h_i\le\binom{i+3}{3}.
\]

Using the symmetry (3) and the even socle degree $e=2(d-2)$,

\[
\begin{aligned}
N
&=2\sum_{i=0}^{d-3}h_i+h_{d-2}\\
&\le2\sum_{i=0}^{d-3}\binom{i+3}{3}
 +\binom{d+1}{3}\\
&=2\binom{d+1}{4}+\binom{d+1}{3}
 =\frac{d^2(d^2-1)}{12}.
\end{aligned}
\]

This proves (5). $\square$

For $d=5$, the possible $h$-vector has the form

\[
(1,a,b,c,b,a,1),\qquad
a\le4,\quad b\le10,\quad c\le20.
\]

Hence $N\le50$, with equality forcing

\[
(h_0,\ldots,h_6)=(1,4,10,20,10,4,1).
\tag{6}
\]

This is a necessary Hilbert-function description of equality, not a classification of all schemes attaining it.

## Exceptional relation

For the quintic theorem, let $E$ be the image of degree-five evaluation, after choosing nonzero local identifications at the nodes. Embedded deformations of the equation provide local smoothing parameters, so the Calabi–Yau deformation sequence gives

\[
E\subseteq R.
\tag{7}
\]

This inclusion, including the harmless independent rescaling of node coordinates, is explained in [the embedded node budget](embedded-node-budget.md), using [Rollenske–Thomas, §3, equation (3.2), and §5](https://arxiv.org/pdf/0810.0141). An unrestricted equality of the embedded and abstract deformation images is not being assumed.

Choose an ample divisor $H$ on $X$. All $H\cdot C_i$ are positive, so $R$ is annihilated by a nonzero functional with these coefficients and is a proper subspace of $\mathbf C^N$. It follows from (7) that $\delta_5(\Sigma)>0$. Proposition (5) now gives $e=6$ and $\dim E=N-1$. The inclusions

\[
E\subseteq R\subsetneq\mathbf C^N
\]

force $E=R$ and $k=1$. Every curve class is nonzero by the same ample-intersection argument. Thus all pairs are minimally dependent, while every larger dependent set contains a dependent pair. This proves (1) and its circuit assertion.

The numerical result uses the Artinian Gorenstein tail coefficient, rather than confusing a dependence in $E^\perp$ with a relation in $R$.

## Sharp compact realization

Let $M(x)$ be a general $5\times5$ matrix of linear forms on $\mathbf P^4_x$, and set

\[
Z=\{\det M(x)=0\},\qquad
X=\{(x,y)\in\mathbf P^4_x\times\mathbf P^4_y:M(x)y=0\}.
\tag{8}
\]

The five equations of $X$ are general divisors of bidegree $(1,1)$, so $X$ is a smooth complete intersection. Adjunction gives $K_X=0$, and Lefschetz gives $h^{1,0}(X)=h^{2,0}(X)=0$ and $h^{1,1}(X)=2$.

For general $M$, the corank-two locus is transverse and zero-dimensional. Corank at least three has expected codimension nine and is absent in $\mathbf P^4$. Near a rank-three matrix, the determinant has transverse local equation $uv-wz=0$; hence the corank-two points are precisely ordinary double points. Projection $X\to Z$ is an isomorphism over rank-four matrices and has fiber $\mathbf P^1$ at each rank-three matrix. It is therefore a projective small resolution. This is also the generic determinantal quintic and split resolution described by [Candelas–Davies, *New Calabi–Yau Manifolds with Small Hodge Numbers*, §2.1.1 and §5.1](https://arxiv.org/pdf/0809.4681).

For the map $\mathcal O_{\mathbf P^4}^{\oplus5}\to\mathcal O_{\mathbf P^4}(1)^{\oplus5}$, the corank-two degeneracy class is $c_2^2-c_1c_3$, where $c=(1+h)^5$. Therefore

\[
N=\int_{\mathbf P^4}\bigl((10h^2)^2-(5h)(10h^3)\bigr)=50.
\tag{9}
\]

The ideal generated by the $4\times4$ minors has the expected codimension four and is Cohen–Macaulay, hence saturated; transversality identifies it with the reduced node ideal $I_\Sigma$. Its Gulliksen–Negård resolution gives

\[
0\longrightarrow S(-10)
\longrightarrow S(-6)^{25}
\longrightarrow S(-5)^{48}
\longrightarrow S(-4)^{25}
\longrightarrow S
\longrightarrow B\longrightarrow0.
\tag{10}
\]

The resolution and its ranks and shifts are recalled explicitly in [Gopalakrishnan, *On the arithmetic complexity of computing Gröbner bases of comaximal determinantal ideals*, §4.1, Proposition 4.2, and §4.2](https://arxiv.org/pdf/2403.02160). The general determinantal locus has the expected codimension; equivalently it is a general linear section of the generic square submaximal determinantal variety, and the usual determinantal Cohen–Macaulay property makes that section regular. The last free module in (10) has rank one, so the resulting one-dimensional Cohen–Macaulay ring is Gorenstein.

The resolution yields

\[
\operatorname{Hilb}_B(t)
=\frac{1-25t^4+48t^5-25t^6+t^{10}}{(1-t)^5}
=\frac{1+4t+10t^2+20t^3+10t^4+4t^5+t^6}{1-t}.
\tag{11}
\]

Thus the actual node scheme has the equality $h$-vector (6). Its ideal has $25$ minimal quartic generators, so it is not a complete intersection. This establishes sharpness in a family genuinely larger than [the complete-intersection node family](complete-intersection-node-circuit.md).

There is also an explicit very ample Chern pairing. Let $\alpha$ and $\beta$ denote the hyperplane classes of the two projective factors and also their restrictions to $X$, and put $H=\alpha+\beta$. Then

\[
[X]=(\alpha+\beta)^5,\qquad
c_2(X)=5\alpha\beta,\qquad
c_3(X)=-5\alpha\beta(\alpha+\beta).
\]

Integrating in $\mathbf P^4\times\mathbf P^4$ gives

\[
\boxed{H^3=70,\qquad c_2(X)\cdot H=100,\qquad
\chi(X)=-100.}
\tag{12}
\]

Consequently $(h^{1,1}(X),h^{2,1}(X))=(2,52)$, while the contraction has $(N,k,r)=(50,1,49)$ and every minimal circuit has size two. The divisor $H$ is very ample because it is the restriction of the Segre polarization.

## Remaining scope

For arbitrary nodal quintics, (2) still holds. If $h_i$ is the Hilbert function of any Artinian reduction of the node coordinate ring, then $h_i=0$ for $i>6$ and the degree-five evaluation defect is exactly $h_6$. For a small resolution, collapsing the exceptional curves gives $b_4(X)=b_4(Z)$ and $k=b_2(X)-b_2(Z)$. Poincaré duality on $X$, $b_2(Z)=1$, and the defect formula quoted above therefore give

\[
\boxed{k=h_6.}
\tag{13}
\]

The Gorenstein hypothesis is what makes a nonzero terminal coefficient equal to one. Consequently non-Gorenstein node postulation is necessary for any rank-$k>1$ projective small resolution of a nodal quintic.

The argument does not bound that terminal coefficient for arbitrary node schemes using a prescribed value of $c_2(X)\cdot H$. Nor has the projective-space postulation theorem (2) been replaced here by a corresponding statement for arbitrary smooth anticanonical ambient fourfolds. Those remain separate inputs for extending this result beyond the stated class.
