# Pentagon nef residual obstruction

Research date: 2026-10-13. The parameters $a=0,1$ left outside [pentagon-protected-corner.md](pentagon-protected-corner.md) also have no completion after additional jointly disjoint allowed centres preserving the shared section in the fixed toric predecessor. Their unused endpoint normals are nef. The main point is to prove that no allowed centre hosted in that endpoint can subtract a curve from its normal; additional transverse centres only pull the nef normal back.

Combined with the preceding note, this excludes such modifications of the entire Cremona component pair for every integer $a$. It remains a theorem about the specified fixed-predecessor, shared-interface-preserving original component class.

## General corner condition

Let a toric Hirzebruch surface have boundary sections $A,B$ and fibres $U,V$, with

\[
A^2=s,\qquad B^2=-s,\qquad U^2=V^2=0.
\tag{1}
\]

Blow up $r$ distinct smooth points on $B$ and $t$ on $U$, with $n=r+t>0$, leaving $A$ and $V$ untouched. Write $f=[V]$ for the pullback ruling class, and suppose the fixed ambient normal is $L=-mf$, $m\geq1$.

If this surface matches a neighbor in the original component class, its $n$ internal exceptional curves $F_j$ satisfy

\[
D\cdot F_j=1,\qquad -L\cdot F_j=1.
\tag{2}
\]

Therefore $m=1$ and $V\cdot F_j=1$. Every $F_j$ avoids the other three boundary components. After contracting all $F_j$, the toric boundary squares in the order $A,U,B,V$ would be

\[
\boxed{(s,-t,-s-r,n).}
\tag{3}
\]

The positive boundary component of square $n$ must have two zero-square neighbors. Hence

\[
\boxed{s=0,\qquad r=0.}
\tag{4}
\]

This extends the negative-section corner obstruction: even when the protected section has square zero, no point on its opposite boundary section may be blown up. Point blowups on the single unprotected boundary fibre remain possible. This qualification is essential.

## No centre on the unused section

Retain the first Cremona component

\[
V_1=\mathbb P_S(\mathcal O\oplus N^{-1}),\qquad
N=-H+aE_2,
\]

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\qquad C=E_1+L_{12}+E_2+L_{23}+L_{14}.
\tag{5}
\]

Allow any finite collection of new original centres, jointly disjoint from one another and from the two old centres in the fixed toric predecessor, and disjoint from the shared section $S_0$. This paragraph works for every integer $a$.

Neither vertical face $T_{L_{23}}$ nor $T_{L_{14}}$ can host a new centre. Each contains an old ruling-fibre centre, over $p_3$ or $p_4$. A new complete irreducible curve disjoint from that old fibre must itself be a fibre, but every fibre meets $S_0$. Thus both vertical normals remain pullbacks of $-f$ under any new transverse point blowups.

Their common boundary fibre $R=T_{L_{23}}\cap T_{L_{14}}$ remains untouched on each surface. A puncture in its smooth part would require a new centre hosted in the other face, and its two endpoints are forbidden boundary nodes for a centre hosted in a section.

On $T_{L_{14}}$, the protected section $S_0\cap T_{L_{14}}$ has square $-1$. Thus (4) forbids every new puncture on this face.

On $T_{L_{23}}$, the corresponding protected section has square $a-1$. If the face is punctured at all, (4) requires $a=1$ and permits punctures only on the other boundary fibre, toward $T_{E_2}$. In particular, for every $a$, it forbids a puncture on the unused-section boundary $S_\infty\cap T_{L_{23}}$.

Now let $\Gamma$ be a new centre hosted in the unused section of the toric predecessor. This section is $Y=\operatorname{Bl}_{p_1,p_2}\mathbb P^2$. Since $\Gamma$ is not a boundary component, it has class

\[
\Gamma=dH-m_1E_1-m_2E_2,\qquad d\geq1.
\]

