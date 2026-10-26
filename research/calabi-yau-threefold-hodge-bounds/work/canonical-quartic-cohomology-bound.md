# Canonical quartic obstruction bounded by fixed cohomology

Date: 2026-10-27. Status: new bound for the actual full section ring, pending separate mathematical review. The full quartic obstruction has dimension at most the first structure-sheaf cohomology of the entire canonical fixed divisor. This includes the global gluing term, every fixed multiplicity and every null component. The proof combines the actual Artin Gorenstein reduction with linear general position on the integral moving image.

Follow-up: [naturality of the free-pencil sequence](canonical-quartic-fixed-quotient.md) strengthens the radical localization below to the exact identification $Q_D\simeq Q_4(R)\simeq\mathcal Q(Z)$. Thus the gluing term bounded in (25) is in fact zero; the cohomology bound and its proof remain unchanged.

## Result

Use the actual nonfibred minimum-selector source, with

\[
R=\bigoplus_{n\ge0}H^0(X,nH),\qquad V=H^3\ge730,
\qquad r=h^0(X,H),\qquad J=3r-V.
\tag{1}
\]

For a general normal Du Val member of $|H|$, let $\Sigma$ be its minimal resolution. Write

\[
K=K_\Sigma,\qquad |K|=|M|+Z,\qquad
C\in|M|\text{ general},\qquad D=C+Z\in|K|.
\tag{2}
\]

Here $C$ is integral, $q(\Sigma)=0$, $K^2=V$, the canonical map is birational, and $|2K|$ is free. The full schemes $D$ and $Z$ are retained. Set

\[
a=KZ,\qquad k=h^1(Z,\mathcal O_Z),\qquad
Q_D=\frac{H^0(D,\omega_D^2)}
{\operatorname{im}\bigl(\operatorname{Sym}^2H^0(D,\omega_D)\bigr)}.
\tag{3}
\]

For $Z=0$, use $k=0$. Then

\[
\boxed{
q_4(R)\le\dim Q_D\le h^1(Z,\mathcal O_Z)\le KZ,
\qquad
q_4(R)=\dim\frac{R_4}{R_1R_3+R_2R_2}.
}
\tag{4}
\]

If $\beta=V-d$ is the canonical moving defect after resolving the point base, the existing numerical bounds therefore give

\[
\boxed{
q_4(R)\le\left\lfloor\frac{3\beta}{5}\right\rfloor
\le\left\lfloor\frac{3(10-J)}5\right\rfloor,
\qquad q_4(R)\le\left\lfloor\frac{3V}{10}+6\right\rfloor.
}
\tag{5}
\]

