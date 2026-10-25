# Canonical surface extension jet dichotomy

Date: 2026-10-25. Status: new algebraic deductions from the actual canonical-section ring, pending separate mathematical review. The actual surface extension is nontrivial by order twelve. More sharply, vanishing of its first Kodaira–Spencer class produces a nonzero degree-minus-two tangent class of the threefold ring, whose primary obstruction is annihilated by the defining section. Neither quadratic-constant freeness nor unobstructedness follows automatically.

The complementary [finite-window calculation](canonical-section-first-jet-and-finite-window.md) improves the first nontrivial order to at most eight from the quartic presentation, and to at most six in the actual Chern-ceiling branch. The twelve-step argument retained here is sufficient for nontriviality; the additional result specific to this note is primary annihilation by $s$.

## Result

Use the actual minimum-selector setting of the [all-Chern canonical-section theorem](all-chern-canonical-section-normality.md) and the [quartic ring interface](low-chern-quartic-ring-interface.md). Thus $X$ is a smooth strict Calabi–Yau threefold in the nonfibred branch, $H$ is its original integral nef-big selector, and $H^3\ge730$. Put

\[
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad
s\in R_1\text{ general},\qquad A=R/(s).
\tag{1}
\]

The accepted restriction isomorphism identifies $A$ with the full canonical ring of the general Du Val section. The ample models $Y=\operatorname{Proj}R$ and $\Sigma=\operatorname{Proj}A$ have canonical singularities and Du Val singularities, respectively, and $\mathcal O_\Sigma(1)=K_\Sigma$ is ample Cartier. The rings are normal Cohen–Macaulay Gorenstein, with

\[
\omega_R\simeq R,\qquad \omega_A\simeq A(1).
\tag{2}
\]

Write $T_B^i=\operatorname{Ext}_B^i(L_{B/\mathbf C},B)$, with subscripts denoting internal graded degree, and let

\[
\xi_s\in (T_A^1)_{-1}
\tag{3}
\]

be the class of the actual first thickening $R/(s^2)$ over $\mathbf C[s]/(s^2)$. Then:

* The actual graded $\mathbf C[s]$-algebra $R$ is not $A[s]$. After successively trivializing any preceding extension jet, a nonzero class in $(T_A^1)_{-m}$ occurs for some $1\le m\le12$.
* If $\xi_s=0$, there exists a nonzero class $\eta\in(T_R^1)_{-2}$ with $s\eta=0$.
* For this class, its primary obstruction satisfies $sP(\eta)=0$ in $(T_R^2)_{-3}$, where $P(\eta)\in(T_R^2)_{-4}$. This does not assert $P(\eta)=0$.
* The quadratic constant of $\eta$ is explicitly computable. It vanishes precisely when a covector determined by the chosen splitting is a common radical vector of all quadratic relations, as described below.

In particular, either the actual surface has a nonzero first extension class, or the actual threefold ring has a nonzero quadratic tangent class with the stated annihilator. No Picard-rank-one, cotangent-stability, very-ampleness, or quadratic-generation hypothesis is added.

## The polynomial extension is impossible

The nonzero element $s$ is regular, so $R$ is flat over $\mathbf C[s]$. Suppose it were isomorphic to $A[s]$ as a graded algebra with its specified parameter. The chart $s\ne0$ of $\operatorname{Proj}A[s]$ would be the affine cone $\operatorname{Spec}A$ over $(\Sigma,K_\Sigma)$.

The zero section $E\simeq\Sigma$ in $\operatorname{Tot}(K_\Sigma^{-1})$ gives a divisorial valuation over the cone vertex. Its normal bundle is $K_\Sigma^{-1}$, whereas adjunction gives

\[
K_{\operatorname{Tot}(K_\Sigma^{-1})}|_E\simeq2K_\Sigma.
\tag{4}
\]

The cone is Gorenstein. Restricting the discrepancy identity to $E$ therefore gives $2K_\Sigma\sim-a_EK_\Sigma$, so $a_E=-2$. This calculation may be made over the smooth locus of $\Sigma$ and then on a resolution; Du Val singularities do not change the discrepancy of the generic point of $E$. The cone is not canonical, contradicting the canonical singularities of the actual ample model $Y$. Thus

\[
\boxed{R\not\simeq A[s].}
\tag{5}
\]

This argument concerns the full section ring and allows a base locus for $|H|$.

## The finite extension jet

