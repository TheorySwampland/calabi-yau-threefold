# HN confinement of the transverse bundle

Date: 2026-10-23. Status: an unconditional open phase interval for every HN factor of the actual transverse bundle, and strict inverse-line-twist mass comparison without a semistability hypothesis on that bundle. The deductions await independent review. They do not yet force the transverse mass below the spherical tail's mass or bound optimized partner heights.

The entire HN filtration of the transverse bundle is now controlled. Its phases lie strictly between the stable head's phase minus one and the head's phase. The upper bound follows from the global family of distinct stable heads; the lower bound uses the actual Fourier functor on inverse point ideals. Consequently the inverse-line-twist point is a nonsplit extension in one common heart, and its mass is strictly smaller than the sum of the transverse bundle's mass and the head's mass. This removes the semistability assumption in [the preceding strict mass theorem](general-global-mass-selection.md).

## Scope and notation

Work with the transported stability condition \(\tau\) on \(D^b(Y)\), in the actual global two-factor HN setup of [the fixed-tail theorem](general-global-factor-determinant.md). Thus
\[
A_y\longrightarrow k(y)\longrightarrow B=R[3]
\tag{1}
\]
is an HN sequence in one fixed heart at every \(y\), the heads are pairwise nonisomorphic and stable, and the fixed tail \(B\) is stable and spherical. Write
\[
a=\phi_\tau(A_y),\qquad \beta=\phi_\tau(B),
\qquad a-1<\beta<a.
\tag{2}
\]
The normalized inverse tail and head functor are
\[
\mathcal O_Y\longrightarrow R\longrightarrow V[-1],
\qquad
F=\operatorname{Cone}\bigl(\mathrm{Id}
\longrightarrow R[3]\otimes R\Gamma(-)\bigr)[-1].
\tag{3}
\]
Assume \(V\ne0\). We use the established spherical-tail consequences
\[
\operatorname{Ext}^1(V,R)=0,
\qquad
F(T_{\mathcal O_Y}k(y))
\simeq k(y)\oplus V[-1],
\qquad T_{\mathcal O_Y}k(y)=I_y[1].
\tag{4}
\]
The Fourier adjoint \(F^\dagger\) exists by smooth projectivity.

The phase-confinement and strict-mass arguments below do not use generic minimum self-Ext of the head, Picard rank one, or a free variation of \(\kappa\). They use the actual global stable-head family and its spherical-tail structure. Generic minimum is used only in the final statement about generic surjectivity of the tail-coupling evaluation map. The optional uniform-gap corollary uses the numerical support property, with the external stability input kept as in [the mass-sublevel theorem](general-partner-conjugacy-bound.md).

## The upper bound for coherent sheaves

**Proposition.** Every nonzero torsion-free coherent sheaf \(G\) on \(Y\) satisfies
\[
\boxed{\phi_\tau^+(G)<a.}
\tag{5}
\]

Let \(S\to G\) be its first nonzero HN term, of phase \(s\ge a\), if one exists. Since the maximum phase of every \(k(y)\) is \(a\), slicing orthogonality gives
\[
\operatorname{Hom}(S,k(y)[j])=0,
\qquad j<0.
\tag{6}
\]
The skyscraper fiber test implies \(S\in D_{\mathrm{std}}^{\le0}(Y)\). Explicitly,
\[
R\operatorname{Hom}(S,k(y))
\simeq (L i_y^*S)^\vee;
\]
the vanishings in (6) remove all positive degrees of every derived fiber. Derived Nakayama gives the asserted standard-cohomology bound.

If \(s>a\), the same vanishing holds also for \(j=0\), so \(S\in D_{\mathrm{std}}^{\le-1}(Y)\). Then \(\operatorname{Hom}(S,G)=0\), contradicting the nonzero first HN map.

If \(s=a\), the triangle (1) gives
\[
\operatorname{Hom}(S,k(y))\simeq\operatorname{Hom}(S,A_y).
\tag{7}
\]
Here both \(\operatorname{Hom}(S,B)\) and \(\operatorname{Hom}(S,B[-1])\) vanish by phase. The semistable object \(S\) has a finite Jordan–Hölder filtration in \(\mathcal P(a)\). A nonzero map to the stable \(A_y\) requires \(A_y\) among its constituents, and global injectivity of the head family therefore allows only finitely many such \(y\). Since \(S\in D_{\mathrm{std}}^{\le0}\), (7) says that \(H^0_{\mathrm{std}}(S)\) is supported at finitely many points. Every map \(S\to G\) factors through this zero-dimensional sheaf and vanishes because \(G\) is torsion-free. This is the final contradiction.

In particular, (5) applies to \(V\). This conclusion does not follow merely from its global sections or its numerical class.

## The lower bound from the actual Fourier functor

**Proposition.** The transverse bundle satisfies
\[
\boxed{\phi_\tau^-(V)>a-1.}
\tag{8}
\]

