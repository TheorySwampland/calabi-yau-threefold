# A rank-one obstruction to the Chern section surplus

Date: 2026-10-28. Status: an exact cohomological obstruction continuing commit `d178348`, pending separate mathematical review. This is not a new bounded source sector. It identifies why the section-count production in [dynamic-chern-escape.md](dynamic-chern-escape.md) cannot be transferred directly to Picard number one.

## Exact restriction

Let $X$ satisfy the stated smooth strict projective Calabi–Yau threefold hypotheses, with $\rho(X)=1$. Choose an ample line bundle $H$ generating the free numerical divisor lattice. Let $D$ be a line bundle of numerical class $mH$, and let $S$ be an effective Cartier divisor of numerical class $kH$, where

$$
0<m<k.
$$

Torsion twists of both line bundles are allowed. The divisor $S$ need not be smooth or irreducible. Then

$$
\boxed{H^0(X,D)\xrightarrow{\ \simeq\ }H^0(S,D|_S).}
\tag{1}
$$

Indeed, $S-D$ is ample, since ampleness depends only on its positive numerical class. Hence $H^0(X,D-S)=0$. Serre duality, $K_X\simeq\mathcal O_X$, and Kodaira vanishing give

$$
H^1(X,D-S)\simeq H^2(X,S-D)^*=0.
$$

The restriction exact sequence proves (1). The same argument works in arbitrary Picard rank whenever $S-D$ is nef and big, using Kawamata–Viehweg vanishing.

Writing $d=H^3$ and $c=c_2(X)H$, Kodaira vanishing and Riemann–Roch make the common dimension in (1) exactly

$$
h^0(X,D)=h^0(S,D|_S)
=\frac{m^3d}{6}+\frac{mc}{12}.
\tag{2}
$$

This equality includes arbitrarily large numerical volume if such sources occur. No formal lattice realization is used.

## Consequence for the proposed production step

Assume $c_2(X)\not\equiv0$, so $c>0$. In rank one,

$$
c_2(X)(D-S)<0\quad\Longleftrightarrow\quad m<k.
\tag{3}
$$

Thus exactly when subtracting $S$ would produce negative Chern degree, every section of $D$ survives on $S$. There is no surplus

$$
h^0(X,D)>h^0(S,D|_S)
$$

from which to deduce effectivity of $D-S$. This holds for torsion twists and for every effective section $S$, so changing the chosen section or dispensing with smoothness does not repair the obstruction.

The dynamic construction obtains a surplus from numerically different ample orbit sums whose cubic growth exceeds their fixed-surface growth. Picard number one has only one ample numerical direction, and (1) makes that replacement fail exactly, rather than merely leaving an inconclusive estimate. If $c_2\equiv0$, no Chern-negative subtraction arises in (3), and the already bounded identity-contraction sector applies.

On the original rank-one model, every nonzero effective rational boundary has positive ample numerical class. Applying the accepted adjoint results to it consequently starts with an ample adjoint; the zero boundary gives the trivial adjoint. These applications do not change the restriction identity or select a bounded primitive Chern degree.

To obtain a section surplus by this method, one needs genuinely different numerical directions for which the opposite difference $S-D$ is not nef and big, together with quantitative control of the geometry producing them. An extraction, finite cover, or singular transition could change that geometry, but its existence and cost are additional inputs. Alternatively, a direct uniform bound for the primitive degree $d$ or Chern degree $c$ would address the static problem through the existing boundedness reductions. Neither bound follows from the restriction calculation or is proved here.

The accepted adjoint inputs have not produced an absolute rank-one Chern, Euler, or minimum-volume bound in this continuation. The new conclusion is the exact obstruction (1)–(3) to importing the recently established dynamic section-count bridge into that gap.
