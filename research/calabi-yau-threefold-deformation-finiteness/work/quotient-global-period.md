# Global period and the ample-cone stabilizer

This note proves a finite-index bridge between holomorphic automorphisms and the integral stabilizer of the **actual** ample cone. It then identifies why bounded polarized period fibers and local finiteness of reflection mirrors do not by themselves finish the residual quotient problem. All new conclusions below are deductions; the numerical model is not asserted to arise from a Calabi–Yau threefold.

Throughout, a strict Calabi–Yau threefold is smooth, projective and complex, with trivial canonical bundle and \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\). Simple connectedness is not needed for the finite-index bridge.

## The period input

Szendrői's convention is precisely the preceding strict Calabi–Yau convention. His Theorem 4.2 gives finitely many polarized isomorphism classes with prescribed integral polarized \(H^3\)-period and bounded polarization cube. Corollary 4.5 consequently gives finitely many \(\operatorname{Aut}(Y)\)-orbits of ample line bundles of bounded cube on a fixed \(Y\). Neither statement assumes simple connectedness. [Szendrői, *Some finiteness results for Calabi–Yau threefolds*, definition on p. 689, Theorem 4.2 on pp. 696–697 and Corollary 4.5 on p. 698](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf).

For any algebraically bounded collection of strict Calabi–Yau threefolds, the first statement also gives finitely many unpolarized isomorphism classes with a prescribed period: choose a uniform bound for a polarization cube from the bounded family, apply the theorem, and forget the polarization. This conclusion concerns isomorphism classes, not diffeomorphism-marked points or automorphism groups.

## The finite-index bridge

Write

\[
\Lambda=\operatorname{Pic}(Y)/\operatorname{tors},\qquad
F(x)=x^3,\qquad c(x)=c_2(Y)\cdot x,
\]

and let \(A_Y\subset\operatorname{GL}(\Lambda)\) be the image of \(\operatorname{Aut}(Y)\). Define

\[
\Gamma_Y^F=
\{\gamma\in\operatorname{GL}(\Lambda):
\gamma\operatorname{Amp}(Y)=\operatorname{Amp}(Y),\ F\circ\gamma=F\},
\qquad
\Gamma_Y=\Gamma_Y^F\cap\operatorname{Stab}(c).
\]

**Proposition 1.** Both \(A_Y\subset\Gamma_Y\subset\Gamma_Y^F\) have finite index. The kernel of \(\operatorname{Aut}(Y)\to A_Y\) is finite.

Choose an integral ample class \(a\). Every member of \(\Gamma_Y^F a\) is integral and ample with cube \(F(a)\). Passing from line bundles to their classes modulo torsion in Corollary 4.5 gives finitely many \(A_Y\)-orbits on this set. Choose representatives \(\gamma_1a,\ldots,\gamma_sa\), with \(\gamma_i\in\Gamma_Y^F\).

The stabilizer \((\Gamma_Y^F)_a\) is finite. Indeed, polarization of the cubic shows that it preserves

\[
B_a(u,v)=a\cdot u\cdot v.
\]

The Hodge index theorem gives this form signature \((1,\rho(Y)-1)\), and \(B_a(a,a)>0\). Its real stabilizer fixing \(a\) is compact, so its intersection with the integral matrix group is finite. The orbit representatives now give

\[
\Gamma_Y^F=\bigcup_{i=1}^s A_Y\gamma_i(\Gamma_Y^F)_a,
\]

which proves the index assertion. Finally, an automorphism acting trivially on \(\Lambda\) preserves a fixed ample line bundle after raising it to an exponent killing the finite torsion subgroup of \(\operatorname{Pic}(Y)\). The polarized automorphism group is finite: it is an algebraic group of finite type with tangent space \(H^0(Y,T_Y)=H^{2,0}(Y)=0\). This proves the kernel assertion.

The same conclusion holds for the \(H^3\)-trivial automorphism subgroup

\[
K_3(Y)=\ker\bigl(\operatorname{Aut}(Y)\to
\operatorname{GL}(H^3(Y,\mathbf Z)/\operatorname{tors})\bigr).
\]

