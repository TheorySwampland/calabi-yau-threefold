# Core geometry of the mixed departure

Date: 2026-10-16. Status: algebraic identities in the accepted central ring and an explicit all-order trivialization of the certified polynomial departure family on the open set \(b\ne0\). The companion [scroll-matrix description](flag-coupled-union-scroll-matrix.md) gives a determinantal explanation of the scroll tails. The [global polynomial family](flag-coupled-union-formal-departure.md) is established by the separate exact certificate. A cubic cone in the retained union and an endpoint projective three-space merge into a smooth quartic scroll. The whole generic projective fiber still has at least five irreducible components and is singular.

## Core factorization

Use the [Artin departure conventions](flag-coupled-union-cubic-departure.md), and set

\[
U=u-b+\frac v2,\qquad V=u-\frac v2,\qquad
W=A+\frac y2,\qquad L=W-x.
\]

The accepted central equations give the useful factorization identities

\[
ac=UV,\qquad aq=Ud,\qquad cd=Vq,\qquad
ab=Vp,\qquad cp=Ub.
\tag{1}
\]

For example, substituting the definitions into \(UV\) gives

\[
UV=u^2-ub+\frac12vb-\frac14v^2,
\]

which is the central tail of \(ac\). The remaining identities follow directly from the corresponding displayed central quadrics.

The linear form \(L\) is annihilated by

\[
UL=aL=cL=pL=qL=TL=0.
\tag{2}
\]

For \(UL=0\), combine the equations for \(uA,uy,vx\); they give \(uL=(b-v/2)L\). The other five equalities follow by adding the appropriate multiple of the \(y\)-equation to the corresponding \(A\)-equation. Thus the core has a distinguished component supported away from these annihilators when \(L\ne0\).

On that locus, \(U=a=c=p=q=T=0\), and the remaining central equations imply

\[
xd=Av,\qquad bd=v(b-v),\qquad x(b-v)=Ab.
\tag{3}
\]

These identify the rational scalar

\[
\theta=\frac Ax=\frac dv=\frac{b-v}{b}
\tag{4}
\]

where the displayed denominators are invertible. More generally, the identities needed after multiplication by \(L\) hold without restricting to \(L\ne0\):

\[
L\bigl(x(b-v)-Ab\bigr)=0,\qquad
L\bigl(v(b-v)-bd\bigr)=0.
\tag{5}
\]

Indeed, the quantities in parentheses equal \(-pT/2\) and \(-T^2\), respectively, and (2) kills both.

## Meaning of the cubic tail

The three exceptional cubic tails in the Artin family simplify modulo the central equations to

\[
\gamma_{xz_{18}}=AL,\qquad
\gamma_{bz_{18}}=(b-v)L,\qquad
\gamma_{vz_{18}}=dL.
\tag{6}
\]

For the middle equality, use \(pT/2=vx+Ab-bx\) in the displayed Artin tail

\[
\frac12pT-Wv+\frac12yb=(b-v)(W-x).
\]

For the last, use \(xd=aT+Av\). Thus (6) is the multiplication pattern of a rational shift

\[
z_{18}\longmapsto z_{18}+rst\,\theta L.
\tag{7}
\]

This description concerns the local geometry of the departure. The coefficient \(\theta L\) need not be a global linear element, which is consistent with the obstruction to a globally moving linear ideal.

The \(\eta\)-tail also has a useful interpretation: because \(bz_1=0\), its core correction \(2uz_1\) equals \((U+V)z_1\). This resembles the first variation of the factorization \(ac=UV\) under simultaneous shifts of \(U,V\). Such simultaneous shifts additionally produce an \(s^2z_1^2\) term; they are only a structural heuristic and are not asserted to equal the selected global deformation section.

## Exact trivialization on the b-chart

Let \(\widetilde R\) be the certified polynomial departure family over \(\mathbf Q[r,s,t]\). Its exact record \(\texttt{coupled-union-ordinary-exact.json}\) gives 55 parameter monomials, 453 tail terms, maximum parameter degree 35, and zero remainders for all 6821 untruncated critical pairs. The full tails are in \(\texttt{coupled-union-ordinary-progress.json}\). These accepted outputs are inputs here; their compatibility check is not repeated.

The 49 correction records beyond the six squarefree Artin records involve only \(r,s\), occur only at heads \(z_0z_j\) or \(xz_j\), and every one of their 336 tail terms contains a variable among \(z_0,\ldots,z_{17}\). This follows by inspecting the complete new tail tables. Thus all additional corrections disappear in the elimination below, and the same argument would also apply to the uncompleted Artin polynomials over unsquared parameters.

The localization of the actual flat family is explicitly

