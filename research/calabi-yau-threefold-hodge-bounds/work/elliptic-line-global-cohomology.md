# Global cohomology of the elliptic first-image line

Date: 2026-10-27. Status: new global result for the actual normalized first image, pending separate mathematical review. The second higher direct image of the structure sheaf vanishes. Each disjoint smooth elliptic component in the good jet branch gives a quotient by the structure sheaf of its entire image line, including special points. Cohen–Macaulayness and exhaustion of the one-dimensional nonrational support upgrade these quotients to an exact global description. An independent base-volume inequality bounds their number by one in the accepted high-Chern branch.

## Setting and result

Use the actual nonfibred minimum-selector source $X$ and its integral nef and big class $H$. Thus $X$ is a smooth strict Calabi–Yau threefold, the complete system has no fixed divisor, its first map is birational, and its general member has Du Val singularities by [nef-big normality](nef-big-conductor-normality.md). Section atomicity gives

$$
h^0(X,H-Q)\le1
\quad\text{for every nonzero effective prime }Q\subset X.
\tag{1}
$$

Let $Y_0$ be the actual complete first image, $\nu:Y\to Y_0$ its normalization, and $\pi:W\to X$ a smooth resolution of the actual base ideal, with induced birational morphism $f:W\to Y$. Write

$$
\begin{gathered}
A=\nu^*\mathcal O_{Y_0}(1),\qquad
\widetilde H=\pi^*H=M+B,\qquad M=f^*A,\quad B\ge0,\\
r=h^0(X,H),\qquad d=M^3,\qquad
\beta=H^3-d,\qquad t=K_WM^2,\\
\mathcal T=R^1f_*\mathcal O_W.
\end{gathered}
\tag{2}
$$

Here $B$ is the actual fixed exceptional divisor. Both $\widetilde H$ and $M$ are nef, and $A$ is ample Cartier. No full-ring ample model is substituted for $Y$.

First, independently of any elliptic component,

$$
\boxed{R^2f_*\mathcal O_W=0.}
\tag{3}
$$

Now choose pairwise disjoint smooth generically reduced rank-zero elliptic base curves $C_1,\ldots,C_s$ satisfying the good case of [the generic singularity theorem](elliptic-first-image-singularity.md): their two-torsion normal characters are nontrivial and their actual second normal jets are nonzero. Retain their two-blowup neighborhoods on $W$. They give disjoint divisors

$$
D_i\simeq C_i\times\mathbf P^1,
\qquad f|_{D_i}:D_i\longrightarrow\ell_i\simeq\mathbf P^1,
\tag{4}
$$

where each $\ell_i$ is a closed line on $Y$ with $A|_{\ell_i}=\mathcal O_{\mathbf P^1}(1)$. Their adjacent divisors $G_i$ survive as distinct primes $P_i=f(G_i)\subset Y$. Put

$$
\delta_i=A^2P_i.
\tag{5}
$$

The corrected degree statement in the generic theorem gives $1\le\delta_i\le3$. If $P_{i,0}=\nu(P_i)$ and $e_i=[\mathbf C(P_i):\mathbf C(P_{i,0})]$, then $\delta_i=e_i\deg P_{i,0}$; finite birationality of $\nu$ does not force $e_i=1$.

There is a global surjection

$$
\boxed{\mathcal T\twoheadrightarrow
\bigoplus_{i=1}^s\mathcal O_{\ell_i}.}
\tag{6}
$$

The lines are distinct, although their special points may meet on $Y$. The independent weighted bounds are

$$
\boxed{
\beta\ge s+2\sum_i\delta_i\ge3s,\qquad
t\ge2\sum_i\delta_i.
}
\tag{7}
$$

For the exact cohomological statement impose two additional hypotheses:

* $Y$ is Cohen–Macaulay.
* The $\ell_i$ exhaust the one-dimensional support of $\mathcal T$.

Then

$$
\boxed{
\mathcal T\simeq\bigoplus_i\mathcal O_{\ell_i},\qquad
h^1(Y,\mathcal O_Y)=0,\quad
h^2(Y,\mathcal O_Y)=s,\quad
h^3(Y,\mathcal O_Y)=1.
}
\tag{8}
$$

If $\mathcal F=f_*\omega_W$, there is an exact sequence

