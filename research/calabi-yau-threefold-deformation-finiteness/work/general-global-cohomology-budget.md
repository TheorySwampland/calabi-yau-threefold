# A global cohomology budget for the actual HN cokernel

Date: 2026-10-25. Status: new necessary global cohomology constraints for the genuine HN cokernel, and an actual fixed-threefold construction locating the failure of a proposed multiplicity bound. These deductions await independent review. No optimized mass descent, termination theorem, or infinite geometric partner family is obtained.

Continuation: [bounded stable-head mass](general-stable-head-model-bound.md) gives finiteness of actual normal projective models admitting injective global stable families of uniformly bounded mass and generically minimum deformation dimension. It uses the stated support, mass–Hom and external moduli inputs, permits divisorial excess deformation, and does not require an equivalence kernel. A uniform mass bound and coverage of all partners remain unproved; the cohomology budget below does not supply either.

The phase orthogonality of the genuine cokernel imposes a condition that is absent from its normalized extension data: the second cohomology of the middle sheaf must be supplied by sections of the top quotient that do not come from the original transverse bundle. This condition excludes actual rank-two constructions with arbitrarily large normalized multiplicity. Those constructions retain the spherical extension and its compatibility equation, so the obstruction concerns global geometry rather than only formal numerical data.

## Setup

Retain the conditional categorical setup and notation of [normalized band extension](general-band-extension-coupling.md). In particular, \(Y\) is a smooth projective strict Calabi–Yau threefold, \(V\) is the simple transverse bundle, and
\[
O\longrightarrow R\longrightarrow V[-1],\qquad B=R[3],
\qquad V\in\mathcal P((a-1,a)),\quad \phi(B)=\beta\in(a-1,a).
\tag{1}
\]
Write \(W=H^0(V)=\operatorname{Hom}(V,B)\), \(u=\operatorname{rk}V\), and let \(D\ne0\) be the actual cokernel in \(\mathcal H_a\) of the universal map \(f:V\to B\otimes W^\vee\). Its phase range is \((\beta,a]\). The established notation is
\[
N=\operatorname{Hom}(B,D),\quad n=\dim N,
\qquad E=\mathcal H^{-2}(D),\quad F=\mathcal H^{-1}(D),
\qquad q:V\twoheadrightarrow F.
\tag{2}
\]
The lowest coherent cohomology is \(\mathcal H^{-3}(D)=O\otimes N\). Put \(C=\tau^{\le-2}D\). The actual triangles are
\[
O[3]\otimes N\longrightarrow C\longrightarrow E[2]
\xrightarrow{e}O[4]\otimes N,
\qquad F\longrightarrow C\longrightarrow D.
\tag{3}
\]
Their upper truncation class is \(\xi\in\operatorname{Ext}^2(F,E)\). The middle map \(g:V\otimes N\to E\) satisfies \(g^*e=\alpha\otimes\operatorname{id}_N\), and the actual spherical coupling gives
\[
q^*\xi=h_*\gamma,
\qquad \gamma\in\operatorname{Ext}^2(V,V)\otimes W^\vee.
\tag{4}
\]
Here \(\gamma\) is the universal tensor of \(W^\vee\xrightarrow{\kappa}W\twoheadrightarrow\operatorname{Ext}^2(V,V)\), as proved in the preceding note. The global HN presentation and stability inputs remain conditional; this note does not enlarge the accepted geometric input.

## The second cohomology is paid for by new sections

**Theorem.** The actual HN cokernel satisfies a canonical surjection
\[
\boxed{\operatorname{coker}\bigl[W\xrightarrow{H^0(q)}H^0(F)\bigr]
\twoheadrightarrow H^2(E).}
\tag{5}
\]
Thus
\[
h^2(E)\le h^0(F)-\operatorname{rank}H^0(q).
\tag{6}
\]
In particular, if \(q\) is surjective on global sections, then \(H^2(E)=0\).

The proof uses the actual forbidden morphism \(\operatorname{Hom}(D,B)=0\). First,
\[
H^2(E)^\vee=\operatorname{Ext}^1(E,O)
\lhook\joinrel\longrightarrow\operatorname{Hom}(E[2],B)
\lhook\joinrel\longrightarrow\operatorname{Hom}(C,B).
\tag{7}
\]
The first injection comes from \(O[3]\to B\to V[2]\), since \(\operatorname{Hom}(E[2],V[1])=0\). The second comes from (3), since \(\operatorname{Hom}(O[4],B)=0\). Restriction along \(F\to C\) is injective on \(\operatorname{Hom}(C,B)\) because its kernel is the image of \(\operatorname{Hom}(D,B)=0\).

