# Chern-null restriction on a canonical target

Date: 2026-10-14. Status: new deduction, pending independent review. This note transfers the active-divisor restriction through a smooth crepant resolution, including divisorial contractions which meet previously created singular points. The canonical target retains its smaller Picard number throughout the argument.

## Result

Let

$$
g:Z\longrightarrow Y
$$

be a projective crepant birational morphism from a smooth projective threefold with $K_Z\sim0$ to a projective $\mathbf Q$-factorial canonical threefold with $K_Y\sim0$. Let $L$ be a nef rational Cartier class on $Y$, and assume

$$
c_2(Z)g^*L=0.
\tag{1}
$$

Suppose $f:Y\to T$ is an actual projective primitive divisorial contraction, with normal target, exceptional prime $E$, and contracted ray $R$, and that $LR=0$.

**Restriction theorem.** One has

$$
\boxed{L|_E\equiv0.}
\tag{2}
$$

No assumption that $E$ avoids $\operatorname{Sing}Y$ is needed. The ray $R$ need not lift to a primitive extremal ray on $Z$. The assertion also holds for a nonprimitive crepant divisorial contraction whenever $L$ is numerically pulled back from its target, with (2) for each contracted prime.

In particular, suppose $Z$ is strict and has no proper algebraic fibration. Then every nonzero rational nef nonbig $L$ on $Y$ satisfies (1), by positive-Chern semiampleness on the smooth $Z$. Hence $Y$ satisfies the full property

$$
\boxed{L|_{E_R}\equiv0
\quad\text{for every actual divisorial ray }R\text{ with }LR=0.}
\tag{P}
$$

The same conclusion applies after any further sequence of projective crepant divisorial contractions: the composite from the same smooth $Z$ supplies the required resolution. It applies as well after another birational operation whenever an appropriate smooth projective crepant resolution is retained.

## Localization for the composite morphism

The relative numerical exact sequence gives a nef rational class $A$ on $T$ such that $L\equiv f^*A$. The target is canonical with trivial canonical class: push forward the compatible zero canonical divisor from $Y$, then compute discrepancies on a resolution above $Y$. Thus

$$
h=f\circ g:Z\longrightarrow T
$$

is a smooth crepant resolution. It need not be a primitive contraction.

Write $C_j$ for the irreducible components of the one-dimensional singular locus of $T$. At a general point of $C_j$, the transverse singularity is Du Val. Let $r_j$ be its ADE rank and let $G_j\subset\operatorname{SL}_2(\mathbf C)$ be its local group. The localization identity is

$$
c_2(Z)h^*A
=\widehat c_2(T)A
+\sum_j\left(r_j+1-\frac1{|G_j|}\right)A C_j.
\tag{3}
$$

