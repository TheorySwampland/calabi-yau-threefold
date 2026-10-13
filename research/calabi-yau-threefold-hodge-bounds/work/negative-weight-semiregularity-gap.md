# Negative weight and the BTT injectivity gap

Date: 2026-10-14. Status: exact cohomology calculation and limitation of a proposed integration mechanism; pending independent review.

## Result

Let $X$ be a smooth strict complex projective Calabi–Yau threefold, let $H$ be ample, and put

$$
\pi:U=\operatorname{Tot}(H^{-1})\setminus X\longrightarrow X.
$$

Use the fiber-scaling grading for which $(\pi_*\mathcal O_U)_j=H^j$. For every $k>0$, the negative-weight obstruction space is exactly

$$
H^2(U,T_U)_{-k}
\simeq H^2(X,T_X(-kH))
\simeq H^1(X,\Omega_X^1(kH))^*.
\tag{1}
$$

It is not merely a subspace of the last group. Under contraction with the weight-zero volume form on $U$, every class in this group is a $d_1$-boundary in the coherent Hodge-to-de Rham spectral sequence. More precisely,

$$
d_1:H^2(U,\Omega_U^2)_{-k}
\longrightarrow H^2(U,\Omega_U^3)_{-k}
\tag{2}
$$

is split-surjective.

The full negative-weight algebraic de Rham complex is contractible. The specific coherent-to-truncated-de-Rham map needed in the usual algebraic BTT argument therefore kills the entire group (1), rather than detecting it. This explains why triviality of $K_U$ and the Tian–Todorov identity alone do not prove negative-weight integration.

## Exact obstruction space

The Euler vector field gives the weight-$j$ Atiyah extension

$$
0\longrightarrow H^j\longrightarrow(\pi_*T_U)_j
\longrightarrow T_X\otimes H^j\longrightarrow0.
\tag{3}
$$

For $j=-k<0$, the line-bundle cohomology $H^1(X,H^j)$ and $H^2(X,H^j)$ vanishes. Thus (3) immediately gives

$$
H^1(U,T_U)_{-k}\simeq H^1(X,T_X(-kH)).
\tag{4}
$$

In degree two, the only possible defect of surjectivity is the connecting map

$$
\delta:H^2(X,T_X(-kH))\longrightarrow H^3(X,-kH).
$$

Its Serre dual is, up to sign, multiplication by the Atiyah class:

$$
H^0(X,kH)\longrightarrow H^1(X,\Omega_X^1(kH)),
\qquad s\longmapsto s\,c_1(H).
\tag{5}
$$

The connecting map of the first-jet sequence for $kH$ is $s\mapsto s\,c_1(kH)=k s\,c_1(H)$. Every global section has a global first jet, so this connecting map is zero. Characteristic zero and $k\ne0$ imply that (5), and hence $\delta$, is zero. This proves (1).

## Differential in negative weight

Fix a nowhere-vanishing three-form $\omega_X$. In a local fiber coordinate $t$, the form

$$
\omega_U=\frac{dt}{t}\wedge\pi^*\omega_X
$$

is independent of the trivialization: changing $t$ adds a base one-form to $dt/t$, and its wedge with the base top form is zero. It is a nowhere-vanishing algebraic four-form of weight zero. Contraction gives a grading-preserving isomorphism $T_U\simeq\Omega_U^3$.

Write $G_{p,j}=(\pi_*\Omega_U^p)_j$. The relative cotangent sequence and its exterior powers give

$$
0\longrightarrow\Omega_X^p\otimes H^j
\longrightarrow G_{p,j}
\xrightarrow{q_p}\Omega_X^{p-1}\otimes H^j
\longrightarrow0.
\tag{6}
$$

For $p=3$ and $j<0$, the projection on $H^2$ is an isomorphism:

$$
q_3:H^2(X,G_{3,j})\xrightarrow{\sim}
H^2(X,\Omega_X^2\otimes H^j).
\tag{7}
$$

