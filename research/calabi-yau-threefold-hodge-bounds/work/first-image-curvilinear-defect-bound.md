# A finite first-image bound with curvilinear residual base

Date: 2026-10-27. Status: new theorem for an enlarged actual complete-base branch, pending separate mathematical review. Arbitrary transverse curvilinear lengths and all their exceptional rulings are retained. A negative-definite canonical cycle on a general actual hyperplane replaces the finite-boundary-map hypothesis of the earlier residue argument.

## Whole-base hypothesis and bound

Work in the established minimum-selector setting: $X$ is the smooth strict Calabi–Yau threefold, $H$ is the nef-big atomic divisor, $V=H^3\ge730$, $r=h^0(X,H)\ge122$, and the actual first map is birational. In particular, $V\le6r$ and $h^0(X,H-Q)\le1$ for every effective prime divisor $Q$.

Assume the entire actual base has the following form. There are $s$ disjoint smooth generically reduced rank-zero elliptic curves of the good branch of [the first-image singularity theorem](elliptic-first-image-singularity.md), with nontrivial two-torsion character and nonzero second-jet map, and $k$ ordinary simple points away from them. Make the two prescribed blowups at each elliptic curve. Write

$$
D_i=C_i\times\mathbf P^1,\qquad
G_i=\mathbb F_1,\qquad
A_i=D_i\cap G_i,\qquad
H_2|_{G_i}=A_i+2h_i.
\tag{1}
$$

The remaining complete base is finite and supported at distinct points $q\in G_i\setminus A_i$. At each such point there are analytic coordinates in which

$$
G_i=(z=0),\qquad
I_{\mathrm{complete},q}=(x,y,z^{n_q}),\qquad n_q\ge1.
\tag{2}
$$

