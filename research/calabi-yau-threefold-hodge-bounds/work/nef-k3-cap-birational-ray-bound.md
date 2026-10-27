# Birational ray bound for a nef isotropic K3 cap

Date: 2026-10-27. Status: complete qualitative generator bounds in Picard rank at most three, and for the additional target classes stated below. The arbitrary-rank case is reduced to a specific vertical curve contraction. An actual family shows why the non-Q-Gorenstein exception cannot simply be removed. New deductions await separate mathematical review.

## Result

Let \(W\) be an actual smooth rationally connected endpoint cap, and suppose that

\[
L=-K_W,\qquad S\in|L|\text{ is a smooth K3 surface},
\qquad L|_S=mF,
\tag{1}
\]

where \(m>0\) and \(F\) is primitive, nef, and isotropic. As established in [the nef isotropic cap theorem](nef-isotropic-k3-cap-bound.md), \(L\) is globally generated, \(L^3=0\), and \(\nu(L)=2\). Let \(R\) be an extremal nef ray with positive \(L^2\)-degree.

There is an absolute constant \(C_3\) such that, whenever \(\rho(W)\le3\), the ray \(R\) has an integral globally generated representative \(P\) satisfying

\[
\boxed{0<L^2P\le C_3.}
\tag{2}
\]

The curve and surface target cases are covered by [the joint trace note](nef-k3-cap-joint-trace-bound.md). This note proves the missing birational case, including non-Q-Gorenstein targets. Consequently the joint trace criterion gives a qualitative uniform Hodge bound for the complete smooth K3-path branch in which both actual nef isotropic endpoint caps have Picard number at most three. Arbitrarily many smooth internal links are allowed. This is a bound for that degeneration branch, not a solution of the unrestricted Calabi–Yau threefold problem.

For arbitrary \(\rho(W)\), the same birational generator conclusion holds in each of the following additional cases:

* Some exceptional prime of the ray contraction dominates the anticanonical surface base.
* The target is a normal projective cone over a smooth surface embedded by a very ample, projectively normal line bundle.
* A sequence of the smooth elliptic-fibre blowdowns described below reduces the contraction to Picard rank three before the first exceptional \((-2,-2)\) curve blowdown.

The remaining birational case has no exceptional prime dominating the anticanonical base. Its first departure from the smooth nef isotropic cap class is the blowup inverse of a smooth rational curve with normal bundle \(\mathcal O(-2)\oplus\mathcal O(-2)\), at Picard rank at least four. The present argument does not bound the corresponding generated ray in that remaining case.

## Actual contraction

The [bounded generator reduction](nef-k3-cap-joint-trace-bound.md) applies to a real generator \(D\) of \(R\), because

\[
(D-K_W)^3=(D+L)^3\ge3L^2D>0.
\tag{3}
\]

The real base point free theorem and extremality make \(R\) rational and semiample. Its connected contraction

\[
f:W\longrightarrow Y
\tag{4}
\]

has normal projective target and \(\rho(Y)=1\). Hereafter assume that \(f\) is birational. A sufficiently divisible integral representative of \(R\) is the pullback of an ample line bundle on \(Y\); the issue is to choose a generated representative with uniformly bounded \(L^2\)-degree.

Write

\[
g:W\longrightarrow Z,\qquad L=g^*M,
\tag{5}
\]

for the complete anticanonical morphism. Its base \(Z\) is a normal surface of minimal degree, \(M\) is its hyperplane line bundle, and \(g\) has connected fibres. A general fibre is a smooth curve of genus one. These are actual morphism statements proved in [the joint trace note](nef-k3-cap-joint-trace-bound.md).

Call an \(f\)-exceptional prime \(E\) horizontal if it dominates \(Z\), and vertical otherwise. Since \(M\) is ample,

\[
E\text{ is horizontal}\iff L^2E>0,
\qquad E\text{ is vertical}\iff L^2E=0.
\tag{6}
\]

Choose a smooth general \(B\in|2L|\), containing no exceptional prime, and put \(\Delta_Y=\frac12f_*B\). Choose canonical divisors compatibly. The principal relation \(2K_W+B\sim0\) pushes forward to a principal Weil divisor on \(Y\). In particular \(K_Y+\Delta_Y\) is Q-Cartier even when \(K_Y\) is not. Pulling back that principal relation gives

\[
K_W+\tfrac12B=f^*(K_Y+\Delta_Y).
\tag{7}
\]

Thus \((Y,\Delta_Y)\) is a \(\frac12\)-lc log Calabi–Yau pair with every boundary coefficient equal to \(\frac12\). This fact alone does not bound \(Y\) or a polarization on it.

### Small contraction

The birational contraction \(f\) cannot be small.

