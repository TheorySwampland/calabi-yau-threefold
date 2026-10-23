# Geometric selection in the Euler-zero branch

Date: 2026-10-23. Status: two derived geometric criteria, with their additional hypotheses explicit; independent review remains pending. Neither a regular foliation nor a smooth Chern-zero prime is produced from the numerical assumptions alone. The unrestricted deformation-finiteness problem remains unresolved.

Subsequent update: the [arbitrary-prime theorem](general-singular-null-prime-selection.md) removes the smoothness assumption on the Chern-zero prime, retaining the conductor and resolution terms. When its restriction is nonzero, it also excludes the negative-null-curve branch left in the surface argument below. Existence of a suitable prime or of a regular foliation remains unproved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold, with \(c_2(X)\ne0\). The Euler-zero remainder of [the twisted-differential argument](general-irrational-euler-selection.md) admits the following geometric endpoints.

**Regular-foliation criterion.** If \(c_3(X)=0\) and \(T_X\) contains a holomorphic line subbundle, then \(X\) has a nonzero rational nef class \(D\) with

\[
D^3=c_2(X)D=0.
\tag{1}
\]

Accepted numerical semiampleness therefore gives a fibration. The line subbundle must be regular everywhere; a saturated rank-one subsheaf with singularities is not enough for the proof below.

**Smooth-prime criterion.** Suppose \(\alpha\) is nef of numerical dimension two and

\[
\alpha^2=\kappa c_2(X),\qquad \kappa>0,
\tag{2}
\]

and let \(E\) be a smooth prime divisor with \(c_2(X)E=0\). Then either a rational nef non-big Chern-zero class exists, or there is an attained crepant divisorial contraction after at most three null flops for some numerical-dimension-two class \(\beta\) in the same Chern-zero nef face. Except for an explicitly described ruled elliptic case, one can take \(\beta=\alpha\). This criterion does not require \(c_3(X)=0\).

Consequently an Euler-zero proportional-square branch which has reached neither a fibration nor this canonical reduction has no everywhere regular holomorphic line foliation and no smooth Chern-zero prime divisor. Singular and nonnormal primes, and singular foliations, remain outside these criteria.

## A regular line foliation

A holomorphic line subbundle \(\mathcal F\subset T_X\) is automatically involutive, so it defines an everywhere regular foliation by curves. Put

\[
K=\mathcal F^*,\qquad k=c_1(K).
\tag{3}
\]

