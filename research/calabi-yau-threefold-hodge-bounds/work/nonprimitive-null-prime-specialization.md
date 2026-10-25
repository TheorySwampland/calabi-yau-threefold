# Null-prime specialization after a joint contraction

Date: 2026-10-23. Status: new deduction from effective-cycle specialization and regularity near the surviving divisors, pending separate mathematical review. A nonprimitive smoothing decreases the null-prime count if the surviving central null divisors avoid the singular locus of the contracted target. The argument needs no small factorialization of the smoothing total space. In particular, an actual joint smoothing of the sole null prime produces a globally small carried ample model.

## Result

Let $X$ be a smooth strict projective Calabi–Yau threefold in the high-volume actual minimum-selector branch, with

$$
f:X\longrightarrow Y,\qquad H=f^*A,\qquad
V=H^3=\mu_{\mathrm{mov}}(X)>48.
\tag{1}
$$

Assume every fibre of $f$ has dimension at most one, and let $e$ be its number of exceptional prime divisors. Suppose a projective crepant contraction over $Y$ factors $f$ as

$$
X\xrightarrow{g}Z\xrightarrow{h}Y,
\qquad D=h^*A,\quad H=g^*D,
\tag{2}
$$

where $Z$ is normal and canonical. The map $g$ need not be primitive and may contract additional curves. Write $P_1,\ldots,P_b$ for the exceptional prime divisors of $h$ and assume

$$
\operatorname{Supp}(P_i)\cap\operatorname{Sing}(Z)=\varnothing
\quad(1\le i\le b).
\tag{3}
$$

Let $Z\rightsquigarrow T$ be an actual projective smoothing, carrying the continued nef-big Cartier divisor $D_t$. On a sufficiently general smooth fibre, let $e_t$ be the number of exceptional primes of the full-ring morphism of $D_t$. Then

$$
\boxed{e_t\le b.}
\tag{4}
$$

If $g$ contracts exactly one prime divisor $E$, then $b=e-1$ and $e_t\le e-1$. If $e=1$, hypothesis (3) is empty and the resulting full-ring morphism is small. The result controls prime divisors, not the number of isolated small exceptional curves.

The proof applies to the continued polarization. Preservation of its actual minimum follows separately from the existing reflexive-floor transport in the nonfibred branch; it is not an input to the effective-cycle argument below.

## Specialization without a Cartier assumption

The polarization extension argument gives one relative nef-big line bundle $\mathcal D$ on the smoothing family $\pi:\mathcal Z\to\Delta$, whose positive multiples satisfy nef-big vanishing on every nearby fibre. Its full ring supplies the relative carried contraction. The central fibre of that contraction is $h$.

Let $F_{1,\eta},\ldots,F_{s,\eta}$ be the exceptional primes on the geometric generic smooth fibre. Make one finite base change defining these finitely many divisors, and let $\mathcal F_i$ be their reduced closures in the total space. These closures are integral horizontal divisors. They are flat over the base curve because their structure sheaves are torsion free over its discrete valuation ring. Each central fibre has pure two-dimensional support and a nonzero effective fundamental cycle

$$
[\mathcal F_{i,0}]=\sum_Qm_{i,Q}[Q],
\qquad m_{i,Q}\in\mathbf Z_{\ge0}.
\tag{5}
$$

Here $Q$ ranges over prime surfaces in $Z$. Purity of the support follows from the principal-ideal dimension theorem for the central parameter in the integral three-dimensional $\mathcal F_i$; finite type over the smooth base curve gives the dimension formula. Embedded structure, if present, does not create additional support outside these components.

Flatness and constancy of the Euler polynomial for the restricted line bundle imply constancy of its leading intersection coefficient. Since $F_{i,\eta}$ is null for the carried divisor,

$$
0=D_\eta^2F_{i,\eta}
=D^2[\mathcal F_{i,0}].
\tag{6}
$$

Every term on the right is nonnegative because $D$ is nef. If $h(Q)$ is a surface, then the projection formula makes that term strictly positive:

$$
D^2Q=A^2h_*Q>0.
\tag{7}
$$

Thus every component in (5) is an $h$-exceptional prime. In particular

$$
\operatorname{Supp}(\mathcal F_{i,0})
\subseteq\bigcup_{j=1}^{b}\operatorname{Supp}(P_j).
\tag{8}
$$

This support statement has not used Cartierness of the closure. If $b=0$, it already gives a contradiction for every hypothetical $F_{i,\eta}$. Hence the small-endpoint assertion follows even without the next step.

## The support condition makes the closure Cartier

By (3) and (8), every point of $\mathcal F_i$ on the central fibre lies in the smooth locus of $Z$. A flat family is smooth near a smooth point of its fibre. Its total space is therefore regular there, including after the chosen finite base change. A height-one prime in a regular local ring is principal, so $\mathcal F_i$ is Cartier near these points.