First let \(C\) be any stable object of phase \(c<a-1\). For all \(y\),
\[
\operatorname{Hom}(A_y,C[j])=0,
\qquad j\le1.
\tag{9}
\]
Set \(D=F^\dagger C\). Adjunction turns (9) into \(\operatorname{Hom}(k(y),D[j])=0\) for \(j\le1\). Point duality on the smooth Calabi–Yau threefold identifies
\[
R\operatorname{Hom}(k(y),D)\simeq L i_y^*D[-3].
\tag{10}
\]
Hence all derived fibers of \(D\) have no cohomology below degree \(-1\), and \(D\in D_{\mathrm{std}}^{\ge-1}(Y)\).

Now use the genuine direct summand in (4). The space \(\operatorname{Hom}(V,C)\) is a direct summand of
\[
\begin{aligned}
\operatorname{Hom}(F(T_{\mathcal O_Y}k(y)),C[-1])
&\simeq\operatorname{Hom}(I_y[1],D[-1])\\
&=\operatorname{Hom}(I_y,D[-2])=0.
\end{aligned}
\tag{11}
\]
The last equality uses \(D[-2]\in D_{\mathrm{std}}^{\ge1}\), while \(I_y\) is a coherent sheaf. Thus \(\operatorname{Hom}(V,C)=0\).

The same proof works for \(c=a-1\), unless \(C[1]\simeq A_z\) for some \(z\). Indeed, distinct stable objects of the same phase have no Hom. In that exceptional case, rotate the shifted point-tail triangle to
\[
R[1]\longrightarrow A_z[-1]\longrightarrow k(z)[-1].
\tag{12}
\]
Both \(\operatorname{Hom}(V,R[1])\) and \(\operatorname{Hom}(V,k(z)[-1])\) vanish, the former by (4) and the latter by negative Ext between sheaves. Hence \(\operatorname{Hom}(V,C)=0\) here as well.

If the bottom HN phase of \(V\) were at most \(a-1\), take a stable Jordan–Hölder quotient \(C\) of that last HN term. The composite \(V\to C\) is nonzero, contradicting the preceding vanishing. This proves (8).

Combining the two propositions gives the full, unconditional confinement
\[
\boxed{V\in\mathcal P((a-1,a)).}
\tag{13}
\]
In particular, no evaluation-defect exception or separate global-generation assumption is needed for the lower endpoint. The direct-summand identity in (4) is stronger than an argument using only the standard cohomology of \(F^\dagger V\).

## Strict mass for an arbitrary HN filtration

We need a general extension fact.

**Lemma.** Let \(A\) be stable of phase \(a\), let \(U\in\mathcal P((a-1,a))\), and let
\[
U\longrightarrow E\longrightarrow A\longrightarrow U[1]
\tag{14}
\]
be a nonsplit extension. Then
\[
m_\tau(E)<m_\tau(U)+m_\tau(A),
\qquad E\in\mathcal P((a-1,a)).
\tag{15}
\]

For semistable \(U\), the strict mass statement is the two-ray argument of the preceding note. A real linear functional equals the norm on the phase rays of \(U,A\) and strictly exceeds it on interior rays. Equality of masses would put every HN factor on an endpoint. The phase-\(a\) HN term would map isomorphically to stable \(A\), since its kernel cannot map to the lower-phase \(U\), splitting the extension.