The accepted presentation has variable weights at most four and relation weights at most twelve. Take minimal homogeneous algebra generators $s,x_1,\ldots,x_N$ for $R$, and put $P=\mathbf C[x_1,\ldots,x_N]$. Their images $x_i$ minimally generate $A$: a decomposition modulo $s$ would lift to a decomposition in $R$, since its correction is a multiple of $s$ of lower weight. Write

\[
R=P[s]/J,\qquad A=P/I.
\tag{6}
\]

Flatness gives $J/sJ\simeq I$. Choose homogeneous minimal generators $f_i$ of $I$ and homogeneous lifts $F_i\in J$ of the same weights $d_i\le12$. Graded Nakayama gives $J=(F_i)$.

Suppose the extension has already been made trivial modulo $s^m$. Its equations can be written

\[
F_i=f_i+s^m g_i\pmod{s^{m+1}}.
\tag{7}
\]

Flatness makes the assignments $f_i\mapsto g_i\bmod I$ respect the syzygies. They define a degree $-m$ homomorphism $I/I^2\to A$, hence a class in $(T_A^1)_{-m}$. If that class vanishes, a homogeneous change

\[
x_j\longmapsto x_j+s^m h_j(x),\qquad \deg h_j=\deg x_j-m,
\tag{8}
\]

together with a change of the equation generators, removes the coefficient of $s^m$. These are finite polynomial changes: (8) is triangular in the variable weights, and a relation change $F_i\mapsto F_i+s^m\sum_j a_{ij}F_j$ is triangular in the relation weights because $a_{ij}\ne0$ requires $d_j<d_i$. They preserve every total weight $d_i\le12$.

If the successive classes vanished for $m=1,\ldots,12$, all $s$-terms would disappear. Indeed a homogeneous equation of weight at most twelve has no positive power $s^m$ with $m>12$. This would give $R\simeq A[s]$, contradicting (5). Consequently some actual first nontrivial jet has weight $-m$ with $m\le12$.

