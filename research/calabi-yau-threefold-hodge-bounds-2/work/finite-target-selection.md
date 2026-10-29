# A finite-degree field from an even-index endpoint

Date: 2026-10-28. Starting state: `f74f431`. Status: new construction from an already supplied smooth polarized canonical-cover endpoint, with proof below; pending separate mathematical review. The construction produces a proper field of uniformly bounded degree and resolves its full base ideal by blowing up sixteen reduced points. It does not produce the initial endpoint or a bounded target volume, and it does not assert a finite morphism from the original smooth source to the new image.

## The supplied endpoint

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be a very ample Cartier divisor. Put

$$
F=\mathbf C(X),\qquad
V=H^3,\qquad
c=c_2(X)H,\qquad
r=h^0(X,H)=\frac V6+\frac c{12}.
\tag{1}
$$

In the intended smooth standard minimum-selector sector, very ampleness of the actual $H$ is the inherited [standard-generation consequence](apolar-selector-geometry.md#actual-source-hypothesis). The construction below uses very ampleness directly; it does not extend that consequence to a singular ample model or to a nonstandard first section ring.

Assume that an actual regular involution $j$ of $X$ has the following properties:

* It acts by $-1$ on the holomorphic volume form.
* It has no fixed divisor, equivalently the quotient map is quasi-étale.
* The line bundle $\mathcal O_X(H)$ has a $j$-linearization whose action on every fixed-point fibre is trivial.

The third hypothesis holds when $H$ is pulled back from a Cartier line bundle on $X/\langle j\rangle$. Invariance of the divisor class alone does not imply it.

These hypotheses are supplied, in particular, by an already existing finite cyclic quasi-étale cover

$$
q:X\longrightarrow S=X/G,\qquad G\simeq C_m,\qquad m\text{ even},
\tag{2}
$$

whose action on $H^0(X,K_X)$ is faithful and for which

$$
H\simeq q^*A
\tag{3}
$$

with $A$ Cartier on $S$. Take the unique involution in $G$. Faithfulness makes its volume character $-1$, quasi-étaleness excludes a fixed divisor, and the pullback linearization in (3) makes its fibre action trivial. An even-index canonical cover with smooth source and the actual Cartier descent (3) is one such presentation. Merely knowing that an unrelated endpoint has even canonical index does not supply (2)–(3) on the original $X$.

## The field construction

Write

$$
W_-=H^0(X,H)^{-j},\qquad n=\dim W_-.
$$

**Theorem.** Under the preceding hypotheses, the fixed scheme $P=\operatorname{Fix}(j)$ consists of sixteen reduced points, and

$$
\boxed{n=\frac r2-1,\qquad
\operatorname{im}\bigl(W_-\otimes\mathcal O_X(-H)\longrightarrow\mathcal O_X\bigr)=I_P.}
\tag{4}
$$

Let $\pi:\widetilde X=\operatorname{Bl}_P X\to X$, with exceptional divisors $E_1,\ldots,E_{16}$. The entire anti-invariant subsystem generates

$$
M=\pi^*H-\sum_{i=1}^{16}E_i,
\qquad
\boxed{M^3=V-16.}
\tag{5}
$$

For $V>16$, its image is three-dimensional. The ratios of its actual sections define a proper subfield

$$
K_-=\mathbf C(s/s_0:s\in W_-)\subseteq F^{\langle j\rangle}\subsetneq F,
\qquad 0\ne s_0\in W_-.
\tag{6}
$$

Its finite degree $e=[F:K_-]$ is even. Whenever $r>8$,

$$
\boxed{2\le e\le\frac{V-16}{r/2-4}.}
\tag{7}
$$

Since $c\ge0$, for $V>48$ this implies

$$
e\le\frac{12(V-16)}{V-48}.
\tag{8}
$$

In particular,

$$
\boxed{V>432\quad\Longrightarrow\quad 2\le e\le12.}
\tag{9}
$$

Thus the large-volume part of this supplied endpoint sector has an actual proper field operation with bounded degree and a completely determined finite base scheme. The section codimension is $r/2+1$ and is not uniformly bounded.

## The fixed point and trace calculation

Finite-order local linearization makes the eigenvalues of $dj$ equal to $\pm1$. Their product is $-1$. A fixed component can therefore have dimension two or zero. The first alternative is excluded by quasi-étaleness, and at every fixed point

$$
dj=-\operatorname{Id}_{T_pX}.
\tag{10}
$$

The holomorphic Lefschetz number of $\mathcal O_X$ is $1-(-1)=2$, because $X$ is strict and $j$ acts by $-1$ on its top cohomology. Each point in (10) contributes $1/8$. Hence there are precisely sixteen points. This is also [Favale, *Calabi–Yau quotients with terminal singularities*, Proposition 2.2, arXiv:1306.3555v2](https://arxiv.org/pdf/1306.3555v2#page=8). The fixed scheme is reduced by the same linearization.

For $H$, Kodaira vanishing gives $H^i(X,H)=0$ for $i>0$. The fixed-point formula with the trivial fibre character in the hypothesis gives

$$
\operatorname{Tr}\bigl(j\mid H^0(X,H)\bigr)
=\sum_{p\in P}\frac{1}{\det(1-dj_p)}
=\frac{16}{8}=2.
\tag{11}
$$

The equivariant line-bundle formula used here is [Atiyah–Singer, *The index of elliptic operators: III*, §4, formula (4.6)](https://math.uchicago.edu/~shmuel/tom-readings/AS%20III.pdf). Combining the trace with the dimension $r$ gives $n=(r-2)/2$, proving the first assertion of (4). The fibre-character hypothesis is essential to the sign in (11).

## The full base ideal

Every anti-invariant section vanishes at every fixed point, because $j$ acts trivially on its line-bundle fibre. There is no common zero outside $P$. Indeed, for $x\ne jx$, very ampleness supplies a section $s$ vanishing at $jx$ and not at $x$. Then $s-j^*s$ is anti-invariant and nonzero at $x$.

Fix $p\in P$. Very ampleness gives a surjective first-derivative map

$$
H^0(X,H\otimes I_p)
\longrightarrow H_p\otimes\mathfrak m_p/\mathfrak m_p^2.
\tag{12}
$$

The target is entirely anti-invariant: $j$ acts trivially on $H_p$ and by $-1$ on the cotangent space by (10). Taking the anti-invariant projection of any lifting section preserves its image in (12). Therefore the local coefficients of $W_-$ generate $\mathfrak m_p/\mathfrak m_p^2$. They all belong to $\mathfrak m_p$, so Nakayama's lemma makes their ideal equal to $\mathfrak m_p$ itself. Together with the absence of other common zeros, this proves the ideal equality in (4).

The blowup of this exact ideal resolves the subsystem. Pulling back its surjection onto $I_P\otimes\mathcal O_X(H)$ gives generation of $M$ in (5). There are no further infinitely near base points or residual fixed curves. In addition, the restriction to each $E_i\simeq\mathbf P^2$ is its complete linear system $\mathcal O_{\mathbf P^2}(1)$, since (12) is surjective.

The point-blowup intersection identities give $(\pi^*H)^2E_i=\pi^*H E_i^2=0$, $E_i^3=1$, and pairwise disjoint exceptional divisors. Thus $M^3=V-16$.

## The image degree

The generated line bundle $M$ is the pullback of the hyperplane bundle under the morphism

$$
\phi_-:\widetilde X\longrightarrow Y_-\subseteq\mathbf P(W_-^*).
\tag{13}
$$

If $V>16$, its positive cube forces $\dim Y_-=3$. The sections in $W_-$ are linearly independent, so $Y_-$ is nondegenerate in $\mathbf P^{n-1}$. The usual degree bound for a nondegenerate integral threefold gives

$$
\deg Y_-\ge n-3=\frac r2-4.
\tag{14}
$$

The generic degree of (13) is exactly $e=[F:K_-]$. Hence

$$
V-16=M^3=e\deg Y_-.
\tag{15}
$$

This proves (7). All ratios of two anti-invariant sections are invariant under $j$, proving (6) and the evenness of $e$. The Riemann–Roch identity (1) and second-Chern nonnegativity give $r\ge V/6$, yielding (8). When $V>432$, its right side is strictly less than $13$, proving (9) by integrality.

## The retained gate

The produced map is rational on the original $X$ and a morphism after the specified point blowup. Normalizing its projective image preserves $K_-$ and the generic degree. The present argument does not show that this morphism is finite: other curves or divisors may be contracted. It therefore cannot be inserted as a finite quasi-étale source map in the [degree-independent topology transfer](common-quotient-production.md#exact-topology-of-an-actual-finite-quasi-étale-map) or the [noncanonical-target theorem](quasietale-target-production.md).

The theorem also gives no bound for the polarization degree of the normalized image and no source Hodge comparison. Although its exceptional base scheme has bounded length, its projection codimension grows with $r$; a result requiring fixed section codimension does not apply verbatim. Any use of the bounded base scheme to obtain a bounded target or controlled Hodge transfer is a further step.

Finally, the initial cyclic cover, its smooth source, the very ample original polarization, the faithful even-order volume character, and Cartier descent are supplied hypotheses. No such endpoint is produced for every residual source here. The new achieved step is precisely the construction (4)–(9) inside that stated sector.
