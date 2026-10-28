# Hyperbolic geometry of an irrational Chern-null face

Date: 2026-10-28. Status: an actual automorphism-group theorem, a rank-five consequence, and finiteness of finite-subgroup conjugacy classes, awaiting independent review. The existence of a rational nef Chern-null class in general is not proved.

## Result

Let \(Y\) be a smooth projective strict Calabi–Yau threefold, with

\[
V=N^1(Y)_{\mathbf R},\quad
\Lambda=N^1(Y)_{\mathbf Z},\quad
F(D)=D^3,\quad c(D)=c_2(Y)D,
\quad \mathcal C_0=\operatorname{Nef}(Y)\cap\ker c.
\tag{1}
\]

Assume

\[
|\operatorname{Aut}(Y)|=\infty,
\qquad
\mathcal C_0\cap V_{\mathbf Q}=\{0\}.
\tag{2}
\]

The face in (1) is the full real Chern-null face. Put \(S=\operatorname{span}_{\mathbf R}\mathcal C_0\) and \(d=\dim S\).

**Theorem A.** One has \(d\ge2\). The automorphism group acts on a nonempty complete closed convex subset of hyperbolic \((d-1)\)-space. The action has finite kernel and discrete image. Every infinite-order automorphism acts as a hyperbolic isometry, with translation length

\[
\tau(f)=\frac12\log\bigl(d_1(f)d_2(f)\bigr)>0,
\tag{3}
\]

for the curvature-minus-one normalization of the hyperbolic metric. These positive lengths have a lower bound depending only on \(\rho(Y)\).

**Theorem B.** If \(d=2\), then \(\operatorname{Aut}(Y)\) is virtually infinite cyclic. Every finite subgroup is conjugate by an actual automorphism into one of at most two finite subgroups. In particular there are only finitely many actual conjugacy classes of finite subgroups, and of free actions by any fixed abstract finite group.

**Theorem C.** If \(\rho(Y)=5\), hypotheses (2) force \(d=2\). Hence the conclusions of Theorem B hold for every such rank-five source.

These statements give a different mechanism from proving that every finite action is numerically trivial. They control actual finite-subgroup conjugacy on a source with a rational-point-free full face. The subsequent spreading and deformation argument for families is separate. No arithmeticity of \(\operatorname{Aut}(Y)\), cone conjecture, or compact fundamental domain is assumed here.

## Consequence of excluding rational points

We use two proved inputs from the preceding packet.

