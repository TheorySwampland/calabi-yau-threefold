# Fiber holonomy of a nonisotrivial genus-one pencil

## Result

Let a smooth algebraic genus-one family lie in a regular leaf of a codimension-one holomorphic foliation. If its elliptic monodromy has finite index in \(\mathrm{SL}_2(\mathbf Z)\), the foliation holonomy along a fiber is finite. If the restricted foliation normal line is holomorphically trivial, this fiber holonomy is trivial.

Consequently, the nonisotrivial rational pencil in [Genus-one pencil on a rational Kupka separatrix](kupka-genus-one-pencil.md) has trivial full fiber holonomy on its regular part. This eliminates the nonlinear fiber holonomy used in [the obstructed Kupka suspension](kupka-symplectic-suspension.md). It uses the global pencil, rather than just the local Kupka transverse type.

The argument below is complete under its stated hypotheses and remains pending independent review. Trivial fiber holonomy by itself does not split the normal sequence of an elliptic curve: an explicit Calabi–Yau neighborhood at the end demonstrates this limitation. The subsequent [parabolic-period argument](kupka-parabolic-period.md) supplies the link to an ordinary strong Kupka fiber \((r=1)\): together, the two results produce transverse elliptic curves covering an open set and exclude that nonisotrivial configuration when the nef foliation normal bundle has \(n(N_{\mathcal F})=3\).

## Geometric setting

Let \(f:S\to U\) be a smooth proper algebraic morphism from a connected smooth complex surface to a connected smooth algebraic curve, with connected fibers of genus one. Let

\[
g:S\longrightarrow X
\]

be a holomorphic immersion into a complex threefold carrying a codimension-one holomorphic foliation \(\mathcal F\). Assume that \(\mathcal F\) is regular along \(g(S)\) and that

\[
dg(T_S)=g^*T_{\mathcal F}.
\tag{1}
\]

An embedded invariant open surface is the main case. The immersion formulation also permits a normalization whose different branches intersect outside the chosen open set. Choose \(b\in U\), a fiber \(F=f^{-1}(b)\), and a point \(p\in F\). Pulling back leafwise holonomy along \(g\) gives a homomorphism

\[
H:\pi_1(S,p)\longrightarrow\operatorname{Diff}(\mathbf C,0).
\tag{2}
\]

The derivative representation is the monodromy of the Bott connection on \(g^*N_{\mathcal F}\). Restriction to \(F\) gives

\[
\rho:\Lambda:=\pi_1(F,p)\simeq\mathbf Z^2
\longrightarrow\operatorname{Diff}(\mathbf C,0).
\tag{3}
\]

The homotopy sequence of the smooth proper fibration shows that the image of \(\Lambda\) is normal in \(\pi_1(S)\). If \(\gamma\) is a loop of the base and \(M_\gamma\) its monodromy on \(\Lambda\), choose a lift \(\widetilde\gamma\in\pi_1(S)\). Then, up to replacing all monodromy conventions by their inverses,

\[
\rho(M_\gamma v)=h_\gamma\rho(v)h_\gamma^{-1},
\qquad h_\gamma=H(\widetilde\gamma).
\tag{4}
\]

This identity needs no section of \(f\). Changing the lift changes the conjugation by an element of the abelian fiber group and has no effect on (4).

