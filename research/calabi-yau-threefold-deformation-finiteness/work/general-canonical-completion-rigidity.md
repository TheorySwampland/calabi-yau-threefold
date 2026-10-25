# Canonical section and completion rigidity

Date: 2026-10-25. Status: a uniqueness and universality theorem for an actual canonical section in the high-volume-to-Chern regime. Independent mathematical review remains pending. There is no uniform volume bound or infinite family here.

Continuation: [canonical obstruction depth](general-canonical-obstruction-depth.md) proves \(H^1(X,\Omega_X^1(jH))=0\) for \(j>12m\) whenever \(mH\) is base point free, without a Picard-rank or normal-generation assumption. In the rank-one setting here, extension through the fixed truncation \(B/(t^{13})\) detects exactly the first-order surface directions extending to the pair; complete Lefschetz pencils also reconstruct the formal polarized family. Nonlinear surface obstructions, the dimension of the positive cotangent module, and a uniform volume bound remain outside these conclusions.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],\qquad
H\text{ very ample},\qquad
d=H^3>3c,
\quad c=c_2(X)H.
\tag{1}
\]

Choose a very general smooth \(S\in|H|\), and put \(K=K_S\). Then every isomorphism from \(S\) to a smooth ample divisor \(S'\) in another smooth strict projective Calabi–Yau threefold \(X'\) extends uniquely to an isomorphism of pairs

\[
\boxed{(X,S)\simeq(X',S').}
\tag{2}
\]

In particular,

\[
\operatorname{Aut}(X,S)\xrightarrow{\sim}\operatorname{Aut}(S).
\tag{3}
\]

Neither projective normality of the given embedding nor degree-one generation of the canonical ring is assumed. The theorem concerns a fixed marked canonical surface. It does not bound the set of surfaces \(S\) that can occur.

More precisely, let

\[
R=\bigoplus_{m\ge0}H^0(S,mK),\qquad
B=\bigoplus_{m\ge0}H^0(X,mH),
\qquad t=s_S\in B_1.
\tag{4}
\]

The full negatively graded cotangent cohomology and derivation space are

\[
\boxed{
T_R^1(-1)=\mathbf C\kappa,\quad
T_R^1(-j)=0\ (j\ge2),\quad
\operatorname{Der}_{\mathbf C}(R)_{-j}=0\ (j\ge1),
}
\tag{5}
\]

where \(\kappa\ne0\) is the first-order class of the actual family \(B/\mathbf C[t]\). Every flat positively graded extension of this fixed \(R\) over degree-one parameters is obtained from \(B\) by a linear substitution for \(t\). Thus (2) is a global statement about the entire section ring, beyond the earlier uniqueness of a normal-extension class.

## Surface cohomology with arbitrary Chern degree

The arguments in [primitive positive cotangent multiplication](rank-one-positive-module.md) work with arbitrary \(c\) under (1), replacing its displayed specialization \(c=12\). Here are the numerical dependencies needed for this application.

The [integral restriction inequality](general-fixed-divisor-volume.md) makes \(E=T_X|_S\) stable when \(d>3c\). For a very general section, the Noether–Lefschetz argument already recorded there gives

\[
\operatorname{Pic}(S)/\mathrm{tors}=\mathbf Z[K].
\tag{6}
\]

Apply the stable-extension lemma from the positive-module note to this rank-three bundle with \(c_1(E)=0\) and \(c_2(E)=c\). A nonsplit extension of \(K\) by \(E\) would have discriminant \(8c-3d\). Consequently

\[
H^1(S,E(-K))=0,
\tag{7}
\]

since \(d>3c\) implies \(d>8c/3\).

For a smooth canonical curve \(C\in|K|\), restriction \(E|_C\) is stable by the same integral elementary-transform argument. Indeed, failure of stability supplies a rank-one quotient of \(E|_C\) or \(E^*|_C\) of degree \(z\le0\). Its elementary transform is stable by (6) and has discriminant

\[
6c+6z-2d<0,
\tag{8}
\]

contradicting Bogomolov's inequality. Negative sections on \(C\) therefore vanish, and the restriction sequence propagates (7):

\[
H^1(S,E(-jK))=0\qquad(j\ge1).
\tag{9}
\]

Twisting the actual tangent-normal sequence gives

\[
0\longrightarrow T_S(-jK)
\longrightarrow E(-jK)
\longrightarrow\mathcal O_S((1-j)K)
\longrightarrow0.
\tag{10}
\]

Stability kills \(H^0(E(-jK))\). Combining this with (9) yields

\[
H^1(S,T_S(-K))=\mathbf C e,
\qquad
H^1(S,T_S(-jK))=0\quad(j\ge2),
\tag{11}
\]

where \(e=\partial(1)\ne0\) is the tangent-normal extension class. Also \(H^0(T_S(-jK))=0\) for \(j\ge1\), since it injects into \(H^0(E(-jK))\). This proves the needed generalization without asserting vanishing of the entire positive cotangent module.

## The full canonical cone