[Bogomolov–McQuillan, *Rational Curves on Foliated Varieties*, Corollary 4.2.2, printed p. 50](https://www.mat.uniroma2.it/~mcquilla/files/bmcq.pdf), proves that the canonical class of such a foliation is nef unless the foliation is a rational-curve fibration. The latter would make \(X\) uniruled, which is impossible when \(K_X\) is numerically trivial. Thus \(K\) is nef.

The inclusion \(K^{-1}\hookrightarrow T_X\) gives a nowhere-zero section of \(T_X\otimes K\). Its top Chern class vanishes. Since \(c_1(X)=0\), the twisting formula gives

\[
0=c_3(T_X\otimes K)
=c_3(X)+c_2(X)k+k^3.
\tag{4}
\]

Under \(c_3(X)=0\), nefness and Miyaoka Chern nonnegativity make both remaining terms nonnegative. Therefore

\[
k^3=c_2(X)k=0.
\tag{5}
\]

If \(k\ne0\) numerically, the integral class \(D=k\) proves (1). The resulting fibration need not be the leaf space of the original foliation. No algebraic integrability of \(\mathcal F\) is asserted at this step.

## The numerically trivial foliation case

Suppose instead that \(K\equiv0\). Because \(H^1(X,\mathcal O_X)=0\), the numerically trivial line bundle \(K\) is torsion. A finite étale cover trivializing it has a nowhere-zero holomorphic vector field.

The Bochner principle and the finite étale product decomposition in [Beauville, *Variétés kählériennes compactes avec \(c_1=0\)*, Proposition 1 and §2](https://www.numdam.org/article/AST_1985__126__181_0.pdf) then supply a positive-dimensional torus factor. In dimension three, \(c_2(X)\ne0\) excludes an abelian-threefold cover. A further finite étale cover is consequently

\[
q:Y=E_0\times S\longrightarrow X,
\qquad S\text{ a projective K3 surface},
\tag{6}
\]

where \(E_0\) is an elliptic curve.

Make this cover Galois, with group \(G\). Its Galois closure is again a product of a K3 surface and an elliptic curve: connected finite étale covers of \(E_0\times S\) come from finite-index sublattices of the elliptic fundamental group. Deck transformations preserve the factors. The elliptic coordinate follows from the Albanese map; the K3 automorphism cannot vary with the elliptic coordinate because \(\operatorname{Aut}(S)\) is discrete.

Choose an ample divisor \(H\) on \(S\), put \(L=p_S^*H\), and define the rational divisor class

\[
D=\frac1{|G|}q_*L.
\tag{7}
\]

Then

\[
q^*D=\frac1{|G|}\sum_{g\in G}g^*L
\]

is pulled back from an ample rational class on \(S\). It is nef of numerical dimension two, and has cube and Chern degree zero. Finite étale pullback detects these properties, so \(D\) proves (1) on \(X\).

This case also attains the curve ray in [the proportional-square selector](general-proportional-square-selection.md). If \(\alpha\) satisfies (2), write

\[
q^*\alpha=a\,p_{E_0}^*[\mathrm{pt}]+p_S^*b,
\qquad a\ge0,\quad b\text{ nef}.
\tag{8}
\]

There are no mixed divisor classes because \(H^1(S,\mathbb R)=0\). Since \(c_2(Y)=24p_S^*[\mathrm{pt}]\), the square identity implies \(ab=0\) and \(b^2>0\). Hence \(a=0\). The images of \(E_0\times\{s\}\) therefore form a covering family of \(\alpha\)-null curves.

## Why regularity is an essential hypothesis

Bott vanishing also shows directly that a regular line foliation on a threefold with \(c_1(X)=0\) has Euler characteristic zero. Let \(N=T_X/\mathcal F\), a rank-two vector bundle. Then

\[
c_1(N)=k,
\quad c_2(X)=c_2(N)-k^2,
\quad c_3(X)=-k\,c_2(N).
\tag{9}
\]

The normal bundle has the Bott partial connection \(\nabla_v\overline s=\overline{[v,s]}\) for \(v\in\mathcal F\). Extend it to a smooth connection compatible with the holomorphic structure. Its curvature lies in the ideal generated by the transverse holomorphic one-forms, of which there are two. Hence Chern polynomials of weighted degree greater than two vanish. Thus \(k^3=k\,c_2(N)=0\), giving both \(c_3(X)=0\) and (5). This curvature-ideal vanishing argument is recalled with proof in [Bracci, Theorem 4.1](https://www.mat.uniroma2.it/~fbracci/download/holo2.pdf).

Accordingly, the regular-foliation criterion can also be stated without assuming Euler zero in advance: regularity forces it. The direct argument (4) is sufficient for the present Euler-zero branch.

Euler zero alone does not provide a holomorphic line subbundle of \(T_X\). Nor does a smooth semipositive form automatically provide an everywhere regular holomorphic kernel distribution: constant rank and holomorphicity of that distribution are additional requirements. The criterion applies if such a distribution is actually constructed, including when its leaves have not yet been proved algebraic.

## A smooth Chern-zero prime

Assume (2), and let \(E\subset X\) be a smooth prime with \(c_2(X)E=0\). Set

\[
L=\alpha|_E,
\qquad K_E=E|_E.
\tag{10}
\]

Adjunction and the surface Noether formula give

\[
L^2=0,
\qquad
e(E)=K_E^2,
\qquad
K_E^2=6\chi(\mathcal O_E).
\tag{11}
\]

The full form \(q_\alpha\) is negative semidefinite on \(\alpha^2{}^\perp\). Since \(\alpha^2E=0\), it follows that

\[
LK_E=\alpha E^2\le0.
\tag{12}
\]

If \(L\equiv0\), the already established [fully null prime argument](general-irrational-euler-selection.md#a-nonzero-euler-endpoint-in-the-proportional-square-branch) applies without its Euler or rank assumptions: a nef \(E\) is a rational Chern-zero endpoint; a nonnef \(E\) gives a crepant divisorial contraction after at most three \(\alpha\)-trivial flops. The remainder treats \(L\ne0\).

## Negative canonical pairing

Suppose \(LK_E<0\). The surface cone argument makes \(L\) a positive multiple of a ruling fiber class. A general ruling fiber \(C\) satisfies

\[
\alpha C=0,\qquad EC=K_EC=-2.
\tag{13}
\]

Applying the cone theorem to a small klt multiple of \(E\) gives an \(\alpha\)-null, \(E\)-negative extremal contraction. It cannot have fiber type, since \(E\) is effective.

In this case the contraction cannot be small either. If it were, its smooth flop would preserve nefness and Chern-nullity of \(\alpha\), while the transformed prime would satisfy

\[
c_2(X^+)E^+
=2(E\eta)\sum_{d>0}d\,n_d<0.
\tag{14}
\]

The [negative-prime nullity theorem](general-full-chern-face-selection.md#every-negative-chern-prime-is-null) would then make \(\alpha^+|_{E^+}\equiv0\). On a common resolution, the pullbacks of \(\alpha\) and \(\alpha^+\) agree, because the flop is \(\alpha\)-trivial. Restricting to the strict transform of \(E\) would give \(L\equiv0\), a contradiction.

Thus an actual divisorial contraction is obtained immediately. Its exceptional divisor is \(E\). Its image is a curve, since contraction to a point would again force \(L\equiv0\). This gives the canonical-reduction alternative with the original \(\alpha\).

## Zero canonical pairing

Suppose now that \(LK_E=0\). Surface Hodge index, using the nonzero nef isotropic class \(L\), gives \(K_E^2\le0\). By (11), \(\chi(\mathcal O_E)\le0\).

The classification facts used here are the minimal-surface and ruled-surface results in [Beauville, *Complex Algebraic Surfaces*, second edition, Chapters II–III and VII](https://www.cambridge.org/core/books/complex-algebraic-surfaces/E242F9DDB71DFB9B060ED6311400B5FA): a surface of Kodaira dimension \(-\infty\) is birationally ruled, and a minimal surface of nonnegative Kodaira dimension has nef canonical class. The canonical-square change under blowup also appears explicitly in [Beauville's surface lectures, Lecture II](https://math.univ-cotedazur.fr/~beauvill/conf/Shanghai.pdf).

First suppose \(\kappa(E)\ge0\). Standard minimal-surface inequalities give \(\chi(\mathcal O_E)\ge0\), and a minimal model \(E_0\) satisfies \(0\le K_{E_0}^2\le9\chi(\mathcal O_E)\). For general type, the upper bound is the [Bogomolov–Miyaoka–Yau inequality](https://doi.org/10.1007/BF01389789); for Kodaira dimension zero or one, \(K_{E_0}^2=0\). Thus \(\chi(\mathcal O_E)=K_E^2=K_{E_0}^2=0\). Since every blowup lowers the canonical square by one, \(E\) is already minimal and \(K_E\) is nef.

It follows that \(E\) is nef on \(X\): on a curve contained in \(E\), its degree is the degree of the nef class \(K_E\); on a curve outside \(E\), effectivity gives nonnegative intersection. Its Chern degree and cube are zero, so it supplies a rational nef fibration class.

It remains to consider \(\kappa(E)=-\infty\). The rational case has \(\chi(\mathcal O_E)=1\), hence \(K_E^2=6>0\) by (11), contradicting Hodge index. Otherwise \(E\) is a blowup of a minimal ruled surface over a curve of genus \(g\ge1\). If \(n\) points were blown up, then

\[
\chi(\mathcal O_E)=1-g,
\qquad
K_E^2=8(1-g)-n=6(1-g).
\tag{15}
\]

Thus \(n=2(1-g)\), forcing \(g=1\) and \(n=0\). The surface \(E\) is a minimal ruled elliptic surface.

Now \(L^2=LK_E=K_E^2=0\). The radical statement in surface Hodge index makes \(K_E\) proportional to \(L\). Since \(K_E\) has degree \(-2\) on a ruling fiber, whereas \(L\) is nef, the proportionality is negative:

\[
K_E\equiv-cL,\qquad c>0.
\tag{16}
\]

Define

\[
\beta=\alpha+\frac1cE.
\tag{17}
\]

On \(E\), equations (10) and (16) give \(\beta|_E\equiv0\). Outside \(E\), both terms in (17) have nonnegative curve degree. Therefore \(\beta\) is nef and \(c_2(X)\beta=0\). It still has numerical dimension two. For an ample \(A\),

\[
\beta^2A
=\alpha^2A+\frac1c\alpha EA>0,
\qquad
\beta^3=0,
\tag{18}
\]

where \(E^2A=-c\alpha EA\) and (11)–(12) were used. Thus the fully null prime criterion applies to \(E\) and \(\beta\), giving a divisorial contraction after at most three \(\beta\)-trivial flops.

The shift (17) stays in the full Chern-zero nef face. It need not remain in the original minimal rational envelope, and the claim is not that the contraction preserves the original \(\alpha\).

## Remaining scope

The regular-foliation criterion gives a rational nef class directly. The smooth-prime criterion can instead lead to a canonical target, where the existing descent and movable-pullback constraints still have to be respected. Neither criterion proves that Euler zero produces the required geometric object.

The smoothness of \(E\) was used in (10)–(11), especially the identity \(K_E^2=6\chi(\mathcal O_E)\). For a nonnormal or singular prime, conductor and resolution terms must be retained; the classification argument above is not asserted for such a surface. Similarly, allowing singularities in \(\mathcal F\) introduces zero-scheme or residue contributions into the Chern calculation. Those are genuine remaining geometric issues, not consequences of the proportional-square tensor alone.