Here $\widehat c_2$ is the orbifold second Chern class, rather than the Chern class obtained by pushing forward from a resolution. Formula (3) is the composite-morphism version of [type-iii-chern-budget.md](type-iii-chern-budget.md#orbifold-localization). Its proof does not count primitive steps.

To check this point explicitly, first take $A$ ample and sufficiently divisible and choose a general surface $S\in|mA|$. It avoids the finitely many exceptional images which are points and all exceptional nongeneric points on the curves $C_j$. It meets each $C_j$ transversely at general points. The inverse image $\widetilde S\subset Z$ is smooth, and crepancy makes $\widetilde S\to S$ the minimal resolution of its Du Val singularities. A full ADE tree of rank $r_j$ has Euler number $r_j+1$, while the corresponding orbifold point contributes $1/|G_j|$.

This surface correction is recorded in [Roulleau, §2.5, p. 7656](https://www.i2m.univ-amu.fr/perso/xavier.roulleau/Site_Pro_English/Publications_files/Roulleau,%20On%20generalized%20kummer%20surfaces%20and%20the%20orbifold%20Bogomolov-Miyaoka-Yau%20inequality.pdf#page=6). Adjunction on $S$ and $\widetilde S$ contributes the same cubic term because $h$ is crepant. Cancelling those terms and dividing by $m$ proves (3) for ample $A$. Both sides are linear numerical functionals, so the identity extends to every rational or real numerical divisor class.

The coefficient in (3) uses the full generic ADE resolution, even if several exceptional primes occur or the ruling components have monodromy. An intermediate divisorial factorization is irrelevant. Exceptional divisors over points do not meet $\widetilde S$ for a general $S$ as above, so they supply no term in this degree-two pairing. This is why the exceptional del Pezzo surfaces in the earlier star reduction cause no extra correction here.

[Graf–Kirschner, Proposition 6.9, pp. 905–906](https://www.numdam.org/item/10.5802/aif.3326.pdf#page=25) gives $\widehat c_2(T)A\ge0$ for ample $A$ on a projective klt threefold with numerically trivial canonical class. Approximation extends this to nef $A$. Every summand on the right of (3) is therefore nonnegative, and every displayed ADE coefficient is positive.

## Restriction to the exceptional prime

By (1), the left side of (3) vanishes. Consequently

$$
AC_j=0\qquad\text{for every }j.
\tag{4}
$$

If $f(E)$ is a point, then $f^*A|_E$ is already numerically trivial. If $f(E)=C$ is a curve, $C$ is a component of the singular locus of $T$ in codimension two. Indeed, a crepant exceptional divisor cannot dominate a codimension-two smooth centre: the transverse surface morphism would otherwise be a nontrivial crepant resolution of a smooth surface. Hence (4) gives $AC=0$.

For every curve $B\subset E$, either $f(B)$ is a point, or $B$ maps onto $C$ with positive degree. The projection formula in either case gives

$$
LB=(f^*A)B=0.
$$

This proves (2). The argument uses only the actual morphism $f$ and its composite with $g$, and so also proves the stated nonprimitive version. In particular,

$$
q_L(E,-)=0,
\tag{5}
$$

and every divisorial ray supported by an active prime is again active.

For the universal assertion (P), $g^*L$ is a nonzero rational nef nonbig class on the smooth strict $Z$. If its Chern pairing were positive, the usual positive-Chern semiampleness theorem would give a proper fibration of $Z$, contrary to the assumption. Miyaoka nonnegativity rules out a negative pairing. Thus (1) holds. This is the same smooth input used in [the inherited-restriction argument](chern-null-paired-elimination.md#the-inherited-restriction); it invokes no semiampleness theorem for an arbitrary nef class on singular $Y$.

## Incidence with a small ray

The Perron–Frobenius block estimate also survives on the canonical target. Assume $Z$ is strict and nonfibred, the Mori cone of $Y$ is rational polyhedral, and all its extremal rays define actual primitive divisorial or small contractions. Fix a nonzero rational nef nonbig $L$ on $Y$. Choose active exceptional primes $E_1,\ldots,E_a$, each supporting exactly one divisorial ray globally, with positive rational generators $f_i$. Form

$$
M_{ij}=f_iE_j,
\qquad
t_L=\dim\operatorname{span}\{S:\ S\text{ is a small extremal ray},\ LS=0\}.
\tag{6}
$$

Then

$$
\boxed{\text{At most }t_L\text{ irreducible blocks of }M
\text{ have nonnegative Perron spectral abscissa.}}
\tag{7}
$$

Here the exceptional primes may pass through the singularities of $Y$. The proof of [small-ray-pf-incidence.md](small-ray-pf-incidence.md) extends for the following precise reasons.

A primitive contraction has one-dimensional relative numerical curve space. Its exceptional prime therefore has ambient numerical curve space of dimension one when contracted to a point and dimension two when contracted to a curve. In the latter case its closed ambient curve cone is a two-dimensional angle with the contracted ray as one edge. This follows directly by pushing its curves to the centre curve and using the one-dimensional kernel of the pushforward on $N_1(Y)$.

If an exceptional prime $E$ satisfies $ES<0$ on a small ray, every curve of $S$ lies in $E$, and $S$ must be the second edge of that angle. Since $E$ is negative on both edges, $-E|_E$ is ample. The statement is meaningful for a $\mathbf Q$-Cartier prime: clear denominators and apply the same ample-minus-nef comparison used in the smooth proof. No smoothness or adjunction formula for $E$ is required.

For a distinct exceptional prime $T$ meeting $E$, their intersection is a nonzero effective rational curve cycle, so $E^2T<0$. It follows that $T$ is type III and $f_TE>0$. Indeed, if $f_TE=0$, relative numerical descent makes $E$ a numerical pullback from the target of the contraction of $T$; its restriction to $T$ comes from a curve or a point, forcing $TE^2=0$. A type-II prime cannot meet $E$, since all its curves have the divisorial ray class and nonnegative intersection with the distinct prime $E$. A paired prime cannot meet $E$ either: its two divisorial rulings make $E|_T$ nef, giving $TE^2\ge0$.

Thus every prime meeting a small-negative $E$ has an incoming incidence arrow to $E$, and all primes negative on one small ray belong to the same irreducible block. For one obstructing small ray per block, evaluation on positive effective divisors supported in those blocks gives a triangular matrix with negative diagonal, ordered by the condensation graph. Those obstructing rays are linearly independent. Property (P) makes every such ray $L$-trivial.

Finally, a block with nonnegative Perron spectral abscissa gives a nonzero effective rational divisor nonnegative on every divisorial ray. If it were also nonnegative on every small ray, it would be nef. Property (P) and Kodaira's lemma make it nonbig. Pulling back to $Z$ and applying effective-nef semiampleness would give a forbidden fibration. Every such block therefore has an obstructing small ray, proving (7).

This transports the block count while keeping $\rho(Y)$. It does not transport the smooth surface-degree list, nor bound the size of one block. The parameter $t_L$ is the full active small-ray span, not its quotient by the active divisorial span.

## Finite-cone consequence

Assume, in addition, that $Z$ is strict and nonfibred, that $Y$ is in the class LT of Nikulin–Shokurov, that its Mori cone is rational polyhedral, and that every extremal ray is an actual primitive divisorial contraction. Then

$$
\boxed{\text{Every nonzero nef class on }Y\text{ is big.}}
\tag{8}
$$

This is the canonical-target form of the finite-cone conclusion in [chern-null-paired-elimination.md](chern-null-paired-elimination.md). Its existing proof starts from the intermediate-model invariant: a $\mathbf Q$-factorial canonical class-LT model, finite cone, actual divisorial rays, property (P), and the impossibility of an effective nef nonbig divisor. Those hypotheses now hold on $Y$ itself. For the last one, an effective rational nef nonbig divisor on $Y$ pulls back to one on $Z$; threefold log abundance then gives a forbidden proper fibration of $Z$.

The algebraic part of that proof is unchanged. A proper nonbig Mori face without a repeated-prime pair gives a singular Metzler incidence matrix and hence an effective nef nonbig divisor. Thus every proper two-dimensional face is big. A globally unique divisorial ray can then be contracted; big rational supporting nef classes supply actual contractions of the new quotient rays. The repaired paired-ray neighbour lemma eliminates a repeated-prime pair by induction. With paired primes excluded, the face argument excludes every nonzero nef nonbig class. Property (P) remains available at each stage from the same smooth resolution and the restriction theorem above.

The class-LT assumption includes the required contraction and $\mathbf Q$-factoriality properties; see [Nikulin–Shokurov, Definition 1.3.1](https://arxiv.org/pdf/alg-geom/9401010v2#page=10). It is satisfied by a sequence of the divisorial contractions appearing after the smooth star flop, as recorded in §4.1 and §5 of that source and in the existing paired-elimination note. No assertion here applies the smooth numerical bound $\rho\le40$ to an arbitrary canonical model. The special numerical incidence constants required for such a bound have not been transported.

## Application after a star reduction

The completed [small-ray star reduction](small-ray-star-reduction.md) gives

$$
X\dashrightarrow Z\xrightarrow{g}Y,
\qquad \rho(Y)=\rho(X)-p,
$$

with $Z$ smooth and $g$ contracting $p$ disjoint rank-one del Pezzo surfaces to distinct points. Their degrees are $4,8,$ or $9$. If $D$ descends to $D_Y$, the construction preserves its cube and Hessian rank. When $c_2(Z)g^*D_Y=0$, the restriction theorem applies to every active actual divisorial contraction of $Y$, including one whose exceptional prime passes through one of these points.

If the birational class lies outside the class of smooth models admitting a proper fibration, then this $Z$ is nonfibred and the universal statement (P) applies. Consequently a resulting $Y$ which has a finite rational polyhedral cone and only actual divisorial rays cannot carry the descended nonzero nef cubic-zero class. Such a terminal stage would instead prove that the birational class admits a fibred smooth model.

The new point singularities are invisible to (3) against pulled-back divisors, irrespective of which of the three del Pezzo degrees occurs. This does not prove that a remaining small contraction avoids them. For one actual small contraction whose exceptional locus does avoid these points, the separate centre-avoidance argument supplies a lift and preserves a smooth crepant resolution through its flop. Arbitrary small contractions meeting the points remain outside that argument.

Thus the transferred restriction and the finite-cone conclusion retain the Picard-rank decrease on $Y$. The remaining iteration requirements are actual projective contractibility, preservation or recovery of a suitable finite cone when that conclusion is used, and control of small contractions through the canonical centres. No terminalization is inserted to recover the lost rank.

## Automatic Hessian transport

Keep the smooth crepant morphism $g:Z\to Y$ from the result, with $Y$ $\mathbf Q$-factorial. Let $L\in N^1(Y)_{\mathbf R}$ be any nonzero nef real numerical class satisfying

$$
D=g^*L,\qquad c_2(Z)D=0.
$$

Write $F_1,\ldots,F_e$ for all the $g$-exceptional primes and put $k=\rho(Z)-\rho(Y)$. Then

$$
\boxed{D|_{F_i}\equiv0\ \text{for every }i,\qquad k=e,\qquad
\operatorname{rank}q_D=\operatorname{rank}q_L.}
\tag{9}
$$

Consequently, with $\kappa_D=\rho(Z)-\operatorname{rank}q_D$ and $\kappa_L=\rho(Y)-\operatorname{rank}q_L$,

$$
\boxed{\kappa_L=\kappa_D-k=\kappa_D-e.}
\tag{10}
$$

To prove the restriction in (9), apply (3) directly to $g$, with target $Y$ and divisor $L$. Positivity and Chern nullity give $LC=0$ for every curve which is the image of an exceptional prime. Restriction to a prime over a point is automatically trivial. The same projection-formula argument used for (2) therefore gives $D|_{F_i}\equiv0$ for every exceptional prime, without an additional restriction hypothesis.

The [birational Hessian-rank formula](chern-null-hessian-transport.md#birational-rank-formula) now applies. Explicitly, $\mathbf Q$-factoriality of $Y$ gives

$$
N^1(Z)_{\mathbf R}
=g^*N^1(Y)_{\mathbf R}\oplus\operatorname{span}\{F_1,\ldots,F_e\}.
$$

Indeed, every divisor on $Z$ differs from the pullback of its pushforward by an exceptional divisor, and the negativity lemma makes these exceptional classes independent modulo pullbacks. Thus $k=e$. Their span is contained in $\operatorname{rad}q_D$ by the restriction just proved. Projection formula identifies the form on the pullback summand with $q_L$, proving (9)–(10).

This statement holds for real classes directly: the localization identity is an equality of real linear numerical functionals, and its positivity holds on the real nef cone. Rationality is needed only when one additionally invokes line-bundle descent or semiampleness; neither is used in this corollary. No nonbigness, nonfibration, or polyhedrality assumption is required. The Picard-rank decrease in a Chern-null crepant descent to a $\mathbf Q$-factorial canonical target therefore removes exactly that many Hessian radical directions.
