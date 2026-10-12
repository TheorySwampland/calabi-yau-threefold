# Persistent Picard class obstructs a Calabi–Yau extension

Date: 2026-10-12.

Status: derived obstruction with proof and primary references, pending independent review. The argument uses the local deformation space of an actual smooth surface. It is independent of the negative-twist tangent-cohomology calculation in [small-chern-extension.md](small-chern-extension.md).

## Result

Let $S\to Q=\mathbb P^1\times\mathbb P^1$ be a smooth simple bidouble cover with halfbranch line bundles

$$
L_1=\mathcal O_Q(a,b),\qquad L_2=\mathcal O_Q(c,d),
\qquad a,b,c,d\ge3.
$$

Then $S$ cannot be a smooth ample divisor in a smooth projective strict Calabi–Yau threefold $X$ with $\rho(X)=1$. This includes a special member of a hyperplane system, and does not assume a numerical bound on $c_2(S)-K_S^2$.

The obstruction is that every sufficiently small deformation of $S$ still has Picard number at least two, whereas every analytic neighborhood in a Calabi–Yau hyperplane system contains surfaces whose Picard number equals that of the threefold.

## General obstruction

Let $X$ be a smooth projective threefold, $H$ very ample, and $S\in|H|$ smooth. Suppose the evanescent second cohomology of a general member has a nonzero $(2,0)$ part. If every sufficiently small deformation of the abstract surface $S$ has Picard number at least $r$, then

$$
\boxed{\rho(X)\ge r.}
$$

Here a small deformation means one in an analytic neighborhood of the origin of the Kuranishi space, so the hypothesis applies to every deformation branch through $S$.

To prove the assertion, let $U\subset|H|$ be the open set of smooth members. Moishezon's Noether–Lefschetz theorem says that

$$
\rho(S_t)=\rho(X)
$$

