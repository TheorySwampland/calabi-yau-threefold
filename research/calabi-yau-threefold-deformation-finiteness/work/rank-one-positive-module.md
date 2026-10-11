# Primitive polarization and positive cotangent multiplication

The subsequent [nonextendability result](rank-one-nonextendability.md) bounds the degree if the threefold has a nonconical projective fourfold extension, and gives a primitive rank-four example with the same vanishing profile. The general primitive-degree question remains open.

Date: 2026-10-12. Status: new vanishing and multiplication-surjectivity theorems for a primitive very ample polarization. The former extension-cokernel gap is closed for a general hyperplane section. Vanishing of the whole positive cotangent module, and an upper bound on the primitive degree, remain unproved.

## Result

Let \(X\) be a smooth strict projective Calabi–Yau threefold with

\[
\operatorname{Pic}(X)/\mathrm{tors}=\mathbf Z[H],
\qquad H\text{ very ample},
\qquad c_2(X)H=12,
\qquad d=H^3>36.
\]

Put

\[
u_k=h^1(X,T_X(-kH)),\qquad
M_k=H^1(X,\Omega_X^1(kH)),\qquad v_k=\dim M_k.
\]

For a very general smooth \(S=(\sigma=0)\in|H|\), set \(K=K_S=H|_S\). Then

\[
\boxed{u_k=0\quad(k\ge1),}
\tag{1}
\]

and

\[
\boxed{
\sigma:M_k\longrightarrow M_{k+1}\text{ is surjective}
\quad(k\ge1).
}
\tag{2}
\]

Thus every multiplication cokernel \(\delta_k\) considered in the previous note vanishes. These multiplication conclusions also hold on a nonempty Zariski-open subset of the smooth-section parameter space.

The intrinsic canonical-extension groups satisfy

\[
\boxed{
h^1(S,T_S(-K))=1,
\qquad H^1(S,T_S(-jK))=0\quad(j\ge2).
}
\tag{3}
\]

For the canonical embedding \(S\subset\mathbf P^{p_g(S)-1}\), with normal bundle \(N_S\), one obtains

\[
\boxed{
\alpha(S):=h^0(S,N_S(-K))-p_g(S)=1,
\qquad H^0(S,N_S(-jK))=0\quad(j\ge2).
}
\tag{4}
\]

No projective-normality assumption is needed for (1)–(4). The proof of (4) uses the actual embedding \(S\subset X\subset\mathbf P^{p_g(S)}\).

The remaining positive module

\[
M_+=\bigoplus_{k>0}M_k
\]

is generated in degree one and has nonincreasing Hilbert function

\[
v_1\ge v_2\ge v_3\ge\cdots\ge0.
\tag{5}
\]

Neither \(v_1=0\) nor a bound on its total length follows from this argument. Consequently, (1)–(4) do not yet imply a bound on \(d\).

## Stable extension lemma

Let \(Y\) be a smooth projective variety of dimension \(n\ge2\), with an ample line bundle \(L\) such that

\[
\operatorname{Pic}(Y)/\mathrm{tors}=\mathbf Z[L].
\]

Let \(V\) be a slope-stable vector bundle of rank \(r\) with numerical first Chern class zero. Every nonsplit extension

\[
0\longrightarrow V\longrightarrow F\longrightarrow L\longrightarrow0
\tag{6}
\]

is slope-stable with respect to \(L\).

To prove this, consider a proper torsion-free subsheaf \(A\subset F\) of rank \(a\), and write the free determinant class of \(A\) as \(j[L]\). If \(A\subset V\), stability gives \(j<0\) when \(a<r\), and \(j\le0\) when \(a=r\).

Otherwise \(A\) maps nontrivially to \(L\). Its image has determinant coefficient at most one. If \(a\ge2\), its kernel in \(V\) has rank \(a-1<r\), hence determinant coefficient at most \(-1\). Therefore again \(j\le0\).

For \(a=1\), the only remaining potentially destabilizing case is \(j=1\). The map \(A\to F\) extends to \(A^{**}\to F\) across codimension two, since \(F\) is locally free. Here \(A^{**}=L\otimes T\) for a torsion line bundle \(T\). Its nonzero composition with \(F\to L\) is a section of \(T^{-1}\). A numerically trivial line bundle with a nonzero section is trivial, so this composition is an isomorphism. It splits (6), contrary to hypothesis.

