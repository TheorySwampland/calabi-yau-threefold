# Generator cost and reflexive flop charge

Date: 2026-10-27. Status: a quantitative comparison for a single ordinary flop, a strict-positivity criterion for a reflexive generator across every smooth flop, and an actual obstruction to bounding arbitrary derived presentations from endpoint reflexive or Chern data. The deductions await independent mathematical review. They do not bound optimized partner height or establish finiteness of a fixed Fourier–Mukai class.

## A quantitative comparison for one ordinary flop

Let \(X\dashrightarrow X^+\) be an ordinary flop of a \((-1,-1)\)-curve \(C\), with smooth projective threefolds on both sides. Let \(G\) be any rank-\(r\) vector bundle on \(X\), and let \(G^{\mathrm{ref},+}\) be its corresponding reflexive sheaf on \(X^+\), obtained by extending across the common open subset. Write

\[
G|_C\simeq\bigoplus_{i=1}^r\mathcal O_C(a_i).
\tag{1}
\]

Choose corresponding rational divisor classes \(P,P^+\) directed across the flop, with

\[
d=-PC=P^+C^+>0,
\qquad
\varepsilon_P(G)
=-\operatorname{ch}_2(G)P
+\operatorname{ch}_2(G^{\mathrm{ref},+})P^+.
\tag{2}
\]

The [general reflexive compensation theorem](general-reflexive-flop-compensation.md) gives \(\varepsilon_P(G)\ge0\). Here one obtains the stronger lower bound

\[
\boxed{
\varepsilon_P(G)\ge\frac d2\sum_{i=1}^r|a_i|.
}
\tag{3}
\]

