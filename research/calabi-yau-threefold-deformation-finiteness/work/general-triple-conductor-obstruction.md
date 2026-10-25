# Triple-conductor obstruction

This note establishes an obstruction to extending the [nodal Grassmannian selector](general-nodal-grassmann-selection.md) by replacing a double conductor with its reduced support. For the isolated hypersurface germ \(xy+z^3+t^3=0\), the reduced-conductor pair is not log canonical over a generic Grassmann degeneration. Independently, the actual half-conductor module has a strictly negative asymptotic point correction. Its leading rank cancellation therefore does not conceal a positive next coefficient. These are new local deductions, awaiting independent review; they do not rule out a different selector or the use of a nonzero virtual Euler number.

## Setup

Let
\[
Y=\{xy+z^3+t^3=0\}\subset\mathbf A^4,
\qquad B=\operatorname{Gr}(2,4),
\qquad \theta=\det\mathcal Q=\det\mathcal U^*.
\tag{TC1}
\]
Here \(\mathcal U\) is the tautological two-plane and \(\mathcal Q\) its quotient. The cotangent quotient Grassmannian is the incidence scheme
\[
G=\{(p,U):p\in Y,\ (y,x,3z^2,3t^2)\in U\}.
\tag{TC2}
\]
It has dimension five. Away from the origin of \(Y\), it is the smooth rank-three cotangent Grassmann bundle. Over the origin, its fiber is the smooth fourfold \(B\). The two incidence equations form a regular sequence in \(Y\times B\): the expected-dimensional main component has dimension five, and a component contained over the origin could have dimension at most four. Thus \(G\) is an integral Gorenstein complete intersection. Adjunction gives
\[
\omega_G\simeq\mathcal O_G(-3\theta),
\qquad \omega_B\simeq\mathcal O_B(-4\theta).
\tag{TC3}
\]
The first formula is local over \(Y\); a trivialization of its canonical line has been chosen.

Write \(i:B\hookrightarrow G\) for the zero section and \(\nu:\bar G\to G\) for the finite normalization. The only conductor divisors lie over \(B\). Generically over \(B\), the incidence equations eliminate \(x,y\) as quadratic functions of \(z,t\), leaving the plane-curve equation
\[
z^3+t^3+O((z,t)^4)=0.
\]
This is an ordinary triple point. Its conductor has order two on each normalization branch. If \(D\) is the reduced conductor divisor on \(\bar G\), the full conductor divisor is therefore \(2D\).

The normalized conductor ideal is
\[
\mathcal C=\mathcal Hom_G(\nu_*\mathcal O_{\bar G},\mathcal O_G)
=\nu_*\mathcal O_{\bar G}(-2D).
\tag{TC4}
\]
Indeed, finite duality identifies this ideal, as a module on the normal space \(\bar G\), with its canonical module tensored by \(\nu^*\omega_G^{-1}\). It is consequently a rank-one reflexive sheaf, determined by the just-computed codimension-one conductor orders.

The proposed adjusted module is the actual coherent sheaf
\[
\mathcal N:=\nu_*\mathcal O_{\bar G}(-D).
\tag{TC5}
\]
At the ordinary triple point, normalization has three constants and three independent first-order branch coefficients, whereas the original ring has one constant and two first-order coefficients. Requiring order at least one on every branch removes all normalized constants. Hence \(\mathcal N-\mathcal O_G\) loses one constant and gains one first-order coefficient generically over \(B\). This explains the cancellation of its rank-four-dimensional Hilbert leading term, but does not determine the next coefficient.

## Duality obstruction

The next coefficient is controlled by a sheaf injection, rather than a formal subtraction of ranks. Set \(\mathcal I=\mathcal I_{B/G}\). Inside the common rational-function sheaf,
\[
\mathcal I\subset\mathcal N,
\qquad \mathcal N\cap\mathcal O_G=\mathcal I.
\tag{TC6}
\]
The inclusion holds because functions vanishing on \(B\) vanish along every reduced conductor branch. For the intersection, a regular function on \(G\) whose pullback vanishes on those branches restricts to zero on the integral reduced scheme \(B\).