Thus every proper subsheaf of a nonsplit \(F\) has slope at most zero, whereas

\[
\mu_L(F)=\frac{L^n}{r+1}>0.
\]

Bogomolov's inequality applied to \(F\) now gives the numerical consequence

\[
2(r+1)c_2(V)L^{n-2}-rL^n\ge0
\]

whenever (6) is nonsplit. Equivalently,

\[
\boxed{
L^n>\frac{2(r+1)}r c_2(V)L^{n-2}
\Longrightarrow H^1(Y,V\otimes L^{-1})=0.
}
\tag{7}
\]

Primitivity is essential to the integral determinant estimate in this proof.

## Negative tangent vanishing

The stability of \(T_X\), and its stable restriction to every smooth \(S\in|H|\) when \(d>36\), were established in [the tangent-restriction note](rank-one-extension.md). Apply (7) with \(V=T_X\), \(r=3\), and \(c_2(V)H=12\). This yields the sharper initial vanishing

\[
d>32\Longrightarrow H^1(X,T_X(-H))=0.
\tag{8}
\]

For \(d>36\), write \(V=T_X|_S\). Since \(V\) is stable of slope zero, \(H^0(S,V(-kK))=0\) for every \(k>0\). The restriction sequence consequently gives injections

\[
H^1(X,T_X(-(k+1)H))
\hookrightarrow H^1(X,T_X(-kH)).
\]

Together with (8), these prove (1). This improves the earlier bound \(u_k\le h^{2,1}(X)\) to actual vanishing throughout the degree range in question.

## Noether–Lefschetz at the primitive polarization

The surface argument requires \(K\) itself to generate the free Picard group of \(S\). Here one uses a criterion for the given very ample line bundle \(H\), not a theorem requiring a high tensor power.

Moishezon's criterion says that for a smooth projective threefold and a very ample line bundle, nonzero evanescent \((0,2)\)-cohomology of the smooth section implies surjectivity of the Picard restriction map for a very general section. It is stated explicitly in §1, p. 2, of [López–Maclean, *Explicit Noether–Lefschetz for arbitrary threefolds*](https://arxiv.org/pdf/math/0507362). The only positivity hypothesis of that stated criterion is very ampleness.

In the present situation, strictness gives \(h^{2,0}(X)=0\). Adjunction, Kodaira vanishing, and Riemann–Roch give

\[
p_g(S)=h^0(X,H)-1
=\frac{2d+12}{12}-1
=\frac d6>0.
\tag{9}
\]

All of \(H^{2,0}(S)\) therefore lies in the evanescent cohomology. The criterion applies to \(|H|\) itself.

For clarity, the underlying monodromy argument is as follows. Hard Lefschetz gives the rational decomposition

\[
H^2(S,\mathbf Q)
=i^*H^2(X,\mathbf Q)\oplus H^2(S,\mathbf Q)_{\mathrm{ev}}.
\]

