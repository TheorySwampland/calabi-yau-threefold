# A Gorenstein low-equation host produces an exact Fano extension

Date: 2026-10-27. Status: new actual-presentation criterion, pending separate mathematical review. Graded adjunction on the ring defined by the retained equations produces a nonzero compatible negative-weight class. Its ideal map integrates by an exact polynomial construction. In particular, the weight-four branch needs no separate vanishing of its primary obstruction. The required host dimension and Gorenstein property are additional hypotheses on the actual full section ring; their existence is not established for every minimum selector.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold over $\mathbf C$, and let $H$ be an integral nef and big divisor. Use the established full-ring ample model

$$
f:X\longrightarrow Y,\qquad H=f^*A_Y,\qquad
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad V=H^3.
\tag{1}
$$

Here $A_Y$ is ample Cartier, $Y$ is normal canonical Gorenstein with $K_Y\simeq\mathcal O_Y$, and $f$ is crepant. The full ring is normal and Cohen–Macaulay of dimension four, with $R_0=\mathbf C$ and graded canonical module $\omega_R\simeq R$. These are the hypotheses and conclusions used in the accepted [nef-big integration theorem](nef-big-negative-weight-extension-integration.md#the-smooth-bundle-and-the-singular-cone).

Suppose that a minimal weighted presentation

$$
P=\mathbf C[x_1,\ldots,x_n]\twoheadrightarrow R=P/I
\tag{2}
$$

has variable weights at most three and minimal equation weights at most six. The actual no-Francia minimum-selector branch satisfies these bounds by the [cubic embedding and obstruction-window theorem](no-francia-cubic-embedding-and-obstruction-window.md#the-actual-remaining-deformation).

Fix $q\in\{4,5\}$, and define the actual low-equation host and its quotient ideal by

$$
J_q=P\cdot\bigoplus_{d\le q}I_d,
\qquad A_q=P/J_q,
\qquad N_q=I/J_q\subset A_q.
\tag{3}
$$

Assume that $A_q$ is equidimensional of dimension five and graded Gorenstein, with

$$
\boxed{\omega_{A_q}\simeq A_q(-q).}
\tag{4}
$$

The ideal $N_q$ has grade one; this follows from the stated equidimensional Cohen–Macaulay hypotheses and $A_q/N_q=R$, as verified below. No normality or local complete-intersection hypothesis on $A_q$ is imposed.

Then there is a canonical line of nonzero ideal maps

$$
\operatorname{Hom}_{A_q}(N_q,A_q)_{-q}\simeq\mathbf C.
\tag{5}
$$

Every nonzero choice $\Psi$ determines a nonzero actual cone tangent class $\varphi\in T_R^1(-q)$ and an exact positively graded flat extension

$$
\boxed{
B_\Psi=A_q[t]\big/(g-t\Psi(g):g\in N_q),
\qquad \deg t=q,
\qquad B_\Psi/(t)\simeq R.
}
\tag{6}
$$

It produces a nonconical normal canonical Gorenstein Fano fourfold $Z_q$ containing $Y$ as an ample anticanonical Cartier divisor, with

$$
\boxed{
\mathcal O_{Z_q}(Y)|_Y\simeq qA_Y,
\qquad (-K_{Z_q})^4=q^3V\le V_4.
}
\tag{7}
$$

Here $V_4$ denotes the accepted absolute anticanonical-volume bound for canonical Gorenstein Fano fourfolds. The bounded nef-volume consequence gives a uniform Hodge bound for the original smooth sources in this presentation branch.

| Parameter weight | Equations retained in $A_q$ | Possible nonzero values of $\varphi$ | Volume consequence |
| --- | --- | --- | --- |
| $q=4$ | All equations through weight four | Linear values on quintics and quadratic values on sextics | $64V\le V_4$ |
| $q=5$ | All equations through weight five | Linear values on sextics | $125V\le V_4$ |

## Grade one and graded adjunction

For this proof write $A=A_q$ and $N=N_q$. Since $R$ is a domain, $N$ is prime. The ring $A$ is an equidimensional finite-type Cohen–Macaulay ring of dimension five, while $A/N$ has dimension four. Thus $N$ has height one. All associated primes of $A$ are minimal and have five-dimensional quotients. None can contain $N$, because that would give a five-dimensional quotient of $A/N$. Prime avoidance therefore supplies a nonzerodivisor in $N$. Consequently

$$
\operatorname{grade}_A N=1,
\qquad \operatorname{Hom}_A(R,A)=0.
\tag{8}
$$

The codimension-one canonical-module adjunction formula gives

$$
\omega_R\simeq\operatorname{Ext}^1_A(R,\omega_A).
\tag{9}
$$

This formula and its residue exact sequence are the standard Gorenstein adjunction input in [Papadakis–Reid, *Kustin–Miller unprojection without complexes*, §1, pp. 1–2](https://arxiv.org/pdf/math/0011094#page=1). Their hypotheses allow nonnormal hosts. We use the graded version and prove the particular flat family directly below.

Apply $\operatorname{Hom}_A(-,A)$ to $0\to N\to A\to R\to0$. Equation (8) and $\operatorname{Ext}^1_A(A,A)=0$ give

$$
0\longrightarrow A\longrightarrow
\operatorname{Hom}_A(N,A)\longrightarrow
\operatorname{Ext}^1_A(R,A)\longrightarrow0.
\tag{10}
$$

By (4), (9), and $\omega_R\simeq R$,

$$
\operatorname{Ext}^1_A(R,A)(-q)\simeq R,
\qquad \operatorname{Ext}^1_A(R,A)\simeq R(q).
\tag{11}
$$

Our shift convention is $M(a)_d=M_{a+d}$. Taking degree $-q$ in (10), positive grading gives $A_{-q}=0$ and $R(q)_{-q}=R_0=\mathbf C$. Hence

$$
\operatorname{Hom}_A(N,A)_{-q}\xrightarrow{\sim}\mathbf C.
\tag{12}
$$

This proves (5). The resulting map is unique up to nonzero scalar. No choice of a graded splitting of the entire sequence (10) is required. The proof also does not require $\Psi$ to be injective on a possibly reducible host.

## A nonzero class on the full ring

Choose homogeneous generators $g_1,\ldots,g_s$ of $N$ coming from the remaining minimal equations of $I$. They have degrees in $(q,6]$. The construction of $J_q$ gives

$$
N_d=0\quad(d\le q),
\qquad \Psi(g_i)\in A_{\deg g_i-q}.
\tag{13}
$$

For $q=4$, those values have degrees one or two. For $q=5$, they have degree one. Every such graded piece maps isomorphically from $A$ to $R$. Since $\Psi\ne0$, some generator has a nonzero value, and this value remains nonzero in $R$.

Compose $I\twoheadrightarrow N\xrightarrow{\Psi}A\twoheadrightarrow R$. It is a homogeneous $P$-linear map of degree $-q$ and kills $I^2$, so it defines

$$
0\ne\varphi\in\operatorname{Hom}_R(I/I^2,R)_{-q}.
\tag{14}
$$

All full-ring syzygies are respected because $\Psi$ is an actual $A$-module homomorphism. This conclusion is not obtained by lifting an arbitrary map on an Artin reduction.

For the polynomial presentation, cotangent cohomology gives

$$
T_R^1(-q)=
\operatorname{coker}\!\left[
\operatorname{Der}_{\mathbf C}(P,R)_{-q}
\longrightarrow\operatorname{Hom}_R(I/I^2,R)_{-q}
\right].
\tag{15}
$$

A degree-$-q$ derivation would send $x_i$ to $R_{\deg x_i-q}=0$, because $\deg x_i\le3<q$. The derivation space in (15) is zero. Therefore the nonzero map (14) is a nonzero class in $T_R^1(-q)$.

## Exact flatness from the ideal map

Set $h_i=\Psi(g_i)\in A$ and

$$
K=(g_i-th_i:1\le i\le s)\subset A[t],
\qquad B=A[t]/K.
\tag{16}
$$

The ideal in (16) is independent of the chosen generating set: $A$-linearity expresses $g-t\Psi(g)$ as the same combination of the displayed generators for every $g\in N$. Each equation is homogeneous because $\deg h_i=\deg g_i-q$.

We prove the colon identity

$$
\boxed{(K:t)=K.}
\tag{17}
$$

Suppose $tb=\sum_i a_i(t)(g_i-th_i)$ in $A[t]$. Reducing modulo $t$ gives

$$
\sum_i a_i(0)g_i=0\quad\text{in }A.
\tag{18}
$$

Applying the actual ideal map $\Psi$ gives $\sum_i a_i(0)h_i=0$. Thus

$$
\sum_i a_i(0)(g_i-th_i)=0\quad\text{in }A[t].
\tag{19}
$$

Subtract this identity from the expression for $tb$. Every remaining coefficient $a_i(t)-a_i(0)$ is divisible by $t$. The polynomial variable $t$ is a nonzerodivisor on $A[t]$, even if $A$ has zero divisors. Cancellation gives

$$
b=\sum_i\frac{a_i(t)-a_i(0)}t(g_i-th_i)\in K.
\tag{20}
$$

This proves (17), so $t$ is regular on $B$ and $B/(t)=R$.

Positive grading makes $B$ separated for powers of $t$: a fixed nonzero homogeneous element cannot be divisible by arbitrarily large powers of the positive-degree element $t$. Since $B/(t)$ is a domain, the lowest nonzero $t$-orders of two elements show that $B$ is a domain. In particular, $\mathbf C[t]\hookrightarrow B$ and $B$ is torsion free, hence flat, over the principal ideal domain $\mathbf C[t]$.

Modulo $t^2$, the equations are exactly $g_i-t\Psi(g_i)$, and the retained equations $J_q$ remain unchanged. Thus the first-order class is the nonzero $\varphi$ constructed in (14), up to the harmless choice of sign for $t$.

This constructs the complete polynomial family. It does not assume the vanishing of any $T_R^2(-mq)$. In particular, for $q=4$ its actual primary obstruction and all higher obstructions vanish because the exact family has already been constructed.

## Normality and the canonical module

For clarity, the flat family has the normality and canonical-module properties required by the extension theorem. Its dimension is five. At its graded maximal ideal, the regular quotient $B/(t)=R$ is four-dimensional Gorenstein, so $B$ is Cohen–Macaulay and Gorenstein there.

It is regular at every height-one prime of that local ring. If the prime contains $t$, it is $(t)$ and its localization has maximal ideal generated by $t$. If a height-one prime $\mathfrak p$ does not contain $t$, choose $\mathfrak q$ minimal over $\mathfrak p+(t)$ inside the graded maximal ideal. Catenarity and the principal ideal theorem give $\operatorname{ht}\mathfrak q=2$. The quotient $B_{\mathfrak q}/tB_{\mathfrak q}$ is a height-one localization of the normal ring $R$, hence a discrete valuation ring. Lifting its regular parameter and adjoining $t$ shows that $B_{\mathfrak q}$ is regular; so is $B_{\mathfrak p}$. Serre's criterion proves normality at the graded vertex.

The normal and Gorenstein loci are open. Their complements are invariant under the positive grading, and every nonempty invariant closed subset contains the vertex. Both properties therefore hold on all of $\operatorname{Spec}B$. Graded adjunction for the regular element of degree $q$ gives

$$
\omega_R\simeq(\omega_B/t\omega_B)(q),
\qquad \boxed{\omega_B\simeq B(-q).}
\tag{21}
$$

No normality of $A_q$ was used. Nor does this argument assert that the natural map $A_q\to B$ is injective.

## The canonical Fano consequence

Let $Z_q=\operatorname{Proj}B$. The closed subscheme $t=0$ is $Y=\operatorname{Proj}R$. Near $Y$, the full section ring of the ample Cartier divisor $A_Y$ supplies nonvanishing sections of two consecutive sufficiently large degrees. Their ratio trivializes $\mathcal O_{Z_q}(1)$ near each point of $Y$. Away from $Y$, the nonvanishing degree-$q$ section $t$ trivializes $\mathcal O_{Z_q}(q)$. Consequently

$$
\mathcal O_{Z_q}(Y)=\mathcal O_{Z_q}(q)
\quad\text{is ample Cartier},
\qquad \mathcal O_{Z_q}(Y)|_Y=qA_Y.
\tag{22}
$$

Sheafifying (21) gives $K_{Z_q}\sim-Y$. The canonical Cartier section $Y$ and normality of $Z_q$ put this actual extension within the accepted [canonical-section cone alternative](nef-big-negative-weight-extension-integration.md#the-canonical-extension-and-the-hodge-consequence): it is canonical Gorenstein Fano or the generalized cone over $(Y,qA_Y)$.

The class $\varphi\ne0$ excludes the cone alternative. Precisely, the [higher-weight comparison](nef-big-negative-weight-extension-integration.md#a-higher-weight-direction) identifies $T_R^1(-q)$ with the weight-minus-one tangent for the full section ring of $qA_Y$. The first square-zero neighborhood of $Y$ in $Z_q$ has this nonzero class. A generalized cone has the retraction onto its section used in that theorem, hence a split first neighborhood.

Thus $Z_q$ is canonical Gorenstein Fano, and intersection with its anticanonical section gives

$$
(-K_{Z_q})^4=Y^4=(qA_Y)^3=q^3H^3.
\tag{23}
$$

The accepted Fano volume bound proves (7). The [bounded nef-volume consequence](nef-big-fourfold-extension.md#hodge-bound) then controls the Hodge numbers of the smooth crepant sources. No smoothness of $Y$, no simultaneous resolution of the extension, and no Picard-rank-one assumption are added.

## The remaining host theorem

The criterion is verifiable on the actual low-equation quotient, without first computing $T_R^1$. For example, put $w_i=\deg x_i$ and $c=n-5$. The stated host hypotheses amount to equidimensionality of dimension five, Cohen–Macaulayness, and a minimal graded $P$-resolution of length $c$ whose last module is

$$
P\!\left(-\left(\sum_iw_i-q\right)\right)
\tag{24}
$$

with rank one. The rank-one last module supplies the Gorenstein property, and its shift supplies (4). These are properties of $P/J_q$, not merely of the original Gorenstein quotient $R=P/I$.

The exact quartic-generator count, including its Francia localization, does not imply those hypotheses. Neither does the bound of six on the relation weights or the bound of nine on first-syzygy weights. The no-Francia branch still permits presentations having no equation above weight $q$; then $J_q=I$ and $A_q=R$ has dimension four, so the criterion does not apply. No accepted minimum-selector theorem excludes that possibility throughout the low-Chern range.

The new source branch is therefore precise: an actual five-dimensional Gorenstein low-equation host of canonical degree $-4$ or $-5$ produces the compatible class, its exact integration, and the absolute volume and Hodge bound. The remaining production problem is to prove these host properties for an additional class of minimum selectors, or to derive a separate geometric alternative when the host has different dimension, depth, type, or canonical degree.
