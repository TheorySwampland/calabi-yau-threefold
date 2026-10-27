# Normalization rigidity of a contact curve

Date: 2026-10-27. Status: in the actual nonisotropic branch, every horizontal negative contact curve is smooth and has \(L\)-degree at most three. Its source inverse is an actual lci double curve. Source thickenings restrict the normal geometry enough to handle the full ideal over every isolated contact curve. External base-component interactions remain, and no universal primitive-volume bound is proved.

## Actual contact setting

Retain the smooth quotient resolution \(q:Z\to Y\), the source double-cover diagram
\[
\widetilde X\xrightarrow{p}Z,\qquad
\widetilde X\xrightarrow{b_X}X,
\]
and the corrected rank-two quotient bundle
\[
0\longrightarrow\mathcal O_Z(L-B)
\longrightarrow G
\longrightarrow\mathcal I_\Delta(L)
\longrightarrow0,
\qquad \det G=N=2L-B.
\tag{1}
\]
Here
\[
\Delta=\Gamma_0\cup f_1\cup\cdots\cup f_4
\]
is the actual lci tree: \(\Gamma_0\) maps to the quotient \(\Gamma_Y\simeq\mathbf P^1\) of the selected elliptic curve, and the four arms lie over its distinct fixed points. We use the established equality of ideals
\[
\mathcal I_{\Gamma_Y}\mathcal O_Z=\mathcal I_\Delta.
\tag{2}
\]

Assume the nonisotropic case. The determinant evaluation base \(\mathcal B\) is disjoint from \(\Gamma_0\), and its intersection with \(\Delta\) is reduced, with at most one point on each arm. This is the [actual evaluation-base calculation](general-quotient-evaluation-base.md).

