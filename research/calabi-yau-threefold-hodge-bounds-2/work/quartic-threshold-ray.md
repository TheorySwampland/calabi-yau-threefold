# Removing ordinary point planes from a quartic threshold model

Date: 2026-10-28. Starting state: 8620a6a. Status: new equivariant point-plane elimination, cumulative volume charge, Cartier descent with finite base locus, and exact residual curve criterion; pending separate mathematical review. The construction removes a specified class of threshold-producing divisors. It does not bound the compatibility number of every subsequent quotient MMP.

## Actual cover and result

Retain the primitive quartic extension and its normal closure $\mathscr L/R$ from [the source-transfer theorem](normal-closure-source-transfer.md). Thus

$$
G=S_4,\ H=S_3,\ h=6,
\qquad\text{or}\qquad
G=A_4,\ H=C_3,\ h=3.
\tag{1}
$$

Choose a smooth projective $G$-model $Z_0$ resolving the four conjugate morphisms $\rho_i:Z_0\to X_i$, where each $X_i$ is the original smooth strict Calabi–Yau source with its corresponding field inclusion. Write $\Omega_i=\rho_i^*\Omega_{X_i}$. These forms span the standard three-dimensional representation and satisfy $\sum_i\Omega_i=0$, as established in [the canonical-representation note](normal-closure-canonical-representation.md). Their span is not identified with the full canonical section space.

Put $m=m_3$ for the retained universal birational pluricanonical integer. Resolve its complete base ideal $G$-equivariantly, so

$$
|mK_{Z_0}|=|M_0|+F_0,
\qquad F_0\ge0,
\tag{2}
$$

with $M_0$ generated and its complete map birational. Let

$$
v_{\mathscr L}=\operatorname{vol}(K_{Z_0})
=\operatorname{vol}(\mathscr L).
$$

**Theorem.** There is a finite sequence of projective $G$-equivariant contractions of disjoint orbits of planes

$$
Z_0\longrightarrow\cdots\longrightarrow Z_*,
\qquad
P\simeq\mathbf P^2,\quad
N_{P/Z_j}\simeq\mathcal O_{\mathbf P^2}(-1),
\tag{3}
$$

such that:

* Every $Z_j$ is smooth and projective, and all four morphisms to $X_i$ descend throughout the sequence.
* $M_j=\operatorname{Mov}|mK_{Z_j}|$ is integral, nef and big, has finite base locus, and defines a birational map.
* At the endpoint, every plane of the type in (3) has $M_*|_P\simeq\mathcal O_P$.
* If a contracted plane has $M_j|_P\simeq\mathcal O_P(b_P)$, then $b_P$ is a positive integer and

$$
\boxed{
M_*^3=M_0^3+\sum_{\text{all contracted }P}b_P^3
\le m^3v_{\mathscr L}.
}
\tag{4}
$$

The quotient $q_*:Z_*\to W_*=Z_*/H$ has a descended Cartier divisor $D_*$ satisfying

$$
\boxed{
q_*^*D_*\sim hM_*,
\qquad
D_*\text{ nef and big},
\qquad
D_*^3=h^2M_*^3\le h^2m^3v_{\mathscr L}.
}
\tag{5}
$$

An actual subsystem of $|D_*|$ has finite base locus and is birational. The quotient still has a projective birational morphism to the original $X$.

This eliminates every positive ordinary point plane on the smooth common cover, including ramified planes. Étaleness is not a hypothesis of (3)–(5). Generation is replaced by finite base locus; no new resolution of those isolated base points is taken.

## Disjointness and projective contraction

Two distinct planes $P,P'\simeq\mathbf P^2$ with normal bundle $\mathcal O(-1)$ are disjoint. Indeed, write

$$
P'|_P\sim aH,\qquad P|_{P'}\sim bH',
\qquad a,b\ge0.
$$

Their intersection is effective on either plane, and the same triple intersection gives

$$
P^2P'=-a=b^2.
\tag{6}
$$

Thus $a=b=0$, and the intersection is empty. In particular, the distinct members of a $G$-orbit of such a plane are disjoint.

Here is a projective contraction of any one such orbit. Choose a $G$-invariant ample Cartier divisor $A$ for which $A-K_Z$ is ample, and let $a_P>0$ be its degree on a line in $P$. Set

