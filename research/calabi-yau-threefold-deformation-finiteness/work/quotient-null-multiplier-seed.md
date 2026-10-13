# A stationary multiplier and its strict contact gap

Date: 2026-10-14. Status: a finite positive stationary multiplier is constructed explicitly. Every positive constant shift in this scalar family has a strictly positive complementarity cost. Thus finite stationarity is available, while attainment of zero complementarity remains open.

Later development (2026-10-14): the [actual defect annihilates every bounded admissible potential difference](quotient-null-multiplier-contact.md), and every finite actual multiplier limit has universal zero contact. The [exact-source correction](quotient-null-multiplier-correction.md) removes the moving source with vanishing mass and contact error. Neither result proves the bounded mass needed for a finite complementary multiplier, so the seed distinction below remains relevant.

## Setting

Use the bounded positive boundary current \(P_0\in D\) from [the multiplier note](quotient-null-ricci-multiplier.md), and the smooth two-admissible form from [the boundary regularity note](quotient-null-boundary-regularity.md):

\[
\eta\in D,\qquad
\eta^2\wedge h=a\mu,\qquad
a=D^2H>0,\qquad
\eta\in\Gamma_2(h).
\tag{1}
\]

Choose a bounded potential \(\chi\) with

\[
\eta-P_0=dd^c\chi.
\tag{2}
\]

The sign of \(\chi\) is opposite to the relative potential in the boundary regularity note. Put

\[
T=(P_0+\eta)\wedge h,\qquad
\rho=a\mu-P_0^2\wedge h.
\tag{3}
\]

The accepted two-admissibility estimate gives

\[
T\ge c h^2>0
\tag{4}
\]

for some \(c>0\). The current \(T\) is positive and closed. Its products with bounded potentials and the integrations by parts below are understood in bounded-potential Bedford–Taylor theory, as in the two cited notes.

The already proved strict energy gap is

\[
\Delta_H
=\frac13\int_Xd\chi\wedge d^c\chi
\wedge(P_0+2\eta)\wedge h>0.
\tag{5}
\]

In particular, \(\chi\) is nonconstant and \(\rho\ne0\).

## Finite stationarity

Choose any real constant \(C\) such that

\[
f=\chi+C\ge0.
\]

Then

\[
\boxed{\Sigma_f=fT\ge0,\qquad dd^c\Sigma_f=\rho.}
\tag{6}
\]

Indeed, boundedness of \(f\) and finite mass of \(T\) give a finite positive current, while closedness of \(T\) gives

\[
dd^c(fT)
=(\eta-P_0)\wedge(P_0+\eta)\wedge h
=\eta^2\wedge h-P_0^2\wedge h=\rho.
\]

Taking \(f\ge1\) even gives \(\Sigma_f\ge c h^2\). Hence existence of a finite positive current with the correct stationary equation is not the missing assertion.

## Exact contact cost

For this explicit current, the generalized pairing from the multiplier note agrees with the bounded-potential product:

\[
\mathcal C_{\Sigma_f}(P_0)
=\int_Xf\,P_0\wedge T.
\tag{7}
\]

It satisfies the exact identity

\[
\boxed{
\mathcal C_{\Sigma_f}(P_0)
=2a\int_Xf\,d\mu+3\Delta_H
\ge3\Delta_H>0.
}
\tag{8}
\]

To prove this, write \(B=dd^c\chi=\eta-P_0\). The algebraic identity

\[
P_0^2+P_0\wedge\eta-2\eta^2
=-3\eta\wedge B+B^2
\]

and integration by parts give

\[
\begin{aligned}
\int_Xf(P_0^2+P_0\wedge\eta)\wedge h
&=2\int_Xf\,\eta^2\wedge h
+3\int_Xd\chi\wedge d^c\chi\wedge\eta\wedge h\\
&\quad-\int_Xd\chi\wedge d^c\chi\wedge B\wedge h\\
&=2a\int_Xf\,d\mu
+\int_Xd\chi\wedge d^c\chi\wedge(P_0+2\eta)\wedge h.
\end{aligned}
\]

Equations (5) and (7) prove (8). This also shows that choosing the smallest admissible constant shift cannot make the multiplier complementary.

The conclusion applies to the entire scalar ansatz in its natural weak energy class. More precisely, suppose a bounded real \(g\) satisfies

\[
dd^c(gT)=\rho,
\]

and \(g-\chi\) is an admissible test function for this weak equation with finite \(T\)-Dirichlet energy. Then

\[
0=-\int_Xd(g-\chi)\wedge d^c(g-\chi)\wedge T.
\]

By (4), \(g-\chi\) is constant. Thus every positive multiplier of this form has the strict cost in (8). This statement does not assert energy regularity for arbitrary bounded distributional solutions.

## Scope of closed correction

If \(Z\) is a finite closed \((2,2)\)-current with class proportional to \(c_2(X)\), then

\[
\mathcal C_{\Sigma_f+Z}(P_0)
=\mathcal C_{\Sigma_f}(P_0)+D\cdot[Z]
=\mathcal C_{\Sigma_f}(P_0).
\tag{9}
\]

Here \(D\cdot c_2(X)=0\). Consequently adding or subtracting such a closed current from the positive seed cannot eliminate its contact gap, even when the resulting current stays positive.

For the actual approximate multipliers \(\Sigma_t\), the contact costs already tend to zero. A renormalization along their closed \(c_2\) divergence would therefore address a different issue: preserving positivity while obtaining bounded mass. Equations (6)–(9) do not supply that renormalization or a finite complementary limit.
