# Rational-overlap Francia quartic bound

Date: 2026-10-27. Status: new exact cohomology calculation and intrinsic quartic bound, pending separate mathematical review. A rational-positive minimal elliptic core overlapping its active null chain contributes at most one intrinsic quartic class, at every multiplicity and chain length. Its first cohomology can have dimension two; a product calculation on an actual finite Cartier section removes the extra class. The argument does not identify the quotient of the entire fixed divisor with a direct sum across other positive components.

## Result

Work on the actual smooth canonical resolution $\Sigma$ of the minimum-selector source. Write $K=K_\Sigma$. In particular, $|2K|$ is free. Consider the rational overlap configuration

$$
\begin{gathered}
E\simeq\mathbf P^1,\qquad E^2=-3,\qquad KE=1,\\
R_1-\cdots-R_n\text{ is an }A_n\text{ chain},\qquad
R_i^2=-2,\qquad KR_i=0,\qquad n\ge2,\\
ER_i=\delta_{i,2}+\delta_{i,n},\qquad
F=E+R_2+\cdots+R_n.
\end{gathered}
\tag{1}
$$

Thus $ER_2=2$ when $n=2$. Intersection multiplicities are retained; no assumption of distinct intersection points is needed. The actual minimal core satisfies $\omega_F\simeq\mathcal O_F$ and $h^0(\mathcal O_F)=h^1(\mathcal O_F)=1$, as in the [minimal-core theorem](francia-block-adjoint-contraction.md#separation-and-the-lattice-of-equality-cycles).

Put

$$
N=n+1,\qquad
C=NF+\sum_{i=1}^n(N-i)R_i,\qquad
G=C-F,
\qquad
\varepsilon=
\begin{cases}
1,&\mathcal O_F(-G)\simeq\mathcal O_F,\\
0,&\mathcal O_F(-G)\not\simeq\mathcal O_F.
\end{cases}
\tag{2}
$$

For every actual effective cycle $D$ supported on $E\cup R_1\cup\cdots\cup R_n$, including arbitrary repeated components,

$$
\boxed{
h^1(D,\mathcal O_D)
=\mathbf 1_{F\le D}+\varepsilon\mathbf 1_{C\le D}.
}
\tag{3}
$$

The second term occurs precisely when the full canonical cycle is present and $\omega_C$ is trivial. Nevertheless the intrinsic multiplication quotient satisfies

$$
\boxed{
\mathcal Q(D):=
\operatorname{coker}\!\left[
\operatorname{Sym}^2H^0(D,2K)\longrightarrow H^0(D,4K)
\right],
\qquad \dim\mathcal Q(D)\le1.
}
\tag{4}
$$

If $D\le Z$ is a subcycle of the actual canonical fixed divisor and contains this minimal core $F$, the simultaneous core-restriction theorem gives the reverse inequality. Hence

$$
\boxed{F\le D\le Z\quad\Longrightarrow\quad\dim\mathcal Q(D)=1.}
\tag{5}
$$

This includes the branch $h^1(\mathcal O_D)=2$. It gives weight one for the intrinsic quartic contribution of every block of the form (1), without needing a degree-two cycle with trivial dualizing sheaf.

## The overlap normal form

The following explains the normal form within the endpoint-contact alternative. Suppose a rational-positive minimal core is $F=E+T$, where $T$ is a positive root in one null $A_n$ component. Let $A_n$ also denote its Cartan matrix, let $c$ be the coefficient vector of $T$, and let $w_i=ER_i$. If the residual contact vector is

$$
(FR_i)_i=w-A_nc=e_1,
\tag{6}
$$

and $T$ meets this same component, then $c_1=0$: adjunction on the minimal core gives $FR_i=0$ for every $R_i\subset F$. A positive $A_n$ root has coefficient one on an interval. Every negative entry of $A_nc$ at an exterior neighbour of that interval must be cancelled by the sole positive entry of $e_1$, because $w\ge0$. The interval is therefore $[2,n]$. Equation (6) gives exactly the intersections in (1). This argument is conditional on the endpoint-contact alternative; the classification of other null components is separate.

## The full support is weakly elliptic

For an arbitrary integral cycle on this support write

$$
B=aE+\sum_{i=1}^n b_iR_i
=aF+\sum_{i=1}^n z_iR_i,
\qquad
z_1=b_1,\quad z_i=b_i-a\ (i\ge2).
\tag{7}
$$

Set $z_0=a$, $z_N=0$, and $d_i=z_i-z_{i+1}$ for $0\le i\le n$. The adapted basis satisfies $F^2=-1$, $FR_1=1$, and $FR_i=0$ for $i\ge2$. Consequently

$$
KB=a,\qquad
B^2=-\sum_{i=0}^n d_i^2,\qquad
\sum_{i=0}^n d_i=a.
\tag{8}
$$

The intersection matrix is negative definite: the square in (8) vanishes only for the zero cycle. Adjunction gives the useful identity

$$
\boxed{
p_a(B)=1-\frac12\sum_{i=0}^n d_i(d_i-1)\le1.
}
\tag{9}
$$

Every summand is nonnegative for integral $d_i$. If $B>0$ is null, then $a=0$; equality in (9) would force every $d_i=0$, so $p_a(B)\le0$. These statements apply to all effective cycles on the support, without a coefficient bound.

## The canonical cycle has two elliptic steps

Direct intersection gives

$$
\begin{gathered}
CE=-1,\quad CR_i=0,\quad KC=N,\quad C^2=-N,\\
GE=0,\quad GR_1=-1,\quad GR_i=0\ (i\ge2),\quad
KG=n,\quad G^2=-n.
\end{gathered}
\tag{10}
$$

In particular $-C$ is numerically equivalent to $K$ on this support, and $G$ is antinef.

In fact $G$ is the fundamental cycle. To see this directly, let $B>0$ be any antinef integral cycle on the full support. Connectedness forces every coefficient of $B$ to be positive. In the coordinates (7),

$$
BR_i=d_{i-1}-d_i,\qquad
BE=-d_0-d_1+d_n.
\tag{11}
$$

Antinefness therefore gives $d_0\le d_1\le\cdots\le d_n\le d_0+d_1$, which forces $d_0\ge0$. If $d_0=0$, then $d_1=\cdots=d_n=d\ge1$, and $B=dG$. If $d_0\ge1$, then $a\ge N$ and $z_i\ge N-i$, so again $B\ge G$.

The fundamental cycle is chain-connected. Here this can also be checked without contracting the support: if $0<A<G$ and $-A$ were nef on $G-A$, then $AR\le0$ for each prime occurring in $G-A$. On a prime of $G$ absent from $G-A$, one has $AR=GR-(G-A)R\le0$. Thus $A$ would be antinef on the full support, contradicting the minimality just proved. A chain-connected curve has one global constant; see [Konno, *On the cohomological cycle of a normal surface singularity*, p. 145](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B9/pdf/B09_007.pdf#page=3). Since $p_a(G)=1$, this gives

$$
h^0(\mathcal O_G)=h^1(\mathcal O_G)=1.
\tag{12}
$$

The line $\mathcal O_F(-G)$ has degree zero on every component of the reduced connected curve $F$. A nonzero section of such a line is nowhere zero: it is constant on each rational component and nonvanishing propagates through their intersections. Hence this line has $h^0=h^1=\varepsilon$. In the exact sequence

$$
0\longrightarrow\mathcal O_F(-G)
\longrightarrow\mathcal O_C
\longrightarrow\mathcal O_G\longrightarrow0,
\tag{13}
$$

the global constant on $G$ lifts to the constant on $C$. Therefore

$$
\boxed{h^0(\mathcal O_C)=h^1(\mathcal O_C)=1+\varepsilon.}
\tag{14}
$$

The decomposition $C=G+F$ is the length-two elliptic chain decomposition: both terms are chain-connected of genus one, and $-G$ has degree zero on $F$.

## A finite cohomology support has trivial dualizing sheaf

We use a finite version of the cohomological-cycle argument; it concerns subcycles of the actual $D$, rather than a sufficiently large exceptional neighbourhood. The no-fixed-component step is the same as [Konno, Lemma 3.1, pp. 146–147](https://www.kurims.kyoto-u.ac.jp/~kenkyubu/bessatsu/open/B9/pdf/B09_007.pdf#page=4).

Suppose $h^1(\mathcal O_D)>0$. Choose a coefficientwise minimal nonzero $A\le D$ with $h^1(\mathcal O_A)=h^1(\mathcal O_D)$. For each prime $R\subset A$, the restriction of $H^0(\omega_A)$ to $R$ is nonzero. Otherwise the dualizing divisor sequence would give $H^0(\omega_{A-R})=H^0(\omega_A)$ and contradict minimality by duality.

A general linear combination of canonical sections is consequently a unit at every generic Artin stalk of $A$. Since $A$ is a Cartier divisor on a smooth surface, it is Cohen–Macaulay and has no embedded associated point. That section gives an injection $\mathcal O_A\hookrightarrow\omega_A$ with finite cokernel. Its length is $\deg\omega_A=2p_a(A)-2\le0$ by (9). Thus

$$
\boxed{\omega_A\simeq\mathcal O_A,\qquad p_a(A)=1.}
\tag{15}
$$

There are only two possible numerical cycles in (15). Equality in (9) gives $d_i\in\{0,1\}$. Also $a>0$, since a positive null cycle has genus at most zero. Since

$$
z_i=\sum_{j=i}^n d_j\ge0,
\qquad b_i=a+z_i>0\quad(i\ge2),
\tag{16}
$$

all $R_2,\ldots,R_n$ occur in $A$. Triviality of $\omega_A$ gives $AR_i=0$ on these components, so $d_1=\cdots=d_n$. If their common value is zero, then $a>0$ forces $d_0=1$, giving $A=F$. If their common value is one, then $b_1=z_1=n>0$, so $R_1$ also occurs and $d_0=d_1=1$, giving $A=C$. We have proved

$$
\boxed{\text{Every minimal nonzero full-cohomology support is }F\text{ or }C.}
\tag{17}
$$

Restriction of first cohomology to any subcycle is surjective. Equations (14) and (17) therefore prove (3). They also prove that $\varepsilon=1$ if and only if $\omega_C\simeq\mathcal O_C$: in the forward direction, a support preserving the two-dimensional cohomology of $C$ cannot be $F$, so the argument giving (15) applies to all of $C$. In the reverse direction, restricting $\omega_C$ to $F$ and using $\omega_F\simeq\mathcal O_F$ makes $\mathcal O_F(G)$ trivial.

## Positive twists and stabilization

For an effective surface cycle $A$ and a line bundle $L$, the inequalities

$$
LB>2p_a(B)-2\qquad\text{for every nonzero subcycle }B\le A
\tag{18}
$$

imply $H^1(A,L)=0$. Indeed a nonzero dual section has an annihilator quotient that is an actual subcycle; on that quotient it is generically regular, contradicting (18).

For $L=qK$, $q\ge1$, condition (18) follows from (9): a positive-degree subcycle has $qKB>0\ge2p_a(B)-2$, and a null subcycle has $0>2p_a(B)-2$. Since $-C\equiv K$ on this support, the same reasoning gives

$$
H^1(A,qK)=0\quad(q\ge1),\qquad
H^1(A,qK-C)=0\quad(q\ge0)
\tag{19}
$$

for every effective $A$ on the support.

Choose a free pencil $P\subset H^0(D,2K)$ by restricting two suitable sections of the free surface system. Its exact sequence and (19) give

$$
\frac{H^0(D,4K)}{P\,H^0(D,2K)}
\simeq H^1(D,\mathcal O_D).
\tag{20}
$$

Thus $\dim\mathcal Q(D)\le h^1(\mathcal O_D)$. It remains only to treat $\varepsilon=1$ and $C\le D$.

For such $D$, the divisor restriction sequences and (19) give

$$
H^0(D,qK)\twoheadrightarrow H^0(C,qK)\quad(q\ge1),
\qquad H^1(\mathcal O_D)\simeq H^1(\mathcal O_C).
\tag{21}
$$

Use the same free pencil on $D$ and $C$. Naturality identifies their quotients in (20). Surjectivity in degree two identifies the additional subspaces generated by all quadratic products. Consequently

$$
\boxed{\mathcal Q(D)\simeq\mathcal Q(C).}
\tag{22}
$$

All repeated components are retained in these sequences.

## The finite section removes the second class

Assume $\varepsilon=1$, so $\omega_C\simeq\mathcal O_C$ and $h^0(\mathcal O_C)=2$. Let $L=2K|_C$. Choose $u\in H^0(C,L)$ by restriction of a general surface section. It is a unit on every null component, and its restriction to $E\simeq\mathbf P^1$ has two distinct simple zeros $p,q$ away from the null configuration. Choose $v$ so that $P=\langle u,v\rangle$ is free. The actual Cartier section $T=(u=0)\subset C$ has algebra

$$
B=H^0(T,\mathcal O_T)
\simeq\mathbf C[t]/(t^N)\oplus\mathbf C[s]/(s^N).
\tag{23}
$$

Indeed, at either zero the surface is smooth, $C$ has local equation given by the $N$th power of a parameter for $E$, and $u$ is a transverse parameter.

A trivializing section of $\mathcal O_F(-G)$ in (13) gives a nonzero global nilpotent $f$ on $C$. Since $G\ge F$, it has $f^2=0$. At the generic point of $E$ its vanishing order is $N-1$, and its leading coefficient is a unit everywhere on $F$. Its image in (23) is therefore

$$
A:=H^0(C,\mathcal O_C)=\mathbf C\langle1,f\rangle,
\qquad
f=(\alpha t^{N-1},\beta s^{N-1}),
\qquad \alpha\beta\ne0.
\tag{24}
$$

Use $v$ to trivialize $L|_T$, and let $W\subset B$ be the image of $H^0(C,L)$. A trivialization of $\omega_C$ gives the finite residue functional $\lambda:B\to\mathbf C$. The Cartier-section boundary and Serre duality identify

$$
W=A^\perp
=\{b\in B:\lambda(b)=\lambda(fb)=0\},
\qquad \dim W=2N-2.
\tag{25}
$$

Here $(b,c)\mapsto\lambda(bc)$ is a perfect pairing. Locally its two summands have the form “coefficient of $t^{N-1}$ after multiplication by a unit” and the analogous expression in $s$; in particular

$$
\lambda(t^{N-1},0)\ne0,\qquad
\lambda(0,s^{N-1})\ne0.
\tag{26}
$$

These assertions follow directly by dualizing $0\to\mathcal O_C\xrightarrow{u}L\to L|_T\to0$: the transpose of its boundary is restriction of canonical sections to the finite dualizing module of $T$.

Since $v$ restricts to $1$ and $fv$ restricts to $f$, one has $A\subset W$. In particular $\lambda(f)=0$. If $c_t=\lambda(t^{N-1},0)$ and $c_s=\lambda(0,s^{N-1})$, then $\alpha c_t+\beta c_s=0$. Hence the equation $\lambda(fb)=0$ says exactly that the two constant terms of $b$ are equal.

The vanishing $H^1(C,L)=0$ makes restriction $H^0(C,L^2)\to H^0(T,L^2|_T)$ onto. After division by $v^2$, its kernel is $uH^0(C,L)$ and its quadratic products restrict to products of elements of $W$. Therefore

$$
\mathcal Q(C)\simeq B/\langle W\cdot W\rangle.
\tag{27}
$$

Every product of two elements of $W$ still has equal constant terms in the two factors. Thus

$$
W\subset\langle W\cdot W\rangle
\subset\ker\bigl(b\mapsto\lambda(fb)\bigr).
\tag{28}
$$

The first inclusion uses $1\in W$. The outer spaces in (28) have dimensions $2N-2$ and $2N-1$.

Since $N\ge3$, choose constants $a,b\in\mathbf C$ so that

$$
x=(t+a t^{N-1},0),\qquad
y=(t^{N-2}+b t^{N-1},0)
\tag{29}
$$

satisfy $\lambda(x)=\lambda(y)=0$. This is possible by (26). Their constant terms vanish, so also $\lambda(fx)=\lambda(fy)=0$, and both elements belong to $W$. But

$$
xy=(t^{N-1},0),\qquad\lambda(xy)=c_t\ne0.
\tag{30}
$$

Thus their product does not belong to $W$. It fills the one-dimensional difference in (28), proving

$$
\boxed{
\langle W\cdot W\rangle=\ker\bigl(b\mapsto\lambda(fb)\bigr),
\qquad\dim\mathcal Q(C)=1.
}
\tag{31}
$$

Equations (20), (22), and (31) prove the universal upper bound (4). The inequality $N\ge3$ is essential to this product: the rational overlap configuration has $n\ge2$, so it is always available here.

## The actual fixed block and its weight

For $F\le D\le Z$ in the actual source, the [simultaneous core-restriction theorem](francia-block-adjoint-contraction.md#simultaneous-lifting-from-all-cores) makes $H^0(\Sigma,qK)\to H^0(F,qK)$ onto for $q\ge2$. These maps factor through $H^0(D,qK)$. Restriction consequently gives $\mathcal Q(D)\twoheadrightarrow\mathcal Q(F)\simeq\mathbf C$. This proves (5).

The cohomological degree mismatch remains real, but does not increase the quartic weight. In the two-dimensional branch,

$$
\omega_C\simeq\mathcal O_C,\qquad
h^0(\mathcal O_C)=h^1(\mathcal O_C)=2,\qquad KC=N\ge3.
\tag{32}
$$

The classification in (17) shows that no positive cycle on this support has trivial dualizing sheaf and canonical degree two. The extra cohomology class is removed by (29)–(30), rather than represented by a smaller degree-two weighted core. The original minimal cycle $F$ already has exactly the quartic weight one needed in the [unweighted adjoint budget](weighted-francia-adjoint-budget.md#a-castelnuovo-estimate-for-the-actual-adjoint-system).

The result concerns the intrinsic quotient of the actual block cycle. Applying it to the full canonical fixed scheme still requires control of attachment to other positive components; the [exact fixed-quotient theorem](canonical-quartic-fixed-quotient.md) identifies the global ring quotient with that full scheme, but does not itself split it into these individual blocks. No bound on the total number of blocks, the Chern deficit, or the unrestricted Hodge sum follows from this note alone.
