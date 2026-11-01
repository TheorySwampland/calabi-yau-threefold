# Conductor interpolation and a complete ideal operation

Date: 2026-11-01. Fourth-batch continuation from `165f678`. Status: new deductions from the actual conductor and marked quadratic coordinates, pending independent mathematical review. The conductor supplies a complete globally generated ideal system. Its present degree does not lower the minimum source volume.

## Scope and result

Retain the ample-$H$, reduced-base, all-arithmetic-genus-one witness sector of [even-conductor-line.md](even-conductor-line.md), including the high-volume inequalities needed there for the genus-zero conclusion. The normal ample model is then the smooth source $X$. Write

$$
\nu:X\longrightarrow W_2\subset\mathbf P(R_2^*),\qquad
D=\bigcup_{p\in B_0}C_p\subset X,
\qquad Z=\bigcup_{p\in B_0}\ell_p\subset W_2
$$

for the finite quadratic normalization, its reduced inverse conductor, and the reduced target conductor. Let

$$
\Delta=|B_0|,\qquad k=h^0(Z,\mathcal O_Z)=h^0(D,\mathcal O_D),
\qquad r_Z=\dim\langle Z\rangle.
$$

The adopted input gives $H^1(Z,\mathcal O_Z)=0$, the equality of source and target gluing defects, and the exact full even quotient

$$
\mathcal B/C\simeq\bigoplus_{p\in B_0}(S/I_{\ell_p})(-2),
\qquad
\mathcal B=\bigoplus_{n\ge0}R_{2n},\quad
S=\operatorname{Sym}R_2,\quad C=\mathbf C[R_2].
\tag{1}
$$

Define the nonnegative linear-normality deficit

$$
\varepsilon=h^1(\mathbf P(R_2^*),\mathcal I_Z(1))
=\Delta+k-r_Z-1.
$$

Then

$$
\boxed{0\le\varepsilon\le k-1,\qquad
\operatorname{reg}\mathcal I_Z\le\varepsilon+2\le k+1.}
\tag{2}
$$

Each connected component $Z_j$ consisting of $m_j$ lines is linearly normal of degree $m_j$ in $\mathbf P^{m_j}$ and is two-regular. Globally, disconnected components can leave a deficit, but it is explicitly bounded by (2).

The target interpolation becomes actual complete source interpolation:

$$
\boxed{R_{2n}\twoheadrightarrow H^0(D,2nH)
\qquad(n\ge\varepsilon+1).}
\tag{3}
$$

Moreover, for $q=\varepsilon+2$, the complete system

$$
H^0(X,\mathcal I_D(2qH))
$$

has base ideal exactly $\mathcal I_D$. After principalizing that ideal, its complete moving divisor is globally generated, nef, big, and birational. No subsystem is substituted for the complete ideal system in this statement.

## An actual independent hyperplane section

Choose $s\in R_1$ whose restriction is nonzero on every witness. This is possible because there are finitely many witnesses and each restriction functional is nonzero. Put $a=s^2\in R_2$. On each conductor line, $a$ has its unique simple zero at the marked quadratic image $w_p$: its pullback to $C_p$ is a nonzero multiple of the section with divisor $2p$.

No line contains another marked image, and the marked images are distinct by actual quadratic value separation. Hence

$$
\boxed{\Gamma:=Z\cap V(a)=\{w_p:p\in B_0\}}
\tag{4}
$$

scheme-theoretically, with all points reduced. The restriction map $R_2\to H^0(B_0,2H)$ is onto. Thus these $\Delta$ marked points are linearly independent in the hyperplane $V(a)$.

The section $a$ is a nonzerodivisor on the reduced pure curve $Z$. Its hyperplane sequence, starting with $H^1(Z,\mathcal O_Z)=0$, gives

$$
H^1(Z,\mathcal O_Z(t))=0,
\qquad h^0(Z,\mathcal O_Z(t))=\Delta t+k
\qquad(t\ge0).
\tag{5}
$$

Since $\Gamma$ spans a $(\Delta-1)$-plane and $Z$ is not contained in $V(a)$, its span has dimension at least $\Delta$. Formula (5) at $t=1$ now proves $0\le\varepsilon\le k-1$.

Apply exactly the same argument to a connected component with $m_j$ marked points. Its deficit is at most zero, so its span has dimension $m_j$ and its complete linear series is supplied by the actual ambient quadratics. This proves the claimed linear normality and degree before any abstract minimal-degree classification is used.

## A strict-drop proof of regularity

Let $A_Z=S/I_Z$ be the saturated homogeneous coordinate ring of $Z$ in its actual ambient projective space. The marked coordinate $a$ is a nonzerodivisor. Put

$$
b_t=\dim(A_Z/aA_Z)_t,
\qquad d_t=h^1(\mathcal I_Z(t)).
$$

