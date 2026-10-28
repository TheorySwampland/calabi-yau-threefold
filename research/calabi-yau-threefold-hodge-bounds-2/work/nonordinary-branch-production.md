# A finite cluster of even branch blowups

Date: 2026-10-28. Status: new point-cluster production theorem, with complete derivations below; pending separate mathematical review. This extends the one-blowup mechanism in [nonordinary-branch-surface.md](nonordinary-branch-surface.md) to arbitrarily many successive even point blowups satisfying the separation and reduced-tangent conditions below. No bound for the number or depth of the blowups is assumed. No assertion is made that an arbitrary isolated branch singularity admits such a resolution.

## Result

Let $X$ be a strict smooth projective Calabi–Yau threefold, let $F=\mathbf C(X)$, and let $K\subset F$ be a non-Galois cubic subfield with a rationally connected smooth projective model. Let $L/K$ be its $S_3$ normal closure, put $H=\operatorname{Gal}(L/F)\simeq C_2$, and write

$$
q:Z=\operatorname{Norm}_{L}(X)\longrightarrow X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad B\in|2N|
\tag{1}
$$

for the original normal double cover and its reduced branch divisor.

Assume $N$ is ample and $\operatorname{Sing}(B)$ is finite. Consider an actual finite sequence of point blowups

$$
W_n\xrightarrow{\pi_n}W_{n-1}\longrightarrow\cdots
\xrightarrow{\pi_1}W_0=X,
\tag{2}
$$

with strict branch transforms $S_i\subset W_i$. Require the following geometry.

* Every centre $p_i$ is a singular point of $S_{i-1}$ of even multiplicity $m_i=2r_i\ge6$.
* The degree-$2r_i$ projectivized tangent curve of $S_{i-1}$ at $p_i$ is reduced.
* At the time of each blowup, its centre lies on at most one existing exceptional prime. Thus no centre is on an intersection of two exceptional primes.
* The remaining singularities of $S_n$ are isolated, have multiplicities between two and five, and its strict transform is smooth after blowing up each of these remaining points once. The possibility that $S_n$ is already smooth is included.

**Theorem.** If $n\ge1$, this configuration cannot be the branch of the actual cubic normal closure (1). If $n=0$, the original $Z$ is canonical and the source has an actual finite cubic morphism to a normal rationally connected target. Consequently the sources admitting a sequence (2), including the empty sequence, are uniformly Hodge bounded, and their normal-closure canonical volumes are uniformly bounded.

The proof produces nefness on the actual model $W_n$; it does not assume a nef corrected adjoint. Its new input is an elementary plane-curve inequality which controls all earlier exceptional surfaces after their children have been blown up. The final exceptional surface then supplies the orbit used by the global contact argument.

## A plane-curve nefness lemma

Let $D\subset\mathbf P^2$ be a reduced plane curve of degree $2r$, with $r\ge3$. Let $p_1,\ldots,p_s$ be distinct points and choose integers $r_j\ge3$ such that

$$
2r_j\le\operatorname{mult}_{p_j}D.
\tag{3}
$$

Let $T\to\mathbf P^2$ be their blowup, with line pullback $h$ and exceptional curves $e_j$. Then

$$
\boxed{Q=(r-2)h-\sum_j(r_j-2)e_j\text{ is nef}.}
\tag{4}
$$

The degree bound gives $r_j\le r$. The exceptional curves have $Q\cdot e_j=r_j-2>0$. It remains to test the strict transform of an irreducible plane curve $C$ of degree $d$. Put

$$
\mu_j=\operatorname{mult}_{p_j}C,
\qquad M_C=\sum_j\mu_j.
$$

If $M_C\le d$, then

$$
Q\cdot\widetilde C
=(r-2)d-\sum_j(r_j-2)\mu_j
\ge(r-2)(d-M_C)\ge0.
\tag{5}
$$

Suppose $M_C\ge d$. If $C$ is not a component of $D$, local intersection multiplicity and Bézout give

$$
\sum_j2r_j\mu_j\le D\cdot C=2rd.
$$

Therefore

$$
Q\cdot\widetilde C
\ge-2d+2M_C\ge0.
\tag{6}
$$

If $C$ is a component of $D$, write $D=C+D'$; reducedness ensures that $D'$ does not contain $C$. Put $\nu_j=\operatorname{mult}_{p_j}D'$. Then

$$
2r_j\le\mu_j+\nu_j,
\qquad
\sum_j\mu_j\nu_j\le d(2r-d).
\tag{7}
$$

