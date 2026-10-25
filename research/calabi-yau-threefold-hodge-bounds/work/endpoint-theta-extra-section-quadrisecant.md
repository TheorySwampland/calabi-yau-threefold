# Endpoint theta extra-section quadrisecant exclusion

Date: 2026-10-25. Status: two new curve-theoretic exclusions, pending separate mathematical review. Combined with the subsequent [Castelnuovo refinement](endpoint-theta-residual-castelnuovo-refinement.md), the only remaining extra-section case is a basepoint-free net with $\deg F=2$ and $h^0(E+F)=3$. The smooth-plane exclusion uses the exact gonality sequence. The full quadrisecant proof and degree-three switching criterion below remain valid auxiliary results under the older weaker bounds; degree three is no longer an endpoint alternative. This note does not establish the existence of a gonality pencil without extra sections, or the multiplication-cokernel bound in the [boundary multiplication criterion](endpoint-theta-boundary-multiplication-defect.md).

Subsequent update: [the extra-net exclusion](endpoint-theta-extra-net-double-cover-exclusion.md), using the [almost-minimal residual bound](endpoint-theta-almost-minimal-residual-bound.md), now excludes the remaining $f=2$, $h^0(P)=3$ net and proves $h^0(E+F)=2$ for every gonality pencil in the endpoint. The remaining-case descriptions below record the earlier weaker bounds; the full quadrisecant proof, including its degree-three auxiliary statement, is retained.

## Result

Retain the endpoint curve and theta characteristic

$$
2A=K_C,\qquad \deg A=3b+6,\qquad
g:=g(C)=3b+7,\qquad h^0(A)=b+2,\qquad b\ge242.
\tag{1}
$$

The line bundle $A$ is very ample. Let $E$ be any gonality pencil, and put

$$
k=\deg E,\quad F=\operatorname{Fix}|A-E|,\quad
f=\deg F,\quad P=E+F,\quad M=A-P,\quad n=h^0(M).
\tag{2}
$$

The [residual-birationality theorem](endpoint-theta-residual-birationality.md) supplies a basepoint-free birational series $M$ and the inequalities

$$
\varepsilon=2n+k-2(b+2)\ge0,\qquad
f+\varepsilon\le3,\qquad k+f+\varepsilon\le b+6.
\tag{3}
$$

Its equation (12) also gives

$$
f=3\quad\Longrightarrow\quad
\varepsilon=0,\qquad b-1\le k\le b+3,\qquad k\text{ even}.
\tag{4}
$$

Under the weaker bounds (3)–(4), the two exclusions proved here give

$$
\boxed{
h^0(P)>2\quad\Longrightarrow\quad
h^0(P)=3,\qquad f\in\{2,3\}.
}
\tag{5}
$$

If $B$ is the fixed divisor of $|P|$, the remaining possibilities satisfy

$$
f=2\Longrightarrow B=0,\qquad
f=3\Longrightarrow\deg B\le1.
\tag{6}
$$

All assertions concern the complete section spaces. No lower bound such as $\operatorname{Cliff}(C)\ge b+1$ is assumed.

The subsequent [Castelnuovo refinement](endpoint-theta-residual-castelnuovo-refinement.md) strengthens (3) to $f+\varepsilon\le2$. Thus the current endpoint conclusion is

$$
\boxed{
h^0(P)>2\quad\Longrightarrow\quad
f=2,\qquad\varepsilon=0,\qquad h^0(P)=3,\qquad B=0.
}
\tag{6a}
$$

The degree-three arguments are retained to preserve their independent proofs under (3)–(4). The companion [plane reduction](endpoint-theta-extra-section-plane-reduction.md) classifies the surviving net maps and records the pencil-switching obstruction.

## The smooth-plane alternative

First, no line bundle of degree $k+1$ on $C$ has three sections.

Suppose $L$ were such a line bundle. Gonality forces $h^0(L)=3$: four sections would leave at least two after subtracting two general points, in degree $k-1$. It also forces $L$ to be basepoint-free: removing a nonzero fixed divisor would give a net of degree at most $k$, and subtracting a general point would again contradict gonality.