Finite adjunction and (TC4) give the self-duality
\[
\begin{aligned}
\mathcal Hom_G(\mathcal N,\mathcal O_G)
&=\nu_*\mathcal Hom_{\bar G}
\bigl(\mathcal O_{\bar G}(-D),\mathcal O_{\bar G}(-2D)\bigr)\\
&=\nu_*\mathcal O_{\bar G}(-D)=\mathcal N.
\end{aligned}
\tag{TC7}
\]
This is multiplication inside the rational-function sheaf. No Cohen–Macaulay assertion about the normalization is required: the rank-one Hom sheaves on the normal space are reflexive and are determined in codimension one.

Dualizing \(\mathcal I\subset\mathcal N\) therefore embeds \(\mathcal N\) into \(\mathcal I^\vee\). On the other hand, dualizing
\[
0\to\mathcal I\to\mathcal O_G\to i_*\mathcal O_B\to0
\]
and using that \(B\) is Cohen–Macaulay of codimension one in the Gorenstein scheme \(G\), one obtains
\[
\mathcal I^\vee/\mathcal O_G
=\mathcal Ext_G^1(i_*\mathcal O_B,\mathcal O_G)
=i_*(\omega_B\otimes\omega_G^{-1}|_B)
=i_*\mathcal O_B(-\theta).
\tag{TC8}
\]
By (TC6), the induced map on quotients is injective. Thus there is an actual rank-one coherent subsheaf \(\mathcal Q\) of \(\mathcal O_B(-\theta)\) such that
\[
0\to\mathcal I\to\mathcal N\to i_*\mathcal Q\to0,
\qquad
0\to\mathcal Q\to\mathcal O_B(-\theta)\to\mathcal T\to0.
\tag{TC9}
\]
Here \(\mathcal T\) is an actual coherent quotient supported on a proper closed subset of \(B\). The rank-one statement follows from the ordinary triple-point calculation above.

Comparing (TC9) with the defining sequence of \(\mathcal I\) gives the exact class identity
\[
\boxed{
[\mathcal N]-[\mathcal O_G]
=i_*\bigl([\mathcal O_B(-\theta)]-[\mathcal O_B]-[\mathcal T]\bigr).
}
\tag{TC10}
\]
In particular, after twisting by \(m\theta\), the point-supported Euler correction is
\[
\begin{aligned}
\Delta_m
&=\chi(B,\mathcal O_B((m-1)\theta))
-\chi(B,\mathcal O_B(m\theta))
-\chi(B,\mathcal T(m\theta))\\
&=-\frac{(m+1)(m+2)(2m+3)}6
-\chi(B,\mathcal T(m\theta)),\qquad m\ge1.
\end{aligned}
\tag{TC11}
\]
The Grassmannian dimension formula used here is
\[
\chi(B,\mathcal O_B(k\theta))
=\frac{(k+1)(k+2)^2(k+3)}{12},\qquad k\ge0.
\]
Since \(\theta\) is ample, Serre vanishing gives \(\chi(B,\mathcal T(m\theta))=h^0(B,\mathcal T(m\theta))\ge0\) for all sufficiently large \(m\). Therefore
\[
\boxed{
\Delta_m\le-\frac{(m+1)(m+2)(2m+3)}6<0,
\qquad
\frac{\Delta_m}{\binom{m+2}{2}}
\le-\frac{2m+3}{3}.
}
\tag{TC12}
\]
Thus the half-conductor adjustment cannot provide the positive correction used by the normalized nodal selector when the virtual Euler term vanishes. This conclusion is already at the Euler-characteristic level. If one additionally proves higher-relative-cohomology vanishing for the adjusted sheaf, the same formula applies to its actual direct image. Such vanishing has not been assumed here.

The obstruction persists after tensoring by any fixed locally free factor \(\mathcal R\) on \(G\) of positive rank. Tensoring (TC10) is exact. The first two terms then have Hilbert-polynomial difference with leading coefficient
\[
-\frac{\operatorname{rank}\mathcal R}{3}m^3,
\]
because \(\deg_B\theta^4=2\), while \(\mathcal T\otimes\mathcal R|_B\) has nonnegative Euler characteristic for large twists. Hence a fixed tensor factor cannot reverse this sign. This does not exclude a genuinely different family of representations or a different geometric construction.

