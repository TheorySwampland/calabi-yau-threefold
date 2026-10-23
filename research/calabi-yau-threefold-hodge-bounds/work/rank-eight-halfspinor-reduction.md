# Rank-eight halfspinor reduction

Research date: 2026-10-22. Status: new deductions, pending separate mathematical review. This note treats arbitrary curve and point vertices of a rank-eight containing quadric. The main result is a global section bound for its two halfspinor hulls unless a genuine rank-six relation already exists. For a smooth six-quadric embedding, a parameter-bundle argument and a Noether–Lefschetz surface argument then show that degree greater than $169$ forces a genuine rank-six relation. This is a reduction to the existing rank-six vertex problem, not a proof of the unrestricted Hodge bound.

Continuation: the [pencil extension theorem](rank-eight-ruling-pencil-extension-bound.md) supersedes the embedding branch of this reduction. Every smooth six-quadric embedding of a strict Calabi–Yau threefold now satisfies $h^{1,1}+h^{2,1}\le\max\{B_{\mathrm{fib}},6422\}$, without Picard-rank, primitivity or linear-normality restrictions; degree greater than $169$ forces a morphism to $\mathbf P^1$. The implication to a genuine rank-six relation below is therefore an intermediate result. The [surface residual-cycle formula](rank-eight-surface-residual-cycle.md) also identifies the precise additional length that remains uncontrolled at a general curve vertex.

For an arbitrary number of reduced isolated coordinate base points, the [clean point-vertex bound](rank-eight-clean-point-vertex-pencil-bound.md) proves the same pencil alternative in terms of the moving ruling degrees. The [finite lci extension](rank-eight-finite-lci-vertex-pencil-bound.md) now permits arbitrary scheme length when each point ideal is a regular sequence and has a nonzero linear term. Its full length cancels; arbitrary non-lci fat ideals and lci ideals with no linear term remain outside this smooth-product argument.

The [clean curve correction](rank-eight-clean-curve-vertex-correction.md) now bounds the entire class whose coordinate base is a smooth connected curve $C$ with $HC\le2$ and whose blowup embeds in $Q^6$. The separate [complete-base thickness bound](rank-eight-complete-base-thickness-bound.md) removes arbitrary curve multiplicities under additional hypotheses: the coordinate base equals the birational complete system's base, it is locally a complete intersection, a smooth product surface exists, and each reduced component has degree at most two. That bound still depends on the moving ruling charge $a$; none of these extra hypotheses follows from the general halfspinor construction below.

The [tangent selection criterion](rank-eight-tangent-base-selection.md) supplies equality with an lci complete base only under an additional generically reduced, expected-dimension hypothesis on the rank-eight relation scheme. The [triality descent](rank-eight-triality-vertex-descent.md) instead replaces a clean curve vertex by finite lci points of total length at most $HC$ when full halfspinor evaluation leaves the canonical rank-two image. Those points satisfy the finite lci extension's linear-term condition. Neither the selection hypothesis nor the evaluation-escape condition is automatic, and the new smaller ruling charge is still uncontrolled.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold with

\[
\operatorname{Pic}(X)=\mathbf Z[H],\qquad H\text{ primitive and very ample}.
\]

Put $d=H^3$, $c=c_2(X)H$ and $r=h^0(X,H)=(2d+c)/12$. Suppose a rank-eight quadric contains the complete embedding. Its eight independent nonvertex coordinates define a rational map $\phi:X\dashrightarrow Q^6$ and two rank-four reflexive halfspinor hulls $E,F$ with determinant $2H$.

Then the following statements hold.

* Both $E$ and $F$ are slope semistable, with no assumption on the vertex scheme. If either is not stable, a rank-five or rank-six relation exists. If that nonstable hull has at least nine sections, a genuine rank-six relation exists.
* If no genuine rank-six relation exists, then

    \[
    \boxed{h^0(E),h^0(F)\le\max\{8,r-2\}.}
    \tag{1}
    \]

* If the vertex misses $X$, write $a,b$ for the two ruling intersection numbers of $\phi_*[X]$; thus $a+b=d$. If $r\ge10$ and no genuine rank-six relation exists, then

    \[
    \boxed{a,b\ge12.}
    \tag{2}
    \]

The third statement requires only a morphism to $Q^6$, not an immersion or an injective map. A vertex-free map is finite onto its image because $\phi^*\mathcal O_{Q^6}(1)=H$ is ample.

If in addition $\phi$ is a closed immersion, then

