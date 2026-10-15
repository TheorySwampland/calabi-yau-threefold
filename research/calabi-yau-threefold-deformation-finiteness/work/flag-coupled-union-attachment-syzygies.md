# A finite attachment obstruction and a surviving global mechanism

Date: 2026-10-16. Status: two explicit syzygies of the actual [five-parameter family](flag-coupled-union-chi-family.md) exclude the raw \(xB\) and \(B^2\) coefficients in every homogeneous global first-order correction to \(yC\). They leave the correction \(AB\), whose first required companions satisfy a finite set of additional global relations. No complete global lift of that correction is asserted.

## The two boundary constraints

Work over \(k=\mathbf Q(r,s,t,\rho,\chi)\), with the actual five-parameter ring \(R\). All five parameters are units here. Put

\[
L=A-x+y/2,\qquad D_0=B-\rho z_0/2,
\]

and use the actual equations

\[
f_B=yB-\rho Lz_0,\quad f_C=yC,\quad f_E=yE,\quad
Q=BE-C^2,\quad f_{b0}=bz_0.
\]

The following are exact polynomial syzygies, before passage to the quotient:

\[
\boxed{\ Bf_E-Cf_C-yQ=0,\qquad
bBf_C-bCf_B-\rho CLf_{b0}=0.\ }
\tag{1}
\]

Let \(h:I\to R\) be any homogeneous global embedded first-order deformation and write \(G=h(f_C)\). Thus (1) imposes

\[
Bh(f_E)-CG-yh(Q)=0,\qquad
bBG-bCh(f_B)-\rho CLh(f_{b0})=0
\tag{2}
\]

in \(R\). These restrictions allow arbitrary companions on every other equation.

Consider the homogeneous slice \(S\) with coordinates \(B,X,Z\), defined by

\[
A=x=X,\qquad z_0=Z,\qquad z_1=rZ,
\]

and all other coordinates zero. It lies in the actual family. At \(B=0\) it has the additional infinitesimal thickening \(C=\delta\), where \(\delta^2=0\); every other value stays as above. The first equation in (2) becomes \(\delta G=0\) in \(k[X,Z,\delta]/(\delta^2)\). Consequently

\[
G|_S\in (B),\qquad
G|_S=\alpha B^2+\kappa BX+\lambda BZ.
\tag{3}
\]

The second slice \(T\), with independent coordinates \(\beta,X,B\), is

\[
b=v=\beta,\quad u=\beta/2,\quad x=X,
\]

with \(A=y=C=E\), every \(z_i\), and all remaining core coordinates zero. This also lies in the actual family. On \(T\), the second equation in (2) is

\[
\beta B\,G|_T=0.
\]

Since \(k[\beta,X,B]\) is a domain, \(G|_T=0\). In the fixed standard quadratic tail basis, the monomials \(BX\) and \(B^2\) on this slice come uniquely from the raw tails \(xB\) and \(B^2\). Terms involving \(u,b,v\) give distinct monomials involving \(\beta\). Therefore

\[
\boxed{\ [h(yC)]_{xB}=[h(yC)]_{B^2}=0.\ }
\tag{4}
\]

This is a constraint on every global tangent cochain, not merely on an ansatz that freezes other equations. In particular the literal candidate \(h(yC)=xB\) cannot extend globally, regardless of its companions.

Combining (3) and (4) gives the sharper statement

\[
\boxed{\ G|_S=B(\kappa X+\lambda Z),\qquad
\kappa=[h(yC)]_{AB}.\ }
\tag{5}
\]

The \(AB\) coefficient survives because \(A=0\) on \(T\), whereas \(A=x\) on \(S\). At the target \(z_0=1,w=1,B=\rho/2\), it supplies the same nonzero coefficient of \(x\) as the excluded literal \(xB\) candidate. Thus (4) is not an obstruction to every intrinsic local opening. No further coefficient restriction is inferred from these two slices.

## The first companions of the surviving correction

Put

\[
P_{AC}=(A-x)C-B(b-v),\qquad
P_{AE}=(A-x)E-C(b-v),\qquad f_{v0}=vz_0.
\]

The exact attachment identity is

\[
Cf_B-D_0f_C+\rho z_0P_{AC}
+\rho B(f_{b0}-f_{v0})=0.
\tag{6}
\]

One concrete partial cochain, designed to induce the useful local pair \((C,AB)\), is

\[
\begin{aligned}
h(f_B)&=Cz_0,&h(f_C)&=AB,&h(f_E)&=AC,\\
h(P_{AC})&=-C^2/\rho,&h(P_{AE})&=-CE/\rho,\\
h(f_{b0})&=\alpha_0=\frac{xD_0}{\rho},&
h(f_{v0})&=\nu_0=\frac{(x-A)D_0}{\rho}.
\end{aligned}
\tag{7}
\]

Here \(AC\) denotes its class in \(R_2\); its standard quadratic representative is \(Cx+B(b-v)\). Formula (7) satisfies (6), the short-cone identity in (1), and

