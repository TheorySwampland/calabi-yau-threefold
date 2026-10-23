# Intrinsic transition and actual small-wall selection

Date: 2026-10-23. Status: a new selection theorem using an actual movable linear system and a terminating directed flop program, together with a deformation-of-pairs construction preserving the full elliptic reflection symmetry. These arguments await independent review. They do not prove a uniform volume bound for the free positive-genus double-map branch.

## Setup

Use the free positive-genus quotient endpoint constructed in [low-genus quotient selection](general-low-genus-quotient-selection.md), with the actual free control classes established in [global quotient curve selection](general-global-quotient-curve-selection.md). Thus \(M\) is a smooth strict projective Calabi–Yau threefold, \(A\) is primitive, ample and globally generated, and

\[
a=A^3,\qquad c_A=c_2(M)A=2a+c,\qquad
s=\frac a3+\frac c{12},\qquad 0\le c\le24.
\tag{1}
\]

There are integral classes \(D_1,\ldots,D_e\) inherited from elliptic exceptional surfaces. Write \(\delta_i=H\cdot C_i>0\). In rational coordinates,

\[
\begin{aligned}
\left(xA+\sum_i y_iD_i\right)^3
 &=x\left(ax^2-6\sum_i\delta_i y_i^2\right),\\
c_2(M)\left(xA+\sum_i y_iD_i\right)&=c_Ax.
\end{aligned}
\tag{2}
\]

Every integral divisor has integral \(x\), and every nonzero effective divisor has positive \(x\). In particular, an effective divisor of \(x=1\) is reduced and prime. The complete system of such a class is movable whenever it has at least two sections: a fixed component would consume its entire positive \(x\)-degree.

For a subset \(J\) of the elliptic index set and arbitrary signs, set

\[
G=A+\sum_{i\in J}\epsilon_iD_i,\qquad
\delta=\sum_{i\in J}\delta_i.
\tag{3}
\]

The established restriction-sequence and deformation argument gives

\[
H^2(M,G)=H^3(M,G)=0,\qquad
\chi(M,G)=s-\delta.
\tag{4}
\]

Consequently, if \(\delta\le s-2\), then \(G\) is an actual movable effective integral divisor. Directly from (2),

\[
G^3=a-6\delta,\qquad AG^2=a-2\delta.
\tag{5}
\]

The numerical form (2), the integral \(x\)-coordinate, and (4) are inputs here; their previous proofs are not repeated.

## Selection from a movable divisor

**Proposition.** Suppose that an elliptic subset satisfies

\[
\frac a6<\delta\le s-2.
\tag{6}
\]

Then \(M\) has a small birational contraction on the first nef boundary met by the segment in the direction \(G\). Write

\[
U=a-2\delta,\qquad L=6\delta-a.
\tag{7}
\]

A supporting rational class may be taken to be

\[
P=A+t_0G,\qquad
0<t_0\le\frac UL,
\tag{8}
\]

and \(P\) is big.

For every actual irreducible exceptional curve \(C\) of a chosen first primitive contraction, its degree satisfies

\[
\boxed{
A\cdot C\le
\frac{a-2\delta}{(6\delta-a)^{2/3}}.
}
\tag{9}
\]

In particular, if the available subset satisfies

\[
\frac a4\le\delta\le s-2,
\tag{10}
\]

then

\[
\boxed{A\cdot C\le(a/2)^{1/3}.}
\tag{11}
\]

The assertion selects a wall on the original \(M\). It does not merely select a curve on some unspecified later birational model. The single-node obstruction is included in the degree estimate.