For the integral plane curve $C$, adjunction on the plane blown up at the distinct $p_j$ gives $p_a(\widetilde C)=p_a(C)-\sum_j\mu_j(\mu_j-1)/2$. Since the strict transform is an integral projective curve, its arithmetic genus is nonnegative. Thus

$$
\sum_j\mu_j(\mu_j-1)
\le(d-1)(d-2).
\tag{8}
$$

Combining (7)–(8),

$$
\sum_j2r_j\mu_j
\le\sum_j(\mu_j^2+\mu_j\nu_j)
\le2rd-3d+2+M_C.
$$

It follows that

$$
Q\cdot\widetilde C
\ge\frac{3M_C-d-2}{2}
\ge d-1\ge0.
\tag{9}
$$

Equations (5)–(9) prove (4). The argument includes reducible $D$ and tests its own components; testing only curves outside the tangent curve would not establish nefness.

## The actual corrected adjoint on the cluster

Put $a_i=r_i-2>0$. Since every multiplicity in the actual sequence is even, the reduced branch of the normalization over $W_i$ is precisely $S_i$: no exceptional prime is added to that branch. Let $N_i$ be its half-branch line bundle, so

$$
N_0=N,
\qquad N_i=\pi_i^*N_{i-1}-r_iE_i,
\qquad S_i\in|2N_i|.
$$

Define the integral Cartier divisor

$$
A_i=K_{W_i}+N_i,
\qquad A_0=N.
$$

The point-blowup canonical formula gives the exact recurrence

$$
\boxed{A_i=\pi_i^*A_{i-1}-a_iE_i.}
\tag{10}
$$

Here $E_i$ initially denotes the exceptional plane; its subsequent strict transform is denoted by the same symbol when no ambiguity arises. We use the actual line bundle $A=A_n$ on $W_n$, rather than an arbitrary model of the field.

Call a later centre a child of $E_i$ if it lies on the strict transform of $E_i$ at that time. The separation hypothesis makes the final $E_i$ the blowup of its original plane at the distinct child points. A later centre on the intersection with a child exceptional prime is excluded, so no further infinitely near blowup of that surface has been omitted. By (10),

$$
\boxed{A|_{E_i}=a_i h_i-\sum_{j\text{ child of }i}a_j e_{ij}.}
\tag{11}
$$

The child multiplicity satisfies the hypothesis of the plane lemma. Indeed, on the original exceptional plane, the branch strict transform has local equation

$$
f_{2r_i}+\rho f_{2r_i+1}+\cdots=0.
$$

At any child point away from earlier child centres, its ambient multiplicity is at most the multiplicity of the restricted tangent equation $f_{2r_i}$. The previous blowups are isomorphisms there. Thus

$$
2r_j\le\operatorname{mult}_{p_j}(f_{2r_i}=0).
\tag{12}
$$

The tangent curve is reduced by hypothesis, so (4) applies to (11). Every restriction $A|_{E_i}$ is nef. Every curve contracted by $W_n\to X$ is contained in one of these exceptional surfaces; hence

$$
\boxed{A\text{ is nef relative to }X.}
\tag{13}
$$

No restriction on the number of children or the depth of the cluster has entered.

## Surface parity gives global nefness

Write $\pi:W_n\to X$ for the composite. Fix the source volume form, so its canonical divisor on $W_n$ is the effective exceptional divisor

$$
K_{W_n}^{\Omega}=\sum_i k_iE_i,
\qquad k_i\ge2.
\tag{14}
$$

The inequality holds because every exceptional valuation is centred at a point of the original smooth threefold; it also follows directly by repeatedly pulling back the point-blowup formula.

Let $\rho:\widehat W\to W_n$ blow up the remaining low singular points $q_\alpha$ of $S_n$, of multiplicities $2\le\ell_\alpha\le5$. Let $F_\alpha$ be their exceptional planes, let $S\subset\widehat W$ be the now smooth branch strict transform, and put $\widehat A=\rho^*A$. These low-point blowups are auxiliary; they do not alter the actual canonical-cover model.

The divisor $B$ is connected because it is ample, and isolated singularities force it to be irreducible. It is normal, being a hypersurface smooth in codimension one. Thus $S$ is a smooth integral surface and $S\to B$ is a projective resolution.

Adjunction, $S_n\sim2N_n$, and the point-blowup formula give

$$
\boxed{
2P\sim K_S+\Delta,
\quad P=\widehat A|_S,
\quad
\Delta=
\left(\rho^*K_{W_n}^{\Omega}
+\sum_\alpha(\ell_\alpha-2)F_\alpha\right)|_S.
}
\tag{15}
$$

