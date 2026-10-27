# Actual normal defect and exceptional root weight

Date: 2026-10-27. Status: derived structural and numerical result, pending mathematical review. This note uses the regular torus action already obtained in [dlt-k3-link-canonical-place.md](dlt-k3-link-canonical-place.md). It controls divisorial weights invisible to the final boundary polarization. The resulting marked data now feed the proper marked component theorem in [dlt-k3-link-family.md](dlt-k3-link-family.md) and the bounded-central-fiber smoothing argument; the scope is recorded at the end.

## Statement

Let \((V,D_0+D_\infty)\) be a projective canonical plt threefold pair with disjoint \(\mathbb Q\)-Cartier Du Val K3 boundaries, zero differents, and

\[
K_V+D_0+D_\infty\sim0.
\]

Use the common minimal K3 surface \(S\), its boundary resolution maps \(\pi_i:S\to D_i\), and the regular \(\mathbb G_m\)-action from the preceding note. Write \(M_i\) for the actual rank-one reflexive normal sheaf of \(D_i\) in \(V\).

The following conclusions hold.

* Each boundary has an entire invariant open neighborhood isomorphic to the reflexive line bundle

    \[
    U_i=\operatorname{Spec}_{D_i}\bigoplus_{n\ge0}M_i^{[-n]}.
    \tag{1}
    \]

    Locally analytically this is \((\mathbb C^2\times\mathbb A^1)/G\), where \(G\subset\mathrm{SL}_2(\mathbb C)\) gives the Du Val surface and acts on the fiber through the character determined by \(M_i\).
* There is an effective rational divisor \(E\) on \(S\) with

    \[
    [E]=-[\pi_0^*M_0]-[\pi_\infty^*M_\infty]
    \quad\text{in }\operatorname{Pic}(S)\otimes\mathbb Q.
    \tag{2}
    \]

    The notation in (2) means the ordinary \(\mathbb Q\)-Cartier pullback of a Weil divisor representing the reflexive sheaf. It is not the full pullback \((\pi_i^*M_i)^{**}\).
* After choosing the initial split bundle according to the rounded \(\mathbb Q\)-normal at one end, every required exceptional divisorial valuation over a prime curve \(C\subset S\) has boundary-blowup weight at most \(\lceil\operatorname{coeff}_C E\rceil\).
* Zero defect forces \(D_0\simeq D_\infty\), \(M_\infty\simeq M_0^\vee\), and \(V\) to be the standard split \(\mathbb Q\)-projective-line bundle over that common Du Val K3 surface.

In an actual chain with initial ample normal class \(A\), the normal duality across each interface makes these rational defects telescope. If the terminal cap normal has a bounded degree with respect to a bounded polarization on its Du Val boundary, the coefficients of the total defect, including its exceptional-root part, are uniformly bounded. The proof of this last assertion is an explicit ADE intersection-matrix calculation below.

## Boundary neighborhood

We prove (1) for the source boundary \(D=D_0\); reverse the action at the other end. Its generic normal weight is one.

Choose a torus-invariant affine neighborhood \(\operatorname{Spec}R\) of a point of \(D\), using Sumihiro's theorem. A reference for the invariant-affine form is [Oda, *Lectures on Torus Embeddings and Applications*, Section 2](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr58.pdf). The coordinate ring has its weight grading. In the ruled function field, a nonzero homogeneous function of weight \(n\) has boundary order exactly \(n\). Since every element of \(R\) is regular at the generic point of \(D\),

\[
R=\bigoplus_{n\ge0}R_n.
\tag{3}
\]

The boundary is fixed pointwise. Thus its ideal consists precisely of the positive-weight part, and restriction identifies

\[
D\cap\operatorname{Spec}R=\operatorname{Spec}R_0.
\tag{4}
\]

