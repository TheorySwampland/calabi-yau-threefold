# Partitioned logarithmic bundles and the initial sign

Date: 2026-10-27. Status: a general family of monotone Chern functionals built from logarithmic sheaves for different subsets of the actual fixed support, a positive common-endpoint formula, and a quadratic initial-sign certificate. The actual negative part has a positive-semidefinite exceptional intersection form and strictly positive cube; these constraints show that every mixture is dominated initially by one subboundary. These deductions await independent mathematical review. The certificate is not proved for arbitrary crepant support; its equality case can retain a protected sector.

## Result

Let \(X\) be a smooth projective Calabi–Yau threefold, and use the rational exact decomposition

\[
L=P_0+N_0,\qquad
N_0=N_\sigma(L)\ge0,\qquad
E=\operatorname{Supp}N_0,\qquad
L|_E\equiv0.
\tag{PB1}
\]

Use the existing finite directed smooth-flop history for \(P_0\) and its common crepant endpoint. For rational \(\mathbb Q\)-effective \(L\), these inputs are supplied by [finite-history construction](general-canonical-compensation-selection.md#obtaining-the-finite-history-for-an-effective-rational-class) and [shared endpoint](general-shared-exceptional-selection.md). Reducible flopping fibers and nonnormal intermediate support are allowed.

Choose reduced subcollections \(A_1,\ldots,A_q\subseteq E\) and nonnegative rational numbers \(\lambda_\ell\) with \(\sum_\ell\lambda_\ell=1\). Put

\[
\Theta_A=\frac16\Delta(\mathcal F_A)
=c_2(X)+\frac23A^2-[Z_A],
\qquad
\mathcal F_A=
\left(\Omega_X^1+\mathcal O_X\,df_A/f_A\right)^{**},
\tag{PB2}
\]

and define

\[
\boxed{
J_{\lambda,A}
=\sum_\ell\lambda_\ell\Theta_{A_\ell}
-\frac16\sum_{\ell<m}
\lambda_\ell\lambda_m(A_\ell-A_m)^2.
}
\tag{PB3}
\]

The empty subcollection is permitted, with \(\mathcal F_\varnothing=\Omega_X^1\) and \(\Theta_\varnothing=c_2(X)\).

**Partitioned-bundle theorem.** Every directed smooth-flop cost of (PB3) is nonnegative. Its common endpoint pairing is nonnegative. Consequently

\[
\boxed{c_2(X)L\ge N_0J_{\lambda,A}.}
\tag{PB4}
\]

Thus any choice for which \(N_0J_{\lambda,A}\ge0\) gives the required initial sign. This uses the actual negative part and its actual simultaneous endpoint; it is not a certificate for arbitrary weighted numerical configurations.

If the initial divisor \(E=\sum_{i=1}^sE_i\) is SNC and

\[
p_i=\sum_{\ell:E_i\subset A_\ell}\lambda_\ell,
\qquad 0\le p_i\le1,
\tag{PB5}
\]

then all subset-correlation terms cancel:

\[
\boxed{
J_p=c_2(X)+\frac12\sum_i p_iE_i^2
+\frac16\left(\sum_i p_iE_i\right)^2.
}
\tag{PB6}
\]

Every rational vector \(p\in[0,1]^s\) is realized by at most \(s+1\) nested subcollections. Therefore the initial-sign problem in this family is the finite quadratic optimization

\[
\boxed{
\max_{p\in[0,1]^s}
\left\{
c_2(X)N_0+
\frac12\sum_i p_i(N_0E_i^2)
+\frac16\sum_{i,j}p_ip_j(N_0E_iE_j)
\right\}
=\max_{A\subseteq E}N_0\Theta_A.
}
\tag{PB7}
\]

The actual-weight theorem below makes the quadratic form convex, so its maximum is attained at a subset vertex. No general proof of nonnegativity of that maximum is asserted.

## Realization by one reflexive sheaf

Take integers \(m_\ell\ge0\), with \(m=\sum_\ell m_\ell>0\) and \(\lambda_\ell=m_\ell/m\), and put

\[
\mathcal H=\bigoplus_\ell
\mathcal F_{A_\ell}^{\oplus m_\ell}.
\tag{PB8}
\]

This is a rank-\(3m\) reflexive sheaf. Additivity of the second Chern character gives

\[
\frac1m\mathfrak d_{3m}(\mathcal H)
=\sum_\ell\lambda_\ell
\left(\frac16A_\ell^2-\operatorname{ch}_2(\mathcal F_{A_\ell})\right)
-\frac16
\left(\sum_\ell\lambda_\ell A_\ell^2
-\left(\sum_\ell\lambda_\ell A_\ell\right)^2\right).
\tag{PB9}
\]

The parenthesized variance equals
\(\sum_{\ell<m}\lambda_\ell\lambda_m(A_\ell-A_m)^2\), so (PB9) is precisely (PB3).

The [general reflexive compensation theorem](general-reflexive-flop-compensation.md#result) applied to \(\mathcal H\) proves nonnegative directed costs for \(J_{\lambda,A}\). The subsets are transported by strict transform, and the corresponding logarithmic sheaves agree off each flopping locus. Their boundaries need not remain SNC.

Real weights follow by continuity from rational weights. When a concrete bundle is wanted, rational weights and (PB8) suffice.

## The endpoint for an arbitrary subcollection

Let \(g:Z'\to T\) be the simultaneous endpoint, with \(P_{Z'}=g^*\beta\), \(\beta\) nef, and transformed \(E\) the full reduced exceptional divisor. Fix a singular curve \(C\subset T\). Its geometric generic transverse resolution has an \(r\)-vertex ADE tree and group \(G\subset\mathrm{SL}_2\).

A reduced subcollection \(A\subset E\) selects a union of monodromy orbits of vertices. Let \(v\) be the number of selected geometric vertices and \(c\) the number of connected components of their induced forest, with \(v=c=0\) for the empty selection. The transverse cycle has square \(-2c\) and has \(v-c\) residue edges. The Chern comparison and residue formula therefore give the coefficient

\[
\boxed{
\Theta_Ag^*\beta
=\widehat c_2(T)\beta+
\sum_C
\left(r_C-v_C+1-\frac1{|G_C|}-\frac{c_C}{3}\right)\beta C.
}
\tag{PB10}
\]

This calculation uses geometric vertices before taking monodromy orbits. In particular, an intersection between two vertices in one global prime is retained in the residue term.

The required sign is combinatorial. An ADE tree has maximum valence three. Removing \(r-v\) vertices from a tree can therefore leave at most

\[
c\le2(r-v)+1
\tag{PB11}
\]

components. One can prove the valence bound without a case list: a vertex of valence at least four would contain the four-arm star, whose Cartan quadratic form is not positive definite. Equation (PB11) gives

\[
r-v+1-\frac1{|G|}-\frac c3
\ge
\frac{r-v}{3}+\frac23-\frac1{|G|}
\ge\frac16.
\tag{PB12}
\]

Thus every \(\Theta_A\) has a nonnegative common-endpoint pairing, even when \(A\) is only a proper subcollection of the full exceptional divisor.

For any two subcollections, \(A_\ell-A_m\) is exceptional. Its square pairs nonpositively with \(g^*\beta\), by negative definiteness of each transverse root lattice. Point-centered exceptional cycles contribute zero after pairing with \(g^*\beta\). Consequently the variance correction in (PB3) also has the favorable sign, proving

\[
\boxed{
J_{\lambda,A}g^*\beta
\ge
\widehat c_2(T)\beta+
\sum_C\left(\frac23-\frac1{|G_C|}\right)\beta C
\ge0.
}
\tag{PB13}
\]

The appended \(P\)-trivial flops do not change this pairing. Their Chern and intersection corrections are supported on curves of \(P\)-degree zero.

Finally, \(L|_E\equiv0\) makes every correction to \(c_2(X)\) in (PB3) pair to zero with \(L\). Splitting \(L=P_0+N_0\), telescoping the nonnegative directed costs, and applying (PB13) proves (PB4).

## The intersection form of the actual negative part

The exact setup imposes a restriction on the initial weights which is absent from an arbitrary weighted exceptional configuration:

\[
\boxed{
N_0D^2\ge0
\quad\text{for every real divisor class }D
\text{ supported on }E.
}
\tag{PB13a}
\]

For an integral such \(D\), apply the general reflexive transport theorem to
\(\mathcal O_X\oplus\mathcal O_X(D)\). Its normalized discriminant is \(-D^2/4\). At the simultaneous endpoint, \(D\) is supported on the exceptional divisor and therefore \(P_rD_r^2\le0\). Telescoping gives

\[
-\frac14P_0D^2\ge-\frac14P_rD_r^2\ge0.
\]

Since \(L|_E\equiv0\), one has \(LD^2=0\) and \(-P_0D^2=N_0D^2\). This proves (PB13a) for integral and rational divisors; continuity proves it for real coefficients. Thus the matrix \((N_0E_iE_j)\) is positive semidefinite.

There is also a strict consequence:

\[
\boxed{N_0\ne0\quad\Longrightarrow\quad N_0^3>0.}
\tag{PB13b}
\]

Suppose instead \(N_0^3=0\). Clear denominators and apply the preceding rank-two argument to \(D=mN_0\). Its initial discriminant pairing is \(m^2N_0^3/4=0\). The endpoint and every local charge are nonnegative, so all local charges vanish. The equality case of the [surface charge](general-reflexive-flop-compensation.md#the-complete-surface-charge) makes the pullback of \(\mathcal O\oplus\mathcal O(D)\) balanced on every exceptional \(\mathbb P^1\) of its graph surface. Its trivial direct summand forces the common line degree to be zero. Consequently every curve contracted at every step has \(N_jC=0\).

At the first step, a center contained in \(E\) would satisfy \(N_0C=-P_0C>0\), since \(LC=0\). Hence every center lies outside \(E\); effectivity of \(N_0\) and \(N_0C=0\) then make it disjoint from the entire support. The flop is an isomorphism near \(E\), so the same reasoning applies inductively at every step. At the endpoint, \(L_r\) is still null on \(E_r\). Outside \(E_r\), both the nef \(P_r\) and the effective \(N_r\) have nonnegative degree. Thus \(L_r=P_r+N_r\) is nef. Its exact negative part must vanish, contradicting preservation of the nonzero \(N_0\) under the small modifications. This proves (PB13b).

The variance term in (PB3) now has the opposite sign at the initial weighted support from the sign it has at the common endpoint:

\[
\boxed{
N_0J_{\lambda,A}
\le\sum_\ell\lambda_\ell N_0\Theta_{A_\ell}
\le\max_{A\subseteq E}N_0\Theta_A.
}
\tag{PB13c}
\]

Every single subboundary occurs as a one-block choice. Therefore the maximum over all partitioned bundles is exactly the maximum over individual subboundaries. Under SNC, the Hessian of (PB7) is \((N_0E_iE_j)/3\), which is positive semidefinite; a convex function on the cube attains a maximum at a vertex. This also proves the equality of maxima in (PB7) directly.

Thus direct sums and quadratic corrections provide useful explicit certificates, but they cannot overcome a negative value for every subboundary on the actual weights. A genuinely stronger general argument must either prove that some subboundary has a nonnegative pairing or leave this family of logarithmic constructions.

## Marginal rather than subset data

Suppose the initial support is SNC. Its residue cycle for a selected subset is

\[
Z_A=\sum_{\substack{i<j\\E_i,E_j\subset A}}E_iE_j.
\tag{PB14}
\]

If \(p_{ij}\) is the probability that both \(E_i,E_j\) are selected, then the average second Chern character is

\[
\sum_\ell\lambda_\ell
\operatorname{ch}_2(\mathcal F_{A_\ell})
=-c_2(X)-\frac12\sum_i p_iE_i^2.
\tag{PB15}
\]

Indeed, the cross term \(-p_{ij}E_iE_j\) from \(-A_\ell^2/2\) cancels the residue contribution \(p_{ij}E_iE_j\). Substituting the mean first Chern class \(\sum_i p_iE_i\) into (PB9) proves (PB6).

For an explicit realization, order the distinct values among the \(p_i\), and select

\[
A(t)=\sum_{p_i\ge t}E_i,\qquad 0<t<1.
\tag{PB16}
\]

This takes at most \(s+1\) values. Assign to each value the length of its interval of occurrence. The inclusion probability of \(E_i\) is exactly \(p_i\), and rational \(p_i\) give rational interval lengths. Clearing denominators gives one bundle (PB8).

If the initial support has normal crossings with global self-incidences, the same argument retains the intrinsic residue cycle \(Z_{E_i}\) of each individual prime:

\[
J_p=c_2(X)+
\sum_i p_i\left(\frac12E_i^2-[Z_{E_i}]\right)
+\frac16\left(\sum_i p_iE_i\right)^2.
\tag{PB17}
\]

For arbitrary reduced support, the covariance formula (PB3) remains valid, but the reduction to marginals need not hold. Tangent or singular branches can have additional residue multiplicity depending on which branches are selected.

## Comparison with the subboundary Schur correction

For a disjoint decomposition \(E=A\sqcup B\), the two-block family is

\[
J_t=t\Theta_E+(1-t)\Theta_A-\frac{t(1-t)}6B^2,
\qquad t\in[0,1].
\tag{PB18}
\]

It preserves \(\Theta_A\) on the protected sector \(A\). If \(B\) has the rational conic normalization geometry, the choice \(t=8/9\), realized by \(8\mathcal F_E\oplus\mathcal F_A\), gives the uniform conic lower bound \(148/243\). This is an example of the marginal construction, not its strongest mixed-sector certificate.

The companion [subboundary Schur invariant](general-subboundary-schur-invariant.md#the-rank-twenty-five-certificate) gives the stronger actual-bundle functional

\[
J^{\mathrm{Schur}}_{E,A}=\Theta_E-\frac1{15}(E-A)^2.
\tag{PB19}
\]

It preserves zero on a disjoint exceptional plane sector and gives at least \(4/5\) on each rational conic component, including selected subcollections and self-incidences. Its global endpoint and transport signs are proved there.

The actual-weight constraint (PB13a) has an important consequence for both constructions. Subtracting any nonnegative combination of squares supported on \(E\) cannot improve the initial pairing above \(N_0\Theta_E\). In the full rational conic sector, write \(W=\sum_i n_i\) and \(D_w=\sum_i n_i d_i\). Then

\[
0\le N_0B^2=8W-5D_w,
\qquad
N_B\Theta_B=\frac{4W-D_w}{3}\ge\frac45W.
\tag{PB20}
\]

Thus the Schur correction displays a uniform surface calculation, while the exact-weight intersection form already constrains the weighted valence enough to give the same sign for \(\Theta_B\). One cannot infer a counterexample from unrestricted numerical conic weights violating \(8W-5D_w\ge0\).

## The equality boundary

Normalized-discriminant equality does not by itself make every center contained in \(E\). The general surface-charge equality gives a common exceptional line twist for the pullback of (PB8). Therefore, at a zero-cost step, every old contracted curve satisfies

\[
(A_\ell-A_m)C=0
\quad\text{whenever }\lambda_\ell\lambda_m>0.
\tag{PB21}
\]

Indeed, on an exceptional \(\mathbb P^1\) of the graph surface, all direct summands of the balanced pulled-back bundle have the same line degree. Comparing their determinants gives (PB21).

If the empty subset occurs with positive weight, its cotangent block has determinant degree zero. The common degree is then zero, and the nonconstant map from an exceptional \(\mathbb P^1\) to \(X\) would give a nonzero map from a trivial cotangent block to \(\mathcal O_{\mathbb P^1}(-2)\). This is impossible. Thus a positive empty-subset weight makes every nontrivial directed cost strictly positive. In the nested realization (PB16), this is available when \(\max_i p_i<1\).

A construction protecting disjoint planes has \(p_i=1\) on its plane components, so it does not have that strictness property. When the mixed-sector initial lower bound vanishes, a purely protected zero case can remain. No general equality-to-nef statement for that remaining sector is inferred from this note.

The mechanism is general: endpoint positivity is automatic for every partitioned logarithmic bundle, and initial SNC data reduce to the actual quadratic form (PB7). What remains is a geometric theorem ensuring a nonnegative certificate for arbitrary crepant support, or a realized obstruction to that assertion.
