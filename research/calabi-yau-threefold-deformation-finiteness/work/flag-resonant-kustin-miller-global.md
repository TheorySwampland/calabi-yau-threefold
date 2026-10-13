# The prescribed local smoothing slots do not all extend globally

## Result

The [new global-stratum continuation](flag-coupled-global-stratum.md) changes the short apex, integrates the gamma direction exactly and lifts a new zero-character tangent through order three. The [endpoint divisibility theorem](flag-coupled-endpoint-divisibility.md) explains the persistent beta obstruction on these strata, while the [five-slot Pfaffian family](flag-coupled-pfaffian-escape.md) supplies additional local smoothings with globalization still unresolved.

A contracted full affine chart has a [Kustin–Miller smoothing](flag-coupled-local-smoothing.md) whose three off-diagonal slots can be chosen so that six visible global corrections are homogeneous quadrics. That local construction also lifts through the uncontracted path to an explicit sixteen-equation smoothing of the original full coupled chart. The full projective ideal imposes additional conditions on the contracted path. On the global stratum specified below, two of these three prescribed tangent slots fail to extend, even after allowing every quadratic companion and corrections supported outside the \(b\)-chart. The third slot does extend.

This is an obstruction to the stated global equation prescriptions. It is not an obstruction to the affine smoothing itself, to every choice of local coordinates or slot sections, or to all global deformations of the projective threefold.

## Starting stratum

Start with the apex-\(u\) \(B\)-scroll fiber. Write
\[
A=a_3,\quad B=a_4,\quad C=a_5,\quad E=a_6.
\]
Contract the remaining \(A\)-path with apex \(b=b_1\):
\[
AC=bB,\qquad AE=bC,\qquad BE=C^2.
\tag{1}
\]
Also set the rolling parameter \(s=1\), so that its four changed equations are
\[
Ty=va+vp,\qquad yq=Td+vT,\qquad
yc=T(u-v)+bT,\qquad uy=Ta+pT.
\tag{2}
\]
The parameters \(r,\tau\) of the earlier three-parameter coupling are zero here. Thus this is a specified combined stratum, rather than an assertion about every fiber of that family.

The construction preserves the old leading monomials. For (1), assign the path heights \(0,1,4,9\) to \(A,B,C,E\), as in the bilateral-scroll script. For (2), add a large positive multiple of the old \(a\)-degree to the weight. This leaves (1) and the old equations homogeneous for the added functional and makes the new rolling tails smaller. Constructing the new syzygy system reduces all \(6{,}821\) shared pairs to zero. The resulting basis is monic with the old squarefree initial ideal, so the new fiber is reduced and projectively flat in the corresponding height degeneration.

On \(b=1\), put
\[
\delta=u-v+1=pc-v+1,\qquad Y=y/\delta.
\]
Near the point where \(p=c=v=x=Y=A=E=0\), the element \(\delta\) is a unit. The \(A\)-scroll eliminates \(C=AE\) and \(B=A^2E\). The full remaining affine ideal is
\[
(cA,YE,pA,pE,pv-cY^2,vx-cpY,c(p^2-xY)).
\tag{3}
\]
The local construction replaces its presentation using the matrix
\[
M=\begin{pmatrix}
c&\alpha&0&0\\
0&Y&\beta&0\\
\gamma&0&x&-Y
\end{pmatrix}
\]
and gives the seven equations
\[
\begin{gathered}
cA+\alpha E=0,\qquad YE+\beta v=0,\qquad
\gamma A+xv-cpY=0,\\
pA-\alpha\beta Y=0,\qquad pE+c\beta Y=0,\qquad
pv-cY^2=0,\\
cp^2-cxY-\alpha\beta\gamma=0.
\end{gathered}
\tag{4}
\]
The [separate local calculation](flag-coupled-local-smoothing.md) establishes the smoothing; the present note records only its attempted homogeneous extension. The changed component and conductor geometry are described in [flag-coupled-toric-chart.md](flag-coupled-toric-chart.md).

## Visible quadratic prescription

