# Embedded node budget

Date: 2026-10-12. Status: two proved restrictions on nodal small contractions embedded as anticanonical hypersurfaces. Neither gives a bound from the prescribed very ample Chern pairing alone.

## Setup

Let $V$ be a smooth projective fourfold, put $L=-K_V$, and let $Z\in|L|$ have exactly $N$ ordinary double points and no other singularities. Suppose

\[
f:X\longrightarrow Z,\qquad g:X\longrightarrow V
\]

is a projective small resolution, with $X$ a strict Calabi–Yau threefold. Write $E=\coprod_{i=1}^N C_i$ for its reduced exceptional locus, $k=\rho(X/Z)$, and

\[
R=\ker\left(\mathbf C^N\longrightarrow H_2(X,\mathbf C),\quad
(a_i)\longmapsto\sum_i a_i[C_i]\right),\qquad r=N-k.
\]

Let $H$ be a very ample divisor on $X$, and set $c=c_2(X)\cdot H$.

## Tangent sequence

There is an exact sequence of coherent sheaves

\[
0\longrightarrow T_X\xrightarrow{dg}g^*T_V
\xrightarrow{dZ}\mathcal I_E\otimes g^*L\longrightarrow0.
\tag{1}
\]

Away from $E$ this is the usual tangent sequence of a smooth hypersurface. The following calculation verifies exactness at the exceptional curves, including the scheme structure of the image.

At a node choose ambient coordinates $(x,z,w,y)$ and equation $xy-zw=0$. One chart of either chosen small resolution, after exchanging the rulings if necessary, has coordinates $(u,v,\lambda)$ and map

\[
(u,v,\lambda)\longmapsto(u,u\lambda,v,v\lambda).
\]

The pulled-back differential of the hypersurface equation is the row

\[
(v\lambda,-v,-u\lambda,u).
\]

Its image is precisely $(u,v)=\mathcal I_C$. The three columns of $dg$ are

\[
(1,\lambda,0,0),\quad(0,0,1,\lambda),\quad(0,u,0,v).
\]

If $(A,B,C,D)$ lies in the kernel, set $P=B-\lambda A$ and $Q=D-\lambda C$. Then $uQ=vP$. Since $(u,v)$ is a regular sequence, $P=uW$ and $Q=vW$ for a unique $W$. The kernel vector is therefore the unique combination of the displayed columns with coefficients $(A,C,W)$. The other resolution chart has the same calculation. This proves (1) as a sheaf sequence; the differential need not be injective on individual tangent-space fibers along $E$.

In the Grothendieck group, (1) yields

\[
[T_X]=[g^*T_V]-[g^*L]+[\mathcal O_E\otimes g^*L].
\]

Because $c_1(V)=L$ and $c_1(X)=0$, its degree-two Chern character is

\[
-c_2(X)=-g^*c_2(V)+\sum_i[C_i].
\]

Thus, numerically,

\[
\boxed{c_2(X)=g^*c_2(V)-\sum_i[C_i].}
\tag{2}
\]

Pairing with the original very ample divisor gives the actual weighted curve budget

\[
\boxed{\sum_i H\cdot C_i=g^*c_2(V)\cdot H-c.}
\tag{3}
\]

Every summand is a positive integer, so

\[
k\le N\le g^*c_2(V)\cdot H-c.
\tag{4}
\]

For a smoothable target, the full-support relation criterion further gives $k\le N-1$. Equations (1)–(3) themselves do not require smoothability.

The remaining term $g^*c_2(V)\cdot H$ is an ambient mixed Chern intersection. This note provides no upper bound for it in terms of $c$. An estimate of that kind would convert (4) into a rank bound; fixing $c$ alone does not eliminate this term.

## Anticanonical evaluation

Assume additionally that $L$ is globally generated. Embedded perturbations of the defining equation of $Z$ give a subspace of the local smoothing parameters:

\[
\operatorname{im}\left(H^0(V,L)\xrightarrow{\mathrm{ev}}
\bigoplus_{p\in\operatorname{Sing}Z}L|_p\right)
\subseteq R,
\tag{5}
\]

