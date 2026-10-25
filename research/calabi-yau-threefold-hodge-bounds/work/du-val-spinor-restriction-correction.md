# Du Val spinor restriction correction

Date: 2026-10-25. Status: new deduction, pending separate mathematical review. The restriction defect of a rank-two reflexive hull on a forced canonical section is an explicit submodule of its point-supported Ext sheaf. A Clifford argument cancels its contribution to the surface section inequality, including the established integral Stein-curve case with arbitrary null components. The stronger threefold point-charge inequality has a different obstruction: the genus lost when resolving the base ideal of the curve series. No bound for that genus loss in terms of the canonical surface base defect is proved here.

## Setup

Let $X$ be a smooth strict projective Calabi–Yau threefold and let $H$ be the actual nef and big minimum selector. Write

$$
V=H^3,\qquad c=c_2(X)H,\qquad r=h^0(X,H)=\frac{2V+c}{12}.
\tag{1}
$$

In the established range $V\ge730$, the [all-Chern section theorem](all-chern-canonical-section-normality.md) gives a general normal Du Val member $S=(s=0)\in|H|$, with

$$
K_S=H|_S,\qquad q(S)=0,\qquad \chi(\mathcal O_S)=r.
\tag{2}
$$

The same theorem gives a free system $|2H|$. Neither assertion makes $|H|$ free.

For a rank-two reflexive sheaf $E$ with $\det E=H$, put

$$
\begin{gathered}
a=Hc_2(E),\qquad t=c_3(E),\qquad
T=\mathcal Ext_X^1(E,\mathcal O_X),\qquad \ell(T)=t,\\
P=E|_S,\qquad N=P^{**},\qquad Q=N/P,\qquad
\delta=\ell(Q),\qquad e=h^0(N)-h^0(P).
\end{gathered}
\tag{3}
$$

The finite singular set of $E$ need not be avoidable by $S$: some of its points can lie in the complete base of $H$. The notation $N$ in this note denotes the surface hull; the total threefold point charge will be written $N_{\mathrm{pt}}$ below.

## Local restriction

At a point of $S$, let $R$ be the regular local threefold ring and let $f$ define $S$. A reflexive module over $R$ has projective dimension at most one. Reducing a length-one free resolution modulo the nonzerodivisor $f$ shows that $P$ has depth at least one. It is locally free at the height-one points of the normal surface, hence is torsion-free. Its hull $N$ is maximal Cohen–Macaulay, and $Q$ has finite length.

Dualizing the free resolution before restriction gives

$$
0\longrightarrow E^*|_S\longrightarrow P^*
\longrightarrow\operatorname{Tor}_1^X(T,\mathcal O_S)
\longrightarrow0.
\tag{4}
$$

The rank-two determinant identifications are $E^*=E(-H)$ and $N^*=N(-H|_S)$. Also $P^*=N^*$. Thus (4), after twisting by $H|_S$, is exactly the hull sequence in (3). Consequently

$$
\boxed{Q\simeq\ker\bigl(T\xrightarrow{s}T(H)\bigr),
\qquad
\delta=\ell(T/sT)=\ell(T[s])\le t.}
\tag{5}
$$

The equality of the two lengths follows from multiplication by $s$ on the finite-length module $T$. There is also a local dual description: over the Gorenstein surface ring $A=R/(f)$,

$$
\operatorname{Ext}_A^1(P,A)\simeq T/fT
\simeq\operatorname{Ext}_A^2(Q,A).
\tag{6}
$$

Thus $Q$ is the surface Matlis dual of $T/fT$, with the global twists already fixed by (5). Normal Gorenstein is sufficient for (4)–(6); the Du Val condition is not needed for this local calculation.

Riemann–Roch on $X$ and the exact restriction sequence give

$$
\chi(P)=\chi(E)-\chi(E(-H))=2r-a,
\qquad
\chi(N)=2r-a+\delta.
\tag{7}
$$

If $S$ is smooth, this says $c_2(N)=a-\delta$. On a singular Du Val surface, (7) is the unambiguous Euler-characteristic formula. It should not be identified without further local correction with the second Chern class of a bundle on the minimal resolution.

Since $\det N=K_S$, surface duality gives

$$
h^2(P)=h^0(N),\qquad h^2(N)=h^0(N).
$$

Writing $n_S=h^0(P)$ yields the exact correction formula

$$
\boxed{2r-a=2n_S+(2e-\delta)-h^1(N).}
\tag{8}
$$

The crude bound is $2r-a\le2n_S+\delta$. The sign of $2e-\delta$ is the relevant question, rather than whether $\delta$ itself vanishes.

## Clifford cancellation

Assume a section of $E$ gives a full Serre curve

$$
0\longrightarrow\mathcal O_X\longrightarrow E
\longrightarrow I_C(H)\longrightarrow0,
\tag{9}
$$

where $C$ is pure Cohen–Macaulay and the dual sequence is

$$
0\longrightarrow\mathcal O_C\xrightarrow{\sigma}
W:=\omega_C(-H)\longrightarrow T\longrightarrow0.
\tag{10}
$$

