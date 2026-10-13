# Weighted obstruction criterion and duality limit

Date: 2026-10-14. Status: new criterion, exact duality calculation, and abstract algebraic models; pending review. No geometric realization of the obstructed models is asserted.

## Result

Use the setup of [the negative-direction dimension criterion](negative-direction-dimension-criterion.md): $X$ is a smooth strict complex projective Calabi–Yau threefold, $H$ is very ample, and

$$
V_i=H^1(X,T_X(-iH)),\quad v_i=\dim V_i,\qquad
W_k=H^1(X,\Omega_X^1(kH))^*,\quad b_k=\dim W_k.
$$

The two-weight Kuranishi system has a nonzero solution if

$$
\boxed{v_1+v_2>b_2+b_3+b_4\quad\text{or}\quad v_2>b_4.}
\tag{1}
$$

The second alternative is an additional sufficient condition: it gives an extension with normal bundle $2H$. Together, the two alternatives are sharp for arbitrary polynomial systems with these dimensions and the permitted monomial weights. Sharpness here is algebraic; it does not establish that a Calabi–Yau cone realizes an obstructed system.

Serre duality does not turn the negative tangent and obstruction spaces into a cyclic self-dual complex. The exact finite-weight duality pairs vector-field cohomology in weight $j$ with one-form cohomology in weight $-j$. Even abstract degree-four cyclicity with a weight-zero nondegenerate pairing permits an isolated Maurer–Cartan origin.

## Weight criterion

Write $x\in V_1$, $y\in V_2$, assigning polynomial weights one and two. The possible monomials are

$$
\begin{array}{c|c}
\text{Target}&\text{Monomial type}\\\hline
W_2&x^2\\
W_3&x^3,xy\\
W_4&x^4,x^2y,y^2.
\end{array}
$$

On $x=0$, only $\kappa_4(0,y)$ survives. It consists of at most $b_4$ homogeneous quadratic equations in $v_2$ variables. If $v_2>b_4$, the same height argument as in the existing dimension criterion gives a nonzero solution $\eta_2$, with projective solution locus of dimension at least $v_2-b_4-1$. The even-weight descent and algebraization already proved there yield the canonical Gorenstein Fano extension with normal bundle $2H$.

To prove sharpness from dimensions and weights alone, suppose both inequalities in (1) fail. Reserve $v_2$ target coordinates in $W_4$ for the equations $y_j^2=0$. There remain at least $v_1$ coordinates in $W_2\oplus W_3\oplus W_4$. Assign a different remaining coordinate to each $x_i$, using $x_i^2$, $x_i^3$, or $x_i^4$ according to its target weight. Set every other component to zero. The common zero is only the origin.

These systems also satisfy all abstract $L_\infty$ identities. Put $V_1\oplus V_2$ in cohomological degree one, $W_2\oplus W_3\oplus W_4$ in degree two, and set $l_1=0$. Polarize each ordinary degree-$n$ part of the polynomial map to define $l_n$ on degree-one inputs, normalized so that its Maurer–Cartan contribution is $l_n(z,\ldots,z)/n!$. Set every bracket having a degree-two input to zero. Every nested bracket then vanishes, proving all identities. The degree of $l_n$ is $2-n$, and its fiber weight is zero. Thus neither the abstract identities nor the obstruction cutoff improve (1) for unrestricted models.

## Rank-one consequence

Suppose additionally that $H$ is primitive and $\rho(X)=1$, and put

$$
d=H^3,\quad c=c_2(X)H,\quad h=h^{2,1}(X),\quad
a_k=h^0(X,\Omega_X^1(kH)),\quad s=a_1,\quad
r=h^0(X,H)=\frac{2d+c}{12}.
$$

The [rank-one extension bound](rank-one-ample-extension-degree.md) excludes a canonical extension with normal bundle $2H$ when $d>128$. Consequently

$$
\boxed{d>128\quad\Longrightarrow\quad v_2\le b_4.}
\tag{2}
$$

