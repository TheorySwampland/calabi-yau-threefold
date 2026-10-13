# Conductor gluing and the ambient deformation line

Date: 2026-10-14. Status: new batch-24 exploration, pending independent review. This note studies the additional gluing question left by [the null rational ruling theorem](null-rational-ruling-conductor.md); it neither assumes that the initial curve family exists nor replaces that theorem.

## Scope

The degree-two conductor condition alone does not make the ruling descend to the nonnormal surface. An additional condition comes from its embedding as a Cartier divisor in a smooth threefold with trivial canonical bundle. For an ordinary double curve, the intrinsic first-order deformation line must equal the restriction of the surface dualizing line.

This excludes infinite gluing in the clean case of a smooth projective-line bundle with two disjoint conductor sections. It does not exclude the case with singular ruling fibres: two blowups produce a projective intrinsic surface with infinite gluing which passes this ambient necessary condition. Its double curve would be a curve with normal bundle $\mathcal O(-1)^{\oplus2}$ in any smooth Calabi–Yau realization. No such compact realization, or extension of its nef line bundle to a Chern-null divisor on a threefold, is established here.

## Ambient identity

Let $S\subset X$ be a reduced Cartier surface in a smooth threefold with $\omega_X\simeq\mathcal O_X$. Suppose that $S$ has only ordinary double crossing singularities along a smooth complete curve $A$, with no worse points on $A$. Put

$$
\mathcal T^1_S=\mathcal E xt^1_S(\Omega_S,\mathcal O_S).
$$

The conormal sequence and its dual give

$$
T_X|_S\longrightarrow\mathcal O_S(S)\longrightarrow\mathcal T^1_S\longrightarrow0.
$$

Locally, an equation is $xy=0$; the image of the first arrow is the ideal $(x,y)$ times the normal line. Consequently

$$
\boxed{\mathcal T^1_S\simeq\mathcal O_X(S)|_A\simeq\omega_S|_A.}
\tag{1}
$$

