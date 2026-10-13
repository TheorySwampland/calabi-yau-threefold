# A projective eighteen-node circuit on the rigid quotient

Date: 2026-10-14. Status: new explicit deduction from the accepted rigid-quotient geometry, pending independent review. The construction and smoothing below have direct proofs; the final finite enumeration is supplementary.

## Result

The rigid Calabi–Yau threefold $Z$ with Hodge pair $(36,0)$ has a projective small contraction of eighteen disjoint $(-1,-1)$ curves whose classes form a circuit. Their rank is seventeen, their entire relation space is one-dimensional, and its generator has full support. The contracted threefold has a projective smoothing $Y_t$ with

$$
\boxed{(h^{1,1}(Y_t),h^{2,1}(Y_t))=(19,1),\qquad S(Z)-S(Y_t)=16.}
$$

This improves the loss ten of the [twelve-node circuit](rigid-quotient-node-circuit.md) and the loss fifteen of the original twenty-seven-node transition. It supplies one larger actual circuit, not an unbounded sequence of transition losses.

## Geometric input

Use the notation and primary geometric construction recorded in [rigid-quotient-node-circuit.md](rigid-quotient-node-circuit.md). Thus $Z$ is the crepant resolution of $E_\zeta^3/\langle\zeta\rangle$, and [Filippini–Garbagnati, Proposition 3.3 and §5](https://arxiv.org/pdf/1102.1854#page=14), give a projective contraction of the twenty-seven disjoint coordinate curves $A^1_{jk},A^2_{ik},A^3_{ij}$ to ordinary double points. Every index ranges from one to three. Write $B_{ijk}$ for the exceptional planes of the quotient resolution and $F_2$ for the general fiber divisor of the map to the second elliptic quotient $\mathbf P^1$.

The intersection rules are

$$
F_2\cdot A^h=\begin{cases}1&h=2,\\0&h=1,3,\end{cases}
$$

and $B_{ijk}$ meets $A^1_{j'k'}$, $A^2_{i'k'}$, or $A^3_{i'j'}$ once precisely when the two displayed fixed indices agree. Otherwise its intersection is zero.

All homology relations are described by

$$
a_{jk}=u_j+v_k,\qquad b_{ik}=w_i-v_k,\qquad c_{ij}=-w_i-u_j,
\tag{1}
$$

subject to

$$
\sum_j u_j+\sum_k v_k=0,\qquad
\sum_i w_i-\sum_k v_k=0,
\tag{2}
$$

modulo $(u,v,w)\mapsto(u+t,v-t,w-t)$. These formulas follow from the independent $f_h,l_{ijk}$ classes in equation (10) of the primary paper; the full relation space has dimension six.

## Circuit and relation

Let $\mathcal S$ consist of all coordinate curves except the following nine:

$$
\mathcal J=
\{A^1_{j1}:j=1,2,3\}
\ \cup\ \{A^2_{13},A^2_{22},A^2_{31}\}
\ \cup\ \{A^3_{3j}:j=1,2,3\}.
\tag{3}
$$

Take $u=(0,0,0)$, $v=(0,1,-1)$, and $w=(-1,1,0)$. Equations (1)–(2) yield the relation $\sum a_{jk}A^1_{jk}+\sum b_{ik}A^2_{ik}+\sum c_{ij}A^3_{ij}=0$ with coefficient matrices

$$
(a_{jk})=\begin{pmatrix}0&1&-1\\0&1&-1\\0&1&-1\end{pmatrix},\qquad
(b_{ik})=\begin{pmatrix}-1&-2&0\\1&0&2\\0&-1&1\end{pmatrix},\qquad
(c_{ij})=\begin{pmatrix}1&1&1\\-1&-1&-1\\0&0&0\end{pmatrix}.
\tag{4}
$$

The eighteen nonzero entries are exactly the curves of $\mathcal S$.

To determine the whole relation space supported on $\mathcal S$, its coefficients on $\mathcal J$ must vanish. The three equations $a_{j1}=0$ force every $u_j=-v_1$. Use the gauge freedom to set $v_1=0$, so $u=0$. Equation (2) gives $v_3=-v_2$. Next, $b_{13}=b_{22}=0$ gives $w_1=v_3$ and $w_2=v_2$, and the second equation in (2) gives $w_3=0$. Thus every such relation is a scalar multiple of (4), and all remaining zero conditions in (3) hold automatically. Its full support proves that every proper subset of $\mathcal S$ is independent. Therefore $\mathcal S$ is an eighteen-element circuit of rank seventeen.

## Exposing divisor

Define the integral Cartier divisor

$$
L=3F_2-\sum_{i,j,k}B_{ijk}
+3\sum_j(B_{1j3}+B_{2j2})+12\sum_j B_{3j1}.
\tag{5}
$$

Equivalently, the coefficient of $B_{ijk}$ is $t_{ik}$, independently of $j$, where

$$
(t_{ik})=\begin{pmatrix}-1&-1&2\\-1&2&-1\\11&-1&-1\end{pmatrix}.
$$

The intersection rules give $L\cdot A^1_{jk}=\sum_i t_{ik}$, $L\cdot A^2_{ik}=3+3t_{ik}$, and $L\cdot A^3_{ij}=\sum_k t_{ik}$. Consequently the three degree matrices are

$$
(L\cdot A^1_{jk})=\begin{pmatrix}9&0&0\\9&0&0\\9&0&0\end{pmatrix},\qquad
(L\cdot A^2_{ik})=\begin{pmatrix}0&0&9\\0&9&0\\36&0&0\end{pmatrix},\qquad
(L\cdot A^3_{ij})=\begin{pmatrix}0&0&0\\0&0&0\\9&9&9\end{pmatrix}.
\tag{6}
$$

Thus $L$ is nef relative to the original twenty-seven-curve contraction and has degree zero exactly on $\mathcal S$. Since that morphism is birational, $L$ is relatively big. Relative basepoint-freeness on the smooth $K$-trivial source gives a projective intermediate contraction of exactly these eighteen curves. A suitable multiple, after adding a sufficiently positive pullback from the original projective target, is globally generated. The eighteen contracted singularities are ordinary double points, and the intermediate target is smooth elsewhere.

## Smoothing

The entire exceptional locus has the full-support relation (4), so the node-smoothing criterion and unobstructedness apply in the form of [Rollenske–Thomas, Theorems 1.2–1.3](https://arxiv.org/pdf/0810.0141#page=2). The nodal target has $H^2(\mathcal O)=0$, and its ample line bundle extends to a small smoothing; the smoothing is projective. With $N=18$ and exceptional rank $r=17$, the conifold formulas give

$$
h^{1,1}(Y_t)=36-r=19,\qquad
h^{2,1}(Y_t)=0+N-r=1,
$$

and $2r-N=16$. No relation supported on a proper part of the contracted locus is used.

## Finite enumeration

The supplementary script [coordinate-curve-circuit.py](coordinate-curve-circuit.py) enumerates circuits within these original twenty-seven classes. After choosing a gauge, equations (1)–(2) give a $27\times6$ integer matrix $G$ taking relation parameters to curve coefficients. For a circuit with support $\mathcal S$, its zero-coordinate rows $G_{\mathcal J}$ have rank five. Hence some five of those rows determine the relation line. Enumerating the $\binom{27}{5}=80730$ five-row subsets and deduplicating the resulting primitive vectors is exhaustive.

The exact enumeration gives:

| Circuit size | Number of supports | Projectively exposed |
| --- | ---: | ---: |
| $12$ | $36$ | $36$ |
| $18$ | $135$ | $135$ |
| $22$ | $432$ | $0$ |

Run it from the research unit with `uv run --with numpy python work/coordinate-curve-circuit.py`; append `--json /tmp/circuit.json` to save all witnesses. Integer overflow bounds, exact division, cofactor identities, and positive certificates are checked. No floating-point rank or feasibility decision enters the result.

A degree vector exposing a support must be zero there, strictly positive on its complement, and annihilate all relations. In matrix form its nonzero entries must satisfy $G_{\mathcal J}^{\mathsf T}\lambda=0$. Every size-twenty-two complement consists of five independent rows, so even a nonzero $\lambda$ is impossible. The other supports admit positive rational certificates checked exactly by the script; clearing denominators realizes Cartier divisors because rational cohomology and numerical curve classes agree here by Poincaré duality and the Lefschetz $(1,1)$ theorem. The same relative contraction argument then applies.

The size-twenty-two obstruction also survives flopping any subset of the original disjoint curves, whenever the resulting small resolution is projective. Each such circuit has rank twenty-one, equal to the rank of the entire twenty-seven-curve configuration. A divisor vanishing on its twenty-two curves therefore vanishes on all twenty-seven. Flops only reverse the corresponding numerical curve classes under the natural divisor identification, leaving these spans unchanged. Hence no projective small resolution of this same nodal target can expose precisely a twenty-two-element circuit.

Accordingly eighteen is the largest projectively exposed circuit in this particular configuration, as a reproducible finite computation. The explicit eighteen-node construction above does not depend on exhaustive enumeration. This computation makes no assertion about other curves on $Z$, other Calabi–Yau threefolds, or contractions with higher-dimensional relation spaces.
