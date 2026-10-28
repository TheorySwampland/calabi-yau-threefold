# Extension algebra and multiplicity in a divisorial fiber

Date: 2026-10-28. Status: exploratory deductions with proofs, awaiting independent review. This note retains the actual ideal-kernel hypotheses of [the whole-point criterion](point-object-moduli.md) and [the excess-fiber calculation](source-excess-fiber.md). It does not replace the equivalence by an arbitrary impure-sheaf problem.

## Result

Let \(x\in\Sigma\setminus F\) be an actual noncommon nonflat source point. Its transformed point object is the sheaf in the intrinsic torsion sequence

\[
0\longrightarrow T\longrightarrow M\longrightarrow Q\longrightarrow0,
\qquad
T=i_*(\omega_S\otimes\lambda^{-1}),
\qquad Q=I_C(-S),
\tag{1}
\]

where \(S\) is the full effective Cartier divisorial fiber, \(C\) is the residual locally complete-intersection curve, and \(\lambda\) is nef on \(S\). Allow arbitrary reducibility, multiplicity, and residual components contained in \(S\). Put

\[
R=H^0(S,\mathcal O_S),\qquad
E=\operatorname{Ext}^1_Y(Q,T),\qquad
n=\dim_{\mathbf C}R.
\tag{2}
\]

**Theorem A.** If \(e\in E\) is the actual extension class, multiplication gives an injective \(R\)-module map \(R\to E\), \(a\mapsto ae\), and

\[
\boxed{\qquad 0\le\dim E-\dim R\le1.\qquad}
\tag{3}
\]

If the difference is one, there is an integral rational curve \(\Gamma\subset\Sigma\) through \(x\), contained in every original curve \(C_y\) for \(y\in S_{\mathrm{red}}\). In particular every reduced component of \(S\) lies generically in the reducible-curve boundary. If the general original curve over any one component is integral, then \(E=Re\).

The multiplicity statement below is stronger than a bound on the dimension of this algebra. Suppose the actual tangent map admits a section regular on the full Cartier scheme \(S\). Let \(A\subset S\) be its Cartier zero curve. Write

\[
S=P+B,
\qquad
P=\sum_{d_i=0}m_iS_i,
\qquad
B=\sum_{d_i>0}m_iS_i,
\qquad d_i=H\cdot c_1(\mathcal O_S(A)|_{S_i}).
\tag{4}
\]

Here \(S=\sum_i m_iS_i\), with \(S_i\) integral and reduced. Thus \(P\) collects the components invisible to the degree of this regular section, retaining their full multiplicities.

**Theorem B.** If the positive-degree divisors \(B\) form a bounded family in the original \((Y,H)\) frame, then the full divisors \(S\), and hence all point objects (1), form a bounded family. No separate bound on the reduced support or the coefficients of \(P\) is required.

More explicitly, choose one integer \(q>0\) for which \(qH-B\) is ample for all these bounded \(B\)'s. With \(d=H\gamma\le K\), the established all-\(b\) nef-functional estimate gives

\[
H^2P+qH^3\le18q d^3\le18qK^3.
\tag{5}
\]

The hypothesis of a regular section is essential to this proof. The corollary at the end gives a separate coefficient bound for components on which every first-order tangent section vanishes, provided they contain no component of the residual curve. It requires no regular section on the full \(S\).

## The function algebra acts faithfully on the extension

Because the torsion line is invertible on the full Cartier scheme,

\[
\operatorname{End}_Y(T)=R,
\qquad \operatorname{Aut}_Y(T)=R^*.
\tag{6}
\]

The rank-one torsion-free sheaf \(Q\) has reflexive hull \(\mathcal O_Y(-S)\), so every endomorphism of \(Q\) extends to multiplication by a global function on connected projective \(Y\). Consequently \(\operatorname{End}(Q)=\mathbf C\) and \(\operatorname{Aut}(Q)=\mathbf C^*\).

First,

\[
\operatorname{Hom}_Y(Q,T)=0.
\tag{7}
\]

A nonzero map would produce a nonzero square-zero endomorphism of \(M\) by composing the quotient and inclusion in (1), contrary to actual point simplicity. An endomorphism of \(M\) preserves its intrinsic torsion and induces a pair \((a,c)\in R\times\mathbf C\) satisfying

\[
ae=ce.
\tag{8}
\]

Conversely, every compatible pair lifts to an endomorphism of the extension; its possible ambiguity is (7). Thus simplicity says exactly that the only compatible pairs are \((c,c)\). Taking \(c=0\) proves

