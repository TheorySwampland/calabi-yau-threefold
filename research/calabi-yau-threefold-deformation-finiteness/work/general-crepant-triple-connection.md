# An orbifold root beyond a triple crossing

Continuation: [the actual plt-root construction](general-crepant-plt-root.md), with [weighted pole extension](general-crepant-weighted-residue.md), proves the quotient criterion for SNC crepant support with arbitrary triple intersections, assuming cotangent MCM and the actual algebraic tangent connection. Reducible non-SNC and nonnormal extraction remain open.

Date: 2026-10-27. Status: a new weighted-uniformization theorem allowing divisorial stabilizers, subject to independent mathematical review. The proof uses the divisible-curve theorem of Lehmann–Tanimoto and a flat connection along the Atiyah Lie algebroid. It extends the root criterion to the orbifold surface required after contractions through a triple crossing. It does not construct those contractions for an arbitrary exceptional fiber.

## Result

Let \(\mathcal S\) be a connected smooth effective proper complex Deligne–Mumford surface with projective coarse space \(S\). Allow nontrivial stabilizers along divisors. Assume

\[
-K_{\mathcal S}\text{ is ample}.
\tag{TC1}
\]

Equivalently, writing \(\Delta=\sum_i(1-1/m_i)D_i\) for the coarse branch boundary, the pair \((S,\Delta)\) is klt and \(-(K_S+\Delta)\) is ample. Let

\[
\kappa=c_1(K_{\mathcal S}),
\qquad
0\longrightarrow\mathcal O_{\mathcal S}
\longrightarrow A=\operatorname{At}(K_{\mathcal S})
\xrightarrow{\sigma}T_{\mathcal S}
\longrightarrow0
\tag{TC2}
\]

be the canonical extension, with its Atiyah Lie algebroid structure. Fix the sign of the central generator so that the extension class is \(\kappa\).

**Orbifold-root theorem.** If an endomorphism \(B\) satisfies

\[
\boxed{a(A)=\kappa\otimes B,}
\tag{TC3}
\]

then \(\mathcal S\) has a connected finite representable étale universal cover

\[
\boxed{\mathbf P(a_1,a_2,a_3)\longrightarrow\mathcal S,}
\tag{TC4}
\]

where \(a_i>0\) and \(\gcd(a_1,a_2,a_3)=1\). The source is the weighted projective stack. The weights need not be pairwise coprime. On this cover,

\[
A\simeq\bigoplus_i\mathcal O(a_i),
\qquad
B=\operatorname{diag}\left(-\frac{a_1}{d},-\frac{a_2}{d},-\frac{a_3}{d}\right),
\qquad d=a_1+a_2+a_3.
\tag{TC5}
\]

In particular this includes \(\mathbf P(1,2,4)\), whose divisorial \(\mu_2\) stabilizer prevents applying the isolated-stabilizer criterion directly. No assertion that a Fano orbifold has covering ordinary very free rational curves is needed.

## Divisible curve and stack tangent

We first prove the positivity input for (TC1). All slopes below are **orbifold slopes**, computed from the Chern classes of bundles on \(\mathcal S\) and a rational polarization on the coarse surface. They are not slopes of the invariant coarse tangent sheaf.

