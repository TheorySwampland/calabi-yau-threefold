# An elliptic limit forces loss of jet conditioning

Date: 2026-10-16. Status: a quantitative necessary condition for jet transfer, and a compact flat countermodel with primitive very ample polarizations of Néron–Severi rank one. The strict Calabi–Yau, nonflat, positive-Chern-cost persistence problem remains open.

## Conclusion

An elliptic curve of degree \(h\) in a smooth polarized pointed limit forces a small singular value for the approximants' order-\(h\) jet evaluation, measured using the actual local \(L^2\) norm of sections. If the jet map is surjective, the norm of every right inverse diverges. It need not become nonsurjective.

This distinction occurs for complete compact Ricci-flat Kähler manifolds. There are polarized abelian threefolds \((A_n,L_n)\) such that

\[
\begin{gathered}
\operatorname{NS}(A_n)=\mathbf Z[L_n],\qquad L_n\text{ primitive and very ample},\\
L_n^3=18n^2,\qquad c_2(A_n)L_n=0,\\
\varepsilon(L_n)\ge\frac14(36n^2)^{1/3}\longrightarrow\infty,
\end{gathered}
\tag{1}
\]

while their complete flat polarized metrics converge smoothly on pointed compact subsets to

\[
E\times\mathbf C^2,
\qquad \deg(L_\infty|_{E\times\{z\}})=3.
\tag{2}
\]

Every curve on \(A_n\) has degree tending to infinity uniformly in the curve, and the first defective jet order tends to infinity. In particular, compactness, a trivial canonical bundle, Néron–Severi rank one, integrality, very ampleness, and a bounded total second-Chern cost do not alone transfer bounded-degree curves or bounded defective jet order from this type of pointed limit.

The examples have \(h^1(\mathcal O)=3\), \(b_2=15\), flat restricted holonomy, and zero Chern cost. Thus their Picard groups modulo torsion are not cyclic. They do not satisfy the strict Calabi–Yau hypotheses, the equality \(c_2H=12\), or the nonflat limit hypothesis in [the closed TALE classification](primitive-tale-closed-quotient.md). The result isolates an additional estimate that those stronger hypotheses would have to supply; it does not disprove the desired persistence statement for that branch.

## The local jet estimate

Let \((X_j,J_j,L_j,\bar\partial_j,a_j)\) converge smoothly on a neighborhood of a compact domain \(K\Subset U\) to \((U,J_\infty,L_\infty,\bar\partial_\infty,a_\infty)\), after smooth identifications of manifolds and Hermitian line bundles. Here \(a_j\) denotes the Hermitian metric, and the background volume forms also converge smoothly. No completeness hypothesis is needed for this lemma.

Suppose \(C\subset\operatorname{int}K\) is a smooth compact elliptic curve for \(J_\infty\), and

\[
\deg M=h>0,\qquad M=L_\infty|_C.
\tag{3}
\]

Fix \(x\in C\). Choose a sufficiently high but finite differentiability order, for example \(h+10\), and let \(\delta_j\to0\) bound the coefficient differences of the complex structures, line-bundle operators, metrics, and coordinate identifications on \(K\) in that norm. Shrinking to a fixed smaller neighborhood of \(C\) for interior estimates is understood.

The elliptic curve evaluation map

\[
H^0(C,M)\longrightarrow J_C^h(M)_x
\tag{4}
\]

has rank \(h\). Indeed, Riemann–Roch gives \(h^0(C,M)=h\), and a section in its kernel would vanish to order at least \(h+1>\deg M\). Its target has dimension \(h+1\), so choose a norm-one nonzero functional annihilating its image. Compose with restriction of ambient jets to \(C\) to obtain a nonzero functional

\[
\lambda_\infty\in\bigl(J_U^h(L_\infty)_x\bigr)^*.
\tag{5}
\]