For a nonisotrivial algebraic genus-one family, the image of the monodromy representation has finite index in \(\mathrm{SL}_2(\mathbf Z)\). This applies without a chosen section; see [Lvovski, *On monodromy in families of elliptic curves over \(\mathbf C\)*, Corollary 4.4](https://publications.hse.ru/pubs/share/direct/304023220.pdf). Removing further points from the base does not shrink that image: the fundamental group of the smaller open curve surjects onto that of the original curve.

## Formal holonomy lemma

**Lemma.** Suppose a homomorphism \(\rho:\mathbf Z^2\to\operatorname{Diff}(\mathbf C,0)\) satisfies (4), with monodromy image a finite-index subgroup \(G\subset\mathrm{SL}_2(\mathbf Z)\). Then \(\rho(\mathbf Z^2)\) is finite, and its derivative representation is faithful.

The proof works equally for formal invertible power series; it uses only their first nonzero coefficient.

Put

\[
\chi(v)=\rho(v)'(0)\in\mathbf C^*.
\tag{5}
\]

Derivative is unchanged by conjugation, so (4) gives

\[
\chi(Mv)=\chi(v)\qquad(M\in G).
\tag{6}
\]

Because \(G\) has finite index, it contains positive powers of both standard unipotent matrices. Thus for some positive integers \(m,n\),

\[
\begin{pmatrix}1&m\\0&1\end{pmatrix},\qquad
\begin{pmatrix}1&0\\n&1\end{pmatrix}
\in G.
\tag{7}
\]

Applying (6) to the standard basis \(e_1,e_2\) shows that

\[
\chi(e_1)^m=1,\qquad\chi(e_2)^n=1.
\tag{8}
\]

Hence the character \(\chi\) has finite image. Its kernel \(\Lambda_0\subset\Lambda\) is a finite-index sublattice preserved by \(G\).

Suppose \(\rho(\Lambda_0)\) is nontrivial. All its elements are tangent to the identity. Let \(q\ge2\) be the smallest order at which some element differs from the identity, and write

\[
\rho(v)(z)=z+a(v)z^q+O(z^{q+1})
\qquad(v\in\Lambda_0).
\tag{9}
\]

Composition gives \(a(v+w)=a(v)+a(w)\). By the definition of \(q\), this is a nonzero homomorphism \(a:\Lambda_0\to\mathbf C\). It extends to a nonzero complex-linear functional on \(\Lambda_0\otimes\mathbf C\simeq\mathbf C^2\).

If \(h(z)=cz+O(z^2)\), direct substitution gives

\[
h\circ\bigl(z+az^q+O(z^{q+1})\bigr)\circ h^{-1}
=z+c^{1-q}az^q+O(z^{q+1}).
\tag{10}
\]

Using (4), we therefore obtain

\[
a(M_\gamma v)=h_\gamma'(0)^{1-q}a(v).
\tag{11}
\]

The complex line \(\ker a\subset\mathbf C^2\) is consequently invariant under every element of \(G\). This is impossible: the two matrices in (7) have different unique invariant lines and hence no common invariant line. Thus \(\rho(\Lambda_0)\) is trivial.

It follows that \(\rho\) factors through the finite group \(\Lambda/\Lambda_0\), and an element of its image with derivative one is the identity. This proves the lemma. In particular, no convergence theorem for formal logarithms or classification of centralizers is needed.

## Trivial normal line

**Corollary.** In the geometric setting above, assume finite-index monodromy and

\[
g^*N_{\mathcal F}|_F\simeq\mathcal O_F.
\tag{12}
\]

Then \(\rho\) is trivial.

The lemma gives finite linear holonomy. Let \(F'\to F\) be the connected finite étale cover corresponding to the kernel of that character. The pulled-back Bott connection has a nowhere vanishing global horizontal section. The pulled-back underlying holomorphic line is trivial by (12), so in a fixed holomorphic frame that section is a nowhere vanishing holomorphic function on the compact connected curve \(F'\). It is constant. The pulled-back connection form is therefore zero, and the original connection form is zero as well. Thus the linear holonomy on \(F\) is trivial. The derivative is faithful on \(\rho(\Lambda)\), so full holonomy is trivial.

This also explains why merely knowing that the linear character is finite is insufficient without (12): a nontrivial torsion line bundle can carry a finite flat character.

## Application to the rational strong surface

Take the rational normalization resolution \(T\) and genus-one pencil \(f:T\to\mathbf P^1\) in [the genus-one pencil note](kupka-genus-one-pencil.md). Delete from the base all values whose fibers meet the conductor, the resolution-exceptional locus, or the foliation cofactor divisor, and all values of singular or multiple fibers. The resulting map

\[
f:T_U\longrightarrow U
\tag{13}
\]

is a smooth proper algebraic genus-one family. The original normalization map is an immersion on \(T_U\), and the foliation is regular there. The previous adjunction calculation gives

\[
g^*N_{\mathcal F}|_F\simeq\mathcal O_F
\tag{14}
\]

for each fiber of (13).

If the pencil is nonisotrivial, the corollary proves

\[
\boxed{\text{Full codimension-one foliation holonomy along every fiber of }T_U
\text{ is trivial}.}
\tag{15}
\]

The proof is unaffected by removing finitely many extra fibers to obtain (13). In particular, it does not require a bound on the number of cofactor or conductor fibers.

The isotrivial case is a separate branch. Its monodromy is finite and can preserve a complex line, so the contradiction in (11) is unavailable. No conclusion about that branch follows from this argument.

## Curve deformation remains distinct

Even a genuine global first integral and a Calabi–Yau volume do not alone split the normal sequence of a compact elliptic curve. Here is an algebraic example.

Let \(E\) be an elliptic curve and let

\[
0\longrightarrow\mathcal O_E
\longrightarrow V
\longrightarrow\mathcal O_E
\longrightarrow0
\tag{16}
\]

be a nontrivial rank-two vector-bundle extension. Set

\[
X=\operatorname{Tot}(V).
\tag{17}
\]

Since \(K_E\simeq\mathcal O_E\) and \(\det V\simeq\mathcal O_E\), this is a smooth quasi-projective threefold with \(K_X\simeq\mathcal O_X\). The quotient in (16) defines a regular function \(y:X\to\mathbf A^1\). The foliation \(dy=0\) is regular and has trivial holonomy everywhere.

The zero fiber is

\[
A=y^{-1}(0)\simeq E\times\mathbf A^1_x.
\tag{18}
\]

Every curve \(F_a=E\times\{a\}\subset A\) has normal sequence isomorphic to (16):

\[
0\longrightarrow\mathcal O_{F_a}
\longrightarrow N_{F_a/X}\simeq V
\longrightarrow\mathcal O_{F_a}
\longrightarrow0.
\tag{19}
\]

Indeed, \(F_a\) is a section of the vector-bundle projection, and translation by the global subbundle section identifies its neighborhood with that of the zero section. Thus \(h^0(F_a,N_{F_a/X})=1\), with the existing family inside \(A\) supplying the sole first-order deformation direction.

In local coordinates this is the gluing

\[
(z,x,y)\longmapsto(z+\lambda,x+t_\lambda y,y),
\tag{20}
\]

for a nonzero extension cocycle \([t]\in H^1(E,\mathcal O_E)\). The form \(dz\wedge dx\wedge dy\) descends, while the normal extension is precisely \([t]\). Formula (20) makes both the trivial holonomy and the nonsplit curve normal sequence explicit.

This example is isotrivial, has no Kupka curve, and its invariant surface is not a compact rational surface. It shows why (15) needs an additional input before concluding curve deformation. For an ordinary strong Kupka fiber \((r=1)\), [the parabolic-period argument](kupka-parabolic-period.md) now provides that input and proves actual transverse elliptic deformation, excluding the combined nonisotrivial configuration under \(n(N_{\mathcal F})=3\). The standalone monodromy theorem does not establish an Euler sign, a defect comparison, or the requested Hodge bound; multiple distinguished fibers and the isotrivial branch remain outside that combined conclusion.
