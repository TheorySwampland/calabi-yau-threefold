# An actual finite-node block has a constant Hurwitz orbit and no CY realization

Date: 2026-10-14. Status: exact uniform Hurwitz identities for the [ten-puncture family](period-mum-content-counterfamily.md), and a Hodge obstruction for the resulting four-conifold leaf. A fixed braid produces a finite node of order ten for every \(n\); a second fixed braid puts all leaf tuples in one integral Hurwitz orbit. Correcting the finite-node phase convention excludes CY-type Hodge realization of that leaf on every five-punctured sphere. Global Hodge realization of the full prescribed family remains open.

Continuation, 2026-10-14: [the finite-leaf tree argument](period-finite-leaf-tree.md) now excludes every further stable degeneration of this leaf under pure polarized component convergence. It gives a uniform positive lower bound for the length of this fixed braid-produced separating curve, over all parameters and hypothetical Hodge realizations. It does not bound the full-family parameter.

## Result

Three Hurwitz moves in the original nine-conifold word produce four consecutive factors with an integral vanishing basis and product \(Q_n\) satisfying

\[
\boxed{\det(xI-Q_n)=\Phi_{10}(x),\qquad Q_n^5=-I.}
\tag{1}
\]

The inverse \(Q_n^{-1}\) has the opposite signed finite conjugacy class from the four-conifold real CY-type component constructed in [the mixed-cluster note](period-mixed-four-cluster.md). Its allowed Hodge weights contradict the degree bounds imposed by four conifolds. Thus this actual leaf cannot carry the required polarized CY-type VHS, even though its node separately fixes polarized pure Hodge structures.

All four-conifold side tuples are integrally Hurwitz-equivalent. Their growing traces in a fixed marking are removed by an explicit internal braid, so marked character growth alone is not the obstruction. The Hodge obstruction below excludes retaining this entire leaf; it does not exclude a further stable degeneration of the leaf, or other transported clusters of the full family.

## Outer braid

Use

\[
\begin{gathered}
a=e_1+ne_2,\quad b=e_1-ne_2,\quad
w=e_2+3f_1,\quad d=f_2,\\
r=f_1,\qquad s=-3e_1+e_2,
\qquad \omega(v,u)=v^tJu.
\end{gathered}
\]

Number the nine conifold factors from one to nine, leaving the MUM puncture fixed. Fix the Hurwitz convention

\[
\begin{aligned}
\sigma_i:(v,u)&\longmapsto(u,v+\omega(v,u)u),\\
\sigma_i^{-1}:(v,u)&\longmapsto(u+\omega(v,u)v,v).
\end{aligned}
\tag{2}
\]

Both moves preserve the ordered product of positive transvections. Apply successively

\[
\sigma_3^{-1},\qquad \sigma_4,\qquad \sigma_5^{-1}.
\tag{3}
\]

Set \(h=b+w+(1-n)d\). The three needed pairings are

\[
\omega(b+w,2b+w)=-3,\qquad
\omega(b+w,d)=1-n,\qquad
\omega(h,r)=1.
\]

The original word therefore becomes

\[
\boxed{(a,w,-b-2w,d,h+r,h,s,r+s,2r+s).}
\tag{4}
\]

Every vector remains primitive because Hurwitz moves conjugate primitive transvections by integral symplectic transformations. The consecutive block in positions two through five is

\[
(v_1,v_2,v_3,v_4)=(w,-b-2w,d,h+r).
\tag{5}
\]

It contains the original puncture labels \(w,2b+w,d,r\): three prefix punctures and one tail puncture. Its separating curve crosses the specified identity-tail curve, since all four intersections of their two puncture partitions are nonempty.

## Integral basis and node

The columns of (5) form

\[
V_n=
\begin{pmatrix}
0&-1&0&1\\
1&n-2&0&1-n\\
3&-6&0&4\\
0&0&1&1-n
\end{pmatrix},
\qquad \det V_n=-1.
\tag{6}
\]

Their alternating Gram matrix is

\[
B_n=V_n^tJV_n=
\begin{pmatrix}
0&3&1&-n-2\\
-3&0&n-2&n(3-n)\\
-1&2-n&0&n-1\\
n+2&n(n-3)&1-n&0
\end{pmatrix}.
\tag{7}
\]

In this basis the product \(\widehat Q_n=V_n^{-1}Q_nV_n\) is

