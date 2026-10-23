# A socle-five high-syzygy barrier

Date: 2026-10-23. Status: new algebraic deduction with an explicit family and Koszul-cycle proof, pending separate mathematical review. Artinian Gorenstein duality, socle degree five, generation in degrees at most three, and arbitrarily many linear generators do not by themselves bound the degree-eight or degree-nine first-syzygy counts. The examples are not asserted to be Artinian reductions of normal Calabi–Yau section rings. The conclusion concerns graded Betti numbers, not dimensions of cotangent obstruction spaces.

## Result

For every pair of integers $a,c\ge1$, there is a connected graded Artinian Gorenstein $\mathbf C$-algebra $Q$ with socle degree five, exactly $a$ minimal generators of weight one, $a+c$ of weight two, and $c$ of weight three, such that its minimal weighted polynomial presentation $P\twoheadrightarrow Q$ satisfies

$$
\boxed{
\dim_{\mathbf C}\operatorname{Tor}_2^P(Q,\mathbf C)_8\ge ac,
\qquad
\dim_{\mathbf C}\operatorname{Tor}_2^P(Q,\mathbf C)_9\ge ac.
}
\tag{1}
$$

In particular both counts are unbounded even with exactly one cubic generator. Perfect complementary-degree multiplication pairings remain valid throughout the family.

## The connected sum

Take the following graded complete-intersection algebras:

$$
A_i=\mathbf C[x_i,y_i]/(x_i^2,y_i^3),
\qquad \deg x_i=1,\quad\deg y_i=2,
\qquad 1\le i\le a,
\tag{2}
$$

$$
B_j=\mathbf C[u_j,v_j]/(u_j^2,v_j^2),
\qquad \deg u_j=2,\quad\deg v_j=3,
\qquad 1\le j\le c.
\tag{3}
$$

Their respective socle generators are $x_iy_i^2$ and $u_jv_j$, all of degree five. Form their fibre product over the residue field, and quotient by the differences of these socle generators. Denote the common socle class by $s$. This is the graded connected sum $Q$.

More explicitly, $Q$ has the following homogeneous basis:

| Degree | Basis |
| --- | --- |
| $0$ | $1$ |
| $1$ | $x_i$ |
| $2$ | $y_i,u_j$ |
| $3$ | $x_iy_i,v_j$ |
| $4$ | $y_i^2$ |
| $5$ | $s$ |

Within each block multiplication is inherited from (2) or (3), with $x_iy_i^2=u_jv_j=s$. Products of positive-degree elements from different blocks vanish, and every positive-degree element annihilates $s$. This construction is associative because the socle differences form an ideal in the associative fibre product.

The degree-one and degree-four bases pair by $x_i y_k^2=\delta_{ik}s$. The degree-two and degree-three bases pair by

$$
y_i(x_ky_k)=\delta_{ik}s,
\qquad u_jv_l=\delta_{jl}s.
\tag{4}
$$

Together with $1\cdot s=s$, these give perfect pairings $Q_d\times Q_{5-d}\to\mathbf C s$. Hence $Q$ is Gorenstein with one-dimensional socle in degree five. Its Hilbert series is

$$
\operatorname{Hilb}_Q(z)
=1+az+(a+c)z^2+(a+c)z^3+az^4+z^5.
\tag{5}
$$

The displayed $x_i,y_i,u_j,v_j$ are a minimal generating set. In particular the $v_j$ remain independent modulo products of positive-degree elements of total degree three, which are spanned by the $x_iy_i$.

## Dual Koszul description

Let $z_1,\ldots,z_e$ denote this minimal generating set, let $w_p=\deg z_p$, and put

$$
e=2a+2c,
\qquad W=\sum_pw_p=3a+5c,
\qquad P=\mathbf C[z_1,\ldots,z_e].
$$

The variable Koszul complex $K_\bullet(Q)$ computes $\operatorname{Tor}^P_\bullet(Q,\mathbf C)$. Multiplication followed by the socle trace, combined with the exterior pairing, gives perfect pairings of complexes between internal degrees $n$ and $5+W-n$. The Koszul differentials are adjoint up to their usual signs. Finite-dimensional linear algebra therefore gives

$$
\dim H_2(K)_n=\dim H_{e-2}(K)_{5+W-n}.
\tag{6}
$$

One may describe the right side using arrays indexed by omitted variables. After consistent choices of exterior signs, the relevant part is

