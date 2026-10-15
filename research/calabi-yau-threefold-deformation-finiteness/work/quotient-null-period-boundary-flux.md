# Necessary boundary flux for a varying period

Date: 2026-10-16. Status: an unconditional consequence on an existing actual smooth component with varying period. The positive curvature of the logarithmic period density forces a lower bound for the square current's mass in every sufficiently small boundary collar. In particular, its inverse-square boundary-distance moment is infinite. The available Hölder estimates do not give a contradictory upper bound for those collars.

## Fixed data and conclusion

Let \(O\) be a connected component of an already existing smooth nondegenerate carrier of the actual pencil. Assume its period varies. The [period-density calculation](quotient-null-period-density.md) then gives a globally defined real-analytic function

\[
f=\left|\frac{\alpha_1\wedge\alpha_2\wedge\zeta}{\Omega}\right|^2
\]

which is not identically zero on any open subset of \(O\). Its logarithm

\[
u=\log f,\qquad \log0=-\infty,
\]

is plurisubharmonic on \(O\). With \(dd^c=i\partial\bar\partial\) and \(\sigma=i\zeta\wedge\bar\zeta\), it satisfies

\[
dd^cu=4\sigma+2\pi[\operatorname{div}J]\ge0
\tag{1}
\]

in each flat chart. The expressions agree on overlaps. If \(O=X\), the compact-manifold maximum principle would already make \(u\) constant and contradict variation. Thus its complement \(E=X\setminus O\) is nonempty.

Fix a background Kähler form \(\omega\), its distance \(d(x)=\operatorname{dist}(x,E)\), and a sufficiently small \(0<r_0\le1\). Set

\[
\delta(x)=\min\{r_0,d(x)\},\qquad
R=U\wedge V=\tfrac12(U+V)^2,\qquad
\mu_R=R\wedge\omega.
\tag{2}
\]

Here \(R\) is the actual globally defined positive closed square current, using its established Bedford–Taylor product. It is smooth on \(O\), and \(\mu_R(X)<\infty\). Let \(m\) be the fixed smooth holomorphic-volume measure. For a fixed normalization constant \(c_\Omega>0\),

\[
R\wedge\sigma=c_\Omega f\,m\quad\text{on }O.
\tag{3}
\]

