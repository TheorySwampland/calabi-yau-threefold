# Pentagon polarization obstruction

Research date: 2026-10-12. No member with \(n\ge1\) of the mapping-torus family in [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md) can be the actual polarized toric exterior if its meridian is identified with the toric link of the Cremona pentagon interface.

Every global polarization has zero cup form on the entire relative twisted group in that model. The supported map is also forced to be injective by the relative-to-ordinary comparison. Thus a \(2n\)-dimensional real space would embed as a totally isotropic subspace of a Lorentz space, forcing

\[
\boxed{2n\le1.}
\tag{1}
\]

This excludes every positive-genus member, without a charge bound or an independent section-killing argument. The weaker intermediate inequality is \(2n\le u+1\), where \(u=h^0(P,E|_P)\); in this exterior, naturality forces \(u=0\).

This result uses the restriction of an actual global cohomology class to an actual double surface. It requires no global affine structure, no Gross–Siebert reconstruction, and no simple-edge assumption. Its essential comparison hypothesis is stated explicitly below. The local feasible projective pair remains valid; completing it with the prescribed exterior and polarization is what this argument restricts.

[Peripheral-residue-polarization.md](peripheral-residue-polarization.md) extends the result to irregularity-zero double surfaces without the pentagon's logarithmic rigidity. It also annihilates both toric correction terms for finite order-six knot holonomy when the rational surface supplies the actual meridian comparison.

## Geometric setting

Let \(X=\bigcup V_i\) be the central fibre of a projective semistable strict Calabi–Yau threefold degeneration, with inherited rank-three relative logarithmic bundle

\[
E=\Omega^1_{\mathcal X/\Delta}(\log X)|_X.
\]

Let \(P\) be the positive union and \(Z\) the union of the toric components. Use the actual period local system \(\mathscr L\) on the compact toric complement \(M\), as in [polarized-cup-rank.md](polarized-cup-rank.md). A relative ample class has coherent representative in \(H^1(X,E)\) and toric restriction

\[
\kappa_M\in H^1(M;\mathscr L).
\tag{2}
\]

Assume a double surface \(S\subset X\) has the pentagon pair of [cremona-pentagon-interface.md](cremona-pentagon-interface.md):

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\qquad
C=E_1+L_{12}+E_2+L_{23}+L_{14}=-K_S,
\tag{3}
\]

where the points are in general position and \(C\) is the triple boundary. Each \(C_i\) is a rational \((-1)\)-curve, and the five curves form a cycle. Put \(E_S=E|_S\).

Assume also the **toric-link condition**: for each component \(C_i\) of the triple boundary, the third threefold component \(W_i\) containing \(C_i\) is toric. At a node \(p_i=C_i\cap C_{i+1}\), the toric components \(W_i,W_{i+1}\) give the corresponding edge of the link. Thus the whole dual circle of \(C\) maps to the toric dual complex \(K_Z\). Denote this loop by \(\mu\), and identify it with the relevant meridian in \(M\).

Cells and strata are counted with their connected components. If a toric component occurs more than once along the link, the same construction is a cellular loop with its specified occurrences, rather than an assumed embedded circle.

## Surface vanishing

The five classes \([C_i]\) span \(\operatorname{Pic}(S)\otimes\mathbb C\). For example, their cyclic intersection matrix has diagonal entries \(-1\), adjacent entries \(1\), and determinant \(1\), while \(\rho(S)=5\). The logarithmic residue sequence is

\[
0\longrightarrow\Omega_S^1
\longrightarrow\Omega_S^1(\log C)
\longrightarrow\bigoplus_i\mathcal O_{C_i}
\longrightarrow0.
\tag{4}
\]

Because \(S\) is rational,

\[
H^1(S,\Omega_S^1)
=\operatorname{Pic}(S)\otimes\mathbb C,
\qquad H^1(C_i,\mathcal O_{C_i})=0.
\]

The connecting map in (4) sends the standard basis vectors to the boundary Chern classes and is therefore surjective. Hence

\[
H^1(S,\Omega_S^1(\log C))=0.
\tag{5}
\]

The normal-residue sequence for the inherited bundle is

\[
0\longrightarrow\Omega_S^1(\log C)
\longrightarrow E_S
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{6}
\]

Its extension can depend on the normal bundle; splitting is not needed. Equations (5) and \(H^1(S,\mathcal O_S)=0\) imply

\[
\boxed{H^1(S,E_S)=0.}
\tag{7}
\]

In particular every global class in \(H^1(X,E)\), including every relative polarization, restricts to zero on \(S\). This remains true for any normal-residue extension on the same pentagon pair.

