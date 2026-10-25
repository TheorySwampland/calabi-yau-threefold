# Global geometry of the fixed band obstruction

Date: 2026-10-25. Status: all-point Tor bounds, a canonical trivialization of the lowest cokernel sheaf, and an exact HN description after canceling that sheaf. These deductions await independent review. Neither the fixed cokernel nor the lower-band kernel is proved to vanish, and no new descent below the optimized point-family mass is obtained.

The fixed cokernel cannot be replaced by its coherent quotient of the transverse bundle. The entire point family forces a nonzero cokernel to retain a trivial lowest cohomology sheaf. Canceling that sheaf leaves an actual two-cohomology complex whose phases are all above the original head phase. This identifies the extension data that a successful mass argument must control.

Continuation: [the normalized band extension](general-band-extension-coupling.md) identifies the complete \(\operatorname{Hom}(V,E)\) middle-layer evaluation and a split injection on first cohomology, then records the remaining Postnikov class's coupling to the actual spherical extension. These constraints prove neither vanishing of the fixed obstruction nor new mass descent below the optimized family.

## Setup and dependency

Retain the actual global common-heart fixed-spherical-tail setup of [full HN confinement](general-transverse-hn-selection.md), the [coupled band construction](general-coupled-band-selection.md), and the [complete alternating move](general-coupled-orbit-selection.md). On a smooth projective strict Calabi–Yau threefold \(Y\), write \(O=\mathcal O_Y\) and
\[
A_y\longrightarrow k(y)\longrightarrow B=R[3],
\qquad \phi(A_y)=a,\quad\phi(B)=\beta,
\qquad a-1<\beta<a.
\tag{1}
\]
The objects \(A_y\) are pairwise distinct stable objects, \(B\) is stable and three-spherical, and
\[
O\longrightarrow R\longrightarrow V[-1],
\qquad V\in\mathcal P((a-1,a)),
\qquad W=\operatorname{Hom}(V,B)=H^0(Y,V).
\tag{2}
\]
Here \(V\ne0\) is a vector bundle. The main cokernel theorem does not require \(V\) to be simple or generically generated. Those additional hypotheses enter only the spherical-band comparison and the final lifting example, as specified below.

These are conditional categorical hypotheses. This note does not establish the existence of the relevant numerical stability condition, a global HN presentation of this form for every partner, or the external categorical input needed to apply that presentation to unrestricted deformation finiteness. The accepted geometric inputs in the research unit are not enlarged.

Set \(\mathcal H_a=\mathcal P((a-1,a])\), and form the kernel and cokernel of the universal map in that heart:
\[
J=\ker_{\mathcal H_a}(f),\qquad
D=\operatorname{coker}_{\mathcal H_a}(f),
\qquad f:V\longrightarrow B\otimes W^\vee.
\tag{3}
\]
The established band analysis gives \(D\in\mathcal P((\beta,a])\). The notation \(\mathcal H^i\) below refers to standard coherent cohomology; Tor amplitude is tested at every closed point, including the nongeneric locus.

## The fixed cokernel has a trivial lowest sheaf

**Theorem.** The fixed cokernel satisfies
\[
D\in\operatorname{Perf}^{[-3,-1]}(Y).
\tag{4}
\]
If \(D\ne0\), put \(N=\operatorname{Hom}(B,D)\) and \(n=\dim N\). Then \(n>0\), and the canonical map induced by \(O[3]\to B\) gives
\[
\boxed{\mathcal H^{-3}(D)\simeq N\otimes O.}
\tag{5}
\]
Also \(F=\mathcal H^{-1}(D)\) is a coherent quotient of \(V\).

First, \(D\) and every \(k(y)\) belong to \(\mathcal H_a\), so negative Ext groups between them vanish. Calabi–Yau duality gives vanishing of \(\operatorname{Ext}^j(D,k(y))\) for \(j>3\). The epimorphism \(B\otimes W^\vee\twoheadrightarrow D\) gives
\[
\operatorname{Hom}(D,k(y))
\lhook\joinrel\longrightarrow
\operatorname{Hom}(B\otimes W^\vee,k(y))=0.
\]
The last vanishing follows from the Tor amplitude \([-3,-2]\) of \(B\). Thus \(R\operatorname{Hom}(D,k(y))\) has cohomology only in degrees one through three at every point, proving (4).

Write \(G=\mathcal H^{-3}(D)\). Since \(V[1]\) and \(V[2]\) have every phase strictly above \(a\), applying \(\operatorname{Hom}(-,D)\) to \(V[1]\to O[3]\to B\) gives
\[
N=\operatorname{Hom}(B,D)
\simeq\operatorname{Hom}(O[3],D)
=H^0(Y,G).
\tag{6}
\]
If \(D\ne0\), its epimorphic presentation by copies of \(B\) supplies a nonzero element of \(N\).