\[
\widehat Q_n=
\begin{pmatrix}
3&2n-7&-2&3\\
n+3&(n-3)(n+1)&-n&2\\
n^2+n-3&n^3-4n^2+2n+2&-n(n-2)&n-1\\
n+2&n(n-3)&1-n&1
\end{pmatrix}.
\tag{8}
\]

Its characteristic polynomial is \(x^4-x^3+x^2-x+1\). Since \((x+1)\Phi_{10}(x)=x^5+1\), Cayley–Hamilton gives (1), and the node has exact order ten.

The four-transvection subgroup has no fixed vector, since the four vanishing vectors span the lattice. It is irreducible: every nonzero invariant subspace contains some \(v_i\), and the nonzero pairings of \(v_1\) with \(v_2,v_3,v_4\) connect the whole graph for every \(n\ge1\). The subgroup therefore escapes the earlier fixed-vector obstruction.

## Signed finite class

Use the fixed polarization \(S=-J\), represented by \(-B_n\) in the block basis. For a root \(x\) of \(p(x)=\Phi_{10}(x)\), an eigenvector of \(\widehat Q_n^{-1}\) is

\[
z_n(x)=
\begin{pmatrix}
-x^3-3x+3\\
-2nx+n-3x^2+x+3\\
-2n^2x+n^2-3nx^2+5nx+n+5x^2-2x-3\\
-2nx+n-3x^2+3x+2
\end{pmatrix}.
\tag{9}
\]

Its first entry has no common root with \(p\), so it is nonzero. Direct reduction modulo \(p\) gives

\[
z_n(x)^t(-B_n)z_n(x^{-1})
=x^3-17x^2+18x-9.
\tag{10}
\]

This expression is independent of \(n\). At the two negative-phase arguments \(x=e^{-2\pi i/10}\) and \(x=e^{-6\pi i/10}\), the exact values of \(iS\) are

\[
\begin{aligned}
\frac{\sqrt2\sqrt{5-\sqrt5}}2(5-4\sqrt5)&<0,\\
\frac{\sqrt2\sqrt{5+\sqrt5}}2(5+4\sqrt5)&>0.
\end{aligned}
\tag{11}
\]

Those exact algebraic values are unchanged. Their former identification with positive parabolic weights was incorrect: in the period-action convention used here, a weight \(\alpha\) has eigenvalue \(e^{+2\pi i\alpha}\). Conjugating the arguments in (11) reverses the signs. Therefore the actual parabolic weights \((1,3,7,9)/10\) have \(iS\)-signs \((+,-,+,-)\).

## Phase convention

Here the displayed matrices act on the period map by \(F(\gamma z)=T F(z)\). The associated bundle is the quotient by

\[
\gamma:(z,v)\longmapsto(\gamma z,Tv).
\tag{C1}
\]

A constant vector transported from \(z\) to \(\gamma z\) represents \(T^{-1}v\) back in the original fiber, so flat parallel holonomy in this quotient convention is \(T^{-1}\). Confusing these two operators caused the earlier sign error.

The sign can also be read directly from the local bundle. On the root chart \(t=u^m\), let \(\zeta=e^{2\pi i/m}\). The root line \(\mathcal O(P)\), whose canonical section is \(u\), has fiber action \((u,v)\mapsto(\zeta u,\zeta v)\) and orbifold degree \(1/m\). For \(\mathcal O(kP)\), \(0\le k<m\), the invariant coarse frame is \(u^k\), its flat-chart metric has norm \(|t|^{k/m}\), and its connection has residue \(k/m\). Thus the parabolic contribution to degree is \(+k/m\), the period action is \(\zeta^k\), and flat parallel holonomy is \(\zeta^{-k}\). In particular,

\[
\operatorname{pardeg}L=\deg\bar L+\sum_p\alpha_p,
\qquad T|_{L_p}=e^{+2\pi i\alpha_p}.
\tag{C2}
\]

