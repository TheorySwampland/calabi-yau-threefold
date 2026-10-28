# Core selection and the missing source bridge

Date: 2026-10-28. Baseline: d178348. The full entry was reread. This phase concentrates on zero-irregularity noncanonical cubic closures and the free/no-Francia minimum with $\lambda=\delta$. The new deductions below await separate mathematical review; no audit of unchanged inputs is added. The unrestricted Hodge-bound proposition remains unresolved.

The main new constructions are a projective pluricanonical-extension mechanism on actual rational branch curves and sublinear generic-surface-volume and RC-map-degree production from an actual nef minimum selector, including the nonfree case. These are separate source constructions. The selected RC degree still grows with the source volume, and no controlled identification of a cubic orbit pencil with the minimum-selector pencil has been made.

## A zero-irregularity sector is bounded by global extension

[zero-irregularity-cubic-centre.md](zero-irregularity-cubic-centre.md) assumes a non-Galois cubic RC subfield of $F=\mathbf C(X)$ and its $S_3$ normal closure $L$. Write the normalization over the original smooth strict CY3 as

$$
q:Z\to X,\qquad q_*\mathcal O_Z=\mathcal O_X\oplus N^{-1},
\qquad B\in|2N|.
$$

Require disjoint smooth connected curves $C_i$ such that $B$ is smooth off their union and, after their blowup, the strict branch $B_1$ is smooth, transverse to each exceptional $E_i$, and $B_1\cap E_i\to C_i$ is finite étale of degree equal to the transverse multiplicity $m_i\ge2$. Assume every centre with $m_i\ge3$ is rational; multiplicity-two centres may have arbitrary genus.

Then all $m_i$ are even, the normalized blowup $Z_1$ is smooth projective, and

$$
\boxed{R(Z,\omega_Z)=R(Z_1,K_{Z_1})=R(L).}
$$

The sources are uniformly birationally and Hodge bounded, and closure canonical volume is uniformly bounded. General-type closure and resolvent geometric genera are bounded as well. There is no restriction on $q(L)$, the number of centres, the branch degree, or the high multiplicities. Thus this genuinely reaches $q(L)=0$ and locally non-klt normalizations.

The new input is global rather than a claim of local canonicality. At a rational centre of multiplicity $m=2r\ge4$, the étale directions force

$$
N_{C/X}\simeq\mathcal O(-1)^{\oplus2},\qquad
N|_C\simeq\mathcal O(-r),\qquad
\operatorname{ord}_C(s)\ge ar
\quad(s\in H^0(X,N^a)).
$$

This vanishing absorbs every pluricanonical correction on the normalized blowup. The even stabilizer-invariant ring is the section ring of $B$ on $X$. A small klt multiple of $B$ and the supplied MMP produce a nonextracting canonical $K$-trivial projective model $T=Y_{\rm can}/H$, finite of degree three over the RC quotient. The established norm-pair bound applies.

The principal proof stays projective and uses no Albanese map. Analytic Atiyah flops provide an optional same-field canonicalization on a proper Moishezon small model; projectivity of those individual flops is not assumed. [nonklt-field-change.md](nonklt-field-change.md) independently globalizes the canonical-ring criterion for an actual smooth compact Moishezon small source model with canonical normalization. It does not produce such a model at arbitrary centres.

The theorem leaves higher-genus bad curves, tangent collisions, nonordinary branches, and point-centred defects uncontrolled. Its negative branch-line restriction is specific geometric input, not a property supplied for an arbitrary ample branch on a Picard-one source.

## Sublinear fibre and map production from the minimum

Let $X$ lie outside the fibred smooth flop class, and let $H$ be its actual integral nef-big minimum movable-volume selector. For $V=H^3\ge160000$, put

$$
m=\lfloor V^{1/4}\rfloor,\qquad
N_{\rm surf}=\left\lfloor\frac{V-12}{m(m+1)(m+2)}\right\rfloor.
$$

The final theorem in [selector-volume-deficit.md](selector-volume-deficit.md) produces an actual connected pencil, with trace exactly $H$, such that

