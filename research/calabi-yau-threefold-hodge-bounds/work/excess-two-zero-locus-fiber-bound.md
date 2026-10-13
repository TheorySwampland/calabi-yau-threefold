# Zero-locus obstruction to the largest exceptional fiber

Date: 2026-10-14.

Status: new intersection-theoretic deduction, pending independent review. No smoothness or normality of the exceptional fiber is assumed.

## Setting

Retain the [degree-two residual configuration](ample-bundle-excess-two-section-zero-residual.md). Thus \(Y\) is a smooth complex Fano variety, \(\operatorname{Pic}(Y)=\mathbf Z[H]\), and

\[
n=r+3\ge11,\qquad
\operatorname{rk}E=r,\qquad
\det E=\frac{r+2}{2}H.
\]

On \(p:P=\mathbf P_Y(E)\to Y\), use the quotient convention and write \(\xi=c_1(\mathcal O_P(1))\). The semiample divisor

\[
D=2\xi-p^*H
\]

supports the birational second contraction \(\varphi:P\to T\). Its prime exceptional divisor is

\[
A\in|\xi-p^*H|,
\qquad A=(t=0),
\qquad 0\ne t\in H^0(Y,E\otimes H^{-1}).
\]

Write \(B=\varphi(A)\), \(Z_0=Z(t)_{\mathrm{red}}\), and \(m=\dim A-\dim B\). The established residual bounds are

\[
r\le m\le r+2,\qquad
\dim A=2r+1,\qquad
3\le\dim Z_0\le r+1.
\]

## Largest-fiber exclusion

**Proposition.** One has \(m\le r+1\), equivalently \(\dim B\ge r\).

Choose an integral projective curve \(\Gamma\subset Z_0\), and let \(j:C\to\Gamma\hookrightarrow Y\) be its normalization. The pullback section \(j^*t\) vanishes identically, so the finite base-change map

\[
\theta:\mathbf P_C(j^*E)\longrightarrow P
\]

has image contained in \(A\). Its composite with \(\varphi\) consequently has image contained in \(B\).

Put \(\zeta=c_1(\mathcal O_{\mathbf P_C(j^*E)}(1))\) and \(h=j^*H\). The projective-bundle formula gives

\[
\begin{aligned}
\int_{\mathbf P_C(j^*E)}\theta^*D^{\,r}
&=\int_{\mathbf P_C(j^*E)}(2\zeta-p_C^*h)^r\\
&=2^r\deg j^*(\det E)-r\,2^{r-1}\deg h\\
&=2^{r-1}\bigl((r+2)-r\bigr)\deg h\\
&=2^r\deg h>0.
\end{aligned}
\tag{1}
\]

Here terms with two factors pulled back from \(C\) vanish, while \(p_{C*}\zeta^{r-1}=1\) and \(p_{C*}\zeta^r=c_1(j^*E)\).

If \(m=r+2\), then \(\dim B=r-1\). Some positive multiple of \(D\) is the pullback of an ample line bundle on \(T\). Its pullback to \(\mathbf P_C(j^*E)\) therefore has zero \(r\)-th self-intersection, since its morphism has image of dimension at most \(r-1\). This contradicts (1).

Thus \(m=r+2\) is impossible. In particular the smooth del Pezzo fiber alternative left in the [smooth-fiber note](ample-bundle-excess-two-hyperplane-smooth-fiber.md) is excluded, as are all singular fibers of that general dimension.

## Further restriction when the center has dimension \(r\)

**Proposition.** If \(m=r+1\), then \(\dim Z_0\le r\). Consequently \(A\) is normal.

Suppose an irreducible component of \(Z_0\) has dimension \(r+1\), and take a smooth projective resolution \(j:S\to Z_0\hookrightarrow Y\) of that component. Set \(h=j^*H\) and \(V=j^*E\). Again \(\mathbf P_S(V)\to P\) maps into \(A\), and the morphism defined by the pulled-back \(D\) has image of dimension at most \(\dim B=r\).

Use the formal rational twist \(V(-h/2)\): its Chern and Segre classes are defined by replacing each Chern root \(\alpha_i\) of \(V\) by \(\alpha_i-h/2\). Write

\[
\eta=\zeta-\frac12p_S^*h,\qquad
s_j=p_{S*}\eta^{r-1+j}.
\]

Since \(2\eta\) is the pullback of \(D\), its powers of degree greater than \(r\) vanish as numerical classes. Hence \(s_j=0\) numerically for every \(j\ge2\), while

\[
s_0=1,\qquad
s_1=c_1(V)-\frac r2h=h.
\]

The projective-bundle recurrence, or equivalently the inverse relation between Chern classes and these Segre classes, now gives

\[
c_j\bigl(V(-h/2)\bigr)=h^j
\qquad (0\le j\le r+1)
\]

numerically. But a formal twist of a rank-\(r\) bundle still has no Chern class of degree \(r+1\). Therefore \(h^{r+1}=0\), contradicting

\[
\int_S h^{r+1}>0,
\]

because \(j\) is birational onto a projective variety of dimension \(r+1\) and \(H\) is ample. This proves \(\dim Z_0\le r=n-3\).

Outside \(p^{-1}(Z_0)\), the divisor \(A\) is a relative hyperplane bundle and is smooth. The remaining set has dimension at most

\[
\dim p^{-1}(Z_0)\le r+(r-1)=2r-1=\dim A-2.
\]

Thus \(A\) is regular in codimension one. It is an integral Cartier divisor in the smooth variety \(P\), hence is Cohen–Macaulay and satisfies \(S_2\). Serre's normality criterion proves that \(A\) is normal.

## Scope

The first proposition uses only the positive-dimensional zero locus, the determinant identity, and semiampleness of the contraction divisor. It removes the largest general fiber dimension without a classification theorem.

The second proposition is conditional only on \(m=r+1\); it improves the zero-locus bound to \(3\le\dim Z_0\le n-3\) and proves normality of the whole exceptional divisor. It does not assert smoothness of the general fiber or global extension of a quotient vector bundle across \(Z_0\).

The continuation in [the singular-fiber exclusion](excess-two-singular-fiber-exclusion.md) removes the remaining dimensions \(r\) and \(r+1\), using the projective-space and quadric models and the nonzero restricted section.