This is an effective divisor. Every component $C$ is exceptional for $S\to B$ and has negative self-intersection. Indeed, the pullback of an ample Cartier divisor on the projective normal surface $B$ has positive square and zero intersection with $C$; the surface Hodge index theorem gives $C^2<0$, since a nonzero effective curve is not numerically zero. By (13),

$$
P\cdot C\ge0
\qquad\text{for every component }C\text{ of }\Delta.
\tag{16}
$$

When $n\ge1$, at least one component of the intersection with an actual high exceptional divisor occurs in $\Delta$ with coefficient at least two, by (14). The further blowups do not remove the entire strict-transform intersection curve. Other coefficients may be zero or one, including an auxiliary multiplicity-three component; they are retained in (15).

Suppose $P$ is not nef, and choose a $P$-negative extremal ray. Effective-divisor intersection shows that a ray with negative $\Delta$-degree is generated by a component of $\Delta$, contrary to (16). The chosen ray is therefore $K_S$-negative. Apply the ordinary surface cone and contraction theorem, in the form used in [the mixed ordinary-branch proof](mixed-ordinary-branch.md#nefness-with-the-coefficient-one-component).

* A birational contraction has exceptional $(-1)$-curve $C$. Since it is not a component of $\Delta$, one has $2P\cdot C=-1+\Delta\cdot C\ge-1$, inconsistent with a negative even integer.
* For a contraction to a curve, a general fibre $G$ is rational and $K_S\cdot G=-2$. Any component $C$ of $\Delta$ with coefficient at least two and negative square is horizontal: every contracted curve lies on the same numerical ray as $G$ and would have square zero. Thus $\Delta\cdot G\ge2$, giving $2P\cdot G\ge0$.
* A contraction to a point has $\rho(S)=1$, inconsistent with the negative square of an exceptional component.

Consequently $P$ is nef. The argument uses an ordinary surface contraction with boundary zero; the coefficients of $\Delta$ are not being treated as a log boundary.

Every curve on $\widehat W$ which is contracted over $X$ has nonnegative $\widehat A$-degree by (13), and curves contained in $S$ have nonnegative degree by the preceding paragraph. For every other curve, use the effective rational representative

$$
\boxed{
\widehat A\sim_{\mathbf Q}
\frac12S+\rho^*K_{W_n}^{\Omega}
+\sum_\alpha\frac{\ell_\alpha}{2}F_\alpha.
}
\tag{17}
$$

It has nonnegative intersection with a curve contained in none of these divisors. These cases cover every curve, so $\widehat A$ is nef and nefness descends to the actual $A$.

Choose the last actual blowup, indexed by $n$. Its exceptional plane has no children, and

$$
A|_{E_n}=a_n\mathcal O_{\mathbf P^2}(1).
$$

The auxiliary low blowups merely pull back this restriction. Intersecting (17) with $\widehat A^2$, all terms are nonnegative, and the term corresponding to $E_n$ gives

$$
\boxed{A^3=\widehat A^3\ge k_n a_n^2>0.}
\tag{18}
$$

Thus $A$ is nef and big on the actual model, with no uniform bound on its cube being asserted.

## The actual cover and its exceptional orbit

Let $q_n:Y_n\to W_n$ be normalization in $L$. Its branch is $S_n$. At a remaining low point, one blowup makes the strict branch smooth. The local argument in [the arbitrary-tangency lemma](nonordinary-branch-surface.md#tangency-and-the-canonical-double-cover) shows that the original half-branch pair is klt there: its crepant exceptional coefficient is $\ell_\alpha/2-2\le1/2$, and the pair with half coefficients on two distinct smooth divisors is klt. Away from these finitely many points, the cover is smooth. Hence $Y_n$ is canonical and

$$
\boxed{K_{Y_n}=q_n^*A.}
\tag{19}
$$

Equations (18)–(19) give a projective canonical contraction $c:Y_n\to Y_{\mathrm{can}}$. The canonical model carries the regular $S_3$ action on the field $L$.

Every exceptional prime of $W_n\to X$ has exactly one prime above it in $Y_n$, individually stable under $H$. At the creation of that valuation its residue double cover is branched along the nonempty reduced tangent curve of degree $2r_i$, which is not a square. Later modifications preserve this residue field and its nontrivial involution. Since $q_n$ is finite, these are all the primes of $Y_n$ exceptional over the original $X$.

At the last exceptional plane $E_n$, its reduced preimage is the actual normal double plane

$$
\tau:P_n\longrightarrow E_n\simeq\mathbf P^2
$$

branched in the reduced degree-$2r_n$ tangent curve. Put $J=\tau^*\mathcal O(1)$. The restriction

$$
K_{Y_n}|_{P_n}=a_nJ
\tag{20}
$$

is ample, so $P_n$ maps finitely and birationally to a prime of the canonical model and is its normalization.

The stabilizer of this prime is exactly $H$. Indeed, a hypothetical full $S_3$ stabilizer acts faithfully and regularly on $P_n$: tame inertia is central in its decomposition group over $\mathbf C$, while the centre of $S_3$ is trivial. For $r_n\ge4$, the complete dualizing system of $P_n$ is its double-plane morphism followed by a Veronese embedding, so its deck involution is central in its regular automorphism group. For $r_n=3$, the normal Gorenstein double plane has trivial dualizing sheaf, Euler characteristic two, and torsion-free Picard group; preservation of the positive multiple (20) therefore preserves $J$ and again centralizes the double-plane involution. These arguments, which do not require rational surface singularities, are proved in [the singular double-plane lemma](nonordinary-branch-surface.md#the-intrinsic-involution-of-a-singular-double-plane).

A transposition cannot be central in a faithful $S_3$ action. Thus the orbit has three primes, and the other two are exchanged by $H$. Their strict transforms cannot be any of the individually $H$-stable source-exceptional primes. They therefore lie over a represented prime divisor $D\subset X$, with the double cover split and unramified at its generic point.

## Contact on the original source

The order of the pulled-back source volume form at the last exceptional prime is

$$
\operatorname{ord}_{P_n}\Omega_X=k_n\ge2,
\tag{21}
$$

because the double cover is unramified at its generic point. The value is the full source discrepancy coefficient $k_n$, not the local coefficient two of only the last blowup.

Conjugation transports this order to one of the other two source forms at each represented orbit mate. There the original source form is a unit. The trace relation and the actual anti-invariant section $s\in H^0(X,N)$ consequently give the global contact factorization

$$
\boxed{b=s^2+d_D^{\,k_n}u,\qquad k_n\ge2,}
\tag{22}
$$

with $s|_D$ nonzero. This is the [source contact lemma](conductor-field-descent.md#a-contact-lemma-that-does-not-require-normality), applied to the original cover (1), without replacing its field or branch.

Every zero of $s|_D$ lies in $\operatorname{Sing}(B)$: differentiate (22), using $k_n\ge2$. Since that singular locus is finite, a nonzero section on the integral surface $D$ cannot have such a nonempty Cartier zero locus. Hence $N|_D$ is trivial, contradicting the ampleness of $N$.

This proves the exclusion when $n\ge1$.

If $n=0$, the assumed terminal low-point condition applies directly to $B$. The same local canonicality argument shows that the original $Z$ is canonical. Its canonical bundle is $q^*N$, which is ample, so $Z$ is itself the canonical model. The full $S_3$ action is regular on $Z$ and gives the actual finite cubic morphism

$$
X=Z/H\longrightarrow Z/S_3.
$$

Its target has the prescribed rationally connected field $K$. The inherited [canonical-normalization boundedness theorem](cubic-residual-bound.md#result) applies with degree three and gives the stated source-Hodge and normal-closure-volume bounds.

## Scope

The number of points and their depth in the sequence are unrestricted. The new production step is the nefness of the modified earlier exceptional surfaces, rather than only the last plane. Reduced tangent curves, the exclusion of centres on two exceptional primes, and the even multiplicities of the actual high blowups are used explicitly.

Odd high centres add exceptional components to the double-cover branch and change the child multiplicity inequalities. Repeated tangent components can make the residue cover reducible or nonnormal and invalidate the plane-component estimate. Centres on exceptional intersections require a different surface restriction calculation. The theorem does not remove these cases or assert a uniform resolution algorithm for arbitrary isolated branch points.

The odd-centre change can genuinely destroy relative nefness even in a two-step local resolution. Let $M=2r+1\ge7$, let $f_M(x,y)$ be a product of $M$ distinct binary linear forms, and consider the isolated branch germ $b=f_M(x,y)+z^{2M}$. After its first point blowup, the strict branch in the $z$-chart is $f_M(u,v)+z^M=0$, an ordinary point of multiplicity $M$ on the odd exceptional branch plane. The total reduced branch multiplicity at this point is $M+1=2r+2$. One more point blowup makes the strict branch smooth, but the corrected adjoint restricts on the strict parent plane to

$$
(r-2)h-(r-1)e,
$$

which has degree $-1$ on every ruling curve of class $h-e$. Both tangent curves are reduced. This is a local obstruction to dropping the evenness hypothesis; it is not an asserted projective cubic normal-closure example.

Positive-dimensional branch singular loci and nonample half-branch bundles also remain untreated. No unrestricted cubic or Calabi–Yau Hodge bound is concluded.