Normalize this ambient functional and transport it to functionals \(\lambda_j\) on the approximating jet fibers, using smooth local holomorphic-coordinate and line-bundle identifications. Then there is a constant \(B\), depending only on the fixed limiting neighborhood and the chosen identifications, such that every holomorphic section \(s\) on the corresponding neighborhood in \(X_j\) satisfies

\[
\boxed{
\bigl|\lambda_j(j_x^h s)\bigr|
\le B\delta_j\,\|s\|_{L^2(K)}.
}
\tag{6}
\]

The point \(x\) may equally be replaced by points \(x_j\to x\), after enlarging \(\delta_j\) by their coordinate displacement; the constants remain bounded after making the fixed choices on a small neighborhood. Thus the estimate is compatible with choosing approximating points outside the proper algebraic locus where a generically surjective jet map fails to be surjective.

### Proof of the estimate

Regard the pulled-back section \(s\) as a smooth section of the fixed bundle \(L_\infty\). Interior elliptic estimates for the uniformly converging holomorphic-section equations give, on a smaller neighborhood of \(C\),

\[
\|s\|_{C^{h+3}}\le B_1\|s\|_{L^2(K)}.
\tag{7}
\]

Since \(\bar\partial_j s=0\), subtraction of the operators gives

\[
\|\bar\partial_\infty s\|_{C^{h+2}}
\le B_2\delta_j\|s\|_{L^2(K)}.
\tag{8}
\]

Restrict to the limiting curve. If \(u=s|_C\), then \(\bar\partial_Mu\) is the restriction of the left side of (8). Let \(P\) be orthogonal projection onto \(H^0(C,M)\). Hodge theory for the fixed elliptic operator on the compact curve, followed by its elliptic estimate, yields

\[
\|u-Pu\|_{C^{h+1}}
\le B_3\|\bar\partial_Mu\|_{C^{h+1}}
\le B_4\delta_j\|s\|_{L^2(K)}.
\tag{9}
\]

The functional defining (5) annihilates the jet of \(Pu\), so (9) bounds its value on \(u\). Changing from the fixed limiting jet coordinates to the actual holomorphic jet coordinates adds at most another \(O(\delta_j)\|s\|_{C^{h+1}}\) term. Equation (7) absorbs this term and proves (6). \(\square\)

### Consequence for compact sections

When \(X_j\) is compact, equip \(V_j=H^0(X_j,L_j)\) with the norm obtained by integrating on the transported \(K\). This is a genuine norm: a holomorphic section vanishing on its interior vanishes identically on the connected manifold. Let

\[
T_j:V_j\longrightarrow J_{X_j}^h(L_j)_{x_j}
\tag{10}
\]

be evaluation. Equation (6) says \(\|T_j^*\lambda_j\|\le B\delta_j\). Hence its smallest target-side singular value is at most \(B\delta_j\); a nonsurjective map has singular value zero by this convention.

If \(T_j\) is surjective and \(R_j\) is any right inverse, choose a unit jet \(\eta_j\) on which the unit covector \(\lambda_j\) has value one. Then

\[
1=\bigl|\lambda_j(T_jR_j\eta_j)\bigr|
\le B\delta_j\|R_j\eta_j\|_{L^2(K)},
\]

and consequently

\[
\boxed{\|R_j\|_{L^2(K)}\ge(B\delta_j)^{-1}.}
\tag{11}
\]

The same lower bound holds for the full global \(L^2\) norm, which is larger. In particular, no choice of a basis of sections repairs the divergence.

For order \(q\ge h\), the same argument uses the \(q+1-h\) dimensional annihilator of \(H^0(C,M)\) inside the tangential \(q\)-jet space. The min–max principle gives at least \(q+1-h\) target-side singular values tending to zero. Only the order-\(h\) version is needed below.

## The polarization supplies bundle convergence

In the actual compact Kähler application, the bundle convergence used above follows on each fixed compact smooth domain from convergence of the integral Kähler forms, after passing to a subsequence and choosing unitary gauges. It is not a separate hypothesis about global section spaces.

