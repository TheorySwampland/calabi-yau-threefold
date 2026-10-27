# Marked ruling height and the normalization ideal

Date: 2026-10-27. Status: a movable-face constraint on actual returning ruling classes, a rational-direction exclusion, an algebraic height lower bound, an exact residual-ideal identity, and a single-prime ordinary-flop example with zero logarithmic charge and unbounded residual ideal complexity. These deductions await independent mathematical review. No uniform upper height bound, finite-birational-group conductor bound, or general attainment theorem is proved.

## The actual sequence

Work in the selected divergent \(D\)-negative smooth flop history with zero Chern infimum and finite birational group. Retain one fixed prime \(E\) in the exposed face. At cofinally many selected stages, suppose that \(E_j\) is the normal exceptional divisor of an actual primitive type-III contraction, and that the next flop has a component contained in \(E_j\) and horizontal for its ruling. The [direct normal-case argument](general-type-iii-singularity-correction.md#the-normal-case-survives) supplies the Du Val conic-bundle structure required for the horizontal estimate.

Let \(F_j\) be a general conic fiber, regarded as an integral covector on the fixed marked divisor space \(V=N^1(X)_{\mathbb R}\), and write

\[
p_j=DF_j,\qquad
A_j=-D_jE_j^2,\qquad B_j=c_2(X_j)D_j.
\tag{RH1}
\]

The [actual horizontal estimate](general-horizontal-conic-escape.md) gives

\[
0<p_j\le6A_j+2B_j\longrightarrow0.
\tag{RH2}
\]

For positive incidence the sharper bound \(p_j\le6A_j\) holds. These are tails and fibers from one actual history. No replacement by a preferred relative-nef history is made.

## Domination by the minimal movable face

Let \(M_D\) be the smallest face of \(\overline{\operatorname{Mov}}(X)\) containing \(D\), and put

\[
S_D=\operatorname{span}_{\mathbb R}M_D.
\tag{RH3}
\]

Finite-dimensional convexity gives \(D\in\operatorname{relint}M_D\). Hence for every \(U\in S_D\) there is \(\epsilon_U>0\) with

\[
D\pm\epsilon_U U\in M_D.
\tag{RH4}
\]

Each \(F_j\) covers the prime \(E_j\). It is therefore nonnegative on every marked closed movable class: a movable linear system has a member not containing \(E_j\), and its intersection with a general fiber is nonnegative. Passing to limits gives the assertion for the closed movable cone. Consequently

\[
\boxed{|UF_j|\le\epsilon_U^{-1}p_j
\qquad(U\in S_D).}
\tag{RH5}
\]

This estimate does not require the original marked class \(F_j\) to be represented by an irreducible curve on the seed model.

In particular, a recurrent fixed prime must satisfy

\[
\boxed{E\notin S_D,}
\tag{RH6}
\]

because \(EF_j=-2\), whereas (RH5) would force it to tend to zero.

The finite-energy normal \(\xi_D\) is nonnegative on the movable cone and annihilates \(D\). Its zero face contains \(M_D\). Thus

\[
S_D\subseteq\ker\xi_D.
\tag{RH7}
\]

All fixed face primes also belong to \(\ker\xi_D\). Therefore a codimension-one \(S_D\) excludes recurring normal-conic horizontal escapes: it would contain \(E\), contrary to (RH6). This does not exclude an arbitrary later nonnormal tail.

## Global height and normalized accumulation

Fix an integral ample divisor \(H\) on the original model and define

\[
h_j=HF_j.
\tag{RH8}
\]

The class \(H\) is interior to the marked movable cone. Applying its two-sided neighborhood to a fixed integral basis of \(V\) shows that \(h_j>0\) controls every coordinate of \(F_j\) uniformly. In particular, \(F_j\) belongs to the dual movable cone and hence to \(\overline{\operatorname{NE}}(X)\), since the seed nef cone is contained in the marked movable cone.

Bounded \(h_j\) would leave only finitely many integral covectors. Their positive pairings with \(D\) could not tend to zero, so

\[
\boxed{h_j\longrightarrow\infty.}
\tag{RH9}
\]

The normalized classes \(F_j/h_j\) belong to a compact slice of the dual movable cone. Every subsequential limit \(\zeta\) satisfies

\[
H\zeta=1,\qquad
\zeta|_{S_D}=0,\qquad
\zeta(E)=0.
\tag{RH10}
\]

There is a useful additional positivity statement. For every fixed prime \(P\ne E\), the general fibers of \(E_j\) are not contained in the strict transform \(P_j\), so \(PF_j\ge0\). For \(P=E\), the normalized pairing is \(-2/h_j\to0\). Hence

\[
\boxed{\zeta\in\overline{\operatorname{Eff}}(X)^\vee.}
\tag{RH11}
\]

Thus an actual sequence of exceptional ruling classes can escape only toward a pseudoeffective supporting functional annihilating both \(D\) and \(E\). If that supporting ray is unique, the normalized sequence converges to it.

## A fixed affine line in codimension two

Suppose more specifically that

\[
S_D+\mathbb RE=\ker\xi_D.
\tag{RH12}
\]

By (RH6), this is a direct sum, and \(S_D\) has codimension two. Normalize \(\xi_D(H)=1\), and let \(\gamma\in V^\vee\) be the unique covector satisfying

\[
\gamma|_{S_D}=0,\qquad
\gamma(E)=-2,\qquad
\gamma(H)=0.
\tag{RH13}
\]

Evaluating on a basis of \(S_D\), together with \(E,H\), and using (RH5), gives the quantitative relation

\[
\boxed{F_j=h_j\xi_D+\gamma+O(p_j).}
\tag{RH14}
\]

The error is bounded in a fixed norm on \(V^\vee\), with constant independent of the stage. It annihilates \(E\) and \(H\). In particular, the integral ruling classes approach one fixed affine line \(\gamma+\mathbb R\xi_D\), with transverse error tending to zero.

If \(\mathbb R\xi_D\) is rational, the image of the integral covector lattice in \(V^\vee/\mathbb R\xi_D\) is discrete. Equation (RH14) forces that image to equal the image of \(\gamma\) at every sufficiently late stage. Consequently \(F_j-\gamma\in\mathbb R\xi_D\), and

\[
DF_j=\gamma(D)=0,
\]

contradicting (RH2). We have therefore proved:

**Rational-direction exclusion.** Under (RH12), a rational finite-energy normal excludes a cofinal sequence of actual normal type-III horizontal escapes.

The analogous argument works if \(S_D+K=\ker\xi_D\), with \(K\) spanned by finitely many fixed face primes, and their integral incidences \(E_iF_j\) are uniformly bounded. Pass to a subsequence with all these incidences constant, and define \(\gamma\) on the resulting sum. The compatibility on the intersection follows from (RH5). The quotient by the one remaining rational line gives the same contradiction.

Uniform incidence is a separate condition. It holds for pairwise disjoint fixed primes. It also holds for rulings vertical over a generic point of a curve in one common crepant contraction: a transverse surface is a Du Val resolution, so the other exceptional incidences are bounded by the ADE valency, at most three in total. A common contraction of the primes does not itself ensure this hypothesis when it contracts \(E\) to a point or follows another ruling.

In the full-rational-rank case, \(D\in\ker\xi_D\) already prevents \(\xi_D\) from being rational. In that case (RH14) identifies an inhomogeneous lattice approximation problem; discreteness alone gives no contradiction.

## Conditional arithmetic height

Suppose, as an extra hypothesis, that a positive scaling of \(D\) has coordinates in a number field \(K\subset\mathbb R\) of degree \(q\). Clear denominators so that its coordinates are algebraic integers. Since \(F_j\) is integral and \(p_j>0\), the norm of the corresponding nonzero algebraic integer has absolute value at least one. Every other embedding has evaluation bounded by a constant times \(h_j\), using the coordinate control after (RH8). Hence

\[
\boxed{p_j\ge c\,h_j^{-(q-1)}}
\tag{RH15}
\]

for a constant \(c>0\) depending only on the fixed data and the scaling.

Combining (RH15) with the actual remaining budget gives

\[
\boxed{(6A_j+2B_j)h_j^{q-1}\ge c.}
\tag{RH16}
\]

For positive incidence, replace \(6A_j+2B_j\) by \(6A_j\). Thus a geometric upper bound

\[
h_j=o\!\left((A_j+B_j)^{-1/(q-1)}\right)
\]

would exclude the recurring escape when \(q>1\). If \(q=1\), the positive values \(p_j\) are already separated from zero.

This is a lower bound on the necessary growth of actual marked ruling height, not an upper bound. The existing weighted sums do not supply the latter. The [number-field theorem for an attained nef Chern-zero face](general-chern-face-number-field.md) assumes an actual nef class and a rational Chern hyperplane. It does not establish that the present unattained \(D\), its minimal movable face, or \(\xi_D\) is algebraic.

## The residual ideal at an ordinary contained flop

Consider a single ordinary flop with center \(C\simeq\mathbb P^1\),

\[
X\xleftarrow{p}W\xrightarrow{q}X^+,
\qquad Q\simeq\mathbb P^1\times\mathbb P^1,
\qquad Q|_Q=\mathcal O_Q(-1,-1).
\tag{RH17}
\]

Let \(E,E^+\) be corresponding prime divisors containing the two centers, and put

\[
m=\operatorname{mult}_C E,\qquad
m^+=\operatorname{mult}_{C^+}E^+,\qquad e=EC.
\]

For the strict transform \(\widetilde E\subset W\),

\[
\widetilde E=p^*E-mQ=q^*E^+-m^+Q,
\qquad e=m^+-m.
\tag{RH18}
\]

Since \(p_*(Q^2)=-C\) and \(Q^3=2\),

\[
Q^2\widetilde E=-e-2m=-(m+m^+).
\tag{RH19}
\]

Choose any smooth resolution \(S\to\overline E\to E\) of the old normalization. Factor the pulled-back center ideal as

\[
I_C\mathcal O_S=\mathcal O_S(-B_0)J,
\tag{RH20}
\]

where \(B_0\) is its divisorial part and \(J\) is supported at finitely many points. Principalize \(J\) by point blowups \(\pi:U\to S\), writing

\[
J\mathcal O_U=\mathcal O_U(-F_J).
\]

The universal property of the ambient blowup maps \(U\) properly and birationally onto \(\widetilde E\). The pullback \(R\) of \(Q\) satisfies

\[
R=\pi^*B_0+F_J,\qquad
\pi^*B_0F_J=0.
\]

Projection formula and (RH19) therefore give the exact identity

\[
\boxed{-F_J^2=B_0^2+m+m^+.}
\tag{RH21}
\]

The left side is the sum of the Hilbert–Samuel multiplicities of the point ideals \(J_s\). Indeed, two general members forming a minimal reduction exist by [Bondil, Proposition 1.1](https://arxiv.org/pdf/math/0304040#page=3). Their point-blowup intersection formula gives

\[
e(J_s)=\sum_{v\text{ over }s}r_v^2,
\]

where \(r_v\) are the successive basepoint multiplicities. In the basis of total transforms of exceptional curves this is exactly \(-F_{J,s}^2\); compare the complete-ideal formulation in [Pokora–Roé, Lemma 2.15](https://arxiv.org/pdf/1810.03926#page=10). Integral closure preserves both the invertible transform and Samuel multiplicity. This also shows that the number of necessary basepoint blowups is at most this multiplicity.

Every curve in \(B_0\) contracts under \(S\to\operatorname{Norm}(f(E))\), where \(f:X\to Z\) is the common flop contraction. Its intersection matrix is negative definite. Since \(C\subset E\), one has \(B_0\ne0\), and the integral square satisfies \(B_0^2\le-1\). Finally, a minimal reduction \(Q_s\subset J_s\) in the regular local surface ring gives

\[
\ell(\mathcal O_{S,s}/J_s)
\le\ell(\mathcal O_{S,s}/Q_s)=e(J_s).
\]

Thus

\[
\boxed{
\sum_s\ell(\mathcal O_{S,s}/J_s)
\le\sum_s e(J_s)
=B_0^2+m+m^+
\le m+m^+-1.}
\tag{RH22}
\]

This is an actual one-step geometric bound. It requires an ordinary center; it is not asserted for a general smooth flop. It permits singular or nonnormal \(E\), arbitrary singularities of the common surface graph, and any chosen smooth resolution of its normalization.

The wall-incidence budget controls \(e=m^+-m\), whereas (RH22) involves \(m+m^+\). A bound on the former alone does not bound the latter. The example below shows that even zero compensated logarithmic charge does not provide such a local bound.

## One prime with zero charge and large residual ideal

This example is an actual local ordinary flop. It is not a compact Calabi–Yau example or an infinite history.

Let

\[
Z=\{g=xy+z^2-w^2=0\}\subset\mathbb A^4,
\qquad
h=w^{2N}-x^{N+1},
\tag{RH23}
\]

where \(N\ge2\) is even. The divisor \(E_Z=\{h=0\}\subset Z\) is prime. Indeed, \(\gcd(2N,N+1)=1\), so \(h\) is irreducible on the open set \(x\ne0\), where \(y\) can be eliminated. Its complete-intersection closure has no additional component on \(x=0\): that locus also has \(w=z=0\) and has dimension only one.

Set

\[
P_N=\frac{(xy+z^2)^{N-1}-z^{2N-2}}x.
\tag{RH24}
\]

The numerator is divisible by \(x\), so this is a polynomial. The following polynomial derivations preserve the ideals \((g)\) and \((g,h)\):

\[
\begin{aligned}
\delta_0={}&x\partial_z-2z\partial_y,\\
\delta_1={}&2Nx\partial_x+2y\partial_y
 +(N+1)z\partial_z+(N+1)w\partial_w,\\
\delta_2={}&2Nw^{2N-1}\partial_x\\
&+\bigl(2(N+1)wx^{N-1}-2NywP_N\bigr)\partial_y\\
&-Nywz^{2N-3}\partial_z+(N+1)x^N\partial_w.
\end{aligned}
\tag{RH25}
\]

For example, \(\delta_0h=\delta_2h=0\), \(\delta_1h=2N(N+1)h\), and

\[
\delta_2g
=2Nyw\bigl(w^{2N-2}-(xy+z^2)^{N-1}\bigr)
\in(g).
\]

In the canonical volume form \(\eta=dx\wedge dz\wedge dw/x\), their determinant is

\[
\boxed{\eta(\delta_0,\delta_1,\delta_2)
=2N(N+1)h.}
\tag{RH26}
\]

At every codimension-one point of the normal threefold \(Z\), this is the ordinary logarithmic determinant criterion: the vectors generate the logarithmic tangent lattice. Taking reflexive hulls therefore gives a free logarithmic tangent sheaf on \(Z\), and its dual logarithmic cotangent sheaf is free as well.

Let \(X^\pm\to Z\) be the two small resolutions, and \(E^\pm\) the prime strict transforms. Pullback of the free logarithmic cotangent sheaf agrees with \(\mathcal F_{E^\pm}\) away from the exceptional curves. Both are reflexive, so they agree everywhere. The same common free bundle therefore descends across the flop. By the [zero-charge descent criterion](general-reflexive-zero-wall-descent.md), the compensated logarithmic \(\Psi\) cost is exactly zero. The discriminant charge is zero as well.

On each resolution \(E^\pm=\operatorname{div}(h)\) is principal, and therefore

\[
E^\pm C^\pm=0.
\tag{RH27}
\]

In a small-resolution chart, the order of \(h\) along the exceptional curve is the minimum of \(2N\) and \(N+1\). Hence

\[
m=m^+=N+1.
\tag{RH28}
\]

Nevertheless the residual ideal can be arbitrarily large. The normalization of \(E_Z\) is \(\mathbb A^2_{r,t}\), with

\[
x=r^{2N},\qquad
w=r^{N+1},\qquad
z=r^Nt,\qquad
y=r^2-t^2.
\tag{RH29}
\]

This map is finite: \(r\) is integral by \(r^{2N}=x\), and \(t\) is integral by \(t^2=r^2-y\). It is birational by the coprimality above and \(t=z/r^N\).

The two small resolutions are the blowups of the two ideals \((x,w-z)\) and \((x,w+z)\). On the normalization (RH29), these pull back, after removing their divisorial factors, to

\[
(r^N,t-r),\qquad (r^N,t+r).
\tag{RH30}
\]

Choose the first as the old side and resolve its normalized blowup by the usual chain of \(N\) point blowups. Write \(u=t-r\). After the first blowup, use \(u=rv\). All remaining old basepoints lie successively over \(r=v=0\). Thus the point \(r=0,v=-2\) is untouched by the remaining old resolution.

Near this point, an actual smooth chart of the old small resolution has coordinates

\[
a=\frac{x}{w-z},\qquad y,\qquad s=w-z,
\]

and center ideal \(I_C=(y,s)\). Substitution from (RH29) gives

\[
a=-\frac{r^{N-1}}v,\qquad
y=-r^2v(v+2),\qquad
s=-r^{N+1}v.
\tag{RH31}
\]

Since \(v\) is a unit at \(v=-2\), factoring the divisorial part leaves the residual point ideal

\[
\boxed{J=(r^{N-1},v+2).}
\tag{RH32}
\]

It has

\[
\boxed{\ell(\mathcal O/J)=e(J)=N-1.}
\tag{RH33}
\]

This is a single prime, so there is no omitted proper nonempty subunion whose logarithmic budget would repair the example. Its incidence-square charge and its \(\Psi\) charge both vanish, while the residual colength tends to infinity. The ordinary ambient Chern cost remains \(2(-DC)\), independent of \(N\). The example therefore rules out a universal local estimate of residual ideal complexity from those numerical wall charges alone.

It does not rule out a global constraint using compactness, finite birational group, or a fixed prime through one infinite history. The prime and its old normalization resolution vary with \(N\). The decreasing restriction b-divisor also still has real coefficients weighted by \(-DC\); no positive lower bound or global control on its new valuations has been obtained.

## A quadratic budget for the nef part

There is nevertheless a global surface quantity controlled by the decreasing restriction b-divisor. On a smooth projective resolution of the normalization of \(E_j\), let

\[
u_j=\nu_j^*D_j=P_j+N_j
\tag{RH34}
\]

be its surface Zariski decomposition. The class \(u_j\) is pseudoeffective: restrictions of movable approximants can be represented by effective divisors not containing \(E_j\), and one passes to the limit. Pull all adjacent representatives to a common smooth surface, using the generic trivialization in the restriction b-divisor construction. The actual flop inequality gives

\[
u_j\ge u_{j+1}.
\]

The nef part is the greatest nef subdivisor of a pseudoeffective surface divisor. Since \(P_{j+1}\le u_{j+1}\le u_j\), it follows that

\[
P_j\ge P_{j+1},\qquad \Delta P_j=P_j-P_{j+1}\ge0.
\tag{RH35}
\]

Surface Zariski decomposition commutes with birational pullback, so the following intersection calculation is independent of the chosen common resolution:

\[
\begin{aligned}
P_j^2-P_{j+1}^2
&=(P_j+P_{j+1})\Delta P_j\ge0,\\
P_j^2-P_{j+1}^2
&=2P_j\Delta P_j-(\Delta P_j)^2
\ge-(\Delta P_j)^2.
\end{aligned}
\]

Telescoping gives

\[
\boxed{
\sum_j\max\{0,-(\Delta P_j)^2\}\le P_0^2.}
\tag{RH36}
\]

This controls the quadratic variation of the nef parts for the actual changing-model history. It does not control the full restriction increments. At an ordinary contained wall, those increments are \(a_jR_j\), with

\[
-(u_j-u_{j+1})^2=a_j^2(m_j+m_j^+).
\tag{RH37}
\]

Movement of the negative Zariski parts can account for this quantity without movement of \(P_j\). If those negative parts were fixed as b-divisors, (RH22), (RH36) and (RH37) would give

\[
\sum_j a_j^2\sum_s\ell(\mathcal O/J_{j,s})\le P_0^2,
\]

but that is an additional assumption, and even this weighted bound alone would not give termination. The missing global information concerns the negative parts or a positive lower scale for the actual weights, rather than the existence of a decreasing restriction b-divisor.
