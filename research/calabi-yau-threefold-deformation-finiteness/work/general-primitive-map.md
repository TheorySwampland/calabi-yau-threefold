# Primitive linear map and ramification volume

Date: 2026-10-22. Status: new algebraic boundedness theorem for ramified finite covers of bounded degree, and a boundedness consequence for a structural branch of the primitive rank-one problem. Independent review remains pending. The unrestricted deformation-finiteness question remains unresolved.

Subsequent update: the [primitive base-locus theorem](general-primitive-base-locus.md) bounds complete systems with image of dimension at most two by \(H^3\le24\), without freeness. The [quasi-étale section-algebra theorem](general-quasietale-complete-map.md) and [quadratic-deficit theorem](general-quasietale-deficit.md) bound the double-map branches \(c_2H=40,36,32\); the [uniform small-degree hull theorem](general-small-degree-hull.md) adds \(H^3\le112\) for \(c_2H=28\). A hypothetical unbounded double-map sequence therefore has \(c_2H\le24\). The [rational-cover note](general-rational-cover.md) identifies the obstruction for genuinely nonfree systems. The [closure and Rees-valuation argument](general-primitive-rational-selection.md) recovers a finite quotient when the Galois closure is étale over the original rank-one source; the later [base-volume theorem](general-rational-base-volume.md) bounds all Rees orders and normalized conductor genera in degree six. The [complete-image degree inequality](general-small-degree-image.md) now bounds every map degree at least five: nonfree degree five has \(H^3\le246\), and nonfree degree six has \(H^3\le84\). The [moving-degree and surface-contraction theorem](general-low-degree-pencil.md) further bounds degree four by \(H^3\le336\), leaving map degree at most three in an unbounded sequence. In degree three, \(c+2\ell\le168\), and a nonfree source of cube greater than 2241 must have rational image hyperplane sections. The [nonfree double-map theorem](general-primitive-section-pencil.md) gives \(c+2\ell\le40\) in its remaining symplectic quotient branch. The [general section-pencil theorem](general-conductor-volume-selection.md) also converts a bounded-genus pencil on a resolved general primitive section into a volume bound, without freeness.

The class is exactly the smooth strict projective Calabi–Yau threefold class of the [input](../input/56-calabi-yau-threefold-deformation-finiteness.md). Write

\[
\beta(X)=\min\{\operatorname{vol}_X(M):M\text{ integral, big and movable}\}.
\tag{1}
\]

The [regular-action ramification theorem](general-ramification-index.md) controls arbitrary finite groups without a prescribed order bound. This note obtains a different general statement: the morphism need not be Galois, and no automorphism of the source is assumed, provided its degree is bounded. The complete primitive linear system supplies that degree bound whenever it defines a morphism.

## Finite-cover theorem

**Theorem.** For every positive integer \(D\), there are constants \(V_D,A_D\) such that the following holds. Let \(X\) be a smooth strict projective Calabi–Yau threefold and let

\[
f:X\longrightarrow Y
\]

be a finite surjective morphism of degree \(\delta\le D\), with \(Y\) normal and projective. If its ramification divisor \(R\) is big, then

\[
\operatorname{vol}_X(R)\le V_D,
\qquad
\beta(X)\le m^3V_D,
\tag{2}
\]

where \(m\) is a constant depending only on dimension three. Moreover, the original \(X\) has an ample Cartier divisor \(L_X\) with \(L_X^3\le A_D\). Thus the whole collection of these smooth sources is algebraically bounded. Neither the Picard number nor a polarization of \(X\) is fixed.

**Proof.** Define the averaged ramification boundary

\[
\Delta=\frac1\delta f_*R.
\tag{3}
\]

