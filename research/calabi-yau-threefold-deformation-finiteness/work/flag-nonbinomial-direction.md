# A remote obstruction to the nonbinomial merger direction

## Result

At the normalized general fiber of [flag-escape-merger.md](flag-escape-merger.md), the two apparent common-plane merger directions do not both extend globally. Allowing arbitrary first-order corrections to every equation, the correction to \(uv\), restricted to the common plane \(\Pi\), must lie in
\[
\mathbf C\,Tp.
\tag{1}
\]
In particular, the \(Ta\) coefficient is zero. A remote coordinate line, outside the two degree-four components, supplies the obstruction.

The remaining \(Tp\) direction has an explicit all-order flat extension. That extension remains binomial and retains the original squarefree initial sphere, so it cannot have an integral fiber by [flag-binomial-bound.md](flag-binomial-bound.md). This does not exclude other nonbinomial deformations or higher-order interactions with other tangent directions.

## Setup

Use the notation
\[
u=a_0,\quad v=b_0,\quad a=a_1,\quad b=b_1,
\quad d=b_{22},\quad x=b_2,\quad y=a_2.
\]
The preparation vertices are \(p,q\), and \(T\) is the last stellar vertex. Normalize the four nonzero parameters of the preceding family to one. Its ring \(B\) has the equations
\[
G=ab-up,\qquad H=dp-va,\qquad
K=Tx-up,\qquad L=Ty-va,
\tag{2}
\]
together with every other quadratic nonface of \(\Delta_{30}\). In particular,
\[
uv=uy=vx=bd=dx=0.
\]
The two degree-four components meet along the coordinate plane
\[
\Pi=\mathbf P^2_{a,p,T}.
\]
Other components also meet this plane. The gluing calculation in [flag-merger-gluing.md](flag-merger-gluing.md) describes the relevant local charts.

Write \(\delta f\in B_2\) for the correction in a first-order equation \(f-\epsilon\delta f\), where \(\epsilon^2=0\). Flatness requires every relation among the original equations to remain a relation after applying \(\delta\). These conditions allow all equations to change; they do not fix the binomial equations in (2).

Set
\[
M=\delta(uv),\qquad N=\delta(dx).
\]
The preceding calculation already gives
\[
M|_\Pi=T(\alpha a+\beta p).
\tag{3}
\]
For completeness, the identities
\[
uL-T(uy)+a(uv)=0,\qquad
vK-T(vx)+p(uv)=0
\]
first force \(M|_\Pi\) to be divisible by \(T\). The identity
\[
dG-a(bd)+uH+a(uv)=0
\]
then gives \(\delta(bd)|_\Pi=M|_\Pi\). Finally, restricting the derivative of
\[
q(bd)-d(bq)=0
\]
to the surviving line \(\mathbf P^1_{q,T}\) excludes the \(T^2\) coefficient. These arguments apply even when \(M\) also has terms involving coordinates outside \(\Pi\).

## Unrestricted first-order obstruction

The exact identity
\[
dK-T(dx)+uH+a(uv)=0
\tag{4}
\]
gives, after differentiation and restriction to \(\Pi\),
\[
T\,N|_\Pi=a\,M|_\Pi.
\]
Since the coordinate ring of \(\Pi\) is a polynomial ring, (3) implies
\[
N|_\Pi=\alpha a^2+\beta ap.
\tag{5}
\]

Now take the remote vertex \(c=b_3\). Both \(dx\) and \(dc\) are unchanged nonfaces, so
\[
c(dx)-x(dc)=0
\tag{6}
\]
is another exact syzygy. The coordinate line
\[
\Lambda=\mathbf P^1_{a,c}
\]
survives in \(B\): setting every other coordinate to zero makes all defining equations vanish. Differentiating (6) and restricting to \(\Lambda\), where \(x=0\), gives
\[
c\,N|_\Lambda=0
\quad\text{in }\mathbf C[a,c].
\]
Thus \(N|_\Lambda=0\), and in particular its \(a^2\) coefficient vanishes. The restrictions of the same quadratic \(N\) to \(\Pi\) and \(\Lambda\) have the same \(a^2\) coefficient. Equation (5) therefore forces
\[
\alpha=0.
\tag{7}
\]

