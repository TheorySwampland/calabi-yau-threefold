# An exterior continuation of the resonant fiber

## Result

Let \(B\) be the \(s=1\) fiber of [flag-resonant-continuation.md](flag-resonant-continuation.md). The complete homogeneous first-order image at the exterior relation \(a_3a_5=0\) is
\[
\operatorname{im}\left(T^1_B(0)\longrightarrow
(B/(a_3,a_5))_2\right)
=a_4\operatorname{span}_{\mathbf C}
\{a_4,b_0,\ldots,b_{22}\}.
\tag{1}
\]
It has dimension \(24\). Every direction in this image integrates simultaneously through the exact flat family
\[
a_3a_5=a_4L,
\qquad
L=\lambda_*a_4+\sum_{j=0}^{22}\lambda_jb_j,
\tag{2}
\]
keeping every other equation of \(B\). This gives actual mergers among exterior components.

For the additional target \(qb_3=0\), the complete image is instead
\[
\operatorname{im}\left(T^1_B(0)\longrightarrow
(B/(q,b_3))_2\right)=0.
\tag{3}
\]
Both calculations allow arbitrary corrections to all companion equations. The vanishing in (3) is only a first-order statement, up to coordinate changes. It is not an all-order obstruction to merging the central component with its exterior attachments.

## Fiber and grading

Use the notation of the resonant family:
\[
u=a_0,\quad a=a_1,\quad y=a_2,\quad c=a_7,
\quad v=b_0,\quad b=b_1,\quad x=b_2,\quad d=b_{22},
\]
with vertices \(p,q,T\). The eighteen changed equations at \(s=1\) are those in (2)–(4) of the cited note, in particular
\[
uv=pq=T^2,\quad Tx=up,\quad Ty=va,
\quad xq=Tu,\quad yq=Td.
\tag{4}
\]
Every other original nonedge of \(\Delta_{30}\) remains zero. None of the eighteen changed equations involves \(a_3,a_4,a_5\), or \(b_3\).

A residual grading is obtained by taking independent degree coordinates after eliminating \(v,b,c,d,q,x,y,T\), with
\[
\begin{aligned}
\deg v&=\deg T=\deg u,\\
\deg b&=\deg u+\deg p-\deg a,\\
\deg c&=2\deg u-\deg a,\\
\deg d&=\deg u+\deg a-\deg p,\\
\deg q&=2\deg u-\deg p,\\
\deg x&=\deg p,\qquad \deg y=\deg a.
\end{aligned}
\tag{5}
\]
In particular, the degrees of \(a_3,a_5,b_3\) are independent of every other variable degree. This grading need not be preserved by a deformation: it decomposes the complete finite-dimensional tangent calculation into smaller systems.

For either relation \(rs=0\), evaluation of a tangent vector modulo \((r,s)_2\) removes the correction \(r\ell_s+s\ell_r\) induced by any ambient linear coordinate change. Thus (1) and (3) are intrinsic images of \(T^1_B(0)\), not just lists of selected equation replacements.

## Full image at a3a5

A basis monomial of \((B/(a_3,a_5))_2\) contains neither \(a_3\) nor \(a_5\). Its correction character for \(a_3a_5\) has coefficient \(-1\) in both independent degree coordinates. Consequently a quadratic companion equation can have a correction in that character only if its leading monomial contains both \(a_3\) and \(a_5\). The sole such generator is \(a_3a_5\) itself.

This argument excludes companions only after their possible contributions have been considered through the grading. It does not impose a fixed-equation ansatz on the full tangent problem. Every nonzero projected tangent character is covered.

The necessary and sufficient equations for a correction \(M\) are therefore
\[
wM=0\quad\text{in }B
\quad\text{for every }w\in
\{u,a,y,a_6,c,p,q,T\}.
\tag{6}
\]
These are precisely the shared-factor syzygies of the unchanged nonedge \(a_3a_5\). All relatively prime leading pairs contribute Koszul relations with zero image in \(B\).

The calculation in [flag-resonant-exterior-calculation.py](flag-resonant-exterior-calculation.py) solves (6) by exact normal forms and rational row reduction. There are \(214\) quotient target monomials, grouped into \(166\) characters, with at most five unknowns in a character. Its kernel is exactly the twenty-four independent monomials in (1). No earlier tangent enumeration or old resonant-family Gröbner certificate is rerun.