$$
\boxed{
0\longrightarrow\mathcal F
\longrightarrow\omega_Y
\longrightarrow\bigoplus_i\omega_{\ell_i}
\longrightarrow0.
}
\tag{9}
$$

In particular $h^0(Y,\omega_Y)=1$, even though $Y$ has the nonrational lines. For every integer $n\ge1$,

$$
\boxed{
h^0(Y,\omega_Y(nA))
=
rn+\frac d6(n^3-n)+\frac t4(n^2-n)+(n-1)s.
}
\tag{10}
$$

No $\mathbf Q$-Gorenstein hypothesis is used in (3), (6), or the conditional statements (8)–(10).

## The normalized base blowup has only point-supported resolution defect

Factor the actual base resolution through the normalization of the blowup of its base ideal:

$$
W\xrightarrow{h}Z\xrightarrow{b}X,
\qquad
Z\xrightarrow{g}Y,\qquad f=g\circ h.
\tag{11}
$$

There is an invertible sheaf $N$ on $Z$ with $h^*N=M$, and $N$ is both globally generated and $b$-ample. Indeed the tautological sheaf on the base blowup is relatively ample; finite normalization preserves relative ampleness.

Put $\mathcal Q_i=R^ih_*\mathcal O_W$. Since $Z$ is normal, $\dim\operatorname{Supp}\mathcal Q_1\le1$, and $\mathcal Q_2$ has finite support. The smoothness of $X$ gives

$$
R^j(bh)_*\mathcal O_W=0\qquad(j>0).
\tag{12}
$$

The low-degree Leray sequence therefore identifies

$$
b_*\mathcal Q_1\simeq R^2b_*\mathcal O_Z.
\tag{13}
$$

The right side has finite support, because a birational morphism of threefolds has two-dimensional fibres over only finitely many points. Consequently every curve in $\operatorname{Supp}\mathcal Q_1$ must map to a point of $X$. A curve dominating a curve in $X$ would be finite over its image at the generic point and would give a nonzero one-dimensional contribution to $b_*\mathcal Q_1$.

Choose a general divisor $T_Z\in|N|$. It is the strict transform of a general Du Val divisor $S\in|H|$. It is normal: a general member avoids the finite non-Cohen–Macaulay locus of the normal threefold $Z$, is Cohen–Macaulay along itself, and is regular in codimension one by Bertini. It has no extra exceptional divisor component, since a general hyperplane contains none of the finitely many exceptional divisor images. Thus

$$
b|_{T_Z}:T_Z\longrightarrow S
\tag{14}
$$

is a proper birational morphism of normal surfaces.

A normal surface birational over a surface with rational singularities also has rational singularities. To see this directly, resolve $T_Z$. The composite is a resolution of $S$ and has zero first higher direct image. The low-degree Leray sequence, together with the fibre-dimension bound $R^2(b|_{T_Z})_*=0$, forces the resolution defect of $T_Z$ to vanish. Therefore $T_Z$ is rational.

The divisor $T_W=h^*T_Z$ is smooth for a general choice, and $h|_{T_W}$ is a resolution of $T_Z$. Push forward

$$
0\longrightarrow\mathcal O_W(-M)
\xrightarrow{\cdot s}\mathcal O_W
\longrightarrow\mathcal O_{T_W}
\longrightarrow0.
\tag{15}
$$

Since $h_*\mathcal O_{T_W}=\mathcal O_{T_Z}$ and its higher direct images vanish, the projection formula makes multiplication by $s$ an isomorphism

$$
\mathcal Q_1\otimes N^{-1}
\xrightarrow{\sim}\mathcal Q_1.
\tag{16}
$$

Nakayama's lemma says that $T_Z$ misses $\operatorname{Supp}\mathcal Q_1$. A curve in this support would lie in a $b$-fibre by (13), where $N$ is ample, and hence would have to meet every divisor in $|N|$. It follows that

$$
\boxed{\dim\operatorname{Supp}\mathcal Q_1=0.}
\tag{17}
$$

Finally use Leray for $b\circ h$ in total degree two. Its term $b_*\mathcal Q_2$ has no nonzero outgoing differential: the possible targets are $R^2b_*\mathcal Q_1=0$ and $R^3b_*\mathcal O_Z=0$. It therefore survives to the zero sheaf $R^2(bh)_*\mathcal O_W$. Since $\mathcal Q_2$ has finite support, this proves

$$
\boxed{R^2h_*\mathcal O_W=0.}
\tag{18}
$$

