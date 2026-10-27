# Fibration from a zero-normal K3 endpoint

Date: 2026-10-27. Status: a complete deduction for an actual projective semistable smoothing, pending separate mathematical review. One numerically trivial endpoint normal forces the nearby smooth Calabi–Yau threefolds to admit a fibration. The conclusion applies to the whole path, without a bound on its other endpoint or its internal defect.

## Statement

Let

\[
\pi:\mathcal X\longrightarrow(B,0)
\tag{1}
\]

be a projective algebraic semistable degeneration over a smooth pointed complex curve. Suppose that its connected central fibre has a path decomposition

\[
X_0=V_0\cup_{S_1}V_1\cup\cdots\cup_{S_r}V_r,
\qquad r\ge1,
\tag{2}
\]

where the components are smooth, the double surfaces are K3 surfaces, and there are no triple intersections. Assume

\[
\omega_{X_0}\simeq\mathcal O_{X_0},
\qquad
K_{X_b}\simeq\mathcal O_{X_b},
\qquad
h^1(X_b,\mathcal O_{X_b})
=h^2(X_b,\mathcal O_{X_b})=0
\quad(b\ne0).
\tag{3}
\]

If the endpoint normal satisfies

\[
N_{S_1/V_0}\equiv0,
\tag{4}
\]

then, after an étale base change and shrinking around \(0\), there is a line bundle \(\mathcal L\) on the actual given family such that \(\pi_*\mathcal L\) is locally free of rank two and its evaluation generates \(\mathcal L\). Every nearby smooth fibre consequently has a nonconstant morphism to \(\mathbb P^1\).

After Stein factorization this is a fibration. The fibred Calabi–Yau boundedness theorem therefore gives a universal qualitative bound for the Hodge numbers of all smooth fibres arising in this situation.

The starting condition in (4) is numerical. The proof first upgrades it to an actual trivialization, then constructs a line bundle on every component of \(X_0\), and finally extends that line bundle and its generating pencil on the given family.

## Structure-sheaf vanishing

A simple normal crossing variety and a smooth variety have Du Bois singularities. For a proper flat family with Du Bois fibres, the sheaves \(R^i\pi_*\mathcal O_{\mathcal X}\) are locally free and commute with base change. Thus (3) implies

\[
H^1(X_0,\mathcal O_{X_0})
=H^2(X_0,\mathcal O_{X_0})=0.
\tag{5}
\]

