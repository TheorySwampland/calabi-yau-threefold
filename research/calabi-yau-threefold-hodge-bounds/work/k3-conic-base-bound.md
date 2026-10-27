# Conic base of an anticanonical K3 cap

Date: 2026-10-27. Status: derived bounded-base theorem and whole-path extension for two terminal conic bases of Picard number one. No anticanonical movability is assumed. The previous point/curve theorem remains unchanged.

## Statement

Let $W$ be an actual terminal model of the ordinary cap MMP in [the polarized K3 reduction](k3-cap-polarized-mmp.md), and suppose its Mori contraction is a conic fibration $f:W\to B$. Write $T\sim-K_W$ for its Du Val K3 boundary and $\mu:S\to T$ for the minimal K3 resolution.

Then the rational base surfaces $B$ belong to a bounded projective family, independently of whether the original anticanonical system moves.

There is also a paired conclusion. Consider the smooth projective semistable K3-path setup of [the point-base theorem](k3-path-fano-terminal-bound.md), with rationally connected caps and a strict projective Calabi–Yau general fiber. Suppose the two ordinary cap MMPs selected by one actual ample central polarization both end in conic Mori fibrations $W_\pm\to B_\pm$, with

$$
\rho(B_-)=\rho(B_+)=1.
\tag{CB1}
$$

Then the smoothing Hodge numbers are uniformly bounded. The original cap normals may be rigid and non-nef; arbitrary smooth internal links, gluing maps, and repeated roots are allowed.

## Finite K3 cover

The composite $h=f|_T\circ\mu:S\to B$ has generic degree two: on a general conic fiber the anticanonical divisor has degree two. Its Stein factorization is

$$
S\xrightarrow{p}Y\xrightarrow{g}B,
\qquad \deg g=2.
\tag{CB2}
$$

The first map is birational. Every curve it contracts has negative square on the smooth K3, hence is a smooth rational $(-2)$-curve. The exceptional intersection matrix is negative definite, so these curves form ADE configurations. Their contractions are rational double points. Consequently $Y$ is a Du Val K3 surface, $p$ is crepant, and $K_Y\sim0$.

The quadratic field extension is Galois. Normality identifies $B$ with the quotient of $Y$ by its deck involution. Let $D$ be its reduced divisorial branch locus. The codimension-one ramification formula gives

$$
K_Y=g^*(K_B+\tfrac12D),
\qquad K_B+\tfrac12D\sim_{\mathbb Q}0.
\tag{CB3}
$$

The divisor on the right is $\mathbb Q$-Cartier: invariant powers of the local canonical generator upstairs descend through the finite quotient. Its $\mathbb Q$-linear triviality follows by the norm map from $K_Y\sim0$.

For every divisorial valuation $E$ over $B$, choose an extension $F$ over $Y$. The finite-cover discrepancy formula is

$$
A(F,Y)=e(F/E)A(E,B,\tfrac12D),
\qquad e(F/E)\in\{1,2\}.
\tag{CB4}
$$