Indeed, the cup product polarizes all of \(H^3(Y)\), since \(H^5(Y)=0\). Its integral Hodge isometry group is finite: it preserves the positive definite Hodge metric and is integral. Therefore \(K_3(Y)\) has finite index in \(\operatorname{Aut}(Y)\), and its image has finite index in \(\Gamma_Y^F\).

### The actual cone and the generic cone

Proposition 1 is a statement for a fixed complex threefold and its actual ample cone. If a marked very general member \(Y_{\mathrm{vg}}\) has nef cone equal to the transported generic nef cone \(C\), then it gives

\[
[\operatorname{Stab}_{\operatorname{GL}(\Lambda)}(C,F,c):A_{Y_{\mathrm{vg}}}]<\infty,
\]

because \(\operatorname{Amp}(Y_{\mathrm{vg}})=\operatorname{int}C\). The cubic and \(c_2\)-form are identified by the marking. This application does not say that the automorphism group of every special member has finite index in the stabilizer of \(C\): its actual nef cone can be a proper subcone.

Nor does Proposition 1 make the cone stabilizer arithmetic. It identifies the holomorphic group, up to finite kernel and finite index, with the subgroup of the integral numerical stabilizer that preserves the actual cone. That cone-preserving subgroup can have infinite index in the ambient arithmetic orthogonal group.

## The exact invariant-polarization criterion

**Proposition 2.** Let \(\mathcal S\) be a conjugacy-invariant collection of finite subgroups of \(\operatorname{Aut}(Y)\). The following conditions are equivalent:

1. \(\mathcal S\) has finitely many \(\operatorname{Aut}(Y)\)-conjugacy classes.
2. There is a number \(M\) such that each \(G\in\mathcal S\) fixes an integral ample class \(a_G\in\Lambda\) with \(a_G^3\le M\).

For \(1\Rightarrow2\), choose finitely many subgroup representatives, and for each representative sum the translates of an ample class. For \(2\Rightarrow1\), Corollary 4.5 leaves finitely many possible ample classes after conjugation. Each numerical polarized stabilizer is finite by the last argument in Proposition 1, so only finitely many subgroups remain.

For an involution \(\iota\), starting from a fixed ample class \(h\) gives

\[
(h+\iota^*h)^3=2h^3+6h^2\cdot\iota^*h.
\]

Here \(h^2\cdot\iota^*h=h\cdot(\iota^*h)^2\) follows by applying \(\iota^*\). A bound on \(h^3\) does not bound the displayed mixed intersection. Thus a bounded family of sources supplies bounded source polarizations, while the desired fixed-fiber conjugacy conclusion is equivalent to a bound for invariant polarizations.

## A numerical model with infinite reflection conjugacy

The next construction satisfies the relevant lattice, positivity, local-finiteness and bounded-volume orbit properties while retaining infinitely many reflection conjugacy classes. It therefore isolates the limitation of a deduction using only those properties.

Let \(L=\mathbf Z^3\), let \(B\) have diagonal entries \(-1\) and off-diagonal entries (1), and put \(q(w)=B(w,w)\). This has signature \((1,2)\). Set \(a=(1,1,1)\), so \(q(a)=q_0=3\), and let \(K\subset L_{\mathbf R}\) be the closed future Lorentz cone containing \(a\).

For the standard basis vector \(e_i\), define

\[
r_i(w)=w+2B(w,e_i)e_i.
\]

These are integral Lorentz reflections in negative vectors. Their matrices preserve \(K\), have order two, and replace the \(i\)-th coordinate by minus itself plus twice the sum of the other two coordinates. They generate

\[
W=\langle r_1,r_2,r_3\mid r_1^2=r_2^2=r_3^2=1\rangle
\cong C_2*C_2*C_2.
\]

For completeness, no nonempty reduced word fixes \(a\). After its first letter acts, all coordinates are positive and the coordinate just changed is the unique largest one. If the next letter has a different index, its new coordinate is strictly larger than that previous largest coordinate, and all coordinates remain positive. This proves the stated free-product presentation. Geometrically these are the reflections in the sides of an ideal hyperbolic triangle.

Let

\[
\Delta=\ker\bigl(W\longrightarrow\langle r_1,r_2\rangle\bigr),
\]

