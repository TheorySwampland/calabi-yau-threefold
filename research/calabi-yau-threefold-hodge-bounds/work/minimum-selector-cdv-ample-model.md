# Compound Du Val singularity of the minimum ample model

Date: 2026-10-23. Status: new structural deduction from the absence of point-contracted divisors and Reid's discrepancy criterion, pending separate mathematical review. The full-ring ample model of an actual minimum selector with at least three sections is locally a hypersurface everywhere. This includes all special points on the singular curves. It supplies the local-complete-intersection hypothesis for deformation arguments, but does not prove that a local smoothing direction globalizes.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be an integral nef and big divisor attaining the minimum positive integral movable volume in its nonfibred birational class. Write

$$
f:X\longrightarrow Y,\qquad H\simeq f^*A,
\qquad r=h^0(X,H)\ge3,
\tag{1}
$$

where $Y$ is the full section-ring model and $A$ is its actual ample Cartier line bundle. Then

$$
\boxed{Y\text{ has only compound Du Val singularities.}}
\tag{2}
$$

In particular, $Y$ is locally a hypersurface and hence a local complete intersection. The result does not require $V=H^3\ge730$, the Chern ceiling, the ADE-rank bound, or the generic period choice. Since $r=(2V+c_2(X)H)/12$ and $c_2(X)H\ge0$, the condition $V\ge13$ already ensures $r\ge3$.

A singular point of $Y$ that is isolated is terminal Gorenstein. A point on a singular curve can be nonterminal; the compound Du Val conclusion allows this and does not bound the type of its general hyperplane section by the generic transverse rank along that curve.

## Every crepant valuation is already visible on the smooth source

The [positive-prime-degree theorem](minimum-selector-positive-prime-degree.md#exceptional-image-and-fibre-dimension) gives

$$
h^0(X,H-E)\le1
\quad\text{for every effective prime divisor }E.
\tag{3}
$$

If $f(E)$ were a point, then $H|_E$ would be trivial and restriction of sections would have rank at most one. Thus $h^0(H-E)\ge r-1\ge2$, contradicting (3). Consequently no $f$-exceptional prime has a point centre. Every fibre has dimension at most one.

The morphism $f$ is crepant and $Y$ is Gorenstein canonical. Let $F$ be a prime divisor over $Y$ with discrepancy zero. If $F$ were exceptional over the smooth $X$, then its discrepancy over $X$ would be strictly positive. Crepancy gives

$$
a(F,Y)=a(F,X),
\tag{4}
$$

so this is impossible. Therefore $F$ occurs as a divisor on $X$. If it is exceptional over $Y$, it is one of the $f$-exceptional primes. By the preceding paragraph its centre on $Y$ is a curve.

It follows that for every closed point $y\in Y$ and every prime divisor $F$ over $Y$ with centre exactly $y$,

$$
\boxed{a(F,Y)>0.}
\tag{5}
$$

Here $a$ denotes discrepancy, rather than log discrepancy. Divisors whose centre is a curve through $y$ are not excluded by (5).

The same argument applies to any projective crepant morphism from a smooth threefold to a normal Gorenstein canonical threefold when no exceptional prime maps to a point. Consequently it also applies to a partial contraction over $Y$ that is exposed after $H$-trivial flops and still has only one-dimensional fibres. The actual minimum is used to establish this geometric hypothesis for the original full-ring model, rather than inside the discrepancy argument.

## Reid's criterion applies at the special point itself

Reid's criterion says that a canonical Gorenstein threefold point is compound Du Val precisely when every exceptional prime divisor centred at that point has positive discrepancy. An explicit formulation, attributed to Reid's *Canonical 3-folds*, is [Prokhorov, *A remark on Fano threefolds with canonical Gorenstein singularities*, Theorem 2.2, p. 3](https://arxiv.org/pdf/math/0312012#page=3). The criterion in that preliminary section is local and has no Fano hypothesis.

Apply it to (5). This proves (2) at every point, including intersections and singular points of the singular curves, ramification points of their component covers, and isolated small-contraction points.

Analytically, a singular germ is therefore of the form

$$
(Y,y)\simeq
\{F(x_1,x_2,x_3,t)=f(x_1,x_2,x_3)+t\,g(x_1,x_2,x_3,t)=0\}
\subset(\mathbf C^4,0),
\tag{6}
$$

where $f=0$ is a Du Val surface germ. Local complete intersection descends from the analytic or completed local ring to the algebraic local ring. The isolated compound Du Val criterion also identifies isolated singular points as terminal Gorenstein.

## Consequence for local deformation theory

On a hypersurface chart $Y=(F=0)\subset M$ with $M$ smooth, the conormal sequence is a length-one locally free resolution

$$
0\longrightarrow \mathcal O_Y(-Y)
\xrightarrow{dF}\Omega_M^1|_Y
\longrightarrow\Omega_Y^1\longrightarrow0.
\tag{7}
$$

The left map is injective because $Y$ is integral and generically smooth in characteristic zero: the gradient is nonzero at the generic point, and its source is locally free of rank one. Thus the cotangent complex is quasi-isomorphic to $\Omega_Y^1$ and has projective dimension at most one. In particular,

$$
\mathcal T_Y^1=\mathcal Ext_Y^1(\Omega_Y^1,\mathcal O_Y),
\qquad
\mathcal Ext_Y^q(\Omega_Y^1,\mathcal O_Y)=0\quad(q\ge2).
\tag{8}
$$

After trivializing the normal line on the chart, the first sheaf is the Jacobian quotient

$$
\mathcal T_Y^1|_{\text{chart}}
\simeq
\mathcal O_Y/
\left(\frac{\partial F}{\partial x_1},
\frac{\partial F}{\partial x_2},
\frac{\partial F}{\partial x_3},
\frac{\partial F}{\partial t}\right).
\tag{9}
$$

It is supported on the singular locus, of dimension at most one; it may have zero-dimensional torsion at special points. The global obstruction groups do not vanish merely because the higher local sheaf Ext groups vanish. The local-to-global spectral sequence still contains

$$
0\longrightarrow H^1(Y,T_Y)
\longrightarrow\operatorname{Ext}^1_Y(\Omega_Y^1,\mathcal O_Y)
\longrightarrow H^0(Y,\mathcal T_Y^1)
\xrightarrow{\delta}H^2(Y,T_Y)
\longrightarrow\operatorname{Ext}^2_Y(\Omega_Y^1,\mathcal O_Y)
\longrightarrow H^1(Y,\mathcal T_Y^1)
\longrightarrow H^3(Y,T_Y).
\tag{10}
$$

Thus local directions must first lie in $\ker\delta$ and then integrate. The new statement makes this hypersurface deformation framework available on the whole actual minimum model; it does not remove either of those global requirements. In particular, no equality between intersection cohomology and the Hodge structure of a smooth deformation is asserted.