Theorem 4.5(ii)–(iv) and equations (4.4)–(4.5) of [Han–Liu, *On a generalized canonical bundle formula for generically finite morphisms*](https://arxiv.org/pdf/1905.12542v3#page=21), applied with zero initial boundary and zero nef part, give

\[
(Y,\Delta)\text{ klt},\qquad K_Y+\Delta\sim_{\mathbb Q}0.
\tag{4}
\]

The resulting nef part is zero by their explicit construction. Formula (3) is the boundary supplied by that theorem, including for a non-Galois finite morphism.

For a prime divisor \(B\subset Y\), write the primes above it as \(D_i\), their ramification indices as \(e_i\), and their residue degrees as \(f_i\). Characteristic zero gives

\[
\sum_i e_if_i=\delta,
\qquad
\operatorname{coeff}_B\Delta
=\frac1\delta\sum_i f_i(e_i-1)
=1-\frac1\delta\sum_i f_i.
\tag{5}
\]

Thus all coefficients lie in the fixed finite set

\[
I_D=\bigcup_{1\le q\le D}\left\{\frac jq:0\le j\le q-1\right\}\subset[0,1).
\tag{6}
\]

By [Hacon–McKernan–Xu, *ACC for log canonical thresholds*, §2, Theorem B](https://arxiv.org/pdf/1208.4150), there is a constant \(W_D\) such that

\[
\operatorname{vol}_Y(\Delta)\le W_D.
\tag{7}
\]

This uses the klt numerically trivial pair (4) and the fixed coefficient set (6). It does not assume that \(-K_Y\) is nef or that \(Y\) is a bounded polarized variety.

For completeness, \(Y\) is \(\mathbb Q\)-factorial. Indeed, for a Weil divisor \(B\) on \(Y\), its divisorial pullback to the smooth \(X\) is Cartier. Near any finite fiber it has one rational local equation, since an invertible module on a semilocal ring is free. After shrinking the base, the norm of that equation defines \(\delta B\). Thus \(\delta B\) is Cartier locally everywhere. In particular the pullback of \(\Delta\) and its volume are ordinary \(\mathbb Q\)-Cartier divisor operations.

At a ramified prime \(D_i\), formula (5) gives

\[
\operatorname{coeff}_{D_i}(f^*\Delta)
=e_i\operatorname{coeff}_B\Delta
\ge\frac{e_i(e_i-1)}\delta
\ge\frac{2(e_i-1)}\delta.
\]

At an unramified prime the coefficient of \(R\) is zero. Consequently

\[
0\le R\le\frac\delta2 f^*\Delta.
\tag{8}
\]

Monotonicity, homogeneity and finite-degree scaling of volume now yield

\[
\operatorname{vol}_X(R)
\le\left(\frac\delta2\right)^3\operatorname{vol}_X(f^*\Delta)
=\frac{\delta^4}{8}\operatorname{vol}_Y(\Delta)
\le\frac{D^4}{8}W_D.
\tag{9}
\]

This proves the first inequality in (2), with \(V_D=D^4W_D/8\). In a non-Galois cover one should not replace (8) by \(R=f^*\Delta\): different sheets over the same prime can have different ramification indices.

There is a stronger boundedness consequence. Equation (8) and bigness of \(R\) make \(f^*\Delta\), and hence \(\Delta\), big. [Hacon–Xu, *Boundedness of log Calabi–Yau pairs of Fano type*, Theorem 1.3](https://arxiv.org/pdf/1410.8187#page=2) therefore places the actual klt pairs \((Y,\Delta)\) in a bounded family: their dimension is fixed, \(K_Y+\Delta\sim_{\mathbb Q}0\), and their coefficients lie in the finite rational set (6). Choose very ample Cartier divisors \(H_Y\) on these bounding families, with a common bound \(H_Y^3\le a_D\). The finite pullback \(L_X=f^*H_Y\) is ample Cartier on the original smooth source and satisfies

\[
L_X^3=\delta H_Y^3\le Da_D=:A_D.
\]

The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) now proves algebraic boundedness of these \(X\). This step requires neither a Galois cover nor any fundamental-group estimate.

Finally, \(R\) is an integral Cartier divisor on the smooth source. [Birkar, *Geometry of polarised varieties*, Corollary 1.4](https://arxiv.org/pdf/2006.11238#page=5) supplies a uniform \(m=m(3)\) for which \(|mR|\) is birational. Write \(|mR|=F+|M|\), removing its fixed divisor. Then \(M\) is integral, big and movable, and

\[
\operatorname{vol}_X(M)\le m^3\operatorname{vol}_X(R)\le m^3V_D.
\]

This proves the second inequality. The corollary permits a big divisor which is not nef. \(\square\)

## Degree of the complete primitive map

Let now \(\rho(X)=1\), and let \(H\) be any primitive ample lift of the free Picard generator. Assume that \(H\) is globally generated. Put

\[
d=H^3,\qquad c=c_2(X)H,\qquad s=h^0(X,H).
\tag{10}
\]

Kodaira vanishing and Riemann–Roch give

\[
s=\frac d6+\frac c{12},\qquad c\ge0,
\qquad d\le6s.
\tag{11}
\]

The complete morphism \(\varphi_H:X\to\mathbb P^{s-1}\) is finite onto its image: a positive-dimensional fiber would contain a curve on which the ample \(H\) has degree zero. In particular \(s\ge4\). Let \(Y\) be the normalization of the image, let \(f:X\to Y\) be the resulting finite morphism, and let \(A\) be the pullback of its hyperplane class. Then

\[
H=f^*A,\qquad d=\delta A^3,
\qquad A^3=\deg\varphi_H(X)\ge s-3,
\tag{12}
\]

where the last inequality is the degree bound for a nondegenerate threefold in \(\mathbb P^{s-1}\). Combining (11) and (12) gives

\[
\delta\le\frac{6s}{s-3}\le24.
\tag{13}
\]

There is also a useful asymptotic restriction:

\[
d>126\quad\Longrightarrow\quad\delta\le6.
\tag{14}
\]

Indeed, \(\delta\ge7\) would imply \(7(s-3)\le6s\), hence \(s\le21\) and \(d\le126\). Neither estimate presupposes a bound on \(c\), \(s\), or \(d\).

## Rank-one consequence

**Corollary.** The rank-one strict Calabi–Yau threefolds for which some globally generated primitive ample line bundle has a complete morphism with nonzero divisorial ramification form an algebraically bounded collection. Their entire smooth projective deformation saturation is also algebraically bounded. In particular their primitive ample cubes have one universal upper bound.

**Proof.** On a rank-one projective variety, every nonzero effective Cartier divisor has numerical class \(aH\) for a positive integer \(a\). Thus the ramification divisor in the corollary is ample and big. Apply the finite-cover theorem with \(D=24\), as justified by (13). Since

\[
d\le a^3d=R^3=\operatorname{vol}_X(R),
\tag{15}
\]

we obtain \(d\le V_{24}\).

Rank one and the primitive cube are invariant under the exact smooth projective deformation relation, by the [rank-one reduction](numerical-route.md#rank-one-reduction). Hence the same cube bound holds throughout the deformation saturation, whether or not the indicated morphism persists. The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) gives algebraic boundedness. \(\square\)

There is a shorter Fano proof of this particular corollary. The finite image is \(\mathbb Q\)-factorial by the norm argument above. The canonical formula is

\[
K_X=f^*K_Y+R.
\tag{16}
\]

Since \(R\) is ample and \(K_X\sim0\), finite descent makes \(-K_Y\) ample. For a divisorial valuation \(F\) over \(Y\), choose an extension \(E\) over \(X\), with ramification index \(e\le\delta\). Applying the finite-cover discrepancy formula to \(K_X-R=f^*K_Y\) gives

\[
A_Y(F)=\frac{A_X(E)+\operatorname{ord}_E(R)}e\ge\frac1\delta\ge\frac1{24}.
\tag{17}
\]

Here \(X\) is smooth and \(R\) is effective Cartier. Thus \(Y\) is a \(1/24\)-lc Fano threefold. [Birkar's fixed-dimensional Fano boundedness theorem](https://arxiv.org/pdf/1609.05543#page=2) bounds \((-K_Y)^3\), and

\[
d\le R^3=\delta(-K_Y)^3
\tag{18}
\]

finishes the proof. This direct argument explains precisely why actual divisorial ramification reaches a positive-discrepancy Fano theorem, whereas the primitive projective cone in [the earlier cone calculation](general-primitive-volume.md) only reaches log discrepancy zero. The averaged-boundary proof is needed for the preceding theorem in arbitrary Picard rank, where a big ramification divisor need not be nef.

## Quasi-étale restriction

The absence of divisorial ramification also has a general consequence. It leaves a substantially narrower unresolved case than arbitrary finite maps of degree at most 24.

**Proposition.** Let \(H\) be a globally generated ample line bundle on any smooth strict projective Calabi–Yau threefold. Suppose its complete morphism has degree \(\delta\ge2\) onto the normalization of its image and is quasi-étale. With (10),

\[
(\delta-2)d+\frac\delta2c\le20\delta.
\tag{19}
\]

Consequently

\[
\delta\ge3\Longrightarrow d\le60,
\qquad
\delta=2\Longrightarrow c\le40.
\tag{20}
\]

Neither Picard number one, primitivity, a Galois hypothesis, nor linear triviality of \(K_Y\) is required for this proposition.

**Proof.** Write the complete morphism as

\[
X\xrightarrow{f}Y\xrightarrow{\nu}V\subset\mathbb P^{s-1},
\qquad H=f^*A,
\qquad a=A^3=d/\delta,
\]

where \(\nu\) is the normalization of the image. Two general hyperplanes cut out a smooth integral curve \(C\subset Y\) that avoids the singular locus of \(Y\) and the non-étale locus of \(f\), both of which have codimension at least two. Its inverse image \(C_X\) is a smooth connected complete-intersection curve of two members of \(|H|\). Adjunction and the étale Riemann–Hurwitz formula give

\[
g(C_X)=d+1,
\qquad
g(C)=1+\frac{g(C_X)-1}{\delta}=a+1.
\tag{21}
\]

The image \(\bar C\subset\mathbb P^{s-3}\) is an integral nondegenerate curve of degree \(a\), with normalization \(C\). General hyperplane sections preserve nondegeneracy here: for an integral projective variety \(W\), \(H^1(\mathcal I_W)=0\), so the ideal restriction sequence preserves the absence of linear equations. Apply this twice. Thus even if \(V\) is nonnormal,

\[
a+1=g(C)\le p_a(\bar C).
\tag{22}
\]

The case \(s=4\) is impossible: the image and its normalization would be \(\mathbb P^3\), and the canonical formula with \(R=0\) would give \(K_X=f^*K_{\mathbb P^3}\), contradicting \(K_X\sim0\). Hence \(n=s-3\ge2\).

Castelnuovo's bound for a nondegenerate integral curve in \(\mathbb P^n\) is

\[
p_a(\bar C)\le\pi(a,n)
=\binom q2(n-1)+q\epsilon,
\quad
a-1=q(n-1)+\epsilon,
\quad 0\le\epsilon<n-1.
\tag{23}
\]

See [Harris, *A bound on the geometric genus of projective varieties*, §1](https://www.numdam.org/item/ASNSP_1981_4_8_1_35_0.pdf). If \(a\le3n-2\), the displayed formula gives \(\pi(a,n)<a+1\): for \(q\le2\) this follows directly, while \(q=3\) forces \(\epsilon=0\) and gives \(\pi=a-1\). This contradicts (22). Therefore

\[
a\ge3n-1=3s-10.
\tag{24}
\]

Substitute \(a=d/\delta\) and (11) into (24) to obtain (19). Since \(c\ge0\), for \(\delta\ge3\) it follows that \(d\le20\delta/(\delta-2)\le60\); for \(\delta=2\) it gives \(c\le40\). \(\square\)

The surviving double-cover branch genuinely occurs. [Hosono–Takagi, *Mirror symmetry and projective geometry of Reye congruences I*, §3.5 and Propositions 3.11–3.12](https://arxiv.org/pdf/1101.2746v2#page=17) construct a smooth strict rank-one Calabi–Yau threefold double-covering a quintic symmetroid, étale outside its singular curve, with a globally generated ample polarization satisfying

\[
H^3=10,\qquad c_2(X)H=40.
\tag{25}
\]

It is primitive because no cube of an integer greater than one divides 10. Riemann–Roch gives \(h^0(H)=5\), so the five pulled-back hyperplane sections form its complete linear system. Thus the bound \(c\le40\) is sharp, and one cannot discard quasi-étale maps merely because the polarization is primitive and complete.

## Remaining branch

The corollary supplies a divisor-selection mechanism from the complete primitive map itself. Its hypotheses are additional structural conditions, and they are not known here to hold on some member of every rank-one deformation class.

* The primitive line bundle need not be globally generated. Resolving a rational linear map replaces the smooth Calabi–Yau source by a variety with an effective exceptional canonical divisor, so the finite-cover theorem cannot simply be applied to that resolution.
* A finite birational morphism to the normalized image is an isomorphism. Its ramification divisor vanishes, and (16) produces no Fano divisor.
* A finite map of degree greater than one can be quasi-étale, meaning unramified in codimension one. Then \(R=0\), \(K_Y\sim_{\mathbb Q}0\), and the ramification argument produces no big divisor. The proposition bounds \(d\) when \(\delta\ge3\), but leaves double covers with \(c_2(X)H\le40\). No primitive-cube bound for that remaining double-cover branch has been established here.

The universal very ample multiple \(8H\) does not resolve these alternatives: its complete map is an embedding and therefore lies in the second branch. In particular, any hypothetical sequence of globally generated primitive rank-one polarizations with unbounded cube must eventually have birational complete maps or quasi-étale double covers with \(c_2(X)H\le40\). No general freeness or primitive-section-count theorem has been established by the present argument.

The remaining double-cover case has a precise further feature. For \(s\ge16\), its image curve in the preceding proof has Castelnuovo quotient \(q=3\), and

\[
\pi(d/2,s-3)-g(C)=20-\frac c2\in[0,20].
\tag{26}
\]

Indeed \(d/2=3s-c/4\), and the remainder in (23) is \(11-c/4\). Thus the large-volume double-cover problem leads to curves with uniformly bounded deficit from the maximal genus in growing projective dimension. A theorem forcing such curve sections to extend to global ruled geometry could be relevant; no such lifting theorem is supplied here.
