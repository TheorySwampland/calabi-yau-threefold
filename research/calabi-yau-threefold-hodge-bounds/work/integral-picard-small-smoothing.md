# Integral Picard transport through a small smoothing

Research date: 2026-10-16. Status: new scoped deduction, pending independent mathematical review. This note identifies the exact integral transport and descent statements for an actual projective small transition. It distinguishes preservation of a line bundle and its Euler polynomial from preservation of nefness, section dimensions, and volume. A new section calculation in the existing four-node Schoen example makes the distinction explicit.

## Result

Consider

\[
X\xrightarrow{\pi}Y\rightsquigarrow Z_t,
\tag{1}
\]

where $X$ is a smooth strict projective Calabi–Yau threefold, $\pi$ is a projective small resolution, $Y$ has isolated terminal Gorenstein singularities, and $f:\mathcal Y\to\Delta$ is a flat projective analytic smoothing with central fiber $Y$ and smooth strict Calabi–Yau fibers $Z_t$ for $t\ne0$.

For a sufficiently small disc, specialization is an isomorphism

\[
\operatorname{sp}:H^2(Y,\mathbf Z)
\xrightarrow{\sim}H^2(Z_t,\mathbf Z)
\tag{2}
\]

of full abelian groups, including torsion. The local monodromy on $H^2(Z_t,\mathbf Z)$ is the identity. Moreover the restriction maps identify

\[
\operatorname{Pic}(\mathcal Y)
\xrightarrow{\sim}\operatorname{Pic}(Y)
\xrightarrow{\sim}\operatorname{Pic}(Z_t).
\tag{3}
\]

Here the total-space Picard group is the analytic Picard group; the fiber Picard groups agree with their algebraic Picard groups by GAGA. Thus an arbitrary specified line bundle $H$ on a named smooth fiber extends to an actual line bundle $\mathcal L$ on the original analytic family, without a positive tensor power or a finite base change. Its central restriction $L$ and its pullback $D=\pi^*L$ are Cartier.

Pullback to the small resolution has the exact image

\[
\pi^*\operatorname{Pic}(Y)
=\{D\in\operatorname{Pic}(X):
D\cdot C=0
\text{ for every irreducible exceptional curve }C\}.
\tag{4}
\]

The quotient $\operatorname{Pic}(X)/\pi^*\operatorname{Pic}(Y)$ is torsion-free. In particular the inclusion is saturated, torsion line bundles are transported exactly, and a primitive class modulo torsion on the smoothing stays primitive modulo torsion on $Y$ and on $X$.

For every integer $m$,

\[
\chi(X,D^{\otimes m})
=\chi(Y,L^{\otimes m})
=\chi(Z_t,H^{\otimes m}),
\tag{5}
\]

and consequently

\[
D^3=L^3=H^3,\qquad
c_2(X)\cdot D=c_2(Z_t)\cdot H.
\tag{6}
\]

If $H$ is nef and big, $L$ and $D$ are big. They need not be nef. Neither equality of section dimensions nor equality of volumes follows from (5)–(6).

## Integral local topology

