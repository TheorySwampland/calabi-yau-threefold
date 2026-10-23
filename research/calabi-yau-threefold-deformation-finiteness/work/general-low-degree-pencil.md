# Low-degree pencils and the primitive image

Date: 2026-10-23. Status: a derived strengthening of the complete-image bound, an unconditional bound for map degree at least four, and further reduction of the nonfree degree-three branch. Independent review remains pending. The original unrestricted deformation-finiteness proposition remains unresolved.

Subsequent update: the [finite-realization theorem](general-image-extension-selection.md) uses the bounded exceptional-image degree and primitivity to bound the entire degree-three branch, including rational image hyperplane surfaces. The [cyclic trace theorem](general-cyclic-primitive-map.md) supplies the complementary explicit bound for cyclic triple maps without fixed divisors. Thus an unbounded primitive rank-one sequence must have map degree one or two; the rational-surface example below remains an obstruction to the surface-pencil method, rather than an unresolved degree-three branch.

Let \(X\) be a smooth strict projective Calabi–Yau threefold with \(\rho(X)=1\), and let \(H\) generate the integral numerical divisor lattice and be ample. Assume that its complete map is generically finite:

\[
X\dashrightarrow V\subset\mathbb P^{s-1},
\qquad s=h^0(X,H),\quad a=\deg V,\quad
\delta=\deg(X\dashrightarrow V).
\tag{1}
\]

Write

\[
d=H^3,\quad c=c_2(X)H\ge0,\quad
d=6s-c/2,\quad m=\delta a,\quad \ell=d-m\ge0.
\tag{2}
\]

The notation \(m\) is the cube of the free moving part on a smooth graph of the map. If \(|H|\) is nonfree, \(\ell\ge1\).

## Main conclusion

The complete primitive image satisfies

\[
\boxed{a\ge2s-28.}
\tag{3}
\]

Consequently

\[
\boxed{(2\delta-6)s+c/2+\ell\le28\delta.}
\tag{4}
\]

In particular, for degree four,

\[
s\le56-c/4-\ell/2,
\qquad
\boxed{H^3\le336-2c-3\ell.}
\tag{5}
\]

Every map degree at least four therefore belongs to a bounded-volume collection. In an unbounded primitive rank-one sequence, the complete map has degree at most three. For degree three, (4) gives the new absolute defect bound

\[
\boxed{c+2\ell\le168.}
\tag{6}
\]

The proof uses an image-surface pencil of small polarization degree. It does not need to bound the genus acquired after pulling that pencil through a ramified rational cover.

## A moving-degree inequality

Resolve the map on a smooth threefold \(W\), with \(p^*H=M+F\), and let \(D'\in|M|\) be general and smooth. The [ambient section theorem](general-conductor-volume-selection.md#regularity-of-the-resolved-section) gives \(q(D')=0\). On a resolution of a connected pencil, put

\[
A=p^*H|_{D'},\qquad L=M|_{D'},\qquad
x=AQ>0,\qquad y=LQ>0,
\]

where \(Q^2=0\) is the general fiber. The earlier proof gives

\[
A^2=d,\qquad L^2=m,\qquad A L=d-u\le4x,
\]

\[
mx^2+dy^2\le2(AL)xy\le8x^2y.
\]

Only the final genus substitution in that proof used adjunction. Keeping \(y\) itself gives the stronger input for the present application:

\[
\boxed{m<8y.}
\tag{7}
\]

This is valid for every connected pencil, without a genus assumption. The stable primitive kernel and the actual conductor estimate \(2e\le u\) are retained; no extension through the conductor is assumed.