\[
\boxed{\ \widetilde R[b^{-1}]\cong R[b^{-1}]\otimes_{\mathbf Q}\mathbf Q[r,s,t].\ }
\tag{8}
\]

To prove (8), the unchanged equations \(bz_i=0\), \(0\le i\le17\), first give

\[
z_0=\cdots=z_{17}=0.
\]

All noncentral terms in core equations now vanish. Hence the surviving core and \(B,C,E\) equations are exactly their central equations. The remaining \(bz_{18}\) equation then gives

\[
z_{18}=rst\,\frac{b-v}{b}L.
\tag{9}
\]

The \(xz_{18}\) equation agrees with (9) by the first identity in (5), and the \(vz_{18}\) equation agrees by the second. The \(pz_{18}\) and \(Tz_{18}\) equations follow from (2). Every scroll equation contains one of \(z_0,\ldots,z_{17}\) after this substitution, so it vanishes. The remaining noncentral tails also contain one of those variables. This exhausts the equations involving \(z_{18}\).

Conversely, mapping the unchanged variables identically and mapping \(z_{18}\) to the right side of (9) defines the inverse homomorphism. No parameter truncation was used. The polynomial completion therefore changes the global family while leaving this entire affine chart constant.

Global flatness comes from the separate exact certificate. Equation (8) does determine a strong restriction on its generic projective fiber, as follows.

## Persistent components and the retained quotient

The accepted [integrated-chart calculation](flag-coupled-integrated-chart.md) gives an algebraic open neighborhood in the central \(b=1\) chart with presentation

\[
\frac{\mathbf Q[c,\omega,E,v,X]}{(c\omega,E(\omega+vX))}
\]

after inverting functions that are units at the specified section. The local coordinate \(\omega\) here is unrelated to the homogeneous \(W=A+y/2\) above. Its five distinct minimal primes are

\[
(c,E),\quad(c,\omega+vX),\quad(\omega,E),\quad(\omega,v),\quad(\omega,X).
\tag{10}
\]

They define smooth three-dimensional components, all meeting at that section. These are components of an algebraic open set, rather than merely branches visible after completion.

By (8), the same open presentation and the same five primes occur after any field specialization of \(r,s,t\), including the generic field \(\mathbf Q(r,s,t)\) and the generic field of an arc with \(rst\ne0\). Each irreducible component of a scheme has irreducible nonempty intersection with an open set. Therefore the five distinct components in (10) have distinct global closures: every such projective fiber has **at least five irreducible components**. Their common section is singular. In particular this reduced-base departure family is not a smoothing to an integral projective fiber.

Under the same accepted chart elimination, the retained quotient \(N\) is cut out by \(E=0\). Its local ring is therefore given by \(c\omega=0\), and its two components are the first and third primes of (10):

\[
(c,E),\qquad(\omega,E).
\tag{11}
\]

The explicit trivialization transports this quotient to a local quotient of every parameter fiber; in original homogeneous coordinates its ideal includes the shifted expression \(z_{18}-rst(b-v)L/b\). The failure of the degree-23 quotient to lift globally is compatible with this fixed local quotient.

Consequently the five branches meeting the selected \(b\)-open set cannot merge with one another in this family. Any global merger invisible to (10) must involve components lying in \(b=0\), or a change in how their closures attach to the persistent branches. The constant chart alone does not identify such an attachment. The following quotient exhibits one explicitly.

## A cubic cone and endpoint plane merge into a quartic scroll

Set \(\delta=rst\), and take the quotient of the actual full family by the homogeneous linear ideal

\[
\mathcal I=(U,a,c,p,q,T,B,C,E,z_0,\ldots,z_{17}).
\tag{12}
\]

Write \(z=z_{18}\). Eliminating \(u=b-v/2\) and replacing \(y\) by the independent linear coordinate \(L=A+y/2-x\), the complete quotient presentation is

\[
\mathcal Q=
\frac{\mathbf Q[r,s,t,b,v,x,d,A,L,z]}{
\left(
\begin{array}{l}
bd-v(b-v),\quad bA-x(b-v),\quad vA-xd,\\
bz-\delta(b-v)L,\quad vz-\delta dL,\quad xz-\delta AL
\end{array}
\right)}.
\tag{13}
\]

These are exactly the six \(2\times2\) minors of

\[
M_\delta=
\begin{pmatrix}
b&v&x&\delta L\\
b-v&d&A&z
\end{pmatrix}.
\tag{14}
\]

