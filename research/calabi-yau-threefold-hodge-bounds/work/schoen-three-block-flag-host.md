# Flag incidence and a three-block lattice obstruction

Research date: 2026-10-14. The incidence analysis and lattice comparison below are new deductions, pending independent mathematical review. The constructed threefold is the known CICY 6013. It supplies an explicit bounded Fano host for a 54-node bicubic small resolution of exceptional rank two. It is **not** the smoothing class of the three equal Schoen blocks $(3,3)+(3,3)+(3,3)$. A connection with other Schoen block partitions is not established.

## Explicit host

Let $A=B=\mathbf P^2$, with hyperplane classes $H,V$. Put

\[
G=T_B(-1),\qquad c_1(G)=V,\quad c_2(G)=V^2.
\]

The quotient projective bundle $\mathbf P_B(G)$ is the flag threefold

\[
\{y\cdot z=0\}\subset\mathbf P^2_y\times\mathbf P^2_z.
\]

Its tautological class $\eta$ is the hyperplane class from $\mathbf P^2_z$. On the Fano sixfold

\[
\mathcal V=\mathbf P^1_u\times A\times\mathbf P_B(G),
\]

take a general complete intersection of classes

\[
D_1=U+H+V,\qquad D_2=U+\eta+V,
\qquad D_3=\eta+2H.
\tag{1}
\]

Their sum is $-K_{\mathcal V}$, and each is globally generated. In the ordinary projective product $\mathbf P^2_x\times\mathbf P^2_y\times\mathbf P^2_z\times\mathbf P^1_u$, this is the configuration

\[
\begin{array}{c|rrrr}
\mathbf P^2_x&0&1&0&2\\
\mathbf P^2_y&1&1&1&0\\
\mathbf P^2_z&1&0&1&1\\
\mathbf P^1_u&0&1&1&0
\end{array}.
\tag{2}
\]

Up to row and column permutations, (2) is entry **6013** in the [primary Oxford CICY list](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/cicylist/cicylist.txt), which records $(h^{1,1},h^{2,1})=(4,31)$. The geometric argument below independently obtains this pair and its nodal bicubic contraction. The coefficient spaces in (1) give one explicit finite-type family in a fixed Fano host.

## Chain equation

Write $E=\mathcal O_{A\times B}^{\oplus2}$. The three equations in (1) are specified by

\[
\begin{aligned}
a&\in H^0(E\otimes\mathcal O(H+V)),\\
M&\in H^0(E\otimes G\otimes\mathcal O(V)),\\
c&\in H^0(G\otimes\mathcal O(2H)).
\end{aligned}
\tag{3}
\]

In local frames, these are a two-vector $a$, a $2\times2$ matrix $M$, and a two-vector $c$. The incidence equations are

\[
a\cdot u=0,\qquad u^TMv=0,\qquad c\cdot v=0,
\tag{4}
\]

where $u,v$ are the two projective-line coordinates over the base. Away from $a=0$ and $c=0$, the first and third equations determine $u=a^\perp$ and $v=c^\perp$. Eliminating them gives

\[
W=\{a^{\perp T}Mc^\perp=0\}\subset A\times B.
\tag{5}
\]

The determinant line contributions give degree $(3,3)$: the three twists in (3) sum to $3H+2V$, and $\det G=V$ supplies the remaining $V$. The projection from the incidence is birational onto this bicubic.

All three bundles in (3) are globally generated; for the middle one, $G(V)=T_B$. Their independent coefficient spaces therefore evaluate surjectively to the space of triples $(a,M,c)$ at every base point. A general choice is transverse to the strata described next.

## Node and resolution

For the universal scalar expression $a^{\perp T}Mc^\perp$, differentiating with respect to the matrix entries shows that a singular point must have $a=0$ or $c=0$. Its codimension-four singular strata are

\[
\begin{array}{ll}
\text{first type:}&a=0,\ c\ne0,\ Mc^\perp=0,\\
\text{second type:}&c=0,\ a\ne0,\ a^{\perp T}M=0,\\
\text{third type:}&a=c=0,\ \det M\ne0.
\end{array}
\tag{6}
\]

