# Smooth realization of the collar exterior

Date: 2026-10-12. Scope: smooth topology, a relative \(\mathrm{SU}(3)\) structure, and the exterior presentation in [flag-degree-four.md](flag-degree-four.md). The construction below realizes unbounded degree and the fixed Chern pairing on actual smooth manifolds containing a primitive toric collar. It does not construct a complex or projective Calabi–Yau threefold, a degeneration, or a realization of the exterior of the flag Stanley–Reisner scheme.

## Result

For every \(L\ge1\), put \(d=6(L+31)\). There is a closed simply connected smooth six-manifold \(X_d\), a primitive class \(H\in H^2(X_d,\mathbf Z)\), and an embedded collar

\[
M=T^3\times D^3\subset X_d,\qquad Y=\partial M,
\]

with the following properties.

* The integral cohomology is torsion-free, \(H^2(X_d,\mathbf Z)=\mathbf ZH\), and \(b_3(X_d)=4\). All Betti numbers are independent of \(L\).
* The core torus is primitive in \(H_3(X_d,\mathbf Z)\), and \(H|_M=0\).
* A global \(\mathrm{SU}(3)\) structure agrees near \(M\) with the usual toric structure on a neighborhood of a phase torus in \((\mathbf C^*)^3\). Its Chern classes satisfy

    \[
    c_1(X_d)=0,\qquad H^3=d,\qquad c_2(X_d)H=12.
    \tag{1}
    \]