**Proof.** By (4) and (6), \(G\) is movable and effective. Its negative cube in (5) makes it non-nef. Run the \(G\)-directed threefold minimal model program with scaling of \(A\). This is a finite sequence of flops ending on a model \(M'\) where \(G'\) is nef. There is no divisorial step: a divisor covered by \(G\)-negative curves would be a fixed component of the movable system. The required existence and termination for an effective movable divisor are [Kawamata, Theorem 2.3](https://arxiv.org/pdf/alg-geom/9701006#page=7).

For a step of this program write \(A_j,G_j\) for the strict transforms. Normalize a positive numerical class of its contracted ray and put

\[
b_j=-G_j\cdot\eta_j>0,\qquad
\alpha_j=A_j\cdot\eta_j,\qquad
t_j=\frac{\alpha_j}{b_j}.
\tag{12}
\]

The class \(G_j+\lambda_jA_j\) supports that step, with \(\lambda_j>0\). Therefore \(t_j=1/\lambda_j\), and the nonincreasing scaling parameters give

\[
0<t_0\le t_1\le\cdots.
\tag{13}
\]

In particular all the \(\alpha_j\) are positive, although the later transforms \(A_j\) need not be nef.

The cubic correction for a flop is a positive sum of cubes of the contracted numerical functional. Polarization of that formula gives

\[
\begin{aligned}
(G')^3&=G^3+\sum_j n_jb_j^3,\\
A'(G')^2&=AG^2-\sum_j n_j\alpha_jb_j^2,
\end{aligned}
\tag{14}
\]

where \(n_j>0\) absorbs the finitely many local multiplicities at each step. This is the local deformation formula of [Wilson, §2 and Proposition 2.1](https://arxiv.org/pdf/alg-geom/9707008#page=3). It is not an assertion that every intermediate contraction already consists of ordinary nodes.

At the end, \((G')^3\ge0\). Also \(A'\) is still effective, because strict transform preserves its sections, so nefness of \(G'\) gives \(A'(G')^2\ge0\). Thus

\[
\sum_j n_jb_j^3\ge L,\qquad
\sum_j n_j\alpha_jb_j^2\le U.
\tag{15}
\]

Combining (13) and (15) yields

\[
t_0L
\le t_0\sum_j n_jb_j^3
\le\sum_j t_jn_jb_j^3
\le U.
\tag{16}
\]

This proves the bound on \(t_0\).

The support \(P=A+t_0G\) is nef by its construction. Its cube, computed on the original \(M\), is

\[
P^3=(1+t_0)\left(a+2at_0-Lt_0^2\right).
\tag{17}
\]

Since \(c\le24\), (6) implies \(\delta\le a/3\), and hence \(U>0\). The concave quadratic in (17) is positive throughout \(0\le t\le U/L\): it is \(a\) at zero, and at the other endpoint it is

\[
a+2a\frac UL-L\left(\frac UL\right)^2
=\frac{2\delta(3a-2\delta)}L>0.
\tag{18}
\]

Thus \(P\) is nef and big. A multiple is free, and its contraction is birational. All contracted rays are \(G\)-negative because \(A\) is ample and \(P=A+t_0G\); hence no exceptional divisor is possible. This proves actual small-wall selection.

If several rays are tied at the first scaling value, the program can begin with any chosen extremal ray in that face. The calculation remains valid for the irreducible components of that chosen first primitive contraction.

For any such actual irreducible curve \(C\), local Gopakumar–Vafa positivity gives a cubic contribution with coefficient at least one in its own curve class; this is the local reduced-curve input established in [canonical compensation selection](general-canonical-compensation-selection.md). Set

\[
\alpha=A\cdot C,\qquad b=-G\cdot C.
\]

Its individual positive contribution to the first flop in (15), together with (16), gives

\[
\alpha b^2\le U,\qquad
\frac{\alpha}{b}=t_0\le\frac UL.
\tag{19}
\]

Therefore

\[
\alpha^3
=\left(\frac{\alpha}{b}\right)^2\alpha b^2
\le\frac{U^3}{L^2},
\]

which proves (9). Under (10), \(U\le a/2\) and \(L\ge a/2\), giving (11). \(\square\)

This argument uses neither smoothness of a member of \(|G|\), a bound on its number of sections, nor a claim that the Lorentz cubic survives the flops. Formula (2) is used only for the initial values in (5) and (17); the intervening cubics are handled by their actual corrections.

## Consequence for the stopping alternatives

Under (6), the initial endpoint cannot have an anisotropic full-Lorentz nef cone with no birational wall: the proposition produces an actual big boundary class. This strengthens the earlier arithmetic existence criterion in a different direction, including low Picard rank whenever such a subset exists.

For a primitive small contraction, the existing smoothing criterion leaves the single \((-1,-1)\)-curve contraction as the exceptional case. Accordingly, the selected wall either admits the next smoothing step or presents a single-node obstruction with (9). The degree estimate also applies to each actual irreducible component in the smoothable alternative. No argument here excludes the remaining single curve.

For each of these initial exceptional curves, the free sign controls also give

\[
\sum_i|D_i\cdot C|\le4A\cdot C.
\tag{20}
\]

Thus (11) bounds all coordinates of its curve functional by \(O(a^{1/3})\), under (10). This does not bound its degree independently of \(a\), prove a second curve in the same numerical ray, or produce a Friedman relation.

Condition (6) is a genuine global selection hypothesis. The total fixed-curve degree alone has not been shown to produce a subset in that interval. After a smoothing transition, neither the inherited divisors in (3) nor the initial control box is automatically available. The proposition cannot simply be iterated using only the preserved Lorentz cubic.

## Retaining the elliptic reflection group

There is a stronger symmetry statement on a suitably chosen very general endpoint. The whole nef cone can be made invariant under

\[
A\longmapsto A,\qquad
D_i\longmapsto-D_i,\qquad
D_j\longmapsto D_j\quad(j\ne i).
\tag{21}
\]

For the all-elliptic branch, this follows directly from [Lutz, Corollary 4.14](https://arxiv.org/html/2410.05949v3#S4.SS4): the small Wilson Weyl group preserves the nef cone of a very general deformation of the resolution. The assertion concerns a marked generic nef cone; it does not identify each reflection with an automorphism of one fixed complex fiber.

For the mixed positive-genus branch, the operations can be ordered so that the higher-genus nodes are smoothed while the elliptic ruled divisors remain. The following lifting argument supplies the additional compatibility.

**Pair lifting.** Let \(N\) be a projective nodal Calabi–Yau threefold and let \(E=\coprod E_i\) be a disjoint union of smooth Cartier divisors contained in \(N_{\mathrm{sm}}\). Suppose that

\[
H^1(T_N)\longrightarrow
\bigoplus_i H^1(N_{E_i/N})
\tag{22}
\]

is surjective. Then a realizable first-order smoothing of the nodes can be integrated while retaining the divisors, after modifying its first-order class by a locally trivial deformation.

Indeed, first alter the tangent class by (22) to kill its obstruction to deforming \(E\); this does not alter its local smoothing parameters at the nodes. Given a small Artin extension, lift the ambient deformation using unobstructedness of the Calabi–Yau deformation functor. The obstruction to lifting \(E\) belongs to the target of (22), tensored with the extension ideal. Altering the ambient lift by a locally trivial tangent class kills this obstruction. Repeating this lifting step proves the assertion; the resulting unobstructed analytic germ integrates the chosen tangent.

The ambient input is [Gross, Theorem 2.2 and Remark 2.17](https://arxiv.org/pdf/alg-geom/9506022v2#page=22). This proof does not identify unobstructedness with the vanishing of the vector space \(\operatorname{Ext}^2\).

Apply this to the intermediate nodal contraction obtained by deforming only the higher-genus ruled surfaces. Its nodes are disjoint from the retained elliptic \(E_i\). On its small resolution \(Z_t\), the diagonal Gysin calculation gives a surjection

\[
H^1(T_{Z_t})\longrightarrow
\bigoplus_iH^1(N_{E_i/Z_t}).
\tag{23}
\]

Each contracted \((-1,-1)\)-curve persists under small deformations, and the supporting polarization extends. Contracting their deformations gives locally trivial deformations of the nodal target. Thus (23) factors through \(H^1(T_N)\), proving (22). The resolution-to-target deformation map and its differential are described in [Gross, §3.1 and Lemma 3.2](https://arxiv.org/pdf/alg-geom/9506022v2#page=23).

The known Friedman relation supplies a tangent smoothing every node. Pair lifting therefore gives a smooth intermediate threefold retaining all the elliptic \(E_i\). Their nearby surfaces remain ruled over elliptic curves: the canonical divisor retains its negative pairing with a fixed relatively ample restriction, so its Kodaira dimension is negative. Irregularity one then gives an elliptic ruling, and canonical square zero excludes blowups of the minimal ruled surface. A very general deformation of this intermediate threefold has the full sign invariance (21), by Lutz's theorem. Since the nodal deformation germ is unobstructed, this choice belongs to the same local smoothing family as the previous endpoint construction.

Consequently sign reflection takes actual extremal rays and walls to extremal rays and walls on the marked generic cone. It still does not put the reflected rays into a common contractible face. A relation among curve classes from different walls is insufficient for smoothing a single target. The single-node alternative is therefore not removed by (21).

## Terminal geometry still not supplied

The invariant retained by the nearest-wall smoothing argument in the previous note is

\[
J=\frac{P^3}{(c_2P)^3},
\tag{24}
\]

where \(P\) spans the intrinsic positive-cube ray. It strictly decreases along those specified smoothing transitions. This statement does not transfer the initial sign controls or the linear systems (3) to every later endpoint.

For nodal transitions one can also track the Euler number exactly. If \(\gamma=\sum(g_i-1)\) on the original fixed locus, and the successive targets have \(N_1,\ldots,N_k\) nodes, then

\[
c_3(M_0)=-8\gamma,\qquad
c_3(M_k)=-8\gamma-2\sum_{j=1}^kN_j.
\tag{25}
\]

Each exceptional \(\mathbb P^1\) of Euler number two is replaced by a Milnor three-sphere of Euler number zero. In particular the terminal Euler number is negative whenever \(\gamma>0\) or at least one nontrivial nodal transition has occurred.

This does not resolve the low-rank anisotropic case. In that case the complete nef cone is the oriented Lorentz cone and its quadratic boundary has no nonzero rational point. Every nonzero rational nef class is then ample. Its nonzero real null boundary classes are strictly nef, since a vanishing pairing with a rational curve would identify the supporting dual Lorentz ray with a rational ray.

The strictly-nef result of [Liu–Svaldi, Theorem 5.2](https://ems.press/content/serial-article-files/26684#page=15) applies to a Cartier divisor, and their Theorem 6.3 requires an actual nonzero Cartier boundary divisor. Their conventions also impose simple connectedness. Neither theorem can be applied to an irrational real null class merely because (25) is negative. Their conditional discussion in [§7](https://ems.press/content/serial-article-files/26684#page=19) explicitly separates the cubic consisting of \(c_2^\perp\) and a full-rank anisotropic quadric; the subsequent rank-four argument adds a failure of strict positivity of \(c_2\), which is absent here.

One additional property of this terminal geometry is unconditional: every nonzero effective Cartier divisor is ample. Otherwise the log rationality theorem applied to a small effective boundary and an ample divisor produces a nonzero rational nef boundary class. This contradicts anisotropy. Thus these possible terminals contain no rigid non-movable prime divisor.

Fixing their integral cubic and \(c_2\) does bound the terminal family: the common oriented Lorentz cone contains one fixed integral ample class, whose Hilbert polynomial is fixed. What remains unbounded is the collection of integral forms themselves. This is not a finite terminal deformation collection.

## Outcome

The subsequent [small-face continuation](general-small-wall-continuation.md) makes a different selection inside an eligible coordinate section. Its nearest boundary has a common orbit center; relative Picard rank at least three gives a relation on every actual exceptional component and a projective smoothing preserving the intrinsic ample ray. A face with no smoothable sub-contraction has only one node or two independent reflected nodes. The cubic-root degree estimate below belongs to the original first-wall selection and does not automatically transfer to the new face. The continuation also proves an ancestry section ceiling and a conditional source-curve volume bound.

The actual movable system in (3), when (6) holds, selects a big small-contraction wall on the original endpoint. Every actual irreducible component of a selected first primitive fiber satisfies (9), with the cubic-root estimate (11) in the stronger subset range; this includes the single-node exception. The argument remains valid even when every divisor in the system is singular.

The reflection symmetry can be retained through the initial mixed positive-genus construction, but it does not establish a common-face relation among reflected exceptional curves.

A uniform source-volume bound still requires new geometry: an adequate initial subset or another boundary selector, removal or replacement of the selected single-node contraction, and control of the low-rank terminal collection. The monotone invariant \(J\) resolves the earlier polarization-denominator issue only after those actual transitions and finite endpoints have been supplied.