The saturation of the hyperplane-section ideal is the ideal of $\Gamma$. Since $\Gamma$ is a linearly independent finite set, its homogeneous ideal is generated in degrees at most two and its Hilbert function is $\Delta$ in every positive degree. Therefore, for $t\ge1$,

$$
b_t\ge\Delta,
\qquad d_t-d_{t-1}=\Delta-b_t\le0,
\qquad d_0=k-1,\quad d_1=\varepsilon.
\tag{6}
$$

Suppose $t\ge2$ and $b_t=\Delta$. The degree-$t$ part of the actual hyperplane ideal then equals that of its saturation. Quadratic generation of the latter forces equality in every higher degree. Equation (6) makes $d_u$ constant for all $u\ge t$, and Serre vanishing forces that constant to be zero.

Consequently every positive $d_t$ for $t\ge2$ entails a strict drop from $d_{t-1}$. Thus

$$
\boxed{d_t\le\max\{\varepsilon-t+1,0\}\qquad(t\ge1).}
\tag{7}
$$

In particular $H^1(\mathcal I_Z(t))=0$ for $t\ge\varepsilon+1$. Equation (5) gives the other curve cohomology needed for Castelnuovo–Mumford regularity, proving (2). For a connected component $\varepsilon=0$, so its ideal is generated by quadrics together with the linear equations of its span, and its coordinate ring is projectively normal.

This argument controls the affine-vertex deficit as well as the projective component geometry. Indeed, each connected component is projectively normal, and

$$
E=\left(\bigoplus_j\mathbf C[Z_j]\right)/A_Z
$$

is a finite-length graded module with

$$
\dim E_0=k-1,\qquad\dim E_t=d_t\quad(t\ge1),
$$

$$
\boxed{\ell(E)\le k-1+\frac{\varepsilon(\varepsilon+1)}2,
\qquad S_+^{\varepsilon+1}E=0.}
\tag{8}
$$

It is generated in degree zero by the component idempotents modulo the diagonal. Those idempotents do not themselves lift to degree-zero functions on the connected projective source. Multiplying by a power such as $a^{\varepsilon+1}$ gives actual homogeneous polynomial lifts, as (7) states.

## The connected inverse curve and source interpolation

For completeness, let $D_j$ be the inverse of a connected $m_j$-line component. Its $m_j$ arithmetic-genus-one components have exactly the minimal gluing length $m_j-1$. The sections of $H$ on individual components are scalar multiples of their marked-point sections. These sections are nonzero at every intercomponent gluing point, because a witness contains no other marked base point. Minimal gluing identifies their constants with no extra infinitesimal condition. Hence

$$
h^0(D_j,H)=1,\qquad H^1(D_j,H)=0,
\qquad h^0(D_j,2H)=m_j+1.
\tag{9}
$$

Equivalently, (9) follows from the conductor sequence and its marked hyperplane. The quadratic value map at the $m_j$ marked points, together with the nonzero kernel section $s^2$, proves that $R_2$ restricts onto $H^0(D_j,2H)$. This is the source counterpart of the connected linear-normality statement.

For the full union, twist the exact conductor sequence by $\mathcal O_Z(n)$:

$$
0\longrightarrow\mathcal O_Z(n)
\longrightarrow\nu_*\mathcal O_D(2nH)
\longrightarrow\bigoplus_p\mathcal O_{\ell_p}(n-2)
\longrightarrow0.
\tag{10}
$$

The last term is reached by the actual full graded quotient (1). Given a section of the middle term, first lift its trace-free image using a source element of $\mathcal B_n=R_{2n}$. The remaining section lies in $H^0(Z,\mathcal O_Z(n))$. For $n\ge\varepsilon+1$, (7) lifts that remainder by an ambient polynomial in $R_2$, hence by an element of $C_n\subset R_{2n}$. This proves (3).

For $n\ge1$, (5) and (10) also give

$$
h^0(D,2nH)=(2n-1)\Delta+k.
$$

Since $H$ is ample and $K_X$ is trivial, Kodaira vanishing and (3) yield

$$
\boxed{
H^1(X,\mathcal I_D(2nH))=0,
\qquad
h^0(X,\mathcal I_D(2nH))
=h^0(X,2nH)-(2n-1)\Delta-k
}
\tag{11}
$$

for $n\ge\varepsilon+1$.

## A complete globally generated conductor operation

Set $q=\varepsilon+2$. By (2), $\mathcal I_Z(q)$ is globally generated. The full inverse-conductor theorem gives the exact equality of ideal sheaves

$$
\mathcal I_Z\mathcal O_X=\mathcal I_D.
$$

Pulling back its generators through the complete quadratic morphism shows that $\mathcal I_D(2qH)$ is globally generated. These are actual sections of the complete ideal system, so that system has base ideal exactly $\mathcal I_D$.