outside a countable union of proper algebraic subsets of $U$. The precise very-ampleness and evanescent-Hodge hypotheses are stated in [Lopez–Maclean, *Explicit Noether–Lefschetz for arbitrary threefolds*, p. 2](https://ricerca.mat.uniroma3.it/users/lopez/nlgeneral-publ-vers.pdf). A nonempty analytic open subset of $U$ cannot be covered by that countable union: each proper algebraic subset is closed and nowhere dense there, and the Baire theorem applies. Thus an arbitrarily small analytic neighborhood of $[S]$ in $U$ contains a member with Picard number $\rho(X)$. All its members near $[S]$ are small deformations of the abstract surface $S$. The assumed lower bound gives the conclusion.

For a strict Calabi–Yau threefold, $H^{2,0}(X)=0$. Adjunction and the exact sequence

$$
0\longrightarrow\mathcal O_X\longrightarrow\mathcal O_X(H)
\longrightarrow K_S\longrightarrow0
$$

give $p_g(S)=h^0(X,H)-1>0$. Hence all of $H^{2,0}(S)$ is evanescent and the theorem applies to every very ample $H$.

In particular, the mere existence of two classes on a special surface is insufficient for this argument. The classes, or at least their rank lower bound, must persist on every nearby abstract deformation. That additional hypothesis is what eliminates the possibility that $S$ is only a special Noether–Lefschetz member.

## Criterion from a stable map

There is a useful formulation that does not refer to a particular covering format. Suppose $S$ admits a finite morphism $f:S\to Y$ to a fixed smooth projective surface and

$$
H^1(S,f^*T_Y)=0.
$$

Then any realization of $S$ as a smooth hyperplane section in the preceding setting forces $\rho(X)\ge\rho(Y)$.

Indeed, the graph $\Gamma_f\subset S\times Y$ has normal bundle $f^*T_Y$: quotient $T_S\oplus f^*T_Y$ by the graph of $df$. The vanishing permits application of [Kodaira's stability theorem for compact submanifolds](https://doi.org/10.2307/2373187) to the family $S_t\times Y$. It produces nearby graphs $\Gamma_t$. Their projection to $S_t$ remains an isomorphism after shrinking the parameter neighborhood, because the original projection is an isomorphism and the fibers are compact. Thus the maps extend to $f_t:S_t\to Y$. Finiteness is open for this proper family, so the nearby maps are finite and have the same degree.

Finite pullback injects $\operatorname{NS}(Y)_{\mathbb Q}$ into $\operatorname{NS}(S_t)_{\mathbb Q}$; for example, the push-pull identity is $f_{t*}f_t^*=\deg(f)\,\mathrm{id}$. Hence $\rho(S_t)\ge\rho(Y)$ throughout a neighborhood of the putative hyperplane. Applying the Noether–Lefschetz and Baire argument proves the claim. It suffices here to apply graph stability to the smooth hyperplane parameter space; no smoothness of the abstract Kuranishi base is required.

This gives a general rank-one obstruction whenever $\rho(Y)\ge2$. The next section verifies its cohomology hypothesis directly and also records the more explicit description of the surface deformations.

## Cover deformation

Choose smooth transverse branch curves $f=0$ and $g=0$ in $|2L_1|$ and $|2L_2|$. The simple bidouble cover is locally

$$
z^2=f,\qquad w^2=g,
$$

and its direct image algebra has underlying vector bundle

$$
\pi_*\mathcal O_S
=\mathcal O_Q\oplus L_1^{-1}\oplus L_2^{-1}\oplus(L_1L_2)^{-1}.
$$

Catanese's deformation theorem states that $H^1(S,\pi^*T_Q)=0$ implies that every small deformation of the smooth bidouble cover is a natural deformation. See [Catanese, *On the moduli spaces of surfaces of general type*, Corollary 2.20, p. 498](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/017.pdf). The statement concerns all small deformations, not just deformations preserving the original Galois action.

The vanishing hypothesis is elementary here. Since $T_Q=\mathcal O_Q(2,0)\oplus\mathcal O_Q(0,2)$, projection formula reduces it to $H^1(Q,T_Q)=0$ and the two groups

$$
H^1(Q,\mathcal O_Q(2-u,-v)),\qquad
H^1(Q,\mathcal O_Q(-u,2-v))
$$

for $(u,v)=(a,b),(c,d),(a+c,b+d)$. If $u,v\ge3$, both coordinates in each displayed line bundle are strictly negative. Künneth's formula gives

$$
H^1(Q,\mathcal O_Q(x,y))
=H^0(\mathbb P^1,\mathcal O(x))\otimes H^1(\mathbb P^1,\mathcal O(y))
\oplus H^1(\mathbb P^1,\mathcal O(x))\otimes H^0(\mathbb P^1,\mathcal O(y))=0
$$

when $x,y<0$. Therefore $H^1(S,\pi^*T_Q)=0$.

For this simple cover the natural deformations have the form

$$
z^2=f+w\phi,\qquad w^2=g+z\psi,
$$

where $\phi$ and $\psi$ are sections of $L_1^{\otimes2}L_2^{-1}$ and $L_2^{\otimes2}L_1^{-1}$. These are still finite flat degree-four maps $\pi_t:S_t\to Q$ near the original smooth cover; they need not remain Galois. The displayed description is also recorded in [Catanese–Wajnryb, *Diffeomorphism of simply connected algebraic surfaces*, equation (5) and Remark 2.4, pp. 182–183](https://archive.ymsc.tsinghua.edu.cn/pacm_download/21/677-JDG-76-2-177-213.pdf).

Write

$$
A_t=\pi_t^*\mathcal O_Q(1,0),\qquad
B_t=\pi_t^*\mathcal O_Q(0,1).
$$

The projection formula gives

$$
A_t^2=B_t^2=0,\qquad A_tB_t=4.
$$

Consequently their numerical classes are independent: intersecting a relation $xA_t+yB_t\equiv0$ with $A_t$ and $B_t$ gives $x=y=0$. Thus every small deformation has $\rho(S_t)\ge2$. The general obstruction proves that this surface cannot be a hyperplane section of a Picard-rank-one strict Calabi–Yau threefold.

## From an ample divisor to a hyperplane

For completeness, the stated cover class has very ample and normally generated canonical bundle. Set

$$
M=K_Q+L_1+L_2=(a+c-2,b+d-2).
$$

Adjunction gives $K_S=\pi^*M$. The canonical sections split into coefficient bundles

$$
M,\qquad M-L_1=(c-2,d-2),\qquad
M-L_2=(a-2,b-2),\qquad M-L_1-L_2=K_Q.
$$

The first three are globally generated and the first defines an embedding of $Q$; the last has no sections. Locally, ratios from the first block recover the base coordinates, while the $z$ and $w$ blocks with nonvanishing coefficients recover the cover coordinates. Thus the canonical morphism is a closed immersion, including above the branch intersections.

Normal generation follows from surjectivity of multiplication for line bundles of nonnegative bidegree on $Q$. In degree $m\ge2$, the four coefficient bundles are $mM$, $mM-L_1$, $mM-L_2$, and $mM-L_1-L_2$. They are generated respectively by products of $m$ invariant canonical sections; one $z$ section and $m-1$ invariant sections; one $w$ section and $m-1$ invariant sections; and one $z$, one $w$, and $m-2$ invariant sections. All coefficient bundles of these factors have nonnegative bidegree.

Now suppose $S$ were any smooth ample divisor of a strict Calabi–Yau threefold, and put $H=\mathcal O_X(S)$. Adjunction identifies $H|_S$ with $K_S$. Kodaira vanishing, together with $H^1(\mathcal O_X)=0$, shows that restriction is surjective in every positive degree:

$$
H^0(X,mH)\twoheadrightarrow H^0(S,mK_S),\qquad m\ge1.
$$

If $s\in H^0(X,H)$ cuts out $S$, this says

$$
R(X,H)/(s)\simeq R(S,K_S).
$$

Because the right-hand ring is generated in degree one, induction on degree shows the same for $R(X,H)$: lift a degree-one polynomial representing a restriction, then divide the difference by $s$. Since $H$ is ample, generation of its full section ring in degree one makes $H$ very ample. The preceding hyperplane obstruction therefore applies. This proves the result for every smooth ample divisor, without separately imposing very ampleness on its ambient class.

## Application at Chern difference twelve

The surfaces in [small-chern-surface.md](small-chern-surface.md) have

$$
(a,b)=(13,b),\qquad(c,d)=(5,23b+29),\qquad b\ge5,
$$

and satisfy

$$
K_S^2=3072b+3456,\qquad c_2(S)-K_S^2=12.
$$

All four halfbranch coordinates exceed the threshold above. The persistent-Picard obstruction therefore excludes every such surface and all its sufficiently small deformations from Picard-rank-one Calabi–Yau ample-divisor extensions.

These examples also have primitive canonical class. For a smooth simple bidouble cover of this type, the pullback lattice from $Q$ is primitive, and the divisibility of the canonical class is

$$
\operatorname{div}(K_S)=\gcd(a+c-2,b+d-2).
$$

This follows from the cyclic-cover descent argument in [Catanese, *Connected components of moduli spaces*, Lemma 4 and Corollary 7, pp. 396–398](https://www.mathe8.uni-bayreuth.de/de/team/prof-fabrizio-catanese-old/pdf/028.pdf): apply it to the two successive double covers, whose branch classes are twice integral classes. Their invariant Néron–Severi lattice is exactly the pullback lattice; it is saturated in integral cohomology. The same divisibility computation is explicitly recalled in Catanese–Wajnryb, Remark 2.3.

For the stated family the gcd is

$$
\gcd(16,24b+27)=1,
$$

since $24b+27$ is odd. Thus adding simple connectedness, canonical projective normality, and canonical-class primitivity to the small-Chern-difference surface conditions still leaves actual unbounded-degree surfaces. Their locally unavoidable extra Picard classes explain why they fail the rank-one extension requirement.

## Scope and remaining gap

The new conclusion concerns the whole simple bidouble-cover class with $a,b,c,d\ge3$, at every Chern difference, and rules out special as well as general hyperplane sections in rank one. The existing negative-twist calculation excludes all smooth Calabi–Yau extensions for its small-difference range, regardless of ambient Picard rank. These are different restrictions; neither subsumes the other in its full range.

The deformation-persistence hypothesis has been verified only under the displayed cohomology vanishing. It must not be silently extended to covers with a halfbranch coordinate two: the relevant $H^1$ groups can then be nonzero, and deformations may lose the covering structure.

The remaining surface-search target is more restrictive than primitive $K_S$: its local deformation space must contain surfaces of Picard number one arbitrarily near the candidate, while also admitting a compatible Calabi–Yau extension. This note supplies no actual Picard-rank-one unbounded-degree canonical-surface family with fixed Chern difference, and no general bound on their existence or on Calabi–Yau Hodge numbers.