The locus $a=c=0$, $\det M=0$ has codimension five, and further rank drops in the first two types have still larger codimension. A general section on the four-dimensional base avoids these loci. Along each stratum in (6), the normal quadratic form is nondegenerate: it is the pairing of the two normal coordinates from each of the displayed two-vector equations. Thus transversality makes every singular point an ordinary double point, with no other singularities.

The incidence fibers are respectively a free $u$-line, a free $v$-line, and the smooth $(1,1)$ curve $u^TMv=0$ in $\mathbf P^1\times\mathbf P^1$. The local incidence is a standard small resolution of the ordinary double point in each case. In particular the exceptional curves have bidegrees

\[
(U,\eta)=(1,0),\quad(0,1),\quad(1,1),
\tag{7}
\]

respectively, and normal bundle $\mathcal O(-1)^{\oplus2}$.

The closed locus $a=0$, $Mc^\perp=0$ has length

\[
\int_{A\times B}(H+V)^2(2H+2V)^2=24.
\]

The closed locus $c=0$, $a^{\perp T}M=0$ has length

\[
\begin{aligned}
\int_{A\times B}c_2(G(2H))c_2(G(H+2V))
&=\int(4H^2+2HV+V^2)(H^2+5HV+7V^2)\\
&=39.
\end{aligned}
\]

Their common locus $a=c=0$ has length

\[
\int_{A\times B}(H+V)^2(4H^2+2HV+V^2)=9.
\]

At those nine points $M$ is invertible, so both closed loci are reduced there. Consequently the exact node counts of the three types are

\[
\boxed{15,\quad30,\quad9;\qquad N=54.}
\tag{8}
\]

This proves that a general member of (1) is a smooth projective small resolution of a bicubic with precisely 54 nodes.

## Hodge calculation

Let $Q_1,\ldots,Q_4$ be the columns of (2), and let $e_i$ be the four unit multidegrees. The Koszul resolution and the line-bundle cohomology of projective space give

\[
H^1(Y,\mathcal O_Y(Q_j))=H^2(Y,\mathcal O_Y(Q_j))=0,
\qquad
H^m(Y,\mathcal O_Y(e_i))=0\quad(m>0).
\tag{9}
\]

Here is a compact check of the possible Koszul terms. For each $Q_j$, every nonzero ambient cohomology group

\[
H^p\bigl(\mathcal O(Q_j-\sum_{i\in I}Q_i)\bigr)
\]

has $p-|I|\in\{-1,0\}$. For each $e_i$, only the untwisted $H^0$ term is nonzero. Thus no spectral-sequence differential or extension can create the groups excluded in (9). For $\mathcal O_Y$, the only terms have total degrees zero and three, proving $h^1(\mathcal O_Y)=h^2(\mathcal O_Y)=0$ and connectedness.

Adjunction gives $K_Y=0$. Serre duality applied to (9), followed by the restricted Euler sequence of the projective product, gives

\[
H^1(\Omega_{\mathcal P}|_Y)\simeq\mathbf C^4.
\]

Both $H^1(N_{Y/\mathcal P}^*)$ and $H^2(N_{Y/\mathcal P}^*)$ vanish by (9). The conormal sequence therefore gives $h^{1,1}(Y)=4$. The Chern formula

\[
c(TY)=\frac{(1+H)^3(1+V)^3(1+\eta)^3(1+U)^2}
{\prod_{j=1}^4(1+Q_j)}\bigg|_Y
\]

gives $e(Y)=-54$, hence $h^{2,1}(Y)=31$. It also gives, in the order $(H,V,\eta,U)$,

\[
c_2(Y)\cdot(-)=(36,36,36,24),\qquad
H^2V=3,\quad H^2\eta=2.
\tag{10}
\]

A smooth bicubic has $h^{1,1}=2$, so the exceptional rank of the 54-node contraction is exactly two. The first and second types in (7) already show two independent exceptional directions.

## Equal-block obstruction

Let $Y_{333}$ be a smoothing of a three-block Schoen target with $a_i=b_i=3$. All nine rows and columns are active, so there are no additional negative rows or columns outside the active grid. The integral trilinear intersection form of $Y_{333}$ has content exactly three: every triple intersection is divisible by three, and one has value three. This differs from (10), whose content is one.