The primary result used here is [Du Bois, *Complexe de de Rham filtré d'une variété singulière*, Théorème 4.6 and Exemple 4.7](https://www.numdam.org/article/BSMF_1981__109__41_0.pdf#page=30). This is the same central-fibre vanishing used in [the projective smoothing criterion](abelian-path-projective-smoothing-criterion.md).

The normalization sequence is

\[
0\longrightarrow\mathcal O_{X_0}
\longrightarrow\bigoplus_{i=0}^{r}\mathcal O_{V_i}
\longrightarrow\bigoplus_{j=1}^{r}\mathcal O_{S_j}
\longrightarrow0.
\tag{6}
\]

The map on \(H^0\) is the difference of constants at the ends of each edge. It is surjective because the graph is a path. Since \(H^1(S_j,\mathcal O_{S_j})=0\), (5) and (6) give

\[
H^1(V_i,\mathcal O_{V_i})=0
\qquad(0\le i\le r).
\tag{7}
\]

## Endpoint pencil

Write \(S=S_1\), \(V=V_0\), and \(D=\mathcal O_V(S)\). Adjunction from \(\omega_{X_0}\simeq\mathcal O_{X_0}\) gives \(D\simeq\omega_V^{-1}\).

A numerically trivial line bundle \(N\) on a projective K3 surface is trivial. Indeed, Riemann–Roch and Serre duality give

\[
h^0(S,N)+h^0(S,N^{-1})\ge\chi(S,N)=2.
\tag{8}
\]

One of \(N,N^{-1}\) therefore has a nonzero section. Its zero divisor must be empty: a nonzero effective divisor has positive intersection with an ample class, whereas \(N\equiv0\). This proves \(N\simeq\mathcal O_S\).

Choose a trivialization \(D|_S\simeq\mathcal O_S\). The divisor sequence is

\[
0\longrightarrow\mathcal O_V
\xrightarrow{\cdot s_0}D
\longrightarrow\mathcal O_S
\longrightarrow0.
\tag{9}
\]

By (7), the constant section \(1\) of \(\mathcal O_S\) lifts to \(s_1\in H^0(V,D)\). The section \(s_0\) is nonvanishing outside \(S\), while \(s_1\) is nonvanishing on \(S\). Hence

\[
H^0(V,D)=\mathbb C s_0\oplus\mathbb C s_1,
\qquad
D\text{ is globally generated},
\qquad
H^1(V,D)=0.
\tag{10}
\]

The last equality follows directly from (9), using \(H^1(V,\mathcal O_V)=H^1(S,\mathcal O_S)=0\). This is the endpoint pencil from [the nef isotropic cap argument](nef-isotropic-k3-cap-bound.md), with its generating sections and first-cohomology vanishing retained.

## Line bundle on the whole path

Define line bundles on the normalization components by

\[
L_i=
\begin{cases}
D,&i=0,\\
\mathcal O_{V_i},&i\ge1.
\end{cases}
\tag{11}
\]

At \(S_1\), glue \(D|_{S_1}\) to \(\mathcal O_{S_1}\) using the chosen trivialization. At every other double surface, glue by the identity. These data give an invertible sheaf \(L_0\) on \(X_0\).

This gluing is actual invertible-sheaf gluing across the conductor. Locally at a double surface the ring is the fibre product of the two branch rings over the double-surface ring. After choosing compatible trivializations, the glued module is the same fibre product of two free rank-one modules, hence is free of rank one. There is no triple-overlap compatibility to impose.

There are two global sections of \(L_0\):

\[
\sigma_0=(s_0,0,\ldots,0),
\qquad
\sigma_1=(s_1,1,\ldots,1).
\tag{12}
\]

They agree on every double surface. On \(V_0\) they generate by (10), and on every other component \(\sigma_1\) generates. Thus the complete path has a globally generated pencil. Its map restricts to the endpoint pencil on \(V_0\) and sends the remaining subpath to \([0:1]\).

Tensoring (6) with \(L_0\) gives

\[
0\longrightarrow L_0
\longrightarrow D\oplus\bigoplus_{i=1}^{r}\mathcal O_{V_i}
\longrightarrow\bigoplus_{j=1}^{r}\mathcal O_{S_j}
\longrightarrow0.
\tag{13}
\]

On \(H^0\), the restriction of \(s_0\) to \(S_1\) is zero and that of \(s_1\) is one. The remaining entries are constants. The edge-difference map is again surjective: choose the constants recursively along the path. Equations (7), (10), and (13) therefore imply

\[
h^0(X_0,L_0)=2,
\qquad
H^1(X_0,L_0)=0.
\tag{14}
\]

This calculation uses the entire central fibre. Extending the endpoint pencil alone would not supply (14).

## Extension on the given projective family

The vanishings in (5) remove both the obstruction and the infinitesimal ambiguity for line-bundle classes. More precisely, for a small extension of local Artinian bases with square-zero kernel \(I\), flatness identifies the corresponding ideal on the central fibre with \(\mathcal O_{X_0}\otimes_{\mathbb C}I\). The line-bundle obstruction and difference groups are

\[
H^2(X_0,\mathcal O_{X_0})\otimes I=0,
\qquad
H^1(X_0,\mathcal O_{X_0})\otimes I=0.
\tag{15}
\]

This follows from the multiplicative exact sequence for a square-zero thickening; see [Stacks Project, Lemma 37.4.1, tag 0C6R](https://stacks.math.columbia.edu/tag/0C6R).

Near \(0\), the connected reduced fibres have only constant regular functions, and cohomology and base change give \(\mathcal O_T\simeq\pi_{T,*}\mathcal O_{\mathcal X_T}\) universally. The relative Picard functor is therefore an algebraic space, locally of finite presentation over \(B\), by [Stacks Project, Proposition 99.11.8](https://stacks.math.columbia.edu/tag/0D24) and [Lemma 108.9.3](https://stacks.math.columbia.edu/tag/0DMD). Equation (15) shows that this morphism is formally étale at \([L_0]\), hence étale there. An étale neighbourhood of that point supplies a relative Picard class extending \(L_0\).

To obtain an actual line bundle from this class, choose a point of the smooth locus of \(X_0\), away from the double surfaces. The morphism \(\pi\) is smooth there. After another étale base change it has a section through its smooth locus, by [Stacks Project, Lemma 37.38.6, tag 055U](https://stacks.math.columbia.edu/tag/055U). In the presence of this section, [Stacks Project, Lemma 99.11.4](https://stacks.math.columbia.edu/tag/0D24) identifies relative Picard classes with line bundles rigidified along the section. Consequently the extending class is represented by a line bundle \(\mathcal L\) on the actual base-changed projective family, with

\[
\mathcal L|_{X_0}\simeq L_0.
\tag{16}
\]

Only an étale neighbourhood of the original base is used. No new smoothing, formal-only bundle, or assumed algebraization of a pencil is substituted for the given family.

## Relative generation and nearby fibration

Equation (14) implies that \(\pi_*\mathcal L\) is locally free of rank two near \(0\) and commutes with base change there. This can also be seen directly over the local discrete valuation ring \(R=\mathcal O_{B,0}\). Multiplication by a uniformizer gives the exact sequence

\[
0\longrightarrow\mathcal L
\xrightarrow{\cdot t}\mathcal L
\longrightarrow L_0
\longrightarrow0.
\tag{17}
\]

Since \(H^1(X_0,L_0)=0\), multiplication by \(t\) on the finite \(R\)-module \(H^1(\mathcal X_R,\mathcal L)\) is surjective. Nakayama gives its vanishing. Thus

\[
H^0(\mathcal X_R,\mathcal L)/t
\simeq H^0(X_0,L_0).
\tag{18}
\]

The module on the left before reduction is finite and torsion-free, hence free over \(R\); (14) gives rank two. Spreading this conclusion to a neighbourhood yields the stated local freeness and base change.

Consider the evaluation map

\[
\pi^*(\pi_*\mathcal L)\longrightarrow\mathcal L.
\tag{19}
\]

Its restriction to \(X_0\) is surjective by (12) and (14). The cokernel is coherent, and the image of its support in \(B\) is closed because \(\pi\) is proper. That image misses \(0\). After shrinking the base, (19) is therefore surjective everywhere.

The generated rank-two system defines a morphism to the associated relative projective line. For each nearby fibre, after choosing a basis of its two-dimensional section space, this is

\[
\Phi_b:X_b\longrightarrow\mathbb P^1,
\qquad
\mathcal L|_{X_b}\simeq\Phi_b^*\mathcal O_{\mathbb P^1}(1).
\tag{20}
\]

It is nonconstant. A constant map would make \(\mathcal L|_{X_b}\) trivial; since \(X_b\) is connected and projective, that bundle has only one independent section, contradicting \(h^0(X_b,\mathcal L|_{X_b})=2\).

Taking Stein factorization gives a surjective morphism with connected fibres from \(X_b\) to a normal projective curve. This is the nontrivial fibration required for the boundedness theorem. A classification of its general surface fibre is unnecessary here.

## Uniform consequence and remaining scope

[Engel–Filipazzi–Greer–Mauri–Svaldi, *Boundedness of some fibered \(K\)-trivial varieties*, Corollary 8.3, also Corollary 1.2](https://arxiv.org/html/2507.00973v1#S8), proves boundedness of Calabi–Yau threefolds admitting a fibration. Its cohomological Calabi–Yau condition is precisely compatible with (3); no simply-connectedness assumption is added. Equation (20) and Stein factorization verify the fibration hypothesis.

Smooth members of a bounded family have uniformly bounded Betti and Hodge numbers, after finite stratification by smooth proper families. Therefore there is a universal finite constant \(C_{\mathrm{fib}}\) such that every smooth fibre treated here satisfies

\[
\boxed{h^{1,1}(X_b)+h^{2,1}(X_b)\le C_{\mathrm{fib}}.}
\tag{21}
\]

This conclusion removes the whole branch with at least one numerically zero endpoint normal. It does not require the opposite normal to be nef, an estimate for the internal defect divisor, a restriction on path length, or a common transported ample class. Nonzero isotropic endpoints and rigid endpoints remain separate cases.
