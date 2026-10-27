# Canonical residue and the finite first-image defect

Date: 2026-10-27. Status: new geometric measurement of the finite defect in the complete-base free branch, pending separate mathematical review. The small canonical modification is Gorenstein. Its effective canonical divisor is a disjoint union of explicit double surfaces, and the finite defect is precisely the failure of canonical residues on those surfaces to descend. A positive-twist cohomology calculation gives a conditional numerical bound while retaining the remaining cokernel.

## Setting and result

Use the exact complete-base hypothesis and notation of [the small-modification theorem](first-image-small-canonical-modification.md). In particular,

$$
W\xrightarrow{h}Y^\dagger\xrightarrow{p}Y,\qquad
\pi:W\to X,\qquad
M=f^*A=h^*A^\dagger,\qquad A^\dagger=p^*A,
\tag{1}
$$

where $f=p\circ h$. There are $s$ smooth rank-zero elliptic base curves and $k$ ordinary simple base points. Their exceptional divisors on $W$ are $D_i,G_i,J_a$, with $D=\sum_iD_i$. Put

$$
\Lambda=K_W+D=h^*K_{Y^\dagger},
\qquad
\mathcal T_0=R^1p_*\mathcal O_{Y^\dagger},
\qquad u=\ell(\mathcal T_0).
\tag{2}
$$

The prior theorem makes $Y^\dagger$ log canonical and Cohen–Macaulay, and $p$ small with finite exceptional image. The following conclusions strengthen its description.

First, $Y^\dagger$ is Gorenstein. Its canonical divisor

$$
E=K_{Y^\dagger}
=2\sum_iP_i^\dagger+2\sum_aQ_a^\dagger
\tag{3}
$$

is an effective Cartier divisor. Its reduced components are pairwise disjoint, with

$$
P_i^\dagger\simeq G_i\simeq\mathbb F_1,\qquad
Q_a^\dagger\simeq J_a\simeq\mathbf P^2.
\tag{4}
$$

The morphism $p|_E$ is finite. Define the surface-supported sheaf

$$
\mathcal R=p_*\mathcal O_E(E).
\tag{5}
$$

There is an exact canonical-residue sequence

$$
\boxed{
0\longrightarrow\mathcal O_Y
\longrightarrow\omega_Y
\longrightarrow\mathcal R
\longrightarrow\mathcal T_0
\longrightarrow0.
}
\tag{6}
$$

Thus $\mathcal T_0$ is measured on the actual canonical double surfaces. More precisely, $\mathcal R$ is the $S_2$ hull of $\mathcal B=\omega_Y/\mathcal O_Y$, and at a closed point $y$,

$$
\boxed{
(\mathcal T_0)_y
\simeq H^1_{\mathfrak m_y}(\mathcal B_y).
}
\tag{7}
$$

The original Calabi–Yau form fixes the inclusion $\mathcal O_Y\to\omega_Y$.

There is also a natural finite-dimensional exact sequence

$$
\boxed{
0\longrightarrow H^1(Y,A)
\longrightarrow U_\partial
\longrightarrow H^0(Y,\mathcal T_0)
\longrightarrow H^2(Y,A)
\longrightarrow0,
\qquad \dim U_\partial=s+k.
}
\tag{8}
$$

Here $U_\partial=H^0(E,\mathcal O_E(E+A^\dagger))$ has one one-dimensional summand for each actual base component. Consequently

$$
\boxed{
H^2(Y,A)=0\quad\Longrightarrow\quad u\le s+k.
}
\tag{9}
$$

The vanishing in (9) is an additional hypothesis. The blowup calculation below proves $H^2(W,M)=H^2(Y^\dagger,A^\dagger)=0$, but it does not prove $H^2(Y,A)=0$.

## Removing the Cartier index upstairs

Let $z\in Y^\dagger$ be closed and let $F$ be the reduced $h$-fibre. The line bundle $\mathcal O_W(\Lambda)$ is trivial on $F$.

If $z$ lies on one of the elliptic lines, then $F=C_i\times\{z\}$ and adjunction gives

$$
\mathcal O_W(\Lambda)|_F
=\omega_{D_i}|_F
=\omega_{C_i}
\simeq\mathcal O_{C_i}.
\tag{10}
$$

Otherwise $Y^\dagger$ is canonical near $z$, so $R^1h_*\mathcal O_W=0$ there. The fibre dimension is at most one. Applying the direct-image sequence to the ideal of $F$ gives $H^1(F,\mathcal O_F)=0$. The restriction of $\Lambda$ has degree zero on every component, because a multiple descends from $Y^\dagger$.

