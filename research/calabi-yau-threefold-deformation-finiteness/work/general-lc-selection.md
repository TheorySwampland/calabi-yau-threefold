# What canonical surface data retain under a flop

Date: 2026-10-22. Status: a new canonical-ring identity and an exact description of the information it loses. Neither a uniform positive log canonical coefficient after marking nor a sequence of optimized coefficients tending to zero is obtained. The new deductions remain subject to independent review.

The [preceding geometric bound](general-wall-specialization.md) is used provisionally as established: for a fixed polarized seed \((Z,H)\), a marking \(X\dashrightarrow Z\), and \(D=\phi^*H\), an effective member \(T\in|D|\) with \((X,cT)\) log canonical bounds every virtual flop weight by \(\lfloor2/c\rfloor\). The remaining task is to select markings admitting one uniform positive coefficient.

This note investigates whether the canonical models of transformed hyperplane surfaces, stable surface compactification, or generalized-pair threshold bounds make that selection. The principal new result is that the **entire canonical ring of the surface is already constant under these transformations**, while the uncontrolled correction survives in higher cohomology.

## Canonical-ring identity

Let \(Z\) and \(X\) be smooth strict projective Calabi–Yau threefolds, let \(H\) be very ample on \(Z\), and let \(\phi:X\dashrightarrow Z\) be a birational marking. Put \(D=\phi^*H\). Choose corresponding general members

\[
S\in|H|,\qquad T\in|D|,
\]

with \(S\) smooth and \(T\) integral. The surface \(T\) is Cartier, hence Gorenstein, and adjunction gives

\[
\omega_T\simeq\mathcal O_T(D),\qquad
K_S\simeq H|_S.
\]

**Proposition.** There is an isomorphism of graded rings

\[
\boxed{
R(T,\omega_T)\simeq R(S,K_S).
}
\tag{1}
\]

Consequently,

\[
\boxed{
\operatorname{Proj}R(T,\omega_T)\simeq S,
\qquad
\operatorname{vol}(\omega_T)=H^3.
}
\tag{2}
\]

The Proj assertion is about the section ring. It does not assert that the canonical rational map \(T\dashrightarrow S\) extends to a morphism.

**Proof.** Resolve the marking and the complete linear system:

\[
r:W\longrightarrow X,\qquad p:W\longrightarrow Z,
\]

where \(W\) is smooth and

\[
r^*D=p^*H+F,\qquad F\ge0.
\tag{3}
\]

Here \(F\) is the fixed divisor of the pulled-back linear system, so it is \(r\)-exceptional. It is also \(p\)-exceptional, since \(\phi\) is an isomorphism in codimension one.

For general \(S\), the pullback \(U=p^*S\) is smooth by Bertini and equals its strict transform: \(S\) contains none of the finitely many exceptional centres of \(p\). Write

\[
\pi=p|_U:U\longrightarrow S,\qquad
\tau=r|_U:U\longrightarrow T.
\]

Both maps are proper and birational. The divisor \(F_U=F|_U\) is effective and \(\pi\)-exceptional. Indeed, each component of \(F\) maps to a curve or a point on \(Z\), and its intersection with a general \(S\) maps to finitely many points.

Restricting (3) and using adjunction gives

\[
\tau^*\omega_T^{\,m}
\simeq
\pi^*\omega_S^{\,m}\otimes\mathcal O_U(mF_U)
\qquad(m\ge1).
\tag{4}
\]

Because \(S\) is normal and \(mF_U\) is effective and exceptional,

\[
\pi_*\mathcal O_U(mF_U)=\mathcal O_S.
\]

Thus pullback gives an injection

\[
H^0(T,\omega_T^{\,m})
\hookrightarrow
H^0(U,\tau^*\omega_T^{\,m})
\simeq H^0(S,mK_S).
\tag{5}
\]

For the reverse inclusion, every section of \(mK_S\) lifts to \(Z\). The restriction sequence is

\[
0\longrightarrow\mathcal O_Z((m-1)H)
\longrightarrow\mathcal O_Z(mH)
\longrightarrow\mathcal O_S(mK_S)
\longrightarrow0,
\]

and

\[
H^1(Z,(m-1)H)=0
\]

for all \(m\ge1\): use \(H^1(\mathcal O_Z)=0\) for \(m=1\), and Kodaira vanishing for \(m\ge2\).

Transport a lifted section through
\(H^0(Z,mH)\simeq H^0(X,mD)\), then restrict to \(T\). Under (5) this recovers the original section on \(S\), by equality on the common birational open set. Hence (5) is surjective. The maps respect multiplication, proving (1).

