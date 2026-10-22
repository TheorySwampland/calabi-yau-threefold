# The rational envelope of a square-zero nef class

Date: 2026-10-22. Status: derived section-growth theorem and strengthened restriction on the positive-Chern residual; independent review remains pending. The subsequent [surface-restriction argument](general-null-envelope-geometry.md) resolves the positive-Chern square-zero branch: its ray is rational and defines a K3 fibration under the accepted semiampleness input. The intermediate obstructions below are retained as the route to that theorem. General deformation finiteness remains unresolved.

## Result

Let \(X\in\mathcal C\), and let \(0\ne\alpha\in N^1(X)_{\mathbb R}\) be nef with

\[
\alpha^2=0,\qquad c_2(X)\alpha>0.
\tag{1}
\]

Let \(W\) be the smallest vector subspace of \(N^1(X)_{\mathbb R}\) defined over \(\mathbb Q\) and containing \(\alpha\). This is the rational envelope of its ray; it can be larger than that ray.

The following restrictions hold.

* \(W\) contains no big class in the closed movable cone.
* If \(\mathbb R\alpha\) is irrational, then \(W\cap\operatorname{Nef}(X)\) has empty interior relative to \(W\). Equivalently, its real linear span is a proper subspace of \(W\).
* For an irrational ray, every sequence of integral Cartier divisors with

\[
[D_j]=t_j\alpha+\delta_j,
\qquad t_j\longrightarrow\infty,
\qquad\delta_j\longrightarrow0
\quad\text{in }N^1(X)_{\mathbb R}
\tag{2}
\]

satisfies the precise asymptotic relations

\[
h^0(X,D_j)=o(t_j),\qquad
h^2(X,D_j)=h^1(X,D_j)
+\frac{c_2(X)\alpha}{12}t_j+o(t_j).
\tag{3}
\]

In particular, such approximants cannot all be nef or all be big movable. The approximation in (2) is in absolute numerical error, substantially stronger than convergence of \([D_j]/t_j\) to \(\alpha\).

The main new ingredient is a section-growth theorem: on a smooth projective threefold with \(H^1(\mathcal O_X)=0\), a positive linear rate of sections in (2) forces \(\alpha\) to span a rational ray. On the exact Calabi–Yau class, accepted semiampleness then supplies a fibration onto a curve. This gives an actual implication toward a fibration, without initially assuming effectivity of the limiting real class.

## Linear section growth gives a rational ray

**Theorem.** Let \(X\) be a smooth projective threefold with \(H^1(X,\mathcal O_X)=0\). Let \(0\ne\alpha\) be real nef with \(\alpha^2=0\), and suppose (2) holds. If

\[
\limsup_j\frac{h^0(X,D_j)}{t_j}>0,
\tag{4}
\]

then \(\mathbb R\alpha\) is rational.

**Proof.** Pass to a subsequence with \(h^0(X,D_j)\ge\eta t_j\), where \(\eta>0\). Remove the fixed divisors:

\[
|D_j|=F_j+|M_j|,
\qquad F_j\ge0,
\qquad h^0(X,M_j)=h^0(X,D_j).
\tag{5}
\]

Here \(M_j\) is integral and its complete linear system has no fixed divisor. Fix one sufficiently ample, very general smooth surface \(H\subset X\) containing none of the countably many base curves of these systems. The restricted system on \(H\) has no fixed curve, so \(M_j|_H\) is nef. Put

\[
a=\alpha H^2>0,\qquad
b_j=M_jH^2,\qquad
c_j=\alpha M_jH.
\tag{6}
\]

Nefness of \(\alpha\) and effectivity of the terms in (5) give

\[
0\le c_j\le\alpha D_jH=\alpha\delta_jH=o(1),
\qquad
0\le b_j\le D_jH^2=O(t_j).
\tag{7}
\]

