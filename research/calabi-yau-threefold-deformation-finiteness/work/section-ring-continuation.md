# A degree-26 continuation by compatible unprojection

The subsequent [parallel continuation](section-ring-parallel.md) constructs the next central ring and identifies a ramification-stable obstruction in the present path. The [extension analysis](section-ring-extension-bound.md) proves this degree-26 fourfold terminal and limits indefinite canonical-Fano continuation.

## Result

The Stanley–Reisner threefold of
\[
\partial C_4(7)\#\partial C_4(7)
\]
admits a projective smoothing to a smooth arithmetically Gorenstein Calabi–Yau threefold \(X\subset\mathbf P^9\) with
\[
H^3=26,\qquad h^0(X,H)=10,\qquad c_2(X)\cdot H=68.
\tag{1}
\]
The argument constructs a compatible deformation of a Huneke–Ulrich base, a degree-five Pfaffian center, and its unprojection homomorphism. It then proves smoothness away from the unprojection vertex by a local conormal calculation. This supplies the compatibility and smoothness missing from the general algebraic construction in [section-ring-unprojection.md](section-ring-unprojection.md).

This is a constructive research result, not an independently reviewed classification statement. No Picard number, Hodge pair, or novelty of the resulting deformation class is asserted here. The construction closes this finite example; it does not establish an induction for arbitrary connected sums.

## Compatible central pair

