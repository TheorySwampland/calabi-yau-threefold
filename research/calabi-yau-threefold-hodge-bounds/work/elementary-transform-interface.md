# Elementary-transform interface

Research date: 2026-10-12. For every integer \(n\geq1\), this note constructs two components in the original toric boundary-curve blowup class whose common bad surface has charge \(n\). The two sides have distinct toric point blowdowns, satisfy the logarithmic normal equation, and admit an explicit common ample polarization. Their gluing is an actual projective simple normal-crossing threefold with a remaining logarithmic boundary.

Consequently a single interface, even with these normal and projectivity conditions, does not bound the number of centres. The construction is not a closed semistable Calabi–Yau central fibre: its remaining boundary has not been attached to further components. In particular it does not circumvent the global split-scroll obstruction in [cyclic-scroll-normal-obstruction.md](cyclic-scroll-normal-obstruction.md).

We work over \(\mathbb C\), write divisor classes additively, and use the convention that \(\mathbb P(E)\) parametrizes one-dimensional quotients of \(E\).

## General matching restriction

Consider a degree-two interface as in [degree-two-centre-normal.md](degree-two-centre-normal.md). Let \((S,C)\) be its double-surface pair, with \(C\) the prospective triple boundary. Let \(N_L,N_R\) be its two normal line bundles, and assume

\[
N_L+N_R=-C=K_S.
\tag{1}
\]

Let \(E_i\) be an exceptional curve of the left internal point blowdown and \(F_j\) an exceptional curve of the right internal point blowdown. Because the centres are distinct smooth boundary points,

\[
C\cdot E_i=C\cdot F_j=1.
\]

Neither endpoint surface is a host of a threefold blowup centre. Its normal line bundle therefore pulls back from its own toric predecessor, giving

\[
N_L\cdot E_i=0,
\qquad
N_R\cdot F_j=0.
\]

Intersecting (1) with these curves yields

\[
\boxed{
N_R\cdot E_i=-1,
\qquad
N_L\cdot F_j=-1.
}
\tag{2}
\]

Thus the two exceptional systems cannot have a common curve, or even a common numerical curve class. Moreover, a nef normal bundle on either side rules out any positive-charge partner of this kind. The construction below shows that the required negativity is compatible with actual components and an ample gluing.

## Double surface

Start with

\[
T_L=\mathbb P^1\times\mathbb P^1,
\qquad
s^2=f^2=0,
\qquad s\cdot f=1,
\]

where \(f\) is the fibre class of a fixed ruling and \(s\) is the section class. Choose the full toric boundary to consist of two sections and two fibres. Let \(p_1,\ldots,p_n\) be distinct points on one of the sections, avoiding its two boundary nodes. They lie on distinct ruling fibres. Set

\[
\pi_L:S=\operatorname{Bl}_{p_1,\ldots,p_n}T_L\longrightarrow T_L,
\]

and denote the exceptional curves by \(E_1,\ldots,E_n\). The symbols \(s,f\) henceforth mean their pullbacks to \(S\). The strict boundary cycle is

\[
C=C_0+C_\infty+Q_0+Q_\infty,
\qquad
C_0=s-\sum_iE_i,
\quad C_\infty=s,
\quad Q_0=Q_\infty=f.
\tag{3}
\]

Here the equalities specify divisor classes; \(Q_0,Q_\infty\) are distinct curves. In particular

\[
K_S=-2s-2f+\sum_iE_i=-C,
\qquad \kappa(S,C)=n.
\tag{4}
\]

For each \(i\), the strict transform of the ruling fibre through \(p_i\) is

\[
F_i=f-E_i.
\tag{5}
\]

These are pairwise disjoint \((-1)\)-curves. They satisfy

\[
F_i\cdot C_0=0,
\qquad F_i\cdot C_\infty=1,
\qquad E_i\cdot F_j=\delta_{ij}.
\]

Contracting all \(F_i\) gives a second toric model

\[
\pi_R:S\longrightarrow T_R\simeq\mathbb F_n.
\tag{6}
\]

Indeed, this is the sequence of elementary transformations of the original ruling at the points \(p_i\). The resulting ruling has two disjoint sections of self-intersection \(-n\) and \(n\), the images of \(C_0\) and \(C_\infty\). They and the images of \(Q_0,Q_\infty\) form the full toric boundary of \(\mathbb F_n\). Write \(s_R\) for its negative section and \(f_R\) for its fibre. Then

\[
\pi_R^*s_R=s-\sum_iE_i,
\qquad
\pi_R^*f_R=f.
\tag{7}
\]

