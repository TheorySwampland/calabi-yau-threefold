# Trace selection through the tangent curve

Status: new consequences of the actual ideal Fourier–Mukai kernel and its nodal Hessian. The trace is not proved Frobenius. Instead, the construction supplies an explicit tangent-curve fibration, a canonical embedding obstruction, and, for reduced exceptional scheme, a global degree-two alternative. The deductions await independent mathematical review.

## Setting and result

Use the [common-point source constraint](general-common-point-source-constraint.md). Thus \(X,Y\) are smooth projective strict Calabi–Yau threefolds, and a flat family \(f:\mathcal Z\to Y\) of connected reduced nodal curves, with smooth general member, defines an equivalence

\[
\Phi=\Phi_{I_{\mathcal Z}}:D^b(Y)\longrightarrow D^b(X).
\tag{1}
\]

A point \(x\in X\) belongs to every curve. Write \(q:\mathcal Z\to X\), let \(s:Y\to\mathcal Z\) be the constant section, and put

\[
N=s^*N_{\mathcal Z/(X\times Y)},\qquad
E=N^\vee,\qquad L=\det N.
\tag{2}
\]

Assume that the full rank-one degeneracy scheme \(B\) of the gradient \(E\to T_x^*X\otimes\mathcal O_Y\) has codimension two. The preceding note proves

\[
\begin{gathered}
0\longrightarrow E\longrightarrow\mathcal O_Y^3
\longrightarrow I_BL\longrightarrow0,\qquad
H^*(E)=(0,0,\mathbf C,\mathbf C^3),\\
H^*(N)=(\mathbf C^3,\mathbf C,0,0),\qquad
L|_B\simeq\mathcal O_B,\qquad H^1(\mathcal O_B)=0,\\
b:=h^0(\mathcal O_B),\qquad
L^3=2b,\qquad h^0(L)=b+2,\qquad |2L|\text{ is free}.
\end{gathered}
\tag{3}
\]

Both \(N\) and \(L\) are spherical, and \(L\) is nef and big. Set \(A=H^0(\mathcal O_B)\). The image of restriction is

\[
\operatorname{im}\bigl(H^0(L)\to A\bigr)=\ker\ell
\tag{4}
\]

for a nonzero functional \(\ell\in A^*\). The [polarization argument](general-common-point-polarization-bound.md) proves that \(b>9\) forces \(\ell\) to be a scalar residue evaluation on one connected component of \(B\).

The new result has three parts.

* The blowup \(\Gamma=\operatorname{Bl}_B Y\) resolves the tangent-direction map to a morphism \(\tau:\Gamma\to\mathbf P(T_xX)\simeq\mathbf P^2\) with connected fibers. Its derived direct image is explicitly determined.
* If \(\ell\) is a residue evaluation, the canonical bundle of the geometric generic tangent fiber is not very ample. If that fiber is numerically three-connected, it is honestly hyperelliptic.
* If \(B\) is reduced, then \(\Gamma\) is canonical, the generic tangent fiber is smooth and connected, and for \(b\ge2\) the rational map \(|L|\) has generic degree two. The associated involution acts regularly on the canonical ample model of \(L\).

There is also an independent constraint on the actual source pushforward, and a smooth genus-\(b+1\) family on the punctured source that specializes to the tangent family after blowing up \(x\).

## The actual source pushforward

Set

\[
P=\Phi(N),\qquad Q=\Phi(L),\qquad S=q_*f^*L.
\tag{5}
\]

The preceding source calculation gives

\[
Q\longrightarrow P[2]\longrightarrow\mathcal O_x[-1]\longrightarrow Q[1],
\tag{6}
\]

and, near \(x\), \(Q\) is the rank-two second syzygy of \(\mathcal O_x\).

There is information here that does not follow merely from the point object's Ext dimensions. Both \(P\) and \(Q\) are direct images of sheaves under the projection \(X\times Y\to X\), so they have cohomology only in degrees zero through three. Combining this with (6) and the local sheaf form of \(Q\) gives

