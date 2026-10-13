# Pentagon completion obstruction

Research date: 2026-10-12. This note proves that the unchanged component pair of [cremona-pentagon-interface.md](cremona-pentagon-interface.md) cannot be completed to a semistable central fibre in the original toric/disjoint-boundary-curve-blowup class. The obstruction concerns the unused endpoint surfaces, independently of the proposed exterior or its affine interpretation.

A conic centre repairs the unused endpoint equation, but creates incompatible vertical double surfaces. For the fixed choice \(a=2\), this second obstruction persists under further allowed centres disjoint from the shared section and jointly disjoint in the same toric predecessor. The result leaves a specific modification by two section curves outside its scope; no universal obstruction to all possible modifications is asserted.

Update, 2026-10-13: [the protected-corner argument](pentagon-protected-corner.md) closes that two-centre escape, and [the nef endpoint argument](pentagon-nef-residual-obstruction.md) completes the exclusion for every integer parameter after any additional jointly disjoint original centres preserving the shared section in the fixed predecessors. Changes to those hypotheses remain outside the result.

## Normal descent on a boundary surface

Let \(V\) be obtained from a smooth toric threefold \(\overline V\) by blowing up pairwise disjoint allowed boundary curves. Let \(S\) be the strict transform of a toric boundary surface \(\overline S\). Partition the centres into those contained in \(\overline S\), those meeting it transversally, and those disjoint from it.

The transverse centres induce ordinary blowups at distinct smooth boundary points of \(\overline S\), giving

\[
\pi:S\longrightarrow\overline S.
\]

A centre contained in \(\overline S\) is Cartier there, so it does not change the surface. It changes its ambient normal by subtracting the centre divisor. Since all centres are disjoint, every contained centre avoids all the transverse blowup points. Its strict transform is therefore its pullback as a divisor. Consequently

\[
\boxed{
N_{S/V}
=\pi^*\left(
N_{\overline S/\overline V}
-\sum_{\Gamma\subset\overline S}\Gamma
\right).
}
\tag{1}
\]

In particular the normal has degree zero on every internal exceptional curve of \(\pi\). This remains true when \(S\) itself hosts other centres; no degree-two assumption on the neighboring component is needed.

Suppose a fixed boundary surface \((S,C)\) with normal \(L\) is glued to a component of this original class. Let \(F_1,\ldots,F_n\) be the neighboring component's internal exceptional system. Then

