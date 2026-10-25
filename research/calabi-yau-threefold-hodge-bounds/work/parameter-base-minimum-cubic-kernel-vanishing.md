# Parameter-base cubic kernel vanishing for a minimum selector

Date: 2026-10-25. Status: new deduction from the full-quartic parameter-base theorem and the accepted canonical-image scroll mechanism, pending separate mathematical review. In the actual high-Chern minimum-selector branch, the residual rational-normal-curve alternative is excluded by the existing free-pencil obstruction. Consequently a parameter base has no kernel of the cubic constant map. The final corollary now extends this conclusion to nonparameter bases in the section-atomic smooth-or-cDV scope, using the new socle detector and smaller conductor threshold. This does not assert vanishing of the whole cubic-weight tangent space.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the established nonfibred minimum-selector setting. Let $H$ be its integral nef minimum positive movable-volume selector, and let $f:X\to Y$ be the crepant Cartier ample model. Assume the complete degree-one map is birational and its base on $Y$ is nonempty and finite. Put

$$
V=H^3\ge730,\qquad
c=c_2(X)H\ge2V,\qquad
r=h^0(X,H),\qquad a=r-3.
\tag{1}
$$

Use the accepted consequences of this branch: the Chern ceiling $c\le2V+24$, finite-base multiplicity at most five, and the exclusion of a free genus-three pencil on the minimal resolution of a general canonical surface section. These are the precise minimum-selector inputs in [canonical image and scroll exclusion](primary-canonical-image-scroll-exclusion.md).

Suppose the finite base ideals are parameter ideals, equivalently

$$
M=\operatorname{length}Z_{\mathrm{base}}-\operatorname{length}B=0
\tag{2}
$$

for a general triple of linear parameters. Retain the exact cubic quotient and residual-position hypotheses of [the parameter-base kernel theorem](parameter-base-cubic-kernel-bound.md). Then

$$
\boxed{\ker\!\left[c_3:T_R^1(-3)\to E_3^*\right]=0.}
\tag{3}
$$