This is a nonvanishing statement for the surface ring. A higher first jet is not an unramified first-order deformation in weight $-1$. Such a distinction is necessary even for ordinary projective extensions: [Wahl, Example 1.5.1 and Theorem 1.9](https://arxiv.org/pdf/math/0104172) exhibits a nonconical extension with zero first Kodaira–Spencer map and requires an additional normal-bundle vanishing to recover the extension from its first map. That vanishing is not supplied by the weighted presentation here.

## The Bockstein class

Suppose $\xi_s=0$. Cotangent transitivity for $R\to A=R/(s)$ gives a homogeneous derivation

\[
\delta:R\longrightarrow A,\qquad \deg\delta=-1,\qquad\delta(s)=1.
\tag{9}
\]

Explicitly, the relevant sequence is

\[
\operatorname{Der}_{\mathbf C}(R,A)
\longrightarrow\operatorname{Hom}_A((s)/(s^2),A)
\longrightarrow T_A^1,
\tag{10}
\]

and the last arrow sends the functional $s\mapsto1$ to $\xi_s$, up to sign. Applying $\operatorname{RHom}_R(L_{R/\mathbf C},-)$ to

\[
0\longrightarrow R(-1)\xrightarrow{\ s\ }R\longrightarrow A\longrightarrow0
\tag{11}
\]

gives a Bockstein class

\[
\eta=\partial\delta\in(T_R^1)_{-2},\qquad s\eta=0.
\tag{12}
\]

These are the usual cotangent-complex sequences governing derivations, first-order deformation and obstruction; see [Stacks, Section 92.16](https://stacks.math.columbia.edu/tag/08SM).

The class $\eta$ cannot vanish. Otherwise $\delta$ lifts to a degree $-1$ derivation $D:R\to R$. Since $R_0=\mathbf C$, its value on $s$ is exactly $1$. The positive grading makes $D$ locally nilpotent. The finite sum

\[
\rho(a)=\sum_{i\ge0}\frac{(-s)^i}{i!}D^i(a)
\tag{13}
\]

defines a homomorphism onto $\ker D$, with $\rho(a)\equiv a\pmod{s}$; the finite Taylor expansion gives $R=(\ker D)[s]$ and $\ker D\simeq A$. This contradicts (5), proving $\eta\ne0$. No prior vanishing theorem for negative derivations is needed.

## The quadratic constant

Choose the lifts $x_j$ so that $\delta(x_j)=0$; subtracting $s$ times a lift of $\delta(x_j)$ achieves this, by increasing weight. Then the equations can be normalized to

\[
F_i=f_i+s^2g_i(x,s).
\tag{14}
\]

In the conormal presentation, the Bockstein is represented, up to an overall sign, by

\[
F_i\longmapsto\frac{\partial F_i/\partial s}{s}\pmod J.
\tag{15}
\]

In particular a degree-two relation $F_i=f_i+c_i s^2$ contributes the constant $2c_i$. There is no reason in this construction for all these constants to vanish.

The intrinsic quadratic test is as follows. Set $W=R_1$ and let $\lambda=\delta|_W\in W^*$, so $\lambda(s)=1$. Every quadratic relation $q\in I_2(R):=\ker(\operatorname{Sym}^2W\to R_2)$ satisfies

\[
\partial_\lambda q\in\mathbf C s.
\tag{16}
\]

Thus for $W=\mathbf C s\oplus\ker\lambda$, every such relation has the form $q=q_0+c_qs^2$, with no mixed term $sx$. Its quadratic Bockstein constant is $2c_q$. Consequently

\[
\boxed{c_2(\eta)=0
\quad\Longleftrightarrow\quad
\partial_\lambda q=0\text{ for every }q\in I_2(R).}
\tag{17}
\]

Here $c_2$ denotes the quadratic-constant map. A minimal degree-two relation has no linear term in a primitive generator of weight two, and a degree $-2$ coordinate derivation vanishes on $W$. Therefore these constants are well defined on the tangent class. Equation (17) says that $\lambda$ is a common radical vector for all the quadratic forms. The weaker statement (16) only gives a common polar line and does not imply (17).

## A stronger primary annihilator

For completeness, the special construction improves the formal consequence $s^2P(\eta)=0$ to $sP(\eta)=0$. This can be checked directly on multiplication, retaining the commutative deformation problem.

Choose a homogeneous $\mathbf C$-basis of $A$, including $1$, and homogeneous lifts $e_\alpha\in R$ with $\delta(e_\alpha)=0$. Multiplication by $s$ and induction on degree identify

\[
R=\bigoplus_\alpha\mathbf C[s]e_\alpha
\tag{18}
\]

as graded modules. Write its commutative multiplication in this fixed basis as $\mu(s)$. Every structure coefficient is a polynomial in $s$. Applying $\delta$ to products of basis lifts shows that their linear coefficients vanish, so $\mu'(0)=0$. The derivative of coefficients therefore gives a regular symmetric $\mathbf C[s]$-bilinear cochain

\[
\nu=\frac{\mu'(s)}s.
\tag{19}
\]

It represents $\eta$ up to sign: the Hochschild coboundary of the coefficient derivative $\partial_s$ is $-\mu'(s)$, which is exactly the division by $s$ in (11). In particular $\nu$ represents the same absolute tangent class, while also defining a relative deformation that retains $s$.

Let $L_\mu(\tau)$ denote the linearized associator, and put

\[
O(\nu)(a,b,c)=\nu(\nu(a,b),c)-\nu(a,\nu(b,c)).
\tag{20}
\]

Differentiating associativity gives $L_\mu(\mu')=0$, hence $L_\mu(\nu)=0$. Differentiating this last identity and using $\mu'=s\nu$ gives

\[
L_\mu(\nu')+2sO(\nu)=0.
\tag{21}
\]

Both $\nu$ and $\nu'$ are symmetric and vanish when one argument is $1$. Thus (21) is a coboundary identity in the commutative, or Harrison, deformation complex, not merely an associative calculation. In characteristic zero this complex computes the relevant cotangent cohomology; see [Altmann–Sletsjøe, Section 1.1](https://www.math.fu-berlin.de/altmann/PAPER/aq.pdf). The associator in (20) represents the primary obstruction. Its relative class is killed by $s$, and forgetting the fixed parameter gives

\[
\boxed{sP(\eta)=0.}
\tag{22}
\]

Equivalently, over $s\ne0$ a second-order correction is $\nu'/(2s)$, up to the associator sign convention. That expression can have a pole at $s=0$. The identity (21) does not remove the pole and does not show that $P(\eta)$ itself vanishes. Since cotangent obstruction modules can have $s$-torsion, multiplication by $s$ cannot be cancelled in (22).

## Remaining implication

The result supplies an actual source class when the first surface extension class vanishes, and makes both its quadratic constant and a primary annihilator explicit. It does not force the first surface class to vanish, force the common-radical condition (17), or eliminate the primary obstruction. No integration to a canonical Gorenstein Fano extension, Chern-ratio inequality, or uniform Hodge bound is inferred from this dichotomy alone.