Indeed, contraction with $\omega_U$ identifies this sequence, up to sign, with (3), and the proof of (1) applies.

Let $i_2:\Omega_X^2\otimes H^j\to G_{2,j}$ be the inclusion in (6). Locally,

$$
d(t^j\alpha)=t^j d\alpha+j t^j\frac{dt}{t}\wedge\alpha.
$$

Therefore, with compatible projection signs,

$$
q_3\circ d\circ i_2=j\,\mathrm{id}.
\tag{8}
$$

The differential here is a morphism of sheaves of complex vector spaces; it need not be $\mathcal O_X$-linear. Passing to cohomology is legitimate, and (7)–(8) give a right inverse to (2), namely $j^{-1}H^2(i_2)\circ q_3$. The same argument works in cohomological degree one.

Thus the Hodge-to-de Rham spectral sequence in weight $j<0$ cannot degenerate at $E_1$ whenever the indicated tangent or obstruction group is nonzero.

## Failure of the BTT map

Let $\mathcal E=t\partial_t$ be the Euler field. Cartan's identity gives, on weight $j$,

$$
d\,\iota_{\mathcal E}+\iota_{\mathcal E}d
=\mathcal L_{\mathcal E}=j\,\mathrm{id}.
\tag{9}
$$

For every $j\ne0$, $j^{-1}\iota_{\mathcal E}$ contracts the full algebraic de Rham complex. Hence

$$
\mathbb H^m(U,\Omega_U^\bullet)_j=0
\qquad\text{for every }m.
\tag{10}
$$

This can also be computed after the affine map $\pi$, using the complex $G_{\bullet,j}$ on the proper base $X$.

For comparison with the actual BTT proof, let

$$
Q^\bullet=\Omega_U^\bullet/F^4\Omega_U^\bullet,
\qquad F^4\Omega_U^\bullet=\Omega_U^4[-4].
$$

Since $G_{4,j}\simeq H^j$, Kodaira vanishing and duality give $H^1(U,\Omega_U^4)_j=H^2(U,\Omega_U^4)_j=0$ for $j<0$. The exact triangle with (10) consequently yields

$$
\mathbb H^4(U,Q^\bullet)_j
=\mathbb H^5(U,Q^\bullet)_j=0.
\tag{11}
$$

In particular, the natural map

$$
H^2(U,\Omega_U^3)_j
\longrightarrow\mathbb H^5(U,Q^\bullet)_j
\tag{12}
$$

is zero. It is not injective when the obstruction space (1) is nonzero. Likewise the corresponding tangent map in total degree four is zero.

The smooth proper proof of [Iacono–Manetti, Theorem 6.1, pp. 15–17](https://arxiv.org/pdf/0902.0732#page=15) uses $E_1$-degeneration to obtain precisely the injectivity of the top coherent-form complex into the full de Rham complex, and of the next coherent-form complex into its quotient by the top forms. Equations (2) and (11)–(12) exhibit the missing hypothesis for this nonproper $U$, even though $K_U$ is trivial.

## Scope

This calculation does not assert that any particular negative-weight tangent class is obstructed. It shows that the standard BTT detection mechanism does not kill the remaining obstruction spaces: being de Rham exact is automatic for their negative weights and does not imply vanishing in coherent cohomology.

Nor does it rule out every possible semiregularity construction. A different truncated target or an additional geometric structure may retain useful information. Such a construction must be proved separately; it cannot be inferred from the proper BTT theorem or from contractibility of the full negative-weight de Rham complex.

The accepted vanishing-based integration theorem in [negative-weight-extension-integration.md](negative-weight-extension-integration.md) is unaffected. Its remaining groups are exactly those in (1), with a finite uniform cutoff provided by [jet-bundle-obstruction-cutoff.md](jet-bundle-obstruction-cutoff.md). The new tangent-existence implication in [negative-tangent-section-bound.md](negative-tangent-section-bound.md) supplies the other hypothesis on a large-Hodge branch, but does not remove these low-weight groups.