\[
\begin{gathered}
\mathcal H^0(P)=\mathcal H^1(P)=0,\qquad
\mathcal H^i(Q)=0\quad(i\ne0,1),\\
0\longrightarrow\mathcal H^1(Q)
\longrightarrow\mathcal H^3(P)
\longrightarrow\mathcal O_x\longrightarrow0.
\end{gathered}
\tag{7}
\]

Apply the ideal sequence to \(f^*L\), and use \(H^{>0}(Y,L)=0\). It follows that

\[
\boxed{\quad
R^iq_*f^*L=0\quad(i>0),\qquad
0\longrightarrow R\longrightarrow
H^0(L)\otimes\mathcal O_X\longrightarrow S
\longrightarrow T\longrightarrow0,
\quad}
\tag{8}
\]

where \(R=\mathcal H^0(Q)\) and \(T=\mathcal H^1(Q)\). Applying the same argument to \(N\), using (3) and (7), gives

\[
\boxed{\quad q_*f^*N\simeq\mathcal O_X^3.\quad}
\tag{9}
\]

The total space \(\mathcal Z\) is integral, and \(q\) is dominant: otherwise the inverse images of two source points outside its image would coincide, contrary to full faithfulness. Therefore \(S\) is torsion free. The kernel \(R\) in (8) is a rank-two reflexive sheaf, by the depth lemma. The sheaf \(T\) vanishes near \(x\), and away from \(x\) it is \(R^2q_*f^*N\). Hence its support is contained in the locus where \(q\)-fibers have dimension at least two. That locus has dimension at most one.

The local module \(S\) is particularly rigid:

\[
\boxed{\qquad
S_x\simeq\mathfrak m_x\oplus\mathcal O_{X,x}^{\,b-1}.
\qquad}
\tag{10}
\]

Here is the calculation. Ordinary restriction of \(f^*L\) to \(q^{-1}(x)=Y\) identifies the composite

\[
H^0(L)\longrightarrow S\otimes k(x)\longrightarrow H^0(Y,L)
\]

with the identity. Since \(T_x=0\), the first map is onto, hence is an isomorphism. Thus the inclusion \(R_x\to\mathcal O_{X,x}^{b+2}\) has zero fiber map. Since \(R_x\) is the second syzygy of \(k(x)\), a minimal resolution of \(S_x\) has ranks

\[
0\longrightarrow\mathcal O_{X,x}
\longrightarrow\mathcal O_{X,x}^3
\longrightarrow\mathcal O_{X,x}^{b+2}
\longrightarrow S_x\longrightarrow0.
\tag{11}
\]

The first differential consists of a regular system of parameters. The second factors through the corresponding Koszul cross-product matrix. Its coefficient matrix has rank three at \(x\): the first-order Koszul differential in source direction \(v\) is the gradient section \(n_v\in H^0(N)\); the next first-order map is

\[
(v,w)\longmapsto n_v\wedge n_w\in H^0(L).
\tag{12}
\]

These three wedge sections are exactly the independent minors spanning \(H^0(I_BL)\). Row operations therefore reduce (11) to the Koszul resolution of \(\mathfrak m_x\), plus \(b-1\) free summands. This proves (10).

No global sheaf assertion for \(Q\) is made: the possible \(T\) in (8), supported on a curve away from \(x\), remains.

## The tangent graph and its direct image

Let

\[
\beta:\Gamma=\operatorname{Bl}_B Y\longrightarrow Y,\qquad
F=\text{the exceptional Cartier divisor},\qquad
M=\beta^*L(-F).
\tag{13}
\]

The three minors generate \(M\), giving \(\tau:\Gamma\to\mathbf P^2\). More intrinsically, \(\Gamma\subset Y\times\mathbf P(T_xX)\) is the zero scheme of the universal section of \(N\boxtimes\mathcal O(1)\).

Indeed, outside \(B\) the gradient has a unique tangent direction. Over \(B\) it has a projective line of tangent directions. Its zero scheme has the expected codimension two and no extra component; it is the graph closure. Locally \(B\) is a complete intersection, so \(I_B\) is of linear type and this graph is \(\operatorname{Bl}_B Y\). In particular \(\Gamma\) is integral and Gorenstein, though it need not be normal.

The Koszul resolution is

