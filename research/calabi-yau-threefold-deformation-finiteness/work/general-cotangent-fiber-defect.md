# Cotangent fiber and local symmetric defect

Date: 2026-10-25. Status: the module estimate and the resulting growth criteria below have complete proposed proofs. They give a general algebraic route to the local growth hypothesis in the [reflexive-duality selector](general-reflexive-duality-selection.md), without prescribing equations or a cone structure. The implication from an arbitrary nonquotient canonical germ to this criterion remains unproved. No conclusion of unrestricted deformation finiteness is asserted.

Continuation: [Schur defect and local connection](general-schur-defect-connection.md) extends the selector to all Schur tensors and to linear normalized defect growth along an arbitrary sparse subsequence. In the cubic-zero residual, all Schur modules are MCM, which supplies a local torsion-free volume-preserving connection; flatness remains unproved.

## Result

Let \((R,\mathfrak m,\mathbf C)\) be a normal Gorenstein local ring of dimension three, essentially of finite type over \(\mathbf C\), whose punctured spectrum \(U\) is smooth. Write
\[
E_m=(\operatorname{Sym}^m_R\Omega^1_{R/\mathbf C})^{**},
\qquad r_m=\binom{m+2}{2},
\qquad d_m=\operatorname{length}_R\operatorname{Ext}^1_R(E_m,R).
\tag{CF1}
\]
Fix a parameter ideal \(\mathfrak q=(x,y,z)\), and let \(e=e_{\mathfrak q}(R)\) denote its Hilbert–Samuel multiplicity. Form the graded algebra and its special fiber
\[
\mathcal A=\bigoplus_{m\ge0}E_m,
\qquad B=\mathcal A/\mathfrak m\mathcal A
=\bigoplus_{m\ge0}E_m/\mathfrak m E_m.
\tag{CF2}
\]
Multiplication is defined on \(U\) and extended across the closed point; equivalently, \(\mathcal A=\Gamma(U,\operatorname{Sym}^{\bullet}\Omega_U^1)\). Finite generation of \(\mathcal A\) is not assumed.

The following statements hold.

* For every \(m\ge0\),
    \[
    \boxed{d_m\ge\dim_{\mathbf C}B_m-e r_m.}
    \tag{CF3}
    \]
* If \(B\) contains four algebraically independent homogeneous elements of positive degree, there is an integer \(N>0\) such that
    \[
    \boxed{\frac{d_m}{r_m}\ge\frac{m}{3N^3}-e
    \qquad(m\in N\mathbf Z_{>0}).}
    \tag{CF4}
    \]
* If \(\mathcal A\) is finitely generated over \(R\), then \(\dim B\) is either three or four. The case \(\dim B=4\) satisfies (CF4).

The same results hold for any rank-three reflexive module locally free on \(U\), with \(E_m\) replaced by its reflexive symmetric powers. Thus the estimates use no crepant resolution or canonical-singularity classification. Those geometric hypotheses become relevant to the still missing implication that forces the special fiber to be large enough.

## Module estimate

Let \(M\) be a reflexive \(R\)-module of rank \(r\), locally free on \(U\), and put
\[
d(M)=\operatorname{length}_R\operatorname{Ext}^1_R(M,R),
\qquad \mu(M)=\dim_{\mathbf C}M/\mathfrak mM.
\tag{CF5}
\]
The Ext module has finite length because \(M\) is locally free away from \(\mathfrak m\). Local duality gives
\[
\operatorname{length}_R H^2_{\mathfrak m}(M)=d(M).
\tag{CF6}
\]
Completion, if needed in the formulation of local duality, preserves both lengths.

The first two members \(x,y\) of the parameter system are \(M\)-regular. Indeed, a reflexive module over a normal domain is torsion free and satisfies \(S_2\); after division by \(x\), it has no associated prime that can contain the second parameter \(y\). Set
\[
M_1=M/xM,\qquad N=M/(x,y)M,\qquad T=H^0_{\mathfrak m}(N).
\tag{CF7}
\]
The two local-cohomology long exact sequences give injections
\[
T\hookrightarrow H^1_{\mathfrak m}(M_1)
\hookrightarrow H^2_{\mathfrak m}(M).
\tag{CF8}
\]
Here the second injection uses \(H^1_{\mathfrak m}(M)=0\), and the first uses \(H^0_{\mathfrak m}(M_1)=0\). In particular,
\[
\operatorname{length}T\le d(M).
\tag{CF9}
\]