## Boundary comparison

Let \(\mathscr E_C\) denote the integral boundary transport system from [log-meridian-normal-monodromy.md](log-meridian-normal-monodromy.md). We record why its degree-one cohomology is the actual coherent restriction target.

On \(C_i\simeq\mathbb P^1\), the logarithmic tangent-direction term is

\[
\Omega_{C_i}^1\bigl(\log\{p_{i-1},p_i\}\bigr)
\simeq\mathcal O_{\mathbb P^1}.
\]

Residue along \(C_i\) gives an extension of this line bundle by \(\mathcal O_{C_i}\), and restriction of (6) adds another \(\mathcal O_{C_i}\). Since \(H^1(\mathbb P^1,\mathcal O)=0\), both extensions split. Therefore

\[
E_S|_{C_i}\simeq\mathcal O_{C_i}^{\oplus3},
\qquad H^1(C_i,E_S|_{C_i})=0.
\tag{8}
\]

Evaluation at either endpoint identifies \(H^0(C_i,E_S|_{C_i})\) with the corresponding fibre. The normalization sequence

\[
0\longrightarrow E_S|_C
\longrightarrow\bigoplus_i E_S|_{C_i}
\longrightarrow\bigoplus_i E|_{p_i}
\longrightarrow0
\tag{9}
\]

consequently computes \(H^1(C,E_S|_C)\) by the two-term complex

\[
\bigoplus_i H^0(C_i,E_S|_{C_i})
\longrightarrow\bigoplus_i E|_{p_i}.
\tag{10}
\]

This is precisely the cellular complex of the dual circle with the evaluation-transport coefficients \(\mathscr E_C\). Hence, with the established period convention,

\[
\boxed{
H^1(C,E_S|_C)
\simeq H^1(S^1;\mathscr E_C\otimes\mathbb C).
}
\tag{11}
\]

Under the toric-link condition, this identification is natural for restriction from the toric union. Indeed, each \(C_i\subset W_i\subset Z\), and \(E|_{W_i}\) is the trivial character bundle. Restriction induces isomorphisms

\[
H^0(W_i,E|_{W_i})
\xrightarrow{\sim}H^0(C_i,E|_{C_i}).
\]

At a node, restriction from the connected toric stratum of \(W_i\cap W_{i+1}\) containing \(p_i\) to the fibre \(E|_{p_i}\) is likewise an isomorphism. These maps commute with the signed restriction differentials of the two normalization complexes. Thus restriction

\[
H^1(Z,E|_Z)\longrightarrow H^1(C,E|_C)
\]

corresponds exactly to pulling back the toric cellular class along the loop \(\mu\). It is not an arbitrary isomorphism between vector spaces of the same dimension.

The two restrictions from \(X\) to \(C\), through \(S\) and through \(Z\), agree. Combining this naturality with (7) gives

\[
\boxed{
\kappa_M|_\mu=0
\quad\text{in }H^1(\mu;\mathscr L).
}
\tag{12}
\]

The calculation proves complex vanishing; the real period structure makes (12) a real vanishing statement as well. In fact (12) holds for every class in the image of \(H^1(X,E)\), without requiring ampleness.

## Mapping-torus consequence

Now assume the exterior with its actual coefficient system and designated meridian is the family in [negative-cup-mapping-torus.md](negative-cup-mapping-torus.md). To avoid confusing the global logarithmic bundle with a coefficient summand, write that local system as

\[
\mathscr L=\mathscr R\oplus\mathbb R e_3,
\]

where \(\mathscr R\) has rank two and is pulled back from the base circle of the mapping torus with monodromy

\[
T=\begin{pmatrix}0&-1\\1&1\end{pmatrix}.
\tag{13}
\]

The meridian \(\mu\) is the base circle at a boundary point of the fibre; the fibre-boundary circle is the longitude. The established calculations give

\[
\begin{aligned}
H^1(M_n;\mathbb R)&=\mathbb R[p^*dt],\\
V_n:=H^1(M_n,\partial M_n;\mathscr L)
&=H^1(M_n,\partial M_n;\mathscr R),\\
\dim V_n&=2n.
\end{aligned}
\tag{14}
\]

Every ordinary class has a unique decomposition

\[
\kappa_M=\beta+s\,p^*[dt]\otimes e_3,
\quad
\beta\in H^1(M_n;\mathscr R),\quad s\in\mathbb R.
\tag{15}
\]

Since \(\det(T-I)=1\), the rank-two system on \(\mu\) has