The original triangle (1) gives an injection at every point:
\[
0\longrightarrow N\longrightarrow\operatorname{Hom}(k(y),D)
\longrightarrow\operatorname{Hom}(A_y,D).
\tag{7}
\]
Indeed, \(\operatorname{Hom}(A_y[1],D)=0\). The last term vanishes outside a finite set \(\Sigma\). Any nonzero map from the stable phase-\(a\) object \(A_y\) to \(D\) factors through its phase-\(a\) HN piece and makes \(A_y\) one of that object's finitely many Jordan–Hölder factors. Pairwise distinctness of the family makes the exceptional set finite.

Choose a local vector-bundle representative
\[
E^{-3}\longrightarrow E^{-2}\longrightarrow E^{-1}
\tag{8}
\]
for \(D\). After fixing the Calabi–Yau trivialization, point duality identifies \(\operatorname{Hom}(k(y),D)\) with \(H^{-3}(L i_y^*D)\), the kernel of the lowest fiber differential in (8). Under this identification, (7) is the fiber map of the sections \(N\otimes O\to G\subset E^{-3}\).

These sections are linearly independent in every fiber of \(E^{-3}\), so \(N\otimes O\) is a subbundle of \(E^{-3}\). Outside \(\Sigma\), (7) is an isomorphism, so \(G\) has generic rank \(n\). The quotient \(G/(N\otimes O)\) has rank zero and embeds in the vector bundle \(E^{-3}/(N\otimes O)\). It must therefore vanish. This proves the global trivialization (5), including at the exceptional points. No assertion \(n\le\dim W\) is needed or made.

For the coherent quotient assertion, the monomorphism \(J\hookrightarrow V\) in \(\mathcal H_a\) implies \(\operatorname{Hom}(k(y),J)=0\) for every \(y\). The other heart vanishings and duality give \(J\in\operatorname{Perf}^{[-2,0]}\). If \(L=\operatorname{fib}(f)\), then \(\mathcal H^0(L)=V\), while its heart truncation is \(J\to L\to D[-1]\). Standard cohomology now gives the surjection
\[
V\twoheadrightarrow\mathcal H^{-1}(D)=F.
\tag{9}
\]
This surjection does not lift automatically to a map \(V\to D[-1]\).

## Canceling the trivial layer leaves a high-phase complex

Assume \(D\ne0\). The universal map
\[
B\otimes N\twoheadrightarrow D
\tag{10}
\]
is epimorphic in \(\mathcal H_a\): the original epimorphism in (3) factors through it. Let \(I\) be its kernel. Since \(I\) is a subobject of a semistable phase-\(\beta\) object in \(\mathcal H_a\),
\[
I\in\mathcal P((a-1,\beta]).
\tag{11}
\]
Moreover \(I\ne0\); otherwise \(D\) would have phase \(\beta\), contrary to its prescribed interval.