This agrees with the explicit convention in [Hollborn–Müller-Stach, Remark 2.3](https://arxiv.org/pdf/1302.3047), which pairs the plus-sign parabolic degree with the eigencharacter \(\exp(2\pi i\alpha)\). The local quotient calculation specifies precisely which operator that convention means here.

An elementary weight-one calibration fixes the same orientation. Take \(J_2=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), \(S=-J_2\), and two positive transvections

\[
T_e=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
T_f=\begin{pmatrix}1&0\\-1&1\end{pmatrix},\qquad
R=(T_eT_f)^{-1}=\begin{pmatrix}1&-1\\1&0\end{pmatrix}.
\tag{C3}
\]

For \(\lambda=e^{i\pi/3}\), the vector \(z=(\lambda,1)^t\) has \(Rz=\lambda z\) and \(iS(z,\bar z)=2\sin(\pi/3)>0\), so it is the \((1,0)\) eigenline. Formula (C2) gives its weight \(1/6\). For two unipotent punctures and an order-six orbifold point, \(\deg K_X(\log D)=5/6\); the nonzero elliptic Higgs arrow requires \(0<A\le5/12\), consistent with \(A=1/6\). The negative-phase assignment would force \(A\in\mathbf Z+5/6\), which has no positive value in that interval.

## Hodge exclusion

**Proposition.** The leaf tuple \((\tau_{v_1},\tau_{v_2},\tau_{v_3},\tau_{v_4},Q_n^{-1})\) admits no real polarized weight-three VHS of Hodge numbers \((1,1,1,1)\), with the fixed polarization sign \(S=-J\), on any five-punctured projective line. The same conclusion holds after any change of its marking.

Indeed, the polarization condition \(i^{p-q}S(z,\bar z)>0\) requires \(iS<0\) on \(H^{3,0}\) and \(iS>0\) on \(H^{2,1}\). Complex conjugation pairs the top and bottom eigenlines and the two middle eigenlines. The signs just computed leave exactly two possible ordered pairs of top and middle weights at the finite point:

\[
(\alpha_{3,0},\alpha_{2,1})
=\left(\frac3{10},\frac1{10}\right)
\quad\text{or}\quad
\left(\frac9{10},\frac7{10}\right).
\tag{H1}
\]

After taking the root stack of order ten at that point, finite monodromy is removed locally and the Hodge bundle extends there as an ordinary orbifold Higgs bundle. Let \(D\) denote the four conifold points, write \(L=E^{3,0}\), \(M=E^{2,1}\), and put \(A=\deg L\), \(B=\deg M\) in orbifold, equivalently parabolic, degree. The two distinct arrows are

\[
\alpha:L\longrightarrow M\otimes K,
\qquad
\beta:M\longrightarrow M^{-1}\otimes K,
\qquad K=K_X(\log D),\quad\deg K=\frac{29}{10}.
\tag{H2}
\]

The representation is irreducible by the connected vanishing-vector graph proved above, so its parabolic Higgs bundle is stable. The invariant terminal line \(L^{-1}\) therefore gives \(A>0\). Both arrows are nonzero: if either vanished identically, the chain would split into two proper Higgs summands of opposite degrees, contradicting stability.

At a rank-one conifold residue, the two outer residues are dual and must both vanish; otherwise their combined rank would be at least two. Thus \(\alpha\) has a zero at each of the four conifolds. Since both arrows in (H2) are holomorphic at the finite orbifold point, their divisors give

\[
B-A+\frac{29}{10}\ge4,
\qquad
\frac{29}{10}-2B\ge0.
\tag{H3}
\]

Consequently

\[
0<A\le\frac7{20},\qquad
A+\frac{11}{10}\le B\le\frac{29}{20}.
\tag{H4}
\]

There are no fractional weights at the four unipotent punctures. By (H1), \(A\) lies in \(\mathbf Z+3/10\) or \(\mathbf Z+9/10\). The first inequality in (H4) forces \(A=3/10\) and hence \(B\in\mathbf Z+1/10\). But the remaining interval is

\[
\frac75\le B\le\frac{29}{20},
\qquad
[7/5,29/20]\cap(\mathbf Z+1/10)=\varnothing.
\tag{H5}
\]

This contradiction proves the proposition independently of the positions of the five points. The standalone integral tuple in [the mixed-cluster note](period-mixed-four-cluster.md#exact-polarization-sign) has the same signed finite class and is irreducible, so the same proof excludes its CY-type realization.

The real root-stack constructions in that note remain valid. Their order-ten four-conifold component has top and middle weights \((1/10,3/10)\), giving the opposite \(iS\)-sign on each fixed eigencharacter from this actual integral node. They therefore cannot realize this leaf tuple. This proposition does not, by itself, exclude a further stable degeneration of the leaf into additional components.

## Internal translation

There is a stronger identity than constancy of the node's characteristic polynomial. On the four factors in (5), now numbered one through four, apply successively

\[
\beta=(\sigma_2,\sigma_3,\sigma_2^{-1}).
\tag{12}
\]

The resulting vector matrix is

\[
W_n=
\begin{pmatrix}
0&1&0&1\\
1&1-n&0&-n\\
3&4&0&2\\
0&0&1&-n
\end{pmatrix}.
\tag{13}
\]

Let

\[
G=\tau_r^2=I-2E_{31}\in\operatorname{Sp}_4(\mathbf Z).
\tag{14}
\]

Then direct multiplication gives

\[
\boxed{W_n\operatorname{diag}(1,-1,1,1)=G V_{n+1}.}
\tag{15}
\]

Changing a vector's sign leaves its transvection unchanged. Hence, as an ordered tuple of transvections,

\[
\beta(\mathcal T_n)=G\mathcal T_{n+1}G^{-1},
\qquad
\mathcal T_n=(\tau_{v_1},\ldots,\tau_{v_4}).
\tag{16}
\]

All the \(\mathcal T_n\) lie in one integral Hurwitz orbit, allowing simultaneous integral symplectic conjugation. The word in (12) and the conjugating matrix in (14) are constant. Since Hurwitz moves preserve products,

\[
Q_n=GQ_{n+1}G^{-1},
\qquad
Q_n=G^{\,1-n}Q_1G^{\,n-1}.
\tag{17}
\]

The same equivalence includes the fifth, inverse-node monodromy. Iterating (16), conjugating the whole representation by \(G^{n-1}\), and applying \(\beta^{-(n-1)}\) inside the four-puncture disc makes its tuple exactly \(\mathcal T_1\) and its node exactly \(Q_1\). Thus the growing parameter on this side can be absorbed entirely into its marking; its complexity grows with \(n\).

The integral orbit reduction remains valid independently of Hodge theory. The proposition above now excludes CY-type realization of every representative of this single leaf orbit.

## Complement

Let \(P_n=\tau_a\tau_b^{-1}\tau_d\) and \(T_n=P_n^{-1}\). Product preservation gives

\[
P_n=\tau_aQ_n\tau_h\tau_s\tau_{r+s}\tau_{2r+s}.
\tag{18}
\]

The two actual side tuples are therefore

\[
(\tau_{v_1},\tau_{v_2},\tau_{v_3},\tau_{v_4},Q_n^{-1})
\tag{19}
\]

and

\[
(T_n,\tau_a,Q_n,\tau_h,\tau_s,\tau_{r+s},\tau_{2r+s}).
\tag{20}
\]

The second tuple has five positive conifold punctures, one MUM, and the inverse of the actual node in (19). These puncture counts and complex node eigenvalues agree with the order-ten row of [the real energy construction](period-finite-node-energy-pattern.md), but the signed real finite classes do not. That real component pair therefore cannot be identified with the actual tuples (19)–(20).

For clarity, both sides have growing characters in their displayed markings:

\[
\begin{aligned}
\operatorname{tr}(\tau_{v_1}\tau_{v_4})
&=4-(n+2)^2,\\
\operatorname{tr}(\tau_a\tau_h)
&=4-(3+n-n^2)^2.
\end{aligned}
\tag{21}
\]

A normalized limit retaining those fixed words would be impossible as \(n\to\infty\). But (16) explicitly removes that issue on the first side by internal braids, so its displayed trace growth cannot be used as a braid-independent obstruction. No analogous reduction for the second side is proved here. The full representation still has MUM content \(4n^2\), which distinguishes it from other parameters and prevents the leaf calculation from identifying the full-family braid classes.

## Verification and scope

The new [symbolic certificate](period-actual-finite-cluster.py) checks both braid identities, their vector matrices, preservation of the full product, the finite characteristic polynomial and power, the eigenvector and exact signed pairing, the complementary product, and the marked traces. Run it with:

    uv run --no-project --with sympy python research/calabi-yau-threefold-deformation-finiteness/work/period-actual-finite-cluster.py

The calculation proves actual occurrence of an order-ten mixed block and reduces its leaf monodromies to a single integral Hurwitz class. The corrected phase convention and degree argument then exclude a polarized CY-type VHS on that entire leaf. This does not exclude its further degeneration, arbitrary other transported clusters, or Hodge realization of the full ten-puncture family. The algebraic certificate has not been rerun for this correction because its exact signed pairings and braid identities are unchanged.

Separately, [the parity theorem](period-four-cluster-parity.md) excludes \(\Phi_{12}\) for every integral four-transvection block. The order-ten construction shows that the surviving alternative cannot be eliminated merely by seeking a mod-two or mod-three obstruction to its occurrence.