The form \(q(U,V)=HUV\) has Lorentz signature, with \(q(\alpha,\alpha)=0\). Decompose \(M_j=u_j\alpha+v_jH+z_j\), where \(z_j\) is orthogonal to \(\alpha,H\). Then

\[
v_j=\frac{c_j}{a},\qquad
u_j=\frac{b_j}{a}-\frac{H^3c_j}{a^2},
\qquad q(z_j,z_j)\le0.
\]

Consequently

\[
0\le M_j^2H
\le\frac{2b_jc_j}{a}-\frac{H^3c_j^2}{a^2}
\le\frac{2b_jc_j}{a}
=o(t_j).
\tag{8}
\]

The first inequality follows from nefness on \(H\). Also \(H^0(X,M_j-H)=0\) for large \(j\), since otherwise the effective class \(M_j-H\) would satisfy

\[
\alpha(M_j-H)H=c_j-a<0.
\]

Thus restriction of sections to \(H\) is injective.

If the rational map defined by \(|M_j|\) has image of dimension at least two, its restriction to a sufficiently general ample \(H\) has two-dimensional image. Resolve the base points of this restricted system. Its generated moving divisor \(A_j\) has

\[
A_j^2\le M_j^2H.
\]

The image is a nondegenerate surface in \(\mathbb P^{h^0(M_j)-1}\). The elementary degree bound \(\deg Z\ge\operatorname{codim}Z+1\), together with the degree formula for the generically finite map to that image, gives

\[
h^0(X,M_j)-2\le A_j^2\le M_j^2H=o(t_j),
\tag{9}
\]

contradicting (4). Therefore, after discarding finitely many indices, these systems are composed with pencils.