It avoids the old centres, so it avoids $p_3,p_4$. If it avoided both $L_{14}$ and $L_{23}$, their intersection degrees would give $m_1=m_2=d$. Its intersection with $L_{12}$ would then be $-d<0$, impossible for a nonboundary irreducible curve. It therefore meets at least one of $L_{14},L_{23}$ and creates a forbidden unused-section puncture on the corresponding vertical face. Hence

\[
\boxed{
\text{No putative completion under these rules permits a new centre hosted in }S_\infty.
}
\tag{6}
\]

This does not prohibit every other centre. In particular, at $a=1$ the $E_2$-face has a negative shared section and can host a positive section; the resulting point on the side fibre of $T_{L_{23}}\simeq\mathbb F_0$ is consistent with (4). The next obstruction concerns its effect on the unused endpoint.

## Nef endpoint

The original unused endpoint normal is

\[
M=-N=H-aE_2.
\tag{7}
\]

By (6), every permissible new centre affecting that endpoint is transverse to it. The new endpoint surface is therefore an internal boundary-point blowup $\pi:S'\to S$, and its ambient normal is exactly

\[
M'=\pi^*(H-aE_2).
\tag{8}
\]

For $a=0$, this is a pullback of the plane hyperplane class. For $a=1$, it is a pullback of the ruling class given by lines through $p_2$. Both are nef, and remain nef after arbitrary further such point blowups.

The endpoint logarithmic Euler characteristic is $e(S'\setminus C')=2+k>0$, where $k$ is the number of added transverse points. A neighboring original-class component must therefore provide $2+k$ internal exceptional curves $F_j$ on the common surface. Its normal has degree zero on those curves by the disjoint-centre normal descent formula. Semistable matching then forces

\[
M'\cdot F_j=-C'\cdot F_j=-1,
\tag{9}
\]

contradicting nefness. Consequently

\[
\boxed{
a\in\{0,1\}:\quad
\text{no allowed modification of }V_1\text{ preserving }S_0
\text{ in the fixed predecessor admits an original-class completion.}
}
\tag{10}
\]

Together with the $a\geq2$ obstruction on $V_1$ and the $a\leq-1$ obstruction on the relabeled $V_2$ in [the protected-corner note](pentagon-protected-corner.md#two-centre-consequence), this gives

\[
\boxed{
\begin{gathered}
\text{For every integer }a,\text{ the Cremona pair has no original-class completion}\\
\text{after additional jointly disjoint centres in its two fixed toric predecessors}\\
\text{that preserve the shared section.}
\end{gathered}
}
\tag{11}
\]

No projectivity or exterior-meridian assumption is used: an actual boundary normal equation already fails. This closes the residual permitted-host branch without denying that its individual changed $\mathbb F_0$ faces can match.

## Surviving local surface matching

For clarity, the remaining possibility in (4) is realized as an actual surface normal matching. Start with $\mathbb F_0$, blow up $n$ distinct smooth points $p_i$ on the boundary fibre $U$, and let $E_i$ be the exceptional curves. The other-ruling fibres through these points have strict transforms

\[
F_i=A-E_i.
\]

They are disjoint $(-1)$-curves. Their contraction $g:T\to\mathbb F_n$ leaves boundary squares $(0,-n,0,n)$. If $h$ is the new ruling class and $N_-$ its negative section, then

\[
g^*h=A,\qquad
g^*N_-=f-\sum_iE_i.
\]

The boundary on $T$ is $D=2A+2f-\sum_iE_i$. For the first normal $L_1=-f$, the required second normal is

\[
L_2=-D-L_1=-2A-f+\sum_iE_i
=g^*(-N_--2h).
\tag{12}
\]

Thus the complementary normal really descends to the alternate toric model. The failed $a=0,1$ completion is not a failure of this local elementary transformation; it is the independent nef normal on the unused pentagon endpoint in (8)–(9).

## Remaining scope

The proof does not survive an unrestricted change of toric predecessor, centres intersecting earlier centres, or modifications to the shared pentagon. Such changes can remove the old-fibre or shared-section protections used in (6), or change the endpoint normal by more than pullback. The theorem does not rule out other finite-meridian interfaces, other component classes, or unbounded Hodge numbers for projective Calabi–Yau threefolds.