On the subspace (7), that restriction factors as
\[
\operatorname{Ext}^1(E,O)
\xrightarrow{\ -\circ\xi\ }
\operatorname{Ext}^3(F,O)
\longrightarrow\operatorname{Hom}(F,B).
\tag{8}
\]
It follows that the first arrow in (8) is injective. Serre duality identifies its dual with the cohomology map \(H^0(F)\xrightarrow{\xi}H^2(E)\), which is therefore surjective.

Equation (4) makes the composite \(H^0(V)\to H^0(F)\to H^2(E)\) zero: it factors through the cohomology map of \(\gamma\), with target \(H^2(V)\otimes W^\vee=0\). This proves the stronger quotient statement (5). The original extension classes remain present throughout the argument.

There is no proved reverse injection in (5). The additional vanishing \(\operatorname{Ext}^1(D,B)=0\) identifies \(\operatorname{Hom}(C,B)\) with \(\operatorname{Hom}(F,B)\), but those groups have other terms involving maps to \(V\) and extensions by \(V\). Their equality does not isolate the subspaces in (8).

## The top quotient has restricted higher cohomology

**Proposition.** One also has
\[
\boxed{H^2(F)=H^3(F)=0,
\qquad
0\longrightarrow\operatorname{Hom}(F,V)^\vee
\longrightarrow H^1(F)\longrightarrow H^3(E)\longrightarrow0.}
\tag{9}
\]
If \(F\) is a proper coherent quotient of the simple bundle \(V\), this specializes to
\[
H^1(F)\simeq H^3(E).
\tag{10}
\]

To prove this, the triangle \(V\to O[2]\to B[-1]\) gives \(\operatorname{Hom}(D,O[2])=0\). Its two outside terms vanish respectively by the standard-cohomology bounds and by phase separation. Shifting once gives \(\operatorname{Hom}(D,O[1])=0\). Calabi–Yau duality therefore yields
\[
\mathbb H^1(Y,D)=\mathbb H^2(Y,D)=0.
\tag{11}
\]
The normalization \(g^*e=\alpha\otimes\operatorname{id}_N\) makes \(H^1(E)\to H^3(O)\otimes N\) surjective. Taking hypercohomology of the first triangle in (3) consequently gives
\[
\mathbb H^0(Y,C)=H^2(E),\qquad
\mathbb H^1(Y,C)=H^3(E),\qquad
\mathbb H^2(Y,C)=0.
\tag{12}
\]
Apply hypercohomology to \(F\to C\to D\), use the surjectivity established in (5), and use (11). The result is
\[
0\longrightarrow\mathbb H^0(Y,D)\longrightarrow H^1(F)
\longrightarrow H^3(E)\longrightarrow0,
\qquad H^2(F)=H^3(F)=0.
\tag{13}
\]
Finally, \(\operatorname{Hom}(D,B[-1])=\operatorname{Hom}(D,B)=0\) and \(O[3]\to B\to V[2]\) identify
\[
\mathbb H^0(Y,D)^\vee
=\operatorname{Hom}(D,O[3])
\simeq\operatorname{Hom}(D,V[1])
\simeq\operatorname{Hom}(F,V).
\tag{14}
\]
The last equality uses the standard truncation in (3). This proves (9). If a proper coherent quotient \(q:V\twoheadrightarrow F\) admitted a nonzero map \(F\to V\), its composite with \(q\) would be a nonzero scalar endomorphism of \(V\). Then \(q\) would be an isomorphism, a contradiction. This proves (10).

These are genuine restrictions on the actual HN quotient. They do not yet bound \(n\), \(h^0(F)\), or the coherent numerical cancellation in \([D]=-n[O]+[E]-[F]\).

## Unbounded normalized multiplicity on the same proper threefold

The following actual construction explains why the preceding normalized evaluation alone cannot bound \(n\) by the rank of the middle sheaf. Fix the same \(Y,V,R,B\) as in (1), and an ample line bundle \(A\). For any integer \(n\) with \(un>2\), put \(r=un-2\) and take \(t\gg0\). A general map gives an injection
\[
S=(A^{-t})^{\oplus r}\longhookrightarrow V\otimes\mathbf C^n,
\qquad E_n=\operatorname{coker}(S\to V\otimes\mathbf C^n).
\tag{15}
\]
The sheaf \(E_n\) is reflexive of rank two and locally free away from finitely many points.

