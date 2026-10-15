# A global outer-arrow period and the limit of curve selection

Date: 2026-10-16. This gives a new necessary condition on a polarized CY-type variation over the bordered constant side. Four original conifold monodromies force a nonzero vector-valued outer-arrow period, even when the total outer energy tends to zero. The constant is independent of the Hodge frame. A separate elementary argument excludes the remaining collar hierarchy along any source arc analytic at the stable boundary. No such compactified analytic or subanalytic family has been constructed from the given sequence, so these statements do not exclude the actual remaining degeneration.

## Scope of the fixed representation

Let \(Y\) be the constant six-puncture side with the \(Q\)-end truncated to a boundary circle. Its five original conifold ends remain complete. Its marked flat representation is the fixed group

\[
H=\langle W,D,S,U,V\rangle\subset\operatorname{Sp}_4(\mathbf Z)
\]

from the [constant-group calculation](period-crossing-congruence.md#group-invariant). A real symplectic change of fiber frame is allowed. The full representation on the original ten-punctured curve varies with the global parameter; it is not being replaced by a fixed representation on that entire curve.

Suppose a polarized horizontal variation of type \((1,1,1,1)\) exists on \(Y\). Write its outer arrow as \(\alpha:E^{3,0}\to E^{2,1}\otimes\Omega_Y^1\), and use the normalization

\[
A_Y=\int_Y c_1(E^{3,0},h)
    =\int_Y\omega_\alpha\ge0.
\tag{1}
\]

The notation absorbs the fixed \(2\pi\) normalization into \(\omega_\alpha\). The Hodge metric on the complexified flat bundle is normalized so that a top unit vector satisfies

\[
|Q(u,\bar u)|=1,
\qquad |Q(a,b)|\le\|a\|_h\|b\|_h.
\tag{2}
\]

The [three-cusp terminal MUM model](period-mum-eisenstein-leaf.md) is defined on a proper piece of \(Y\). It does not itself supply the global variation used here.

## A vector-valued holonomy identity

Choose a base point \(p\in Y\), a top unit vector \(u\in E^{3,0}_p\), and a piecewise smooth based loop \(\gamma:[0,1]\to Y\). Let \(u(t)\) be Chern parallel transport of \(u\) in the top Hodge line. Thus

\[
u(1)=\lambda_\gamma u,
\qquad |\lambda_\gamma|=1.
\]

Write \(T_\gamma\) for flat parallel transport around the loop and \(\tau(1,t)\) for flat transport from \(\gamma(t)\) to its endpoint \(p\), along the remaining segment of \(\gamma\). The harmonic-bundle decomposition is

\[
\nabla=D_h+\theta+\theta^{\dagger_h}.
\]

On the top Hodge line, \(\theta^{\dagger_h}\) vanishes and \(\theta\) is precisely \(\alpha\). Therefore

\[
\nabla_{\dot\gamma}u(t)=\alpha(\dot\gamma(t))u(t).
\]

Differentiating \(\tau(1,t)u(t)\) and integrating proves the exact identity

\[
\boxed{
T_\gamma u-\lambda_\gamma u
=-\mathcal F_\gamma(u),
\quad
\mathcal F_\gamma(u)
:=\int_0^1
\tau(1,t)\alpha(\dot\gamma(t))u(t)\,dt.
}
\tag{3}
\]

This is a vector in the single flat fiber \(V_p\otimes\mathbf C\). It retains the flat transition factors that scalar Chern holonomy forgets. These factors need not be bounded in the Hodge metrics of a degenerating sequence.

For a based peripheral loop \(\gamma_i\) around one original conifold, take a stem followed by a positively oriented small circle and the reversed stem. The scalar Chern holonomy of the stem cancels. All original local monodromies are unipotent, so the limiting Chern holonomy at their complete punctures is one. Stokes' formula on the punctured disk \(D_i\) inside the circle consequently gives, up to the orientation convention,

\[
\lambda_i=\exp\!\left(\pm2\pi i\int_{D_i}\omega_\alpha\right),
\qquad
|\lambda_i-1|\le2\pi A_Y.
\tag{4}
\]

Only the inequality will be used. Equation (4) is the scalar input already present in the [node holonomy calculation](period-node-hodge-holonomy.md); the new object is the full vector integral (3).

## A frame-independent conifold defect

Select the four original vectors \(v_1=w,v_2=d,v_3=s,v_4=r+s\). In the fixed basis \((e_1,e_2,f_1,f_2)\), they are

\[
w=(0,1,3,0)^t,\quad d=(0,0,0,1)^t,\quad
s=(-3,1,0,0)^t,\quad r+s=(-3,1,1,0)^t.
\]

Their symplectic Gram matrix and its inverse are

\[
G=\bigl(Q(v_i,v_j)\bigr)=
\begin{pmatrix}
0&1&9&9\\
-1&0&-1&-1\\
-9&1&0&-3\\
-9&1&3&0
\end{pmatrix},
\]

\[
G^{-1}=
\begin{pmatrix}
0&-1&1/3&-1/3\\
1&0&3&-3\\
-1/3&-3&0&1/3\\
1/3&3&-1/3&0
\end{pmatrix},
\qquad
\sum_{i,j}|(G^{-1})_{ij}|=16.
\tag{5}
\]

For an arbitrary top unit vector \(u\), put \(z_i=Q(v_i,u)\). Since the four vectors form a complex basis, expansion in that basis gives

\[
Q(u,\bar u)=-z^tG^{-1}\bar z.
\]

Consequently (2) and (5) imply

\[
1\le16\max_i|z_i|^2.
\tag{6}
\]

For either transvection sign, \(T_i-I=\pm v_iQ(v_i,{\cdot})\). Again by (2), \(\|v_i\|_h\ge|z_i|\), hence

\[
\boxed{
\max_{1\le i\le4}\|(T_i-I)u\|_h
=\max_i\|v_i\|_h|z_i|
\ge\frac1{16}.
}
\tag{7}
\]

Both \(G\) and its inverse are unchanged by simultaneous symplectic conjugation of the vectors. Thus (7) holds for every Hodge metric and top unit vector, including frames escaping to infinity. It does not assume that the four transvection matrices stay bounded.

This argument uses the original marked tuple. An independent internal braid can change its Gram matrix. For any other four independent transported vectors, the same proof gives the exact replacement constant

\[
c(G)=\left(\sum_{i,j}|(G^{-1})_{ij}|\right)^{-1}>0.
\tag{8}
\]

One cannot retain \(1/16\) while replacing the fixed loops by an arbitrary short geometric marking without further control of that marking.

## The global flux lower bound

Apply (3) to the four fixed peripheral loops. Equations (4) and (7) give

\[
\boxed{
\max_{1\le i\le4}\|\mathcal F_{\gamma_i}(u)\|_h
\ge\frac1{16}-2\pi A_Y.
}
\tag{9}
\]

In particular,

\[
A_Y\le\frac1{64\pi}
\quad\Longrightarrow\quad
\max_i\|\mathcal F_{\gamma_i}(u)\|_h\ge\frac1{32}.
\tag{10}
\]

This is a necessary condition on any proposed full constant-side gluing. It can be checked directly from its top line, its outer arrow, and its actual flat transport. It involves only the restriction \(H\), not the exterior part of the varying full representation.

Small unweighted energy alone does not contradict (10). For example, if one establishes along a collection of loops the quantitative bounds

\[
\sup_{i,t}\|\tau_i(1,t)\|_{h_{\gamma_i(t)}\to h_p}\le K,
\qquad
\int_{\gamma_i}\|\alpha(\dot\gamma_i)\|_h\,dt
\le B\sqrt{A_Y},
\tag{11}
\]

then (9) implies

\[
\frac1{16}\le2\pi A_Y+KB\sqrt{A_Y}.
\tag{12}
\]

Uniformly bounded \(K,B\) would give a positive outer-energy gap. If they grow polynomially in a largest collar modulus, (12) gives only an inverse-polynomial lower bound for \(A_Y\). Such a bound permits the remaining hierarchy. For a changing geometric marking, replace \(1/16\) in (12) by (8); its dependence must also be estimated. The existing [integral minor and path estimate](period-indefinite-collar.md#an-integral-minor-supplies-a-lower-bound) supplies polynomial control of the transported vectors, but does not make \(K\), \(B\), or \(c(G)^{-1}\) uniformly bounded.

The terminal MUM construction has only three original conifold vectors. Their span is proper, so the invertible four-vector identity used in (6) is unavailable on that leaf. This is the exact point where the new global condition demands more than the already constructed local model.

## What boundary curve selection would prove

Let \(q_e\) be plumbing coordinates in a fixed local chart of the stable source compactification. Choose the component cores in a compact subset of their moduli. For every disappearing edge,

\[
L_e=\frac1{2\pi}\log\frac1{|q_e|}+O(1).
\tag{13}
\]

The [indefinite collar estimate](period-indefinite-collar.md#scale-restriction-and-the-constant-side) forces the attachment edge \(P\) of every remaining pattern to satisfy

\[
L_P\le C\log(2+L_{\max})+C',
\tag{14}
\]

where \(L_{\max}\) concerns internal edges of the constant side. Suppose an arc of actual admissible sources is real analytic at a boundary point with \(q_P=0\), and all its smooth members have \(q_e\ne0\). Then each vanishing coordinate has finite order:

\[
q_e(s)=s^{m_e}a_e(s),
\qquad m_e\in\mathbf Z_{>0},\qquad a_e(0)\ne0.
\]

Thus \(L_P\asymp\log(1/s)\), while \(L_{\max}=O(\log(1/s))\). This contradicts (14). The same argument applies to a holomorphic disk of source parameters meeting the stable boundary, without requiring the period maps on its separate fibers to form a variation over the disk.

Consequently, if the locus of actual source parameters with the required marked restriction were subanalytic in a neighborhood of this stable boundary point, analytic curve selection would exclude its accumulation there. The needed hypothesis concerns the actual admissible locus near the boundary, with the monodromy and positivity conditions retained. Algebraicity of the ambient moduli space of pointed curves does not provide this hypothesis. The curve-selection input is standard subanalytic geometry; see [Bierstone–Milman, *Semianalytic and subanalytic sets*](https://www.numdam.org/item/PMIHES_1988__67__5_0.pdf).

Analyticity only away from the boundary is insufficient. For \(s>0\), the explicit curve

\[
q_P(s)=s,\qquad q_{\mathrm{MUM}}(s)=\exp(-s^{-a}),\qquad a>0,
\tag{15}
\]

is real analytic and definable in \(\mathbf R_{\mathrm{an},\exp}\). It has

\[
L_P=\frac1{2\pi}\log(1/s),\qquad
L_{\mathrm{MUM}}=\frac1{2\pi}s^{-a},
\]

and satisfies a relation of the form (14). It is not analytic at \(s=0\). This example concerns source scales only; it does not construct a period map.

## Available theorem and missing hypothesis

The relevant distinction is between a family of sources already carrying compatible variations and an arbitrary sequence of individually realized sources. [Bakker–Brunebarbe–Klingler–Tsimerman, Theorem 4.4](https://ems.press/content/serial-article-files/31417) proves \(\mathbf R_{\mathrm{an},\exp}\)-definability of the period map of an admissible variation on an algebraic base. It neither supplies a common algebraic family for this sequence nor upgrades that structure to boundary subanalyticity. Even a hypothetical definability statement of that strength would still permit (15).

[Engel–Tayou, Theorem 1.2](https://arxiv.org/html/2305.00943v2) proves algebraicity of the non-abelian Hodge locus under \(\mathbf Q\)-anisotropic monodromy. The fixed \(H\) here is Zariski dense in the split group \(\operatorname{Sp}_4\) and contains nontrivial integral transvections. It does not meet that hypothesis. The bordered restriction is also not a replacement for a complete algebraic fiber in that theorem. No claim about the general isotropic case is extracted from this result.

Likewise, tame behavior at each original complete cusp controls the local source coordinate on that particular curve. It does not, without an additional uniform theorem, control the rate at which the plumbing coordinates of different curves approach a stable boundary. Fixing \(H\) on the bordered side fixes its flat bundle; it does not fix boundary Hodge data, produce an algebraic parameter space of compatible positive filtrations, or freeze the full representations outside that side.

The presently checkable global target is therefore (9): a successful exclusion must force all four weighted outer-arrow periods to tend to zero, or otherwise contradict their explicit monodromy values. The existing scalar Chern phase, the local MUM construction, and boundary curve selection without the missing family hypothesis do not accomplish this.
