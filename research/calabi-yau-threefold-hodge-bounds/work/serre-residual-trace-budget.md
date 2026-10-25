# Residual trace controls the Serre Cartier defect

Date: 2026-10-25. Status: new residual-scheme and local-type deductions, pending separate mathematical review. The residual intersection pays for a precise non-Cartier trace scheme and for the sum of the Cohen–Macaulay types of the non-lci Serre points. Zero residual restores both curve hypotheses of the plane-net theorem without a generator or evaluation-rank hypothesis. At isolated coordinate-base points the paired residuals agree, and the canonical residue ranks give an exact classification of the first unresolved point types. These facts do not by themselves bound the intersection cost of an arbitrary Cartierization.

## Setup

Retain the actual free-selector spinor setting and its exact nonnegative budget. Write

$$
V=H^3,\quad c=c_2(X)H,\quad W=2\alpha e,
\quad a=Hc_2(E),\quad t_E=c_3(E),
$$

$$
a-t_E=W/2+\bar z_E,\qquad
b-t_F=W/2+\bar z_F,
$$

$$
W+\bar z_E+\bar z_F+4s+4\zeta+6B
=2V-c+48+6\gamma.
\tag{1}
$$

Assume the chosen general compatible section of $E$ has a **full integral** Cohen–Macaulay Serre curve $C$. Thus it has no additional null component. This is the curve scope of the [Cartier plane-net theorem](cartier-serre-net-ratio-bound.md), but neither Cartier containment nor invertibility of its coordinate ideal is imposed initially.

Choose an integral determinant surface $S=(p_{12}=0)$ through $C$, and the compatible complete intersection

$$
\mathcal W=(p_{12},p_{13})\subset X.
$$