Let \(C\subset Z\) be an integral horizontal curve on which \(G\) has a negative quotient, in the contact alternative. Write
\[
\nu:\overline C\to C,\qquad
l=LC,\qquad b=BC,\qquad
z=\deg Z_C,
\]
where \(Z_C\) is the zero divisor of \(\nu^*\mathcal I_\Delta\). The [contact equality](general-determinant-base-branch-control.md#contact-at-the-projected-line) already proves
\[
\overline C\simeq\mathbf P^1,\qquad
1\le l\le6,\qquad z=l+1,
\]
\[
\nu^*G=\mathcal O_{\mathbf P^1}(NC+1)
\oplus\mathcal O_{\mathbf P^1}(-1).
\tag{3}
\]
The present note retains the actual contact ideal and uses the equality case in that proof.

## Equality makes the contact ideal a normalization ideal

Put \(C_Y=q(C)\), and denote its normalization again by \(\nu:\mathbf P^1\to C_Y\). Let
\[
\mathcal J_Y=\mathcal I_{\Gamma_Y}\mathcal O_{C_Y}.
\]
If \(\delta_Y\) is the normalization-defect length and
\[
I_Y=\operatorname{length}(C_Y\cap\Gamma_Y),
\]
the proof of (3) gave equality throughout:
\[
z=\delta_Y+I_Y=l+1.
\tag{4}
\]

**Lemma.** As subsheaves of the normalization algebra,
\[
\boxed{\mathcal J_Y=\nu_*\mathcal O_{\mathbf P^1}(-Z_C).}
\tag{5}
\]
In particular, \(\mathcal J_Y\) is an ideal of that algebra.

**Proof.** There is an inclusion
\[
\mathcal J_Y\subset
\nu_*(\mathcal J_Y\mathcal O_{\mathbf P^1})
=\nu_*\mathcal O_{\mathbf P^1}(-Z_C).
\]
The length of its quotient is exactly
\[
\delta_Y+I_Y-z.
\]
Equation (4) makes this zero. \(\square\)

The proper map \(C\to C_Y\) is finite and birational. Its algebra lies between \(\mathcal O_{C_Y}\) and its normalization. Since the latter preserves the ideal in (5), (2) gives
\[
\mathcal I_\Delta\mathcal O_C
=\nu_*\mathcal O_{\mathbf P^1}(-Z_C)
\tag{6}
\]
as well.

**Lemma.** If a finite normalization \(R\subset S\) of a reduced curve preserves an ideal \(J\subset R\), and \(J\) is invertible as an \(S\)-ideal, then
\[
\operatorname{Bl}_J(\operatorname{Spec}R)
=\operatorname{Spec}S.
\tag{7}
\]

**Proof.** On a Rees chart indexed by a nonzero \(f\in J\), every \(s\in S\) satisfies
\[
s=\frac{sf}{f}\in R[J/f],
\]
because \(SJ=J\). Hence
\[
R[J/f]=S[J/f].
\]
These are the charts of the blow-up of the invertible ideal \(J\) on \(S\), which is \(S\) itself. The chart identities glue. \(\square\)

The actual Serre divisor
\[
D=\mathbf P_Z(\mathcal I_\Delta(L))
=\operatorname{Bl}_\Delta Z
\subset P:=\mathbf P_Z(G)
\]
exists because the lci ideal \(\mathcal I_\Delta\) is of linear type. Relative Proj applied to the quotient defining \(C\) embeds
\[
\operatorname{Bl}_{\mathcal I_\Delta\mathcal O_C}C
\hookrightarrow D.
\]
Equations (6)–(7) identify this embedded curve with \(\mathbf P^1\). It is exactly the negative tautological section
\[
\gamma\subset P,\qquad \xi|_\gamma=\mathcal O_{\mathbf P^1}(-1).
\tag{8}
\]
Thus \(\gamma\) is a smooth closed curve, even before smoothness of \(C\) has been established.

## The full base on the Serre tree forces smoothness

Let \(\mathfrak a\subset\mathcal O_P\) be the full tautological evaluation ideal of \(V=H^0(Z,G)\). All these sections vanish on (8), since \(\xi|_\gamma\) has no sections.

The base of this same full system on \(\mathbf P_\Delta(G|_\Delta)\) is reduced, with at most one point on each arm. To see the scheme structure, work on an arm near a determinant zero. Its determinant ideal is a simple parameter. Evaluation has rank exactly one at that point: rank zero would make every two-by-two minor vanish to order at least two. Use a nonzero evaluated section as a local frame vector. In the corresponding projective chart the restricted tautological base ideal is
\[
(u,t),
\]
where \(u\) is the fiber coordinate and \(t\) the arm parameter. It is a reduced point. The core contributes no base point.

Since \(\gamma\) is a closed subscheme of the actual base, its intersection with \(\mathbf P_\Delta(G|_\Delta)\) is therefore reduced, with at most one point over each arm. This intersection is precisely the divisor \(Z_C\). Consequently
\[
z=l+1\le4,
\tag{9}
\]
and every contact order is one.

There is at most one normalization point over each of the four relevant points of \(\Gamma_Y\), because all points over the same fixed point would lie over its one arm. At such a point, the completed normalization ring is \(\mathbf C[[t]]\), and (5) says that the original local ring contains \(t\mathbf C[[t]]\). It also contains the constants, hence is already \(\mathbf C[[t]]\). Away from the contact, (5) is the equality of the entire original and normalization rings.

This proves the stronger actual conclusion
\[
\boxed{
C_Y\simeq C\simeq\mathbf P^1,\qquad
1\le l\le3,\qquad
C\cap\Delta\text{ consists of }l+1\text{ distinct reduced arm points}.
}
\tag{10}
\]
Here \(C\to C_Y\) is an isomorphism because it is finite birational and \(C_Y\) is normal.

This conclusion uses the full tautological base on the arms, not just its set of projected points. No reducedness or multiplicity assumption on the ambient determinant ideal has been made.

## The pure source inverse is an actual lci double curve

Let \(R\subset X\) be the pure inverse image of \(C_Y\) under the fixed quotient. Since \(C_Y\) is smooth, removing the finite torsion from the pulled-back quotient algebra gives
\[
\pi_*\mathcal O_R=\mathcal O_{C_Y}\oplus\mathcal M,
\]
where \(\mathcal M\) is an invertible odd eigensheaf. Thus \(R\to C_Y\) is finite flat of degree two. It is generically étale and Cohen–Macaulay, hence reduced. It may be singular or reducible.

Locally, it has the plane hypersurface presentation
\[
\mathbf C[[s,w]]/(w^2-f(s)).
\]
It is therefore Gorenstein. Its embedding in the smooth threefold \(X\) is lci: a height-two Gorenstein ideal in a regular local ring is a complete intersection.

The fixed-locus ideal on \(X\) is locally generated by the two odd normal coordinates. Their images generate \(\mathcal M\) over the smooth base curve, so on \(R\) this ideal is generated by one odd element \(w\). Since \(w^2=f(s)\ne0\), \(w\) is a nonzerodivisor. The blow-up of the fixed locus consequently leaves \(R\) unchanged.

Its equivariant lift to \(\widetilde X\) lies in \(C\times_Z\widetilde X\). Both are finite flat degree-two curves over \(C\); the closed immersion between them is generically an isomorphism, hence an isomorphism. Therefore
\[
\boxed{
R=C\times_Z\widetilde X,\qquad
HR=2l,\qquad
p_a(R)=b-1.
}
\tag{11}
\]
This identifies the actual source curve, rather than replacing it by its normalization.

If \(b\ge3\), apply the [source-power criterion](general-infinitesimal-curve-selection.md#general-criterion) to this lci curve, using \(HR\le6\) and \(m=9\). It gives \(d\le1080\). Thus \(d>8208\) forces \(b\le2\).

Every one of the \(l+1\) contact points lies on an exceptional branch divisor. Since \(2B\) is their total reduced divisor,
\[
2b\ge l+1.
\]
Together with (10), this leaves
\[
\boxed{
(l,b)\in\{(1,1),(1,2),(2,2),(3,2)\}.
}
\tag{12}
\]

## A source doubling detects positive normal degree

Write
\[
N_{C/Z}=\mathcal O_C(a)\oplus\mathcal O_C(-a-2),
\qquad a\ge-1.
\]
Suppose \(a\ge0\), and take its displayed nonnegative line subbundle. Flat base change identifies
\[
N_{R/\widetilde X}=\pi^*N_{C/Z}.
\]
The normal map of the blow-down is injective:
\[
N_{R/\widetilde X}\longrightarrow N_{R/X}.
\]
Locally at a fixed point it has diagonal form \((w,1)\). Away from the fixed locus it is an isomorphism.

Dualizing the induced injection
\[
\pi^*\mathcal O_C(a)\hookrightarrow N_{R/X}
\]
gives a rank-one torsion-free image
\[
Q=\operatorname{im}\!\left(
N_{R/X}^*\longrightarrow\pi^*\mathcal O_C(-a)
\right).
\]
Write
\[
\epsilon
=
\operatorname{length}
\left(\pi^*\mathcal O_C(-a)/Q\right).
\]
Then
\[
\deg Q=-2a-\epsilon.
\tag{13}
\]

Use the surjection \(\mathcal I_R\to N_{R/X}^*\to Q\) to define the actual doubled curve \(T\subset X\). It satisfies
\[
0\longrightarrow Q\longrightarrow\mathcal O_T
\longrightarrow\mathcal O_R\longrightarrow0.
\]
Since \(Q\) is torsion-free on the lci curve \(R\), \(T\) is pure Cohen–Macaulay. It is generically lci, and
\[
HT=4l,\qquad
p_a(T)-1=2a+\epsilon+2b-4.
\tag{14}
\]

The local ideal bound needed for the source-power theorem holds at every point of \(T\). At smooth points of \(R\), \(Q\) is invertible and \(T\) is lci. At a singular point, use the actual double-cover equation
\[
R=(z,f),\qquad v(s)f=w^2-s^m,\qquad v(s)\text{ a unit}
\]
in the completed regular local ring of \(X\). The positive normal line comes from \(C\), so the local image in (13), after multiplication by a unit, is
\[
(w,s^k).
\]
If \(k\ge m\), this ideal is principal and the doubling is again lci. If \(1\le k<m\), its two syzygies over \(\mathcal O_R\) are
\[
(s^k,-w),\qquad(w,-s^{m-k}).
\]
The doubled ideal is consequently
\[
\boxed{
\mathcal I_T=
\bigl(
z^2,\;
s^kz-wf,\;
wz-s^{m-k}f
\bigr).
}
\tag{15}
\]
Indeed, the last two generators also generate \(f^2\) and \(zf\) by the identities
\[
w(s^kz-wf)-s^k(wz-s^{m-k}f)=-v(s)f^2,
\]
\[
s^{m-k}(s^kz-wf)-w(wz-s^{m-k}f)=-v(s)zf.
\]
Thus (15) is the entire kernel, including \(\mathcal I_R^2\), and has at most three generators. This is the actual local ideal; no initial ideal or power replacement occurs.

For \(b=2\), equation (14) becomes
\[
p_a(T)-1=2a+\epsilon.
\]
If this is positive, \(HT\le12\) and \(m=18\) in the three-generator source-power theorem give
\[
d\le4\cdot171\cdot12=8208.
\]
Hence, at the standing volume,
\[
\boxed{
b=2\quad\Longrightarrow\quad
a\le0;
\quad
a=0\Longrightarrow\epsilon=0.
}
\tag{16}
\]
In particular, these contact curves have precisely the two normal types already treated by finite bundle modification.

For \(b=1\), (12) gives \(l=1\), and (14) reads
\[
p_a(T)-1=2a+\epsilon-2.
\]
If this is positive, the same theorem with \(HT=4\) and \(m=6\) gives \(d\le336\). Therefore the only additional positive-normal possibility is
\[
\boxed{
(l,b,a,\epsilon)=(1,1,1,0).
}
\tag{17}
\]

## The remaining positive normal type has a negative tautological normal bundle

Consider (17). Its two contact points exhaust the degree-two branch divisor, so both contacts are transverse to the exceptional branch surfaces.

Near either point, take source coordinates
\[
\sigma(u,v,t)=(-u,-v,t),\qquad
\Gamma=(v,t).
\]
On the blow-up chart \(v=uz\), the quotient coordinates are
\[
(a=u^2,z,t),
\]
and the relevant arm is \(a=t=0\). Its intersection with \(C\) is away from the core \(z=0\).

For the normal direction of \(C\) tangent to this arm, the normal map to \(X\) acquires the factor \(u\); for the fixed \(t\)-direction it does not. Thus alignment of the positive normal line \(\mathcal O_C(1)\) with the arm at either point would make the quotient in (13) nonzero there, contradicting \(\epsilon=0\).

Blowing up \(\Delta\) therefore modifies the positive normal line at both contact points. The normal bundle of \(\gamma\) in the smooth Serre divisor \(D\) has a filtration with quotients
\[
\mathcal O_C(1)(-p_1-p_2)=\mathcal O_C(-1),
\qquad \mathcal O_C(-3).
\]
Both are negative. Moreover
\[
N_{D/P}|_\gamma
=\mathcal O_C(b-l-1)
=\mathcal O_C(-1).
\]
The normal sequence then shows that every splitting summand of \(N_{\gamma/P}\) is negative:
\[
\boxed{N_{\gamma/P}^*(-1)\text{ is nef}.}
\tag{18}
\]
The intrinsic all-powers Segre theorem applies directly to the full ideal supported on this tautological curve.

For completeness, when \(b=2\) and \(N_{C/Z}=\mathcal O\oplus\mathcal O(-2)\), the zero-line conclusion \(\epsilon=0\) similarly prevents its alignment with any contact arm. After blowing up \(\Delta\), its degree drops by \(l+1\), so \(N_{\gamma/D}\) has only negative summands. For \(l=2,3\), the final normal quotient \(\mathcal O_C(b-l-1)\) is negative as well, and (18) follows. Only \(l=1,b=2\) can retain the zero-direction extension; its original \((0,-2)\) curve is already covered by the finite modification theorem.

## Consequence for the full evaluation ideal

Every negative contact curve in the actual nonisotropic large-volume branch is now smooth and falls into one of two mechanisms:

* Its normal bundle on \(Z\) is \(\mathcal O(-1)^{\oplus2}\) or \(\mathcal O\oplus\mathcal O(-2)\), so the finite actual bundle modification makes the entire exceptional inverse image nef.
* It is (17), and its negative tautological section satisfies (18), so the intrinsic actual-power Segre inequality gives the isolated full-ideal sign.

These are deductions from the original curve, double cover, and source ideal; no special form of the determinant evaluation ideal is imposed. Hence an isolated contact curve, including arbitrary transverse thickness and point strata in its own inverse image, cannot provide a positive moving-volume correction.

The [previous volume selector](general-determinant-negative-normal-segre.md#consequence-for-the-remaining-volume-selector) therefore sharpens as follows. If
\[
r\ge2,\qquad k=4,\qquad d>8208
\]
and no negative curve satisfies \(d<4LC+36\), a remaining small negative curve must either be a singular branch-type curve or meet another positive-dimensional base component outside its own inverse image. Contact type by itself is no longer an additional escape.

The external interaction is still the full term retained in the preceding note. No degree bound for the projection base is transferred to determinant multiplicities, and no general cancellation of that interaction is claimed.
