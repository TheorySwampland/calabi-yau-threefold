# Pentagon protected corner

Research date: 2026-10-13. The two disjoint section centres left open in [pentagon-completion-obstruction.md](pentagon-completion-obstruction.md) cannot be completed after further jointly disjoint allowed centres preserving the shared section in the fixed toric predecessor. The new obstruction uses an unpunctured boundary fibre of a vertical face, together with its negative shared section. Both are protected by the ambient centre restrictions.

More strongly, for the Cremona parameter $a\geq2$, no modification of the first component by any finite collection of additional centres satisfying those restrictions admits an original-class semistable completion. This includes the unchanged component, a single conic repair, and the two-centre repair. The result does not allow changes to the shared interface, intersecting or sequential centres outside the original class, or changes of the fixed toric predecessor.

## Protected corner lemma

Let $T_0=\mathbb F_e$, with $e\geq1$, and let its toric boundary be the negative section $A$, positive section $B$, and ruling fibres $U,V$. Thus

\[
A^2=-e,\qquad B^2=e,\qquad U^2=V^2=0.
\]

Blow up $n>0$ distinct smooth boundary points, none on $A\cup V$, to obtain $\pi:(T,D)\to(T_0,D_0)$. Write $f$ for the pullback ruling class. A normal class

\[
L=-m f,\qquad m\geq1,
\tag{1}
\]

cannot satisfy semistable normal matching with a boundary surface of a component in the original jointly disjoint boundary-curve blowup class.

