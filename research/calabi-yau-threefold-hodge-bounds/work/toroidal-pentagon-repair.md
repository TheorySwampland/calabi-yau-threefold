# Toroidal pentagon repair

Research date: 2026-10-13. Boundary-stratum blowups genuinely remove the protected-corner obstruction of the two-centre Cremona modification. The construction below gives an actual projective log Calabi–Yau component, repairs both newly bad vertical-face normals, and preserves its logarithmic second Chern class by pullback. Its modified shared normal admits a projective-bundle partner with common ample polarization.

This is an interface construction with uncompleted boundary. Its chosen partner has a nef unused endpoint, so leaving that partner unchanged still prevents an original-class completion. The construction isolates what a change of predecessor can repair and the new obstruction that remains.

The calculations are new deductions, pending independent review.

## Initial component

Use $S$, its anticanonical pentagon $C$, and the two Cremona blowdowns from [cremona-pentagon-interface.md](cremona-pentagon-interface.md). Fix $a=2$ and write

\[
N=-H+2E_2,\qquad
V=\mathbb P_S(\mathcal O\oplus N^{-1}).
\]

Let $S_0$ be the section of normal $N$, and $S_\infty$ the other section. Choose two general disjoint fibres $\Gamma_1,\Gamma_2\in|H-E_2|$ in $S_\infty$, avoiding the old fibre centres in the toric predecessor. Blow them up, omitting their exceptional divisors from the logarithmic boundary, to obtain $(V^*,B^*)$.

As in the preceding two-centre calculation, the unused section remains the surface $S$ and has normal

\[
H-2E_2-(2H-2E_2)=-H.
\tag{1}
\]

The only vertical faces internally blown up by these centres are those over $E_2$ and $L_{14}$. Each acquires two distinct smooth points on its unused-section boundary. Before those two point blowups, the faces are respectively $\mathbb F_2$ and $\mathbb F_1$. Their shared sections have squares $-2$ and $-1$, and both ambient normals are $-f$.

## Boundary-stratum modification

The curves

\[
C_2=S_0\cap T_{E_2},\qquad
C_{14}=S_0\cap T_{L_{14}}
\tag{2}
\]

are disjoint boundary strata of $V^*$. Blow up their union and include both exceptional divisors $Q_2,Q_{14}$ in the logarithmic boundary:

\[
b:(\widehat V,\widehat B)\longrightarrow(V^*,B^*).
\tag{3}
\]

This is a projective toroidal blowup. The centres lie in exactly two boundary components, and the inclusion of the exceptional divisor gives

\[
K_{\widehat V}+\widehat B=b^*(K_{V^*}+B^*)\sim0.
\tag{4}
\]

The operation is deliberately outside the fixed-predecessor, shared-normal-preserving hypotheses of [pentagon-nef-residual-obstruction.md](pentagon-nef-residual-obstruction.md). It modifies the shared normal and introduces new boundary divisors.

Each centre is Cartier in $S_0$ and in its vertical host. Thus the displayed surfaces themselves do not change under (3); their ambient normals subtract their centre divisors. In particular

\[
N_{S_0/\widehat V}=N-E_2-L_{14}.
\tag{5}
\]

## Vertical-face repair

Both cases can be calculated together. On the original ruled face put

\[
A^2=-e,\qquad B=A+ef,\qquad e\in\{1,2\},
\]

where $A$ is the shared section and $B$ the unused section. After the two point blowups on $B$, let $P_1,P_2$ denote the exceptional classes. The surface boundary and its new ambient normal are

\[
D=2A+(e+2)f-P_1-P_2,
\qquad L=-f-A.
\tag{6}
\]

The curves $F_i=f-P_i$ are actual disjoint $(-1)$-curves. They satisfy

\[
L\cdot F_i=-1,
\qquad
(-D-L)\cdot F_i=0.
\tag{7}
\]

Contracting them performs the usual elementary transformation at the two unused-section points. The two boundary section squares become $2-e$ and $e-2$. Let $B'$ denote the image of the strict unused section. Then

