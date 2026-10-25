# Fixed-degree symmetric-tensor detection

Continuation: [sublinear tensor selection](general-sublinear-tensor-selection.md) shows that symmetric tensors with numerical twists, or divisorial poles, growing sublinearly in tensor degree already imply positive augmented irregularity and the degree-36 criterion below. In the smooth Euler-zero Chern-null case, its calculation exhibits a negative Euler characteristic and unavoidable large first cohomology in that range. Producing the required tensors from the attained Chern equality remains open.

Date: 2026-10-25. Status: a derived fixed-degree criterion for positive augmented irregularity, with a rational-selection consequence under the stated crepant and nef hypotheses. Independent mathematical review remains pending. The criterion does not produce the required global section in the unresolved branch.

## Result

Let \(Y\) be a normal projective complex threefold with canonical singularities and \(\omega_Y\simeq\mathcal O_Y\). Write

\[
\widetilde q(Y)=\sup\{h^1(Y',\mathcal O_{Y'}) : Y'\to Y\text{ finite, surjective and quasi-étale}\},
\qquad
\operatorname{Sym}^{[m]}\Omega_Y^1
=\bigl(\operatorname{Sym}^{m}\Omega_Y^{[1]}\bigr)^{**}.
\]

Then

\[
\begin{aligned}
\widetilde q(Y)>0
&\Longleftrightarrow
H^0\!\left(Y,\operatorname{Sym}^{[12]}\Omega_Y^1
\oplus\operatorname{Sym}^{[18]}\Omega_Y^1\right)\ne0\\
&\Longleftrightarrow
H^0\!\left(Y,\operatorname{Sym}^{[36]}\Omega_Y^1\right)\ne0.
\end{aligned}
\tag{FT1}
\]

Thus one reflexive sheaf of rank \(\binom{38}{2}=703\) detects positive augmented irregularity. The direct-sum version has the smaller rank \(\binom{14}{2}+\binom{20}{2}=91+190=281\). These are sufficient degrees; no optimality assertion is made.

