# Internal ordinary flop and centre conductor

Date: 2026-10-25. Status: new direct geometric deduction, pending separate mathematical review. The numerical centre-conductor budget extends to every ordinary flop, including internal curves in the singular locus of the divisor. For an internal curve contained in its smooth locus, the normalization conductor is explicit. A relative-nef endpoint exhausts the entire centre defect, but a zero-cost internal flop can already make the divisor nonnormal over a smooth centre.

## Internal wall

Let $X\dashrightarrow X^+$ be the ordinary flop of a $(-1,-1)$-curve $C$ between smooth projective Calabi–Yau threefolds. Let $E\subset X$ be an integral effective Cartier divisor, and assume

$$
C\subset E_{\mathrm{sm}},
\qquad k=E\cdot C>0.
\tag{1}
$$

Write $E^+$ for its strict transform. There is a finite birational morphism

$$
\eta:E\longrightarrow E^+
\tag{2}
$$

which is an isomorphism away from $C$ and whose restriction to $C$ is a finite morphism

$$
\alpha:C\simeq\mathbf P^1\longrightarrow C^+\simeq\mathbf P^1,
\qquad \deg\alpha=k+1.
\tag{3}
$$

Near $C^+$, (2) is the normalization. Its conductor, regarded as an ideal on $E$, is

$$
\boxed{\mathfrak c\mathcal O_E=\mathcal O_E(-kC).}
\tag{4}
$$

In particular $E^+$ is nonnormal along $C^+$ for every $k>0$. If $E$ is normal everywhere, (2) is its global normalization; the assertions near $C^+$ require only (1).

### Blowup calculation

Use the ordinary-flop diagram

$$
X\xleftarrow{p}W\xrightarrow{q}X^+,
\qquad Q\simeq C\times C^+.
\tag{5}
$$

The curve $C$ is an effective Cartier divisor on $E$. Blowing up this ideal on $E$ is the identity, so the strict transform $\overline E$ maps isomorphically to $E$, and

$$
\overline E=p^*E-Q,
\qquad Q|_{\overline E}=C.
\tag{6}
$$

Adjunction in $X$ and then on $E$ gives

$$
K_E\cdot C=k,
\qquad C_E^2=-k-2.
\tag{7}
$$

The normal sequence along $C$ is

$$
0\longrightarrow\mathcal O_C(-k-2)
\longrightarrow\mathcal O_C(-1)^{\oplus2}
\longrightarrow\mathcal O_C(k)\longrightarrow0.
\tag{8}
$$

The last map is surjective at every point because $E$ is smooth along $C$. After twisting, its two entries are sections of $\mathcal O_C(k+1)$ with no common zero. They define the degree-$(k+1)$ map (3). Equivalently,

$$
\overline E\cap Q\in
|\mathcal O_{C\times C^+}(k+1,1)|
\tag{9}
$$

is the graph of that map, with the evident choice of coordinates on the second factor. Thus it contains no fibre of $q|_Q$. Every positive-dimensional fibre of $q$ is such a fibre, so $q|_{\overline E}$ is proper and quasi-finite, hence finite. This proves (2)–(3).

The ordinary divisor-transform identity is

$$
q^*E^+=p^*E+kQ.
\tag{10}
$$

Restricting it to $\overline E\simeq E$, and using Cartier adjunction on both surfaces, gives

$$
\eta^*\omega_{E^+}
\simeq\omega_E(kC).
\tag{11}
$$

For the finite birational inclusion $\mathcal O_{E^+}\subset\eta_*\mathcal O_E$, finite duality identifies its conductor with

$$
\mathcal Hom_{\mathcal O_{E^+}}
(\eta_*\mathcal O_E,\mathcal O_{E^+})
\simeq
\eta_*\bigl(\omega_E\otimes\eta^*\omega_{E^+}^{-1}\bigr).
\tag{12}
$$