A line bundle of multidegree zero on a connected reduced curve with $H^1(\mathcal O)=0$ is trivial. Indeed every component is a smooth rational curve, Riemann–Roch gives a nonzero section, and connectedness propagates its nonzero constant restriction across every component. The zero-dimensional fibre case is immediate.

Pass to the henselian local base at $z$ and trivialize a Cartier multiple $mK_{Y^\dagger}$. The corresponding $m$th-root cover of $\mathcal O_W(\Lambda)$ is finite étale. By (10) and the preceding argument it is trivial on the reduced special fibre, hence on the special fibre. [Stacks, Lemma 58.9.1](https://stacks.math.columbia.edu/tag/0BQC) identifies finite étale covers of a proper scheme over a henselian local ring with those of its special fibre. The cover is therefore trivial on the whole base change. Thus $\mathcal O_W(\Lambda)$ itself is trivial there.

The pullback equality in (2) gives $h_*\mathcal O_W(\Lambda)=\omega_{Y^\dagger}$: effectivity of a rational section of the $\mathbf Q$-Cartier canonical divisor can be checked after pullback. Pushing forward the local trivialization makes $\omega_{Y^\dagger}$ invertible. Since $Y^\dagger$ is already Cohen–Macaulay, it is Gorenstein.

## The actual supporting surface is smooth

Every $h$-contracted curve outside $D$ misses all the $G_i$ and $J_a$, by the nonnegative-intersection argument in the small-modification theorem. A fibre meeting one of these surfaces away from $D$ must therefore be a single point. The morphism $h$ is an isomorphism near such a point.

Over an elliptic line, the whole reduced fibre is its elliptic curve and meets exactly one $G_i$, at the attachment point. This also proves that the images of distinct $G_i,J_a$ are disjoint. It remains to check that $G_i\to P_i^\dagger$ is an isomorphism along the section $A_i=D_i\cap G_i$.

Write $L_i=H|_{C_i}$, so $\deg L_i=1$. The conormal bundle of $D_i$ is

$$
\mathcal O_{D_i}(-D_i)
=L_i\boxtimes\mathcal O_{\mathbf P^1}(1).
\tag{11}
$$

For every $n\ge1$, formal functions and $H^1(C_i,L_i^m)=0$ for $m\ge1$ give

$$
R^1h_*\mathcal O_W(-nD_i)=0
\tag{12}
$$

near the corresponding line. Away from that line, the assertion follows from rationality and the absence of $D_i$.

Pushing forward the sequence for $-D_i$ and $-2D_i$ consequently gives a surjection

$$
I_{\ell_i^\dagger}
\twoheadrightarrow
H^0(C_i,L_i)\otimes\mathcal O_{\ell_i^\dagger}(1).
\tag{13}
$$

The unique section of $L_i$ does not vanish at the attachment point $p_i$: otherwise $L_i\simeq\mathcal O_{C_i}(p_i)$, contradicting the nontrivial normal character in this free branch.

Choose a local function supplied by (13). Its restriction to $G_i$ is a parameter transverse to $A_i$. A local parameter on $\ell_i^\dagger$ supplies a second parameter along $A_i$. These two functions form regular parameters on $G_i$ at the attachment point. The finite birational map $G_i\to P_i^\dagger$ thus induces an isomorphism on completed local rings there, and hence is an isomorphism. This proves (4).

Since $f|_{G_i}$ and $f|_{J_a}$ are finite, $p$ is finite on each of the surfaces in (4), and therefore on $E$.

## The double-surface calculation

For one component, write $S=P_i^\dagger\simeq\mathbb F_1$, with negative section $A_i$ and ruling $h_i$. For a point component write $S=Q_a^\dagger\simeq\mathbf P^2$, with line class $H_a$. The restrictions of the canonical and hyperplane classes are

$$
\begin{array}{c|c|c}
S&K_{Y^\dagger}|_S&A^\dagger|_S\\ \hline
\mathbb F_1&-2h_i&A_i+2h_i\\
\mathbf P^2&-2H_a&H_a.
\end{array}
\tag{14}
$$

For example, on $G_i$ one has $D_i|_{G_i}=A_i$ and $G_i|_{G_i}=-A_i-h_i$, so $\Lambda|_{G_i}=-2h_i$.

The Cartier double $2S$ is a ribbon over its smooth reduced surface: its nilradical

$$
\mathcal J_S=I_S/I_{2S}
\tag{15}
$$

has square zero and is a line bundle on $S$. To see local freeness, both $\mathcal O_{2S}$ and $\mathcal O_S$ are Cohen–Macaulay of dimension two, so their kernel is a rank-one maximal Cohen–Macaulay module on the regular surface $S$.

Ribbon adjunction gives

$$
\omega_{2S}|_S=\omega_S\otimes\mathcal J_S^{-1}.
\tag{16}
$$

One may obtain (16) directly from finite duality: $\operatorname{Hom}_{2S}(\mathcal O_S,\omega_{2S})=\omega_S$, and the annihilator of the nilradical in a ribbon is the nilradical itself. Ordinary Cartier adjunction gives $\omega_{2S}|_S=2K_{Y^\dagger}|_S$, because the other canonical components are disjoint. Hence

$$
\boxed{
\mathcal J_{P_i^\dagger}=\mathcal O_{\mathbb F_1}(-2A_i+h_i),
\qquad
\mathcal J_{Q_a^\dagger}=\mathcal O_{\mathbf P^2}(H_a).
}
\tag{17}
$$

These are actual double structures. No splitting of their algebra extensions is asserted.

The line bundle $\mathcal O_{2S}(E+nA^\dagger)$ has the following two successive quotients:

$$
\begin{array}{c|c|c}
S&\text{nilradical layer}&\text{reduced quotient}\\ \hline
\mathbb F_1&
\mathcal O((n-2)A_i+(2n-1)h_i)&
\mathcal O(nA_i+(2n-2)h_i)\\
\mathbf P^2&
\mathcal O((n-1)H_a)&
\mathcal O((n-2)H_a).
\end{array}
\tag{18}
$$

For every $n\ge1$, both rows have vanishing higher cohomology. Riemann–Roch on the rational surface therefore gives

$$
\boxed{
H^{>0}(Y,\mathcal R(nA))=0,\qquad
h^0(Y,\mathcal R(nA))
=(3s+k)n^2-2s.
}
\tag{19}
$$

In particular $h^0(\mathcal R(A))=s+k$. For an elliptic component its one-dimensional summand restricts to the unique section of $\mathcal O_{\mathbb F_1}(A_i)$. For a point component its summand lies in the nilradical layer $\mathcal O_{\mathbf P^2}$.

## Canonical residue measures the defect

Put $\mathcal F^\dagger=h_*\omega_W$. The established duality calculation on the Cohen–Macaulay $Y^\dagger$ gives

$$
0\longrightarrow\mathcal F^\dagger
\longrightarrow\omega_{Y^\dagger}
\longrightarrow\bigoplus_iV_i^*\otimes\omega_{\ell_i^\dagger}
\longrightarrow0,
\qquad V_i=H^1(C_i,\mathcal O_{C_i}).
\tag{20}
$$

Grauert–Riemenschneider vanishing for $h$ and $f=p\circ h$ gives $R^{>0}p_*\mathcal F^\dagger=0$. Each line maps isomorphically under $p$, so the quotient in (20) also has no higher direct image. Thus

$$
R^{>0}p_*\omega_{Y^\dagger}=0.
\tag{21}
$$

Push forward the canonical-divisor sequence

$$
0\longrightarrow\mathcal O_{Y^\dagger}
\longrightarrow\omega_{Y^\dagger}
\longrightarrow\mathcal O_E(E)
\longrightarrow0.
\tag{22}
$$

Smallness gives $p_*\omega_{Y^\dagger}=\omega_Y$, and (21) makes the resulting map onto $R^1p_*\mathcal O_{Y^\dagger}$ surjective. This proves (6).

The module $\mathcal R$ is Cohen–Macaulay of pure dimension two, because it is the finite pushforward of a line bundle on the Cohen–Macaulay surface $E$. The quotient $\mathcal B=\omega_Y/\mathcal O_Y$ has depth at least one at each closed point of its support, by the $S_2$ properties of $\mathcal O_Y$ and $\omega_Y$. It agrees with $\mathcal R$ away from the finite exceptional image. Therefore $\mathcal R$ is its $S_2$ hull. Local cohomology applied to

$$
0\longrightarrow\mathcal B
\longrightarrow\mathcal R
\longrightarrow\mathcal T_0
\longrightarrow0
\tag{23}
$$

gives (7).

This description includes nilpotent defects. The reduced canonical surfaces alone do not determine the cokernel; their double structure and the actual residue image are retained.

## The actual positive-twist cohomology

The prescribed blowups give the exact calculation

$$
\boxed{
h^0(W,M)=r,\qquad
h^1(W,M)=3s+k,\qquad
H^2(W,M)=H^3(W,M)=0.
}
\tag{24}
$$

For the first blowup of an elliptic curve, pushforward identifies the transformed line bundle with $I_C(H)$ and has no higher direct image. The restriction map from $H^0(X,H)$ to $H^0(C,L)$ is zero, because $C$ is in the complete base. The exact sequence and nef-big vanishing on $X$ add $h^0(C,L)=1$ to $h^1$, while $H^1(C,L)=0$ makes $H^2$ vanish.

The second blowup has centre $\mathbf P^1$ with restricted line bundle $\mathcal O(1)$. Every actual section still vanishes on that centre. It adds two to $h^1$ and preserves the vanishing of $H^2,H^3$. Each disjoint ordinary simple point similarly adds one.

There is a further vanishing:

$$
\boxed{H^2(W,M-D)=0.}
\tag{25}
$$

For one curve, let $D_1$ be the first exceptional divisor and $\pi_2$ the second blowup. The exceptional fibre cancels in the difference:

$$
M-D=\pi_2^*(\pi_1^*H-2D_1).
\tag{26}
$$

Pushforward through the first blowup reduces $H^2$ to $H^1(\mathcal O_{2C}(H))$. Its defining sequence is

$$
0\longrightarrow N^*_{C/X}\otimes L
\longrightarrow\mathcal O_{2C}(H)
\longrightarrow L\longrightarrow0,
\qquad
N^*_{C/X}\otimes L=\mathcal O_C(p)^{\oplus2}.
\tag{27}
$$

Both outer $H^1$ groups vanish. Disjoint unions and the ordinary point blowups preserve the conclusion.

Restriction to $D$ is consequently surjective on $H^1$:

$$
H^1(W,M)\twoheadrightarrow
H^1(D,M|_D)
=\bigoplus_iV_i\otimes H^0(\mathbf P^1,\mathcal O(1)).
\tag{28}
$$

This is the $h$-Leray edge map, since restriction identifies $R^1h_*\mathcal O_W$ with $R^1h_*\mathcal O_D$. Thus

$$
\boxed{
h^1(Y^\dagger,A^\dagger)=s+k,\qquad
H^2(Y^\dagger,A^\dagger)=0.
}
\tag{29}
$$

Leray for $p$ retains the possible cokernel $H^2(Y,A)$.

The residue construction identifies its middle space naturally. The complete-base adjoint calculation gives $h^0(Y,\omega_Y(A))=h^0(Y,A)=r$ and $H^{>0}(Y,\omega_Y(A))=0$. Multiplication by the chosen canonical section is therefore an isomorphism on these two section spaces. Twist (23) by $A$, use (19), and take cohomology. The resulting exact sequence is (8).

In particular,

$$
u=s+k-h^1(Y,A)+h^2(Y,A).
\tag{30}
$$

Neither (24) nor (29) removes the last term in (30).

## Relation to a residual Artin base

The length $n$ in [the isotropic-plane Artin theorem](isotropic-plane-artin-base-charge.md) is the colength of an actual three-coordinate residual base ideal. It transfers to the complete-system cubic and adjoint accounting only when the complete transformed ideal agrees with that ideal, with the rest of the complete base also controlled.

Even that agreement does not identify $n$ with the residue cokernel (6). The current theorem assumes freeness on every adjacent $\mathbb F_1$ after the two elliptic blowups. If the complete system has a residual Artin point on such a surface, its canonical-support geometry changes.

The simplest curvilinear case exhibits the new curve explicitly. Suppose the complete residual ideal near $q\in G\setminus A$ is $(x,y,z^m)$, where $G=(z=0)$. After the first point blowup, its strict transform is $G'=\operatorname{Bl}_q\mathbb F_1$. Let $e$ be the new exceptional curve and let $R=h_q-e$ be the strict transform of the ruling through $q$. Subsequent curvilinear centres lie in the normal direction and miss $G'$. On this surface,

$$
M|_{G'}=A+2h-e,\qquad
(K+D)|_{G'}=-2h+2e,
\tag{31}
$$

and hence

$$
\boxed{MR=0,\qquad (K+D)R=2,\qquad DR=1.}
\tag{32}
$$

Thus the complete map has a contracted rational curve meeting the elliptic divisor, and that curve lies in an adjacent canonical supporting surface. The finite-boundary hypothesis used in (5)–(6) no longer follows. A comparison with $n$ must analyse this new contraction and its residue or formal-fibre module; the positive adjoint charge alone does not identify it.

The exact measurement in (6)–(8) applies to the original complete-base free branch. It supplies the bound (9) under a precise additional cohomology hypothesis. An unconditional bound for its residual $H^2(Y,A)$ term, or a comparison with the Artin module in the enlarged branch, remains open.
