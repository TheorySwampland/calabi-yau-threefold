# Twisting obstruction for a double cover and a quartic scroll

Date: 2026-10-12. Status: direct derivation for the two split-bundle constructions below; this is not a result about arbitrary Calabi–Yau threefolds.

## Result

Unbounded twisting in the most direct split projective-bundle constructions does not produce the desired counterexample.

* A double cover of \(Y_n=\mathbb P_{\mathbb P^2}(\mathcal O\oplus\mathcal O(n))\), with covering line bundle \(-K_{Y_n}\), can have a smooth Calabi–Yau resolution only if \(0\le n\le6\). For \(n>6\), every branch divisor has a forced square factor. Normalization changes the canonical bundle to the negative of a nonzero effective divisor, and every smooth resolution has no pluricanonical sections.
* Smooth anticanonical hypersurfaces in \(\mathbb P_{\mathbb P^1}(\mathcal O\oplus\mathcal O(a)\oplus\mathcal O(b)\oplus\mathcal O(c))\), with \(0\le a\le b\le c\), exist for exactly nine normalized twist vectors. Their largest twist is at most four.
* Allowing canonical singularities enlarges that nine-member list: the scroll \((0,2,2,2)\) has a general anticanonical hypersurface with a curve of transverse \(A_1\) singularities and a projective crepant resolution. Thus an isolated-singularity classification must not be advertised as a classification of every crepant-resolvable scroll hypersurface.

## Double cover over a projective plane

Use the quotient convention for projectivization. Write \(H\) for the pullback of a line of \(\mathbb P^2\), and \(\xi=c_1(\mathcal O_{Y_n}(1))\). Twisting a rank-two split bundle by a line bundle and interchanging its summands permits the normalization \(n\ge0\).

The standard projective-bundle formulas give

\[
\xi(\xi-nH)=0,\qquad
K_{Y_n}=-2\xi+(n-3)H.
\]

Choose fiber coordinates \(x,y\) with divisor classes \(\xi\) and \(\xi-nH\), respectively. The divisor \(D=(y=0)\) is the negative section, and

\[
D\simeq\mathbb P^2,\qquad \xi|_D=0,\qquad D|_D=-nH.
\]

A double cover with covering line bundle \(L=-K_{Y_n}\) is defined by \(z^2=s\), where \(s\in H^0(Y_n,2L)\). Its branch equation has the form

\[
s=\sum_{k=0}^{4} f_k\,x^{4-k}y^k,
\qquad
f_k\in H^0\bigl(\mathbb P^2,\mathcal O(6+(k-2)n)\bigr).
\]

A coefficient of negative degree vanishes identically. This immediately gives the following complete division of the twisting parameter.

| Twist | Forced branch behavior | Consequence for a general branch |
| --- | --- | --- |
| \(0\le n\le3\) | No fixed component; all coefficient line bundles are globally generated. | The branch and its double cover are smooth. |
| \(n=4,5\) | \(B=D+R\), with \(R\sim3\xi+(6-n)H\). | The branch components meet transversely along a smooth plane curve of degree \(6-n\); the cover has transverse \(A_1\) singularities there and a projective crepant resolution. |
| \(n=6\) | \(B=D+R\), with \(R\sim3\xi\). | A general \(R\) is smooth and disjoint from \(D\); the branch is smooth, though disconnected, and the connected double cover is smooth. |
| \(n>6\) | Every branch contains \(2D\). | The double-cover equation is nonnormal. Its normalization and every smooth resolution fail the Calabi–Yau canonical-bundle condition. |

For \(n=4,5,6\), the residual system \(|3\xi+(6-n)H|\) is globally generated. Restriction to \(D\) has class \((6-n)H\). For \(n=4,5\), this restriction cannot be everywhere nonzero, so the branch cannot be smooth; for a general member it cuts out the stated conic or line. For \(n=6\), its restriction is a nonzero constant, which makes the two branch components disjoint. This also explains why connectedness of the branch must not be imposed as an extra hypothesis.

### Crepant resolution at twist four or five

Let \(C=D\cap R\), and let \(f:\widetilde Y\to Y_n\) be its blowup, with exceptional divisor \(E\). The branch has multiplicity two along \(C\). Its adjusted transform is

\[
\widetilde B=f^*B-2E=-2K_{\widetilde Y},
\qquad
K_{\widetilde Y}=f^*K_{Y_n}+E.
\]

The strict transforms of \(D\) and \(R\) are smooth and disjoint. Taking their double cover therefore gives a smooth projective threefold \(\widetilde X\) with \(K_{\widetilde X}=0\). It maps crepantly to the original cover, as is also visible from the local equation \(z^2=uv\) transverse to \(C\).