Equivalently, \(S\) is the blowup of \(T_R\) at \(n\) distinct smooth points on its positive toric section, with exceptional system \(\{F_i\}\). Those points again avoid the boundary nodes, since their base coordinates are the original distinct nonzero finite coordinates of the \(p_i\).

## Normal bundle

Choose toric line bundles on the two models by

\[
L_L=-s-f\quad\text{on }T_L,
\qquad
L_R=-s_R-f_R\quad\text{on }T_R.
\]

Their pullbacks to \(S\) are

\[
N_L=-s-f,
\qquad
N_R=-s-f+\sum_iE_i.
\tag{8}
\]

They satisfy the required identity as line bundles, not only numerically:

\[
\boxed{N_L+N_R=K_S=-C.}
\tag{9}
\]

Their degrees on the exceptional curves are

| Curve | \(N_L\)-degree | \(N_R\)-degree |
| --- | ---: | ---: |
| \(E_i\) | \(0\) | \(-1\) |
| \(F_i\) | \(-1\) | \(0\) |

Thus the two sides exhibit exactly the normal transport in (2).

## Threefold component

For \(\alpha=L,R\), form the smooth projective toric threefold

\[
\overline V_\alpha
=\mathbb P_{T_\alpha}(\mathcal O\oplus L_\alpha)
\]

with its full toric boundary. Select the section given by the quotient onto \(L_\alpha\); its normal bundle is \(L_\alpha\).