Since $Y$ is canonical, its log discrepancies, including those of divisors already on $Y$, are at least one. Thus $(B,\tfrac12D)$ is $\tfrac12$-lc. In particular $B$ is klt. The finite quotient and discrepancy formulas are the standard finite-cover formulas for pairs; see [Kollár, Chapter 2](https://web.math.princeton.edu/~kollar/book/chap2.pdf).

The original smooth cap is rationally connected. This property passes through its birational MMP and to the image $B$, so $B$ is rationally connected. Apply [Birkar, Theorem 1.6 or 1.7](https://arxiv.org/html/2305.18770v2) with dimension two and $\epsilon=1/2$. It gives boundedness up to isomorphism in codimension one. For normal projective surfaces such a birational map is an isomorphism: a nontrivial birational modification of a surface has an exceptional curve on at least one side. This proves actual boundedness of $B$.

This half-boundary is constructed on the **base** from the finite cover. No half-anticanonical boundary on $W$ has been introduced.

## Discriminant degree identity

Choose a very ample Cartier divisor $H_B$ from a bounded family of embeddings of these bases. Its square and $-K_B\cdot H_B$ are uniformly bounded. For the latter assertion, a general embedded hyperplane curve avoids the finitely many singular points; adjunction expresses $K_B\cdot H_B$ in its genus and degree, which range over finitely many Hilbert data.

Set

$$
q=h^*H_B,
\qquad n=\mu^*(T|_T).
\tag{CB5}
$$

Then $q$ is integral, nef and big, and $q^2=2H_B^2$. Let $\Delta$ be the reduced conic discriminant. The standard conic identity is

$$
f_*((-K_W)^2)=-4K_B-\Delta,
\qquad q\cdot n=H_B\cdot(-4K_B-\Delta).
\tag{CB6}
$$

Here the divisor identity is understood on the smooth codimension-one open set and then extended as a Weil divisor class. To see its coefficient, present the conic there as $2\xi+\pi^*L$ in the quotient projective bundle $\mathbb P_B(E)$ of rank three. Adjunction gives $-K_W=\xi-\pi^*(K_B+c_1(E)+L)$. Projective-bundle pushforward gives $f_*K_W^2=-4K_B-2c_1(E)-3L$, while the determinant discriminant has class $2c_1(E)+3L$. Terminal singularities are isolated, so no codimension-one correction is lost. The second equality is the projection formula for $T^2$ and $\mu$. See also [Tanaka, *Discriminant divisors for conic bundles*](https://doi.org/10.1093/qmath/haae046).

Fix constants $D_0,C_0>0$ such that all these choices satisfy

$$
2\le q^2\le D_0,
\qquad q\cdot n\le-4H_B\cdot K_B\le C_0.
\tag{CB7}
$$

If $R$ is a $q$-null root on $S$, then

$$
n\cdot R\ge0.
\tag{CB8}
$$

Indeed, this degree is zero if $\mu$ contracts $R$. Otherwise its image is a curve in a conic fiber, on which $-K_W$ is relatively ample.

The finite cover does not itself bound the anti-invariant part of $n$. Moreover, on the minimal resolution a formal identity $n+\sigma^*n=h^*(-4K_B-\Delta)$ can acquire exceptional-root corrections. Only the valid degree identity (CB6) and the vertical inequality (CB8) are used below.

## Paired Picard-one allocation

Use the actual effective complementary allocations from the point-base theorem:

$$
A_-=n_-+b_--b_+=\sum_a\lambda_ac_aC_a,
\qquad
A_+=n_++b_+-b_-=\sum_a(1-\lambda_a)c_aC_a,
\tag{CB9}
$$

where $0\le\lambda_a\le1$, $b_i=B_i/\Theta$ is the actual scaled base term, and every original coefficient satisfies $c_a\ge1/r$ for $r=\operatorname{lcm}(1,\ldots,20)$. These are numerical identities with chosen effective representatives. All cap increments and the total internal defect occur in this list.

Under (CB1), $b_i=x_iq_i$ with $x_i\ge0$. Put $d_i=q_i^2$, $m=q_-\cdot q_+$, and $a_i=q_i\cdot n_i$. Intersecting the effective allocations gives

$$
a_-+x_-d_--x_+m\ge0,
\qquad a_++x_+d_+-x_-m\ge0.
\tag{CB10}
$$

Suppose first that the two $q_i$ are not proportional. Hodge index and integrality give $m^2\ge d_-d_++1$. Define

$$
\eta=\sqrt{1+D_0^{-2}}-1>0,
\qquad X_0=C_0/\eta,
\qquad T_0=C_0+X_0D_0.
\tag{CB11}
$$

Writing $u=x_-\sqrt{d_-}$, $v=x_+\sqrt{d_+}$ and $t=m/\sqrt{d_-d_+}$, the sum of (CB10), divided by the respective square roots, gives

$$
(t-1)(u+v)\le\frac{a_-}{\sqrt{d_-}}+\frac{a_+}{\sqrt{d_+}}
\le\sqrt2C_0.
\tag{CB12}
$$

Since $t-1\ge\eta$, one obtains $x_i\le X_0$. Equations (CB10) then imply

$$
0\le q_i\cdot A_i\le T_0,
\qquad x_jm\le T_0,
\qquad a_i\ge-X_0D_0.
\tag{CB13}
$$

In particular (CB6) bounds $H_{B_i}\cdot\Delta_i$ above by $T_0$.

If the two $q_i$ are proportional, write $q_i=k_iq$ for an integral primitive nef and big class $q$, with positive integers $k_i\le\sqrt{D_0/2}$. The sum of the effective allocations gives

$$
0\le q\cdot A_i\le q\cdot(n_-+n_+)\le2C_0.
\tag{CB14}
$$

Since each $q\cdot n_i\le C_0$, their nonnegative sum also gives $q\cdot n_i\ge-C_0$. Thus the individual discriminant degrees are bounded in this case as well. Only the signed difference of the base coefficients matters; neither coefficient is asserted to be bounded separately.

## Root and genus budget

A bounded degree in a nef and big class alone would miss its null roots. The actual inequality (CB8) supplies the missing estimate. In the nonproportional case, for a $q_i$-null root $R$,

$$
A_i\cdot R\ge-b_j\cdot R,
\qquad
b_j\cdot R=x_jq_j\cdot R
\le x_j\sqrt{2m^2/d_i}\le T_0.
\tag{CB15}
$$

The middle estimate is Hodge index; $d_i\ge2$ gives the last inequality from (CB13). In the proportional case both base terms vanish on every common null root, so $A_i\cdot R\ge0$.

For completeness, write $A=A_{\mathrm{out}}+\sum e_jR_j$ relative to all null roots of an integral nef and big class $q$. If $q\cdot A\le T$ and $A\cdot R_j\ge-K$, then positive-degree components have total coefficient at most $T$. Hodge index gives $C\cdot R_j\le3(q\cdot C)$ for each such prime. The root coefficients therefore satisfy

$$
\mathsf C e=b,
\qquad b_j=A_{\mathrm{out}}\cdot R_j-A\cdot R_j\le3T+K.
\tag{CB16}
$$

There are at most 19 roots, and the maximum inverse-Cartan row sum is 170. Consequently

$$
\operatorname{mass}(A)\le T+19\cdot170(3T+K).
\tag{CB17}
$$

The inverse Cartan matrix is nonnegative; this argument does not require every entry of $b$ to be nonnegative. Apply (CB17) with $(T,K)=(T_0,T_0)$ in the nonproportional case and $(2C_0,0)$ in the proportional case. Complementary coefficients in (CB9) then bound the total original mass $M$, including all repeated cap roots and link defects.

Assign each original occurrence to an allocation of weight at least $1/2$. Its allocated coefficient is at least $1/(2r)$. A bound $q\cdot A\le T$ then gives $q\cdot C_a\le2rT$ on that side, and

$$
\sum_{C_a^2\ge0}c_aC_a^2
\le\frac{2}{q^2}\sum_a(\text{allocated coefficient})(q\cdot C_a)^2
\le\frac{4rT^2}{q^2}.
\tag{CB18}
$$

Adjunction bounds the total weighted normalization genus $G$ as well. Negative prime curves are rational roots. This proves both budgets without controlling the anti-invariant normal classes.

## Terminal conic topology

It remains to bound $b_3(W_i)$ from the bounded discriminant degrees. The bases and reduced discriminant curves belong to bounded families of embedded pairs: the base embeddings have bounded degree, and the discriminant curves have bounded degree in those embeddings.

All singularities of an actual cap MMP model lie on its boundary. For a divisorial step its center lies in the new boundary by $T_{\mathrm{old}}=f^*T_{\mathrm{new}}-aE$; for a flip the flipped curves have negative new boundary degree and are contained in it. Thus smoothness off the boundary persists from the smooth initial cap. At a smooth boundary point, the index cover and zero different force ambient regularity. The [accepted index lemma](k3-path-fano-terminal-bound.md) consequently gives

$$
\#\operatorname{Sing}W\le19,
\qquad rK_W\text{ Cartier}.
\tag{CB19}
$$

Put $\Sigma=\operatorname{Sing}B\cup f(\operatorname{Sing}W)$. Its cardinality is bounded, since $B$ ranges over a bounded family of normal surfaces. Over $B\setminus\Sigma$ this is a conic bundle with smooth total space. Its conic embedding follows from [Mori–Prokhorov, *On Q-conic bundles*, Corollary 2.4.2](https://www.kurims.kyoto-u.ac.jp/~prims/pdf/44-2/44-2-13.pdf). The local symmetric-matrix equation shows that the discriminant is smooth at rank two; at rank one, total-space smoothness makes the first-order pencil of binary quadrics basepoint free, so the determinant has a nondegenerate quadratic leading term. Thus the discriminant has only ordinary double points. Rank-two conics have Euler characteristic three, and smooth conics and double lines have Euler characteristic two. The Euler characteristic is therefore bounded by the topology of the bounded discriminant pair and its finite rank-one locus.

Here is a uniform bound for each omitted fiber, which includes singular-base points. A klt surface germ is a finite quotient of a smooth surface germ. Pull back to its smooth local cover and normalize, obtaining $f':W'\to U$, with $U$ smooth. A threefold Mori conic fibration is equidimensional. The finite map $W'\to W$ is therefore unramified off a set of codimension at least two: the base cover ramifies only at its isolated singular point, whose inverse image is a curve. It is quasi-étale, so $W'$ is terminal and Cohen–Macaulay, and $rK_{W'}$ remains Cartier by pullback. This normalized quotient construction, including terminality, is exactly Mori–Prokhorov §2.4. The normalized base change is equidimensional, hence flat over the smooth surface $U$.

The relatively ample line bundle $-rK_{W'}$ has degree $2r$ on the general fiber and hence on every scheme fiber. Every irreducible component of a reduced fiber has positive integral degree, so there are at most $2r$ such components. Relative Kawamata–Viehweg vanishing gives $Rf'_*\mathcal O_{W'}=\mathcal O_U$. Flat proper base change then gives $H^1(\mathcal O_F)=0$ for every scheme fiber $F$, and therefore for its reduction. Its reduction is a connected rational tree. Its Euler characteristic is at most $2r+1$.

The original reduced fiber is the finite-group quotient of this rational tree. Rational cohomology of a finite quotient is the invariant part, so its $H^1$ vanishes and its $b_2$ is at most $2r$. Its Euler characteristic is therefore between $1$ and $2r+1$. This uniformly bounds every omitted fiber contribution, and hence $e(W)$.

Finally $\rho(W)=\rho(B)+1=2$. Because $W$ occurs in an ordinary MMP from a smooth rationally connected cap, the terminal Betti identities used in the point-base proof give $b_1=b_5=0$ and $b_2=b_4=\rho(W)=2$. Therefore

$$
b_3(W)=6-e(W)
\tag{CB20}
$$

is uniformly bounded. This controls terminal topology without asserting boundedness of the conic total spaces or bounding threefold Milnor numbers.

## Smoothing and scope

The bounded mass and weighted genus in (CB17)–(CB18), together with bounded terminal $b_3$, are precisely the inputs of the accepted terminal-MMP topology argument. Divisorial steps consume at least $1/r$ of mass; curve contractions contribute twice their normalization genus to $IH^3$; flips preserve $IH^3$; and point contractions are controlled by source depth, which is bounded by the number of preceding divisorial steps. The smooth-link divisor budget and semistable restriction formula then bound both smoothing Hodge numbers and cancel the unrestricted number of zero-defect links. This proves the paired conclusion under (CB1).

The bounded-base theorem has no Picard-number-one hypothesis. The paired extension does: for a higher-rank surface base, the actual nef base class $b_i$ need not be a scalar multiple of one bounded $q_i$. The two-variable inequalities (CB10) then do not control its cross terms or the null-root correction in (CB15). No general nef-big completion of the normal, no mixed surface/curve extension, and no universal Calabi–Yau degeneration reduction are asserted here.