\[
0\longrightarrow L^{-1}\boxtimes\mathcal O(-2)
\longrightarrow E\boxtimes\mathcal O(-1)
\longrightarrow\mathcal O_{Y\times\mathbf P^2}
\longrightarrow\mathcal O_\Gamma\longrightarrow0.
\tag{14}
\]

For clarity, the symmetric-power form of the same resolution also gives

\[
H^0(Y,I_B^nL^n)=
\operatorname{Sym}^n H^0(Y,I_BL)
=\operatorname{Sym}^n\mathbf C^3
\quad(n\ge0).
\tag{15}
\]

In particular there is no homogeneous relation among the three minors, so the tangent map is dominant.

Push (14) to \(\mathbf P^2\). Apart from \(H^0(\mathcal O_Y)\), its nonzero terms are \(H^2(E)=\mathbf C\) and the \(H^3\)-row

\[
(b+2)\mathcal O(-2)\longrightarrow
3\mathcal O(-1)\longrightarrow\mathcal O.
\tag{16}
\]

The first map uses the three independent minors. Thus this row is the standard three-variable Koszul complex, with \(b-1\) extra zero summands at its first term. Its only cohomology is

\[
\mathcal O(-3)\oplus\mathcal O(-2)^{b-1}
\]

in total degree one. The additional \(H^2(E)\)-term contributes \(\mathcal O(-1)\) in the same degree. The extension splits because \(H^1(\mathbf P^2,\mathcal O(k))=0\) for every integer \(k\). Consequently

\[
\boxed{\begin{aligned}
\tau_*\mathcal O_\Gamma&=\mathcal O_{\mathbf P^2},\\
R^1\tau_*\mathcal O_\Gamma
&=\mathcal O(-1)\oplus\mathcal O(-2)^{b-1}\oplus\mathcal O(-3),\\
R^i\tau_*\mathcal O_\Gamma&=0\quad(i\ge2).
\end{aligned}}
\tag{17}
\]

The derived object itself splits as \(\mathcal O\oplus(R^1\tau_*\mathcal O_\Gamma)[-1]\), since the relevant \(\operatorname{Ext}^2\) also vanishes. The first equality proves connectedness of the fibers in the Stein factorization.

Adjunction gives

\[
K_\Gamma=F=\beta^*L-\tau^*\mathcal O(1),\qquad
\omega_{\Gamma/\mathbf P^2}=\beta^*L\otimes\tau^*\mathcal O(2).
\tag{18}
\]

Relative duality, valid for this proper local complete intersection morphism, now yields

\[
\boxed{\begin{aligned}
\tau_*\beta^*L
&=\mathcal O(1)\oplus\mathcal O^{b-1}\oplus\mathcal O(-1),\\
R^1\tau_*\beta^*L&=\mathcal O(-2),\\
R^i\tau_*\beta^*L&=0\quad(i\ge2).
\end{aligned}}
\tag{19}
\]

No flatness of all special fibers is needed for (17)–(19). Over the generic point, the fiber \(C\) is a connected Gorenstein curve with

\[
p_a(C)=b+1,\qquad
\omega_C=\beta^*L|_C,\qquad
\deg\omega_C=2b.
\tag{20}
\]

If \(\Gamma\) is not normal, smoothness or geometric integrality of \(C\) must not be assumed.

## The Hessian and exceptional algebra

On the full \(B\), retain the gradient kernel \(K\), image \(J\), and cokernel \(Q_B\). The preceding computation identifies

\[
J=\omega_B,\qquad K=\omega_B^{-1},\qquad
N_{B/Y}=K^\vee\otimes Q_B.
\]

The nondegenerate node Hessian identifies \(N_{B/Y}\) with the annihilator of \(J\subset T_x^*X\otimes\mathcal O_B\). It follows that the exceptional divisor has the incidence presentation

\[
F\subset B\times\mathbf P(T_xX),\qquad
0\longrightarrow\omega_B\boxtimes\mathcal O(-1)
\longrightarrow\mathcal O_{B\times\mathbf P^2}
\longrightarrow\mathcal O_F\longrightarrow0.
\tag{21}
\]

