# Elementary transform over a smooth small curve

Date: 2026-10-27. Status: a finite modification makes the actual rank-two bundle nef on the entire exceptional inverse image of a smooth small branch curve, preserves the complete section space and tautological map, and lowers the tautological fourth power by an explicit nonnegative amount. The modification retains arbitrary evaluation ideals and rank-zero strata. Intersections with other base components remain an interaction term; this is not a general sign theorem for the original full evaluation ideal. For NC=0, a nef vector-bundle flop transform preserving the bundle on the common open set is excluded.

## The actual curve and section space

Use the bundle \(G\) and complete section space \(V=H^0(Z,G)\) from [the full evaluation-ideal analysis](general-determinant-evaluation-segre.md). Suppose a smooth negative quotient curve \(C\simeq\mathbf P^1\subset Z\) satisfies

\[
G|_C=A\oplus Q,
\qquad A=\mathcal O_C(n+1),
\qquad Q=\mathcal O_C(-1),
\qquad n=NC\ge0.
\tag{1}
\]

For a smooth branch-type curve with \(l=LC\), the [actual normal-bundle selector](general-determinant-curve-multiplicity-selection.md#a-smooth-small-branch-curve-has-no-positive-normal-summand) proves that, when \(d>16l\),

\[
N_{C/Z}=\mathcal O(-1)^{\oplus2}
\quad\text{or}\quad
N_{C/Z}=\mathcal O\oplus\mathcal O(-2).
\tag{2}
\]

Only this smooth embedded case is considered here. The selector does not establish (2) for a singular rational curve or for the selected-line contact case.

Let \(i:C\hookrightarrow Z\). Define the canonical elementary kernel

\[
\mathcal F=\ker(G\longrightarrow i_*Q).
\tag{3}
\]

The negative quotient in (1) is unique up to a nonzero scalar. Since \(H^0(C,Q)=0\), every global section of \(G\) belongs to \(\mathcal F\):

\[
H^0(Z,\mathcal F)=H^0(Z,G)=V.
\tag{4}
\]

This uses the whole complete section space, regardless of whether its actual evaluation has rank one or rank zero along \(C\), or drops rank at particular points. It makes no assertion that \(\mathcal F\) equals the actual evaluation image.

## One elementary transform

Blow up the reduced smooth curve:

\[
f:Z_1=\operatorname{Bl}_C Z\longrightarrow Z,
\qquad E=\mathbf P_C(N_{C/Z}^*),
\qquad \rho:E\longrightarrow C.
\]

Set

\[
G_1=\operatorname{im}(f^*\mathcal F\longrightarrow f^*G).
\tag{5}
\]

Locally (3) is \(\mathcal O\oplus\mathcal I_C\subset\mathcal O^2\), so (5) is \(\mathcal O\oplus\mathcal O(-E)\). Thus \(G_1\) is a rank-two vector bundle. All sections in \(V\) lift to \(G_1\), and every section of \(G_1\subset f^*G\) pushes forward to \(G\). Therefore

\[
\boxed{H^0(Z_1,G_1)=V.}
\tag{6}
\]

The two projective-bundle maps agree away from \(C\), so their tautological images \(T\) and generic degrees \(k\) agree.

Restriction to the exceptional surface gives the exact bundle sequence

\[
0\longrightarrow
\rho^*Q\otimes\mathcal O_E(1)
\longrightarrow G_1|_E
\longrightarrow\rho^*A
\longrightarrow0.
\tag{7}
\]

Write \(\xi_1=\mathcal O_{\mathbf P_{Z_1}(G_1)}(1)\). The elementary-transform calculation in [the contraction companion](general-determinant-tautological-contraction.md) gives, more generally,

\[
\xi_1^4-\xi^4
=\deg N_{C/Z}-NC-2\deg Q.
\]

Here \(\deg N_{C/Z}=-2\) and \(\deg Q=-1\), hence

\[
\boxed{\xi_1^4=\xi^4-n.}
\tag{8}
\]

For completeness, in the exact sequence

\[
0\longrightarrow G_1\longrightarrow f^*G
\longrightarrow j_*\rho^*Q\longrightarrow0,
\]

one has

\[
c_1(G_1)=f^*N-E,
\qquad
c_2(G_1)=f^*c_2(G)-f^*N\,E+j_*\rho^*c_1(Q).
\]

Substitution into \(\xi_1^4=c_1(G_1)^3-2c_1(G_1)c_2(G_1)\), together with

\[
f^*N\,E^2=-n,
\qquad E^3=2,
\qquad E\,j_*\rho^*c_1(Q)=-\deg Q=1,
\]

proves (8). This calculation concerns the actual transformed bundle; it is independent of the transverse shape of the evaluation ideal.

## The negative normal case

If \(N_{C/Z}=\mathcal O(-1)^{\oplus2}\), then \(E\simeq\mathbf P^1\times\mathbf P^1\). With the first factor the original curve,

\[
\rho^*Q\otimes\mathcal O_E(1)
=\mathcal O_{\mathbf P^1\times\mathbf P^1}(0,1),
\qquad
\rho^*A=\mathcal O(n+1,0).
\]

Both are nef. An extension of nef vector bundles is nef, as can be checked after pullback to every smooth projective curve. Equation (7) therefore proves

\[
\boxed{G_1|_E\text{ is nef}.}
\tag{9}
\]

In particular \(\xi_1\) is nef on the entire inverse image \(\mathbf P_E(G_1|_E)\), including every actual rank-zero or nonreduced base stratum there.

## The zero normal direction

Suppose \(N_{C/Z}=\mathcal O\oplus\mathcal O(-2)\). Then \(E=\mathbb F_2\). Let \(C_1\subset E\) be its negative section and let \(f_E\) be a ruling fiber. In this notation

\[
\mathcal O_E(1)=\mathcal O_E(C_1+2f_E),
\]

so (7) becomes

\[
0\longrightarrow\mathcal O_E(C_1+f_E)
\longrightarrow G_1|_E
\longrightarrow\mathcal O_E((n+1)f_E)
\longrightarrow0.
\tag{10}
\]

The first line bundle is nonnegative on every integral curve other than \(C_1\), while the second is nef. Thus the only possible non-nef restriction is \(G_1|_{C_1}\). On that section, (10) restricts to

\[
0\longrightarrow\mathcal O(-1)
\longrightarrow G_1|_{C_1}
\longrightarrow\mathcal O(n+1)
\longrightarrow0.
\tag{11}
\]

The twist of (11) by \(\mathcal O(1)\) is generated: both outer bundles are generated and the first has vanishing \(H^1\). Hence the least splitting degree in (11) is at least minus one. Consequently either \(G_1|_{C_1}\) is nef, in which case \(G_1|_E\) is nef, or

\[
G_1|_{C_1}=\mathcal O(n+1)\oplus\mathcal O(-1).
\tag{12}
\]

The normal sequence of this section is

\[
0\longrightarrow\mathcal O(-2)
\longrightarrow N_{C_1/Z_1}
\longrightarrow\mathcal O
\longrightarrow0.
\tag{13}
\]

It gives precisely the two possibilities (2). Moreover \(K_{Z_1}C_1=0\) and \(c_1(G_1)C_1=n\). Therefore the same construction applies again whenever (12) occurs, with the same integer \(n\) and the same decrement (8).

## An old exceptional layer becomes nef

The iteration does not leave unresolved negative curves on its earlier exceptional surfaces.

Suppose (12) holds and perform the next transform along \(C_1\). The restriction of the quotient \(G_1|_{C_1}\twoheadrightarrow\mathcal O(-1)\) to the subline \(\mathcal O_E(C_1+f_E)|_{C_1}=\mathcal O(-1)\) in (10) is an isomorphism. Indeed, if it were zero, that subline would map into \(\mathcal O(n+1)\) without a zero; a nonzero morphism \(\mathcal O(-1)\to\mathcal O(n+1)\) cannot have this property for \(n\ge0\).

The strict transform of \(E\) is isomorphic to \(E\), since the center is Cartier on \(E\). On this surface the next bundle is the elementary kernel of the quotient just described. Sequence (10) becomes

\[
0\longrightarrow\mathcal O_E(f_E)
\longrightarrow G_2|_{\widetilde E}
\longrightarrow\mathcal O_E((n+1)f_E)
\longrightarrow0.
\tag{14}
\]

Both outer line bundles are nef, hence so is the middle one.

The next possible negative section is disjoint from this old layer. If the new exceptional surface is \(\mathbb F_2\), its intersection with the old layer is the positive section associated to the quotient \(N_{C_1/Z_1}^*\twoheadrightarrow\mathcal O(2)\); this section is disjoint from its negative section. If the new exceptional surface is \(\mathbf P^1\times\mathbf P^1\), the negative-normal argument already makes its bundle nef. Thus all previously treated layers stay nef through subsequent steps.

## Finite termination

The local geometric input is Reid's width theorem for the two normal bundles in (2): width one is the \((-1,-1)\) case; blowing up a curve of finite width at least two replaces it by the negative section of \(\mathbb F_2\) with width one less; infinite width means that the curve moves in a local smooth scroll. See [Reid, *Minimal models of canonical 3-folds*, §5.3–5.4](https://webhomes.maths.ed.ac.uk/cheltsov/quotient/pdf/reid2.pdf). These facts apply to a smooth analytic neighborhood and do not require every successive ambient threefold to have trivial canonical bundle.

Finite width immediately gives termination, possibly earlier if (11) becomes nef.

For infinite width, let \(S\) be the local moving scroll. Its formal completion along the central fiber is \(\mathbf P^1\times\operatorname{Spf}\mathbb C[[t]]\). Blowing up \(C\) in the ambient threefold does not change \(S\), because \(C\) is Cartier on \(S\). Its new central fiber is exactly the next negative section. On \(S\), each bundle transform is therefore an elementary transform along the Cartier fiber \(t=0\), and its determinant changes by \(\mathcal O_S(-C)\).

Suppose the determinant subsystem \(W=\operatorname{im}(\bigwedge^2V\to H^0(Z,N))\) has no fixed divisor containing \(C\). Then some \(w\in W\) restricts nontrivially to \(S\). Otherwise the whole local scroll would be contained in the determinant base, forcing a divisorial base component through \(C\). After a formal trivialization of its degree-\(n\) line bundle, write

\[
w|_S=t^a\bar w,
\qquad \bar w\not\equiv0\pmod t.
\tag{15}
\]

Every iteration divides this determinant section by \(t\). If the central bundle still has splitting (12), the restriction of every determinant of sections is zero on that fiber. Thus the iteration cannot continue past \(a\) transforms: at that stage the determinant section in (15) restricts nontrivially, which forces the bundle on the central \(\mathbf P^1\) to be nef.

The actual determinant fixed divisor is supported on the specified exceptional surfaces, so the no-fixed-divisor hypothesis holds for a horizontal \(C\) not contained in that support. It permits the scroll to meet those surfaces at finitely many points.

**Proposition.** Under (1)–(2), if no fixed determinant divisor contains \(C\), the construction stops after a finite number \(h\ge1\) of transforms. On the resulting smooth projective threefold \(Z_h\), its rank-two bundle \(G_h\) satisfies

\[
\boxed{
H^0(Z_h,G_h)=V,
\qquad
\xi_h^4=\xi^4-hn,
\qquad
G_h|_{(Z_h\to Z)^{-1}(C)_{\mathrm{red}}}\text{ is nef}.
}
\tag{16}
\]

The tautological image and generic degree remain the actual \(T,k\). The inverse image in (16) is a chain of exceptional surfaces. The argument uses the actual bundle and complete sections throughout; it imposes no reducedness, ordinary-power, monomial, rank-one-cokernel, or generic rank-one hypothesis on their full evaluation ideal.

## The full residual ideal and its interaction term

Now resolve the actual tautological base ideal on \(P_h=\mathbf P_{Z_h}(G_h)\):

\[
b_h:Y\longrightarrow P_h,
\qquad
D_h=b_h^*\xi_h,
\qquad
M=D_h-F_h,
\qquad
F_h=\sum_A m_A A.
\]

The complete section space still gives \(M^4=k\deg T\). The exact full-ideal identity is

\[
k\deg T
=\xi^4-hn-\sum_A m_A
\int_A(D_h^3+D_h^2M+D_hM^2+M^3).
\tag{17}
\]

For every \(A\) whose reduced image lies in

\[
\mathbf P_{(Z_h\to Z)^{-1}(C)_{\mathrm{red}}}(G_h),
\]

its term in (17) is nonnegative by (16) and the nef-image lemma. This includes arbitrary embedded, intersecting, nonreduced, and rank-zero strata within that exceptional inverse image. If their sum is denoted \(R_C\ge0\), then

\[
\boxed{
k\deg T
=\xi^4-hn-R_C
-\sum_{A\text{ with image not contained over }C}m_AJ_A^{(h)}.
}
\tag{18}
\]

The last sum is retained exactly. It need not equal the contribution of the same supports on the original projective bundle.

The issue is already visible in one transform. Let \(\gamma=\mathbf P_C(Q)\subset\mathbf P_Z(G)\), and blow up this smooth curve. On that model the common tautological line for the elementary-transform correspondence is

\[
\widehat\xi=b^*\xi-E_\gamma.
\tag{19}
\]

For another integral curve \(\Gamma\ne\gamma\), with strict transform \(\widehat\Gamma\), one has

\[
\deg\widehat\xi|_{\overline{\widehat\Gamma}}
=\deg\xi|_{\overline\Gamma}
-\deg\bigl(\mathcal I_\gamma\mathcal O_{\overline\Gamma}\bigr)^{-1}.
\tag{20}
\]

The subtracted integer is the length of the effective intersection divisor on the normalization, with contact multiplicity. Thus a curve of nonnegative original tautological degree can acquire negative degree when it meets \(\gamma\). A base surface meeting \(\gamma\) can likewise change its restricted polarization. These supports are not contained in the exceptional inverse image, so (16) does not settle their terms in (18).

Under a genuine support-isolation hypothesis, the modification consequently supplies the desired nonpositive local correction, including all strata of the isolated full ideal. Without isolation, (18) identifies the exact remaining interaction. The construction does not prove \(k\deg T\le\xi^4\), nor does it yet prove the intrinsic inequality \(\deg s_0(I,Z)\ge2e(I)\) for every ideal supported on a \((0,-2)\) curve.

## The determinant-zero flop obstruction

The branch exception with \(l=1\) has \(n=NC=0\) and
\[
G|_C=\mathcal O_C(1)\oplus\mathcal O_C(-1).
\tag{21}
\]
By the [anti-invariant fiber theorem](general-antifiber-hilbert-selection.md), \(C\) is an actual isolated reduced \(\mathbf P^1\) fiber of the small contraction defined by the complete free \(N\)-system.

A small flop cannot turn this actual bundle into a bundle that is nef over the flopped fiber while preserving its restriction on the common open set.

**Proposition.** Work near this fiber of a small contraction \(f:Z\to Y\), with \(Y\) normal, and let \(f^+:Z^+\to Y\) be its smooth flop. Write \(C^+\) for the flopped curve, whose normal bundle is again one of the two types in (2). There is no rank-two vector bundle \(G^+\) such that
\[
G^+|_{Z^+\setminus C^+}
\simeq G|_{Z\setminus C},
\qquad
\det G^+=(f^+)^*A,
\qquad
G^+|_{C^+}\text{ is nef},
\tag{22}
\]
where \(N=f^*A\) is the contraction polarization.

**Proof.** Nefness and determinant degree zero on \(\mathbf P^1\) force
\[
G^+|_{C^+}\simeq\mathcal O_{C^+}^{\oplus2}.
\tag{23}
\]
For both allowed normal bundles,
\[
H^1\!\left(C^+,\operatorname{Sym}^jN_{C^+/Z^+}^*\right)=0
\qquad(j\ge1).
\tag{24}
\]
Indeed the symmetric power is either \(\mathcal O(j)^{\oplus(j+1)}\) or \(\bigoplus_{i=0}^j\mathcal O(2i)\). The successive discrepancies between local lifts of a trivialization in (23) are cocycles in
\[
H^1\!\left(
C^+,\operatorname{End}(\mathcal O^{\oplus2})
\otimes\operatorname{Sym}^jN_{C^+/Z^+}^*
\right).
\]
These groups vanish by (24). Compatible trivializations therefore exist on every infinitesimal neighborhood of \(C^+\). They need not be unique.

Put \(\mathcal H=f^+_*G^+\), and let \(p=f(C)=f^+(C^+)\). The \(C^+\)-adic and fiber-adic topologies are cofinal. The [theorem on formal functions](https://stacks.math.columbia.edu/tag/02OC), applied to the formal trivialization and \(f^+_*\mathcal O_{Z^+}=\mathcal O_Y\), gives
\[
\widehat{\mathcal H}_p
\simeq\widehat{\mathcal O}_{Y,p}^{\oplus2}.
\tag{25}
\]
Faithful flatness of completion makes \(\mathcal H\) locally free of rank two near \(p\). The evaluation morphism
\[
(f^+)^*\mathcal H\longrightarrow G^+
\]
is an isomorphism on the formal neighborhood, hence on a neighborhood of the fiber: its coherent kernel and cokernel vanish after completion. Properness permits shrinking the base so that this isomorphism holds over its entire inverse image.

On the common open set, \(G\) consequently agrees with \(f^*\mathcal H\). Both are locally free on the smooth \(Z\), and the omitted curve has codimension two. [Uniqueness of reflexive extension across that complement](https://stacks.math.columbia.edu/tag/0EBJ) therefore gives
\[
G\simeq f^*\mathcal H
\]
near \(C\). Its restriction to \(C\) must be \(\mathcal O_C^{\oplus2}\), contradicting (21). \(\square\)

Thus a perverse or derived flop transform that agrees with \(G\) away from the exceptional fiber cannot simultaneously be a vector bundle and remove its negative quotient with determinant pulled back from \(Y\). It must retain a non-nef fiber restriction or leave a sheaf or complex defect supported over the flopping locus. Such a defect is additional data in the evaluation algebra; the flop does not supply a nef bundle to which the full-ideal sign lemma could be applied.

This obstruction holds for both the Atiyah and the \((0,-2)\) pagoda case. It already prevents the proposed closure before any claim that smallness alone controls the other base curves meeting \(C\).