This argument does not assert that $Z$ is rational at every isolated point. The finite sheaf $\mathcal Q_1$ can remain.

## The actual map has zero second higher direct image

The morphism $g:Z\to Y$ has fibres of dimension at most one. Suppose a fibre contained an integral surface $F$. No curve in $F$ can be contracted by $b$, because $N=g^*A$ has degree zero on that curve while $N$ is $b$-ample. Thus $b|_F$ is finite onto a prime divisor $Q\subset X$.

The actual first system is defined at the generic point of $Q$, since it has no fixed divisor. Its image is a point. The $r-1$ linear coordinates vanishing at that point would all vanish on $Q$, giving

$$
h^0(X,H-Q)\ge r-1>1,
\tag{19}
$$

contrary to (1). Hence $R^jg_*\mathcal G=0$ for $j\ge2$ and every coherent sheaf $\mathcal G$.

Now (17) gives $R^1g_*\mathcal Q_1=0$, while (18) gives $\mathcal Q_2=0$. Every term of total degree two in the Leray sequence for $f=g\circ h$ vanishes. This proves (3), including at all special points of the first image.

## Extending the line quotient through every special point

Put $D=\sum_iD_i$. The retained neighborhood of each $D_i$ contains only two divisors exceptional over $X$: $D_i$ itself and $G_i$. They map under $f$ to a line and a surface respectively.

Any two-dimensional fibre component $F\subset W$ is disjoint from $D$. Indeed, if $F$ were not exceptional over $X$, its image would be an original prime sent to a point, excluded by (19). If it is exceptional over $X$ and meets $D_i$, it would have to be $D_i$ or $G_i$, neither of which maps to a point. Later resolution centres were chosen away from the retained neighborhoods.

We claim that the natural map

$$
R^2f_*\mathcal O_W(-D)
\longrightarrow R^2f_*\mathcal O_W
\tag{20}
$$

is an isomorphism. Fix a closed point $y\in Y$ and a thickened fibre $W_n$ over $\mathcal O_{Y,y}/\mathfrak m_y^n$. Let $Z_2$ be the union of its two-dimensional components, and $J$ their reduced ideal in $W_n$. For sufficiently large $a$, the coherent sheaf $J^a\mathcal O_{W_n}$ has support of dimension at most one. Thus quotienting by it does not change second cohomology:

$$
H^2(W_n,\mathcal O_{W_n})
\simeq H^2(W_n,\mathcal O_{W_n}/J^a\mathcal O_{W_n}).
\tag{21}
$$

The same is true after twisting by $-D$. The quotient in (21) is supported on $Z_2$, which is disjoint from $D$. Multiplication by the defining section of $D$ is therefore an isomorphism on that quotient, proving that (20) is an isomorphism on the cohomology of every thickened fibre. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC) and faithful completion prove (20). Combined with (3), it gives $R^2f_*\mathcal O_W(-D)=0$.

Since the $D_i$ are disjoint and each map in (4) is the product projection,

$$
R^1f_*\mathcal O_D
\simeq\bigoplus_iH^1(C_i,\mathcal O_{C_i})
\otimes_{\mathbf C}\mathcal O_{\ell_i}
\simeq\bigoplus_i\mathcal O_{\ell_i}.
\tag{22}
$$

The choice of a basis in each one-dimensional $H^1$ only changes its trivialization. Push forward

$$
0\longrightarrow\mathcal O_W(-D)
\longrightarrow\mathcal O_W
\longrightarrow\mathcal O_D
\longrightarrow0.
$$

The vanishing just proved yields (6). In particular no point-supported cokernel is hidden in the restriction map. The generic length-one statement from the local theorem also shows that two distinct $D_i$ cannot give the same line: a module of generic length one cannot surject onto two copies of its residue field.

## The global Leray calculation

Birational invariance on the smooth source gives

$$
h^1(W,\mathcal O_W)=h^2(W,\mathcal O_W)=0,
\qquad h^3(W,\mathcal O_W)=1.
\tag{23}
$$

Since $\mathcal T$ is supported in dimension at most one and (3) holds, the only nontrivial higher row in the Leray spectral sequence is

$$
H^0(Y,\mathcal T),\qquad H^1(Y,\mathcal T).
$$

Its two possible differentials and (23) give