Indeed, choose a Hermitian metric on each \(L_j\) whose Chern connection \(\nabla_j\) has curvature

\[
F_{\nabla_j}=-2\pi i\omega_j.
\]

Such a metric exists by the compact Kähler \(\partial\bar\partial\)-lemma, because \([\omega_j]=c_1(L_j)\). On a fixed compact smooth domain, convergence of the curvature periods makes the free part of the integral first Chern class eventually constant. Its torsion part has finitely many possibilities. Pass to a subsequence, identify the underlying Hermitian bundles, and fix one reference connection \(\nabla^0\).

The differences of curvature from \(F_{\nabla^0}\) are exact. A fixed Hodge-theoretic right inverse to \(d\) on exact two-forms supplies smoothly converging one-form corrections. After subtracting them from \(\nabla_j-\nabla^0\), the residual one-forms are closed. Modulo unitary gauges, their classes lie in the compact torus

\[
H^1(K,\mathbf R)\big/2\pi H^1(K,\mathbf Z).
\]

Choose convergent representatives in this torus and remove their exact parts by gauges. The resulting unitary connections converge smoothly; for a domain with boundary one uses the usual absolute Hodge boundary condition. Applying this on a slightly larger fixed domain gives all the convergence needed on the single neighborhood used in (6).

Together with \(J_j\to J_\infty\), connection convergence gives convergence of \(\nabla_j^{0,1}=\bar\partial_{L_j}\). The limiting operator is integrable because its curvature is of type \((1,1)\). In particular, the limiting fiber degree and the jet estimate refer to the actual limiting polarization, including any limiting flat twist.

This compactness argument controls the bundles and their equations. It supplies no right inverse for jet evaluation on the global holomorphic sections.

## A compact polarized construction

Take three fixed square elliptic curves \(E,F_2,F_3\), each with area-one flat form. Let \(n\to\infty\) through integers coprime to \(3\), and begin with the product polarization

\[
A_n^0=E\times F_2\times F_3,
\qquad
L_n^0=\mathcal O_E(3[0])\boxtimes
\mathcal O_{F_2}(n[0])\boxtimes
\mathcal O_{F_3}(n[0]).
\tag{12}
\]

For \(n\ge3\), each factor line bundle is very ample, so the product line bundle is very ample. Its polarization type is

\[
(d_1,d_2,d_3)=(1,n,3n).
\tag{13}
\]

For example, the elementary divisors of the diagonal alternating form with blocks of sizes \(3,n,n\) satisfy \(d_1=\gcd(3,n,n)=1\), \(d_1d_2=\gcd(3n,3n,n^2)=n\), and \(d_1d_2d_3=3n^2\). In particular its integral first Chern class is primitive.

Consider arbitrarily small polarized complex-structure deformations of this product. Two properties can be imposed simultaneously:

