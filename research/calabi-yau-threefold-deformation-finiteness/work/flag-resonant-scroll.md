# A global scroll continuation contracts the residual cycle

Date: 2026-10-13. Status: an exact global flat continuation and two complete first-order attachment calculations. The generic full fiber remains reducible.

## Result

Let \(X\) be the resonant \(s=1\) threefold of [flag-resonant-continuation.md](flag-resonant-continuation.md). There is an exact flat global continuation that merges the eighteen exterior components corresponding to the path
\[
b_3-b_4-\cdots-b_{21}.
\]
Its new component is a normal threefold of degree \(36\), with homogeneous Hilbert series
\[
\frac{1+18z+17z^2}{(1-z)^4}.
\tag{1}
\]

On the chart \(ua\ne0\), where the original full fiber was a product with the cone over \(C_{21}\), the new fiber is exactly a product with the cone over \(C_4\):
\[
R_{\mathrm{new}}[(ua)^{-1}]
\cong
\frac{\mathbf k[u^{\pm1},a^{\pm1},x,q,b_3,b_{21}]}
{(qb_3,xb_{21})}.
\tag{2}
\]
Thus this continuation changes the residual cycle itself. It differs from the previously constructed \(A\)-side exterior merger, which becomes invisible on this chart.

The two complete global degree-zero first-order images at the remaining attachment equations still vanish:
\[
\operatorname{im}\bigl(T^1_{R_{\mathrm{new}}}(0)
\longrightarrow(R_{\mathrm{new}}/(q,b_3))_2\bigr)=0,
\]
\[
\operatorname{im}\bigl(T^1_{R_{\mathrm{new}}}(0)
\longrightarrow(R_{\mathrm{new}}/(x,b_{21}))_2\bigr)=0.
\tag{3}
\]
Both statements allow arbitrary companion corrections to the full projective ideal. They are first-order restrictions on the new fiber, not all-order non-smoothability claims. The global smoothing problem remains open.

## Family

Write
\[
z_i=b_{i+3}\quad(0\le i\le18),
\qquad h_i=i^2.
\]
Keep all eighteen central and rolling equations of the resonant fiber and every other unchanged nonedge except for the nonedges internal to this path. Replace those \(153\) path nonedges as follows over \(\mathbf k[t]\):
\[
z_0z_j=t^{2j-1}u z_{j-1}
\qquad(2\le j\le18),
\tag{4}
\]
and, for \(1\le i<j\le18\) with \(j-i\ge2\), put
\[
z_i z_j=t^{h_i+h_j-h_r-h_s}z_rz_s,
\qquad
r=\left\lfloor\frac{i+j}{2}\right\rfloor,
\quad s=\left\lceil\frac{i+j}{2}\right\rceil.
\tag{5}
\]
Every exponent is positive. The special fiber at \(t=0\) is exactly \(X\), and scaling the path variables by their heights identifies every nonzero fiber with the fiber at \(t=1\).

The path equations at \(t=1\), together with the free apex \(u\), define the rational normal scroll \(S(1,17)\). One direct presentation uses the two-by-two minors of
\[
\begin{pmatrix}
u&z_{18}&z_{17}&\cdots&z_2\\
z_0&z_{17}&z_{16}&\cdots&z_1
\end{pmatrix}.
\tag{6}
\]
Its first-column minors are \(u z_{j-1}-z_0z_j\), and the remaining minors give the rational-normal-curve relations among \(z_1,\ldots,z_{18}\). Their balanced normal forms are (5).

The apex can also be replaced by any fixed linear combination of the original \(A\)-coordinates. The global mixed reductions below still work because they kill the interior path factor. The principal result and the opposite-attachment calculation here use the apex \(u\); the monomial apices \(a\) and \(c\) were also explored for the \(qb_3\) target, with the same zero image.

## Global flatness

Use total variable degree first. For a refining weight, add \(100h_i\) to the old resonant weight of \(z_i\), and leave the other old weights unchanged. The leading monomials of (4)–(5) are exactly their old path nonedges; the eighteen old changed leading monomials are unaffected.

The scroll relations are a monic Gröbner basis with the path nonedge initial ideal. They are the height deformation of the scroll straightening relations in (6). Their internal S-pairs preserve the sum of the heights, which explains the compatible powers of \(t\).

For the global mixed pairs, every variable outside the path that is a nonneighbor of a path vertex and appears in a relevant relation is one of the remaining \(B\)-coordinates, \(p,q,T\). Each such variable kills every interior path coordinate \(z_1,\ldots,z_{17}\). Every replacement tail in (4)–(5) contains an interior path coordinate. Therefore a mixed pair of a new path relation with an old unchanged nonedge reduces to zero by an unchanged exterior nonedge. A new path leading monomial is relatively prime to each of the eighteen old changed leading monomials, so those pairs satisfy the product criterion.

Old shared pairs between central changed equations and unchanged relations remain valid: their tails cannot acquire a product of two path variables. No old unchanged pair requires a nonzero reduction. This accounts for all pairs without rechecking the earlier resonant certificate.

The new calculation [flag-resonant-scroll-calculation.py](flag-resonant-scroll-calculation.py) explicitly checks all \(4{,}403\) shared-factor pairs involving a new scroll equation over \(\mathbf Z[t]\). All remainders are zero. Consequently the entire projective family has the same squarefree initial ideal as \(X\), and is flat, reduced, Cohen–Macaulay, and pure of dimension three in every fiber. Its degree remains \(198\).