For completeness, \(V\otimes A^t\) is globally generated for large \(t\), so the universal matrix is transverse to the rank strata. The first rank drop has expected codimension three; the next has codimension eight and is absent for a general choice. The map is generically injective, hence injective as a sheaf map. Its cokernel is locally free away from the finite first-rank-drop locus. At those points it has projective dimension at most one and depth at least two, so it is reflexive. This argument allows the degeneracy locus to be empty.

Serre vanishing, duality and the strict Calabi–Yau vanishings give
\[
\operatorname{Ext}^{0,1,2}(V,S)=0,
\qquad H^1(S)=H^2(S)=0,
\qquad \operatorname{Ext}^{1,2}(S,O)=0.
\tag{16}
\]
Consequently
\[
\operatorname{Hom}(V,E_n)=\mathbf C^n,
\quad H^1(E_n)=\mathbf C^n,
\quad H^2(E_n)=H^3(S),
\quad H^3(E_n)=0.
\tag{17}
\]
The class \(\alpha\otimes\operatorname{id}_{\mathbf C^n}\) descends uniquely to \(e_n\in\operatorname{Ext}^2(E_n,O^{\oplus n})\). Thus the universal middle evaluation and its split first-cohomology normalization hold with arbitrary \(n\), despite \(\operatorname{rk}E_n=2\). The earlier injection for \(\operatorname{Ext}^1(V,E_n)\) also survives: this group equals \(\operatorname{Ext}^1(V,V)\otimes\mathbf C^n\).

The construction retains the genuine spherical coupling, rather than only its cohomological shadows. The injection in (15) lifts uniquely to \(S[2]\to B\otimes\mathbf C^n\), by the last vanishings in (16). Define
\[
C_n=\operatorname{Cone}(S[2]\to B\otimes\mathbf C^n),
\qquad
D_n=\operatorname{Cone}\bigl(V\xrightarrow{f}B\otimes W^\vee
\xrightarrow{c}B\otimes\mathbf C^n\to C_n\bigr),
\tag{18}
\]
for any linear map \(c:W^\vee\to\mathbf C^n\). Then
\[
\begin{aligned}
\mathcal H^{-3}(D_n)&=O^{\oplus n},&
\mathcal H^{-2}(D_n)&=E_n,&
\mathcal H^{-1}(D_n)&=V,\\
\operatorname{Hom}(B,D_n)&=\mathbf C^n,&
\xi_n&=(gc)_*\gamma.&
\end{aligned}
\tag{19}
\]
The other coherent cohomology sheaves vanish, and \(D_n\) has Tor amplitude contained in \([-3,-1]\). In (19), \(q\) is the identity of \(V\), so the actual compatibility equation (4) is satisfied. The equality for \(\operatorname{Hom}(B,D_n)\) follows from \(\operatorname{Hom}(B,V)=\operatorname{Ext}^1(B,V)=0\) and the low-degree vanishings of \(R\operatorname{Hom}(R,S)\).

These objects necessarily fail the HN orthogonality. Every section of \(S^\vee\) gives
\[
C_n\longrightarrow S[3]\longrightarrow O[3]\longrightarrow B.
\]
This produces an injection into \(\operatorname{Hom}(C_n,B)\); the relevant preceding groups are negative Ext groups between the spherical copies of \(B\), or between coherent sheaves. These maps kill \(V\to C_n\), since that map factors through \(B\otimes\mathbf C^n\). They therefore lift injectively to give
\[
\boxed{H^0(S^\vee)\longhookrightarrow\operatorname{Hom}(D_n,B).}
\tag{20}
\]
The right side cannot vanish. Its displayed subspace has dimension \(r\,h^0(A^t)\), which is unbounded. Equivalently, (17) violates the new budget (5): \(q=\operatorname{id}_V\) has no section defect, whereas \(H^2(E_n)=H^3(S)\ne0\).

Thus these are actual perfect complexes and sheaves on the original proper threefold, with the normalized spherical classes and their compatibility retained. They are not HN cokernels, not counterexamples to a mass theorem, and not new geometric partners. They show concretely why a rank or length estimate must use the remaining global phase orthogonality. The new budget supplies such a restriction, but no bound strong enough for optimized mass descent or termination has yet been obtained.
