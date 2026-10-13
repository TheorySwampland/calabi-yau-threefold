# Mixed four conifold components can have positive outer energy

Date: 2026-10-14. This gives an explicit integral four-transvection tuple with finite-order node and locally compatible CY polarization signs, and constructs real polarized CY-type variations with that local data and positive outer energy. The constructed variation is not identified with the integral tuple or with a transported cluster of the [ten-puncture family](period-mum-content-counterfamily.md).

The result isolates a genuine limitation of a small-cluster strategy: three conifold generators always fix a vector, but four independent generators need not. Even a finite node of order ten can allow a component with positive outer energy. The six standard adjacent clusters crossing the prefix–tail cut are much more constrained; their exact calculation appears at the end.

## Four factor restriction

Let \(L\) be a unimodular symplectic lattice of rank four, and let

\[
Q=\tau_{v_1}\tau_{v_2}\tau_{v_3}\tau_{v_4},
\qquad \tau_v=I+vv^tJ,
\]

where the four integral vectors are independent. The transvection determinant identity gives

\[
\det(Q-I)=\det(v_1\ v_2\ v_3\ v_4)^2=D^2>0.
\tag{1}
\]

If \(Q\) is quasi-unipotent, its characteristic polynomial is a reciprocal product of cyclotomic polynomials of total degree four. Since (1) excludes eigenvalue one, the square condition leaves exactly the following possibilities.

| Characteristic polynomial | \(D^2\) | \(\operatorname{tr}Q\) |
| --- | --- | --- |
| \(\Phi_{10}\) | \(1\) | \(1\) |
| \(\Phi_{12}\) | \(1\) | \(0\) |
| \(\Phi_3^2\) | \(9\) | \(-2\) |
| \(\Phi_4^2\) | \(4\) | \(0\) |
| \(\Phi_6^2\) | \(1\) | \(2\) |
| \(\Phi_2^2\Phi_6\) | \(4\) | \(-1\) |
| \(\Phi_2^4\) | \(16\) | \(-4\) |

Repeated cyclotomic factors in this list do not imply finite order: they can support nontrivial Jordan blocks. The first two polynomials are square-free, so their matrices have finite orders ten and twelve respectively.

## Integral tuple with finite node

Take \(L=\mathbf Z^4\), now in the ordered basis \(v_1,v_2,v_3,v_4\), with alternating matrix

\[
B=\begin{pmatrix}
0&-3&-3&-2\\
3&0&-2&-3\\
3&2&0&-2\\
2&3&2&0
\end{pmatrix}.
\tag{2}
\]

Its Pfaffian is one, so this is a unimodular symplectic lattice and is integrally isomorphic to the usual standard lattice. Each basis vector is primitive. Put

\[
T_i=I+e_i e_i^tB,
\qquad Q=T_1T_2T_3T_4.
\]

Thus all four factors are primitive unit transvections of the same positive sign. Direct multiplication gives

\[
Q=\begin{pmatrix}
3&6&5&1\\
-1&0&0&1\\
-1&-4&-3&-2\\
2&3&2&1
\end{pmatrix},
\qquad
R=Q^{-1}=\begin{pmatrix}
1&3&3&2\\
-3&-8&-7&-3\\
3&7&6&2\\
1&4&3&2
\end{pmatrix}.
\tag{3}
\]

Both characteristic polynomials are

\[
p(x)=\Phi_{10}(x)=x^4-x^3+x^2-x+1,
\qquad Q^5=-I.
\tag{4}
\]

The product-one tuple \((T_1,T_2,T_3,T_4,R)\) therefore has four positive conifolds and a finite-order node. It has no fixed vector: a vector fixed by every \(T_i\) pairs trivially with every basis vector and is zero. In fact the representation is irreducible. Every nonzero invariant subspace contains some \(e_i\), and the connected nonzero pairing graph of (2) then forces it to contain every \(e_j\).

This tuple is not of the usual positive-definite \(A_4\) Seifert type. The symmetric matrix with diagonal entries two and off-diagonal entries \(-B_{ij}\) for \(i<j\) is

\[
H=\begin{pmatrix}
2&3&3&2\\
3&2&2&3\\
3&2&2&2\\
2&3&2&2
\end{pmatrix}.
\]

Its characteristic polynomial is

\[
(x^2-9x-5)(x^2+x-1),
\]

so its signature is \((2,2)\). The finite node characteristic polynomial alone therefore does not identify this tuple with a genus-two polynomial-pencil tuple.

## Exact polarization sign