\[
\operatorname{Ann}_R(e)=0,
\qquad Re\simeq R.
\tag{9}
\]

This uses all nilpotent functions on \(S\); replacing \(R\) by the constants would lose the automorphisms relevant to a multiple support. Conversely, for the fixed endpoints in (1), (7) and (9) imply simplicity of the middle term.

## The extension family has at most one parameter after isomorphism

The affine space \(E\) carries the universal extension of the two fixed endpoints. Apply the fixed inverse Fourier–Mukai equivalence. At \(e\) the result is \(\mathcal O_x\). On an open neighborhood \(U\subset E\), it is therefore a flat family of sheaves of length one on \(X\): relative concentration in degree zero and flatness are open at the given perfect fiber, and the Hilbert polynomial is locally constant. This supplies a morphism

\[
f:U\longrightarrow X.
\tag{10}
\]

Every middle term over \(U\) still has its nonzero torsion line supported on \(S\), so \(f(U)\subset\Sigma\setminus F\). Two such middle terms are isomorphic precisely when their extension classes differ by \(R^*\). Indeed their intrinsic torsion sequences must agree, and the scalar automorphism of \(Q\) is already absorbed by the scalar units of \(R\).

At every point of \(U\), simplicity makes the orbit map \(R^*\to E\) injective. The group \(R^*\) is an open subset of the \(n\)-dimensional vector space \(R\), including when \(R\) is nonreduced as an algebra. Every fiber of (10) consequently has dimension \(n\). Since \(\dim\Sigma\le1\), the fiber-dimension theorem gives

\[
\dim E-n=\dim f(U)\le1.
\tag{11}
\]

Together with (9), this proves (3). No global geometric quotient by the possibly nonreductive group \(R^*\) is needed.

If the difference is one, choose \(v\notin Re\) and restrict to the affine line \(e+t v\). Near \(t=0\) this remains inside \(U\), and its image under (10) is nonconstant: the orbit of \(e\) lies in the linear subspace \(Re\). The integral closure of its image is a rational curve \(\Gamma\) through \(x\), by Lüroth's theorem. For every \(y\in S_{\mathrm{red}}\), all points in this image lie on \(C_y\); closedness gives \(\Gamma\subset C_y\). Since the original curves are reduced, \(\Gamma\) is a component. Were the general curve over a reduced component of \(S\) integral, those curves would all equal \(\Gamma\), contradicting the distinctness of the actual original point objects under full faithfulness. This proves the rest of Theorem A.

There is also an exact module refinement. If \(\dim E=n+1\), then

\[
0\longrightarrow R\xrightarrow{a\mapsto ae}E
\longrightarrow\mathbf C_\chi\longrightarrow0
\tag{12}
\]

for a character \(\chi:R\to\mathbf C\). In the product decomposition of \(R\) over the connected components of \(S\), every factor except possibly one has \(E_j=R_je_j\). Only one connected component can contribute the extra extension parameter.

## A regular tangent section detects every connected block

Assume the regular-section hypothesis of Theorem B. The excess-fiber calculation, including its colon correction when \(C\) is contained in \(S\), gives

\[
\gamma=[A]+[C],
\qquad H A+H C=d\le K,
\qquad \sum_i m_i d_i=H A.
\tag{13}
\]

The first identity is an identity of numerical curve classes, either from the cycle of the actual flat limit or from \(\operatorname{ch}_2\) in (1). A nonzero section of \(\mathcal O_S(A)|_{S_i}\) has an effective zero divisor on integral \(S_i\). If \(d_i=0\), ampleness of \(H\) makes this zero divisor empty. The section is therefore nowhere zero on \(S_i\), and

\[
A\cap S_i=\varnothing,
\qquad \mathcal O_S(A)|_{S_i}\simeq\mathcal O_{S_i}.
\tag{14}
\]

Its local representative is the actual determinant \(k=a\beta-b\alpha\), and belongs to the residual ideal \((a,b)=I_C\). Being a unit at every point of \(S_i\), it also proves

\[
C\cap S_i=\varnothing,
\qquad \gamma S_i=0.
\tag{15}
\]

This is stronger than merely having a small tangent image: these components are disjoint from both bounded-degree curves in the actual flat limit.

