# Finite-image volume and the corrected Serre bundle

Date: 2026-10-27. Status: a new actual rank-two bundle on the smooth quotient resolution, a reduced nodal zero curve, and an exact branch correction to its discriminant. These deductions await independent review. The correction grows linearly with primitive volume, so the construction does not give a volume bound. The separate [finite-branch obstruction](general-finite-branch-volume.md) identifies why the determinant map cannot be regularized on a crepant minimal model of its original rank-one source.

## Setting

Retain the smooth elliptic branch of [global pencil variation](general-elliptic-pencil-variation.md). Thus \(X\) is a smooth strict projective Calabi–Yau threefold of Picard number one, \(H\) is primitive, ample and free, and the complete \(H\)-map has symplectic deck involution \(\sigma\). Put

\[
d=H^3,\qquad c=c_2(X)H,\qquad s=h^0(X,H)=\frac d6+\frac c{12}.
\tag{1}
\]

There is a smooth invariant elliptic curve \(\Gamma\subset X\) with \(H\Gamma=2\). Its quotient is a line, and \(\sigma|_\Gamma\) has four distinct fixed points \(p_1,\ldots,p_4\). The actual Serre bundle is

\[
0\longrightarrow\mathcal O_X
\xrightarrow{e_0}E\longrightarrow\mathcal I_\Gamma
\longrightarrow0,\qquad \det E=\mathcal O_X.
\tag{2}
\]

Use the established equivariant structure: \(e_0\) has character \(-\), its quotient has character \(+\), and \(\det E\) has character \(-\). All sections of \(H\) have character \(+\). In particular

\[
V=H^0(X,E(H))^+,\qquad \dim V=s-2.
\tag{3}
\]

Write the fixed locus as \(C=\coprod_i C_i\), and use the diagram and line bundles from [the anti-invariant fiber theorem](general-ulrich-fiber-selection.md):

\[
b:\widetilde X=\operatorname{Bl}_C X\longrightarrow X,
\qquad p:\widetilde X\longrightarrow Z,
\qquad q:Z\longrightarrow X/\sigma,
\]

\[
F=\sum_iF_i,\qquad p^*B=F,\qquad p^*L=b^*H=:P,
\qquad N=2L-B.
\tag{4}
\]

Here \(Z\) is smooth with \(K_Z\simeq\mathcal O_Z\), \(2B=\sum_iE_i\), and \(N\) is free, nef and big. The construction below does not require the fixed curves to be elliptic. That hypothesis is imposed only for the final volume formulas.

## Actual descent after elementary transformation

Along each fixed curve, \(E\) has one positive and one negative eigenline, because its determinant has negative character. Denote the negative eigenline by \(E_i^-\subset E|_{C_i}\), and let \(\pi_i:F_i\to C_i\) be the exceptional ruling. Define the elementary transform

\[
0\longrightarrow\mathcal E
\longrightarrow b^*E(H)
\longrightarrow
\bigoplus_i (\iota_i)_*\pi_i^*\bigl(E_i^-\otimes H|_{C_i}\bigr)
\longrightarrow0,
\tag{5}
\]

where \(\iota_i:F_i\hookrightarrow\widetilde X\). The last map is restriction followed by projection onto the negative eigenline.

**Proposition.** The sheaf \(\mathcal E\) is a vector bundle, and there is a rank-two vector bundle \(G\) on \(Z\) such that

\[
\boxed{p^*G\simeq\mathcal E,\qquad \det G\simeq\mathcal O_Z(N),
\qquad H^0(Z,G)=V.}
\tag{6}
\]

**Proof.** Near a point of \(F\), choose a local equation \(r\) for \(F\) and equivariant frames \(e_+,e_-\) for \(b^*E(H)\). The lifted involution acts by \(r\mapsto-r\), and the frame characters are \(+,-\). The kernel in (5) is free with basis

\[
e_+,\qquad r e_-.
\tag{7}
\]

