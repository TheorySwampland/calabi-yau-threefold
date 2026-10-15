# The polarization root on a saturated complement

Date: 2026-10-16. Batch 36. Status: an additional cup-product constraint, an actual positive holomorphic line bundle on the complement, and vanishing of all its odd-power sections. The simply connected, ambient torsion-free hypotheses below are additional assumptions, not consequences of the general primitive sequence.

## Conclusion

Use the saturated \(U_2\), \(h=16\) setup and notation of [the cap Chern-torsion theorem](primitive-elliptic-cap-chern-torsion.md). Assume \(X\) is simply connected, \(H^4(X;\mathbf Z)\) is torsion-free, and \(H\) is primitive. Write \(K\) for the embedded model core, \(N=\partial K\), and \(C=\overline{X\setminus K}\).

Then the degree has the stronger congruence

\[
\boxed{24\mid H^3.}
\tag{1}
\]

The integral polarization class on the core is forced to be

\[
\boxed{H|_K=16x+t,}
\tag{2}
\]

where \(x\) is the zero-section divisor class and \(t=c_1(K_B)\) is the nonzero order-two class from \(B=Y_{A_1}/\mu_2\). There is no additional fiber-character torsion summand in (2).

On the actual complement, \(H\) has a positive holomorphic square root \(A\), with Chern curvature one-half that of \(H\). The boundary class of \(A\) has an odd order-four character component. It therefore does not extend even as a topological line bundle over \(K\).

For every sufficiently close compact approximant, the core has a neighborhood with two positive Levi directions. Every section of an already defined global bundle extends across the core. Consequently all odd powers of \(A\) have no nonzero holomorphic section, whereas the sections of its even powers are exactly the restrictions of the corresponding global powers of \(H\).

These statements neither exclude saturation nor produce bounded-degree curves in \(X\). They identify an actual root-extension obstruction that a proposed analytic filling argument would have to resolve.

## The boundary square

The boundary integral second cohomology splits as

\[
H^2(N;\mathbf Z)=
\mathbf Z x\oplus(\mathbf Z/4)\tau
\oplus(\mathbf Z/2)^2,
\tag{3}
\]

where \(\tau\) is the character generator from the lens-space base. Write \(s\) for an element of the final summand, normalized to have zero restriction to the zero section. The core has

\[
H^2(K;\mathbf Z)=
\mathbf Z x\oplus(\mathbf Z/2)t
\oplus(\mathbf Z/2)^2,
\qquad t|_N=2\tau.
\tag{4}
\]

The fiber-character summand in (4) maps identically to the one in (3). These are the characters of \(\Lambda/2\Lambda\) in the semidirect-product fundamental groups.

Put \(v=\tau x\), of order four. The normal line of the zero section is \(K_B|_N\), and therefore

\[
x^2=2v,\qquad
\tau^2=0,\qquad xs=0,\qquad s^2=0.
\tag{5}
\]

Here \(\tau^2=0\) because it is pulled back from a three-manifold, and \(xs=0\) follows by restriction to the zero section. The relation \(s^2=0\) is also the restriction of the core character-square calculation in the [Brauer note](primitive-elliptic-brauer-obstruction.md). Alternatively, the section at a nonzero point of \(E[2]\) has divisor class \(x-2\tau+s\); its normal-class identity and disjointness from the zero section give \(s^2=4v=0\).

The class \(\tau s\) has order at most two. Thus every \(\ell=f x+c\tau+s\) satisfies

\[
\ell^2=2f(f+c)v.
\tag{6}
\]

In particular, every integral boundary two-class of even fiber degree has square zero.

## The degree congruence

The cap theorem supplies a primitive class \(\alpha\in H^2(C;\mathbf Z)\), a free generator \(\beta\in H^4(X;\mathbf Z)\) with \(H\beta=1\), and an order-thirty-two class \(y\in H^4(C;\mathbf Z)\), such that

\[
H|_C=2\alpha,\qquad
\alpha[E]=8,\qquad
\beta|_C=2y,\qquad
\ker\bigl(H^4(C;\mathbf Z)\to H^4(N;\mathbf Z)\bigr)
=\langle4y\rangle.
\tag{7}
\]

Equation (6) gives \((\alpha|_N)^2=0\). Hence \(\alpha^2\in\langle4y\rangle\). Put \(d=H^3\). Since the ambient fourth cohomology is torsion-free, \(H^2=d\beta\), and restriction to \(C\) gives