The hypersurface calculation is also recorded in [Fantechi–Franciosi–Pardini, Remarks 2.3–2.4](https://arxiv.org/pdf/2010.02296#page=4). The Jacobian scheme is reduced in this ordinary double case; replacing it by the reduced singular curve without that hypothesis would be unjustified.

Assume that the normalization $\nu:T\to S$ is smooth and that $\nu^{-1}(A)=\Gamma_0\sqcup\Gamma_\infty$, with each branch mapping isomorphically onto $A$. If $\phi:\Gamma_0\to\Gamma_\infty$ is the gluing isomorphism, the intrinsic double-crossing calculation gives, on $\Gamma_0$,

$$
\mathcal T^1_S|_A\simeq N_{\Gamma_0/T}\otimes\phi^*N_{\Gamma_\infty/T}.
\tag{2}
$$

One can check (2) by changing the two local normal coordinates in $xy=0$: the smoothing parameter transforms as their product. This is the double-crossing case of [Fantechi–Franciosi–Pardini, Theorem 5.5](https://arxiv.org/pdf/2010.02296#page=19). Normalization adjunction and ordinary curve adjunction give

$$
\nu^*\omega_S=\omega_T(\Gamma_0+\Gamma_\infty),
\qquad
\nu^*\omega_S|_{\Gamma_0}=\omega_{\Gamma_0}.
$$

Taking degrees in (1)–(2) yields the necessary equation

$$
\boxed{\Gamma_0^2+\Gamma_\infty^2=2g(A)-2.}
\tag{3}
$$

Here all of the conductor consists of these two disjoint branches. Extra conductor components meeting them would change the adjunction calculation.

## Clean two-section case

Suppose $f:T\to B$ is a smooth projective-line bundle, its conductor consists of two disjoint sections $\Gamma_0,\Gamma_\infty$, and the gluing is induced by an automorphism $\sigma:B\to B$. Assume $S$ is a Cartier divisor in a smooth $K$-trivial threefold. Then

$$
g(B)=1.
\tag{4}
$$

Indeed, two disjoint sections of a projective-line bundle have opposite normal degrees. For example, after describing the bundle by the two quotient line bundles selected by the sections, their normal lines are inverse to one another. Thus the left side of (3) is zero, and $A\simeq B$ proves (4).

Now suppose a line bundle $L_S$ on $S$ pulls back to a nef, numerically nontrivial line bundle $L_T$ with degree zero on each ruling fibre. The projective-bundle Picard group gives

$$
L_T=f^*P,\qquad\deg P>0.
$$

Descent along the conductor implies $\sigma^*P\simeq P$. For a smooth elliptic curve, the group of automorphisms preserving a positive-degree line bundle is finite: translations preserving a degree-$d$ bundle form a subgroup of the finite $d$-torsion group, and automorphisms fixing the origin form a finite group. Therefore $\sigma$ has finite order.

For a general orbit of length $n$, the images of the ruling fibres over the orbit form a connected nodal cycle of $n$ projective lines. It has $n$ components and $n$ nodes, hence arithmetic genus one. For $n=1$ it is an irreducible nodal rational curve. These cycles are $L_S$-null and form a one-parameter family sweeping $S$.

This conclusion concerns arithmetic-genus-one cycles. It does not assert that they smooth to smooth elliptic curves, deform outside $S$, give a two-dimensional family of irreducible null curves, or make $L_S$ semiample. In particular a degree-zero line bundle on a nodal genus-one fibre can have non-torsion gluing.

## Connected bisection case

There is a separate finite-orbit observation when the conductor $\Gamma\subset T$ is smooth and connected, its map $\pi= f|_\Gamma:\Gamma\to B$ has degree two, and $S$ has ordinary double crossings everywhere along its double curve $A$. The conductor involution $\tau$ is fixed-point-free; hence $\Gamma\to A$ is an étale double cover and $g(\Gamma)\ge1$.

Let $\iota$ be the involution of the double cover $\Gamma\to B$. Assume, as above, that $L_T=f^*P$ with $\deg P>0$. The ample line bundle $Q=\pi^*P$ on $\Gamma$ is preserved by both $\iota$ and $\tau$: the first assertion follows from $\pi\iota=\pi$, and the second from descent of $L_S$. The group

$$
G=\langle\iota,\tau\rangle\subset\operatorname{Aut}(\Gamma,Q)
$$

is finite. For genus at least two this follows from finiteness of the curve automorphism group; for genus one it follows from the polarized-curve argument above.

Away from the finitely many branch values, singular ruling fibres and fixed points of nonidentity elements of $G$, a $G$-orbit produces a finite connected graph of ruling fibres. Each fibre contributes two conductor points; $\tau$ pairs them into nodes. Every vertex therefore has degree two, so the graph is a cycle and its image has arithmetic genus one. These again form only a family on $S$.

This observation does not cover pinch points, a singular conductor, or the doubled-section cusp possibility allowed by the degree-two conductor theorem. In particular the fixed-point-free assertion must not be applied to a double cover ramified at pinch points.

## Projective infinite gluing after two blowups

The smooth-bundle hypothesis in (4) cannot be dropped using only (1). Work over $\mathbf C$ and set

$$
T_0=\mathbf P^1_u\times\mathbf P^1_b,
\qquad
\Gamma_0^0=\{0\}\times\mathbf P^1_b,
\qquad
\Gamma_\infty^0=\{\infty\}\times\mathbf P^1_b.
$$

Blow up $(u,b)=(0,0)$ and $(\infty,\infty)$:

$$
p:T\longrightarrow T_0.
$$

Let $\Gamma_0,\Gamma_\infty$ be the strict transforms and let $f:T\to\mathbf P^1_b$ be the induced ruling. Then

$$
\Gamma_0^2=\Gamma_\infty^2=-1,
\qquad
K_T+\Gamma_0+\Gamma_\infty=f^*\mathcal O_{\mathbf P^1}(-2).
\tag{5}
$$

The second equality follows because blowing up a smooth point on a conductor branch adds the exceptional curve to $K_T$ and subtracts it from that branch. There are exactly two reducible ruling fibres, over $0$ and $\infty$.

Choose $\lambda\in\mathbf C^*$ which is not a root of unity and glue

$$
\Gamma_0(b)\sim\Gamma_\infty(\lambda b).
\tag{6}
$$

The Ferrand pushout exists, is integral, and has normalization $T$ and ordinary double crossings along $A\simeq\mathbf P^1$. Existence can be obtained from [Stacks Project, Section 37.67](https://stacks.math.columbia.edu/tag/0ECH); the ordinary-double local description follows by identifying two smooth divisor branches. This is also the étale-double-cover case of [Fantechi–Franciosi–Pardini, Proposition 3.11](https://arxiv.org/pdf/2010.02296#page=10).

The surface is projective. Indeed, $T$ is the degree-six del Pezzo surface, and the ample line $-K_T$ has restriction $\mathcal O_{\mathbf P^1}(1)$ on each conductor branch. These restrictions can be identified under (6), so $-K_T$ descends to a line bundle on the pushout. The descended line is ample by [finite-surjective descent of ampleness, Stacks Project, Lemma 30.17.2](https://stacks.math.columbia.edu/tag/0B5V). The pushout is proper: it is separated and of finite type, and the proper normalization is finite and surjective.

Similarly $f^*\mathcal O_{\mathbf P^1}(1)$ descends to a line bundle $L_S$. Its pullback is nef, has square zero, has degree zero on every ruling fibre, and has degree one on either conductor branch. Hence $L_S$ is nef, has numerical dimension one, and satisfies $L_S A=1$.

Equations (2) and (5) give

$$
\mathcal T^1_S\simeq\mathcal O_A(-2)\simeq\omega_S|_A.
\tag{7}
$$

Thus this intrinsic surface passes the ambient necessary condition (1), as well as the conductor-degree and zero-normal-degree calculations used in the original ruling theorem.

For $b\in\mathbf C^*$, write $F_b=f^{-1}(b)$. Its image is a smooth rational curve; the two conductor points on $F_b$ are not identified to one another. Instead the image of $F_b$ meets the images of $F_{\lambda b}$ and $F_{\lambda^{-1}b}$ along $A$. Since $\lambda$ is not a root of unity, no finite nonempty collection of these general fibres closes into a cycle. Any finite connected collection is a chain of rational curves, of arithmetic genus zero.

Every $L_S$-null curve has vertical strict transform for $f$, because $\nu^*L_S=f^*\mathcal O(1)$. Therefore a family of reduced null genus-one cycles sweeping $S$ cannot be produced by adding unrelated horizontal curves. Special cycles supported in the two exceptional fibres do not sweep $S$.

For comparison, carrying out the same gluing on $T_0$ without the two blowups produces $\mathcal T^1_S\simeq\mathcal O_A$ while $\omega_S|_A\simeq\mathcal O_A(-2)$. That simpler projective example is excluded by (1). The blowups are essential to the present escape.

## Consequence of a hypothetical ambient realization

If the surface constructed above embeds as a Cartier divisor in a smooth $K$-trivial threefold, the two smooth local branches along $A$ provide transverse normal line subbundles of $N_{A/X}$. Each is identified with the normal line of one conductor section in $T$, of degree $-1$. Thus

$$
N_{A/X}\simeq\mathcal O_{\mathbf P^1}(-1)\oplus\mathcal O_{\mathbf P^1}(-1),
\qquad
S A=-2.
\tag{8}
$$

The local ordinary flop is consequently available analytically. A projective global flop still requires the relevant global contraction. If $L_S$ extends to a nef divisor $N$ on $X$, then $NA=1$; flopping $A$ changes the sign of its transformed intersection with $N$. Therefore such a move would not remain inside the nef Chern-null configuration under investigation.

This identifies a concrete remaining problem: use the global projective threefold and Chern-null extension to exclude the rational two-section configuration, or construct it. The local conductor and first-order ambient identities alone do not decide that problem. The clean two-section and bisection conclusions also stop at genus-one cycles on a single surface and supply no covering family on the threefold.