\[
n=e(S\setminus C),
\qquad C\cdot F_j=1,
\qquad N_{S/V'}\cdot F_j=0.
\]

The semistable equation \(L+N_{S/V'}=-C\) forces

\[
\boxed{L\cdot F_j=-1\quad\text{for every }j.}
\tag{2}
\]

Thus the fixed normal must have degree minus one on an entire disjoint internal toric exceptional system. Being non-nef somewhere is insufficient.

## Unchanged endpoint

Retain the pentagon notation of [cremona-pentagon-interface.md](cremona-pentagon-interface.md):

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\qquad
C=E_1+L_{12}+E_2+L_{23}+L_{14},
\]

with four points in general position, \(L_{ij}=H-E_i-E_j\), and

\[
H'=2H-E_1-E_3-E_4,
\quad
N_1=-H+aE_2,
\quad
N_2=-H'+(1-a)E_2.
\]

The two unused endpoint normals are \(-N_1\) and \(-N_2\). The only nonboundary \((-1)\)-curves are

\[
E_3,\ E_4,\ L_{13},\ L_{24},\ L_{34}.
\tag{3}
\]

For completeness, every \((-1)\)-curve other than an exceptional \(E_i\) has plane image of degree \(d\ge1\) and multiplicities \(m_i\ge0\). Adjunction and self-intersection give

\[
\sum_i m_i=3d-1,
\qquad \sum_i m_i^2=d^2+1.
\]

Cauchy's inequality implies \((3d-1)^2\le4(d^2+1)\), hence \(d=1\). Exactly two multiplicities are one. Thus the complete list is the four \(E_i\) and the six \(L_{ij}\); removing the five boundary curves gives (3).

The unused normal degrees are

| Curve | \(E_3\) | \(E_4\) | \(L_{13}\) | \(L_{24}\) | \(L_{34}\) |
|---|---:|---:|---:|---:|---:|
| \(-N_1=H-aE_2\) | \(0\) | \(0\) | \(1\) | \(1-a\) | \(1\) |
| \(-N_2=H'+(a-1)E_2\) | \(1\) | \(1\) | \(0\) | \(a\) | \(0\) |

Each row has at most one entry equal to minus one, for every integer \(a\). But \(e(S\setminus C)=2\), so any original-class neighbor would supply two disjoint exceptional curves satisfying (2). This is impossible. A toric neighbor is also impossible because this surface charge is nonzero. Therefore

\[
\boxed{
\text{The unchanged Cremona component pair has no completion}
\text{ in the original component class, for any }a.
}
\tag{4}
\]

This excludes arbitrary choices of additional neighboring components while retaining the two given components and their full boundary. It does not claim invariance under modifications of those components.

## Conic repair and its new face

Take a generic smooth plane conic avoiding all four \(p_i\), and let \(\Gamma\subset S\) be its strict transform, of class \(2H\). Place it in the unused section of \(V_1\) and blow it up. This is an allowed centre in the same toric predecessor: it avoids the two old fibre centres. It meets each of \(L_{12},L_{23},L_{14}\) twice, transversally away from the boundary nodes, and meets neither \(E_1\) nor \(E_2\).

The unused normal changes to

\[
M=-N_1-\Gamma=-H-aE_2.
\]

It now has degree minus one on both \(L_{13}\) and \(L_{34}\). The required neighboring normal is

\[
-C-M=-H'+(a+1)E_2,
\tag{5}
\]

which descends through the same Cremona toric blowdown. Thus the conic really repairs the endpoint equation. The section-killing and projective local construction are separate from the following completion obstruction.

For each boundary component \(C_i\) met by \(\Gamma\), the vertical surface

\[
T_i=\mathbb P_{C_i}(\mathcal O\oplus N_1^{-1}|_{C_i})
\]

was toric with four boundary components. The new blowup makes its strict transform an internal two-point blowup, with both points on its unused-section boundary. Its normal in the component remains the pullback of

\[
N_{T_i/V_1}=q_i^*N_{C_i/S}.
\]

In particular its normal has degree zero on the ruling fibre. The aligned matching theorem of [surface-blowdown-matching.md](surface-blowdown-matching.md) requires degree minus one on that fibre whenever this new bad surface is matched to an original-class component. Equation (1) removes any exception for a neighbor that also hosts centres on the surface. Hence

\[
\boxed{
\text{The conic-only modification also has no original-class completion.}
}
\tag{6}
\]

The failure is on newly bad vertical faces. Adding toric caps cannot resolve it.

## Protected positive section

The following surface lemma controls further modifications.

**Lemma.** Let \(T_0=\mathbb F_e\) with \(e\ge1\), with its toric boundary consisting of the sections \(A^2=e\), \(B^2=-e\), and two fibres. Blow up \(n\ge1\) distinct smooth boundary points, all outside \(A\), to obtain \((T,D)\). Write \(f\) for the fibre class on \(T\). A normal class \(L=-m f\), with an integer \(m\ge1\), cannot satisfy semistable matching with an original-class neighbor on this surface.

**Proof.** If \(F_j\) were the neighbor's internal exceptional curves, (2) would give \(m(f\cdot F_j)=1\). Thus \(m=1\) and each \(F_j\) maps to a section \(G_j\) of \(T_0\to\mathbb P^1\). None is a blowup exceptional curve, since those have fibre degree zero. A nonboundary section has class \(B+b_j f\), with \(b_j\ge e\), because its intersection with \(B\) is nonnegative. Since no point on \(A\) was blown up,

\[
A\cdot F_j=A\cdot G_j=b_j.
\]

But \(D\cdot F_j=1\). If \(e\ge2\), this is already impossible. For \(e=1\), it forces \(b_j=1\): every \(F_j\) meets \(A\) once and avoids the other three boundary components.

Let \(r\) be the number of blown-up points on \(B\), and \(t_0,t_\infty\) the numbers on the two boundary fibres, so \(n=r+t_0+t_\infty\). Contracting the \(n\) curves \(F_j\) to the proposed toric surface would leave the cyclic boundary self-intersections

\[
(1+n,\,-t_0,\,-1-r,\,-t_\infty).
\tag{7}
\]

In a smooth complete toric fan with four rays, a boundary curve with positive self-intersection has neighboring boundary curves of self-intersection zero. One can check this directly: after fixing consecutive rays \((1,0),(0,1)\), the others have the form \((-1,a),(b,-1)\); smoothness gives \(ab=0\), the Hirzebruch fan. Thus (7) forces \(t_0=t_\infty=0\).

All blowups are then on \(B\). But \(G_j\) has class \(B+f\) and \(G_j\cdot B=0\), so it avoids all those points. Its strict transform still has self-intersection one, contradicting \(F_j^2=-1\). This proves the lemma.

## Persistent obstruction at \(a=2\)

Fix \(a=2\). Consider the vertical face over \(C_4=L_{23}\). Before the conic modification it is \(T_0=\mathbb F_1\). Its intersection \(A\) with the shared section \(S_0\) has

\[
A^2=N_1\cdot L_{23}=1,
\]

whereas its unused-section boundary has self-intersection minus one. The ambient normal of this vertical face is \(-f\): in the toric predecessor, \(L_{23}\) has self-intersection zero, and the old fibre centre over \(p_3\) subtracts one fibre from the normal class. Equivalently, after the old base blowup \(L_{23}^2=-1\) and the normal is \(q^*\mathcal O_{\mathbb P^1}(-1)\).

Now allow any additional original centres that are jointly pairwise disjoint in the same toric predecessor and disjoint from the shared section \(S_0\). No such centre can be hosted in this vertical face. Indeed, any complete irreducible nonboundary curve in \(\mathbb F_1\) disjoint from its positive section would have class \(dB\); its negative intersection with \(B\) forces it to equal the boundary curve \(B\), which is not an allowed centre. All additional changes to the vertical face are consequently transverse point blowups away from \(A\), and its normal remains the pullback of \(-f\).

If any new centre meets this face, it becomes bad, and the protected-positive-section lemma applies. In particular the conic meets it twice. Hence

\[
\boxed{
\begin{gathered}
\text{At }a=2,\text{ the conic-modified component cannot be completed}\
\text{after any further jointly disjoint original centres preserving }S_0.
\end{gathered}
}
\tag{8}
\]

The same conclusion holds for any modification that meets this protected vertical face under the stated preservation conditions. It concerns actual surface normals and toric boundary self-intersections; no toric-link or affine-meridian hypothesis is used.

## Single-centre scope and remaining escape

One can also classify a single unused-section centre that repairs the endpoint when \(a=2\). Such a curve avoids \(E_3,E_4\), so its class is

\[
\Gamma=dH-m_1E_1-m_2E_2.
\]

After subtracting \(\Gamma\), the unused normal has degrees zero on \(E_3,E_4\), and degrees

\[
1-d+m_1,\qquad 1-d+m_2-2,\qquad 1-d
\]

on \(L_{13},L_{24},L_{34}\), respectively. The first two curves meet, so a disjoint eligible pair must contain \(L_{34}\), forcing \(d=2\). An irreducible plane conic is smooth, hence \(m_1,m_2\le1\). The only eligible pair is therefore \(L_{13},L_{34}\), with \(m_1=0\). Such a conic, possibly through \(p_2\), meets the protected curve \(L_{23}\) in \(2-m_2>0\). Thus every single-centre endpoint repair of this kind is excluded by (8).

There is a concrete limitation to this result. Two distinct fibres of the ruling \(|H-E_2|\), placed in the unused section, are disjoint allowed curves. Their sum is \(2H-2E_2\), and subtracting this sum changes the unused normal to \(-H\), which has degree minus one on \(L_{13},L_{34}\). These two curves avoid both \(L_{12}\) and \(L_{23}\); they meet only \(E_2\) and \(L_{14}\) in the boundary. The protected-positive-section argument therefore does not exclude this two-centre modification. Its newly bad vertical faces still fail the immediate aligned matching test, but further changes on those faces are not ruled out here.

Likewise, modifications that change the shared interface, abandon joint disjointness in the fixed toric predecessor, or leave the original component class require another argument. The proven result excludes the unchanged pentagon pair and its single-centre section-killing repair with the shared interface preserved. It does not produce a global semistable completion or settle the unrestricted Hodge-boundedness question.
