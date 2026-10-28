# Source production for the reverse cubic branch

Date: 2026-10-28. Starting state: `b151f8f`. Status: new intrinsic identification of reverse branch valuations and global criteria excluding them, with complete proofs below; pending separate mathematical review. The criteria use actual source sections and allow noncanonical double-cover singularities. An effective residual target model is still needed for the quantitative boundedness consequence. The direct-zero contraction and point-cluster notes remain unchanged.

## Setting and result

Let $X$ be a strict smooth projective Calabi–Yau threefold, put $F=\mathbf C(X)$, and let $R\subset F$ be a non-Galois cubic subfield with a rationally connected smooth projective model. Let $L/R$ be its $S_3$ normal closure and $H=\operatorname{Gal}(L/F)\simeq C_2$. The finite normalization over the original source is

$$
q:Z=\operatorname{Norm}_L(X)\longrightarrow X,
\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad b\in H^0(X,N^2),
\qquad B=(b=0)\text{ reduced}.
\tag{1}
$$

Choose the actual conjugate source forms with $\Omega_1+\Omega_2+\Omega_3=0$ and $H$ fixing $\Omega_1$. Their standard anti-invariant form gives the global section

$$
\eta=\Omega_2-\Omega_3
=s\,\frac{\Omega_1}{y},
\qquad s\in H^0(X,N),\qquad y^2=b.
\tag{2}
$$

For an irreducible curve $C\subset X$, write

$$
m_C=\operatorname{ord}_C b,
\qquad a_C=\operatorname{ord}_C s.
$$

These are the ideal-adic orders at its generic point, or equivalently the values at its ordinary blowup valuation. Initial forms are binary homogeneous forms on the generic normal plane; coprimality below is geometric, after extending its residue field to an algebraic closure.

**Intrinsic reverse-branch theorem.** The target valuations of reverse type B,

$$
(A_{\mathrm{unram}},A_{\mathrm{ram}})=(2,1),
\tag{3}
$$

are in bijection with the curves $C$ satisfying

$$
\boxed{m_C=2a_C+3.}
\tag{4}
$$

In particular, these curves are components of $\operatorname{Sing}(B)$ of odd generic multiplicity at least three. The extracted sheet is exactly the ordinary blowup of $C$. Its represented ramified companion is a prime divisor $D\subset X$, birationally ruled over $C$, with the actual global contact

$$
\boxed{b-s^2=d_D^3h,\qquad s|_D\ne0.}
\tag{5}
$$

The divisor $D$ is not a component of the original source branch. Neither normality nor smoothness of $D$ is assumed.

Two global production criteria follow.

**Parity criterion.** If every curve component of $\operatorname{Sing}(B)$ has even generic multiplicity, reverse type B is absent. This imposes no ampleness, tangent-cone, genus, component-count, or isolated-singularity condition.

**Contact criterion.** Suppose $N$ is ample. Assume that every curve component $C$ of $\operatorname{Sing}(B)$ satisfies at least one of the following conditions:

* Its transverse tangent cone is reduced and $m_C\in\{2,3,5\}$.
* Its actual section orders satisfy $m_C-2a_C\in\{1,3\}$, and the initial forms $b_{m_C}$ and $s_{a_C}$ are coprime.

Then reverse type B is absent. Arbitrary isolated defects are allowed. In particular, the first condition alone treats ordinary double, triple, and quintuple branch curves of arbitrary genera and number; a quintuple curve is already non-log-canonical for the half-branch pair.

For the boundedness consequence, suppose an effective residual model $\Lambda\ge0$ of the unchanged cubic field has been obtained, as in [effective-boundary-production.md](effective-boundary-production.md). Either criterion then gives uniformly bounded source Hodge numbers and uniformly bounded normal-closure canonical volume. The [common-factor effectivity construction](cubic-effectivity-production.md) can supply that model in its stated sector with no external negative mixed prime. No universal effectivity assertion is added here.

## The curve valuation detects reverse type exactly

Let $v_C$ be the ordinary blowup valuation of a curve $C$ on the smooth threefold. It has $A_X(v_C)=2$. If $m=m_C$ is odd, the quadratic extension $L/F$ ramifies above $v_C$ with index two. At its extension $w$ to $L$,