Finally \(K_S=H|_S\) is ample and \(K_S^2=H^3\). This proves (2). \(\square\)

If \(s\) is the section defining \(S\) and \(T\), the result can also be expressed as

\[
R(T,\omega_T)
\simeq R(X,D)/(s)
\simeq R(Z,H)/(s)
\simeq R(S,K_S).
\tag{6}
\]

The first isomorphism includes the substantive statement that no extra canonical sections appear on the possibly nonnormal \(T\).

## The correction survives in higher cohomology

Set

\[
G=H^3-D^3,\qquad a=h^1(X,D).
\]

**Corollary.** For every \(m\ge1\),

\[
\boxed{
h^1(T,\omega_T^{\,m})=\binom m2 G+a,
\qquad
\chi(\mathcal O_T)=\chi(\mathcal O_S)-a.
}
\tag{7}
\]

**Proof.** The proof of (1) shows that

\[
H^0(X,mD)\longrightarrow H^0(T,\omega_T^{\,m})
\]

is surjective. The divisor exact sequence therefore makes multiplication by \(s\) injective:

\[
H^1(X,(m-1)D)\hookrightarrow H^1(X,mD).
\]

The established vanishing \(H^2(X,kD)=0\) for \(k>0\), together with \(H^2(X,\mathcal O_X)=0\), then gives

\[
h^1(T,\omega_T^{\,m})
=h^1(X,mD)-h^1(X,(m-1)D).
\]