* A big point of \(\mathcal C_0\) gives a big rational point by local rational polyhedrality of the nef cone in the big cone; see [quotient null face, Proposition 3](quotient-null-face.md#a-big-real-null-point-is-enough).
* An infinite-order zero-entropy actual automorphism gives a nonzero integral nef Chern-null class; see [the polynomial orbit theorem](quotient-null-dynamics.md#polynomial-orbit-theorem). This theorem takes powers of the actual automorphism. It does not replace a positive-entropy automorphism by an abstract Jordan factor.

Consequently, under (2),

\[
D^3=0\quad(D\in\mathcal C_0),
\qquad
f\text{ of infinite order}\Longrightarrow d_1(f)>1.
\tag{4}
\]

The numerical kernel of \(\operatorname{Aut}(Y)\to\operatorname{GL}(\Lambda)\) is finite: it fixes an ample line bundle after killing Picard torsion, and the corresponding polarized automorphism group is finite. A torsion subgroup of \(\operatorname{GL}_r(\mathbf Z)\) is finite, since reduction modulo three is injective on it. Thus an infinite automorphism group contains an infinite-order element. By (4), there is a positive-entropy element.

Cone Perron–Frobenius for an automorphism and its inverse gives independent nef eigenclasses \(\alpha_+,\alpha_-\). Their eigenvalues for the same numerical operator are

\[
\lambda_+>1,\qquad\lambda_-^{-1}<1,
\tag{5}
\]

where \(\lambda_+\) and \(\lambda_-\) are the spectral radii of that operator and its inverse on \(V\). Both classes lie in \(\mathcal C_0\), because the Chern functional is invariant and the eigenvalues differ from one. Hence \(d\ge2\). The spectral-radius interpretation and the relation with dynamical degrees are recalled in [Oguiso, arXiv:2407.17297v1, Definition 0.2 and the paragraph following it](https://arxiv.org/pdf/2407.17297v1). On a threefold, duality gives \(d_1(f^{-1})=d_2(f)\).

In what follows the automorphism group uses inverse pullback as a left numerical action. This only exchanges \(\lambda_+\) and \(\lambda_-\) relative to the ordinary pullback convention; their product in (3) is unchanged.

## The canonical Lorentz structure

Fix an integral ample \(H\). By [the common product-ray theorem](quotient-null-face-geometry.md#one-common-product-ray), there is a nonzero curve class \(\gamma\), normalized by \(H\gamma=1\), such that

\[
DE=q(D,E)\gamma\quad(D,E\in S),
\qquad q(D,E)=HDE.
\tag{6}
\]

The form \(q\) is nondegenerate of signature \((1,d-1)\). Every relative-interior member of \(\mathcal C_0\) has positive square for \(q\), and all members lie in the closure of the same positive component.

The line \(\mathbf R\gamma\) is intrinsic: it is the image of the multiplication map \(\operatorname{Sym}^2S\to N_1(Y)_{\mathbf R}\). Every actual automorphism preserves \(\mathcal C_0\), hence \(S\) and this line. For its numerical action \(A\), write

\[
A\gamma=\mu_A\gamma,
\qquad \mu_A>0.
\tag{7}
\]

Here the action on curve classes is the one compatible with cup product. Positivity follows because \(\gamma\) is a positive multiple of a nef square. Applying \(A\) to (6) gives

\[
q(AD,AE)=\mu_A q(D,E).
\tag{8}
\]

The numbers \(\mu_A\) form a positive character. Thus

\[
\widehat A=\mu_A^{-1/2}A|_S
\tag{9}
\]

defines an action by isometries of the future unit hyperboloid \(\mathbb H_S\) of \(q\).

The actual cone supplies the invariant metric space

\[
\mathscr H_0=\{D\in\mathcal C_0:q(D,D)=1\}
\subset\mathbb H_S.
\tag{10}
\]

This subset is nonempty and closed. It is geodesically convex: a hyperbolic geodesic between two future unit vectors consists of positive linear combinations of those vectors, with normalization, and \(\mathcal C_0\) is a convex cone. Hence \(\mathscr H_0\) is a complete proper metric space with its induced hyperbolic metric. Its relative interior in \(\mathbb H_S\) is nonempty because \(\mathcal C_0\) spans \(S\).

This construction uses the actual full nef face. It does not replace the Kähler cone by an orbit of the full real tensor stabilizer. For a finite group the character in (7) is trivial, and averaging a positive vector already supplies a fixed point in (10). The additional content below is discreteness of the actual infinite automorphism action.

## Translation length and finite kernel

Let \(A\) come from an infinite-order automorphism. Use its two nef eigenvectors in (5). Hodge index gives

\[
q(\alpha_+,\alpha_-)>0.
\tag{11}
\]

Their product is therefore a nonzero multiple of \(\gamma\). Cup-product equivariance implies

\[
\mu_A=\lambda_+/\lambda_-.
\tag{12}
\]

The eigenvalues of \(\widehat A\) on these two rays are consequently

\[
r_A=\sqrt{\lambda_+\lambda_-}>1,
\qquad r_A^{-1}.
\tag{13}
\]

Because \(\widehat A\) preserves \(q\), these eigenvectors are null for \(q\). Scale them so \(q(\alpha_+,\alpha_-)=1/2\). Then

\[
x(t)=e^t\alpha_++e^{-t}\alpha_-
\tag{14}
\]

is a unit-speed hyperbolic geodesic, and \(\widehat A x(t)=x(t+\log r_A)\). The geodesic lies in \(\mathscr H_0\). The usual boost decomposition on the plane spanned by the two null vectors, with an orthogonal action on its negative-definite complement, shows that the translation length is \(\log r_A\). This proves (3), both on \(\mathbb H_S\) and on its invariant convex subset (10).

If an actual automorphism lies in the kernel of (9), its action on \(S\) is a positive scalar. It cannot have positive entropy: (5) would give two different scalar eigenvalues, one greater than one and one less than one, on the same space. By (4), every element of this kernel has finite order.

Its numerical image is a torsion subgroup of \(\operatorname{GL}(\Lambda)\), hence finite by reduction modulo three. The numerical kernel of the full automorphism group is finite as recalled above. Therefore the kernel

\[
K=\ker\bigl(\operatorname{Aut}(Y)\to\operatorname{Isom}(\mathbb H_S)\bigr)
\tag{15}
\]

is finite. No finite-generation hypothesis on \(\operatorname{Aut}(Y)\) is used in this argument.

## Discreteness from the integral entropy gap

For each fixed \(r\), there is \(\delta_r>1\) such that every integral invertible \(r\times r\) matrix with spectral radius greater than one has spectral radius at least \(\delta_r\). Indeed, if its spectral radius is at most two, all roots of its monic integral characteristic polynomial have modulus at most two. Its coefficients are then bounded by

\[
|a_{r-j}|\le {r\choose j}2^j.
\tag{16}
\]

Only finitely many such polynomials exist. Their spectral radii greater than one have a positive gap from one; matrices with larger spectral radius need no further argument. Apply this to both \(A\) and \(A^{-1}\). Equations (3) and (13) give

\[
\tau(A)\ge\log\delta_r
\tag{17}
\]

for every infinite-order actual automorphism.

Finite-order images also have uniformly bounded order. A finite cyclic subgroup of \(\operatorname{GL}_r(\mathbf Z)\) injects into \(\operatorname{GL}_r(\mathbf F_3)\), so its order is at most

\[
M_r=|\operatorname{GL}_r(\mathbf F_3)|.
\tag{18}
\]

The order of its image under (9) divides that numerical order.

Let \(\Delta\) be the image of (9), and suppose distinct nonidentity elements \(\widehat A_i\in\Delta\) approached the identity. For a fixed \(x\in\mathbb H_S\), their displacement \(d(x,\widehat A_i x)\) tends to zero. Since translation length is no larger than this displacement, (17) excludes lifts of infinite order for all sufficiently large \(i\). The remaining images have finite order at most \(M_r\). An identity neighborhood in the matrix group contains no nonidentity torsion element of one of these bounded orders: all eigenvalues would have to be the root of unity \(1\), and a finite-order matrix is semisimple. This is a contradiction.

Thus \(\Delta\) is discrete. A discrete subgroup of the hyperbolic isometry group acts properly, since point stabilizers in the full group are compact; its action restricts properly to (10). Together with (15), this completes Theorem A. In particular the image has no parabolic element: an infinite-order lift has positive translation length, while a finite-order lift gives an elliptic element.

## A two-dimensional span gives actual virtual cyclicity

Assume \(d=2\). Then \(\mathbb H_S\) is a line. The group \(\Delta\) is infinite, since \(\operatorname{Aut}(Y)\) is infinite and (15) is finite. A discrete infinite subgroup of \(\operatorname{Isom}(\mathbf R)\) is either infinite cyclic or infinite dihedral: its subgroup of translations is a nonzero discrete additive subgroup of \(\mathbf R\), and has index at most two.

The closed convex subset \(\mathscr H_0\) is invariant under a nonzero translation and its inverse. Hence it is the whole hyperbolic line. Equivalently, the full face \(\mathcal C_0\) is the closed future Lorentz cone in \(S\). This does not make \(S\) rational.

We have an exact sequence of actual groups

\[
1\longrightarrow K\longrightarrow\operatorname{Aut}(Y)
\longrightarrow\Delta\longrightarrow1,
\qquad
|K|<\infty,\quad
\Delta\simeq\mathbf Z\text{ or }D_\infty.
\tag{19}
\]

The preimage of the translation subgroup is an extension of \(\mathbf Z\) by \(K\). Choose a lift of a generator; its cyclic subgroup has finite index. Thus \(\operatorname{Aut}(Y)\) is virtually infinite cyclic.

For completeness, finite-subgroup conjugacy can be read directly from (19). If \(\Delta=\mathbf Z\), every finite subgroup lies in \(K\). If \(\Delta=D_\infty\), it has two conjugacy classes of reflection subgroups. The preimages of two representatives are finite groups of order \(2|K|\). Every finite subgroup of \(\operatorname{Aut}(Y)\) is conjugate into one of these two groups: conjugate its image to a chosen reflection subgroup and lift the conjugating element; a subgroup with trivial image already lies in \(K\).

There are finitely many subgroups of these finite groups. This proves actual conjugacy finiteness, not merely finiteness of lattice representations. For a fixed abstract finite group, there are also finitely many conjugacy classes of faithful action homomorphisms, since each possible image admits only finitely many isomorphisms from that group. Restricting to free actions preserves finiteness. This proves Theorem B.

The theorem does not require every finite subgroup to act trivially on \(N^1(Y)\). In the dihedral alternative its image can reverse the hyperbolic line. Nor does the proof bound the degree of a preferred polarization averaged over those subgroups. Its output is the finite list of actual conjugacy types needed for a separate generic-representative spreading argument.

## Rank five forces the two-dimensional case

Assume now \(r=5\) and retain (2). Since \(c\ne0\), the rational space \(U=\ker c\) has dimension four. We already know \(d\ge2\).

If \(d=4\), then \(S=U\) is rational, and the relative interior of \(\mathcal C_0\) contains a rational point, contradicting (2). Suppose \(d=3\). If \(F|_U\ne0\), [Theorem B of the face-geometry note](quotient-null-face-geometry.md#rationality-for-a-large-face) again makes \(S\) rational. The only remaining possibility is

\[
F|_U=0,
\qquad F=cQ
\tag{20}
\]

for a rational quadratic form \(Q\) on \(V\). Every actual automorphism preserves \(Q\), because it preserves both \(F\) and the nonzero polynomial \(c\).

For \(u,v\in U\), polarization of (20) gives

\[
Huv=\frac{c(H)}3Q(u,v).
\tag{21}
\]

The rational quadratic form \(Q|_U\) is nondegenerate of signature \((1,3)\): the Hodge form on the right has this signature on \(U\), since \(U\) contains a class from \(\mathcal C_0\) with positive \(H\)-square. Its restriction to \(S\) has signature \((1,2)\), and

\[
U=S\mathbin{\perp_Q}L,
\qquad \dim L=1,
\qquad Q|_L<0.
\tag{22}
\]

Both summands are preserved by every actual automorphism; their rationality is not assumed.

Choose a positive-entropy automorphism, and let \(A\) be its integral numerical action. Its two nef Perron rays lie in \(S\). Preservation of \(Q\) makes their eigenvalues reciprocal, say \(\lambda,\lambda^{-1}\), with \(\lambda>1\). The remaining eigenvalue on the three-dimensional Lorentz space \(S\) is \(\epsilon\in\{1,-1\}\). The eigenvalue on the negative line \(L\) is \(\delta\in\{1,-1\}\).

The action on the rational lattice \(U\cap\Lambda\) is integral. Therefore

\[
\det(tI-A|_U)
=(t-\epsilon)(t-\delta)
\bigl(t^2-at+1\bigr),
\qquad a=\lambda+\lambda^{-1}\in\mathbf Z.
\tag{23}
\]

The integral quadratic factor is irreducible over \(\mathbf Q\): a rational algebraic-unit root with rational inverse could only be \(1\) or \(-1\). Its two roots occur with multiplicity one, so

\[
W=\ker\bigl(A^2-aA+I\bigr)|_U
=\mathbf R\alpha_++\mathbf R\alpha_-
\tag{24}
\]

is a rational two-plane. The positive cone generated by its independent nef eigenvectors has nonempty relative interior in \(W\), hence contains a nonzero rational nef class. It is Chern-null because \(W\subset U\). This contradicts (2).

Thus \(d=3\) is impossible, leaving \(d=2\). Theorem B proves Theorem C. No assumption that the common product ray is proportional to \(c_2(Y)\) was needed: the large-face rationality theorem forces (20) whenever the only problematic dimension-three case occurs.

## Scope of the geometric mechanism

For a rational-point-free full null face of dimension two, the actual automorphism group and its finite subgroups are now controlled by a complete one-dimensional hyperbolic action. In source Picard rank five, the cubic factorization and spectral argument force precisely that case. This provides actual conjugacy finiteness even when numerical triviality of a finite action is not known.

For \(d\ge3\), Theorem A still gives a discrete action with finite kernel and an entropy gap. Those statements do not imply that the quotient of (10) is compact, that there are finitely many finite-subgroup conjugacy classes, or that invariant polarizations have uniformly bounded cube. No such additional geometric finiteness is asserted.

The irrational minimal face on \(X_3\) in the preceding note does not contradict these results: the full Chern-null face there contains big rational classes, so (2) fails. The general rationality question posed in [Oguiso, Question 0.9](https://arxiv.org/pdf/2407.17297v1) is also left intact. The result here controls the group in a possible irrational-face case instead of asserting that the case cannot occur.
