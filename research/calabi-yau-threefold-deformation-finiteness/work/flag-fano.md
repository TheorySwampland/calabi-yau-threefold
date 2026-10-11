# A compatible flag-center family

## Result

For every stage of the fixed-\(a_0\) sequence in [low-chern-flag.md](low-chern-flag.md), the edge-unprojection base and center admit an explicit flat deformation whose general center is the flag threefold \(F(1,2;3)\). The degree-one Hom generator lifts explicitly. This supplies an all-order compatible pair using the other degree-six center, beyond the specific Segre–Hibi direction obstructed in [flag-pair.md](flag-pair.md).

A second parameter makes the distinguished fourfold component a Segre \(\mathbf P^2\times\mathbf P^2\). For every later stage \(n\ge30\), a third parameter genuinely merges the degree-six flag-cone component and two adjacent degree-three pieces into one integral degree-twelve component, while preserving the center and lifting the Hom generator explicitly. Distant coordinate components still survive, so the full base remains reducible and this is not a smoothing. At the initial stage \(n=29\), a separate explicit syzygy obstructs every nontrivial center-valued, \(z\)-linear first-order coupling of the \(a_2\) collar described below. That collar conclusion is not asserted at later stages.

The [retained-extension obstruction](flag-pair.md#multiplicity-and-the-retained-extension) still applies: retaining this integral degree-six center and an integral unprojection fourfold excludes a smooth output with primitive hyperplane polarization and Picard rank one at the candidate degrees. The local merger does not reopen that route. Any proposed smooth counterexample with this center retained must lose the retained fourfold extension or fall outside the stated rank and primitivity hypotheses; neither alternative is constructed here.

All statements follow from the equations and the elementary Gröbner argument below. No new computation was run.

## Equation

Let \(u=a_0\), let \(v\) be the current distinguished child endpoint, and denote the preparation vertices by \(p,q\). Use
\[
A=a_1,\quad B=p,\quad C=a_7,\quad D=b_1,\quad E=q,\quad F=b_{22}.
\]
The distinguished link has cyclic order \((A,B,D,C,E,F)\). Let \(W_n\) be the set of all other vertices of \(\Delta_n\); thus the center coordinates are \(u,v,A,B,C,D,E,F\).

Introduce parameters \(t,s\) of degree zero and a degree-one variable \(z\). Put
\[
V=-t(u+v)+sz,
\qquad
M(t,s)=
\begin{pmatrix}
tu&A&B\\
C&V&D\\
E&F&tv
\end{pmatrix}.
\tag{1}
\]
Replace the nine nonedge quadrics among the six link vertices by the nine \(2\times2\) minors of (1). Leave every other nonedge quadric of \(\Delta_n\) unchanged. Explicitly, the replacements are
\[
\begin{array}{lll}
AC=tuV,&BC=tuD,&AD=VB,\\
AE=tuF,&BE=t^2uv,&BF=tvA,\\
CF=VE,&DE=tvC,&DF=tvV.
\end{array}
\tag{2}
\]
Let \(\mathcal B_n\) be the resulting quotient of the polynomial ring in the old vertices and \(z\), over \(\mathbf k[t,s]\). Its center ideal is
\[
\mathcal J_n=(x_w:w\in W_n)+(z).
\tag{3}
\]
At \((t,s)=(0,0)\), the pair is exactly
\[
\mathcal B_{n,0}=\mathbf k[\Delta_n][z],\qquad
\mathcal B_{n,0}/\mathcal J_{n,0}=\mathbf k[C_6][u,v].
\tag{4}
\]

Modulo (3), the matrix has trace zero. For \(t\ne0\), its rank-one locus is the incidence variety
\[
\{([\alpha],[\beta])\in\mathbf P^2\times(\mathbf P^2)^*:
\alpha\cdot\beta=0\}=F(1,2;3),
\tag{5}
\]
embedded by \(\mathcal O(1,1)\). It is smooth, of degree six, with canonical sheaf \(\mathcal O(-2)\). Indeed it is a smooth \((1,1)\) divisor in \(\mathbf P^2\times\mathbf P^2\), so adjunction and \((H_1+H_2)^4=6\) give these assertions.

## Flatness

First consider a universal \(3\times3\) matrix with independent diagonal entries \(U,V,W\) and off-diagonal entries \(A,B,C,D,E,F\) in the positions of (1). Give off-diagonal variables weight one and diagonal variables weight zero, using a monomial order refining this weight. Each minor has a unique leading monomial, and these nine leading monomials generate the nonedge ideal of \((A,B,D,C,E,F)\).

The rank-one matrix ring is the Segre ring of \(\mathbf P^2\times\mathbf P^2\), with Hilbert series
\[
\frac{1+4x+x^2}{(1-x)^5}.
\]
The candidate initial quotient, a six-cycle ring with three free diagonal variables, has the same series. Inclusion of its monomial ideal in the actual initial ideal is therefore equality. Thus the nine minors are a monic Gröbner basis. Substituting \(U=tu\), \(W=tv\), and \(V=-t(u+v)+sz\) preserves its reductions: the substituted entries have weight zero, and the leading coefficients remain one. This proves the corresponding assertion over \(\mathbf k[t,s]\).

It remains to check compatibility with the unchanged outside nonedges. For a center vertex \(x\), let \(N_x\subset W_n\) be its outside-neighbor set. Write
\[
P=\{a_2,a_3,a_4,a_5,a_6\},\qquad
Q=\{b_2,b_3,\ldots,b_{21}\}.
\]
At \(n=29\), put \(G=\varnothing\). At later stages, let \(G\) consist of \(b_0\) and all earlier recurrence vertices, excluding the current endpoint \(v\). The neighbor sets are
\[
\begin{array}{c|c}
x&N_x\\\hline
u&Q\\
A&Q\cup\{a_2\}\cup G\\
C&Q\cup\{a_6\}\cup G\\
D&P\cup\{b_2\}\cup G\\
F&P\cup\{b_{21}\}\cup G\\
B&\{a_2,b_2\}\cup G\\
E&\{a_6,b_{21}\}\cup G
\end{array}
\tag{6}
\]
The exceptional row is
\[
N_v=P\quad(n=29),\qquad
N_v=\{\text{previous endpoint}\}\quad(n\ge30).
\tag{7}
\]
The variable \(z\) has no nonedge relation, so set \(N_z=W_n\). These formulas follow directly from the two preparatory edge subdivisions and from the rule that a new child vertex is adjacent only to the old endpoints and the six link vertices.

For every monomial term \(m\) on the right of a relation \(xy=\cdots\) in (2), (6)–(7) give
\[
\bigcap_{r\in\operatorname{supp}(m)}N_r\ \subseteq\ N_x\cap N_y.
\tag{8}
\]
For example, the new \(sz\)-terms use
\[
N_u\subseteq N_A\cap N_C,\quad
N_v\subseteq N_D\cap N_F,\quad
N_B\subseteq N_A\cap N_D,\quad
N_E\subseteq N_C\cap N_F.
\]
Also \(N_u\cap N_v=\varnothing\) at every stage. The remaining terms are checked by the same displayed table; for instance \(N_u\cap N_D=\{b_2\}\subseteq N_B\cap N_C\).

Now take an unchanged nonedge \(cx\), where \(c\in W_n\), and a minor with leading monomial \(xy\). Their mixed S-polynomial is, up to sign, \(c\) times the correction terms. Each term vanishes by an unchanged outside nonedge, by (8). Coprime leading monomials need no additional check, and pairs of unchanged monomials reduce trivially. Hence the nine minors together with the unchanged nonedges form a monic Gröbner basis over \(\mathbf k[t,s]\), with initial ideal
\[
I_{\Delta_n}\mathbf k[\text{old vertices},z].
\tag{9}
\]
The original Stanley–Reisner standard monomials consequently give a free \(\mathbf k[t,s]\)-basis. This proves flatness and the exact central fiber, not just equality of numerical invariants.

Every fiber has a Gröbner degeneration to the same Gorenstein cone ring, and is therefore Cohen–Macaulay and Gorenstein. Its dimension is five and its \(a\)-invariant is \(-1\). Writing \(x\) for the Hilbert variable,
\[
H_{\mathcal B_{n,(t,s)}}(x)
=\frac{1+nx+(4n+16)x^2+nx^3+x^4}{(1-x)^5}.
\tag{10}
\]
The quotient by (3) is flat by the same center Gröbner basis, with
\[
H_{\mathcal D}(x)=\frac{1+4x+x^2}{(1-x)^4},
\qquad \dim\mathcal D_{(t,s)}=4,\qquad a(\mathcal D_{(t,s)})=-2.
\tag{11}
\]

## Lifted unprojection

Every outside variable still annihilates \(uv\): it is not adjacent to at least one endpoint, and that nonedge relation was left unchanged. Consequently
\[
\phi(x_w)=0\quad(w\in W_n),\qquad \phi(z)=uv
\tag{12}
\]
defines a homomorphism \(\mathcal J_n\to\mathcal B_n\) of degree one. To check well-definedness, write an input as \(q+zh\), with \(q\) in the outside ideal, and send it to \(uvh\). The outside ideal kills \(uv\), while \(z\) is regular in the quotient by that ideal; the latter follows from its center-component Gröbner basis, whose initial ideal involves no \(z\). Thus different decompositions give the same image.

On every fiber, codimension-one duality identifies the Hom quotient by inclusion with \(\mathcal D(-1)\). The class of (12) is nonzero, since \(uv\) remains nonzero modulo \(\mathcal J_n\), whereas a multiple of \(z\) vanishes there. It is therefore the required Hom generator. The unprojection is explicitly
\[
\mathcal U_n=
\mathcal B_n[T]/(Tx_w\ (w\in W_n),\ Tz-uv).
\tag{13}
\]
Its fiberwise Hilbert series is
\[
H_{\mathcal U_{n,(t,s)}}(x)
=\frac{1+(n+1)x+(4n+20)x^2+(n+1)x^3+x^4}{(1-x)^5}.
\tag{14}
\]
Each graded piece is a finitely presented module over the integral parameter ring and has constant fiber dimension equal to its generic rank, hence is locally free. Thus (13) is flat. At the origin,
\[
\mathcal U_{n,0}/(z)\cong\mathbf k[\Delta_{n+1}].
\tag{15}
\]
This is an actual compatible base-center-Hom family for the [stellar presentation](flag-stellar.md).

## Persistent component

Quotienting \(\mathcal B_n\) by its outside variables leaves only the nine minors of (1). For \(t\ne0,s=0\), this is the cone over the flag center. For \(ts\ne0\), the three diagonal entries are independent linear coordinates in \(u,v,z\); the quotient is the Segre ring of \(\mathbf P^2\times\mathbf P^2\). It has the same dimension five as the base. The outside ideal is nonzero, so its integral quotient defines an entire degree-six component, not a proper divisor of an integral base.

There is also a particularly visible persistent component. The original facet
\[
\{a_3,a_4,b_5,b_6\}
\]
is disjoint from the center and untouched by every subdivision in this sequence. Setting all other old coordinates to zero leaves a polynomial ring in these four coordinates and \(z\), since every modified equation vanishes. This is a coordinate \(\mathbf P^4\) component of every base fiber. It also survives in (13) with \(T=0\). A general hyperplane cuts it in a \(\mathbf P^3\), while other components survive as well.

Thus the \(z\)-dependent parameter in (1) alone deforms the distinguished component but does not merge it with its neighbor. The additional parameter below does merge components, although it still yields neither an integral full base nor a smooth threefold hyperplane section.

## Recurrence collar merger

Assume \(n\ge30\), and let \(r\in W_n\) be the previous distinguished endpoint. The most recent edge subdivision replaces \(\{u,r\}\) by the two edges through \(v\). In particular, \(ur\) is a nonedge, \(r\) is adjacent to all six link vertices, and the only neighbors of \(v\) are
\[
u,r,A,B,C,D,E,F.
\]
Introduce a degree-zero parameter \(\epsilon\), and replace just one additional equation by
\[
ur=\epsilon zv.
\]
Keep all nine minors (2) and every other outside nonedge. Denote this new ring over \(\mathbf k[t,s,\epsilon]\) by \(\widetilde{\mathcal B}_n\). The center ideal remains \(\widetilde{\mathcal J}_n=(x_w:w\in W_n)+(z)\); its quotient is exactly the same flag-center family as before.

These equations still form a monic Gröbner basis with initial ideal (9). One can first compare the total degree in the six link variables and then the weight giving \(u,r\) weight one and all remaining variables weight zero. The center-leading monomials are unchanged and the new leading monomial is \(ur\). Its leading monomial is coprime to every center-leading monomial. A remaining nonedge sharing \(u\) or \(r\) has the form \(ux\) or \(rx\), and its new S-polynomial reduces to a multiple of \(zvx\). Here \(vx\) is an unchanged nonedge, by the displayed neighbor set. Finally, the old center/nonedge reductions never used the deleted monomial relation \(ur=0\): such a reduction could involve \(r\) only if \(r\) were nonadjacent to one of the six link coordinates, and it is adjacent to all of them. This checks every new or changed S-pair.

Consequently the full three-parameter pair is flat, every base fiber is Gorenstein of dimension five with Hilbert series (10), and \(z\) is regular. Its exact origin is the original pair (4). Multiplication by \(uv/z\) in the localization at \(z\) now gives the explicit degree-one map
\[
\widetilde\phi(z)=uv,\qquad
\widetilde\phi(r)=\epsilon v^2,\qquad
\widetilde\phi(x_w)=0\quad(w\ne r).
\]
Indeed \(ur=\epsilon zv\) gives the middle identity, and \(vx_w=0\) for every other outside variable gives the last one. Thus all images lie in the original ring and linearity is automatic. Its Hom class is again a generator, since its value on \(z\) is nonzero modulo the center ideal. The relative unprojection is therefore
\[
\widetilde{\mathcal U}_n=
\widetilde{\mathcal B}_n[T]/
\bigl(Tz-uv,\ Tr-\epsilon v^2,\ Tx_w\ (w\ne r)\bigr).
\]
The same fiberwise unprojection argument as above gives a flat family with Hilbert series (14).

There is an actual component merger on the slice \(s=0\), \(t\ne0\). Let \(D\) be the flag-center ring and set all outside variables other than \(r\) to zero. The quotient becomes
\[
Q_\epsilon=D[z,r]/(ur-\epsilon zv).
\]
The elements \(u,v\) form a regular sequence in \(D\). To see this, write the rank-one flag matrix as \(M_{ij}=\alpha_i\beta_j\). The zero divisor of \(u\) is the reduced union of the two irreducible Schubert divisors \(\alpha_1=0\) and \(\beta_1=0\). The coordinate \(v\), proportional to \(\alpha_3\beta_3\), vanishes identically on neither. Since \(D\) is Cohen–Macaulay, \(D/(u)\) has no embedded associated prime, so \(v\) is regular modulo \(u\).

For \(\epsilon\ne0\), this proves directly that \(Q_\epsilon\) is a domain. If \(uh=(ur-\epsilon zv)q\) in \(D[z,r]\), reduction modulo \(u\) and regularity of \(zv\) imply \(q=uq'\); cancellation then gives \(h=(ur-\epsilon zv)q'\). Thus \(u\) is regular in \(Q_\epsilon\), which embeds into
\[
(Q_\epsilon)_u\cong D_u[z].
\]
The latter is a domain. Moreover,
\[
H_{Q_\epsilon}(x)
=\frac{(1+x)(1+4x+x^2)}{(1-x)^5}
=\frac{1+5x+5x^2+x^3}{(1-x)^5}.
\]
It has dimension five and degree twelve, so its prime quotient defines an entire integral component of the full base fiber.

At \(\epsilon=0\), this quotient is \(D[z,r]/(ur)\). The piece \(r=0\) is the degree-six flag cone. The piece \(u=0\) is a union of two components, one over each Schubert divisor, each of degree three. For example their degree is the intersection number \(H_\alpha(H_\alpha+H_\beta)^3=3\) in \(\mathbf P^2\times\mathbf P^2\). The new parameter therefore merges three components of total degree twelve into one, rather than merely changing the flag cone internally.

The distant coordinate \(\mathbf P^4\) described above survives this extra equation and also survives the new unprojection with \(T=0\). Thus this is an all-order compatible component merger, but the full base and its general threefold hyperplane section remain reducible. Further deformations would have to merge the remaining components as well.

## Initial collar obstruction

This section concerns only \(n=29\), with \(v=b_0\), \(t\ne0\), and \(s=0\). At later stages, the neighbor sets change as in (7), and the conclusion below is not being extrapolated.

Let \(r=a_2\). On the flag center its annihilator is the first-column ideal
\[
I_1=(tu,C,E).
\]
Consider a proposed first-order \(z\)-linear coupling
\[
r\,\operatorname{col}_1(M)
=\epsilon z\bigl(\alpha\operatorname{col}_2(M)
                    +\beta\operatorname{col}_3(M)\bigr),
\qquad \epsilon^2=0.
\tag{16}
\]
Its middle equation prescribes the correction
\[
rC\longmapsto z\bigl(-t\alpha(u+v)+\beta D\bigr).
\tag{17}
\]
The remote vertex \(c=a_4\) gives the exact global syzygy
\[
c(rC)-C(rc)=0.
\tag{18}
\]
The base retains a grading by the exponent of every outside variable. In the component of outside degree exactly \(c\), its center coefficients are obtained by setting
\[
u=A=B=C=E=0,
\]
leaving
\[
\mathbf k[v,D,F]/(DF+t^2v^2).
\tag{19}
\]
The first-order image of (18), projected to that outside degree and to \(z\)-degree one, therefore contains
\[
cz(-t\alpha v+\beta D).
\tag{20}
\]
The other term cannot cancel it: a correction of \(rc\) with outside degree \(c\) is killed by \(C\), while corrections with another outside degree cannot contribute to this component. The independent linear classes \(v,D\) in (19) make (20) nonzero unless \(\alpha=\beta=0\). This proves the obstruction even if other defining equations are allowed arbitrary first-order corrections.

The column ansatz exhausts the center-valued maps relevant here. Write a rank-one matrix as \(M_{ij}=\alpha_i\beta_j\) on the flag variety, and let \(H_\beta\) be the pullback of a line from the second \(\mathbf P^2\). The height-one prime \(I_1\) defines the Schubert divisor \(\beta_1=0\). Normality identifies
\[
\operatorname{Hom}_{D}(I_1,D)_0
\cong H^0(F(1,2;3),\mathcal O(H_\beta))
\cong\mathbf k^3.
\tag{21}
\]
Indeed, the inverse divisorial ideal sheafifies to \(\mathcal O(H_\beta)\); homogeneous degree-zero fractions extend across the cone vertex by normality. The projection to the second \(\mathbf P^2\) is a \(\mathbf P^1\)-bundle, so the three sections are precisely \(\beta_j\). The corresponding maps send column one to columns one, two, and three. The first is inclusion, represented by the coordinate change \(r\mapsto r+\epsilon\lambda z\). Equations (18)–(20) rule out the other two directions.

Thus, on this initial flag-pair background, every nontrivial center-valued \(z\)-linear first-order coupling of the \(a_2\) collar is obstructed. This is a bounded statement about a specified collar and background. It does not exclude higher-order or ramified paths, \(z^2\)-directions, a different intermediate base, or a simultaneous mechanism not detected by this collar calculation. The later-stage recurrence collar merger above is outside its scope.

Merging the remaining components is still an open construction problem, but it cannot by itself complete the primitive Picard-rank-one route. If an integral degree-six center and integral unprojection fourfold survive, the [multiplicity and nonextendability argument](flag-pair.md#multiplicity-and-the-retained-extension) rules out a smooth primitive rank-one hyperplane section of degree \(6n+24\ge198\) with \(c_2H=12\). A successful smooth construction with this center retained must therefore lose that retained extension or fail one of the stated rank and primitivity conditions. The present family supplies neither such a construction nor an obstruction to all other smoothings.
