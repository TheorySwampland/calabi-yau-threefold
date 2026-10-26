# The exact quartic count for reduced elliptic fixed components

Date: 2026-10-27. Status: new conditional identification for the actual section ring, pending separate mathematical review. When every positive-degree fixed component is a selected genus-one curve of multiplicity one, the number of primitive quartics equals the number of those components. The count is independent of every null-chain length and null multiplicity. The proof permits a non-Gorenstein residual moving curve on the canonical surface model and fills the global restriction kernel by mixed products.

Follow-up: the [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) removes the global restriction kernel for every fixed multiplicity. It recovers this coefficient-one equality from the intrinsic computation and extends the one-per-block quartic count to arbitrary multiplicity when every higher-multiplicity selected block has nontrivial normal character. The explicit mixed-product proof below remains valid in its stated branch.

## Result

Let $X,H$ be the actual nonfibred minimum-selector source with $V=H^3\ge730$, and let $\widetilde S$ be the smooth canonical resolution of a general member of $|H|$. Write

$$
K=K_{\widetilde S},\qquad |K|=|M|+Z,\qquad
R=\bigoplus_{d\ge0}H^0(X,dH),\qquad
q_4=\dim\frac{R_4}{R_1R_3+R_2R_2}.
\tag{1}
$$

Assume that every positive-degree component of $Z$ has one intrinsic canonical section and that its coefficient in $Z$ is one. The [fixed-cycle classification](atomic-fixed-cycle-multiplicity.md) then gives exactly $s$ positive components $E_1,\ldots,E_s$, with

$$
KE_i=p_a(E_i)=1,\qquad E_i^2=-1.
\tag{2}
$$

Their selected blocks are disjoint. Each is an isolated $E_i$ or an $E_i$ attached to the end of one $A_n$ null chain. Other fixed components, if present, form disjoint pure null configurations. No bound or reducedness assumption is imposed on any null coefficient.

Then

$$
\boxed{q_4=h^1(Z,\mathcal O_Z)=KZ=s.}
\tag{3}
$$

More precisely, restriction identifies the actual primitive quartic space with the direct sum of the one-dimensional quadratic multiplication cokernels of the degree-two bundles $2K|_{E_i}$. In particular $s=0$ gives cubic generation. This replaces the moving-defect bound by an exact count in the stated branch. It is not an absolute bound: the number $s$ is not bounded here. A higher positive fixed multiplicity, or a positive fixed component with more than one intrinsic canonical section, is outside the stated hypothesis.

## Contracting the null curve retains the positive curve

Let

$$
\sigma:\widetilde S\longrightarrow Y
\tag{4}
$$

be the canonical surface contraction. It contracts precisely the $K$-null curves, $Y$ has only Du Val singularities, and $K=\sigma^*K_Y$ with $K_Y$ ample Cartier. The canonical rings agree.

Write $F_i=\sigma(E_i)$. The end-chart calculation in the fixed-cycle classification applies to this contraction as well as to the original Du Val resolution: an integral curve meeting an end of an $A_n$ exceptional chain transversely maps isomorphically onto a curve smooth at that contracted point. Thus

$$
E_i\simeq F_i,\qquad
p_a(F_i)=1,\qquad K_YF_i=1.
\tag{5}
$$

The $F_i$ are pairwise disjoint. Two of them cannot acquire an intersection by contraction, since that would require them to meet the same connected null configuration, contradicting the fixed-cycle classification. An intrinsic singularity of $F_i$, if any, lies in the smooth locus of $Y$.

Choose a general canonical divisor on $Y$. It has the decomposition

$$
D=C+F,\qquad F=F_1+\cdots+F_s,
\tag{6}
$$

where $C$ is the image of a general integral moving member. Every component in (6) has multiplicity one. Since $D$ is Cartier on the Cohen–Macaulay surface $Y$, it is Cohen–Macaulay; generic reducedness therefore makes it reduced. It is Gorenstein, with

$$
\omega_D=\mathcal O_D(2K_Y),\qquad p_a(D)=V+1.
\tag{7}
$$

The curve $C$ is integral. It need not be Gorenstein at a Du Val point of $Y$; the argument below retains that possibility.

The curve $D$ is connected. For example, the sequence with $\mathcal O_Y(-K_Y)$ gives $H^0(D,\mathcal O_D)=\mathbf C$, since Serre duality and nef-big vanishing give $H^1(Y,-K_Y)=H^1(Y,2K_Y)^*=0$.