* For \(E=\overline{X_d\setminus M}\), the exterior tuple from [flag-degree-four.md](flag-degree-four.md#relative-chern-class) is

    \[
    \boxed{
    H_2(E,\mathbf Z)=\mathbf Zg,\quad
    e=0,\quad p=dg,\quad q=12g,\quad\ell(g)=1.}
    \tag{2}
    \]

These are realized exterior classes, rather than an abstract lattice assignment. Their quotient is

\[
H_2(E,\mathbf Z)/(\mathbf Ze+\mathbf Zp)
 =\mathbf Z/d,\qquad
\operatorname{ord}[q]
 =\frac{L+31}{\gcd(L+31,2)}.
\tag{3}
\]

There is also a global closed complex-valued three-form equal to the toric volume form near \(M\), with a nonzero period on its core torus. This closed form and the volume form of the global \(\mathrm{SU}(3)\) structure agree near \(M\); no equality away from the collar is asserted.

## Ambient manifold

The numerical realization in [smoothing-chern.md](smoothing-chern.md#smooth-topological-realization) applies to every positive multiple \(d\) of six. Take Wall data

\[
H^2(N_d,\mathbf Z)=\mathbf ZH,\qquad
H^3=d,\qquad p_1(N_d)H=-24,\qquad b_3(N_d)=2.
\tag{4}
\]

The realization congruence on \(aH\) is

\[
4da^3+24a\equiv0\pmod{24}.
\]

It holds because \(6\mid d\). The cubic parity condition also holds in rank one, and the prescribed third Betti number is even. Wall's theorem therefore supplies a closed simply connected smooth spin manifold with torsion-free cohomology and (4); see [Schreieder–Tasin, §2.1.2](https://arxiv.org/pdf/1606.09237) for the realization statement.

Set

\[
X_d=N_d\mathbin{\#}(S^3\times S^3).
\tag{5}
\]

The connected sum preserves the degree-two cubic and the first Pontryagin pairing, while raising \(b_3\) to four. It is still simply connected and spin, with torsion-free cohomology. Choose the connected-sum ball away from

\[
S=S^3\times\{\mathrm{point}\}
\subset S^3\times S^3.
\]

The resulting embedded \(S\subset X_d\) has a product normal neighborhood \(S^3\times D^3\) and represents a primitive middle-dimensional homology class. Its dual is the other sphere factor, with both factors avoiding the connected-sum ball. The class \(H\) restricts to zero on this entire neighborhood because \(H^2(S^3\times D^3,\mathbf Z)=0\).

The next step replaces \(S\) by an embedded torus in the same homology class. This is the extra geometric datum absent from the earlier numerical realization.

## Primitive torus

Use a Borromean link \(K_1\sqcup K_2\sqcup K_3\) in \(S=S^3\times\{0\}\). Zero-framed surgery on this link is \(T^3\). A direct Kirby-calculus proof is given in [Cha–Powell, Lemma 2.1](https://www.maths.gla.ac.uk/~mpowell/link-zero-surgery.pdf): the handle description of \(T^2\times D^2\) converts its two dotted handles into zero-framed handles without changing the boundary. The handle operation is smooth and supplies the required diffeomorphism of surgery boundaries.

Each \(K_i\) is individually unknotted, so it bounds an embedded disk in \(S^3\); the three disks need not be mutually disjoint there. Push the interior of disk \(i\) into a small fixed normal ray \(\mathbf R_{>0}v_i\subset D^3\), taking the three rays distinct. Its boundary remains \(K_i\). The resulting disks in \(S^3\times D^3\) are pairwise disjoint: equality of two interior points would require a positive multiple of \(v_i\) to equal a positive multiple of \(v_j\). Their interiors miss \(S\).

Near each boundary, the disk can be rounded so its inward tangent is normal to \(S\). Its normal bundle in the six-manifold has rank four. The prescribed zero framing along \(K_i\) is a two-frame in that rank-four bundle. It extends over the disk because

\[
\pi_1(V_{4,2})=0,
\tag{6}
\]

where \(V_{4,2}\) is the Stiefel manifold of ordered orthonormal two-frames in \(\mathbf R^4\). The fibration \(S^2\to V_{4,2}\to S^3\) proves (6).

Thickening each disk by this extended two-frame gives a disjoint embedded surgery handle \(D^2\times D^2\). Ambient surgery replaces its attaching \(S^1\times D^2\) in \(S\) by \(D^2\times S^1\). Performing all three surgeries yields a smooth embedded \(T\cong T^3\) in the original neighborhood \(S^3\times D^3\).

The oriented surgery trace, mapped into that neighborhood, gives

\[
[T]=[S]\quad\text{in }H_3(S^3\times D^3,\mathbf Z).
\tag{7}
\]

Consequently \(\delta=[T]\in H_3(X_d,\mathbf Z)\) is primitive. This torus is not null-homologous in a small six-ball.

Its oriented normal rank-three bundle is trivial. Indeed, both \(X_d\) and \(T^3\) are spin, so the Whitney formula gives

\[
w_2(\nu_T)=w_2(TX_d|_T)-w_2(TT)=0.
\]

Over a three-dimensional CW complex, an oriented rank-three bundle is classified by \(w_2\): the relevant homotopy groups of \(BSO(3)\) are \(\pi_2=\mathbf Z/2\) and \(\pi_3=0\). Thus a tubular neighborhood is \(M\cong T^3\times D^3\). It can be taken inside the original \(S^3\times D^3\), so \(H|_M=0\).

## Relative \(\mathrm{SU}(3)\) extension

The collar has its usual toric complex coordinates

\[
z_j=\exp(x_j+i\theta_j),\qquad
\Omega_{\mathrm{tor}}
 =\bigwedge_{j=1}^3(dx_j+i\,d\theta_j).
\tag{8}
\]

Here the \(x_j\) vary in a small ball and the \(\theta_j\) have period \(2\pi\). The flat Hermitian metric and (8) specify an \(\mathrm{SU}(3)\) structure. The tubular identification can be chosen to make its induced spin structure agree with the restriction of the spin structure on \(X_d\).

To see the last point, start with any oriented normal framing. The possible discrepancy is an element of \(H^1(T^3,\mathbf Z/2)\). Changing the normal framing by a map \(R:T^3\to SO(3)\) changes the induced spin structure by its class on fundamental groups. Every discrepancy is obtained by rotating around a fixed axis through angle

\[
n_1\theta_1+n_2\theta_2+n_3\theta_3,
\qquad n_j\in\{0,1\}.
\]

The inclusion \(SO(3)\to SO(6)\) induces an isomorphism on \(\pi_1\), so the normal-framing adjustment removes the discrepancy.

Choose a Riemannian metric on \(X_d\) extending the collar metric. For this spin metric, a compatible \(\mathrm{SU}(3)\) structure is a unit positive spinor. Indeed

\[
\operatorname{Spin}(6)\cong SU(4),\qquad
SU(4)/SU(3)\cong S^7.
\tag{9}
\]

The specified collar structure is therefore a section of the unit-spinor \(S^7\)-bundle there. It extends to all of \(X_d\): all relative obstruction groups use \(\pi_k(S^7)\) for \(k\le5\), which vanish. The extension can be smoothed while fixed on a slightly smaller collar.

This supplies a global \(\mathrm{SU}(3)\) structure with its prescribed local toric structure. In particular \(c_1=0\), and

\[
p_1=c_1^2-2c_2=-2c_2
\]

gives \(c_2H=12\) from (4)–(5). Its top Chern number is \(\chi(X_d)=0\), since \(b_2=1\) and \(b_3=4\). This relative construction is stronger than merely choosing some almost complex structure with \(c_1=0\); the latter also follows from [Schreieder–Tasin, Proposition 8](https://arxiv.org/pdf/1606.09237).

The local toric tangent framing extends as an \(\mathrm{SU}(3)\) reduction, not necessarily as a global tangent framing. No closedness or integrability of the global \(\mathrm{SU}(3)\) structure is asserted.

## Exterior class

Let \(E=\overline{X_d\setminus M}\) and \(A=H_2(E,\mathbf Z)\). The pair sequence, excision, and the product collar give

\[
H_3(X_d,\mathbf Z)
\xrightarrow{\,\cdot\delta\,}\mathbf Z
\xrightarrow{1\mapsto e}A
\longrightarrow H_2(X_d,\mathbf Z)\longrightarrow0.
\tag{10}
\]

Because \(\delta\) is primitive and the middle intersection pairing is unimodular, the first arrow is onto. Therefore \(e=0\), and

\[
A\xrightarrow{\sim}H_2(X_d,\mathbf Z)=\mathbf Z.
\tag{11}
\]

Choose \(g\) so that \(\ell(g)=\langle H,g\rangle=1\), possible because \(H\) is primitive. The topological line bundle with first Chern class \(H\) is trivial on \(M\). The complex tangent bundle has its toric trivialization there. They consequently supply relative exterior classes

\[
\widehat h\in H^2(E,Y;\mathbf Z),\qquad
\widehat c\in H^4(E,Y;\mathbf Z)
\]

whose absolute images are \(H|_E\) and \(c_2|_E\), respectively. Put

\[
p=(\widehat h\smile H|_E)\cap[E,Y],
\qquad q=\widehat c\cap[E,Y].
\tag{12}
\]

Their images under (11) are the Poincaré duals of \(H^2\) and \(c_2\). Their pairings with \(H\) are \(d\) and 12, respectively. Since (11) is an isomorphism, this proves (2), with no remaining torsion or relative-choice ambiguity.

The same data give the twisted spin Dirac index

\[
\operatorname{ind}D_{mH}
 =\int_{X_d}e^{mH}\widehat A(X_d)
 =\frac d6m^3+m.
\tag{13}
\]

Thus the expected Hilbert-polynomial integrality holds. Equation (13) is an index formula for a topological line bundle; it does not supply a space of holomorphic sections or an ample bundle.

## Closed period form

One further condition used in the smoothing argument was a nonzero torus period of a closed complex three-form. This condition can also be realized independently of global integrability.

Because \(\delta\) is primitive, restriction

\[
H^3(X_d,\mathbf C)\longrightarrow H^3(M,\mathbf C)
\]

is onto. Choose a global closed three-form \(\eta_0\) whose restriction has the cohomology class of (8). On a slightly enlarged collar, their difference is exact:

\[
\Omega_{\mathrm{tor}}-\eta_0=d\beta.
\]

With a cutoff \(\chi\) supported in that enlarged collar and equal to one near \(M\), the global form

\[
\eta=\eta_0+d(\chi\beta)
\tag{14}
\]

is closed and agrees with \(\Omega_{\mathrm{tor}}\) near \(M\). In particular

\[
\int_T\eta=(2\pi i)^3\ne0.
\tag{15}
\]

The form \(\eta\) need not remain decomposable or nondegenerate outside the collar. Conversely the global nowhere-zero decomposable volume form of the \(\mathrm{SU}(3)\) structure need not be closed. Identifying these two global forms would impose an additional differential condition; it is not achieved by (14).

## Geometric gap

The exterior tuple with unbounded order (3) is compatible with simple connectivity, fixed Betti numbers, torsion-free cohomology, primitive polarization data, a primitive embedded toric collar, relative tangent \(\mathrm{SU}(3)\) data, the Chern and Dirac identities, and a nonzero closed-form torus period.

Therefore those conditions together cannot bound the desired Chern-class order. An obstruction must use additional structure: for example a global closed decomposable volume compatible with the complex tangent bundle, a Kähler or projective polarization, or the actual algebraic attachment to the fixed flag complement. The construction makes no claim about the feasibility of those conditions, and the Calabi–Yau finiteness problem remains open.