Let \(C_R=\operatorname{Spec}R\), with vertex \(v\), and let \(C_R^\circ=C_R\setminus\{v\}\). The full section ring is normal and Cohen–Macaulay of dimension three: \(H^1(S,mK)=0\) for every integer \(m\), by Kodaira vanishing, Serre duality and \(q(S)=0\). Its punctured cone is the smooth principal \(\mathbf G_m\)-bundle

\[
p:C_R^\circ\longrightarrow S
\tag{12}
\]

associated to \(K^{-1}\). These assertions concern the full section ring and do not require normal generation by \(R_1\).

Choose any finite homogeneous polynomial presentation \(P\twoheadrightarrow R\), with kernel \(I\), and generator weights \(w_i>0\). On the smooth punctured cone, the tangent-normal sequence is

\[
0\longrightarrow T_{C_R^\circ}
\longrightarrow\bigoplus_i\mathcal O_{C_R^\circ}(w_i)
\longrightarrow\mathcal N\longrightarrow0.
\tag{13}
\]

Depth three gives \(\Gamma(C_R^\circ,\mathcal O)=R\) and \(H^1(C_R^\circ,\mathcal O)=0\). Moreover

\[
\Gamma(C_R^\circ,\mathcal N)
=\operatorname{Hom}_R(I/I^2,R).
\tag{14}
\]

To see (14), take a finite presentation of \(I/I^2\), dualize it, and calculate the kernel of its map between finite free modules using \(\Gamma(C_R^\circ,\mathcal O)=R\). Thus taking cohomology in (13) identifies the defining cotangent-cohomology cokernel with

\[
T_R^1\simeq H^1(C_R^\circ,T_{C_R^\circ}),
\qquad
\operatorname{Der}_{\mathbf C}(R)
\simeq H^0(C_R^\circ,T_{C_R^\circ}).
\tag{15}
\]

This is a weighted-presentation argument, so no ordinary projective-normality hypothesis has entered.

The weight-\(k\) part of \(p_*T_{C_R^\circ}\) is \(\mathcal A_K\otimes K^k\), where the Atiyah extension has the form

\[
0\longrightarrow\mathcal O_S
\longrightarrow\mathcal A_K
\longrightarrow T_S\longrightarrow0.
\tag{16}
\]

Its extension class is \(c_1(K)\), up to the choice of sign for the fiber generator. Since \(H^1(K^{-j})=0\), equations (15)–(16) give injections

\[
T_R^1(-j)
=H^1(S,\mathcal A_K\otimes K^{-j})
\hookrightarrow H^1(S,T_S(-jK)).
\tag{17}
\]

The first-order class \(\kappa\) of the actual graded extension \(B/\mathbf C[t]\) maps under (17) to \(e\). This is also seen by restricting the first neighborhood to the punctured cone and quotienting its vertical tangent direction. Consequently (11) proves the first two assertions of (5). The degree-negative \(H^0\) terms of (16) vanish because both \(H^0(K^{-j})\) and \(H^0(T_S(-jK))\) vanish. This proves the derivation assertion as well.