Both surfaces are Gorenstein. The identification of the Hom module with the conductor follows directly by evaluating a homomorphism at $1$ in the common function field; the finite-duality description is [Stacks Project, §49.5](https://stacks.math.columbia.edu/tag/0FKW). Substituting (11) proves (4), including its scheme structure.

## Intersection one

For $k=1$, the two conductor schemes are reduced: the conductor on $E$ is $C$, and its image is $C^+$. To check the latter statement, view the conductor as the same ideal in the two finite birational algebras. Its quotient on $E$ is reduced; the quotient algebra on $E^+$ embeds in it and is therefore reduced as well.

The conductor square consequently gives

$$
\eta_*\mathcal O_E/\mathcal O_{E^+}
\simeq\alpha_*\mathcal O_C/\mathcal O_{C^+}.
\tag{13}
$$

The double cover $\alpha:\mathbf P^1\to\mathbf P^1$ has two simple ramification points with distinct branch images. Its trace decomposition is

$$
\alpha_*\mathcal O_C
\simeq\mathcal O_{C^+}\oplus\mathcal O_{C^+}(-1).
\tag{14}
$$

Hence the new normalization quotient is exactly

$$
\boxed{\eta_*\mathcal O_E/\mathcal O_{E^+}
\simeq\mathcal O_{C^+}(-1).}
\tag{15}
$$

The local singularities follow from the same conductor square. Away from the branch images, it glues two smooth surface branches along their common smooth conductor, giving an ordinary double crossing. At a branch image choose a parameter $u$ on $C$, a parameter $v$ on the target curve with $v=u^2$, and a transverse parameter $z$ on the smooth surface $E$. The completed local algebra of $E^+$ is

$$
\mathbf C[[u^2,z,uz]]
\simeq\mathbf C[[v,z,w]]/(w^2-vz^2).
\tag{16}
$$

Thus there are exactly two pinch points. These are assertions about the actual divisor produced by an internal wall satisfying (1), not an assertion that every abstract surface curve configuration admits a compact Calabi–Yau realization.

Formula (15) has both $H^0$ and $H^1$ equal to zero. It explains why this loss of normality is invisible in the Stein algebra and in $\chi(\mathcal O_E)$.

## Stein algebra on an internal wall

Assume in addition that $X$ and $X^+$ have projective birational morphisms to the same normal variety $Y$,

$$
f:X\longrightarrow Y,
\qquad f^+:X^+\longrightarrow Y,
\qquad f(C)=y,
\tag{17}
$$

with fibres of dimension at most one and

$$
R^1f_*\mathcal O_X=R^1f^+_*\mathcal O_{X^+}=0.
\tag{18}
$$

Let $\mathcal A=f_*\mathcal O_E$ and $\mathcal A^+=f^+_*\mathcal O_{E^+}$. Then

$$
\boxed{
\mathcal A^+\subseteq\mathcal A,
\qquad
\operatorname{length}_y(\mathcal A/\mathcal A^+)
=\frac{k^3-k}{6}.
}
\tag{19}
$$

Indeed, the ideal sequence of any closed subscheme of $X$, the fibre-dimension bound, and (18) give $R^1f_*\mathcal O_D=0$ for every closed $D\subset X$. The same holds on $X^+$. Apply this to the finite birational sequence

$$
0\longrightarrow\mathcal O_{E^+}
\longrightarrow\eta_*\mathcal O_E
\longrightarrow\mathcal Q\longrightarrow0.
\tag{20}
$$

Since $f=f^+\circ\eta$ on $E$ and $\mathcal Q$ is supported on $C^+$, pushing (20) forward gives the inclusion and

$$
\operatorname{length}_y(\mathcal A/\mathcal A^+)
=\chi(\mathcal Q)
=\chi(\mathcal O_E)-\chi(\mathcal O_{E^+}).
\tag{21}
$$

The ordinary flop formulas and Cartier Riemann–Roch now give (19), exactly as in [the outside-curve calculation](ordinary-flop-centre-conductor-cost.md#pushforward-and-euler-calculation). Explicitly,

$$
(E^+)^3=E^3-k^3,
\qquad c_2(X^+)E^+=c_2(X)E+2k,
\qquad
\chi(\mathcal O_E)=\frac{2E^3+c_2(X)E}{12}.
\tag{22}
$$

The cubic and Chern formulas apply to an arbitrary Cartier divisor, independently of whether the flopping curve lies in it; see [Wilson, §2, printed p. 3](https://arxiv.org/pdf/alg-geom/9707008#page=3).

## Centre defect as a higher direct image

Let $f:X\to Y$ be projective and birational, with $Y$ normal and $R^1f_*\mathcal O_X=0$. Let $E\subset X$ be an integral effective Cartier divisor whose reduced image $B=f(E)$ is a curve. There is a canonical isomorphism

$$
\boxed{
R^1f_*\mathcal O_X(-E)
\simeq f_*\mathcal O_E/\mathcal O_B.
}
\tag{23}
$$

To see this, $f_*\mathcal O_X=\mathcal O_Y$, and a regular function on $Y$ vanishes on $E$ after pullback exactly when it vanishes on the reduced integral curve $B$. Thus $f_*\mathcal O_X(-E)=\mathcal I_B$. Push forward the Cartier sequence and use $R^1f_*\mathcal O_X=0$.

If $E$ is normal and $E\to B$ has geometrically connected generic fibre, its Stein algebra is the normalization algebra $\nu_*\mathcal O_{\widetilde B}$. In that case (23) becomes

$$
R^1f_*\mathcal O_X(-E)
\simeq\nu_*\mathcal O_{\widetilde B}/\mathcal O_B.
\tag{24}
$$

In particular the centre defect is the actual obstruction to the vanishing of this higher direct image, rather than an extra unspecified surface-normalization term.

If $X$ is smooth Calabi–Yau and $-E$ is $f$-nef, relative Kawamata–Viehweg vanishing gives

$$
R^1f_*\mathcal O_X(-E)=0.
\tag{25}
$$

Relative bigness is automatic for a birational morphism. The precise version used is [de Fernex–Ein–Mustaţă, Theorem 2.6.1 and Remark 2.6.2](https://homepages.math.uic.edu/~ein/DFEM.pdf#page=147). Therefore a normal $E$ with geometrically connected generic fibre has a smooth centre whenever $-E$ is relatively nef. Normality of $E$ is essential to this last conclusion; (23) and (25) alone assert only $f_*\mathcal O_E=\mathcal O_B$.

The cited theorem also works at an individual fibre: if $-E$ is nef on $f^{-1}(y)$, then the stalk in (25) vanishes at $y$. Thus, under the normal and generically connected hypotheses, every singular point $y\in B$ forces an integral curve $D\subset f^{-1}(y)$ with $ED>0$.

In the actual normal-conic scope this curve must lie outside $E$. More precisely, suppose the Stein morphism $p:E\to\widetilde B$ is a flat plane-conic bundle. Its relative dualizing sheaf restricts to $\mathcal O(-1)$ in the plane-conic embedding, so $K_E$ has strictly negative degree on every reduced irreducible component of a fibre, including the support of a double line. By adjunction $E|_E=K_E$. All curves contained in $E$ and contracted by $f$ therefore have negative $E$-degree. A singular centre point must consequently have an external positive-intersection curve. This produces an actual curve, but does not prove it spans an ordinary flopping ray.

## Numerical budget without a placement restriction

Consider any finite sequence of ordinary flops over the same $Y$. Let $E_i$ be the current integral strict transform, let $C_i$ be the flopping curve, and put $k_i=E_iC_i$, allowing either sign or zero. Assume (17)–(18) on every model, and assume that the generic fibre of $E_0\to B$ is geometrically connected. All the transforms have the same generic map to $B$.

Normality of $E_i$ is not required for the inclusions

$$
\mathcal O_B\subseteq\mathcal A_i:=f_{i*}\mathcal O_{E_i}
\subseteq\nu_*\mathcal O_{\widetilde B}.
\tag{26}
$$

Indeed, properness makes $\mathcal A_i$ finite over $\mathcal O_B$. Integrality of $E_i$ makes it torsion-free and embeds it into the common generic function field $\mathbf C(B)$. Its elements are integral over $\mathcal O_B$, so they belong to the normalization algebra. Geometric connectedness of the generic fibre ensures that this generic algebra has rank one.

Define the missing-function length

$$
d_i(y)=\operatorname{length}_y
\bigl(\nu_*\mathcal O_{\widetilde B}/\mathcal A_i\bigr),
\qquad 0\le d_i(y)\le\delta_B(y).
\tag{27}
$$

If the $i$th flop maps to $y$, then

$$
\boxed{
d_{i+1}(y)-d_i(y)=\frac{k_i^3-k_i}{6}.
}
\tag{28}
$$

For every other point the two lengths agree. To prove (28), the ideal-sequence vanishing used above gives $R^1f_{i*}\mathcal O_{E_i}=0$ on every model. Thus $\chi(\mathcal O_{E_i})=\chi(\mathcal A_i)$. Formula (26) expresses this Euler characteristic as $\chi(\mathcal O_{\widetilde B})-\sum_y d_i(y)$. The models and their Stein algebras agree away from $y$. Subtract their Euler characteristics and apply the unrestricted Cartier-divisor flop formulas (22).

Consequently every positive-intersection ordinary wall has nonnegative numerical cost even if $C_i$ lies in the singular locus of $E_i$. This conclusion does not assert an inclusion between $\mathcal A_{i+1}$ and $\mathcal A_i$. Such an inclusion was proved above only for an outside curve or an internal curve contained in the smooth locus. The numerical identity (28) needs neither placement condition.

In particular, if $B$ is smooth at $y$, both lengths in (28) vanish. Every ordinary flop over $y$ therefore satisfies

$$
\boxed{E_iC_i\in\{-1,0,1\}.}
\tag{29}
$$

This applies to internal curves meeting or contained in a conductor, without assuming normality of any $E_i$. Every negative wall for $-E_i$ has intersection exactly one.

## Exact exhaustion at a relative-nef endpoint

Retain the sequence above and suppose $k_i>0$ at every wall. If $E_0$ is normal, then $d_0=0$. Telescoping (28) gives the pointwise upper bound by $\delta_B(y)$ for the whole sequence, including its internal singular-locus walls.

If in addition $-E_m$ is nef over $Y$, (23)–(25) give

$$
\mathcal A_0=\nu_*\mathcal O_{\widetilde B},
\qquad \mathcal A_m=\mathcal O_B.
\tag{30}
$$

The bound is then an equality:

$$
\boxed{
\delta_B(y)
=\sum_{i:\,f_i(C_i)=y}\frac{k_i^3-k_i}{6}.
}
\tag{31}
$$

If $E_0$ is rational, then $\widetilde B\simeq\mathbf P^1$, so the global equality is

$$
p_a(B)=\sum_i\frac{k_i^3-k_i}{6}.
\tag{32}
$$

These formulas do not bound the number of intersection-one flops: each has zero cost. Smoothness of $B$ forces $k_i=1$ throughout such a directed ordinary sequence, but permits an internal $(-3)$-curve to create the double curve and two pinch points in (15)–(16). A smooth centre therefore does not keep the sequence within the normal-conic category.

No termination at a relative-nef divisor, bound on $\delta_B$, or global smoothing is proved. The explicit internal conductor requires $C_i\subset(E_i)_{\mathrm{sm}}$; the numerical budget does not. The new content is this local normalization calculation together with unrestricted numerical accounting for an actual ordinary sequence and exact exhaustion whenever the stated endpoint exists.