Let
\[
\Delta=u-v+b.
\]
Choose the slots on \(b=1\) as
\[
\alpha=\eta_\alpha\delta,\qquad
\beta=\eta_\beta,\qquad
\gamma=\eta_\gamma.
\tag{5}
\]
The relation \(\Delta v=b(d+v)\) on the starting fiber explains why the apparent denominator in the \(YE\) equation can be cleared quadratically. Equations (4) suggest the following six homogeneous equations:
\[
\begin{aligned}
cA&=-\eta_\alpha\Delta E,\\
yE&=-\eta_\beta b(d+v),\\
vx-pT&=-\eta_\gamma bA,\\
pA&=\eta_\alpha\eta_\beta by,\\
pE&=-\eta_\beta bT,\\
Tx-up&=-\eta_\alpha\eta_\beta\eta_\gamma b\Delta.
\end{aligned}
\tag{6}
\]
Setting the three parameters equal gives the candidate one-parameter smoothing. The calculation tests whether its three first-order parts can occur in the full global ideal, permitting arbitrary companion changes to the other equations.

## Complete companion solve

After (1)–(2), the residual independent degree coordinates may be taken as
\[
(u,A,E,z_0,z_{18},p).
\tag{7}
\]
The three prescribed tangent characters are
\[
\begin{aligned}
\chi_\alpha&=-\deg u-\deg A+\deg E+\deg p,\\
\chi_\beta&=2\deg u-\deg E-\deg p,\\
\chi_\gamma&=\deg A-\deg p.
\end{aligned}
\tag{8}
\]
They are distinct, so their first-order compatibility conditions separate even when the parameters are later identified.

For each character, the solver includes every pair consisting of a quadratic generator and a degree-two standard monomial with that correction character. It imposes every relevant syzygy of the complete global ideal. The six equations in (6) are constrained only on the \(b\)-chart: if \(h_g\) is the unknown correction and \(h_g^{\mathrm{prescribed}}\) the indicated one, the additional constraint is
\[
b\bigl(h_g-h_g^{\mathrm{prescribed}}\bigr)=0
\quad\text{in }R_3.
\tag{9}
\]
Because the starting ring is reduced, \(\operatorname{Ann}(b^n)=\operatorname{Ann}(b)\). Thus (9) allows every correction whose difference vanishes after localizing at \(b\), rather than fixing an unnecessarily rigid global representative. Other generators, including all three \(A\)-scroll equations, remain free to receive companions.

The exact rational linear systems give:

| Prescribed slot | Quadratic unknown | Extension |
|---|---:|---|
| \(\alpha=\eta_\alpha\delta\) | 12 | inconsistent |
| \(\beta=\eta_\beta\) | 70 | inconsistent |
| \(\gamma=\eta_\gamma\) | 81 | exists |

For the third slot, one extension changes only
\[
vx=pT-\eta_\gamma bA,
\qquad
xd=aT+\eta_\gamma Av
\tag{10}
\]
to first order. The calculation does not claim an exact polynomial integration of (10).

The script [flag-resonant-kustin-miller-global-calculation.py](flag-resonant-kustin-miller-global-calculation.py) constructs this new fiber, its full syzygies, all character-compatible quadratic unknowns, and the localized constraints (9). It records the inconsistent augmented systems and the successful correction vector. The exploratory calculation took approximately half a second.

## Interpretation

The contracted coordinates \(B,C\) disappear from the affine presentation (3), but their global quadratic relations continue to impose conditions. For example, formally using \(C=AE\) in the local family forces corrections to \(cC\) and \(YC\); after rehomogenization these need not be regular quadrics. The companion solve includes such relations and shows that the visible prescription (6) cannot be extended on this global stratum.

This failure does not contradict local flat smoothability. It also does not rule out changing the slot sections, changing the local lifting representatives, moving to a different global stratum, or finding a deformation outside this Kustin–Miller presentation. It supplies an explicit gap between the available full local smoothing and the desired polarized global smoothing.

## Reproduction

~~~sh
uv run python research/calabi-yau-threefold-deformation-finiteness/work/flag-resonant-kustin-miller-global-calculation.py
~~~