Indeed, normal descent on that neighboring component, as proved in [the normal descent argument](pentagon-completion-obstruction.md#normal-descent-on-a-boundary-surface), supplies $n$ disjoint internal exceptional curves $F_j$ with

\[
D\cdot F_j=1,\qquad L\cdot F_j=-1.
\tag{2}
\]

The second equality gives $m(f\cdot F_j)=1$, so $m=1$ and $f\cdot F_j=1$. Since $V$ is unblown, its strict transform still represents $f$. Hence $V\cdot F_j=1$, and the first equality in (2) forces every $F_j$ to avoid the other three boundary components, including $A$.

After contracting the $F_j$, the image of $V$ has self-intersection $n>0$, while its adjacent boundary component $A$ retains self-intersection $-e<0$. This is impossible in a smooth complete toric surface with four boundary components. Such a surface is a Hirzebruch surface; a positive boundary component has two adjacent zero-square boundary components. For a direct fan check, choose consecutive primitive rays $(1,0),(0,1)$; the remaining rays have the form $(-1,c),(d,-1)$, with smoothness forcing $cd=0$.

Thus the protected corner obstructs a neighboring toric blowdown system. No assumption on the neighboring threefold beyond the original component class enters this argument.

## Ambient protection

Use the notation of [cremona-pentagon-interface.md](cremona-pentagon-interface.md):

\[
S=\operatorname{Bl}_{p_1,p_2,p_3,p_4}\mathbb P^2,
\qquad
C=E_1+L_{12}+E_2+L_{23}+L_{14},
\]

\[
N=-H+aE_2,\qquad
V_1=\mathbb P_S(\mathcal O\oplus N^{-1}).
\tag{3}
\]

The shared section $S_0$ has normal $N$; write $S_\infty$ for the other section and $T_D=\pi^{-1}(D)$ for a vertical face. Before the original two curve blowups, the base is $Y=\operatorname{Bl}_{p_1,p_2}\mathbb P^2$. The two old centres are the ruling fibres over $p_3\in L_{23}$ and $p_4\in L_{14}$, hosted in the corresponding vertical faces.

Permit further allowed centres only when all old and new centres are pairwise disjoint in this same toric predecessor and every new centre is disjoint from $S_0$. The face, shared-section square, and normal after the old blowups are

| Face | Shared-section square | Ambient normal |
|---|---:|---:|
| $T_{E_1}$ | $0$ | $-f$ |
| $T_{L_{12}}$ | $a-1$ | $-f$ |
| $T_{E_2}$ | $-a$ | $-f$ |
| $T_{L_{23}}$ | $a-1$ | $-f$ |
| $T_{L_{14}}$ | $-1$ | $-f$ |

Here $f$ always denotes the relevant ruling fibre. The normal is $-f$ because every boundary curve of the pentagon has self-intersection $-1$ on $S$. The old fibre blowups leave their host surfaces unchanged as surfaces and subtract a ruling fibre from their normals.

Suppose $a\geq2$. No new centre can be hosted in $T_{L_{12}}$ or $T_{L_{23}}$. Their shared sections have positive square $a-1$. In $\mathbb F_e$, $e>0$, an irreducible complete nonboundary curve disjoint from the positive section would have numerical class $d$ times the negative section; its intersection with the negative section is negative, forcing it to be that boundary section. This is not an allowed centre.

No new centre can be hosted in $T_{L_{14}}$, for a different reason. In the fixed toric predecessor it must avoid the old ruling fibre over $p_4$. A complete irreducible curve disjoint from this fibre has ruling degree zero, hence is another fibre. Every fibre meets $S_0$, so preservation of $S_0$ forbids it.

Consequently all three displayed line faces can only change by transverse point blowups, and their normals remain pullbacks of $-f$.

For $T_{L_{12}}$ and $T_{L_{23}}$, any such puncture is already excluded by the [protected positive section lemma](pentagon-completion-obstruction.md#protected-positive-section): their positive shared sections remain untouched.

For $T_{L_{14}}\simeq\mathbb F_1$, the shared section is negative. Its boundary fibre

\[
R=T_{L_{14}}\cap T_{L_{23}}
\tag{4}
\]

also remains untouched. A new transverse blowup point on the smooth part of $R$ would have to come from a centre hosted in $T_{L_{23}}$, which has just been excluded. Centres hosted in a section cannot pass through either endpoint of $R$, because those are boundary nodes on their host and the allowed-centre condition excludes them. There are no centres hosted in $T_{L_{14}}$ either. Thus $S_0\cap T_{L_{14}}$ and $R$ form a protected corner. Any puncture of this face is excluded by (1)–(2).

We have proved the necessary condition

\[
\boxed{
\text{In any such completion, no new centre may meet}
\ T_{L_{12}}\cup T_{L_{23}}\cup T_{L_{14}}.
}
\tag{5}
\]

## Every new centre meets the obstruction

The full toric boundary consists of the two sections and five vertical faces. The shared section cannot host a new centre. The three line faces cannot host one by the preceding argument. It remains to consider $T_{E_1}$, $T_{E_2}$, and $S_\infty$.

The face $T_{E_1}\simeq\mathbb F_0$ has a zero-square shared section. A nonboundary irreducible curve disjoint from that section is another section of the same ruling class; it meets both boundary fibres, hence meets $T_{L_{12}}$ and $T_{L_{14}}$. This contradicts (5).

The face $T_{E_2}\simeq\mathbb F_a$ has negative shared section $A$. A nonboundary irreducible curve disjoint from $A$ has class $d(A+af)$, with $d\geq1$. It meets each boundary fibre with degree $d$, and therefore meets both $T_{L_{12}}$ and $T_{L_{23}}$. This again contradicts (5).

Finally let a new centre lie in $S_\infty\simeq Y$ in the toric predecessor. It is not a boundary component. Its plane image therefore has degree $d\geq1$, and its class is

\[
\Gamma=dH-m_1E_1-m_2E_2.
\]

Disjointness from the old centres ensures that it avoids $p_3,p_4$. Its intersection degrees with the three line faces are

\[
d-m_1-m_2,\qquad d-m_2,\qquad d-m_1.
\tag{6}
\]

These are nonnegative because the curve is not a boundary component. They cannot all vanish: the last two would give $m_1=m_2=d$, and the first would then be $-d<0$. Thus this centre also meets one of the forbidden faces.

Every possible new centre has now been excluded in a putative completion. If there are no new centres, the unused endpoint obstruction in [pentagon-completion-obstruction.md](pentagon-completion-obstruction.md#unchanged-endpoint) excludes the component already. Therefore

\[
\boxed{
\begin{gathered}
a\geq2:\quad
\text{no modification of }V_1\text{ by additional jointly disjoint original centres}\\
\text{preserving }S_0\text{ in its fixed toric predecessor admits an original-class completion.}
\end{gathered}
}
\tag{7}
\]

This conclusion is independent of modifications to other components: it finds an unmatched boundary face on the displayed component itself.

## Two-centre consequence

At $a=2$, let $\Gamma_1,\Gamma_2\in|H-E_2|$ be two distinct general fibres placed in the unused section. They are disjoint allowed curves, and

\[
\Gamma_1+\Gamma_2=2H-2E_2,
\qquad
-N-\Gamma_1-\Gamma_2=-H.
\tag{8}
\]

Thus they repair the unused endpoint's normal degree on $L_{13},L_{34}$, as previously observed. Each also meets $L_{14}$ once. The resulting two points puncture the positive boundary section of $T_{L_{14}}\simeq\mathbb F_1$, while the shared negative section and the boundary fibre toward $T_{L_{23}}$ remain protected. The new lemma excludes the required neighboring surface. Further allowed centres cannot remove that protected corner. This closes the specific two-centre escape under the fixed-predecessor and shared-section hypotheses.

The parameter range has a useful symmetry. In the second Cremona presentation, relabel

\[
E''_1=E'_3,\quad E''_2=E'_2,\quad
E''_3=E'_1,\quad E''_4=E'_4,\quad H''=H'.
\]

Then its pentagon again has the displayed standard form, its contracted internal curves are $E''_3,E''_4$, and its shared normal is $-H''+(1-a)E''_2$. Thus the same argument applies to $V_2$ whenever $a\leq-1$. The paired obstruction therefore covers all integers $a\notin\{0,1\}$ under the same modification rules. No assertion is made for $a=0,1$: additional vertical hosts become available there.

## Why ambient protection matters

The negative-section hypothesis alone would not suffice. A surface repair exists if both boundary fibres may be punctured. Here is an explicit example, derived independently by the delegated surface calculation.

Write $\mathbb F_1=\operatorname{Bl}_{p_0}\mathbb P^2$, with exceptional negative section $A$, positive section $B$ the strict transform of a line avoiding $p_0$, and boundary fibres $U,V$ the strict transforms of two lines through $p_0$. Choose two points $b_1,b_2\in B$, one $u\in U$, and one $v\in V$, so the five plane points are in general position, and blow up these four points. The strict transforms of

\[
\overline{b_1u},\qquad
\overline{b_1v},\qquad
\overline{uv},\qquad
\text{the conic through }p_0,b_1,b_2,u,v
\tag{9}
\]

are four disjoint $(-1)$-curves $F_j$. Each satisfies $f\cdot F_j=D\cdot F_j=1$, and each meets a different boundary component once. Before contraction all four boundary self-intersections are $-1$; afterwards they are all zero. The result is the toric boundary square on $\mathbb F_0$. The required opposite normal $-D+f$ has degree zero on every $F_j$, so it descends through this alternative toric blowdown.

This is an actual surface normal repair, and shows why an argument based only on the negative section or the two original punctures would be false. In the Cremona component, the missing puncture on (4) cannot be supplied while preserving the allowed joint disjointness and shared section. That ambient restriction is the decisive input to (7).

The result closes this local completion branch. It supplies neither a universal degeneration obstruction nor a proof of uniform Hodge boundedness.