Suppose further that $C$ has an integral Stein curve $g:C\to\overline C$ with

$$
Rg_*\mathcal O_C=\mathcal O_{\overline C},\qquad
H|_C=g^*\overline H,
\tag{11}
$$

where $\overline H$ has a nonzero section. The [null-curve descent theorem](null-serre-curve-numerical-descent.md#the-integral-stein-curve) supplies (11) when the full Serre curve has one generically reduced moving component and arbitrary components contracted by the ample-model map. Its proof of (11) uses the rational contraction, fibres of dimension at most one and (10); it does not use freeness of $H$. The separate assertion that a particular spinor section has this component structure remains required, for example through generic lci of its positive-degree coordinate-base curves.

Under these hypotheses,

$$
\boxed{2e\le\delta,\qquad 2r-a\le2h^0(E|_S).}
\tag{12}
$$

This includes integral Cohen–Macaulay $C$ by taking $g$ to be the identity. It allows $s$ to vanish identically on a null component of the full curve.

To prove (12), let $U\subset H^0(T[s])$ be the image of $H^0(N)$ under the hull sequence. It has dimension $e$. The composite

$$
H^0(Q)\longrightarrow H^1(P)\longrightarrow H^2(E^*)
\tag{13}
$$

is, up to sign, the restriction of the local-to-global Ext edge map

$$
H^0(T)\longrightarrow H^2(E^*).
\tag{14}
$$

Here is an explicit verification. Use a locally free resolution $V_1\to V_0\to E$ and its dual $V_0^*\to V_1^*$. For $q\in H^0(T[s])$, choose local lifts $b_i\in V_1^*$, overlap lifts $a_{ij}\in V_0^*$ with $\phi^*a=db$, and $c_i\in V_0^*(H)$ with $\phi^*c=sb$. The classes $c_i\bmod s$ are local sections of $N$. Their differences in $P$ are represented by $dc-sa$, and the next boundary in $H^2(E^*)$ is represented by $-da$. The Ext edge is represented by $da$. This proves the asserted identity, without requiring $s$ to be a nonzerodivisor on $C$.

Every element of $U$ has zero first boundary in (13), so it lies in the kernel of (14). The Ext spectral sequence therefore lifts $U$ to $\operatorname{Ext}_X^1(E,\mathcal O_X)$. Dualizing (9) globally, and using $H^1(\mathcal O_X)=0$ and the nef-big vanishings $H^1(\mathcal O_X(-H))=H^2(\mathcal O_X(-H))=0$, identifies this latter space with $H^0(W)/\mathbb C\sigma$, compatibly with the map to $H^0(T)$.

Define $\mathcal L\subset W$ as the inverse image of $T[s]$ under (10). Then

$$
0\longrightarrow\mathcal O_C\longrightarrow\mathcal L
\longrightarrow T[s]\longrightarrow0,
\qquad e\le h^0(\mathcal L)-1.
\tag{15}
$$

Proper duality applied to (11) gives $Rg_*W=\omega_{\overline C}(-\overline H)$. Pushing (15) forward consequently gives

$$
0\longrightarrow\mathcal O_{\overline C}
\longrightarrow\overline{\mathcal L}:=g_*\mathcal L
\longrightarrow g_*T[s]\longrightarrow0,
\qquad
\overline{\mathcal L}\subset\omega_{\overline C}(-\overline H).
\tag{16}
$$

Thus $\overline{\mathcal L}$ is rank-one torsion-free of degree $\delta$. It has a section, and it is special: multiplication by any nonzero section of $\overline H$ supplies a nonzero homomorphism $\overline{\mathcal L}\to\omega_{\overline C}$.

For completeness, the required Clifford inequality on an integral Cohen–Macaulay curve follows directly from Hopf's lemma. Multiplication

$$
H^0(\overline{\mathcal L})\otimes
\operatorname{Hom}(\overline{\mathcal L},\omega_{\overline C})
\longrightarrow H^0(\omega_{\overline C})
$$

has no zero product. Hence $h^0(\overline{\mathcal L})+h^1(\overline{\mathcal L})-1\le p_a(\overline C)$. Combining this with Riemann–Roch gives $2h^0(\overline{\mathcal L})\le\delta+2$. Equations (15)–(16) prove $2e\le\delta$, and (8) proves (12).

## Spinor consequence

For a canonical spinor pair $E,F$, let $n=h^0(E)$, $m=h^0(F)$, and let $u',v'$ be the section excesses over four of the canonical image sheaves $E',F'$. The canonical complexes give

$$
h^1(E^*)=v',\qquad h^1(F^*)=u'.
$$

If both full Serre curves satisfy (9)–(11), then restriction and (12) give

$$
2r-Hc_2(E)\le2(n+v'),\qquad
2r-Hc_2(F)\le2(m+u').
$$

With $s_\Delta$ the degree of the common canonical cokernel cycle, so that $Hc_2(E)+Hc_2(F)=V-s_\Delta$, the resulting inequality is

$$
\boxed{c-V+3s_\Delta\le6(n+m+u'+v').}
\tag{17}
$$

This is the [former free-surface inequality](hyperplane-spinor-rank-six-production.md#restriction-to-a-canonical-surface), now under the explicitly stated Serre-descent hypotheses and without freeness of $H$ or avoidance of the hull-singular points. If both canonical images have four sections, the right side is $6(n+m)$. If both hulls have four sections, it is $48$.

For a general canonical section $S$, the defect $\delta$ is supported at the hull-singular points lying in the complete base of $H$. The proof cancels its numerical effect; it does not bound its length by the canonical moving defect $\beta=V-M^2\le D+10$.

## Curve base correction

The stronger inequality $t\ge3p$, where $p=h^2(E)$, uses the genus of the curve image. Under the Serre-descent and section-count hypotheses used in [the lower-Chern budget](lower-chern-rank-six-deficit-budget.md), put

$$
\kappa=\frac{a-t}{2}\ge1.
$$

The integral Stein curve has

$$
\deg\overline H=2\kappa+t,\qquad
p_a(\overline C)=\kappa+t+1,\qquad
h^0(\overline H)=\kappa+p+1,\qquad
h^0(\omega_{\overline C}(-\overline H))=p+1.
\tag{18}
$$

Hopf's lemma applied to the last two spaces proves $t\ge2p$ without freeness. Assume that the complete $\overline H$ series is birational, as supplied by its moving component meeting the birational locus of $|H|$.

Let $\nu:C'\to\overline C$ be the blowup of the base ideal of this complete series and put

$$
\eta_E=\ell(\nu_*\mathcal O_{C'}/\mathcal O_{\overline C}).
\tag{19}
$$

A proper birational map of integral curves is finite. Thus $p_a(C')=p_a(\overline C)-\eta_E$. On $C'$ the original sections generate a free birational series of dimension $\kappa+p$ and degree at most $2\kappa+t$. Castelnuovo's bound therefore gives

$$
\boxed{t+\eta_E\ge3p.}
\tag{20}
$$

Indeed, the only case requiring proof is $p>0$ and $t\le3p-1$. Set $m=\kappa+p$ and $\epsilon=t-2p$. Then $0\le\epsilon\le p-1\le m-2$, and the Castelnuovo bound at degree $2m+\epsilon$ is $m+2\epsilon+1$. The curve image has genus at least $p_a(C')$, so (18) gives

$$
m+p+\epsilon+1-\eta_E\le m+2\epsilon+1,
$$

which is (20). Monotonicity of the Castelnuovo bound permits the actual moving degree to be smaller.

If the base ideal on $\overline C$ is invertible, the blowup is the identity and $\eta_E=0$. Thus the old $t\ge3p$ conclusion already survives a nonempty Cartier base divisor. In particular it survives on a smooth integral Stein curve. The unresolved obstruction is the genus loss at a non-Cartier curve base ideal.

For the pair, put $P_2=h^2(E)+h^2(F)$, $N_{\mathrm{pt}}=t_E+t_F$, $\eta=\eta_E+\eta_F$, and $\widetilde\zeta=N_{\mathrm{pt}}+\eta-3P_2\ge0$. Retain $B=h^1(E)+h^1(F)$ and the established section excess $\gamma$. In the lower-Chern notation $D=(2V-c)/4$, the exact Riemann–Roch identity becomes

$$
\boxed{V-N_{\mathrm{pt}}+3s_\Delta+4\widetilde\zeta+6B
=48+4D+6\gamma+4\eta.}
\tag{21}
$$

This is a freeness-independent version of that budget with its additional geometric cost displayed. No estimate of $\eta$ in terms of $\beta$ has been established. The surface hull defect $\delta$ and the curve genus loss $\eta_E$ are different quantities and must not be substituted for one another.

## Free double section

A general $D_2\in|2H|$ is smooth and avoids the finite singular sets of both hulls. The bundle $E|_{D_2}$ has

$$
K_{D_2}=2H|_{D_2},\qquad
c_1(E|_{D_2})^2=2V,\qquad c_2(E|_{D_2})=2a,
$$

and

$$
\chi(E|_{D_2})=\frac{5V+c}{3}-2a.
\tag{22}
$$

The point charge $t$ cancels from this formula. Moreover, duality pairs $H^2(E|_{D_2})$ with $H^0(E|_{D_2}(H))$, so the self-dual four-section estimate on a canonical $H$ section is unavailable in this form.

The free curve series $2\overline H$ is also insufficient to recover (20) with $\eta_E=0$. From (18),

$$
\deg(2\overline H)-(2p_a(\overline C)-2)=2\kappa>0,
\qquad h^0(2\overline H)=3\kappa+t.
\tag{23}
$$

Its Castelnuovo bound equals the already known genus $\kappa+t+1$ when $\kappa\ge2$, and exceeds it by one when $\kappa=1$. It imposes no new relation between $t$ and $p$. Thus the free double supplies a clean restriction but does not resolve the non-Cartier base cost of the original $H$ curve series. No minimum-volume property for $2H$ is used or asserted.