The containment of the full family ideal in (13) can be read directly from the equations. Every correction involving only \(r,s\) vanishes because its tail contains one of \(z_0,\ldots,z_{17}\). The linear \(t\) and quadratic \(st\) scroll terms vanish for the same reason. The only surviving noncentral terms are the three cubic exceptional tails (6), giving the last three equations of (13). In the core, imposing (12) makes all equations identities except the first three equations of (13). All other equations involving \(z\) are either zero or multiples of the variables killed in (12). Thus (13) is the complete quotient, not just a set of necessary minors.

For \(\delta\ne0\), rescale \(L\) to \(\delta L\). The rank-one matrices (14) form a hyperplane section of the Segre variety \(\mathbf P^1\times\mathbf P^3\subset\mathbf P^7\), with the one linear condition

\[
m_{21}-m_{11}+m_{12}=0.
\]

Write a rank-one matrix as \((\alpha,\beta)^\mathsf T(h_1,h_2,h_3,h_4)\). The condition is

\[
(\beta-\alpha)h_1+\alpha h_2=0.
\tag{15}
\]

For every \([\alpha:\beta]\), the coefficients of \(h_1,h_2\) are not both zero. Hence (15) defines a smooth \(\mathbf P^2\)-bundle over \(\mathbf P^1\), and the Segre polarization embeds it as the rational normal scroll

\[
\boxed{\ \operatorname{Proj}\mathcal Q_{\delta\ne0}\cong S(1,1,2),\qquad \deg=4.\ }
\tag{16}
\]

For the scroll type, the kernel of \(\mathcal O^{\oplus4}\to\mathcal O(1)\) in (15) is \(\mathcal O(-1)\oplus\mathcal O^{\oplus2}\); the Segre polarization gives the summands \(\mathcal O(2),\mathcal O(1),\mathcal O(1)\). In particular the generic quotient is integral, smooth, and three-dimensional.

The ambient projective fiber also has dimension three, by its preserved Hilbert function. An irreducible closed three-dimensional subscheme of this fiber has support equal to an irreducible component: a proper irreducible closed subset of a component has strictly smaller dimension. Consequently the smooth quartic in (16) is a full component of the generic projective fiber, rather than a lower-dimensional subvariety.

At \(\delta=0\), put

\[
I_3=(bd-v(b-v),\ bA-x(b-v),\ vA-xd).
\]

The special ideal in (13) decomposes exactly as

\[
I_3+z(b,v,x)=(I_3,z)\cap(b,v,x).
\tag{17}
\]

Both ideals on the right are prime. The first gives a degree-three projective cone over \(S(1,2)\subset\mathbf P^4\), with the independent coordinate \(L\) providing its vertex. The second gives the linear \(\mathbf P^3\) with coordinates \(d,A,L,z\). They meet in the plane \(\mathbf P^2\) with coordinates \(d,A,L\). Both are full components of the central projective fiber by the same dimension argument.

The cubic cone lies in the retained union \(N\): it has \(B=C=E=z_0=\cdots=z_{18}=0\). The endpoint \(\mathbf P^3\) does not lie in \(N\), because \(z_{18}\) is free there. Thus (16)–(17) identify a concrete merger of one component of the retained degree-23 union with a complementary endpoint component.

This quotient is itself flat over the one-parameter ring \(\mathbf Q[\delta]\), and hence after the base change \(\delta=rst\). One elementary verification uses graded Hilbert series. The special fiber has series

\[
\frac{1+2q}{(1-q)^4}+\frac1{(1-q)^4}-\frac1{(1-q)^3}
=\frac{1+3q}{(1-q)^4},
\tag{18}
\]

which is also the series of \(S(1,1,2)\). Every nonzero parameter fiber is isomorphic by rescaling \(L\). Thus every finite graded piece has constant fiber dimension over \(\mathbf Q[\delta]\); the structure theorem for finite modules over this principal ideal domain excludes torsion, proving flatness degree by degree.

The merger is compatible with the constant \(b\)-chart. The endpoint \(\mathbf P^3\) lies in \(b=0\), while the quartic scroll restricted to \(b\ne0\) is the unchanged open part of the cubic cone, with \(z=\delta(b-v)L/b\). It does not merge two of the five persistent branches in (10).

## Relation to the scroll matrix

The central scroll block is the rank-one matrix with columns

\[
(U,z_0),\ (z_{18},z_{17}),\ldots,(z_2,z_1).
\]

The [companion calculation](flag-coupled-union-scroll-matrix.md) places the \(\kappa\)-shift at the last column, the \(\zeta_W\)-shift at the first chain column, and the \(\eta\)-shift at the distinguished column. Its polynomial matrix reproduces the prescribed scroll tails through the squarefree Artin orders. This is a compact candidate for the scroll part of a closed family; the separate global integration result establishes a completed family, but equality with this short matrix presentation has not been proved.

No old critical-pair certificate, self-pair calculation, or diagonal-arc computation was repeated for this note.
