# Sequential corner repair

Research date: 2026-10-13. This note constructs a projective logarithmic Calabi–Yau neighbor for a boundary surface obtained by puncturing a fibre of $\mathbb F_1$. The neighbor has exactly the opposite normal required when the punctured face has ambient normal $-f$. It is obtained from a toric threefold by two successive boundary-curve blowups whose centres intersect in the toric predecessor. Thus it gives an explicit failure of normal descent outside the jointly disjoint class of [pentagon-completion-obstruction.md](pentagon-completion-obstruction.md).

The construction repairs one face and gives a common polarization for gluing that face to a prescribed polarized component. It does not complete the remaining faces or produce a semistable degeneration. In particular, the new neighboring component modifies faces adjacent to the repaired face, and those modifications still have to be accommodated in any global construction.

The calculations are new deductions, pending independent review.

## Surface datum

Let $Y=\mathbb F_1$ have negative section $s$, positive section $a=s+f$, and boundary fibres $u,v$. Its toric boundary is

\[
D_Y=s+a+u+v=2s+3f,
\qquad s^2=-1,\quad s\cdot f=1,\quad f^2=0.
\tag{1}
\]

Choose $q$ in the smooth part of $v$, and put

\[
p:T=\operatorname{Bl}_qY\longrightarrow Y,
\qquad E=p^{-1}(q),
\qquad D=p^*D_Y-E.
\tag{2}
\]

The exceptional curve $E$ is omitted from $D$. Continue to write $s,f$ for pullback classes on $T$, and set

\[
H=s+f,\qquad G=H-E.
\tag{3}
\]

Choose a smooth nonboundary section $\gamma\in|s+f|$ through $q$, transverse to $v$, and let $\Gamma$ be its strict transform. Then

\[
[\Gamma]=G,\qquad
G^2=0,\qquad H\cdot G=1,\qquad E\cdot G=1,
\qquad D\cdot G=2.
\tag{4}
\]

The two boundary intersections of $\Gamma$ lie on $a$ and $u$. It is disjoint from $s$ and the strict transform of $v$. All intersections can be chosen away from boundary nodes.

The surface $T$ is also $\operatorname{Bl}_{p_0,q}\mathbb P^2$, with $H$ the pullback line class and $s$ the exceptional curve over $p_0$. Therefore $H$ and $G=H-E$ are globally generated and nef. The latter is the pencil of lines through $q$.

Suppose the face $T$ on an existing component has normal $L=-f$. Its required opposite normal is

\[
M=-D-L=-D+f=-2s-2f+E=-H-G.
\tag{5}
\]

In particular $M\cdot E=-1$. Consequently $M$ does not descend through the blowdown (2). The following construction realizes it despite that failure.

## Sequential neighbor

Use the quotient convention for projective bundles. Start with the smooth projective toric threefold

\[
\overline W=\mathbb P_Y\bigl(\mathcal O\oplus\mathcal O_Y(s+f)\bigr)
\tag{6}
\]

and its full toric boundary. The quotient onto $\mathcal O$ gives a section with normal $-(s+f)$.

First blow up the projective-line fibre over $q$, with exceptional divisor omitted from the boundary. The fibre lies in the vertical boundary over $v$ and meets the two sections transversely. Base change gives

\[
W_1=\mathbb P_T\bigl(\mathcal O\oplus\mathcal O_T(H)\bigr).
\tag{7}
\]

Its boundary comprises the two sections and the inverse image of $D$. Let $T_0$ be the quotient-$\mathcal O$ section; its normal is $-H$.

Now blow up $\Gamma\subset T_0$:

\[
b:W_2=\operatorname{Bl}_{\Gamma}W_1\longrightarrow W_1,
\tag{8}
\]

again omitting the new exceptional divisor $Q$ from the boundary. The strict transform $T'_0$ is isomorphic to $T$, since $\Gamma$ is Cartier in $T_0$, and its normal is

