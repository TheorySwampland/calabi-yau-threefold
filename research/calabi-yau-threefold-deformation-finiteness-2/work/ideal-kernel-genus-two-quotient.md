# The genus-two quotient on the original parameter threefold

Author: Lacia. Date: 2026-10-28. Status: a new original-model fibration deduction and a conditional vertical-support bound, using the frozen ordinary-quotient geometry; independent mathematical review pending. No common-point determinant or semiampleness conjecture is used.

## Result

Retain the actual no-common-point ideal-kernel setting of [the bounded-kernel note](no-common-point-kernel-bound.md#conditional-partner-theorem):

\[
\Theta=\Phi_{I_{\mathcal Z}}^{X\to Y}:D^b(X)\xrightarrow{\sim}D^b(Y),
\qquad
p:\mathcal Z\to X,\quad e:\mathcal Z\to Y.
\tag{Q1}
\]

Here \(X,Y\) are smooth strict projective Calabi–Yau threefolds, \(e\) is a proper flat family of connected reduced nodal curves, smooth in general, and the generic transposed fiber \(D_x\subset Y\) is smooth and geometrically integral. The pairs \((Y,H)\) belong to bounded projective families with \(H\) very ample, and the ordinary degree is \(d=H[D_x]\le K\).

Suppose the ordinary curves have genus two and their two-step endpoint relation does not dominate \(Y\times Y\). The [ordinary-chain argument](kernel-curve-quotient.md#ordinary-two-step-chains) then supplies a rational surface quotient \(q:Y\dashrightarrow B\).

**Theorem.** The quotient extends on the original \(Y\) to a morphism with connected fibers

\[
\boxed{f:Y\longrightarrow\mathbf P^1.}
\tag{Q2}
\]

Its general fiber \(F\) is an abelian surface, and the ordinary \(D_x\)'s on \(F\) are translates of a smooth principal theta curve. Moreover

\[
\boxed{H^2F\le\frac{d^2}{2}\le\frac{K^2}{2}.}
\tag{Q3}
\]

The actual fiber pencils therefore belong to bounded families in the original parameter frame. Every effective prime \(P\) with \(P[D_x]=0\) is vertical for \(f\), and

\[
\boxed{H^2P\le H^2F\le K^2/2.}
\tag{Q4}
\]

Thus the null primes form a bounded family. They need not lie in one proper closed subset: the general whole fibers are themselves null primes.

The induced map \(X\dashrightarrow\mathbf P^1\) remains rational in this theorem. The proof does not replace \(X\) by a fibered birational model, infer extension on \(X\), or identify arbitrary horizontal flops with flops over the base.

There is also a conditional support conclusion. If an actual full support \(S\) is vertical, its tangent system has a regular section with bounded zero curve \(A\), and one supplied uniform \(q\) makes \(S+qH\) nef, then \(H^2S\) is bounded. This conclusion includes all multiplicities of that vertical \(S\). A support with a passive tangent divisor but no regular full section, or a horizontal support, is outside that conclusion.

## The retained generic surface geometry

The portion of [the genus-two quotient analysis](kernel-genus-two-exclusion.md#resolving-a-generic-surface-quotient) preceding its common-point line-bundle contradiction uses no distinguished common point. Resolve the rational quotient by a sequence of smooth blowups

\[
\pi_Y:W_Y\longrightarrow Y,\qquad f_Y:W_Y\longrightarrow B,
\]

and take the connected-fiber quotient. Write

\[
K_{W_Y}=R_Y\ge0
\tag{Q5}
\]

using a nowhere-zero canonical form on \(Y\). Every exceptional prime of \(\pi_Y\) has positive coefficient in \(R_Y\).

A general smooth fiber \(F_b\) of \(f_Y\) has an abelian minimal model

\[
\mu_b:F_b\longrightarrow A_b.
\tag{Q6}
\]

The frozen proof first obtains a minimal surface of Kodaira dimension zero and excludes the K3 alternative because its two-dimensional curve-parameter fiber would be rational, making \(X\) uniruled. On the abelian alternative, a general lifted ordinary curve is disjoint from the blowup curves of \(\mu_b\) and descends to a smooth principal theta curve \(\Theta_b\). In particular

\[
D^2_{F_b}=2,\qquad
K_{F_b}=R_Y|_{F_b},\qquad
D=\mu_b^*\Theta_b
\tag{Q7}
\]

for a general translate avoiding the finitely many blowup centers.

The ordinary curves in this leaf form a dense open of the full translation family. Indeed the actual point-object Hilbert map is injective, its parameter fiber has dimension two, and a principal polarization has one effective divisor in each of its algebraic-equivalence classes. Translation identifies that complete parameter surface with the dual abelian surface, or with a torsor under it. The polarization isomorphism and uniqueness of the theta divisor are recorded in [Dolgachev–Lehavi, §§2.1–2.2, p. 3](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/lehavi08.pdf).

The quotient value of an ordinary \(D_x\) gives a dominant rational map \(g:X\dashrightarrow B\). Resolve it by

\[
\pi_X:W_X\longrightarrow X,\qquad f_X:W_X\longrightarrow B,
\qquad K_{W_X}=R_X\ge0.
\tag{Q8}
\]

Its general fiber \(G_b\) is birational to the abelian theta-parameter surface \(T_b\) of \(A_b\). To retain connectedness, \(k(B)\) is algebraically closed in \(k(Y)\), and \(k(Y)\) is algebraically closed in \(k(\mathcal Z)\), by their geometrically integral generic fibers. Hence \(k(B)\) is algebraically closed in the intermediate field \(k(X)\) as well. The smooth general resolved source fiber is therefore connected. The injective ordinary Hilbert map identifies a dense open of it with a dense open of one theta-parameter surface. The birational parameter map extends to a birational morphism

\[
\nu_b:G_b\longrightarrow T_b.
\tag{Q9}
\]

One may obtain (Q9) by the minimal-model theory of smooth surfaces; alternatively the rational map to the abelian surface extends by [Milne, *Abelian Varieties*, Theorem 3.1, p. 4](https://www.jmilne.org/math/xnotes/AVs.pdf). The exceptional curves are rational blowup curves.

All of these generic-fiber statements may be made after a finite extension of the function field of \(B\) to choose an origin and label components. Their spreads are used below only through their images in the original resolutions. No uniform base-change degree is required.

## A positive-genus parameter curve cannot disappear in \(X\)

On the smooth surface \(G_b\), adjunction and (Q8) give

\[
K_{G_b}=R_X|_{G_b}.
\tag{Q10}
\]

Since \(G_b\) is birational to an abelian surface, \(h^0(G_b,K_{G_b})=1\). Its effective canonical divisor is exactly the exceptional canonical divisor of the birational morphism (Q9). In particular its reduced support consists of rational curves.

Consequently, if a horizontal prime divisor \(Z_X\subset W_X\) has a positive-genus component in its intersection with a general \(G_b\), then \(\pi_X\) cannot contract \(Z_X\). Otherwise \(Z_X\) would be a component of \(R_X\), and that positive-genus component would occur in (Q10), a contradiction.

This is a statement about positive-genus curves. Rational curves in \(G_b\), and divisors swept out by such curves, can still be exceptional for \(\pi_X\). That distinction is why the argument below does not prove that \(g\) extends on the original source.

## The theta incidence retains an exceptional leaf curve

Fix a general geometric fiber, suppress \(b\), and let \(\mathcal U\subset A\times T\) be its universal theta divisor. For a point \(a\in A\), the parameter locus

\[
T_a=\{t\in T:a\in\Theta_t\}
\tag{Q11}
\]

is a translate of the smooth genus-two theta curve in \(T\). In particular it is irreducible and has positive genus.

Let \(R\subset F\) be any curve contracted by \(\mu:F\to A\), with \(\mu(R)=a\), and let \(T_a'\subset G\) be the strict transform of \(T_a\) under \(\nu:G\to T\). The closure in \(F\times G\) of the ordinary theta incidence contains

\[
\boxed{R\times T_a'.}
\tag{Q12}
\]

Here is the divisor argument retaining the entire \(R\). Pull back the Cartier divisor \(\mathcal U\) under \(\mu\times\nu\). An exceptional divisor of that product has the form \(E_F\times G\) or \(F\times E_G\). Its image is respectively \(\{a'\}\times T\) or \(A\times\{t'\}\), and neither image is contained in \(\mathcal U\): a point is not contained in every theta translate, and a theta divisor is not all of \(A\). Thus the pullback has no exceptional divisorial component and is the strict transform of \(\mathcal U\). It contains (Q12), since every \(\Theta_t\) with \(t\in T_a\) contains \(a\).

The ordinary incidence agrees with \(\mathcal Z\) on dense opens. Properness of the product resolutions and closedness of \(\mathcal Z\) therefore imply

\[
\pi_X(T_a')\times\pi_Y(R)\subset\mathcal Z
\tag{Q13}
\]

as a set-theoretic inclusion. This is all that will be needed. The curve \(R\) may map onto a curve in \(Y\); it is not assumed contracted to a point by \(\pi_Y\). For every fixed \(y\in\pi_Y(R)\), (Q13) places the entire parameter curve \(\pi_X(T_a')\) in the actual original fiber \(C_y=e^{-1}(y)\).

## Flat evaluation excludes the indeterminacy of \(q\)

Suppose \(q\) is not defined at \(y\in Y\). Let \(\Gamma_q\subset Y\times B\) be the closure of its graph. Its projection to \(Y\) has a positive-dimensional fiber at some such \(y\); otherwise this proper birational projection would be finite and hence an isomorphism, since \(Y\) is normal. A positive-dimensional closed subset of the curve \(\{y\}\times B\) is all of it.

Choose \(W_Y\) above to dominate \(\Gamma_q\). Then

\[
\pi_Y^{-1}(y)\longrightarrow B
\quad\text{is surjective}.
\tag{Q14}
\]

Some irreducible component of \(\pi_Y^{-1}(y)\) dominates \(B\). It lies in an exceptional prime \(E\) of \(\pi_Y\), and \(E\) is horizontal over \(B\). For a general geometric \(b\), a curve component \(R_b\subset E\cap F_b\) contains a point mapping to \(y\). By (Q5) and (Q7), \(R_b\) lies in the effective canonical divisor of \(F_b\), so it is contracted by \(\mu_b\) to a point \(a_b\).

Apply (Q11)–(Q13) to \(R_b\). The curves \(T_{a_b}'\subset G_b\) have genus two. After a finite generic field extension they spread to a horizontal surface in \(W_X\). Its image in \(W_X\) has a positive-genus component on a general \(G_b\); the preceding canonical-divisor argument therefore prevents its contraction by \(\pi_X\). Its image \(Z\subset X\) is a surface.

For every general \(b\), (Q13) and \(y\in\pi_Y(R_b)\) put the corresponding curve of \(Z\) inside \(C_y\). Taking the closure gives

\[
Z\subset C_y.
\tag{Q15}
\]

But the actual morphism \(e\) is flat of relative dimension one. Every \(C_y\) is a curve, so (Q15) is impossible. This proves extension of \(q\) on the original \(Y\).

The connected-fiber quotient remains connected after extension. It injects \(H^1(B,\mathcal O_B)\) into \(H^1(Y,\mathcal O_Y)=0\), so \(B\simeq\mathbf P^1\). A general original fiber now has trivial canonical bundle by adjunction and is birational to \(A_b\); it is therefore itself an abelian surface. This proves (Q2).

Only flatness of the original evaluation supplies the final contradiction. The transposed projection \(p\) can have surface fibers, so exchanging \(X\) and \(Y\) in that last step is not justified.

## The fiber pencil and the null prime are bounded

On a general abelian fiber \(F\), write \(\Theta=D_x\). Hodge index gives

\[
(H|_F\cdot\Theta)^2
\ge (H|_F)^2\Theta^2
=2H^2F.
\tag{Q16}
\]

Since \(H|_F\cdot\Theta=d\), this proves (Q3).

The polarized abelian fiber has Hilbert polynomial

\[
\chi(F,\mathcal O_F(nH))=\frac{H^2F}{2}n^2.
\tag{Q17}
\]

Thus the general fibers belong to finitely many relative Hilbert schemes over the bounded \((Y,H)\)-families. Their Cartier-divisor locus gives bounded line bundles \(\mathcal O_Y(F)\). Connected fibers give

\[
\mathcal O_Y(F)=f^*\mathcal O_{\mathbf P^1}(1),
\qquad h^0(Y,\mathcal O_Y(F))=2.
\tag{Q18}
\]

After finite stratification, the generating two-dimensional section spaces and their bases parameterize the actual morphisms \(f\) in finite-type families. In particular their singular-fiber loci have uniformly bounded finite support. No rational-map resolution of unbounded degree is inserted here.

If a prime \(P\subset Y\) dominates \(\mathbf P^1\), then \(P|_F\) is a nonzero effective divisor on a general \(F\). Ampleness of \(\Theta\) gives \(P[D_x]=(P|_F)\Theta>0\). Therefore a null prime is a component of a fiber. Every full fiber has \(H\)-degree \(H^2F\); all its prime components, with their fiber multiplicities, consequently belong to bounded divisor families and satisfy (Q4).

## Uniqueness bounds every actually extracted whole-fiber part

The next lemma is independent of the abelian geometry.

**Lemma.** Let \(Y\) be smooth, integral and projective, let \(f:Y\to\mathbf P^1\) have connected fibers, let \(H\) be very ample, and let \(A\subset Y\) be a Cohen–Macaulay curve, with the empty curve permitted. Suppose \(S\) is an effective Cartier divisor containing \(A\) and

\[
h^0(Y,I_A(S))=1.
\tag{Q19}
\]

If there is an actual effective decomposition

\[
S=S'+f^*B,\qquad B\ge0,
\tag{Q20}
\]

then

\[
\boxed{\deg B\le HA.}
\tag{Q21}
\]

**Proof.** For each reduced vertical component \(C_i\) of \(A\), let \(\mu_i\) be the generic length of \(\mathcal O_A\) along \(C_i\). Set

\[
B_A=\sum_{b\in\mathbf P^1}
\max_{f(C_i)=b}\{\mu_i\}\,[b],
\tag{Q22}
\]

with coefficient zero when there is no such component. Since \(HC_i\ge1\),

\[
\deg B_A\le\sum_{\text{vertical }i}\mu_i\le HA.
\tag{Q23}
\]

Let \(s'\) be the canonical section of \(\mathcal O_Y(S')\). On every horizontal generic component of \(A\), the canonical section of \(f^*B\) is a unit, so \(s'|_A\) vanishes there. At the generic point of a vertical \(C_i\), the local ring of \(A\) is Artinian of length \(\mu_i\). The pullback of a base parameter at \(f(C_i)\) belongs to its maximal ideal; its \(\mu_i\)-th power is zero. Hence \(f^*s_{B_A}\,s'|_A\) vanishes at every associated generic point of \(A\).

The curve \(A\) is Cohen–Macaulay and has no embedded associated point. An invertible twist of \(\mathcal O_A\) is pure, so the preceding generic vanishing is vanishing on all of \(A\). Thus every section in

\[
H^0\bigl(\mathbf P^1,\mathcal O(B-B_A)\bigr)
\]

multiplied by \(f^*s_{B_A}s'\) gives a section of \(I_A(S)\). Multiplication is injective because \(Y\) is integral and \(s'\ne0\). Therefore

\[
1=h^0(I_A(S))
\ge\max\{0,\deg B-\deg B_A+1\},
\]

which proves (Q21). This retains the generic lengths of every nonreduced component; no reduction of \(A\) is made. \(\square\)

For an actual regular tangent curve, [the local flat-limit calculation](source-excess-fiber.md#the-flat-limit-retains-a-colon-term) gives \(HA\le d\le K\), including its full nilpotent structure. The [purity–simplicity argument](no-common-point-incidence-bound.md#simplicity-makes-the-support-unique) gives (Q19). Thus every actually extracted whole-fiber divisor in (Q20) has degree at most \(K\). The lemma also works when \(A\) has horizontal components.

## Conditional bound for a vertical regular support

**Proposition.** Work in the bounded fibrations (Q2)–(Q18). Let \(S\) be a full effective vertical Cartier support of an actual point sheaf. Assume its tangent system has a regular full section with zero curve \(A\), and retain a uniform nef shift

\[
S+qH\quad\text{nef}.
\tag{Q24}
\]

Then \(H^2S\) is uniformly bounded.

The regular tangent calculation bounds \(A\) before \(S\), and the first part of [the nef-shift theorem](source-active-normalization.md#result) supplies (Q24) from that bounded regular curve and the actual nef dualizing line. Its later ordinary-chain estimate is not being used here.

For each fiber meeting \(S\), write

\[
F_b=\sum_{i=1}^{r}m_iP_i,\qquad
S|_{\text{components over }b}=\sum_{i=1}^{r}n_iP_i,
\qquad
Q_{ij}=HP_iP_j,\quad v_i=H^2P_i.
\tag{Q25}
\]

Allow \(n_i=0\). The fiber intersection lemma, obtained by restricting to a general smooth hyperplane surface, says that \(Q\) is negative semidefinite, its kernel is the positive fiber-multiplicity ray \(\mathbf Rm\), and its off-diagonal entries are nonnegative. The fibers of that surface map are connected: their general members are ample curves on an abelian surface, and Stein factorization gives connectedness everywhere.

The bounded fiber families give only finitely many simultaneous matrices \(Q\), multiplicity vectors \(m\), and degree vectors \(v\). Nefness (Q24) gives

\[
Qn\ge-qv.
\tag{Q26}
\]

Extract an actual full-fiber multiple by setting

\[
k_b=\min_i\left\lfloor\frac{n_i}{m_i}\right\rfloor,
\qquad r_i=n_i-k_bm_i.
\tag{Q27}
\]

Then all \(r_i\ge0\), and some index \(j\) has \(r_j<m_j\). Since \(Qm=0\), (Q26) also holds for \(r\). Remove row and column \(j\), denoting the remaining principal matrix by \(Q'\). It is negative definite. The inverse of \(-Q'\) has nonnegative entries: \(-Q'\) is positive definite with nonpositive off-diagonal entries, and the usual minimum-coordinate argument, or successive elimination, gives this inverse-sign property. Consequently

\[
r_{\ne j}
\le(-Q')^{-1}
\bigl(qv_{\ne j}+Q_{\ne j,j}r_j\bigr).
\tag{Q28}
\]

The right side is uniformly bounded, and \(r_j<m_j\) is bounded as well. For a one-component fiber, this last inequality is the whole argument.

At a smooth reduced fiber, the residual vector is zero. There are uniformly finitely many bad fibers in the bounded morphism family. Thus (Q27) gives an actual decomposition

\[
S=S_0+f^*B
\tag{Q29}
\]

with \(S_0\) an effective bounded divisor. The preceding uniqueness lemma gives \(\deg B\le HA\le K\). Since every fiber has degree at most \(K^2/2\),

\[
H^2S\le H^2S_0+K\cdot(K^2/2).
\tag{Q30}
\]

This proves the proposition, with every coefficient of the original vertical support retained.

## The remaining original-source and support boundary

The actual parameter fibration is established on \(Y\), and it is bounded in the supplied polarization. The source \(X\) has a rational abelian-surface quotient with a general fiber birational to the theta-parameter surface. Its resolution may still have horizontal exceptional divisors swept out by rational curves. The argument excluding the genus-two parameter curves does not exclude those rational exceptional curves.

In particular, an indeterminacy point of \(g:X\dashrightarrow\mathbf P^1\) can have a surface transposed fiber. That is compatible with the allowed dimension jump of \(p\), whereas the argument proving (Q2) contradicted the everywhere one-dimensional fibers of \(e\). A source fibration, an equivalence of every special fiber category, or a theorem controlling all source chambers is not inferred.

The null-prime family bound (Q4) does not itself bound the number of vertical primes in an arbitrary support or their coefficients. The extracted-fiber lemma requires the actual decomposition (Q20) and the regular full-curve uniqueness (Q19). The conditional vertical proposition additionally uses (Q24). It does not replace a divided tangent curve on a smaller support by a regular tangent curve on the original \(S\).

Thus arbitrary horizontal supports and passive full supports without a regular section remain outside the support theorem. No complete higher-rank genus-two point-object bound or unrestricted deformation-finiteness conclusion is claimed.
