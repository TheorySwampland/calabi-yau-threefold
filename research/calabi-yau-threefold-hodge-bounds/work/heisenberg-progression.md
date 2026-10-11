# Degree congruence on the second Heisenberg quotient

Date: 2026-10-12.

Status: the integral lattice and intersection calculations below are derived here, with a complete argument recorded for independent review. They concern one fixed quotient model and do not exclude the partner progression on other Calabi–Yau threefolds.

## Result

Let $f:Y\to W=T/G$ be the second Heisenberg quotient resolution used in [heisenberg-chern.md](heisenberg-chern.md). If $H$ is any ample integral divisor on $Y$ with $c_2(Y)\cdot H=12$, then its exceptional plane degrees are a permutation of $(1,2,3)$ and

\[
\boxed{H^3=18m^3-12\quad\text{for an integer }m,\qquad H^3\not\equiv0\pmod7.}
\]

In particular no such polarization has $H^3=210+42r$ for an integer $r$. This applies to every ample integral divisor of Chern degree twelve on this model, including very ample divisors; it is stronger than testing only the particular flat-extension family already constructed. The existence of that family with unbounded cube is unaffected.

## Invariant integral class

Use the notation

\[
\zeta=e^{2\pi i/3},\quad R=\mathbf Z[\zeta],\quad
t=\frac{1+2\zeta}{3}=\frac{i}{\sqrt3},\quad
\Lambda=R^3+\mathbf Z(t,t,t)+\mathbf Z(t,-t,0).
\]

