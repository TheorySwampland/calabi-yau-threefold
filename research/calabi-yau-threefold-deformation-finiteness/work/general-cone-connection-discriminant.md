# Cone connection and base discriminant

Date: 2026-10-27. Status: a general Chern-class obstruction for connections on punctured line bundles, and a quotient consequence for cones over smooth rational surfaces. The deductions await independent mathematical review. No specialization of a connection through an arbitrary crepant exceptional divisor is proved, and the general all-Schur-MCM quotient problem remains open.

This note supplies a geometric obstruction complementary to the [Jacobian-jet criterion](general-cotangent-tower-stabilization.md). It uses the actual tangent bundle of a punctured cone. Neither differential simplicity nor flatness, torsion freeness, or preservation of a volume form is assumed in the main calculation.

## Result

Let \(S\) be a smooth connected projective complex surface, let \(L\) be ample, and put

\[
\pi:P=\operatorname{Tot}(L^{-1})\setminus S\longrightarrow S,
\qquad \ell=c_1(L).
\tag{CD1}
\]

If \(T_P\) admits an algebraic connection, then

\[
\boxed{c_1(S)^2\geq3c_2(S).}
\tag{CD2}
\]

The same conclusion holds for a holomorphic connection on \(P\). In addition, \(c_1(S)\) must be a rational multiple of \(\ell\).

If \(S\) is rational, (CD2) forces \(S\simeq\mathbf P^2\). Consequently the full section-ring cone

\[
X=\operatorname{Spec}\bigoplus_{m\geq0}H^0(S,L^m)
\tag{CD3}
\]

is a finite cyclic quotient of \(\mathbf C^3\): on \(\mathbf P^2\), write \(L=\mathcal O(a)\), so its section ring is the \(a\)-th Veronese ring.

For an isolated Gorenstein canonical cone of the form (CD3), with smooth rational base \(S\ne\mathbf P^2\), the connection defect therefore satisfies

\[
\boxed{
d_{2,1}=\ell\operatorname{Ext}^1_R(E_{2,1},R)>0.
}
\tag{CD4}
\]