where \(r_3\) maps to the identity. The normal form for a free product gives

\[
\Delta=
\mathop{*}_{g\in\langle r_1,r_2\rangle}
g\langle r_3\rangle g^{-1}.
\]

Thus \(\Delta\) is infinitely generated and has infinitely many conjugacy classes of order-two subgroups, all generated by genuine Lorentz reflections. They are all conjugate in \(W\).

### The rank-four cone

In \(\Lambda_0=\mathbf Z\oplus L\), with coordinates \((t,w)\), take

\[
F_0(t,w)=6tq(w),\qquad c_0(t,w)=12t.
\]

These define an integral symmetric cubic form and an integral linear form, and obey the formal Riemann–Roch integrality condition

\[
\frac{F_0(t,w)}6+\frac{c_0(t,w)}{12}
=t(q(w)+1)\in\mathbf Z.
\]

Put

\[
P=\overline{\operatorname{conv}(\Delta a)+K},
\]

and define the closed cone \(C_\Delta\) by its slices

\[
C_\Delta\cap\{t>0\}
=\{(t,w):t>0,\ w/t\in P\},\qquad
C_\Delta\cap\{t=0\}=\{0\}\oplus K.
\]

Equivalently, it is the closed cone generated by the vectors \((1,\delta a)\), for \(\delta\in\Delta\), and the face \(\{0\}\oplus K\). It is full dimensional and pointed. Reverse Cauchy–Schwarz on \(K\) gives

\[
q(v)\ge q_0\quad(v\in P),\qquad
q(w)\ge q_0t^2\quad((t,w)\in C_\Delta).
\]

These inequalities also show that the slice description is closed, including at \(t=0\). Its interior has \(t>0\) and timelike \(w\); consequently \(F_0>0\) and \(c_0>0\) there. At such a point, the Hessian of \(tq(w)\) has \(w\)-block \(2tB\) of signature \((1,2)\), and its Schur complement is \(-2q(w)/t<0\). Hence the cubic Hessian has the Hodge-index signature \((1,3)\).

### Bounded-volume lattice orbit

For every \(v\in P\), there is \(u\in\Delta a\) with

\[
B(v,u)\le q(v). \tag{1}
\]

First suppose \(v=\sum_i\lambda_i u_i+k\), with \(u_i\in\Delta a\), nonnegative coefficients summing to one, and \(k\in K\). Then

\[
\sum_i\lambda_iB(v,u_i)=B(v,v-k)\le q(v),
\]

which proves (1) for some \(u_i\). For a limit \(v_n\to v\in P\), the selected \(u_n\) have bounded pairing with \(v_n\). Since \(v\) is future timelike, this bounds \(u_n\in K\cap L\) in Euclidean norm. A subsequence is constant, proving (1) on the closure.

It follows that for every \(M\), there are finitely many \(\Delta\)-orbits of integral points \((t,w)\in C_\Delta\) with \(0<F_0(t,w)\le M\). Indeed,

\[
1\le t\le\left(\frac{M}{6q_0}\right)^{1/3}.
\]

Apply (1) to \(v=w/t\), and use a member of \(\Delta\) to move its selected \(u\) to \(a\). The resulting integral vector \(z\in K\) satisfies

\[
B(z,a)\le\frac{q(w)}t
=\frac{F_0(t,w)}{6t^2}\le\frac M6.
\]

The set of vectors in \(K\) with this bounded pairing is compact, since \(a\) is timelike. Only finitely many \(z\) and \(t\) remain. In particular, the same finiteness holds for integral points in the interior, which play the role of ample classes.

### The full stabilizer and mirror

Let

\[
\Gamma_\Delta=\operatorname{Stab}_{\operatorname{GL}(\Lambda_0)}(C_\Delta,F_0,c_0).
\]

Preservation of \(c_0\) fixes \(t\). Writing a general such map as \((t,w)\mapsto(t,Aw+tb)\), preservation of \(F_0\) forces \(A\in O(q,L)\) and \(b=0\), because \(B\) is nondegenerate. Hence \(\Gamma_\Delta\) is a discrete Lorentz group.

