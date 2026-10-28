# A nef conductor divisor and an actual genus-one fibration

Date: 2026-10-28. Starting state: `54d1800`. Status: new source-model construction, pending separate mathematical review. A smooth scroll supporting a two-generator normalization defect produces a genus-one fibration, including on the isolated terminal small ample model after explicit Cartierization and smooth flops. Cone support is excluded when the source polarization is ample. A cone vertex meeting singularities of the small ample model remains open. No unrestricted Hodge bound or general defect-count bound is proved.

## Source and result

Retain the actual source scope of [linear-defect-source.md](linear-defect-source.md#scope-and-result): $X$ is a smooth strict projective Calabi–Yau threefold, $H$ is its actual integral nef-big minimum movable-volume selector, and

$$
V=H^3\ge730,\qquad c=c_2(X)H,\qquad
0\le c\le2V,\qquad |H|\text{ free}.
\tag{1}
$$

Write

$$
r=h^0(H)=\frac{2V+c}{12},\quad
R=\bigoplus_{m\ge0}H^0(X,mH),\quad
T=\mathbf C[R_1],\quad Q=R/T,
\tag{2}
$$

and assume that the primitive quadratic ring-generator count is $g=2$. The inherited source theorem gives a linear module presentation of $Q$. Let

$$
X\xrightarrow fY=\operatorname{Proj}R
\xrightarrow\nu C=\operatorname{Proj}T,
\qquad H=f^*A.
\tag{3}
$$

Suppose the nonnormal locus of $C$ has a surface component. The preceding incidence theorem then identifies its reduced support as one rational normal scroll

$$
Z=S(d_1,d_2),\qquad
t=d_1+d_2=\deg Z\le r-2,
\tag{4}
$$

with $d_i\ge0$. The full incidence is the ruled surface $\mathbf P(\mathcal O(d_1)\oplus\mathcal O(d_2))$, mapping by its complete tautological system to $Z$.

Atomicity also gives the lower bound

$$
\boxed{r-3\le t\le r-2.}
\tag{5}
$$

Indeed, $Z$ spans $\mathbf P^{t+1}$, and its $r-t-2$ vanishing ambient linear forms pull back to sections of $H-E$ for any source prime dominating $Z$. At most one is allowed. In the range (1), $r\ge122$, so $t>3$.

**Theorem A.** Suppose $Z$ is smooth, equivalently $d_1,d_2>0$. Assume either that $H$ is ample, or that $f$ is small and $Y$ has isolated terminal Gorenstein singularities. Then the smooth flop class of $X$ contains an actual genus-one fibration onto a normal projective surface.

More precisely, there is a smooth projective flop model $X^+$ and an effective integral nef Cartier divisor $D^+$ on it such that

$$
\boxed{
(D^+)^3=0,\qquad
(D^+)^2H^+=2(t-3)>0,\qquad
(H^+)^2D^+=2t<V.
}
\tag{6}
$$

The divisor is semiample. Thus this surface-defect sector belongs to the inherited fibred bounded class and cannot occur in the remaining nonfibred class. The construction does not contract its components independently and then assume compatibility; it produces one nef divisor on an actual smooth source model.

**Theorem B.** If $H$ is ample, the cone case $Z=S(0,t)$ is impossible in (1). Consequently, at arbitrary Picard rank, a two-generator defect for an ample minimum has no divisorial support in the nonfibred residual class.

The small-model hypothesis in Theorem A is available whenever $7c<2V-24$. In particular it holds in the high-volume residual range specified by [nef-model-hodge-transfer.md](nef-model-hodge-transfer.md#result), outside its already bounded alternative.

The scheme defined by the full conductor is kept distinct from the inverse-image divisor cycle of the reduced support. They are identified below only in the smooth-scroll case, where cyclicity proves that identification. The cone proof uses the divisor cycle and reflexive extension instead.

## The full conductor over a smooth scroll

Let $L=\mathcal O_Z(1)$ be the scroll hyperplane class and let $F$ denote the divisor class of a ruling fibre. The first projection of the incidence is an isomorphism onto a smooth scroll. Therefore, at every point of $Z$, the fibre of $\widetilde Q$ has dimension one.

Locally a cyclic coherent module has the form $\mathcal O/I$, up to choosing a generator, and its projectivization is exactly $\operatorname{Spec}(\mathcal O/I)$. Since the incidence here is the reduced smooth $Z$, this proves that the annihilator of $\widetilde Q$ is its reduced ideal. There is no hidden thick conductor at such a point. The tautological quotient on the incidence is the pullback of $\mathcal O_{\mathbf P^1}(1)$ from its parameter line, so

$$
\boxed{
\widetilde Q\simeq i_*\mathcal O_Z(F-2L),
\qquad \operatorname{Ann}_{\mathcal O_C}(\widetilde Q)=\mathcal I_Z,
}
\tag{7}
$$

where $i:Z\hookrightarrow C$.

The annihilator is the conductor of the finite normalization: it is an ideal of both $\mathcal O_C$ and $\nu_*\mathcal O_Y$. Hence its inverse image

$$
D_Y=\operatorname{Spec}_Z\bigl((\nu_*\mathcal O_Y)/\mathcal I_Z\bigr)
\subset Y
\tag{8}
$$

fits into

$$
0\longrightarrow\mathcal O_Z\longrightarrow\pi_*\mathcal O_{D_Y}
\longrightarrow\mathcal O_Z(F-2L)\longrightarrow0.
\tag{9}
$$

The quotient in (9) is a line bundle. Thus $\pi:D_Y\to Z$ is finite flat of degree two, and normalized trace splits its algebra as

$$
\boxed{
\pi_*\mathcal O_{D_Y}
\simeq\mathcal O_Z\oplus\mathcal O_Z(F-2L).
}
\tag{10}
$$

Its multiplication is given by a section of $\mathcal O_Z(4L-2F)$. No reducedness or smoothness of that section, or of $D_Y$, is assumed. In particular, the argument permits split and nonreduced double-cover schemes.

Set $M=2L-F$. A flat double cover of a smooth surface with trace-free module $M^{-1}$ is Gorenstein, and finite duality gives

$$
\omega_{D_Y}\simeq\pi^*(\omega_Z\otimes M).
\tag{11}
$$

For the scroll,

$$
K_Z=-2L+(t-2)F,
\qquad L^2=t,\quad LF=1,\quad F^2=0.
$$

Consequently

$$
\boxed{\omega_{D_Y}\simeq\pi^*\mathcal O_Z((t-3)F).}
\tag{12}
$$

This is an equality of actual dualizing line bundles on the full inverse conductor scheme, not an adjunction formula assigned to its reduction.

## The ample source already has the nef divisor

If $H$ is ample, then $Y=X$ is smooth. The scheme $D_Y$ is Cohen–Macaulay of pure codimension one, since it is finite flat over $Z$. A codimension-one Cohen–Macaulay subscheme of a smooth variety is an effective Cartier divisor: locally its quotient has projective dimension one, making its rank-one ideal free. Write this Cartier divisor as $D$.

Adjunction and $K_X\simeq\mathcal O_X$ identify

$$
\mathcal O_D(D)\simeq\omega_D
\simeq\pi^*\mathcal O_Z((t-3)F).
\tag{13}
$$

The right side is nef because $t>3$. Every curve contained in $D$ therefore has nonnegative intersection with $D$. A curve not contained in $D$ also has nonnegative intersection because $D$ is effective Cartier. Thus $D$ is nef on $X$.

Intersection on the degree-two cover gives

$$
D^3=2(t-3)^2F^2=0,
\qquad D^2H=2(t-3)FL=2(t-3),
\qquad H^2D=2L^2=2t.
\tag{14}
$$

These formulas remain valid for a nonreduced or reducible $D$. In particular, no assertion about a reduced component's normal bundle is substituted for (13).

Choose a sufficiently small positive rational $\epsilon$ such that $(X,\epsilon D)$ is klt. Threefold log abundance, applied to the nef adjoint $K_X+\epsilon D$, makes a positive multiple of $D$ generated. Its numerical dimension is two by (14), so its connected-fibre morphism has two-dimensional base. The smooth generic fibre has trivial canonical bundle, hence is a genus-one curve. This proves Theorem A in the ample case.

## Cartierization on the small ample model

Now suppose $f:X\to Y$ is small and $Y$ is terminal Gorenstein with isolated singularities. The divisor scheme $D_Y$ in (8) is still Gorenstein by (10)–(12), but it need not be Cartier on $Y$. The following construction resolves exactly that issue.

Let $\mathcal I_D$ be its ideal on $Y$. Since $D_Y$ is Cohen–Macaulay of codimension one in the Gorenstein threefold, $\mathcal I_D$ is a maximal Cohen–Macaulay rank-one ideal. It is reflexive, and the ideal is determined by the effective Weil divisor cycle of $D_Y$. Define the intrinsic fractional ideal

$$
\mathcal M=\mathcal H\!om_Y(\mathcal I_D,\mathcal O_Y)
=\mathcal O_Y(D_Y).
\tag{15}
$$

It has the canonical section $1$. Form the projective modification

$$
\gamma:Y_D=\operatorname{Proj}_Y\operatorname{Rees}(\mathcal M)
\longrightarrow Y,
\tag{16}
$$

where the Rees algebra is the symmetric algebra modulo $\mathcal O_Y$-torsion, viewed inside the rational function field with a grading variable. This definition glues globally and does not assume that $D_Y$ descends as a Cartier divisor.

### The local matrix calculation

At a singular point, take a local hypersurface chart $Y=(f=0)$ in a smooth four-dimensional germ $W$. Such charts may be taken analytically or after completion; they only verify the intrinsic construction (16).

The Gorenstein surface $D_Y\subset W$ has codimension two and is a complete intersection. Indeed, its length-two minimal free resolution over the regular local ring has final rank one by Gorenstein duality, and the alternating rank equality forces its ideal to have two generators. Write

$$
D_Y=(a,b),\qquad f=ac+bd.
\tag{17}
$$

The two syzygies of $(a,b)$ in $\mathcal O_Y$ show that

$$
\mathcal M=\langle1,d/a\rangle
\quad\text{locally as a fractional ideal}.
\tag{18}
$$

Using homogeneous coordinates $[u:v]$ for these generators, (16) has the equations

$$
\boxed{av=du,\qquad bv=-cu}
\quad\text{in }W\times\mathbf P^1.
\tag{19}
$$

Away from $a=b=c=d=0$, the fibre is one point. The common zero set is contained in $\operatorname{Sing}Y$, since every first derivative of $ac+bd$ vanishes there. It is therefore finite, and the remaining fibres are $\mathbf P^1$'s.

The incidence (19) is a pure three-dimensional complete intersection. It is generically reduced and Cohen–Macaulay, with no vertical component of dimension three. Its exceptional locus has dimension at most one, and it is regular in codimension one. It is consequently reduced and normal. Thus it equals the Rees modification, rather than a larger symmetric-algebra component. The map $\gamma$ is small.

Adjunction for the two equations of bidegree one in the $\mathbf P^1$ factor cancels its canonical twist $\mathcal O(-2)$. Hence $Y_D$ is Gorenstein and $K_{Y_D}=\gamma^*K_Y$. Terminality follows from the same equality of discrepancies and the smallness of $\gamma$.

The canonical section $1$ in (18) is the coordinate $u$. Its zero scheme has $u=0$, hence $v\ne0$ and $a=b=0$. Therefore it cuts an effective Cartier divisor

$$
\boxed{D'\subset Y_D,\qquad D'\simeq D_Y,\qquad
\mathcal O_{Y_D}(D')=\mathcal O_{Y_D}(1).}
\tag{20}
$$

This isomorphism is scheme-theoretic and allows multiplicities in $D_Y$. The line bundle in (20) is $\gamma$-ample. It is produced by the modification; it was not assumed to descend through the original terminal points.

### Nefness and a smooth flop model

Adjunction on the Gorenstein $Y_D$, using the Cartier divisor in (20), gives

$$
\mathcal O_{D'}(D')=\omega_{D'}
\simeq\pi^*\mathcal O_Z((t-3)F).
\tag{21}
$$

As in the ample proof, effectivity handles curves outside $D'$ and (21) handles curves in it. Thus $D'$ is globally nef. Its intersection numbers with $\gamma^*A$ are those in (14).

Let $D_X$ be the strict transform of the divisor cycle of $D_Y$ on the original smooth $X$. Run a $D_X$-directed program over $Y$. No divisorial contraction can occur over $Y$, because $X\to Y$ is small; every step is an $H$-trivial flop. Effective divisor flops terminate and preserve smoothness here by [Kollár, *Flops*, Theorems 2.4 and 3.5](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/flops.pdf).

On the resulting smooth $X^+$, the transform $D^+$ is nef over $Y$ and relatively semiample. Relative basepoint freeness applies since the base map is birational and hence the divisor is relatively big. The relative section algebra is

$$
\bigoplus_{m\ge0}f^+_*\mathcal O_{X^+}(mD^+)
=\bigoplus_{m\ge0}\mathcal O_Y(mD_Y).
\tag{22}
$$

The equality follows from smallness: on both normal models the sheaf is the reflexive extension of the same divisorial sheaf over the common codimension-one open set. The same algebra has ample model $Y_D$, because $D'$ is $\gamma$-ample. Thus there is an actual morphism

$$
p:X^+\longrightarrow Y_D,
\qquad D^+=p^*D'.
\tag{23}
$$

The integral equality in (23) also follows from equality of the divisor cycles in codimension one and the absence of exceptional divisors. It gives global nefness and all of (6) on the smooth model. The log-abundance argument then produces its genus-one fibration. This proves the small-model part of Theorem A.

No individual contraction of a component of $D_X$ is used in this construction. In particular, a non-Cartier doubled cycle is not silently treated as a line bundle on $Y$: if (20) had a nontrivial exceptional $\mathbf P^1$, its $D'$-degree would be one, whereas the pullback of a doubled integral divisor to smooth $X^+$ would have even degree on the strict transform of that curve. Such a doubled case must already be Cartier at that point.

## Cone support on the ample source

Assume now that $H$ is ample and $Z=S(0,t)$ is a cone. Let $v$ be its vertex. Away from $v$, the incidence is an isomorphism, so the proof of (7) gives the trace-free line bundle $\mathcal O_Z(F-2L)$ on that punctured surface. At the vertex, the defect need not be cyclic; no equality with the reduced conductor ideal is asserted there.

Let $D$ be the effective divisor cycle on smooth $X$ defined by the inverse image of the reduced $Z$. It is Cartier. Its ideal contains the extended ideal of $Z$, so the associated Cartier scheme maps finitely to $Z$. Away from $v$ it is the double cover already described, and it has generic degree two.

The module $\pi_*\mathcal O_D$ is Cohen–Macaulay on the normal surface $Z$: a system of parameters on $Z$ is also one on the finite Cartier surface $D$. It is therefore reflexive. Normalized trace splits it as a rank-one trivial summand and a rank-one reflexive summand. The latter is determined by its restriction away from $v$, namely $\mathcal O_Z(F-2L)$.

Complete at the vertex. Its local ring and semi-invariant modules are

$$
\mathscr R=\mathbf C[[z_0,z_1]]^{\mu_t},\qquad
M_j=\{q:q(\zeta z_0,\zeta z_1)=\zeta^j q(z_0,z_1)\},
\tag{24}
$$

with the scalar $\mu_t$ action. The Cartier hyperplane class has trivial local class, while the ruling sheaf corresponds to $M_1$. Thus

$$
\boxed{B:=\pi_*\mathcal O_D\simeq\mathscr R\oplus M_1
\quad\text{as a completed }\mathscr R\text{-module}.}
\tag{25}
$$

This conclusion uses the Cartier divisor cycle and reflexive extension, not an unproved description of the full conductor at $v$.

For $0\le j<t$, the module $M_j$ has $j+1$ minimal generators: its monomials of total degree $j$. All higher semi-invariant monomials are products of these with invariant monomials. In particular, $\mu_{\mathscr R}(B)=3$.

The canonical module of $\mathscr R$ is $M_{t-2}$, since $dz_0\wedge dz_1$ has character two. Finite canonical duality, valid for the Cohen–Macaulay finite algebra $B$, gives for $t\ge3$

$$
\omega_B\simeq\operatorname{Hom}_{\mathscr R}(B,\omega_{\mathscr R})
\simeq M_{t-2}\oplus M_{t-3},
\qquad
\mu_{\mathscr R}(\omega_B)=2t-3.
\tag{26}
$$

But $D$ is Cartier in smooth $X$, hence Gorenstein. Over the resulting complete semilocal algebra, its invertible canonical module is free of rank one. Thus $\omega_B\simeq B$, and (25)–(26) force

$$
3=2t-3,\qquad t=3.
\tag{27}
$$

The cases $t=1,2$ do not affect the conclusion. Equation (5) has $t\ge119$ in the actual range, so cone support is impossible. This proves Theorem B. The same local argument excludes a cone whenever all points of its inverse vertex are regular on the ample model.

## Remaining singular vertex

For a cone whose vertex meets singularities of the small ample model, the strict-transform cycle is Cartier on smooth $X$, but its image on $Y$ need not be a Gorenstein Cartier surface. The curve exceptional over the vertex can change both this surface and its normal bundle. Neither the reflexive module $\mathscr R\oplus M_1$ nor the projectivized incidence alone supplies the missing Gorenstein scheme structure there.

Consequently the local complete-intersection presentation (17), which is the mechanism behind the small Cartierization, is not established in this remaining cone case. Nor can the ample-source generator count be transferred through the exceptional curves by simply identifying the two divisor schemes. A further model operation would have to control this local non-Cartier surface data.

The result therefore completes the smooth-scroll surface sector on the small model and the entire divisorial two-generator sector when $H$ is ample. It leaves that singular cone vertex, higher generator counts, and actual curve, point, or vertex defects open. The [one-generator line persistence result](quadratic-field-selector.md) continues to exclude naive deformation to a quadratically normal source in its stated sector. No new formal apolar family, uniform defect-count bound, or unrestricted Hodge estimate is supplied here.
