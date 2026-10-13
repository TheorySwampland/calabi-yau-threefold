# Reflexive Euler obstruction on a canonical model

Date: 2026-10-14. Status: a source-supported restriction and a new application to the canonical residual model, pending independent review. The argument applies in numerical dimension two. It does not treat numerical dimension one.

## Result

Let $g:X\to Y$ be a projective crepant birational morphism from a smooth simply connected projective Calabi–Yau threefold to a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$. Let $D$ be a nef rational Cartier divisor on $Y$ satisfying

$$
\nu(D)=2,\qquad c_2(X)g^*D=0.
$$

Assume that no prime divisor $T\subset Y$ has $D|_T\equiv0$. After multiplying $D$ by a positive integer, assume that it is Cartier, and write $L=g^*D$.

Then either $D$ is semiample, or

$$
\boxed{\chi\bigl(Y,\Omega_Y^{[1]}\otimes\mathcal O_Y(mD)\bigr)=0
\quad\text{for every }m\in\mathbf Z.}
\tag{1}
$$

In the latter case,

$$
H^q\bigl(Y,\Omega_Y^{[1]}\otimes\mathcal O_Y(mD)\bigr)=0
\quad(q\ge0,\ |m|\gg0).
\tag{2}
$$

If $Y$ has quotient singularities everywhere, the nonsemiample alternative additionally implies

$$
\boxed{e(Y)=0,\qquad b_3(Y)=2\rho(Y)+2.}
\tag{3}
$$

The Euler characteristic in (3) is the ordinary topological Euler characteristic of the coarse variety. It is not the orbifold Euler characteristic or the stringy Euler characteristic.

Consequently a model satisfying the stated hypotheses, with quotient singularities everywhere and $e(Y)\ne0$, produces a proper fibration of the smooth $X$. Such a model cannot occur in a birational class having no smooth fibred representative.

## Why the existing morphism is a good model