* The deformed abelian variety has Néron–Severi group generated by the primitive polarization. Indeed, outside a countable union of proper Hodge loci, the only rational alternating forms remaining of type \((1,1)\) are multiples of the given polarization. A fixed additional rational form cannot be of type \((1,1)\) for every compatible complex structure: its associated endomorphism would have to commute with all such complex structures and hence be scalar.
* The Seshadri lower bound in (1) holds. [Bauer, *Seshadri constants and periods of polarized abelian varieties*, Theorem 1.1(b)](https://arxiv.org/pdf/math/9806139#page=4) gives
    \(\varepsilon(L)\ge\frac14(2L^3)^{1/3}\) outside a countable union of proper closed algebraic subsets of the fixed-type moduli space.

The complement of the combined countable exceptional set meets every analytic neighborhood, by the Baire theorem in a local period chart. Very ampleness is open and already holds at the product. Thus the deformations may be chosen as small as prescribed while retaining very ampleness, Néron–Severi rank one, and the displayed lower bound. Write them as \((A_n,L_n)\).

This uses Néron–Severi rank one, not the stronger equality \(\operatorname{Pic}(A_n)/\mathrm{tors}=\mathbf Z[L_n]\): the connected Picard variety is nonzero.

## Smooth pointed convergence of complete metrics

The metric convergence can be seen without an existence theorem for noncompact Ricci-flat metrics. On the fixed real torus \(\mathbf R^6/\mathbf Z^6\), use

\[
\omega_n=3\,dx_1\wedge dy_1
+n\,dx_2\wedge dy_2+n\,dx_3\wedge dy_3.
\tag{14}
\]

Let \(J^0\) be the product complex structure, and choose the preceding polarized deformation \(J_n\) so that

\[
\|J_n-J^0\|_{g_n^0}\longrightarrow0,
\qquad g_n^0=\omega_n(\,\cdot,J^0\,\cdot).
\tag{15}
\]

All these tensors are translation invariant. Therefore

\[
g_n=\omega_n(\,\cdot,J_n\,\cdot)
\tag{16}
\]

is a flat Kähler metric on the compact torus \(A_n\), represents the integral polarization, and is complete. For each fixed ball in \(\mathbf C^2\), the maps

\[
\left([x_1,y_1],z_2=u_2+iv_2,z_3=u_3+iv_3\right)
\longmapsto
\left([x_1,y_1],
\left[\frac{u_2}{\sqrt n},\frac{v_2}{\sqrt n}\right],
\left[\frac{u_3}{\sqrt n},\frac{v_3}{\sqrt n}\right]\right)
\tag{17}
\]

embed \(E\times B_R\) for all sufficiently large \(n\). Their pullbacks of \(\omega_n\) are exactly the product of the area-three form on \(E\) and the standard form on \(\mathbf C^2\). Equation (15) gives convergence of the pulled-back complex structures and metrics. Derivatives converge as well, since all lifted tensors are constant. This proves smooth polarized pointed convergence to (2).

For line-bundle convergence, fix on the real torus a prequantum Hermitian line bundle with connection of curvature \(-2\pi i\omega_n\). Its \((0,1)\)-part for each compatible \(J_n\) defines the holomorphic bundle \(L_n\); integrability follows because the curvature is \((1,1)\). The connections can be chosen with a fixed degree-three factor along \(E\). Under (17), their restrictions converge, after gauge choices on the simply connected transverse balls, to the product connection with the same elliptic factor. Thus the bundle and its holomorphic-section operators have the convergence used in the local lemma. Parallel holomorphic volume forms can also be normalized to converge.

The limit is complete, has quartic large-radius volume growth, and has covering compact elliptic fibers of fixed degree three. Its curvature and Chern mass vanish. These facts are compatible with all the convergence assertions above.

## Curve degree and jet order in the approximant

On an abelian variety, translations preserve the numerical class of a polarization, so its Seshadri constant is independent of the point. For any irreducible curve \(D\subset A_n\), choose a smooth point \(x\in D\). The definition of the Seshadri constant gives

\[
L_nD\ge\varepsilon(L_n;x)\operatorname{mult}_xD
=\varepsilon(L_n)
\ge\frac14(36n^2)^{1/3}.
\tag{18}
\]

Thus there is no bounded-degree curve of any genus on these approximants once \(n\) is large. They also contain no elliptic curve at all: Néron–Severi rank one makes \(A_n\) simple, since a nontrivial abelian quotient would pull an ample bundle back to a nonzero nef nonample class; and an elliptic curve in an abelian variety is a translate of an elliptic abelian subvariety.

Let \(k_0(A_n,L_n)\) be the first generically defective complete jet order. The proof of [the Seshadri–jet comparison](primitive-seshadri-mobility.md#the-jet-comparison) uses only \(K_{A_n}=0\), dimension three, and ampleness for its upper inequality. It gives

\[
k_0(A_n,L_n)\ge\varepsilon(L_n)-3
\ge\frac14(36n^2)^{1/3}-3\longrightarrow\infty.
\tag{19}
\]

In fact, every fixed finite jet order is generated at every point for all sufficiently large \(n\), by the same blowup and Kodaira-vanishing argument. The order-three jet map therefore eventually is surjective, while the degree-three limiting elliptic fiber forces the right-inverse norms in (11) to diverge. This realizes the distinction in a sequence of actual compact polarized manifolds, strengthening the general conditioning warning in [the exact-bubble note](primitive-exact-bubble-obstruction.md#finite-jets-on-the-stein-bubble).

## The remaining input in the strict branch

For the classified nonflat limit \(U_m=(Y_{A_{m-1}}\times E)/\mu_m\), the verified integral period and Chern cost give a covering elliptic fiber of degree \(1\le h\le16\). The preceding gauge argument puts the actual polarization bundles and their operators in the local convergence setting after passing to a subsequence. Thus (6) applies on a neighborhood of any such fiber.

Consequently, a uniform bound for right inverses of the actual compact order-sixteen jet maps, measured on such a neighborhood, would exclude an unbounded-first-defect sequence through this limit. It would do so without constructing curves in the approximants. This is an additional analytic estimate, not a consequence of algebraic jet surjectivity. The flat example shows that it cannot follow from the weaker package of hypotheses listed after (2).

The alternative remains a curve-persistence theorem using the strict compact Calabi–Yau geometry. The [Hamiltonian suspension countermodel](primitive-elliptic-persistence-obstruction.md) already excludes a purely local argument; the compact example here also excludes substituting compactness alone for a quantitative estimate. No argument in this note transfers the covering family for the nonflat \(U_m\) under the full hypotheses, and no actual compact strict-Calabi–Yau countermodel is constructed.

## Thirty-second-batch continuation

The [Chern Green estimate](primitive-elliptic-chern-green.md) and [exact potential identity](primitive-elliptic-chern-potential.md) show that compact harmonic-kernel vanishing does not yield the uniform inverse required here: an actual ALE–elliptic limit forces logarithmic Green-norm growth. A [smooth strict quintic comparison](primitive-strict-elliptic-obstruction.md) has primitive very ample polarization, trivial elliptic normal bundle and surjective ambient first-order curve obstruction. Its Chern pairing is fifty; it does not resolve the pairing-twelve case or assert absence of all nearby or ramified curves.

## Thirty-third-batch continuation

The [harmonic-residue calculation](primitive-elliptic-harmonic-residue.md) removes a smooth decaying homogeneous primitive remainder on the classified complete limit, but does not control the compact potentials' nondecaying boundary modes. The [integral budget](primitive-elliptic-integral-budget.md) permits exactly fifty-three pairs \((m,h)\), with the unique mass-saturated pair \((2,16)\); ordinary integral \(c_2\) of the noncompact model vanishes, and its positive Chern cost is a boundary transgression. The [cup-product calculation](primitive-elliptic-brauer-obstruction.md) forces nonzero compact \(2\)-primary Brauer torsion for odd \(h\) and even \(m\), and order divisible by four when \(m=4\). Absence of \(2\)-primary torsion reduces the list to thirty-three pairs, but that absence is an additional hypothesis. These restrictions do not give the required uniform jet inverse or compact curve persistence.

## Thirty-fourth-batch continuation

At the unique saturated pair \((m,h)=(2,16)\), [actual expanding model cores](primitive-elliptic-saturation-cap.md) exhaust the Chern cost and leave complement \(L^2\) energy tending to zero. Nonzero Euler characteristic then forces curvature escape and collapse of all fixed-radius complement balls far from the cores. The Euler-zero case remains. A shrinking complete full quartic TALE limit is separately excluded even after local unwrapping by [ordinary integral-period transport](primitive-unwrapped-period-transport.md). Neither statement supplies such a limit, a finite covering-limit energy bound, a flat completion of the complement or compact curve persistence.
