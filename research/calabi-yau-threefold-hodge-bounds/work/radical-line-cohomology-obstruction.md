# Cohomology of a radical line bundle

Date: 2026-10-14. Status: deduction and explicit test example; internally checked and frozen; pending separate independent review.

## Residual consequence

Use the prime-free residual hypotheses of [the radical-vanishing note](canonical-radical-vanishing.md), including the smooth simply connected crepant source. Write

$$
R=\operatorname{rad}q_D,\qquad q_D(U,V)=DUV,\qquad \alpha=DH
$$

for an ample Cartier divisor $H$. Let $M$ be a Cartier divisor whose nonzero numerical class belongs to $R$. The accepted numerical identities give

$$
M^3=c_2(X)g^*M=0,\qquad \alpha M=0.
$$

The [movable-class criterion](canonical-boundary-movable-class.md) puts $\alpha$ in the interior of the movable curve cone. Hence, for every nonzero integer $k$,

$$
H^0(Y,\mathcal O_Y(kM))=0.
\tag{1}
$$

Indeed, a section with a nonempty zero divisor would give a nonzero effective class of zero $\alpha$-degree, and a section with empty zero divisor would make $kM$ linearly trivial.

The [boundary tangent-stability theorem](canonical-boundary-tangent-stability.md) also gives, for $r\ge1$ and every integer $k$,

$$
H^0\!\left(Y,\operatorname{Sym}^{[r]}\mathcal T_Y\otimes\mathcal O_Y(kM)\right)
=H^0\!\left(Y,\operatorname{Sym}^{[r]}\Omega_Y^{[1]}\otimes\mathcal O_Y(kM)\right)=0.
\tag{2}
$$

Twisting by a line bundle of zero $\alpha$-degree preserves stability and slope zero. A nonzero section would give a rank-one subsheaf of slope zero, contradicting stability.

Rationality of canonical singularities and Riemann–Roch on the crepant source yield $\chi(Y,\mathcal O_Y(kM))=0$. Serre duality, using $K_Y\sim0$, and (1) therefore give only

$$
\boxed{h^1(Y,kM)=h^2(Y,kM)=h^1(Y,-kM)\qquad(k\ne0).}
\tag{3}
$$

Here $h^i(Y,L)$ abbreviates $\dim H^i(Y,\mathcal O_Y(L))$. The following example shows that this common value can grow quadratically even when the numerical identities, the absence of $D$-trivial primes, simple connectedness, cohomological $1$-ampleness, and (2) all hold. It does not satisfy the residual conditions $c_2(Y)D=0$ and nonsemiampleness of $D$.

## Example

Let

$$
P=\mathbf P^1\times\mathbf P^1\times\mathbf P^2,
\qquad Y\in|\mathcal O_P(2,2,3)|
$$

be a general smooth hypersurface. Denote the restricted hyperplane classes by $A,B,C$, and set

$$
D=A+B,\qquad M=A-B,\qquad H=A+B+C.
$$

Adjunction gives $K_Y\sim0$. Lefschetz gives $\pi_1(Y)=0$ and $\operatorname{Pic}(Y)=\mathbf ZA\oplus\mathbf ZB\oplus\mathbf ZC$. In particular, $Y$ is a smooth simply connected Calabi–Yau threefold with zero augmented irregularity, and the tangent-stability theorem applies.

The projection

$$
\pi:Y\longrightarrow S=\mathbf P^1\times\mathbf P^1
$$

has plane cubic fibres. For general $Y$, the ten coefficients of the fibre cubic, which are sections of $\mathcal O_S(2,2)$, have no common zero: vanishing of all ten at a prescribed point gives ten independent linear conditions, while $\dim S=2$. Every fibre is consequently one-dimensional, and $\pi$ is flat. Thus $D=\pi^*\mathcal O_S(1,1)$ is semiample with $\nu(D)=2$. No prime divisor is $D$-trivial, since such a prime would have to lie in a fibre of $\pi$.

Moreover, $D$ is cohomologically $1$-ample. For a coherent sheaf $\mathcal F$, relative dimension one gives $R^q\pi_*\mathcal F=0$ for $q>1$. The projection formula, Serre vanishing on $S$, and the Leray spectral sequence then give

$$
H^i(Y,\mathcal F\otimes\mathcal O_Y(mD))=0
\qquad(i\ge2,\ m\gg0).
$$

One can also arrange that $D$ restricts amply to a smooth member of $|H|$. A general ambient member of $|\mathcal O_P(1,1,1)|$ cuts a line $\ell_s$ in each $\mathbf P^2$ fibre: its three coefficients in $H^0(S,\mathcal O_S(1,1))$ have no common zero. For a prescribed $s$, requiring the cubic defining $Y$ to contain $\ell_s$ imposes four independent linear conditions. Since $\dim S=2$, a general $Y$ contains none of these lines. The resulting smooth surface in $|H|$ is finite of degree three over $S$, so its restriction of $D$ is ample.

## Intersection and cohomology

In the ambient Chow ring, $A^2=B^2=C^3=0$ and $\int_P ABC^2=1$. Consequently, on $Y$,