The full transposed fibers are connected. Indeed \(p:\mathcal Z\to X\) is proper, \(\mathcal Z\) is integral, and its generic fiber is the retained smooth integral ordinary transposed curve. Its Stein factor is finite birational over normal \(X\), hence is \(X\). Now let \(S_0\) be a connected component of \(S\) all of whose \(d_i\)'s vanish. By (14)–(15), it is disjoint from \(A\), from \(C\), and from all other connected components of \(S\). It would be an isolated connected component of the full fiber \(S\cup C\). Connectedness forces it to be the entire fiber; but then (13) gives \(\gamma=0\), contradicting \(d>0\). Thus every connected component of \(S\) contains a positive-degree component.

Since every positive \(d_i\) is an integer, (13) proves

\[
\#\pi_0(S)\le K,
\qquad
\sum_{d_i>0}m_i\le K.
\tag{16}
\]

The zero-degree components can still occur as attached parts of these connected blocks. The next argument bounds all their coefficients once the positive-degree part is bounded.

## Shifting the invisible part to a nef divisor

On a zero-degree component, (14) and \(\lambda=\omega_S\otimes\mathcal O_S(A)\) give

\[
\mathcal O_Y(S)|_{S_i}\simeq\lambda|_{S_i},
\qquad d_i=0.
\tag{17}
\]

This line bundle is nef on every integral curve in \(S_i\). If \(B\) is bounded, choose one \(q>0\) such that \(qH-B\) is ample on every relevant \(Y\). Consider

\[
N=P+qH.
\tag{18}
\]

For an integral curve \(Z\) contained in the support of \(P\), it lies in some zero-degree \(S_i\), and

\[
NZ=(S+qH-B)Z\ge0
\tag{19}
\]

by (17) and ampleness of \(qH-B\). For a curve not contained in that support, effectivity gives \(PZ\ge0\), so again \(NZ>0\). Thus \(N\) is nef. Equation (15) gives \(P\gamma=0\) and hence \(N\gamma=qd\).

Use the retained all-\(b\) estimate

\[
H^2N\le18(H\gamma)^2(N\gamma)
\tag{20}
\]