The module \(\overline N=N/T\) is one-dimensional Cohen–Macaulay, and \(z\) is regular on it. Reducing \(0\to T\to N\to\overline N\to0\) modulo \(z\) is therefore still left exact. Consequently,
\[
\operatorname{length}M/\mathfrak qM
=\operatorname{length}\overline N/z\overline N
+\operatorname{length}T/zT
\le er+d(M).
\tag{CF10}
\]
For the first term, regular reduction by \(x,y\) preserves multiplicity, removal of a finite-length submodule does not change a one-dimensional multiplicity, and the associativity formula gives \(e_{\mathfrak q}(M)=r e_{\mathfrak q}(R)\). Finally \(\mu(M)\le\operatorname{length}M/\mathfrak qM\). This proves
\[
\boxed{\mu(M)\le er+d(M).}
\tag{CF11}
\]
Apply this to \(M=E_m\) to obtain (CF3). In particular, the finite numerical test \(\mu(E_m)>er_m\) certifies \(d_m>0\), without computing an Ext resolution.

## Polynomial subalgebra

Suppose \(b_1,b_2,b_3,b_4\in B\) are homogeneous, algebraically independent, and have positive degrees \(a_1,a_2,a_3,a_4\). Choose a common multiple \(N\) of their degrees. The four elements
\[
c_i=b_i^{N/a_i}
\tag{CF12}
\]
remain algebraically independent and all have degree \(N\). Hence the monomials of total degree \(n\) in the \(c_i\) give \(\binom{n+3}{3}\) linearly independent vectors of \(B_{Nn}\). Equations (CF3) and (CF1) imply
\[
\begin{aligned}
\frac{d_{Nn}}{r_{Nn}}
&\ge\frac{\binom{n+3}{3}}{\binom{Nn+2}{2}}-e\\
&\ge\frac{n}{3N^2}-e
=\frac{Nn}{3N^3}-e.
\end{aligned}
\tag{CF13}
\]
For the second inequality, use \((Nn+1)(Nn+2)\le N^2(n+1)(n+2)\) and \(n+3\ge n\). This proves (CF4). The subsequence has bounded gaps, exactly as required by the general linear-growth selection mechanism. The proof does not assume that the remaining elements of \(B\) form a finitely generated algebra.

This criterion concerns the special fiber of the **reflexive** symmetric algebra. Algebraically independent elements in the special fiber of the ordinary symmetric algebra or of a Rees algebra do not automatically remain independent in \(B\): passing to reflexive hulls can change reduction modulo \(\mathfrak m\).

## Finite generation

Assume now that \(\mathcal A\) is finitely generated over \(R\). It is a domain: after passage to the fraction field \(K\) of \(R\), it embeds in
\[
\mathcal A\otimes_R K\simeq K[t_1,t_2,t_3].
\tag{CF14}
\]
The dimension formula gives \(\dim\mathcal A=6\). Every graded component is reflexive, so the fixed parameters \(x,y\) above form a regular sequence on every component and therefore on \(\mathcal A\). Thus
\[
\operatorname{grade}_{\mathcal A}(\mathfrak m\mathcal A)\ge2,
\qquad \dim B\le4.
\tag{CF15}
\]
The projective morphism \(\operatorname{Proj}\mathcal A\to\operatorname{Spec}R\) has generic fiber \(\mathbf P^2_K\). Properness and upper semicontinuity of fiber dimension give \(\dim\operatorname{Proj}B\ge2\), and therefore \(\dim B\ge3\). Hence
\[
\boxed{\dim B\in\{3,4\}.}
\tag{CF16}
\]

If \(\dim B=4\), homogeneous Noether normalization supplies the four elements used in (CF12). Equivalently, choose \(N\) for which the Veronese algebra \(B^{(N)}\) is standard graded. Its Hilbert function satisfies
\[
\dim_{\mathbf C}B_{Nn}
=\frac{e(B^{(N)})}{6}n^3+O(n^2),
\tag{CF17}
\]
where \(e(B^{(N)})>0\) is its graded multiplicity. Combining with (CF3) gives the sharper coefficient
\[
\frac{d_m}{r_m}
\ge\frac{e(B^{(N)})}{3N^3}m-O(1)
\qquad(m\in N\mathbf Z_{>0}).
\tag{CF18}
\]
If \(\dim B=3\), this argument only bounds the number of generators by a quadratic Hilbert function. It does not show that \(d_m=0\), or that the germ is a quotient singularity.

## Quotient boundary

