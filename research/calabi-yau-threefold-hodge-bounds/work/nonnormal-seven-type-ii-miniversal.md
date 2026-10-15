# Nonnormal degree-seven type-II miniversal deformation

Research date: 2026-10-16. Status: new normal-form proof and exact deformation calculation, pending independent mathematical review. This note closes the nonnormal residual in [type-ii-smoothing-depth.md](type-ii-smoothing-depth.md). The earlier [nonnormal-degree-seven-component.md](nonnormal-degree-seven-component.md) supplies the exceptional-surface and boundary topology. No analytic rigidity theorem for a normal exceptional surface is applied to a nonnormal surface.

## Result

Let \(X\to Y\rightsquigarrow Z\) be an actual primitive projective type-II transition of strict Calabi–Yau threefolds, and suppose its exceptional divisor \(E\) is nonnormal. There are two possibilities, distinguished by the normalization \(\mathbf F_3\) or \(\mathbf F_5\) of \(E\). Every contracted analytic germ of each type is analytically isomorphic to the corresponding explicit germ constructed below. Their full analytic miniversal base rings are

\[
\begin{aligned}
B_3&=\frac{\mathbf C\{p,q,r,s,v\}}
 {(p^2,pq-rs,r^2,pv,rv)},\\
B_5&=\frac{\mathbf C\{u,q,r,s,v,w\}}
 {(u^2-wr^2,ur,qr+su,r^2-vu,rv)}.
\end{aligned}
\tag{1}
\]

In particular,

\[
(B_3)_{\mathrm{red}}=\mathbf C\{q,s,v\},\qquad
(B_5)_{\mathrm{red}}=\mathbf C\{q,s,v,w\}.
\tag{2}
\]

Both bases are nonreduced, but each has just one reduced irreducible component. That component is a smoothing component. Every smoothing of either actual contracted germ has

\[
\boxed{h^{2,1}(Z)-h^{2,1}(X)=1.}
\tag{3}
\]

Together with the previously established normal cases, this removes the zero-gain alternative for primitive type-II smoothings. It does not establish directed reachability of a bounded terminal class or settle the separate type-III question.

## Exceptional surface and ordinary tangent cone

