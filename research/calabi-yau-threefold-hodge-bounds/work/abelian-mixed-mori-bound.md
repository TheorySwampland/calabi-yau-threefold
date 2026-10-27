# Abelian mixed Mori bound

Date: 2026-10-27. Status: completed uniform bound for a rational-endpoint abelian chain with one del Pezzo and one conic polarized Mori output, pending separate mathematical review. The proof includes arbitrary smooth internal links. Symmetrization with the actual conic deck involution bounds the total effective defect and conic discriminant, while the zero-cross-intersection case follows from the parabolic scalar inequality. No virtual involution or spectral estimate is needed.

## Result

Work on the [actual product-interface cover](rational-abelian-chain-product-cover.md) of a projective semistable abelian path with rational-type endpoints. Its common interface is an abelian surface with connected endpoint Albanese fibre classes

$$
C_-^2=C_+^2=0,
\qquad C_-\cdot C_+=1.
\tag{1}
$$

Run the [polarized endpoint programs](rational-abelian-cap-polarized-mmp.md) using the actual relatively ample polarization. Suppose the minus endpoint terminates in a smooth del Pezzo Mori cap $W_-$ and the plus endpoint in a smooth conic Mori cap $W_+$. Write $N_-,N_+$ for their terminal boundary normal classes.

Let $S$ be the integral effective sum of all endpoint blowup centres and internal normal defects, counted with their actual multiplicities. Normal matching gives

$$
S=N_-+N_+.
\tag{2}
$$

There is an integral ample class $H_*$ on $A$ such that

$$
\boxed{H_*\cdot S\le114047,
\qquad S^2\le12670.}
\tag{3}
$$

Put $N_{\mathrm{eff}}=r_-+r_++\sum_j(c_j+p_j)$, where $r_-,r_+$ are the endpoint centre counts and link $j$ has $c_j$ interior fixed curves and $2p_j$ isolated fixed points. Let $G_{\mathrm{eff}}$ be the sum of the endpoint centre genera and the genera of the interior fixed curves. Then

$$
\boxed{N_{\mathrm{eff}}\le114047,
\qquad G_{\mathrm{eff}}\le120382.}
\tag{4}
$$

The terminal caps satisfy

$$
\boxed{b_2(W_-)=2,\quad b_2(W_+)=3,\quad
b_3(W_-)\le183739425410,\quad b_3(W_+)\le6339.}
\tag{5}
$$

Consequently a strict smooth Calabi–Yau fibre in this degeneration branch satisfies the deliberately coarse bound

$$
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)\le91869950317.}
\tag{6}
$$

If the product normalization was obtained by a finite étale cover of the original smoothing, the same bound holds for the original smoothing by injectivity of pullback on Hodge cohomology. This is a bound for the stated degeneration branch, not a reduction of arbitrary strict projective Calabi–Yau threefolds to that branch.

## Normal and polarization input

At the del Pezzo endpoint put

$$
d=N_-\cdot C_-\in\{1,\ldots,9\},
\qquad n=-\frac{N_-^2}{2d}\ge0,
\qquad Q_- =\frac{N_-+nC_-}{d}.
\tag{7}
$$

Thus $Q_-$ is nef, $Q_-^2=0$, $Q_-\cdot C_-=1$, and

$$
N_-=dQ_--nC_-.
\tag{8}
$$