Let \(R=S^G\), where \(S=\mathbf C[u_1,u_2,u_3]_{(u_1,u_2,u_3)}\) and a finite group \(G\subset\operatorname{SL}_3(\mathbf C)\) acts freely off the origin. Étale descent on the punctured spectrum and reflexive extension give
\[
E_m\simeq(S\otimes_{\mathbf C}\operatorname{Sym}^m V^*)^G,
\qquad
\mathcal A\simeq(S\otimes_{\mathbf C}\operatorname{Sym}^{\bullet}V^*)^G,
\tag{CF19}
\]
with \(V\) the tangent representation. The algebra is finite type. Each \(E_m\) is an \(R\)-direct summand of a finite direct sum of copies of \(S\); a parameter system of \(R\) is regular on \(S\), so \(E_m\) is maximal Cohen–Macaulay. Therefore
\[
d_m=0\quad\text{for all }m,
\qquad \dim B=3.
\tag{CF20}
\]
For the dimension assertion, all three parameters form a regular sequence on \(\mathcal A\), so the same dimension argument as above gives \(\dim B\le3\), and the reverse inequality has already been proved. These are the expected boundary examples for the proposed general criterion. The compatibility in (CF19) is also developed in [Brenner–Caminata, §2](https://arxiv.org/pdf/1711.07239).

The converse of (CF20) has not been established. In particular, the [rigid nonquotient node quotient](general-canonical-defect-cost.md#a-rigid-nonquotient-germ-with-a-crepant-resolution) from the preceding batch has \(d_1=0\) and \(d_2=3\). Thus checking only \(m=1\) cannot settle this boundary even among isolated Gorenstein canonical threefold germs with smooth projective crepant resolutions.

## Tangent alternative

For every module \(M\) in (CF5), its dual has exactly the same defect:
\[
\operatorname{Ext}^1_R(M^*,R)
\simeq\operatorname{Ext}^1_R(M,R)^\vee,
\qquad d(M^*)=d(M),
\tag{CF21}
\]
where \(\vee\) is Matlis duality. To see this, put \(D=\operatorname{Ext}^1_R(M,R)\). Local duality and \(S_2\) give \(\operatorname{Ext}^{i\ge2}_R(M,R)=0\). Dualize the truncation triangle
\[
M^*\longrightarrow R\operatorname{Hom}_R(M,R)
\longrightarrow D[-1].
\]
Gorenstein derived biduality identifies the dual of the middle term with \(M\), while \(R\operatorname{Hom}_R(D,R)=D^\vee[-3]\). The degree-one cohomology sequence of the resulting triangle is (CF21).

Since \(E_m^*\simeq\operatorname{Sym}^{[m]}T_R\), the four-element condition may equivalently be imposed on the special fiber of
\[
\mathcal A_T=\bigoplus_{m\ge0}\operatorname{Sym}^{[m]}T_R.
\tag{CF22}
\]
This means an alternative sufficient hypothesis, not an assertion that the two special fibers have the same dimension. The total algebra \(\mathcal A_T\) carries the canonical Poisson bracket from the cotangent bundle of \(U\). This structure is available for further geometric study.

The special fiber need not inherit that bracket: \(\mathfrak m\mathcal A_T\) need not be a Poisson ideal. For example, on the scalar quotient \(\mathbf A^3/\mu_3\), let \(u\) be one coordinate upstairs and \(p\) its cotangent coordinate. The invariant elements \(u^3\in\mathfrak m\) and \(p^3\in\mathcal A_T\) have bracket \(9u^2p^2\). This element survives modulo \(\mathfrak m\mathcal A_T\), because every positive-degree base invariant has base degree at least three, whereas \(u^2p^2\) has base degree two. Thus a proposed Poisson argument must use the total space or a suitable reduction, not presume a bracket on \(B_T\).

## Differential operator

There is a precise general consequence of the stronger assumption that \(d_m=0\) for every \(m\). Local duality and reflexivity imply that all \(E_m\) are maximal Cohen–Macaulay. Their duals
\[
F_m=E_m^*=\operatorname{Hom}_R(\operatorname{Sym}^m\Omega^1_{R/\mathbf C},R)
\tag{CF23}
\]
are also maximal Cohen–Macaulay, because \(R\) is Gorenstein. [Brenner–Jeffries–Núñez-Betancourt, Lemma 8.4](https://arxiv.org/pdf/1810.04476#page=62) then gives surjectivity of every symbol map
\[
D^m_{R/\mathbf C}\longrightarrow F_m.
\tag{CF24}
\]
Its kernel is \(D^{m-1}_{R/\mathbf C}\). Inductively, these exact sequences also make every finite-order differential-operator module maximal Cohen–Macaulay.

This is an intrinsic reformulation of the all-zero branch. It does not identify \(D_{R/\mathbf C}\) with the algebra generated by first-order derivations, and it does not establish quotient uniformization. The cited paper's Remark 8.5 discusses the missing depth control for symmetric duals. Differential symmetric signature counts free summands, whereas \(d_m\) measures a local-cohomology obstruction; the two numerical quantities are not interchangeable.

There is also a specific obstruction to inferring a connection from these vanishings. Write \(M=\Omega_U^1\) and use a local Gorenstein volume form to identify \(\det M\) with \(\mathcal O_U\). Then
\[
M^{\otimes3}\simeq\operatorname{Sym}^3M
\oplus2\mathbb S_{(2,1)}M\oplus\mathcal O_U,
\qquad
\operatorname{Sym}^2M\otimes M^*
\simeq\mathbb S_{(3,1)}M\oplus M.
\tag{CF25}
\]
The mixed Schur factors have ranks eight and fifteen, respectively. The pure-symmetric MCM hypothesis does not supply their degree-one cohomology vanishings. In particular, constructing a torsion-free connection preserving the chosen volume form requires controlling the Atiyah obstruction in \(H^1(U,\mathbb S_{(3,1)}M)\). Neither a splitting of all symbol sequences nor such a connection follows from the established induction. This identifies a missing input, rather than a counterexample to quotient uniformization.

## Local volume

The local volume studied in [Rangachev, §3, equation (13)](https://arxiv.org/pdf/2105.08749#page=13) is built from the first local-cohomology group of graded components. For the present reflexive algebra,
\[
H^0_{\mathfrak m}(E_m)=H^1_{\mathfrak m}(E_m)=0
\qquad\text{for every }m.
\tag{CF26}
\]
Thus applying that volume directly to these components always gives zero. Proposition 3.1(i) of the cited paper explicitly records the reflexive vanishing, and its Theorem 3.5 characterizes zero volume by fiber codimension at least two. The defect in (CF1) belongs to the next group, \(H^2_{\mathfrak m}(E_m)\). In the finite-type situation, the elementary counterpart of (CF26) is exactly the codimension-two bound (CF15); it leaves both fiber dimensions in (CF16) possible. Consequently the usual deficient-conormal vanishing test cannot by itself distinguish the growth case from the quotient boundary here.

## Global consequence and remaining implication

Suppose the canonical Calabi–Yau target in the [reflexive-duality theorem](general-reflexive-duality-selection.md) has one isolated germ satisfying the four-element condition of (CF12), or has a finite-type reflexive cotangent algebra with four-dimensional special fiber. Its local \(d_m\) is a nonnegative summand of the global defect. Equation (CF4) therefore supplies the existing linear normalized-growth criterion and gives the corresponding rational nef selector, retaining the rational null equations in that theorem. No condition is imposed here on the embedding dimension of this germ or on the defining equations of the other singularities.

What remains is a geometric implication, not an additional calculation of the growth rate: for an arbitrary isolated nonquotient canonical Gorenstein threefold germ with a smooth projective crepant resolution, prove the existence of four independent homogeneous special-fiber classes, or obtain a positive defect by another mechanism. Finite generation of the reflexive cotangent algebra has also not been proved in that generality. The estimates above make those missing assertions explicit; they do not supply them.

## Global exclusion after selection

The [equidimensional Chern-cover theorem](general-equidimensional-chern-cover.md) strengthens the consequence on a target with no fully null prime. Let \(Y\) be a projective canonical Gorenstein threefold with a smooth strict projective crepant Calabi–Yau source, and let \(\beta\) be nef and intrinsically Chern-zero. Assume that no prime divisor is fully \(\beta\)-null and that \(\nu(\beta)=2\), or that \(\nu(\beta)=1\) with irrational ray. Write \(W\) for its minimal rational envelope. The cited theorem states that, if rational nef Chern-zero classes span \(W\), then \(\widetilde q(Y)>0\) and \(Y\) has quotient singularities. Its reflexive symmetric cotangent and tangent modules are consequently maximal Cohen–Macaulay.

Whenever the applicable [reflexive-duality growth criterion](general-reflexive-duality-selection.md) supplies that spanning conclusion, an isolated germ satisfying (CF4) is therefore impossible on \(Y\). Indeed, the growth criterion first gives the rational nef span; the Chern-cover theorem then forces every local symmetric defect to vanish, contradicting (CF4). This excludes the four-element condition for either \(\mathcal A\) or \(\mathcal A_T\), and excludes their four-dimensional special fibers when the relevant algebra is finitely generated. In numerical dimension one, this statement requires the corresponding selection input; the local estimate alone does not establish it.

The same reasoning applies to the fixed-defect selection branch when \(W^3=0\): if its stated hypotheses and a positive fixed defect give a rational nef span, the Chern-cover conclusion contradicts that defect. These are global exclusions under the selection hypotheses. They do not classify an arbitrary isolated canonical germ, and they do not prove that every nonquotient germ satisfies the four-element condition.