Both vectors have trivial stabilizer character along \(F\). The action is free elsewhere. The finite-group descent criterion therefore gives an actual vector bundle \(G\); one may use [Kumar, Lemma 3.8, recalling Kempf's descent lemma](https://kumar.math.unc.edu/papers/kumar52.pdf#page=7). The local basis (7) also proves the assertion directly over the quotient coordinate \(a=r^2\).

Taking determinants in (5) gives the underlying line bundle \(2P-F\). Its equivariant determinant has trivial stabilizer character: the negative character of \(\det E\) is canceled by that of the exceptional ideal. Its descent is precisely \(2L-B=N\), with the half-branch line bundle specified in (4).

Every invariant section of \(b^*E(H)\) has zero value in its negative eigenline along \(F\); it therefore belongs to \(\mathcal E\). Conversely, (5) injects its invariant section space into that of \(b^*E(H)\). Since \(b_*\mathcal O_{\widetilde X}=\mathcal O_X\), invariant sections give exactly (3). This proves (6). \(\square\)

This is descent to the known quotient resolution. It does not assert descent of a generically generated bundle through the further finite determinant map.

## The nodal zero curve

Let \(\Gamma_0\subset Z\) be the image of the strict transform of \(\Gamma\). It is a smooth \(\mathbb P^1\), with

\[
L\Gamma_0=1,\qquad B\Gamma_0=2,\qquad N\Gamma_0=0.
\tag{8}
\]

For each of the four fixed points \(p_j\), let \(f_j\subset Z\) be the exceptional ruling fiber above it. The points \(p_j\) are distinct, so these fibers are disjoint, including when several lie over the same fixed component. They satisfy

\[
Lf_j=0,\qquad Bf_j=-1,\qquad Nf_j=1.
\tag{9}
\]

**Proposition.** There is an exact sequence

\[
\boxed{
0\longrightarrow\mathcal O_Z(L-B)
\longrightarrow G
\longrightarrow\mathcal I_\Delta(L)
\longrightarrow0,\qquad
\Delta=\Gamma_0\cup f_1\cup\cdots\cup f_4.
}
\tag{10}
\]

The curve \(\Delta\) is reduced, locally complete intersection and nodal. Each arm \(f_j\) meets the core \(\Gamma_0\) at one node, and there is no other intersection. In particular

\[
p_a(\Delta)=0,\qquad L\Delta=1,\qquad B\Delta=-2,
\qquad N\Delta=4,\qquad \omega_\Delta\simeq\mathcal O_\Delta(B).
\tag{11}
\]

**Proof.** The original map \(e_0\), multiplied by the local exceptional equation, factors through (5). Equivariantly this gives

\[
\mathcal O_{\widetilde X}(P-F)\otimes\operatorname{sign}
\longrightarrow\mathcal E.
\tag{12}
\]

Here \(\mathcal O(-F)\) carries its natural ideal linearization; the displayed sign cancels its negative character along \(F\). The line in (12) consequently descends to \(\mathcal O_Z(L-B)\).

Away from \(F\), its zero scheme is the image of \(\Gamma\). Along \(F\) away from the four points, \(e_0\) is a nonzero vector in the negative eigenline, so the second component in the transformed frame (7) is nonzero. There are no further zeros there.

At a point \(p_j\), equivariant local coordinates can be chosen so that

\[
\sigma(u,v,t)=(-u,-v,t),\qquad
C=(u,v),\qquad \Gamma=(v,t),\qquad e_0=(v,t).
\tag{13}
\]

The two bundle frame characters in (13) are \(+,-\). On the blow-up chart \(u=r,\ v=rz\), multiplication of \(e_0\) by \(r\), expressed in the transformed frame (7), gives

\[
(r^2z,t).
\tag{14}
\]

The quotient coordinate is \(a=r^2\). Thus the descended zero scheme is

\[
(az,t)\subset\mathbb C[a,z,t],
\tag{15}
\]

the reduced nodal union of \((z,t)\), the core, and \((a,t)\), the exceptional ruling fiber. The other blow-up chart supplies the remainder of that fiber. This proves all the scheme assertions and (10), since a rank-two section with a codimension-two zero scheme has the usual Serre quotient.

Equations (8)–(9) give the intersection numbers in (11). The dual graph is a tree of five rational components, so its arithmetic genus is zero. Finally, the section in (10) is a regular section of \(G(-L+B)\), whose determinant is \(B\). Adjunction on the Calabi–Yau threefold \(Z\) gives the final identity in (11). \(\square\)

The four extra components are necessary. Replacing \(\Delta\) by \(\Gamma_0\) would lose both the local equation (15) and the correct Chern class.

## Exact discriminant correction

The Serre sequence (10) gives the Chow-class identities

\[
\boxed{
c_2(G)=L^2-LB+[\Delta],\qquad
4c_2(G)-c_1(G)^2=4[\Delta]-B^2.
}
\tag{16}
\]

For comparison, the original bundle has

\[
4c_2(E(H))-c_1(E(H))^2=4[\Gamma],\qquad
H\bigl(4c_2(E(H))-c_1(E(H))^2\bigr)=8.
\tag{17}
\]

The exceptional term in (16) is not negligible. Set \(\gamma=\sum_i(g(C_i)-1)\). The established fixed-locus and blow-up identities are

\[
L^3=\frac d2,\qquad L^2B=0,\qquad
LB^2=-\frac{2d+c}{6},\qquad B^3=-\gamma,\qquad
N^3=2d-c+\gamma.
\tag{18}
\]

For example, \(\sum_iHC_i=4s=(2d+c)/3\), while \(PF^2=-\sum_iHC_i\); degree-two pullback gives the third identity in (18). Also \(F^3=-\sum_i\deg N_{C_i/X}=-2\gamma\), giving the fourth identity. These agree with the [anti-invariant intersection calculation](general-quasietale-deficit.md#birational-map-supplied-by-the-anti-invariant-system).

Combining (11), (16), and (18) gives

\[
\begin{aligned}
Nc_2(G)&=\frac{4d-c}{6}+4,\\
L\bigl(4c_2(G)-N^2\bigr)&=\frac{2d+c}{6}+4,\\
N\bigl(4c_2(G)-N^2\bigr)&=\frac{2d+c}{3}+16-\gamma.
\end{aligned}
\tag{19}
\]

In the persistent all-elliptic branch, \(\gamma=0\), so in particular

\[
\boxed{
N\bigl(4c_2(G)-N^2\bigr)=\frac{2d+c}{3}+16.
}
\tag{20}
\]

Thus the genuine quotient bundle has discriminant growing linearly with \(d\), even though the source bundle in (17) has constant discriminant pairing. This is an exact correction for the actual geometry, not a numerical example chosen independently of the source.

## The same determinant system

The descended bundle has no higher cohomology:

\[
H^i(Z,G)=0\quad(i>0),\qquad \chi(Z,G)=s-2.
\tag{21}
\]

Indeed, the Ulrich calculation gives the acyclicity of \(\mathcal O_Z(L-B)\). The nef and big line bundle \(L\) has no higher cohomology. A section of \(L|_\Delta\) is uniquely determined by its restriction to the core: it is constant on each arm, with its value fixed at the attachment point. Hence

\[
H^0(\Delta,L|_\Delta)\simeq H^0(\mathbb P^1,\mathcal O(1)),\qquad
H^1(\Delta,L|_\Delta)=0.
\]

Restriction of the complete \(H\)-series to \(\Gamma\) was already proved surjective, so \(H^0(Z,L)\to H^0(\Delta,L|_\Delta)\) is onto. Sequence (10) now proves (21).

Taking determinants of the actual evaluation map gives

\[
\bigwedge^2V\longrightarrow H^0(Z,N).
\tag{22}
\]

Under the anti-invariant identification \(H^0(Z,N)=H^0(X,2H)^-\), this is the original map \(\lambda\). Locally, dividing the negative component by \(r\) in (7) divides its determinant by exactly the forced exceptional factor. Thus the image of (22) is the same \(W\), and its base scheme on \(Z\) is the rank-at-most-one degeneracy scheme of \(V\otimes\mathcal O_Z\to G\).

On the complement of that degeneracy scheme, \(G\) is the pullback of the tautological rank-two quotient on the determinant Grassmannian image. That restricted statement follows directly from evaluation. Neither (6) nor (22) proves that \(G\) is globally generated, that the determinant base scheme is empty, or that \(G\) descends globally to the normalization of the finite image.

The nonisotropic condition has a concrete local consequence: if the alternating restriction form from [pencil variation](general-elliptic-pencil-variation.md#the-trace-norm-is-an-intrinsic-alternating-form) is nonzero, some determinant section is nonzero on \(\Gamma_0\). Since \(N|_{\Gamma_0}\) has degree zero, it is nonzero everywhere on the core. The two corresponding sections trivialize \(G\) on the open set where their determinant is nonzero. This removes the core from the determinant base scheme, but it does not remove the base scheme elsewhere.

## Remaining volume requirement

For \(d>8208\), [finite determinant selection](general-determinant-finite-selection.md) still gives only

\[
\dim\Sigma=3,\qquad
\deg(Z\dashrightarrow\Sigma)\le4.
\tag{23}
\]

The bundle construction above makes one potential next step precise: any use of a rank-two bundle on the quotient must use (16), with its full exceptional correction. Applying a small-discriminant argument directly to the value eight in (17), as though it descended unchanged, would omit a term of order \(d\).

The actual degree-four rational tree \(\Delta\) does not itself supply the source-curve positivity needed for a volume bound. Its dualizing degree on the core is two and on each arm is minus one. For instance \(H^0(\Delta,\omega_\Delta(-N))=0\): a section vanishes on all four arms, then must vanish at the four attachment points on a core line bundle of degree two. No covering family, new fibration, or positive canonical correction follows from this curve alone.

Consequently there is still no bound on \(d\), no bound on the determinant-image degree, and no actual unbounded family of strict smooth Calabi–Yau threefolds. The new result is an honest quotient bundle, its full zero scheme, and the exact obstruction to carrying the source's small discriminant across the branch resolution. Controlling the remaining evaluation degeneracy scheme or using the corrected bundle to force a new geometric selection remains additional work.

Continuation (2026-10-27): the [evaluation-volume theorem](general-quotient-evaluation-volume.md) bounds the actual four-dimensional tautological-map degree by four and identifies a further non-nef determinant-base curve in the largest degree branch. The selected-line projection has a uniform Segre budget, but its base is different from the determinant base. The additional curve is outside the nodal tree in the nonisotropic branch and has no proved uniform degree or genus bound.
