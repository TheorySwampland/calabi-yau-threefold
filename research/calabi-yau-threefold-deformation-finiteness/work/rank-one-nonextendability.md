# A degree bound for nonconical fourfold extension

Continuation: [the canonical-curve calculation](rank-one-curve.md) adds quantitative cotangent subbundle and gonality bounds, while actual K3 curve/bundle examples show why those conditions alone do not bound the primitive CY degree.

Date: 2026-10-12. Status: derived obstruction, with an explicit boundary example. This note uses the stable-extension lemma and the negative tangent vanishing proved in [rank-one-positive-module.md](rank-one-positive-module.md). It does not assert a degree bound for arbitrary Calabi–Yau threefolds.

## Result

Let \(X\) be a smooth projective strict Calabi–Yau threefold over \(\mathbf C\), and suppose

\[
\operatorname{Pic}(X)/\operatorname{torsion}=\mathbf ZH,
\qquad H\text{ very ample},
\qquad b=c_2(X)\cdot H>0,
\qquad d=H^3.
\]

If the complete embedding \((X,H)\subset\mathbf P^N\) is a scheme-theoretic hyperplane section of a nonconical integral fourfold in \(\mathbf P^{N+1}\), then

\[
\boxed{\ d\le\frac83 b.\ }
\tag{1}
\]

In particular,

\[
b=12\quad\Longrightarrow\quad d\le30.
\tag{2}
\]

The bound in (1) is a necessary condition; no claim of sharpness is made. It requires primitivity in the free Picard group. The fourfold need not be smooth, normal, Gorenstein, Fano, or canonical, and projective normality of the embedding of \(X\) is unnecessary.

For the candidate degrees \(d=210+42r\), \(r\ge0\), this excludes every construction retaining a nonconical projective fourfold extension on the smooth fiber. In particular, it excludes the proposed degree-one unprojection format under precisely that extension-preservation hypothesis. A smoothing of the threefold alone, on which the fourfold extension disappears, remains outside the conclusion.

## The discriminant calculation

The tangent bundle \(T_X\) is slope stable for the polarization \(H\) in this rank-one, positive-Chern-degree setting. This is the same input as in the preceding note. Briefly, a positive-dimensional torus factor in a finite Beauville–Bogomolov cover would either make \(c_2(X)=0\), or give independent nef factor classes descending to \(X\), contradicting Picard rank one. The remaining threefold holonomy is irreducible, so the Ricci-flat Hermitian–Einstein tangent bundle is stable.

If

\[
H^1(X,T_X(-H))\ne0,
\]

choose a nonsplit extension

\[
0\longrightarrow T_X\longrightarrow F
\longrightarrow\mathcal O_X(H)\longrightarrow0.
\tag{3}
\]

The stable-extension lemma says that \(F\) is stable. Its short proof is recalled to expose the role of primitivity. A proper subsheaf mapping trivially to \(\mathcal O_X(H)\) has nonpositive determinant coefficient. A subsheaf of rank at least two mapping nontrivially to \(\mathcal O_X(H)\) has a nonzero proper kernel in \(T_X\); stability and the integral Picard generator give determinant coefficient at most \(-1\) for the kernel and at most \(1\) for the image. Its determinant coefficient is therefore nonpositive. A rank-one subsheaf with positive determinant coefficient has double dual \(\mathcal O_X(H)\) up to torsion, and its map into \(F\) extends across codimension two. The composite to \(\mathcal O_X(H)\) forces the torsion factor to be trivial and splits (3), a contradiction. Every proper subsheaf consequently has slope strictly below \(\mu_H(F)=d/4\).

Since \(F\) has rank four, \(c_1(F)=H\), and \(c_2(F)=c_2(X)\), Bogomolov–Gieseker gives

\[
0\le\Delta(F)\cdot H
=\bigl(8c_2(F)-3c_1(F)^2\bigr)\cdot H
=8b-3d.
\tag{4}
\]