Use \(S=-B\) and the [existing polarization convention](period-local-polarization.md#convention)

\[
i^{p-q}S(z,\overline z)>0.
\tag{5}
\]

For a root \(\lambda\) of \(p\), an eigenvector of \(R\) is

\[
z(\lambda)=
\begin{pmatrix}
-\lambda^3-3\lambda+3\\
3\lambda^2-1\\
-3\lambda^2+\lambda-1\\
-\lambda^2+\lambda+2
\end{pmatrix}.
\tag{6}
\]

The second coordinate cannot vanish at a root on the unit circle, so this vector is nonzero. Since \(\overline\lambda=\lambda^{-1}\), reduction modulo \(p\) gives

\[
S\bigl(z(\lambda),\overline{z(\lambda)}\bigr)
=\lambda^3-17\lambda^2+18\lambda-9.
\tag{7}
\]

Write \(\lambda=e^{-2\pi i\alpha}\), fixing the parabolic-weight convention. At the two smaller weights,

\[
\begin{aligned}
iS(z,\overline z)\big|_{\alpha=1/10}
&=\frac{\sqrt{2}\sqrt{5-\sqrt5}}2(5-4\sqrt5)<0,\\
iS(z,\overline z)\big|_{\alpha=3/10}
&=\frac{\sqrt{2}\sqrt{5+\sqrt5}}2(5+4\sqrt5)>0.
\end{aligned}
\tag{8}
\]

Complex conjugation reverses these signs. Thus the four weights \(1/10,3/10,7/10,9/10\) have signs \((-,+,-,+)\) for \(iS(z,\overline z)\). Assigning them respectively to

\[
(3,0),\quad(2,1),\quad(1,2),\quad(0,3)
\tag{9}
\]

satisfies (5). Pairings between nonreciprocal eigenspaces vanish because \(R\) preserves \(S\). Consequently (9) is a polarized pure Hodge structure fixed by the finite node monodromy. Each of the four positive transvections also admits the standard local polarized conifold model with the same sign \(S=-B\).

These are compatible local polarized data. They do not by themselves supply one global horizontal filtration for the tuple (3).

## Real variation with the same local data

The finite-node alternative does admit global real CY-type variations. The following construction works on any projective line with four distinct conifold points \(D=p_1+\cdots+p_4\) and one further point \(p\).

Let \(\pi:X\to\mathbf P^1\) be the root stack of order \(m\) at \(p\), and let \(P\) denote its root divisor, so that \(mP=\pi^*p\) and \(\deg P=1/m\). Choose either

\[
(m,k)=(10,3)\quad\text{or}\quad(12,5).
\tag{10}
\]

Take

\[
L=\mathcal O_X(P),\qquad
M=\pi^*\mathcal O_{\mathbf P^1}(1)\otimes\mathcal O_X(kP),
\qquad K=K_X(\log D).
\]

Here \(K=\pi^*\mathcal O(2)\otimes\mathcal O_X((m-1)P)\). There are nonzero sections

\[
\alpha\in H^0(X,ML^{-1}K),\qquad
\beta\in H^0(X,M^{-2}K)
\]

with exact divisors

\[
\operatorname{div}\alpha=D+(k-2)P,
\qquad
\operatorname{div}\beta=(m-1-2k)P.
\tag{11}
\]

Indeed, \(ML^{-1}K=\pi^*\mathcal O(4)\otimes\mathcal O_X((k-2)P)\), and \(M^{-2}K=\mathcal O_X((m-1-2k)P)\). Both residual exponents are nonnegative in (10).

Use the symplectic graded chain

\[
E=L\oplus M\oplus M^{-1}\oplus L^{-1},
\qquad
\theta=
\begin{pmatrix}
0&0&0&0\\
\alpha&0&0&0\\
0&\beta&0&0\\
0&0&\alpha&0
\end{pmatrix}.
\tag{12}
\]

Its orbifold, equivalently parabolic, degrees are

\[
(A,B,-B,-A)
=\left(\frac1m,1+\frac{k}{m},-1-\frac{k}{m},-\frac1m\right).
\tag{13}
\]

The generic Higgs operator is a single Jordan block. Its three proper saturated invariant subbundles are the terminal sums, of degrees

\[
-\frac1m,
\qquad -1-\frac{k+1}{m},
\qquad -\frac1m.
\tag{14}
\]

All are negative, so (12) is stable. Applying the filtered tame harmonic correspondence, and the symplectic real-structure construction in [the global real Hodge construction](period-higgs-realization.md#real-structure-and-polarization), produces an irreducible real polarized weight-three VHS of Hodge numbers \((1,1,1,1)\). The correspondence used here is Simpson's [*Harmonic bundles on noncompact curves*](https://www.ams.org/journals/jams/1990-03-03/S0894-0347-1990-1040197-8/), with rational parabolic weights; the root stack is a convenient description of those weights, not an extra compactness assumption.

At each point of \(D\), only the middle logarithmic residue survives, giving a positive conifold. On a local uniformizing coordinate at \(P\), the ordinary Higgs-arrow vanishing orders are

\[
(k-2,m-1-2k,k-2)
=\begin{cases}
(1,3,1),&m=10,\\
(3,1,3),&m=12.
\end{cases}
\tag{15}
\]

Thus the variation extends over that uniformizing disk. The node is finite, with weights

\[
\frac1m(1,k,m-k,m-1)
\tag{16}
\]

in successive Hodge types. Its characteristic polynomial is \(\Phi_{10}\) or \(\Phi_{12}\), respectively. In the first case the signed eigenspace data agree with (8)–(9).

Parabolic Chern–Weil gives positive outer and middle energies

\[
\mathcal E_{3,0}=A=\frac1m,
\qquad
\mathcal E_{2,1}=A+B=1+\frac{k+1}{m}.
\tag{17}
\]

For \(m=10\), the underlying Deligne Hodge lines on the coarse projective line have degrees \((0,1,-2,-1)\), and weights \((1,3,7,9)/10\) at \(p\). For \(m=12\) the same underlying degrees have weights \((1,5,7,11)/12\). No invariant integral lattice or specified global monodromy tuple is supplied by the harmonic correspondence. In particular, the integral tuple (3) and the real construction (12) have matching local data for \(m=10\), but their global representations have not been identified.

## Standard crossing cluster

For the ten-puncture tuple, abbreviate \(u=b_n+w\), \(c=2b_n+w\). The six adjacent clusters of two, three, or four conifolds crossing the displayed cut \(d\mid r\) have the following exact characteristic polynomials.

| Cluster | Characteristic polynomial | Quasi-unipotence for integer \(n\ge1\) |
| --- | --- | --- |
| \(d,r\) | \((x-1)^4\) | Every \(n\) |
| \(c,d,r\) | \((x-1)^2[x^2+(4n^2-4n+3)x+1]\) | Never |
| \(d,r,s\) | \((x-1)^2(x^2+8x+1)\) | Never |
| \(u,c,d,r\) | \(x^4-(n^2-3n-3)x^3+(2n^2-6n-7)x^2-(n^2-3n-3)x+1\) | Only \(n=4\), with polynomial \(\Phi_{10}\) |
| \(c,d,r,s\) | \(x^4+(4n^2+14n+137)x^3+(28n^2-88n-251)x^2+(4n^2+14n+137)x+1\) | Never |
| \(d,r,s,r+s\) | \((x-1)^2(x^2-3x+1)\) | Never |

For the independent cluster \(u,c,d,r\), (1) gives \(D^2=1\). Comparison with the cyclotomic list reduces its quasi-unipotence to \(n^2-3n-3\in\{0,1,2\}\), which has the single positive integral solution \(n=4\). For every other nonunipotent row, the displayed quadratic or its trace excludes roots entirely on the unit circle.

The surviving unbounded-\(n\) cluster \(d,r\) fixes a plane, so its normalized components have zero outer energy by the [fixed-vector lemma](period-component-energy.md#fixed-vector-lemma). Its complement, however, has image equal to the full group \(\Gamma_n\): the three remaining tail generators recover

\[
\tau_r=(\tau_s\tau_{r+s}\tau_{2r+s})^{-1},
\]

and the node product \(\tau_d\tau_r\) then recovers \(\tau_d\). In a two-component degeneration with these marked complementary generators retained, normalized convergence would force every fixed-word trace to stay bounded, contradicting

\[
\operatorname{tr}(\tau_{a_n}\tau_d)=4-n^2.
\tag{18}
\]

Thus such a complement would need further degeneration or changing internal markings before this particular trace obstruction could be evaded. The argument does not control arbitrary transported peripheral vectors, and no occurrence of (3) in those braid orbits is proved.

## Verification and scope

The [symbolic certificate](period-mixed-four-cluster.py) verifies (2)–(8), the complete cyclotomic list, and the six standard cluster characteristic polynomials. Run it with

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-mixed-four-cluster.py
```

The analytic construction proves that a four-conifold component with finite node can carry positive outer energy. The unresolved step for the original ten-puncture family is to identify or exclude such component representations after parameter-dependent transport and degeneration. Neither the explicit integral tuple nor the real construction establishes that identification or bounds the original MUM-content parameter.
