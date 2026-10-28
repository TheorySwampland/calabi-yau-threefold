# The line retained by a residual specialization

Date: 2026-10-28. Status: new actual bundle identity and precise remaining specialization obstruction, awaiting independent review. The frozen reducible-transport, residual-degree, and one-prime-support packets are used as given. Earlier notes remain unchanged.

## Result and remaining case

Retain the actual nodal ideal-kernel sector. Let the full special support \(S\subset Y\) be reduced, possibly reducible, with a regular actual tangent divisor \(A\). Let \(R\) be an integral fixed parameter curve outside the old residual scheme \(C\). The original point \(x\) is a node over \(R\), and

\[
\lambda R=0,\qquad AR=-SR.
\tag{S1}
\]

Suppose exactly one of its two branch components lies in \(\Sigma\), supplying a fixed source branch \(\Gamma\). The other branch has an ordinary open. The case in which both branches lie in \(\Sigma\) is already handled separately by [source-two-branch-incidence.md](source-two-branch-incidence.md).

Along the normalized source arc of \(\Gamma\), let \(\mathscr B\) be the horizontal closure of the full generic divisorial fiber. Write

\[
\mathscr B_0=B\le S,\qquad D=S-B.
\tag{S2}
\]

The difficult case is \(R\subset D\), including \(R\subset B\cap D\). The transported class \(BR\) is controlled, but the original desired degree contains the additional term

\[
AR=-BR-DR.
\tag{S3}
\]

**Actual elementary-transform identity.** On the normalization \(\overline R\), the source-conormal family over the source-arc DVR \(T\) fits into

\[
0\longrightarrow\mathcal E
\longrightarrow\mathcal O_{\overline R\times T}^{\oplus2}
\longrightarrow i_*\mathcal J\longrightarrow0,
\tag{S4}
\]

where \(i\) is the special-fiber inclusion and, after fixing the arc uniformizer,

\[
\mathcal J\simeq\nu^*\mathcal O_R(-A+D_R),
\qquad D_R=C\cap R\text{ finite effective Cartier}.
\tag{S5}
\]

The determinant in (S4) vanishes to order exactly one along the special fiber. Nevertheless, with \(\delta_R=\deg D_R\), the degree of its quotient is

\[
\boxed{j:=\deg\mathcal J=\delta_R-AR,
\qquad DR=j-\delta_R-BR.}
\tag{S6}
\]

Thus this quotient is exactly the missing line, rather than a bounded replacement for it. It is also the hyperplane line of the varying ordinary node tangent in \(\mathbf P(T_xX/T_x\Gamma)\).

The packet proves (S4) and separates it from two insufficient substitutes: bounded conormal data of the flat residual limit, and a bound on the first source-gradient determinant order. No uniform bound for the actual \(j\) in this remaining case is obtained.

## The transported class is bounded even after residual entry

The fixed incidence contains \(\Gamma\times R\). Its relative dualizing line has constant degree zero on \(R\) as the source point moves along \(\Gamma\). At the generic source point, the original curve is smooth for general parameter in \(R\). Its nonzero gradient minors therefore trivialize the rank-two source conormal after normalization:

\[
\nu^*E_\eta\simeq\mathcal O_{\overline R_\eta}^{\oplus2}.
\tag{S7}
\]

If \(R_\eta\) is outside the generic residual \(C_\eta\), the residual pair is generically a unit and gives \(BR\le0\). If instead \(R_\eta\subset C_\eta\), the actual residual conormal identity is

\[
(I_{C_\eta}/I_{C_\eta}^2)|_{R_\eta}
\simeq E_\eta|_{R_\eta}\otimes\mathcal O_{R_\eta}(S_\eta).
\tag{S8}
\]

The first nonzero symbolic residual jet has order bounded by the generic multiplicity of \(C_\eta\) along \(R_\eta\), hence by its full degree bound \(HC_\eta\le K\). The bounded normalized symbolic layers then give

\[
BR=S_\eta R_\eta\le a_{\mathrm{res}}HR.
\tag{S9}
\]