At the conic endpoint use the [actual double-cover data](rational-abelian-cap-mori-reduction.md#conic-output)

$$
h:A\to S_+,\qquad j,\qquad R=-h^*K_{S_+},
\qquad Q_+=\frac14R,
\qquad D=h^*\Delta,
\tag{9}
$$

where $\Delta$ is the conic discriminant. One has $Q_+^2=0$, $Q_+\cdot C_+=1$, $4Q_+$ integral, and

$$
N_++j^*N_+=16Q_+-D,
\qquad D\ge0.
\tag{10}
$$

Every effective divisor on $A$ is nef. In particular $N_+\cdot Q_+\le0$.

The [endpoint cancellation through all internal links](abelian-link-polarization-transport.md#endpoint-cancellation), divided by its positive scalar, gives nef classes

$$
P_-=N_-+B_--B_+,
\qquad
P_+=N_++B_+-B_-,
\qquad P_-+P_+=S.
\tag{11}
$$

The terminal nef base restrictions have the form

$$
B_-=u_-C_-,
\qquad
B_+=vQ_++u_+C_+,
\qquad u_-,u_+>0,\quad v\ge0.
\tag{12}
$$

For the del Pezzo side, positivity of $u_-$ is part of the polarized Mori reduction. On the conic side, $B_+$ is pulled back from the ruled base, whose numerical divisor space has rank two. Its nefness gives nonnegative coefficients. The actual ample terminal boundary restriction, together with $N_+\cdot Q_+\le0$, makes the coefficient $u_+$ strictly positive.

## Strict cross inequality

Set

$$
x=Q_-\cdot C_+,
\qquad y=Q_+\cdot C_-,
\qquad J=Q_-\cdot Q_+,
\qquad n_+=-N_+\cdot Q_+\ge0.
\tag{13}
$$

Pairing (11) with $Q_-$ and $Q_+$ gives

$$
u_-\ge xu_++Jv+n,
\qquad
u_+\ge yu_-+n_+.
\tag{14}
$$

Hence $xy\le1$. In fact equality is impossible. If $xy=1$, the two inequalities force $n=n_+=0$, $Jv=0$, and $u_-=xu_+$. The nef class $P_-$ then has zero intersection with the nonzero nef isotropic class $Q_-$, so it is proportional to $Q_-$. If $J>0$, then $v=0$. If $J=0$, the nef isotropic class $Q_+$ is proportional to $Q_-$. In either case, (8), (11), and (12) would make

$$
u_-C_- -u_+C_+
\tag{15}
$$

proportional to $Q_-$. This is impossible: its square is $-2u_-u_+<0$. Thus

$$
xy<1.
\tag{16}
$$

Hodge index in the negative definite orthogonal complement of $\langle C_-,C_+\rangle$ gives

$$
(1-\sqrt{xy})^2\le J\le(1+\sqrt{xy})^2<4.
\tag{17}
$$

For example, write $Q_-=xC_-+C_++v_-$ and $Q_+=C_-+yC_++v_+$, with $v_i$ orthogonal to both fibre classes. Their squares are $-2x$ and $-2y$, and Cauchy–Schwarz on that negative definite space gives (17). In particular $J>0$: the mixed branch cannot have a common isotropic normal and ramification ray.

## Positive conic cross intersection

Assume $y>0$. Since $4Q_+$ is integral, one has $y\ge1/4$. Equations (16)–(17) imply

$$
x<4,\qquad 0<J<4.
\tag{18}
$$

The invariant divisor space of the actual involution $j^*$ is spanned by $Q_+,C_+$. Indeed it is the pullback of $N^1(S_+)_{\mathbf R}$ under the finite quotient map, and the ruled surface has Picard number two. Its orthogonal complement is the anti-invariant subspace. Decomposing $Q_-=xQ_++JC_++w$ in these eigenspaces gives $w^2=-2xJ$, hence

$$
Q_-\cdot j^*Q_-=4xJ.
\tag{19}
$$

Define the nef class

$$
T_0=d(Q_-+j^*Q_-)+16Q_+.
\tag{20}
$$

Symmetrizing (2) by the actual conic involution and using (8) and (10) gives an equality of nef classes on the right:

$$
T_0=S+j^*S+D+n(C_-+j^*C_-).
\tag{21}
$$

In particular $T_0-(S+D)$ is nef. Equations (18)–(20) give

$$
0<T_0^2=8d^2xJ+64dJ<12672.
\tag{22}
$$

Thus $T_0$ is ample on the abelian surface.

There is a small denominator bound. Put $k=dn=-N_-^2/2\in\mathbf Z$. Since $dQ_-=N_-+(k/d)C_-$ and $16Q_+=4R$ is integral,

$$
H_*:=dT_0
=d(N_-+j^*N_-)+k(C_-+j^*C_-)+16dQ_+
\tag{23}
$$

is an integral ample class. The denominator of $T_0$ is at most $d$, even though $Q_-$ itself may need multiplication by $d^2$.

The integral effective divisor $S+D$ is nef and is dominated by $T_0$ in the nef order. Therefore

$$
\boxed{H_*\cdot(S+D)<114048,
\qquad (S+D)^2<12672.}
\tag{24}
$$

The degree is an integer and the square is an even integer, giving bounds $114047$ and $12670$, respectively.

Pairing (21) with $Q_+$ also gives $2ny\le2dJ$. Therefore

$$
n\le\frac{dJ}{y}<144.
\tag{25}
$$

This is precisely the normal bound needed for the [del Pezzo terminal theorem](del-pezzo-abelian-cap-terminal-bound.md), with $M=144$.

## Zero conic cross intersection

If $y=0$, the nef isotropic classes $Q_+$ and $C_-$ are proportional. Their intersection with $C_+$ is one, so

$$
Q_+=C_-.
\tag{26}
$$

This is the parabolic configuration. The [mixed degree-ceiling argument](abelian-conic-parabolic-defect-bound.md#mixed-degree-ceiling), with ceiling eight on the conic normal degree and nine on the del Pezzo degree, applies to the same cancellation (11). It gives

$$
n\le8,
\qquad S^2\le288,
\qquad
H_*:=d^2Q_-+C_-,
\qquad H_*\cdot S\le1305.
\tag{27}
$$

Here $H_*$ is integral and ample. The same argument bounds its degree on $D$ by $2610$, and gives $b_3(W_+)\le256$. These bounds are independent of the other isotropic ray's shear. In particular they are all dominated by the uniform constants in (3)–(5).

## Topological consequence

Every irreducible endpoint centre and internal defect curve has positive integral degree against the relevant $H_*$. For an irreducible curve $Z\subset A$,

$$
g(\widetilde Z)\le1+\frac{Z^2}{2}.
\tag{28}
$$

All pairwise curve intersections on $A$ are nonnegative. Thus the degree and square bounds on $S$, with multiplicities, give (4). This includes the internal fixed-locus contributions through the valuation count in the abelian-interface theorem. In the parabolic case the sharper bounds are $N_{\mathrm{eff}}\le1305$ and $G_{\mathrm{eff}}\le1449$.

For the del Pezzo terminal cap, (25) or (27) allows $M=144$ in the terminal theorem. Hence

$$
b_3(W_-)\le2+1275968232\cdot144=183739425410.
\tag{29}
$$

For the conic terminal cap, the [general conic Euler formula](abelian-conic-parabolic-defect-bound.md#terminal-topology) gives

$$
b_3(W_+)=4+\Delta\cdot(\Delta+K_{S_+})
\le4+\frac{D^2}{2}.
\tag{30}
$$

The inequality uses $-h^*K_{S_+}=R$ nef. In the case $y>0$, (24) gives $D^2\le12670$, so $b_3(W_+)\le6339$. The parabolic bound is smaller. This proves (5).

Finally use the path-length cancellation from [the del Pezzo chain argument](abelian-del-pezzo-chain-bound.md#cancellation-of-the-path-length). Its restriction and Gysin rank estimates use the actual internal ruling maps and complementary endpoint Albanese images; they do not depend on the terminal Mori type. The mixed terminal second-Betti sum is five. Thus

$$
b_2(X_t)\le N_{\mathrm{eff}}+8.
\tag{31}
$$

Every double abelian surface has Euler number zero. The terminal Euler sum is $6-b_3(W_-)-b_3(W_+)$, and the blowup and internal fixed-locus corrections give

$$
e(X_t)=6-b_3(W_-)-b_3(W_+)
+2N_{\mathrm{eff}}-2G_{\mathrm{eff}}.
\tag{32}
$$

For a strict smooth Calabi–Yau threefold, (31)–(32) imply

$$
h^{1,1}(X_t)+h^{2,1}(X_t)
\le\frac{b_3(W_-)+b_3(W_+)}2
+N_{\mathrm{eff}}+G_{\mathrm{eff}}+13.
\tag{33}
$$

Using the harmless even upper bound $6340$ for the conic terminal third Betti number yields (6).

## Scope

The proof controls arbitrary endpoint boundary-curve blowups and arbitrary smooth internal abelian links. It uses the actual conic involution, the actual polarization cancellation, and an integral ample majorant of the total effective defect. No bound on the number of zero-defect internal links is required. The common-ray alternative is excluded by the del Pezzo endpoint's pure Albanese residual; the remaining zero-cross alternative is controlled by the parabolic inequality.

The completed mixed branch leaves no new numerical or terminal-topology gap under these hypotheses. The statement remains conditional on the indicated semistable degeneration and polarized terminal outputs.