for nef divisors, proved in [the kernel-curve quotient note](kernel-curve-quotient.md) with the genus-two case supplied by [the genus-two exclusion](kernel-genus-two-exclusion.md). Equations (18)–(20) give (5). Therefore \(P\) has bounded ample degree, including its full coefficients. Together with boundedness of \(B\), this bounds \(S\). The geometric support-degree theorem in [point-object-moduli.md](point-object-moduli.md#all-noncommon-sheaves-are-bounded) now bounds every extension (1), including all residual schemes and nilpotent structures. This proves Theorem B.

In particular, once the positive-degree low-tangent components have been controlled, zero-degree attachments create no additional multiplicity problem in the regular-section sector. The proof does not require an independent list of the \(\gamma\)-null prime divisors.

## The precise remaining local obstruction

The extension bound does not alone bound the multiplicities of \(S\). The same algebra \(R=\mathbf C\) occurs for every connected reduced projective support, irrespective of its number of components; it can also occur for nonreduced Cartier supports. Thus replacing an unknown support degree by \(\dim R\), even if that dimension were bounded, would lose geometric data. Equations (3) and (12) constrain the actual extension class rather than measure the support cycle.

Theorem B does not directly apply when the actual tangent system vanishes identically on a reduced component. No global regular section then exists. A separate conormal argument in the corollary below nevertheless makes \(\mathcal O_Y(S)\) nef on every such component having no contained residual curve. When a residual component is contained there, that argument retains an explicit Cartier correction rather than proving nefness of \(\mathcal O_Y(S)\) itself.

A local incidence model shows why nodality alone cannot supply the missing coefficient bound. It is not asserted to extend to a projective Fourier–Mukai equivalence. Take parameter coordinates \((h,r,z)\), with \(r\ne0\), source coordinates \((u,v,w)\), and integers \(m\ge1\), \(k\ge2m\). Set

\[
u=h^m r+zv+hv^2,
\qquad vw=h^kz.
\tag{21}
\]

Over every parameter, these equations define a reduced connected smooth or nodal affine curve. The family is flat: after eliminating \(u\), its algebra over the parameter ring has the usual free monomial basis for \(vw-h^kz\). The total space is a normal local complete intersection; its singular locus has codimension two in the hypersurface \(vw=h^kz\). The projection to source space is dominant, and a general transposed fiber is integral: for \(h\ne0\), solve \(z=vw/h^k\) and \(r=(u-zv-hv^2)/h^m\), leaving an open subset of the \(h\)-line.

At the source origin the restricted ideal is

\[
(h^m r,h^kz)=(h^m),
\tag{22}
\]

so the full divisorial fiber has arbitrary multiplicity \(m\). Its first-order tangent determinant is, up to sign,

\[
h^{k-m}z(\xi_u-z\xi_v),
\tag{23}
\]

which vanishes on \(S=(h^m)\) because \(k\ge2m\). Thus the first-order system is zero on the full multiple fiber, while the original curves still have ordinary nodes and the total incidence remains normal and dominant. The local model is not a counterexample to the global kernel problem: it does not establish projectivity, the Calabi–Yau conditions, the global point-object Ext pattern, or full faithfulness. Its role is limited to showing that nodality alone gives no local order bound. The corollary below supplies the missing global coefficient bound in this residual-free sector once the remaining part of the support is bounded.

## A passive component without a contained residual curve

Call an integral reduced component \(P_i\subset S\) passive if every actual first-order tangent section vanishes on it. The main [singular-tangent note](source-singular-tangent.md#the-residual-intersection-of-a-passive-component), equations (S12)–(S12c), proves the following exact additional structure:

\[
P_i\gamma=0,
\qquad
D_i=C\cap P_i\text{ is an effective Cartier curve or empty},
\qquad
\mathcal O_{P_i}(S+D_i)\text{ is globally generated}.
\tag{24}
\]

Here the intersection is scheme-theoretic. In particular a nonempty proper zero-dimensional residual intersection cannot occur on a passive component.

For clarity, the conormal mechanism is as follows. Put \(\mathcal E_i=s_{P_i}^*(I_{\mathcal Z}/I_{\mathcal Z}^2)\). The source gradient has rank one everywhere because \(x\) is a node of every \(C_y\) over \(P_i\). Its kernel and image are line bundles \(L_i\) and \(G_i\), with

\[
0\longrightarrow L_i\longrightarrow\mathcal E_i
\longrightarrow G_i\longrightarrow0,
\qquad G_i\hookrightarrow\mathcal O_{P_i}^{\oplus3}
\text{ a subbundle}.
\tag{25}
\]

The canonical torsion map, locally the column \((-b,a)\), is killed by that gradient and factors as a nonzero map of line bundles \(T|_{P_i}\to L_i\). Its Cartier zero divisor is exactly \(D_i\): a local generator of the subbundle \(L_i\) is unimodular, so the two coordinates generate the ideal \((a,b)\mathcal O_{P_i}\). Determinants in (25), together with \(\det\mathcal E_i=\lambda^{-1}|_{P_i}\) and \(T|_{P_i}=\mathcal O_{P_i}(S)\otimes\lambda^{-1}|_{P_i}\), give

\[
G_i^{-1}\simeq\mathcal O_{P_i}(S+D_i).
\tag{26}
\]

Dualizing the subbundle inclusion proves global generation in (24). These statements use only that \(P_i\) is integral Cartier in smooth \(Y\); they allow singular or nonnormal \(P_i\), and retain all other components and multiplicities in the full \(S\).

**Corollary.** Write \(S=P_{\mathrm{pass}}+B\), where \(P_{\mathrm{pass}}\) contains, with their full coefficients, the passive components having no component of \(C\) contained in them. If \(B\) is bounded in the original parameter frame, then the full \(S\) and its actual point objects are bounded, without any regular-section hypothesis.

Indeed \(D_i=\varnothing\) on these components, so (24) makes \(\mathcal O_{P_i}(S)\) globally generated and nef. Choose one \(q>0\) with \(qH-B\) ample. On every curve in \(P_{\mathrm{pass}}\), the divisor \(P_{\mathrm{pass}}+qH=S+(qH-B)\) is nef; on all other curves, effectivity of \(P_{\mathrm{pass}}\) suffices. Applying (20) and \(P_{\mathrm{pass}}\gamma=0\) gives

\[
\boxed{\qquad
H^2P_{\mathrm{pass}}+qH^3\le18q d^3\le18qK^3.
\qquad}
\tag{27}
\]

This bounds every coefficient of \(P_{\mathrm{pass}}\). The whole-support criterion then bounds (1). In particular the corollary covers every passive component of a residual-free fiber, conditional only on boundedness of the remaining divisor \(B\).

The remaining passive-component obstruction is now the nonempty Cartier residual correction \(D_i=C\cap P_i\) in (26), together with its interaction with the unbounded part of \(S\). Without a regular tangent section, no bound \(HC\le K\) has been established; it cannot be used to discard this correction. The extension-algebra theorem remains a necessary rigidity condition, but does not yet bound \(D_i\) or close this contained-residual case.
