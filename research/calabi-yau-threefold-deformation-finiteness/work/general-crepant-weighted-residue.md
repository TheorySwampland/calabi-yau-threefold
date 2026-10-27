# Logarithmic extension across a crepant root

Date: 2026-10-27. Status: a new pole-extension theorem and a conditional weighted criterion, subject to independent mathematical review. The main theorem transports an actual algebraic tangent connection to the good locus of a crepant plt root. It uses the completed surface orbifold, even when the ambient threefold has finitely many bad pair points. The companion [actual-root construction and local Hessian argument](general-crepant-plt-root.md) supplies the extraction and excludes those remaining points.

## Result

Let \((X,x)\) be an isolated locally algebraic Gorenstein canonical threefold germ. Suppose

\[
f:Z\longrightarrow X
\tag{WR1}
\]

is an actual proper crepant contraction whose entire reduced exceptional fiber is the prime divisor \(S\), with \(S\) \(\mathbf Q\)-Cartier, \(-S\) relatively ample, and \((Z,S)\) plt. Shrink the germ so that

\[
U=Z\setminus S\simeq X\setminus\{x\}
\]

is smooth and \(K_Z\simeq\mathcal O_Z\). Write

\[
(K_Z+S)|_S=K_S+\Delta
\tag{WR2}
\]

for adjunction. Then \((S,\Delta)\) is a klt log del Pezzo surface with standard boundary coefficients. It has a smooth effective proper orbifold surface \(\mathcal S\), with coarse space \(S\), such that

\[
K_{\mathcal S}=q^*(K_S+\Delta),
\qquad -K_{\mathcal S}\text{ is ample}.
\tag{WR3}
\]

Divisorial stabilizers are allowed. There is a finite subset \(P\subset S\) such that the pair \((Z,S)\) is locally a finite quotient of a smooth threefold with a smooth coordinate divisor on \(W=Z\setminus P\). Let \(\mathcal W\) be its smooth ambient orbifold and \(\mathcal S^\circ\subset\mathcal W\) the corresponding smooth Cartier divisor. The latter is the restriction of \(\mathcal S\) over \(S\setminus P\). Put

\[
F=T_{\mathcal W}(-\log\mathcal S^\circ).
\tag{WR4}
\]

**Punctured-root extension theorem.** Every algebraic connection on \(T_U\) extends uniquely to a logarithmic connection on \(F\). Its restriction to \(\mathcal S^\circ\) extends uniquely to a connection along the canonical Atiyah Lie algebroid

\[
0\longrightarrow\mathcal O_{\mathcal S}
\longrightarrow A=\operatorname{At}(K_{\mathcal S})
\longrightarrow T_{\mathcal S}
\longrightarrow0
\tag{WR5}
\]

on the bundle \(A\) over the whole compact orbifold \(\mathcal S\). In particular, for some \(B\in H^0(\mathcal S,\operatorname{End}A)\),

\[
\boxed{a(A)=c_1(K_{\mathcal S})\otimes B.}
\tag{WR6}
\]