The previously established index-specific argument gives $v_4=0$ already for $d\ge30$. Riemann–Roch, as recorded in the existing dimension criterion, gives $b_4=a_4-32d+3c+1-h$, so

$$
\boxed{h+v_2\le a_4-32d+3c+1\qquad(d>128).}
\tag{3}
$$

Using the unconditional [section estimate](negative-weight-section-count.md), $a_4\le4s+6r+30d-5$, yields

$$
\boxed{h+v_2\le4s-d+\frac72c-4.}
\tag{4}
$$

This does not bound $d$ or give an absolute Hodge bound. Any stronger surface-section estimate requiring maximal variation must retain that extra hypothesis; it is not used in (4).

## Exact duality

Let $\pi:U=\operatorname{Tot}(H^{-1})\setminus X\to X$, with $(\pi_*\mathcal O_U)_j=H^j$. Put

$$
\mathcal A=(\pi_*T_U)_0,\qquad
\mathcal B=(\pi_*\Omega_U^1)_0.
$$

Local evaluation of invariant vector fields and invariant one-forms identifies $\mathcal B=\mathcal A^*$. Multiplication by a local fiber monomial gives

$$
(\pi_*T_U)_j=\mathcal A\otimes H^j,\qquad
(\pi_*\Omega_U^1)_j=\mathcal A^*\otimes H^j.
$$