\[
BP_{AE}-CP_{AC}-(A-x)Q=0
\]

to first order, with \(h(Q)=0\).

The proportionality identity \(bf_{v0}-vf_{b0}=0\) also closes. Indeed

\[
b\nu_0-v\alpha_0
=\frac{[b(x-A)-vx]D_0}{\rho}
=-\frac{pTD_0}{2\rho}=0
\tag{8}
\]

using the unchanged equations \(vx+(A-x)b-pT/2=0\), \(BT=0\), and \(Tz_0=0\). The next explicit syzygy is

\[
z_0f_{vx}-xf_{v0}-(A-x)f_{b0}+(p/2)f_{T0}=0.
\tag{9}
\]

Its correction vanishes identically with (7) and \(h(f_{vx})=h(f_{T0})=0\). Thus the endpoint corrections required by (6) are compatible with the first shared-head loop; they are not excluded by holding an inappropriate subset of equations fixed.

For the local first equation, \(h(f_B)=Cz_0\) and \(h(f_{xz_1})=0\) give the desired representative \(F=C\) after \(z_0=1\). Equivalently, subtracting the ambient derivative \(\delta A=-C/\rho\) removes the displayed corrections on \(f_B,P_{AC},P_{AE}\) and introduces

\[
h(f_{xz_1})=-\frac r\rho Cz_0.
\tag{10}
\]

Thus a \(\chi_C\)-type detecting correction is present in that normalization. The propagation of (10) through all other equations is not certified here. The partial cochain (7) is not claimed to be a global element of \(\operatorname{Hom}(I,R)\).

The [local opening calculation](flag-coupled-union-chi-local-opening.md) proves that the corresponding exact local family \(q_\chi=\epsilon C,\ yC=\epsilon AB\) is smooth and integral on \(Bw\ne0\) for \(\epsilon\ne0\). This supplies the geometric purpose of the surviving candidate, while its global existence remains the missing step.

## The opposite endpoint supplies another polynomial companion

The actual \(bz_{18}\) and \(vz_{18}\) equations imply

\[
\begin{aligned}
bBz_{18}&=-rst\,ABv+st\chi\,bC^2,\\
vBz_{18}&=rst\,AB(d-v)+st\chi\,vC^2.
\end{aligned}
\tag{11}
\]

To obtain these formulas, multiply the accepted endpoint equations by \(B\), and use \(Bp=Ba=BT=0\) and \(yBb=yBv=yBd=0\). The last three equalities follow from \(yB=\rho Lz_0\) and \(bz_0=vz_0=dz_0=0\).

Define

\[
\gamma_0=-\frac{Bz_{18}}{\rho rst}+\frac{\chi C^2}{\rho r}.
\tag{12}
\]

Then the further choice \(h(dz_0)=\gamma_0\) satisfies both proportionality relations

\[
d\alpha_0-b\gamma_0=0,\qquad
v\gamma_0-d\nu_0=0.
\tag{13}
\]

For example, \(xdB=AvB\) and the first equation in (11) give the first equality. The second equation gives

\[
v\gamma_0=\frac{AB(v-d)}\rho
=\frac{d(x-A)B}\rho=d\nu_0,
\]

where the last equality uses \(dz_0=0\). Thus the \(b,v,d\) relations all have polynomial quadratic companions, with coefficients in the generic parameter field. This is a finite compatibility mechanism involving both endpoints, not a proof that the remaining scroll equations lift.

There is a useful geometric explanation on \(b\ne0\). The core equations give

\[
bAB=xCL,\qquad bAC=xEL.
\]

Hence the pair \((AB,AC)\) is induced there by the rational coordinate change

\[
\delta y=\frac{xL}{b},\qquad
\delta z_0=\frac{xB}{\rho b}.
\tag{14}
\]

The two contributions to \(\delta f_B\) cancel on this open set. Its \(bz_0,vz_0,dz_0\) corrections are precisely \(\alpha_0,\nu_0,\gamma_0\), because \(z_0=0\) there. Adding the regular coordinate change \(\delta A=-C/\rho\) accounts for the two core corrections in (7). The apparent denominator \(b\) therefore does not itself obstruct these first global companions. Formula (14) describes a local coordinate explanation, not a global derivation or a global lift.

## Executed scope

The [new finite helper](flag-coupled-union-attachment-syzygies-calculation.py) checks six displayed polynomial identities, substitutes all 329 actual equations into the two new slices and the nilpotent thickening, and reduces eleven displayed finite companion identities. All results are zero. The record is `temp/section-ring/coupled-union-attachment-syzygies35.json`.

No old critical-pair certificate, old tangent-image computation, or new general tangent kernel was run. The earlier two inconclusive evaluation neighborhoods remain frozen. The result is the exact coefficient obstruction (4), the surviving mechanism (7)–(14), and the explicit remaining task of testing its full global propagation.