Let \(rD\) be Cartier locally. After shrinking by a degree-zero function, its ideal has a homogeneous generator \(h\) of degree \(r\), with \(\operatorname{div}(h)=rD\). Such a generator is obtained by taking a homogeneous element nonzero in the one-dimensional fiber of the equivariant invertible ideal at the chosen fixed point. Its cokernel is killed locally by a degree-zero function nonvanishing there.

Normalize the cyclic cover

\[
z^r=h,
\qquad \deg z=1.
\tag{5}
\]

This cover is quasi-étale: the order of \(h\) along \(D\) is divisible by \(r\), and it has no other divisorial zero or pole on the chart. The pullback boundary \(D'\) is reduced, Cartier, and normal; the pulled-back pair is plt. The grading on the normalized ring \(R'\) is nonnegative. The action on \(D'\) is trivial because \(D'\to D\) is finite and the acting group is connected.

Every positive-degree element of \(R'\) therefore vanishes on \(D'=(z=0)\), so is divisible by \(z\). Dividing repeatedly proves

\[
R'=R'_0[z].
\tag{6}
\]

There are no relations between different powers of \(z\), by the grading and integrality. Adjunction and the zero different make \(D'\to D\) quasi-étale. Passing to the local Du Val cover gives the quotient description in the statement. The finite group acts diagonally on (6), and its fiber character is the normal module. The surface quotient description and ADE resolution are recalled in [Reid, *The Du Val singularities*](https://mreid.warwick.ac.uk/surf/more/DuVal.pdf).

The degree-\(n\) eigensheaf is reflexive on \(D\): it is a character summand of the finite pushforward from the normal Cohen–Macaulay surface \(D'\). On the smooth part of \(D\) it is \(M^{-n}\), so it is \(M^{[-n]}\) everywhere. This proves the affine version of (1).

These charts glue to the entire reflexive line bundle. An invariant open subset of a nonnegatively graded affine chart that contains a point of its zero section contains the whole fiber over that point: otherwise its invariant closed complement would contain an orbit and hence its limit in the zero section. Thus overlaps of the charts are saturated over their boundary overlaps. This supplies an invariant open immersion of (1) into \(V\), not merely a formal neighborhood.

This argument uses \(\mathbb Q\)-Cartierness of the boundary essentially. A positive graded algebra with a non-\(\mathbb Q\)-Cartier zero section need not be determined by its degree-one reflexive hull.

## Valuation interval

Choose Weil divisors \(N_i\) representing \(M_i\), and let

\[
q_i=\pi_i^*N_i
\]

be their \(\mathbb Q\)-Cartier pullbacks. Choose rational fiber coordinates \(u_i\) relative to the rational normal frames with divisors \(N_i\). Their weights are opposite, so

\[
u_0u_\infty=f,
\qquad f\in\mathbb C(S)^*.
\tag{7}
\]

For a prime curve \(C\subset S\), consider the divisorial monomial valuation on \(\mathbb C(S)(u_0)\) normalized by

\[
\nu|_{\mathbb C(S)}=\operatorname{ord}_C,
\qquad \nu(u_0)=a\in\mathbb Q.
\]

One may multiply all values by a common denominator to obtain its integral valuation group. The end-cell description gives the exact criteria

\[
\begin{aligned}
\nu\text{ has center in }U_0&\iff a+q_{0,C}\ge0,\\
\nu\text{ has center in }D_0&\iff a+q_{0,C}>0,\\
\nu\text{ has center in }U_\infty&\iff\operatorname{ord}_C(f)-a+q_{\infty,C}\ge0,\\
\nu\text{ has center in }D_\infty&\iff\operatorname{ord}_C(f)-a+q_{\infty,C}>0.
\end{aligned}
\tag{8}
\]

For example, where a local normal frame has divisor \(dC\), the regular fiber coordinate is \(c^du_0\); its valuation is \(a+d\). The general case follows by a Cartier multiple: the degree-\(r\) generator has valuation \(r(a+q_{0,C})\), and every other homogeneous element has nonnegative valuation when this quantity is nonnegative. At equality the degree-\(r\) generator is a unit in the valuation ring, so the center lies off the zero section. This also proves (8) when \(C\) is exceptional over the Du Val surface.

If

\[
\operatorname{ord}_C(f)+q_{\infty,C}>-q_{0,C},
\]

choose a rational number strictly between the two sides. Equation (8) would give two centers, one on each disjoint boundary, for the same valuation of the common function field. Separatedness forbids this. Therefore

\[
E:=-q_0-q_\infty-\operatorname{div}(f)\ge0.
\tag{9}
\]

This proves (2) with actual divisors and records the principal term needed for matching choices of frames.

For a vertical prime divisor of \(V\), its valuation cannot have center on either boundary. The canonical-place classification in the preceding note says that its restriction to the base is \(\operatorname{ord}_C\) and its fiber weight is an integer. Hence every such prime divisor satisfies

\[
\operatorname{ord}_C(f)+q_{\infty,C}
\ \le a\le\ -q_{0,C}.
\tag{10}
\]

The interval has length \(E_C\). Some allowed valuations may be contracted; (10) is an upper bound on possible divisorial data, not an assertion that every lattice point occurs.

## Choice of ruled model

Take the initial split bundle to have source normal divisor

\[
L=\lfloor q_0\rfloor.
\]

For the valuation in (10), its weight in the local source-normal coordinate of this bundle is

\[
a+\lfloor q_{0,C}\rfloor\le0.
\]

Consequently no new prime divisor of \(V\) has center in this source boundary. If it is exceptional over the bundle, its center is in the other boundary and its positive blowup weight is

\[
b=-a-\lfloor q_{0,C}\rfloor
\le E_C+\{q_{0,C}\}<E_C+1.
\]

Since \(b\) is integral,

\[
1\le b\le\lceil E_C\rceil.
\tag{11}
\]

This is a reduction of the actual canonical divisorial data. Arbitrarily large weights introduced by starting from an unrelated bundle are not invariants of the target. An exceptional root with \(E_C=0\) carries no required boundary-blowup weight in the chosen model. The original vertical divisor over such a root can still be contracted, as happens when the base K3 surface is replaced by its Du Val contraction.

## Zero defect

Assume \(E=0\). We first show that the two boundary resolutions contract the same prime curves.

Suppose \(C\subset S\) is contracted by \(\pi_\infty\) and not by \(\pi_0\). Then \(q_{0,C}\) is integral. Use the endpoint valuation

\[
a=-q_{0,C}=\operatorname{ord}_C(f)+q_{\infty,C}.
\]

By (8) it has a center in both punctured end cells. In \(U_0\setminus D_0\), its center is the generic point of the vertical divisor over the image curve \(\pi_0(C)\), hence has dimension two. In \(U_\infty\setminus D_\infty\), it lies over the point \(\pi_\infty(C)\); that fiber has dimension one. These cannot be the same center on the separated variety \(V\). The reverse case is identical.

Thus \(D_0\) and \(D_\infty\) are the same contraction of their common minimal K3 surface, so are isomorphic. Pushing (9) down to that surface gives

\[
N_0+N_\infty+\operatorname{div}(f)=0,
\qquad M_\infty\simeq M_0^\vee.
\]

The two reflexive line bundles (1) now glue by inversion on their punctured parts to the standard split \(\mathbb Q\)-projective-line bundle. Locally this is \((D'\times\mathbb P^1)/\mu_r\), so it is proper over the common boundary. The transition agrees with the inclusions into \(V\) on the generic ruling, hence everywhere on the punctured overlap by separatedness. Their union is therefore a proper open subvariety of the integral variety \(V\), and equals \(V\).

This classifies the component. For the actual degenerations in this route, [dlt-k3-zero-link-contraction.md](dlt-k3-zero-link-contraction.md) removes zero-defect blocks while preserving the punctured family. The central-family argument does not require a separate identification of each inserted component's nearby-cycle contribution.

## Chain matching

For an actual chain, identify all minimal boundary resolutions with \(S\). Let \(A\) be the ample class supplied by the distinguished initial cap. Write \(P_j\) for the positive \(\mathbb Q\)-normal class transported across the \(j\)-th interface. The actual normal duality proved in [dlt-k3-chain-reflexive-cap.md](dlt-k3-chain-reflexive-cap.md) gives

\[
P_0=A,
\qquad
P_j=P_{j-1}+[E_j],
\qquad
P=P_k=A+[E_{\mathrm{tot}}],
\quad E_{\mathrm{tot}}=\sum_jE_j\ge0.
\tag{12}
\]

These identities use \(\mathbb Q\)-Cartier pullbacks. Such pullback commutes with reflexive duality, so no exceptional correction is lost at an interface. The principal terms in (9) can be absorbed successively into the rational frames.

Each Du Val configuration on a projective K3 surface has rank at most nineteen. The ADE Cartan determinants are \(r+1\) for \(A_r\), four for \(D_r\), and three, two, one for \(E_6,E_7,E_8\). Thus all coefficients of every \(E_j\) belong to

\[
\frac1\Lambda\mathbb Z,
\qquad \Lambda=\operatorname{lcm}(1,2,\ldots,20).
\tag{13}
\]

Only exceptional pullback coefficients need denominators; the other coefficients and the principal terms are integral. The uniform denominator in (13) is deliberately coarse.

## Exceptional coefficient bound

Let \(\pi:S\to D\) resolve the final Du Val boundary. Suppose \(P\) in (12) is the \(\mathbb Q\)-pullback of its normal, and let \(H=\pi^*H_D\), where \(H_D\) is an ample integral Cartier divisor. Assume the available final-cap degree bound is

\[
0<H\cdot P\le B.
\tag{14}
\]

The conclusion below is conditional only on this explicit degree input; the cap boundedness argument is separate. The divisor \(H\) is nef and big, \(H^2\ge2\), and its null curves are precisely the exceptional ADE curves \(R_1,\ldots,R_s\), with \(s\le19\).

Decompose

\[
E_{\mathrm{tot}}=E_{\mathrm{out}}+\sum_{i=1}^s e_iR_i,
\qquad R_i\not\subset\operatorname{Supp}E_{\mathrm{out}}.
\]

Since \(P\cdot R_i=0\), (12) gives the linear system

\[
C_{\mathrm{ADE}}\,e=b,
\qquad
b_i=A\cdot R_i+E_{\mathrm{out}}\cdot R_i,
\qquad
C_{\mathrm{ADE}}=(-R_i\cdot R_j)_{ij}.
\tag{15}
\]

All entries of \(b\) are nonnegative. They are uniformly bounded using the negative definite form on \(H^\perp\).

Because \(A^2>0\) and \(H\cdot A\le B\), the Hodge index theorem yields

\[
(A\cdot R_i)^2
\le2\left(\frac{(H\cdot A)^2}{H^2}-A^2\right)
\le B^2.
\tag{16}
\]

For any prime curve \(C\) outside the null locus, \(d=H\cdot C\ge1\) and \(C^2\ge-2\). Hence

\[
0\le C\cdot R_i
\le\sqrt{d^2+4}
\le3d.
\tag{17}
\]

Summing (17) with the rational multiplicities of \(E_{\mathrm{out}}\), and using \(H\cdot E_{\mathrm{out}}\le B\), gives

\[
0\le b_i\le4B.
\]

Every inverse ADE Cartan matrix has nonnegative entries. There are only finitely many ADE configurations of total rank at most nineteen. Set

\[
c_{\mathrm{ADE}}
=\max_C\max_i\sum_j(C^{-1})_{ij},
\]

where the maximum ranges over those nonempty configurations. Then (15) proves

\[
0\le e_i\le4c_{\mathrm{ADE}}B.
\tag{18}
\]

Thus the zero \(H\)-degree of \(R_i\) does not leave its coefficient free: the actual final-normal pullback condition supplies the missing equations. In particular, a pure exceptional defect orthogonal to every exceptional curve must vanish by negative definiteness.

The sum of the nonexceptional coefficients is at most \(B\), because every such prime curve has integral \(H\)-degree at least one. Consequently

\[
\sum_C\operatorname{coeff}_C E_{\mathrm{tot}}
\le B+76c_{\mathrm{ADE}}B.
\tag{19}
\]

Together, (11), (13), and (19) bound the number of nonzero defects, their supports, and all required canonical boundary-blowup weights. This is a divisorial statement.

## Intermediate exceptional curve

Let \(R\) be contracted by an intermediate boundary resolution. Its corresponding positive normal class \(P_j\) is a \(\mathbb Q\)-pullback, so \(P_j\cdot R=0\). By (12),

\[
0=A\cdot R+\left(\sum_{i\le j}E_i\right)\cdot R.
\]

Since \(A\) is ample, \(A\cdot R>0\). If \(R\) were absent from the effective prefix defect, all the other prime curves would intersect it nonnegatively, a contradiction. Therefore

\[
R\subset\operatorname{Supp}\sum_{i\le j}E_i
\subset\operatorname{Supp}E_{\mathrm{tot}}.
\tag{20}
\]

No intermediate ADE curve can appear outside the same bounded defect support. In particular, roots contracted at some intermediate stage but not at the final stage have positive \(H\)-degree bounded using (13)–(14).

## Ample polarization on the resolution

If \(H^2\) is bounded above as well, the nef polarization can be replaced by a uniformly bounded ample one on \(S\). This is useful when passing from the numerical bound to a finite-type family of curve data.

Choose an integral effective exceptional cycle \(Z=\sum z_iR_i\) with

\[
Z\cdot R_i<0\quad\text{for every }i.
\]

For example, clear denominators in \(C_{\mathrm{ADE}}^{-1}\mathbf1\). Its coefficients and \(-Z^2\) are bounded over the finite list of configurations. For a nonexceptional prime curve, (17) gives

\[
Z\cdot C\le3\left(\sum z_i\right)H\cdot C.
\]

Choose one uniform integer \(k\) large enough that \(H'=kH-Z\) has positive square and intersects every prime curve positively. It is ample by the surface Nakai–Moishezon criterion. Its square is bounded when \(H^2\) is bounded, and

\[
H'\cdot P=kH\cdot P\le kB,
\qquad
H'\cdot E_{\mathrm{tot}}
=kH\cdot E_{\mathrm{tot}}+Z\cdot A
\le\left(k+\sum z_i\right)B.
\tag{21}
\]

This obtains a genuine ample degree budget without assuming that the original pulled-back polarization saw exceptional curves. Bounded rational multiplicities and bounded ample degree then parameterize the divisorial data by finitely many relative Hilbert schemes, as in the smooth-chain argument.

## Scope

The source of the bound is the actual pair of boundary neighborhoods, followed by the final-normal orthogonality equations. An arbitrary effective defect on an auxiliary blown-up model would not suffice.

The construction bounds the divisorial data needed for canonical internal links and identifies the zero-defect components. The cap-degree input and bounded square needed above are supplied by [dlt-k3-cap-degree.md](dlt-k3-cap-degree.md). The finite grid of [dlt-k3-link-polyhedral-grid.md](dlt-k3-link-polyhedral-grid.md) and its promotion in [dlt-k3-link-family.md](dlt-k3-link-family.md) then place the actual links in finitely many proper families with marked boundaries and bounded boundary data.

These are proper marked component families; projective boundedness of individual internal links is not asserted. After zero-block contraction, [dlt-k3-central-smoothing-bridge.md](dlt-k3-central-smoothing-bridge.md) gives bounded shortened projective central fibers and all their projective smoothings for the distinguished initial integral ample-cap route, under its prior actual-geometric inputs. This uses polarization extension from the central fiber, without identifying nearby cycles with component cohomology. No universal degeneration-reduction claim is made.