This is an obstruction to every first-order deformation having a nonzero \(Ta\) coefficient on \(\Pi\). The corrections to \(G,H,K,L,dc\), and all other equations were arbitrary throughout. No multigraded or equivariant hypothesis is needed.

## The surviving direction

The \(Tp\) direction is compatible with the following five corrections:
\[
\begin{aligned}
uv&=sTp,& bd&=sTp,\\
uy&=sap,& vx&=sp^2,& dx&=sap.
\end{aligned}
\tag{8}
\]
Keep (2) and every other original generator unchanged. These equations define a flat family over \(\mathbf C[s]\), not merely a first-order deformation.

One can retain the original leading monomial of every equation: assign weights
\[
\operatorname{wt}(a)=\operatorname{wt}(p)=\operatorname{wt}(T)=1,
\quad \operatorname{wt}(u)=\operatorname{wt}(v)=2,
\quad \operatorname{wt}(b)=\operatorname{wt}(d)
=\operatorname{wt}(x)=\operatorname{wt}(y)=3,
\]
give all other variables weight one, and refine by any monomial order. All nine changed equations have their original quadratic nonfaces as leading monomials.

The shared-factor S-pairs reduce exactly over \(\mathbf Z[s]\). For example, put \(W=sp\), and write \(U=uv-TW\), \(P=uy-aW\), \(Q=vx-pW\), \(D=bd-TW\), \(E=dx-aW\). Then
\[
\begin{aligned}
vP-yU&=WL,\\
uQ-xU&=WK,\\
pE-xH&=aQ,\\
bE-xD&=W(K-G),\\
yK-xL&=-pP+aQ.
\end{aligned}
\tag{9}
\]
Remote reductions also vanish through unchanged nonfaces. For example, the potential obstruction from (6) is now a multiple of \(acp\), which vanishes because \(cp\) remains a nonface.

The accompanying script checks every shared-factor S-pair involving one of the nine changed equations, keeping powers of \(s\) exact. All \(298\) such pairs have zero remainder; pairs of unchanged monomials and relatively prime leading monomials require no additional test. Thus these equations form a monic Gröbner basis, with the original standard monomials, proving the asserted flatness.

This establishes integrability of the surviving direction. It does not produce the requested nonbinomial integral continuation: every generator still has at most two terms, and the original initial sphere is retained.

## An apparent higher-order escape

After fixing \(s\ne0\), the appearance of a \(Ta\) term does not by itself imply a new deformation. Apply the linear coordinate change
\[
p\longmapsto p+h a
\tag{10}
\]
to the entire family (8), including all unchanged equations. The equation for \(uv\) becomes
\[
uv=sTp+shTa,
\]
while, for example, the remote equation \(pc=0\) becomes \(pc+hac=0\). The resulting equations describe isomorphic fibers. Their extra terms also cancel the remote syzygy that obstructed a lone \(Ta\) direction at \(s=0\).

Thus this particular expression with both \(Tp\) and \(Ta\) is a coordinate change of the binomial family. The first-order obstruction (7) is not an all-order assertion that a \(Ta\) term can never occur. No classification of the other higher-order interactions is claimed.

## Calculation and scope

The bounded calculation is [flag-nonbinomial-direction-calculation.py](flag-nonbinomial-direction-calculation.py). Its two tangent solves use the residual grading defined by (2): eliminate the degree coordinates of \(b,d,x,y\) using
\[
\deg b=\deg u+\deg p-\deg a,\quad
\deg d=\deg v+\deg a-\deg p,
\]
\[
\deg x=\deg u+\deg p-\deg T,\quad
\deg y=\deg v+\deg a-\deg T.
\]
For each of the characters \(\deg(Ta)-\deg(uv)\) and \(\deg(Tp)-\deg(uv)\), there are exactly five possible quadratic correction coefficients. The syzygy systems have ranks five and four, respectively, over \(\mathbf Q\). The surviving one-dimensional solution is the derivative of (8). This is a calculation of those two characters only, not of the full deformation space. The obstruction (7) has the independent elementary proof above, so it does not depend on imposing this grading.

The exact integration check was performed separately after the tangent solve. Both computations are new bounded calculations at the deformed fiber; no earlier tangent enumeration was repeated. This batch rules out one proposed nonbinomial direction and integrates the other into a necessarily reducible binomial family. A nonbinomial integral or smooth continuation remains open.
