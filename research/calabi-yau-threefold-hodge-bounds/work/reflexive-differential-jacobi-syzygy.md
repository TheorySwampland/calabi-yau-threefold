# A Jacobi syzygy from reflexive differentials

Date: 2026-10-23. Status: new constraint on the actual primary obstruction, pending separate mathematical review. Jacobi and the genuine residue–Serre pairing supply linear syzygies among the primary quadrics. Their source is an explicit degree-three reflexive-differential defect. A nonzero effective syzygy forces a nonzero primary zero at the equation-count equality threshold. Neither nontriviality of this action nor simultaneous cubic and quartic vanishing is established unconditionally.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, $H$ very ample, and

$$
U=\operatorname{Tot}(H^{-1})\setminus X,\qquad
R_k=H^0(X,kH),\qquad V=H^1(X,T_X(-H)).
$$

Write

$$
A_k=H^0(X,\Omega_X^1(kH)),\qquad
B_k=H^1(X,\Omega_X^1(kH)),\qquad
C_2=B_2/(R_1B_1+R_2B_0).
\tag{1}
$$

Use the actual Picard-marked deformation problem. Work on the ordinary-family constant-rank locus where the mixed primary brackets vanish as in [generic-moduli-primary-obstruction.md](generic-moduli-primary-obstruction.md). The Kodaira–Spencer identification of ordinary tangent directions is retained. The actual primary map is

$$
\kappa_2(x)=\tfrac12\beta(x,x),\qquad
\beta:\operatorname{Sym}^2V\longrightarrow C_2^*.
\tag{2}
$$

Define the weighted Gaussian map and its further quotient by

$$
\Psi_{1,2}:R_1\otimes R_2\longrightarrow A_3,
\qquad f\otimes s\longmapsto f\,ds-2s\,df,
$$

$$
\overline D_3=
\frac{A_3}{R_1A_2+R_2A_1+\operatorname{im}\Psi_{1,2}}.
\tag{3}
$$

The formula for $\Psi_{1,2}$ is evaluated in local trivializations of $H$; the derivative terms from a change of trivialization cancel, so it is a global twisted one-form. No projective-normality hypothesis or replacement of $R_2$ by $R_1^2$ is used.

There is an actual bilinear map

$$
\boxed{J:V\otimes\overline D_3\longrightarrow C_2}
\tag{4}
$$

such that

$$
\boxed{\langle\kappa_2(x),J_x\eta\rangle=0
\qquad(x\in V,\ \eta\in\overline D_3).}
\tag{5}
$$

Equivalently, polarization gives the tensor identity

$$
\beta(x,y)(J_z\eta)+\beta(y,z)(J_x\eta)+\beta(z,x)(J_y\eta)=0.
\tag{6}
$$

Thus (5) is a linear-coefficient syzygy among the actual primary quadrics, not an assumed symmetry of an abstract obstruction space.

Let $e$ be the dimension of the span of the values of $\kappa_2$, equivalently the number of independent scalar quadrics in its image. Put $v=\dim V$. If $e=v>0$ and some syzygy (5) remains nonzero after projecting to those $e$ independent equations, then

$$
\boxed{\kappa_2^{-1}(0)\text{ contains a nonzero point}.}
\tag{7}
$$

For $e<v$ the usual height theorem already gives that conclusion. Statement (7) addresses the equality case without requiring a small common radical. It is a primary-zero result; it does not assert that the resulting direction integrates.

## The actual pairing

Fix a nowhere-vanishing three-form $\omega_X$. The punctured cone has the weight-zero four-form

$$
\omega_U=\frac{dt}{t}\wedge\pi^*\omega_X.
\tag{8}
$$

The logarithmic expression is independent of the local fiber coordinate. Fiber residue followed by the trace on $X$ gives the pairing

$$
H^q(U,\Lambda^pT_U)_j\times
H^{3-q}(U,\Lambda^{4-p}T_U)_{-j}
\longrightarrow\mathbf C.
\tag{9}
$$

This is ordinary Serre duality on the proper threefold after the affine pushforward: the weight-zero Atiyah bundle has rank four and trivial determinant, and its exterior powers pair by wedge. In particular, the cohomological degrees in (9) add to three, while the polyvector degrees add to four. The obstruction group $H^2(U,T_U)_{-2}$ pairs with $H^1(U,\Lambda^3T_U)_2$, identified with $B_2$ by contraction with (8). It does not pair with another copy of $H^2(U,T_U)$.

The specific pairing needed below is

$$
H^3(U,T_U)_{-3}\times H^0(U,\Omega_U^1)_3
\longrightarrow\mathbf C.
\tag{10}
$$

A class $x\in V$ has a divergence-free representative in the unmarked vector-field complex. Indeed, $H^1(U,\mathcal O_U)_{-1}=0$, and divergence on a vertical field $f\mathcal E$ of weight $-1$ is $-f$. One first solves the scalar coboundary equation for the divergence and then subtracts the coboundary of the corresponding vertical field. The marked tangent class maps to this same unmarked class, and marked obstruction cohomology injects into unmarked obstruction cohomology.