## Reduced-boundary obstruction

There is also an explicit obstruction to applying log-canonical vanishing to \((\bar G,D)\). Take the Grassmann chart
\[
U=\operatorname{span}\{(1,a,0,b),(0,c,1,d)\}.
\]
Eliminating \(x\) from (TC2) gives
\[
by=3(t^2-dz^2),
\qquad ay^2+3cyz^2+z^3+t^3=0.
\tag{TC13}
\]
The plane projection onto the last two gradient coordinates has rank one along \(b=0\). Work transversely at its generic point, over \(K=\mathbf C(a,c,d)\), with
\[
a\ne0,\qquad d^3\ne1.
\]
The normalized transverse surface is
\[
S=\operatorname{Spec}K[[A,B,C]]/(AC-B^2).
\]
Put \(L=a+3cA\), which is a unit. The normalization map is
\[
\begin{aligned}
b&=3(C-dA),\\
z&=-\frac{A^2+BC}{L},\qquad
t=-\frac{AB+C^2}{L},\\
y&=\frac{A^3+2B^3+C^3}{L^2}.
\end{aligned}
\tag{TC14}
\]
For verification, use the double cover \(A=u^2,B=uv,C=v^2\). With \(H=u^3+v^3\), the formulas become
\[
b=3(v^2-du^2),\quad z=-uH/L,\quad t=-vH/L,\quad y=H^2/L^2.
\]
Substitution gives both equations (TC13), and the rational inverse is
\[
A=z^2/y,\qquad B=zt/y,\qquad C=t^2/y.
\]
The map is finite as a map of completed local germs: its zero fiber requires \(v^2-du^2=u^3+v^3=0\), whose only solution is the origin when \(d^3\ne1\). Equivalently, \(\operatorname{Res}_r(1+r^3,r^2-d)=1-d^3\). The finite birational map from the normal \(A_1\) surface is therefore the normalization.

The reduced conductor is the image of the three distinct lines \(H=0\), and
\[
2D=\operatorname{div}_S(y).
\tag{TC15}
\]
On the minimal resolution, take the chart
\[
A=q,\qquad B=qr,\qquad C=qr^2.
\]
The exceptional curve \(E=(q=0)\) is the usual \((-2)\)-curve, and
\[
\pi^*y=\frac{q^3(1+r^3)^2}{(a+3cq)^2}.
\]
The three strict conductor branches meet \(E\) transversely at the three points \(r^3=-1\). Consequently
\[
\pi^*D=\widetilde D+\frac32E.
\]
The canonical residue pulls back without a zero or pole:
\[
\pi^*\left(\frac{dA\wedge dB}{A}\right)=dq\wedge dr.
\]
Thus \(a(E,S)=0\), and the log discrepancy is
\[
\boxed{A(E;S,D)=1-\frac32=-\frac12.}
\tag{TC16}
\]
In the original transverse coordinates,
\[
v_E(b,y,z,t)=(1,3,2,2),
\qquad v_E(a)=v_E(c)=v_E(d)=0.
\]
This valuation extends over the generic rank-one Grassmann stratum. Therefore \((\bar G,D)\) is not log canonical on a dense open subset of that stratum. Replacing the full conductor by its reduced support does not repair the nodal lc argument.

## Scope

The two obstructions are independent. The explicit valuation blocks the proposed reduced-boundary lc vanishing step. The self-dual-module argument proves that, even if one supplied a different vanishing theorem for the same half-conductor adjustment, its asymptotic point correction has the opposite sign to the desired positive selector.

For clarity, at a smooth generic conductor branch the ordinary multiplier ideal of \(2D\) is \(\mathcal O(-2D)\), whereas the half-conductor adjustment is \(\mathcal O(-D)\). They should not be identified. The nearby-boundary multiplier ideal is generically \(\mathcal O(-D)\), but its behavior at deeper strata requires its own calculation. None of these distinctions prevents a nonzero virtual-Euler leading term from dominating a lower-order local correction. The virtual-Euler-zero extension remains open beyond the mechanism excluded here.
