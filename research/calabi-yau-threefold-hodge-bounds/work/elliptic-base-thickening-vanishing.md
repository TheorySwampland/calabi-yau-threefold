# Elliptic base thickening and jet bound

Date: 2026-10-25. Status: two new uniform deductions, pending separate mathematical review. Semistable normal bundles give vanishing on every finite thickening, without a degree or multiplicity bound. The remaining polarized split normal bundle has at most two independent actual first jets.

## Vanishing at every multiplicity

Let $C$ be a smooth elliptic curve in a smooth Calabi–Yau threefold, let $L=H|_C$ have degree one, and suppose $N=N_{C/X}$ is semistable. Then every closed subscheme $D$ with $D_{\mathrm{red}}=C$ satisfies

$$
\boxed{H^1(D,H|_D)=0,\qquad
H^0(D,H|_D)\twoheadrightarrow H^0(C,L).}
$$

Embedded zero-dimensional structure on $C$ is allowed. Neither the minimum property nor a bound on $H[D]$ is required.

Here is an elementary justification of the needed symmetric-power vanishing. Since $\det N=\mathcal O_C$, semistability gives $H^1(N\otimes L)=0$ and $h^0(N\otimes L)=2$. The determinant of its evaluation map is nonzero: otherwise the two sections lie in a saturated line bundle of degree at least two, contradicting semistability after twisting by $L^{-1}$. That determinant has degree two. At one of its zeros $q$, a nonzero section vanishes, giving a degree-zero line subbundle $P=L^{-1}(q)\subset N$. Semistability ensures that this inclusion has no additional zero. Thus

$$
0\to P\to N\to P^{-1}\to0.
$$

Every $\operatorname{Sym}^jN^*$ consequently has a filtration by degree-zero line bundles. Twisting by $L$ kills their first cohomology, hence

$$
H^1(C,L\otimes\operatorname{Sym}^jN^*)=0\qquad(j\ge0).
$$

Filter $\mathcal O_D$ by powers of $I_C$. Each successive layer $G_j$ is a coherent quotient of $\operatorname{Sym}^jN^*$ on $C$. The quotient may have torsion at points. Nevertheless the cohomology sequence on the curve gives $H^1(C,L\otimes G_j)=0$, since its source has vanishing $H^1$ and its kernel has no $H^2$. The finite filtration proves the asserted vanishing. Applying the same argument to the positive filtration steps proves the restriction surjectivity.

For pure Cohen–Macaulay $D$, duality therefore gives $H^0(D,\omega_D(-H))=0$. Thus no thickening on this semistable support produces a determinant-$H$ Serre class. The extension of the degree-one section to each finite neighborhood does not assert its extension to a global section on $X$.

## The polarized split full-base case

Now use the actual large-volume minimum-selector setting of [the CM triple theorem](elliptic-line-cm-triple-production.md). Suppose $C$ lies wholly in the base and

$$
N_{C/X}=L\oplus L^{-1}.
$$

Then the actual first-jet image satisfies

$$
\boxed{
\dim\operatorname{im}\bigl[H^0(X,H)\to
H^0(C,N^*\otimes L)\bigr]\le2.}
$$

The target is $H^0(\mathcal O_C)\oplus H^0(L^2)$, of dimension three. Suppose all three directions occur. The Ferrand double $D_2$ with conormal $L^{-1}$ has $\chi(H|_{D_2})=1$. Its section space has dimension one or two; dimension two gives the excluded genus-two Serre ribbon. Therefore $h^0(H|_{D_2})=1$ and $h^1(H|_{D_2})=0$. Its unique section is the nilpotent section from $\mathcal O_C\subset H|_{D_2}$, and the actual constant first jet lifts it from $X$.

The other two jet directions come from actual sections vanishing on $D_2$. For

$$
W=I_{D_2}/(I_CI_{D_2}),\qquad
0\to L^{-2}\to W\to L\to0,
$$

they lift both sections of $L^2$ through $W\otimes L$. The one-point pushout construction in the cited triple theorem therefore gives an actual pure Cohen–Macaulay triple with top layer either $L^{-2}$ or $L^{-1}$. Its local modified ideal is $(x^2-ty,xy,y^2)$.

The actual constant-jet section lifts the unique section of $H|_{D_2}$ to this triple. The two top-layer possibilities give $(h^0,\chi)=(1,0)$ or $(2,1)$, respectively, so $h^1(H|_{D_3})=1$. Since $H^0(\omega_{D_2}(-H))=0$, the dual structure sequence makes the resulting Serre class generically nonzero. Its reflexive Serre sheaf has at least $r-1$ sections and degree three, contradicting [small-Serre exclusion](minimum-selector-small-serre-curve.md). This proves the jet bound.

Neither result removes every elliptic base component. The first controls all intrinsic thickening cohomology; global restriction can still fail. The second excludes the full three-dimensional actual jet space while retaining the smaller jet images.
