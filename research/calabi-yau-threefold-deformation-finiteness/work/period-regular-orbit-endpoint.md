# A regular nilpotent orbit cannot retain both middle endpoints

Date: 2026-10-16. This gives an endpoint estimate for an **exact** horizontal regular nilpotent orbit of weight three and Hodge numbers \((1,1,1,1)\). On every polarized interval of length \(L\), at least one endpoint has middle Higgs norm at most \(1/L\). If the outer Higgs arrows tend to zero at both endpoints of a sequence with \(L\to\infty\), then the normalized monodromy tends to the identity at at least one endpoint. The statement is invariant under independent real symplectic endpoint normalizations.

This does not yet exclude two retained endpoints for an arbitrary horizontal period map on a finite annulus. Such a map has a periodic correction to its nilpotent motion; the missing uniform comparison is specified below.

## Statement

Let \(V_{\mathbf R}\) have dimension four and real symplectic form \(Q\). Use the polarization convention in which

\[
H(v,w)=iQ(v,\overline w)
\]

is positive on \(H^{3,0}\) and negative on \(H^{2,1}\). Let \(N\in\mathfrak{sp}(V_{\mathbf R},Q)\) be regular nilpotent, so \(N^4=0\) and \(N^3\ne0\). Suppose

\[
\Phi(z)=e^{zN}F
\tag{1}
\]

is horizontal and polarized whenever \(\operatorname{Im}z\) lies in an interval containing \([y_1,y_2]\). Set \(L=y_2-y_1>0\). Write \(\alpha(y)\) and \(\beta(y)\) for its outer and middle Higgs norms, evaluated on \(\partial/\partial z\). Use the induced line metrics, for which the symmetric-cube upper-half-plane model has \(\beta(y)=1/y\). Then

\[
\boxed{\min\{\beta(y_1),\beta(y_2)\}\le\frac1L.}
\tag{2}
\]

Moreover, for a constant depending only on the metric convention,

\[
\boxed{
\min_{i=1,2}\|N\|_{h(\Phi(iy_i))}
\le C\left(\max_{i=1,2}\alpha(y_i)+\frac1L\right).
}
\tag{3}
\]

The same conclusions hold at arbitrary real parts, since \(e^{xN}\) is real symplectic.

## Exhaustive contact normal form

Choose a real Jordan basis \((e_0,e_1,e_2,e_3)\) with

\[
Ne_0=0,\qquad Ne_j=e_{j-1}\quad(1\le j\le3),
\]

\[
Q(e_0,e_3)=s,\qquad Q(e_1,e_2)=-s,\qquad s\in\{1,-1\},
\tag{4}
\]

and all other independent pairings zero. Such a basis can be obtained directly from a real cyclic vector \(v\). The form \(Q(v,N^3v)\) is nonzero on a cyclic vector. Replacing \(v\) by \(v+cN^2v\) changes \(Q(v,Nv)\) by \(2cQ(v,N^3v)\), so it can be made zero. The chain \((N^3v,N^2v,Nv,v)\), followed by a common real scaling, then gives (4).

Write an initial top vector as \(\Omega=(a,b,c,d)^t\). Horizontality and isotropy of \(F^2\) imply the contact identity

\[
Q(\Omega,N\Omega)=s(c^2-2bd)=0.
\tag{5}
\]

Here \(d\ne0\). Otherwise (5) forces \(c=0\), putting \(\Omega\) in the complexification of the real isotropic plane \(\langle e_0,e_1\rangle\), where \(H(\Omega,\Omega)=0\). After scaling the lift, take \(d=1\), write \(c=\tau\), and obtain

\[
\Omega=\left(\frac{\tau^3}{6}+\kappa,\frac{\tau^2}{2},\tau,1\right)^t.
\]

The entire orbit therefore has the explicit lift

\[
\Omega(z)=
\left(
\frac{(\tau+z)^3}{6}+\kappa,
\frac{(\tau+z)^2}{2},
\tau+z,
1
\right)^t.
\tag{6}
\]