\[
g^*B'=A+ef-P_1-P_2,
\qquad
-D-L=g^*(-B'-f).
\tag{8}
\]

For $e=1$ the new toric surface is $\mathbb F_1$, with $B'$ its negative section; for $e=2$ it is $\mathbb F_0$. Equation (8) supplies an actual complementary toric normal, realizable as the designated-section normal of a toric projective bundle over that toric surface. Blowing up the bundle fibres over the inverse elementary-transform points produces the required common non-toric surface and its normal. Thus both changed vertical faces have actual original-class candidate neighbors, not just matching lattice vectors.

The new exceptional boundary surfaces are toric as well. Along a centre $C_j\simeq\mathbb P^1$, the two normal degrees are $-1$ inside $S_0$ and $-e$ inside the vertical face. The normal extension splits, since $H^1(\mathbb P^1,\mathcal O(e-1))=0$. Hence

\[
Q_j=\mathbb P_{\mathrm{lines}}(\mathcal O(-1)\oplus\mathcal O(-e))
\simeq\mathbb F_{e-1}.
\]

Writing $u$ for its negative section and $f$ for its fibre, its toric boundary and ambient normal are

\[
D_Q=2u+(e+1)f,
\qquad N_{Q/\widehat V}=-u-ef.
\tag{9}
\]

The complementary normal is $-u-f$, again a toric line bundle admitting a projective-bundle realization. The other vertical faces undergo only corner blowups at the endpoints of (2); their logarithmic pairs remain toric.

## Shared partner and polarization

The shared surface remains $(S,C)$. Its two affected boundary curves now meet $Q_2,Q_{14}$ in place of the old vertical faces, but the boundary on $S$ itself is unchanged. Put

\[
M=-H'+L_{14}.
\tag{10}
\]

Since $L_{14}=E'_3$ in the second Cremona presentation, $M$ descends through the second toric blowdown $g:S\to Y_2$. Moreover

\[
(N-E_2-L_{14})+M=-C.
\tag{11}
\]

Consequently

\[
W=\mathbb P_S(\mathcal O\oplus M^{-1})
\tag{12}
\]

is an actual original-class projective-bundle partner: start over $Y_2$ and blow up its two fibres defining $g$. The designated section of (12) has normal $M$, giving (11).

There are common ample polarizations on $\widehat V$ and $W$. To see this directly, compose $\widehat V\to V\to S$ and choose a line bundle $R$ ample relative to that composite. For a fixed sufficiently positive ample $A$ on $S$, the bundles

\[
H_m=R\otimes\pi^*A^m
\]

are ample for large $m$. Their restriction to $S_0$ is $A_m=R|_{S_0}\otimes A^m$. On $W$, the bundle $\mathcal O_W(1)\otimes\pi^*A_m$ is ample for large $m$ and restricts to exactly $A_m$ on its designated section. Thus the two ample restrictions agree. Gluing the two components along this section gives a projective SNC pair: after taking sufficiently high powers, the restriction maps of section rings onto the common section ring are surjective, and their graded fibre product gives the projective pushout. Locally along the common section its equation is $xy=0$.

This is projectivity of the displayed two-component interface. Compatibility of the further candidate neighbors around triple curves has not been supplied.

## Charge under the toroidal modification

The logarithmic cotangent bundle pulls back under a boundary-stratum blowup:

\[
\Omega^1_{\widehat V}(\log\widehat B)
\simeq b^*\Omega^1_{V^*}(\log B^*).
\tag{13}
\]

Therefore $c_2(\widehat V,\widehat B)=b^*c_2(V^*,B^*)$. If a polarization is written

\[
\widehat H=b^*H-k_2Q_2-k_{14}Q_{14},
\]

then the projection formula, with $b_*Q_j=0$ as divisor classes, gives

\[
c_2(\widehat V,\widehat B)\cdot\widehat H
=c_2(V^*,B^*)\cdot H.
\tag{14}
\]

For a sufficiently positive fixed $H$, suitable positive integers $k_j$ make $\widehat H$ ample. Thus the toroidal repair has no additional logarithmic Chern charge at the matched polarization; one may fix the entire construction and its polarization once. The two earlier non-toroidal section-curve blowups have their own fixed positive contribution and are not claimed free. The partner (12) retains the projective-bundle logarithmic class $2[\text{fibre}]$, independently of $M$.

## New endpoint obstruction

The construction has not produced a complete central fibre. In fact the unused section of the chosen partner $W$ has normal

\[
-M=H'-L_{14}=H'-E'_3.
\tag{15}
\]

This is nef: it is the pullback of the pencil of lines through the third point in the second plane presentation. Its endpoint has positive surface charge two. An original-class neighboring component would require internal exceptional curves of degree $-1$ against (15), which nefness excludes. Hence leaving $W$ unchanged still prevents completion.

The unused endpoint on $\widehat V$ also remains only a candidate interface: its normal (1) has the complementary descended normal $-H'+E_2$, but no closed collection of all candidate neighbors has been glued. Further modifications of $W$, or a different global assembly, are necessary.

The finite operation (3) is therefore a concrete escape from the protected-corner argument, with exact charge control and common ampleness, followed by a new explicit obstruction. It does not establish a semistable smoothing, a toric-link comparison, or an unbounded-Hodge family.