This is the argument of [source-nonreduced-branch-jet.md, equations (7)–(15)](source-nonreduced-branch-jet.md#the-residual-conormal-and-its-first-symbolic-jet). Those steps control the horizontal class and do not require its special divisor to be proportional to \(S\). Only the later return from the horizontal class to the full one-prime support uses that proportionality.

At the current reduced-support scope, the generic divisor has a regular tangent section, as proved in [source-reducible-conormal.md](source-reducible-conormal.md#regularity-persists-on-the-generic-divisor). The uniform nef shift therefore gives the complementary lower bound

\[
BR\ge-qHR.
\tag{S10}
\]

The old residual curve is bounded by the scheme-duality budget. A uniform generated twist of its ideal, restricted to \(R\), bounds \(\delta_R\). Consequently the only unbounded term in (S6) is \(j\), not \(BR\) or finite old residual contact. This remains true at a crossing \(R\subset B\cap D\).

## The node gives a simple elementary transform

Choose the normalized source-arc DVR \(T\) and a uniformizer \(t\). Since \(\Gamma\times R\) lies in the incidence, the source gradients vanish in the tangent direction of \(\Gamma\). Thus the source-gradient map takes values in the rank-two conormal of that fixed source branch. Over the DVR this target is free; pull it to \(\overline R\times T\).

At the special source point the gradient has rank one. At a point of \(\overline R\), choose source coordinates with \(\Gamma\) the first node branch and eliminate the incidence equation having nonzero source derivative. The remaining node equation has a nonzero mixed quadratic coefficient between the tangent of \(\Gamma\) and the other node branch. Differentiating along \(\Gamma\) therefore shows that the determinant of the two normal source derivatives is

\[
t\cdot u,\qquad u\text{ a unit}.
\tag{S11}
\]

The unit is nonzero everywhere on \(\overline R\), because the two node branches are distinct everywhere. Consequently the gradient map is injective as a map of rank-two bundles on \(\overline R\times T\), and its cokernel is a line bundle on the special fiber. This is (S4).

Restricting (S4) to that fiber gives a Tor term equal to \(\mathcal J\), after identifying its normal line by \(t\). The kernel of the special source gradient is therefore \(\mathcal J\). The actual torsion-line map has column \((-b,a)\), where \((a,b)=I_C\) at the original source point. Its zero divisor on \(R\) is exactly \(D_R\), so the gradient kernel is \(\nu^*\mathcal O_R(-A+D_R)\). This proves (S5)–(S6).

The fixed node branch has constant tangent line \(U\). Contracting the nondegenerate node quadratic form with \(U\) identifies the other node tangent line with \(\mathcal J^{-1}\). Its projection to the fixed two-dimensional quotient \(T_xX/U\) is nowhere zero. Hence the induced tangent-direction map has

\[
\psi^*\mathcal O_{\mathbf P(T_xX/U)}(1)\simeq\mathcal J.
\tag{S12}
\]

The [node companion](source-residual-specialization-node.md) proves these bundle statements in full. The common symbol \(t\) in (S11) records a source-gradient order; it is not the order needed to saturate the residual equations.

## A simple transform does not bound its quotient degree

For every \(m\ge0\), take \(\overline R=\mathbf P^1\), a DVR \(T\), and the surjection

\[
\mathcal O_{\mathbf P^1}^{\oplus2}\twoheadrightarrow
\mathcal O_{\mathbf P^1}(m),
\qquad (z_0^m,z_1^m).
\]

Its elementary transform over the special fiber,

\[
\mathcal E_m=
\ker\left(\mathcal O_{\mathbf P^1\times T}^{\oplus2}
\longrightarrow i_*\mathcal O_{\mathbf P^1}(m)\right),
\tag{S13}
\]

has trivial generic fiber and determinant vanishing to order one. Its special fiber is

\[
\mathcal E_m|_0\simeq\mathcal O(m)\oplus\mathcal O(-m).
\tag{S14}
\]

Thus the exact source-gradient Smith form by itself supplies no upper bound on \(j\). This is a bundle comparison, not a family of actual Fourier–Mukai kernels. It explains why replacing the simple transform by a bounded generic bundle does not complete the argument.

## Residual saturation can occur arbitrarily late

There is an explicit local nodal comparison in precisely the one-\(\Sigma\)-branch configuration. Take parameter coordinates \((b,h,k)\), source coordinates \((u,v,w)\), and integers \(q,N\ge2\). Set

\[
F=u-bh,\qquad
G=wv+kv+bkw^q+u^N.
\tag{S15}
\]

At source zero the full divisorial fiber is

\[
S=(bh)=B+D,\quad B=(b),\quad D=(h),
\qquad C=\varnothing,
\qquad A=(bh,k).
\tag{S16}
\]

All these schemes are independent of \(q\). The fixed parameter curve \(R=(h,k)\) lies in the omitted component \(D\) and meets \(B\).

Along the source branch \(\Gamma=(u=v=0)\), put \(w=t\). Its transposed ideal is

\[
(bh,t^qbk)=b(h,t^qk).
\tag{S17}
\]

Thus the generic divisor is \(B\), the generic residual curve is the fixed \((h,k)\), and recovering its flat closure requires division by \(t^q\). The other node branch, the \(v\)-axis, has transposed ideal \((bh,tk)\), which is a pure curve ideal for \(t\ne0\), so it is ordinary locally. On \(R\), the two normal source derivatives along \(\Gamma\) form \(\operatorname{diag}(1,t)\): their determinant order is always one.

Every original affine fiber is smooth or nodal. After eliminating \(u\), put \(X=w+k\) and absorb the polynomial
\(bk((X-k)^q-(-k)^q)/X\) into \(v\). The equation becomes

\[
XY=-\bigl((-1)^qbk^{q+1}+(bh)^N\bigr).
\tag{S18}
\]

Thus source nodality and simple source-gradient degeneration do not bound the residual source-arc saturation order. This model does not supply a projective actual-kernel counterexample or an unbounded actual family of degrees \(j\).

## The flat limit forgets a vertical surface module

A separate exact algebra calculation identifies what a flat residual limit can lose. Suppose \(Z\) is Cartier in an effective divisor \(D\subset Y\), and define the raw residual family

\[
\mathscr I=I_D+t^eI_Z\subset\mathcal O_{Y\times\mathbf A^1},
\qquad e\ge1.
\tag{S19}
\]

Its generic residual and its flat Hilbert limit are both \(Z\), but

\[
\mathscr I:t^\infty=I_Z[t],
\qquad
\boxed{I_Z[t]/\mathscr I
\simeq\mathcal O_D(-Z)\otimes_{\mathbf C}\mathbf C[t]/(t^e).}
\tag{S20}
\]

The lost module is supported on a surface, rather than being a bounded zero-dimensional defect. Even \(e=1\) does not bound its line degree.

The [algebra companion](source-residual-specialization-algebra.md) gives a fixed smooth quasiprojective \(K\)-trivial ambient containing a fixed projective genus-one ribbon \(Z\), with \(N_{Z/Y}^{\vee}|_{Z_{\mathrm{red}}}\simeq\mathcal O^{\oplus2}\), and normal divisors \(D_m\) for which

\[
Z=2Z_{\mathrm{red}}\text{ as a cycle},\qquad
\mathcal O_{Z_{\mathrm{red}}}(-D_m)\simeq\mathcal O_{\mathbf P^1}(-m).
\tag{S21}
\]

The support conormal column is primitive, while the tangent candidate \(A=Z\), generic residual, and flat residual limit remain fixed. This comparison shows that bounded \(A\), bounded \(Z\), a balanced residual conormal, and primitive support inclusion do not by themselves select a bounded support line. The ambient is not a compact actual-kernel construction; no unbounded actual source family is asserted.

## Why the first specialized residual jet misses the line

Write the residual equations along the source arc as \((a_t,b_t)\), after dividing by the horizontal factor. At the special point,

\[
(a_0,b_0)=h_D(a,b),
\tag{S22}
\]

where the old residual pair is generically unimodular along \(R\). The first nonzero symbolic normal term of (S22) is the row \((a,b)\) multiplied by the initial form of \(h_D\). Its kernel is the source-gradient kernel spanned generically by \((-b,a)\). Thus it annihilates precisely \(\mathcal J\), the line whose upper degree is required.

Even when that normal order is bounded, the resulting map only controls the quotient line, with degree \(BR-j\). It gives an inequality of the form \(BR-j\le cHR\), rather than an upper bound for \(j\). A later source-arc coefficient canonically lands first in the cokernel of this specialized image. That cokernel can already carry the degree \(j\); a lift back to a bounded symbolic target is an additional assertion, not a formal consequence of saturation.

No boundedness of arbitrary partial subcurves of a nonreduced curve is used here. The frozen bounded full-primary-subcurve construction remains available at its exact proved scope, but (S20) is a different datum and cannot be discarded by replacing it with a reduced curve.

## Precise remaining boundary

At the current actual scope, the generic residual data and source gradient give bounds for \(BR\) and \(\delta_R\), together with the exact identity (S6). The missing bound is

\[
\deg\mathcal J\le cHR,
\tag{S23}
\]

or an equivalent control of the omitted divisor degree \(DR\). It is the same degree as the ordinary attaching-point cotangent line in the parallel marked-branch approach. The source-gradient transform is simple, but its quotient degree is not thereby bounded. The local residual model and quasiprojective conormal model isolate two separate failed replacements for (S23).

A new global property of the actual point-object family, a proved lift detecting \(\mathcal J\) in bounded residual data, or a retained marked-path estimate would close this remaining mechanism. No such property is established here. The two-\(\Sigma\) and both-ordinary cases remain covered by their existing theorems; this note does not reopen them.

The result concerns the retained actual ideal-kernel support problem. It proves neither the omitted/crossing support bound in general nor universal existence of that kernel presentation, and it does not settle unrestricted smooth-projective Calabi–Yau threefold deformation finiteness.
