# Second-jet extension and the missing geometric mechanism

Date: 2026-10-12. Status: exact obstructions to three proposed uses of the new tensor vanishings. The actual jet extension is nonzero in an untwisted group; a pointwise spanning failure has Ext degree two; and canonical-surface tests can miss a full-rank three-variable symbol. No primitive-degree bound or second-jet-spanning theorem is established.

## Actual jet extension

Let \(X\) be the smooth strict Calabi–Yau threefold under study, with primitive very ample \(H\), \(\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H]\), and \(c_2(X)H=12\). Set

\[
V=H^0(X,H),\qquad
A=\operatorname{Sym}^2\Omega_X^1\otimes H,
\qquad C=J^1(H).
\]

The actual second-jet sequence has class

\[
0\longrightarrow A\longrightarrow J^2(H)
\longrightarrow C\longrightarrow0,
\qquad
e\in\operatorname{Ext}^1(C,A).
\tag{1}
\]

This class is necessarily nonzero. More precisely, normalize Atiyah classes so that their trace is the first Chern class. Pull the normalized class of (1) back along \(\Omega_X^1\otimes H\hookrightarrow C\). The symmetrization and contraction in the proof of [Jahnke–Radloff, *Splitting jet sequences*, Theorem 2.1 and Corollary 2.3](https://arxiv.org/pdf/math/0210454), send it to

\[
c_1(K_X)+4c_1(H)=4c_1(H)\ne0.
\tag{2}
\]

Here the normalization of the contraction includes the factor two displayed in their calculation for \(k=2\). In particular, their splitting criterion would require \(c_1(T_X)=4c_1(H)\), impossible on this threefold.

Writing \(U_1=C^*\otimes H\), the group containing (1) is

\[
\operatorname{Ext}^1(C,A)
=H^1\bigl(X,\operatorname{Sym}^2\Omega_X^1\otimes U_1\bigr).
\tag{3}
\]

This is an untwisted tensor group. The negative-twist groups killed in [primitive-second-jet-vanishing.md](primitive-second-jet-vanishing.md) are different groups. Twisting every term of (1) by the same line bundle does not change (3), since the two twists cancel in \(\mathcal Hom\). Consequently the new vanishings do not split (1).

There is also an exact explanation of why the whole Gaussian kernel does not supply that splitting. Very ampleness gives the surjection

\[
0\longrightarrow M_1\longrightarrow V\otimes\mathcal O_X
\xrightarrow{j^1}C\longrightarrow0,
\qquad M_1=N_X^*(H).
\tag{4}
\]

The map \(j^1\) lifts to \(j^2:V\otimes\mathcal O_X\to J^2(H)\), regardless of whether \(j^2\) is surjective. Therefore

\[
(j^1)^*e=0
\quad\text{in}\quad
\operatorname{Ext}^1(V\otimes\mathcal O_X,A).
\tag{5}
\]

Indeed, the pullback of (1) is split by \(v\mapsto(j^2(v),v)\). This is a tautological lift of jets, fully compatible with \(e\ne0\).

Restricting \(j^2\) to \(M_1\) gives the second fundamental form

\[
\mathrm{II}:M_1\longrightarrow A.
\]

Apply \(\operatorname{Hom}(-,A)\) to (4). Its connecting map satisfies

\[
\partial(\mathrm{II})=\pm e\ne0.
\tag{6}
\]

One can see this directly by pushing out (4) along \(\mathrm{II}\); the resulting extension is (1), up to the sign convention. Thus \(\mathrm{II}\) does not extend to a morphism \(V\otimes\mathcal O_X\to A\).

Let \(K\) be the whole Gaussian kernel. The factorization established in [gaussian-second-jet.md](gaussian-second-jet.md), after untwisting, is

\[
K\otimes H^{-1}\longrightarrow M_2
=\ker(\mathrm{II})\longrightarrow M_1.
\tag{7}
\]

Every contracted Gaussian tensor therefore lies in the kernel of the map representing the nonzero class in (6). Even generation of all of \(M_2\otimes H\) controls this kernel, not an extension of \(\mathrm{II}\) to \(V\otimes\mathcal O_X\). The actual quintic construction in the preceding note realizes such generation while (1) remains nonsplit. That comparison has nonprimitive polarization and a different second Chern degree; it refutes the formal implication from kernel generation to splitting, without providing a counterexample to a stronger primitive theorem.

Equations (3)–(7) identify the missing map precisely: no pullback or pushout produced by the current Gaussian factorization turns \(e\) into a nonzero element of either prohibited negative-twist tensor group.

## Pointwise failure has Ext degree two

For a point \(x\in X\), let

\[
Z_x=\operatorname{Spec}(\mathcal O_{X,x}/\mathfrak m_x^3),
\qquad \ell(Z_x)=10.
\]

Since \(H^1(X,H)=0\), second-jet spanning at \(x\) is equivalent to

\[
H^1(X,I_{Z_x}\otimes H)=0.
\tag{8}
\]

For every zero-dimensional \(Z\) on the smooth threefold, local duality gives

\[
\mathcal Ext^i(\mathcal O_Z,\mathcal O_X)=0\qquad(i<3).
\]

Together with \(H^1(X,H^{-1})=0\), the ideal sequence implies

\[
\boxed{\operatorname{Ext}^1(I_Z\otimes H,\mathcal O_X)=0.}
\tag{9}
\]

Thus a failure in (8) cannot produce a nonsplit rank-two extension of \(I_Z\otimes H\) by \(\mathcal O_X\). Instead, Serre duality gives

\[
\boxed{
\operatorname{Ext}^2(I_Z\otimes H,\mathcal O_X)
\simeq H^1(X,I_Z\otimes H)^*.
}
\tag{10}
\]

Explicitly, the relevant exact sequence begins

\[
0\longrightarrow\operatorname{Ext}^2(I_Z\otimes H,\mathcal O_X)
\longrightarrow H^0(Z,H|_Z)^*
\longrightarrow V^*.
\tag{11}
\]

The final map is the dual of evaluation. The stable-extension/Bogomolov lemma applies to one-extensions of vector bundles; (10) is a two-extension. Converting it to a bundle extension would require an additional construction with controlled Chern classes. None is supplied by the evaluation sequence.

## Canonical surface does not repair the extension

Let \(S\in|H|\) be smooth, so \(K_S=H|_S\). For a finite subscheme \(Z\subset S\), surface duality identifies canonical jet failure with

\[
H^1(S,I_Z\otimes K_S)^*
=\operatorname{Ext}^1(I_Z\otimes K_S,K_S)
=\operatorname{Ext}^1(I_Z,\mathcal O_S).
\tag{12}
\]

The corresponding extension is

\[
0\longrightarrow\mathcal O_S\longrightarrow E
\longrightarrow I_Z\longrightarrow0,
\qquad c_1(E)=0,\qquad c_2(E)=\ell(Z).
\tag{13}
\]

It is semistable as an extension of rank-one semistable sheaves of slope zero, and it is not stable because of the displayed trivial subsheaf. Bogomolov gives only

\[
4\ell(Z)\ge0,
\]

with no dependence on \(d=K_S^2\). Even the very-general-section conclusion \(\operatorname{Pic}(S)/\mathrm{tors}=\mathbf Z[K_S]\) does not change this calculation. In the adjoint-system form of Reider's method, the auxiliary positive line bundle here has become the trivial line bundle.

There is a separate local-freeness problem for the whole second-order fat point on \(S\): its ideal \(\mathfrak m_x^3\) needs four generators in a regular two-dimensional local ring. It is not lci, so it cannot itself be the zero scheme of a section of a rank-two vector bundle. Passing to a smaller suitable subscheme would still leave the zero determinant in (13).

## Surface slice misses a full-rank symbol

There is an actual smooth local embedding for which every smooth surface germ receives all second jets, although the ambient threefold does not:

\[
(x,y,z)\longmapsto
[1,x,y,z,x^2-y^2,x^2-z^2,xy,xz,yz,\ldots].
\tag{14}
\]

Additional coordinates may be any functions of order at least three. At the origin, this is an immersion and its second-jet image has dimension nine. Its quadratic part is the hyperplane

\[
Q=\eta^\perp\subset\operatorname{Sym}^2T_0^*,
\qquad
\eta=\partial_x^2+\partial_y^2+\partial_z^2.
\tag{15}
\]

For every tangent two-plane \(W\subset T_0\), restriction gives

\[
Q\twoheadrightarrow\operatorname{Sym}^2W^*.
\tag{16}
\]

Indeed, a nonzero cokernel would mean that \(\eta\) belongs to \(\operatorname{Sym}^2W\). Every tensor in the latter space has rank at most two on \(T_0\), whereas \(\eta\) has rank three. Constants and linear functions already span all lower jets. Consequently each smooth surface germ through the origin gets all six of its second jets. The curvature of that germ does not spoil the argument: restrictions of the quadratics in (15) still give every quadratic expression on its tangent plane.

This is a local embedded counterexample to the inference from all surface tests to threefold spanning at a point. It is not a global Calabi–Yau construction and does not claim the specified numerical invariants. It isolates the missing geometric object: a full-rank Laplace symbol in three variables can survive every surface restriction.

There is also a global sign constraint if the generic threefold jet rank is exactly nine. The rank-one kernel

\[
D=\ker\bigl[(J^2(H))^*\longrightarrow V^*\otimes\mathcal O_X\bigr]
\]

is reflexive, hence a line bundle. Indeed, it is the kernel of a map of vector bundles with torsion-free image, so the depth lemma gives the reflexive depth condition. The injectivity of first-jet dual evaluation makes its composite with

\[
(J^2(H))^*\longrightarrow\operatorname{Sym}^2T_X\otimes H^{-1}
\]

injective. Thus \(D\otimes H\) is a line subsheaf of the stable slope-zero bundle \(\operatorname{Sym}^2T_X\). Primitivity forces

\[
D=H^{-(a+1)}\otimes T,
\qquad a\ge1,
\tag{17}
\]

where \(T\) is torsion. The actual defect symbol is therefore a section of the positively twisted bundle

\[
\operatorname{Sym}^2T_X\otimes H^a\otimes T^{-1},
\]

not a class in one of the vanishing negative-twist groups. If its generic rank is three, its determinant has a nonempty effective divisor in \(|H^{3a}\otimes T^{-3}|\). No bound on \(a\), or contradiction from that degeneration divisor, is presently available. This paragraph concerns a generic rank-nine evaluation map, not a defect occurring only at isolated points.

## Remaining step

The new vanishings constrain negative-twist tensor extensions. The current geometric constructions instead produce an untwisted jet class, a two-extension at a fat point, or a positive-twist differential symbol. These are precise failures of the proposed bridges, rather than a counterexample to primitive-degree boundedness.

A further argument must either turn the whole Gaussian kernel into a genuinely nonzero prohibited one-extension, or control the three-variable defect symbol and the pointwise Ext-degree-two obstruction globally. Kernel generation, canonical-surface Reider extensions, and surface jet tests alone do not achieve either step.