A terminal Gorenstein threefold singularity is an isolated cDV hypersurface singularity. For an isolated complex hypersurface singularity of complex dimension three, its link $K_p$ is simply connected and its Milnor fiber $F_p$ has the homotopy type of a finite bouquet of three-spheres. These statements are integral: see Milnor, *Singular Points of Complex Hypersurfaces*, Theorem 5.2 and Theorem 6.5 ([publisher edition](https://doi.org/10.1515/9781400881819)). The same local input is recorded for transitions in [Rossi, Theorem 2.5](https://arxiv.org/pdf/1001.0457#page=9).

Thus

\[
H^1(K_p,\mathbf Z)=0,\qquad
H^1(F_p,\mathbf Z)=H^2(F_p,\mathbf Z)=0.
\tag{7}
\]

These conclusions apply to the local smooth fibers of the given smoothing, even when its parameter is ramified or tangent to a discriminant in a larger deformation space. A small smooth deformation of an isolated hypersurface singularity has this Milnor topology.

Choose disjoint Milnor neighborhoods and let $U$ be their common exterior. The original central pieces are cones on $K_p$, and the nearby pieces are $F_p$. Ehresmann trivialization identifies the exteriors over the whole disc. The two Mayer–Vietoris sequences give

\[
\begin{aligned}
H^2(Y,\mathbf Z)
&\simeq\ker\left[
H^2(U,\mathbf Z)\longrightarrow
\bigoplus_pH^2(K_p,\mathbf Z)\right],\\
H^2(Z_t,\mathbf Z)
&\simeq\ker\left[
H^2(U,\mathbf Z)\longrightarrow
\bigoplus_pH^2(K_p,\mathbf Z)\right].
\end{aligned}
\tag{8}
\]

The identifications use only the integral vanishings (7). They discard neither torsion nor a finite index. This proves (2).

A collapse map $c_t:Z_t\to Y$ can be chosen to be the identity on the exterior, to collapse the interior of each Milnor fiber to its singular point, and to map a boundary collar into the corresponding cone. It has degree one. Its pullback realizes (2), and therefore preserves triple products of degree-two classes.

## Local monodromy

The exterior family is a bundle over the unpunctured disc and can be trivialized there. Its monodromy is isotopic to the identity. Restriction

\[
H^2(Z_t,\mathbf Z)\hookrightarrow H^2(U,\mathbf Z)
\tag{9}
\]

is injective by (8), and is compatible with monodromy. Hence monodromy on the entire left-hand group is the identity, including its torsion subgroup.

This is an integral conclusion on $H^2$. It says nothing comparable about $H^3$: Picard–Lefschetz monodromy on the vanishing three-cycles can be nontrivial.

In particular, no ramified cover $t=s^r$ is needed to make a prescribed Picard class single-valued around this isolated cDV degeneration. Such a cover, if used for a separate construction, does not explain or repair an index in (2); there is no such index.

## An actual family line bundle

The singularities of $Y$ are rational. Thus $R^i\pi_*\mathcal O_X=0$ for $i>0$, and

\[
H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0.
\tag{10}
\]

The analogous vanishings hold for the smooth fibers. The exponential sequence consequently identifies each fiber Picard group with its integral second cohomology, including torsion.

One can see directly that these classes are represented by line bundles on the analytic total space, without stopping at a formal extension. Grauert's theorem gives

\[
R^1f_*\mathcal O_{\mathcal Y}
=R^2f_*\mathcal O_{\mathcal Y}=0.
\tag{11}
\]

The exponential sequence on $\mathcal Y$ then identifies

\[
R^1f_*\mathcal O_{\mathcal Y}^{*}
\simeq R^2f_*\mathbf Z.
\tag{12}
\]

By the preceding local topology, the right-hand sheaf is the constant sheaf with fiber $H^2(Y,\mathbf Z)$. The fibers are connected and reduced, so $f_*\mathcal O_{\mathcal Y}^{*}=\mathcal O_\Delta^*$. The low-degree Leray sequence for $\mathcal O^*$ gives

\[
\operatorname{Pic}(\Delta)\longrightarrow
\operatorname{Pic}(\mathcal Y)\longrightarrow
H^0(\Delta,R^1f_*\mathcal O_{\mathcal Y}^{*})
\longrightarrow H^2(\Delta,\mathcal O_\Delta^*).
\tag{13}
\]

Both outside groups vanish: the disc is contractible and Stein, so its exponential sequence and Cartan's theorem give $\operatorname{Pic}(\Delta)=H^2(\Delta,\mathcal O_\Delta^*)=0$. Combining (12)–(13) proves (3). The extended class restricts to the specified line bundle itself, including its specified torsion component.

This also explains uniqueness up to isomorphism on the disc. Over a more general base, tensoring by a line bundle pulled back from the base produces the usual ambiguity.

## Descent from the resolution

Over a cDV point admitting a smooth small resolution, the reduced exceptional fiber is a connected tree of rational curves. Its integral first cohomology vanishes, and its second cohomology is freely generated by the components; see [Rossi, Theorem 4.1 and the calculation (18)](https://arxiv.org/pdf/1001.0457#page=14).

Proper base change gives $R^1\pi_*\mathbf Z=0$ and identifies $R^2\pi_*\mathbf Z$ with the skyscraper sheaf whose fiber over $p$ is $H^2(\pi^{-1}(p),\mathbf Z)$. The low-degree Leray sequence is therefore

\[
0\longrightarrow H^2(Y,\mathbf Z)
\xrightarrow{\pi^*}H^2(X,\mathbf Z)
\xrightarrow{\deg}
\bigoplus_{p,j}\mathbf Z
\longrightarrow H^3(Y,\mathbf Z).
\tag{14}
\]

The degree map evaluates on each exceptional irreducible curve. Using the exponential-sequence identifications on $X$ and $Y$ proves (4). A divisor with zero degree on all exceptional curves descends as a line bundle immediately; no numerical-to-Cartier multiple is needed.

The quotient of the middle group by the image of $\pi^*$ is a subgroup of the free group in (14), so it is torsion-free. This proves saturation. Every torsion line bundle has zero exceptional degrees, so

\[
\operatorname{Pic}(X)_{\mathrm{tors}}
\simeq\operatorname{Pic}(Y)_{\mathrm{tors}}
\simeq\operatorname{Pic}(Z_t)_{\mathrm{tors}}.
\tag{15}
\]

This statement concerns Picard groups and $H^2$. It does not assert that the subgroup generated by exceptional curve classes in integral $H_2(X,\mathbf Z)$ is primitive; that is a different integral question.

## Polynomial and section

For $D=\pi^*L$, projection formula and rationality of the singularities give

\[
R\pi_*(D^{\otimes m})\simeq L^{\otimes m}
\tag{16}
\]

for all integers $m$. Thus all cohomology groups on $X$ and $Y$ in (16) agree. Flatness of the family line bundle preserves its Euler characteristic, proving (5). Smooth Calabi–Yau Riemann–Roch on $X$ and $Z_t$ reads

\[
\chi(mD)=\frac{D^3}{6}m^3+\frac{c_2(X)D}{12}m,
\qquad
\chi(mH)=\frac{H^3}{6}m^3+\frac{c_2(Z_t)H}{12}m.
\tag{17}
\]

Equality for all $m$ proves both numerical identities in (6). In particular the second-Chern pairing is preserved on this descended sublattice even though the threefolds undergo a topology change.

Now assume the named smooth-fiber class $H$ is nef and big. Kawamata–Viehweg vanishing gives $h^0(Z_t,mH)=\chi(Z_t,mH)$ for every positive integer $m$ on that fiber. Semicontinuity, applied separately to each $m$, implies that the generic value in the connected family is this same Euler characteristic and that

\[
h^0(Y,mL)=h^0(X,mD)
\ge \frac{H^3}{6}m^3+\frac{c_2(Z_t)H}{12}m.
\tag{18}
\]

It follows that $L,D$ are big and

\[
\operatorname{vol}_Y(L)=\operatorname{vol}_X(D)\ge H^3.
\tag{19}
\]

If the central $L$ is also nef, vanishing applies on $Y$ or on $X$, and equality holds in (18)–(19). In the absence of nefness, the Euler polynomial (17) is still fixed, while the section function and volume can increase.

## Exact section jump in the four-node example

Use the actual projective small transition of [nodal-polarization-transport-failure.md](nodal-polarization-transport-failure.md). Retain its notation: $S_0$ is the rational elliptic surface, $F$ its fiber class, $C$ a $(-2)$-curve which is a component of one fiber, and $A=H+F$ is very ample. The other rational elliptic surface is $T$, with very ample $A_T$. On the four-node central fiber

\[
Y=S_0\times_{\mathbf P^1}T
\]

there are Cartier classes

\[
M=p_1^*A+p_2^*A_T,\qquad
E=p_1^*C=C\times T_a,\qquad
L=M+E.
\tag{20}
\]

The surface $E$ lies in the smooth locus and is the product of $\mathbf P^1$ with a smooth elliptic curve. On a ruling $\gamma\subset E$ one has $M\gamma=1$, $E\gamma=-2$, and $L\gamma=-1$. Nearby, the class $L_t$ is very ample, with

\[
L_t^3=126,\qquad c_2(Z_t)L_t=72,\qquad
h^0(Z_t,mL_t)=21m^3+6m\quad(m>0).
\tag{21}
\]

The following argument computes the central section function exactly. If an effective divisor in $|mL|$ contains $E$ with coefficient $r$, remove that component and intersect with a general ruling of $E$. The remaining effective divisor does not contain the ruling and therefore has nonnegative intersection with it. Consequently

\[
-m+2r\ge0,\qquad r\ge\lceil m/2\rceil.
\tag{22}
\]

Set $k=\lfloor m/2\rfloor$. Factoring this mandatory component identifies sections of $mL$ with sections of

\[
Q_m=mL-\lceil m/2\rceil E=mM+kE
=p_1^*(mA+kC)+p_2^*(mA_T).
\tag{23}
\]

The surface class $mA+kC$ is nef. Its degree on $C$ is $m-2k\ge0$, while its degree on any other irreducible curve is positive, since $A$ is ample and distinct curves have nonnegative intersection with $C$. Thus $Q_m$ is nef. Its positive cube makes it big, and its pullback to the small resolution is likewise nef and big.

The intersection numbers are

\[
M^3=126,\qquad M^2E=6,\qquad ME^2=-6,\qquad E^3=0,
\qquad c_2(X)M=72,\qquad c_2(X)E=0.
\tag{24}
\]

Here $M|_E$ has degrees $1$ and $3$ on the two factors, while $E|_E$ has degree $-2$ on the rational factor and degree zero on the elliptic factor. The Chern equality $c_2(X)E=0$ also follows from adjunction: $e(E)=K_E^2=0$.

Apply vanishing and Riemann–Roch to the pullback of $Q_m$, and use (16). This gives

\[
\boxed{
h^0(Y,mL)=h^0(X,m\pi^*L)
=21m^3+6m+3m\left\lfloor\frac{m^2}{4}\right\rfloor
}
\qquad(m>0).
\tag{25}
\]

For example,

\[
h^0(Z_t,2L_t)=180,\qquad
h^0(Y,2L)=h^0(X,2\pi^*L)=186.
\tag{26}
\]

The asymptotic jump is also exact. The rational class

\[
P=M+\tfrac12E
=p_1^*(A+\tfrac12C)+p_2^*A_T
\tag{27}
\]

is nef, by the same curve test, and is big. For even divisible $m$, the fixed divisor in $|mL|$ is exactly $\tfrac m2E$: the residual $mP$ has a basepoint-free multiple by the basepoint-free theorem. Hence $L=P+\tfrac12E$ is its divisorial Zariski decomposition, and (24) or (25) gives

\[
\boxed{
\operatorname{vol}(L)=\operatorname{vol}(\pi^*L)
=P^3=\frac{261}{2}
=126+\frac92.
}
\tag{28}
\]

Meanwhile $L^3=(\pi^*L)^3=126$ and the Euler polynomial is still $21m^3+6m$. Thus preservation of the cube and Chern pairing does not preserve volume for the resulting big nonnef class.

## Algebraic base change

The no-base-change assertion in (3) is local on the analytic disc. Its algebraic versions require the following distinctions.

* Over a complete local base $\mathbf C[[t]]$, the central line bundle extends uniquely through the infinitesimal thickenings because $H^2(Y,\mathcal O_Y)=0$ and $H^1(Y,\mathcal O_Y)=0$. Projective Grothendieck existence realizes the formal bundle. No multiple is introduced.
* Over an algebraic curve, the relative Picard functor is étale at these classes. An étale neighborhood of the marked point realizes the branch selected by the central class. This may be needed to express an analytic-local section algebraically on a chosen Zariski neighborhood; it is unramified at the cDV central point.
* On a larger connected algebraic base curve, global monodromy can permute the line-bundle classes. A finite étale cover kills it. Indeed a fixed relative ample class $A$ is monodromy-invariant, and the intersection form $q_A(u,v)=Auv$ is negative definite on $A^\perp$ by Hodge–Riemann. Its integral isometry group is finite. The action on the finite torsion subgroup, and the possible maps from the free part to that torsion subgroup, add only a finite group.

The local inertia around the isolated cDV fiber is already trivial by (9). Consequently the last cover extends unramified across this central point. It serves global monodromy, not local Cartier divisibility.

Once a relative Picard section is defined over a smooth complex algebraic curve, the obstruction to representing it by an actual line bundle lies in $H^2_{\mathrm{\acute et}}(C,\mathbf G_m)$, which is zero. See [Stacks Project, Section 59.68](https://stacks.math.columbia.edu/tag/03RH) and [Tsen's theorem, Lemma 59.67.11](https://stacks.math.columbia.edu/tag/03RF). Thus no further extension or positive tensor power is required to remove a Brauer obstruction in this setting.

A finite function-field extension used to select a component of a Hilbert or birational-model parameter space is a different operation. It can be useful for that selection even when the original Picard class is already single-valued. Such a construction should not be described as a necessary local monodromy or Cartier-index correction for (1).

## Canonical divisorial comparison

The smoothing argument (7)–(13) uses the isolated hypersurface topology, not smallness of the resolution. It therefore applies also to isolated Gorenstein canonical hypersurface threefold singularities, and more generally isolated complete intersection singularities, assuming the same $H^1(\mathcal O)$ and $H^2(\mathcal O)$ vanishings. A crepant resolution can be divisorial. Once a line bundle $L$ on $Y$ is given, rationality of canonical singularities still proves (16), and the cube, Chern-pairing, and Euler identities follow.

Canonical singularities in general need not have the required local topology. For an isolated smoothing with $H^1(K_p,\mathbf Z)=0$, put

\[
V=\bigoplus_pH^2(F_p,\mathbf Z),\qquad
W=\bigoplus_pH^2(K_p,\mathbf Z),
\qquad
a:H^2(U,\mathbf Z)\to W,\quad b:V\to W.
\tag{29}
\]

Mayer–Vietoris gives an exact obstruction sequence

\[
0\longrightarrow H^2(Y,\mathbf Z)
\longrightarrow H^2(Z_t,\mathbf Z)
\longrightarrow
\{\beta\in V:b(\beta)\in\operatorname{im}a\}
\longrightarrow0.
\tag{30}
\]

The last map is restriction to the Milnor pieces. In particular a class specializes from a central Cartier class, under the exponential-sequence hypotheses, exactly when its restrictions to all $F_p$ vanish. Killing monodromy does not force these restrictions to vanish.

Two projective Fano comparisons make the scope concrete; they are not asserted to be Calabi–Yau examples.

* [Jahnke–Radloff, Example 2.2](https://arxiv.org/pdf/math/0601769#page=4) degenerate a smooth quadric surface to the quadric cone. Taking the product with $\mathbf P^1$ gives a threefold with a nonisolated canonical Gorenstein singular locus. Local monodromy interchanges the quadric rulings. A quadratic base change kills that action, but an individual ruling still does not extend as a central Cartier class. The central Cartier image is generated by the sum of the two rulings and the external factor, so no positive multiple of a class with unequal ruling coefficients is in this image.
* [Jahnke–Radloff, Example 2.3](https://arxiv.org/pdf/math/0601769#page=5) give the projective cone over the anticanonically embedded degree-six del Pezzo surface. It has one isolated canonical Gorenstein point and Picard rank one, but smooths either to $\mathbf P(T_{\mathbf P^2})$, of Picard rank two, or to $(\mathbf P^1)^3$, of Picard rank three. Thus isolated canonical Gorenstein singularities alone do not imply (2).

For the actual small cDV transition (1), the obstruction group in (30) is zero. The remaining obstruction to transporting a useful bounded nef class is therefore positivity and section growth, rather than torsion, local monodromy, or a hidden Cartier multiple.