## The attachment has length two on each elliptic component

Let $T=C\cap F$ be the scheme-theoretic intersection. Residual duality inside the reduced Gorenstein curve $D$ gives

$$
\mathcal I_{C/D}\simeq\omega_F\otimes\omega_D^{-1}|_F.
\tag{8}
$$

Every integral Gorenstein genus-one curve has trivial dualizing sheaf. Hence $\omega_F\simeq\mathcal O_F$. The ideal in (8) injects into $\mathcal O_F$: its kernel would be a section supported in dimension zero in a torsion-free sheaf on the reduced curve $F$. Its image is the ideal of $T$ on $F$. Therefore

$$
\mathcal O_F(-T)\simeq\mathcal O_F(-2K_Y),
\qquad \operatorname{length}(T\cap F_i)=2.
\tag{9}
$$

Put

$$
J=\mathcal I_{T/C},\qquad L=\omega_D|_C.
\tag{10}
$$

The other residual duality identity is

$$
\boxed{\omega_C\simeq J\otimes L.}
\tag{11}
$$

Here $J$ is an actual ideal on $C$, possibly noninvertible. The reduced-union sequence

$$
0\longrightarrow\mathcal O_D
\longrightarrow\mathcal O_C\oplus\mathcal O_F
\longrightarrow\mathcal O_T
\longrightarrow0
\tag{12}
$$

and $\chi(\mathcal O_F)=0$ give

$$
p_a(C)=V+1-2s,
\qquad \deg L=2K_YC=2(V-s).
\tag{13}
$$

The next local calculation controls the square of the actual ideal $J$; bounding only the length of $T$ would not suffice.

## The square of the attachment ideal

We claim

$$
\boxed{\operatorname{length}(\mathcal O_C/J^2)\le4s.}
\tag{14}
$$

Work at one point of $T\cap F_i$. Locally $Y$ is a hypersurface in a smooth threefold, so $D$ is a complete intersection there. The curve $F_i$ is also a local complete intersection in that smooth threefold. At a smooth point of $Y$ it is a Cartier curve on $Y$; at a singular point of $Y$ the curve itself is smooth by (5).

In the regular three-dimensional local ring, write

$$
I_{F_i}=(u,v),\qquad
I_D=(f,g),\qquad
\begin{pmatrix}f\\g\end{pmatrix}
=\begin{pmatrix}a&b\\c&d\end{pmatrix}
\begin{pmatrix}u\\v\end{pmatrix},
\qquad \Delta=ad-bc.
\tag{15}
$$

The two regular sequences give the elementary linkage identity

$$
I_C=(f,g):(u,v)=(f,g,\Delta).
\tag{16}
$$

One way to see the last equality is to compare the two length-two Koszul resolutions. The induced map on their last terms is multiplication by $\Delta$; after change of rings it identifies $\operatorname{Hom}_{R/(f,g)}(R/(u,v),R/(f,g))$ with the cyclic submodule generated by $\Delta$. Thus $T$ is cut out on $F_i$ by the determinant in (15).

If the coefficient matrix in (15) has a unit entry, row and column operations make $f=u$ and $g=\delta v$ modulo $f$. Then $C$ is locally given by $(u,\delta)$, and $J$ is generated by the nonzerodivisor $v$ on $C$. If the local length of $T$ is $\ell$, it follows that

$$
\operatorname{length}(\mathcal O_C/J^2)=2\ell.
\tag{17}
$$

Suppose all four matrix entries vanish at the point. This cannot occur where $Y$ is smooth: one may take its local defining equation as one of $u,v$, giving a unit coefficient. Thus $F_i$ is smooth at the point, and its completed local ring is $\mathbf C[[t]]$. By (9), the determinant has order at most two on this local ring. Since every entry vanishes, it has order exactly two. The matrix restricted to $F_i$ is therefore $tB(t)$ with $B(t)$ invertible. After invertible operations and lifting coefficients, (15) has the form

$$
f=tu+q_1,\qquad g=tv+q_2,
\qquad q_1,q_2\in(u,v)^2,
\tag{18}
$$

and

$$
\Delta=t^2+t\ell(u,v)+q_3,
\qquad q_3\in(u,v)^2.
\tag{19}
$$

