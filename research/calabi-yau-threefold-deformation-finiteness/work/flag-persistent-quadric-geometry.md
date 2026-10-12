# Geometry of the persistent quadric

## Result

Let \(X\) be the continuation fiber of [flag-nonbinomial-continuation.md](flag-nonbinomial-continuation.md), put \(k=\delta\sigma\), and assume \(k\ne0\). The quadric cone
\[
Q=\operatorname{Proj}\mathbf k[b,d,v,T]/(bd+kv^2)
\]
is an ordinary double locus on \(vT\ne0\). Along the two ruling lines \(v=0\), away from the vertex and \(T=0\), the full fiber has a product of two ordinary double crossings. Along the conic \(T=0\), at \(v\ne0\), its transverse model is the Stanley–Reisner cone of a seven-cycle.

These are exact local descriptions of the full fiber. In particular, the last model retains the exterior chain; replacing it by an isolated two-component core gives a different deformation problem. The full first-order obstruction is proved separately in [flag-generic-ac-obstruction.md](flag-generic-ac-obstruction.md).

## Chart

Retain the coordinate names of the continuation note, especially \(y=a_2\). The following are affine-cone localizations; passing to a projective chart removes one Laurent coordinate.

On \(bT\ne0\), eliminate
\[
a=\frac{(u-kv)p}{b},\qquad
d=-\frac{kv^2}{b},\qquad
q=\frac{\delta vc}{b},\qquad
x=\frac{up}{T},\qquad
y=\frac{va}{T}.
\]
The exact localized ring is
\[
R[(bT)^{-1}]
\cong
\mathbf k[b^{\pm1},T^{\pm1},u,v,p,c]/(uv,pc).
\tag{1}
\]
On \(dT\ne0\), eliminate
\[
p=\frac{va}{d},\qquad
b=-\frac{kv^2}{d},\qquad
c=-\frac{(\rho u+\sigma v)q}{d},\qquad
x=0,\qquad
y=\frac{va}{T}.
\]
The result is
\[
R[(dT)^{-1}]
\cong
\mathbf k[d^{\pm1},T^{\pm1},u,v,a,q]/(uv,aq).
\tag{2}
\]
For these two charts, the unchanged nonedges involving \(T\) kill every exterior coordinate other than \(x,y\), and their rolling equations give the displayed eliminations. Substitution in the central relations leaves precisely the two displayed products. Thus (1)–(2) include the exterior branches, rather than only the two branches meeting generically along \(Q\).

The \(v\ne0\) chart requires a different description because \(T\) is allowed to vanish. Here \(b,d\) are units. Eliminate
\[
u=x=0,\qquad d=-\frac{kv^2}{b},\qquad
a=\frac{Ty}{v},\qquad
p=-\frac{bTy}{kv^2},\qquad
c=\frac{bq}{\delta v}.
\]
Every other \(b_i\) vanishes because it is a nonneighbor of \(v=b_0\). The remaining variables form the cycle
\[
T\; -\; y\; -\; a_3\; -\; a_4\; -\; a_5\; -\; a_6\; -\; q\; -\; T.
\]
Writing \(C_7\) for precisely this one-dimensional simplicial complex gives
\[
R[v^{-1}]
\cong \mathbf k[v^{\pm1},b^{\pm1}]\otimes_{\mathbf k}\mathbf k[C_7].
\tag{3}
\]
Indeed, its seven cycle edges are unrestricted and all its other pairs remain nonedges. Relations obtained by substituting for \(a,p,c\) are either these nonedges multiplied by units or their multiples. The unchanged equation \(cy=0\), for example, becomes \(qy=0\). Thus the equation \(Tyq=0\) alone would miss an essential equation and the four exterior variables \(a_3,\ldots,a_6\).

In (3), the quadric is the \(T\)-axis of the cycle cone times the two-dimensional torus: \(y=a_3=\cdots=a_6=q=0\). Localizing further at \(T\) kills \(a_3,\ldots,a_6\) and leaves \(yq=0\), recovering the generic double crossing.

## Smoothing sheaf on the open surface

Set \(U=Q\cap\{T\ne0\}\setminus\{P_T\}\). The two charts (1)–(2) cover \(U\). On the first chart, the complete-intersection Jacobian presentation gives
\[
\mathcal T_X^1\otimes\mathcal O_Q
\cong \mathcal O_Q\,e_{pc}\ \oplus\
(\mathcal O_Q/(v))\,e_{uv}.
\tag{4}
\]
On the second chart the same formula holds with \(e_{aq}\) in place of \(e_{pc}\). Thus the restriction has torsion along the two ruling lines \(v=0\); modulo this torsion it is an invertible sheaf on \(U\).

Let \(P,N\) denote the respective quadratic perturbation coefficients of \(pc,aq\). On the overlap, \(v\) is invertible, \(u=0\), and
\[
pc=\frac{b}{\delta d}\,aq.
\]
Consequently its intrinsic rank-one smoothing coefficient can be written as a single homogeneous degree-one quantity
\[
H=-\frac{kP}{b}=-\frac{\sigma N}{d}.
\tag{5}
\]
The denominators are units in their respective charts. This proves the open-surface identification
\[
\bigl((\mathcal T_X^1\otimes\mathcal O_U)/\mathrm{torsion}\bigr)
\cong\mathcal O_Q(1)|_U.
\tag{6}
\]
For a perturbation \(M\) of \(ac\), the local elimination formulas give \(M|_Q=vH\). Hence (5) agrees with the invariant coefficient used in the companion obstruction note.

Equation (6) does not identify the extension of this sheaf across \(T=0\) or the vertex. The seven-cycle in (3) governs that extension. In particular, it does not imply that every linear \(H\) lifts to a global deformation. The companion note proves the necessary condition \(H\in(T^2)\) for every global ideal homomorphism; for degree-zero deformations \(H\) is linear and therefore vanishes.

## Scope

No tangent enumeration or new computer-algebra calculation is used. The charts and (6) are exact, while no global presentation of the complete smoothing sheaf is claimed. The first-order obstruction does not exclude a smoothing coefficient that first appears at higher parameter order after the surrounding fiber changes.