$$
L=A+\sum_{P\text{ in the orbit}}a_PP.
\tag{7}
$$

On every selected plane, $L|_P=0$. On a curve not contained in those planes, the intersections with their effective divisors are nonnegative, while $A$ has positive degree. Therefore $L$ is nef and its zero curves are precisely the curves in the selected planes. It is big because it is the sum of an ample and an effective divisor.

Adjunction gives $K_Z|_P=\mathcal O_P(-2)$. Hence $L-K_Z$ has positive degree on every curve in a selected plane. Off those planes it has positive degree because $A-K_Z$ is ample. It is also big. The [ordinary base-point-free theorem, for example Fujino, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1), makes a multiple of $L$ generated. Its Stein contraction is projective and contracts exactly the selected planes.

The contraction of a smooth $\mathbf P^2$ with normal bundle $\mathcal O(-1)$ is the inverse of blowing up a smooth point; this is the corresponding case of [Mori's classification of smooth threefold extremal contractions](https://annals.math.princeton.edu/1982/116-1/p04). Thus the target $U$ is smooth. The construction is $G$-equivariant, since (7) and its complete section ring are $G$-invariant.

## Positive moving degree forces all four source contractions

Let $p:Z\to U$ contract one orbit as above, and suppose $M=\operatorname{Mov}|mK_Z|$ has finite base locus and

$$
M|_P\simeq\mathcal O_P(b),\qquad b>0
\tag{8}
$$

on one plane. At this stage all four source morphisms on $Z$ are still available.

Holomorphic top forms descend through the smooth blowdown as forms, independently of whether the source morphisms already descend. Write $\eta_i$ for the descended form on $U$ and $u=p(P)$. For the blowup valuation $P$,

$$
\operatorname{ord}_P(\Omega_i)
=2+\operatorname{ord}_u(\eta_i).
\tag{9}
$$

Let $M_U=p_*M$. Birational invariance of the complete pluricanonical system, and identification of its fixed prime divisors away from the contracted planes, give

$$
M_U=\operatorname{Mov}|mK_U|,
\qquad
p^*M_U=M+\sum_Pb_PP.
\tag{10}
$$

The coefficients in (10) follow by restricting to a line in each plane. All sections of $M_U$ therefore vanish to order at least $b$ at $u$. Multiplication by the fixed part identifies these sections with those of $mK_U$. Since $\eta_i^m$ belongs to that complete system, (8) forces

$$
\operatorname{ord}_u(\eta_i)\ge1
\quad\text{for every }i.
$$

Consequently every order in (9) is at least three.

For comparison, let $v_i$ be the restriction of the valuation of $P$ to the field of $X_i$, and let $e_i$ be the corresponding ramification index. The exact source-volume formula is

$$
\operatorname{ord}_P(\Omega_i)
=e_iA_{X_i}(v_i)-1.
\tag{11}
$$

Every inertia group is cyclic in characteristic zero. Its intersection with a sheet stabilizer $S_3$ or $C_3$ has order at most three, so $e_i\le3$. If $v_i$ were represented by a prime on smooth $X_i$, then $A_{X_i}(v_i)=1$, and (11) would be at most two. This contradicts (9).

Thus

$$
\boxed{
M|_P=\mathcal O_P(b),\ b>0
\quad\Longrightarrow\quad
v_i\text{ is exceptional over every }X_i.
}
\tag{12}
$$

Each $\rho_i(P)$ has dimension at most one. A projective plane admits no nonconstant morphism to a projective curve: the pullback of an ample class would be nonzero with square zero, which is impossible in $\operatorname{Pic}(\mathbf P^2)$. Hence every $\rho_i(P)$ is a point. The four source morphisms descend through $p$; one can see this from their graphs, whose images over $U$ are proper and quasi-finite, and therefore finite birational over the normal $U$.

This proves the source-preservation assertion without assuming that the cover is unramified near $P$. The order comparison uses the four actual source forms and the actual inertia bound, not the size of an unspecified invariant canonical summand.

In fact, this point-plane argument does not require primitive monodromy. For any quartic normal closure, each sheet stabilizer embeds in $S_3$, so its cyclic inertia still has order at most three. The four nonzero pulled-back source forms suffice; their linear independence or representation type is unused in (9)–(12). The displayed residual ray constants below retain the primitive scope (1).

## Finite base locus preserves nefness and the volume budget

Outside the finitely many contraction points, $|M_U|$ is identified with $|M|$. Thus a finite base locus stays finite under (10).

A Cartier divisor whose complete system has finite base locus is nef: for any integral curve, some section does not vanish identically on that curve, and its restriction to the normalization has nonnegative degree. The ratios of the complete system are unchanged, so $|M_U|$ remains birational and $M_U$ remains big.

For one plane, the intersection identities are

$$
M^2P=b^2,\qquad MP^2=-b,\qquad P^3=1.
$$

Using (10) and disjointness,

$$
\boxed{
M_U^3=M^3+\sum_Pb_P^3.
}
\tag{13}
$$

The cube can increase. Its upper bound is retained for a different reason: the actual effective fixed part on the new smooth model gives

$$
mK_U=M_U+F_U,\qquad F_U\ge0,
$$

and therefore

$$
M_U^3=\operatorname{vol}(M_U)
\le m^3\operatorname{vol}(K_U)
=m^3v_{\mathscr L}.
\tag{14}
$$

There is no assumption that pushing a divisor preserves its volume.

Contract a $G$-orbit whenever a plane of the stated type has positive moving degree. Every step lowers the Picard number and preserves the hypotheses just proved. The process therefore terminates. At the endpoint nefness makes every remaining such plane have moving degree zero. Telescoping (13), then applying (14), proves (4).

## Cartier norm descent without global generation

The line bundle $\mathcal O_{Z_*}(M_*)=\omega_{Z_*}^{\otimes m}(-F_*)$ has its natural $H$-linearization. At any point, the stabilizer acts on its one-dimensional fibre by a character whose order divides $h$. Its action on the fibre of $\mathcal O(hM_*)$ is therefore trivial.

This gives an actual descended line bundle on $W_*=Z_*/H$. For an elementary local proof, take an affine quotient neighbourhood. On its finite affine preimage, choose a section with prescribed compatible nonzero values on the finite orbit, and average over $H$. Triviality of the stabilizer action makes its averaged value nonzero. After shrinking, this invariant local generator trivializes the line bundle on the quotient. The resulting Cartier class is $D_*$ in (5).

For $s\in H^0(Z_*,M_*)$, the actual orbit products

$$
\operatorname{Nm}_H(s)=\prod_{\gamma\in H}\gamma s
\in H^0(Z_*,hM_*)^H
\tag{15}
$$

descend to sections of $D_*$. Away from the finite base locus of $|M_*|$, choose $s$ nonzero at every point of the finite orbit. Its norm is nonzero there. Thus the descended subsystem has finite base locus. It is birational by the same orbit-polynomial argument as in [the source-transfer construction](normal-closure-source-transfer.md#products-over-h-descend-a-generated-cartier-class): on the generic open set where $|M_*|$ is birational, the polynomial $s\mapsto\prod_\gamma s(\gamma z)$ determines the unordered $H$-orbit.

The Cartier divisor $D_*$ is consequently nef and big. Finite pullback and (14) give exactly (5). The four descended source maps are still morphisms, so the quotient has the required projective birational morphism $W_*\to X$.

In particular, an ordinary smooth-point blowdown on this quotient cannot have positive $D_*$-degree if its finite inverse image is étale over the exceptional plane. Such an inverse image is a disjoint union of $\mathbf P^2$'s with normal bundle $\mathcal O(-1)$, and positive $D_*$-degree would give positive $M_*$-degree on one of them, contradicting the endpoint property. The same exclusion applies whenever the actual lifted exceptional component is such a plane, regardless of ramification.

## The exact residual curve criterion

The following identity applies on the produced smooth cover and quotient, or on another stage where the same smooth finite-cover and Cartier data are actually available. Suppress the asterisks and write

$$
q:Z\to W,\qquad q^*D\sim hM,\qquad mK_Z=M+F,
\quad F\ge0.
\tag{16}
$$

Let $C\simeq\mathbf P^1$ lie in the smooth locus of $W$, assume it is not contained in the branch locus, and put

$$
k=-K_WC>0,\qquad n=DC>0,\qquad \tau_C=k/n.
\tag{17}
$$

Here $k$ is a positive integer. Over a neighbourhood of $C$, the finite map between smooth varieties is flat. Thus $\Gamma_0=q^{-1}C$ is a reduced local-complete-intersection curve. Let $\Gamma$ be one component of its normalization, of degree $\delta\le h$ over $C$, and write $g=g(\Gamma)$.

Let $B_\Gamma\ge0$ be the conductor divisor of the normalization of the **whole** reduced curve $\Gamma_0$, restricted to $\Gamma$, and set

$$
c=\deg B_\Gamma,\qquad f=F\cdot\Gamma.
$$

The conductor includes contact and intersections between different components; it is not replaced by the conductor of one component alone. The number $f$ may be negative.

**Proposition.** These actual data satisfy

$$
\boxed{
\frac{\delta n}{h}
=m\bigl(-\delta k+2g-2+2\delta+c\bigr)-f.
}
\tag{18}
$$

To prove it, let $R_q=K_Z-q^*K_W$. Adjunction for the regular embedding of $C$ and its flat inverse image gives

$$
\omega_{\Gamma_0}
=q_C^*\omega_C\otimes\mathcal O_{\Gamma_0}(R_q).
$$

Finite duality for normalization identifies its dualizing sheaf with the conductor times the pulled-back dualizing sheaf; this follows from [Stacks Project, Remark 48.20.12](https://stacks.math.columbia.edu/tag/0AX4), since
$\mathcal Hom(\nu_*\mathcal O_{\widetilde\Gamma_0},\mathcal O_{\Gamma_0})$
is the conductor and $\omega_{\Gamma_0}$ is invertible. Hence

$$
R_q\cdot\Gamma=2g-2+2\delta+c.
\tag{19}
$$

Equivalently, (19) is [Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) with the full conductor correction retained. Intersect (16) with $\Gamma$ and use $K_Z\Gamma=-\delta k+R_q\Gamma$ to obtain (18).

The normalized cover $\Gamma\to C$ is Galois with its component stabilizer $J\subset H$. If $n_e$ counts its branch points of inertia order $e$, the possible different degrees are

| $J$ | $\delta$ | $2g-2+2\delta$ |
| --- | --- | --- |
| $1$ | $1$ | $0$ |
| $C_2$ | $2$ | $n_2$ |
| $C_3$ | $3$ | $2n_3$ |
| $S_3$ | $6$ | $3n_2+4n_3$ |

Only the first and third rows occur for $H=C_3$. Formula (18) therefore measures actual branch count, conductor, and fixed-divisor intersection.

If the lift is rational, its conductor contribution is zero, and $f\ge0$, then (18) forces $k=1$ and

$$
n\le m(h-2),
\qquad
\boxed{\tau_C\ge\frac1{m(h-2)}\ge\frac1{4m}.}
\tag{20}
$$

More generally, (18) yields the necessary estimate

$$
\boxed{
2g+c+\frac{(-f)_+}{m}
\ge \frac1{hm\tau_C}-h+2.
}
\tag{21}
$$

Thus a collapsing threshold in this smooth-curve scope requires growing lifted genus, conductor, or negative intersection with the complete canonical fixed divisor.

If $q$ is étale over the whole $C$, then $\delta=1$, $g=c=0$, and (18) reduces to

$$
\boxed{F\cdot\Gamma=-mk-\frac nh<0.}
\tag{22}
$$

Therefore étaleness alone does not make the moving canonical degree vanish. The missing term is precisely the negative fixed-divisor intersection. Ordinary point planes have been removed by (3), but an arbitrary curve contraction has not.

## Remaining threshold requirement

The output is a new smooth common cover and quotient with all four source maps, a controlled nef Cartier norm class, and no positive ordinary point plane. The accumulated point-plane charge is bounded by the original canonical volume, rather than by a product of stepwise constants.

The argument does not assert that every exceptional surface above a quotient point is a projective plane with normal bundle $\mathcal O(-1)$. It also does not cover every curve-centred contraction, a ray lying in the quotient singular locus or branch divisor, or a later singular model whose normalization in $\mathscr L$ no longer supplies the smooth data in (16). Formula (21) records the remaining genus, conductor, and canonical fixed-part cost in its stated smooth-curve sector.

No uniform lower bound for the full finite-program compatibility number follows yet. In particular, neither the initial source minimum nor the global Hodge bound is declared bounded by this point-plane elimination.
