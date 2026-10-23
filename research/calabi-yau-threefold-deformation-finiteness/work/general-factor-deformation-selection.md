# The determinant of factor deformation

Date: 2026-10-23. Status: a new structure theorem for excess deformation of a volume-carrying stable family, an explicit determinant criterion for equivalence-producing descent, and a local categorical obstruction to removing the excess by HN rigidity alone. The unrestricted deformation-finiteness problem remains unresolved. The new deductions await independent review.

Subsequent update: [global fixed-tail descent](general-global-factor-determinant.md) proves everywhere extension rigidity and injectivity for a global common-heart two-stable-factor HN family. A generically line-like normalized inverse tail forces an actual inverse line-bundle spherical twist, using effective determinants of opposite signs. For a spherical fixed tail, Picard rank one and numerical stability also exclude a rank-one residual bundle. Higher-rank residual bundles and the other global HN cases remain.

The [factor reconstruction theorem](general-partner-factor-reconstruction.md) left a divisorial excess-self-Ext locus as one obstruction. Such excess is now represented by a single self-dual torsion sheaf, and its determinant is effective. A nonpositive determinant degree removes it. For a fixed tail of an equivalence kernel, the determinant can be computed from one inverse-image object. A two-vertex three-Calabi–Yau category shows that a nonzero volume form, unique HN gluing and point-like middle objects do not by themselves eliminate divisorial excess.

## The excess sheaf

Let \(X,Y\) be smooth connected projective threefolds with trivial canonical bundles. Let \(A\in\operatorname{Perf}(X\times Y)\) have stable fibers \(A_y\) for one Bridgeland stability condition on \(D^b(X)\), and suppose its induced three-form
\[
\theta_A(\omega_X)\in H^0(Y,\Omega_Y^3)
\]
is nonzero. No injectivity of the family is needed in this section. Put
\[
\mathcal C_A=Rp_*R\mathcal Hom(A,A),
\qquad
\lambda_A=\det\mathcal C_A,
\qquad p:X\times Y\longrightarrow Y.
\tag{1}
\]
The three-form is nowhere zero because \(K_Y\simeq\mathcal O_Y\).

**Theorem.** There is an orthogonal decomposition in \(\operatorname{Perf}(Y)\)
\[
\mathcal C_A\simeq
\bigoplus_{i=0}^3\bigwedge\nolimits^iT_Y[-i]
\ \oplus\ \mathcal N_A,
\qquad
\mathcal N_A\simeq\mathcal N_A^\vee[-3],
\tag{2}
\]
where \(\mathcal N_A\) has Tor amplitude contained in \([1,2]\). If the generic self-Ext dimension is three, then
\[
\mathcal N_A\simeq\mathcal T_A[-2],
\qquad
\mathcal T_A\simeq\mathcal Ext^1_Y(\mathcal T_A,\mathcal O_Y),
\tag{3}
\]
where \(\mathcal T_A\) is either zero or a Cohen–Macaulay torsion sheaf of pure codimension one. Its divisor cycle, including generic lengths, satisfies
\[
\boxed{\quad
\lambda_A\simeq\mathcal O_Y(D_A),\qquad
D_A=\sum_D\operatorname{length}_{\mathcal O_{Y,\eta_D}}
(\mathcal T_{A,\eta_D})\,D\ge0.
\quad}
\tag{4}
\]
The excess locus \(\{y:\operatorname{ext}^1(A_y,A_y)>3\}\) is exactly \(\operatorname{Supp}\mathcal T_A\). In particular, an excess locus confined to codimension at least two is empty, even before any pairwise-orthogonality argument.

### The Atiyah summand