\[
N_{T'_0/W_2}=-H-G=M.
\tag{9}
\]

At both stages the centre is contained in one boundary component, meets the other boundary components transversely, and avoids their intersections. Thus the strict boundary $B_2$ is simple normal crossing and

\[
K_{W_2}+B_2\sim0.
\tag{10}
\]

The two operations are sequential in an essential way. The second centre meets the first exceptional divisor once, because $\Gamma\cdot E=1$. Its image in $\overline W$ passes through the first fibre centre. No simultaneous blowup along their disjoint union is available. Moreover, the normal contribution $-G=-H+E$ is precisely what creates the nonzero degree $M\cdot E=-1$.

## Elementary transformation

Let $R$ be the strict transform in $W_2$ of $\pi_1^{-1}(\Gamma)$. Contracting its original projective-line fibres gives the elementary transformation

\[
c:W_2\longrightarrow
W_3=\mathbb P_T\bigl(\mathcal O\oplus\mathcal O_T(H+G)\bigr).
\tag{11}
\]

The section $T'_0$ is disjoint from $R$ and maps isomorphically onto the quotient-$\mathcal O$ section of $W_3$. Its normal there is again $-H-G$.

One can verify (11) locally by writing the equation of $\Gamma$ as $t=0$ and a fibre coordinate vanishing on $T_0$ as $z$. The blowup of $(t,z)$ has one component representing the exceptional new fibre and one representing the strict old fibre; contraction of the latter replaces the normal line by its tensor product with $\mathcal O_T(-\Gamma)$. This gives exactly (11). Thus $W_2$ is the common resolution of the two projective bundles (7) and (11); the construction of $W_2$ itself used only blowups.

Write $\xi_i=c_1\mathcal O_{W_i}(1)$ for $i=1,3$, and use $\pi$ for the common projection to $T$. The divisor relations are

\[
R=\pi^*G-Q,
\qquad
c^*\xi_3=b^*\xi_1+R.
\tag{12}
\]

The second relation also follows by comparing the quotient-$\mathcal O$ section classes $\xi_1-H$ and $\xi_3-H-G$.

## Common polarization

Let $A$ be any ample integral divisor on $T$. Since $H$ and $H+G$ are nef, the divisors

\[
P_1=\xi_1+\pi_1^*A,
\qquad
P_3=\xi_3+\pi_3^*A
\tag{13}
\]

are ample on their projective bundles. Set

\[
\mathcal P=b^*P_1+c^*P_3.
\tag{14}
\]

No curve is contracted by both $b$ and $c$: a fibre of either exceptional divisor maps nontrivially to the other bundle. Consequently $(b,c)$ is finite onto its image, and (14) is ample. On the designated section,

\[
\mathcal P|_{T'_0}=2A.
\tag{15}
\]

In particular, if the existing component carrying $(T,L)$ has an ample line bundle restricting to $A$, its square and (14) agree along $T$. Gluing the two smooth components along $T$ gives a projective SNC two-component scheme with an ample glued line bundle. A common positive tensor power is very ample. The equality $L+M=-D$ is the semistable normal equation with the indicated triple boundary, but the two-component scheme alone has ordinary smoothing line $\mathcal O_T(-D)$; it is not a complete semistable central fibre.

## Exact charge

For the first bundle,

\[
c_2\bigl(T_{W_1}(-\log B_1)\bigr)
=\pi_1^*c_2\bigl(T_T(-\log D)\bigr)
=[\ell],
\tag{16}
\]

where $\ell$ is a projective-line fibre. Indeed $e(T\setminus D)=1$: one internal boundary blowup adds an affine line to the original two-dimensional torus. The rational surface $T$ has $\operatorname{CH}_0(T)=\mathbb Z$, so this degree-one class is represented by any point. Choose the point away from $\Gamma$; then its fibre is disjoint from the second blowup centre.

Along the second centre the normal sequence splits because $T_0$ is a section of the bundle (7):

\[
N_{\Gamma/W_1}
=N_{\Gamma/T_0}\oplus N_{T_0/W_1}|_\Gamma
=\mathcal O_{\mathbb P^1}\oplus\mathcal O_{\mathbb P^1}(-1).
\tag{17}
\]

Let $\Sigma\subset Q$ be the complementary section corresponding to the second summand, in the convention that $Q$ parametrizes lines. The same blowup Chern calculation as in [toric-curve-charge.md](toric-curve-charge.md#chern-calculation), retaining the old logarithmic class, gives

\[
\boxed{
c_2\bigl(T_{W_2}(-\log B_2)\bigr)
=[\ell]+[\Sigma].
}
\tag{18}
\]

Here $\Sigma$ is disjoint from $T'_0$ and lies in $Q\cap R$. The maps send it isomorphically to $\Gamma$ in the quotient-$\mathcal O$ section of $W_1$ and the opposite section of $W_3$, respectively. Thus

\[
\mathcal P\cdot\ell=2,
\qquad
\mathcal P\cdot\Sigma
=A\cdot G+(A+H+G)\cdot G
=2A\cdot G+1.
\tag{19}
\]

The charge for the ample polarization (14) is therefore

\[
\boxed{
q(W_2,\mathcal P)=2A\cdot G+3.
}
\tag{20}
\]

For example take $A=-K_T=3H-s-E$, which is ample on the blowup of two distinct plane points. Then $A\cdot G=2$ and the charge is $7$. This is an ample-polarization charge; the charge for a very ample tensor power $\mathcal P^{\otimes k}$ is $7k$.

## Relation to the pentagon

For the $a=2$ component of [cremona-pentagon-interface.md](cremona-pentagon-interface.md), a sequential centre on $T_{L_{14}}$ that is disjoint from the shared section and crosses its boundary fibre toward $T_{L_{23}}$ punctures the latter face at a smooth boundary-fibre point. That face is initially $\mathbb F_1$ with positive shared section and normal $-f$. Its resulting surface and normal are exactly (2) and (5)'s input $L=-f$.

The neighbor above therefore realizes the required opposite normal for this newly punctured face. Its hosted second centre crosses the positive section and the other boundary fibre. It consequently changes the neighbor's adjacent faces. Those new surfaces need not match the already fixed pentagon component on the other side of the shared triple curve; their matching has not been proved here. The result is the local normal repair, common polarization, and exact charge (18)–(20), together with an explicit explanation of why the fixed-disjoint normal-descent obstruction cannot be extended to these sequential operations.