## Simultaneous integration

Equation (2) is flat over the entire polynomial parameter ring
\[
\mathbf C[\lambda_*,\lambda_0,\ldots,\lambda_{22}].
\]
To prove this, use the monomial order from the resonant family, increasing the weights of \(a_3,a_5\) to three and retaining every other weight. Total degree is compared first. The leading term of the new equation is \(a_3a_5\): its weight is six, while every monomial of \(a_4L\) has weight at most five. None of the previous changed equations involves these two variables, so their leading terms are unaffected.

Every new shared-factor S-pair has remainder
\[
\pm w a_4L,
\qquad w\in\{u,a,y,a_6,c,p,q,T\}.
\]
The quadratic \(wa_4\) is an unchanged nonedge in every case. Hence these remainders vanish directly through unchanged monomial equations, with no further correction.

The previous reductions remain valid. A previous pair involving a changed equation has at most one of \(a_3,a_5\), and its replacement tails contain neither. Such a reduction can never acquire the new leading monomial \(a_3a_5\). Pairs of unchanged monomial equations were already zero. This proves the complete monic Gröbner criterion without repeating the old 549-pair calculation.

The family retains the squarefree initial ideal \(I_{\Delta_{30}}\). Thus its standard monomials form a free parameter-module basis, and every fiber is reduced, Cohen–Macaulay, pure of projective dimension three, and of degree \(198\).

There is a direct merger chart. Choose the one-parameter subfamily
\[
a_3a_5=t\,a_4(a_4+b_4).
\tag{7}
\]
On the open set where \(a_4,b_4,b_5,a_4+b_4\) are invertible, the unchanged nonfaces kill every other vertex. The full localized family ring is
\[
\mathbf C[t,a_4^{\pm1},b_4^{\pm1},b_5^{\pm1},
(a_4+b_4)^{-1},a_3,a_5]
/(a_3a_5-t a_4(a_4+b_4)).
\tag{8}
\]
At \(t=0\), it has the two exterior branches \(a_3=0\), \(a_5=0\). At \(t\ne0\), its right-hand side is a unit, so both \(a_3,a_5\) are units and one can be eliminated. The resulting Laurent localization is smooth and integral. This proves an actual merger, rather than only a nontrivial tangent direction or a changed presentation.

## Full image at qb3

The chart in [flag-resonant-cycle-chart.md](flag-resonant-cycle-chart.md) identifies \(qb_3\) as a natural local target for attaching the central component to a neighboring exterior component. The global calculation (3) shows that this target cannot be opened at first order by an arbitrary homogeneous deformation, modulo coordinate changes.

Here again the independent degree of \(b_3\) gives a complete reduction. Every relevant projected character has coefficient \(-1\) in that degree. Therefore every possible companion generator must contain \(b_3\). No changed tail contains \(b_3\), so a syzygy whose initial pair avoids \(b_3\) cannot acquire a companion generator containing it during reduction. It suffices to derive the syzygies of the generators containing \(b_3\); this includes all possible companions for the full projected image.

The exact calculation is [flag-resonant-boundary-calculation.py](flag-resonant-boundary-calculation.py). It covers \(242\) quotient targets and \(202\) characters. The largest system has \(56\) unknowns, and most have between one and three. Every kernel vector projects to zero in \((B/(q,b_3))_2\). The working-copy solve took less than one second and did not repeat a previous calculation on another fiber.

Thus every homogeneous first-order deformation has
\[
\theta(qb_3)\in(q,b_3)_2.
\]
A linear coordinate change can restore this product equation to first order, although the remaining deformation may be nontrivial. The calculation does not show that such a restoration is possible to all orders, nor does it test every other attachment relation.

## Boundary

The family (2) modifies exterior components. Its localization on \(ua\ne0\) is unchanged: the retained equations \(ua_3=ua_4=ua_5=0\) force all three variables to vanish there. It therefore does not merge the central component through the cycle chart or alter its dense \(ua\ne0\) locus.

Many exterior products remain zero, for example \(a_3a_6\), with both degree-one classes nonzero. The homogeneous ideals remain saturated, so these fibers are still reducible projective schemes. The results establish an exact exterior continuation and a separate full first-order restriction on a direct attachment target; global integrality and smoothability remain open.
