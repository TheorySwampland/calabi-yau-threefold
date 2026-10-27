# Francia cycle and intrinsic fixed-scheme multiplication

Date: 2026-10-27. Status: new intrinsic multiplication criterion, pending separate mathematical review. In the actual large-volume minimum-selector branch, doubled canonical multiplication on the full fixed scheme fails exactly when that scheme contains a degree-one Francia cycle. The proof retains arbitrary multiplicity, higher-section positive components and every null cycle. It uses a general line bundle of the canonical multidegree, rather than asserting that the actual canonical restriction has a regular section. The subsequent [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) transfers this criterion to the actual primitive quartic space.

## Result

Let $\Sigma$ be the actual smooth canonical resolution, and write

$$
K=K_\Sigma,\qquad V=K^2\ge730,\qquad
|K|=|M|+Z,\qquad a=KZ\le3V/10+6.
\tag{1}
$$

The divisor $K$ is nef and big, $M$ is nef and big, and $|2K|$ is free. For any effective subcycle $0<D\le Z$, define

$$
\mathcal Q(D)=
\frac{H^0(D,4K)}{\operatorname{im}\bigl(\operatorname{Sym}^2H^0(D,2K)\to H^0(D,4K)\bigr)}.
\tag{2}
$$

Then

$$
\boxed{
\mathcal Q(D)\ne0
\quad\Longleftrightarrow\quad
\exists\,0<A\le D:\quad KA=p_a(A)=1,\quad A^2=-1.
}
\tag{3}
$$

If no such $A$ exists, $2K|_D$ is normally generated: every positive-degree multiplication map from its first section space is surjective. Neither $D$ nor its subcycles are required to be reduced, connected or supported on the selected one-section forest.

In every case,

$$
\boxed{\dim\mathcal Q(D)\le h^1(D,\mathcal O_D)\le KD.}
\tag{4}
$$

Each cycle in (3) contains a minimal elliptic subcycle to which the [actual image and lci theorem](minimal-elliptic-cycle-image-obstruction.md) applies. Its positive prime component need not itself be elliptic: a rational component with null structure is included.

## Equality in the aggregate genus inequality

The [aggregate cohomology theorem](canonical-degree-cycle-cohomology.md) applies to every $0<B\le Z$, because $KB\le a<V$. The accompanying [equality-cycle geometry](fixed-cycle-genus-equality.md) treats the same equality cases without imposing a selected-component hypothesis. Since $h^0(\mathcal O_B)\ge1$, the cohomology theorem gives

$$
p_a(B)=h^1(\mathcal O_B)-h^0(\mathcal O_B)+1\le KB.
\tag{5}
$$

Suppose equality holds, and put $e=KB$. Adjunction and Hodge index give

$$
B^2=e-2\le\frac{e^2}{V}.
\tag{6}
$$

Here $e\le a<V/2$. On the interval $[3,V/2]$, the function $e-e^2/V$ is increasing and its value at three is greater than two. Therefore

$$
\boxed{p_a(B)=KB\quad\Longrightarrow\quad
(KB,B^2,p_a(B))\in\{(0,-2,0),(1,-1,1),(2,0,2)\}.}
\tag{7}
$$

The degree-two row is impossible in the source. To verify the nefness required by the [degree-two cycle exclusion](atomic-nef-genus-two-cycle-exclusion.md), let $C$ be any prime component of such a $B$, and put $c=KC\in\{0,1,2\}$. Adjunction gives $C^2\ge-c-2$. Orthogonal projection to $K$ and Hodge index yield

$$
\left|BC-\frac{2c}{V}\right|
\le\frac2V\sqrt{c^2-VC^2}
\le\frac2V\sqrt{c^2+V(c+2)}.
\tag{8}
$$

For $V>24$ and $0\le c\le2$, the resulting upper bound for $|BC|$ is strictly below one; its largest value is $(4+4\sqrt{V+1})/V$. Thus $BC=0$ for every component. The effective divisor $B$ meets every curve outside its support nonnegatively, so it is nef. The actual atomic degree-two theorem excludes it. No primitivity or reducedness was inserted in this argument.

Consequently, in the absence of (3), every positive-degree subcycle has strict inequality in (5), while every degree-zero subcycle has arithmetic genus at most zero.

## A general canonical multidegree is free without an elliptic equality cycle