For such a representative $\alpha$, the Lie-derivative action is adjoint under (9): the integration-by-parts term is the residue trace of a divergence, which is zero on the proper base. This is the actual coadjoint identity used here. It does not postulate a Calabi–Yau-fourfold symmetric obstruction pairing or repeat the failed nonproper BTT injectivity argument.

## Construction of the Jacobi map

For $\eta\in H^0(U,\Omega_U^1)_3$, set

$$
J_x\eta=[\mathcal L_\alpha\eta]\in H^1(U,\Omega_U^1)_2\simeq B_2.
\tag{11}
$$

Changing $\alpha$ by a coboundary changes this expression by a coboundary. Cartan's formula also gives

$$
J_x\eta=[\iota_\alpha d\eta],
\tag{12}
$$

because the omitted exact-differential term comes from a scalar first-cohomology class, and $H^1(U,\mathcal O_U)_2=0$. The identification in (11) follows from the cotangent Atiyah sequence; the connecting map from $R_2$ is zero by the first-jet identity.

Let $\lambda=\tfrac12[x,x]$ be the unmarked image of the primary obstruction. Graded Jacobi gives

$$
[x,\lambda]=0\quad\text{in }H^3(U,T_U)_{-3}.
$$

Pair with $\eta$ using (10), and apply the adjoint identity. It follows that

$$
\langle\lambda,J_x\eta\rangle=0.
\tag{13}
$$

Picard marking and the ordinary-family mixed-bracket vanishing put $\lambda$ in $C_2^*$. Thus only the image of (11) in $C_2$ matters for (13). This will be the map (4).

## Its geometric source

For homogeneous regular functions $a,b$ on the cone, the Leibniz identity reads

$$
\mathcal L_\alpha(a\,db)=\alpha(a)\,db+a\,d(\alpha(b)).
$$

Both $\alpha(a)$ and $\alpha(b)$ have zero scalar first-cohomology class, in every weight. Consequently

$$
J_x(a\,db)=0.
\tag{14}
$$

The raw map therefore factors through the cokernel of ordinary Kähler differentials inside reflexive one-forms on the punctured cone.

Euler contraction makes that quotient explicit in degree three. For $k\ne0$, the map $k^{-1}d:R_k\to H^0(U,\Omega_U^1)_k$ splits contraction with the Euler field. Its kernel consists of horizontal forms, so

$$
H^0(U,\Omega_U^1)_k=dR_k\oplus A_k
\tag{15}
$$

as complex vector spaces. Modulo $dR_3$, the degree-three Kähler forms $f\,ds$ and $s\,df$, with $f\in R_1,s\in R_2$, have horizontal span exactly $\operatorname{im}\Psi_{1,2}$. Thus the full degree-three differential defect is

$$
D_3:=\frac{H^0(U,\Omega_U^1)_3}{\operatorname{im}(\Omega_R^1)_3}
\simeq\operatorname{coker}\Psi_{1,2}.
\tag{16}
$$

There is a further reduction after passing to $C_2$. For $f\in R_1$ and a weight-two global one-form $\eta$, the identity
$\mathcal L_\alpha(f\eta)=\alpha(f)\eta+f\mathcal L_\alpha\eta$ has an exact first term; its second term lies in $R_1B_1$. For $f\in R_2$ and a weight-one form, the same argument puts the image in $R_2B_0$. At weight zero the cotangent cohomology is $B_0/\mathbf Cc_1(H)$; multiplication by $R_2$ is well defined because the polarization class has zero product in positive weight. Hence the map to $C_2$ kills $R_1A_2+R_2A_1$, proving the factorization (3)–(4).

If $R_2=R_1^2$, the identity

$$
\Psi_{1,2}(f,gh)
=g(f\,dh-h\,df)+h(f\,dg-g\,df)
$$

places the Gaussian image in $R_1A_2$. This simplification is available only under that extra generation assumption. The general construction does not need it.

## Local-cohomology distinction

Let $\mathfrak m$ be the vertex ideal of the full section ring $R$. The local-cohomology comparison sequence gives

$$
D_3=(H^1_{\mathfrak m}(\Omega_R^1))_3.
\tag{17}
$$

For a graded polynomial presentation of $R$, write $M=I/I^2$ for its conormal module, $T=H^0_{\mathfrak m}(M)$ for its vertex torsion, and $K$ for the image of the conormal differential into the free differential module $F$. Because the cone is smooth off its vertex,

$$
0\longrightarrow T\longrightarrow M\longrightarrow K\longrightarrow0,
\qquad
0\longrightarrow K\longrightarrow F\longrightarrow\Omega_R^1\longrightarrow0.
$$

The ring is Cohen–Macaulay of dimension four, so the middle local cohomology of $F$ vanishes. The module $T$ is supported at the vertex. Therefore

$$
\boxed{H^1_{\mathfrak m}(\Omega_R^1)\simeq H^2_{\mathfrak m}(M).}
\tag{18}
$$