$$
ABC=3,\qquad AC^2=BC^2=2,\qquad DM=0,
$$

and

$$
D^3=M^3=0,\qquad D^2H=6,\qquad M^2H=-6.
$$

The matrix of $q_D$ in the basis $A,B,C$ is

$$
\begin{pmatrix}
0&0&3\\
0&0&3\\
3&3&4
\end{pmatrix},
$$

so $R=\mathbf R M$. The anticanonical hypersurface formula gives

$$
c_2(Y)=4AB+6AC+6BC+3C^2,
$$

and therefore

$$
c_2(Y)A=c_2(Y)B=24,\qquad c_2(Y)C=36.
$$

In particular,

$$
\boxed{M^3=c_2(Y)M=0,\qquad c_2(Y)D=48.}
\tag{4}
$$

For $k\ge2$, the hypersurface sequence is

$$
0\longrightarrow\mathcal O_P(k-2,-k-2,-3)
\longrightarrow\mathcal O_P(k,-k,0)
\longrightarrow\mathcal O_Y(kM)\longrightarrow0.
$$

By the Künneth formula, the middle ambient bundle has only $H^1$, of dimension $(k+1)(k-1)$, and the left ambient bundle has only $H^3$, of the same dimension. The long exact sequence yields

$$
\boxed{h^0(Y,kM)=h^3(Y,kM)=0,\qquad
h^1(Y,kM)=h^2(Y,kM)=k^2-1\quad(k\ge2).}
\tag{5}
$$

For $k=1$, all four cohomology groups vanish. Serre duality gives the same dimensions for $-k$. Thus the equality (3) cannot by itself be improved to vanishing or to a bound independent of $k$.

## Extension

Equation (5) gives

$$
\operatorname{Ext}^1(\mathcal O_Y(-M),\mathcal O_Y(M))
=H^1(Y,2M)\cong\mathbf C^3.
$$

Choose a nonzero extension class and the corresponding vector bundle

$$
0\longrightarrow\mathcal O_Y(M)\longrightarrow\mathcal F
\longrightarrow\mathcal O_Y(-M)\longrightarrow0.
\tag{6}
$$

Its Chern classes and discriminant are

$$
c_1(\mathcal F)=0,\qquad c_2(\mathcal F)=-M^2=2AB,
\qquad\Delta(\mathcal F)=4c_2(\mathcal F)=8AB.
$$

Hence

$$
c_2(\mathcal F)D=\Delta(\mathcal F)D=0,
\qquad c_2(\mathcal F)H=6,\qquad\Delta(\mathcal F)H=24.
\tag{7}
$$

For any ample $H'$, both line bundles in (6) have slope zero for $\alpha'=DH'$, since $DM=0$. Thus $\mathcal F$ is strictly $\alpha'$-semistable. It is nonflat, as its nonzero real Chern class in (7) already shows.

The same extension is stable for nearby ample polarizations on one side of the boundary. Put

$$
H_0=2A+B+C,\qquad L_\varepsilon=D+\varepsilon H_0,
\qquad0<\varepsilon<\frac13,
$$

with $\varepsilon$ rational. Then $L_\varepsilon$ is ample, $MH_0^2=-6$, and

$$
ML_\varepsilon^2=-6\varepsilon^2<0.
$$

To test stability, take a saturated rank-one subsheaf $\mathcal K\subset\mathcal F$. It is a line bundle, since $Y$ is smooth and $\mathcal F$ is locally free. If its composite with the quotient in (6) is zero, then $\mathcal K=\mathcal O_Y(M-B)$ for an effective divisor $B$, and its $L_\varepsilon^2$-slope is negative. Otherwise

$$
\mathcal K=\mathcal O_Y(-M-B)
$$

for an effective divisor $B$. Here $B\ne0$, since $B=0$ would split (6). The movable-class criterion and integrality give $DH_0B\ge1$. Nefness and effectivity imply

$$
BL_\varepsilon^2
=BD^2+2\varepsilon BDH_0+\varepsilon^2BH_0^2
\ge2\varepsilon.
$$

Consequently

$$
c_1(\mathcal K)L_\varepsilon^2
\le6\varepsilon^2-2\varepsilon<0.
$$

This proves $L_\varepsilon^2$-stability of $\mathcal F$. Its discriminant has positive ample pairing, namely $\Delta(\mathcal F)L_\varepsilon=24\varepsilon$, in agreement with (7).

## Limit

The example rules out a vanishing argument that uses only $M\in R$, $M^3=c_2(Y)M=0$, the interior movable class $DH$, tangent symmetric-power stability, simple connectedness, and cohomological $1$-ampleness. Its extensions also rule out a flatness implication from boundary discriminant vanishing, boundary semistability, and stability along a ray of ample polarizations approaching the boundary.

It does not refute any assertion that additionally requires $c_2(Y)D=0$ or nonsemiampleness of $D$: both fail here. Nor does the extension refute a flatness statement requiring stability at the boundary itself, since $\mathcal O_Y(M)$ has slope zero there. The calculation isolates a missing use of the genuinely residual hypotheses; it does not construct a residual counterexample or settle the Hodge-bound problem.