[Gross, Theorem 5.2 and its proof](https://arxiv.org/pdf/alg-geom/9506022#page=38), gives both nonnormal degree-seven surfaces and identifies the actual contraction with the ordinary blowup of its singular point. Write \(H=-K_E\). The two surfaces have normalization and conductor

| Type | Normalization | Pullback of \(H\) | Conductor |
| --- | --- | --- | --- |
| \(\mathbf F_3\) | \(\mathbf F_3\) | \(C_0+5f\) | \(C_0\) maps two-to-one onto a line |
| \(\mathbf F_5\) | \(\mathbf F_5\) | \(C_0+6f\) | \(C_0\) and one fiber are identified |

The projection descriptions in Gross give a unique polarized surface of each type over \(\mathbf C\): in the first case a nondegenerate degree-two map of the conductor has two distinct branch points, and in the second the center is off the two lines spanning its projection plane. Automorphisms of the scroll put these centers into the forms used below.

Let \(A_E\) be the standard homogeneous coordinate ring in this anticanonical embedding. The explicit presentations below are domains of dimension three, generated in degree one, with Cohen–Macaulay Gorenstein resolutions of codimension five. Consequently

\[
A_E=\bigoplus_{m\geq0}H^0(E,\mathcal O_E(mH)),\qquad
H^1(E,\mathcal O_E(mH))=0\quad(m\geq0).
\tag{4}
\]

For clarity, the full ordinary associated graded ring of an actual contraction is this ring, not merely a ring with the same projectivization. Here is a justification. On the formal resolved neighborhood put

\[
F^m=H^0(\widehat X,\mathcal O_{\widehat X}(-mE)).
\]

Adjunction gives \(\mathcal O_E(-E)=\mathcal O_E(H)\). Successive quotients of the infinitesimal neighborhoods are therefore the sheaves in (4). Their \(H^1\)-vanishing and formal functions give

\[
F^m/F^{m+1}=H^0(E,\mathcal O_E(mH)),\qquad F^1=\mathfrak m_{Y,p}.
\]

The \(F\)-adic and maximal-ideal topologies are cofinal on the complete local base of the proper contraction. Generation of the associated graded ring in degree one now proves \(F^m=\mathfrak m_{Y,p}^{m}\): lift degree-one products successively, and take the resulting convergent formal sum in the complete local ring. Hence

\[
\operatorname{gr}_{\mathfrak m}\mathcal O_{Y,p}=A_E.
\tag{5}
\]

Equations (4)–(5) also follow directly from the ordinary blowup and these Cohen–Macaulay cone presentations. They exclude additional vertex-supported terms in the tangent cone. The auxiliary weights used later are a second grading; they never replace this ordinary blowup.

## Model with normalization \(\mathbf F_3\)

Take the threefold scroll

\[
V=\mathbf P_{\mathbf P^1}(\mathcal O(1)\oplus\mathcal O(2)\oplus\mathcal O(2)),
\]

with tautological class \(H\), ruling class \(F\), base coordinates \(s,t\), and fiber coordinates \(A,B,C\) of classes \(H-F,H-2F,H-2F\). The surface

\[
E=\{sB^2+tC^2=0\}\in|2H-3F|
\tag{6}
\]

has conductor \(B=C=0\), with two pinch points. Its normalization is \(\mathbf F_3\). Adjunction gives \(K_E=-H\), and

\[
H^2E=2H^3-3H^2F=10-3=7.
\]

Use the eight homogeneous coordinates

\[
(a_0,a_1,b_0,b_1,b_2,c_0,c_1,c_2)
=(sA,tA,s^2B,stB,t^2B,s^2C,stC,t^2C).
\]

Define \(I_3(\lambda)\) by the ten two-by-two minors of

\[
\begin{pmatrix}
a_0&b_0&b_1&c_0&c_1\\
a_1&b_1&b_2&c_1&c_2
\end{pmatrix}
\]

and the four equations

\[
\begin{aligned}
b_0^2+c_0c_1+\lambda a_0^3&=0,\\
b_0b_1+c_0c_2+\lambda a_0^2a_1&=0,\\
b_0b_2+c_1c_2+\lambda a_0a_1^2&=0,\\
b_1b_2+c_2^2+\lambda a_1^3&=0.
\end{aligned}
\tag{7}
\]

The certificate verifies that \(I_3(0)\) is exactly the kernel of the displayed parametrization in \(\mathbf C[s,t,A,B,C]/(sB^2+tC^2)\). Thus it is the ordinary cone ring of (6). The isolated model is

\[
Y_3=\operatorname{Spec}\mathbf C[a_0,a_1,b_0,b_1,b_2,c_0,c_1,c_2]/I_3(1).
\tag{8}
\]

One can see its crepant resolution geometrically. In the total space of \(\mathcal O_V(-H)\), with radial coordinate \(z\), use

\[
sB^2+tC^2+zA^3=0.
\tag{9}
\]

The derivative in \(z\) is nonzero along the conductor, where \(A\ne0\). Elsewhere the central surface is smooth. The strict transform is therefore smooth near all of \(E\), and adjunction gives trivial canonical bundle. Contraction is the ordinary point blowup model of (8).

The certificate also checks the two saturated ordinary blowup charts algebraically. On the \(a_0\)-chart, after setting \(a_0=z\) and dividing the other original variables by \(z\), the eliminated equations leave

\[
b_0^2+a_1c_0^2+z=0.
\tag{10}
\]

On the \(a_1\)-chart they leave

\[
a_0b_2^2+c_2^2+z=0.
\tag{11}
\]

These two charts cover the conductor, including the pinch points, and both have \(\partial/\partial z=1\).

## Model with normalization \(\mathbf F_5\)

Embed \(\mathbf F_5\) by \(C_0+6f\), and project from a point in the plane spanned by its negative section and a ruling fiber. Its anticanonical image has the parametrization

\[
(a,b,c,d,e,f,g,h)=
(su,tu+s^6v,s^5tv,s^4t^2v,s^3t^3v,s^2t^4v,st^5v,t^6v).
\tag{12}
\]

The conductor is the line \(c=d=e=f=g=h=0\); its exceptional non-pinch point is \([a:b]=[1:0]\). The cone ideal is \(I_5(0)\), where \(I_5(\lambda)\) has the following fourteen generators:

\[
\begin{aligned}
g^2-fh+\lambda(-b^2e+a^2g),&\quad
fg-eh+\lambda(-b^2d-abe+a^2f),\\
eg-dh+\lambda(-b^2c-abd),&\quad
dg-ch+\lambda(-b^3+a^2d),\\
f^2-dh+\lambda(-b^2c-2abd),&\quad
ef-ch+\lambda(-b^3-abc),\\
df-cg-\lambda ab^2,&\quad
cf-bg+ah+\lambda a^2b,\\
e^2-cg+\lambda(-ab^2-a^2c),&\quad de-bg+ah,\\
ce-bf+ag+\lambda a^3,&\quad d^2-bf+ag,\\
cd-be+af,&\quad c^2-bd+ae.
\end{aligned}
\tag{13}
\]

The exact kernel of (12), and degree seven, are verified in the certificate. Define

\[
Y_5=\operatorname{Spec}\mathbf C[a,b,c,d,e,f,g,h]/I_5(1).
\tag{14}
\]

For both (7) and (13), the script computes the entire polynomial relation module of the \(\lambda\)-family, and verifies that its specialization at zero surjects onto the full relation module of the cone equations. This is an exact flatness certificate. Since every perturbation is cubic and every cone generator quadratic, the family is precisely the ordinary scaling degeneration of the \(\lambda=1\) germ. Its tangent cone is consequently \(I_i(0)\), with no extra initial equation.

The ordinary \(a\)-chart of the blowup of (14), using uppercase names for ratios, has saturated ideal

\[
\begin{aligned}
(&A-1, E-BD+C^2, F-BE+CD,\\
 &G-BF+D^2, H-BG+DE, CE-D^2+z).
\end{aligned}
\tag{15}
\]

After elimination its last equation is

\[
BCD-C^3-D^2+z=0.
\tag{16}
\]

Thus the blowup is smooth at every conductor point with \(a\ne0\). The remaining point lies on the \(b\)-chart, at \(z=A=C=D=E=F=G=H=0,B=1\). The certificate prints its full saturated chart ideal and verifies that its Jacobian has rank six in nine variables there. Since the blowup has dimension three, this proves smoothness at that point as well.

Both cone and model rings have codimension-five Cohen–Macaulay resolutions ending in a rank-one module, so they are Gorenstein. The integral ordinary tangent cone makes each completed model ring a domain. The smooth blowup and its isomorphism off the exceptional surface show that the model germ is isolated and normal. If its exceptional discrepancy is \(a_E\), adjunction on the blowup gives

\[
K_E=(a_E+1)E|_E=(a_E+1)K_E.
\]

Since \(K_E^2=7\), \(a_E=0\). Thus the models are genuine smooth crepant divisorial resolutions with the required exceptional surfaces.

## Full cone tangent module

The remaining issue is universality for an arbitrary actual contracted germ with this nonnormal exceptional surface. A computation for the two examples alone would not settle it.

Give every cone variable ordinary degree one. In addition give the variables these positive auxiliary weights:

\[
\begin{array}{c|c}
\mathbf F_3&(2,2,3,3,3,3,3,3)\\
\mathbf F_5&(6,7,8,9,10,11,12,13).
\end{array}
\tag{17}
\]

The cone equations are bihomogeneous. The cubic perturbations in (7) and (13) have ordinary degree shift one and auxiliary weight shift zero.

The calculation here is of the entire module of the nonisolated cone, not a finite slice of it. If \(F_0\) is the row of its fourteen equations, \(R_0\) generates its complete relation module, and \(A=S/I_i(0)\), the script computes

\[
T^1_A=
\frac{\ker(R_0^{\mathsf t}:A^{14}\to A^{35})}
 {\operatorname{im}((\operatorname{Jac}F_0)^{\mathsf t})}.
\tag{18}
\]

Its full minimal generator list and a module presentation are printed in the certificate. Their bidegrees are

| Cone | Three generators | Fourth generator |
| --- | --- | --- |
| \(\mathbf F_3\) | \((-1,-3),(-1,-2),(-1,-3)\) | \((1,0)\) |
| \(\mathbf F_5\) | \((-1,-8),(-1,-9),(-1,-10)\) | \((1,0)\) |

The script further verifies, by membership in the Jacobian image in (18), that the first three generators are annihilated by \(a_0a_1\) in type \(\mathbf F_3\), and by \(b^3\) in type \(\mathbf F_5\). They therefore vanish at the generic point of the conductor. The last generator, denoted \(\sigma\), is represented up to a nonzero scalar by the cubic family: (10) and (16) show its nonzero transverse smoothing derivative at the generic conductor point. It cannot be a coordinate-change class there.

These four module generators yield two useful vanishing statements:

\[
T^1_A(k,l)=0\quad(k\geq1,\ l<0),
\qquad
T^1_A(k,0)=
\begin{cases}\mathbf C\sigma&k=1,\\0&k\geq2.\end{cases}
\tag{19}
\]

Indeed, multiplying a generator of ordinary degree \(-1\) to obtain degree \(k\geq1\) uses a polynomial of ordinary degree \(k+1\). Its auxiliary weight is at least \(2(k+1)-3=2k-1>0\) in type \(\mathbf F_3\), and at least \(6(k+1)-10=6k-4>0\) in type \(\mathbf F_5\). A multiple of \(\sigma\) of ordinary degree \(k\) has auxiliary weight at least \(2(k-1)\), respectively \(6(k-1)\). Weight zero is possible only for a constant multiple with \(k=1\).

## Normal form of every actual germ

Let \((Y,p)\) now be any actual primitive nonnormal contraction of one of these two types. By (5), its completed ring has equations

\[
\widehat F=F_0+F_{[1]}+F_{[2]}+\cdots,
\tag{20}
\]

where \(F_{[k]}\) has ordinary degree shift \(k\), and its ordinary Rees family is flat with all relations lifted. The standard relation-lifting description of deformations says that, after lower orders have been fixed, the difference of two flat lifts at the next order is a class of \(T^1_A\); a zero class is removed by an ambient coordinate change and a change of equation generators. This description follows directly from (18) and the lifted identity \(FR=0\). Compare [Pinkham, §2.6–2.10](https://www.numdam.org/item/AST_1974__20__1_0.pdf#page=19), for the homogeneous equation-and-relation construction. We use this elementary finite-order construction for the nonisolated cone, without assuming it has a finite-dimensional versal base.

Induct on the ordinary degree shift in (20), decomposing each step by auxiliary weight and normalizing the equation and relation matrices together. Once the equations at an order have nonnegative auxiliary weight, the relation corrections can also be chosen with nonnegative weight: discard their negative-weight parts, which solve the homogeneous relation equation at that order. For weight zero, choose the relation correction from the exact cubic family after the equation parts have been identified.

* Suppose all previous corrections have nonnegative auxiliary weight. The negative-weight part of the next relation equation has no contribution from products of previous corrections, so it is a tangent cocycle. The first vanishing in (19) removes it.
* At ordinary shift one, the weight-zero part is \(\lambda\sigma\) for a scalar \(\lambda\).
* At every higher ordinary shift, compare the weight-zero part with the exact flat cubic family \(I_i(\lambda)\). The previous weight-zero parts agree, and positive-weight parts cannot contribute to weight zero. Their difference is therefore a class in \(T^1_A(k,0)=0\), and is removed as well.

The corrections increase ordinary order, so the successive coordinate and generator changes converge in the maximal-ideal topology. We obtain a formal presentation whose auxiliary weight-zero equations are exactly \(I_i(\lambda)\), and whose other corrections have strictly positive auxiliary weight.

The coefficient \(\lambda\) must be nonzero. To see this, examine the first radial derivative of the ordinary blowup along the generic conductor point. Every other ordinary-shift-one tangent class is a multiple of one of the first three module generators in the table and vanishes at this point, by its certified annihilator. Terms of higher ordinary shift have radial order at least two. If \(\lambda=0\), the blowup would therefore have, after a local change of variables, transverse equation

\[
xy+O(z^2)=0
\]

along the generic double curve, and would be singular there. This contradicts smoothness of the actual source. This argument uses the radial derivative of the ordinary blowup; it does not infer nonvanishing from a truncated auxiliary-weight computation.

A uniform rescaling of the eight original coordinates normalizes \(\lambda\) to one. The resulting formal ideal has the weighted model \(I_i(1)\) as its lowest auxiliary-weight equations. There are no additional hidden initial equations: the auxiliary initial ideal contains \(I_i(1)\), and \(S/I_i(1)\) is a three-dimensional domain. Any strict enlargement would lower its dimension, whereas the associated graded ring of this positive-weight filtration has dimension three. Thus

\[
\operatorname{gr}_{\mathrm{aux}}\widehat{\mathcal O}_{Y,p}
=S/I_i(1).
\tag{21}
\]

Finally the full isolated-model calculation below gives

\[
T^1_{Y_i}(l)=0\qquad(l\geq0).
\tag{22}
\]

In particular all strictly positive auxiliary-weight corrections to the model are formally trivial. One can remove them successively by the same tangent-cocycle construction, now ordered by auxiliary weight; flatness in (21) supplies the relation lifts. This is also the equivariant versal-deformation consequence of [Pinkham, Proposition 2.3](https://www.numdam.org/item/AST_1974__20__1_0.pdf#page=18). Positivity of the variable weights makes the auxiliary topology equivalent to the maximal-ideal topology, so the changes converge formally. Hence every actual germ is formally isomorphic to \(Y_i\).

To pass to analytic germs, choose convergent equations for the actual germ and the polynomial equations for \(Y_i\). The formal equivalence supplies a formal ambient coordinate map \(\phi\), with invertible linear part, and an invertible matrix \(U\) of generator changes, satisfying the finite system of analytic equations

\[
F_{\mathrm{actual}}(\phi(x))=U(x)F_{\mathrm{model}}(x).
\tag{23}
\]

[Artin, *On the solutions of analytic equations*, Theorem 1.2](https://mathweb.ucsd.edu/~toal/artin.pdf#page=1), approximates this formal solution to any fixed order by a convergent solution. Preserve the linear part of \(\phi\) and the constant part of \(U\). The convergent solution then remains invertible and gives an analytic isomorphism. This proves the arbitrary-germ assertion in the result; no convergence of the preceding infinite normalization itself is assumed.

## Exact isolated deformation calculation

The complete executable calculation and output are

* [nonnormal-seven-miniversal.m2](nonnormal-seven-miniversal.m2).
* [nonnormal-seven-miniversal-certificate.txt](nonnormal-seven-miniversal-certificate.txt).

The run uses Macaulay2 1.26.06 and VersalDeformations 4.0 over \(\mathbf Q\). The script invokes the unrestricted isolated \(T^1,T^2\) calculations; no selected weight range is substituted for either complete finite-dimensional space. The weights, in the variable order already specified, are

| Model | \(T^1\) dimension and weight | \(T^2\) dimension and weight |
| --- | --- | --- |
| \(Y_3\) | \(5;\ (-3,-1,-3,-1,-2)\) | \(5;\ (-6,-4,-6,-5,-5)\) |
| \(Y_5\) | \(6;\ (-10,-4,-9,-3,-8,-2)\) | \(5;\ (-20,-19,-13,-18,-17)\) |

This proves (22). Extension of scalars to \(\mathbf C\) and analytic localization preserve these finite-length modules.

For each model the certificate prints every entry of the equation row \(F\), the relation matrix \(R\), the obstruction vector \(G\), and its coefficient matrix \(C\). Their sizes are

\[
F:1\times14,\qquad R:14\times35,\qquad C:35\times5.
\]

It checks the exact polynomial identity and the full central relation specialization

\[
(FR)^{\mathsf t}+CG=0,\quad
F|_{t=0}=F_0,\quad
\operatorname{im}(R|_{t=0})=\ker F_0.
\tag{24}
\]

The algorithm terminates polynomially at order five for \(Y_3\) and order eleven for \(Y_5\). More importantly, (24) is verified exactly after summing the complete output, so no finite-order stabilization is being assumed.

In the order \((p,q,r,s,v)\), the resulting obstruction ideal for \(Y_3\) is

\[
I_3^{\mathrm{base}}=(p^2,pq-rs,r^2,pv,rv).
\tag{25}
\]

For \(Y_5\), in the order \((p,q,r,s,v,w)\), it is

\[
I_5^{\mathrm{base}}=
\left(p^2-\frac{v^2w^2}{4},\ pr,\ qr+ps+\frac{svw}{2},\ -r^2+pv+\frac{v^2w}{2},\ -rv\right).
\tag{26}
\]

Its primary quadratic terms are

\[
(p^2,pr,qr+ps,-r^2+pv,-rv).
\tag{27}
\]

For each model the five displayed primary quadrics are linearly independent over \(\mathbf C\). The script verifies that \(C_0\), modulo relation coboundaries and the central ideal, represents the chosen full basis of \(T^2\): its five-by-five obstruction basis-change matrix is the identity. It also independently checks

\[
\bigl(F_0R_2+F_1R_1+F_2R_0\bigr)^{\mathsf t}+C_0G_2=0,
\tag{28}
\]

with subscripts denoting parameter degree. Thus the five primary relations in either case are the actual quadratic obstruction equations on the entire tangent space.

## Analytic completeness and reduced component

Here is an analytic completeness argument that also accommodates the higher terms in (26). Let \(P\) be the convergent power series ring on the five or six parameters, \(\mathfrak n\) its maximal ideal, and \(I\) the corresponding ideal (25) or (26). The complete relation lift (24) gives a flat family over \(P/I\), and its Kodaira–Spencer map is an isomorphism. The flatness criterion and the primary obstruction description used here are [Stevens, §2 and Proposition 2.3, pp. 132–135](https://emis.de/ft/51992#page=4).

An analytic classifying map to a miniversal base has invertible derivative. Lift its coordinate functions and apply the inverse function theorem. After an analytic ambient coordinate change, the miniversal base ideal \(J\) satisfies

\[
J\subseteq I,\qquad J+\mathfrak n^3=I+\mathfrak n^3.
\tag{29}
\]

The second equality follows from the full primary obstruction calculation (28). Each \(I\) is generated by five series with linearly independent quadratic initial forms. Therefore

\[
I\cap\mathfrak n^3=\mathfrak n I:
\]

in an expression \(\sum a_i g_i\) of order at least three, independence of the quadratic initial forms forces every constant coefficient \(a_i(0)\) to vanish. Combining this equality with (29) gives \(I=J+\mathfrak n I\). Nakayama's lemma applied to \(I/J\) proves \(J=I\). This establishes the full analytic bases, including their nilpotents.

For (25), \(I\subseteq(p,r)\), while \(p^2,r^2\in I\), so

\[
\sqrt{I_3^{\mathrm{base}}}=(p,r).
\]

For (26), put \(u=p+vw/2\). The certificate verifies the exact ideal equality

\[
I_5^{\mathrm{base}}=(u^2-wr^2,ur,qr+su,r^2-vu,rv),
\tag{30}
\]

and \(u^3,r^3\in I_5^{\mathrm{base}}\). Every generator is in \((u,r)\), hence

\[
\sqrt{I_5^{\mathrm{base}}}=(u,r).
\]

This proves (1)–(2). In particular no smaller additional smoothing component is hidden over a special resolution parameter. A map from a reduced smoothing disk factors through the reduced base, so the nilpotent structure does not create another Milnor-fiber type.

## Every smoothing has gain one

[Gross, Lemma 5.6 and the proof of Theorem 5.8](https://arxiv.org/pdf/alg-geom/9506022#page=43), deforms the local smooth resolved germ with either nonnormal surface to a smooth resolved germ with a smooth degree-seven del Pezzo surface. The resulting contracted germ admits a compatible smoothing. This supplies a smoothing point of the unique component in (2). It is a deformation of the local resolved neighborhood; no global deformation of the original compact threefold is assumed.

The smooth degree-seven surface has Euler characteristic five, and its compatible Milnor fiber has Euler characteristic one, giving local Euler defect four. These values are recorded in [Rossi, Theorem 5.13 and Remark 5.6](https://arxiv.org/pdf/1001.0457) and in [primitive-transition.md](primitive-transition.md#compatible-smoothing-of-a-singular-high-degree-divisor).

To transfer that defect, choose a fixed outer Milnor neighborhood at the original contracted point and pull it back to the local resolution deformation. Its compact resolved fibers \(W_t\), with boundary, form a proper smooth family. Thus

\[
\chi(W_t)=\chi(W_0)=\chi(E_0).
\]

At a nearby parameter \(t\), remove a smaller neighborhood of the smooth exceptional surface \(E_t\) and call the complement \(R_t\). Its gluing boundary is a closed five-manifold, with Euler characteristic zero. If \(F_t\) is a Milnor fiber of the smooth-surface cone and \(F_0\) the corresponding whole smoothing fiber of the original germ, additivity gives

\[
\begin{aligned}
\chi(E_0)&=\chi(R_t)+\chi(E_t),\\
\chi(F_0)&=\chi(R_t)+\chi(F_t).
\end{aligned}
\]

Subtracting proves

\[
\chi(E_0)-\chi(F_0)=\chi(E_t)-\chi(F_t)=4.
\tag{31}
\]

The fixed outer neighborhood is essential: the exceptional surface itself changes topology in this deformation.

On either reduced base in (2), the smoothing locus is the complement of a proper analytic discriminant. After shrinking it is nonempty and connected, since the base is a smooth irreducible complex germ. Over it a sufficiently small Milnor representative gives a proper smooth family with boundary. Ehresmann's theorem therefore makes the Milnor-fiber Euler characteristic constant on this whole smoothing locus. Consequently (31) holds for every smoothing disk, including disks that meet the discriminant with higher order.

The exceptional Euler characteristics are

\[
\chi(E_3)=4,\qquad\chi(E_5)=3,
\]

so all Milnor fibers have respectively

\[
\chi(F_3)=0,\qquad\chi(F_5)=-1.
\tag{32}
\]

For an actual primitive type-II projective transition, the accepted surgery formula is

\[
2\bigl(1+h^{2,1}(Z)-h^{2,1}(X)\bigr)=\chi(E)-\chi(F).
\]

Equations (31)–(32) give (3). In type \(\mathbf F_5\), the previously computed integral homology-sphere boundary further gives \(H_1(F,\mathbf Z)=H_2(F,\mathbf Z)=0\) and \(H_3(F,\mathbf Z)=\mathbf Z^2\). In type \(\mathbf F_3\), the rational possibilities are \((b_2(F),b_3(F))=(0,1)\) or \((1,2)\); distinguishing them is unnecessary for the gain statement. In particular \(b_3(F)>0\) in both types, and the two proposed zero-gain fillings from the earlier component note cannot occur as smoothing fibers of these actual germs.

## Scope of certificate

The script checks the cone parametrizations, the full bigraded cone tangent module and its conductor annihilators, exact flatness of both cubic families, the ordinary blowup charts, complete isolated tangent and obstruction spaces, all central relation lifts, polynomial obstruction identities, and the radicals used above. Its final output is `ALL NONNORMAL MODEL, TANGENT MODULE, AND MINIVERSAL ASSERTIONS PASSED`.

The new mathematical steps beyond those exact identities are the ordinary-filtered normal-form argument, Artin approximation to analytic equivalence, the Nakayama argument identifying the complete analytic bases, and the fixed outer-neighborhood Euler comparison. These are stated and proved here for review. The proof addresses both nonnormal degree-seven types and all their actual primitive smoothing components; it leaves the global boundedness and reachability problem open.