We justify the integral lattice, not just its real span. For a general Schoen threefold, non-isogeny of the generic elliptic factors implies that every line bundle on their generic product is a sum of pullbacks from the two factors. Each such bundle extends to the corresponding regular rational elliptic surface. After subtracting these pullbacks, a divisor on the threefold is vertical; all fibers are irreducible, so its class is a multiple of the common fiber. The section embeddings show that this common fiber is the only relation. Thus the integral Picard group is the sum of the two surface Picard groups modulo that one integral relation.

Write their plane and exceptional classes as $H_A,E_i$ and $H_B,F_j$. A divisor having degree zero on every diagonal-block curve has the form

\[
D=xH_A+yH_B+\sum_{\ell=1}^3t_\ell T_\ell,
\qquad
T_\ell=-\sum_{i\in I_\ell}E_i+\sum_{j\in J_\ell}F_j,
\tag{11}
\]

with integral coefficients, modulo

\[
3H_A-3H_B+T_1+T_2+T_3=0.
\tag{12}
\]

In particular one may set $t_3=0$ integrally, obtaining a basis of rank four. The small-transition Mayer–Vietoris sequence identifies $H^2(Y_{333},\mathbf Z)$ with this kernel of exceptional-curve degrees. There is no lattice enlargement: locally the small-resolution neighborhood contributes the same $H^2$ as its boundary, whereas the smoothing neighborhood has zero $H^2$. Triple products of these kernel classes are preserved across the smoothing.

Before flopping, write $D=p_A^*D_A+p_B^*D_B$. Then

\[
D^3=3(D_A^2)(D_B\cdot f_B)+3(D_A\cdot f_A)(D_B^2).
\tag{13}
\]

For the lattice (11), the fiber degrees of both surface divisors are multiples of three. Polarizing (13), using that the exceptional coefficients are constant on three-point blocks, shows that every integral triple intersection is divisible by three. Each cross-block flop consists of nine curves, all with divisor degree $t_i-t_j$. The flop correction to the polarized cubic is therefore nine times a product of integral linear forms, preserving divisibility by three. Finally $H_A^2H_B=3$, unchanged by these flops, proves that the content is exactly three.

This argument covers every ordering of the three equal blocks and every choice of small-resolution rulings at the subsequently contracted diagonal nodes; the latter have zero degree on (11). Hence CICY 6013 is not deformation-equivalent to any of these equal-block first successors. This does not rule out a later flop from such a smoothing, since a new flop can change the cubic form.

## A different partition

The Hodge pair $(4,31)$ also occurs for unequal blocks, so the preceding conclusion must not be enlarged to all Schoen first successors. For example, block dimensions

\[
(2,2),(2,4),(5,3)
\tag{14}
\]

have the same total row and column counts and the same diagonal node count 27. Their cubic content is one, so that invariant alone does not exclude (1).

A quick additional obstruction excludes this particular alternative. For general block sizes, the descended lattice is still (11)–(12), and the second-Chern pairing after the ordered cross flops is

\[
c_2\cdot D
=36x+36y+12\sum_\ell(b_\ell-a_\ell)t_\ell
+2\sum_{i<j}a_i b_j(t_i-t_j).
\tag{15}
\]

Here the first part is the Schoen pairing, and the last part is the standard $(-1,-1)$ flop correction; the smoothing preserves the pairing on classes of exceptional degree zero. For the six orderings of (14), in the basis with the last $t$ set to zero, its coefficient lists are

\[
\begin{gathered}
(36,36,28,20),\ (36,36,28,4),\ (36,36,44,4),\\
(36,36,44,-16),\ (36,36,36,-4),\ (36,36,36,-8).
\end{gathered}
\]

Each list has gcd four, whereas (10) has gcd twelve. Thus (14) is also excluded. Other partitions remain open: for example, some orderings of $(2,3),(2,3),(5,3)$ have second-Chern content twelve and are not eliminated by these two quick invariants.

## Scope

The established positive result is a fixed Fano host, a smooth $(4,31)$ complete-intersection family, and its exact 54-node bicubic contraction of rank two. The established negative result distinguishes that family from the equal-three-block Schoen smoothing and the specific unequal partition (14), including all their ordering phases.

No partial Schoen degeneration into (1) is asserted. The remaining identification problem is to find compatible central equations and local small-resolution rulings for another block partition, or to distinguish the remaining candidates by their full integral cubic and second-Chern data. A general three-block or four-block quiver host is still missing.