At every other central point, $\mathcal F_i$ is absent and its ideal is the unit ideal. Thus $\mathcal F_i$ is an effective Cartier divisor on a neighbourhood of the entire central fibre. Properness allows a common shrinking of the base for all the finitely many $i$. Their central restrictions are now actual effective Cartier divisors

$$
F_{i,0}=\mathcal F_i|_Z
=\sum_{j=1}^{b}m_{ij}P_j.
\tag{9}
$$

The same argument makes each $P_j$ Cartier: its support is contained in the smooth locus of $Z$. This is exactly where (3) enters. It replaces, in this scope, the primitive two-alternative factorialization argument used in the earlier finite program.

## Negative definiteness bounds the number

On the smooth generic fibre, the symmetric matrix

$$
B_{ij}=D_\eta F_{i,\eta}F_{j,\eta}
\tag{10}
$$

is negative definite. To see this, choose a sufficiently divisible general member of the carried polarization. The full-ring morphism has fibres of dimension at most one, by openness of that property from $h$. Its surface slice resolves the transverse Du Val points of the target. The restricted exceptional divisors are independent sums of components of negative-definite ADE configurations, giving (10).

Flat triple intersection for the now Cartier closures gives

$$
B_{ij}=D F_{i,0}F_{j,0}.
\tag{11}
$$

If the cycles in (9) were linearly dependent in the vector space generated by $P_1,\ldots,P_b$, the same linear combination would be a kernel vector of (11). Negative definiteness forbids this. Therefore $s\le b$, proving (4) on the geometric generic fibre and hence on a sufficiently general smooth fibre.

The proof bounds the generic count. It does not assert that every special smooth fibre has precisely the same exceptional locus.

## A controlled joint conic step

Apply this result to a joint contraction with a normal rational conic-blowup model as in [nonprimitive-conic-smoothing-hodge-cost.md](nonprimitive-conic-smoothing-hodge-cost.md). Its only contracted prime is $E$, although the relative curve rank can exceed one. The target is smooth outside its image curve $C$. Consequently (3) follows if the surviving null primes on $Z$ are disjoint from $C$.

For any actual projective smoothing in that scope, the continued polarization retains $(V,c_2H,h^0(H))$ by the usual extension and vanishing argument. The [reflexive-floor theorem](reflexive-floor-polarization-transport.md) preserves its actual minimum $V>48$ while the source remains in the nonfibred branch. Combining the individual Hodge-cost theorem with (4) gives

$$
\boxed{
\mu_{\mathrm{mov}}(T)=V,\qquad
e_t\le e-1,\qquad S(X)\le S(T)+4.
}
\tag{12}
$$

If the original high-volume selector has a single null prime, the support condition is automatic. Thus an actual joint conic smoothing gives a globally small endpoint with Hodge cost at most four, even if the original primitive exposure of that divisor had degree seven or eight.

More generally, a chain of such steps, each satisfying its current support condition and actual-smoothing hypothesis, has length at most the initial $e\le5$. If every null prime is removed by that chain, it reaches a small endpoint with total additive Hodge cost at most $4e\le20$. This is a conditional finite reduction. No assertion is made that each residual divisor admits the required joint contraction or a compact smoothing.

If a surviving null prime meets $\operatorname{Sing}(Z)$, the support argument (8) still holds, but its closure need not be Cartier there. The matrix specialization in (11) is then unavailable, and the count decrease has not been proved. This incidence with surviving divisors is a distinct remaining obstruction, in addition to existence and globalization of the joint smoothing.

The follow-up [curve-slice specialization theorem](curve-slice-null-prime-specialization.md) removes finite incidence from this obstruction. It is enough that every $h(P_j\cap\operatorname{Sing}(Z))$ is finite: a general carried surface avoids those images, and Cartierness near that surface suffices for the same negative-definite matrix argument. Thus the count decrease holds whenever the contraction removes all null primes over its chosen centre curves. Only incidence along a retained component of the same generic ADE configuration remains outside this improvement; actual smoothing existence is still required.

For the single smooth rational degree-five conic-blowup contraction of relative rank two or three, the [nonsquare transverse-family argument](degree-five-conic-null-prime-decrease.md) now removes the remaining incidence condition for the constructed nonresonant smoothing. After every finite parameter base change, the total space is rationally factorial at the generic centre; four-dimensional parafactoriality makes the required closure multiples Cartier also at the finitely many remaining points. Thus $e_t\le e-1$ even when surviving primes contain the same curve. This stronger conclusion is specific to that degree-five deformation and does not remove the incidence hypothesis for arbitrary joint contractions.

The same conclusion holds for the constructed [free smoothing of every smooth rational conic blowup with $d\le4$](free-conic-null-prime-decrease.md). Its lifted free first-order coefficient has odd valuation at every simple degenerate fibre, so it remains nonsquare over the function field of the centre after the necessary parameter base changes. The Cartier-multiple and negative-Gram argument therefore gives $e_t\le e-1$ without an incidence condition in this broader smooth conic scope as well.