$$
\boxed{
0<v\le V-mN_{\rm surf}(m-2)^2<10V^{3/4},
\qquad \tau\le2/m.
}
$$

Freeness is not assumed. The earlier elementary construction in the same note remains available for a free birational atomic minimum with $r=h^0(H)\ge12$; it gives the strict triple-point bound
$v\le19V/20-c_2(X)H/40+18/5$.

Independently, [minimum-degree-production.md](minimum-degree-production.md) sets

$$
N_{\rm map}=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor
$$

and produces the alternative

$$
\boxed{
h^{1,1}(X)+h^{2,1}(X)\le42
\quad\text{or}\quad
\operatorname{irr}(X)\le V-N_{\rm map}(m-2)^3\le10V^{3/4}.
}
$$

This is an actual rational map to $\mathbf P^3$, with no free-system, rank-one, or chosen-relation assumption. At least six actual high-jet sections are produced. Atomicity excludes fixed primes and a curve image; the inherited arbitrary-six-section surface-image theorem handles the surface alternative. A three-dimensional image supplies the displayed degree bound through its actual graph. No quadric relation is substituted for that theorem.

The positivity input is explicit: the inherited minimum-selector theorem bounds covering-curve degrees by $V\le27(HC)^3$ and moving-surface degrees by $H^2S\ge V$. Countable Hilbert incidence gives the required common very-general degree floors. Ein–Küchle–Lazarsfeld then gives $\epsilon(H;1)\ge V^{1/3}/3$, and Küchle's finite-$N$ theorem makes
$a^*H-(m-2)\sum E_i$ nef at the chosen points. The inherited covering-family statement is essential; a divisor/span floor alone would not justify this step. No Nagata-type conjecture is used.

A dimension count supplies the high-jet sections without assuming their ideal is generated. Old base curves, extra base, nonordinary point singularities, and normalization-conductor corrections are retained in the comparison. These are genuine selected pencils and maps in the central minimum class.

The trace remains $H$. Neither construction gives a smaller integral movable class, a uniform absolute degree, or controlled extraction/normalization of the new map. The shrinking threshold matters in the prior descent test, and iteration on the unchanged trace is not proved.

## The free first image has bounded generic defect length

[free-selector-production.md](free-selector-production.md) concerns the actual complete first image of a free nonfibred minimum:

$$
X\to Y=\operatorname{Proj}R
\xrightarrow{\nu}T=\operatorname{Proj}\mathbf C[R_1].
$$

Assume $0\le c\le2V$ and $n=r-3\ge241$. The finite birational map $\nu$ is the normalization of $T$; no Cohen–Macaulay or canonical hypothesis on $T$ is imposed. If $\ell_i$ is the generic length of $\nu_*\mathcal O_Y/\mathcal O_T$ along a prime divisorial support component, and $m_i$ is the corresponding generic **scheme** fibre length, then

$$
\boxed{\sum_i\ell_i\le9,\qquad
m_i\le\ell_i+1\le10,\qquad
\sum_i(m_i-1)\le9.}
$$

The scheme lengths include nilpotents and residue degrees. Moreover $7c>10V+180$ gives codimension-one normality, while total defect nine forces $c\le28$.

This controls the number and generic thickness of divisorial normalization defects in the growing-deficit sector. Their support degrees, curve and point defects, and the already normal endpoint remain uncontrolled. These fibre lengths are not degrees of maps to RC targets: the underlying normalization is birational.

## The two core pencils are still different

[zero-irregularity-trace.md](zero-irregularity-trace.md) makes the distinction concrete. For a $q(L)=0$ cubic closure, its connected canonical base is rational. The allowed relative canonical splitting contains uncontrolled $\mathcal O(1)$ summands. Every such summand survives relative canonical trace to the actual source orbit pencil:

$$
g_*\omega_{W/\mathbf P^1}
\simeq\mathcal O(2)\oplus\mathcal O(1)^{\oplus(p_g(F_{\rm gen})-1)}.
$$

Thus the invisible global-canonical terms are genuine generic-surface forms, not trace-killed resolution noise. This does not assert that they separately contribute to ordinary $H^3(X)$.

The exact anti-invariant Grauert–Riemenschneider sheaf is