Thus

\[
d>\frac83 b
\quad\Longrightarrow\quad
H^1(X,T_X(-H))=0.
\tag{5}
\]

This argument uses neither the positive cotangent module nor the surface restriction theorem.

## The projective extension criterion

L’vovsky’s nonextendability criterion states that a smooth projective subvariety of dimension at least two, other than a quadric, with

\[
H^1(X,T_X(-1))=0
\]

has only conical projective extensions. The exact statement, including the preceding definition by scheme-theoretic hyperplane intersection, was inspected in [Perrella–Velazquez, *Extendibility of foliations*, Theorem 5.1](https://arxiv.org/html/2411.04039v1#S5), where it is explicitly attributed to L’vovsky, *Extensions of projective varieties and deformations I*, Corollary 1, Michigan Math. J. 39 (1992), 41–51. The original 1992 PDF was not accessible in this batch; the inspected research article is the source for the precise formulation used here.

A threefold with trivial canonical bundle is not a quadric. Combining this criterion with (5) proves (1). At \(b=12\), Riemann–Roch gives

\[
\chi(\mathcal O_X(H))=\frac d6+1\in\mathbf Z,
\]

so \(d\) is divisible by six. The inequality \(d\le32\) therefore becomes (2).

## A direct proof in the candidate range

There is also a self-contained route requiring only the stronger vanishing already proved for \(b=12\), \(d>36\). It avoids any projective-normality hypothesis and does not depend on the single-vanishing criterion above.

Write \(N_X=N_{X/\mathbf P^N}\). The previous note gives

\[
H^1(X,T_X(-jH))=0\qquad(j\ge1).
\tag{6}
\]

The Euler and normal sequences, together with \(H^1(X,\mathcal O_X(kH))=0\) for all integers \(k\), imply

\[
H^0(N_X(-H))\simeq\mathbf C^{N+1},
\qquad
H^0(N_X(-jH))=0\quad(j\ge2).
\tag{7}
\]

The first isomorphism is induced by the constant ambient vectors. Here \(H^0(T_X(-jH))=0\): multiplication by a nonzero section of \(jH\) injects it into \(H^0(T_X)=H^{2,0}(X)=0\).

The following elementary cone argument applies to any smooth embedded integral \(X\) satisfying (7). Suppose that an integral \(Y\subset\mathbf P^{N+1}\) has the scheme-theoretic hyperplane section

\[
X=Y\cap\{t=0\}.
\]

The local ring of \(Y\) is regular at every point of \(X\): the nonzerodivisor \(t\) has a regular quotient and cuts the dimension by one. Thus \(Y\) is smooth near \(X\), even if it is singular elsewhere. Let

\[
E=\mathcal Hom_{\mathcal O_Y}
\bigl(I_Y/I_Y^2,\mathcal O_Y\bigr)
\]

be its normal sheaf. It is torsion-free, and near \(X\) normal-bundle base change identifies \(E|_X\) with \(N_X\). Therefore

\[
0\longrightarrow E(-j-1)\xrightarrow{\ t\ }E(-j)
\longrightarrow N_X(-j)\longrightarrow0
\tag{8}
\]

is exact. A torsion-free coherent sheaf has no sections after sufficiently negative twisting. Descending in (8), using (7), gives \(H^0(E(-2))=0\), and hence an injection

\[
H^0(E(-1))\hookrightarrow H^0(N_X(-1)).
\tag{9}
\]

The constant ambient-vector map

\[
\mathbf C^{N+2}\longrightarrow H^0(E(-1))
\]

has a nonzero kernel. Its restriction to the \((N+1)\)-dimensional vector hyperplane maps isomorphically onto \(H^0(N_X(-1))\), so the kernel is one-dimensional and transverse to that hyperplane. After a linear coordinate change fixing the hyperplane pointwise, its generator is \(\partial_t\). Its zero normal component says

\[
\partial_t I_Y\subset I_Y
\tag{10}
\]

for the saturated homogeneous ideal itself. Indeed, the derivative of each equation vanishes scheme-theoretically on \(Y\).

If \(F=\sum_{i=0}^q t^iF_i(x)\in I_Y\), repeated differentiation shows \(q!F_q\in I_Y\). Characteristic zero and downward induction then give \(F_i\in I_Y\) for every \(i\). Thus

\[
I_Y=
\bigl(I_Y\cap\mathbf C[x_0,\ldots,x_N]\bigr)
\mathbf C[x_0,\ldots,x_N,t],
\]

which says exactly that \(Y\) is the cone over \(X\).

For projectively normal \(X\), [Wahl, *Hyperplane sections of Calabi–Yau varieties*, Theorem 1.9](https://arxiv.org/pdf/math/0104172) gives the same conclusion: (7) makes the first Kodaira–Spencer target zero and removes all higher negative normal sections, so any extension has the cone’s Kodaira–Spencer map and is equivalent to the cone. The direct proof above supplies the missing argument when projective normality is not assumed.

## Consequence for the unprojection route

Suppose a proposed construction supplies a standard graded Gorenstein ring \(R\) of dimension five and \(a\)-invariant \(-1\), a codimension-one quotient \(R/J\) of dimension four and \(a\)-invariant \(-2\), and a degree-one unprojection map \(\varphi\). Its unprojection ring has the form

\[
S=R[T]/(Tf-\varphi(f):f\in J),
\qquad \deg T=1.
\tag{11}
\]

Whenever \(Y=\operatorname{Proj}S\) is an integral nonconical fourfold and a hyperplane section \(X\) is smooth, it provides exactly an extension of the kind excluded above. Consequently, a smooth section with \(\rho(X)=1\), primitive \(H=\mathcal O_X(1)\), and \(c_2(X)\cdot H=12\) must have \(H^3\le30\).

This obstruction does not require proving the fourfold canonical or invoking boundedness of Fano fourfolds. It applies to every candidate degree \(210+42r\). It does not exclude an abstract or embedded smoothing that ceases to admit such a nonconical fourfold, and it does not prove that every smooth Calabi–Yau threefold possesses an extension.

## A primitive fixed-Chern boundary example

The vanishing and extension profile itself cannot bound degree without the Picard-rank-one hypothesis. The already constructed example in [low-chern-polarization.md](low-chern-polarization.md) can be sharpened in this direction.

Recall its fixed rigid threefold \(Z\), with \(\rho(Z)=4\), \(h^{2,1}(Z)=0\), and a crepant contraction

\[
f:Z\longrightarrow Q
\]

of three planes \(E_i\simeq\mathbf P^2\) with normal bundle \(\mathcal O_{\mathbf P^2}(-3)\). There are integral line bundles \(L,B\), where \(B=f^*D\) for an ample Cartier divisor \(D\) on \(Q\), such that

\[
L|_{E_i}=\mathcal O_{\mathbf P^2}(2),\qquad
H_m=L+mB,
\]

and for every sufficiently large \(m\),

\[
H_m\text{ is very ample},\qquad
c_2(Z)\cdot H_m=12,\qquad
H_m^3=2(3m+1)^3-8.
\tag{12}
\]

For every sufficiently large even \(m\), \(H_m\) is primitive in the free Picard group. If \(H_m\) were divisible by an integer \(k>1\) modulo torsion, restriction to any \(E_i\) would give \(k\mid2\). Thus only \(k=2\) is possible. But for even \(m\), \(3m+1\) is odd and the cubic in (12) is not divisible by eight, excluding \(k=2\).

Moreover, for all sufficiently large \(m\), uniformly for every \(k\ge1\),

\[
H^1(Z,\Omega_Z^1(kH_m))
=H^2(Z,\Omega_Z^1(kH_m))=0.
\tag{13}
\]

Here is the proof of this additional assertion. Locally at each exceptional plane, the contraction is the standard contraction of

\[
W=\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3),
\qquad \pi:W\longrightarrow\mathbf P^2.
\]

The line bundle \(L\) on the formal neighborhood corresponds to \(\pi^*\mathcal O(2)\). Its restriction determines it there, since the groups \(H^1(\mathbf P^2,\mathcal O(3a))\) and \(H^2(\mathbf P^2,\mathcal O(3a))\) vanish for \(a\ge1\). The relative cotangent sequence is

\[
0\longrightarrow\pi^*\Omega_{\mathbf P^2}^1
\longrightarrow\Omega_W^1
\longrightarrow\pi^*\mathcal O_{\mathbf P^2}(3)
\longrightarrow0.
\tag{14}
\]

After twisting by \(\pi^*\mathcal O(2k)\), the affine projection \(\pi\) reduces positive-degree cohomology to direct sums of

\[
H^i(\mathbf P^2,\Omega_{\mathbf P^2}^1(2k+3a)),
\qquad
H^i(\mathbf P^2,\mathcal O(2k+3+3a)),
\quad a\ge0.
\]

For \(k\ge1\), both vanish for \(i>0\), by the Euler sequence and line-bundle cohomology on \(\mathbf P^2\). The local contraction and formal functions therefore give

\[
R^if_*(\Omega_Z^1\otimes L^k)=0
\quad(i>0,\ k\ge1).
\tag{15}
\]

For each fixed \(k\), Leray, projection formula, and Serre vanishing on \(Q\) now prove (13) for all sufficiently large \(m\). The quantifiers can be made uniform. Fix an ample \(A=H_M\). Fujita vanishing gives \(k_0\) such that

\[
H^i(Z,\Omega_Z^1\otimes A^k\otimes P)=0
\quad(i>0,\ k\ge k_0)
\]

for every nef line bundle \(P\). Apply this to \(P=B^{k(m-M)}\) for \(m\ge M\), and handle the finitely many \(1\le k<k_0\) by (15). The precise uniform coherent-sheaf theorem was inspected in [Keeler, *Ample filters of invertible sheaves*, Theorem 1.5](https://arxiv.org/pdf/math/0108068).

By Serre duality, (13) also gives

\[
H^1(Z,T_Z(-kH_m))=0\qquad(k\ge1).
\tag{16}
\]

Thus these primitive polarizations have unbounded cubic degree, fixed Chern degree twelve, zero positive cotangent module, and only conical fourfold extensions.

For completeness, a smooth \(S_m\in|H_m|\), canonically embedded in \(\mathbf P^{p_g-1}\), has the same minimal threefold-extension profile as in the rank-one calculation:

\[
h^1(T_{S_m}(-K_{S_m}))=1,
\qquad
h^1(T_{S_m}(-jK_{S_m}))=0\quad(j\ge2),
\tag{17}
\]

and

\[
\alpha(S_m)=1,
\qquad
H^0(N_{S_m}(-jK_{S_m}))=0\quad(j\ge2).
\tag{18}
\]

Indeed, (13)–(16) and the restriction sequence give \(H^0(T_Z|_{S_m}(-jK_{S_m}))=H^1(T_Z|_{S_m}(-jK_{S_m}))=0\). The twisted tangent-normal sequence then gives (17). The nonzero class for \(j=1\) is the actual extension class furnished by \(Z\); the ambient hyperplane tangent sequence splits, so that class maps to zero in the ambient tangent cohomology. The Euler and normal sequences give (18), without a projective-normality assumption. No global uniqueness theorem for these surface extensions is claimed.

This is one fixed rigid threefold with changing polarizations, not an infinite family of deformation types. It shows exactly why the new obstruction closes the extension-preserving construction route while leaving the general primitive degree problem open: there is no established mechanism forcing an arbitrary candidate threefold to extend to a nonconical fourfold, and the vanishing profile alone supplies no degree bound.