Define the actual cone
\[
D'=\operatorname{Cone}(O[3]\otimes N\longrightarrow D).
\tag{12}
\]
Equation (5) cancels its lowest standard cohomology. Its only possibly nonzero coherent cohomology sheaves are
\[
\mathcal H^{-2}(D')=\mathcal H^{-2}(D),
\qquad \mathcal H^{-1}(D')=F.
\tag{13}
\]
Octahedrality for \(O[3]\otimes N\to B\otimes N\to D\) gives
\[
\boxed{V[2]\otimes N\longrightarrow D'\longrightarrow I[1].}
\tag{14}
\]
This is an actual HN cut at phase \(a+1\): every phase of its first term lies in \((a+1,a+2)\), and every phase of its last term lies in \((a,\beta+1]\). In particular,
\[
\boxed{D'\in\mathcal P((a,a+2)),\qquad
m(D')=n\,m(V)+m(I).}
\tag{15}
\]
Thus removing the trivial lowest layer produces a complex entirely above the old head phase, with two standard cohomology layers. It does not produce a coherent quotient to which the established forbidden-map argument applies. The middle sheaf \(\mathcal H^{-2}(D)\) is necessarily nonzero: if it vanished, \(D'=F[1]\), and the first arrow in (14) would vanish because \(\operatorname{Hom}(V[2],F[1])=0\). That contradicts its nonzero upper HN term.

The remaining data include the standard truncation class
\[
\xi\in\operatorname{Ext}^2\bigl(F,\mathcal H^{-2}(D)\bigr)
\tag{16}
\]
and the extension in (12). No vanishing of these groups follows here from simplicity or generic generation of \(V\). The exact mass identity (15) concerns the obstruction complex, rather than a newly smaller point-equivalence family.

## The lower band has its own degree-two obstruction

Now assume \(\operatorname{End}(V)=\mathbf C\), so the [fixed spherical cone](general-coupled-orbit-selection.md) is \(L=T_B^{-1}O[2]\). Retain the HN cut
\[
H\longrightarrow L\longrightarrow K,
\qquad H=V_{>\beta}\in\mathcal P((\beta,a)),
\qquad K\in\mathcal P((\beta-1,\beta]),
\qquad\operatorname{Hom}(K,B)=0.
\tag{17}
\]
Here \(K\) is the kernel of \(V_{\le\beta}\twoheadrightarrow B\otimes W^\vee\) in the heart ending at \(\beta\). Put \(H'=T_BH\) and \(K'=T_BK\).

**Proposition.** The all-point family \(Q_y=T_B^{-1}k(y)\in\mathcal P((\beta,a))\) forces
\[
K'\in\operatorname{Perf}^{[-2,-1]}(Y),
\qquad H'\in\operatorname{Perf}^{[-2,0]}(Y).
\tag{18}
\]
If \(K\ne0\), then
\[
\boxed{
\mathcal H^{-2}(H')=0,
\qquad 0\longrightarrow O\longrightarrow\mathcal H^{-2}(K')
\longrightarrow\mathcal H^{-1}(H')\longrightarrow0.
}
\tag{19}
\]
Writing \(F_K=\mathcal H^{-1}(K')\), the known orthogonality says only
\[
\operatorname{Hom}(F_K,O)=0.
\tag{20}
\]

For (18), phase separation, Calabi–Yau duality and (17), together with \(R\operatorname{Hom}(L,Q_y)=\mathbf C[-2]\), give
\[
R\operatorname{Hom}(K,Q_y)\in D^{[1,2]}(\mathbf C),
\qquad R\operatorname{Hom}(H,Q_y)\in D^{[0,2]}(\mathbf C).
\]
The point-fiber criterion after applying \(T_B\) proves the asserted Tor bounds.

The transformed triangle is \(H'\to O[2]\to K'\). Its lowest cohomology gives
\[
0\longrightarrow\mathcal H^{-2}(H')\longrightarrow O
\longrightarrow\mathcal H^{-2}(K')
\longrightarrow\mathcal H^{-1}(H')\longrightarrow0.
\tag{21}
\]
The sheaf \(\mathcal H^{-2}(K')\) is torsion-free, being the kernel of a map of local vector bundles. Any nonzero subsheaf \(\mathcal H^{-2}(H')\subset O\) has rank one; its torsion quotient embeds in that torsion-free sheaf, so this subsheaf must equal \(O\). The canonical lowest truncation then splits \(H'\to O[2]\), giving \(H\simeq L\oplus K[-1]\). Phase separation forbids the summand \(K[-1]\), so this case forces \(K=0\). Otherwise (21) is exactly (19).

Finally, \(T_BB=R[1]\). The triangle \(O[1]\to R[1]\to V\), the Tor bounds in (18), and the standard truncation of \(K'\) give
\[
\operatorname{Hom}(K,B)
=\operatorname{Hom}(K',R[1])
\simeq\operatorname{Hom}(K',O[1])
\simeq\operatorname{Hom}(F_K,O).
\tag{22}
\]
The canonical section in (19) belongs to degree minus two, while the forbidden map in (22) detects degree minus one. They do not contradict one another. In particular, these deductions alone do not exclude \(H=0\), \(K=L\), \(K'=O[2]\). This is a permitted residual configuration of the proved constraints, not a constructed projective HN example.

## A realized obstruction to lifting the coherent quotient

The failure of the elementary lifting step already occurs inside the original geometry. At a generic point \(z\) where the head has minimum deformation dimension, take
\[
D_z=A_z[1].
\tag{23}
\]
Then
\[
\mathcal H^{-3}(D_z)=O,\qquad
\mathcal H^{-2}(D_z)=V,\qquad
\mathcal H^{-1}(D_z)=k(z),
\qquad \operatorname{Ext}^{0,1}(D_z,B)=0.
\tag{24}
\]
The actual diagonal coupling is invertible there, so \(\operatorname{Hom}(V,A_z)=0\): the map \(\operatorname{Hom}(V,k(z))\to\operatorname{Hom}(V,B)\) is injective because its composite with ordinary evaluation is that invertible coupling. Consequently a nonzero coherent quotient \(V\twoheadrightarrow k(z)\) does not lift to \(V\to D_z[-1]\).

This is not an example of the fixed cokernel \(D\): its phase is \(a+1\), so it violates the essential upper phase bound in (3). It shows that the coherent quotient, trivial lowest layer and actual spherical extension class by themselves do not justify the missing lift. A successful elimination must use the fixed cokernel's stricter phase range together with its extension data.

The new all-point constraints do not imply \(D=0\) or \(K=0\). The earlier genuine mass subtraction when \(K=0\) therefore remains conditional, and no bound for arbitrary alternating words or descent below the optimized original mass is established.