Put \(\mathcal D=\tau_*\mathcal O_F\). Serre duality on the full Gorenstein curve \(B\) gives

\[
\boxed{\qquad
0\longrightarrow A\otimes\mathcal O
\longrightarrow\mathcal D
\longrightarrow A^*\otimes\mathcal O(-1)
\longrightarrow0,\qquad
R^{>0}\tau_*\mathcal O_F=0.
\qquad}
\tag{22}
\]

This extension splits as an \(\mathcal O_{\mathbf P^2}\)-module, but an \(A\)-linear splitting is not assumed. The submodule \(A\otimes\mathcal O\) is a subalgebra, and the quotient has its usual dual \(A\)-module structure.

The restriction to a generic tangent fiber gives an effective Cartier divisor

\[
D=F\cap C,\qquad
\operatorname{length}(D)=2b.
\tag{23}
\]

For \(B=\coprod B_i\), write \(A_i=H^0(\mathcal O_{B_i})\) and \(b_i=\dim A_i\). The corresponding \(D_i\) has length \(2b_i\), including its scheme structure.

There is a further global consequence of the Hessian. On each connected full \(B_i\), its binary quadratic form splits into two isotropic line bundles. To see this, compare the quadratic identification with the rank-two alternating identification. The resulting traceless endomorphism has invertible discriminant in the local Artin algebra \(A_i\); that unit has a square root over \(\mathbf C\). Its two idempotent eigenspaces split \(Q_B\). Consequently

\[
\boxed{\quad
N_{B/Y}|_{B_i}=M_1^{-1}\oplus M_2^{-1},\qquad
M_1M_2=\omega_{B_i}^{-1},\qquad
M_1,M_2\text{ globally generated}.
\quad}
\tag{24}
\]

This does not itself make \(A_i\) Gorenstein or make \(\ell\) Frobenius.

## Trace concentration obstructs a canonical embedding

The exact sequence

\[
0\longrightarrow M\longrightarrow\beta^*L
\longrightarrow\mathcal O_F\longrightarrow0
\tag{25}
\]

and (17)–(19) describe the complete canonical restriction map on \(C\), not only the subsystem coming from global sections of \(L\).

The \(\mathcal O(1)\)-summand in (19) is the kernel of restriction to \(F\). The remaining image is a rank-\(b\) bundle

\[
\mathcal U=\mathcal O^{b-1}\oplus\mathcal O(-1)
\ \hookrightarrow\ \mathcal D.
\tag{26}
\]

Its intersection with \(A\otimes\mathcal O\) is \((\ker\ell)\otimes\mathcal O\). The projection of its last summand to \(A^*\otimes\mathcal O(-1)\) is the line spanned by \(\ell\). One way to verify the last assertion is to dualize (25): the residue pairing on \(D\) makes the canonical restriction image self-annihilating, while \(A\subset\mathcal D\) is self-annihilating and \(\mathcal D/A=A^*(-1)\). The annihilator of \(\ker\ell\) in this quotient is precisely \(\mathbf C\ell\).

Thus, over the function field of \(\mathbf P^2\), and after an algebraic closure if desired, the image of

\[
H^0(C,\omega_C)\longrightarrow H^0(D,\omega_C|_D)
\]

has the form

\[
\ker\ell+\mathbf K\,t,
\qquad t\bmod A=\ell,
\tag{27}
\]

using the trivialization of \(\beta^*L|_F\). The one-dimensional kernel is the differential cutting out the canonical divisor \(D\).

Now suppose that \(\ell\) is a scalar residue evaluation on \(A_i\). Its restriction to \(A_i\) has kernel the maximal ideal \(\mathfrak n_i\). On the factor \(D_i\), equation (27) is

\[
\mathfrak n_i+\mathbf K\,t_i.
\tag{28}
\]

Assume, for contradiction, that \(\omega_C\) is very ample. It is then generated at every point of \(D_i\). All elements of \(\mathfrak n_i\) are nilpotent in \(\mathcal O(D_i)\), so \(t_i\) must be a unit there.