The [flat Cauchy estimate](quotient-null-flat-cauchy-estimate.md#boundary-growth-and-the-tensor-limitation), applied in a finite fixed atlas, gives constants \(C_0\) and \(b=6-2\alpha>0\) such that

\[
u(x)\le C_0+b\log\frac{r_0}{\delta(x)}.
\tag{4}
\]

Choose \(M\ge1\) and a compact set

\[
K\Subset O\cap\{f>e^{-M}\},\qquad
a_K=\int_K f\,dm>0.
\tag{5}
\]

Such a choice is possible by taking a small closed ball about a point where \(f>0\), and then increasing \(M\) if necessary.

**Theorem.** There are \(c_K>0\) and \(t_K>0\), depending on these fixed data, such that for every \(0<t<t_K\),

\[
\boxed{
\mu_R\bigl(\{x\in O:t<d(x)<4t\}\bigr)
\ge
\frac{c_Kt^2}{1+\log(r_0/t)}.
}
\tag{6}
\]

Consequently,

\[
\boxed{\int_O\delta(x)^{-2}\,d\mu_R(x)=\infty.}
\tag{7}
\]

Both assertions are necessary properties of any actual varying-period component. They impose no additional assumption on the rough boundary.

## Interior truncation and cutoff

For the fixed \(M\) in (5), put

\[
u_M=\max\{u,-M\}.
\tag{8}
\]

This is a continuous locally bounded plurisubharmonic function on all of \(O\), including the zero divisor of \(f\). On the open set \(\{f>e^{-M}\}\), it equals \(u\), and that set misses the divisor. Positivity and locality therefore give the inequality of measures on \(O\)

\[
R\wedge dd^cu_M
\ge
4\,\mathbf1_{\{f>e^{-M}\}}R\wedge\sigma
=4c_\Omega\mathbf1_{\{f>e^{-M}\}}f\,m.
\tag{9}
\]

Possible extra curvature on the truncation level is positive and does not weaken (9). There is no wedge-product regularity issue here: \(R\) is smooth throughout \(O\).

For \(0<t<r_0/8\), choose a smooth cutoff \(\eta_t\) with

\[
\begin{gathered}
0\le\eta_t\le1,\qquad
\eta_t=0\text{ on }\{d\le t\},\qquad
\eta_t=1\text{ on }\{d\ge4t\},\\
\operatorname{supp}(dd^c\eta_t)
\subset A_t:=\{x\in O:t<d(x)<4t\},\qquad
-Ct^{-2}\omega\le dd^c\eta_t\le Ct^{-2}\omega .
\end{gathered}
\tag{10}
\]

The constants are uniform in \(t\). To construct these cutoffs, smooth the Lipschitz distance function at scale comparable to \(t\) in a fixed finite coordinate atlas, keeping uniform error less than \(t/4\), first derivative bounded, and second derivative \(O(t^{-1})\). Compose with a fixed smooth step function whose transition lies strictly between the two distance thresholds. This gives (10) without requiring any regularity of \(E\) or its distance level sets. Compactness of \(X\) implies \(\eta_t\in C^\infty_c(O)\).

As \(R\) is closed, distributional integration by parts with this compactly supported test function gives

\[
\boxed{
\int_O\eta_t R\wedge dd^cu_M
=\int_O u_M R\wedge dd^c\eta_t .
}
\tag{11}
\]

All terms in (11) are defined inside a compact subset of \(O\). In particular, the formula assumes neither an extension of \(u\) across \(E\) nor finite total mass of \(R\wedge dd^cu\) on \(O\).

On \(A_t\), (4) and \(u_M\ge-M\) give

\[
|u_M|\le M+C_1+b\log(r_0/t).
\tag{12}
\]

Combining (9)–(12), with a constant independent of \(t\) and \(M\), yields the more explicit estimate

\[
4c_\Omega
\int_{\{d\ge4t,\ f>e^{-M}\}} f\,dm
\le
Ct^{-2}\bigl(M+C_1+b\log(r_0/t)\bigr)\mu_R(A_t).
\tag{13}
\]

Indeed, the left side is bounded by the nonnegative left side of (11); the absolute value of its right side is bounded using positivity of \(R\) and the two-sided form bound in (10).

For \(4t<\operatorname{dist}(K,E)\), the integral on the left of (13) is at least \(a_K\). Fixing \(M,K\) and absorbing the remaining fixed constants proves (6). This also proves that the signed Stokes flux in (11) is bounded below by \(4c_\Omega a_K>0\) for every sufficiently small \(t\).

## Divergence of the distance moment

Choose \(t_*>0\) small enough that (6) holds below \(t_*\) and \(4t_*<r_0\), and put \(t_j=8^{-j}t_*\). The collars \(A_{t_j}\) are pairwise disjoint. On each one, \(\delta=d<4t_j\), so

\[
\begin{aligned}
\int_{A_{t_j}}\delta^{-2}\,d\mu_R
&\ge (4t_j)^{-2}\mu_R(A_{t_j})\\
&\ge
\frac{c_K}{16\bigl(1+\log(r_0/t_*)+j\log8\bigr)}.
\end{aligned}
\tag{14}
\]

Summing the divergent harmonic lower bound over these disjoint collars proves (7). The fixed compact set \(K\) and its fixed positive mass are essential: the lower-bound constant does not deteriorate with \(j\).

The unweighted collar lower bounds themselves are compatible with \(\mu_R(X)<\infty\), since

\[
\sum_{j\ge1}\frac{t_j^2}{1+j}<\infty.
\tag{15}
\]

Thus finite mass of the global square current does not contradict (6). The one-sided estimate \(|\sigma|\le C\delta^{-2}\) also does not turn (7) into a statement that \(\int_Of\,dm\) is infinite.

## What remains uncontrolled

Equation (13) identifies the precise logarithmic factor in this cutoff argument. An upper estimate

\[
\mu_R(A_t)=o\!\left(\frac{t^2}{1+\log(r_0/t)}\right)
\]

along any sequence \(t\downarrow0\) would contradict a varying-period component. No such upper estimate has been established. In particular, an \(o(t^2)\) upper estimate alone would still leave the logarithmic gap in (13).

The established Hölder-potential CLN estimate, recorded in [the amplitude-escape analysis](quotient-null-pencil-amplitude-escape.md), gives the point-ball bound

\[
\mu_R(B_r(x))\le Cr^{2+2\alpha}.
\tag{16}
\]

For a single cutoff at scale \(r\), multiplication by its \(O(r^{-2})\) Hessian leaves a bound of order \(r^{2\alpha}\). Covering an arbitrary boundary requires summing those costs, together with the logarithmic size of \(u_M\). There is no established covering or distance-neighborhood bound that controls this sum for the actual \(E\). Neither finiteness of \(\mu_R\) nor the known Hartogs continuation property supplies that estimate. The [positive \(\mathcal H^4\) thickness of a nonempty maximal continuation boundary](quotient-null-thin-boundary.md) is a lower bound on its size; it gives no upper bound on covering numbers or on the volume of distance neighborhoods. It therefore provides no contradiction to (6).

Likewise, the logarithmic upper bound (4) is unbounded at \(E\), so a cutoff-capacity argument must control its weighted boundary flux. Upper truncation would bound the function but would introduce a negative curvature term at the upper level; the plurisubharmonic lower-truncation argument does not control that term.

The actual conclusion is therefore the necessary boundary thickness (6) and divergence (7). This calculation establishes neither vanishing of the period nor an initial smooth patch, and it does not justify removing the rough boundary by global Stokes.
