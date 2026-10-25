# Endpoint theta rank-eight birationality

Date: 2026-10-25. Status: a new generic birationality theorem for the actual theta star, pending separate mathematical review. The proof uses the fixed generically finite projection and a parameter with one additional reduced coordinate base point. It makes no embedding or immersion assumption and gives no volume bound.

## Result

Retain the accepted endpoint notation of [the general-star rank gap](endpoint-theta-general-star-rank-gap.md), [the fixed-kernel theorem](endpoint-theta-rank-eight-fixed-kernel.md), and [the fixed-projection calculation](endpoint-theta-rank-eight-secant-condition.md). In particular,

$$
d=H^3=3b+6,\qquad b\ge242,\qquad k\le b+6,
$$

and a general fixed residual section has

$$
D_s=(s)_0=F+D_s',\qquad
\nu=\deg F\le3,\qquad
N=\deg D_s'=d-k-\nu>0.
\tag{1}
$$

The divisor $D_s'$ is reduced. The four fixed sections

$$
W=\langle\ell_1,\ell_2,a,b_0\rangle,
\qquad a|_C=fs,\quad b_0|_C=gs,
$$

define a rational projection $g_s$ of degree $k$ to $\mathbf P^3$. Here $f,g$ generate the gonality pencil.

**Theorem.** If the general lifted theta quadric $q(s,t)$ has rank eight, then its eight supporting coordinates define a rational map birational onto its image. In particular this holds in the constant-rank-eight alternative. Its general resolved image cycle therefore has ruling charges

$$
\boxed{k,\quad d-k-\nu}
\tag{2}
$$

without division by a covering degree.

The theorem only requires rank eight at a general parameter. The special parameter used in the proof may have lower rank, because the eight chosen coordinate expressions retain their exact common base even when they become linearly dependent.

## A finite-field observation

Let $K_0\subset K$ be a finite extension of fields of characteristic zero containing $\mathbf C$, and let $U$ be a finite-dimensional complex vector space. Suppose finitely many maps

$$
u_i:U\longrightarrow K
$$

are complex linear. Define

$$
L_t=K_0(u_1(t),\ldots,u_m(t)),\qquad
L_*=K_0(u_i(t):i=1,\ldots,m,\ t\in U).
$$

Then $L_t=L_*$ for all $t$ in a nonempty Zariski open subset of $U$.

Indeed, a finite separable extension has only finitely many intermediate fields: pass to its finite Galois closure and use the finite subgroup set of the Galois group. For every proper intermediate field $L\subsetneq L_*$, the locus

$$
U_L=\{t:u_i(t)\in L\text{ for every }i\}
$$

is a proper complex linear subspace. Properness follows from the definition of $L_*$. Avoiding the finite union of these subspaces proves the assertion. In particular, every parameter's coordinates belong to the function field of one general image, even if the special parameter itself generates a smaller field.

## The chosen coordinate tuple at every parameter

Use linear choices of lifts so that the theta relation is

$$
q_t=a\alpha_t-b_0\gamma_t+\ell_1m_t+\ell_2n_t,
\qquad
\alpha_t|_C=gt,\quad\gamma_t|_C=ft.
\tag{3}
$$

All four varying forms depend linearly on $t$ modulo $\mathbf C s$. Consider the chosen tuple

$$
\mathcal V_t=(\ell_1,\ell_2,a,b_0,
\alpha_t,\gamma_t,m_t,n_t),
\tag{4}
$$

including at parameters where these eight forms are dependent. Its complete base on the ample model is exactly the common divisor $(s,t)_0$ on $C$.

Here is the local verification that extends the accepted rank-eight base calculation to all parameters. Near a point of $D_s$, choose smooth local coordinates $x=\ell_1,y=\ell_2,z$ and trivialize $H$. Modulo $(x,y)$, the first four nonzero restrictions in (3) generate $(s,t)$, because $f,g$ generate the pencil. Differentiating the identity (3) in $x$ and then restricting to $C$ gives

$$
m_t|_C=-a_xgt-fs(\alpha_t)_x
+(b_0)_xft+gs(\gamma_t)_x\in(s,t).
\tag{5}
$$

Differentiation in $y$ gives the same inclusion for $n_t|_C$. Thus the full local coordinate ideal of (4) is

$$
\boxed{I_{\mathcal V_t}=(x,y,s,t).}
\tag{6}
$$

No rank condition was used. Outside $D_s$, the fixed four coordinates already have no common zero.

Every tuple vanishes along the same finite scheme $F$. Let $\pi:Y\to Z$ be the normalization of its blowup on the normal ample model, and put

$$
M=\pi^*\mathcal O_Z(1)-E_F.
$$

All tuples (4), divided by the exceptional generator, are global sections of $M$. At the support of $F$, the chosen general $s$ has precisely its fixed multiplicity. Locally the four fixed coordinates already generate the ideal $(x,y,z^e)$ defining $F$. Their divided sections therefore generate the unit ideal there, including on the exceptional locus. It follows that the divided $W$ has precisely the finite reduced base $D_s'$ on $Y$.