There are at most two such points on each $G_i$, and two points lie on distinct rulings. The actual complete system is free elsewhere after the ordinary points are blown up. Thus (2) concerns the entire ideal, including its transverse nilpotent structure. The infinitely near restricted pair of [the Artin-base note](isotropic-plane-artin-base-charge.md#the-actual-residual-artin-algebra) is not included in this theorem.

Resolve (2) by its $n_q$ successive ordinary point blowups. Let

$$
\pi:W\longrightarrow X,\qquad
f:W\longrightarrow Y,\qquad
M=f^*A
\tag{3}
$$

be the resulting smooth resolution, actual normalized first image, and free transformed complete line bundle. Here $A$ is ample, pulled back from the hyperplane bundle on the embedded first image. Set

$$
\begin{gathered}
N=\sum_q n_q,\qquad
d=M^3,\qquad
\beta=V-d,\qquad
q_* =3s+k+N,\\
\mathcal T=R^1f_*\mathcal O_W,\qquad
\mathcal T_0=\text{the maximal finite-support subsheaf of }\mathcal T,
\qquad u=\ell(\mathcal T_0).
\end{gathered}
\tag{4}
$$

Then

$$
\boxed{
\begin{gathered}
\beta=7s+k+N,\qquad K_WM^2=2q_*,\\
\mathcal T/\mathcal T_0
\simeq\bigoplus_{i=1}^s H^1(C_i,\mathcal O_{C_i})\otimes\mathcal O_{\ell_i},\\
u=s+k+N-h^1(Y,A)+h^2(Y,A),
\end{gathered}
}
\tag{5}
$$

where $\ell_i\simeq\mathbf P^1$ is the actual normalized image of $D_i$.

Put

$$
m=\left\lfloor\frac{2q_*}{d}\right\rfloor+4,
\qquad \gamma=(2m-3)q_*.
\tag{6}
$$

The full finite module, with every nilpotent layer included, satisfies

$$
\boxed{
\begin{aligned}
h^2(Y,A)
&\le q_*\bigl((m-2)^2-1\bigr)
+\frac{\gamma(\gamma+1)}2,\\
u
&\le s+k+N+q_*\bigl((m-2)^2-1\bigr)
+\frac{\gamma(\gamma+1)}2.
\end{aligned}
}
\tag{7}
$$

In the source range, $d\ge3r-10$ and $m\le6$. Consequently

$$
\boxed{
u\le s+k+N+\frac{81q_*^2+39q_*}{2}
\le\frac{81q_*^2+41q_*}{2}
\le\frac{81\beta^2+41\beta}{2}.
}
\tag{8}
$$

When $2q_*<d$, one can instead use

$$
u\le s+k+N+\frac{25q_*^2+11q_*}{2}
\le\frac{25q_*^2+13q_*}{2}.
\tag{9}
$$

No small canonical modification, finite map on its canonical boundary, Cohen–Macaulay hypothesis on $Y$, or identification of $u$ with $N$ is used.

## Every curvilinear layer remains in the resolution

In the continuing chart of the first point blowup, (2) becomes

$$
(x_1,y_1,z^{n_q-1}).
\tag{10}
$$

The other charts are free. Repeating this gives exactly $n_q$ ordinary point blowups. The continuing centres after the first lie off the strict transform of $G_i$: they follow the normal $z$ direction, whereas $G_i$ has equation $z=0$.

Let $a_i$ be the number of distinct residual points on $G_i$, and let $e_q$ denote the exceptional curve of its first point blowup. On the final $W$ the strict transform of $G_i$ is its blowup at those $a_i$ points, and

$$
M|_{G_i}=A_i+2h_i-\sum_{q\in G_i}e_q,
\qquad M^2G_i=3-a_i>0.
\tag{11}
$$

Write $J_{q,j}$ for the strict exceptional divisor of the $j$th blowup over $q$. Then

$$
\begin{array}{c|c|c}
\text{divisor}&\text{surface}&M\text{ restricted to it}\\ \hline
J_{q,j},\ j<n_q&\mathbb F_1&\text{the ruling class}\\
J_{q,n_q}&\mathbf P^2&\mathcal O_{\mathbf P^2}(1).
\end{array}
\tag{12}
$$

For the first row, the next centre is the single point in the normal direction. The restriction before that blowup is $\mathcal O_{\mathbf P^2}(1)$; subtracting the exceptional curve gives the ruling of its blowup. Later centres do not lie on this strict divisor. In particular every earlier ruling divisor is retained, even though its image has dimension one.

Let $B_a\simeq\mathbf P^2$ be the exceptional divisor over an ordinary simple point. For the actual fixed exceptional divisor $B=\pi^*H-M$, the multiplicities are

$$
\begin{aligned}
B
&=\sum_i(D_i+2G_i)
+\sum_q\sum_{j=1}^{n_q}(j+2)J_{q,j}
+\sum_aB_a,\\
K_W
&=\sum_i(D_i+2G_i)
+\sum_q\sum_{j=1}^{n_q}(2j+2)J_{q,j}
+2\sum_aB_a.
\end{aligned}
\tag{13}
$$

The canonical divisor is taken from the nowhere-vanishing volume form on $X$. Each point blowup costs one unit of $M^3$, so the two elliptic blowups and (10) give $\beta=7s+k+N$. Intersecting (13) with $M^2$ and using (11)–(12) gives

$$
K_WM^2
=2\sum_i(3-a_i)+\sum_q(2n_q+2)+2k
=6s+2k+2N.
\tag{14}
$$

The same sequence computes the actual cohomology. The first elliptic blowup adds $h^0(C_i,H|_{C_i})=1$ to $h^1$; the rank-zero fibre blowup adds $h^0(\mathbf P^1,\mathcal O(1))=2$; every subsequent basepoint adds one. At each centre all actual sections vanish. The relevant restrictions have no positive cohomology, so the ideal sequence preserves $H^2$ and $H^3$. Nef-big vanishing on $X$ therefore gives

$$
\boxed{
(h^0,h^1,h^2,h^3)(W,M)=(r,q_*,0,0).
}
\tag{15}
$$

## The only generic nonrational centre is elliptic

Every $\pi$-exceptional divisor has positive-dimensional $f$-image, by (1), (11), and (12). If an original prime divisor $Q\subset X$ had point image, at least $r-1$ actual sections would vanish on it, contradicting atomicity. Thus $f$ has fibres of dimension at most one. In particular

$$
R^2f_*\mathcal F=0
\quad\text{for every coherent }\mathcal F\text{ on }W.
\tag{16}
$$

This is the proper-fibre-dimension vanishing in [Stacks, Lemma 69.22.9](https://stacks.math.columbia.edu/tag/0A4T).

The volume-form divisor $K_Y=f_*K_W$ is supported on the images of $G_i$, the final $J_{q,n_q}$, and the ordinary $B_a$. The embedded image of $G_i$ has span at most four, since its section space is a subspace of the five-dimensional $H^0(\mathbb F_1,A_i+2h_i)$. The final and ordinary divisors have plane images. No original prime divisor can have its first image contained in any such surface: the sections vanishing on its span would give

$$
h^0(X,H-Q)\ge r-5>1.
\tag{17}
$$

On the complement of $\operatorname{Supp}K_Y$, the canonical divisor is zero and Cartier. The effective $K_W$ supplies nonnegative discrepancies there, so this open set is canonical and rational.

Along a generic image point of $D_i$, the sole exceptional curve is the smooth elliptic curve of square $-1$. The new point-blowup divisors are disjoint from $D_i$; a further divisorial fibre over this generic line would either be another disjoint prescribed group, violating connectedness, or an original prime forbidden by (17). The existing [single-curve descent argument](elliptic-first-image-singularity.md#nonrationality-and-the-single-curve-case) therefore applies without change: the transverse surface is Gorenstein simple elliptic, with discrepancy $-1$ and $R^1$ of length one.

For a residual point with $n_q>1$, the earlier $J_{q,j}$ have a common generic image line. A transverse resolution has exactly the chain of $n_q-1$ rational $(-2)$-curves. The local blowup chart of the complete ideal makes its canonical type explicit: in the chart where $x$ is the leading generator, write $y=xu$ and $z^{n_q}=xv$. The chart is

$$
xv=z^{n_q}
\quad\text{with the additional smooth parameter }u.
\tag{18}
$$

It is normal, Gorenstein, and transversely $A_{n_q-1}$. Over the generic line the normalized base blowup and $Y$ agree. Indeed, any further positive-dimensional generic fibre would require an extra divisorial family, which (11), connectedness, and (17) exclude. Thus these ruling divisors contribute no generic $R^1$ and have discrepancy zero. For $n_q=1$ the chart is smooth and the earlier chain is empty.

Different prescribed elliptic or ruling groups cannot have the same generic normalized image line. The groups are disjoint on $W$; zero-dimensional parts of a generic fibre cannot connect them, and an additional connecting divisorial family is excluded by (17). Coincidence of their embedded projective lines is not being ruled out.

It follows that the only one-dimensional support of $\mathcal T$ consists of the distinct elliptic lines $\ell_i$, with generic length one. Put $D=\sum_iD_i$. Since the $D_i$ are disjoint, their restrictions are products, and (16) applied to $\mathcal O_W(-D)$ gives a global surjection

$$
\mathcal T\twoheadrightarrow
\bigoplus_iH^1(C_i,\mathcal O_{C_i})\otimes\mathcal O_{\ell_i}.
\tag{19}
$$

The right side is pure of dimension one. The map kills $\mathcal T_0$, and its induced kernel in $\mathcal T/\mathcal T_0$ has finite support. Purity makes that kernel zero. This proves the second line of (5), including at every special image point.

Twisting (19) by $A$ gives $h^0(\mathcal T(A))=u+2s$ and $H^1(\mathcal T(A))=0$. The low-degree Leray sequence and (15) now yield

$$
0\longrightarrow H^1(Y,A)
\longrightarrow\mathbf C^{q_*}
\longrightarrow H^0(Y,\mathcal T(A))
\longrightarrow H^2(Y,A)\longrightarrow0.
\tag{20}
$$

Its dimension identity is the last line of (5). In particular the term $N$ accounts for all prescribed transverse layers before the additional finite first-image defect is measured.

## A general hyperplane carries a negative-definite canonical cycle

The preceding local description also shows that $Y$ is Gorenstein away from a finite set. Outside the canonical support it is canonical with Cartier canonical divisor; at the generic exceptional curve centres inside that support it is simple elliptic or of the form (18). Every codimension-two nonisomorphism of a smooth resolution has a divisorial family of curves, so this list accounts for its codimension-two singularities.

Choose a general $S\in|A|$ avoiding that finite set and the finite intersections of original exceptional image curves with the canonical surfaces. Then $S$ is normal and Gorenstein, and

$$
L=A|_S,
\qquad E_S=K_Y|_S\ge0,
\qquad K_S=L+E_S.
\tag{21}
$$

Here $E_S$ is an effective Cartier divisor. Let $g:\widetilde S=f^{-1}(S)\to S$ be the smooth general surface resolution. The discrepancy statements just proved give the exact pullback

$$
F:=g^*E_S=(K_W+D)|_{\widetilde S}.
\tag{22}
$$

The elliptic curves have discrepancy $-1$, the chains (18) are crepant, and every remaining exceptional curve has centre outside $E_S$ and coefficient zero in the volume-form $K_W$.

The entire support of $F$ is negative definite. Before the residual point blowups, each elliptic block on $\widetilde S$ consists of the elliptic curve and a smooth rational curve cut on $G_i$, with intersection matrix

$$
\begin{pmatrix}-1&1\\1&-2\end{pmatrix}.
\tag{23}
$$

For the second diagonal entry, the normal of $G_i$ is $\mathcal O_{G_i}(-A_i-h_i)$ and its hyperplane section is $A_i+2h_i$, whose product is $-2$. The matrix is negative definite. Each residual blowup is an ordinary point blowup of the smooth general surface, first at its rational component and then along the successive exceptional chain. A total-pullback basis plus the new $(-1)$-curve preserves negative definiteness. An ordinary initial basepoint contributes a disjoint $(-1)$-block. All these components occur with positive coefficients in (22), including the earlier ruling curves. No other component occurs in $F$.

The following elementary cycle lemma is the replacement for a finite canonical boundary map:

$$
\boxed{
\begin{gathered}
Z\text{ an effective cycle of negative-definite support on a smooth surface},\\
P\text{ nef},\quad a\ge0
\quad\Longrightarrow\quad
H^0\bigl(Z,\mathcal O_Z(Z-aP)\bigr)=0.
\end{gathered}
}
\tag{24}
$$

If $Z\ne0$, some component $B$ satisfies $ZB<0$, since $Z^2<0$. The restriction of $\mathcal O_Z(Z-aP)$ to $B$ has negative degree. In the exact sequence obtained by removing one copy of $B$, the kernel is $\mathcal O_{Z-B}(Z-B-aP)$. Induction on the total multiplicity proves (24).

Since $g_*\mathcal O_{\widetilde S}=\mathcal O_S$, pulling back the Cartier divisor $E_S$ gives a natural injection

$$
\mathcal O_{E_S}(E_S-aL)
\lhook\joinrel\longrightarrow
g_*\mathcal O_F(F-a g^*L).
\tag{25}
$$

It follows directly by pushing the sequence for $F=g^*E_S$ and applying the projection formula. Equations (24)–(25) make the left side have no sections for every $a\ge0$.

## The residue dimension depends only on the adjoint budget

For $n\ge1$ put

$$
\mathcal C_n=\mathcal O_{E_S}(E_S+nL).
\tag{26}
$$

The Cartier curve $E_S$ is Gorenstein. Adjunction and (21) identify the Serre dual of $H^1(\mathcal C_n)$ with

$$
H^0\bigl(E_S,\mathcal O_{E_S}(E_S-(n-1)L)\bigr)=0.
\tag{27}
$$

Curve Riemann–Roch gives

$$
\begin{aligned}
\chi(\mathcal C_n)
&=(E_S+nL)E_S
-\frac{E_S^2+K_SE_S}{2}\\
&=\left(n-\frac12\right)LE_S
=q_*(2n-1).
\end{aligned}
\tag{28}
$$

Here $LE_S=K_WM^2=2q_*$; the exceptional term $D$ in (22) has zero intersection with $M^2$. Therefore

$$
\boxed{
h^0(S,\mathcal C_n)=q_*(2n-1),\qquad
H^1(S,\mathcal C_n)=0
\quad(n\ge1).
}
\tag{29}
$$

This calculation includes all intersections and nilpotent multiplicities of the canonical curve. It does not replace it by a disjoint collection of reduced curves or ribbons.

For $n\ge2$, resolution, Grauert–Riemenschneider, and nef-big vanishing give $H^{>0}(S,\omega_S((n-1)L))=0$. The quotient of $\omega_S$ by the pushed-forward resolution canonical sheaf is supported at finitely many points, so this passage does not require rational singularities of $S$. The actual residue sequence is

$$
0\longrightarrow\mathcal O_S(nL)
\longrightarrow\omega_S((n-1)L)
\longrightarrow\mathcal C_n\longrightarrow0.
\tag{30}
$$

It follows that

$$
a_n:=h^1(S,nL)\le q_*(2n-1),
\qquad H^2(S,nL)=0
\quad(n\ge2).
\tag{31}
$$

## The actual pencil bounds the whole cohomological tail

Take a further general actual hyperplane curve $C\in|L|$. It is smooth and avoids the exceptional curve centres. On $W$ it is the complete intersection of two members of $|M|$, so

$$
\deg L|_C=d,\qquad g(C)=d+q_*+1.
\tag{32}
$$

The integer $m$ in (6) satisfies $(m-1)d>2g(C)-2$. Hence $H^1(C,(m-1)L)=0$. Choose a free pencil on $C$ from actual ambient sections and lift its two sections to $S$. Its pencil sequence makes multiplication onto $H^0(C,(n+1)L)$ surjective for $n\ge m$.

The strict-decrease argument of [the first finite-defect bound](first-image-finite-defect-bound.md#a-sectional-curve-fixes-the-start-of-strict-decrease) now applies with $q_*$ in place of $q$: if $a_{n-1}=a_n>0$ for some $n\ge m$, restriction of sections to $C$ is surjective. Pencil multiplication propagates this surjectivity and equality of the next cohomology groups indefinitely, contradicting Serre vanishing for the ample $L$. Therefore

$$
a_{n-1}>0,\ n\ge m
\quad\Longrightarrow\quad a_n\le a_{n-1}-1.
\tag{33}
$$

By (31), $a_{m-1}\le\gamma$. Summing the early bound and the resulting decreasing tail gives

$$
\sum_{n=2}^{\infty}a_n
\le q_*\bigl((m-2)^2-1\bigr)
+\frac{\gamma(\gamma+1)}2.
\tag{34}
$$

The hyperplane sequence on the actual ample model $Y$ gives $h^2(Y,(n-1)A)\le a_n+h^2(Y,nA)$. Summing to Serre vanishing and then using (5) proves (7).

For completeness, the degree refinement also survives unchanged. The twisted Koszul sequence on $W$ and nef-big vanishing give

$$
h^0(I_C(M))=2,
\qquad \dim\operatorname{im}\bigl(H^0(W,M)\to H^0(C,M)\bigr)=r-2.
\tag{35}
$$

Thus $C$ maps birationally to a nondegenerate degree-$d$ curve in $\mathbf P^{r-3}$. The [Castelnuovo genus bound](https://www.numdam.org/article/ASNSP_1981_4_8_1_35_0.pdf#page=7) is at most $d-1$ when $d\le3(r-3)-2$, contrary to (32). Hence

$$
d\ge3r-10\ge356,
\qquad
q_*\le\beta\le d+20,
\qquad
\frac{2q_*}{d}<3,
\qquad m\le6.
\tag{36}
$$

Substituting $m=6$ in (7) proves (8), and $m=4$ proves (9).

## Scope of the new control

The finite canonical-boundary map from the free adjacent-surface branch need not survive (2). For example, after the first residual blowup the strict ruling through $q$ has $M$-degree zero and can meet both the elliptic boundary and the new exceptional configuration. Its image can be a point avoided by the general hyperplane. Its possible finite contribution is nevertheless retained in $\mathcal T_0$ and the exact identity (5); the global bound does not require a separate description of that special fibre.

Only actual complete exponents enter $N$. The [residual-curve support calculation](residual-curve-spinor-support-charge.md) gives a concrete input: when the actual six-coordinate ideal is $(x,y,z^\nu)$ and the complete system contains those coordinates, its complete ideal is $(x,y,z^{a_H})$ with $0\le a_H\le\nu$. One uses $a_H$, omitting $a_H=0$, provided the stated whole-base hypothesis holds elsewhere. The proof takes the image of the complete ideal in the discrete valuation ring $\mathbf C\{z\}=\mathcal O/(x,y)$; it does not identify its exponent with the coordinate exponent. A persistent residual curve, an infinitely near restricted pair, a nonreduced elliptic core, and the trivial-character branch remain outside the present result.

The theorem shows that arbitrarily deep curvilinear layers cannot hide an unbounded finite first-image length while the actual base budget stays bounded. It does not bound $\beta$ in the low-Chern branch and therefore does not establish an absolute Hodge bound.