We use a precise variant of the general-Picard-class argument in [Franciosi, *Adjoint divisors on algebraic curves*, Theorems 3.1–3.2 and Appendix A, pp. 9–13 of the author manuscript](https://people.dm.unipi.it/franciosi/lavori/aim02-038.pdf#page=9). The general nonspecialness statement and the unrestricted nonreduced surface-divisor scope are also restated in [*On the canonical ring of curves and surfaces*, Section 2.2](https://arpi.unipi.it/retrieve/e0d6c92c-6b79-fcf8-e053-d805fe0aa794/manuscripta1371.pdf#page=4).

Let $d$ be the multidegree of $K|_D$, and let $G$ be a general line bundle in $\operatorname{Pic}^d(D)$. Equation (5) and the general nonspecialness theorem give $H^1(D,G)=0$. We claim that $G$ is also free when (3) is absent.

If $x$ is a base point, duality supplies a nonzero map $\mathfrak m_xG\to\omega_D$. Automatic adjunction factors it generically onto the dualizing sheaf of an actual effective subcycle $B\le D$. A factor with $x\notin B$ is excluded by general nonspecialness on $B$; restriction of Picard classes from $D$ to $B$ is surjective. For $x\in B$, the torsion-free factor is an injection

$$
\mathfrak m_{x,B}G|_B\hookrightarrow\omega_B
\tag{9}
$$

with a finite cokernel of length

$$
\delta=2p_a(B)-1-KB.
\tag{10}
$$

For $KB=0$, equation (5) gives $\delta\le-1$, which is impossible. This directly removes every null-root equality cycle from the basepoint argument.

For $KB>0$, absence of (3) and (7)–(8) give $KB\ge p_a(B)+1$. Thus

$$
\delta+1=2p_a(B)-KB\le p_a(B)-1<h^1(B,\mathcal O_B).
\tag{11}
$$

The Hilbert scheme of length-$\delta$ clusters on a divisor in a smooth surface has dimension at most $\delta$. The finite-cluster incidence bound is at most $\delta+1$, without cancelling a noninvertible ideal; its full proof is given in the [base-support calculation](coefficient-one-core-attachment-equality.md#the-support-of-the-general-base-scheme). For regular $x$, its ideal is invertible, so fixed $x$ and cokernel cluster determine the line class. For nonregular $x$, that cluster must contain $x$: these pairs form a finite incidence over the Hilbert scheme and have dimension at most $\delta$. The Picard stabilizer of $\mathfrak m_{x,B}$ has dimension at most one, because $\mathcal End(\mathfrak m_{x,B})/\mathcal O_B$ has length at most one and a stabilizing line class pulls back trivially to $\operatorname{Spec}_B\mathcal End(\mathfrak m_{x,B})$. This again gives dimension at most $\delta+1$; the nonregular case is empty if $\delta=0$. Hence (11) places the bad classes in a proper locus of $\operatorname{Pic}^{d|_B}(B)$. There are finitely many coefficientwise subcycles $B\le D$. Pulling back these proper loci proves

$$
\boxed{G\equiv K|_D\text{ general}\quad\Longrightarrow\quad
G\text{ is free and }H^1(D,G)=0.}
\tag{12}
$$

The proof only modifies the numerical exclusion in the cited Picard-class argument: a degree-zero cycle with nonpositive genus cannot support (9). It never replaces $D$ by its reduction or contracts its null part.

## A divisor and a pencil prove intrinsic normal generation

Put $L=2K|_D$. Choose $G$ so that both $G$ and

$$
F=L\otimes G^{-1}
\tag{13}
$$

satisfy (12); the involution $G\mapsto L\otimes G^{-1}$ preserves the multidegree class, so the two open conditions can be imposed together. Choose a section of $G$ that is a unit at every generic point, and let $\Delta$ be its finite Cartier zero scheme. It gives

$$
0\longrightarrow F\longrightarrow L\longrightarrow L|_\Delta\longrightarrow0.
\tag{14}
$$

Restriction on sections is surjective because $H^1(F)=0$. A free pencil in $H^0(F)$, twisted by $L$, has first term $G$; its first cohomology vanishes. Thus

$$
H^0(F)\otimes H^0(L)\twoheadrightarrow H^0(FL).
\tag{15}
$$

The finite-scheme map

$$
H^0(\Delta,L|_\Delta)\otimes H^0(D,L)
\longrightarrow H^0(\Delta,L^2|_\Delta)
\tag{16}
$$

is also surjective: a global section of the free line bundle $L$ can be chosen to be a unit on $\Delta$. The diagram obtained by tensoring (14) with $L$, together with (15)–(16), proves $\operatorname{Sym}^2H^0(L)\twoheadrightarrow H^0(L^2)$.

For every $j\ge1$, equation (5) and the all-subcurve duality criterion give $H^1(D,L^j)=0$. The free-pencil sequence for $L$ consequently proves the higher multiplication maps by induction. This establishes normal generation when (3) is absent. It also explains why the argument requires a separately chosen general line bundle: (12) makes no claim about the actual $K|_D$.

The same free-pencil sequence, now for $L$ itself and twisted by $L$, gives a quotient of $H^1(\mathcal O_D)$ onto the quadratic cokernel. This proves (4).

## An elliptic equality cycle contributes a genuine quotient

Conversely, let $A\le D$ have $KA=p_a(A)=1$. For any $0<B\le D-A$, apply (5) to $A+B$ and use genus additivity. It gives

$$
AB\le KB-p_a(B)+1.
\tag{17}
$$

For $q\ge2$ this implies

$$
(qK-A)B-(2p_a(B)-2)
\ge(q-1)KB-p_a(B)+1>0.
\tag{18}
$$

The all-subcurve criterion and the actual divisor sequence therefore give surjections

$$
H^0(D,qK)\twoheadrightarrow H^0(A,qK)
\qquad(q\ge2).
\tag{19}
$$

On $A$, equations (5) and $p_a(A)=1$ force $h^0(\mathcal O_A)=h^1(\mathcal O_A)=1$. Positive twists have vanishing first cohomology, so

$$
h^0(A,2K)=2,\qquad h^0(A,4K)=4.
\tag{20}
$$

The free degree-two system has image $\mathbf P^1$ and its three quadratic monomials are independent. Hence its quadratic cokernel has dimension one. Equation (19) induces

$$
\boxed{\mathcal Q(D)\twoheadrightarrow\mathcal Q(A)\simeq\mathbf C,}
\tag{21}
$$

proving the other direction of (3). The conclusion applies equally to an elliptic prime and to a reducible or nonreduced genus-one cycle built from a rational positive component and null components.

## The global multiplication boundary

For $D=Z$, the [exact global gluing sequence](fixed-cycle-quartic-gluing-obstruction.md) remains

$$
0\longrightarrow\operatorname{coker}\tau
\longrightarrow Q_4(R)
\longrightarrow\mathcal Q(Z)\longrightarrow0.
\tag{22}
$$

The [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md#result) now proves that the left term in (22) is zero. Therefore (3) removes the null-root alternative for the actual quartic quotient as well: $q_4(R)>0$ exactly when a degree-one Francia subcycle occurs, and $q_4(R)=\dim\mathcal Q(Z)\le KZ$. This global transfer uses the separate Artin-radical and pencil-naturality argument; the intrinsic proof above is unchanged.

On the full canonical member $D_{\mathrm{can}}=C+Z\in|K|$, nef-big Hodge index gives numerical one-connectedness, and adjunction makes every splitting intersection even. Hence it is two-connected. The exact identity

$$
K A-p_a(A)=\frac{A(D_{\mathrm{can}}-A)-2}{2}
\tag{23}
$$

shows that its two-point splittings are precisely the equality cycles. Taking the side with smaller canonical degree and using Hodge index reduces its degree to zero, one or two; the general moving component cannot lie in that small side. The degree-two row is excluded as above.

The published [Franciosi–Tenni canonical multiplication theorem, Theorem 3.3](https://pagine.dm.unipi.it/franciosi/lavori/franciosi-tenni2.pdf#page=9), covers nonreduced divisors on a smooth surface but requires three-connectedness. Its Clifford equality theorem retains the two-point splitting alternative. Example 3.6 in the same paper shows that two-connectedness, even with very ample canonical sheaf, is insufficient for a general nonreduced curve. The present special Hodge restrictions do not appear in that theorem. Applying it directly therefore leaves the null-root splitting alternative for the full canonical member, even though (12) removes that alternative for intrinsic fixed-scheme multiplication. No normal-generation assertion for $\omega_{D_{\mathrm{can}}}$ is inferred from an embedding criterion.