Let \(T\) be a smooth resolution of the normalization of a general hyperplane surface of \(V\), and let \(J\) be the hyperplane pullback. Thus \(J\) is free, nef and big, with \(J^2=a\). Resolving the rational map \(D'\dashrightarrow T\) gives a generically finite morphism of degree \(\delta\). A rational pencil on \(T\), with moving divisor of \(J\)-degree \(b\), pulls back to a rational map on this common resolution. In its Stein factorization, let \(n\) be the degree of the finite map of base curves. Since the source has irregularity zero, the connected-fiber base is again \(\mathbb P^1\). Projection formula gives

\[
n y=\delta b.
\tag{8}
\]

Base points and exceptional divisors do not change this equality: the polarization on the common resolution is the pullback of \(J\), and a general moving member on the resolved target pencil has degree \(b\). Applying (7) gives

\[
\delta a<8\delta b/n,
\qquad
\boxed{a<8b.}
\tag{9}
\]

The cover degree cancels. Thus a low-degree image-surface pencil already bounds the complete threefold image, even if its inverse-image curves have large genus.

## A surface contraction lemma

**Lemma.** Let \(T\) be a smooth projective surface with \(q(T)=0\), and let \(J\) be nef and big. If, for a positive rational \(\alpha\),

\[
K_T+\alpha J
\quad\text{is not pseudoeffective},
\tag{10}
\]

then \(T\) has a rational pencil of \(J\)-degree

\[
b<3/\alpha.
\tag{11}
\]

In the present application \(J\) is free and Cartier. The construction below keeps it Cartier throughout.

Use the surface cone and contraction theorem; a primary reference is [Fujino, *Minimal model theory for log surfaces*, Theorems 3.2–3.3](https://arxiv.org/html/1001.3902v3#S3). The special case here can be followed explicitly. Since \(J\) is nef, every \((K_T+\alpha J)\)-negative extremal ray is \(K_T\)-negative. A birational contraction on a smooth surface contracts a \((-1)\)-curve \(E\) and has smooth target. If \(v=JE\ge0\), negativity gives \(\alpha v<1\), and

\[
J=\pi^*J_1-vE,
\qquad
K_T+\alpha J
=\pi^*(K_{T_1}+\alpha J_1)+(1-\alpha v)E.
\tag{12}
\]

The pushforward \(J_1\) is nef and big: its degree on a curve is the degree of the strict transform plus \(v\) times its intersection with \(E\), and \(J_1^2=J^2+v^2\). Equation (12) shows that \(K_{T_1}+\alpha J_1\) remains non-pseudoeffective; otherwise its pullback plus the effective last term would contradict (10).

Continue until a fiber-type contraction occurs. The process terminates because each birational step lowers the Picard number. If the base is a curve, its genus is zero by \(q(T)=0\). The general fiber \(R\) is rational and

\[
J_{\mathrm{end}}R<2/\alpha.
\]

If the base is a point, the smooth Picard-rank-one terminal surface is \(\mathbb P^2\), and its polarization is \(\mathcal O_{\mathbb P^2}(v)\), with \(v<3/\alpha\). A pencil of lines has the required degree. Pulling either pencil back through the finite sequence of blowdowns preserves its general moving degree: a general fiber or line avoids all blowdown centers. This proves (11).

No classification of polarized threefolds is used. The lemma is a surface argument that remains applicable to the resolution of a singular image.

## Canonical intersection on the image section

The surface \(T\) above has irregularity zero. Indeed, a resolution \(Z\) of the image is dominated generically finitely by a resolution of \(X\), so \(q(Z)=0\); vanishing for its free big hyperplane pullback gives \(q(T)=0\).

**Proposition.** The image-section polarization satisfies

\[
\boxed{K_TJ\ge-24.}
\tag{13}
\]

If \(K_TJ<-24\), choose a rational number

\[
24/a<\alpha<-K_TJ/a.
\]

Then \((K_T+\alpha J)J<0\), so the divisor is not pseudoeffective, since \(J\) is nef. The surface lemma supplies a pencil with

\[
b<3/\alpha<a/8,
\]

contradicting (9). This proves (13).

To deduce (3), suppose \(a<2s-28\). Put \(r=s-3\). The lower bound \(a\ge r\) first makes this a large-section range, and \(a<2r-1\). A general two-hyperplane curve of \(V\) is integral and nondegenerate in \(\mathbb P^r\); its arithmetic genus is at most \(a-r\) by Castelnuovo. Its smooth normalization is a general curve of \(|J|\), so

\[
K_TJ=2g-2-a
\le2(a-r)-2-a
=a-2s+4<-24.
\]

This contradicts (13), proving (3). Nonnormal image sections are handled by normalization before using their geometric genus; no arithmetic-genus equality is required.

Substitution of \(\delta a=d-\ell=6s-c/2-\ell\) proves (4)–(6). Since \(28\delta/(2\delta-6)\le56\) for every \(\delta\ge4\), these degrees have \(d\le336\). The [bounded-volume lemma](numerical-route.md#bounded-volume-lemma) gives algebraic boundedness of their sources.

## Nonrational degree-three image

Consider a genuinely nonfree map of degree three. Write

\[
t=\frac{c+2\ell}{6}\in\mathbb Z,
\qquad 1\le t\le28,
\qquad a=2s-t.
\tag{14}
\]

If \(s\le11\), already \(d\le66\). Suppose \(s\ge12\), and put \(r=s-3\ge9\). The two possible ranges of the Castelnuovo bound for a curve of degree \(a=2r+6-t\) give

\[
K_TJ\le\max\{4-t,18-3t\}\le15.
\tag{15}
\]

For \(t\le7\), the quotient in Castelnuovo's formula is two and the genus bound is \(r+13-2t\). For \(t\ge8\), it is one and the genus bound is \(a-r\). The degree-codimension lower bound ensures these are the only relevant ranges.

The [ambient canonical-section identity](general-conductor-volume-selection.md#regularity-of-the-resolved-section) identifies the complete canonical map of \(D'\) with its degree-three map to the image surface. By Beauville's canonical-image theorem, either \(p_g(T)=0\), or the image itself is a canonical surface with \(p_g(T)=s-1\). The general moving-system formulation is stated in [Ciliberto–Pardini–Tovena, Theorem 2.2](https://arxiv.org/pdf/math/0005257#page=4). In the latter case its degree is at least \(3s-10\). Thus \(3a\le d\le6s\) forces \(s\le10\). This uses the image-degree version of the inequality, not an estimate on the possibly larger canonical square of a resolution; see [Beauville, *L'application canonique pour les surfaces de type général*, Remark 5.6.1](https://math.univ-cotedazur.fr/~beauvill/pubs/ac.pdf).

Hence in the large-section range \(p_g(T)=q(T)=0\). If \(T\) is not rational, its minimal model \(T_0\) has nef canonical divisor. Push \(J\) through its blowdowns. Using total-transform exceptional classes, write

\[
J=\pi^*J_0-\sum_i b_iE_i,
\qquad b_i\in\mathbb Z_{\ge0}.
\]

Nefness persists, and (15) gives

\[
0\le K_{T_0}J_0\le K_TJ\le15,
\qquad \sum_i b_i\le15,
\qquad J_0^2=a+\sum_i b_i^2\le a+225.
\tag{16}
\]

If \(\kappa(T)=2\), then \(K_{T_0}^2\ge1\), and Hodge index yields \(a\le J_0^2\le225\). Since \(\ell\le84\), this gives \(d=3a+\ell\le759\).

If \(\kappa(T)=1\), the minimal surface has an elliptic fibration over \(\mathbb P^1\) and \(\chi(\mathcal O_{T_0})=1\). Its canonical-bundle formula is

\[
K_{T_0}\equiv\lambda R,
\qquad
\lambda=-1+\sum_i(1-1/m_i)>0,
\]

where \(R\) is a general fiber and the \(m_i\ge2\) are the multiple-fiber orders. The smallest possible positive coefficient is \(1/6\): with two multiple fibers the minimum is the pair \((2,3)\), and with at least three it is at least \(1/2\). The canonical-bundle formula is recorded, for example, in [Song–Tian, Theorem 2.2](https://webhomes.maths.ed.ac.uk/~icheltso/cambridge/pdf/tian07.pdf). Therefore \(J_0R\le90\). Pulling the pencil back gives the same moving degree on \(T\), and (9) yields \(a<720\), hence \(d\le2241\).

If \(\kappa(T)=0\), the minimal surface is Enriques. For a nef big divisor on an Enriques surface there is a genus-one pencil with fiber degree at most \(2\sqrt{J_0^2}\). This follows from the isotropic inequality \(\Phi(J_0)^2\le J_0^2\) and the pencil \(|2E|\); see [Dolgachev, *A brief introduction to Enriques surfaces*, §4, p. 12](https://arxiv.org/pdf/1412.7744v2#page=12). If an isotropic representative is not nef, reflection in a negative curve decreases its degree against \(J_0\) until a nef representative is reached. Equations (9) and (16) now give

\[
a<16\sqrt{a+225},
\qquad a<400,
\qquad d\le1281.
\tag{17}
\]

These cases show that a nonfree degree-three source with \(d>2241\) must have a rational image hyperplane surface. The argument does not bound that rational case.

## A rational-surface obstruction

The remaining rational case cannot be eliminated merely from bounded \(K_TJ\), irregularity zero and (9). Here is an actual surface construction with all of those properties and unbounded degree. It is a comparison surface, not a Calabi–Yau divisor or threefold counterexample.

Take nine very general points \(p_1,\ldots,p_9\) on a smooth plane cubic, blow them up, and denote the strict cubic by \(C\) and the pullback of a line by \(P\). The standard normal-bundle calculation for this construction is recorded in [Koike–Uehara, §2.1](https://epiga.episciences.org/9764/pdf#page=4); the properties needed here also have the direct proof below. Choose the points so that

\[
\mathcal O_C(e)\otimes\mathcal O_C\left(-\sum_i m_ip_i\right)
\not\simeq\mathcal O_C
\tag{18}
\]

for every nonzero tuple with \(e,m_i\ge0\) and \(3e=\sum_i m_i\). Each excluded relation is a proper closed condition on the nine points, and there are only countably many tuples. This in particular makes \(\mathcal O_C(C)\) non-torsion. On the blowup,

\[
C=-K_T,\qquad C^2=0,\qquad P^2=1,\qquad PC=3.
\]

The divisor \(C\) is nef. If an irreducible curve other than \(C\) had zero intersection with \(C\), its plane equation would restrict to the forbidden trivialization in (18). Thus \(C\) is the only prime curve orthogonal to itself.

For \(n\ge1\), set \(J_n=P+nC\). It is ample by Nakai–Moishezon: it has positive square, and positive degree on both exceptional curves and strict transforms of plane curves. It is globally generated. Outside \(C\), the subsystem obtained by multiplying \(|P|\) by the section of \(nC\) generates it. Along \(C\), the restriction has degree three and is generated, while

\[
H^1(T,J_n-C)=H^1(T,K_T+J_n)=0
\]

by Kodaira vanishing, so restriction of sections is surjective. The same \(|P|\) subsystem shows that the complete map is birational. Since \(J_n-K_T=P+(n+1)C\) is also ample, vanishing and Riemann–Roch give

\[
a_n=J_n^2=6n+1,
\qquad K_TJ_n=-3,
\qquad h^0(J_n)=3n+3.
\tag{19}
\]

Thus, if \(s_n=h^0(J_n)+1\), then \(a_n=2s_n-7\), matching the degree-three numerical deficit \(c+2\ell=42\).

Every moving pencil divisor \(Q\) has \(PQ\ge1\) and \(CQ\ge1\): the first follows from its nonconstant plane image, and the second because the only effective divisors of zero \(C\)-degree are multiples of the fixed cubic. Hence

\[
J_nQ\ge n+1,
\qquad a_n=6n+1<8(n+1)\le8J_nQ.
\tag{20}
\]

All pencils satisfy the necessary inequality (9), yet their least possible degree grows faster than \(\sqrt{a_n}\). Thus no universal square-root pencil-degree bound follows from these surface hypotheses. Extending such a surface to the complete primitive image of a Calabi–Yau threefold is an additional geometric requirement. The following argument rules out its cone extension, while leaving other extensions open.

## Nef divisor multiplicity on an image model

**Lemma.** Resolve a dominant rational projection of the complete image to a projective variety \(B\) on a common smooth model

\[
p:W\longrightarrow X,\qquad q:W\longrightarrow B.
\]

Suppose a pulled-back hyperplane member, and hence a member of \(|p^*H|\), contains \(q^*(C_1+C_2)\), where \(C_1,C_2\) are nonzero effective nef Cartier divisors on \(B\). Then the numerical primitivity of \(H\) is contradicted. More generally, if it contains \(nq^*C\) for such a divisor \(C\), then \(n\le1\).

Indeed, \(q^*C_i\) is effective, nef and nonzero by dominance. Its pushforward to \(X\) cannot vanish: otherwise it would be an effective \(p\)-exceptional divisor which is \(p\)-nef, contradicting the negativity lemma. Thus

\[
p_*q^*C_i\equiv k_iH,\qquad k_i\in\mathbb Z_{>0}.
\]

Pushing the asserted effective inequality down to \(X\) would give \(1\ge k_1+k_2\ge2\). In the multiplicity version it gives \(1\ge nk_1\ge n\). This proves the lemma. Nefness is what prevents the entire pulled-back divisor from disappearing inside the base-exceptional locus.

Apply it to the projective cone over the rational surface embedded by \(J_n=P+nC\) above. Resolve the cone by its projective-bundle model over the surface. A hyperplane through the vertex corresponding to the product section \(s_Ps_C^n\) contains the pullback of \(P+nC\). Both \(P\) and \(C\) are nonzero effective nef Cartier divisors. Therefore no complete numerically primitive rank-one source can dominate this cone for any \(n\ge1\), regardless of the generic degree.

The same argument applies whenever a projection of an image model exhibits such a nef decomposition in a hyperplane member, including analogous projective-bundle presentations. It does not assert that every extension of the rational surface admits that projection or decomposition.

## Remaining selection

The arguments above originally left a degree-three branch with bounded Chern pairing, bounded total base-volume defect and rational image hyperplane surfaces. The later [finite-realization theorem](general-image-extension-selection.md) bounds that entire branch. The active primitive residual now consists of degree one and degree two. The [nonfree double-map analysis](general-primitive-section-pencil.md) treats the separate involution and canonical-image constraints in degree two.

The new surface contraction argument controls degree four without enumerating construction formats. The rational comparison explains why the numerical surface argument alone does not settle degree three; the nef-divisor lemma excludes a genuine class of its possible threefold extensions. A further input must cover arbitrary extensions, use their complete section algebra, or exploit the bounded base ideal of the Calabi–Yau source.
