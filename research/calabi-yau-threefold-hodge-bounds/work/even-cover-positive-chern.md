# Positive Chern pairing on the even cover

Date: 2026-10-25. Status: new deduction from torus uniformization, pending separate mathematical review. The zero value in the even-scroll cover's carried Chern interval is impossible. This is a finite numerical refinement, not a Hodge or volume bound.

## Small contraction lemma

Let $U$ be a smooth projective threefold with $K_U\sim0$, let $L$ be nef and big, and suppose its ample-model morphism

$$
f:U\longrightarrow T,\qquad L=f^*A
\tag{1}
$$

is small, with $A$ an ample Cartier divisor on the normal projective variety $T$. Then

$$
\boxed{c_2(U)L=0\quad\Longrightarrow\quad f\text{ is an isomorphism and }e(U)=0.}
\tag{2}
$$

Indeed, $T$ is terminal Gorenstein with $K_T\sim0$, by the small crepant discrepancy argument used in [the even-cover tangent theorem](even-scroll-cover-negative-tangent-vanishing.md#application-to-the-full-cone). In particular it is smooth in codimension two. Apply [Greb–Kebekus–Peternell, Theorem 1.17](https://arxiv.org/pdf/1307.5718#page=5) to the resolution $f$ and the ample divisor $A$. The hypothesis in that theorem is exactly $c_2(U)f^*A=0$. It gives an abelian variety $B$ and a finite Galois map

$$
B\longrightarrow T
\tag{3}
$$

that is étale in codimension two.

Every finite quotient of a smooth variety is locally $\mathbf Q$-factorial. One way to see this here is to pull a Weil divisor back to the smooth finite cover, choose local defining equations near the finite fibre, and multiply their translates under the finite stabilizer. The product is invariant and descends to a local equation for a positive multiple of the original divisor. Thus $T$ is $\mathbf Q$-factorial.

A projective small birational morphism onto a $\mathbf Q$-factorial target is an isomorphism. To check this directly, choose an $f$-ample Cartier divisor $P$ on $U$. Its pushforward $P_T$ is $\mathbf Q$-Cartier. Since $f$ is small, the divisors $P$ and $f^*P_T$ agree in codimension one and hence are equal as $\mathbf Q$-divisors. Their intersection with every contracted curve would therefore be zero, contradicting relative ampleness. A nontrivial positive-dimensional projective fibre contains a curve, while a finite birational morphism to normal $T$ is an isomorphism. This proves the assertion about $f$.

The target $T\simeq U$ is now smooth. Purity of the branch locus upgrades (3) to an étale cover. Since an abelian variety of positive dimension has Euler characteristic zero, finite étale multiplicativity yields $e(U)=0$, proving (2).

This proof does not claim that every strict Calabi–Yau threefold has nonzero Euler characteristic. It uses that extra fact only in the following application.

## Cover application

In [the actual even-scroll construction](even-scroll-cover-reduction.md), put

$$
U=X^{\dagger},\qquad L=H^{\dagger},\qquad
c^{\dagger}=c_2(U)L\in[0,36],\qquad L^3=2V.
\tag{4}
$$

The ample-model morphism is small, and the branched-cover and blowup formula gives

$$
e(U)=2e(X)-6\equiv2\pmod4.
\tag{5}
$$

Consequently (2) excludes $c^{\dagger}=0$. Riemann–Roch on the strict cover also gives

$$
4V+c^{\dagger}=12h^0(U,L),
\tag{6}
$$

so $c^{\dagger}$ is divisible by four. Hence the carried pairing lies in the explicit positive set

$$
\boxed{c^{\dagger}\in\{4,8,12,16,20,24,28,32,36\}.}
\tag{7}
$$

After the established anti-invariant section count $h^0(U,L)=r+1$, one may equivalently write

$$
\frac{c^{\dagger}}4=3(r+1)-V\in\{1,\ldots,9\}.
\tag{8}
$$

No bound on $V$, on the number of small exceptional curves, or on either Hodge number follows from this finite set alone. The argument does not change the carried polarization or identify it with the cover's own minimum.
