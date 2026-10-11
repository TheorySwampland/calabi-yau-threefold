# Complete-intersection node circuit

Date: 2026-10-12. Status: a proved restriction for a nodal quintic whose **entire reduced node scheme is a global complete intersection**, with an extension to anticanonical hypersurfaces in Fano fourfolds when all defining divisors are multiples of one ample class. The exceptional relation space can have dimension greater than one; every minimal circuit nevertheless has size two. This does not address arbitrary node schemes or give a general bound from a fixed very ample Chern pairing.

## Statement

Let $Z=V(F)\subset\mathbf P^4$ be a quintic threefold with precisely $N>0$ ordinary double points, and suppose it has a projective small resolution

\[
f:X\longrightarrow Z.
\]

Assume its reduced node scheme is a complete intersection

\[
\Sigma=V(g_1,g_2,g_3,g_4),\qquad
\deg g_i=a_i>0.
\]

Let $C_1,\ldots,C_N$ be the exceptional curves, and put

\[
R=\ker\left(\mathbf C^N\longrightarrow H_2(X,\mathbf C),\quad
(u_i)\longmapsto\sum_i u_i[C_i]\right),\qquad
k=\dim\langle[C_i]\rangle,\qquad r=\dim R=N-k.
\]

**Proposition.** Up to reordering, exactly the following degree types are possible:

| Degree type of $\Sigma$ | $N$ | $k$ | $r$ |
| --- | ---: | ---: | ---: |
| $(1,1,4,4)$ | $16$ | $1$ | $15$ |
| $(1,2,3,4)$ | $24$ | $1$ | $23$ |
| $(2,2,3,3)$ | $36$ | $1$ | $35$ |

Every pair of distinct exceptional curves supports a minimal relation, and these are all the minimal circuits. All three rows occur for actual projective small resolutions of nodal quintics.

In particular, this is a restriction in the regime $r>1$, not the dimension-one relation-space restriction from [the embedded node budget](embedded-node-budget.md).

## Quadratic expression

Write $I=(g_1,g_2,g_3,g_4)\subset S=\mathbf C[x_0,\ldots,x_4]$. Since $\Sigma$ is a reduced complete intersection, $I$ is its saturated radical homogeneous ideal. Because $F$ vanishes on $\Sigma$, there are homogeneous $h_i$ such that

\[
F=\sum_i h_i g_i,\qquad \deg h_i=5-a_i.
\]

At any $p\in\Sigma$, the four local differentials $dg_i(p)$ form a basis of $T_p^*\mathbf P^4$: the intersection is zero-dimensional and reduced. Since $p$ is a singular point of $Z$,

\[
0=dF(p)=\sum_i h_i(p)\,dg_i(p).
\]

Thus every $h_i$ vanishes at every point of $\Sigma$, and hence $h_i\in I$. It follows directly that $F\in I^2$. This argument avoids assuming, without justification, that local double vanishing is the same as membership in an ordinary homogeneous ideal square; here the assertion follows from the complete-intersection generators and their independent differentials.

After symmetrizing the coefficients over $\mathbf C$, write

\[
F=g^{\mathsf t}A g,\qquad
A=(A_{ij})_{i,j=1}^4,\qquad
A_{ij}=A_{ji},\qquad
\deg A_{ij}=5-a_i-a_j.
\tag{1}
\]

A coefficient with negative prescribed degree is zero. In local coordinates given by the $g_i$, the quadratic term at $p$ is $g^{\mathsf t}A(p)g$. The node hypothesis therefore implies

\[
\det A(p)\ne0\qquad(p\in\Sigma).
\]

Every nonzero determinant term is homogeneous of degree

\[
\sum_i(5-a_i-a_{\pi(i)})=20-2\sum_i a_i.
\]

Since the determinant is not the zero polynomial, this degree is nonnegative. Consequently,

\[
\boxed{\sum_i a_i\le10.}
\tag{2}
\]