$$
\mathscr A=N\otimes\mathcal J(X,B/2),
\qquad
u_{\rm std}=g_0^2/b,\qquad
\langle g_0^2,b\rangle\subset H^0(X,2N).
$$

Common divisors and possible composition of this actual orbit pencil must be retained. No bounded comparison of its trace with the minimum $H$ is proved.

There is a separate bounded $q=0$ sector for general-type $L$: if its **complete** canonical image is a curve and a terminal minimal model is Gorenstein, then $p_g(L)=2$ or $3$, closure volume is at most $64$ or $128$, and the actual generic source-surface volume is at most $256$ or $144$, respectively. The standard two-form pencil alone is not this complete-image hypothesis. Gorensteinness of the finite double normalization is not Gorensteinness of the minimal model.

[cubic-branch-obstruction-space.md](cubic-branch-obstruction-space.md) explains another core limitation. For ample $N$,

$$
q(L)=h^1\!\left(X,N\otimes
\bigl(\mathcal O_X/\mathcal J(X,B/2)\bigr)\right).
$$

A zero-dimensional non-klt defect therefore already has $q(L)=0$. In particular, ample isolated double-cover defects—including the Picard-one residual—have zero irregularity without being canonical. This supplies no branch-response surjectivity. The actual-cubic compatibility obstruction is additional to the deformation complex of an arbitrary double cover.

## Operations that cannot supply the missing bridge

| Completed note | New obstruction | Exact limit |
| --- | --- | --- |
| [Parity tie rigidity](parity-tie-production.md) | For a fixed quadratic extension with reduced zero and pole divisors in one section-atomic class $H$, every square-equivalent representative with reduced pole in $|H|$ is $cf$ or $c/f$. In Picard rank one this holds for every minimum-volume representative, retaining torsion. All anti-canonical-form ratios give $H$ or $2H$, and the latter half-branch operation returns $H$. | This exhausts the specified fixed cover and reflection frame, not genuinely new extensions or cubic subfields. Ratios of two anti-invariant forms may define a different pencil, but then change the quadratic extension and supply no cubic RC quotient automatically. |
| [Complete-system ratio degree](complete-system-untwisting.md) | For a supplied connected generic-curve quotient, the actual candidate $R=\mathbf C(T)(s/q)$ has degree $\sum_Q(v_Q(a^*P_q)-v_Q(a^*P_s))_+[\mathbf C(Q):\mathbf C(T)]$. Removing common contact can increase that degree; the stated discrepancy lower bound can forbid a cubic improvement. | The quotient, horizontality, and suitable numerator are inputs. No universal field or degree-decreasing operation is constructed from a branch valuation. Generic section replacement also retains its original polar class. |
| [Extracting coefficient family](cubic-map-family-production.md) | A normal projective Q-Gorenstein DVR family with reduced integral normal central intermediate source and smooth $K$-trivial generic source forces that central source already to be canonical, Cartier $K=0$, and nonextracting over $X$. | Such coefficient smoothing cannot repair an extracting intermediate cubic presentation. This concerns the intermediate normalization over the lower target, not a general-type upper closure; non-Q-Gorenstein or reducible-central families and arbitrary field changes are outside the theorem. |
| [Static Chern surplus](static-chern-production.md) | In Picard rank one, $D\equiv mH$, $S\equiv kH$, and $0<m<k$ give an exact isomorphism $H^0(X,D)\simeq H^0(S,D|_S)$, allowing torsion and singular $S$. | This is exactly the range where $D-S$ would have negative Chern degree. The dynamic section-surplus proof cannot be imported by merely increasing the primitive volume along one numerical ray. |
| [Non-cone endpoint](non-cone-endpoint-production.md) | An effective generalized numerically log-CY structure on any normal model birational to smooth $K$-trivial $X$, with nef higher-model data, forces zero boundary and canonical $K=0$. In Picard rank one that model is $X$. A conductor-bearing slc normalization component cannot dominate a smooth $K$-trivial source generically finitely. | A new reducible endpoint cannot simply retain the source birational component and attach a boundary cap. Arbitrary source-changing gluing is not excluded or produced. |
| [Trace-algebra interpolation](non-cone-endpoint-production.md) | For a finite flat cover algebra $\mathcal O\oplus E$ of degree at least three, rescaling trace-free multiplication by $\alpha q+\beta m$ is associative exactly when $\alpha=\beta^2$. The resulting universal family is isotrivial off the square-zero nonreduced fibre. | Replacing that fibre by its reduced RC support discards the nilradical carrying the required cohomology. Arbitrary tensor deformations are not ruled out; this particular interpolation produces no new CY endpoint. |