Its first two filtration steps are necessarily

\[
F^3(z)=\mathbf C\Omega(z),\qquad
F^2(z)=\langle\Omega(z),N\Omega(z)\rangle.
\tag{7}
\]

Indeed the two displayed vectors are independent because \(d=1\) makes \(\Omega\) cyclic for \(N\), and horizontality places both in the two-dimensional \(F^2(z)\). Thus (6) covers every polarized horizontal regular orbit, including both real nilpotent signs.

## Metric and middle arrow

Put

\[
t=y+\operatorname{Im}\tau,\qquad
A=-2s\operatorname{Im}\kappa,\qquad B=\frac{4s}{3}.
\]

A direct pairing in (6) gives

\[
h(y):=H(\Omega(iy),\Omega(iy))=A+Bt^3.
\tag{8}
\]

The real part of \(\tau+z\) disappears because its action is real symplectic. If \(V=N\Omega\), then

\[
H(\Omega,V)=\frac{i}{2}h',\qquad H(V,V)=\frac14h''.
\]

Consequently the Hermitian Gram determinant on \((\Omega,V)\) is

\[
\det H=\frac{hh''-h'^2}{4}=-\frac{D}{4},
\qquad
D=h'^2-hh''=3Bt(Bt^3-2A).
\tag{9}
\]

The polarized region is exactly

\[
h>0,\qquad D>0.
\tag{10}
\]

These conditions give a positive top line in an isotropic plane of signature \((1,1)\), whose conjugate completes the pure Hodge decomposition.

Orthogonally project \(V\) away from \(\Omega\):

\[
W=V-\frac{H(V,\Omega)}h\Omega.
\]

Then \(W\) spans \(H^{2,1}\), and

\[
-H(W,W)=\frac{D}{4h},\qquad
\alpha^2=\frac{D}{4h^2}.
\tag{11}
\]

The contact identity and its derivative imply

\[
Q(\Omega,V)=Q(\Omega,N^2\Omega)=0.
\]

Thus all terms introduced by the projection disappear from the alternating pairing, giving

\[
Q(W,\partial_zW)
=Q(V,N^2\Omega)
=-Q(\Omega,N^3\Omega).
\]

The absolute value of the final expression is

\[
q_3=|s|=\frac{|h'''|}{8}.
\]

Dividing by \(-H(W,W)\) computes the middle Higgs coefficient. Therefore

\[
\boxed{
\beta=
\frac{4q_3h}{D}
=\frac{|h'''|h}{2D}
=\frac{|A+Bt^3|}{|t|\,|Bt^3-2A|}.
}
\tag{12}
\]

All formulas are intrinsic to the polarized flag, despite the nonorthonormal Jordan coordinates used to derive them.

## Polarized interval

Reflecting \(t\) and reversing the interval exchanges the two signs of \(B\), without changing its length or the endpoint minimum in (2). It therefore suffices to treat \(B=-b<0\), with \(b>0\).

Suppose first that \(A>0\), and set \(R=(A/b)^{1/3}\). Equations (8)–(10) give exactly two connected polarized intervals:

\[
0<t<R,
\qquad\text{or}\qquad
-\infty<t<-2^{1/3}R.
\tag{13}
\]

On the finite interval, (12) becomes

\[
\beta(t)=\frac{R^3-t^3}{t(t^3+2R^3)}\le\frac1{2t}.
\tag{14}
\]

For an interval of length \(L\) inside this component, its right endpoint has \(t\ge L\). Its middle norm is therefore at most \(1/(2L)\).

On the negative half-line put \(x=-t\) and \(r=2^{1/3}R\). Then \(x>r\), and

\[
\beta(t)=\frac{x^3+R^3}{x(x^3-2R^3)}\le\frac1{x-r}.
\tag{15}
\]