Resolve the moving map and take its Stein factorization \(g_j:X'_j\to C_j\). Birational invariance of \(H^1(\mathcal O)\) and connected fibers give \(H^1(C_j,\mathcal O_{C_j})=0\); hence \(C_j\simeq\mathbb P^1\). The generated moving line bundle upstairs is \(g_j^*\mathcal O_{\mathbb P^1}(n_j)\). Pushing divisors down gives

\[
M_j\sim n_jG_j,
\qquad n_j\ge h^0(X,M_j)-1\ge\eta t_j-1,
\tag{10}
\]

where \(G_j\) is the integral divisor of a general fiber of the rational pencil. That pencil is movable, so \(G_j^2H\) is a nonnegative integer. By (8) and (10),

\[
0\le G_j^2H=\frac{M_j^2H}{n_j^2}\longrightarrow0.
\]

Thus \(G_j^2H=0\) eventually. Two different general members of the fiber pencil have no common divisor, and their intersection would be an effective curve of zero ample degree. They are therefore disjoint. Their pencil is basepoint-free, so \(G_j\) is nef and \(G_j^2=0\).

Furthermore,

\[
G_jH^2=\frac{b_j}{n_j}=O(1).
\tag{11}
\]

The slice of the nef cone with bounded \(H^2\)-degree is compact. It contains only finitely many integral numerical classes, so pass to a subsequence with \([G_j]=[G]\). Equation (7) gives

\[
0\le\alpha GH=\frac{c_j}{n_j}\longrightarrow0.
\]

The two nonzero nef classes \(\alpha,G\) are isotropic and orthogonal for the Lorentz form \(q\). They are therefore proportional. Since \(G\) is integral, the ray of \(\alpha\) is rational. \(\square\)

The proof actually uses only \(\alpha D_jH=o(1)\) and \(D_jH^2=O(t_j)\), in addition to (4), on the subsequence where sections exist. No estimate on the number or degree of the fixed components is assumed. The bounded fiber classes arise from the moving pencils.

## The forced second cohomology

Return to \(X\in\mathcal C\). If \(\mathbb R\alpha\) is irrational, the contrapositive of the theorem proves the first relation in (3) for every sequence (2). On a Calabi–Yau threefold,

\[
\chi(X,D_j)=\frac{D_j^3}{6}+\frac{c_2(X)D_j}{12}.
\tag{12}
\]

Since \(\alpha^2=0\),

\[
D_j^3=3t_j\alpha\delta_j^2+\delta_j^3=o(t_j),
\qquad
c_2(X)D_j=t_jc_2(X)\alpha+o(1).
\tag{13}
\]

Also \(h^3(X,D_j)=h^0(X,-D_j)=0\) for large \(j\): the negative class has negative ample degree. Substituting into (12) gives exactly

\[
h^2(X,D_j)-h^1(X,D_j)
=\frac{c_2(X)\alpha}{12}t_j+o(t_j).
\tag{14}
\]

Thus \(h^2\) must grow at least linearly with the displayed positive rate. No vanishing theorem follows merely from the absolute numerical error tending to zero. The explicit K3-fibration calculation in [the contraction note](general-null-contraction.md#a-limitation-of-the-riemannroch-approach) also shows why a general sublinear bound on \(h^2\) would be false even on a rational nef ray.

## A big movable class cannot lie in the rational envelope

**Theorem.** Under (1),

\[
W\cap\overline{\operatorname{Mov}}(X)
\cap\operatorname{Big}(X)=\varnothing.
\tag{15}
\]

If the ray of \(\alpha\) is rational, \(W=\mathbb R\alpha\), so this is immediate. Assume it is irrational and suppose \(E\) belongs to the intersection in (15). Then \(B=E+\alpha\) is also big and movable and belongs to \(W\).

[Kawamata, On the cone of divisors of Calabi–Yau fiber spaces, Corollary 2.7](https://arxiv.org/pdf/alg-geom/9701006) states that the closed movable cone is locally rational polyhedral inside the big cone. Its hypotheses permit the base to be a point; the total space here is a smooth Calabi–Yau threefold. Theorem 2.6 gives the corresponding local finiteness of the nef-chamber decomposition.

Consider the rational supporting facet forms \(\ell\) active at \(B\). Since the movable cone is convex, their supporting inequalities hold on the entire cone. Therefore

\[
0=\ell(B)=\ell(E)+\ell(\alpha),
\qquad \ell(E),\ell(\alpha)\ge0,
\]

so \(\ell(\alpha)=0\). Minimality of the rational envelope implies \(\ell|_W=0\). The finitely many inactive inequalities stay strict in a small neighborhood. Hence there is a bounded nonempty open set \(U\subset W\), open relative to \(W\), with

\[
U\subset\overline{\operatorname{Mov}}(X)\cap\operatorname{Big}(X).
\tag{16}
\]

Let \(\Lambda=W\cap N^1(X)_{\mathbb Z}\), using the free integral numerical lattice. The continuous flow \(t\alpha\) is dense in the torus \(W/\Lambda\). Indeed, the characters trivial on its closure are the integral linear forms vanishing on \(\alpha\); a nonzero such form on \(W\) would define a proper rational subspace containing \(\alpha\), contrary to minimality. This is the continuous-time Kronecker approximation criterion; it does not assert density of the discrete sequence \(j\alpha\).

Choose \(\epsilon_j\downarrow0\). Density and recurrence give arbitrarily large \(t_j\) and lattice points

\[
[D_j]=t_j\alpha+\delta_j\in\Lambda,
\qquad\delta_j\in\epsilon_jU.
\tag{17}
\]

Then \(\delta_j\to0\). Because \(\alpha\) is movable and pseudoeffective and \(\delta_j\) is big movable, each \(D_j\) is big movable as a numerical class. Choose any Cartier lift of the integral class.

The established [exact vanishing on a movable divisor](general-flop-cohomology-bound.md#exact-vanishing-on-a-movable-divisor) gives

\[
H^2(X,D_j)=0.
\tag{18}
\]

Here “movable” has the same convention as that result: the integral class lies in the closed movable cone and is big. No new cohomological invariance across flops is being assumed.

Equations (12)–(13), (18), and \(h^3(X,D_j)=0\) imply

\[
h^0(X,D_j)=\chi(X,D_j)+h^1(X,D_j)
\ge\frac{c_2(X)\alpha}{12}t_j+o(t_j).
\tag{19}
\]

The section-growth theorem makes the ray rational, contradicting the assumption. This proves (15).

This is stronger than exclusion of an ample or big nef class from \(W\): it also excludes big classes that become nef only after flops. The extra step is precisely (18), together with local rational polyhedrality of the big movable cone.

## Integral nef approximation also forces rationality

**Theorem.** Under (1), if a sequence (2) consists of nef integral divisors, then \(\mathbb R\alpha\) is rational.

For large \(j\), \(D_j\ne0\) and \(c_2(X)D_j>0\). Pass to a subsequence with constant numerical dimension.

If \(\nu(D_j)\ge2\), then \(H^2(X,D_j)=0\) directly. To see this, take a smooth ample surface \(H\). The exact sequence

\[
0\longrightarrow\mathcal O_X(D_j)
\longrightarrow\mathcal O_X(D_j+H)
\longrightarrow\mathcal O_H(K_H+D_j|_H)
\longrightarrow0
\tag{20}
\]

and Kawamata–Viehweg vanishing apply because \(D_j+H\) is ample and \(D_j|_H\) is nef and big, with square \(D_j^2H>0\). Thus the first cohomology of the last term, and the second cohomology of the middle term, vanish. Equation (20) gives the claimed vanishing. Riemann–Roch then supplies (19), and the section-growth theorem proves rationality.

It remains to treat \(\nu(D_j)=1\). Write

\[
[D_j]=n_j[P_j],
\qquad n_j\in\mathbb Z_{>0},
\tag{21}
\]

where \([P_j]\) is primitive integral and nef. Accepted numerical semiampleness, upgraded to semiampleness as in [the earlier reduction](general-semiample-reduction.md), gives a fibration associated with \(P_j\) onto a curve. A general smooth connected fiber \(F_j\) has trivial canonical bundle and is either a K3 surface or an abelian surface. Its numerical class is

\[
[F_j]=d_j[P_j],\qquad d_j\in\mathbb Z_{>0}.
\]

Positive \(c_2(X)P_j\) excludes the abelian case. Adjunction, with the trivial normal bundle of a fiber, gives

\[
c_2(X)F_j=24,
\qquad 0<c_2(X)P_j=\frac{24}{d_j}\le24.
\tag{22}
\]

It follows that

\[
n_j\ge\frac{c_2(X)D_j}{24}\ge c\,t_j
\quad\text{for some }c>0,
\qquad
H^2P_j=\frac{H^2D_j}{n_j}=O(1).
\tag{23}
\]

The bounded nef slice contains only finitely many integral numerical classes. After taking a subsequence, \([P_j]=[P]\). Dividing (21) by \(t_j\) and using (2) now makes \(\alpha\) a positive multiple of \([P]\). This proves the theorem in numerical dimension one as well.

The use of the K3 number \(24\) is confined to this last case. It bounds the Chern degree of a primitive rational nef ray; it is never applied directly to an irrational class.

## The remaining intersection with the nef cone

Suppose \(\mathbb R\alpha\) is irrational. If \(W\cap\operatorname{Nef}(X)\) had nonempty interior relative to \(W\), it would contain a bounded nonempty relatively open set \(U\). The same continuous-time Kronecker argument as in (17) would give integral approximants with \(\delta_j\in\epsilon_jU\). Both \(t_j\alpha\) and \(\delta_j\) are nef, so the \(D_j\) would be nef. The preceding theorem gives a contradiction.

Therefore the exact residual restriction is

\[
\operatorname{span}_{\mathbb R}
\bigl(W\cap\operatorname{Nef}(X)\bigr)
\subsetneq W,
\qquad
W\cap\overline{\operatorname{Mov}}(X)
\cap\operatorname{Big}(X)=\varnothing.
\tag{24}
\]

The first span contains \(\alpha\), so it cannot itself be a proper rational subspace of \(W\). It may be an irrational subspace. This is why density in the rational torus does not ensure integral approximants in the nef cone: the available cone has no open set in that torus direction.

## Differential section growth and the metric obstruction

There is a further consequence of the same moving-pencil proof. For an irrational \(\alpha\), every sequence (2) satisfies

\[
h^0\bigl(X,\Omega_X^1\otimes\mathcal O_X(D_j)\bigr)=o(t_j).
\tag{25}
\]

To prove it, suppose a subsequence has positive linear growth. Let \(\mathcal F_j\) be the saturation of the subsheaf generated by all global sections inside \(\Omega_X^1\otimes\mathcal O_X(D_j)\). Pass to a fixed rank \(1\le r\le3\), and put

\[
\mathcal G_j=\mathcal F_j\otimes\mathcal O_X(-D_j)
\subset\Omega_X^1,
\qquad \mathcal Q_j=\Omega_X^1/\mathcal G_j.
\]

The quotient is torsion-free. Its first Chern class \(P_j=c_1(\mathcal Q_j)\) is pseudoeffective by [Lazić–Oguiso–Peternell, Nef line bundles on Calabi–Yau threefolds, I, Theorem 2.10](https://arxiv.org/pdf/1601.01273), since \(K_X\) is pseudoeffective. For a rank-zero quotient this simply means \(P_j=0\).

The determinant line bundle of \(\mathcal F_j\) has a nonzero section, from the wedge of \(r\) generically independent global sections. Write its effective divisor class as \(A_j\). Since \(c_1(\Omega_X^1)=0\),

\[
A_j=rD_j-P_j,
\qquad
0\le\alpha A_jH\le r\alpha D_jH=o(1),
\qquad
A_jH^2\le rD_jH^2=O(t_j).
\tag{26}
\]

Wedging against those \(r\) chosen sections gives an injective sheaf map

\[
\mathcal F_j\longrightarrow(\det\mathcal F_j)^{\oplus r}.
\]

It is injective because it is generically injective and \(\mathcal F_j\) is torsion-free. Thus

\[
h^0\bigl(X,\Omega_X^1\otimes\mathcal O_X(D_j)\bigr)
=h^0(X,\mathcal F_j)\le r h^0(X,A_j).
\tag{27}
\]

The weaker intersection hypotheses noted after the section-growth proof apply to (26). Positive linear growth in (27) would therefore make \(\alpha\) rational. This proves (25).

This identifies a precise missing analytic input. Suppose approximants (2) carried singular Hermitian metrics with semipositive curvature and multiplier ideals \(\mathcal I_j\) whose quotient support had dimension at most one. Hard Lefschetz supplies a surjection from \(H^0(\Omega_X^1(D_j)\otimes\mathcal I_j)\) onto \(H^2(\mathcal O_X(D_j)\otimes\mathcal I_j)\); the ideal exact sequence then surjects onto \(H^2(\mathcal O_X(D_j))\). This is the mechanism explicitly used in [Lazić–Oguiso–Peternell, proof of Corollary 3.7](https://arxiv.org/pdf/1601.01273). Consequently

\[
h^2(X,D_j)\le h^0\bigl(X,\Omega_X^1(D_j)\bigr)=o(t_j),
\tag{28}
\]

contradicting (14). Such a sequence of metrics would force a rational fibration ray, but numerical approximation alone provides neither their semipositivity nor the condition on their multiplier ideals.

Neither (24) nor the cohomology identity (14) alone excludes an irrational positive-Chern residual class. An arbitrary absolute-error approximant can fail even to be pseudoeffective. The subsequent [surface-restriction theorem](general-null-envelope-geometry.md) constructs a selected sequence with nef big restriction to one ample surface and with ample sum with that surface. Surface vanishing gives the missing second-cohomology vanishing and completes the rationality argument using this note's section-growth theorem. It does not assert positivity or vanishing for arbitrary approximants.