Consequently the [orbifold-root theorem](general-crepant-triple-connection.md#result) supplies a finite representable étale cover \(\mathbf P(a_1,a_2,a_3)\to\mathcal S\), with positive primitive weights. This conclusion is about the completed surface orbifold. It does not by itself extend that finite cover through a missing ambient point.

The essential feature of the extension theorem is that the relevant polar coefficients live on a surface. Removing finitely many points from that surface creates no new sections of its vector bundles. No MCM condition is transferred to \(Z\), and no normal-cone specialization of a connection is used.

## The completed surface orbifold

The local geometry used above can be seen from the index cover of \(S\). At a point of \(S\), let \(r\) be its Cartier index and choose a local equation with \(\operatorname{div}(g)=rS\). The normalized cyclic cover obtained by taking an \(r\)-th root of \(g\) is quasi-étale: at the generic point of \(S\), the root has integral valuation one, so the normalization has no divisorial ramification. After taking a connected local component, write

\[
\pi:(Z',S')\longrightarrow(Z,S),
\qquad S'=\{t=0\}.
\tag{WR7}
\]

The divisor \(S'\) is Cartier, \(K_{Z'}=\pi^*K_Z\) is Cartier, and \((Z',S')\) is plt. For an exceptional divisor \(E\) centered on \(S'\),

\[
a(E,Z')+1-\operatorname{ord}_E(S')>0,
\qquad \operatorname{ord}_E(S')\geq1.
\tag{WR8}
\]

Thus \(a(E,Z')>0\). Off \(S'\), the cover is étale over the smooth puncture. Hence \(Z'\) is Gorenstein terminal near the fiber. Adjunction makes \(S'\) Gorenstein klt, so \(S'\) is a Du Val surface. The terminal and Du Val singular loci relevant here are zero-dimensional. At every other point \(S'\) is a smooth Cartier divisor in a smooth \(Z'\). This proves the existence of the finite set \(P\).

The full pair \((S,\Delta)\) is an orbifold surface, including at those omitted points. One construction first takes its local \((K_S+\Delta)\)-index cover, which removes the standard boundary ramification and leaves a Gorenstein klt surface, and then takes the smooth Du Val uniformizing cover. These charts give the canonical smooth orbifold of the pair. The codimension-two smooth orbifold-chart construction for klt standard-coefficient pairs is stated in [Dailly, Remark 3.2](https://arxiv.org/pdf/2501.05887#page=15); in dimension two it covers the whole surface.

On \(\mathcal W\), the crepant volume trivializes \(K_{\mathcal W}\). Adjunction gives

\[
N_{\mathcal S^\circ/\mathcal W}
\simeq K_{\mathcal S^\circ}.
\tag{WR9}
\]

The logarithmic tangent extension restricted to a smooth divisor is the Atiyah extension of its normal line. Therefore

\[
F|_{\mathcal S^\circ}
\simeq A|_{\mathcal S^\circ},
\qquad
\Omega^1_{\mathcal W}(\log\mathcal S^\circ)|_{\mathcal S^\circ}
\simeq A^*|_{\mathcal S^\circ}.
\tag{WR10}
\]

The sign of the central Euler generator is chosen consistently with (WR5). The bundle \(A\) and the line \(K_{\mathcal S}\) exist over the whole compact orbifold, even if no smooth ambient orbifold exists at a point of \(P\).

## Vanishing of every polar coefficient

The positivity argument in [the orbifold-root theorem, (TC15)–(TC17)](general-crepant-triple-connection.md#positive-canonical-extension) gives an ample rational polarization \(H\) on the coarse surface for which

\[
\mu_{\min,H}(A)>0.
\tag{WR11}
\]

This input holds for every smooth effective Fano orbifold surface, allowing divisorial stabilizers. Its proof uses divisible relatively free Campana curves to obtain \(\mu_{\min,H}(T_{\mathcal S})>0\), and the nonzero canonical extension class to rule out a slope-zero quotient of \(A\).

Set

\[
d=c_1(A)\cdot H=-K_{\mathcal S}\cdot H>0,
\qquad
\gamma=\mu_{\max,H}(A)-2\mu_{\min,H}(A).
\tag{WR12}
\]

Since \(A\) has rank three and every HN slope is positive, \(\mu_{\max,H}(A)<d\), and therefore \(\gamma<d\). The characteristic-zero tensor slope rule gives, for every integer \(k\geq1\),

\[
\begin{aligned}
\mu_{\max,H}
\left(A^*\otimes\operatorname{End}A\otimes K_{\mathcal S}^{k}\right)
&\leq \gamma-kd\\
&<0.
\end{aligned}
\tag{WR13}
\]

It follows that

\[
H^0\left(\mathcal S,
A^*\otimes\operatorname{End}A\otimes K_{\mathcal S}^{k}\right)=0
\quad(k\geq1).
\tag{WR14}
\]

Let

\[
G=\Omega^1_{\mathcal W}(\log\mathcal S^\circ)
\otimes\operatorname{End}F.
\tag{WR15}
\]

Its successive polar quotients are

\[
\frac{G(k\mathcal S^\circ)}{G((k-1)\mathcal S^\circ)}
\simeq
\left(A^*\otimes\operatorname{End}A\otimes K_{\mathcal S}^{k}\right)
\big|_{\mathcal S^\circ}.
\tag{WR16}
\]

Hartogs extension for vector bundles on a smooth surface orbifold identifies the sections on the right with the sections over all of \(\mathcal S\): the omitted locus is finite. Thus every quotient in (WR16) has no global sections. By its finite filtration, the same holds for \(G(k\mathcal S^\circ)/G\). Passing to the union over \(k\) gives

\[
\boxed{
H^0\left(\mathcal W,
G(*\mathcal S^\circ)/G\right)=0.}
\tag{WR17}
\]

Here \(G(*\mathcal S^\circ)=\bigcup_{k\geq0}G(k\mathcal S^\circ)\). All sections in use are algebraic or meromorphic with finite pole order. The assertion does not concern arbitrary holomorphic sections with essential singularities along the divisor.

## Extension of the actual connection

Choose local logarithmic connections \(\nabla_\alpha^0\) on \(F\) on smooth orbifold charts. They exist by trivializing the bundle on each chart. Given the algebraic connection \(\nabla_U\) on \(T_U=F|_U\), each difference

\[
\nabla_U-\nabla_\alpha^0
\]

is a section of \(G(*\mathcal S^\circ)\) on the corresponding chart. Modulo \(G\), these sections agree on overlaps because differences of local logarithmic connections are regular sections of \(G\). They therefore define a global polar principal part in (WR17). It is zero, so \(\nabla_U\) is logarithmic on every chart and the extensions glue.

Uniqueness follows because two extensions agreeing on the dense open \(U\) have zero difference. If \(\nabla_U\) is torsion-free, its extension is torsion-free as a connection for the logarithmic tangent Lie algebroid: the torsion is a regular section of \(\Lambda^2F^*\otimes F\) which vanishes on \(U\).

Restriction to \(\mathcal S^\circ\) is well-defined. In a local equation \(t=0\), the identity \(dt=t\,d\log t\) shows that the ideal of the divisor is preserved by the logarithmic differential. The restricted connection is therefore an \(A\)-connection on \(A|_{\mathcal S^\circ}\), with symbol the anchor in (WR5).

This connection extends over every omitted point of the compact orbifold. Indeed, on a smooth surface chart choose a local \(A\)-connection on the trivialized bundle \(A\), using its anchor. The difference from the given connection on the punctured chart is a section of \(A^*\otimes\operatorname{End}A\); Hartogs extends that section uniquely. Uniqueness makes the extensions compatible with the finite chart groups and with each other.

Finally, the dual of (WR5) is

\[
0\longrightarrow\Omega^1_{\mathcal S}
\longrightarrow A^*
\longrightarrow\mathcal O_{\mathcal S}
\longrightarrow0.
\tag{WR18}
\]

An \(A\)-connection says precisely that \(a(A)\) maps to zero in \(H^1(A^*\otimes\operatorname{End}A)\). The connecting map from \(H^0(\operatorname{End}A)\) is multiplication by \(\pm c_1(K_{\mathcal S})\). Absorbing that sign into \(B\) proves (WR6).

## Completion of the actual root

The extension theorem applies to a torsion-free connection without an extra hypothesis. Starting from any algebraic tangent connection on \(U\), subtract one half of its torsion. The resulting tangent connection is algebraic and torsion-free, and hence has a torsion-free logarithmic extension on \(\mathcal W\).

The [local logarithmic Hessian lemma](general-crepant-plt-root.md#local-logarithmic-hessian) now excludes every point of \(P\). Its local input is precisely the connection just constructed on the complement of that point. On the index chart (WR7), write

\[
B=\mathbf C\{x,y,z,t\}/(F),
\qquad S'=\{t=0\},
\qquad g(x,y,z)=F(x,y,z,0).
\tag{WR19}
\]

At a bad pair point, \(g\) defines a singular Du Val surface. The reflexive logarithmic cotangent module has presentation

\[
B\xrightarrow{(F_x,F_y,F_z,tF_t)}B^4
\longrightarrow E\longrightarrow0.
\tag{WR20}
\]

Both \(E\) and \(\operatorname{Sym}^2E\) have depth at least two and are locally free off that point. The torsion-free logarithmic connection on the puncture therefore extends its values on the closed generators \(dx,dy,dz,d\log t\) as sections of \(\operatorname{Sym}^2E\). Differentiating the relation in (WR20) and reducing modulo the maximal ideal forces the quadratic part of \(g\) to vanish. Every singular Du Val equation has a nonzero quadratic part, a contradiction. The companion note supplies the module and Hessian details; the argument also covers a smooth ambient \(Z'\) with singular Cartier divisor \(S'\).

Thus the actual ambient orbifold is smooth along the whole root. The one-root quotient corollary [in (TC37a)](general-crepant-triple-connection.md#an-actual-crepant-application) applies:

\[
\boxed{
(X,x)\simeq(\mathbf C^3/G,0),
\qquad G\subset\operatorname{SL}_3(\mathbf C)\text{ finite, free off }0.}
\tag{WR21}
\]

The [combined root theorem](general-crepant-plt-root.md#completion-of-the-root-theorem) therefore proves (WR21) under (WR1) and the actual algebraic tangent connection. The companion note [constructs the required extraction](general-crepant-plt-root.md#a-maximum-exceptional-coefficient) from a crepant SNC resolution under the target's \(\Omega^{[1]}\)-MCM hypothesis. Thus that SNC hypothesis, with arbitrary triple intersections, gives the quotient conclusion. The pole theorem itself does not require the MCM hypothesis once (WR1) is available.

## A weighted criterion on the original fiber

There is also a direct conditional extension criterion before any extraction. Let \(Y\) be smooth with \(K_Y\simeq\mathcal O_Y\), and let \(E=\sum_iD_i\) be a connected proper reduced SNC divisor. Triple intersections are permitted. Put

\[
F=T_Y(-\log E),\qquad A_i=F|_{D_i},
\qquad G=F^*\otimes\operatorname{End}F.
\tag{WR22}
\]

Choose an ample polarization \(H_i\) on each \(D_i\), and positive rational weights \(z_i\). Define

\[
Z=\sum_i z_iD_i,
\qquad c_i=-Z|_{D_i}\cdot H_i,
\qquad \gamma_i=\mu_{\max,H_i}(A_i)-2\mu_{\min,H_i}(A_i).
\tag{WR23}
\]

**Weighted pole criterion.** Suppose \(c_i>0\) and

\[
\gamma_i\leq\frac{c_i}{z_i}
\quad\text{for every }i.
\tag{WR24}
\]

If at least one inequality is strict, every algebraic tangent connection on \(Y\setminus E\) extends uniquely to a logarithmic connection on \(F\). The same conclusion holds if the weights \(z_i\) are not all equal. If neither condition holds, a nonzero polar principal part can only have a simple pole along every component, and every inequality in (WR24) must be an equality.

To prove this, let \(q\neq0\) be a global section of \(G(*E)/G\), and let

\[
P_q=\sum_i p_iD_i
\]

be its minimal effective integral pole divisor. Set \(M=\max_i(p_i/z_i)>0\), and choose a component attaining the maximum. Its leading coefficient is a nonzero section of \(G|_{D_i}(P_q)\). For \(C_{ij}=D_i\cap D_j\),

\[
P_q|_{D_i}
=MZ|_{D_i}
-\sum_{j\neq i}(Mz_j-p_j)C_{ij}.
\tag{WR25}
\]

Consequently

\[
\begin{aligned}
\mu_{\max,H_i}(G|_{D_i}(P_q))
&\leq\gamma_i-Mc_i
-\sum_{j\neq i}(Mz_j-p_j)(C_{ij}\cdot H_i)\\
&\leq c_i(1/z_i-M)
-\sum_{j\neq i}(Mz_j-p_j)(C_{ij}\cdot H_i)\\
&\leq0.
\end{aligned}
\tag{WR26}
\]

The final inequality uses \(p_i\geq1\), hence \(M\geq1/z_i\). It is strict if (WR24) is strict at \(i\), or if a neighboring component has smaller \(p_j/z_j\). A nonzero leading coefficient is impossible in either case. Thus the set of components with maximal weighted pole is closed under adjacency. Connectedness makes it the whole divisor, and it reaches any strict component. This proves the first assertion.

If no inequality is strict, equality in (WR26) forces \(M=1/z_i\) for every component because \(c_i>0\). Hence \(p_i=1\) for all \(i\), and all the \(z_i\) are equal. This proves the remaining assertions. Once the principal-part space vanishes, the local comparison of connections used above gives the claimed extension.

There is a useful unweighted variant which allows some \(c_i=0\). Let \(B_i=(E-D_i)|_{D_i}\). The residue sequence is

\[
0\longrightarrow\mathcal O_{D_i}
\longrightarrow A_i
\longrightarrow Q_i=T_{D_i}(-\log B_i)
\longrightarrow0.
\tag{WR27}
\]

Suppose every \(Q_i\) has nonnegative minimum slope for some ample \(H_i\), and at least one has positive minimum slope. Then every tangent connection on \(Y\setminus E\) extends uniquely logarithmically. Indeed, with

\[
d_i=c_1(Q_i)\cdot H_i=-E|_{D_i}\cdot H_i\geq0,
\]

the extension (WR27) gives \(\mu_{\min}(A_i)\geq0\) and

\[
\gamma_i\leq\mu_{\max}(Q_i)\leq d_i.
\tag{WR28}
\]

The last inequality is strict at a component with \(\mu_{\min}(Q_i)>0\), since \(Q_i\) has rank two. Take \(z_i=1\). The proof of (WR26) still works with \(c_i=d_i\geq0\), and the strict component rules out all poles by adjacency. This argument includes triple crossings and components with slope-zero log tangent bundles. It does not assert that the positivity hypothesis holds on every exceptional SNC fiber.