## Exact four-cycle chart

The central elimination from [flag-resonant-cycle-chart.md](flag-resonant-cycle-chart.md) remains valid on \(ua\ne0\):
\[
\begin{aligned}
T&=xq/u,&v&=x^2q^2/u^3,&p&=x^2q/u^2,\\
c&=(u^2-x^2q^2/u^2)/a,&
b&=pc/u,&d&=aq/u,&y&=xqa/u^2.
\end{aligned}
\tag{7}
\]
The four remaining \(A\)-coordinates vanish. At \(t=1\), (4) now eliminates every interior path variable:
\[
z_i=\left(\frac{z_0}{u}\right)^{18-i}z_{18}
\qquad(1\le i\le17).
\tag{8}
\]
All relations (5) become identities.

The retained endpoint nonedges are \(qz_0=0\) and \(xz_{18}=0\). They imply every other retained nonedge in the former cycle: for \(i\ge1\), the relation \(xz_i=0\) follows from \(xz_{18}=0\); for \(i\le17\), the relation \(qz_i=0\) follows from \(qz_0=0\). All products \(xqz_i\) also vanish. Hence the equations involving the eliminated coordinates in (7) impose no further relation. This proves the exact isomorphism (2).

The four cycle edges are
\[
\{x,q\},\quad\{x,z_0\},\quad
\{z_0,z_{18}\},\quad\{z_{18},q\}.
\]
The first is still the central component. The next and last are its two old neighboring exterior components. The middle edge is the newly merged exterior component.

This is a merger of components, not merely a smaller presentation. Setting \(x=q=0\) in the localized family gives the flat scroll family with \(u\) inverted. At \(t=0\) its fiber is the union of eighteen coordinate planes indexed by the old path edges. At \(t\ne0\) its fiber is the affine plane with coordinates \(z_0,z_{18}\), times the two Laurent coordinates \(u,a\). Thus precisely those eighteen branches specialize from one integral component.

## Projective merged component

Set every coordinate outside
\[
u,a,c,z_0,\ldots,z_{18}
\]
to zero. The full new equations restrict exactly to
\[
ac=u^2
\]
and the scroll ideal (6). The resulting ring is
\[
A_E=A_{S(1,17)}[a,c]/(ac-u^2).
\tag{9}
\]
It is a domain: it embeds into the Laurent extension of the scroll domain by \(c=u^2/a\), and the monic reduction in the product \(ac\) gives no additional kernel. Its projective dimension is three, so it is an actual component of the pure new fiber.

The scroll Hilbert series is \((1+17z)/(1-z)^3\), already read off from its path initial ideal with a free apex. Adjoining \(a,c\) and taking the quadratic nonzerodivisor in (9) gives (1), and hence degree \(36\). At \(t=0\), this component degenerates to the eighteen quadric threefolds
\[
\{ac=u^2\}\subset\mathbf P^4_{u,a,c,z_i,z_{i+1}}
\qquad(0\le i<18),
\]
whose degrees sum to \(36\).

The ring in (9) is Cohen–Macaulay. It is regular in codimension one: where \(a\) or \(c\) is invertible it is a Laurent extension of the normal scroll ring, while the complement \(a=c=u=0\) has codimension two. Thus the new component is normal.

Its intersection with the central component is the conic \(ac=u^2\) in \(\mathbf P^2_{u,a,c}\). The two surviving neighboring components still intervene along the surface attachments. Contracting the distant path therefore does not itself merge the central component along either surface.

## Remaining first-order obstruction

The exact new-fiber calculation [flag-resonant-scroll-boundary-calculation.py](flag-resonant-scroll-boundary-calculation.py) solves the entire homogeneous ideal-homomorphism problem projected to either target in (3). It uses the residual grading only to separate the finite systems, without requiring a deformation to preserve that grading. For example,
\[
\deg z_i=(18-i)(\deg z_0-\deg u)+\deg z_{18}
\qquad(1\le i\le17),
\]
together with the old central degree relations.

The syzygies come from all \(6{,}821\) shared-factor S-pairs of the new Gröbner basis. Coprime pairs give Koszul syzygies, whose images automatically vanish in the quotient ring. Every quadratic companion with the relevant character is included. Evaluation modulo the two target factors removes all ambient linear-coordinate-change corrections.

| Apex | Target | Quotient target monomial count | Character count | Largest system | Image |
|---|---|---:|---:|---:|---|
| \(u\) | \(qb_3\) | 225 | 185 | 125 | zero |
| \(u\) | \(xb_{21}\) | 221 | 185 | 172 | zero |
| \(a\) | \(qb_3\) | 225 | 202 | 228 | zero |
| \(c\) | \(qb_3\) | 225 | 185 | 70 | zero |

The computations took less than two seconds each. The apex changes do not produce a first-order escape at the tested attachment. No generic linear-combination apex calculation or all-order obstruction is claimed.

## Continuation

The global path merger reduces a large residual cycle to two crossing equations on a dense chart, and gives a normal degree-thirty-six exterior component with an explicit projective closure. This is a smaller geometric configuration for further continuation. Nevertheless, both equations still separate actual projective components, and both complete first-order smoothing images vanish at this fiber. Further progress must alter the central attachment data, find a higher-order path escaping these first-order restrictions, or establish a genuine obstruction to such a path. The local smoothability of the four-cycle alone supplies none of those global steps.