For the standard equivalence \(\Psi:D^b(X^+)\simeq D^b(X)\) used in the [ordinary-flop calculation](general-birational-family-mass-control.md#exact-generator-cost-of-one-ordinary-flop), its exact odd-Ext cost is

\[
\delta_G(\Psi)
=\sum_i\max\{a_i-1,-a_i,0\}.
\tag{4}
\]

Consequently

\[
\boxed{
\delta_G(\Psi)\le\frac{2\varepsilon_P(G)}d,
\qquad
\max_{y\in X^+}q_G(\Psi\mathcal O_y)
\le r+\frac{4\varepsilon_P(G)}d.
}
\tag{5}
\]

If \(P\) is integral, then \(d\ge1\), giving the simpler bound \(r+4\varepsilon_P(G)\). If \(G\) is a fixed generator, (5) is an upper bound for the optimized height of the partner \(X^+\), because the displayed standard equivalence is one admissible presentation. It is not a lower bound for that optimized height.

## A surface charge controls every splitting degree

Let \(\pi:T\to S\) be the blow-up of a smooth surface at one point, with exceptional curve \(E\). Let \(F\) be a vector bundle near \(E\), and put \(V=(\pi_*F)^{**}\). Assume the usual identification with \(\pi^*V\) away from \(E\). Write

\[
F|_E\simeq\bigoplus_i\mathcal O_E(a_i),
\qquad s=\sum_i a_i,
\qquad
q_\infty(F)
=\deg\bigl(-\operatorname{ch}_2(F)+\pi^*\operatorname{ch}_2(V)\bigr).
\tag{6}
\]

These are relative Chern numbers supported on the exceptional locus; a compactification is unnecessary. The determinant difference is \(-sE\), because its degree on \(E\) is \(s\) and \(E^2=-1\).

**Lemma.** One has

\[
\boxed{q_\infty(F)\ge\frac12\sum_i|a_i|.}
\tag{7}
\]

**Proof.** For \(F(E)\), set

\[
w_1=\ell\bigl(V/\pi_*F(E)\bigr),
\qquad
h_1=\ell\bigl(R^1\pi_*F(E)\bigr).
\tag{8}
\]

The first quotient is well-defined: \(\pi_*F(E)\) is torsion-free and agrees with \(V\) off the center, so its reflexive hull is \(V\). Both lengths are nonnegative. The relative Riemann–Roch identity from the [surface discriminant lemma](general-reflexive-flop-discriminant.md#the-surface-discriminant-lemma) gives

\[
w_1+h_1=q_\infty(F)-\frac s2.
\tag{9}
\]

For clarity, tensoring by \(\mathcal O(E)\) changes the unnormalized charge to \(q_\infty(F)-s+r/2\) and changes the exceptional splitting sum to \(s-r\). Substituting these in \(w+h=q_\infty+\frac12\sum a_i\) gives (9).

Apply \(R\pi_*\) to

\[
0\longrightarrow F\longrightarrow F(E)
\longrightarrow F|_E\otimes\mathcal O_E(-1)
\longrightarrow0.
\tag{10}
\]

The fibers of \(\pi\) have dimension at most one, so \(R^2\pi_*F=0\). Therefore there is a surjection

\[
R^1\pi_*F(E)\twoheadrightarrow
H^1\bigl(E,F|_E(-1)\bigr),
\]

where the right side is a vector space supported at the center. Hence

\[
h_1\ge\sum_i\max\{-a_i,0\}.
\tag{11}
\]

Combining (9)–(11),

\[
q_\infty(F)
\ge\frac s2+\sum_i\max\{-a_i,0\}
=\frac12\sum_i|a_i|.
\]

This proves the lemma. \(\square\)

The determinant term is essential. The normalized discriminant charge alone is invariant under exceptional line-bundle twists. For example, \(F=\mathcal O_T(-aE)^{\oplus r}\) has normalized discriminant charge zero for every integer \(a\), whereas its unnormalized charge is \(ra^2/2\) and its splitting degrees are all \(a\).

## From the surface to the ordinary flop

Choose an integer \(m>0\) and a sufficiently positive divisor \(H\) on the contraction target so that a general surface

\[
S^+\in|mP^++(f^+)^*H|
\]

is smooth, avoids the finite nonfree locus of \(G^{\mathrm{ref},+}\), and meets \(C^+\) transversely in \(md\) points. In the ordinary flop, its graph surface \(T\) is the blow-up of \(S^+\) at those distinct points. Each exceptional curve \(E_j\) maps isomorphically onto \(C\) under the map \(h:T\to X\).

Put \(F=h^*G\) and \(V=G^{\mathrm{ref},+}|_{S^+}\). The splitting of \(F\) on every \(E_j\) is (1). The disjoint local charges add, and the projection identity in the general compensation theorem gives

\[
m\varepsilon_P(G)
=\sum_{j=1}^{md}q_{\infty,j}(F)
\ge\frac{md}{2}\sum_i|a_i|.
\tag{12}
\]

Division by \(m\) proves (3). Since each summand of (4) is at most \(|a_i|\), equations (4) and (12) prove (5).

For a simultaneous flop of pairwise disjoint ordinary curves \(C_\alpha\), the same proof gives

\[
\varepsilon_P(G)
\ge\frac12\sum_\alpha d_\alpha
\sum_i|a_{\alpha i}|,
\qquad d_\alpha=-PC_\alpha>0.
\tag{13}
\]

The point-family cost takes the maximum over the exceptional curves. Thus (5) holds with \(d\) replaced by \(\min_\alpha d_\alpha\). For integral \(P\), the bound \(r+4\varepsilon_P(G)\) still applies.

## Positive charge for a reflexive generator

There is also a conclusion for arbitrary smooth threefold flops, without an ordinary-flop hypothesis.

**Proposition.** Let \(F\) be a reflexive sheaf classically generating \(D^b(X)\). Its unnormalized charge across any nontrivial directed smooth flop is strictly positive.

**Proof.** If its charge were zero, the [zero-wall descent theorem](general-reflexive-zero-wall-descent.md#result) would make \(F\) locally free near the exceptional locus and trivial on the normalization of every contracted irreducible curve. Choose one such curve, with normalization map \(\nu:\mathbb P^1\to X\), and let

\[
A=\nu_*\mathcal O_{\mathbb P^1}(-1)\ne0.
\]

Since \(F\) is locally free along its support,

\[
\operatorname{RHom}_X(F,A)
\simeq R\Gamma\bigl(\mathbb P^1,
\nu^*F^\vee\otimes\mathcal O(-1)\bigr)
\simeq R\Gamma\bigl(\mathbb P^1,\mathcal O(-1)\bigr)^{\oplus r}
=0.
\tag{14}
\]

A classical generator cannot be right-orthogonal to a nonzero object. This contradiction proves the proposition. \(\square\)

In particular, zero-cost walls for reflexive strict transforms can occur only after those transforms cease to be classical generators. An actual derived transform remains a generator, but need not remain a reflexive sheaf.

Zero walls can also be excluded without requiring generation on every model. Enlarge the original bundle by line bundles \(L_1,\ldots,L_\rho\) whose numerical classes span \(N^1(X)\). Their strict transforms span \(N^1\) on every smooth birational model. A contracted curve has nonzero degree against at least one of them; otherwise every divisor class, including an ample class, would have degree zero on that curve. The rank-one case of zero-wall descent therefore gives positive charge for at least one summand. All summand charges are nonnegative, so the direct sum has strictly positive charge at every nontrivial step.

Consequently, for a directed history with corresponding reflexive strict transforms \(F_i\), a common rational class \(P_i\), and \(mP_i\) integral, this enlargement gives

\[
H_i=-\operatorname{ch}_2(F_i)P_i\in\frac1{2m}\mathbb Z,
\qquad H_i-H_{i+1}\ge\frac1{2m}.
\tag{15}
\]

An independently established common lower bound \(H_i\ge M\) would then bound the full number of steps by \(\lfloor2m(H_0-M)\rfloor\), rather than only the number of positive steps. No such lower bound is proved here. In particular, a line-bundle summand contributes \(-\frac12c_1(L_i)^2P_i\), which has no general nonnegative sign even when the endpoint class \(P_i\) is nef.

## A reflexive inverse selector also forces the original model

The [evaluation-sequence obstruction](general-locally-free-selector-obstruction.md) actually excludes a broader selector than a locally free inverse image. Choose a very ample line bundle \(L\), write \(V=H^0(X,L)\), and form

\[
0\longrightarrow K_L\longrightarrow V\otimes\mathcal O_X
\longrightarrow L\longrightarrow0,
\qquad
G=G_0\oplus\mathcal O_X\oplus L\oplus K_L,
\tag{15a}
\]

where \(G_0\) is any vector bundle generator.

**Proposition.** If a birational presentation \(\Phi:D^b(Y)\simeq D^b(X)\) has \(\Phi^{-1}G\) a reflexive sheaf in degree zero, then \(Y\simeq X\).

**Proof.** A derived direct summand of a reflexive sheaf is a reflexive sheaf in degree zero. Thus

\[
A=\Phi^{-1}\mathcal O_X,
\qquad D=\Phi^{-1}L,
\qquad F=\Phi^{-1}K_L
\]

are reflexive sheaves. The generic point-to-point condition makes \(A\) and \(D\) rank one. Since \(Y\) is smooth, they are line bundles. The transported evaluation triangle has all three terms in the standard heart, so it is an exact sequence

\[
0\longrightarrow F\longrightarrow V\otimes A
\longrightarrow D\longrightarrow0.
\tag{15b}
\]

Its quotient is a line bundle, so \(F\) is automatically locally free. The quotient \(V\otimes\mathcal O_Y\twoheadrightarrow D\otimes A^{-1}\) defines a morphism to \(\mathbb P(V^*)\), agreeing on the common open set with the birational map followed by the very ample embedding of \(X\). It therefore factors through a birational morphism \(Y\to X\). With both canonical bundles trivial, the Jacobian is a nonzero constant and this morphism is an isomorphism, exactly as in the cited evaluation-sequence proof. \(\square\)

For this enlarged generator, every presentation of a genuinely distinct birational model has an inverse generator with either higher cohomology or a degree-zero sheaf that is not reflexive. Thus treating the actual inverse generator as a reflexive sheaf is unavailable even before asking for a uniform charge bound. The corresponding reflexive strict transform remains a different object whose missing defect must be tracked.

## The derived transform already differs after one step

The strict/reflexive distinction can be seen explicitly for a line bundle. Let

\[
X\xleftarrow{p}W\xrightarrow{q}X^+
\]

be the common blow-up of an ordinary flop, with exceptional divisor \(E\). For the standard equivalence \(\Psi=Rp_*Lq^*\), its inverse is

\[
\Psi^{-1}(-)=Rq_*\bigl(Lp^*(-)\otimes\mathcal O_W(E)\bigr).
\tag{16}
\]

This is the \(n=1\) adjoint formula for the Bondal–Orlov functors in [Addington–Donovan–Meachan, introduction](https://arxiv.org/pdf/1507.02595#page=2).

If \(L\) has degree \(a=LC\) and strict transform \(L^+\), then

\[
p^*L\simeq q^*L^+\otimes\mathcal O_W(-aE),
\qquad
\Psi^{-1}L\simeq
L^+\otimes Rq_*\mathcal O_W((1-a)E).
\tag{17}
\]

For \(a\ge1\), the latter is the sheaf

\[
\Psi^{-1}L\simeq L^+\otimes I_{C^+}^{a-1}.
\tag{18}
\]

It is a line bundle only for \(a=1\); for \(a\ge2\), it is torsion-free but not reflexive, and its reflexive hull is \(L^+\). For \(a=0\), (17) is again \(L^+\). For \(a<0\), it has \(H^0=L^+\) and a nonzero \(H^1\) supported on a thickening of \(C^+\).

In both branches the codimension-two defect is

\[
\boxed{
\operatorname{ch}_2(L^+)-\operatorname{ch}_2(\Psi^{-1}L)
=\frac{a(a-1)}2[C^+].
}
\tag{19}
\]

For (18), the generic length of \(\mathcal O/I_{C^+}^{a-1}\) is \(a(a-1)/2\). For \(a=-k<0\), the successive exact sequences for \(\mathcal O_W(jE)\), restricted to the \(\mathbb P^1\) fibers of \(E\to C^+\), give generic \(R^1\)-length \(1+\cdots+k=k(k+1)/2\). These calculations prove (19) directly.

If \(G=\bigoplus_iL_i\) is a sum of line bundles, write

\[
\lambda(G)=\sum_i\frac{a_i(a_i-1)}2,
\qquad
k_i=\max\{a_i-1,-a_i,0\}.
\]

Then \(a_i(a_i-1)/2=k_i(k_i+1)/2\ge k_i\), so

\[
\delta_G(\Psi)\le\lambda(G),
\qquad
\max_yq_G(\Psi\mathcal O_y)\le r+2\lambda(G).
\tag{20}
\]

This is a direct Chern-defect bound for one specified transform. The defect in (19) is erased by replacing the derived transform with its reflexive strict transform. An iteration therefore requires tracking more than the sequence of reflexive sheaves.

## Fixed reflexive and Chern data with unbounded presentation cost

There is an actual obstruction to an endpoint-only comparison, even inside one fixed projective strict Calabi–Yau threefold.

Choose such an \(X\) containing a \((-1,-1)\)-curve \(C\); the [sixteen-curve example](flop-volume.md#projective-bundle-geometry) supplies one concrete choice. Put \(S=\mathcal O_C(-1)\). This is a 3-spherical object, and its twist

\[
T=T_S,
\qquad
T(E)=\operatorname{Cone}\bigl(S\otimes\operatorname{RHom}(S,E)\longrightarrow E\bigr)
\tag{21}
\]

is an autoequivalence. The construction is [Seidel–Thomas, *Braid group actions on derived categories of coherent sheaves*](https://arxiv.org/pdf/math/0001043); its relation with the ordinary flop-flop functor is recorded in [Addington–Donovan–Meachan, introduction](https://arxiv.org/pdf/1507.02595#page=1).

Take a vector bundle generator \(H\) containing an ample line bundle \(L\) as a direct summand, write \(a=LC>0\), and set

\[
G=H\oplus H^\vee,
\qquad F_n=T^nG,
\qquad\Phi_n=T^{-n}.
\tag{22}
\]

Each \(F_n\) is the actual inverse image of the same fixed generator \(G\) under the birational presentation \(\Phi_n\). The functors are the identity off \(C\), so these presentations have the identity generic point map.

Grothendieck duality for \(C\hookrightarrow X\) gives, for a vector bundle \(V\),

\[
\operatorname{RHom}(S,V)
\simeq R\Gamma\bigl(C,V|_C(-1)\bigr)[-2],
\qquad
\chi(S,V)=c_1(V)C.
\tag{23}
\]

Because \(c_1(G)=0\), the twist action on the Grothendieck group gives

\[
\boxed{[F_n]=[G]\text{ in }K_0(X)\quad\text{for every }n.}
\tag{24}
\]

Moreover \(T(S)=S[-2]\), hence

\[
\operatorname{RHom}(S,T^{n-1}G)
\simeq\operatorname{RHom}(S,G)[-2(n-1)].
\tag{25}
\]

The complex in (23) has cohomology only in degrees 2 and 3. Every twist triangle therefore leaves degree-zero cohomology unchanged, and all newly introduced cohomology is supported on \(C\). In particular,

\[
\boxed{\mathcal H^0(F_n)=G\quad\text{for all }n.}
\tag{26}
\]

Thus even the degree-zero sheaf, not merely its reflexive hull, stays fixed. All Chern characters of the actual perfect complexes stay fixed by (24).

Nevertheless their derived-fiber complexity is unbounded. For the summand \(L\), (23) gives \(\operatorname{RHom}(S,L)=\mathbf C^a[-2]\). The successive triangles are

\[
S^{\oplus a}[-2n]\longrightarrow T^{n-1}L
\longrightarrow T^nL\longrightarrow S^{\oplus a}[1-2n].
\tag{27}
\]

Induction gives \(\mathcal H^0(T^nL)=L\), \(\mathcal H^{2j-1}(T^nL)=S^{\oplus a}\) for \(1\le j\le n\), and no other cohomology sheaves.

Fix \(y\in C\). Since \(C\) is a codimension-two regular embedding,

\[
\dim H^{-j}(Li_y^*S)=\binom2j,
\qquad j=0,1,2,
\tag{28}
\]

so its total derived-fiber dimension is 4. For \(n\ge2\), the first term of the derived restriction of (27) has cohomology only in \([2n-2,2n]\); its second term has cohomology only in degrees at most \(2n-3\). The first arrow is therefore zero in the derived category of vector spaces. Its cone adds exactly \(4a\) dimensions. At the first step the source has total dimension \(4a\) and the target has dimension one; a map can cancel at most two dimensions in its cone. Hence

\[
\boxed{
\sum_j\dim H^j(Li_y^*T^nL)\ge4an-1,
\qquad
\max_yq_G(\Phi_n\mathcal O_y)\ge4an-1.
}
\tag{29}
\]

The second inequality uses the direct summand \(T^nL\subset F_n\), and the equality of total dimensions for a perfect vector-space complex and its dual.

This example rules out bounding the cost of an arbitrary birational presentation by the endpoint reflexive sheaf and its Chern data, even if the entire \(K_0\)-class of the actual inverse generator is added. It does not rule out a bound after optimizing the equivalence: every target is the original \(X\), and the identity presentation has cost \(\operatorname{rank}G\). It also does not contradict a bound using a nonnegative complete directed history: repeated flop-flop presentations are not a history directed by one common divisor class.

## Remaining quantitative gap

The new bridge (5) turns a bounded reflexive charge into a bounded actual point-family cost for one ordinary flop. Zero-wall descent shows, more generally, that a reflexive generator cannot cross a nontrivial wall at zero cost. Adding a numerical divisor basis removes zero walls even for its successive reflexive strict transforms.

Three further inputs would still be needed for a fixed-source global bound: a uniform lower bound for the directed reflexive functional, an estimate for nonordinary flop point families, and control of the higher or nonreflexive defects created by preceding derived transforms. The example (22)–(29) shows why the last requirement cannot be replaced by endpoint Chern bookkeeping. No unbounded sequence of optimized heights, and no new partner isomorphism classes, is constructed here.