$$
D_n^1\longrightarrow D_n^2\longrightarrow D_n^3,
\qquad
D_n^p=
\bigoplus_{i_1<\cdots<i_p}
Q_{5-n+w_{i_1}+\cdots+w_{i_p}}.
\tag{7}
$$

The degree-two cohomology of (7) has dimension equal to the left side of (6). For an alternating array $b_{pq}$, the cycle condition is

$$
z_p b_{qr}-z_q b_{pr}+z_r b_{pq}=0
\quad(p,q,r\text{ distinct}).
\tag{8}
$$

A boundary has the form

$$
b_{pq}=z_p h_q-z_q h_p,
\qquad h_p\in Q_{5-n+w_p}.
\tag{9}
$$

This description uses the actual multiplication in $Q$. Perfect pairings alone do not specify its kernels.

## Degree-nine cycle

Fix $i,j$. For $n=9$, define an alternating array $b^{ij}$ by

$$
b^{ij}_{y_i,v_j}=x_i,
\qquad b^{ij}_{pq}=0
\text{ on every other unordered pair}.
\tag{10}
$$

The degree condition is $x_i\in Q_{5-9+2+3}=Q_1$. In any potentially nonzero term of (8), the third variable is distinct from $y_i,v_j$. The element $x_i$ annihilates every such variable: its product with $x_i$ is zero, and every remaining possibility belongs to another block. Thus (10) is a cycle.

There are no boundaries because $Q_{5-9+w_p}=0$ for every $w_p\le3$. The $ac$ arrays in (10) are linearly independent, proving the second inequality of (1).

## Degree-eight cycle

For the same pair $i,j$, now define

$$
b^{ij}_{x_i,v_j}=x_i,
\qquad b^{ij}_{y_i,v_j}=y_i,
\qquad b^{ij}_{pq}=0
\text{ on all other unordered pairs}.
\tag{11}
$$

These entries have the required degrees $Q_{5-8+1+3}=Q_1$ and $Q_{5-8+2+3}=Q_2$. On the triple $(x_i,y_i,v_j)$, equation (8) reads $x_iy_i-y_ix_i=0$. Every other potentially nonzero term is a cross-block product and vanishes. Hence (11) is a cycle.

For $n=8$, the only possible nonzero $h_p$ in (9) are constants $h_{v_j}=\lambda_j$. Such a boundary has

$$
b_{u_j,v_j}=\lambda_j u_j.
\tag{12}
$$

Every linear combination of the cycles (11) has zero entry on every pair $(u_j,v_j)$. Since $u_j\ne0$, equation (12) forces all $\lambda_j=0$ if that combination is a boundary. The cycles (11) themselves are linearly independent by their entries on $(x_i,v_j)$. Their classes therefore give $ac$ independent elements, proving the first inequality of (1).

## Consequence for the remaining obstruction question

The degree-nine cutoff for first syzygies in the current section-ring argument does not make the last two Betti strands uniformly small on the basis of socle degree and generator weights alone. The family has large degree-eight and degree-nine strands even though $Q_1\ne0$ and the number of cubic generators is fixed. The surviving cycles exploit cross-block annihilators, which are compatible with Gorenstein duality.

For an actual section ring with first-syzygy shifts at most nine, the presentation formula still gives the computable upper estimate

$$
\dim T_R^2(-8)
\le \beta_{2,8}(R)+\dim R_1\,\beta_{2,9}(R).
\tag{13}
$$

Only generators of degrees eight and nine can have nonzero images under a degree-$-8$ map to $R$. However, (13) is an upper estimate. The correct obstruction module uses first syzygies modulo Koszul syzygies, followed by the quotient by relation changes, as in [the cotangent presentation formula](section-ring-negative-cotangent-degree-bound.md#passage-to-the-full-cotangent-cohomology). The cycles above prove lower bounds on the Betti numbers of $Q$; they prove no lower bound on $T_Q^2(-8)$, no nonzero primary obstruction, and no inequality between $\dim T_R^1(-4)$ and $\dim T_R^2(-8)$.

No normal domain or Calabi–Yau section ring realizing these reductions has been constructed. Additional geometric Hilbert-series constraints and the actual multiplication structure of such a section ring remain available; this note does not exclude an argument using them. Its precise negative result is that abstract socle-five duality and the stated generator-weight constraints leave the two relevant high syzygy counts unbounded. A weight-four improvement still needs further control of the quotient by Koszul syzygies or of the primary quadratic obstruction map.