Let $\phi_L:C\to\Gamma\subset\mathbf P^2$ have degree $\delta$ onto its integral image. Projection from a smooth point of $\Gamma$ gives a pencil of degree

$$
\delta(\deg\Gamma-1)=k+1-\delta.
$$

Thus $\delta=1$. If $\Gamma$ had a singular point of multiplicity at least two, projection from it would give a pencil of degree at most $k-1$. Therefore $\Gamma$ is smooth and $C$ is a smooth plane curve of degree

$$
m=k+1.
\tag{7}
$$

The needed numerical exclusion uses the exact gonality sequence. A traceable statement is [Cools–D’Adderio–Jensen–Panizzut, *Brill–Noether theory of curves on $\mathbf P^1\times\mathbf P^1$: tropical and classical approaches*, Algebraic Combinatorics 2 (2019), 323–341, Theorem 1.1, p. 323](https://alco.centre-mersenne.org/item/10.5802/alco.47.pdf#page=2). The paper attributes the plane result to the classical work and cites Hartshorne, *Generalized divisors on Gorenstein curves and a theorem of Noether*, J. Math. Kyoto Univ. 26 (1986), 375–386, as reference [12].

In the notation used here, that theorem says that for a smooth plane curve of degree $m$ and $0<r<g$, there are unique integers

$$
1\le q\le m-3,\qquad 0\le h\le q,\qquad
r=\frac{q(q+3)}2-h,
$$

and the least degree of a complete series of dimension $r$ is

$$
d_r(C)=qm-h.
\tag{8}
$$

On the hypothetical plane model, (1) gives

$$
\deg A=g-1=\frac{m(m-3)}2,\qquad
r=h^0(A)-1=\frac{m(m-3)}6-1.
$$

Here $0<r<g$. By (8),

$$
q(m-1)\le qm-h=d_r(C)\le\deg A,
$$

so

$$
q\le\frac{m(m-3)}{2(m-1)}
=\frac{m-2}{2}-\frac1{m-1}.
$$

Integrality implies $q\le(m-3)/2$, for either parity of $m$. Consequently,

$$
\frac{m(m-3)}6-1=r
\le\frac{q(q+3)}2
\le\frac{m^2-9}{8},
$$

which simplifies to

$$
m^2-12m+3\le0.
\tag{9}
$$

This is impossible for every integer $m\ge12$. Since (1) gives $g\ge733$, a smooth plane model would have $m\ge40$. Thus the degree-$k+1$ net cannot exist.

It follows immediately that $f=1$ has $h^0(P)=2$. More generally, if $h^0(P)\ge f+2$, subtracting $f-1$ general points gives at least three sections in degree $k+1$, a contradiction. Hence

$$
h^0(P)\le f+1\qquad(f\ge1).
\tag{10}
$$

This leaves at most four sections when $f=3$.

## The quadrisecant class

The following calculation applies to any smooth curve of genus $g$ with a line bundle $P$ of degree $d$, four sections, and gonality $k=d-3$. It does not assume that $P$ embeds the curve or that a secant locus has its expected dimension.

Set

$$
S=C^{(4)},\qquad \mathcal E=P^{[4]}.
$$

The tautological bundle $\mathcal E$ has rank four and fiber $H^0(D,P|_D)$ at an effective length-four divisor $D$, including nonreduced divisors. The evaluation map is

$$
\operatorname{ev}:H^0(P)\otimes\mathcal O_S\longrightarrow\mathcal E.
\tag{11}
$$

Its rank is at least three everywhere. Indeed, a kernel of dimension at least two would give

$$
h^0(P-D)\ge2,\qquad \deg(P-D)=d-4=k-1,
$$

contradicting gonality after removing any fixed divisor.

To derive the Chern-class consequence without an expected-codimension assumption, consider

$$
p:S\times\operatorname{Gr}(2,H^0(P))\longrightarrow S.
$$

Let $\mathcal S$ be the tautological rank-two subbundle from the Grassmannian. Restriction of (11) gives a section of the rank-eight bundle

$$
\mathcal S^*\otimes p^*\mathcal E.
$$

Its zero set parametrizes two-dimensional subspaces of evaluation kernels, so it is empty. A nowhere-zero section gives a locally free quotient of rank seven; therefore

$$
c_8(\mathcal S^*\otimes p^*\mathcal E)=0.
\tag{12}
$$

Write $u,v$ for the Chern roots of $\mathcal S^*$. The Grassmannian has dimension four. The relevant fiber integrals are

$$
\int u^2v^2=1,\qquad
\int(u^3v+uv^3)=-1,\qquad
\int(u^4+v^4)=0.
\tag{13}
$$

For example, in Schur notation $u^2v^2=s_{(2,2)}$ is the point class, $u^3v+uv^3=s_{(3,1)}-s_{(2,2)}$, and $u^4+v^4=s_{(4)}-s_{(3,1)}$. Partitions outside the $2\times2$ rectangle vanish in the Chow ring of $\operatorname{Gr}(2,4)$.

If the Chern roots of $\mathcal E$ are $e_i$, its top tensor-product class is $\prod_i(u+e_i)(v+e_i)$. Taking the terms of fiber degree four and applying (13) gives

$$
p_*c_8(\mathcal S^*\otimes p^*\mathcal E)
=c_2(\mathcal E)^2-c_1(\mathcal E)c_3(\mathcal E).
$$

Thus (12) implies

$$
c_2(\mathcal E)^2-c_1(\mathcal E)c_3(\mathcal E)=0
\quad\text{in }A^4(S).
\tag{14}
$$

## The tautological intersection calculation

Let $\rho:C^4\to C^{(4)}$ be the ordered-divisor map, of degree $4!=24$. On $C\times C^4$, let $\Gamma_j$ be the graph of the $j$th projection and put $D_j=\Gamma_1+\cdots+\Gamma_j$. Successively adding these graph divisors gives exact sequences

$$
0\longrightarrow
P(-D_{j-1})|_{\Gamma_j}
\longrightarrow P|_{D_j}
\longrightarrow P|_{D_{j-1}}
\longrightarrow0.
\tag{15}
$$

These sequences hold also when graph divisors meet. Their projections to $C^4$ are finite, so pushforward is exact. It follows that $\rho^*\mathcal E$ has a filtration whose line-bundle quotients have first Chern classes

$$
\ell_j=p_j^*c_1(P)-\sum_{i<j}\Delta_{ij}
\equiv d x_j-\sum_{i<j}\Delta_{ij},
\qquad 1\le j\le4,
\tag{16}
$$

where $x_j$ is the pullback of a point class and $\Delta_{ij}$ is the diagonal. In particular, the diagonal terms have negative signs. Numerically,

$$
c(\rho^*\mathcal E)=\prod_{j=1}^4(1+\ell_j).
\tag{17}
$$

Put $\kappa=2-2g$. The intersection rules used to expand (17) are

$$
x_i^2=0,\qquad
x_i\Delta_{ij}=x_j\Delta_{ij},\qquad
\Delta_{ij}^2=\kappa x_i\Delta_{ij}.
\tag{18}
$$

The last identity follows from $N_{\Delta/(C\times C)}\simeq T_C$. Products of distinct diagonals identify the corresponding factors. A convenient complete integration rule for a monomial of total codimension four is the following. Form its multigraph of diagonal factors on the four labels, and count point-class factors as marks. For a connected component with $v$ vertices and $e$ edges, let $a=e-v+1$ be its cycle excess and let $t$ be its number of point marks. The component contributes only when $a+t=1$: it contributes $1$ for $(a,t)=(0,1)$ and $\kappa$ for $(a,t)=(1,0)$. Every other case gives zero in the top intersection. Multiply the contributions over the components. This is just restriction to the small diagonal, with each excess edge contributing $c_1(T_C)$.

Writing $c_i$ below for $c_i(\rho^*\mathcal E)$, expansion gives

$$
\begin{aligned}
\int_{C^4}c_2^2
={}&6d^4-60d^3+198d^2-216d\\
&+\kappa(12d^2-72d+102)+3\kappa^2,\\
\int_{C^4}c_1c_3
={}&4d^4-36d^3+104d^2-96d\\
&+\kappa(6d^2-30d+36).
\end{aligned}
\tag{19}
$$

Subtracting and dividing by $24$ therefore yields

$$
\begin{aligned}
Q(d,g)
&:=\int_{C^{(4)}}(c_2^2-c_1c_3)\\
&=\frac{2d^4-24d^3+94d^2-120d
+\kappa(6d^2-42d+66)+3\kappa^2}{24}\\
&=\frac{(d-2)(d-3)^2(d-4)}{12}
-\frac g2(d^2-7d+13-g).
\end{aligned}
\tag{20}
$$

Equation (14) requires $Q(d,g)=0$. The derivation covers all effective length-four schemes; it does not count only four distinct points or assume a smooth plane or space image.

## Exclusion of four sections

Suppose $f=3$ and $h^0(P)=4$. Then $d=k+3$, and (4) gives

$$
d\ge b+2\ge244,\qquad
g=3b+7\le3k+10=3d+1.
\tag{21}
$$

For this range,

$$
\frac{\partial Q}{\partial g}
=g-\frac{d^2-7d+13}{2}
\le-\frac{d^2-13d+11}{2}<0.
$$

Consequently,

$$
\begin{aligned}
Q(d,g)&\ge Q(d,3d+1)\\
&=\frac{d\,[d^2(d-30)+227d-258]}{12}>0.
\end{aligned}
\tag{22}
$$

This contradicts (14), proving that $h^0(P)=4$ cannot occur. Combining this exclusion with (10) proves (5).

Finally, if $h^0(P)=3$ and its fixed divisor $B$ has degree at least $f-1$, the moving net $P-B$ has degree at most $k+1$. Gonality rules out degree at most $k$, and the smooth-plane argument rules out degree $k+1$. Thus $\deg B\le f-2$, proving (6).

## The pencil-switching limitation

For $f=2$, the surviving $P$ is globally generated. Since $A$ is very ample, $A+P=K_C-M$ separates every length-two divisor: multiply sections of $A$ by a section of $P$ nonvanishing on that divisor. Riemann–Roch therefore gives, for every effective divisor $D$ of degree two,

$$
\begin{aligned}
h^0(M+D)-h^0(M)
&=2-\bigl[h^0(K_C-M)-h^0(K_C-M-D)\bigr]\\
&=0.
\end{aligned}
\tag{23}
$$

If $E'=P-D$ is a gonality pencil, then $A-E'=M+D$. Equation (23) says that all its sections are the sections of $M$ multiplied by the canonical section of $D$. Since $M$ is basepoint-free, its fixed divisor is exactly $F'=D$. Hence

$$
E'+F'=P,\qquad h^0(E'+F')=3.
\tag{24}
$$

Thus subtraction within this net cannot remove the extra section.

For the auxiliary degree-three statement under the older bounds, let $D$ be an effective divisor of degree three such that $E'=P-D$ is a gonality pencil, and put $n'=h^0(M+D)$. If $n'=n$, the same argument gives $F'=D$ and preserves $P$. If $n'>n$, apply (3) to $E'$. Since (4) gives $\varepsilon=0$,

$$
\varepsilon'=2n'+k-2(b+2)=2(n'-n),\qquad
f'+\varepsilon'\le3.
$$

It follows that $n'=n+1$, $\varepsilon'=2$, and $f'\le1$. The already proved degree-one exclusion then gives

$$
h^0(E'+F')=2.
\tag{25}
$$

This is an exact auxiliary criterion for a successful degree-three switch under the older bounds; no divisor $D$ producing the required increase is supplied here. The subsequent Castelnuovo refinement removes all degree-three cases from the current endpoint. Only the basepoint-free net in (6a) remains, and its internal switches preserve the extra section by (23)–(24). Its geometric classification is given in the [companion plane reduction](endpoint-theta-extra-section-plane-reduction.md). The existence of a suitable pencil outside that net and the separate multiplication-cokernel condition remain open.