\[
2d\,y=4\alpha^2\in\langle16y\rangle.
\tag{8}
\]

As \(y\) has order thirty-two, (8) implies \(8\mid d\). Riemann–Roch with \(c_2(X)H=12\) gives \(\chi(H)=d/6+1\), so \(6\mid d\). Together these prove (1).

## The forced character

Write \(H|_K=16x+b t+s\), with \(b\in\{0,1\}\). Its restriction to \(N\) is twice \(\alpha|_N\), by (7). The description (3) implies \(s=0\), and

\[
\alpha|_N=8x+c\tau+s',
\qquad c\equiv b\pmod2.
\tag{9}
\]

Suppose \(b=0\). Then \(c\) is even, so (9) is the restriction of a class

\[
\alpha_K=8x+(c/2)t+s'\in H^2(K;\mathbf Z),
\qquad 2\alpha_K=H|_K.
\tag{10}
\]

The matching pair \((\alpha_K,\alpha)\) glues to an integral class \(\alpha_X\in H^2(X;\mathbf Z)\) by Mayer–Vietoris. The restriction map \(H^2(X;\mathbf Z)\to H^2(K;\mathbf Z)\oplus H^2(C;\mathbf Z)\) is injective because \(H^1(N;\mathbf Z)=0\). Consequently \(2\alpha_X=H\), contradicting primitiveness.

Thus \(b=1\), which proves (2). Equation (9) now has odd \(c\). Such a class is outside the image of (4), since the base-character coefficient of every class from \(K\) is even. This proves the topological nonextension assertion.

## The actual holomorphic root

Choose the Hermitian Chern connection of \(H\) whose curvature is \(-2\pi i\omega\). On \(C\), the real form \(\omega/2\) represents the integral class \(\alpha\). A Hermitian line bundle of that class admits a unitary connection with curvature \(-\pi i\omega\): the difference from any initial unitary curvature is an exact imaginary two-form, so adding an imaginary one-form to the connection produces the desired curvature.

This curvature is of type \((1,1)\), so its \((0,1)\) part defines a holomorphic line bundle \(A\), with positive curvature. The bundle \(A^{\otimes2}\otimes H^{-1}\) is unitary flat. The cap theorem gives \(H_1(C;\mathbf Z)=0\), so every such flat line bundle is trivial. Therefore

\[
A^{\otimes2}\cong H|_C
\tag{11}
\]

holomorphically and compatibly with the connections. For precision at the boundary, replace \(K\) by a slightly smaller truncation and work on an open neighborhood of the original \(C\); all preceding topological calculations persist.

The obstruction in (9) is thus present for a positive holomorphic square root on the actual compact approximant. It is not merely a line bundle on the limiting quotient.

## The extension hypothesis is missing