$$
\begin{gathered}
H^1(Y,\mathcal O_Y)=0,\qquad
H^0(Y,\mathcal T)\xrightarrow{\sim}H^2(Y,\mathcal O_Y),\\
0\longrightarrow H^1(Y,\mathcal T)
\longrightarrow H^3(Y,\mathcal O_Y)
\longrightarrow H^3(W,\mathcal O_W)
\longrightarrow0.
\end{gathered}
\tag{24}
$$

Consequently

$$
\boxed{
h^2(Y,\mathcal O_Y)=h^0(Y,\mathcal T),\qquad
h^3(Y,\mathcal O_Y)=1+h^1(Y,\mathcal T),\qquad
\chi(\mathcal O_Y)=\chi(\mathcal T).
}
\tag{25}
$$

The source vanishings do not force $\mathcal T=0$. Without an exact description of $\mathcal T$, the sheaf quotient (6) need not be surjective on global sections.

## Cohen–Macaulay duality makes the nonrationality sheaf pure

Assume now that $Y$ is Cohen–Macaulay. Let

$$
\mathscr C=Rf_*\mathcal O_W,\qquad
\mathbb D(-)=R\mathcal Hom_Y(-,\omega_Y).
$$

[Proper duality](https://stacks.math.columbia.edu/tag/0AU3), together with [Grauert–Riemenschneider vanishing, Corollary 2.3.1](https://homepages.math.uic.edu/~ein/DFEM.pdf#page=130), gives

$$
\mathbb D(\mathscr C)\simeq f_*\omega_W=\mathcal F
\quad\text{in degree zero.}
\tag{26}
$$

Here the dualizing complexes on $W$ and $Y$ both have the common shift by three, which has been cancelled. By (3), the truncation triangle is

$$
\mathcal O_Y\longrightarrow\mathscr C
\longrightarrow\mathcal T[-1]\longrightarrow\mathcal O_Y[1].
$$

The sheaf $\mathcal T$ has codimension at least two, so its Ext groups into the canonical module vanish in degrees less than two. Dualizing the triangle gives

$$
\begin{gathered}
0\longrightarrow\mathcal F
\longrightarrow\omega_Y
\longrightarrow\mathcal Ext^2_Y(\mathcal T,\omega_Y)
\longrightarrow0,\\
\mathcal Ext^3_Y(\mathcal T,\omega_Y)=0.
\end{gathered}
\tag{27}
$$

By [local duality](https://stacks.math.columbia.edu/tag/0A81), the last vanishing means that $\mathcal T$ has no nonzero zero-dimensional subsheaf. Thus $\mathcal T$ is pure of dimension one, unless it is zero.

If the selected lines exhaust its one-dimensional support, the kernel of (6) has zero-dimensional support: at each generic point the local theorem gives length one and the quotient is an isomorphism. Purity kills this kernel, proving the sheaf isomorphism in (8). Equation (24) then gives all its global cohomology assertions.

For a closed line $i:\ell_i\hookrightarrow Y$, finite duality gives

$$
\mathcal Ext^2_Y(i_*\mathcal O_{\ell_i},\omega_Y)
\simeq i_*\omega_{\ell_i}.
\tag{28}
$$

This uses Cohen–Macaulayness of $Y$ and of $\ell_i$; it does not require the immersion to be regular or $K_Y$ to be $\mathbf Q$-Cartier. Substitute (8) into (27) to obtain (9).

## The exact adjoint Hilbert correction

Keep the two additional hypotheses of (8). For $n\ge1$, the big and nef divisor $nM$ gives

$$
H^q(W,\omega_W(nM))=0\qquad(q>0)
\tag{29}
$$

by [Kawamata–Viehweg vanishing, Theorem 2.2.1](https://homepages.math.uic.edu/~ein/DFEM.pdf#page=124). Projection, Grauert–Riemenschneider vanishing and Leray give the same higher-cohomology vanishing for $\mathcal F(nA)$. Since

$$
\omega_{\ell_i}(nA)=\mathcal O_{\mathbf P^1}(n-2),
$$

the exact sequence (9) yields

$$
h^0(Y,\omega_Y(nA))
=h^0(W,\omega_W(nM))+(n-1)s.
\tag{30}
$$

For completeness, the first adjoint term is exactly $r$. A general $S_W\in|M|$ is a smooth resolution of the general Du Val source section, whose geometric genus is $r-1$. The sequence

$$
0\longrightarrow\omega_W
\longrightarrow\omega_W(M)
\longrightarrow\omega_{S_W}
\longrightarrow0
$$

and $h^0(\omega_W)=1$, $H^1(\omega_W)=0$ therefore give

$$
h^0(W,\omega_W(M))=r.
\tag{31}
$$

Riemann–Roch, (29), and $\chi(\mathcal O_W)=0$ show that $h^0(W,\omega_W(nM))$ is a cubic with coefficients $d/6$ and $t/4$ in degrees three and two and zero constant term. Equation (31) determines its linear coefficient:

$$
h^0(W,\omega_W(nM))
=rn+\frac d6(n^3-n)+\frac t4(n^2-n).
\tag{32}
$$

Combining (30) and (32) proves (10). At $n=0$, (9), $H^0(\omega_{\ell_i})=0$ and $h^0(\omega_W)=1$ give $h^0(\omega_Y)=1$. At $n=1$, the line correction is zero and $h^0(\omega_Y(A))=r$.

## The actual base divisor supplies a weighted count

This argument needs neither Cohen–Macaulayness nor support exhaustion. The retained local two-blowup calculation gives

$$
\operatorname{coeff}_{D_i}(B)=1,\qquad
\operatorname{coeff}_{G_i}(B)=2,\qquad
\operatorname{coeff}_{G_i}(K_W)=2.
\tag{33}
$$

Moreover

$$
\widetilde H|_{D_i}=L_i\boxtimes\mathcal O_{\mathbf P^1},
\qquad M|_{D_i}=\mathcal O_{C_i}\boxtimes\mathcal O_{\mathbf P^1}(1),
\qquad \deg L_i=1.
\tag{34}
$$

Thus $\widetilde HMD_i=1$. Proper birationality over the normal target makes $G_i\to P_i$ birational, so $M^2G_i=A^2P_i=\delta_i$.

The exceptional fixed divisor satisfies $\widetilde H^2B=0$ by projection formula. Consequently

$$
\beta
=\widetilde H^3-M^3
=\widetilde HMB+M^2B.
\tag{35}
$$

All individual summands obtained by expanding the effective $B$ are nonnegative, since $\widetilde H$ and $M$ are nef. Retaining the contributions from (33)–(34) proves the first inequality of (7). The volume-form canonical divisor $K_W$ is effective and exceptional over $X$; retaining its $G_i$ contributions proves the second.

In the high-Chern branch put

$$
c=c_2(X)H\ge2H^3,\qquad
j=\frac{c-2H^3}{4}=3r-H^3\ge0.
$$

The accepted [nonfree moving-image bound](primary-canonical-image-scroll-exclusion.md) gives $\beta\le5-j$. Therefore

$$
\boxed{
3s\le5-j,\qquad
s\ge1\Longrightarrow s=1,\ j\le2.
}
\tag{36}
$$

For the unique component, $\delta=3$ is impossible. The case $\delta=2$ forces $j=0$ and $\beta=5$; $\delta=1$ requires $j\le2$. These statements count the disjoint smooth good jet components covered by the hypotheses. They do not count singular genus-one components, the bad jet branch, or other nonrational curve centres.

## The remaining global obstruction

The exact description (8)–(10) still requires Cohen–Macaulayness of the actual normalization and exhaustion of the one-dimensional support. The smoothness and good-jet hypotheses also remain essential to the selected local models. None has been deduced from strictness alone.

An unconditional claim $h^0(Y,\omega_Y)=1$ cannot be justified merely by pulling a canonical form to $X$ and invoking Hartogs. Atomicity excludes an original prime contracted to a point or to one of the image lines, but it does not exclude a prime contracted to a curve of large linear span. A reflexive canonical form on $Y$ could pull back with a pole along such a prime on $X$, so the missing set on $X$ need not have codimension two. Under the two clean hypotheses, the equality is instead a consequence of (3), (6), and duality.

The local canonical divisor $K_Y=2P_i$ near a generic good line is compatible with (9): it supplies one global canonical form while the dualizing-sheaf defect appears as $\omega_{\ell_i}$. The correction $(n-1)s$ is an actual global adjoint correction, not an identification with the primitive quartic quotient of the original Calabi–Yau section ring. A universal bound in the low-Chern branch, or an implication forcing all remaining nonrational centres into the clean case, remains open.
