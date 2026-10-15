# The global obstruction to the AB opening

Date: 2026-10-16. Status: four exact syzygy functionals exclude the \(AB\) coefficient in every full homogeneous global tangent of the actual five-parameter family. Combined with the accepted boundary slices, they exclude the specified first-order local opening. No full local \(T^1\) image or higher-order nonsmoothability statement is asserted.

## Statement

Let \(R\) be the actual [chi-family ring](flag-coupled-union-chi-family.md), with its accepted standard quadratic basis, and let \(h:I\to R\) be any homogeneous degree-zero global tangent. Then

\[
\boxed{\ [h(yC)]_{AB}=0.\ }
\tag{1}
\]

Every companion on every other equation is allowed. The certificate works over the unspecialized ring \(\mathbf Q[r,s,t,\rho,\chi]\), so (1) holds at its generic fiber and at every specialization of this accepted free family. It does not assume the partial cochain constructed previously.

## Four exact syzygies

Put \(\delta=rst\), \(D_0=B-\rho z_0/2\), and use the actual equations

\[
\begin{aligned}
H&=yB-\rho(A-x+y/2)z_0,&Y&=yC,\\
P&=(A-x)C-(b-v)B,&K_i&=dz_i\quad(0\le i\le17),\\
K_b&=bz_0,&K_v&=vz_0.
\end{aligned}
\]

In particular, \(K_0=dz_0\). Write the actual opposite-scroll equation as

\[
F_{18}=z_0z_{18}-T_{18},\qquad
T_{18}=\sum_{i=0}^{17}M_i z_i,
\tag{2}
\]

where each \(M_i\) is linear in the homogeneous variables, with polynomial parameter coefficients. Such a decomposition exists because every term of the actual tail contains an index at most 17. Explicitly, that tail is

\[
\begin{aligned}
T_{18}={}&uz_{17}
+\sum_{n=0}^{16}(-1)^nr^ns^{n+1}
z_{\lfloor(18-n)/2\rfloor}z_{\lceil(18-n)/2\rceil}\\
&-r^{17}s^{16}uz_0+r^{16}s^{16}uz_1-r^{17}s^{17}z_0z_1\\
&+st(A+y/2)z_1-rstAz_0.
\end{aligned}
\tag{3}
\]

All the equations \(dz_i=0\), \(i\le17\), remain unchanged. Therefore the following are exact polynomial syzygies, before passage to \(R\):

\[
\begin{aligned}
S_1&=CH-D_0Y+\rho z_0P+\rho B(K_b-K_v)=0,\\
S_2&=bK_0-dK_b=0,\\
S_3&=vK_0-dK_v=0,\\
S_4&=z_{18}K_0-dF_{18}-\sum_{i=0}^{17}M_iK_i=0.
\end{aligned}
\tag{4}
\]

The last identity is the missing opposite-scroll compatibility condition. The helper chooses a factor \(z_i\), \(i\le17\), from each term of (3); its uncollected expression for \(S_4\) has 26 terms. The factor choice does not affect the polynomial identity.

## Exact coefficient functionals with all companions

Define four coefficients of a completely unrestricted cochain:

\[
a=[h(Y)]_{AB},\qquad
b_0=[h(K_b)]_{AB},\qquad
v_0=[h(K_v)]_{AB},\qquad
d_{18}=[h(K_0)]_{Bz_{18}}.
\]

Apply \(h\) to (4), reduce with the actual five-parameter normal form, and take the following standard cubic coefficients:

| Syzygy | Extracted normal-form coefficient | Complete resulting row |
| --- | --- | --- |
| \(S_1\) | \(AB^2\) | \(-a+\rho b_0-\rho v_0\) |
| \(S_2\) | \(ABd\) | \(-b_0\) |
| \(S_3\) | \(ABd\) | \(\delta d_{18}-v_0\) |
| \(S_4\) | \(Bz_{18}^2\) | \(d_{18}\) |