This half of the argument uses only the existence of the nodal quintic containing this complete intersection of nodes.

## Postulation and projectivity

Set

\[
E=\operatorname{im}\left(H^0(\mathbf P^4,\mathcal O(5))
\longrightarrow\bigoplus_{p\in\Sigma}\mathcal O(5)|_p\right).
\]

After independent nonzero rescalings of the node coordinates, embedded deformations give

\[
E\subseteq R.
\tag{3}
\]

The first-order smoothing parameter of $F+\epsilon G$ at a node is $G(p)$. The global-to-local deformation sequence identifies these smoothing parameters with relations among exceptional curves; see [Rollenske–Thomas, §3, equation (3.2), and §5](https://arxiv.org/pdf/0810.0141), and the explanation in [the embedded node budget](embedded-node-budget.md). Equality is not assumed in (3).

Projectivity makes $R$ a proper subspace of $\mathbf C^N$. Indeed, for an ample divisor $H$ on $X$, every $H\cdot C_i$ is positive, and the nonzero functional

\[
(u_i)\longmapsto\sum_i u_i(H\cdot C_i)
\]

annihilates $R$.

The complete-intersection Hilbert series is

\[
\operatorname{Hilb}_{S/I}(t)
=\frac{\prod_i(1-t^{a_i})}{(1-t)^5}
=\frac{P(t)}{1-t},\qquad
P(t)=\prod_i(1+t+\cdots+t^{a_i-1}).
\tag{4}
\]

The polynomial $P$ has degree $\sum_i a_i-4$, leading coefficient one, and $P(1)=N=\prod_i a_i$. Thus, if $\sum_i a_i\le9$, every coefficient of $P$ occurs in the degree-five Hilbert function, giving

\[
\dim E=\dim(S/I)_5=N.
\]

This contradicts (3) and the properness of $R$. Together with (2), it proves

\[
\boxed{\sum_i a_i=10.}
\tag{5}
\]

Now $P$ has degree six. Its sole coefficient omitted by the degree-five Hilbert function is its leading coefficient, which is one. Hence

\[
\dim E=N-1.
\]

Since $E\subseteq R\subsetneq\mathbf C^N$, it follows that

\[
\boxed{R=E,\qquad k=1,\qquad r=N-1.}
\tag{6}
\]

This is the terminal-degree Cayley–Bacharach situation: the complete-intersection index is $s=\sum_i a_i-5=5$, and degree-five evaluation has codimension one. The general residual identity is [Gold–Little–Schenck, Theorem 1.2](https://arxiv.org/pdf/math/0311129); formula (4) gives the required numerical conclusion directly.

Every $[C_i]$ is nonzero, again because $H\cdot C_i>0$. As they span a one-dimensional vector space, each pair is dependent and each singleton is independent. Every larger dependent set contains a dependent pair. This proves the circuit assertion.

## Degree classification

By (5), the determinant in (1) is a nonzero constant. At least one permutation term in its expansion is nonzero. Every factor of that term has nonnegative degree, and the sum of their degrees is zero; all its factors consequently have degree zero. Thus, for some permutation $\pi$,

\[
a_i+a_{\pi(i)}=5\qquad(1\le i\le4).
\tag{7}
\]

The multiset of four positive degrees is therefore invariant under $a\mapsto5-a$. In particular, every degree belongs to $\{1,2,3,4\}$, the multiplicities of $1$ and $4$ agree, and the multiplicities of $2$ and $3$ agree. The three possibilities are exactly the rows in the statement.

## Fano extension

**Proposition.** Let $V$ be a smooth connected projective fourfold with $-K_V=mA$, where $A$ is an ample Cartier divisor and $m>0$ is an integer. Let $Z\in|mA|$ have precisely $N>0$ nodes and admit a projective small resolution. Suppose its entire reduced node scheme is the transverse complete intersection of four sections $g_i\in H^0(V,a_iA)$, with $a_i>0$. Then

\[
\sum_i a_i=2m,\qquad k=1,\qquad r=N-1.
\tag{8}
\]

After reordering, $a_1+a_4=a_2+a_3=m$. In particular $m\ge2$, every minimal exceptional circuit has size two, and

\[
\boxed{N=(A^4)\prod_i a_i
\le (A^4)\left\lfloor\frac{m^2}{4}\right\rfloor^2.}
\tag{9}
\]

If $N=1$, there is no exceptional circuit, so the assertion about minimal circuits is vacuous. No assumption on the Picard rank of $V$ or global generation of $A$ is needed.

**Proof.** Kodaira vanishing and Serre duality give

\[
H^i(V,\mathcal O_V(tA))=0
\qquad(1\le i\le3,\ t\in\mathbf Z).
\tag{10}
\]

For $t>-m$, write $tA=K_V+(t+m)A$ and apply Kodaira vanishing. For $t\le-m$, dualize to $(-m-t)A$, whose coefficient is nonnegative and hence lies in the first range.

Write $s=\sum_i a_i$ and

\[
F_j(t)=\bigoplus_{|J|=j+1}
\mathcal O_V\left(\left(t-\sum_{i\in J}a_i\right)A\right).
\]

The ordinary Koszul resolution of the complete-intersection ideal is

\[
0\longrightarrow F_3(t)\longrightarrow F_2(t)
\longrightarrow F_1(t)\longrightarrow F_0(t)
\longrightarrow\mathcal I_\Sigma(tA)\longrightarrow0.
\tag{11}
\]

Vanishing (10) makes $H^0(F_0(t))\to H^0(\mathcal I_\Sigma(tA))$ surjective for every integer $t$. More explicitly, if $K_1=\ker(F_0(t)\to\mathcal I_\Sigma(tA))$ and $K_2=\ker(F_1(t)\to K_1)$, then the obstruction lies in $H^1(K_1)\cong H^2(K_2)\cong H^3(F_3(t))=0$.

Consequently, the anticanonical section defining $Z$ can first be written $F=\sum_i g_i h_i$ with $h_i\in H^0((m-a_i)A)$. As in the quintic argument, its vanishing differential at every node and the independence of the $dg_i$ imply that every $h_i$ vanishes on $\Sigma$. Applying the same surjectivity again gives a symmetric quadratic expression

\[
F=g^{\mathsf t}M g,\qquad
M_{ij}\in H^0(V,(m-a_i-a_j)A).
\]

The determinant is a section of $(4m-2s)A$, nonzero at each node. A negative multiple of an ample divisor has no nonzero section, so $s\le2m$.

The same resolution and vanishing show

\[
H^1(\mathcal I_\Sigma(mA))
\cong\ker\left(H^4(F_3(m))\longrightarrow H^4(F_2(m))\right).
\tag{12}
\]

By Serre duality,

\[
H^4(F_3(m))^*=H^0((s-2m)A),\qquad
H^4(F_2(m))^*=\bigoplus_i H^0((s-a_i-2m)A).
\]

Thus degree-$mA$ evaluation has corank zero if $s<2m$, and corank one if $s=2m$. Here the cokernel of evaluation is $H^1(\mathcal I_\Sigma(mA))$, because $H^1(\mathcal O_V(mA))=0$.

Adjunction, the rationality of nodes, and the sequence $0\to K_V\to\mathcal O_V\to\mathcal O_Z\to0$ show that the small resolution is a strict Calabi–Yau threefold. Embedded anticanonical evaluation again lies in $R$, which is proper by projectivity of the small resolution. The zero-corank alternative is impossible. Therefore $s=2m$, $E=R$ is a hyperplane, and $k=1$. The determinant is now a nonzero constant, so a nonzero permutation term pairs the multiset of degrees under $a\mapsto m-a$. The self-complementary degree $m/2$, when it occurs, has even multiplicity because the other degrees occur in complementary pairs. Hence the four degrees can be partitioned into two pairs summing to $m$. Applying $a(m-a)\le\lfloor m^2/4\rfloor$ to both pairs proves (9). The circuit conclusion follows as before. $\square$

The bound in (9) depends on the ambient polarization and index. This note does not control these quantities by $c_2(X)\cdot H$ for a specified very ample divisor on the small resolution.

## Compact realization

Choose $(a,b)=(1,1),(1,2)$, or $(2,2)$. Let $G_a,U_b,H_{5-a},V_{5-b}$ be general homogeneous polynomials of the indicated degrees, and set

\[
Z=V(G_aH_{5-a}+U_bV_{5-b})\subset\mathbf P^4.
\tag{13}
\]

The surface $D=V(G_a,U_b)$ is smooth. The linear system of quintics in its ideal has base locus exactly $D$, so a general member is smooth away from $D$ by Bertini. On $D$, the singularity condition is exactly $H_{5-a}=V_{5-b}=0$. General choices make the intersection of these four polynomials transverse. They are therefore local coordinates at every singular point, where (13) has equation $xy+zw=0$. Thus the entire node scheme is the reduced complete intersection

\[
\Sigma=V(G_a,U_b,H_{5-a},V_{5-b}),\qquad
N=ab(5-a)(5-b).
\]

Blowing up the ideal of $D$ inside $Z$ gives a projective small resolution. Away from $\Sigma$, $D$ is Cartier on $Z$, so this blow-up is an isomorphism. At a node it is the standard smooth small resolution obtained by blowing up one ruling ideal $(x,z)$ in $xy+zw=0$, with exceptional curve $\mathbf P^1$. The resolution is crepant. Since a nodal quintic has rational singularities and $H^1(\mathcal O_Z)=H^2(\mathcal O_Z)=0$, its smooth resolution is a strict Calabi–Yau threefold. This proves existence in all three rows.

For the two cases $a=b$, there is also a convenient polarization calculation. The small resolution is the smooth complete intersection of bidegrees $(a,1)$ and $(5-a,1)$ in $\mathbf P^4\times\mathbf P^1$. Let $h$ and $\ell$ be the two hyperplane classes, and take the very ample divisor $H=(h+\ell)|_X$. Put $p=a(5-a)$, so $p=4$ or $6$. Then

\[
[X]=p h^2+5h\ell,\qquad
c_2(X)=(10-p)h^2+5h\ell,
\]

and integration in the product gives

\[
c_2(X)\cdot H=50+p(10-p)=74,\qquad
H^3=5+3p.
\]

| Node type | $N$ | $H^3$ | $c_2(X)\cdot H$ | Largest circuit |
| --- | ---: | ---: | ---: | ---: |
| $(1,1,4,4)$ | $16$ | $17$ | $74$ | $2$ |
| $(2,2,3,3)$ | $36$ | $23$ | $74$ | $2$ |

These are compact examples with the same specified very ample Chern pairing and different node counts, while every circuit still has size two. They do not demonstrate unbounded node count or unbounded circuit size at fixed pairing.

## Scope

For an arbitrary node configuration, a Cayley–Bacharach dependence among node evaluation functionals belongs to $E^\perp$, whereas the desired exceptional circuit belongs to $R$, and even $R=E$ does not identify these two kinds of support. The complete-intersection hypothesis supplies strong postulation information; the Hessian degree bound then forces the special codimension-one evaluation space in (6).

No step shows that the node scheme of a general anticanonical contraction is a global complete intersection. For quintics, [the Gorenstein node theorem](gorenstein-node-circuit.md) now extends the rank-one and two-element-circuit conclusions to every arithmetically Gorenstein entire node scheme, with the sharp bound $N\leq50$. A generic linear determinantal quintic realizes $50$ nodes outside the complete-intersection class. The degree-type classification above remains specific to complete intersections; arbitrary non-Gorenstein node schemes and general anticanonical ambient fourfolds remain outside the extension.