In $\mathcal O_C/J^2$, the products $u^2,uv,v^2$ vanish. Equations (18) then give $tu=tv=0$, and (19) gives $t^2=0$. This quotient is therefore spanned by

$$
1,t,u,v,
\tag{20}
$$

so its length is at most four. This is twice the local length of $T$. Summing (17) and (20), and using total length two on every $F_i$, proves (14). In particular, arbitrary order of the Du Val singularity introduces no extra term in this estimate.

The same calculation gives the more useful module statement $\mathfrak m_CJ\subseteq J^2$ in the rank-zero case: the products $tu,tv$ lie in $J^2$ by (18), and the other products with $u,v$ already do. Thus $J/J^2$ is a quotient of the fibre $J/\mathfrak m_CJ$. In the unit-entry case, $C$ is itself a local complete intersection, hence Gorenstein, and $J$ is invertible. Each full attachment $T\cap F_i$ is consequently of one of two kinds: it lies in the Gorenstein locus of $C$ and has length two, or it is supported at a single rank-zero point and $J/J^2$ there is a quotient of the canonical fibre after twisting by $L$.

## Multiplication on the integral residual curve

The normalization of $C$ is the normalization of the original moving member on $\widetilde S$. It is not hyperelliptic. For completeness, resolving the moving system gives a smooth general moving curve with a free birational series of degree $d$ satisfying $d\le g-1$, by adjunction and the nonnegative fixed attachment and point-base contributions. A degree-two map to $\mathbf P^1$, together with a pencil from this birational series that does not factor through it, would give a birational image of bidegree $(2,d)$ in $\mathbf P^1\times\mathbf P^1$, forcing $g\le d-1$. This is impossible. The full calculation is in [the moving-curve argument](even-cover-quartic-generator-bound.md#the-moving-curve-is-not-hyperelliptic). Consequently $C$ itself has no degree-two morphism to $\mathbf P^1$.

The [Max Noether theorem of Gagliardi–Martins, arXiv:2202.09349, p. 2](https://arxiv.org/pdf/2202.09349#page=2) applies to every integral nonhyperelliptic complete curve, including non-Gorenstein curves. With the torsion-free power convention on p. 3, it gives

$$
\operatorname{Sym}^2H^0(C,\omega_C)
\twoheadrightarrow
H^0\bigl(C,\operatorname{Sym}^2\omega_C/\mathrm{torsion}\bigr).
\tag{21}
$$

By (11), the torsion-free square in (21) is exactly

$$
\operatorname{Sym}^2\omega_C/\mathrm{torsion}\simeq J^2\otimes L^2.
\tag{22}
$$

Residual duality embeds $\omega_C$ into $\omega_D$ by extension by zero. Its products embed $J^2L^2$ into $\omega_D^2$: locally the underlying ideal is $I_{F/D}$, whose restriction to the integral component $C$ is $J$ and whose square restricts injectively to $J^2$. This proves injectivity for the product sheaf itself, rather than inferring it from tensoring an injection. Thus the image of canonical multiplication on $D$ contains a copy of $H^0(C,J^2L^2)$.

## Mixed products fill the attachment

The exact sequence

$$
0\longrightarrow\omega_C
\longrightarrow\omega_D
\longrightarrow\omega_D|_F
\longrightarrow0
\tag{23}
$$

makes restriction onto $F$ surjective on global sections. Indeed the map $H^1(C,\omega_C)\to H^1(D,\omega_D)$ is dual to restriction of constant functions from the connected curve $D$ to the integral curve $C$, hence is an isomorphism. Restriction is also surjective for the squared dualizing sheaf: its kernel is $J L^2=\omega_C\otimes L$, whose first cohomology is dual to $H^0(C,L^{-1})=0$. Thus

$$
H^0(D,\omega_D^q)\twoheadrightarrow H^0(F,\omega_D^q|_F)
\qquad(q=1,2).
\tag{24}
$$

Set $T_i=T\cap F_i$ and $B_i=((J/J^2)\otimes L)|_{T_i}$. We claim

$$
H^0(C,\omega_C)\twoheadrightarrow H^0(T_i,B_i)
\qquad(1\le i\le s).
\tag{25}
$$

The dualizing sheaf of an integral curve is generated by its global sections. Moreover, for a nonhyperelliptic integral curve, its canonical map embeds the Gorenstein locus. These precise statements are recorded and proved by [Kleiman–Martins, arXiv:0803.3337, Section 2, p. 4, and Theorem 4.13, p. 17](https://arxiv.org/pdf/0803.3337#page=17). In the rank-zero case, the final paragraph of the local calculation makes $B_i$ a quotient of the canonical fibre, so global generation proves (25). In the unit-entry case, $J$ is invertible near the length-two scheme $T_i$, and $B_i\simeq\omega_C|_{T_i}$. The canonical embedding of the Gorenstein locus separates every length-two subscheme there, proving (25) in that case as well. If $T_i$ consists of two distinct points, both are in this latter case; a rank-zero point already uses its entire length two.

Choose a section $b_i$ of $\omega_D|_{F_i}$ which is a unit on $T_i$. This is possible because that degree-two line bundle on the integral genus-one curve is free. By (24), lift the section equal to $b_i$ on $F_i$ and zero on every other $F_j$ to a section

$$
\beta_i\in H^0(D,\omega_D).
\tag{26}
$$

On $C$, the restriction of $\beta_i$ is a unit along $T_i$, and belongs to $J L$ along each $T_j$ with $j\ne i$. This follows from the reduced-union sequence (12), tensored by $\omega_D$, which identifies the two restrictions on the actual intersection scheme.

For $\alpha\in H^0(C,\omega_C)$, extend $\alpha$ by zero to $D$. The product $\alpha\beta_i$ lies in $H^0(C,J L^2)$. Its image in $(J/J^2)L^2$ is zero at every $T_j$ with $j\ne i$, while at $T_i$ it is multiplication of the image of $\alpha$ by the unit $b_i$. Equation (25) therefore shows that these mixed products span

$$
H^0\bigl(C,(J/J^2)L^2\bigr).
\tag{27}
$$

Every section of $J L^2$ can now be matched modulo $J^2L^2$ by mixed products. Its difference belongs to $H^0(C,J^2L^2)$, which is filled by products from (21). Thus

$$
\boxed{\ker\bigl(H^0(D,\omega_D^2)\to H^0(F,\omega_D^2|_F)\bigr)
\subseteq\operatorname{im}\operatorname{Sym}^2H^0(D,\omega_D).}
\tag{28}
$$

Together with (24), this identifies the entire canonical multiplication cokernel of $D$ with the direct sum of the cokernels on the $F_i$:

$$
\boxed{\operatorname{coker}\mu_D\simeq
\bigoplus_{i=1}^s
\frac{H^0(F_i,4K_Y)}{\operatorname{im}\operatorname{Sym}^2H^0(F_i,2K_Y)}.}
\tag{29}
$$

Each summand has dimension one. Indeed the degree-two bundle $2K_Y|_{F_i}$ has two sections and defines a degree-two map to $\mathbf P^1$; the three pulled-back quadratic monomials are independent inside its four-dimensional degree-four section space.

## Lifting to the actual ring

The canonical surface is regular. Its restriction maps in degrees two and four onto $D$ are surjective, and $\omega_D=2K_Y|_D$. The kernel of degree-four restriction is the product of the chosen canonical section with $H^0(Y,3K_Y)$. Hence its primitive quartic quotient is obtained from the cokernel in (29) by further dividing by products involving every canonical section. But every such section vanishes on $F$, the full positive fixed divisor. These additional products are already zero in the right side of (29), and hence do not change that cokernel. Therefore the surface primitive quartic space is identified with the right side of (29).

The [actual hyperplane-section identification](low-chern-quartic-ring-interface.md#transfer-the-canonical-multiplication-bound) preserves the primitive quartic quotient from $R$ to this canonical surface ring. Thus $q_4=s$. Finally the full fixed scheme on $\widetilde S$ is a disjoint union of coefficient-one elliptic blocks and pure null configurations. The [cohomology theorem](elliptic-chain-cohomology-cycle.md) gives $h^1(\mathcal O_Z)=s$, while $KZ=s$ is immediate from the component degrees. This completes (3). It also agrees with the independent intrinsic quotient from [the elliptic-chain multiplication theorem](elliptic-chain-quartic-multiplication.md#the-global-restriction-boundary).

The argument controls the actual global restriction kernel in this coefficient-one branch through the singular residual curve. The subsequent [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) controls that kernel without the branch hypothesis. A uniform size bound still requires control of the number and intrinsic multiplication contribution of the Francia-containing fixed blocks; the global gluing term is no longer an additional obstruction.