Apply proper Serre duality on the threefold $X$ to these rank-four bundles. Its evaluation-and-trace form is [Stacks Project, Remark 48.27.6](https://stacks.math.columbia.edu/tag/0FW0). Since $\pi$ is affine and $K_X\simeq\mathcal O_X$, this gives a perfect pairing

$$
\boxed{H^q(U,T_U)_j\ \otimes\ H^{3-q}(U,\Omega_U^1)_{-j}\longrightarrow\mathbf C.}
\tag{5}
$$

Equivalently, contract vector fields with the weight-zero volume form $\omega_U=(dt/t)\wedge\pi^*\omega_X$, wedge with a one-form, and use the weight-zero relative residue followed by the trace on $X$:

$$
H^3(U,\Omega_U^4)_0\simeq H^3(X,K_X)\longrightarrow\mathbf C.
$$

The cohomological degrees in (5) add to three because it is duality on the proper base. It is not ordinary proper fourfold duality on $U$: indeed $H^4(U,K_U)=0$ by affineness over a threefold.

For $k>0$, the established jet-sequence calculation in [the semiregularity-gap note](negative-weight-semiregularity-gap.md), together with positive Kodaira vanishing, identifies

$$
H^1(U,\Omega_U^1)_k\simeq H^1(X,\Omega_X^1(kH)),\qquad
H^2(U,\Omega_U^1)_k\simeq H^2(X,\Omega_X^1(kH)).
$$

Thus (5) recovers $H^2(U,T_U)_{-k}^*\simeq H^1(X,\Omega_X^1(kH))$. Its partner is a positive-weight one-form group, not a negative-weight tangent group. Any invariant scalar pairing vanishes on two strictly negative weight spaces.

There is also a direct obstruction to imposing degree-three or degree-four cyclic self-duality on the full vector-field cohomology. Since $T_X\simeq\Omega_X^2$, positive Kodaira–Akizuki–Nakano vanishing gives $H^q(X,T_X(kH))=0$ for $q=2,3$ and $k>0$; see [Akizuki–Nakano, Theorem 1, p. 269](https://www.jstage.jst.go.jp/article/pjab1945/30/4/30_4_266/_pdf/-char/ja#page=4). The Atiyah extension and positive Kodaira vanishing therefore give

$$
H^2(U,T_U)_k=H^3(U,T_U)_k=0\qquad(k>0).
\tag{6}
$$

A nondegenerate degree-three weight-zero pairing would pair $H^1_{-k}$ with the zero group $H^2_k$. A degree-four one would pair $H^1_{-k}$ with $H^3_k$, and $H^2_{-k}$ with $H^2_k$. Such structures are consequently incompatible with the corresponding nonzero negative groups. The Calabi–Yau pairing for derived endomorphisms of sheaves should not be transferred to the vector-field deformation complex.

## Cyclic model

Here is an explicit abstract degree-four cyclic DGLA that nevertheless has isolated Maurer–Cartan origin. The convention is a graded symmetric nondegenerate pairing supported in cohomological degrees adding to four, satisfying $\langle[a,b],c\rangle=\langle a,[b,c]\rangle$; compare [Bandiera–Manetti–Meazzini, Definition 3.1](https://arxiv.org/pdf/1907.10690#page=6).

Set $d=0$ and specify bases by degree and fiber weight:

| Degree | Basis, with weight in parentheses |
| --- | --- |
| 1 | $e(-1),f(-2)$ |
| 2 | $u(-2),w(-4),U(+2),W(+4)$ |
| 3 | $E(+1),F(+2)$ |

The nonzero brackets, extended by graded antisymmetry, are

$$
[e,e]=2u,\quad[f,f]=2w,\quad[e,U]=2E,\quad[f,W]=2F.
$$

Pair $u,U$ and $w,W$ symmetrically with value one, and set

$$
\langle e,E\rangle=\langle f,F\rangle=1,\qquad
\langle E,e\rangle=\langle F,f\rangle=-1.
$$

All other pairings vanish. The pairing is nondegenerate and weight zero. All bracket outputs are central, so Jacobi is automatic. Cyclic invariance reduces to the triples $(e,e,U)$ and $(f,f,W)$ and their permutations; for example both sides for $(e,e,U)$ equal two, while for $(e,U,e)$ both equal minus two.

The Maurer–Cartan equation is simply

$$
x^2u+y^2w=0.
$$

It has only the origin as a reduced solution, although its Artin scheme is nonreduced. In particular, the image lies in an isotropic obstruction subspace and satisfies $\langle\kappa,\kappa\rangle=0$ identically; this identity does not produce a nonzero solution. The positive-weight additions in this model contradict (6), so the completion is deliberately not a model of the actual cone's full cohomology.

An arbitrary abelian weight-zero degree-one summand, together with its abelian degree-three dual, preserves cyclicity and supplies unobstructed weight-zero deformations while the negative Maurer–Cartan slice stays isolated. Thus ordinary weight-zero unobstructedness alone supplies no further abstract implication.

## Potential distinction

A degree-three invariant cyclic completion can instead place $U,W$ in degree one and $E,F$ in degree two, with symmetric pairings and the same displayed brackets. Its invariant potential is

$$
P(x,y,a,b)=x^2a+y^2b,
$$

where the vector weights are $(-1,-2,+2,+4)$. The full critical locus contains the positive-weight plane $x=y=0$, but the negative-weight slice $a=b=0$ still has equations $x^2=y^2=0$. Full critical-locus non-isolation therefore does not imply a negative deformation direction.

Even a potential on just the two negative variables can have an isolated critical origin if its character is allowed to be nonzero. With polynomial weights $(1,2)$, take

$$
P=x^5+xy^2,\qquad \nabla P=(5x^4+y^2,2xy).
$$

The two equations have allowed target weights four and three, and only their common origin vanishes. This can be realized by a central minimal cyclic $L_\infty$ algebra with $l_2(f,f)=2u$, $l_2(e,f)=2v$, and $l_4(e,e,e,e)=120u$, where $e,f$ have weights $-1,-2$ and $u,v$ have weights $-4,-3$. Pair $e,u$ and $f,v$ with value one. The pairing has character $-5$, so this example does not assert a weight-zero pairing.

## Scope

The new geometric consequence is (1), especially (2)–(4). The duality calculation and examples explain why Serre duality, abstract cyclicity, and a potential description do not automatically strengthen the negative-direction existence theorem. Further progress must use an additional property of the actual geometric obstruction maps, beyond their weights and abstract $L_\infty$ identities. No obstructed Calabi–Yau cone or counterexample to Hodge boundedness has been constructed here.