Indeed, suppose some contracted curve has positive \(L\)-degree. The contracted face contains a global \(K_W\)-negative extremal ray. Its Mori contraction factors \(f\). From a smooth threefold, a birational \(K\)-negative extremal contraction is divisorial; see [Mori, *Threefolds whose canonical bundles are not numerically effective*](https://annals.math.princeton.edu/1982/116-1/p04). This would supply an exceptional divisor for \(f\), contrary to smallness.

Therefore \(L\) has degree zero on every \(f\)-contracted curve. The generated map \(g\) is constant on every connected \(f\)-fibre, so it descends to a morphism \(\bar g:Y\to Z\). One can see this directly from the graph: its projection to normal \(Y\) is proper, quasi-finite, and birational. Hence

\[
L=f^*L_Y,\qquad L_Y=\bar g^*M\in\operatorname{Pic}(Y).
\tag{8}
\]

If \(f\) is small, extension across codimension two gives \(K_Y=-L_Y\) as a Cartier divisor. The nonzero nef class \(L_Y\) is ample because \(\rho(Y)=1\). Its pullback has positive cube, contradicting \(L^3=0\).

The same descent argument will also be used when a relative \(K\)-MMP is nef over \(Y\): global nefness of \(L\), together with relative nefness of \(K_W\), forces precisely (8), again contradicting \(\nu(L)=2\).

## Horizontal exception

There is an exact criterion for the big-boundary boundedness theorem in this setting:

\[
\boxed{\Delta_Y\text{ is big as a Q-Weil divisor}
\iff\text{some }f\text{-exceptional prime is horizontal}.}
\tag{9}
\]

Here bigness is used in the sense of [Hacon–Xu, *Boundedness of log Calabi–Yau pairs of Fano type*, Definition 2.3](https://arxiv.org/html/1410.8187): on a resolution, add the reduced exceptional divisor to the strict transform. This definition does not require the boundary itself to be Q-Cartier.

If an exceptional prime \(E\) is horizontal, its restriction to the generic genus-one fibre of \(g\) has positive degree. Hence \(E\) is big over \(Z\), and \(kE+nL\) is big for suitable positive \(k\) and all sufficiently large \(n\). For example, a multiple of \(E\) supplies a generically finite linear system on the generic fibre, and twisting by a sufficiently large pullback from \(Z\) clears its poles. Dividing by \(n\), and adding effective multiples of \(E\) when necessary, shows that \(L+\varepsilon E\) is big for every \(\varepsilon>0\). Therefore

\[
\tfrac12 B+\sum_{E_i\subset\operatorname{Exc}(f)}E_i
\tag{10}
\]

is big. This proves the forward boundedness input in (9).

Conversely, suppose that every exceptional prime is vertical. The strict transform of \(\Delta_Y\), and every exceptional divisor added on any higher resolution, is vertical for the induced map to \(Z\). For the new exceptional divisors this follows because their centres on \(W\) have dimension at most one. Their sum has degree zero on a very general proper genus-one fibre. Such a divisor cannot be big: a decomposition into an ample Q-divisor and an effective Q-divisor would have strictly positive degree on that fibre.

One can also compute the Iitaka dimension directly. A section of a reflexive power of \(\mathcal O_Y(f_*S)\) is a rational function whose poles on \(W\) are supported on the strict transform of \(f_*S\) and on exceptional divisors. All those poles are vertical. Its restriction to the generic proper genus-one fibre is regular, hence constant. The resulting section maps have dimension at most two. The original anticanonical sections supply the opposite inequality, so

\[
\kappa(Y,f_*S)=2
\quad\text{when every exceptional prime is vertical}.
\tag{11}
\]

If (9) holds, [Hacon–Xu, Theorem 1.3](https://arxiv.org/html/1410.8187) bounds the pairs \((Y,\Delta_Y)\): they are klt log Calabi–Yau pairs with big boundary and coefficients in the fixed set \(\{\frac12\}\). Thus there is a uniformly bounded very ample divisor \(A_Y\) on \(Y\).

Apply [Han–Jiang, *Birational boundedness of rationally connected log Calabi–Yau pairs with fixed index*, Theorem 3.1 and the boundedness definition in Section 2.5](https://arxiv.org/html/2204.04946#S3.SS1) to

\[
(W,\tfrac12B)\longrightarrow(Y,A_Y).
\tag{12}
\]

This is a base-polarized Fano-type log Calabi–Yau fibration: the discrepancy bound is \(\frac12\), \(-K_W\) is big over the birational target, and \(A_Y-0\) is ample. The theorem bounds the actual morphism together with the base polarization. After stratifying the smooth source families, intersections with the relative canonical class give a uniform bound on

\[
L^2f^*A_Y.
\tag{13}
\]

Since \(A_Y\) is very ample, \(f^*A_Y\) is the required integral generated representative of the original ray. This argument applies in every Picard rank, and nowhere assumes \(K_Y\) Q-Cartier.

### Vertical Q-Gorenstein contradiction

If all exceptional primes are vertical, the target cannot be Q-Gorenstein. Otherwise \(S_Y=f_*S\sim-K_Y\) is a nonzero effective Q-Cartier divisor. Picard number one makes it ample. But

\[
f^*S_Y=S+\sum_i a_iE_i
\quad\Longrightarrow\quad
L^2f^*S_Y=L^3+\sum_i a_iL^2E_i=0.
\tag{14}
\]

This contradicts the positive \(L^2\)-degree of the ray \(f^*\operatorname{Amp}(Y)\). No sign assertion about the coefficients \(a_i\) is needed.

## First departure from the cap class

Assume from now on that every exceptional prime of \(f\) is vertical. Run a \(K\)-MMP over the fixed target \(Y\), for as long as the current model is a smooth rationally connected threefold with generated nef anticanonical divisor of numerical dimension two.

Every step during this part is a divisorial contraction. A contraction of a divisor to a point is impossible in the all-vertical situation: the smooth threefold classification makes \(-K\) ample on that exceptional surface, so its \((-K)^2\)-degree is positive. For the precise list, see [Bauer–Peternell, *Nef reduction and anticanonical bundles*, Proposition 6.7](https://arxiv.org/pdf/math/0310484#page=33).

A remaining step is the blowdown

\[
\pi:W_i\longrightarrow W_{i+1}
\tag{15}
\]

of the exceptional divisor over a smooth curve \(C\) in the smooth threefold \(W_{i+1}\). Write \(L_i=-K_{W_i}\), \(L_{i+1}=-K_{W_{i+1}}\), and \(E\) for the exceptional divisor. Then

\[
L_i=\pi^*L_{i+1}-E.
\tag{16}
\]

A general anticanonical K3 surface on \(W_i\) maps isomorphically to a smooth anticanonical K3 surface on \(W_{i+1}\) containing \(C\). To check the isomorphism, \(L_i\) has degree one on the fibres of \(E\to C\); its global generation makes a general section nonzero as a rank-two vector at every point of \(C\). Thus it contains no exceptional fibre. Use this common K3 surface to write

\[
N_i=m_iF,
\qquad N_{i+1}=m_iF+C,
\qquad C^2=2g(C)-2.
\tag{17}
\]

Choosing the K3 surface generally here is only a device for the contraction calculation; the quantity ultimately bounded is the intrinsic intersection \(L^2P\) on the original cap.

Suppose first that \(L_{i+1}\) is nef and not big. Then

\[
0=N_{i+1}^2=2m_i(F\cdot C)+2g(C)-2.
\tag{18}
\]

If \(g(C)=0\), this gives \(m_i(F\cdot C)=1\), but then \(N_{i+1}\cdot C=-1\), contrary to nefness. Hence \(C\) is elliptic, \(F\cdot C=0\), and \(C\sim F\). The last assertion uses irreducibility: a member of \(|dF|\) is a sum of fibres, so an irreducible member has \(d=1\). Therefore

\[
N_{i+1}=(m_i+1)F.
\tag{19}
\]

The normal sequence for \(C\subset S\subset W_{i+1}\) is an extension of \(\mathcal O_C\) by \(\mathcal O_C\). On \(E=\mathbb P_C(N_{C/W_{i+1}}^*)\), equation (16) identifies \(L_i|_E\) with the tautological line bundle. Its global generation makes the degree-zero rank-two bundle \(N_{C/W_{i+1}}^*\) globally generated, hence trivial. Thus

\[
N_{C/W_{i+1}}\simeq\mathcal O_C^{\oplus2},
\qquad E\simeq C\times\mathbb P^1.
\tag{20}
\]

Rational connectedness is preserved birationally. The restriction sequence from the smooth anticanonical K3 surface, together with (19) and \(H^1(W_{i+1},\mathcal O)=0\), makes \(L_{i+1}\) globally generated. This step stays inside the cap class and increases its normal multiplicity by one.

If \(L_{i+1}\) is nef and big, then \(N_{i+1}^2>0\), which forces \(F\cdot C>0\): the orthogonal complement of an isotropic nef class is negative semidefinite modulo that class. But

\[
L_i^2E=m_i(F\cdot C),
\tag{21}
\]

so this would again be a horizontal exceptional prime.

The exact exceptions to nefness after a smooth threefold curve blowdown are given by [Demailly–Peternell–Schneider, *Kähler manifolds with numerically effective Ricci class*, Proposition 3.3 and Theorem 3.8](https://www.numdam.org/item/CM_1993__89_2_217_0.pdf#page=17). The centre is rational and its normal bundle is one of

\[
\mathcal O(-1)\oplus\mathcal O(-2),
\qquad \mathcal O(-2)\oplus\mathcal O(-2).
\tag{22}
\]

Adjunction gives \(L_{i+1}\cdot C=-1\) in the first case and \(-2\) in the second. Combining this with (17) gives respectively

\[
m_i(F\cdot C)=1,
\qquad m_i(F\cdot C)=0.
\tag{23}
\]

Thus the first case is horizontal, and the only possible all-vertical first departure is

\[
\boxed{C\simeq\mathbb P^1,
\qquad N_{C/W_{i+1}}\simeq\mathcal O(-2)^{\oplus2}.}
\tag{24}
\]

In this case, using the first factor of \(E\simeq\mathbb P^1\times\mathbb P^1\) for the centre and the second for the blowup fibre,

\[
E|_E=\mathcal O_E(-2,-1),
\qquad L_i|_E=\mathcal O_E(0,1).
\tag{25}
\]

In particular the anticanonical morphism maps \(E\) onto a line. If the anticanonical image is a Veronese plane, there is no such first departure on that model, because that embedded surface contains no line.

The all-vertical property persists through every preceding elliptic-fibre blowdown. On the common K3, strict transforms of exceptional divisors differ by multiples of \(F\), so their intersections with \(F\) are unchanged. The corresponding ray divisor descends, and

\[
L_i^2P_i=m_i(F\cdot P_i|_S),
\qquad
L_i^2P_i=\frac{m_i}{m_{i+1}}L_{i+1}^2P_{i+1}.
\tag{26}
\]

The sequence cannot terminate with relative \(K\)-nefness while remaining in the cap class, by the descent contradiction following (8). Its length is finite by Picard-rank decrease, and also by the uniform cap multiplicity bound since \(m_i\) increases at every step. This proves the claimed exact first-departure reduction.

## Picard rank three

The all-vertical case is impossible when \(\rho(W)=2\). Indeed, the contracted face then has dimension one. If \(L\) vanishes on it, (8) gives the usual contradiction. Otherwise it is a \(K\)-negative extremal ray, and \(f\) is its Mori contraction. A birational Mori contraction from a smooth threefold has Q-factorial terminal target, contradicting (14).

Now suppose \(\rho(W)=3\) and every exceptional prime is vertical. The first relative Mori contraction cannot be an elliptic-fibre blowdown: that would produce the impossible rank-two case. By the preceding reduction it must be

\[
\pi:W\longrightarrow W',
\qquad \rho(W')=2,
\qquad N_{C/W'}=\mathcal O_{\mathbb P^1}(-2)^{\oplus2}.
\tag{27}
\]

Factor \(f=h\circ\pi\), where \(h:W'\to Y\) has relative Picard number one. Put \(L'=-K_{W'}\). This divisor is nef on every curve other than \(C\), and \(L'\cdot C=-2\).

### The second contraction is small

The curve \(C\) must be contracted by \(h\). Otherwise \(L'\) is nonnegative on every \(h\)-contracted curve. Since the relative curve space has dimension one, either it is strictly positive on that ray or it is zero there.

In the positive case, \(h\) is a \(K_{W'}\)-negative Mori contraction, so \(Y\) is Q-Gorenstein. In the zero case, the relative base point free theorem applies to a multiple of \(L'\): relative bigness is automatic for a birational morphism, and \(aL'-K_{W'}=(a+1)L'\) is relatively nef. Relative generation and numerical triviality make that multiple descend to a line bundle on \(Y\). Pushing forward \(K_{W'}=-L'\) then makes \(K_Y\) Q-Cartier. Both cases contradict (14) for the original \(f\).

Thus \(C\) is contracted. Every curve contracted by \(h\) is numerically proportional to \(C\), so it has negative \(L'\)-degree. Since \(L'\) is nonnegative on every other curve, the exceptional locus of \(h\) is exactly \(C\). Consequently \(h\) is small and

\[
\operatorname{Exc}(f)=E.
\tag{28}
\]

On this single exceptional surface, the classes \(L|_E=(0,1)\) and \(E|_E=(-2,-1)\) are independent. Hence the restriction map

\[
N^1(W)_{\mathbb R}\longrightarrow N^1(E)_{\mathbb R}
\tag{29}
\]

has rank two. Its one-dimensional kernel is exactly the original ray line \(\mathbb R f^*A_Y\).

### Bounded source after the blowdown

Push the previously chosen boundary forward to \(B'=\pi_*B\). The same principal relation as in (7) gives

\[
K_W+\tfrac12B=\pi^*(K_{W'}+\tfrac12B'),
\qquad K_{W'}+\tfrac12B'\sim_{\mathbb Q}0.
\tag{30}
\]

Thus \((W',\frac12B')\) is still \(\frac12\)-lc, although \(-K_{W'}\) is not nef.

Choose any global \(K_{W'}\)-negative extremal contraction \(\varphi:W'\to V\). Such a ray exists: \(W'\) is rationally connected, and its nonzero moving anticanonical system also shows directly that \(K_{W'}\) is not nef. Since \(\rho(W')=2\), the target has Picard number one. The smooth threefold contraction classification gives exactly the following possibilities relevant to boundedness:

* If \(\dim V=1\), then \(V\simeq\mathbb P^1\).
* If \(\dim V=2\), then \(V\) is a smooth rational surface with Picard number one, hence \(\mathbb P^2\).
* If \(\dim V=3\), then \(V\) is a Q-factorial terminal threefold. The pushforward of a general member of the moving anticanonical system is nonzero, so \(-K_V\) is nonzero effective and Q-Cartier. Picard number one makes it ample.

In the last case \(V\) is a terminal Fano threefold. Terminal singularities are in particular \(1\)-lc, so BAB bounds these targets, without a separate assumed index bound. Thus in all three cases \(V\) has a uniformly bounded very ample divisor \(A_V\).

Apply [Birkar, *Boundedness of Fano type fibrations*, Definition 1.1 and Theorem 1.2](https://arxiv.org/html/2209.08797) to

\[
(W',\tfrac12B')\longrightarrow(V,A_V).
\tag{31}
\]

The theorem explicitly allows birational contractions. Here the dimension is three, the discrepancy bound is \(\frac12\), \(K_{W'}+\frac12B'\sim_{\mathbb Q}0\), \(-K_{W'}\) is \(\varphi\)-ample, and \(A_V-0\) is ample. It follows that the actual varieties \(W'\) form a bounded family. In particular, after finite smooth-family stratification, there are very ample Cartier divisors \(A\) on them and an absolute positive constant \(U\) with

\[
K_{W'}^2A\le U.
\tag{32}
\]

This is actual boundedness of \(W'\), not boundedness modulo flops. The latter would not by itself supply (32) for the required smooth model.

### An integral class on the original ray

Put \(d=A\cdot C>0\). The curve blowup formula gives

\[
\pi_*L^2=(L')^2-C,
\qquad
0<L^2\pi^*A=K_{W'}^2A-d\le U.
\tag{33}
\]

The strict positivity follows by intersecting \(\pi^*A\) with a general anticanonical genus-one fibre, which is not contracted by \(\pi\). Thus both \(d\) and \(L^2\pi^*A\) are uniformly bounded.

Define the integral Cartier divisor

\[
P_0=2\pi^*A+dL+dE
=\pi^*(2A+dL').
\tag{34}
\]

On \(E\), its three displayed summands restrict as \((2d,0)\), \((0,d)\), and \((-2d,-d)\). Therefore \(P_0|_E\equiv0\). By (29) it lies on the original contraction line. Moreover

\[
L^2P_0=2L^2\pi^*A>0,
\tag{35}
\]

since \(L^3=L^2E=0\). Thus \(P_0\) is a positive multiple of the actual birational nef ray. It is nef and big.

For an explicit uniformly generated multiple, apply [Fujino, *Effective base point free theorem for log canonical pairs*, Theorem 1.1 and Remark 1.2](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf) to \((W,0)\) and \(P_0\). The divisor \(P_0-K_W=P_0+L\) is nef and big. With dimension \(3\) and \(a=1\), the stated multiple is

\[
q=2^{4}\,4!\,(1+3)=1536.
\tag{36}
\]

Consequently \(P=qP_0\) is globally generated and

\[
\boxed{L^2P\le3072U.}
\tag{37}
\]

This proves the all-vertical rank-three bound. Combining it with the horizontal argument proves the birational part of (2). Pulling \(P\) back through a preceding elliptic-fibre sequence preserves global generation and the ray, while (26) can only decrease its original \(L^2\)-degree.

## Smooth cone base

There is a second arbitrary-rank extension, independent of the rank-three construction. Suppose \(Y\) is the normal projective cone over a smooth surface \(T\) embedded by a very ample, projectively normal line bundle \(H\). Its standard resolution is

\[
f_0:W_0=\mathbb P_T(\mathcal O_T\oplus H)\longrightarrow Y,
\qquad E_0\simeq T,
\qquad E_0|_{E_0}=-H.
\tag{38}
\]

Projective bundles use the quotient convention throughout this note. The surface \(T\) is rational: \(W_0\) is birational to the rationally connected cap, and its morphism to \(T\) makes \(T\) rationally connected.

For a general \(S\in|L|\), the pair \((Y,S_Y=f_*S)\) is plt and \(K_Y+S_Y\sim0\) is Cartier. This follows by the same principal-divisor pullback as (7), now from the smooth plt pair \((W,S)\). Let \(S_0\) be its strict transform on \(W_0\). Since \(E_0\) is the only exceptional prime,

\[
K_{W_0}+S_0=f_0^*(K_Y+S_Y)+aE_0,
\qquad a\in\mathbb Z_{\ge0}.
\tag{39}
\]

The coefficient is integral because the log canonical divisor on \(Y\) is Cartier, and nonnegative because plt gives \(a>-1\). Restricting to \(E_0\), with \(C_a=S_0|_{E_0}\) effective, gives

\[
C_a\sim-K_T-(a+1)H.
\tag{40}
\]

If \(a\ge1\), adjunction for a smooth member of \(|H|\) yields

\[
-2\le2g(H)-2=(K_T+H)\cdot H
=-aH^2-C_a\cdot H.
\tag{41}
\]

Thus \(H^2\le2\). A smooth embedded surface of degree one or two is a plane or a smooth quadric. In both cases \(K_T\) is a rational multiple of \(H\), so the cone is Q-Gorenstein and the previous Q-Gorenstein target argument applies.

It remains to treat \(a=0\). Equation (39) makes \((W_0,S_0)\) plt and \(S_0\) anticanonical. Since \(W_0\) is smooth, adjunction makes \(S_0\) a normal Gorenstein klt surface with trivial canonical class, hence a Du Val K3 surface. Its minimal resolution is the original smooth K3 surface up to isomorphism.

The projection \(S_0\to T\) has degree two on the generic fibre of the projective bundle. Its Stein factorization has a finite double cover \(T'\to T\), where \(T'\) is again a Du Val K3 surface: the intervening birational contraction contracts only the negative-definite rational curves on a K3 resolution. As \(T\) is smooth, the normal double cover has reduced branch divisor \(B_T\), and

\[
B_T\in|-2K_T|,
\qquad (T,\tfrac12B_T)\text{ is }\tfrac12\text{-lc}.
\tag{42}
\]

For the discrepancy assertion, extend a divisorial valuation through the finite cover. Its ramification index is at most two, and its log discrepancy on the canonical surface \(T'\) is at least one; finite-cover adjunction therefore gives a discrepancy of at least \(\frac12\) on the base.

[Alexeev, *Boundedness and \(K^2\) for log surfaces*, Theorem 6.9](https://arxiv.org/pdf/alg-geom/9402007#page=16) bounds these rational surfaces \(T\), applied with any smaller fixed positive discrepancy threshold. Its numerically trivial Du Val exception does not occur for a rational surface. Choose a uniformly bounded very ample divisor \(A_T\) on this bounded smooth family. Equation (40) with \(a=0\), effectivity, and Hodge index give

\[
0<H\cdot A_T\le(-K_T)\cdot A_T,
\qquad
H^2\le\frac{(H\cdot A_T)^2}{A_T^2}.
\tag{43}
\]

The right sides are uniformly bounded, so \(H^2\) is uniformly bounded. The cone polarization \(A_Y=\mathcal O_Y(1)\) is very ample and satisfies

\[
A_Y^3=H^2.
\tag{44}
\]

Now apply the actual base-polarized morphism theorem to \((W,\frac12B)\to(Y,A_Y)\), exactly as in (12)–(13). It bounds \(L^2f^*A_Y\), giving the required integral generated ray representative in every source Picard rank.

The hypotheses that the cone base is smooth and its embedding is projectively normal are part of this result. A general non-Q-Gorenstein Picard-one target need not have this form.

## Actual vertical target

The following construction shows that both Q-Gorensteinness and big Weil boundary genuinely fail for an actual cap. It also realizes the exceptional curve type in (24). It is a mechanism test for the proposed uniform argument; it is not a claimed Calabi–Yau smoothing or an unbounded Hodge sequence.

Let

\[
B_0=\mathbb P^1\times\mathbb P^2,
\qquad A_0=2F_0+H_0,
\qquad T_0=\mathbb P_{B_0}(\mathcal O\oplus\mathcal O(A_0)),
\tag{45}
\]

where \(F_0,H_0\) are the two hyperplane pullbacks, and let \(\tau\) be the quotient tautological class. The negative section \(E_0\simeq B_0\) has class \(\tau-A_0\), with \(\tau|_{E_0}=0\) and normal bundle \(\mathcal O_{B_0}(-A_0)\). Take a smooth general member

\[
W\in|2\tau+H_0|.
\tag{46}
\]

The system is globally generated. The canonical formula gives

\[
K_{T_0}=-2\tau-2H_0,
\qquad -K_W=H_0|_W=L.
\tag{47}
\]

The general fibre of \(W\to\mathbb P^1\) is a finite double cover of \(\mathbb P^2\) with branch quartic. Indeed, its quadratic equation in the projective-bundle fibre has coefficients of degrees one, two, and three on \(\mathbb P^2\); for a general choice they have no common zero. Adjunction makes the anticanonical class the pullback of \(\mathcal O_{\mathbb P^2}(1)\), of square two. These are smooth del Pezzo surfaces of degree two. Hence \(W\) is rationally connected by rational connectedness over the rational base.

The map \(g:W\to\mathbb P^2\) has general fibre a smooth double cover of \(\mathbb P^1\) branched at four points. Its general fibre is therefore connected and genus one, so \(g\) has connected fibres. In particular \(h^0(W,L)=3\). A general \(S\in|L|\) is a smooth K3 surface, and the restriction sequence gives

\[
L|_S=F,
\tag{48}
\]

with \(F\) a primitive elliptic fibre class. Thus this is an actual cap with \(m=1\).

The class \(\tau\) contracts the negative section of \(T_0\) to the vertex of the projective cone over \((B_0,A_0)\), and is an isomorphism away from that section. On \(W\), its exceptional locus is exactly

\[
E=E_0\cap W=\mathbb P^1\times\mathbb P^1,
\qquad L|_E=\mathcal O_E(0,1),
\qquad E|_E=\mathcal O_E(-2,-1).
\tag{49}
\]

The second factor is a fixed line in \(\mathbb P^2\). Thus \(E\) is vertical for \(g\), even though \(\tau\) contracts all of \(E\) to a point. Take the normal Stein image of \(\tau|_W\) as \(Y\), and denote the contraction by \(f:W\to Y\). No normality assumption on the raw projective image is needed.

To compute the Picard rank, the generated line bundle \(2\tau+H_0\) defines a semismall morphism on the smooth fourfold \(T_0\). Its only positive-dimensional fibres are the \(\mathbb P^1\) fibres of \(E_0\to\mathbb P^2\), over a two-dimensional stratum; here \(2\cdot1+2=4\). The weak Lefschetz theorem for a lef line bundle therefore gives

\[
H^2(T_0,\mathbb Q)\simeq H^2(W,\mathbb Q).
\tag{50}
\]

See [de Cataldo–Migliorini, *The hard Lefschetz theorem and the topology of semismall maps*, Proposition 2.1.5](https://numdam.org/item/10.1016/s0012-9593%2802%2901108-4.pdf). Consequently \(\rho(W)=3\), with numerical divisor basis \(\tau,F_0,H_0\). On \(E\), the last two classes are the two rulings and \(\tau|_E=0\). The kernel of restriction to \(E\) is exactly \(\mathbb R\tau\). Pullbacks of Cartier divisors from \(Y\) lie in this kernel, while a nonzero ample pullback exists. Hence

\[
\rho(Y)=1,
\qquad \mathbb R_{\ge0}\tau|_W
\text{ is an extremal nef ray}.
\tag{51}
\]

For extremality, any nef decomposition of \(\tau|_W\) restricts to a sum of nef classes equal to zero on \(E\), so both summands belong to the same one-dimensional kernel.

The projective-bundle relation \(\tau^2=\tau A_0\), together with \(F_0^2=H_0^3=0\) and \(\int_{B_0}F_0H_0^2=1\), gives, for \(D=\tau|_W\),

\[
D^3=16,\qquad LD^2=10,
\qquad L^2D=4,\qquad L^3=0.
\tag{52}
\]

If \(K_Y\) were Q-Cartier, the single exceptional divisor would give \(K_W=f^*K_Y+aE\). Restriction to \(E\) would imply

\[
\mathcal O_E(0,-1)
\equiv a\,\mathcal O_E(-2,-1),
\tag{53}
\]

which is impossible. Therefore \(Y\) is not Q-Gorenstein. Equation (11) gives \(\kappa(Y,f_*S)=2\), so the pushed boundary in (7) is not big as a Weil divisor.

Finally, \(\tau+F_0\) contracts just the second ruling of \(E\) and is an isomorphism elsewhere. This is a \(K_W\)-negative contraction to a curve, hence the blowup of a smooth rational curve in a smooth threefold. The normal bundle in (49) identifies that centre's normal bundle as \(\mathcal O(-2)^{\oplus2}\). Thus the family realizes the first-departure geometry used in the rank-three proof. Its target is a subvariety of the cone over the threefold \(B_0\); the smooth-surface cone hypothesis of the preceding section does not apply automatically.

## Vertical root completion

The higher-rank problem can also be narrowed at the level of the actual boundary trace. Positive corrections supported on vertical roots do not themselves defeat the joint generator criterion.

Suppose an actual ample trace on a K3 surface has a decomposition

\[
H=tF+\sum_j\lambda_jP_j+V,
\qquad t>0,\quad\lambda_j\ge0,\quad V\ge0,
\tag{54}
\]

where every component of \(V\) is \(F\)-vertical, the \(P_j\) are integral nef classes, and

\[
0<m(F\cdot P_j)\le C.
\tag{55}
\]

Then \(H\) has a decomposition of the generated form required by the joint trace criterion, with the enlarged absolute constant

\[
\boxed{C'=2\operatorname{lcm}(1,\ldots,19)C
=465585120\,C.}
\tag{56}
\]

Here is a direct proof. Subtract from \(V\) the largest allowed nonnegative real multiple of each full elliptic fibre and absorb it into \(tF\). Its remaining support \(R_1,\ldots,R_r\) is a proper subconfiguration in each reducible fibre. It is an ADE configuration of total rank \(r\le18\). Let \(M=(-R_i\cdot R_j)\) be its positive definite Cartan matrix, write \(V=\sum z_iR_i\), and set

\[
P=\sum_j\lambda_jP_j,
\qquad b_i=P\cdot R_i\ge0.
\tag{57}
\]

Nefness of \(H\) gives \(z\ge0\) and \(Mz\le b\). The polytope

\[
\mathcal P_b=\{z\in\mathbb R^r:z\ge0,\ Mz\le b\}
\tag{58}
\]

is bounded, since \(M^{-1}\) has nonnegative entries and \(z\le M^{-1}b\). Its vertices are among

\[
z_K|_K=M_K^{-1}b_K,
\qquad z_K|_{K^c}=0,
\tag{59}
\]

for subsets \(K\subset\{1,\ldots,r\}\). To see this, at a vertex let \(K\) be the indices with positive coordinate. An active inequality at an index outside \(K\) cannot impose a nontrivial relation on those positive coordinates: its off-diagonal coefficients are nonpositive, while its right side is nonnegative. Hence all \(|K|\) row constraints inside \(K\) must be active, giving (59).

For any integral nef \(P_j\), define \(Z_K(P_j)\) by (59) with \(b_i=P_j\cdot R_i\). Its coefficients are nonnegative. The class \(P_j+Z_K(P_j)\) has intersection zero with each root in \(K\), and nonnegative intersection with every other irreducible curve: outside its support, adding an effective divisor can only increase these intersections. It is therefore nef.

Each connected principal ADE block has determinant \(r'+1\le19\) in type \(A_{r'}\), \(4\) in type \(D\), and \(1,2,3\) in type \(E\). Thus \(q_0=\operatorname{lcm}(1,\ldots,19)\) clears all the coefficients in every \(Z_K(P_j)\). Twice an integral nef line bundle on a K3 surface is globally generated; this follows from the elliptic-fibre description in square zero and the base point free criterion in positive square, as in [Huybrechts, *Lectures on K3 surfaces*, Chapter 2, Sections 2–3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Consequently

\[
Q_{j,K}=2q_0\bigl(P_j+Z_K(P_j)\bigr)
\tag{60}
\]

is integral, nef, and globally generated, with \(mF\cdot Q_{j,K}\le2q_0C\).

Express the actual \(z\) as a convex combination of the vertices (59). Their dependence on \(P\) is linear for each fixed \(K\). Substituting \(P=\sum_j\lambda_jP_j\) expresses \(H\) as a positive multiple of \(F\) plus a nonnegative finite combination of the \(Q_{j,K}\), proving (56).

For a sequence of smooth boundary-curve blowdowns that preserves the same K3 surface, this has the following conditional application. If the exact transport identities are

\[
N_k=N_0+\sum_i C_i,
\qquad H_k=H_0+\sum_i a_iC_i,
\tag{61}
\]

all \(C_i\) are \(F\)-vertical, and a terminal scaling value \(t>0\) has \(0\le a_i\le t\) and \(P=H_k-tN_k\) nef, then

\[
H_0=tN_0+P+\sum_i(t-a_i)C_i.
\tag{62}
\]

A bounded-degree nef-generator decomposition of \(P\) would therefore transfer back to the original trace by the completion lemma. Proving that such a stopping class exists in the general higher-rank case, and extending the transport through arbitrary flips, remains open here. Equations (61)–(62) are a conditional reduction, not an asserted description of every MMP.

## Whole-path consequence and remaining case

Combine (2) with the previously proved bounds for curve and surface targets. Subtracting a small positive multiple of \(L\) from any ample ambient class and decomposing the remainder into extremal nef rays gives, on the actual K3 boundary,

\[
H=xF+\sum_jy_jP_j,
\qquad x>0,\quad y_j\ge0,
\qquad 0<m(F\cdot P_j)\le C_3,
\tag{63}
\]

with integral generated nef \(P_j\). Zero-degree rays restrict to multiples of \(F\) and are absorbed into the first term. This is the exact generator hypothesis of [the joint trace theorem](nef-k3-cap-joint-trace-bound.md).

For two endpoint caps with \(\rho(W_-),\rho(W_+)\le3\), normal classes \(mF,nG\), and distinct elliptic rays, that theorem therefore gives

\[
mn(F\cdot G)<2C_3^2,
\qquad E_{\mathrm{tot}}^2<4C_3^2.
\tag{64}
\]

Its ADE coefficient budget then bounds all internal fixed-curve and isolated-point contributions. The endpoint Betti numbers are already uniformly bounded, and [the common-ray theorem](k3-isotropic-common-ray-bound.md) covers coincident endpoint rays. Thus this is a complete qualitative bound for the stated entire path branch. The constant is not explicit, because the boundedness input supplying \(U\) is qualitative.

At arbitrary rank, any unresolved positive-degree birational ray must have all exceptional primes vertical, a non-Q-Gorenstein target, non-big pushed Weil boundary, and a first exceptional \((-2,-2)\) curve blowdown before the Picard rank has fallen to three. The smooth-surface cone extension removes that additional target class as well. Boundedness modulo flops of the unpolarized log Calabi–Yau pair does not by itself bound the original ray degree, and is not used as such here.

The remaining required input is a uniform generated \(L^2\)-degree bound for this higher-rank vertical contraction, or an actual trace transport theorem supplying (54) with bounded-degree nef generators. The vertical-root correction is already quantitatively harmless once such a formula is proved. No unrestricted Calabi–Yau Hodge bound and no unbounded projective smoothable sequence is claimed.