The birational residual morphism separates the points of $D_s'$ for a sufficiently general $s$. Equivalently, their evaluation hyperplanes in the residual section space are distinct, as also follows from the accepted general-position argument. Choose one point $p\in D_s'$ and a section $t_1$ vanishing at $p$ but at no other point of $D_s'$. Then

$$
(s,t_1)_0=F+p.
$$

After division by $F$, equation (6) says that the complete base of the tuple $\mathcal V_{t_1}$ on $Y$ is exactly the single reduced point $p$.

## Descent near the distinguished ruling plane

Let $K=\mathbf C(Z)$ and $K_0=\mathbf C(\mathbf P^3)$ through the fixed projection $g_s$, so $[K:K_0]=k$. Choose one fixed coordinate $w_0\in W$ and apply the finite-field observation to

$$
u_i(t)=\frac{v_i(t)}{w_0},
\qquad (v_1,v_2,v_3,v_4)=(\alpha_t,\gamma_t,m_t,n_t).
$$

The field $L_t$ is exactly the function field of the image of (4), because $K_0$ is generated by the ratios of the fixed four coordinates.

Choose $t_0$ simultaneously general enough that its quadric has rank eight, its original full base is $F$, and $L_{t_0}=L_*$. The divided tuple gives a morphism

$$
\beta_0:Y\longrightarrow Q^6\subset\mathbf P^7.
$$

Let $N_0$ be the normalization of its integral image, and factor $\beta_0$ through $h:Y\to N_0$. Then

$$
\mathbf C(N_0)=L_*,\qquad
\deg h=[K:L_*]=:\delta.
\tag{7}
$$

Let $\Lambda\subset Q^6$ be the distinguished ruling plane defined by the four $W$ coordinates. Their divided complete base gives

$$
\beta_0^{-1}(\Lambda)=D_s'
\tag{8}
$$

scheme-theoretically. In particular every fibre above $\Lambda$ is finite. Properness and openness of the quasi-finite locus give a target neighborhood of $\Lambda\cap\beta_0(Y)$ over which $\beta_0$, and consequently $h$, are finite. This also follows by deleting the closed image of the non-quasi-finite locus.

Put $n=h(p)$. Choose a $t_0$ coordinate $c_0$ nonzero at $\beta_0(p)$. On its affine chart, every ratio of a section in (4) to $c_0$ belongs to $L_*$: this follows from the finite-field observation and the fact that $c_0/w_0\in L_*$. These ratios are regular upstairs because they are ratios of sections of $M$ and $c_0$ has no zero on this chart's inverse image.

They therefore descend to regular functions on a normal neighborhood of $n$ in $N_0$. Explicitly, for a finite morphism of normal integral schemes with affine rings $A\subset B$, an element of $\operatorname{Frac}(A)$ lying in $B$ is integral over $A$, hence belongs to $A$ because $A$ is integrally closed. Apply this to each ratio.

## The reduced fibre forces degree one

Apply the preceding descent to the special tuple $\mathcal V_{t_1}$. Its descended functions vanish at $n$, since their pullbacks vanish at $p$. Every point of $h^{-1}(n)$ is consequently a base point of the divided tuple. That tuple has exactly the one reduced base point $p$, so the fibre is supported at $p$.

The tuple generates $\mathfrak m_p$ in the regular local ring at $p$, by (6). Its descended functions belong to $\mathfrak m_n$, giving

$$
\mathfrak m_p
\subseteq\mathfrak m_n\mathcal O_{Y,p}
\subseteq\mathfrak m_p.
$$

Thus the fibre is scheme-theoretically the single reduced point, of length one. This does not require flatness of $h$.

For completeness, a finite morphism of integral schemes of generic degree $\delta$ has fibre length at least $\delta$ over every closed point when the source and target residue fields are $\mathbf C$. The finite module $h_*\mathcal O_Y$ has generic rank $\delta$. If its fibre at a point has dimension $r$, Nakayama's lemma produces $r$ local generators; tensoring the resulting surjection with the function field gives $r\ge\delta$. At $n$ the fibre length is one, so $\delta=1$.

By (7), $L_*=K$, and the finite-field observation now proves that a general theta tuple generates $K$. At a rank-eight parameter its eight coordinates are its full support, proving the theorem.

## Remaining issue

The theorem removes a nontrivial covering degree for the general rank-eight theta map. It does not make that map an immersion or identify its image with the smooth Calabi–Yau source. A generically birational map can still identify finitely many pairs, acquire differential degeneracy, or contract loci on its resolution. The three-condition secant calculation remains relevant.

In particular, the normal-bundle identity for a smooth embedding in $Q^6$ cannot be applied merely from this theorem. Nor does birationality bound $k$, $d$, the ruling charge $d-k-\nu$, or the Hodge sum. The remaining route needs control of the singularities or double-point contribution of this now birational quadric image.
