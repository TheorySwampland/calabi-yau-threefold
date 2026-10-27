# Uniform Hodge bound for an abelian interface

Date: 2026-10-27. Status: new synthesis of the completed endpoint, polarization, and discriminant arguments, pending separate mathematical review. It bounds every strict projective smoothing in the smooth-component semistable log Calabi–Yau class with an abelian double surface. It does not establish that an arbitrary strict projective Calabi–Yau threefold admits a degeneration in this class.

## Theorem

Let $\mathcal X\to T$ be a projective algebraic semistable degeneration of complex threefolds over a smooth pointed curve. Assume the total space is smooth, the irreducible components of the simple normal crossing central fiber $X_0$ are smooth and projective, and

$$
\omega_{X_0}\simeq\mathcal O_{X_0}.
\tag{1}
$$

Suppose the nearby smooth connected fibers satisfy

$$
K_{X_t}\simeq\mathcal O_{X_t},\qquad
H^1(X_t,\mathcal O_{X_t})=H^2(X_t,\mathcal O_{X_t})=0.
\tag{2}
$$

If one connected double surface of $X_0$ is abelian, then

$$
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)\le2\cdot10^{15}.}
\tag{3}
$$

No bound is imposed on the number of components, the degree of the endpoint isogeny, the individual endpoint Betti numbers before compatibility is used, or the anti-invariant part of an individual conic normal. The large constant is intended only to make uniformity explicit.

## Reduction to rational endpoints

The [abelian-interface theorem](abelian-interface-albanese-constraint.md) propagates one abelian double surface through the entire central fiber. There are no triple strata; strictness makes the incidence graph a path. Both endpoint components have $q=1$, $h^2(\mathcal O)=0$, and complementary elliptic Albanese pullback lines on their common abelian interface.

The [endpoint dichotomy](abelian-endpoint-fibre-dichotomy.md) gives two possibilities. A boundary Albanese map with connected fibers has rational general surface fiber. Otherwise its general boundary fiber has two connected components, and an actual connected degree-two étale base change makes that endpoint a two-boundary abelian link.

The [étale unfolding theorem](abelian-chain-etale-unfolding.md) handles the latter endpoints. If both ends have this second type, the unfolded path is a cycle and its smooth cover has positive irregularity. If exactly one does, unfolding yields a path with two rational endpoints, unless the covering smooth fiber already has positive irregularity. A smooth threefold with trivial canonical bundle and positive irregularity has a further finite étale cover of type $K3\times E$ or an abelian threefold, so Hodge pullback bounds the original Hodge sum by $42$ in that case.

It therefore suffices to handle two rational endpoints. The [product-interface cover](rational-abelian-chain-product-cover.md) extends over the given smoothing and reduces their boundary Albanese maps to the two projections

$$
A=C_-\times C_+,\qquad C_-\cdot C_+=1.
\tag{4}
$$

The covered smooth fibers remain strict projective Calabi–Yau threefolds. Finite étale trace splits Hodge pullback, so a bound upstairs is a bound downstairs, regardless of the cover degree.

Run the polarized endpoint Mori programs after making this cover. No claim is needed that a Mori contraction selected before the cover remains extremal after base change. Each actual program terminates in either a del Pezzo fibration over the endpoint elliptic curve or a conic Mori fibration over a ruled surface.

## Common numerical input

Fix the pulled-back global ample polarization. The [polarized Mori theorem](rational-abelian-cap-polarized-mmp.md) writes each endpoint boundary restriction as

$$
H_i=t_iN_i+B_i-E_i,
\qquad 0\le E_i\le t_iD_i,
\tag{5}
$$

where $N_i$ is the terminal normal, $D_i$ is the sum of the actual boundary blowup centers, and $B_i$ is a nef terminal base restriction. The coefficient bound is obtained by choosing contractions using the actual polarization.

The [internal-link transport theorem](abelian-link-polarization-transport.md) retains the possible variation of the actual ample restrictions along the chain. Its endpoint cancellation gives nef real classes $P_i,L_i$ satisfying

$$
N_-=P_-+L_+-L_-,\qquad
N_+=P_++L_--L_+,
\tag{6}
$$

where each $L_i$ is the corresponding positive rescaling of $B_i$. Moreover

$$
S:=P_-+P_+=N_-+N_+=D_-+D_++F
\tag{7}
$$

is the effective integral sum of all endpoint centers and all internal normal defects. Here $F$ includes every internal link with its actual multiplicities. These formulas use neither a constant transported polarization nor a global blowup presentation of the links.

## Del Pezzo and mixed output

If both terminal models are del Pezzo fibrations, the [full del Pezzo path theorem](abelian-del-pezzo-chain-bound.md) already proves