Blow up the \(n\) projective-line fibres over the point centres of \(\pi_\alpha\). Each centre is a smooth rational curve contained in the single vertical toric boundary divisor over the section carrying those points. It meets each of the two horizontal boundary sections transversely once and meets no other boundary divisor. The centres are pairwise disjoint, and each has normal bundle \(\mathcal O_{\mathbb P^1}^{\oplus2}\). Thus they satisfy the original boundary-curve centre conditions and lie in the opposite-endpoint case of [degree-two-centre-normal.md](degree-two-centre-normal.md#normal-bundle).

Since blowing up commutes with the flat projective-bundle projection, the resulting threefold is

\[
V_\alpha
=\mathbb P_S(\mathcal O\oplus N_\alpha).
\tag{10}
\]

The strict selected section is \(S\) with normal bundle \(N_\alpha\). Its opposite section is another copy of \(S\). These are exactly the two bad boundary surfaces: each has the \(n\) internal point blowups, whereas the vertical host surface is unchanged as a surface because the centres are Cartier divisors in it, and the other vertical surfaces are untouched. Their induced boundary pairs remain toric.

Let \(p_\alpha:V_\alpha\to S\) be the projection, and let \(B_\alpha\) denote the strict transform of the full toric boundary, excluding the exceptional divisors. Then

\[
B_\alpha=S_\alpha+S_\alpha^{\mathrm{opp}}+p_\alpha^{-1}C,
\qquad
K_{V_\alpha}+B_\alpha\sim0.
\tag{11}
\]

The latter identity follows either from the boundary blowup calculation or from the canonical divisor formula for the projective bundle and \(K_S+C\sim0\).

## Common polarization

We first record an elementary ample criterion on this particular surface. If \(r>0\), \(a>r\), and \(b>rn\) are integers, then

\[
D=a s+b f-r\sum_iE_i
\tag{12}
\]

is ample. Its intersections with \(E_i\) and \(C_0\) are \(r\) and \(b-rn\), respectively. Any other irreducible curve is the strict transform of a curve of class \(\alpha s+\beta f\) on \(T_L\), with multiplicities \(m_i\geq0\) at the centres. Here \(\alpha,\beta\geq0\), not both zero. Because the curve does not contain the section carrying the centres,

\[
\sum_i m_i\leq\beta.
\]

Consequently

\[
D\cdot\Gamma
=a\beta+b\alpha-r\sum_i m_i
\geq(a-r)\beta+b\alpha>0.
\]

Also \(D^2=2ab-r^2n>0\). The Nakai–Moishezon criterion proves ampleness. The form of the criterion used here is recalled in Hartshorne, [*Ample vector bundles*, Proposition 1.4](https://www.numdam.org/item/PMIHES_1966__29__63_0.pdf).

Now take

\[
\boxed{H=3s+(2n+1)f-\sum_iE_i.}
\tag{13}
\]

The criterion applies to each of

\[
\begin{aligned}
H&=3s+(2n+1)f-\sum_iE_i,\\
H-N_L&=4s+(2n+2)f-\sum_iE_i,\\
H-N_R&=4s+(2n+2)f-2\sum_iE_i.
\end{aligned}
\tag{14}
\]

Thus all three line bundles are ample. If \(\xi_\alpha=\mathcal O_{V_\alpha}(1)\), set

\[
A_\alpha=\xi_\alpha\otimes p_\alpha^*\mathcal O_S(H-N_\alpha).
\tag{15}
\]

This is the tautological line bundle for the projective bundle associated to

\[
\mathcal O_S(H-N_\alpha)\oplus\mathcal O_S(H).
\]

A direct sum of ample line bundles is ample as a vector bundle, and its tautological line bundle is ample; see Hartshorne, [Propositions 2.2 and 3.2](https://www.numdam.org/item/PMIHES_1966__29__63_0.pdf). Therefore \(A_L,A_R\) are ample. Their restrictions are

\[
A_\alpha|_{S_\alpha}=\mathcal O_S(H),
\qquad
A_\alpha|_{S_\alpha^{\mathrm{opp}}}
=\mathcal O_S(H-N_\alpha).
\tag{16}
\]

In particular the common polarization agrees as a line bundle on the interface. It has

\[
\begin{gathered}
H\cdot E_i=1,
\qquad H\cdot F_i=2,
\qquad H^2=11n+6,\\
H\cdot C=3n+8,
\qquad H\cdot N_L=-2n-4,
\qquad H\cdot N_R=-n-4.
\end{gathered}
\tag{17}
\]

These growing degrees are part of the construction; no fixed degree or volume budget is asserted.

## Projective gluing

There is a direct projective realization of the gluing, avoiding an abstract existence argument for a pushout. Twisting the rank-two bundles in (10) identifies

\[
V_\alpha\simeq\mathbb P_S(\mathcal O\oplus N_\alpha^{-1}),
\]

with the selected section now the quotient onto \(\mathcal O\). In the smooth projective fourfold

\[
q:W=\mathbb P_S
(\mathcal O\oplus N_L^{-1}\oplus N_R^{-1})
\longrightarrow S,
\tag{18}
\]

the quotients which kill the third or second summand give closed copies of \(V_L\) and \(V_R\). Their intersection is exactly the common quotient-\(\mathcal O\) section. Their union

\[
X=V_L\cup_S V_R\subset W
\tag{19}
\]

is projective and simple normal-crossing: in a local trivialization it is the union of coordinate hyperplanes \(xy=0\) in a projective-plane bundle, and near the intersection the quotient-\(\mathcal O\) coordinate is nonzero.

Moreover,

\[
\mathcal A_W=\mathcal O_W(1)\otimes q^*\mathcal O_S(H)
\tag{20}
\]

is ample, since it is the tautological bundle of the direct sum of the three ample line bundles in (14). It restricts to \(A_L,A_R\). Thus \(\mathcal A_W|_X\) is an actual ample line bundle on the glued threefold.

The logarithmic boundary can also be kept explicitly. Let \(D_\infty\subset W\) be the divisor of quotients which kill the \(\mathcal O\) summand. Then

\[
D=(D_\infty+q^{-1}C)|_X
\]

restricts on either component to the remaining boundary in (11). If \(\xi=c_1(\mathcal O_W(1))\), the canonical and divisor formulas give

\[
\begin{aligned}
K_W&=-3\xi+q^*(K_S-N_L-N_R),\\
[X]&=2\xi+q^*(N_L+N_R),\\
[D_\infty]&=\xi.
\end{aligned}
\]

Adjunction therefore yields

\[
K_X+D\sim q^*(K_S+C)|_X\sim0.
\tag{21}
\]

This makes \((X,D)\) a projective logarithmic pair with the prescribed interface data.

## Limit of the construction

The curve \(C\) has not become a triple locus of \(X\); \(X\) has only two components. For the unadorned two-component union,

\[
\mathcal T_X^1|_S
\simeq N_L\otimes N_R
\simeq\mathcal O_S(-C).
\tag{22}
\]

This line bundle is nontrivial, as witnessed by its negative \(H\)-degree in (17). Hence this union is not itself the central fibre of a semistable smoothing with smooth total space. In a completed central fibre, additional components along \(C\) would supply the triple-locus contribution appearing in the logarithmic normal equation (9).

The unglued opposite sections in (16), the good boundary surfaces, the compatibility at triple and higher strata, global projectivity after all attachments, and smoothability all remain to be solved. The established conclusion is exactly that arbitrary charge survives the original component geometry, distinct toric blowdown systems, the full interface normal identity, and an actual ample projective gluing of one edge.