[Ivashkovich, Theorem 1](https://arxiv.org/pdf/1104.3317#page=1), extends roots across strictly plurisubharmonic Morse levels in complex dimension at least three. That hypothesis is unavailable here. The model radial boundary has one positive Levi direction and one zero direction from the elliptic factor, and smooth convergence does not supply a global strictly plurisubharmonic sweep of the core.

There is also a topological obstruction to making this core a Stein domain. A Stein domain of complex dimension three has handles of index at most three. Reversing its handle decomposition shows that inclusion of its boundary induces an isomorphism on fundamental groups. Here the actual inclusion is

\[
\Lambda\rtimes_{-1}\mathbf Z/4
\longrightarrow
\Lambda\rtimes_{-1}\mathbf Z/2,
\tag{12}
\]

with a nonzero order-two kernel. Thus the missing Stein sweep cannot be supplied by a small deformation of the complex structure while keeping this domain topology.

This does not imply that \(K\) contains a compact holomorphic curve, and it does not turn the boundary root character into a curvature-energy lower bound. An additional analytic argument using the actual Ricci-flat tangent geometry would be needed for either conclusion.

## The two-positive-direction neighborhood

There is nevertheless enough convexity to extend sections of bundles already defined on \(X\). The distinction between extending such sections and extending the root bundle itself is essential here.

The model projection \(p:M\to B\) has compact elliptic fibers, and the smooth affine surface \(B\) has a smooth strictly plurisubharmonic exhaustion \(\rho_B\). The pullback \(\rho=\rho_B\circ p\) is proper and its Levi form has two positive eigenvalues and one zero eigenvalue at every point. Choose large regular values \(a<b\), beyond the topology of the compact core, and use

\[
K=\{\rho\le a\},\qquad U=\{\rho<b\}.
\tag{13}
\]

These truncations have the core and boundary topology used above. On a slightly larger compact set, smooth convergence of the complex structures preserves the two strictly positive eigenvalues of the Levi form of the transported function. This assertion only uses a fixed compact set; it makes no uniform claim as \(a,b\to\infty\).

On the actual transported \(U\), the function

\[
\psi=(b-\rho)^{-1}
\tag{14}
\]

is an exhaustion with two positive Levi eigenvalues. Indeed, its Levi form is a positive multiple of that of \(\rho\), plus a nonnegative rank-one form. Thus \(U\) is strongly \(2\)-complete in the Andreotti–Grauert convention \(n-q+1=2\). Its annulus \(U\setminus K\) is connected.

For any holomorphic vector bundle \(F\) on \(U\), Andreotti–Grauert vanishing gives

\[
H^k(U,K_U\otimes F^*)=0\qquad(k\ge2).
\tag{15}
\]

The adjacent groups in (15) vanish, so the closed-range criterion for Serre duality applies and gives

\[
H^1_c(U,F)=0.
\tag{16}
\]

This is the locally free version of the argument in [Colţoiu–Ruppenthal, Theorem 2.6](https://www2.math.uni-wuppertal.de/~ruppenth/papers/on-hartogs.pdf#page=4): apply the same duality to the coherent sheaf \(K_U\otimes F^*\). Both the required adjacent vanishing statements are supplied by (15).

For clarity, (16) directly solves the extension problem. If \(s\) is a holomorphic section on \(U\setminus K\), choose a smooth compactly supported cutoff \(\chi\) on \(U\), equal to one near \(K\). The section \((1-\chi)s\) extends smoothly over \(U\), and its \(\bar\partial\) is compactly supported. Equation (16) supplies a compactly supported smooth section \(v\) with the same \(\bar\partial\). Subtracting \(v\) gives a holomorphic section on \(U\) equal to \(s\) near the outer end. The identity theorem and connectedness of \(U\setminus K\) give equality on the entire annulus.

Gluing this extension to the section outside \(K\) proves, for every holomorphic vector bundle \(F_X\) on \(X\),

\[
H^0(X,F_X)\ \xrightarrow{\ \sim\ }
H^0(X\setminus K,F_X).
\tag{17}
\]

The root \(A\) is not a bundle on \(U\), so (17) does not extend \(A\).

## The parity of the section ring

Write \(C^\circ=X\setminus K\), using an arbitrarily small adjustment of the truncation if necessary to have the root defined on a neighborhood of its closure. For every integer \(r\ge0\), (11) and (17) give

\[
H^0(C^\circ,A^{2r})\cong H^0(X,H^r).
\tag{18}
\]

There are no compact complex divisors contained in \(K\). Indeed, \(H_4(K;\mathbf R)=0\), whereas a compact complex surface \(D\subset K\) would satisfy \(\int_D\omega^2>0\); its fundamental cycle cannot be zero in real homology. Thus every irreducible divisor of \(X\) meets \(C^\circ\).

Suppose a nonzero section \(s\in H^0(C^\circ,A^{2r+1})\) exists. Its square is a section of \(H^{2r+1}\) on \(C^\circ\), and hence extends by (17) to a nonzero section \(t\) on \(X\). The divisor of \(t\) has even multiplicity along every component meeting \(C^\circ\), because \(t=s^2\) there. Every component does meet \(C^\circ\), so globally

\[
\operatorname{div}(t)=2D,
\qquad
(2r+1)H=2c_1(\mathcal O_X(D)).
\tag{19}
\]

The second identity contradicts primitiveness of \(H\) in the rank-one torsion-free group \(H^2(X;\mathbf Z)\). Therefore

\[
\boxed{H^0(C^\circ,A^{2r+1})=0\qquad(r\ge0).}
\tag{20}
\]

In particular, the positive curvature of \(A\) does not by itself justify an eventual section-existence assertion on this noncompact domain. Any theorem producing a single odd-power section under the actual cap geometry would contradict (20), but the present hypotheses do not yet provide such a theorem. The usual strong concavity criterion requires two negative boundary Levi directions; the model cap boundary supplies only one. [Marinescu, Existence Criterion](https://arxiv.org/pdf/math/0402041#page=4), states that additional hypothesis explicitly.
