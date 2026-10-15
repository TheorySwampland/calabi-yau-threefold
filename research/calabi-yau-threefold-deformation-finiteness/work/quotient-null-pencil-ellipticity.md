# Ellipticity of the nondegenerate Green pencil

Date: 2026-10-16. Status: new derived local theorem after the absolute-continuity reduction. A closed, measurable nondegenerate conic pencil is smooth wherever its coefficient density has sufficiently small essential oscillation around one nondegenerate value. In particular, continuity of that density already implies smoothness on its nondegenerate locus. The accepted \(L^1\) conclusion does not establish the essential-oscillation hypothesis.

## Setting

Assume the continuous potential quotient is a point. The [Green Lebesgue theorem](quotient-null-green-lebesgue.md) gives a finite-dimensional family of currents

\[
L:W\simeq\operatorname{Sym}_2(\mathbf R)
  \longrightarrow L^1_{\mathrm{loc}}
       \bigl(\Lambda_{\mathbf R}^{1,1}T^*X\bigr),
\qquad dL(M)=0.
\tag{1}
\]

Here \(L^1\) refers to the coefficient densities of the currents, not their potentials. A Hölder potential alone does not make its coefficient density continuous.

At a nondegenerate point the conic classification has the form

\[
\ell_A(M)=AMA^*,
\qquad A\in\operatorname{Mat}_{3\times2}(\mathbf C),
\qquad \operatorname{rank}_{\mathbf C}A=2.
\tag{2}
\]

We identify a Hermitian matrix \(H\) with the real form \(i\sum H_{j\bar k}\,dz_j\wedge d\bar z_k\). All arguments below are local in fixed holomorphic coordinates. They use (2) and closedness, without a choice of phase for \(A\), a holomorphic transverse coordinate, or a metric on the common kernel.

Put

\[
\mathcal V=
\operatorname{Hom}_{\mathbf R}
\bigl(\operatorname{Sym}_2(\mathbf R),\operatorname{Herm}_3\bigr),
\qquad
\mathcal M=\{\ell_A:\operatorname{rank}_{\mathbf C}A=2\}.
\tag{3}
\]

Let \(\mathscr D\) be the constant-coefficient first-order operator that applies the real exterior derivative to each of the three \((1,1)\)-forms in a pencil. Its real principal symbol is

\[
\sigma_{\mathscr D}(\xi)Q(M)=\xi\wedge Q(M).
\tag{4}
\]

## The pencil manifold

**Lemma.** The set \(\mathcal M\) is a smooth real eleven-dimensional embedded manifold. The only ambiguity in (2) is multiplication of \(A\) by one common unit complex number.

**Proof.** Write \(A=(a,b)\). The values on the two diagonal matrices determine \(aa^*\) and \(bb^*\); hence an alternative matrix has columns \(e^{is}a,e^{it}b\). The value on the off-diagonal symmetric matrix is \(ab^*+ba^*\). Since \(a,b\) are complex linearly independent, equality of this value forces \(s=t\) modulo \(2\pi\).

The differential of \(A\mapsto\ell_A\) is

\[
\dot\ell(M)=\dot A M A^*+AM\dot A^*.
\tag{5}
\]

If it vanishes, its diagonal values first imply \(\dot a=is\,a\), \(\dot b=it\,b\) for real \(s,t\). The off-diagonal value then gives \(s=t\). Thus its kernel is precisely the infinitesimal common phase, and the quotient has dimension \(12-1=11\).

Locally fix that phase by requiring one nonzero entry of \(A\) to be positive real. The diagonal entries and off-diagonal value then recover \(A\) smoothly near the chosen point. This gives local embedded charts for (3). \(\square\)

## No real characteristic direction

**Theorem.** For every \(P\in\mathcal M\) and every nonzero real covector \(\xi\), the restricted symbol

\[
\sigma_{\mathscr D}(\xi)|_{T_P\mathcal M}
\tag{6}
\]

is injective.

**Proof.** A real \((1,1)\)-form \(H\) satisfying \(\xi\wedge H=0\) is a real multiple of \(i\zeta\wedge\bar\zeta\), where \(\zeta=\xi^{1,0}\). For example, choose complex coordinates with \(\xi\) a nonzero multiple of \(dx_1\). The real decomposability \(H=\xi\wedge\eta\) and the type \((1,1)\) condition force \(\eta\), modulo \(\xi\), to be a multiple of \(dy_1\).

Suppose \(Q\in T_{\ell_A}\mathcal M\) lies in the kernel of (6). There is a real linear functional \(c\) on \(\operatorname{Sym}_2(\mathbf R)\) such that

\[
Q(M)=c(M)\,\zeta\zeta^*.
\tag{7}
\]

For \(x\in\mathbf R^2\setminus\{0\}\), set \(w=Ax\). Along a smooth curve in \(\mathcal M\), the value on \(xx^{\mathsf T}\) remains a positive rank-one matrix. Its derivative therefore has zero compression to \(w^\perp\):

