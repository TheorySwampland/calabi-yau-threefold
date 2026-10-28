# Proper Noether fields and symmetry of the parameter frame

Date: 2026-10-28. Starting state: `610b294`. Status: new exact proper-field criterion and a weighted selector alternative, with proofs below; pending separate mathematical review. A proper field is produced when the stated extra frame symmetry exists. No theorem here forces that symmetry for every residual source, and no Hodge bound is inferred in its absence.

## Source and result

Retain the actual source of [the trace–socle theorem](quadratic-graded-lift.md#normalization-produces-an-actual-canonical-model): $X$ is a smooth strict projective Calabi–Yau threefold of Picard number one, $H$ is its actual minimum positive integral movable-volume selector, and its full section ring

$$
R=\bigoplus_{n\ge0}H^0(X,nH)
$$

is standard graded. In particular $H$ is very ample. Write $V=H^3$, and assume $\pi_1(X)$ is finite. This is the remaining fundamental-group scope; the infinite-fundamental-group sector was already bounded in the unit.

Choose a linear Noether frame

$$
P=\langle x_0,x_1,x_2,x_3\rangle\subset R_1,
\qquad S=\operatorname{Sym}P\subset R,
\qquad A_S=R/S_+R.
$$

The four sections have no common zero. The associated map $X\to\mathbf P^3$ is finite of degree $V$, and $A_S$ is Artinian Gorenstein with socle degree four. To distinguish affine graded fraction fields from threefold fields, set

$$
F=\mathbf C(X),\qquad
K_0=\mathbf C(x_1/x_0,x_2/x_0,x_3/x_0).
$$

Let

$$
\pi:\widetilde X\longrightarrow X,
\qquad \Pi=\operatorname{Gal}(\widetilde X/X),
\qquad L=\pi^*H,
\qquad
\Gamma=\operatorname{Aut}(\widetilde X,L,\Omega_{\widetilde X})
\tag{1}
$$

be the finite universal étale cover and its polarized symplectic automorphism group. This group is finite. It acts projectively on $H^0(\widetilde X,L)$; projective actions suffice, so no simultaneous linearization of all of $\Gamma$ is assumed.

For $u\in R_1$ with $\bar u^4\ne0$ in $A_S$, put

$$
W=P+\mathbf Cu,
\qquad K_u=K_0(u/x_0),
\qquad
\Gamma_W=\{g\in\Gamma:g\text{ fixes }\mathbf P(\pi^*W)\text{ pointwise}\}.
$$

**Theorem A.** The actual trace–socle field satisfies

$$
\boxed{
K_u=\mathbf C(\widetilde X)^{\Gamma_W},\qquad
[F:K_u]=[\Gamma_W:\Pi].
}
\tag{2}
$$

Hence it is proper exactly when $\Gamma_W$ strictly contains $\Pi$.

There is an exact alternative when no eligible linear section produces a proper field. Define the four-frame stabilizer

$$
\Gamma_P=\{g\in\Gamma:g\text{ fixes }\mathbf P(\pi^*P)\text{ pointwise}\}.
\tag{3}
$$

**Theorem B.** If $\Gamma_P\supsetneq\Pi$, there exists $v\in R_4$ with $\bar v\ne0$ in $(A_S)_4$ such that

$$
\boxed{K_0(v/x_0^4)\subsetneq F.}
\tag{4}
$$

Normalizing $S[v]$ in its own field gives an actual finite quasi-étale canonical $K$-trivial target with an ample Cartier polarization pulling back to $H$, and hence a smooth projective crepant endpoint as in the inherited trace–socle theorem. If the invariant Artinian middle piece specified below is nonzero, one can instead take

$$
v\in R_2,\qquad \bar v^2\ne0,
\qquad K_0(v/x_0^2)\subsetneq F.
\tag{5}
$$

The nonzero-middle-piece hypothesis in (5) is necessary for this proof. An Artinian Gorenstein algebra of socle degree four can have zero degree-two piece. Thus degree four is the unconditional weighted conclusion; degree two is conditional.

If $\Gamma_P=\Pi$, every socle-containing trace construction over this fixed frame returns $F$. In particular neither a linear, quadratic, nor quartic socle selector supplies a proper field over that frame.

## Finite polarized overgroup criterion

The universal cover $\widetilde X$ is smooth projective and $K$-trivial. Simple connectedness gives $H^1(\widetilde X,\mathcal O)=0$, and Serre duality with $K=0$ gives $H^2(\widetilde X,\mathcal O)=0$. Contraction with its volume form identifies $T_{\widetilde X}$ with $\Omega^2_{\widetilde X}$, so $H^0(T_{\widetilde X})=0$. Its polarized automorphism group is an algebraic group of finite type, realized through a very ample power of $L$. It is zero-dimensional and therefore finite, proving the assertion about $\Gamma$.

Let $q:X\to Z$ be any actual output of the trace–socle construction, with field $K$. The inherited theorem gives a finite quasi-étale morphism from the original smooth source, a canonical target with trivial Cartier canonical divisor, and a Cartier polarization $A_Z$ satisfying $q^*A_Z=H$.

Normalize $Z$ in the normal closure of $F/K$. The resulting map $Y\to X$ is unramified at every source prime and is finite étale by [purity of the branch locus](https://stacks.math.columbia.edu/tag/0BMB). The universal étale cover $\widetilde X$ dominates $Y$. Every deck automorphism of $Y/Z$ lifts to $\widetilde X$, and the group $G$ of all lifts satisfies

$$
\boxed{
\Pi\subseteq G\subseteq\Gamma,
\qquad X=\widetilde X/\Pi,
\qquad Z=\widetilde X/G.
}
\tag{6}
$$

The covering correspondence used here is the [finite étale Galois correspondence](https://stacks.math.columbia.edu/tag/03SF). The pullbacks of $A_Z$ and its nowhere-zero volume form show respectively that $G$ preserves $L$ and $\Omega_{\widetilde X}$. In particular $\mathbf C(\widetilde X)/K$ is Galois and $[F:K]=[G:\Pi]$.

Conversely, an overgroup of $\Pi$ in $\Gamma$ gives a candidate polarized quotient if $L$ admits a compatible linearization with trivial stabilizer action on every fibre. This condition is what gives Cartier descent; preservation of the line-bundle isomorphism class alone is not enough. The next argument supplies it automatically for the actual base-point-free frame stabilizers used here.

There are only finitely many overgroups in (6). Thus, for fixed $(X,H)$, the actual trace–socle construction has only finitely many possible output fields, even when both the parameters and the extra section vary. This finite list concerns canonical finite outputs, not all finite rational projections of $X$.

## The selected ratios determine the whole group

For the linear selector $u$, fixing $\mathbf P(\pi^*W)$ pointwise means that a linear lift acts by a scalar on $\pi^*W$. It is equivalent to fixing every selected ratio, hence to fixing $K_u$.

The group $G$ in (6) for this output fixes those ratios and lies in $\Gamma_W$. Conversely every element of $\Gamma_W$ is an automorphism of $\mathbf C(\widetilde X)$ over $K_u$. Since this extension is Galois by (6), its full group is $G$. Therefore $G=\Gamma_W$, proving (2).

There is no unresolved linearization issue in this argument. For a subgroup fixing the frame projectively, choose the unique lift of each element to $L$ which acts as the identity on $\pi^*P$. The lifts satisfy the group law because their products have the same normalization. They agree with the natural $\Pi$-linearization. At any point of $\widetilde X$, some frame section is nonzero, so an element stabilizing that point acts trivially on the corresponding fibre of $L$. The normalized action therefore gives Cartier descent of $L$ to the quotient.

Equivalently, the finite morphism $\widetilde X\to\mathbf P^3$ defined by the frame factors through this quotient, and the pullback of $\mathcal O_{\mathbf P^3}(1)$ is its descended ample Cartier line bundle. In particular the group $\Gamma_P$ in (3) itself gives a finite polarized canonical quotient, whether or not it has already been detected by one eligible linear section.

## A weighted selector detects extra frame symmetry

Let

$$
\widetilde R=\bigoplus_{n\ge0}H^0(\widetilde X,nL),
\qquad \widetilde A=\widetilde R/S_+\widetilde R.
$$

The ring $\widetilde R$ is finite free over $S$ and Gorenstein with $a$-invariant zero: nef-big vanishing in positive degree, its Serre-dual negative-degree version, and strictness give the required Cohen–Macaulay vanishings. Consequently $\widetilde A$ is Artinian Gorenstein of socle degree four.

Use the normalized $\Gamma_P$-linearization fixing the four parameters. The degree-four Koszul residue identifies the top Artinian piece with $H^3(\widetilde X,\mathcal O_{\widetilde X})\otimes\det P$. Since both the volume form and the parameters are fixed, the group acts trivially on $\widetilde A_4$. Exactness of invariants identifies

$$
C:=\widetilde A^{\Gamma_P},
\qquad A_S=\widetilde A^{\Pi},
\qquad C\subseteq A_S,
\qquad C_4=(A_S)_4=\widetilde A_4.
\tag{7}
$$

The invariant algebra $C$ is Gorenstein. Indeed, let $\lambda$ be the socle functional of $\widetilde A$. For a nonzero invariant element $c$, choose $a$ with $\lambda(ca)\ne0$. Its Reynolds average satisfies

$$
\lambda\bigl(c\,\operatorname{Reynolds}(a)\bigr)
=\lambda(ca)\ne0,
$$

so the restricted pairing is perfect. Its top degree is four by (7).

Choose a nonzero class in $C_4$ and lift it to an invariant element $v\in\widetilde R_4^{\Gamma_P}\subseteq R_4$. Then $\bar v\ne0$ in $(A_S)_4$, and

$$
K_0(v/x_0^4)\subseteq\mathbf C(\widetilde X)^{\Gamma_P}.
$$

If $\Gamma_P\supsetneq\Pi$, the right-hand side is proper in $F$, proving properness in (4).

If $C_2\ne0$, the perfect pairing on $C_2$ has an element $\bar v$ with $\bar v^2\ne0$. Otherwise every square would vanish, and polarization in characteristic zero would make the entire middle pairing zero. Lifting this element gives (5).

For either weight, the normalization proof is the same as in the linear trace–socle theorem. If $B$ normalizes $S[v]$ in its own field, the field trace splits $R\to B$ over $S$. The reduction $B/S_+B$ embeds in $A_S$ and contains its top socle line, now supplied by $\bar v$ or $\bar v^2$. The restricted socle pairing is perfect, so $B$ is Gorenstein with $a$-invariant zero. Finiteness, Cartier polarization, quasi-étaleness and the projective crepant endpoint then follow exactly as in the inherited smooth-source theorem.

Conversely, any such socle-containing normalized output has the overgroup description (6). Because it contains the fixed parameters, that overgroup lies in $\Gamma_P$. If $\Gamma_P=\Pi$, it must equal $\Pi$, and the output field is $F$. This proves Theorem B, including its terminal alternative.

## The special-frame locus is explicit

For a fixed frame, let

$$
\mathcal U_P=\{u\in R_1:\bar u^4\ne0\}.
$$

This is the complement of the zero locus of the actual quartic socle form. The proper linear outputs are precisely those $u\in\mathcal U_P$ for which some $g\in\Gamma\setminus\Pi$ acts scalarly on $\pi^*(P+\mathbf Cu)$. For each $g$, intersect its finitely many projective eigenspaces with $\pi^*R_1$. These intersections are proper linear subspaces: if $g$ acted projectively trivially on all of $\pi^*R_1$, the standard graded source ring would make it fix $F$, hence $g\in\Pi$.

Thus the proper-selector locus is a finite union of these explicit linear-subspace incidences, intersected with the Noether-frame and nonzero-socle open conditions. A special frame must lie in one of the corresponding subspaces before any proper linear selector can exist. For a general frame, $\Gamma_P=\Pi$ and all eligible outputs return $F$.

The useful statement is the exact symmetry condition and the weighted alternative when extra frame symmetry survives. The general-frame conclusion by itself is not production, and does not supply a Hodge bound.

## Fundamental-group and degree restrictions

For an actual output with group $G$, put

$$
N=\operatorname{core}_G(\Pi),\qquad
G_0=G/N,\qquad H_0=\Pi/N,\qquad d=[G:\Pi].
$$

Then $G_0\subseteq S_d$ is the faithful transitive normal-closure group, and its point stabilizer $H_0$ is simultaneously a quotient of $\Pi$ and a subgroup of $S_{d-1}$. If $p=|\Pi|$, this gives

$$
\boxed{|H_0|\mid\gcd\bigl(p,(d-1)!\bigr).}
\tag{8}
$$

In particular coprimality forces the output to be Galois. More strongly, let $\mu(\Pi)$ be the smallest index of a proper subgroup, with $\mu(1)=\infty$. A nontrivial quotient of $\Pi$ acting faithfully on $d-1$ points has a nontrivial orbit of size at most $d-1$. Therefore

$$
\boxed{d\le\mu(\Pi)\quad\Longrightarrow\quad F/K\text{ is Galois}.}
\tag{9}
$$

For example, a non-Galois cubic output requires a quotient $\Pi\twoheadrightarrow C_2$. For quartic outputs the non-Galois normal-closure groups $D_8,A_4,S_4$ have point stabilizers $C_2,C_3,S_3$, respectively. The $D_8$ case also gives a deck involution on $X$, since its reflection stabilizer has a larger normalizer. These are restrictions on actual outputs, not constructions of those groups.

If $X$ is simply connected, every proper output is a polarized symplectic quotient of $X$. Consequently

$$
\boxed{\pi_1(X)=1,\quad
\operatorname{Aut}(X,H,\Omega_X)=1
\quad\Longrightarrow\quad
\text{every eligible trace–socle output equals }F.}
\tag{10}
$$

This excludes proper outputs even for special frames and weighted socle selectors. It does not assert that the class in (10) has unbounded Hodge numbers or unbounded minimum volume.

There is also a simple arithmetic restriction. In the linear construction, the normalized target has Cartier cube $V/d\in\mathbf Z_{>0}$. Its Artinian reduction contains the five nonzero elements $1,\bar u,\bar u^2,\bar u^3,\bar u^4$ in distinct degrees. Hence

$$
d\mid V,\qquad V/d\ge5.
\tag{11}
$$

In particular prime source volume permits no proper linear trace–socle output. The weighted quadratic and quartic constructions have the corresponding lower bounds three and two for $V/d$. No existence of an unbounded sequence of prime-volume sources is claimed.

## Remaining source production

The corrected alternative is now concrete: an extra polarized symplectic symmetry of the four-parameter frame produces a proper weighted degree-four selector, or a degree-two selector when the invariant middle piece is nonzero. The normalized field is genuinely proper before any volume decrease is invoked.

When the frame stabilizer is exactly the original étale deck group, the canonical finite construction has no proper output over that frame. Simply connected sources without polarized symplectic automorphisms have this obstruction for every frame. A universal argument must therefore either bound that residual source class by another mechanism or prove that the relevant source geometry supplies an admissible extra symmetry. Neither assertion follows from the Hilbert vector or the socle condition, and neither is established here.