The [canonical Chern-null restriction](canonical-null-restriction.md#automatic-hessian-transport) gives

$$
L|_E\equiv0
$$

for every $g$-exceptional prime $E$. Conversely, if a prime $S\subset X$ is not exceptional and satisfies $L|_S\equiv0$, its image $T=g(S)$ is a prime divisor. The induced proper birational map $S\to T$ has a curve dominating every curve of $T$, so the projection formula gives $D|_T\equiv0$. This contradicts the hypothesis on $Y$.

Thus $g$ contracts exactly the primes orthogonal to $L$. Its target is $\mathbf Q$-factorial and canonical, with trivial canonical bundle, and $L=g^*D$. These are precisely the good-model conditions in [Lazić–Oguiso–Peternell, Definition 8.2](https://arxiv.org/pdf/1601.01273#page=29). No further support MMP or modification is required here.

The numerical condition in that definition is $L\cdot S=0$ as a curve class, equivalently $L|_S\equiv0$; [Liu–Svaldi, the opening of §4](https://arxiv.org/html/2010.12233#S4) states this equivalence explicitly. It is not the weaker scalar condition $L^2S=0$. A prime with $L^2S=0$ but nontrivial restriction therefore does not prevent the morphism above from being a good model.

Semiampleness of $D$ and $L$ is equivalent. Indeed $g_*\mathcal O_X=\mathcal O_Y$ identifies their section spaces, and basepoint-freeness descends along the surjective morphism $g$.

## Exact literature input

[Liu–Svaldi, published Lemma 4.3, proof (ii)–(iii), pp. 1592–1593](https://ems.press/content/serial-article-files/26684?nt=1#page=12) proves (1) and (2) for the descended Cartier divisor on a good model of a nonsemiample nef divisor of numerical dimension two. Their Proposition 4.4 also shows that $D$ restricts amply to a very general member of any very ample linear system on $Y$. This removes the additional positivity assumptions in the earlier Lazić–Oguiso–Peternell Proposition 8.13.

The published numbering differs from the 2020 arXiv text, where the corresponding statements are Lemma 4.2 and Proposition 4.3. The application above uses the published version. The new content here is the identification of the residual canonical model with this good model and the consequence (3).

## Quotient-singularity consequence

For a compact Kähler variety with quotient singularities, ordinary cohomology has a pure Hodge structure, with

$$
H^{p,q}(Y)\simeq H^q(Y,\Omega_Y^{[p]}).
\tag{4}
$$

See [Fu–Menet, Remark 2.7](https://link.springer.com/article/10.1007/s00209-020-02682-7#Sec2), with the orbifold definition in their Definition 2.1. These are the ordinary cohomology groups of the quotient space.

Canonical singularities are rational, so $H^i(Y,\mathcal O_Y)=H^i(X,\mathcal O_X)$. Hence $h^{0,1}(Y)=h^{0,2}(Y)=0$ and $h^{0,3}(Y)=1$. Hodge symmetry and Poincaré duality for the compact orbifold then give

$$
b_1(Y)=b_5(Y)=0,\quad b_2(Y)=b_4(Y)=h^{1,1}(Y),
\quad b_3(Y)=2+2h^{1,2}(Y).
$$

The exponential sequence and $H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0$ identify the free rational degree-two cohomology with divisor classes, so $b_2(Y)=\rho(Y)$. In particular $h^{1,0}(Y)=h^{1,3}(Y)=0$, and (1) at $m=0$ becomes

$$
0=-h^{1,1}(Y)+h^{1,2}(Y).
$$

Substitution into the displayed Betti numbers proves (3). This argument does not require a global finite quotient presentation of $Y$; local quotient singularities suffice.

## Coherent defect on the singular locus

The same identity has a useful form without assuming quotient singularities everywhere. Put

$$
\mathcal R_i=R^ig_*\Omega_X^1\qquad(i=1,2).
$$

The extension theorem identifies $g_*\Omega_X^1$ with $\Omega_Y^{[1]}$. The Leray Euler identity, together with (1) at $m=0$, gives

$$
\boxed{\frac{e(X)}2=\chi(Y,\mathcal R_1)-\chi(Y,\mathcal R_2).}
\tag{5}
$$

Here $\mathcal R_1$ is supported in dimension at most one, while $\mathcal R_2$ has finite support: away from the finitely many points with two-dimensional fibre, the relative fibre dimension is at most one. The possible one-dimensional supports lie in the singular curves already shown to be $D$-null. Twisting these sheaves by $\mathcal O_Y(mD)$ consequently leaves their Euler characteristics unchanged. Equation (5) records coherent information absent from the nonnegative degree-two Chern localization.

No sign is assigned to $\chi(Y,\mathcal R_1)$. The degree, monodromy and finite-support contributions of this sheaf must be controlled before (5) becomes a uniform bound. In particular one cannot replace it by the generic ADE rank multiplied by the Euler characteristic of the normalization of each singular curve without proving the missing extension and correction terms.

## Scope of a flatness shortcut

The equality $\widehat c_2(Y)D=0$ concerns a nonbig boundary class. [Iwai–Jinnouchi–Zhang, Corollary 4.9](https://arxiv.org/html/2607.18699#S4.SS2) requires the classes against which the discriminant is evaluated to be nef and big; its extra slope factor alone may merely be nef. Their Proposition 4.14 permits a nef limit for an inequality, without an equality-to-flatness conclusion. Likewise [Greb–Kebekus–Peternell, Proposition 1.6](https://arxiv.org/html/2006.08769#S1.SS4) tests its projective-flatness criterion against an ample polarization.

For an ample $H$, the perturbation identity

$$
\widehat c_2(Y)(D+\varepsilon H)
=\varepsilon\widehat c_2(Y)H
$$

allows the left side to be positive for every $\varepsilon>0$ despite its zero limit. The absence of $D$-trivial prime divisors does not upgrade the boundary equality to an ample equality.

For a general canonical target, (1) does not by itself identify $\chi(Y,\Omega_Y^{[1]})$ with $-e(Y)/2$. The quotient-singularity hypothesis in (3) is therefore retained. None of (1)–(5) presently gives nonvanishing in the numerical-dimension-one case, or bounds $\rho(Y)$ when (3) holds.