\[
\Pi_{w^\perp}Q(xx^{\mathsf T})\Pi_{w^\perp}=0.
\tag{8}
\]

Equations (7)–(8) imply \(c(xx^{\mathsf T})=0\) whenever \(\zeta\notin\mathbf C Ax\). Since \(A\) has complex rank two, at most one real projective direction \([x]\) has \(\zeta\in\mathbf C Ax\). Thus the homogeneous quadratic polynomial \(x\mapsto c(xx^{\mathsf T})\) vanishes in all but at most one projective direction. It vanishes identically, so \(c=0\) and \(Q=0\). \(\square\)

Consequently the frozen system at \(P\) is overdetermined elliptic. On a compact subset of \(\mathcal M\), its smallest symbol singular value on unit \(\xi\) and unit tangent vectors has a positive lower bound. This concerns the joint system of three closed forms. Closedness of just one positive rank-one form has many characteristic directions.

## No characteristic secant

There is also a nonlinear version of (6).

**Proposition.** If \(P,Q\in\mathcal M\cup\{0\}\), \(\xi\ne0\), and

\[
\xi\wedge(P-Q)(M)=0
\quad\text{for every }M\in\operatorname{Sym}_2(\mathbf R),
\tag{9}
\]

then \(P=Q\).

**Proof.** First suppose \(P=\ell_A\), \(Q=\ell_B\) are nonzero. For every nonzero real \(x\), (9) makes

\[
(Ax)(Ax)^*-(Bx)(Bx)^*
\tag{10}
\]

a matrix of rank at most one. The difference of two positive rank-one matrices with independent image lines has rank two. Hence \(Ax\) and \(Bx\) are complex collinear for every \(x\).

Using \(x=(1,0),(0,1),(1,1)\) and the independence of the columns of \(A\), one obtains \(B=zA\) for one complex scalar \(z\). At \(M=I\), equation (9) then says \((1-|z|^2)AA^*\) has rank at most one. Since \(AA^*\) has rank two, \(|z|=1\) and \(P=Q\).

If exactly one pencil is zero, its difference with the other has rank two at \(M=I\), contradicting (9). \(\square\)

For example, a piecewise constant closed pencil cannot jump across a smooth real hypersurface from one value in \(\mathcal M\cup\{0\}\) to a distinct value in that set: its distributional boundary term would be (9), with \(\xi\) the conormal. This excludes that particular way of making a rough nondegenerate carrier. It is not a continuity theorem for an arbitrary measurable pencil.

## A local regularity criterion

**Theorem.** Fix \(P_0\in\mathcal M\). There is an \(\varepsilon(P_0)>0\) with the following property. Let \(B\subset\mathbf C^3\) be a coordinate ball and let \(P:B\to\mathcal M\) be measurable. If

\[
\mathscr DP=0\quad\text{in distributions},
\qquad
\operatorname*{ess\,sup}_{B}|P-P_0|<\varepsilon(P_0),
\tag{11}
\]

then \(P\) has a smooth representative on \(B\).

**Proof.** Use an embedded chart at \(P_0\), with tangent space \(E=T_{P_0}\mathcal M\), to write

\[
P=P_0+u+N(u),
\qquad u:B\to E,
\qquad N(0)=DN(0)=0,
\tag{12}
\]

where \(N\) takes values in a fixed complementary space. After reducing \(\varepsilon\), the function \(u\) is bounded and its essential range lies in a small ball on which \(\operatorname{Lip}(N)\) is as small as desired. The equation is

\[
D_0u=-\mathscr D N(u),
\qquad D_0=\mathscr D|_E.
\tag{13}
\]

We record the difference-quotient argument because (11) assumes no initial weak derivative of \(P\).

The symbol \(D_0(\xi)\) is injective by (6). Its left inverse away from zero is

\[
G(\xi)=
\bigl(D_0(\xi)^*D_0(\xi)\bigr)^{-1}D_0(\xi)^*.
\tag{14}
\]

After a low-frequency cutoff, this is an operator of order \(-1\). The usual order-zero Fourier multiplier bound gives, for \(1<p<\infty\) and compactly supported distributions \(v\),

\[
\|v\|_{L^p}
\le C_p\bigl(
\|D_0v\|_{W^{-1,p}}+\|v\|_{W^{-1,p}}\bigr).
\tag{15}
\]