The vanishing cycles of a Lefschetz pencil generate the evanescent part, on which hyperplane monodromy acts irreducibly. If an extra rational class were of type \((1,1)\) throughout the smooth-section family, its monodromy span would be the whole evanescent part, forcing that part to have pure type \((1,1)\). This contradicts (9). Each possible extra rational class instead has a proper Hodge locus; excluding their countable union yields \(\rho(S)=\rho(X)=1\). This is the classical pencil argument discussed, in the rank-one setting, in §2 of [Kloosterman, *Noether–Lefschetz theorem for hypersurface sections of singular threefolds*](https://arxiv.org/pdf/1403.3609); only the smooth case is needed here.

Integral primitivity can also be seen directly. Integral weak Lefschetz gives \(H_2(X,S;\mathbf Z)=0\), so the universal coefficient theorem makes \(H^3(X,S;\mathbf Z)\) torsion-free. Thus the injection

\[
H^2(X,\mathbf Z)\longrightarrow H^2(S,\mathbf Z)
\]

has torsion-free cokernel and preserves primitivity on the free lattices. Since \(H^{2,0}(X)=0\), the primitive Picard generator is primitive in \(H^2(X,\mathbf Z)/\mathrm{tors}\). Its restriction remains primitive. Combining this with \(\rho(S)=1\) and \(q(S)=0\), one obtains

\[
\boxed{\operatorname{Pic}(S)/\mathrm{tors}=\mathbf Z[K_S].}
\tag{10}
\]

No Brill–Noether, Petri, or generic-Gaussian hypothesis enters this argument.

## Surface vanishing and multiplication

Choose a very general smooth \(S\) as above. The stable bundle \(V=T_X|_S\) has rank three and

\[
c_1(V)=0,\qquad c_2(V)=12,\qquad K^2=d.
\]

The stable extension lemma applies on \(S\), by (10), and gives

\[
H^1(S,V(-K))=0.
\tag{11}
\]

To propagate (11), choose a smooth \(C\in|K|\). The same elementary-transform method used for restriction from \(X\) to \(S\) proves that \(V|_C\) is stable. Here are the surface details needed for this new application. If stability failed, either \(V|_C\) or \(V^*|_C\) would have a rank-one quotient \(Q\) of degree \(z\le0\). Let \(W\) denote the corresponding stable bundle \(V\) or \(V^*\), and set

\[
0\longrightarrow G\longrightarrow W\longrightarrow i_*Q\longrightarrow0.
\]

Then

\[
c_1(G)=-K,\qquad c_2(G)=12+z.
\]

Every proper rank-one or rank-two subsheaf of \(G\) is a subsheaf of \(W\), so its determinant coefficient is at most \(-1\). Its slope is therefore strictly smaller than \(\mu(G)=-d/3\). Hence \(G\) is stable, while

\[
\Delta(G)=6c_2(G)-2c_1(G)^2
=72+6z-2d<0,
\]

contradicting Bogomolov. Thus \(V|_C\) is stable.

The resulting vanishings \(H^0(C,V|_C(-kK))=0\), for \(k>0\), give injections

\[
H^1(S,V(-(k+1)K))\hookrightarrow H^1(S,V(-kK)).
\]

Together with (11), they imply

\[
\boxed{H^1(S,V(-kK))=0\quad(k\ge1).}
\tag{12}
\]

Serre duality on \(S\) transforms (12) into

\[
H^1(S,\Omega_X^1|_S(mK))=0\qquad(m\ge2).
\tag{13}
\]

The restriction sequence

\[
0\longrightarrow\Omega_X^1(kH)
\xrightarrow{\cdot\sigma}\Omega_X^1((k+1)H)
\longrightarrow\Omega_X^1|_S((k+1)K)
\longrightarrow0
\]

now proves (2) for every \(k\ge1\).

Although Picard rank one was used at a very general \(S\), the conclusion on multiplication is open: each map is a matrix depending linearly on \(\sigma\), so surjectivity is Zariski open. Only finitely many degrees matter, by Serre vanishing. Their intersection contains the very general sections just considered and is therefore a nonempty Zariski-open subset of the smooth-section parameter space.

## Canonical extension invariant

Twist the tangent-normal sequence for \(S\subset X\):

\[
0\longrightarrow T_S(-jK)
\longrightarrow V(-jK)
\longrightarrow\mathcal O_S((1-j)K)
\longrightarrow0.
\tag{14}
\]

Stability gives \(H^0(V(-jK))=0\), and (12) gives \(H^1(V(-jK))=0\), for \(j\ge1\). At \(j=1\), the connecting homomorphism identifies \(H^0(\mathcal O_S)=\mathbf C\) with \(H^1(T_S(-K))\). At \(j\ge2\), the line-bundle term has no global section. This proves (3).

It remains to relate this intrinsic statement to the embedded invariant without assuming normal generation. Put \(N=p_g(S)=d/6\), and write the actual embeddings as

\[
S\subset P=\mathbf P^{N-1}\subset\mathbf P^N,
\qquad S\subset X\subset\mathbf P^N.
\]

The two tangent-normal sequences form a commutative diagram

\[
\begin{array}{ccccccccc}
0&\longrightarrow&T_S&\longrightarrow&T_X|_S&\longrightarrow&\mathcal O_S(K)&\longrightarrow&0\\
&&\downarrow&&\downarrow&&\Vert\\
0&\longrightarrow&T_P|_S&\longrightarrow&T_{\mathbf P^N}|_S&\longrightarrow&\mathcal O_S(K)&\longrightarrow&0.
\end{array}
\]

The bottom row splits, for example by linear projection from a point outside \(P\). After twisting by \(-K\), naturality therefore sends the actual nonzero extension class

\[
\partial(1)\in H^1(S,T_S(-K))
\]

to zero in \(H^1(S,T_P|_S(-K))\). Since its source is one-dimensional, the entire map on these \(H^1\) groups is zero. The normal sequence of \(S\subset P\) consequently yields

\[
h^0(N_S(-K))=h^0(T_P|_S(-K))+1=N+1.
\]

The last equality follows from the Euler sequence and \(H^1(\mathcal O_S(-K))=0\), the latter being dual to Kodaira vanishing for \(2K\). This proves \(\alpha(S)=1\) without a quadratic multiplication assumption. For \(j\ge2\), the Euler sequence gives \(H^0(T_P|_S(-jK))=0\), and (3) then gives \(H^0(N_S(-jK))=0\).

These are precise infinitesimal extension statements. They do not, by themselves, prove uniqueness of a global Calabi–Yau extension or boundedness of its degree.

## What remains in the positive module

The [previous Atiyah calculation](rank-one-obstruction.md) gives

\[
\bigoplus_{k\in\mathbf Z}H^1(X,\Omega_X^1(kH))
\simeq\mathbf C[0]\oplus M_+,
\]

with the positive section ideal annihilating the degree-zero Picard summand. The present result now proves that \(M_+\) is generated by \(M_1\), even as a graded \(\mathbf C[\sigma]\)-module. Equivalently, for the chosen general \(\sigma\), it is a direct sum of finite graded strings starting in degree one:

\[
M_+\simeq\bigoplus_{a=1}^{v_1}
\bigl(\mathbf C[\sigma]/(\sigma^{\lambda_a})\bigr)
\quad\text{with each generator placed in degree one},
\qquad \lambda_a\ge1.
\tag{15}
\]

This is a statement about its \(\mathbf C[\sigma]\)-module structure, not a classification as a module over the full section ring. In particular,

\[
v_k=\#\{a:\lambda_a\ge k\}.
\]

Neither the number of strings \(v_1\) nor their maximal length has been bounded here. Multiplication surjectivity is strictly weaker than \(M_+=0\).

If \(q=h^{2,1}(X)\), the earlier deformation sequence simplifies to

\[
h^1(S,T_S)=\frac d6+q+v_1,
\qquad
h^2(S,T_S)=\frac d2-10+q+v_1.
\tag{16}
\]

The tangent map from deformations of \((X,S)\) to deformations of \(S\) is injective, with source dimension \(d/6+q\) and cokernel dimension \(v_1\). Thus \(q\le36\) and \(\alpha(S)=1\) still leave both the increasing \(d/6\) contribution and the possible positive cotangent term in (16). No inequality bounding \(d\) follows from these extension dimensions alone.

## Primitive comparison outside the ordinary cover class

There is an actual primitive ample example with \(c_2L=12\) and \(M_+=0\) outside the ordinary projective complete-intersection cover class. Its primitive bundle is not very ample, so it serves to distinguish the mechanisms rather than to answer the main problem.

Let \(A=(\mathbf P^1)^4\), let \(B=\mathcal O_A(1,1,1,1)\), and put \(s[u:v]=[u:-v]\). Define

\[
g(x_1,x_2,x_3,x_4)=(x_2,x_3,x_4,sx_1).
\]

Then \(g\) has order eight and \(g^4=(s,s,s,s)\). Every nontrivial stabilizer lies among the 16 coordinate corners. This cyclic action is the one appearing, up to relabeling factors, in Lemma 2.10 of [Bini–Favale–Neves–Pignatelli, *New examples of Calabi–Yau threefolds and genus zero surfaces*](https://pignatelli.maths.unitn.it/papers/P14.pdf).

An elementary construction suffices for smoothness and freeness. Writing \(x_i=[u_i:v_i]\), define invariant sections of \(2B\) by

\[
E_j=\sum_{|I|=j}\prod_{i\in I}v_i^2\prod_{i\notin I}u_i^2,
\qquad 0\le j\le4.
\]

Their span is basepoint free. Indeed, at a point let \(I_0=\{i:u_i=0\}\) and choose \(j=|I_0|\); precisely the \(I_0\)-term of \(E_j\) survives and is nonzero. A generic member \(Y\) is smooth by Bertini. Choosing all five coefficients nonzero avoids all 16 corners, so \(\langle g\rangle\) acts freely on \(Y\).

The diagonal bundle \(B|_Y\) has an actual cyclic linearization: on the tensor-tautological bundle, cyclically permute the four vector factors and apply the matrix of \(s\) to the factor moved around the cycle. The eighth power is the identity; dualizing gives the linearization of \(B\). Hence \(B|_Y=\pi^*L\) for an ample line bundle \(L\) on \(X=Y/\langle g\rangle\).

Lefschetz gives \(\operatorname{Pic}(Y)=\mathbf Z^4\). The invariant subgroup is primitively generated by \((1,1,1,1)\), so \(\rho(X)=1\) and \(L\) is primitive modulo torsion. The quotient is strict Calabi–Yau: the lower holomorphic-form groups vanish on the cover, and holomorphic Lefschetz for every nonidentity free deck transformation forces its action on the holomorphic three-form to be trivial.

If \(A_i\) are the four restricted factor classes, then \(A_i^2=0\), \(A_iA_jA_k=2\) for distinct indices, and

\[
c_2(Y)=4\sum_{i<j}A_iA_j.
\]

Consequently

\[
B^3=48,\qquad c_2(Y)B=96,\qquad e(Y)=-128,
\]

and division by eight gives

\[
\boxed{
L^3=6,\quad c_2(X)L=12,\quad h^{2,1}(X)=9,\quad h^0(X,L)=2.
}
\tag{17}
\]

The last equality follows from Riemann–Roch and Kodaira vanishing. In particular, \(L\) is not very ample. The cover \(Y\) is simply connected and has Picard rank four, so it cannot be the universal cover of an ordinary complete-intersection quotient of the class excluded in the previous note.

Finally, \(H^1(Y,\Omega_Y^1(kB))=0\) for every \(k>0\). To check this directly, use

\[
0\to\mathcal O_A((k-2)B-2A_i)
\to\mathcal O_A(kB-2A_i)
\to\mathcal O_Y(kB-2A_i)\to0.
\]

At \(k=1\), the two ambient bundles have multidegrees \((-3,-1,-1,-1)\) and \((-1,1,1,1)\), up to permutation, and are acyclic. At \(k\ge2\), the middle bundle is nonnegative in every factor, while the first has at most one negative factor. Künneth gives \(H^1(\Omega_A^1|_Y(kB))=0\). In the twisted conormal sequence

\[
0\to\mathcal O_Y((k-2)B)
\to\Omega_A^1|_Y(kB)
\to\Omega_Y^1(kB)\to0,
\]

the first bundle has vanishing \(H^2\) by Kodaira vanishing, strictness, and Serre duality. Hence the claimed cotangent vanishing follows. Finite étale descent yields

\[
H^1(X,\Omega_X^1(kL))=0\qquad(k>0).
\tag{18}
\]

Thus vanishing of the positive module does not characterize the ordinary complete-intersection cover class, even with a primitive polarization of second Chern degree twelve. This example does not satisfy the very-ampleness hypothesis of the main candidate.

## Remaining degree problem

For the proposed primitive very ample candidates with \(d\ge210\), all the conclusions (1)–(4) are now forced. Their canonical hyperplane sections have exactly one first-order extension direction after ambient translations, and no higher negative normal section. These constraints are stronger than the previously available inequalities and no longer contain an uncontrolled multiplication cokernel.

However, they do not provide a bound on the format or degree of the existing threefold extension. Neither a theorem making these infinitesimal conditions degree-bounding nor an unbounded family of smooth candidates has been established here. The remaining problem is to extract an additional degree-sensitive restriction from the primitive geometry, or to construct a smooth family realizing it; simply setting the already-vanishing \(\delta_k\) to zero adds no further information.