In particular, the source of the Jacobi test is a quotient of $(H^2_{\mathfrak m}M)_3$. It is not the degree-three conormal torsion $(H^0_{\mathfrak m}M)_3$.

The section ring is graded Gorenstein with canonical module $R$, because $K_X\simeq\mathcal O_X$. Graded [local duality](https://stacks.math.columbia.edu/tag/0A81) therefore gives

$$
D_3^*\simeq\operatorname{Ext}^3_R(\Omega_R^1,R)_{-3}
\simeq\operatorname{Ext}^2_R(M,R)_{-3},
$$

$$
T_3^*\simeq\operatorname{Ext}^4_R(M,R)_{-3}.
\tag{19}
$$

These are different cohomological degrees. A large conormal-torsion space consequently does not, by this duality alone, force either $D_3\ne0$ or a nonzero Jacobi action. This section uses the full section ring, with a possibly weighted polynomial presentation, whereas [conormal-torsion-degree-bound.md](conormal-torsion-degree-bound.md) uses the homogeneous coordinate ring of the complete embedding without assuming projective normality. Under projective normality the rings agree, and using the same presentation identifies its degree-three conormal torsion with $T_3$ above, not with the Jacobi source $D_3$. Without projective normality these are different rings and conormal modules, and no such identification is made. No identification with ambiguously named higher tangent-cohomology groups is needed for the argument.

## An actual primary-zero criterion

Let $W\subset C_2^*$ be the span of the values of $\kappa_2$, with $e=\dim W$. Choose independent scalar quadrics $q_1,\ldots,q_e$ giving its coordinates. Project $J_x\eta$ to $W^*$, and write its coordinates as linear forms $\ell_1^\eta(x),\ldots,\ell_e^\eta(x)$. Equation (5) is exactly

$$
\sum_{i=1}^e\ell_i^\eta(x)q_i(x)=0.
\tag{20}
$$

Projection is essential: a nonzero map into a redundant target direction is not a syzygy among the actual independent equations.

Suppose $e=v$ and some vector of linear forms in (20) is nonzero. If the only common zero of the $q_i$ were the origin, their ideal in $\mathbf C[V]$ would have height $v$. A polynomial ring is Cohen–Macaulay, so these $v$ quadrics would form a regular sequence. Its first syzygy module is generated by the Koszul syzygies, whose coefficients have degree two. It has no nonzero syzygy with linear coefficients. This contradicts (20), and proves (7).

Differentiating (5) gives another intrinsic formulation:

$$
\langle d\kappa_{2,x}(y),J_x\eta\rangle
+\langle\kappa_2(x),J_y\eta\rangle=0.
$$

On the primary zero locus this becomes

$$
\boxed{\operatorname{im}J_x\subseteq
\ker\bigl((d\kappa_{2,x})^*:C_2\to V^*\bigr).}
\tag{21}
$$

Thus the same geometric action supplies a conormal relation on the actual quadratic zero scheme. Neither (20) nor (21) identifies the tangent space with the obstruction space or forces a small common radical.

## The first surviving higher equation

The actual twisted Bianchi identity also gives

$$
[x,\kappa_3]+\tfrac12l_3(x,x,\kappa_2)=0
$$

in weight minus four. Hence, on $\kappa_2=0$, the cubic annihilates the coadjoint map

$$
J_x^{(4)}:H^0(U,\Omega_U^1)_4\longrightarrow B_3.
$$

At a joint quadratic–cubic zero, the weight-minus-five identity similarly makes $\kappa_4$ annihilate

$$
J_x^{(5)}:H^0(U,\Omega_U^1)_5\longrightarrow B_4.
$$

These maps are again Lie derivatives and vanish on ordinary Kähler forms by (14). They are additional genuine constraints on a first surviving obstruction. No lower rank bound for their images is proved here, so they do not yet supply the missing simultaneous zero or replace the Euler rank criteria.

## Remaining geometric gap

The new issue is the action of the explicit indecomposable differential quotient $\overline D_3$, not the mere presence of a volume form. The known negative-weight BTT noninjectivity calculation in [negative-weight-semiregularity-gap.md](negative-weight-semiregularity-gap.md) is unchanged and is not used to infer unobstructedness.

Neither the Chern-poor inequality, the established higher-negative-tangent vanishing, nor the current ordinary-family hypotheses have been shown to force a nonzero projected map $J:V\otimes\overline D_3\to W^*$. Even nonzero differential cotorsion does not guarantee a nonzero action. In the local-complete-intersection cone subcase, the differential sheaf is reflexive because the singularity is isolated in dimension four, so this particular defect test is vacuous; the standard reflexivity statement is recorded in [Greb–Rollenske, Theorem 2](https://arxiv.org/pdf/1012.5940#page=2).

Thus the equality-threshold primary-zero criterion is a new mechanism tied to the actual geometric complex, but its needed nontrivial syzygy is still unforced. A primary zero also leaves the cubic and quartic integration problem. The unrestricted Hodge-sum proposition remains unresolved.
