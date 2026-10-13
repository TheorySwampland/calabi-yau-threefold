# Boundary cost for isotrivial fiber holonomy

## Result

Let a smooth rational strong-separatrix surface be relatively minimal for its genus-one pencil. Assume that its restricted nef foliation normal bundle is positive and that the pencil is isotrivial with homological monodromy group of order two. Then

\[
N_{\mathcal F}|_A\simeq\mathcal O_A(bF),
\qquad
G=C_s+f^*D,
\qquad
b=\deg D\ge1,
\tag{1}
\]

where \(G\) is the cofactor divisor and \(D\) is an effective divisor on the pencil base away from the distinguished strong fiber. Nontrivial full holonomy on an ordinary smooth fiber forces both singular fibers of the pencil to occur in \(f^*D\). In particular,

\[
\text{nontrivial fiber holonomy}\quad\Longrightarrow\quad b\ge2.
\tag{2}
\]

For \(b=1\), the full holonomy of every ordinary smooth fiber away from \(G\) is trivial. This is a statement about germs of transverse diffeomorphisms, stronger than triviality of their linear part. Combined with the existing local deformation proposition, it excludes \(b=1\) when \(N_{\mathcal F}\) is globally nef of nef dimension three.

## Hypothesis

Let \(X\) be a smooth projective complex threefold with \(K_X\simeq\mathcal O_X\), and let \(\mathcal F\) be a codimension-one foliation with a smooth invariant prime divisor \(A\). Suppose that:

* \(A\) is rational and its genus-one fibration \(f:A\to\mathbf P^1\) is relatively minimal.
* The distinguished smooth elliptic curve \(C_s\subset A\) consists entirely of saddle-node Kupka points, and \(A\) is its strong separatrix. Assume \(K_A\sim-C_s\), and let its normal bundle in \(A\) have exact torsion order \(r\). The distinguished scheme-theoretic fiber is \(rC_s\sim F\).
* \(L=N_{\mathcal F}|_A\) is nef, \(L\not\equiv0\), \(L^2=0\), and \(L\cdot C_s=0\).
* The effective cofactor divisor satisfies \(L\simeq\mathcal O_A(K_A+G)\) and \(\operatorname{coeff}_{C_s}G=1\).
* The smooth fibers are mutually isomorphic, and the image of homological monodromy on \(H_1(F_t,\mathbf Z)\) is \(\{I,-I\}\).

The global smoothness of \(A\) removes the normalization conductor from adjunction and excludes a returning second branch at \(C_s\). These are stronger hypotheses than a strong surface with rational normalization. Here “order two” refers to homological monodromy of the surface pencil, not to foliation holonomy or to \(r\).

## Cofactor degree

The Hodge index theorem gives \(L\equiv aC_s\) for a positive rational number \(a\). This number is an integer. Indeed, the rational surface \(A\) has \(K_A^2=0\), so it is not a minimal rational surface and has a \((-1)\)-curve \(R\). Adjunction gives

\[
C_s\cdot R=-K_A\cdot R=1,
\qquad
a=L\cdot R\in\mathbf Z_{>0}.
\tag{3}
\]

Numerical and linear equivalence agree for line bundles on a smooth rational surface. Thus

\[
L\sim aC_s,
\qquad
G\sim(a+1)C_s.
\tag{4}
\]

The elementary Halphen fixed-part formula is

\[
|nC_s|=sC_s+f^*|\mathcal O_{\mathbf P^1}(q)|,
\qquad
n=qr+s,\quad0\le s<r.
\tag{5}
\]

For a direct proof, divide a section of \(\mathcal O_A(nC_s)\) by the canonical rational section. On the generic fiber the resulting function has no pole, hence is constant and belongs to the base function field. A pole of order \(j\) at the distinguished parameter pulls back with order \(jr\) along \(C_s\); only \(j\le\lfloor n/r\rfloor\) is allowed. No other base pole is allowed. This gives (5).

Write \(G=sC_s+f^*D_0\) using (5). Its coefficient along \(C_s\) is

\[
s+r\operatorname{mult}_{f(C_s)}D_0=1.
\tag{6}
\]

If \(r>1\), this forces \(s=1\) and zero multiplicity in \(D_0\), so \(a=rb\) and \(\deg D_0=b\). If \(r=1\), then \(s=0\) and \(D_0\) contains the distinguished parameter once; remove that point to obtain a divisor \(D\) of degree \(a=b\). Both cases give exactly (1), with \(D\) disjoint from the distinguished parameter.

In particular, outside \(C_s\) the cofactor contains whole scheme-theoretic fibers with integral multiplicity. It cannot contain just one component of a singular fiber. When an \(I_0^*\) fiber occurs once in \(f^*D\), its central rational component consequently occurs with coefficient two in \(G\).

## Singular fiber count