$$
h^{1,1}(X_t)+h^{2,1}(X_t)\le45{,}934{,}949{,}999.
\tag{8}
$$

Its key input is the isotropic decomposition $N_i=d_iQ_i-n_iC_i$ with $1\le d_i\le9$. The actual nef cancellation forces $Q_-\cdot Q_+<4$, bounds the total defect, and gives $n_i<36$. The [terminal theorem](del-pezzo-abelian-cap-terminal-bound.md) then bounds the actual del Pezzo family and its third Betti number.

If one terminal model is del Pezzo and the other conic, the [mixed Mori theorem](abelian-mixed-mori-bound.md) gives the following uniform estimates, including its parabolic subcase:

$$
\begin{aligned}
N_{\mathrm{eff}}&\le114047,&
G_{\mathrm{eff}}&\le120382,\\
b_3(W_{\mathrm{DP}})&\le183{,}739{,}425{,}410,&
b_3(W_{\mathrm{conic}})&\le6339.
\end{aligned}
\tag{9}
$$

The quantities $N_{\mathrm{eff}}$ and $G_{\mathrm{eff}}$ count the total endpoint and internal topology corrections, defined below. The mixed proof uses the actual conic involution to symmetrize the del Pezzo normal. A common normal/ramification ray is excluded by the positive residual Albanese coefficients; the remaining parabolic case is covered by the [parabolic scalar inequality](abelian-conic-parabolic-defect-bound.md#mixed-degree-ceiling). No virtual involution is required.

The topological estimate below turns (9) into a Hodge-sum bound below $10^{11}$, which is much smaller than (3).

## Two conic outputs

For a conic terminal model $W_i\to S_i$, let $h_i:A\to S_i$ be the boundary double cover, $j_i$ its deck involution, $R_i$ its ramification divisor, and $\Delta_i$ its discriminant. Put

$$
Q_i=\frac14R_i,\qquad U_i=h_i^*\Delta_i.
\tag{10}
$$

The [conic normal formula](rational-abelian-cap-mori-reduction.md#conic-output) is

$$
N_i+j_i^*N_i=16Q_i-U_i,
\qquad Q_i^2=0,\quad Q_i\cdot C_i=1,
\quad U_i\ge0.
\tag{11}
$$

The class $4Q_i$ is integral. The residual $L_i$ in (6) is invariant under $j_i$ and belongs to the nef cone spanned by $Q_i,C_i$, with strictly positive coefficient at $C_i$.

There is an integral ample class $H$ on $A$ for which

$$
\boxed{H\cdot(S+U_-+U_+)\le M:=88{,}646{,}400.}
\tag{12}
$$

Here are all cases of this assertion.

* If the two ramification rays are distinct and both off-diagonal homomorphisms of the involutions are nonzero, (12) is the [conic Perron theorem](abelian-conic-perron-bound.md). It uses the positive eigenform of the average involution action, with a uniform comparison to the integral product polarization.
* If one off-diagonal homomorphism vanishes, the [parabolic theorem](abelian-conic-parabolic-defect-bound.md) gives the stronger bound $296$. Its proof includes the case where both vanish and allows the other isogeny to have arbitrary degree.
* If the ramification rays coincide, the following argument gives the stronger bound $829$ and also explains why the direct-pair result extends to all internal links.

For the last case write $Q=Q_-$, $Q_+=Q/x$ with $x>0$. Equation (11) gives $N_i\cdot Q\le0$, whereas the nef sum $S$ has $S\cdot Q\ge0$. Thus both normal intersections vanish and $S\cdot Q=0$. Every effective summand of $S$ and of $U_i$ is parallel to $Q$. Also the nef classes $P_i$ in (6) are parallel to $Q$.

Write $S=mQ$. Comparing the invariant residuals in (6) gives

$$
N_-=aQ+k(C_+-xC_-),\qquad
N_+=(m-a)Q-k(C_+-xC_-),\qquad k>0.
\tag{13}
$$

This is the same positive scalar as in the [common-ramification proof](abelian-cap-common-ramification-bound.md); (6) replaces its direct-pair polarization comparison. If $d_i=N_i\cdot C_i\le8$, then

$$
d_-+\frac{d_+}{x}=m+2k,
\qquad m<8\left(1+\frac1x\right).
\tag{14}
$$

Since $4Q_i$ is integral, both $x$ and $1/x$ are positive multiples of $1/4$, hence $x\in\{1/4,1/2,1,2,4\}$. With $H=C_-+C_+$, (14) yields $H\cdot S<50$, so $H\cdot S\le49$.

The same relation gives $d_->-8/x$ and $d_+>-8x$. These integers therefore satisfy $\delta_i:=8-d_i\le39$. The invariant discriminant identity reduces to $U_i=2\delta_iQ_i$, because $N_i\cdot Q_i=0$. Consequently

$$
H\cdot U_i\le390,
\qquad H\cdot(S+U_-+U_+)\le49+390+390=829.
\tag{15}
$$

This exhausts the conic configurations and proves (12).

## Topology from the combined divisor

Let $r_i$ be the number of endpoint boundary-curve blowups. For internal link $j$, let $c_j$ be the number of interior fixed curves, $G_j$ their total genus, and $2p_j$ the number of isolated fixed points. Set

$$
N_{\mathrm{eff}}=r_-+r_++\sum_j(c_j+p_j),\qquad
G_{\mathrm{eff}}=\sum_{i,k}g(B_{ik})+\sum_jG_j.
\tag{16}
$$

The internal valuation budget and adjunction on the abelian surface give, for any integral ample $H$,

$$
N_{\mathrm{eff}}\le H\cdot S,
\qquad
G_{\mathrm{eff}}\le H\cdot S+\frac{S^2}{2}.
\tag{17}
$$

Singular defect curves are counted by their normalization genera, which are bounded by their arithmetic genera. Multiplicities and repeated centers cause no problem because all effective curves on $A$ are nef.

The [source-verified conic Euler calculation](abelian-conic-parabolic-defect-bound.md#terminal-topology) proves

$$
b_2(W_i)=3,\qquad
b_3(W_i)=4+\Delta_i\cdot(\Delta_i+K_{S_i})
\le4+\frac{U_i^2}{2}.
\tag{18}
$$

It uses the reduced nodal discriminant, the three fiber Euler numbers, and $-h_i^*K_{S_i}=R_i$ nef. Thus the total discriminant contribution is controlled by (12), even though the anti-invariant normal of a single conic cap can be arbitrarily large.

For completeness, the path-length cancellation in the [del Pezzo chain proof](abelian-del-pezzo-chain-bound.md#cancellation-of-the-path-length) is independent of the terminal Mori type. If

$$
\beta=b_2(W_-)+b_2(W_+)\le6,
\qquad \gamma=b_3(W_-)+b_3(W_+),
\tag{19}
$$

the same restriction and Gysin ranks give

$$
b_2(X_t)\le\beta+N_{\mathrm{eff}}+3.
\tag{20}
$$

Every terminal cap has $b_1=2$, so its Euler number is $2b_2-2-b_3$. Since all double abelian surfaces have Euler number zero, the exact smoothing Euler formula becomes

$$
e(X_t)=2\beta-4-\gamma
+2N_{\mathrm{eff}}-2G_{\mathrm{eff}}.
\tag{21}
$$

Combining (20)–(21) with strictness yields

$$
\boxed{h^{1,1}(X_t)+h^{2,1}(X_t)
\le\frac\gamma2+N_{\mathrm{eff}}+G_{\mathrm{eff}}+\beta+8.}
\tag{22}
$$

This also proves the claimed mixed bound from (9): use $\beta=5$ and round $\gamma/2$ upward to obtain at most $91{,}869{,}950{,}317$.

For two conic outputs, put $D=S+U_-+U_+$. Equations (17), (18), and (22) give

$$
\begin{aligned}
h^{1,1}(X_t)+h^{2,1}(X_t)
&\le18+2H\cdot S+\frac{S^2}{2}
+\frac{U_-^2+U_+^2}{4}\\
&\le18+2M+\frac{D^2}{2}\\
&\le18+2M+\frac{M^2}{4}\\
&=1{,}964{,}546{,}235{,}532{,}818<2\cdot10^{15}.
\end{aligned}
\tag{23}
$$

The second line uses nefness of every summand. The third uses Hodge index and $H^2\ge2$, because the square of an integral ample class on an abelian surface is a positive even integer. The bounds (8), (9), and the irregular-cover bound $42$ are smaller. Hodge injectivity under the actual étale covers therefore proves (3) for the original smooth fiber.

## Remaining global question

The theorem closes the abelian-interface branch under the stated smooth-component projective semistable log Calabi–Yau hypotheses. It includes arbitrary endpoint normal cross terms and arbitrary smooth internal links. Its proof uses actual ample classes throughout, and the [projective smoothing criterion](abelian-path-projective-smoothing-criterion.md) independently shows that these compatibility requirements are sufficient for constructing a smoothing when exact normal matching is supplied.

The unrestricted Hodge-boundedness question remains open in this work. There is no proved reduction of every strict projective Calabi–Yau threefold to a degeneration satisfying (1) with smooth components and an abelian double surface. Degenerations with other interfaces, triple strata, or singular components require their own arguments. The numerical constant and all new geometric deductions above remain subject to separate mathematical review.