For arbitrary \(U\), induct on its HN length. Let \(Q\) be the lowest semistable HN quotient and \(U'\) the preceding part. Project the nonzero extension class \(A\to U[1]\) to \(Q[1]\). If it remains nonzero, the resulting nonsplit extension \(E_Q\) obeys the semistable strict inequality, and octahedrality gives
\[
m_\tau(E)\le m_\tau(U')+m_\tau(E_Q)
<m_\tau(U)+m_\tau(A).
\]
If it becomes zero, it lifts uniquely and nontrivially to \(U'[1]\), because \(\operatorname{Hom}(A,Q)=0\). Apply induction to that extension and then the mass triangle inequality for the remaining quotient \(Q\). This proves strictness in every case.

Extension closure first puts \(E\) in \(\mathcal P((a-1,a])\). A nonzero phase-\(a\) HN term would again map isomorphically to \(A\): its map to \(U\) is zero, and a kernel in \(\mathcal P(a)\) cannot inject into \(U\). This would split (14). Therefore its maximum phase is strictly less than \(a\), proving the second assertion in (15).

Apply the lemma to the actual inverse-line-twist triangle
\[
V\longrightarrow P_y=T_{\mathcal O_Y}^{-1}k(y)
\longrightarrow A_y\longrightarrow V[1].
\tag{16}
\]
It is nonsplit for every \(y\), because \(P_y\) is simple and both other terms are nonzero. Equation (13) places all terms in the required rotated heart. Consequently
\[
\boxed{
m_\tau(P_y)<m_\tau(V)+m_\tau(A_y),
\qquad P_y\in\mathcal P((a-1,a))
\quad\text{for every }y.
}
\tag{17}
\]
The inverse spherical twist therefore lowers the maximum HN phase of the entire point family strictly. Its mass need not decrease without comparing \(m_\tau(V)\) to the tail mass.

Since the original point mass is \(m_\tau(A_y)+m_\tau(B)\), (17) gives genuine equivalence-producing mass descent whenever
\[
m_\tau(V)\le m_\tau(B).
\tag{18}
\]
Thus every optimized presentation in this nonzero-bundle branch must satisfy the now unconditional strict condition
\[
\boxed{m_\tau(V)>m_\tau(B).}
\tag{19}
\]
No semistability hypothesis on \(V\), generic-point restriction, or normality of the excess divisor remains in this conclusion.

## The normalized line and a uniform gap

The triangle
\[
V[1]\longrightarrow\mathcal O_Y[3]\longrightarrow B
\tag{20}
\]
is now an actual HN cut at phase \(a\): every phase of \(V[1]\) lies in \((a,a+1)\), whereas \(\beta<a\). Hence
\[
m_\tau(\mathcal O_Y)=m_\tau(V)+m_\tau(B),
\qquad
\phi_\tau^-(\mathcal O_Y[3])=\beta,
\qquad
a<\phi_\tau^+(\mathcal O_Y[3])<a+1.
\tag{21}
\]
At an optimized presentation, (19) therefore implies \(m_\tau(\mathcal O_Y)>2m_\tau(B)\).

If \(\tau\) has the numerical support property used in the finite-mass theorem, the strict comparison is uniform over this fixed family. Put \(M=m_\tau(V)+m_\tau(A_y)\). The mass spectrum below \(M\) is finite, and (17) bounds every \(m_\tau(P_y)\) strictly below \(M\). Thus there is a presentation-dependent \(\epsilon_m>0\) with
\[
m_\tau(P_y)\le M-\epsilon_m\quad\text{for all }y.
\tag{22}
\]
Similarly, only finitely many HN-factor numerical classes occur under that mass bound. Their phases in \((a-1,a)\) give a presentation-dependent \(\epsilon_\phi>0\) with
\[
P_y\in\mathcal P([a-1+\epsilon_\phi,a-\epsilon_\phi])
\quad\text{for all }y.
\tag{23}
\]
At an optimized minimum, (22) strengthens (19) to \(m_\tau(V)-m_\tau(B)\ge\epsilon_m\). Neither gap is asserted to be uniform across partner presentations.

## Where the tail coupling lies

There is a further exact localization inside the interval (13). Let
\[
C=V_{\le\beta},\qquad H=V_{>\beta},
\qquad H\longrightarrow V\longrightarrow C
\tag{24}
\]
be the HN cut. Then \(C\in\mathcal P((a-1,\beta])\). Every map \(V\to B\) factors uniquely through \(C\), by phase vanishing for \(H\) and \(H[1]\).

The canonical connecting map \(\delta_y:A_y\to V[1]\) gives a composition map
\[
\operatorname{Hom}(V,B)
\longrightarrow\operatorname{Ext}^1(A_y,B).
\tag{25}
\]
Under the established identifications \(\operatorname{Hom}(V,B)=H^0(Y,V)\) and \(\operatorname{Ext}^1(A_y,B)=V_y\), this is ordinary evaluation of sections.

For completeness, the triangle \(V[1]\to\mathcal O_Y[3]\to B\) identifies \(\operatorname{Hom}(V,B)\) with \(\operatorname{Ext}^1(\mathcal O_Y[3],B)=H^1(R)=H^0(V)\), since the adjacent self-Ext groups of \(B\) vanish. Octahedrality identifies the composite \(A_y\xrightarrow{\delta_y}V[1]\to\mathcal O_Y[3]\) with the map through \(k(y)\) and its Calabi–Yau fundamental class. Composing with a section in \(H^1(R)\) evaluates that section at \(y\). Finally, the tail triangle identifies \(\operatorname{Ext}^1(k(y),B)\) with \(\operatorname{Ext}^1(A_y,B)\). This proves (25) with its actual coupling, independently of a choice of symmetric matrix.

In the generically minimally deforming branch, global sections of \(V\) generate it generically. Thus (25) is generically surjective, and the projected attachment \(A_y\to C[1]\) is nonzero and generates every one of the \(\operatorname{rank}V\) cross-extension directions through maps \(C\to B\). In particular \(C\ne0\). The tail coupling cannot be attributed only to HN factors above the tail's phase.

## Remaining inequality

The subsequent [coupled-band theorem](general-coupled-band-selection.md) makes the universal tail map epimorphic in a rotated heart and identifies its fixed cokernel in the original heart. Actual section evaluation couples the inverse line and inverse tail twists through a fixed cone, spherical when \(V\) is simple. Exact mass profiles leave two candidates in each analyzed infinite twist orbit. They do not yet force mass descent or control arbitrary alternating words.

The actual transverse HN filtration is now confined to one open unit interval, and strict mass comparison holds without an additional stability hypothesis on \(V\). This gives a whole-family inverse-twist phase descent and excludes \(m_\tau(V)\le m_\tau(B)\) at an optimized presentation.

The unresolved branch has \(m_\tau(V)>m_\tau(B)\), with nonzero tail coupling already present in \(V_{\le\beta}\). No argument here reverses that mass inequality, bounds its excess uniformly, or produces a smaller coupled divisor cone. The strict phase decrease also does not by itself imply a mass decrease or termination of repeated equivalence moves. These are the remaining selection steps.