Here \(R\) is the vertex local ring in the geometric category and \(E_{2,1}\) is the Schur module from the [local connection construction](general-schur-defect-connection.md#local-connection). Thus the all-Schur-MCM premise cannot occur at such a cone, including when the cone is not differentially simple.

## Atiyah extension

The invariant tangent bundle of the principal \(\mathbf G_m\)-bundle \(P\to S\) descends to the rank-three Atiyah extension \(A_L\):

\[
0\longrightarrow\mathcal O_S
\longrightarrow A_L
\longrightarrow T_S
\longrightarrow0,
\qquad T_P\simeq\pi^*A_L.
\tag{CD5}
\]

Its dual is the weight-zero part of the cotangent sequence:

\[
0\longrightarrow\Omega_S^1
\longrightarrow A_L^*
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{CD6}
\]

Up to the harmless sign convention for the principal action, the extension class in (CD6) is \(\ell\in H^1(S,\Omega_S^1)\). This follows directly by comparing the local forms \(dt_i/t_i\): their differences are \(d\log g_{ij}\), for the transition functions of \(L\).

Write \(a(E)\in H^1(S,\Omega_S^1\otimes\operatorname{End}E)\) for the normalized Atiyah class, so

\[
\operatorname{tr}a(E)=c_1(E),
\qquad
\operatorname{tr}(a(E)^2)=2\operatorname{ch}_2(E).
\tag{CD7}
\]

The vanishing obstruction for a connection, its functoriality, and the Chern-class interpretation are the standard results of [Atiyah, *Complex analytic connections in fibre bundles*, §2 and §5](https://www.ams.org/journals/tran/1957-085-01/S0002-9947-1957-0086359-5/S0002-9947-1957-0086359-5.pdf).

A connection on \(T_P=\pi^*A_L\) makes the pullback of \(a(A_L)\), mapped into \(\Omega_P^1\), vanish. Since \(\pi\) is affine and the weight-zero part of \(\pi_*\Omega_P^1\) is \(A_L^*\), it follows that \(a(A_L)\) lies in the kernel of

\[
H^1(S,\Omega_S^1\otimes\operatorname{End}A_L)
\longrightarrow
H^1(S,A_L^*\otimes\operatorname{End}A_L).
\tag{CD8}
\]

For holomorphic connections the same weight-zero projection is obtained by averaging over the compact circle in the fiber action. In local Laurent expansions it retains the zero coefficient, and it commutes with the Čech differential; thus the kernel statement is unchanged.

Tensoring (CD6) with \(\operatorname{End}A_L\) and taking cohomology identifies the kernel in (CD8) with the image of its connecting map. Therefore there is a global endomorphism \(B\in H^0(S,\operatorname{End}A_L)\) such that

\[
\boxed{a(A_L)=\ell\otimes B.}
\tag{CD9}
\]

The sign of the extension class has been absorbed into \(B\). No claim that \(B\) is scalar is needed. In particular this argument does not assume that an invariant affine connection is automatically a radiant or Thomas connection, or that it descends to a projective connection on \(S\).

## Eigenvalue and Chern inequality

The coefficients of the characteristic polynomial of \(B\) are global functions on connected projective \(S\), hence constants. Its distinct generalized eigenspaces consequently give a direct-sum decomposition into vector subbundles

\[
A_L=\bigoplus_\lambda A_\lambda,
\qquad r_\lambda=\operatorname{rank}A_\lambda,
\qquad \sum_\lambda r_\lambda=3.
\tag{CD10}
\]

The projectors are polynomials in \(B\). Naturality of the Atiyah class under direct sums restricts (CD9) to each summand. Taking its trace gives

\[
c_1(A_\lambda)=r_\lambda\lambda\ell.
\tag{CD11}
\]

Since \(L\) is ample,

\[
\lambda=
\frac{c_1(A_\lambda)\cdot\ell}{r_\lambda\ell^2}
\in\mathbf Q\subset\mathbf R.
\tag{CD12}
\]

Nilpotent parts have zero trace in both the first and second powers. Set

\[
b_1=\operatorname{tr}B=\sum_\lambda r_\lambda\lambda,
\qquad
b_2=\operatorname{tr}(B^2)=\sum_\lambda r_\lambda\lambda^2.
\tag{CD13}
\]

Weighted Cauchy–Schwarz gives \(b_2\geq b_1^2/3\). On the other hand, (CD5), (CD7), and (CD9) give

\[
c_1(S)=b_1\ell,
\qquad
c_1(S)^2-2c_2(S)=b_2\ell^2.
\tag{CD14}
\]

It follows that

\[
c_1(S)^2-2c_2(S)
\geq\frac13c_1(S)^2,
\tag{CD15}
\]

which is (CD2). This proof only uses the Atiyah obstruction and positivity of \(\ell^2\), and permits arbitrary curvature and arbitrary Jordan form of \(B\).

For rational \(S\), Noether's formula is \(c_1^2+c_2=12\), so (CD2) gives \(c_1^2\geq9\). A smooth rational surface has \(c_1^2\leq9\), with equality only for \(\mathbf P^2\): its minimal model is \(\mathbf P^2\), with square nine, or a ruled rational surface, with square eight, and each point blowup decreases the square by one. This proves the quotient conclusion.

## Vertex defect

For a normal cone over a smooth polarized base, the complement of the vertex is the punctured line bundle (CD1). Suppose that the cone is Gorenstein canonical. Let \(A=\bigoplus_{m\geq0}H^0(S,L^m)\) be its graded ring and \(M_{2,1}\) its graded reflexive Schur module, whose vertex localization is \(E_{2,1}\). These tensor modules are locally free off the vertex, and

\[
H^1(P,\mathcal K)
=H^2_{A_+}(M_{2,1}),
\qquad
\mathcal K=
\ker\bigl[\operatorname{Sym}^2\Omega_P^1\otimes T_P
\to\Omega_P^1\bigr].
\tag{CD16}
\]

Graded local duality identifies the graded dual of this local-cohomology module with \(\operatorname{Ext}^1_A(M_{2,1},A)\), up to the canonical grading shift. The latter is supported only at the vertex. Vanishing at the vertex local ring therefore makes (CD16) zero globally. The torsor of torsion-free volume-preserving connections then has a global section, by the existing connection construction. Applying (CD2) gives (CD4).

The same reasoning also shows that a connection already given on an analytic punctured vertex neighborhood forces the global Atiyah obstruction to vanish: the obstruction module has finite length at the vertex, and localization followed by analytic or completed faithfully flat base change detects it. Thus the cone obstruction is local at its vertex, even though its proof uses the compact base.

## Crepant boundary

For the anticanonical cone over a smooth del Pezzo surface, the vertex blowup is \(\operatorname{Tot}(K_S)\to X\), a smooth projective crepant resolution. The preceding argument excludes a punctured tangent connection for every such base except \(\mathbf P^2\), without inspecting individual defining equations. In particular it explains why the cubic-surface cone's failure of differential simplicity cannot produce the missing all-Schur-MCM example.

There is no established passage from an arbitrary smooth projective crepant resolution to this cone situation. Even if a smooth exceptional divisor has normal bundle \(K_S\), its punctured formal neighborhood need not be the punctured normal bundle. A connection on the original puncture can have polar terms along the divisor; their transformation laws can mix with the higher terms of the neighborhood. Taking a naive degree-zero coefficient therefore need not produce a connection on the normal cone. Existence of a connection on a general deformation likewise does not imply existence on its special fiber.

Controlling this polar specialization, or obtaining a corresponding inequality directly on the crepant exceptional fiber, remains the missing generalization. The result proves a structural cone obstruction, not detectability of the Jacobian ideal for an arbitrary canonical germ.