These are obstructions to specified source operations, not evidence for unbounded CY Hodge numbers. Several use genuine actual-source or actual-family data rather than formal numerical examples.

## Universal potential Kulikov production is false

[non-toroidal-completion.md](non-toroidal-completion.md) proves that

$$
\beta_{\rm top}=0,\qquad\kappa_{\rm BCOV}\ne0
\quad\Longrightarrow\quad
\text{no potential smooth projective semistable SNC Kulikov model}.
$$

This remains true after arbitrary finite base change and generic birational replacement. On an SNC Kulikov model, $\beta_{\rm top}$ equals maximum stratum overlap minus one; zero therefore forces a smooth filling and zero BCOV slope.

Every nontrivial smooth-total-space nodal CY3 germ has $\beta_{\rm top}=0$ and $\kappa_{\rm BCOV}=N/6>0$. Such germs already have reduced plt/dlt relatively $K$-trivial models. Thus the earlier missing universal dlt-to-SNC-Kulikov/toroidal step is now disproved for an entire class.

The strict toroidal production theorem remains valid under its stronger hypotheses. Direct positive nodal charge and the existing mixed nodal/potential-Kulikov completion class also remain valid. This obstruction does not bound logarithmic base complexity or settle general non-toroidal boundary charge.

## Conditional low-degree character descent

[low-degree-surface-field.md](low-degree-surface-field.md) and [its proof](low-degree-generic-map-descent.md) give a separate globalization criterion. A geometrically cyclic prime-degree complete canonical map to a geometrically uniruled image has a faithful nontrivial canonical character. Because the generic base contains all roots of unity, the deck group descends and acts on the actual source. In particular, the cyclic cubic case gives a degree-three Galois replacement of zero closure volume.

A geometric cyclic-quartic complete canonical cover with free canonical system and uniruled image is also bounded: either its order-four character is faithful and descends, or its order-two character forces $\chi\le2$ and $K^2\le18$. The analogous Klein-four character argument can leave only a symplectic kernel quotient, which is not the required uniruled field.

These hypotheses have not been produced from an arbitrary $q=0$ orbit fibre. A general section of the free birational minimum $H$ already has birational complete canonical map, so its degree is one. The character criterion is not a construction linking that minimum section to a cubic or quartic orbit surface.

## Current core diagnosis

The nef minimum now supplies a sublinear-canonical-volume pencil and an actual sublinear-degree RC map, while the cubic branch problem has a genuine global ring-extension solution on rational ordinary centres. The new map need not have degree three or controlled normal closure. The unknown step is to convert the selected image/map degree into a genuinely smaller integral source volume, or control that map's actual extraction or normalization. Merely applying qualitative boundedness in $v$, or iterating on unchanged $H$, supplies no such step.

The free/no-Francia normal endpoint, isolated or nonordinary ample-branch defects on Picard-one sources, uncontrolled relative $\mathcal O(1)$ ranks, and the fixed-cover reduced-zero tie remain. Neither $q(L)=0$ nor a bounded generic divisorial defect count removes them. Direct Hodge routes remain relevant because birational and movable-volume boundedness are stronger than the original target.

The stable-selector direct-Hochschild investigation produced no new theorem or note: its small middle Hochschild dimension is not an equation budget, and a fixed number of line-bundle generator summands still has an endomorphism algebra growing with $V$. No actual source deformation, bounded response space, or identification of the two core pencils was obtained.

The period compactification search likewise produced no new universal selector. Existing finite-type Hodge compactifications do not bound the required exponent, Hodge degree, boundary intersection, or family-lifting cover. These unchanged gaps are not counted as new production.