[Lehmann–Tanimoto, Theorem 4.1](https://arxiv.org/pdf/2609.37513v2#page=9) gives a fixed smooth projective curve \(C\) and, for every \(r\geq0\), a divisible relatively \(r\)-free Campana map

\[
s:C\longrightarrow(S,\Delta).
\tag{TC6}
\]

Its image lies in the log smooth locus and can avoid the intersections of branch components and any prescribed codimension-two subset. Divisibility means that every nonzero contact with \(D_i\) is a multiple of \(m_i\). Consequently (TC6) lifts to an actual morphism

\[
h:C\longrightarrow\mathcal S.
\tag{TC7}
\]

Indeed, if \(s^*D_i=m_iZ_i\), the line bundle \(\mathcal O_C(Z_i)\), with its canonical section, supplies the required root of \(s^*(\mathcal O(D_i),s_{D_i})\). Over the indicated open locus, the stack is precisely the corresponding root stack. The same construction works in a covering family after separating the markings by a finite base change.

Let \(\widetilde s:C\to S\times C\) be the graph, with the branch log structure on the first factor and trivial log structure on the second. Its log normal bundle is \(N_{\widetilde s}\). The definition of relative freeness gives

\[
\mu_{\min}(N_{\widetilde s})\geq2g(C)+r.
\tag{TC8}
\]

There is a natural injection

\[
\boxed{N_{\widetilde s}\lhook\joinrel\longrightarrow h^*T_{\mathcal S}}
\tag{TC9}
\]

with torsion cokernel. To verify it, let \(x=0\) be one branch component of multiplicity \(m\), and choose a parameter \(t\) at a contact point of order \(q=km\). Up to units, \(x\circ s=t^q\), while the stack coordinate \(u\), with \(u^m=x\), pulls back to \(t^k\). The graph log-normal bundle maps into \(s^*T_S\) with normal-direction image

\[
t^{q-1}\mathcal O_C\,\partial_x.
\tag{TC10}
\]

The image of \(h^*T_{\mathcal S}\) in the same coarse tangent bundle is

\[
t^{q-k}\mathcal O_C\,\partial_x.
\tag{TC11}
\]

The inclusion follows from \(k\geq1\); the cokernel length in this direction is \(k-1\). Tangential directions are unchanged. Intrinsically, the map is induced by the logarithmic tangent map and \(-dh\) on the two summands defining the graph normal bundle. They cancel on the logarithmic tangent of the domain, so the local injections glue. The graph normal construction is the one in [Chen–Lehmann–Tanimoto, §2.2–2.3](https://arxiv.org/pdf/2406.04991#page=8).

A positive elementary modification on a curve cannot decrease the minimum quotient slope. Therefore

\[
\mu_{\min}(h^*T_{\mathcal S})\geq2g(C)+r.
\tag{TC12}
\]

Choose \(r\geq1\) and a covering family of such maps, with fixed numerical curve class \(\beta\). For every torsion-free quotient \(T_{\mathcal S}\twoheadrightarrow Q\), a general member avoids its nonfree locus, and (TC12) gives a uniform positive lower bound

\[
\mu_\beta(Q)\geq\delta>0.
\tag{TC13}
\]

The moving class \(\beta\) is nef on the coarse surface. Fix an ample rational divisor \(H_0\), and let \(c=\mu_{\min,H_0}(T_{\mathcal S})\). Since \(S\) is a quotient surface, it is \(\mathbf Q\)-factorial, so we may regard \(\beta\) as a rational divisor class. For sufficiently small positive rational \(\epsilon\),

\[
H=\beta+\epsilon H_0\text{ is ample},
\qquad
\mu_H(Q)\geq\delta+\epsilon c>0.
\tag{TC14}
\]

We have proved

\[
\boxed{\mu_{\min,H}(T_{\mathcal S})>0
\text{ for some ample rational }H.}
\tag{TC15}
\]

This uses actual divisible maps and a calculation of their tangent bundles. It does not identify a Campana contact condition \(q\geq m\) with the stronger divisibility condition \(m\mid q\).

## Positive canonical extension

The sequence (TC2) and (TC15) first imply \(\mu_{\min,H}(A)\geq0\). In fact

\[
\boxed{\mu_{\min,H}(A)>0.}
\tag{TC16}
\]

Suppose otherwise and let \(Q\) be the final Harder–Narasimhan quotient, semistable of slope zero. If the composite \(\mathcal O\to A\to Q\) vanishes, then \(Q\) is a quotient of \(T_{\mathcal S}\), contradicting (TC15). Otherwise saturate the image of \(\mathcal O\) in \(Q\). The resulting line has an effective divisorial correction and hence nonnegative degree. Semistability of \(Q\) forces degree zero. Because \(H\) is ample, that effective correction is zero.

If \(\operatorname{rk}Q>1\), the remaining quotient has slope zero and is a quotient of \(T_{\mathcal S}\), again impossible. Thus \(\operatorname{rk}Q=1\). Its reflexive hull is \(\mathcal O\); the nonzero map from \(\mathcal O\) has no divisorial zero, so normality makes it an isomorphism and \(Q=\mathcal O\).

But dualizing (TC2) gives

\[
0\longrightarrow H^0(\Omega^1_{\mathcal S})
\longrightarrow\operatorname{Hom}(A,\mathcal O)
\longrightarrow\mathbb C
\xrightarrow{\ \kappa\ }H^1(\Omega^1_{\mathcal S}).
\tag{TC17}
\]

The first term vanishes by (TC15), and \(\kappa\neq0\) because \(-K_{\mathcal S}\) is ample. Therefore \(\operatorname{Hom}(A,\mathcal O)=0\), the required contradiction.

We use the characteristic-zero Harder–Narasimhan tensor rules for orbifold bundles, obtained on an adapted cover; in particular, the tensor product of semistable bundles is semistable and maximum slopes add. See [Campana, §4](https://arxiv.org/pdf/1607.07829#page=22) for the corresponding orbifold and equivariant slope formalism.

## Connection along the canonical algebroid

An \(A\)-connection on a bundle \(V\) is an operator with symbol given by the anchor \(\sigma:A\to T_{\mathcal S}\). Equivalently, it is an \(\mathcal O\)-linear anchor-compatible map

\[
\nabla:A\longrightarrow\operatorname{At}(V).
\tag{TC18}
\]

The central copy of \(\mathcal O\) in (TC2) acts by an endomorphism, called its vertical residue. The usual comparison of extension classes says that an \(A\)-connection with prescribed vertical residue \(D\) exists exactly when

\[
a(V)=\kappa\otimes D.
\tag{TC19}
\]

This is initially an assertion about extensions of vector bundles; flatness is not part of (TC19). The Lie algebroid bracket on \(A=\operatorname{At}(K)\) subsequently defines the curvature

\[
R_\nabla\in
H^0\bigl(\mathcal S,\Lambda^2A^*\otimes\operatorname{End}V\bigr).
\tag{TC20}
\]

Since the characteristic polynomial of \(B\) is constant, write

\[
A=\bigoplus_\lambda A_\lambda,
\qquad
B_\lambda=\lambda I+N_\lambda,
\tag{TC21}
\]

where each \(N_\lambda\) is nilpotent. For \(V=A_\lambda\), (TC3) and (TC19) give an \(A\)-connection with vertical residue \(B_\lambda\).

Its Harder–Narasimhan filtration is preserved. Indeed, for the maximal destabilizing subsheaf \(V_1\), the second fundamental form is an \(\mathcal O\)-linear map

\[
V_1\longrightarrow A^*\otimes(V/V_1).
\tag{TC22}
\]

The maximum slope of the target is smaller than \(\mu(V_1)\), by (TC16) and the strict HN slope inequality. Hence (TC22) vanishes. Induction gives the same statement for every HN step.

On the complement of a finite set, each HN quotient \(V_j\) therefore carries an induced \(A\)-connection. Its vertical residue has trace \(\lambda\operatorname{rk}V_j\). Taking determinant in (TC19) yields

\[
c_1(V_j)=\lambda\operatorname{rk}(V_j)\,\kappa.
\tag{TC23}
\]

The identity extends across the finite omitted set: determinants extend, and the restriction map on \(H^1(\Omega^1_{\mathcal S})\) is injective by depth two. Consequently all HN quotients have the same slope. Thus \(V=A_\lambda\) is semistable.

Its endomorphism bundle is semistable of slope zero. Equation (TC16) now gives

\[
\mu_{\max,H}
\bigl(\Lambda^2A^*\otimes\operatorname{End}(A_\lambda)\bigr)
\leq-2\mu_{\min,H}(A)<0.
\tag{TC24}
\]

There is no nonzero global section of this bundle. The actual curvature (TC20) therefore vanishes:

\[
\boxed{\text{Each }A_\lambda\text{ has a flat }A\text{-connection
with vertical residue }B_\lambda.}
\tag{TC25}
\]

This proves flatness directly, without a Bogomolov equality argument. Taking the trace of (TC19) and using that \(A_\lambda\) is a direct quotient of the positive bundle \(A\) also gives

\[
\lambda=
\frac{\mu_H(A_\lambda)}{\kappa\cdot H}\in\mathbf Q_{<0}.
\tag{TC26}
\]

Nilpotent residues have not yet been discarded.

## Finite fiber monodromy

The orbifold fundamental group of \(\mathcal S\) is finite. This follows from [Lehmann–Tanimoto, Theorem 1.7 and §5](https://arxiv.org/pdf/2609.37513v2#page=10); the group of the smooth stack is a quotient of the group defined on the coarse log smooth locus by the branch meridian relations.

Let

\[
p:P=K_{\mathcal S}^{\times}\longrightarrow\mathcal S
\tag{TC27}
\]

be the complement of the zero section. Its orbifold fundamental group is finite as well. Here is a topological proof which does not assume that \(\mathcal S\) is developable.

Pass to the finite universal orbifold cover \(\widetilde{\mathcal S}\). Its classifying space is simply connected. The pullback of \(c_1(K_{\mathcal S})\) is nonzero in rational cohomology; for example its square is positive and is multiplied by the finite covering degree. By the Hurewicz theorem, this Chern class pairs nontrivially with \(\pi_2(\widetilde{\mathcal S})\). The homotopy exact sequence of the circle bundle gives

\[
\pi_2(\widetilde{\mathcal S})
\xrightarrow{\ c_1(K)\ }\mathbf Z
\longrightarrow\pi_1^{\mathrm{orb}}(K_{\widetilde{\mathcal S}}^{\times})
\longrightarrow0.
\tag{TC28}
\]

The first map has nonzero image, so the middle quotient is finite. Restoring the finite base cover proves

\[
\boxed{\pi_1^{\mathrm{orb}}(P)\text{ is finite}.}
\tag{TC29}
\]

There is a canonical isomorphism \(p^*A\simeq T_P\). Thus the flat \(A\)-connection in (TC25) pulls back to a flat ordinary connection on \(p^*A_\lambda\). Its monodromy around a fiber circle is

\[
\exp(-2\pi iB_\lambda),
\tag{TC30}
\]

with the conventional sign for parallel transport. By (TC29), this matrix has finite order. Its unipotent part is therefore trivial, forcing

\[
N_\lambda=0.
\tag{TC31}
\]

The induced projective \(A\)-connection on \(\mathbf P(A_\lambda)\) now has zero vertical action. It descends through \(A\to T_{\mathcal S}\) to an ordinary flat principal \(\operatorname{PGL}\)-connection on the base stack. Finite base monodromy can be killed by a connected finite representable étale stack cover. On a common such cover,

\[
A_\lambda=L_\lambda^{\oplus\operatorname{rk}A_\lambda}.
\tag{TC32}
\]

Thus both semisimplicity and the line-bundle splitting follow from actual algebroid connections and finite orbifold monodromy.

## Weighted Euler conclusion

Expand (TC32) into three line summands \(L_i\), with \(a(L_i)=\lambda_i\kappa\). Since \(\det A=K^{-1}\), their negative rational eigenvalues satisfy \(\sum_i\lambda_i=-1\). Choose primitive positive integral weights with

\[
\lambda_i=-a_i/d,
\qquad d=\sum_i a_i.
\tag{TC33}
\]

Choose integers \(c_i\) such that \(\sum_i c_ia_i=1\), and put \(L=\bigotimes_iL_i^{c_i}\). Then \(L_i\otimes L^{-a_i}\) has zero Atiyah class. Such a line bundle has a holomorphic connection; its curvature lies in \(H^0(K_{\mathcal S})=0\), so it is flat. Finite orbifold fundamental group lets a further finite étale cover trivialize these three line bundles. Hence

\[
A=\bigoplus_iL^{a_i},
\qquad L^d=K^{-1}.
\tag{TC34}
\]

In particular \(L\) is ample. The nowhere-zero injection \(\mathcal O\to A\) gives sections of \(L^{a_i}\) with no common zero and a morphism

\[
g:\mathcal S'\longrightarrow\mathbf P(a_1,a_2,a_3),
\qquad g^*\mathcal O(1)=L.
\tag{TC35}
\]

The weighted Euler sequence gives \(T_{\mathcal S'}\simeq g^*T_{\mathbf P(a)}\). Faithfulness of tangent inertia makes \(g\) representable; ampleness of \(L\) makes it finite and surjective. This quotient-bundle isomorphism is not asserted to be \(dg\). Instead it trivializes the determinant line containing the actual \(\det(dg)\). That section is generically nonzero in characteristic zero and is therefore a nonzero constant on the proper connected source. Thus \(g\) is étale.

The weighted projective stack has no nontrivial connected finite étale cover: its atlas \(\mathbf C^3\setminus\{0\}\) is simply connected and the connected group \(\mathbf C^*\) cannot permute the finitely many components of a pulled-back cover. Therefore \(g\) is an isomorphism. Composing with the previous covers proves (TC4)–(TC5). This is the same Euler argument as in the [isolated-stabilizer root criterion](general-crepant-stack-root.md#the-weighted-euler-map), with no pairwise-coprimality conclusion once divisorial inertia is allowed.

## An actual crepant application

Suppose a contraction process has actually produced a smooth three-dimensional stack \(\mathcal Z\), a smooth effective Fano Cartier divisor \(\mathcal S\subset\mathcal Z\), and a logarithmic connection on \(T_{\mathcal Z}(-\log\mathcal S)\), with

\[
K_{\mathcal Z}\simeq\mathcal O,
\qquad N_{\mathcal S/\mathcal Z}\simeq K_{\mathcal S}.
\tag{TC36}
\]

Restriction to \(\mathcal S\), followed by the residue exact sequence, gives precisely (TC3), as in the [actual-root argument](general-crepant-stack-root.md#input-from-an-actual-crepant-root). The proof works equally well with divisorial stabilizers. Thus the new theorem identifies that root after a finite étale stack cover, without first eliminating triple points inside smooth crepant models and without transferring an MCM assertion to a birational source.

For a weighted root, \(K_{\mathbf P(a)}=\mathcal O(-d)\). Its normal-bundle contraction has the completed anticanonical section ring

\[
\mathbf C[[u_1,u_2,u_3]]^{\mu_d},
\qquad
\zeta\cdot u_i=\zeta^{a_i}u_i.
\tag{TC37}
\]

In the test case \((a_1,a_2,a_3)=(1,2,4)\), this is the cyclic quotient \(\frac17(1,2,4)\). Identifying an actual neighborhood with this normal bundle, and extending the finite root cover to the contracted threefold germ, require an actual contraction; (TC37) is not inferred merely from an abstract numerical normal class.

**One-root quotient corollary.** Let \((X,x)\) be an isolated locally algebraic Gorenstein canonical threefold germ. Suppose there is an actual proper crepant contraction \(\mathcal Z\to X\) from a smooth effective three-dimensional stack, with entire reduced fiber the smooth effective Fano Cartier divisor \(\mathcal S\), satisfying (TC36). Assume that \(\mathcal Z\setminus\mathcal S\) is isomorphic, as a stack, to the smooth puncture \(X\setminus\{x\}\), and that \(T_{\mathcal Z}(-\log\mathcal S)\) has a logarithmic connection. Then

\[
\boxed{(X,x)\simeq(\mathbf C^3/G,0)
\text{ for a finite }G\subset\operatorname{SL}_3(\mathbf C)
\text{ acting freely off }0.}
\tag{TC37a}
\]

The [root-cover extension and neighborhood proof](general-cotangent-tree-quotient.md#extension-of-the-root-cover-to-the-germ) applies to the weights in (TC4), including those with divisorial inertia. Orbifold tubular neighborhoods extend the finite root cover to an actual étale neighborhood cover. For its root \(\mathcal W=\mathbf P(a_1,a_2,a_3)\), the graded polynomial Čech complex gives \(H^1(\mathcal O_{\mathcal W}(t))=0\) for every integer \(t\). Weighted Euler and Serre duality then give, for \(m\geq1\),

\[
H^1(\mathcal W,T_{\mathcal W}(md))=0,
\qquad
H^1(\mathcal W,\mathcal O_{\mathcal W}((m-1)d))=0.
\tag{TC37b}
\]

These are precisely the successive coordinate-change vanishings identifying the formal neighborhood with \(\operatorname{Tot}K_{\mathcal W}\). Properness, Stein factorization, formal functions, and the cited analytic approximation step therefore produce a finite cover \((X',x')\to(X,x)\), étale on the puncture, with \((X',x')\simeq(\mathbf C^3/\mu_d,0)\) as in (TC37). The absence of stabilizers on the punctured stack forces

\[
\gcd(a_i,d)=1\quad\text{for }i=1,2,3:
\tag{TC37c}
\]

at the \(i\)-th coordinate point, the kernel of the \(\mu_{a_i}\)-action on the normal line \(\mathcal O(-d)\) has order \(\gcd(a_i,d)\). Thus the cyclic smooth cover is also étale off the origin. Its composite with \(X'\to X\) is the universal punctured cover. Normality extends the finite deck action, and the crepant volume form places its linearized group in \(\operatorname{SL}_3\), proving (TC37a).

## Local triple residue

There is a useful local constraint before reaching the root. Let \(p\) be an SNC triple point, with local equations \(x_1x_2x_3=0\), and suppose an actual logarithmic connection has already been obtained on \(F=T_Y(-\log E)\). The vectors

\[
e_i=x_i\partial_{x_i}
\tag{TC38}
\]

form a basis of \(F_p\). For a torsion-free connection preserving an ordinary nowhere-zero volume form, its three residues satisfy

\[
R_ie_j=R_je_i,
\qquad \operatorname{tr}R_i=1.
\tag{TC39}
\]

The first identity is zero torsion; the second follows because the log determinant frame is \(x_1x_2x_3\) times the ordinary determinant frame. At \(p\), the anchor derivative of every holomorphic coefficient vanishes, so

\[
R_\nabla(e_i,e_j)|_p=[R_i,R_j].
\tag{TC40}
\]

Thus the product \(e_i*e_j=R_ie_j\) is commutative, and a flat connection makes it associative. Torsion and volume alone do not force commutation of the residues or a toric chart. The global algebroid positivity argument above supplies a different source of flatness after reaching an actual Fano stack root.

The remaining geometric problem is to construct such a root and transport the connection from a general SNC exceptional fiber. This note removes divisorial inertia as an obstruction to root uniformization; it does not resolve that contraction problem.