The singular-fiber list for a relatively minimal isotrivial complex genus-one fibration consists of smooth multiple fibers and the nonmultiple Kodaira types \(I_0^*,II,II^*,III,III^*,IV,IV^*\). Their nontrivial finite homological monodromy orders are respectively \(2,6,6,4,4,3,3\); see [Seo, Lemma 5 and Table 1](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.721.pdf). Thus the order-two hypothesis leaves only \(I_0^*\) among singular reduced supports.

The support of an \(I_0^*\) fiber consists of five smooth rational curves in a star: a central component meeting four disjoint outer components. Its Euler number is

\[
e(I_0^*)=5\cdot2-4=6.
\tag{7}
\]

On the other hand, rationality, \(\chi(\mathcal O_A)=1\), \(K_A^2=0\), and Noether's formula give \(e(A)=12\). The smooth elliptic fibers and smooth multiple fiber have Euler number zero. Euler additivity for the fibration therefore shows that there are exactly two singular fibers,

\[
Z_1=f^{-1}(t_1),\qquad Z_2=f^{-1}(t_2),
\qquad Z_1,Z_2\text{ of type }I_0^*.
\tag{8}
\]

This count applies also when \(r>1\); the distinguished multiple fiber contributes no Euler number.

## Holonomy killed by a retained fiber

**Lemma.** Suppose that an \(I_0^*\) fiber \(Z\) is disjoint from \(G\). Then the foliation holonomy restricted to the fundamental group of every ordinary smooth fiber disjoint from \(G\) is trivial.

To prove the lemma, first identify precisely where the foliation is regular on \(A\). In a local equation \(u=0\) for the smooth invariant divisor, write a local defining form as

\[
\omega=a\,du+u\beta.
\tag{9}
\]

The restriction \(a|_A\) defines \(G\). Consequently \(A\setminus\operatorname{Supp}G\) lies in the regular locus of the foliation and is an open part of a leaf. In particular, if \(Z\cap G=\varnothing\), there is a whole neighborhood of \(Z\) inside that leaf.

Choose a sufficiently small plumbing neighborhood \(U\subset A\setminus\operatorname{Supp}G\) of the reduced support of \(Z\). Each rational component has a simply connected tubular neighborhood. These neighborhoods can be chosen to meet in a single contractible bidisc for each crossing, with no other intersections. The star incidence graph is a tree, so van Kampen's theorem gives

\[
\pi_1(U)=1.
\tag{10}
\]

Properness of \(f\) now places the entire fiber \(F_t\) in \(U\) for every \(t\) sufficiently close to \(f(Z)\). Indeed, the image of the compact set \(A\setminus U\) is closed and misses \(f(Z)\). Every loop in such an ordinary smooth elliptic fiber is therefore null-homotopic in the regular leaf. Its transverse holonomy germ is the identity.

Finally, remove the finite set of singular-fiber, multiple-fiber, and cofactor parameters from \(\mathbf P^1\). Over the remaining connected base, \(f\) is a smooth proper fibration inside the same regular leaf. Along a path in that base, Ehresmann transport identifies the fiber fundamental groups up to conjugation in the leaf fundamental group. Holonomy respects that conjugation. Triviality for the nearby fiber therefore propagates to every ordinary smooth fiber disjoint from \(G\), proving the lemma.

This proof uses a neighborhood in the full surface \(A\). The punctured smooth-fibration neighborhood alone has nontrivial monodromy and would not kill the fiber loops. The multiplicity-two central component of \(I_0^*\) does not affect the topological argument, which concerns its reduced support.

## Consequence and scope

By (1), each \(Z_j\) is either entirely contained in \(G\) or disjoint from it. If fiber holonomy is nontrivial, the lemma forces both \(t_1,t_2\) into \(\operatorname{Supp}D\), and hence \(b=\deg D\ge2\). At equality, the cofactor is forced to be

\[
G=C_s+Z_1+Z_2,
\qquad
L\simeq\mathcal O_A(2F).
\tag{11}
\]

For \(b=1\), at least one singular fiber is retained in the regular leaf, so full fiber holonomy is trivial for every \(r\). Choose a small disk around the distinguished parameter, avoiding \(t_1,t_2\) and \(\operatorname{Supp}D\). Its inverse image is an embedded strong surface neighborhood with central fiber \(rC_s\); away from \(C_s\), the foliation is regular and has trivial full fiber holonomy. The proposition in [Cyclic descent from a multiple strong fiber, Local hypothesis](kupka-multiple-fiber-descent.md#local-hypothesis) therefore produces an open covering by compact elliptic curves of degree zero against \(N_{\mathcal F}\). If \(N_{\mathcal F}\) is globally nef, this gives \(n(N_{\mathcal F})<3\). Thus a surviving configuration with \(n(N_{\mathcal F})=3\) necessarily satisfies \(b\ge2\).

There is no upper bound on \(b\) here, and (11) is not itself contradictory. If both singular fibers belong to \(G\), their contracting neighborhoods pass through foliation singularities and cannot be used for leaf holonomy. The argument also requires the globally smooth relatively minimal strong surface and order-two homological monodromy stated above. It does not cover a normalization conductor, arbitrary resolution boundary, or merely linear holonomy data.
