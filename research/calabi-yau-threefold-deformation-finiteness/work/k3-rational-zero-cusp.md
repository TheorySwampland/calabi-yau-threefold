# A rational-center zero-cube boundary

Date: 2026-10-14. Status: an explicit one-block example with ten rational centers, together with an exact certificate that neither sign of the normal is pseudoeffective. It is not a matched gluing or a Calabi–Yau smoothing.

## Result

There is a smooth quartic K3 surface \(S\) with ten pairwise disjoint lines. On the blowup \(Y\) of projective three-space along these lines, a semiample divisor \(D\) satisfies

\[
D^2=0,\qquad
f=D|_S\ne0,\qquad f^2=nf=0,\qquad n^2=-36,
\]

where \(n=S|_S\). Neither \(n\) nor \(-n\) is pseudoeffective.

Thus even all-rational centers can produce a genuine zero-cube nef boundary obeying the negative-normal non-effectivity condition. A one-block existence statement does not give an escaping gluing graph: the coefficient and integrality obstruction below still excludes this ray when the other block has just one low-genus center.

## Ten lines

Let \(\zeta=\exp(\pi i/4)\) and

\[
S=\{x_0^4+x_1^4+x_2^4+x_3^4=0\}.
\]

Its gradient has no projective zero, so \(S\) is smooth. For odd \(a,b\) modulo eight define

\[
\begin{aligned}
L_{0,a,b}&=\{x_0=\zeta^a x_1,\ x_2=\zeta^b x_3\},\\
L_{1,a,b}&=\{x_0=\zeta^a x_2,\ x_1=\zeta^b x_3\},\\
L_{2,a,b}&=\{x_0=\zeta^a x_3,\ x_1=\zeta^b x_2\}.
\end{aligned}
\]

These are the forty-eight lines of the Fermat quartic; the total count is recalled in [Shimada–Shioda, *On a smooth quartic surface containing 56 lines*, abstract](https://arxiv.org/abs/1604.06265). Choose the ten lines with labels

\[
\begin{gathered}
(0,1,1),(0,5,5),(0,3,3),(0,7,7),\\
(1,1,3),(1,5,7),\\
(2,1,1),(2,5,5),(2,7,3),(2,3,7).
\end{gathered}
\tag{1}
\]

Call the first \(R_0\) and the others \(R_1,\ldots,R_9\). Within a fixed family, distinct lines intersect precisely when one corresponding exponent agrees. Between families, the intersection conditions are

\[
\begin{array}{c|c}
\text{Pair}&\text{Condition modulo eight}\\ \hline
L_{0,a,b},L_{1,c,d}&a+d=c+b\\
L_{0,a,b},L_{2,c,d}&c=a+b+d\\
L_{1,a,b},L_{2,c,d}&c+d=a+b.
\end{array}
\]

None holds for the cross-family pairs in (1). All forty-five pairs are therefore disjoint; [the exact certificate](k3-rational-zero-cusp.py) also checks these congruences.

## Pencil and normal

Put \(H=\mathcal O_S(1)\). Blow up \(R_0\) first. The planes through that line give a morphism to \(\mathbf P^1\), with divisor \(P-\mathcal E_0\), where \(P\) is the hyperplane pullback. Pulling this divisor back through the other nine disjoint blowups gives a semiample \(D\), with \(D^2=0\).

The strict transform of \(S\) remains isomorphic to \(S\) and is anticanonical. Its normal and the restriction of the pencil are

\[
n=4H-\sum_{j=0}^9R_j,\qquad f=H-R_0.
\]

Since \(H^2=4\), \(HR_j=1\), \(R_j^2=-2\), and the lines are disjoint,

\[
f^2=0,\quad Hf=3,\quad nf=0,\quad n^2=64-80-20=-36.
\]

A general pencil fiber on \(Y\) is a plane blown up at nine points. This description does not assert that its anticanonical divisor defines an elliptic pencil.

## Neither normal sign is pseudoeffective

The elliptic pencil \(f\) on \(S\) is the residual cubic in the planes through \(R_0\). Its vertical lines are precisely the fourteen Fermat lines meeting \(R_0\). Every reducible plane cubic has a line component, and any remaining conic has class \(f\) minus a line. Therefore every vertical divisor lies in the rational span of \(f\) and those fourteen lines.

Consider the integral class

\[
\begin{aligned}
W={}&L_{0,1,3}-L_{0,1,5}-L_{0,3,1}\\
&-3L_{0,3,5}+L_{0,5,1}+3L_{0,5,3}.
\end{aligned}
\]

The intersection rules above give

\[
Wf=0,\qquad WL=0
\quad\text{for every vertical line }L,\qquad Wn=4.
\tag{2}
\]

The certificate checks all these integer equalities. Thus \(n\) is outside the span of the vertical divisors.

If a pseudoeffective real divisor \(B\) has \(Bf=0\), its surface Zariski decomposition \(B=P+N\) has \(Pf=Nf=0\). Hodge index makes the nef part \(P\) proportional to \(f\), and every component of \(N\) is vertical. Thus \(B\) lies in that same span. Equation (2) excludes both \(B=n\) and \(B=-n\).

## Why this rational ray does not give one-center gluing escape

More generally, take a projective-space block with one distinguished line \(R_0\) and disjoint low-genus centers \(C_j\) of degrees \(d_j=HC_j\), with \(\sum_jd_j=9\). Write \(c_j=C_j^2\in\{-2,0\}\), \(F=H-R_0\), and use the common normal orientation

\[
\nu=-4H+R_0+\sum_jC_j.
\]

Suppose the other block has one low-genus center, and put \(X=J_1\), its integral anticanonical boundary polarization. The combined restriction rank lets us write

\[
X=xH+zR_0+\sum_jw_jC_j,\qquad T=x+z.
\]

A common ample restriction has the form \(X+b\nu\), with \(b>0\). Its second-block exceptional coefficients are negative, so \(w_j<0\). Set

\[
t=FX>0,\qquad a=\nu X,\qquad h=X^2.
\]

Here \(a,h\) are fixed local data, and \(t\) is a positive integer. Direct intersections give

\[
t=3T+\sum_jd_jw_j,\qquad
a+2t=\sum_j(2d_j-c_j)|w_j|,
\tag{3}
\]

\[
h=2xt-2T^2+\sum_jc_jw_j^2.
\tag{4}
\]

Since \(d_j\ge1\) and \(c_j\in\{-2,0\}\), (3) bounds every \(|w_j|/t\) and \(T/t\) in terms of the fixed data, using \(t\ge1\). Equation (4) then bounds \(x/t\).

But an escaping normalized polarization approaching the ray \(F\) would have \(X/x\to F\), so \(t/x\to F^2=0\), contradicting that bound. The same calculation on a quadric, with distinguished conic and total remaining primitive degree eight, gives

\[
t=4T+\sum_jd_jw_j,\qquad
a+2t=\sum_j(d_j-c_j)|w_j|,
\]

and the identical square formula (4). It excludes that pencil endpoint as well.

This illustrates the distinction needed in [the volume argument](k3-rational-boundary-volume.md): genuine nef boundary rays can exist, while common exceptional-coefficient signs prevent them from being limits of the proposed gluing escape.