Substituting the [exact cubic cohomology formula](general-flop-cohomology-bound.md#exact-vanishing-on-a-movable-divisor) yields the first assertion. For the second, (1) fixes the geometric genus, while the [normalization-defect identity](general-wall-specialization.md#normalization-defect) gives \(h^1(\mathcal O_T)=a\). Both surfaces have only constant global functions. \(\square\)

Thus the canonical plurigenera and canonical volume retain none of \(G\) or \(a\), while the higher cohomology explicitly retains both. In particular,

\[
\operatorname{vol}(\omega_T)=H^3
\quad\text{but}\quad
K_T^2=D^3=H^3-G.
\tag{8}
\]

The difference between volume and self-intersection is essential because \(K_T\) need not be nef.

When \(a>0\), \(T\) cannot be a proper flat degeneration of \(S\): proper flat families preserve the structure-sheaf Euler characteristic, whereas (7) makes these characteristics different. Knowing the canonical model of \(T\) therefore does not put \(T\) in the same flat surface family as that canonical model.

The previously constructed [fixed Schoen seed](general-high-degree-flop.md#arbitrarily-high-degree-projective-single-flops) illustrates this information loss with actual geometry. A single sufficiently general fixed \(S\in|H|\) is transverse to every curve in its countable section sequence. Its transforms have the same canonical ring (1), while the conductor dimensions \((q_n^3-q_n)/6\) diverge. Those targets are all isomorphic, and re-marking removes the divergence. This example tests the information supplied by canonical surface data; it is **not** a counterexample involving optimized markings.

## Why stable surface compactification does not select a marking

Every nontrivial transported surface is intrinsically nonminimal in the following precise sense:

\[
\boxed{K_T\text{ nef}\quad\Longrightarrow\quad D\text{ nef}.}
\tag{9}
\]

Indeed, if \(D\) is not nef, there is an integral curve \(C\) with \(DC<0\). Every effective member of \(|D|\) contains \(C\), because an effective Cartier divisor not containing \(C\) has nonnegative intersection with it. Thus \(C\subset T\), and adjunction gives

\[
K_T C=DC<0.
\]

This proves (9). In the present setting a nef \(D\) already makes \(X\simeq Z\), as explained in [the preceding note](general-wall-specialization.md#normality-and-first-order-base-behaviour).

Adding divisors cut out by the same transported section ring does not repair this negativity. A divisor cut out on \(T\) by a member of \(|mD|\) has class \(mK_T\). Any effective positive linear combination of such boundaries replaces \(K_T\) by a positive scalar multiple. It remains negative on \(C\).

The obstruction occurs even for a semi-log-canonical surface. For one ordinary flop of degree two, normalization is

\[
\nu:\operatorname{Bl}_{p_1,p_2}S\longrightarrow T,
\]

with its two exceptional curves identified onto the same double curve. Its canonical ring is that of \(S\). But the canonical morphism of the normalization contracts these curves to the distinct points \(p_1,p_2\). A morphism \(T\to S\) compatible with the canonical rational map would identify those points. Hence the rational map does not descend to a morphism on \(T\).

More generally, in the degree-\(q\) ordinary flop, let
\(\pi:\widetilde T=\operatorname{Bl}_{p_1,\ldots,p_q}S\to S\)
be the normalization model. Its conductor divisor is

\[
B=(q-1)\sum_{i=1}^qE_i,
\]

and

\[
K_{\widetilde T}+B
=\pi^*K_S+q\sum_{i=1}^qE_i,
\qquad
(K_{\widetilde T}+B)E_i=-q.
\tag{10}
\]

Any auxiliary divisor \(A_{\mathrm{aux}}\) making
\(K_{\widetilde T}+B+A_{\mathrm{aux}}\) nef must therefore satisfy

\[
A_{\mathrm{aux}}E_i\ge q
\qquad(1\le i\le q).
\tag{11}
\]

Every divisor pulled back from the bounded canonical surface \(S\) has degree zero on the \(E_i\). Thus a stable-pair construction that retains the conductor needs additional positive degree on its exceptional branches. The canonical model and all its pluricanonical embeddings supply no such degree.

The issue is therefore not an omitted application of compactness to a family of stable surfaces. The transformed surfaces are not stable models, their Euler characteristics can differ from that of their canonical model, and the extra polarization needed to stabilize the conductor is precisely additional uncontrolled geometry.

## The generalized-pair formulation retains the same base divisor

The common resolution (3) also identifies the obstruction to transferring a threshold from the seed by treating \(H\) as a nef b-divisor. Let \(\mathbf M\) be the nef Cartier b-divisor represented on \(W\) by \(p^*H\). Its trace on \(X\) is \(D\).

The generalized discrepancy definition gives, for a divisorial valuation \(E\),

\[
\boxed{
A_{X,t\mathbf M}(E)
=A_X(E)-t\,\operatorname{ord}_E(F).
}
\tag{12}
\]

Here one may replace \(W\) by a higher common resolution to display \(E\). This follows by writing

\[
K_W+B_W+t\,p^*H=r^*(K_X+tD);
\]

the coefficient of \(B_W\) is \(tF\) minus the ordinary relative canonical divisor. See [Birkar–Zhang, Definition 4.1](https://arxiv.org/pdf/1410.0938) for the generalized discrepancy convention.

Although \(X\) is smooth, the term involving \(F\) can destroy generalized log canonicity. Moreover

\[
r^*(K_X+tD)-p^*(K_Z+tH)=tF,
\tag{13}
\]

so these two generalized pairs are not crepant models of each other. The nef b-divisor formulation retains the exceptional base multiplicities rather than removing them.

The available uniform threshold results require precisely additional positivity on the model being tested.

* [Birkar, *Geometry of polarised varieties*, Theorems 1.7 and 6.4](https://arxiv.org/pdf/2006.11238) gives a positive coefficient for a bounded-volume effective **nef** polarization on an slc Calabi–Yau pair. It applies to \(H\) on \(Z\). Its nef hypothesis is not satisfied by the movable transform \(D\) on \(X\).
* [Birkar, *Boundedness and volume of generalised pairs*, Lemma 3.9](https://arxiv.org/pdf/2103.14935) gives finitely many generalized thresholds without presupposing generalized lc. It requires a very ample divisor \(A_X\) on the same \(X\), a bound on \(A_X^3\), and pseudo-effectivity of \(A_X-D\) in the present application. The fixed seed does not construct such an auxiliary divisor.

ACC alone does not exclude a decreasing sequence of positive thresholds tending to zero. Nor can an absolute complement dominating \(cT\) supply the desired boundary: with \(K_X\equiv0\), an effective boundary containing the big divisor \(cT\) cannot have numerically trivial log canonical class. The trivial complement of \((X,0)\) does not control the transported hyperplane.

## Remaining selection problem

No positive coefficient uniform over all required models has been obtained. No actual sequence of optimized coefficients tending to zero over one fixed or bounded polarized seed has been constructed either.

The new result identifies why the canonical-surface proposal does not by itself make the selection: the entire canonical ring is already the bounded seed-section ring, while the conductor correction survives in higher cohomology and in exceptional directions on which every seed pullback has degree zero. Generalized-pair notation preserves these same exceptional multiplicities.

A successful continuation needs a marking selector or an auxiliary boundary/polarization whose positive degree on those exceptional directions is controlled. Bounding the canonical surface, invoking its stable moduli space, or using a threshold theorem whose nef polarization lives only on the seed does not provide that missing input.