\[
\boxed{d>169\quad\Longrightarrow\quad
\text{a genuine rank-six relation contains the complete embedding}.}
\tag{3}
\]

The proof first uses the [six-quadric calculation](rank-eight-quadric-ruling-obstruction.md#smooth-six-quadric) to force the exact boundary $\min(a,b)=12$, $e(X)+6c=288$ under the contrary assumption. Label the hulls so that $c_3(E)=2a=24$. That assumption would also force

\[
\boxed{h^0(F)=r-2,\qquad h^1(F)=0,\qquad h^2(F)=r-10.}
\tag{4}
\]

The small-ruling hull would have $8\le h^0(E)\le30$, and each general twelve-point ruling intersection would impose at most six conditions on $H^0(X,H)$. The surface argument below excludes this boundary for $d>169$; it is not left as an unresolved alternative.

## Canonical sequence

Let $Z$ be the vertex intersection and $U=X\setminus Z$. The eight independent coordinate sections have no common divisor: an effective divisor in $|H|$ is integral by primitivity, and a common divisor would make all eight sections proportional. Hence $\operatorname{codim}Z\ge2$.

On $Q^6$, use the globally generated halfspinor bundles. They have rank four, determinant $2h$, and the two identities

\[
E^*\simeq F(-H),\qquad F^*\simeq E(-H).
\tag{5}
\]

In particular, the twist exchanges the two halfspinors. The defining sequences on $U$ are self-dual in the different sense

\[
0\longrightarrow E^*|_U\longrightarrow\mathcal O_U^8
\longrightarrow E|_U\longrightarrow0,
\qquad
0\longrightarrow F^*|_U\longrightarrow\mathcal O_U^8
\longrightarrow F|_U\longrightarrow0.
\tag{6}
\]

These conventions follow from [Ottaviani, Theorem 2.8(ii)](https://people.dimai.unifi.it/ottavian/pubblic/spinor.pdf#page=9); the same parity convention appears in [Kuznetsov–Perry, equations (2.6)–(2.8)](https://arxiv.org/html/1902.09832v3#S2.SS2). The rank-four Chern classes and the triality realization by maximal isotropic four-spaces are also recorded in Ottaviani, Remark 2.9 and the proof of Theorem 3.2.

Reflexive extension gives (5) globally and gives exact sequences

\[
0\longrightarrow E^*\longrightarrow\mathcal O_X^8\longrightarrow E'\longrightarrow0,
\qquad E'\subset E,
\]

\[
0\longrightarrow F^*\longrightarrow\mathcal O_X^8\longrightarrow F'\longrightarrow0,
\qquad F'\subset F.
\tag{7}
\]

The kernels are reflexive and agree with the displayed dual hulls on $U$; the quotients $E/E'$ and $F/F'$ are supported in dimension at most one.

One has

\[
H^0(E^*)=H^0(F^*)=H^0(E(-H))=H^0(F(-H))=0.
\tag{8}
\]

For example a dual section is, through (7), a constant vector contained in every corresponding maximal isotropic four-space. The vector is isotropic. Four-spaces containing a fixed isotropic vector form a ruling $\mathbf P^3$ in the triality six-quadric. Thus the image of $\phi$ would lie in a linear $\mathbf P^3$, contrary to the independence of its eight coordinates. The other dual vanishing is the same argument; (5) gives the two twists. Consequently each of the eight canonical section spaces injects into the full section space of its hull.

## Semistability

Let $A\subset E$ be a proper saturated subsheaf with $\det A=kH$. Its quotient is generated at the generic point of every divisor, so its determinant $(2-k)H$ is effective or trivial. Thus $k\le2$.

The value $k=2$ is impossible. A torsion-free quotient with trivial determinant, generated away from codimension two, has trivial reflexive hull: choose as many generically independent generating sections as its rank, and their determinant is a nonzero constant. Composing $E$ with a projection of that trivial hull gives a nonzero section of $E^*$, contrary to (8). Hence every proper saturated subsheaf has $k\le1$.

A rank-one subsheaf with $k=1$ would give a nonzero section of $E(-H)$, again impossible. Rank three with $k\le1$ has slope less than that of $E$. Rank two with $k=1$ has the same slope, and all other cases have smaller slope. This proves semistability, and shows that failure of stability has exactly the form

\[
\operatorname{rk}A=2,\qquad\det A=H.
\tag{9}
\]

The same proof applies to $F$.

In (9), both $A$ and $B=(E/A)^{**}$ are stable rank-two reflexive sheaves of determinant $H$. Semistability follows from the equal-slope subobject and quotient; integrality of the Picard group excludes equality with a rank-one slope. Moreover

\[
8\le h^0(E)\le h^0(A)+h^0(B).
\tag{10}
\]

A stable rank-two sheaf of determinant $H$ has no two independent sections which are dependent at the generic point: their saturated rank-one hull would have at least two sections and hence positive determinant, violating stability. For any four independent sections, the determinant map

\[
\bigwedge^2\mathbf C^4\longrightarrow H^0(X,H)
\tag{11}
\]

therefore has a kernel containing no decomposable bivector. Its kernel has dimension at most one, since every projective line meets the Plücker quadric $\operatorname{Gr}(2,4)\subset\mathbf P^5$. A zero kernel produces a genuine rank-six relation. A one-dimensional kernel is generated by a nonisotropic bivector, so restriction of the Plücker equation to its annihilator gives a genuine rank-five relation. Equation (10) supplies four sections on at least one factor.

If $h^0(E)\ge9$, one factor has at least five sections. The existing [five-section regeneration lemma](global-section-quadric-regeneration.md#five-sections-produce-six-independent-determinants) then gives a genuine rank-six relation. This proves the first part of the result.

## Fifth kernel section

The pairing from (5) is

\[
E\otimes F\longrightarrow\mathcal O_X(H).
\tag{12}
\]

Fix an isotropic vector $s$ in the canonical eight-dimensional section space of $E$. Let

\[
A_s=\ker\bigl(F\xrightarrow{s}\mathcal O_X(H)\bigr).
\tag{13}
\]

This is a rank-three reflexive sheaf of determinant $H$. It contains four independent canonical sections, which generate it away from a subset of codimension at least two.

Here is the elementary triality calculation, including that generation assertion. Write the underlying orthogonal eight-space as $W\oplus W^*$, where $\dim W=4$, and use

\[
S^+=\bigwedge^{\mathrm{even}}W,\qquad
S^-=\bigwedge^{\mathrm{odd}}W.
\]

After a spin transformation take $s=1$. The kernel of Clifford multiplication by $s$ on the opposite canonical section space is $K_s=\bigwedge^1W$. For an isotropic coordinate vector $x=w+\varphi$, Clifford multiplication on $u\in W$ is

\[
c(x)u=\bigl(\varphi(u),\,w\wedge u\bigr).
\tag{14}
\]

If $w\ne0$, then $\varphi(w)=0$ and the kernel of (14) is $\mathbf Cw$. The four canonical sections therefore have rank three and span the kernel (13). The locus $w=0$ is precisely the zero locus of $s$ on the original quadric. The four $w_i$ are four independent linear combinations of the original coordinate sections; their common zero locus has no divisor by primitivity. Together with $Z$, the exceptional locus has codimension at least two.

Globally, the image $G_s$ of these four sections has an exact presentation

\[
0\longrightarrow\mathcal O_X(-H)
\xrightarrow{(w_1,w_2,w_3,w_4)}\mathcal O_X^4
\longrightarrow G_s\longrightarrow0,
\tag{15}
\]

and $G_s\subset A_s$ is an equality outside codimension two. In particular

\[
H^0(A_s^*)=0:
\]

the dual embeds into $\mathcal O_X^4$, and a constant section in its image would be a linear relation among the independent $w_i$. Neither $G_s=A_s$ everywhere nor local freeness of $A_s$ is asserted.

Suppose now that $A_s$ has a fifth independent section. Use the four canonical sections and this fifth section, and write

\[
0\longrightarrow K\longrightarrow\mathcal O_X^5
\longrightarrow A_s'\longrightarrow0
\tag{16}
\]

for their image. Since the canonical four already generate in codimension one, $K$ is rank-two reflexive with determinant $-H$. Independence gives $H^0(K)=0$. Dualizing (16), the vanishing $H^0((A_s')^*)=H^0(A_s^*)=0$ gives five independent sections of $K^*$.

The reflexive rank-two determinant identity gives $K^*(-H)\simeq K$. Therefore $H^0(K^*(-H))=0$, which proves slope stability of $K^*$ because $\operatorname{Pic}(X)=\mathbf Z[H]$. Its determinant is $H$ and it has at least five sections, so the regeneration lemma produces a genuine rank-six relation.

We have proved the criterion

\[
\boxed{h^0(A_s)\ge5\quad\Longrightarrow\quad
\text{a genuine rank-six relation exists}.}
\tag{17}
\]

This argument does not require either halfspinor hull to be stable and does not require a regular vertex scheme.

## Parameter quadric

Set $N=h^0(F)$, and suppose no genuine rank-six relation exists. For every isotropic canonical $s$, the kernel

\[
\ker\bigl(H^0(F)\xrightarrow{s}H^0(H)\bigr)
\]

then has dimension exactly four, by (17) and the four canonical kernel sections.

The isotropic canonical sections are parametrized by a smooth six-quadric $Q_s\subset\mathbf P^7$. On this parameter quadric the canonical Clifford block is a matrix of linear forms

\[
\mathcal O_{Q_s}(-1)^8\longrightarrow\mathcal O_{Q_s}^8
\tag{18}
\]

of constant rank four, whose cokernel $T$ is a globally generated rank-four halfspinor bundle. Choose vector-space complements to the canonical eight sections in $H^0(F)$ and to the original eight coordinates in $H^0(H)$. The additional $m=N-8$ columns of the full multiplication matrix induce

\[
\mathcal O_{Q_s}(-1)^m\longrightarrow
T\oplus\mathcal O_{Q_s}^{r-8}.
\tag{19}
\]

This map is injective on every fibre. Otherwise an extra linear combination of the full section columns would lie in the image of the canonical block, giving a fifth kernel vector for that parameter $s$. Its quotient $R$ is consequently a vector bundle of rank

\[
k=r-N+4.
\tag{20}
\]

If $m>0$, its sixth Chern number is strictly positive. Indeed

\[
c(R)=\frac{c(T)}{(1-h)^m},
\qquad
c(T)=1+2h+2h^2+2\alpha,
\]

where $\alpha$ is one ruling class, $\int_{Q_s}h^6=2$ and $\int_{Q_s}\alpha h^3=1$. Hence

\[
\begin{aligned}
\int_{Q_s}c_6(R)
&=2\left[
\binom{m+5}{6}+2\binom{m+4}{5}
+2\binom{m+3}{4}+\binom{m+2}{3}\right]\\
&=\frac{m(m+1)(m+2)(m+7)(m+8)(m+9)}{360}>0.
\end{aligned}
\tag{21}
\]

Thus $k\ge6$, and (20) gives $N\le r-2$. When $m=0$ there are exactly eight sections. This proves (1) for $F$, and exchange of the halfspinors proves it for $E$.

The parameter quadric in this argument is a fixed smooth quadric in the canonical section space. It has no missing locus corresponding to the vertex of the original rational map. Thus the bundle injection and Chern obstruction remain valid for arbitrary curve-plus-point vertices on $X$.

## Ruling consequence

Suppose $Z=\varnothing$. The halfspinor hulls are now bundles and (6) is exact on all of $X$. Write

\[
c_3(E)=2a,\qquad c_3(F)=2b,\qquad a+b=d.
\tag{22}
\]

These are the two ruling intersection numbers of the cycle $\phi_*[X]$, so (22) holds whether or not $\phi$ is an embedding. Both bundles have $c_2=2H^2$. Threefold Riemann–Roch gives

\[
\chi(E)=2r-b,\qquad\chi(F)=2r-a.
\tag{23}
\]

The second sequence in (6), strictness and Serre duality give

\[
h^3(F)=0,\qquad h^2(F)=h^0(F)-8,
\]

and therefore

\[
\chi(F)=2h^0(F)-8-h^1(F)\le2h^0(F)-8.
\tag{24}
\]

If $r\ge10$, (1) becomes $h^0(F)\le r-2$, and (23)–(24) give $a\ge12$. The other halfspinor gives $b\ge12$, proving (2). If $r\le9$, nonnegativity of $c$ instead gives $d\le6r\le54$, so this exceptional range already has a uniform polarized Hodge bound.

For a closed immersion into $Q^6$, the accepted calculation is

\[
2ab=24d-6c-e(X),\qquad (a-12)(b-12)\le144.
\tag{25}
\]

After ordering $a\le b$, the condition $d>169$ forces $a\le12$. If no genuine rank-six relation exists, (2) forces $a=12$; (25) then gives $e(X)+6c=288$. Equality in (24) and (1) yields (4).

There is also a bound for the other section space. For $a>0$, the globally generated tautological line bundle $\xi$ on the sixfold $\mathbf P_X(E)$ has

\[
\xi^6=c_1(E)^3-2c_1(E)c_2(E)+c_3(E)=2a.
\]

Its complete image is a nondegenerate sixfold in $\mathbf P^{h^0(E)-1}$ of degree at most $2a$. The elementary degree bound by codimension plus one gives

\[
h^0(E)\le2a+6.
\tag{25a}
\]

Thus $a=12$ gives $h^0(E)\le30$. This bounded tautological volume does not make $H^3$ bounded by the same argument: $K_{\mathbf P(E)}=-4\xi+2\pi^*H$ and $K_{\mathbf P(E)}\xi^5=4d-8a$, which still retain the uncontrolled original degree.

For a general isotropic $s$ from this small ruling, let $Z_s$ be its twelve distinct zero points on $X$. The multiplication image lies in $H^0(\mathcal I_{Z_s}(H))$. Its kernel has exactly four sections by (17), whereas (4) gives $h^0(F)=r-2$. Consequently

\[
h^0(\mathcal I_{Z_s}(H))\ge r-6,
\qquad
\operatorname{rank}\bigl(H^0(H)\to H^0(Z_s,H|_{Z_s})\bigr)\le6.
\tag{26}
\]

Equivalently these twelve points span at most a $\mathbf P^5$ in the complete embedding. Their projection lies in the chosen ruling $\mathbf P^3$, but the complete embedding need not be linearly normal in the eight-coordinate model, so (26) is a separate constraint.

## Boundary exclusion

Continue under the contrary assumption in (3): $d>169$, a closed immersion into $Q^6$, and no genuine rank-six relation. The preceding calculation gives $a=12$, $h^0(F)=r-2$, and the parameter quotient $R$ in (19) has rank six. Here $m=r-10>0$, since $r\ge d/6$. Thus (21) gives

\[
\int_{Q_s}c_6(R)>0.
\tag{27}
\]

Moreover $R$ is a quotient of the constant vector bundle $H^0(X,H)\otimes\mathcal O_{Q_s}$. A general $\omega\in H^0(X,H)$ therefore induces a section of $R$ with a nonempty finite zero scheme. At such a zero $s$, the defining quotient says exactly that

\[
\omega=s\cdot t\quad\text{for some }t\in H^0(X,F).
\tag{28}
\]

We can arrange that every zero parameter $s$ has twelve distinct transverse zero points $Z_s$ on $X$. The parameters for which this fails form a proper closed subset $D\subset Q_s$ of dimension at most five, by generic transversality for the ruling planes. The incidence of pairs $([\omega],s)$ with $s\in D$ and $\omega$ vanishing in $R_s$ has fibres $\mathbf P^{r-7}$ over $D$, so its dimension is at most $r-2$. Its image is a proper subset of $\mathbf P H^0(H)$, of dimension $r-1$. Thus a general $\omega$ has no zero parameter in $D$.

Choose $\omega$ very general as well, and set $S=(\omega=0)$. Bertini makes $S$ smooth. The Noether–Lefschetz theorem of Moishezon gives

\[
\operatorname{Pic}(S)=\mathbf Z[H|_S].
\tag{29}
\]

Precisely, $h^{2,0}(X)=0$ whereas $p_g(S)=r-1>0$, so the evanescent $(2,0)$-cohomology is nonzero. For a very ample linear system this implies surjectivity of $\operatorname{Pic}(X)\to\operatorname{Pic}(S)$; Lefschetz gives injectivity. This full Picard-group formulation, including the meaning of very general, is stated in [Lopez–Maclean, Introduction, pp. 1–2](https://arxiv.org/pdf/math/0507362#page=1). No multiple of $H$ is required.

Fix one zero parameter $s$ in (27), with its lift $t$ in (28), and write $Z=Z_s$. Then $Z\subset S$ consists of twelve distinct points. Define on $S$

\[
B=\ker\bigl(F|_S\xrightarrow{s}\mathcal I_{Z/S}(H)\bigr).
\tag{30}
\]

The displayed map is surjective. Its kernel is a rank-three vector bundle: locally the ideal of a reduced point on a smooth surface has projective dimension one. Since $c_1(F|_S)=2H|_S$ and $\int_Sc_2(F|_S)=2d$, the exact sequence gives

\[
c_1(B)=H|_S,\qquad\int_Sc_2(B)=d-12.
\tag{31}
\]

The four canonical kernel sections restrict to $B$, and (28) makes $t|_S$ a fifth section. They are independent: globally $t$ is not in the canonical multiplication kernel because $s\cdot t=\omega\ne0$, and restriction $H^0(F)\to H^0(F|_S)$ is injective by $H^0(F(-H))=0$. The canonical four already generate $B$ off $Z$.

Let $B'$ be the image of these five sections and let $Q=B/B'$, a sheaf of finite length $\ell\ge0$. In

\[
0\longrightarrow K\longrightarrow\mathcal O_S^5\longrightarrow B'\longrightarrow0,
\]

the kernel $K$ is a rank-two vector bundle, since the surface is smooth and $B'$ is torsion-free. Independence gives $H^0(S,K)=0$. Chern classes give

\[
\det K=-H|_S,\qquad\int_Sc_2(K)=12-\ell\le12.
\tag{32}
\]

The identity $K^*(-H|_S)\simeq K$ and (29) now make $K^*$ slope stable. Indeed a destabilizing line subsheaf would have determinant $kH|_S$ for some $k\ge1$, and would give a section of $K((1-k)H|_S)$; multiplication by a nonzero section of $(k-1)H|_S$ would contradict $H^0(K)=0$.

Bogomolov's inequality on $S$ consequently gives

\[
\boxed{d=\int_Sc_1(K^*)^2\le4\int_Sc_2(K^*)\le48,}
\tag{33}
\]

contrary to $d>169$. This proves (3). In particular, the equality $e(X)+6c=288$ and the point condition (26) describe an intermediate branch excluded here in the high-degree embedding setting.

## Numerical limit

For arbitrary vertices, put

\[
t=2d-c_2(E)H=2d-c_2(F)H.
\]

The equality follows from (5). Taking degree-two Chern characters in (7) shows that the one-dimensional cycle of either canonical cokernel has $H$-degree $2t$, hence $t\ge0$. Semistability and Bogomolov give $0\le t\le d/2$.

Set $n=h^0(E)$, $m=h^0(F)$, $u=h^0(E')-8$ and $v=h^0(F')-8$. Restriction to a general smooth $S\in|H|$ avoiding the finite singularities of the hulls gives

\[
\chi(E|_S)=\frac{c-d}{3}+t,
\qquad
h^0(E|_S)\le n+v,
\qquad
h^2(E|_S)=h^0(F|_S)\le m+u.
\]

Here the two restriction sequences use $E(-H)=F^*$ and $F(-H)=E^*$; also $h^1(E^*)=u$ and $h^1(F^*)=v$ by (7). Thus

\[
c-d+3t\le3(n+m+u+v).
\tag{34}
\]

In particular, two hulls with exactly eight sections give $c-d+3t\le48$. This remains a difference estimate, not an absolute bound for $c$ or $d$.

The parameter-bundle Chern calculation by itself stops at quotient rank six. For every $m\ge1$, a general map

\[
\mathcal O_{Q_s}(-1)^m\longrightarrow T\oplus\mathcal O_{Q_s}^{m+2}
\]

is everywhere injective, because its Hom bundle is globally generated and the rank-drop locus has expected codimension seven on a sixfold. Thus arbitrary $m$ admit formal rank-six quotients of exactly the shape in (19). The boundary exclusion uses the additional Calabi–Yau multiplication map and its very general surface, beyond these parameter-bundle Chern classes.

The section theorem makes a large halfspinor section space useful: it either regenerates a genuine rank-six relation or satisfies (1). The later pencil extension theorem bounds the Hodge sum of every smooth six-quadric embedding, so this embedded class no longer depends on resolving the arbitrary rank-six vertex problem. Selecting a useful projection in the general rank-eight situation, controlling non-embedding projections, and closing the existing arbitrary rank-six vertex branch remain open steps. The absolute Hodge-sum proposition remains unresolved.

## Follow-up

The [canonical-subpencil refinement](rank-eight-canonical-subpencil-reduction.md) gives an actual rank-five-or-six relation whenever a qualifying smooth-product ruling degree is less than $h^0(H)-2$. In the absence of every rank-at-most-six relation, both ruling degrees therefore grow linearly with the cube. This statement allows the rank-five alternative and does not require a projection embedding.

## Actual theta-kernel continuation

For the actual general theta star, the [fixed-kernel theorem](endpoint-theta-rank-eight-fixed-kernel.md) proves that the distinguished rank-three contraction hull is exactly $\operatorname{coker}[\mathcal O_X(-H)\to\mathcal O_X^4]$ and has four global sections. It also gives the exact halfspinor cohomology table when the full coordinate base is empty. The proposed fifth-kernel-section mechanism therefore requires additional geometry; variation of the theta parameter alone does not provide that section.