$$
\operatorname{ord}_w\Omega_1=2\cdot2-1=3,
\qquad \operatorname{ord}_w y=m,
\qquad \operatorname{ord}_w s=2a_C.
$$

Equation (2) therefore gives

$$
\boxed{\operatorname{ord}_w\eta=2a_C+3-m_C.}
\tag{6}
$$

The form $\eta$ is holomorphic on a smooth common model, so this order is nonnegative. For even $m_C$, the same calculation is unramified and gives $a_C+1-m_C/2\ge0$. Consequently the actual section always satisfies

$$
a_C\ge\left\lfloor\frac{m_C}{2}\right\rfloor-1.
\tag{7}
$$

If (4) holds, then $m_C$ is odd and $\eta$ has order zero. Since $\Omega_1$ has order three, the equations

$$
\Omega_2=\frac{\eta-\Omega_1}{2},
\qquad
\Omega_3=-\frac{\eta+\Omega_1}{2}
$$

show that the other two forms have order zero. Thus the three orders are $(3,0,0)$.

The full tame inertia contains the source stabilizer $H$, since $L/F$ ramifies here. It is cyclic and hence is exactly that transposition subgroup. Its decomposition group normalizes it and is also $H$, because a transposition is self-normalizing in $S_3$. The target valuation therefore has two cubic extensions, with ramification and residue degrees $(1,1)$ and $(2,1)$. The first is $v_C$. The order-zero conjugate forms identify the other source discrepancy as one. It is consequently a prime divisor $D$ represented on $X$. This is precisely (3).

Conversely, at a reverse type-B target valuation the unramified source sheet has log discrepancy two and is exceptional. Over a smooth threefold it is the ordinary blowup of a curve: a point centre has log discrepancy at least three, and any later exceptional valuation over the generic transverse smooth surface has discrepancy greater than two. Its quadratic ramification forces $m_C$ odd. The other form orders are zero, so (6) gives (4).

The normalized restriction of a valuation to $R$ is unique. Conversely a reverse type-B valuation has a unique unramified cubic sheet. This proves the stated bijection. It also shows that different reverse valuations give different source curves and different represented companion primes. In particular their number is at most the number of odd-multiplicity curve components of $\operatorname{Sing}(B)$, although no absolute bound for that number is obtained.

Both cubic residue degrees are one. The residue field of $D$ therefore equals that of the ordinary blowup of $C$, namely $\mathbf C(C)(z)$. This proves the birational ruling statement without assuming a regular ruling on $D$ itself.

## Cubic contact on the represented companion

Over the represented $D$, the quadratic cover $L/F$ is unramified and split. At either of its two primes, the original source form has order zero, one of the other forms has order three, and the remaining form has order zero. The trace identity gives

$$
\boxed{b-s^2
=4b\frac{\Omega_2\Omega_3}{\Omega_1^2}.}
\tag{8}
$$

Since $b$ is a unit at the generic point of $D$, the right side has order exactly three. Smoothness of $X$ makes $D$ Cartier, giving the global factorization (5), with

$$
h\in H^0(X,N^2(-3D)).
$$

This is the full contact relation on the original source. It does not result from an arbitrary deformation of the double-cover branch.

At a zero of $s|_D$, both $s$ and $d_D$ vanish, and differentiating (5) gives $db=0$. Hence

$$
D\cap(s=0)\subseteq\operatorname{Sing}(B).
\tag{9}
$$

If $N$ is ample, $s|_D$ cannot be nowhere zero: otherwise it would trivialize the ample line bundle $N|_D$ on the projective integral surface. A nonempty Cartier zero locus on this surface has a curve component. Thus every reverse type-B valuation under the ample hypothesis produces an actual contact curve