One can obtain (15) directly from (14): apply \(G\) to \(D_0v\), and absorb the smooth low-frequency remainder in the last term. The relevant \(L^p\) operator estimates and elliptic-parametrix construction are in [Taylor, *Short course on pseudodifferential operators*, I.3–I.4](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf#page=10).

Fix a smooth cutoff \(\chi\) supported strictly inside \(B\), and write \(\delta_hu(x)=u(x+h)-u(x)\). Equation (13) gives

\[
D_0(\chi\delta_hu)
=-\mathscr D(\chi\delta_hN(u))
 +\sigma_{\mathscr D}(d\chi)\,
       \delta_h\bigl(u+N(u)\bigr).
\tag{16}
\]

For every \(L^p\) function \(f\), translation satisfies

\[
\|\chi\delta_h f\|_{W^{-1,p}}
\le C_\chi |h|\,\|f\|_{L^p(B)}
\tag{17}
\]

when \(h\) is small enough. Indeed test against a \(W^{1,p'}\) function and transfer the translation to the test function and cutoff. The same estimate holds with any fixed smooth multiplier in place of \(\chi\).

Apply (15) to (16). The first term is bounded by

\[
C_p\|\chi\delta_hN(u)\|_{L^p}
\le C_p\operatorname{Lip}(N)
                 \|\chi\delta_hu\|_{L^p}.
\tag{18}
\]

All remaining terms have \(W^{-1,p}\) norm at most \(C|h|\), by (17). Choosing the chart so that \(C_p\operatorname{Lip}(N)<1/2\) allows absorption and yields

\[
\|\chi\delta_hu\|_{L^p}\le C_\chi |h|.
\tag{19}
\]

The difference-quotient characterization of Sobolev spaces gives \(u\in W^{1,p}_{\mathrm{loc}}\).

Choose the initial chart small enough for \(p=24\) and \(p=12\). From the \(p=24\) argument, \(u\in W^{1,24}_{\mathrm{loc}}\), and it is continuous by Sobolev embedding in real dimension six. For \(v=\partial_j u\), differentiation of (13), justified by the Sobolev chain rule, gives

\[
D_0v=-\mathscr D\bigl(DN(u)v\bigr).
\tag{20}
\]

Repeat the preceding difference-quotient estimate with exponent \(12\). Decompose the translated nonlinear term as

\[
\delta_h(DN(u)v)
=DN(u(\,\cdot+h))\,\delta_hv
 +\bigl(DN(u(\,\cdot+h))-DN(u)\bigr)v.
\tag{21}
\]

The first term is absorbed using the small uniform norm of \(DN\). The second has \(L^{12}\) norm at most

\[
C\|\delta_hu\|_{L^{24}}\|v\|_{L^{24}}
\le C|h|,
\tag{22}
\]

on compactly contained balls, since \(D^2N\) is bounded there. The cutoff terms again satisfy (17). Thus \(v\in W^{1,12}_{\mathrm{loc}}\), so \(u\in W^{2,12}_{\mathrm{loc}}\subset C^{1,1/2}_{\mathrm{loc}}\).

The first-order quasilinear system \(\mathscr D(u+N(u))=0\) now has Hölder continuous first derivatives and injective linearized symbol at every point. The ordinary nonlinear elliptic bootstrap makes \(u\) smooth. Equivalently, the left-parametrix argument for the linearized symbol gives the same regularity iteration as [Taylor, II.5](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2022/05/psidolect.pdf#page=36); an injective rectangular symbol uses the left inverse (14) in place of a two-sided inverse. Its initial \(C^{1,\sigma}\) and Sobolev hypotheses hold for any \(0<\sigma<1/2\) by the preceding paragraph. Equation (12) finishes the proof. \(\square\)

The hypothesis is a bound on the essential range in a whole neighborhood, not a bound on its average oscillation. The theorem does not replace that hypothesis by the existence of a Lebesgue value at one point.

**Corollary.** A continuous coefficient-density pencil taking values in \(\mathcal M\) is smooth. More generally, on the open set where a continuous pencil is nondegenerate, every form in the pencil is smooth, and all positive-definite \(M\) have the same smooth complex-line kernel.

The first assertion follows by shrinking each neighborhood until (11) holds. The kernel assertion follows from \(AMA^*\) and complex rank two. A local \(A\) can then be selected smoothly after fixing its common phase. Smoothness of this kernel as a distribution does not mean that it is a holomorphic subbundle.

## What the criterion leaves open

The measurable nondegenerate carrier may have no neighborhood on which (11) is known. Absolute continuity yields finite coefficient densities almost everywhere and vanishing mean oscillation at almost every individual Lebesgue point, but it gives no essential-supremum oscillation bound there. The distinction persists even if every nonzero pointwise pencil has rank two and all its positive traces have the same measure class.

Likewise, the no-characteristic and no-secant statements cannot be promoted to unrestricted measurable regularity solely by analogy with planar differential inclusions. In higher-dimensional gradient problems, smooth manifolds can be elliptic and have no rank-one connections while still failing the corresponding compactness estimate; see [Lamy–Lorent–Peng, *Quantitative rigidity of differential inclusions in two dimensions*, Proposition 5.1](https://www.math.univ-toulouse.fr/~xlamy/papers/lamy-lorent-peng--quantitative_rigidity_2D.pdf#page=14). That example is not a counterexample for the present special pencil manifold. It explains why an additional argument is required.

Finally, smooth local closed pencils already include the varying-period [Betti model](quotient-null-continuation.md#a-full-support-countermodel), whose common line is nonholomorphic. Thus the direct gain supplied here is a density-regularity reduction: local control of the essential range suffices to reach the smooth setting, where the separate compact obstruction and continuation arguments can apply if their global hypotheses are met. Neither an open nondegenerate carrier nor extension across its complement is asserted.