For comparison, [Wahl, Theorem 1.9](https://arxiv.org/pdf/math/0104172#page=6) proves uniqueness of a projectively normal extension from its Kodaira–Spencer map when the higher negative normal sections vanish. The calculation above supplies the full-ring version needed here, including canonical rings with generators of higher degree.

## Compatible lifting and algebraization

Let \(B'\) be another flat nonnegatively graded \(\mathbf C[t]\)-algebra with \(\deg t=1\) and a fixed identification \(B'/tB'=R\). Its first-order class has the form

\[
\kappa(B')=a\kappa\qquad(a\in\mathbf C).
\tag{18}
\]

Compare \(B'\) with the pullback of \(B\) under \(t\mapsto at\). Their first-order deformations are isomorphic, respecting the marking of \(R\). Suppose such an isomorphism has been constructed modulo \(t^n\). The two existing flat lifts modulo \(t^{n+1}\), with this identification of their reductions, differ by an element of

\[
T_R^1(-n)\otimes\mathbf C t^n.
\tag{19}
\]

For \(n\ge2\) this group vanishes. The isomorphism therefore lifts. Its possible ambiguity is a negative derivation of degree \(-n\), which also vanishes. The same derivation vanishing gives uniqueness at the initial step. This is the square-zero lifting torsor calculation of [Stacks Project, Lemma 92.16.1](https://stacks.math.columbia.edu/tag/08SM), applied degree by degree; flat base change identifies the relevant coefficient module with \(Rt^n\).

There is no unproved obstruction-vanishing assertion in this comparison. Both lifts already exist; only their difference and their isomorphisms are being classified. Induction gives a unique compatible isomorphism of the graded \(t\)-adic completions.

That isomorphism algebraizes. In total degree \(m\), the quotient by \(t^n\) is unchanged once \(n>m\), because the algebras have no negative degrees. Thus each homogeneous component of the completed isomorphism already lies in the original algebra, and compatibility preserves multiplication and the inverse. Equivalently, the earlier [finite-order realization](general-birational-primitive-selection.md) gives a finite check: a graded isomorphism modulo \(t^{65}\) lifts on generators of degrees at most sixteen and respects relations of degrees at most thirty-two.

If \(a=0\), the comparison algebra is \(R[t]\). If \(a\ne0\), rescaling \(t\) gives \(B\). Hence

\[
\boxed{B'\simeq R[t]\quad\text{or}\quad B'\simeq B
\text{ after a nonzero rescaling of }t.}
\tag{20}
\]

The first alternative has singular projective completion: the affine chart \(t\ne0\) of \(\operatorname{Proj}R[t]\) is \(\operatorname{Spec}R\), whose vertex is the canonical cone singularity. Therefore every smooth Calabi–Yau completion lies in the second alternative. Taking Proj proves existence in (2).

The same induction works over any number of degree-one parameters \(t_1,\ldots,t_k\). The first class is \(\kappa\otimes\ell\), for a linear form \(\ell\) in the parameters, and all differences of total parameter degree at least two vanish by (5). Every such flat extension is the pullback of \(B\) under \(t\mapsto\ell\). For nonzero \(\ell\), a linear change of parameters identifies it with \(B[t_2,\ldots,t_k]\); for \(\ell=0\), it is the cone extension. This universality fixes \(R\); it says nothing about weight-zero deformations of the surface.

Rescaling the parameter compares extensions with different normalized first-order classes. It does not give an automorphism of a fixed marked \(\mathbf C[t]\)-algebra or a pointwise-fixed-divisor symmetry of \(X\).

## Uniqueness of the pair isomorphism

Any automorphism of \((X,S)\) preserves the ample line bundle \(\mathcal O_X(S)\). Its group is finite, since \(H^0(X,T_X)=H^{2,0}(X)=0\). Suppose it restricts to the identity on \(S\). Its action on the normal line bundle \(K\) is a constant scalar \(\lambda\). Naturality of the nonzero extension class \(e\) forces \(\lambda e=e\), hence \(\lambda=1\).

The derivative is then unipotent along \(S\); finite order forces that derivative to be the identity. Finite-action local linearization makes the automorphism locally, and therefore globally, the identity. This proves uniqueness in (2). Applying existence to each automorphism of the marked surface proves (3).

## Variation of the surface

The remaining surface-deformation direction can be stated concretely. Put \(\mathcal L=T_X(-\log S)\) and \(M_1=H^1(X,\Omega_X^1(H))\). In Picard rank one,

\[
H^2(X,\mathcal L)=0.
\tag{21}
\]

Indeed, the sequence \(0\to\mathcal L\to T_X\to i_*K\to0\) embeds this group into the kernel of \(H^2(T_X)\to H^2(K)\). The latter map is an isomorphism: its dual sends \(1\in H^0(S,\mathcal O_S)\) to \(c_1(H)\in H^1(X,\Omega_X^1)\), and both spaces have dimension one. Thus the deformation germ of the pair is smooth, of dimension \(h^{2,1}(X)+p_g(S)\).

The second logarithmic tangent sequence,

\[
0\longrightarrow T_X(-H)
\longrightarrow\mathcal L
\longrightarrow i_*T_S\longrightarrow0,
\tag{22}
\]

and the primitive stable-extension vanishing \(H^1(T_X(-H))=0\), valid already for \(d>8c/3\), give

\[
0\longrightarrow H^1(X,\mathcal L)
\longrightarrow H^1(S,T_S)
\longrightarrow M_1^*\longrightarrow0.
\tag{23}
\]

This recovers the earlier transverse tangent-space calculation with arbitrary \(c\). It also gives a conditional local consequence: if \(M_1=0\), the full surface-deformation germ is smooth and the forgetful map from the pair germ is an isomorphism. Indeed, the pair germ is smooth and its tangent map is an isomorphism; the induced surjection of completed local rings has source embedding dimension equal to the dimension of its regular target, so it is an isomorphism. All nearby surface deformations then extend uniquely locally. No vanishing of \(M_1\) has been established here, and this local consequence would still give no uniform bound as the initial surface varies.

## The symmetry barrier and the remaining gap

There is a first-order consequence under the weaker numerical hypothesis \(4d>3c\), whenever a smooth primitive section exists. The earlier restriction inequality excludes splitting of its tangent-normal sequence, so its actual first class maps to \(e\ne0\). A graded automorphism of \(B/(t^2)\) inducing the identity on \(R\) and sending \(t\) to \(\zeta t\) would identify this class with \(\zeta\kappa\). Consequently

\[
\boxed{\zeta=1.}
\tag{24}
\]

No finite-order assumption is needed for this first-order statement. Thus a symmetry acting nontrivially on the normal parameter cannot be forced from high volume in this regime: the actual first neighborhood already excludes it.

The positive result is the rigidity of the entire completion for each eligible \(S\). It neither bounds \(d\) nor bounds the moduli of eligible surfaces. It also does not cover the complementary range \(d\le3c\). A general finiteness argument still needs a uniform constraint on which canonical surfaces realize the smooth, unique weight-one extension, or a different mechanism controlling that variation.