The cover equivalence (FT1) needs neither a nef class nor a crepant resolution. Its input from singular Calabi–Yau geometry is the holonomy-cover theorem and the equivalence between positive augmented irregularity and the existence of some nonzero reflexive symmetric differential: [Greb–Guenancia–Kebekus, Theorems 7.1 and 11.1](https://arxiv.org/pdf/1704.01408).

## Finite-group lemma

**Lemma.** If \(V\) is a three-dimensional complex vector space and \(G\subset\operatorname{SL}(V)\) is finite, then

\[
\bigl(\operatorname{Sym}^{18}V^*\bigr)^G\ne0.
\tag{FT2}
\]

We use polynomial invariance in the convention \(F(gv)=F(v)\). This is equivalent to invariance for the usual contragredient action.

### Reducible case

Complete reducibility supplies a \(G\)-invariant decomposition \(V=L\oplus W\) with \(\dim L=1\), \(\dim W=2\). Since the determinant on \(V\) is trivial, the action on \(L\) is the inverse determinant of the action on \(W\). Choose a linear coordinate \(z\) on \(L\), and let \(\Gamma\subset\operatorname{GL}(W)\) be the image of \(G\).

Let \(P\subset\operatorname{PGL}(W)\) be the projective image of \(\Gamma\), and let \(\widetilde P\subset\operatorname{SL}(W)\) be its full inverse image. The finite subgroup classification in dimension two and the binary invariant degrees give the following choices of a nonzero homogeneous \(\widetilde P\)-invariant \(f_d\):

| Projective group \(P\) | Available degree \(d\) | Degree \(3d/2\) below |
| --- | ---: | ---: |
| Cyclic, including the trivial group | 2 | 3 |
| Dihedral | 4 | 6 |
| \(A_4\) | 6 | 9 |
| \(S_4\) | 12 | 18 |
| \(A_5\) | 12 | 18 |

The binary degrees are recorded in [Gomi–Nakamura–Shinoda, Table 1, p. 502](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/685C70B9A73A0345E6533349AEBEE560/S0008414X00031837a.pdf/coinvariant_algebras_of_finite_subgroups_of_sl3c.pdf#page=8). In the octahedral case, choosing the available degree \(12\), rather than the smaller degree \(8\), makes the resulting degree divide \(18\).

For \(A\in\Gamma\), choose \(\lambda\in\mathbb C^*\) with \(\lambda^2=\det A\). Then \(s=\lambda^{-1}A\in\widetilde P\), so, because \(d\) is even,

\[
f_d(Aw)=\lambda^d f_d(sw)=(\det A)^{d/2}f_d(w).
\]

Consequently

\[
F(z,w)=z^{d/2}f_d(w)
\]

is \(G\)-invariant: the transformation of \(z^{d/2}\) cancels the determinant factor. Its degree \(3d/2\) lies in \(\{3,6,9,18\}\), so a suitable positive power of \(F\) is a nonzero invariant of degree \(18\).

### Imprimitive case

Suppose that \(V\) is irreducible but imprimitive. Its system of imprimitivity consists of three lines, so there is a basis in which \(G\) acts by monomial matrices. If such a matrix has underlying permutation \(\sigma\) and nonzero entries \(a_1,a_2,a_3\), then

\[
1=\det g=\operatorname{sgn}(\sigma)a_1a_2a_3.
\]

It follows that \(xyz\) transforms by \(\operatorname{sgn}(\sigma)\). Thus \((xyz)^2\) is invariant of degree \(6\), and \((xyz)^6\) has degree \(18\).

### Primitive case

The finite subgroup classification places a primitive subgroup of \(\operatorname{SL}(3,\mathbb C)\), up to conjugacy, in an exceptional group of type \(E\)–\(L\). The labels in the following table are those of Gomi–Nakamura–Shinoda; classification references using different labels must not be identified by the letter alone. See [Yau–Yu, Chapter 1](https://doi.org/10.1090/memo/0505) and [Flicker, Section 1 and Section 5](https://www.numdam.org/item/10.5802/jtnb.1094.pdf). In particular, the additional small groups in Flicker's Hessian tower are contained in the Hessian group.

| Exceptional type | Group order | Available invariant degree dividing \(18\) |
| --- | ---: | ---: |
| \(E\) | 108 | 6 |
| \(F\) | 216 | 6 |
| \(G\) | 648 | 9 |
| \(H\) | 60 | 2 |
| \(I\) | 168 | 6 |
| \(J\) | 180 | 6 |
| \(K\) | 504 | 6 |
| \(L\) | 1080 | 6 |

These degrees occur among the invariant-ring generators in [Gomi–Nakamura–Shinoda, Table 12, p. 523](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/685C70B9A73A0345E6533349AEBEE560/S0008414X00031837a.pdf/coinvariant_algebras_of_finite_subgroups_of_sl3c.pdf#page=29). Raising the chosen invariant to the complementary power gives degree \(18\); restriction to a subgroup preserves invariance and nonvanishing. Together with the preceding two cases, this proves (FT2).

## Cover argument

The holonomy cover has the form

\[
A\times Z\longrightarrow Y,
\qquad
\dim A=\widetilde q(Y),
\qquad
\widetilde q(Z)=0,
\qquad
\omega_Z\simeq\mathcal O_Z.
\tag{FT3}
\]

Here \(A\) is abelian and \(Z\) is normal, projective and canonical. A one-dimensional \(Z\) would be a smooth curve with trivial canonical bundle, hence an elliptic curve, contradicting \(\widetilde q(Z)=0\). Therefore

\[
\widetilde q(Y)\in\{0,1,3\}.
\tag{FT4}
\]

The product cover in (FT3) is not assumed to be Galois. In either positive-irregularity case below, take its normalized Galois closure over \(Y\). Such a closure is finite and quasi-étale: over a big smooth open set the original cover is étale, and so is its Galois closure; the omitted set and its finite inverse images have codimension at least two. The resulting cover remains canonical with trivial canonical bundle.

### Augmented irregularity one

Suppose \(\widetilde q(Y)=1\), and write the product cover as \(E\times S\to Y\), with \(E\) elliptic. Let

\[
W\longrightarrow E\times S\longrightarrow Y
\]

be its normalized Galois closure and let \(\Delta=\operatorname{Gal}(W/Y)\). Since the trace splits \(\mathcal O_{E\times S}\to f_*\mathcal O_W\) in characteristic zero,

\[
1\le q(E\times S)\le q(W)\le\widetilde q(Y)=1.
\]

Choose a projective \(\Delta\)-equivariant log resolution \(r:R\to W\), available by functorial resolution in characteristic zero. Canonical singularities are rational, so Hodge theory gives

\[
q(R)=q(W)=1,
\qquad
h^0(R,\Omega_R^1)=1.
\tag{FT5}
\]

The extension theorem identifies

\[
H^0(W,\Omega_W^{[1]})\simeq H^0(R,\Omega_R^1)
\]

equivariantly; this follows from [Greb–Kebekus–Kovács–Peternell, Theorem 1.4](https://arxiv.org/pdf/1003.2913#page=3). Let \(\eta\ne0\) span this one-dimensional space, and write \(g^*\eta=\chi(g)\eta\).

The Albanese variety \(B=\operatorname{Alb}(R)\) is elliptic by (FT5). Every \(g\in\Delta\) induces an affine automorphism of \(B\); its linear part acts on the rank-two lattice \(H_1(B,\mathbb Z)\). The pullback of the one-dimensional space \(H^0(B,\Omega_B^1)\) identifies its eigenvalue with \(\chi(g)\). Because \(\Delta\) is finite, \(\chi(g)\) is a root of unity. The characteristic polynomial of the real lattice action is

\[
t^2-\bigl(\chi(g)+\overline{\chi(g)}\bigr)t+1,
\]

with integral coefficients. Its trace is an integer in \([-2,2]\), giving precisely the possible orders \(1,2,3,4,6\). In particular, \(\chi(g)^{12}=1\) for every \(g\), so \(\eta^{\odot12}\) is a nonzero invariant symmetric differential on \(W_{\mathrm{reg}}\).

Over \(Y_{\mathrm{reg}}\), purity makes the finite quasi-étale map \(W\to Y\) étale. Invariant descent there, followed by reflexive extension across the codimension-two complement, gives

\[
H^0\!\left(Y,\operatorname{Sym}^{[12]}\Omega_Y^1\right)\ne0.
\tag{FT6}
\]

This argument uses neither a product decomposition of \(W\) nor a crepant resolution of \(W\).

### Augmented irregularity three

Suppose \(\widetilde q(Y)=3\). Then (FT3) is a finite quasi-étale cover \(A\to Y\) by an abelian threefold. Its normalized Galois closure \(A'\to Y\) is quasi-étale over \(A\). Since \(A\) is smooth, purity makes \(A'\to A\) étale, so \(A'\) is again an abelian threefold after choosing an origin. This Galois-closure step also appears in [Greb–Guenancia–Kebekus, proof of Corollary 11.4](https://arxiv.org/pdf/1704.01408#page=39).

Let \(\Delta=\operatorname{Gal}(A'/Y)\). Each deck transformation is an affine automorphism of \(A'\), and its translation part acts trivially on constant holomorphic forms. A nowhere-zero generator of \(\omega_Y\) pulls back to a nowhere-zero holomorphic three-form on \(A'\), invariant under \(\Delta\). Hence the finite image of the linear parts lies in

\[
G\subset\operatorname{SL}(T_0A').
\]

By (FT2), \(G\) fixes a nonzero element of \(\operatorname{Sym}^{18}(T_0A')^*\). Viewed as a constant tensor on \(A'\), it is \(\Delta\)-invariant. Étale descent over \(Y_{\mathrm{reg}}\) and reflexive extension give

\[
H^0\!\left(Y,\operatorname{Sym}^{[18]}\Omega_Y^1\right)\ne0.
\tag{FT7}
\]

### Completion of the equivalence

If \(\widetilde q(Y)>0\), (FT4), (FT6) and (FT7) give the direct-sum nonvanishing in (FT1). Taking the third symmetric power of the degree-\(12\) section or the second symmetric power of the degree-\(18\) section gives a nonzero degree-\(36\) section. Nonvanishing follows at the generic point, where the symmetric algebra of the cotangent space is an integral domain.

Conversely, any nonzero section appearing in (FT1) is a nonzero symmetric differential of positive degree. Theorem 11.1 of Greb–Guenancia–Kebekus gives \(\widetilde q(Y)>0\). In particular, when \(\widetilde q(Y)=0\), both sides of each nonvanishing test vanish.

## Selection consequence

Assume in addition that there is a smooth strict projective Calabi–Yau threefold \(X\) and a projective crepant morphism \(g:X\to Y\). For a divisor class \(D\) on \(Y\), put \(c_Y(D)=c_2(X)\cdot g^*D\), and let \(\beta\ne0\) be nef with \(c_Y(\beta)=0\). The [holonomy selection result](general-holonomy-inertia-selection.md#result) shows that positive augmented irregularity supplies a nonzero semiample \(\mathbb Q\)-Cartier divisor \(M\) with

\[
c_Y(M)=0,
\qquad
\beta\cdot C=0\ \Longrightarrow\ M\cdot C=0
\quad\text{for every curve }C\subset Y.
\]

Consequently (FT1) replaces the existential condition “some positive-degree symmetric differential exists” by one fixed sheaf:

\[
H^0\!\left(Y,\operatorname{Sym}^{[36]}\Omega_Y^1\right)\ne0
\quad\Longrightarrow\quad
\text{a rational null-preserving semiample selector exists}.
\tag{FT8}
\]

The rank-\(281\) direct-sum test gives the same implication. This step introduces no additional condition on the nef class: the class enters only through the previously established selector implication, while (FT1) is a statement about \(Y\) alone.

The same result gives \(M^3=0\) in the augmented-irregularity-one branch, with \(\nu(M)=2\) if \(\nu(\beta)=2\). In the augmented-irregularity-three branch, \(M\) can be chosen ample if \(\beta\) is strictly nef.

## Limit

The result detects a cover branch; it does not construct a section from vanishing Euler characteristics, singular Riemann–Roch identities, or maximal Cohen–Macaulay duality. Those identities alone still supply no nonvanishing statement for the sheaf in (FT1). The argument gives no bound on a cover's degree, a polarization's volume, the number of deformation families, or the complexity of computing the relevant space of sections. It also leaves the augmented-irregularity-zero branch unchanged.