Multiplication by \(t_i\) preserves \(\mathfrak n_i\). Indeed, its image in the quotient \(A_i^*\) is \(a\ell=0\) for \(a\in\mathfrak n_i\); hence \(at_i\in A_i\), and it is nilpotent, so lies in \(\mathfrak n_i\). Since \(t_i\) is a unit, this finite-dimensional injective map is an automorphism. Therefore

\[
\mathfrak n_i/t_i=\mathfrak n_i.
\tag{29}
\]

On the canonical affine chart given by \(t_i\), all coordinate ratios on \(D_i\) thus lie in the subalgebra \(A_i\). The canonical map of \(D_i\) factors through a scheme of length \(b_i\), whereas \(D_i\) has length \(2b_i\). It cannot be a closed immersion. This contradiction proves

\[
\boxed{\quad
\ell\text{ concentrated at one residue}
\ \Longrightarrow\
\omega_C\text{ is not very ample}.
\quad}
\tag{30}
\]

The argument uses the full algebra and remains valid with nilpotents. It does not replace \(B_i\) by its reduction or incorrectly assert that all sections vanish on the full \(B_i\).

For a numerically three-connected Gorenstein curve, failure of canonical very ampleness implies the existence of a finite degree-two map to \(\mathbf P^1\); see [Catanese–Franciosi–Hulek–Reid, *Embeddings of curves and surfaces*, Theorem 3.6 and Remark 3.8](https://people.dm.unipi.it/franciosi/lavori/embeddings.pdf#page=10). Consequently (30) gives the alternative

\[
\boxed{\quad
C\text{ is honestly hyperelliptic, or }
C\text{ is not numerically three-connected}.
\quad}
\tag{31}
\]

In particular, it is hyperelliptic whenever the geometric generic tangent fiber is integral. The general nonreduced case still requires attention to this condition.

## The reduced exceptional case

Suppose \(B\) is reduced. Each connected component has arithmetic genus zero. The normalization genus formula forces every component to be rational, every local delta invariant to have its minimal value for its number of branches, and the incidence graph to be a tree. Such minimal singularities are seminormal. A seminormal curve singularity with \(r\) branches has Cohen–Macaulay type \(r-1\), so the Gorenstein condition permits only ordinary nodes. Finally, global generation of \(\omega_B^{-1}\) gives nonnegative degree on each component, hence every vertex has valence at most two. Thus each connected \(B_i\) is a chain of smooth rational curves.

The blowup \(\Gamma\) is smooth over the smooth locus of \(B\). At a node, analytic coordinates give \(B=(z,uv)\). Its only singular blowup chart is

\[
uv=sz,
\tag{32}
\]

an ordinary threefold node. Therefore \(\Gamma\) is Gorenstein canonical, with only finitely many singular points. Its generic tangent fiber is smooth and geometrically connected. Equation (30) therefore makes that fiber hyperelliptic.

For \(b\ge2\), this also determines the generic degree of the global rational map \(|L|\). On \(C\), the global sections of \(L\) span a \(b\)-dimensional hyperplane in \(H^0(\omega_C)\): equation (19) omits exactly the \(\mathcal O(-1)\)-summand. Trace concentration gives a basepoint of this subsystem on \(D_i\). On a hyperelliptic curve, a canonical subsystem with this dimension and a basepoint fixes one hyperelliptic degree-two fiber. It is therefore the pullback of the complete degree-\((b-1)\) series on \(\mathbf P^1\). Its generic degree is two.

The ratios of the three minor sections recover \(\tau\). Hence equality under the global \(|L|\)-map already forces equality of the tangent direction, and the fiberwise degree calculation gives

\[
\boxed{\quad
B\text{ reduced},\ \ell\text{ concentrated},\ b\ge2
\ \Longrightarrow\
\deg\bigl(\varphi_{|L|}\bigr)=2.
\quad}
\tag{33}
\]

The hyperelliptic involution is birational over \(\mathbf P^2\). It acts on the entire section ring of \(L\). Indeed, by (18),

\[
\beta^*L=K_\Gamma+\tau^*\mathcal O(1),
\]

and birational invariance of pluricanonical forms on canonical varieties, applied on a common resolution and with the fixed pullback twist, identifies every space \(H^0(\Gamma,nK_\Gamma+\tau^*\mathcal O(n))\). Thus the involution descends to a regular involution on

\[
W=\operatorname{Proj}\bigoplus_{n\ge0}H^0(Y,L^n).
\tag{34}
\]

This does not yet make the descended polarization on the quotient Cartier. At a singular fixed point an index-two obstruction can remain. The generic degree-two statement alone does not remove it.

## Nearby source curve and canonical jump

The actual kernel also determines nearby incidence curves on \(Y\). On the flat locus of \(q\), write \(D_z=q^{-1}(z)\subset Y\). The perfect restriction of \(I_{\mathcal Z}\) deforms its restriction at \(x\), whose class is \([E]-[L^{-1}]\). Therefore, in numerical K-theory and cohomology,

\[
[I_{D_z}]=[E]-[L^{-1}],\qquad
[D_z]=c_1(L)^2-[B],\qquad
\chi(\mathcal O_{D_z})=-b.
\tag{35}
\]

An equality in integral \(K_0(Y)\) is not required or asserted. Equation (35) gives

\[
L\cdot D_z=2b.
\tag{36}
\]

General \(D_z\) is smooth. The singular locus of the nodal total space \(\mathcal Z\) has dimension at most two, so its image can first be removed from \(X\); generic smoothness then applies to \(q\).

Connectedness follows from the tangent construction. Blow up \(\mathcal Z\) along the section \(x\times Y\), equivalently along \(q^{-1}\mathfrak m_x\), and map the result to \(\operatorname{Bl}_xX\). In the nodal local form with section,

\[
UV+aV+b'U=0,
\]

the section ideal is \((U,V)\), and \((a,b')\) defines the full \(B\). The blowup chart \(V=Ut\) is

\[
Ut+at+b'=0.
\tag{37}
\]

Its exceptional divisor is exactly the corresponding chart of \(\Gamma=\operatorname{Bl}_B Y\), with tangent map \(\tau\). Over the generic point of the exceptional \(\mathbf P^2\subset\operatorname{Bl}_xX\), this gives a proper flat family over a discrete valuation ring: the total space is integral, and its special fiber is \(C\). Since \(h^0(\mathcal O_C)=1\), semicontinuity forces the generic \(D_z\) to be connected. Thus

\[
\boxed{\quad
D_z\text{ is generally a smooth connected curve of genus }b+1.
\quad}
\tag{38}
\]

Finally, (8) and cohomology and base change on this smooth curve locus give

\[
h^1(D_z,L|_{D_z})=0,\qquad
h^0(D_z,L|_{D_z})=b,\qquad
\deg L|_{D_z}=2b=2g(D_z)-2.
\tag{39}
\]

In contrast, on the tangent boundary,

\[
L|_C=\omega_C,\qquad h^0(C,L|_C)=b+1,\qquad h^1(C,L|_C)=1.
\tag{40}
\]

This is an explicit canonical cohomology jump produced by the fixed source and the ideal kernel.

## Remaining obstruction

The argument does not prove that \(A\to A^*\), \(a\mapsto a\ell\), is an isomorphism. Gorensteinness of the curve \(B\) does not imply Gorensteinness of its global-function algebra \(A\). For example, in the local exceptional geometry of a double thickening of a \((-1,-1)\)-curve in one normal direction, \(\mathcal O_B=\mathcal O_{\mathbf P^1}\oplus\mathcal O_{\mathbf P^1}(1)\), so \(A=\mathbf C\oplus\mathbf C^2\) with square-zero radical, even though \(B\) is a local complete intersection and \(H^1(\mathcal O_B)=0\). This is not an actual Fourier–Mukai example; it explains why a Frobenius proof needs additional kernel information.

What is now available is stronger than the previous cohomological gap. The actual kernel fixes the local source module (10), the entire tangent direct image (17)–(19), the exceptional algebra (22), and the canonical obstruction (30). In the reduced sector, the large-volume alternative is a degree-two map with a regular involution on the canonical ample model. A quotient polarization argument must still handle its possible index-two singular point. For arbitrary nonreduced \(B\), the geometric connectivity of the canonical series and the possible failure of numerical three-connectedness remain additional issues. No unconditional bound on \(b\) is asserted.