$$
\boxed{C'\subset D\cap(s=0)\subset\operatorname{Sing}(B).}
\tag{10}
$$

This curve need not equal the original curve $C$ of the extracted sheet. Distinguishing them is essential. The next two local arguments apply to this forced $C'$ and do not assume that it is the original centre.

## The small ordinary multiplicity obstruction

Work in the completed two-dimensional regular local ring transverse to the generic point of $C'$, after trivializing the line bundles. Write the contact equation as

$$
b=s^2+d^3h,
\qquad a=\operatorname{ord}s\ge1,
\qquad e=\operatorname{ord}d\ge1,
\qquad c=\operatorname{ord}h\ge0.
\tag{11}
$$

Suppose the initial form of $b$ is squarefree, of degree $m\in\{2,3,5\}$. If the minimum of $2a$ and $3e+c$ is attained only once, the initial form is either a square or has the repeated factor $d_e^3$. This is impossible. Equality at degree $m$ is impossible as well: $m=3,5$ are odd, and $m=2$ is less than $3e+c$.

The only possible cancellation below these degrees is therefore

$$
m=5,\qquad 2a=3e+c=4,
\qquad (a,e,c)=(2,1,1).
$$

Put $d_1=\ell$, a nonzero linear form. The degree-four cancellation gives

$$
s_2^2+\ell^3h_1=0.
$$

Unique factorization implies $s_2=\alpha\ell^2$ and $h_1=-\alpha^2\ell$ for a nonzero scalar $\alpha$. The degree-five term is

$$
2s_2s_3+\ell^3h_2+3\ell^2d_2h_1,
$$

which is divisible by $\ell^2$. It cannot be squarefree. This proves that none of the multiplicities $2,3,5$ can occur at the forced curve (10).

The argument allows $D$ to be singular along $C'$. In the sole cancellation case its multiplicity is forced to be one; no regularity of $D$ was assumed beforehand. Multiplicity four is not excluded: equality $2a=3e+c=4$ can have a squarefree sum when its leading terms do not cancel. Thus replacing $\{2,3,5\}$ by all multiplicities at most five would be unjustified.

## A normal-jet obstruction at arbitrary odd multiplicity

Retain (11), and suppose now

$$
\delta:=m-2a\in\{1,3\}.
\tag{12}
$$

The initial term $s_a^2$ must cancel, so $3e+c=2a$. In particular

$$
\operatorname{Supp}(d_e=0)\subseteq\operatorname{Supp}(s_a=0).
\tag{13}
$$

We prove the stronger inclusion

$$
\boxed{
\operatorname{Supp}(d_e=0)
\subseteq\operatorname{Supp}(b_m=0)\cap\operatorname{Supp}(s_a=0).
}
\tag{14}
$$

Blow up the transverse plane origin. With exceptional parameter $\rho$, divide (11) by $\rho^{2a}$ to obtain

$$
\rho^\delta\beta=\sigma^2+\gamma^3\theta,
\qquad
\beta|_E=b_m,
\quad \sigma|_E=s_a,
\quad \gamma|_E=d_e.
\tag{15}
$$

Suppose a tangent direction of $D$ is not a zero of $b_m$. At that point $\beta$ is a unit. After an étale extension or formal extension of the residue field, choose its $\delta$th root and replace $\rho$ by the regular parameter $x=\rho\beta^{1/\delta}$. Then

$$
\sigma^2-x^\delta\in(\gamma^3).
\tag{16}
$$

Choose an irreducible factor $\varphi$ of $\gamma$ through the point. It is not $x$: the strict transform of $D$ does not contain the exceptional divisor. On the normalization of the curve $\varphi=0$, the function $x$ is nonzero and has positive order $n$ at the chosen point. Equation (16) gives $\operatorname{ord}\sigma=\delta n/2$ there.

For $\delta=1$, differentiate (16) once with respect to $x$ and reduce modulo $\varphi$. Divisibility by $\varphi^3$ ensures that the right side still vanishes. Thus

$$
2\sigma\sigma_x=1.
$$

The regular function $\sigma_x$ would have negative order $-n/2$ on the normalization, a contradiction.

For $\delta=3$, differentiation once and twice remains zero modulo $\varphi$ and gives

$$
\sigma^2=x^3,
\qquad 2\sigma\sigma_x=3x^2,
\qquad 2\sigma_x^2+2\sigma\sigma_{xx}=6x.
$$

Eliminating $\sigma_x$ yields

$$
\sigma_{xx}=\frac{3x}{4\sigma}.
$$

Its order is $n-3n/2=-n/2$, again impossible for the restriction of a regular function. This proves (14).

If $b_m$ and $s_a$ are coprime, (14) is impossible because the positive-degree binary form $d_e$ has a zero after algebraic closure. Therefore cubic contact cannot occur at such a curve. Neither squarefreeness of $b_m$ nor smoothness of $D$ is required for this conclusion.

For an odd branch curve, canonical regularity in (6) gives $m-2a\le3$. Thus $1$ and $3$ exhaust the possible positive odd gaps. At the original reverse type-B centre the gap is exactly three by (4).

## The global exclusions and the bound

The parity criterion follows immediately from (4), without using ampleness. In particular a finite branch singular locus has no reverse type-B valuation. More generally arbitrary even generic curve multiplicities exclude the entire reverse orientation, including all its possible target representations.

For the contact criterion, assume a reverse valuation exists. Its actual companion divisor produces the curve $C'$ in (10). That curve is a component of the positive-dimensional singular locus of $B$. The first allowed condition is excluded by the small-multiplicity proof; the second is excluded by (14). This contradiction proves the criterion.

As a useful special case, suppose $N$ is ample and $B$ has only one singular curve, with coprime initial forms of $b$ and $s$ there. A hypothetical reverse valuation must originate at that curve, so its gap is three. The forced contact curve must be the same curve, and (14) excludes it. This holds at arbitrary multiplicity and does not require an ordinary tangent cone.

Under either global criterion, every retained zero transposition component on an effective residual endpoint has direct orientation $(1,2)$ rather than reverse orientation $(2,1)$. The [finite-model absorption theorem](effective-boundary-production.md#a-comparison-section-which-removes-orientation-a) then gives

$$
K_Y\le_{\mathbf Q\mathrm{-lin}}4T_+,
$$

where $T_+$ is supported over the positively marked target boundary. On its bounded marked model, choose the bounded ample divisor $J$ of that theorem. Its existing calculation gives

$$
\boxed{\frac{\operatorname{vol}(L)}{[L:F]}\le192J^3.}
\tag{17}
$$

The normalized-cover-volume theorem handles the general-type case, and the nongeneral-type normal-closure theorem handles the complementary case. Thus the source Hodge numbers and normal-closure canonical volume are uniformly bounded.

This invokes an effective residual model, not a canonical normalization of the original source. At an ordinary quintuple branch curve, the curve-blowup half-branch discrepancy is $2-5/2=-1/2$. Such a source is outside the original klt-half-branch criterion. The contact criterion nevertheless removes its reverse orientation when the stated global curve conditions hold.

## The cancellation which remains

The ordinary odd-multiplicity condition alone does not exclude reverse contact above multiplicity five. For every $r\ge3$, the transverse formal equations

$$
\begin{aligned}
d&=x,\\
s&=y^{r+1}+xy^{r-1}-\tfrac12x^2y^{r-3},\\
h&=y^{2r-4}-\tfrac14xy^{2r-6}+H_{2r-2}(x,y)
\end{aligned}
$$

give

$$
b=s^2+d^3h
=y^{2r+2}+2xy^{2r}+x^3H_{2r-2}(x,y).
\tag{18}
$$

For a sufficiently general homogeneous $H_{2r-2}$, the tangent form $x(2y^{2r}+x^2H_{2r-2})$ is squarefree of degree $2r+1$, while $\operatorname{ord}s=r-1$. Thus the exact reverse-type jet and cubic contact are locally compatible at every odd multiplicity at least seven. Their initial forms share the tangent factor $x$, exactly as (14) requires. This is a local compatibility calculation, not a projective cubic-cover realization.

The unresolved reverse sector can therefore retain ordinary quadruple contact curves, higher curves with a common branch/section tangent, or nonordinary transverse geometry. A bound for their degree, conductor, or the number of reverse source curves has not been produced. The classification (4) does not assert that their ruled companions contract crepantly, and changing the canonical generator or lower field has not been constructed.

The new global criteria remove reverse type B in the stated sectors and can be combined with the separately produced effective-model sector. General effectivity and the remaining reverse-contact geometry still prevent an unrestricted cubic or Calabi–Yau Hodge theorem.