The source has no common prime divisor for these two sections, so they form a regular sequence. Let $R_C$ be the residual curve to $C$ in $\mathcal W$. The [established linkage construction](minimum-selector-mixed-linkage-budget.md#compatible-plane-and-complete-intersection) gives a proper residual intersection and

$$
0\longrightarrow\omega_C\longrightarrow\mathcal O_C(2H)
\longrightarrow\mathcal O_{Z_C}(2H)\longrightarrow0,
\qquad Z_C=C\cap R_C,
$$

$$
\ell(Z_C)=a-t_E=W/2+\bar z_E.
\tag{2}
$$

There are $W/2$ ordinary moving intersections outside the coordinate base. At those points $C$ is smooth, the containing surface is smooth along it, and the local residual length is one. All subsequent defect counts exclude these ordinary points. The argument takes place on the actual full integral curve upstairs; it does not assign its local intersections to a possibly nonintegral opposite full curve through an unproved Stein comparison.

## The non-Cartier trace scheme

Put $M=I_{C/S}$. It is a torsion-free rank-one maximal Cohen–Macaulay module on the integral Gorenstein surface $S$. Locally set $g=p_{13}$ and

$$
N=(g):M=I_{R_C/S}.
$$

For every $h\in N$, multiplication by $h$ on $M$ factors through the free module $\mathcal O_S$:

$$
M\xrightarrow{\phi_h}\mathcal O_S\xrightarrow{\times g}M,
\qquad \phi_h(m)=hm/g.
\tag{3}
$$

The first map is defined because $hM\subseteq(g)$ and $S$ is integral. Moreover $g\in M$ and $\phi_h(g)=h$. The inclusion $M\hookrightarrow\mathcal O_S$ itself is another module homomorphism. Consequently

$$
\boxed{M+N\subseteq\operatorname{tr}(M),}
\tag{4}
$$

where $\operatorname{tr}(M)$ is the sum of the images of all homomorphisms $M\to\mathcal O_S$.

For a torsion-free rank-one module over a local domain, trace equal to the unit ideal is equivalent to freeness. Indeed, a unit in the trace gives a homomorphism and an element whose pairing is a unit. This splits off a free rank-one summand; the remaining summand has rank zero and must vanish by torsion-freeness. Thus the trace scheme is supported exactly where $C$ fails to be Cartier on $S$.

Equation (4) gives a quotient of the residual-intersection algebra, and hence

$$
\boxed{\ell\left(\mathcal O_C/
\operatorname{tr}(I_{C/S})\mathcal O_C\right)\le\bar z_E.}
\tag{5}
$$

The moving intersections removed in (2) contribute zero to the left side, since $M$ is free there. This is a bound on the scheme defined by the trace ideal, including its nonreduced length, rather than merely a bound on the number of bad points.

The factorization (3) also gives

$$
\boxed{N\cdot\operatorname{Ext}_S^i(M,L)=0
\quad(i>0)}
\tag{6}
$$

for every coherent module $L$. Multiplication by $h$ factors through a free module in the first argument of Ext. Thus the same residual ideal annihilates all the positive Ext obstructions of the non-Cartier ideal.

There is an intrinsic curve version. The image of the first map in (2), after locally trivializing $2H$, is a canonical ideal contained in $\operatorname{tr}(\omega_C)$. Therefore

$$
\ell\bigl(\mathcal O_C/\operatorname{tr}(\omega_C)\bigr)
\le\bar z_E.
\tag{7}
$$

The trace is a unit exactly at the Gorenstein points. A Cohen–Macaulay codimension-two curve in a smooth threefold is Gorenstein exactly when it is lci. Unlike (5), the intrinsic form (7) also makes sense on the integral Stein curve when null components are retained, using its established canonical embedding into $2\overline H$.

## Type-weighted residual cost

The actual residual intersection supplies a stronger point-count inequality. Let $p\in C$ be non-lci, and put

$$
q_p=\mu(I_{C,p}),\qquad
\tau_p=\operatorname{type}(\mathcal O_{C,p})=q_p-1.
$$

The last equality follows from the minimal Hilbert–Burch resolution in the regular local threefold ring $R=\mathcal O_{X,p}$. All entries of its $q_p\times(q_p-1)$ matrix lie in $\mathfrak m_p$, so its maximal minors give

$$
I_{C,p}\subseteq\mathfrak m_p^{q_p-1}.
\tag{8}
$$

The residual curve must pass through $p$. Otherwise $\mathcal W=C$ locally and $C$ would be a complete intersection there. Set $A_R=R/I_{R_C,p}$. This local ring has dimension one. Its successive quotients $\mathfrak m^iA_R/\mathfrak m^{i+1}A_R$ are nonzero for every $i\ge0$: otherwise Nakayama's lemma would make a power of its maximal ideal zero, contradicting its dimension. By (8),

$$
\begin{aligned}
\ell\bigl(R/(I_{C,p}+I_{R_C,p})\bigr)
&\ge\ell(A_R/\mathfrak m^{q_p-1}A_R)\\
&\ge q_p-1=\tau_p.
\end{aligned}
\tag{9}
$$

All these points are outside the ordinary smooth moving intersections. Summing yields

$$
\boxed{\sum_{p:\ C\text{ non-lci at }p}
\operatorname{type}(\mathcal O_{C,p})\le\bar z_E.}
\tag{10}
$$

In particular, there are at most $\lfloor\bar z_E/2\rfloor$ non-lci points.

For a Serre quotient $0\to R\xrightarrow{s}E_p\to I_{C,p}\to0$, let $\epsilon_p$ be one if $s$ has nonzero residue in $E_p/\mathfrak m_pE_p$, and zero otherwise. Reduction modulo $\mathfrak m_p$ gives

$$
q_p=\mu(E_p)-\epsilon_p,
\qquad
\tau_p=\mu(E_p)-1-\epsilon_p.
\tag{11}
$$

Thus a primitive section at a hull point with $\mu(E_p)\ge4$ consumes at least $\mu(E_p)-2$ residual units. A section with zero residue consumes at least $\mu(E_p)-1$ whenever its curve is non-lci. In particular, higher generator number is paid with its full local Cohen–Macaulay type, not just one unit per point.

## Zero residual restores the curve hypothesis

If $\bar z_E=0$, (5) makes $C$ Cartier on $S$ everywhere. The restricted coordinate ideal is invertible as well.

Indeed, outside $R_C$ one has $I_C=(p_{12},p_{13})$. Write $p_{14}=A p_{12}+B p_{13}$. The Plücker identity and the Koszul syzygy of the regular sequence $(p_{12},p_{13})$ show, on $C$, that the three surviving coordinates have the form

$$
(p_{23},p_{24},p_{34})=(u,Bu,-Au).
\tag{12}
$$

Thus their ideal is principal. Its generator is a nonzerodivisor because $C$ is integral and not a coordinate-base component. If $\bar z_E=0$, the only residual intersections are the ordinary moving points, where the coordinate ideal is the unit ideal. Therefore it is invertible on all of $C$.

Consequently, for the larger-degree full integral Serre curve,

$$
\boxed{\bar z_E=0\quad\Longrightarrow\quad
\text{both geometric curve hypotheses of the }7/4\text{ theorem hold}.}
\tag{13}
$$

No canonical-generation, three-generator, or evaluation-rank hypothesis is needed for this implication. It is a conditional application of the existing net theorem; it does not produce a relation with zero residual.

## Isolated-point residue classification

The [accepted paired point-torsion identity](minimum-selector-mixed-linkage-budget.md#point-torsion-identity) is

$$
Q_E^{(0)}=T_F,\qquad Q_F^{(0)}=T_E,
\qquad T_E=\mathcal Ext_X^1(E,\mathcal O_X).
\tag{14}
$$

At an isolated coordinate-base point, both canonical cokernels are finite. Put

$$
b_E=\mu(E_p)-2,\qquad b_F=\mu(F_p)-2,
$$

and let $r_E,r_F$ be the residue ranks of the respective canonical evaluations. A minimal length-one resolution gives $\mu(T_E)=b_E$, including $b_E=0$ for a free hull. Tensoring the evaluation quotient with the residue field therefore gives

$$
\boxed{r_E=b_E+2-b_F,\qquad
r_F=b_F+2-b_E,\qquad
r_E+r_F=4,\qquad |b_E-b_F|\le2.}
\tag{15}
$$

Some useful point types are:

| Hull generator numbers | Canonical residue ranks | Curve issue |
| --- | --- | --- |
| $(3,2)$ | $(3,1)$ | The nonfree hull is generated; a general partner section avoids the point. |
| $(3,3)$ | $(2,2)$ | Both Serre curves are lci and can be Cartier on the determinant surface; their coordinate ideals need not be invertible. |
| $(4,2)$ | $(4,0)$ | A generated four-generator hull is paired with rank-zero evaluation on a free hull. |
| $(4,3)$ | $(3,1)$ | One curve is intrinsically non-lci; the three-generator partner has too few residue sections for primitive determinant containment. |
| $(4,4)$ | $(2,2)$ | Both primitive Serre curves are non-lci. |

Interchanging the hulls interchanges the rows' two entries. At a coordinate-base point both hulls cannot be free with residue rank two, since a determinant would then be a unit.

The second row genuinely enlarges the Cartier sector. For a three-generator hull with residue rank at least two, choose independent canonical residues $e_3,e_2$ and write the relation as $(u,v,w)$. Then $I_C=(u,v)$ and their determinant is a primitive generator $u$ of that ideal. Thus $C$ is Cartier on the corresponding surface, even though the four canonical sections do not generate the hull. The remaining coordinate-ideal issue is precisely the torsion-free-envelope interface.

In contrast, $\mu(E_p)\ge4$ gives $\mu(I_{C,p})\ge3$ by (11). Such a curve cannot be Cartier on any hypersurface through it: Cartier containment in a Cartier hypersurface of the smooth threefold would make it lci. If $\mu(E_p)=3$ but $r_E=1$, every second canonical section is proportional to the first modulo the maximal ideal, so its determinant lies in $\mathfrak m_pI_C$ and is not a primitive generator combination. A free hull with residue rank zero has the same determinant-subsystem failure.

## The four-generator paired format

If canonical evaluation generates a four-generator hull at $p$, its minimal presentation is

$$
0\longrightarrow R^2\xrightarrow{\phi}R^4\longrightarrow E_p\longrightarrow0.
\tag{16}
$$

The opposite hull is free; its canonical evaluation is $\phi^{\mathsf t}$ and has residue rank zero. The coordinate ideal is $I_2(\phi)$, primary to the maximal ideal. Signed complementary minors form the skew Plücker matrix, and the corresponding Buchsbaum–Rim complex has ranks $(2,4,4,2)$. In particular $t_{E,p}\ge4$: $T_E/\mathfrak mT_E$ has dimension two, and its next graded layer has dimension at least $6-4=2$.

For a compatible pair, the $E$ curve is the Hilbert–Burch curve of three rows of $\phi$, while the $F$ curve is defined by one of those rows. The isolated-base assumption makes the complete intersection locally their reciprocal link. Thus both residual-duality quotients are the same algebra,

$$
\boxed{z_{E,p}=z_{F,p}
=\ell\bigl(R/(I_{C_E,p}+I_{C_F,p})\bigr).}
\tag{17}
$$

This equality holds at any isolated coordinate-base point under the compatible proper-link hypotheses, not only in (16). There is no null-fibre correction there: all coordinates are constant on an ample-model fibre, so a positive-dimensional fibre through such a point would be contained in the coordinate base.

In format (16), write the three Hilbert–Burch rows as $r_1,r_2,r_3$ and take $C_F=(r_3)$. Then

$$
z_{E,p}=z_{F,p}
=\ell R/(r_3,\det(r_1,r_2))\ge2.
\tag{18}
$$

The last determinant belongs to the square of the maximal ideal on the one-dimensional complete-intersection curve defined by $r_3$. Each such point therefore consumes at least four units of paired residual. Its opposite finite cokernel is the already counted $t_E$ in (14), not an additional independent charge.

## Why canonical blowup alone does not absorb the defect

The trace and type bounds do not imply a linear bound for the genus lost by principalizing a canonical ideal. There is a concrete local Hilbert–Burch obstruction. It is a family of specified local Serre quotients, not a Calabi–Yau construction and not a claim about a general canonical section of a global relation.

For $n\ge1$, let

$$
A_n=\mathbb C[[x,y,u]]/
I_2\begin{pmatrix}x^3&y&u^n\\u&x&y^{3n-1}\end{pmatrix}
\simeq\mathbb C[[t^{4n},t^{4n+1},t^{12n-1}]].
\tag{19}
$$

The three minors give the displayed toric parametrization. Their two lattice relations have primitive cross product $(4n,4n+1,12n-1)$; the height-two perfect ideal has no component in a coordinate hyperplane, which verifies the identification. Linking by $x^4-uy$ and $y^{3n}-xu^n$ leaves the smooth line $(x,y)$. Hence

$$
I=(x,y)\subset A_n
$$

is the residual canonical ideal, and

$$
z=\ell(A_n/I)=n+1.
\tag{20}
$$

Its normalized fractional canonical module is $I/x=A_n+A_nt$. The algebra of its canonical blowup therefore contains $t$ and is the normalization $\mathbb C[[t]]$. The weighted Hilbert–Burch series is

$$
\frac{1-q^{16n}-q^{12n^2+3n}-q^{12n^2+11n-1}
+q^{12n^2+15n}+q^{12n^2+15n-1}}
{(1-q^{4n})(1-q^{4n+1})(1-q^{12n-1})}.
\tag{21}
$$

Subtracting it from $1/(1-q)$ and evaluating at $q=1$ gives the normalization length

$$
\boxed{\ell(\mathbb C[[t]]/A_n)=6n^2-n.}
\tag{22}
$$

This is also the cost of every finite birational extension principalizing this particular canonical ideal. The ring is unibranch and $x$ has strictly smaller valuation than $y$, so invertibility makes $x$ a generator after extension. Its algebra therefore contains $y/x=t$.

The format occurs inside an actual local four-generator reflexive presentation. Transpose the matrix in (19) and append the fourth row $(x,0)$. Its maximal-minor ideal is primary to $(x,y,u)$, so its cokernel is rank-two reflexive and generated by four sections. The specified fourth section gives (19) as its Serre quotient. Under the canonical-module identification $e_1\mapsto x$, $e_2\mapsto-y$, the extension section is $x^2$, so its point charge is

$$
\ell(I/(x^2))=8n-(n+1)=7n-1.
\tag{23}
$$

Thus even point charge plus residual length is only linear in this family, while the canonical-blowup genus loss is quadratic. This rules out that particular unrestricted local repair strategy. It does not rule out a general-section selection argument or a total-divisor repair that retains exceptional components; nor does it extend the family to a permitted global Calabi–Yau source.

## Remaining interface

The new bounds (5), (6), and (10) measure the failure of Cartier containment by an actual residual scheme and its annihilator. Equations (13) and (15) remove some former generator and evaluation hypotheses in explicit sectors. Equation (17) also supplies the paired residual comparison at isolated base points.

For a general nonzero residual, the missing estimate is the intersection and section cost of Cartierizing the rank-one surface ideal $M$. Blowing up its trace can make $M$ invertible after normalization, but trace colength alone has not been shown to control the needed exceptional self-intersection. The ordinary homogeneous four-generator repair treats a separate positive sector by retaining a compensating exceptional divisor and its plane net. Arbitrary higher-generator points and arbitrary rank-zero evaluation remain outside a proved uniform absorption theorem.