These are the full rows, not the rows obtained by setting omitted companions to zero. The [new certificate](flag-coupled-union-ab-obstruction36-calculation.py) multiplies each syzygy coefficient by every one of the 266 standard quadratics for that head. It retains all five parameter powers and asserts that every coefficient outside the displayed four columns is zero.

Since each row vanishes for a global tangent, their combination

\[
\operatorname{row}(S_1)
+\rho\operatorname{row}(S_2)
-\rho\operatorname{row}(S_3)
+\rho\delta\operatorname{row}(S_4)=-a
\tag{5}
\]

proves (1). No parameter division occurs. Equivalently, the displayed triangular four-column matrix has determinant \(-1\).

The terminal coefficient explains the obstruction geometrically. A nonzero \(AB\) source requires the \(AB\) coefficient at \(vz_0\), which in turn requires a \(Bz_{18}\) correction at \(dz_0\). But the opposite-scroll relation forces that latter coefficient to vanish. The other quadratic corrections in \(S_4\) cannot produce its detecting cubic \(Bz_{18}^2\).

## Consequence for the actual local opening

On the accepted [boundary slice](flag-coupled-union-attachment-syzygies.md)

\[
A=x=X,\qquad z_0=Z,\qquad z_1=rZ,
\]

with \(B,X,Z\) independent and all other coordinates zero, the previous two unrestricted syzygy constraints give

\[
h(yC)|_S=B(\kappa X+\lambda Z),
\qquad \kappa=[h(yC)]_{AB}.
\]

The new result makes \(\kappa=0\). On the actual \(z_0=1\), \(B\ne0\) chart, at the distinguished point

\[
P:\quad w=1,\quad B=\rho/2,\quad x=y=C=0,
\]

the fixed second local source is \(G=h(yC)|_{\mathrm{chart}}\). Therefore

\[
\boxed{\ G_x(P)=0\quad\text{for every full global tangent.}\ }
\tag{6}
\]

This first-order functional also respects the intrinsic local tangent quotient for the fixed marked germ. Its equations are

\[
q_\chi=y(B-\rho/2)-\rho x(w-1)
+\frac{\rho\chi C^2}{rB},\qquad g=yC.
\]

The second component of a Jacobian correction is \(C\xi_y+y\xi_C\), whose derivative in \(x\) at \(P\) is zero. The defining equations have no linear terms at \(P\), so changing representatives by their multiples also leaves (6) unchanged. Thus \(G_x(P)\) descends to a linear functional on this local \(T^1\) presentation; it is not an artifact of selecting a particular ambient coordinate correction.

The [smooth local family](flag-coupled-union-chi-local-opening.md)

\[
q_\chi=\epsilon C,\qquad yC=\epsilon AB
\tag{7}
\]

has \(G_x(P)=B(P)=\rho/2\ne0\). Consequently its first-order class, with the stated marking and parameter, cannot be the restriction of a global homogeneous deformation of the actual generic fiber. In particular no completion of the previously proposed partial cochain can realize it. This excludes that first-order local class; it does not compute the rest of the local image, exclude other local smoothing classes, or exclude ramified and higher-order global paths.

The earlier partial cochain illustrates the precise missing equation. Its coefficients are

\[
a=1,\quad b_0=0,\quad v_0=-1/\rho,
\quad d_{18}=-1/(\rho rst).
\]

They satisfy the first three displayed rows but fail the fourth. The obstruction persists after arbitrary changes to every other companion, by the complete coefficient statement above.

## Executed scope

The helper verified four exact polynomial syzygies and all four unrestricted coefficient rows over \(\mathbf Q[r,s,t,\rho,\chi]\). The coefficient recursion visited 6538 entries. Its record is `temp/section-ring/coupled-union-ab-obstruction36.json`.

```sh
uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/flag-coupled-union-ab-obstruction36-calculation.py
```

The accepted flat family, its standard-monomial basis, and the earlier slice theorem are inputs. No full tangent solve, earlier character calculation, flatness certificate, or evaluation-neighborhood expansion was repeated. The batch-35 files remain unchanged.