Use the coordinates and conventions of [section-ring-hu.md](section-ring-hu.md):
\[
\begin{gathered}
K_{6,7}=\partial C_4(6)\#\partial C_4(7),\qquad A=ac,\quad B=bd,\\
I_{K_{6,7}}=(up,uq,ur,vp,vq,vr,
Au,Bv,Bp,Ar,Aq,Bq,adq,bpr,cpr,AB).
\end{gathered}
\]
The cyclic orders are \((a,b,c,d,u,v)\) and \((a,b,c,d,r,q,p)\), glued on \(abcd\). Adjoin a degree-one coordinate \(z\), and put
\[
R_0=\mathbf C[K_{6,7}][z],\qquad
J_0=(p,q,r,ac,ad,bd,zb,zc)\subset R_0.
\tag{2}
\]
The important choice is to insert the new vertex between the exclusive vertices \(u,v\) of the six-vertex block. The quotient \(D_0=R_0/J_0\) is the ring of the five-cycle \((z,a,b,c,d)\), with free cone variables \(u,v\). Its invariants are
\[
\begin{aligned}
H_{R_0}(s)&=\frac{1+5s+9s^2+5s^3+s^4}{(1-s)^5},& a(R_0)&=-1,\\
H_{D_0}(s)&=\frac{1+3s+s^2}{(1-s)^4},& a(D_0)&=-2.
\end{aligned}
\tag{3}
\]
Both rings are Gorenstein, and \(J_0\) has height one. The degree-one unprojection map is
\[
\phi_0(p)=\phi_0(q)=\phi_0(r)=\phi_0(ac)=\phi_0(ad)=\phi_0(bd)=0,
\quad
\phi_0(zb)=uvb,\quad\phi_0(zc)=uvc.
\tag{4}
\]
This is the cyclic map after rotating the growing block to \((v,a,b,c,d,u)\). The Hom-generator proof in the preceding unprojection note applies: \(\phi_0\) and inclusion generate \(\operatorname{Hom}_{R_0}(J_0,R_0)\). Introducing a degree-one variable \(T\) and setting \(z=0\) gives the two cyclic blocks
\[
(a,b,c,d,u,T,v),\qquad(a,b,c,d,r,q,p),
\]
so the central hyperplane section is exactly \(\partial C_4(7)\#\partial C_4(7)\).

The previous wrap-around insertion edge would not work with the existing Huneke–Ulrich path. For example, its center kills \(p\) but leaves \(v\) as a free cone variable, and the deformation \(pv-tac\) would force \(ac=v\ell\) in the central center ring. This is false modulo \(v\). In (2), both joining terms \(ac,bd\) already belong to the center, removing that obstruction.

## Simultaneous Pfaffian and Huneke–Ulrich deformation

Let \(t\) have ordinary degree zero. In the Huneke–Ulrich matrix, call indices \((3,4,5,6)\) active and \((1,2)\) free. Set
\[
\ell_0=(b,0,0,c)^{\mathsf T},\qquad
W_0(t)=
\begin{pmatrix}
0&d&0&t^4z\\
-d&0&0&0\\
0&0&0&a\\
-t^4z&0&-a&0
\end{pmatrix}.
\]
Then
\[
W_0\ell_0=(t^4zc,-bd,ac,-t^4zb)^{\mathsf T},\qquad
\operatorname{Pf}W_0=ad.
\tag{5}
\]
The ideal \((\operatorname{Pf}W,W\ell)\) is, up to signs, the five maximal Pfaffians of a \(5\times5\) alternating matrix whose upper \(4\times4\) block is the linear Pfaffian dual of \(W\) and whose last column is \(\ell\). Thus general linear \(W,\ell\) on \(\mathbf P^6\) give a smooth degree-five Fano threefold \(V_5\), a general three-dimensional linear section of \(\operatorname{Gr}(2,5)\), with \(\omega_{V_5}=\mathcal O(-2)\). The Pfaffian format and its Hilbert data are also recorded in [Schenck–Stillman–Yuan, §3.2](https://arxiv.org/html/2011.10871v3#S3.SS2).

Choose general linear-form data \(U_4,h\) in \(a,b,c,d,u,v,z\), with \(U_4\) alternating, and put
\[
W(t)=W_0(t)+t^5U_4,\qquad
\ell(t)=\ell_0+t^5h.
\tag{6}
\]
The five special center generators in (5) have saturation certificates of exponent at most four. The perturbation starts at order five, so the special ideal of
\[
Q=(p,q,r,\operatorname{Pf}W,W\ell):t^\infty
\tag{7}
\]
contains the ideal in (2). For general data the generic quotient is the \(V_5\) ring, with the second Hilbert series in (3). Each graded piece of the saturated quotient is torsion-free over \(\mathbf C[t]_{(t)}\), hence free. Equality of the full special and generic Hilbert series therefore makes the special ideal in (7) exactly the ideal in (2).

For the base, start with the raw matrix data used in the previous smoothing:
\[
\begin{gathered}
Y_{12}=tq,\quad Y_{13}=Y_{25}=tp,\quad
Y_{14}=Y_{26}=tr,\quad Y_{34}=d,\quad Y_{56}=a,\\
X=(u,v,t^2b,0,0,t^2c)^{\mathsf T}.
\end{gathered}
\]
Replace the active block by \(W(t)\) and the active vector by \(t^2\ell(t)\). Perturb the two free vector entries by arbitrary order-five linear forms, and add arbitrary order-five linear combinations of \(p,q,r\) to every matrix and vector entry, preserving alternation. Modulo \(E=(p,q,r)\), the data have the exact block form
\[
Y=\operatorname{diag}(W,0_2),\qquad
X=(t^2\ell,f_1,f_2)^{\mathsf T}.
\]
Hence \(YX\equiv(t^2W\ell,0,0)^{\mathsf T}\) and \(\operatorname{Pf}Y\equiv0\) modulo \(E\). The saturated base ideal
\[
I=(YX,\operatorname{Pf}Y):t^\infty
\tag{8}
\]
is contained in \(Q\), giving a family of pairs.

Every change to the previous raw Huneke–Ulrich data begins at order at least four. Its sixteen central-generator certificates require division by at most \(t^3\), so its full Stanley–Reisner ideal still lies in the special ideal of (8). Once the expected generic grade is established below, its full Hilbert series is the first series in (3); the same degreewise freeness argument proves that the special base is exactly \(R_0\).

## Expected grade and parameter range

At \(t=1\), the free coefficients in (6) and the subsequent additions map by affine translation onto the following full constrained format in \(\mathbf P^9\):
\[
Y=
\begin{pmatrix}W&B\-B^{\mathsf T}&\gamma(E)J_2\end{pmatrix},
\qquad
X=(\ell,f_1,f_2)^{\mathsf T},\qquad
J_2=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{9}
\]
Here \(W,\ell,f_1,f_2\) are general linear data, every entry of \(B\) lies in \(E_1\), and \(\gamma(E)\) is a general nonzero element of \(E_1\). This surjectivity matters: the polynomial path can be chosen to meet the single nonempty coefficient open set used for both expected grade and smoothness, rather than merely some unrelated smooth format.

Inside \(E=0\), the base equations reduce set-theoretically to
\[
V(W\ell)=V(\operatorname{Pf}W,W\ell)\ \cup\ V(\ell)
=V_5\cup\mathbf P^2.
\tag{10}
\]
The dimensions are three and two. Outside \(E=0\), the arbitrary \(E\)-linear coefficients make evaluation at a fixed point surjective onto all twenty-one Huneke–Ulrich entries. The universal Huneke–Ulrich variety has codimension five, so the general projective base has dimension at most four there. The twenty-one linear entries span the ten ambient coordinates for general coefficients; intersecting the universal variety with this \(\mathbf P^9\) gives dimension at least four. Thus the base has exactly grade five.

The universal Huneke–Ulrich ring is Cohen–Macaulay and Gorenstein; its eleven linear section equations are consequently a regular sequence. This supplies the first Hilbert series and canonical shift in (3), without relying on a finite-field example. The target-format facts are from [Schenck–Stillman–Yuan, §3.1](https://arxiv.org/html/2011.10871v3#S3.SS1).

Let \(A=\mathbf C[t]_{(t)}\), and write \(R\) for the resulting flat base and \(D=R/J\) for its flat center quotient. The special and generic rings are Gorenstein with the shifts in (3). The regular-element criterion gives relative Gorenstein rings, with
\[
\omega_{R/A}=R(-1),\qquad \omega_{D/A}=D(-2).
\]

## Relative Hom map and unprojection

Codimension-one duality gives
\[
0\longrightarrow R\cdot\iota
\longrightarrow\operatorname{Hom}_R(J,R)
\longrightarrow\operatorname{Ext}^1_R(D,R)
\cong D(-1)\longrightarrow0.
\tag{11}
\]
The degree-one piece of the quotient is \((D(-1))_1=A\), so its generator lifts to a degree-one map \(\phi:J\to R\). Relative duality commutes with specialization. Rescaling by a unit and subtracting a degree-one multiple of inclusion therefore arrange \(\phi\bmod t=\phi_0\) from (4).

Form
\[
\mathcal S=R[T]/(Tf-\phi(f):f\in J),\qquad \deg T=1.
\tag{12}
\]
The Gorenstein unprojection theorem and the independence of the chosen Hom lift are supplied by [Papadakis–Reid, Theorem 1.5 and Remark 1.3](https://arxiv.org/pdf/math/0011094). The central and generic Hilbert series are both
\[
H_{\mathcal S}(s)
=H_R(s)+\frac{s}{1-s}H_D(s)
=\frac{1+6s+12s^2+6s^3+s^4}{(1-s)^5}.
\tag{13}
\]
Each graded piece is a finite \(A\)-module whose special dimension equals its generic rank; hence it has no torsion and \(\mathcal S\) is flat. Its central specialization is the exact unprojection (4), and
\[
\mathcal S/(t,z)=\mathbf C[\partial C_4(7)\#\partial C_4(7)].
\tag{14}
\]

## Smoothness of the general unprojection

Write \(F\subset\mathbf P^9\) for a general fourfold in (9), and \(D\cong V_5\) for its center. The proof below is in characteristic zero. It supplies the smoothness assertion that Hilbert-series calculations alone cannot provide.

Outside \(E=0\), the total parameter evaluation is a submersion onto the universal Huneke–Ulrich data space. Its singular locus is
\[
X=0,\qquad\operatorname{rank}Y\le2,
\]
of codimension twelve in that twenty-one-dimensional affine space. The ambient cone here has dimension ten, so general coefficients avoid that singular locus. The remaining universal incidence is smooth, and generic smoothness gives smooth general fibers. On the residual plane in (10) outside \(D\), \(W\) is invertible. The four equations \(W\ell+B(f_1,f_2)^{\mathsf T}\) have independent differentials in the four \(\ell\) directions, and the Pfaffian has differential \(\operatorname{Pf}(W)d\gamma(E)\), giving the fifth independent differential. Thus \(F\) is smooth outside \(D\).

For general data,
\[
C=D\cap\{\ell=0\}
\]
is a smooth plane conic, \(W\) has rank two on \(C\), and \(\ell_1,\ldots,\ell_4,f_1,f_2\) have no common zero on \(D\). These are nonempty open conditions: on the plane \(\ell=0\), \(\operatorname{Pf}W\) is a general conic, and the point \(f_1=f_2=0\) can be chosen off that conic. In particular the universal Huneke–Ulrich variety is smooth at every point of the center, so \(F\) is locally a complete intersection of five equations there.

At a point of \(D\setminus C\), some \(\ell_i\) is a unit. Three equations have independent differentials in the three center-normal directions inside \(\mathbf P^6\). Eliminate them. The remaining two equations have conormal matrix in the three \(E\) directions
\[
M_{1\beta}=-\ell^{\mathsf T}b_{1\beta}+f_2\gamma_\beta,
\qquad
M_{2\beta}=-\ell^{\mathsf T}b_{2\beta}-f_1\gamma_\beta.
\tag{15}
\]
Since \(\ell\ne0\), varying the coefficients of the two columns of \(B\) makes all six entries arbitrary. The rank-at-most-one locus of a \(2\times3\) matrix has codimension two and is smooth away from the zero matrix; rank zero has codimension six. Thus general coefficients give a smooth rank-drop curve and no further rank drop on this part of the three-dimensional center.

The conic requires one additional calculation. Near a point of \(C\), put
\[
W=J_2\oplus wJ_2,\qquad
\ell=(\ell_1,\ell_2,h_1,h_2)^{\mathsf T}
\]
by an invertible local change of basis. The center-normal coordinates are \((E,\ell_1,\ell_2,w)\); on \(D\), the functions \(h_1,h_2\) are transverse coordinates to \(C\). Suppose \(f_1\) is a unit; the case of \(f_2\) is identical. Eliminate the two \(\ell_1,\ell_2\) equations. The residual conormal matrix, with columns \((w,E)\), has the form
\[
\left[(h_2,-h_1,0)^{\mathsf T}\mid B_0\right],
\tag{16}
\]
where the last row of \(B_0\) on \(C\) is a unit times the nonzero coefficient row of \(\gamma(E)\). Choose \(E\) coordinates with \(\gamma(E)=e_1\), and pivot on that row and column. Rank drop is now measured by
\[
N=
\begin{pmatrix}
h_2&a_{12}&a_{13}\\
-h_1&a_{22}&a_{23}
\end{pmatrix}.
\tag{17}
\]
At a conic point the four \(a\)-entries vary independently with the coefficients of \(B\), while \(h_1,h_2\) are independent center coordinates. The joint parameter-and-point map to the six matrix entries is a submersion. The zero matrix would impose four independent coefficient conditions on the one-dimensional conic, so it is absent for general coefficients. Generic smoothness applied to the remaining rank-one incidence gives a smooth rank-drop curve also along \(C\). These are algebraic incidences, so the conclusions hold on a single nonempty coefficient open set.

Consequently the singular locus of \(F\) is a smooth curve, possibly empty, and the conormal rank drops by exactly one and transversely along it. Eliminate four independent local equations at a point of that curve. The remaining local model is
\[
F:\ \alpha q_1+\beta q_2=0,
\qquad D:(q_1,q_2)=0,
\tag{18}
\]
where \(\alpha,\beta,q_1,q_2\), together with one curve coordinate, are local formal or étale coordinates. Thus the singularity is a threefold ordinary node times a smooth curve. The local unprojection equations are
\[
Tq_1=-\beta,\qquad Tq_2=\alpha.
\tag{19}
\]
Eliminating \(\alpha,\beta\) leaves a smooth chart. At a smooth point of \(F\) on \(D\), the center is Cartier and unprojection removes that divisor locally; away from \(D\) it is an isomorphism. Hence the projective unprojection is smooth outside its single distinguished vertex \(P_T\). The generator ambiguity in (11) only changes \(T\) by an invertible affine coordinate transformation in these local charts.

The same local models make \(F\) normal and locally integral. It is connected because it is arithmetically Cohen–Macaulay, so it is integral. Its unprojection is consequently integral as well. This justifies applying ordinary Bertini to the complement of \(P_T\).

## Exact smoothing and invariant

Choose a general linear form \(L\) with nonzero \(T\)-coefficient, and take the relative hyperplane
\[
z-tL=0
\tag{20}
\]
in (12). The central element \(z\) is regular because (14) drops dimension by one in the Cohen–Macaulay central ring, so this quotient is flat near \(t=0\). Its central fiber is exactly the required Stanley–Reisner threefold. The coefficient surjection at \(t=1\) described after (9) proves that the generic base-center pair lies in the geometric open set established above. Its unprojection over \(\mathbf C(t)\) is therefore smooth outside \(P_T\). Bertini permits a general constant-coefficient choice of \(L\) for which the generic hyperplane (20) is smooth; its nonzero \(T\)-coefficient excludes \(P_T\). This does not require the relative Hom lift, chosen over \(\mathbf C[t]_{(t)}\), to be defined at \(t=1\). Finite presentation, openness of flatness, and properness allow shrinking the parameter line to obtain an actual algebraic projective smoothing.

The unprojection fourfold has canonical sheaf \(\mathcal O(-1)\) by (13). Adjunction gives \(\omega_X\cong\mathcal O_X\), and the arithmetically Gorenstein ring gives \(H^1(X,\mathcal O_X)=H^2(X,\mathcal O_X)=0\). The hyperplane Hilbert series is
\[
H_X(s)=\frac{1+6s+12s^2+6s^3+s^4}{(1-s)^4}.
\]
It gives \(H^3=26\) and \(h^0(H)=10\). Riemann–Roch and Kodaira vanishing then give \(c_2H=12\cdot10-2\cdot26=68\), proving (1).

## Exact calculation and scope

[section-ring-continuation.m2](section-ring-continuation.m2) reproduces the finite-field algebra at random seed \(1729\) over \(\mathbf F_{32003}\). The calculation completed through unprojection in approximately two seconds with Macaulay2 1.26.06. It checks exact inclusion of the Huneke–Ulrich ideal in the Pfaffian center and obtains:

* Base: dimension five, degree \(21\), first Hilbert series in (3).
* Center: dimension four, degree five, second Hilbert series in (3).
* Hom map: \((p):J=(p,h_2)\); division by \(p\) gives \(\phi(j)=h_2j/p\), with every identity checked in the quotient ring.
* Unprojection: dimension five, degree \(26\), Hilbert series (13), with nine quadratic and two cubic minimal equations.

The executable algebra is unchanged from that completed calculation. No repeated run was needed for promotion to the work directory. A separate bounded Jacobian-certificate search was stopped after approximately four and a half minutes at about \(260\) MB memory; it produced no certificate and is not part of the proof. Characteristic-zero smoothness comes from (15)–(19), and the exact central fiber comes from (2)–(14).

The adjacent degree-\(27\) target \(C_6\#C_8\), the Picard and Hodge data of this degree-\(26\) family, and any iteration beyond this finite node remain open in this batch.