The [Cartier cyclotomic obstruction](cartier-cone-cyclotomic-constant-obstruction.md#the-cubic-primary-zero-locus) therefore gives

$$
\boxed{\kappa_2^{-1}(0)=\{0\}\subset T_R^1(-3).}
\tag{4}
$$

Every nonzero cubic-weight tangent in this parameter-base branch is already quadratically obstructed. The tangent group itself may be nonzero, and neither (3) nor (4) is an unrestricted Hodge bound.

## A residual rational normal curve produces the excluded pencil

Let $Y_0\subset\mathbf P^{r-1}$ be the first image of the complete degree-one system. Write $p=r-1$ and

$$
V=3p+u,
\qquad
j=(c-2V)/4=3r-V,
\qquad u=3-j\le3.
\tag{5}
$$

Then $p\ge243$. A general hyperplane section $\Sigma\subset Y_0$ is the complete canonical image of the smooth minimal surface $S$ obtained from the actual Cartier section as in the cited scroll note. It has $q(S)=0$, $p_g(S)=p$, and $K_S^2=V$. A further general hyperplane gives an integral curve $\Delta$, and the next gives the reduced residual section

$$
\Gamma\subset\mathbf P^{r-4}=\mathbf P^{a-1}.
\tag{6}
$$

The complete hyperplane-series argument in that note gives linear normality of $\Sigma$ and $\Delta$. The resulting quadratic restriction maps are isomorphisms:

$$
H^0(\mathcal I_\Sigma(2))
\simeq H^0(\mathcal I_{\Delta}(2))
\simeq H^0(\mathcal I_\Gamma(2)),
\tag{7}
$$

where each ideal on the right is taken in its own hyperplane ambient space. This uses only completeness and $q(S)=0$, and permits a nonfree canonical system and nonnormal first image. We use the accepted lifting statement here, without changing its hypotheses.

Suppose $\Gamma$ lies on a rational normal curve $C_0\subset\mathbf P^{a-1}$. Its degree is $a-1$. The residual degree satisfies $d\ge2a+1$, so a quadratic form vanishing at all $d$ reduced points vanishes identically on $C_0$: its restriction has degree $2a-2<d$. Conversely every quadric through $C_0$ vanishes on $\Gamma$. Since the rational normal curve is scheme-theoretically cut out by its quadratic catalecticant minors,

$$
\boxed{Q(\Gamma)=C_0,}
\tag{8}
$$

where $Q(-)$ denotes the quadric hull.

Equation (7) gives $Q(\Sigma)\cap L=C_0$ for a general codimension-two linear subspace $L$ of the ambient space of $\Sigma$. Thus the integral curve $C_0$ lifts to a three-dimensional irreducible component $W$ of $Q(\Sigma)$, of degree

$$
\deg W=a-1=p-3.
\tag{9}
$$

There is no component of larger dimension, since its general codimension-two section would have dimension at least two in (8). A general reduced section of the relevant threefold component is integral by Bertini and equals $C_0$, which gives the degree equality. The component contains $\Sigma$: otherwise their intersection has dimension at most one and a general codimension-two section misses it, whereas it contains $\Gamma$. This is the same component-lifting argument used in the accepted scroll proof.

The threefold $W\subset\mathbf P^{p-1}$ is nondegenerate. It is linearly normal as well. Restriction of its hyperplane sections to $\Sigma$ is injective, because a hyperplane divisor on $W$ has degree $p-3<\deg\Sigma=d$ and cannot contain $\Sigma$. The ambient $p$ sections already exhaust the hyperplane sections of the linearly normal $\Sigma$.

Its general curve section is the rational normal curve $C_0$, so its arithmetic sectional genus is zero. Apply the genus-zero case of [Ciliberto–Mendes Lopes–Pardini, Proposition 2.4](https://intlpress.com/api/bgcloud-front/resource/pdf/volume/1806605257100652546-1806605257100652546-25b9e0bbe08d360f4ef7dcfc01914f83.pdf), with the precise scope recorded in the accepted scroll note. It makes $W$ a rational normal scroll by planes or the cone over the Veronese surface in $\mathbf P^6$. The ambient dimension $p-1\ge242$ excludes the latter. Thus $W$ is a scroll by planes.

The rest is exactly the previously established quartic and pencil mechanism. Its two relevant bounds are

$$
h_W(4)\ge20p-45,
\qquad
h_\Sigma(4)\le h^0(S,4K_S)=19p+6u+1.
\tag{10}
$$

Since $p>6u+46$, a quartic hypersurface contains $\Sigma$ but not $W$. On a general ruling plane it cuts a nonzero quartic containing the image of a general ruling fiber of the resolved canonical surface. The adjunction and plane-genus inequalities from the accepted argument force that fiber to have image degree four and genus three. The canonical fixed part has zero intersection with it. The blowup and Hodge-index calculation then descends the ruling to a free genus-three pencil on the minimal surface $S$.

That pencil is excluded by the stated minimum-selector input. Therefore

$$
\boxed{\text{the general residual section }\Gamma
\text{ is not contained in a rational normal curve}.}
\tag{11}
$$

This exclusion does not require $M=0$. The parameter-base hypothesis enters the next step, where it makes the quartic support argument detect all actual values.

## Apply the actual parameter-base detector

Let $\beta=\operatorname{length}B\le5$. The size conditions for the parameter-base theorem hold in (1): $a\ge241>\beta$, and the established residual estimate gives $d\ge2a+1$. In the parameter case, the theorem proves that all reduced quartic values are cubic translations whenever the residual section is not on a rational normal curve. Varying the general three-dimensional linear parameter space then forces every actual full-ring quartic tuple to be one translation. The [quartic-only detector](cubic-weight-quartic-detection.md) eliminates every higher value of the difference. Applying (11) therefore proves (3).

The use of varying linear parameters is essential. We do not infer that a class on a single finite section lifts, or that normality by itself identifies values obtained only after quotienting. The entire input to the parameter-base theorem is an actual full-ring conormal map.

Equation (4) now follows from the cubic constant obstruction. It says that this branch has no nonzero integrable cubic-weight direction. It does not turn an obstructed tangent into a zero tangent.

## Relation to the cyclic fixed scheme

Outside the actual minimum-selector exclusion, the exceptional rational-normal-curve branch of the parameter-base theorem may still occur. In that branch the numerical equality is

$$
\delta_2=V-3r+10,
\qquad D:=V-3r+9=\delta_2-1.
\tag{12}
$$

Thus the residue $D$ in [the cubic-extension fixed-scheme theorem](cubic-extension-fixed-scheme.md) equals the number of primitive quadratic generators after the quadratic parameter is removed. That theorem forces a singular cyclic fixed point whenever $\delta_2-1>\beta+1$, if a nonzero cubic-weight direction actually integrates. No smoothness of that cyclic chart follows from the parameter-base argument, so (12) supplies no further contradiction by itself. In the actual high-Chern minimum-selector branch, (11) removes this rational-normal-curve alternative before that fixed-scheme question is needed.

## Nonparameter base in the actual minimum branch

Retain (1), the canonical-image inputs, the exact cubic quotient, and the residual-position setting. Suppose additionally that the complete degree-one system is section-atomic and the finite base has smooth or cDV support, with the established bounds

$$
1\le\beta=\operatorname{length}B\le5,
\qquad 0\le M\le55.
\tag{13}
$$

Then the conclusion (3), and hence (4), holds without the parameter-ideal assumption (2).

Only $M>0$ remains to prove. The [socle-row pure detector](socle-row-pure-relation-detection.md) applies because $a\ge241>M$, $d\ge2a+1$, and (11) excludes the rational-normal-curve case. It gives

$$
\ker c_3=\ker\rho_{\mathrm{pure}},
\tag{14}
$$

where the right side uses all equations in the linear and quadratic algebra generators. Independently, $d>2a$ makes the fourth-degree finite-section space a product of quadratic sections. The same new theorem therefore improves the conductor estimate for $S_0=\mathbf C[R_1,R_2]\subset R$ to

$$
\operatorname{codim}_{R_1}(S_0:R)_1\le3\beta^2\le75.
\tag{15}
$$

Here $r\ge244>3\beta^2+1$, so the conductor contains two independent linear sections. Section atomicity makes their zero divisors distinct prime divisors, hence they have no common divisorial component. The conductor consequently has no height-one support. Normality of $R$ then gives $(R:(S_0:R))=R$, and the relative derivation description in the cited theorem makes $T^1(R/S_0,R)=0$. In weight minus three, this kills the right side of (14), proving (3).

Combining the parameter and nonparameter cases gives the direct conclusion

$$
\boxed{\ker c_3=0,\qquad\kappa_2^{-1}(0)=\{0\}}
\tag{16}
$$

throughout this section-atomic high-Chern minimum finite-base scope with $V\ge730$. No Fano-volume threshold or integration argument is needed for the kernel vanishing. The separate quadratic-weight problem remains: the [new weight-minus-two detector](quadratic-weight-tangent-and-integration-test.md) reduces actual classes to compatible cubic and quartic values, but does not produce a nonzero class satisfying its primary and tertiary equations.