after choosing local trivializations and rescaling the coordinates by nonzero constants. Indeed, at a node the first-order smoothing parameter of $s+\epsilon t$ is the value $t(p)$, and the global local-smoothing image is identified with the exceptional-curve relation space. The latter identification is described in [Rollenske–Thomas, §3, equation (3.2), and §5](https://arxiv.org/pdf/0810.0141).

Only inclusion is used here. Equality can fail when there are deformation directions not induced by changing the hypersurface equation in the fixed ambient fourfold. Thus no unrestricted hypersurface defect formula is being assumed.

Global generation provides a section nonzero at all the finitely many nodes. It therefore supplies a deformation that smooths them all. By the conifold formula, every smoothing $Y$ satisfies

\[
r=h^{2,1}(Y)-h^{2,1}(X).
\]

See [Rossi, Theorem 4.1](https://arxiv.org/pdf/1001.0457).

## One-circuit restriction

**Proposition.** In this embedded setting, suppose $r=1$. Then all nodes lie in one fiber of the anticanonical morphism

\[
\Phi_{|L|}:V\longrightarrow\mathbf P(H^0(V,L)^*).
\]

Consequently, if every fiber contains at most $d$ distinct points, then

\[
\boxed{N\le d,\qquad k=N-1\le d-1.}
\tag{6}
\]

In particular, the hypothesis holds for a finite flat morphism of degree $d$. If $L$ is very ample, no nontrivial projective small contraction with $r=1$ can occur.

**Proof.** By (5), evaluation has rank at most one. Global generation makes every node-evaluation functional nonzero. Therefore these functionals are all proportional, which says exactly that the nodes have the same image under $\Phi_{|L|}$. This proves the fiber assertion and (6). For an embedding the fiber contains at most one point, whereas a nontrivial projective contraction with $r=1$ has $N=k+1\ge2$.

If $\Phi_{|L|}$ is merely finite, an unconditional numerical consequence is

\[
N\le L^4,\qquad k\le L^4-1.
\tag{7}
\]

Choose four general hyperplanes through the common image point. Their pullbacks have finite intersection, contain every node, and have total intersection number $L^4$. Each node contributes at least one. The generic degree of a finite morphism is not substituted for $d$ in (6) without an additional fiber bound such as flatness.

The bound (6) is sharp in the existing [four-node construction](small-face-factorization-obstruction.md). There $V$ is a product of two degree-two del Pezzo surfaces, its anticanonical morphism is the product of their double covers of $\mathbf P^2$, and it is finite flat of degree four. The example has $N=4$, $k=3$, and $r=1$.

## Remaining scope

The condition $r=1$, together with smoothability, means that the entire exceptional configuration has one full-support relation and every proper subset is independent. Proposition (6) restricts such whole configurations in actual global embeddings.

It does not bound the support of every circuit inside a larger relation space. Even when equality holds in (5), relations supported on a subset $T$ come from the residual linear system $H^0(V,\mathcal I_{\operatorname{Sing}Z\setminus T}L)$. Very ampleness of $L$ need not make that subsystem separate the points of $T$. Controlling these residual systems, or controlling the ambient term in (3) using $c$, remains additional work.

Two specific global node configurations are now treated beyond the hypothesis $r=1$. [The complete-intersection node theorem](complete-intersection-node-circuit.md) combines the quadratic Hessian expression with complete-intersection postulation: for a quintic it forces the three degree types $(1,1,4,4)$, $(1,2,3,4)$, $(2,2,3,3)$, with $k=1$ and only two-element circuits. Its Fano extension applies when $-K_V=mA$ and the node scheme is cut out by four multiples of $A$. The [two-plane quintic](two-plane-circuit-model.md) has overlapping plane complete intersections of nodes, giving $N=31$, $k=2$, and explicit two- and three-element circuits. These are restrictions and models for special node schemes; neither controls the ambient mixed Chern term for general embeddings.