Relative Serre duality gives a perfect pairing
\[
b:\mathcal C_A\otimes\mathcal C_A\longrightarrow\mathcal O_Y[-3].
\tag{5}
\]
The base-direction Atiyah class supplies \(\alpha_1:T_Y[-1]\to\mathcal C_A\). Its alternating products, together with the identity in degree zero, give a morphism
\[
\alpha:\mathcal P:=\bigoplus_{i=0}^3\bigwedge\nolimits^iT_Y[-i]
\longrightarrow\mathcal C_A.
\tag{6}
\]
The trace of its degree-three product is the induced volume form. These are the relative Atiyah and trace constructions used in [the three-form argument](general-partner-mass-selection.md#a-factor-must-retain-three-dimensional-variation); the sheaf construction appears in [Bottacin, *Atiyah Classes and Closed Forms on Moduli Spaces of Sheaves*, §§2–3](https://www.numdam.org/item/RSMUP_2009__121__165_0/).

Consider the induced pairing morphism
\[
q=\alpha^\vee[-3]\,b\,\alpha:
\mathcal P\longrightarrow\mathcal P^\vee[-3].
\tag{7}
\]
Its component from the \(i\)-th summand to the dual of the \(j\)-th summand lies in
\[
\operatorname{Ext}^{i+j-3}_Y
\left(\bigwedge\nolimits^iT_Y,
\left(\bigwedge\nolimits^jT_Y\right)^\vee\right).
\]
It vanishes when \(i+j<3\). When \(i+j=3\), cyclicity of the trace identifies it with exterior multiplication followed by the nowhere zero form \(\theta_A(\omega_X)\). In particular these anti-diagonal components are isomorphisms. For the \((1,2)\) term, the alternating triple trace is precisely the trace pairing of one Atiyah class with the alternating product of two; no commutativity of the entire Ext algebra is required.

Reindexing the target summands makes (7) triangular with invertible diagonal. The remaining entries strictly lower the summand index, so their normalized sum is nilpotent and (7) is invertible. Thus global higher-Ext entries in the pairing matrix do not obstruct splitting. The map
\[
q^{-1}\alpha^\vee[-3]b:\mathcal C_A\longrightarrow\mathcal P
\]
is a left inverse to (6). Taking the orthogonal complement gives (2), including its self-duality.

At a fiber, stability gives self-Ext only in degrees zero through three, with the outer dimensions equal to one. The pairing just constructed embeds a three-dimensional degree-one subspace and its dual in degree two. The remaining fiber groups of \(\mathcal N_A\) therefore occur only in degrees one and two and have equal dimensions. This proves its Tor-amplitude assertion and
\[
\dim H^1(\mathcal N_A\otimes^L k(y))
=\dim H^2(\mathcal N_A\otimes^L k(y))
=\operatorname{ext}^1(A_y,A_y)-3.
\tag{8}
\]

### From a complex to a divisor

Assume now that the generic self-Ext dimension is three. Locally \(\mathcal N_A\) is a two-term vector-bundle complex in degrees one and two. It is generically acyclic, so the bundles have equal rank and its differential is generically invertible. On the integral smooth base that differential is injective as a sheaf map. Consequently \(H^1(\mathcal N_A)=0\) and \(\mathcal N_A=\mathcal T_A[-2]\), with \(\mathcal T_A\) having a locally free resolution of length one.

The Auslander–Buchsbaum formula makes this torsion sheaf Cohen–Macaulay of pure codimension one. Its derived dual has only \(\mathcal Ext^1\), and the self-duality in (2) becomes (3). The determinant of \(\mathcal P\) is trivial: the determinant exponents of its exterior powers cancel. Hence \(\lambda_A=\det\mathcal T_A\), which is the effective divisor line in (4). Derived Nakayama and (8) identify its support with the full excess locus.

There is additional geometric content in (3). If \(\mathcal T_A=i_*L\) for a line bundle on a smooth Cartier divisor \(i:D\hookrightarrow Y\), then
\[
\mathcal Ext^1_Y(i_*L,\mathcal O_Y)
\simeq i_*(L^{-1}\otimes\mathcal O_D(D)),
\qquad
L^{\otimes2}\simeq\mathcal O_D(D)\simeq K_D.
\tag{9}
\]
Thus in this case the transverse excess carries a square root of the canonical bundle of the divisor. Equation (9) is not asserted when the torsion sheaf has higher rank or nonreduced support.

## A numerical reconstruction criterion

Assume additionally \(H^1(Y,\mathcal O_Y)=0\), that the fibers have one common phase, and that the family satisfies either injectivity hypothesis of [the reconstruction theorem](general-partner-factor-reconstruction.md#reconstruction-theorem). Suppose its generic self-Ext dimension is three.

**Corollary.** If an ample divisor \(H\) on \(Y\) satisfies
\[
c_1(\lambda_A)\cdot H^2\le0,
\tag{10}
\]
then \(\Phi_A:D^b(Y)\to D^b(X)\) is an equivalence.

Indeed, a nonzero effective divisor has strictly positive intersection with \(H^2\). Equations (4) and (10) force \(D_A=0\), hence \(\mathcal T_A=0\). The preceding reconstruction theorem now applies with no excess locus. In particular, numerical triviality of \(\lambda_A\) suffices. At an optimized point-image mass minimum, a proper HN factor meeting these hypotheses produces the strict descent already established there.

The determinant degree in (10) can be computed from the kernel. Write \(r=\operatorname{rk}(A)\) and \(a_i=\operatorname{ch}_i(A)\). Relative Grothendieck–Riemann–Roch gives
\[
c_1(\lambda_A)=p_*\left[
2r a_4-2a_1a_3+a_2^2
+\frac{p_X^*c_2(X)}{12}\left(2r a_2-a_1^2\right)
\right]\in\operatorname{CH}^1(Y)_{\mathbf Q}.
\tag{11}
\]
Here the expression inside brackets has codimension four on \(X\times Y\). It follows by expanding \(\operatorname{ch}(A^\vee)\operatorname{ch}(A)\operatorname{td}(X)\); the odd Chern characters of the endomorphism class vanish and \(c_1(X)=0\).

This numerical condition is additional. The nonzero \(H^3(X)\otimes H^3(Y)\) component responsible for the volume form does not itself control (11). For strict Calabi–Yau threefolds its possible product with \(a_1\) has a degree-five cohomology factor, which vanishes. Thus the determinant selector requires algebraic Chern data beyond the volume correspondence.

## A fixed tail makes the determinant explicit

Let \(P\) be an equivalence kernel from \(Y\) to \(X\), and suppose there is a global triangle
\[
A\longrightarrow P\longrightarrow B\boxtimes M,
\tag{12}
\]
where \(B\in D^b(X)\) is fixed and \(M\in\operatorname{Pic}(Y)\). Put
\[
Q=\Phi_P^{-1}(B),\qquad r_Q=\operatorname{rk}(Q).
\]
The rank and determinant are those of a perfect complex and may have either sign in their numerical formulas.

**Proposition.** The relative endomorphism determinant of the first term satisfies
\[
\boxed{\qquad
\lambda_A\simeq
\left(\det Q\otimes M^{\otimes r_Q}\right)^{\otimes2}.
\qquad}
\tag{13}
\]

For perfect families \(U,V\), abbreviate \(\lambda_{U,V}=\det Rp_*R\mathcal Hom(U,V)\). In \(K_0(X\times Y)\), (12) gives \([P]=[A]+[B\boxtimes M]\). Bilinearity of the endomorphism class and multiplicativity of determinant yield
\[
\lambda_P=
\lambda_A\otimes\lambda_{B\boxtimes M}
\otimes\lambda_{A,B\boxtimes M}
\otimes\lambda_{B\boxtimes M,A}.
\]
The fixed-family determinant is trivial, and relative Serre duality identifies the two cross determinants. The equivalence point family has \(\lambda_P\simeq\mathcal O_Y\). Moreover, replacing \(A\) by \(P\) in one cross term changes it only by the trivial fixed-family determinant. Therefore
\[
\lambda_A\simeq\lambda_{P,B\boxtimes M}^{-2}.
\tag{14}
\]
Transport by \(\Phi_P^{-1}\) identifies the underlying relative Hom complex with \(Q[-3]\otimes M\). This is relative duality for the diagonal point family, using \(K_Y\simeq\mathcal O_Y\). Its determinant is \((\det Q)^{-1}\otimes M^{-r_Q}\), proving (13).

When \(A\) satisfies the excess-sheaf theorem, (13) gives the effective divisor identity
\[
\mathcal O_Y(D_A)\simeq
\left(\det Q\otimes M^{r_Q}\right)^2.
\tag{15}
\]
In particular, a nonempty excess cycle has an even divisor class. Under the reconstruction injectivity hypothesis, the explicit inequality
\[
\left(c_1(Q)+r_Qc_1(M)\right)\cdot H^2\le0
\tag{16}
\]
removes it and gives an equivalence. No general sign for (16) has been established. A generic or fiberwise fixed tail is insufficient for this proposition: the global triangle (12), including its base line bundle, is used.

## A local HN obstruction

There is a concrete three-Calabi–Yau categorical model in which the divisor persists despite unique HN gluing into an orthogonal point-like family. This is a family over affine three-space in a quiver category, not a smooth projective Calabi–Yau threefold or a counterexample to the original proposition.

Take a quiver with vertices \(1,2\), loops \(x,y,t,z\) at vertex \(1\), and arrows
\[
a:2\longrightarrow1,\qquad b:1\longrightarrow2.
\]
With paths written from left to right, use the potential
\[
W=x[y,t]+tz^2+zba.
\tag{17}
\]
Let \(\Gamma\) be its noncompleted Ginzburg dg algebra. It is smooth and three-Calabi–Yau, and its finite-dimensional derived category has the corresponding Serre duality. The relevant explicit resolution and product conventions are in [Keller–Van den Bergh, *Deformed Calabi–Yau completions*, Appendix A.11–A.15](https://webusers.imj-prg.fr/~bernhard.keller/publ/KellerCYCompletions.pdf#page=40). Keller's [2018 erratum](https://arxiv.org/abs/1809.01126) retains this Ginzburg case. The canonical heart consists of finite-dimensional modules over the Jacobi algebra; see [Keller–Yang, §2.12 and the introduction](https://arxiv.org/pdf/0906.0761#page=2).

For \(p=(u,v,c)\in\mathbf A^3\), define \(A_p\) with dimension vector \((1,0)\) by assigning \((x,y,t,z)=(u,v,c,0)\). Let \(B\) be the vertex-two simple. Define \(E_p\) with dimension vector \((1,1)\), the same loop scalars, and \(a=1,b=0\). The cyclic derivatives of (17) are
\[
[y,t],\quad[t,x],\quad[x,y]+z^2,\quad tz+zt+ba,
\quad zb,\quad az,
\]
so these are representations. There is a nonsplit exact sequence
\[
0\longrightarrow A_p\longrightarrow E_p\longrightarrow B\longrightarrow0,
\qquad \operatorname{Ext}^1(B,A_p)\simeq\mathbf C.
\tag{18}
\]
The extension space is the arrow \(a\); none of the relations gives a linear constraint on it. Scaling a nonzero arrow gives the unique nonsplit extension. The object \(B\) has self-Ext dimensions \((1,0,0,1)\), so it is spherical.

The charge on the dimension-vector lattice
\[
Z(d_1,d_2)=(-d_1+d_2)+i(d_1+d_2)
\tag{19}
\]
defines stability with this finite-length heart. Its values have uniformly positive imaginary part on nonzero objects; HN filtrations and the support property for \(\mathbf Z^2\) follow from total dimension. The simples \(A_p,B\) are stable with phases \(3/4,1/4\), respectively, so (18) is their HN filtration in a common heart.

### Factor jump and volume

Translate the loops at \(p\). Cyclically, the vertex-one part of the potential becomes
\[
\xi[\eta,\tau]+c z^2+\tau z^2.
\]
In the self-Ext model for \(A_p\), the graded dimensions are \((1,4,4,1)\), and the only nonzero linear differential is multiplication by \(2c\) from the \(z\) direction in degree one to its dual in degree two. Therefore
\[
\dim\operatorname{Ext}^{\bullet}(A_p,A_p)=
\begin{cases}
(1,3,3,1),&c\ne0,\\
(1,4,4,1),&c=0.
\end{cases}
\tag{20}
\]
The cubic \(\xi[\eta,\tau]\) gives a nonzero cyclic triple product of the \(\xi,\eta,\tau\) classes, including at \(c=0\). Thus the induced three-form is a constant nonzero multiple of \(du\wedge dv\wedge dc\). The excess sheaf in this affine model is \(\mathcal O_{\{c=0\}}\), with its evident local self-duality.

For distinct parameters \(p,q\), the same resolution has the three-variable Koszul block for \(q-p\), together with the scalar \(c_p+c_q\) in the transverse direction. Consequently
\[
R\operatorname{Hom}(A_p,A_q)\ne0
\quad\Longleftrightarrow\quad c_p+c_q=0
\qquad(p\ne q),
\tag{21}
\]
and in that case its degree-one and degree-two dimensions are both one. This off-diagonal incidence divisor restricts to the diagonal divisor \(c=0\).

### The middle family remains point-like

The resolution for \(R\operatorname{Hom}(E_p,E_q)\) has vector-space dimensions
\[
2\longrightarrow6\longrightarrow6\longrightarrow2.
\tag{22}
\]
Write \(\Delta=(u_q-u_p,v_q-v_p,c_q-c_p)\). In arrow order \((x,y,t,z,a,b)\), the first differential takes \((f_1,f_2)\) to
\[
(\Delta_u f_1,\Delta_v f_1,\Delta_c f_1,0,f_2-f_1,0).
\]
Up to harmless row signs, the middle differential is the direct sum of the Koszul skew matrix for \(\Delta\), the invertible block
\[
\begin{pmatrix}c_p+c_q&1\\1&0\end{pmatrix}
\tag{23}
\]
on the \((z,b)\) directions, and a zero \(a\) block. The last differential is the Calabi–Yau dual of the first. Their ranks are \((2,4,2)\) if \(p\ne q\), and \((1,2,1)\) if \(p=q\). Thus
\[
R\operatorname{Hom}(E_p,E_q)=0\quad(p\ne q),
\qquad
\dim\operatorname{Ext}^{\bullet}(E_p,E_p)=(1,3,3,1)
\tag{24}
\]
everywhere, including the factor-jump divisor.

Equivalently, in the representation chart \(a=1\), the scalar critical function is \(cz^2+zb\). The coordinate change \(b'=b+cz\) makes it \(zb'\), a nondegenerate transverse quadratic pair, leaving the three parameter directions. Additivity in (18) gives \(\theta_E=\theta_A\), because the fixed factor \(B\) contributes no three-form.

This model satisfies unique HN gluing, a spherical fixed tail, a nonzero factor volume form, generic minimum factor deformation dimension, and an everywhere orthogonal point-like middle family. Nevertheless the factor has a divisorial deformation jump and fails off-diagonal orthogonality. Its determinant is trivial as a line bundle on affine space but has a nonconstant defining section; projectivity is exactly what prevents this behavior when the determinant is numerically trivial. No realization of the model as a global factor family of an equivalence between strict projective Calabi–Yau threefolds is asserted.

## Projective critical geometry still allows positive excess

The self-duality of the excess sheaf alone does not give the sign needed in (10), even on a projective Calabi–Yau parameter space. Choose an ample line bundle \(L\) such that \(|L^2|\) has a smooth member \(D\), and let \(s\) cut out that member. Then
\[
0\longrightarrow L^{-1}\xrightarrow{s}L
\longrightarrow i_*(L|_D)\longrightarrow0
\tag{25}
\]
defines a nonzero sheaf with exactly the self-duality in (3), while its determinant is \(L^2=\mathcal O_Y(D)\), of positive ample degree. This follows either by dualizing (25) or by (9).

There is also a global critical-locus model for (25). On \(\operatorname{Tot}(L^{-1})\), the function
\[
f=s z^2
\tag{26}
\]
is globally defined, with \(z\) the tautological fiber vector. Its critical locus contains the zero section \(Y\). The transverse Hessian there is \(2s:L^{-1}\to L\), so the three-dimensional family has one excess tangent direction along \(D\). Locally at a smooth point of \(D\), the critical ideal is \((z^2,tz)\), and the reduced critical locus remains the zero section.

This model supplies a proper Calabi–Yau parameter space and the required symmetric transverse obstruction complex. It does not supply the ambient smooth projective threefold \(X\), a perfect family on \(X\times Y\), or an equivalence kernel. Those global geometric realization requirements are precisely what could still force the determinant sign or exclude the model. Projectivity of the parameter and a symmetric obstruction theory by themselves do not do so.

## Remaining global selection

The divisor is now a concrete self-dual torsion object rather than an unspecified jumping set. Its effective determinant, the fixed-tail square formula, and the GRR expression give quantities that can be tested against global geometry. What is still missing is a universal nonpositive determinant degree, another control of \(\mathcal T_A\), or a way to handle factors with generic self-Ext dimension greater than three.

The local example rules out a proof relying only on three-Calabi–Yau deformation theory and unique HN extensions. A successful continuation must use projectivity, the full global equivalence kernel, or a new mass-changing operation. The 2026 stability inputs remain needed only when applying the earlier attained-height and bounded-sublevel result; no new categorical existence theorem is adopted here.