The base \(\widetilde Y\) is rational and

\[
\pi_*\mathcal O_{\widetilde X}
=\mathcal O_{\widetilde Y}\oplus K_{\widetilde Y}.
\]

Serre duality gives \(H^1(\widetilde X,\mathcal O)=H^2(\widetilde X,\mathcal O)=0\). The same argument applies to the smooth covers for \(n\le3\) and \(n=6\). These constructions really do meet the strict Calabi–Yau hypotheses of the research question, within a finite twist range.

### Why normalization cannot repair a large twist

For \(n>6\), the coefficients \(f_0,f_1\) vanish, and \(s=y^2s'\). At least along the generic point of \(D\), the original cover is nonnormal. Replacing \(z\) by \(z/y\) removes the square factor and changes the covering line bundle from \(L\) to \(L-D\).

More generally, write the branch divisor as

\[
B=B_{\mathrm{odd}}+2A,
\]

where \(B_{\mathrm{odd}}\) consists of the components whose multiplicities are odd, each taken once, and \(A\) is effective. Here \(A\ge D\). The normalized double cover has line bundle \(L-A\), so its canonical bundle is

\[
K_{X^{\nu}}
=\pi^*(K_{Y_n}+L-A)
=-\pi^*A.
\]

The reduced-branch double cover of a smooth base is normal: it is a hypersurface, hence satisfies Serre's \(S_2\) condition, and is regular in codimension one. The preceding formula consequently applies globally. If the equation splits, its normalized connected components are instead birational to the rational base and cannot be Calabi–Yau either.

For an integral normalized cover, \(\pi^*A\) is a nonzero effective divisor. Thus \(H^0(X^{\nu},mK_{X^{\nu}})=0\) for all \(m>0\): the associated sheaf is a proper ideal subsheaf of \(\mathcal O_{X^{\nu}}\), and a nonzero constant does not vanish on a nonzero effective divisor. A pluricanonical section on a smooth resolution restricts over the smooth locus of \(X^{\nu}\) and extends to a reflexive pluricanonical section on the normal variety. This gives an injection into the zero space above. Hence every smooth resolution has Kodaira dimension \(-\infty\), independently of further branch singularities. This excludes arbitrary special branch choices as well as the general member.

## Quartic hypersurface over a projective line

Put

\[
F=\mathbb P_{\mathbb P^1}
\bigl(\mathcal O\oplus\mathcal O(a)\oplus\mathcal O(b)\oplus\mathcal O(c)\bigr),
\qquad 0\le a\le b\le c.
\]

Write \(M=c_1(\mathcal O_F(1))\), let \(T\) be a fiber divisor, and take coordinates \(x_0,x_1,x_2,x_3\) of classes \(M,M-aT,M-bT,M-cT\). Then

\[
-K_F=4M+(2-a-b-c)T.
\]

For \(q_0+q_1+q_2+q_3=4\), the coefficient of \(x_0^{q_0}x_1^{q_1}x_2^{q_2}x_3^{q_3}\) has degree

\[
d(q)=2-a-b-c+aq_1+bq_2+cq_3.
\]

The following argument classifies smooth anticanonical members directly from this formula.

### Restriction from the minimal section

Let \(S=(x_1=x_2=x_3=0)\simeq\mathbb P^1\). If \(a+b+c>2\), the entire section lies in every anticanonical member. Along it, the only possible nonzero normal derivatives have coefficient degrees

\[
2-b-c,\qquad 2-a-c,\qquad 2-a-b.
\]

If \(a+b>2\), all three are negative, and every member is singular along \(S\). Therefore smoothness requires \(a+b\le2\).

If \(c>2-a+3b\), every monomial avoiding \(x_3\) has negative coefficient degree. Every equation is then divisible by \(x_3\), so it cannot define a smooth connected Calabi–Yau threefold. These two elementary conditions already restrict a smooth candidate to finitely many twists.

### Exact smooth list

The possibilities for \((a,b)\) are \((0,0),(0,1),(0,2),(1,1)\).

* For \((a,b)=(0,0)\), \(c>2\) gives the fixed factor \(x_3\). Thus \(c=0,1,2\).
* For \((a,b)=(0,1)\), \(c=1\) works. For \(c=2\), the base surface \((x_2=x_3=0)\simeq\mathbb P^1\times\mathbb P^1\) is contained in every member. Its two normal derivatives are sections of bidegrees \((0,3)\) and \((1,3)\). They necessarily have a common zero, since their intersection number is three. For \(c>2\), only the derivative in the \(x_3\) direction can remain along the minimal section, and its degree is one; it must vanish somewhere. These cases cannot be smooth.
* For \((a,b)=(0,2)\), smoothness occurs for \(c=2\): along the same base surface the normal derivatives are two constant-in-the-base binary cubics, and a general pair has no common zero. For \(c>2\), only one such binary cubic survives, forcing a curve of singularities.
* For \((a,b)=(1,1)\), the fixed-factor condition gives \(1\le c\le4\). In this entire range the base locus is the minimal section, where the coefficient of \(x_0^3x_3\) is a nonzero constant for a general member. This normal derivative guarantees smoothness there.

Away from the described base locus, Bertini applies. Consequently the exact list of normalized twist vectors is

\[
\begin{gathered}
(0,0,0,0),\ (0,0,0,1),\ (0,0,0,2),\ (0,0,1,1),\ (0,0,2,2),\\
(0,1,1,1),\ (0,1,1,2),\ (0,1,1,3),\ (0,1,1,4).
\end{gathered}
\]

This agrees with the nine smooth families in [Mboya–Szendrői, Section 3.1, Table 1](https://arxiv.org/html/2210.10559v2#S3.SS1). Their additional isolated-singularity family is \((0,0,1,2)\), with three ordinary double points and a projective small resolution. The table's embedded deformation dimension is not automatically \(h^{2,1}\), a distinction the authors explicitly make.

### Restriction from a discrepancy

If a hypersurface in a smooth ambient variety has multiplicity \(m\) along a smooth center of codimension \(r\), blowing up that center gives, by adjunction,

\[
K_{\widetilde X}=f^*K_X+(r-1-m)E|_{\widetilde X}.
\]

When \(X\) is normal and the restriction supplies a divisorial valuation, a negative coefficient obstructs canonical singularities. A nonnormal \(X\) is already ineligible as a canonical model. Two balanced families illustrate the obstruction.

* On \(F(0,n,n,n)\), a monomial with total degree \(k\) in the three positive-twist variables has coefficient degree \(2+(k-3)n\). For \(n\ge3\), every equation has multiplicity at least three along the minimal section, which has ambient codimension three. The discrepancy is at most \(2-3=-1\), so a normal member is noncanonical. For \(n=2\), the quadratic normal term has constant coefficients and is generically nondegenerate. The resulting curve of transverse \(A_1\) singularities is resolved by blowing up the section; the discrepancy is zero, and the resolution is projective and crepant.
* On \(F(0,0,n,n)\), the corresponding coefficient degree is \(2+(k-2)n\). For \(n\ge3\), every equation has multiplicity at least two along the base surface \(\mathbb P^1\times\mathbb P^1\), which has ambient codimension two. Its discrepancy is at most \(1-2=-1\). In fact the hypersurface is singular in codimension one, so normality itself already fails for an integral member. At \(n=2\), the preceding smooth classification applies.

The example \(F(0,2,2,2)\) is a useful boundary case: excluding nonisolated singularities would discard an admissible crepant-resolution construction. No full classification of arbitrary canonical quartic scroll hypersurfaces is claimed here.

## A nearby unbounded construction with nonzero boundary

[Bini–Favale, *An unbounded family of log Calabi–Yau pairs*, Theorem 1 and Theorem 11](https://ems.press/content/serial-article-files/39900), construct smooth projective threefolds \(Y_n\) with a K3 divisor \(D_n\) such that

\[
K_{Y_n}+D_n=0,\qquad
e(Y_n)=-48n-46,\qquad
\kappa(Y_n)=-\infty.
\]

Their normalization step leaves a negative canonical divisor supported on the boundary, precisely the failure mechanism exposed above. They also obtain \(h^{q,0}(Y_n)=0\) for \(q\ge1\). These examples are therefore close to the target in several invariants, but their canonical bundle is not trivial. Their introduction says their decomposable-bundle double-cover method yields smooth Calabi–Yau threefolds in only finitely many cases. This paper supplies a concrete reason not to promote unbounded log Calabi–Yau Euler characteristics into a counterexample for strict Calabi–Yau threefolds.

## Remaining limitation

The projective-bundle coefficient calculation depends heavily on a split bundle and a prescribed branch or anticanonical degree. It supplies no bound for a non-split bundle, a general unpolarized threefold, or all crepant resolutions of canonical hypersurfaces in more general ambient varieties. Its contribution is to close an explicit proposed escape route and to identify the precise canonical-bundle defect that appears when the twisting parameter is pushed beyond the allowed range.