For the inequality, factor \(x^3-2R^3=(x-r)(x^2+rx+r^2)\). The remaining comparison is

\[
x^3+R^3\le x(x^2+rx+r^2),
\]

which follows from \(R^3\le rx^2+r^2x\) for \(x>r\). The left endpoint of any length-\(L\) interval in this half-line has \(x-r\ge L\), so its middle norm is at most \(1/L\).

Finally suppose \(A\le0\), and put \(R=(|A|/b)^{1/3}\), allowing \(R=0\). The only polarized component is \(t<-R\). For \(x=-t>R\),

\[
\beta(t)=\frac{x^3-R^3}{x(x^3+2R^3)}\le\frac1x.
\tag{16}
\]

At the left endpoint of a length-\(L\) interval, \(x\ge L\), giving the same bound. Equations (14)–(16), and reflection for the other sign, prove (2).

## Nilpotent norm and endpoint disappearance

At a fixed pure flag \(F_*\), let \(\mathfrak k_*\) be the Lie algebra of its compact real stabilizer \(\mathrm U(1)\times\mathrm U(1)\). The infinitesimal real action has kernel \(\mathfrak k_*\). No nonzero element of this compact Lie algebra is nilpotent.

Intersect the real nilpotent cone with the unit sphere for the Hodge operator norm. This is a compact set, disjoint from \(\mathfrak k_*\). The norm of its infinitesimal action therefore has a positive minimum. By homogeneity,

\[
\|N\|_{h(F_*)}\le C\|N_D(F_*)\|
\tag{17}
\]

for every real nilpotent \(N\). Real symplectic invariance gives the same constant at every pure flag. For the horizontal orbit (1), its infinitesimal action is the real derivative of that orbit, and its norm is comparable to the norm of its Hodge arrows. Hence

\[
\|N\|_{h(\Phi(iy))}\le C\bigl(\alpha(y)+\beta(y)\bigr).
\tag{18}
\]

Selecting the endpoint supplied by (2) proves (3).

In particular, suppose \(L_j\to\infty\), independently normalized endpoint flags converge to pure flags, and both endpoint outer arrows tend to zero. Then

\[
\min_{i=1,2}\|N_j\|_{h(\Phi_j(iy_{i,j}))}\longrightarrow0.
\]

After passing to a subsequence, one fixed endpoint has \(N_j\to0\) in its normalized frame, and therefore \(e^{N_j}\to I\). If both normalized endpoint monodromies already have limits, at least one limit is the identity. Two nonidentity rank-one middle limits cannot both be retained by such exact orbits.

This agrees with the [finite MUM collar model](period-mum-finite-collar-model.md): its lower endpoint retains a middle transvection, and its opposite endpoint loses the full monodromy. The [constant-end symmetric-cube model](period-constant-end-mum-collar.md) allows both endpoint monodromies to disappear, while their relative Hodge frames can still diverge. Neither construction contradicts (2) or (3).

## Limitation for an actual finite collar

A general horizontal map with period action \(e^N\) has the form

\[
\Phi(z)=e^{zN}\Psi(z),\qquad\Psi(z+1)=\Psi(z),
\]

where the untwisted flag \(\Psi\) need not be constant. The cubic expression (8), the exact relation (12), and the resulting endpoint inequality have only been proved here for constant \(\Psi\).

Local Fourier estimates make the periodic correction small well inside a long collar after normalization at that location. They do not, by themselves, supply a single exact horizontal orbit with a controlled comparison in both endpoint normalizations, especially when the regular nilpotent approaches lower-rank strata. Ordinary compact convergence on the adjacent components does not state the needed uniform comparison either.

Consequently this note establishes an obstruction to **two retained endpoints in the exact-orbit class**, and a necessary target for any general finite-collar theorem. It does not exclude arbitrary regular-MUM collars, replace exact monodromy by its cube or semisimplification, or resolve gluing of the full stable tree. The proof above is elementary and no computational certificate is required or rerun.