Let $\pi:\widetilde X\to X$ be a smooth principalization, with

$$
\mathcal I_D\mathcal O_{\widetilde X}=\mathcal O_{\widetilde X}(-F),
\qquad M=2q\pi^*H-F.
$$

Then $M$ is globally generated. Since $D$ is reduced, its radical ideal is integrally closed; consequently $\pi_*\mathcal O_{\widetilde X}(-F)=\mathcal I_D$. Thus

$$
\boxed{H^0(\widetilde X,M)=H^0(X,\mathcal I_D(2qH)).}
\tag{12}
$$

To see bigness and birationality, note that the retained high-volume range gives $\dim R_2>\Delta+k$, while $r_Z+1\le\Delta+k$. Choose an ambient linear form $\ell$ vanishing on $Z$ but not on the nondegenerate threefold $W_2$. The complete ideal system contains

$$
\ell^{q-1}R_2\subset H^0(\mathcal I_Z(q)).
$$

On the dense open set $\ell\ne0$, ratios of these sections recover all complete quadratic coordinates. That quadratic map is birational to its image by the retained scope. Hence $|M|$ is birational, and $M$ is nef and big.

For one conductor line, its ambient ideal is generated by linear forms. Thus $q=1$ already makes $\mathcal I_C(2H)$ globally generated, with complete moving divisor $2\pi^*H-F$. The preceding birationality argument requires $q\ge2$ and is not asserted for this lower-degree projection.

## The volume scale that remains

The operation is complete, but its scale does not yet give a smaller source selector. If the reduced conductor $D$ is additionally a local complete intersection, then its degree and genus data are

$$
HD=\Delta,\qquad \chi(\mathcal O_D)=k-\Delta,
\qquad \deg\det N_{D/X}=2\Delta-2k.
$$

The codimension-two blowup formula, unchanged by subsequent pullback to a principalization, gives

$$
\boxed{M^3=8q^3V-(6q-2)\Delta-2k.}
\tag{13}
$$

The lci condition is not automatic for multiple-component intersection points, and (13) is asserted only with that added hypothesis. Global generation and the complete-system statement (12) do not require it.

For a connected conductor treated using quadrics, $q=2$ and (13) reads $64V-10\Delta-2$. For a single line and its integral genus-one inverse, $q=1$ gives $8V-6$. These values retain a large multiple of $V$ in the high-volume, small-$\Delta/V$ regime. They do not contradict minimality of the original $H$.

In the one-smooth-witness case, a nef divisor $\pi^*H-F$ would instead have cube $V-3$. This would still not contradict the original movable-volume minimum: the blowup is not a Calabi–Yau flop model, and its ideal system pushes down to an incomplete subsystem of $|H|$. The achieved generation of $\mathcal I_C(2H)$ supplies only the ratio one half. Global generation of $\mathcal I_C^j((j+o(j))H)$ for arbitrarily large $j$ would give nefness at limiting ratio one, but would still require recovery of an actual complete Cartier divisor in the smooth Calabi–Yau flop class before the minimum could be applied. Two-regularity of the target conductor alone supplies powers at twice that degree and proves neither the stronger generation statement nor this source recovery.

## An optional first-image refinement

Each connected $D_j$ maps to one original first-image point. Choose the section $s$ used in (4), and let $h_\Lambda(2)$ be the rank of evaluating quadratic polynomials in original first-image coordinates at the corresponding points, counting repeated points only once. Products $uv\in R_1^2$, divided by $s^2$, give that many independent constant-value vectors on the connected components. These are actual double-image linear coordinates vanishing on the marked hyperplane section. Therefore

$$
\boxed{\varepsilon\le k-h_\Lambda(2).}
\tag{14}
$$

If these points impose $k$ independent quadratic conditions, the whole conductor is already linearly normal and two-regular, and source interpolation begins at $R_2$. Different connected conductor components can belong to the same original first-image fibre, so their distinctness or independent quadratic conditions are not assumed in the general theorem.

## Remaining use of the conductor

The connected components now have the full geometry of linearly normal degree-$m$ rational line configurations, and the global interpolation deficit is controlled. This permits actual invariant polynomial corrections in the degrees stated above and gives the complete ideal operation (12). It does not assert that componentwise trace functions of a normalization generator glue at conductor intersections; that is a separate multiplication condition, not a consequence of regularity.

The next step must obtain a different complete source polarization from actual normalization-generator multiplication, or combine a lower-degree ideal operation with valid source recovery. Higher conormal generation at asymptotic slope one would improve the ideal transform but would not by itself supply a complete Cartier divisor in the Calabi–Yau flop class. The present interpolation theorem does not bound $V$, $\Delta$, or the unrestricted Hodge sum.