The minimum locus of \(q\) on \(P\) is exactly \(\Delta a\). Indeed, if \(q(v)=q_0\), then (1) and reverse Cauchy–Schwarz give

\[
q_0\le B(v,u)\le q_0.
\]

Equality makes \(v\) and \(u\) proportional, and equality of their norms makes them equal. Thus \(\Gamma_\Delta\) permutes \(\Delta a\). Every element of \(\Gamma_\Delta\) can consequently be multiplied by an element of \(\Delta\) to fix \(a\). The integral stabilizer of the timelike vector \(a\) is finite, so

\[
[\Gamma_\Delta:\Delta]<\infty.
\]

In particular, \(\Gamma_\Delta\) is infinitely generated and still has infinitely many conjugacy classes of finite subgroups: a single conjugacy class in a finite extension can contain only finitely many conjugacy classes in its finite-index subgroup.

All reflection mirrors are locally finite in the interior of \(C_\Delta\). Normalize the \(w\)-coordinate to the hyperbolic plane \(q(w)=1\), \(w\in\operatorname{int}K\). The discrete group acts properly there. A reflection whose mirror meets a fixed compact set fixes a point of that set, so there can be only finitely many such reflections.

Nevertheless \(\Gamma_\Delta\) has infinite hyperbolic covolume. The group \(\Delta\) has infinite index in the discrete group \(W\). A sufficiently small hyperbolic ball has pairwise disjoint \(W\)-translates, and infinitely many of them remain distinct in \(\Delta\backslash\mathbb H^2\). Its area is infinite, as is the area after the finite extension to \(\Gamma_\Delta\). Moreover, the projection of \(P\) to hyperbolic directions is all of \(\mathbb H^2\): for any future timelike \(x\), a sufficiently large multiple satisfies \(\lambda x-a\in K\).

Thus neither locally finite reflection mirrors nor the bounded-volume lattice-orbit conclusion forces a finite-volume Lorentz quotient. The model even makes the chosen subgroup finite index in the **full** cone stabilizer. An actual bounded algebraic Calabi–Yau family could impose further geometric restrictions; the construction makes no claim to realize such a family.

## The marked-period distinction

There is a separate obstruction to replacing unmarked period finiteness by marked period finiteness. For the underlying simply connected Kähler six-manifold \(M\), let \(T_M\) be the kernel of the mapping-class action on all integral homology. Hain's Theorem 1 and Corollary 2 give

\[
\dim H_1(T_M,\mathbf Q)\ge
\frac{(b_2-1)b_2b_3}{2}.
\]

At \(h^{1,1}=h^{2,1}=4\), this lower bound is \(60\), so \(T_M\) is infinite. Sullivan's arithmetic statement concerns an enlarged algebraic group; it does not make the full-cohomology Torelli kernel finite. [Hain, *Mapping class groups of simply connected Kähler manifolds*, Theorem 1 and Corollary 2, pp. 2–3, and §6](https://arxiv.org/pdf/2304.01410).

On the space of diffeomorphism-marked complex structures for which a fixed class \(h\) is ample, \(T_M\) preserves the polarization and the \(H^3\)-period. Its stabilizer at a strict Calabi–Yau point is finite, because a stabilizing mapping class is represented by a holomorphic automorphism preserving \(h\). Its orbit therefore gives infinitely many marked points, possibly in different components, with the same underlying polarized variety and period. This does not contradict finite polarized isomorphism fibers.

## The remaining geometric input

The finite-index bridge removes a realization issue: on a very general member realizing the generic cone, the full cone stabilizer is commensurable with the holomorphic automorphism image. It does not prove finite generation, finite covolume, or finite reflection conjugacy for that group.

In the residual rank-three Lorentz representation, finite generation would suffice, by the finite-type theory of finitely generated Fuchsian groups; this conditional step is recorded in [the fixed-fiber reduction](quotient-zero-period.md). Alternatively, Proposition 2 identifies the exact sufficient numerical estimate: uniformly bounded integral ample classes fixed by the relevant free involutions. A bounded polarization on the source, finite unmarked period fibers, ambient arithmeticity, and local finiteness of mirrors do not establish either input by the arguments examined here.