The complex torus is $T=\mathbf C^3/\Lambda$. Its lattice and affine Heisenberg action are [Gleißner–Kotonski, Theorem 1.1, row 8](https://arxiv.org/pdf/2204.01414). The linear parts include the cyclic coordinate permutation $P$ and $D=\operatorname{diag}(1,\zeta^2,\zeta)$.

Every real $(1,1)$ cohomology class on $T$ has a unique translation-invariant real $(1,1)$ representative, described by a Hermitian form. If its cohomology class is $G$-invariant, its representative is invariant under $P,D$: the translation parts act trivially on cohomology and uniqueness of translation-invariant representatives identifies the forms. Invariance under $D$, whose eigenvalues are distinct, forces the Hermitian matrix to be diagonal; invariance under $P$ forces its diagonal entries to agree. Consequently the invariant real $(1,1)$ space is one-dimensional.

Normalize its associated alternating forms by

\[
E_a(v,w)=\frac{2a}{\sqrt3}\operatorname{Im}\!\left(\sum_{j=1}^3\overline{v_j}w_j\right),\qquad a\in\mathbf R.
\]

This sign gives the positive product polarization on $\mathbf C^3/R^3$ when $a=1$. Set

\[
e=(1,0,0),\qquad s=t(1,-1,0),\qquad w=t(1,1,1).
\]

As proved in [the construction](heisenberg-chern.md), $\Lambda=Re\oplus Rs\oplus Rw$. In particular, integrality of $E_a$ on $\Lambda$ implies

\[
E_a(e,\zeta e)=a\in\mathbf Z,\qquad
E_a(e,s)=\frac{2a}{3}\in\mathbf Z.
\]

Therefore $a\in3\mathbf Z$. Conversely $a=3$ is integral. For the ordered real lattice basis $(e,\zeta e,s,\zeta s,w,\zeta w)$, its matrix is

\[
\begin{pmatrix}
0&3&2&-1&2&-1\\
-3&0&-1&2&-1&2\\
-2&1&0&2&0&0\\
1&-2&-2&0&0&0\\
-2&1&0&0&0&3\\
1&-2&0&0&-3&0
\end{pmatrix}.
\]

Thus the invariant integral $(1,1)$ classes form exactly $\mathbf Z E_3$. By the Lefschetz $(1,1)$ theorem this is the invariant Néron–Severi lattice. Let $\Theta$ be an ample line bundle representing its positive primitive generator. This assertion is about an invariant Chern class; it does not assert that $\Theta$ is $G$-linearized.

The inclusion $R^3\subset\Lambda$ has index nine. Indeed, $s,w$ each have order three modulo $R^3$, and if $a w+b s\in R^3$ with $a,b\in\{0,1,2\}$, its third coordinate forces $a=0$ and then its first coordinate forces $b=0$. Hence the isogeny

\[
p:E_\zeta^3=\mathbf C^3/R^3\longrightarrow T
\]

has degree nine. If $F_1,F_2,F_3$ are the three product principal-polarization classes, then

\[
p^*c_1(\Theta)=3(F_1+F_2+F_3).
\]

Since $(F_1+F_2+F_3)^3=6$, the primitive cube is

\[
\boxed{\Theta^3=\frac{3^3\cdot6}{9}=18.}
\]

## Cubic lattice on the resolution

Let $B_1,B_2,B_3$ be the three disjoint exceptional planes, with normal bundle $\mathcal O_{\mathbf P^2}(-3)$. For an integral divisor $H$ on $Y$, write

\[
H|_{B_i}=\mathcal O_{\mathbf P^2}(d_i),\qquad d_i\in\mathbf Z.
\]

Restrict $H$ to $Y\setminus\bigcup B_i\simeq W_{\mathrm{reg}}$ and pull it back under the finite étale cover from $T$ with its 27 central fixed points removed. This is a genuine line bundle. Since $T$ is smooth and the omitted locus has codimension three, its line bundle extends uniquely to $T$. Its class is $G$-invariant, so its first Chern class is $k\Theta$ for an integer $k$.

Equivalently, let $D=f_*H$ be the corresponding integral Weil divisor on $W$. Quotient singularities are $\mathbf Q$-factorial, so $D$ is $\mathbf Q$-Cartier. Its pullback under $q:T\to W$ is the integral line-bundle class just described. Since $\deg q=27$,

\[
D^3=\frac{(q^*D)^3}{27}=\frac{18k^3}{27}=\frac23k^3.
\]

The difference between $H$ and $f^*D$ is supported on the exceptional divisor. Restriction to $B_i$, together with $B_i|_{B_i}=\mathcal O(-3)$, determines it:

\[
H=f^*D-\frac13\sum_i d_iB_i
\quad\text{in }\operatorname{NS}(Y)_{\mathbf Q}.
\]

All mixed intersections with $f^*D$ vanish, and $B_i^3=9$. Therefore

\[
\boxed{H^3=\frac{2k^3-d_1^3-d_2^3-d_3^3}{3}.}
\]

The Chern-cycle calculation in [heisenberg-chern.md](heisenberg-chern.md) gives independently

\[
\boxed{c_2(Y)\cdot H=2(d_1+d_2+d_3).}
\]

These are necessary numerical conditions for integral divisors, not a sufficiency or descent theorem for arbitrary tuples $(k,d_1,d_2,d_3)$.

## Chern degree twelve

If $H$ is ample and $c_2H=12$, then $d_i\ge1$ and $d_1+d_2+d_3=6$. Up to permutation the only possible triples and cubic contributions are

| Exceptional degree | $\frac13\sum_i d_i^3$ |
| --- | --- |
| $(1,1,4)$ | $22$ |
| $(1,2,3)$ | $12$ |
| $(2,2,2)$ | $8$ |

Integrality of $H^3$ forces $3\mid k$, since $\sum d_i^3\equiv\sum d_i\equiv0\pmod3$. Write $k=3m$. Then

\[
H^3\in\{18m^3-22,\ 18m^3-12,\ 18m^3-8\}.
\]

Calabi–Yau Riemann–Roch additionally gives

\[
\chi(Y,H)=\frac{H^3}{6}+\frac{c_2H}{12}=\frac{H^3}{6}+1\in\mathbf Z.
\]

Thus $H^3$ is divisible by six. The first and third displayed possibilities have residues two and four modulo six, respectively, so both are impossible. It follows that the exceptional degrees are a permutation of $(1,2,3)$ and $H^3=18m^3-12$.

The cube residues modulo seven are $0,1,-1$. Thus $18m^3-12$ has residues $2,6,5$, none zero. This proves the result.

For a Cartier divisor $A$ on $W$, its pullback to $T$ likewise has class $k\Theta$, and $A^3=\frac23k^3\in\mathbf Z$ forces $3\mid k$. Hence $A^3=18m^3$. The previously constructed family $H_n=H_0+n f^*A$ has cube $18(mn)^3-12$, an explicit subfamily of the middle case above. This explains directly why that construction misses $210+42r$.

## Minimum implication

The same lattice calculation excludes Chern degree six on this model. That degree would force $(d_1,d_2,d_3)=(1,1,1)$ and

\[
H^3=\frac{2k^3-3}{3}.
\]

Integrality forces $k=3m$, giving $H^3=18m^3-1$. Calabi–Yau Riemann–Roch would then give

\[
\chi(Y,H)=\frac{H^3}{6}+\frac{c_2H}{12}
=3m^3+\frac13,
\]

which is impossible. Since $c_2H=2\sum d_i$ is even, the construction and this obstruction improve the proved interval to

\[
8\ \le\ \min_{H\ \mathrm{very\ ample}}c_2(Y)\cdot H\ \le\ 12.
\]

An additional line-bundle descent construction is needed for attainment. The subsequent [equivariant theta-bundle argument](heisenberg-minimum.md) supplies it in degree eight, so the exact minimum is eight. The lattice obstruction above gives its lower bound; it is not by itself a sufficiency theorem for arbitrary integral tuples.