\[
H^1(\mu;\mathscr R)
=\operatorname{coker}(T-I)=0.
\]

On the trivial summand, restriction sends \(p^*[dt]\) to the generator of \(H^1(\mu;\mathbb R)\). Therefore (12) forces

\[
s=0,
\qquad
\boxed{\kappa_M\in H^1(M_n;\mathscr R).}
\tag{16}
\]

The relative group \(V_n\), its ordinary image, and the actual polarization restriction now all have coefficients in the same rank-two sub-local system. Their exterior coefficient product in rank three is zero. Thus the entire polarized form vanishes:

\[
\boxed{
q_\kappa(a,b)
=\int_{[M_n,\partial M_n]}
a\smile r(b)\smile\kappa_M
=0
\quad\text{for all }a,b\in V_n.
}
\tag{17}
\]

This excludes every possible global polarization producing the proposed negative-definite form, not just its originally selected class \(p^*[dt]\otimes e_3\). That selected class already fails (12).

## Supported injectivity

The geometric composition

\[
H^1(X,\mathcal I_PE)
\longrightarrow H^1(X,E)
\longrightarrow H^1(Z,E|_Z)
\tag{18}
\]

is, under the actual cellular identifications, the relative-to-ordinary map

\[
r:H^1(M,\partial M;\mathscr L)
\longrightarrow H^1(M;\mathscr L).
\tag{19}
\]

Here is the chain-level naturality. The relative normalization for the supported group retains exactly the intersection strata with at least one toric component vertex. Restriction to \(Z\) projects this complex onto the summands whose vertices are all toric. On the dual complex, this is the restriction from compactly supported cochains on \(\mathcal U_K=K\setminus K_P\) to the retract \(K_Z\). The identifications in [toric-supported-real-lift.md](toric-supported-real-lift.md#relative-cellular-identification) turn this into the compact-to-ordinary map, hence (19) after choosing the regular-neighborhood collar. The projection commutes with the differential because a coface of a mixed stratum still has a positive vertex.

In particular, if \(\eta\) denotes the real supported map to smooth-fibre \(H^2\), then

\[
\ker\eta\subseteq\ker r.
\tag{20}
\]

For the mapping torus, the boundary torus is acyclic with coefficients in \(\mathscr R\), since the commuting base-circle monodromy \(T-I\) is invertible. The relative-to-ordinary map for \(\mathscr R\) is therefore an isomorphism. The scalar relative degree-one group is zero by (14). Hence (19) is injective on \(V_n\), and

\[
\boxed{\ker\eta=0,\qquad u=0.}
\tag{21}
\]

This conclusion is forced by the exterior and natural localization maps. It does not require a separately constructed positive union with vanishing sections.

## Hodge contradiction

The actual supported map of [toric-supported-real-lift.md](toric-supported-real-lift.md) and [polarized-cup-rank.md](polarized-cup-rank.md) is

\[
\eta:V_n\longrightarrow H^2(X_t,\mathbb R),
\qquad \dim\ker\eta=u,
\]

and its pullback of the ample Hodge-index form is (17). Consequently \(\eta(V_n)\) is a totally isotropic subspace of a real quadratic space of signature \((1,b_2-1)\). Such a subspace has dimension at most one. It follows that

\[
2n-u\le1.
\]

Together with (21), this proves (1), contradicting \(n\ge1\). Thus the obstruction excludes the entire positive-genus family under the stated interface, exterior, and comparison hypotheses. No estimate on \(c_2(X_t)\cdot H_t\) enters this final contradiction.

## Attachment and scope

Blowing up a centre away from the shared surface \(S\) preserves the local vanishing (7). It need not preserve the toric-link condition. The actual modification in [cremona-section-killing.md](cremona-section-killing.md) kills the compatible section space of a projective partial pair by adding a centre inside an unused opposite section. It makes three vertical boundary surfaces non-toric. Their neighbors in a completed central fibre would belong to the positive union, and these neighbors occur among the link vertices of the original shared surface.

If this happens, the full boundary circle in (11) no longer lies in \(K_Z\). A newly chosen peripheral loop in the enlarged positive union's complement must be compared to (11) before (12) is applied. The existence of the original pentagon inside that union alone does not supply this comparison.

The theorem therefore has two parts with distinct scopes: the vanishing of coherent restriction to the pentagon boundary is unconditional for that surface pair, while the mapping-torus and Hodge consequences require its natural identification with the designated exterior meridian. It proves a genuine polarization obstruction under that identification, without claiming a universal exclusion of all finite exterior representations or all modified completions.