The new assertion is the middle inequality in (4), including its control of the full global quotient. The final inequality in (4) is the [aggregate cycle theorem](canonical-degree-cycle-cohomology.md#result). The numerical bounds used in (5) are the [fixed-degree estimate](low-chern-quartic-ring-interface.md#the-defect-and-fixed-degree-estimate).

## A multiplier on a general hyperplane section

Let $T$ be an integral projective curve over $\mathbf C$, let $L$ be a line bundle, and let

\[
W\subseteq H^0(T,L),\qquad w=\dim W,
\tag{6}
\]

be a basepoint-free series defining a birational morphism onto its nondegenerate image. Suppose

\[
\deg L>w-1.
\tag{7}
\]

For a general basepoint-free pencil $\langle s,t\rangle\subset W$, the following implication holds:

\[
v\in W,\qquad vW\subseteq sW+tW
\quad\Longrightarrow\quad v\in\langle s,t\rangle.
\tag{8}
\]

To prove this, choose $s$ general. Its zero divisor $\Delta$ consists of $d=\deg L$ distinct smooth points, all in the open set where $T$ is isomorphic to its image. Their image is a general hyperplane section in $\mathbf P^{w-2}$ and is in linear general position. This is the general-position lemma in [Harris, *A bound on the geometric genus of projective varieties*, Section 1, printed pp. 38–39](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf#page=5). The result applies to an integral image and does not require projective normality or completeness of $W$.

Choose $t$ nonzero at every point of $\Delta$, and identify the restrictions of $L$ there using $t$. The evaluation space

\[
E=\left\{\left.(u/t)\right|_\Delta:u\in W\right\}
\subseteq\mathbf C^d
\tag{9}
\]

contains $1$ and has dimension $\ell=w-1$. Indeed the evaluation kernel is exactly $\mathbf Cs$: a section vanishing on $\Delta=\operatorname{div}(s)$ is a scalar multiple of $s$. Linear general position says that restriction to any subset of $d_j$ coordinates has rank $\min(d_j,\ell)$.

If the premise in (8) holds, the vector $f=(v/t)|_\Delta$ satisfies $fE\subseteq E$ under coordinatewise multiplication. Partition the coordinates into the nonempty sets $\Delta_1,\ldots,\Delta_m$ on which $f$ takes its distinct values. Spectral projectors, which are polynomials in the diagonal operator $f$, preserve $E$. Consequently

\[
E=\bigoplus_{j=1}^m E|_{\Delta_j},\qquad
\ell=\sum_{j=1}^m\min(|\Delta_j|,\ell).
\tag{10}
\]

Here each restricted space is embedded back in $\mathbf C^d$ by zero outside its block. If $m\ge2$, the right side is greater than $\ell$: either one block has at least $\ell$ points and another contributes a positive summand, or all blocks have fewer than $\ell$ points and the sum is $d>\ell$. Thus $f$ is constant, say $\lambda$. The section $v-\lambda t$ vanishes on $\Delta$, so $(v-\lambda t)/s$ is a global regular function on $T$ and is constant. This proves (8).

## The actual Artin pairing

Choose the two actual degree-one sections $x,y\in R_1$ defining the canonical surface and its full canonical divisor $D$. The restriction sequences identify

\[
R/(x,y)\simeq\bigoplus_{n\ge0}H^0(D,nK|_D).
\tag{11}
\]

For the first restriction, use nef-big vanishing, strictness and Du Val crepancy as in [the actual ring transfer](low-chern-quartic-ring-interface.md#transfer-the-canonical-multiplication-bound). For the second, regularity gives $H^1(\Sigma,K)=H^1(\Sigma,\mathcal O_\Sigma)=0$, and nef-big vanishing gives every higher twist. In degree zero, $H^1(\Sigma,-K)=H^1(\Sigma,2K)^*=0$ gives $H^0(D,\mathcal O_D)=\mathbf C$. No integrality of $D$ is used.

Adjunction gives

\[
\omega_D=2K|_D,\qquad
p_a(D)=V+1,
\qquad W:=H^0(D,\omega_D),\quad \dim W=V+1.
\tag{12}
\]

Choose general $s,t\in W$ with no common zero on $D$, and lift them to $R_2$. Since $|2K|$ is free, this is possible even on the full nonreduced divisor. The established [actual parameter construction](free-double-quartic-generation.md#two-quadratic-parameters) makes

\[
\mathcal A=R/(x,y,s,t)
\tag{13}
\]

an Artin Gorenstein algebra of socle degree six. Its multiplication pairings

\[
\mathcal A_i\times\mathcal A_{6-i}\longrightarrow\mathcal A_6\simeq\mathbf C
\tag{14}
\]

are perfect. In particular, the even part has perfect pairings in degrees zero, two, four and six. This argument does not assume that a canonical ring is generated in degree one, and it needs no assertion about a Veronese canonical module.

The parameter products $sW+tW$ already lie in the image defining $Q_D$. Thus (11) identifies

\[
Q_D\simeq\mathcal A_4/(\mathcal A_2\mathcal A_2).
\tag{15}
\]

By (14), its dual is

\[
Q_D^*\simeq
\mathcal R_2:=\{v\in\mathcal A_2:v\mathcal A_2=0\},
\tag{16}
\]

Indeed, orthogonality to every product $ab$ says that $va$ pairs to zero with every $b\in\mathcal A_2$; the perfect pairing between $\mathcal A_4$ and $\mathcal A_2$ then gives $va=0$.

## Restricting the radical to the moving curve

The residual sequence on the smooth surface is

\[
0\longrightarrow\omega_Z
\longrightarrow\omega_D
\longrightarrow\omega_D|_C
\longrightarrow0.
\tag{17}
\]

Locally, if $C=(f)$ and $Z=(g)$, the first map is multiplication by $f$ modulo $fg$. Thus (17) retains arbitrary multiplicities of $Z$. Taking global sections gives

\[
U:=\ker\bigl(W\longrightarrow H^0(C,\omega_D|_C)\bigr)
=H^0(Z,\omega_Z),\qquad \dim U=k.
\tag{18}
\]

Write $W_C$ for the image and $w_C=\dim W_C=V+1-k$. This series is basepoint free because $|2K|$ is free and $H^0(\Sigma,2K)\to W$ is surjective. It is birational on $C$: the bicanonical system contains products of canonical sections, whose ratios already give the birational canonical map on the general moving curve.

Its degree is

\[
\deg(\omega_D|_C)=2KC=2(V-a).
\tag{19}
\]

The actual fixed-degree estimate gives $a\le3V/10+6$. Hence

\[
2(V-a)-(w_C-1)=V-2a+k
\ge\frac{2V}{5}-12>0.
\tag{20}
\]

The multiplier implication (8) therefore applies to $W_C$. Choose the pencil $\langle s,t\rangle$ in (13) generally enough for that implication as well as for freeness on $D$.

Let $\bar v\in\mathcal R_2$, and choose a lift $v\in W$. The annihilation condition in (16) says exactly

\[
vW\subseteq sW+tW\quad\text{in }H^0(D,\omega_D^2).
\tag{21}
\]

Restriction to $C$ and (8) give $v|_C\in\langle s|_C,t|_C\rangle$. Subtracting the corresponding linear combination of $s,t$ replaces $v$ by an element of $U$, without changing its class in $\mathcal A_2$. Moreover,

\[
U\cap\langle s,t\rangle=0,
\tag{22}
\]

because their restrictions to $C$ are linearly independent. Thus the projection $W\to\mathcal A_2$ identifies $\mathcal R_2$ with a subspace of $U$. Equations (16) and (18) prove

\[
\boxed{\dim Q_D\le k.}
\tag{23}
\]

The actual primitive quartic quotient additionally divides by the products of degrees one and three, so it is a quotient of $Q_D$. Equivalently, its Artin dual imposes the extra annihilation condition $v\mathcal A_1=0$. This proves the first two inequalities in (4). The aggregate theorem applies since $a<V$, and completes (4)–(5).

## Consequence for the gluing obstruction

Let

\[
\mathcal Q(Z)=\frac{H^0(Z,4K)}{H^0(Z,2K)^2}.
\tag{24}
\]

The existing [exact gluing sequence](fixed-cycle-quartic-gluing-obstruction.md#exactness) gives $q_4(R)=\dim\mathcal Q(Z)+\dim\operatorname{coker}\tau$. Combining it with (4) yields

\[
\boxed{
0\le\dim\operatorname{coker}\tau
\le h^1(Z,\mathcal O_Z)-\dim\mathcal Q(Z).
}
\tag{25}
\]

This bounds the full gluing contribution without assuming a Cartier base scheme on $C$, vanishing of $H^0(Z,-K)$, a selected elliptic forest or a multiplicity window. The subsequent [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) uses the radical localization above and pencil naturality to strengthen (25) to $\operatorname{coker}\tau=0$ without an intrinsic-cohomology equality hypothesis. It recovers the coefficient-one count and extends the selected nontrivial-character count to arbitrary multiplicity.

When $h^1(Z,\mathcal O_Z)=0$, the actual ring is generated in degrees at most three, because its already established quartic generation and (4) leave no primitive quartic. The bound in (5) still grows with the negative Chern gap; no uniform bound on the number of positive fixed blocks, on $KZ$, or on the Hodge numbers follows from this note alone.
