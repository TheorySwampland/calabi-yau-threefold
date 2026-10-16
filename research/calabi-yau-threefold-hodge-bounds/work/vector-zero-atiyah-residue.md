# A vector zero scheme carries divisor classes

Batch-forty-two advance: [zero-Lelong canonicity](zero-lelong-foliation-canonicity.md) makes every occupied endpoint foliation canonical. An ample Atiyah lift forces each vector to vanish along every preserved elliptic curve, excluding two independent vectors even in different actual Weil degrees. The total vector dimension is at most one; the full nilpotent residue below remains unresolved.

Date: 2026-10-16. Status: new exploration deduction, pending separate independent review. The main argument excludes every regular occupied vector field and records the cohomological obstruction on its full zero scheme. The final pencil consequence concerns two vectors in the same actual Weil degree; numerical proportionality alone is not substituted for that hypothesis.

## Result

Keep the accepted canonical endpoint and [occupied boundary structure](boundary-weil-form-structure.md). If an occupied null Weil-twisted vector field exists, the endpoint has quotient singularities everywhere. Write

$$
\pi:\mathcal Y\longrightarrow Y
$$

for its smooth canonical stack. Its canonical bundle is trivial. For an occupied integral Weil degree $B$, let

$$
\mathcal L=\mathcal O_{\mathcal Y}(B),\qquad
0\ne v\in H^0(\mathcal Y,T_{\mathcal Y}\otimes\mathcal L).
$$

Let $\mathcal Z_v$ be the actual coefficient zero scheme of $v$ on $\mathcal Y$. Thus contraction has image $\mathcal I_{\mathcal Z_v}\otimes\mathcal L$. Its coarse reduced support is already known to be a disjoint union of $D$-null elliptic curves, possibly empty before the new argument.

There is a natural linear map on Cartier divisor classes

$$
\Phi_v:N^1(Y)_{\mathbf C}
\longrightarrow
H^0(\mathcal Z_v,\mathcal L|_{\mathcal Z_v})
\tag{1}
$$

with the following properties.

* Every pair of classes in $\ker\Phi_v$ has zero intersection product in $N_1(Y)_{\mathbf C}$.
* For every ample Cartier divisor $H$, $\Phi_v(H)\ne0$.
* Writing $\rho=\rho(Y)$,

$$
\boxed{
\dim_{\mathbf C}\ker\Phi_v\le\left\lfloor\frac\rho2\right\rfloor,
\qquad
h^0(\mathcal Z_v,\mathcal L|_{\mathcal Z_v})
\ge\left\lceil\frac\rho2\right\rceil.
}
\tag{2}
$$

The kernel on the real divisor space has real dimension at most one. The complex kernel need not be defined over $\mathbf R$, so it is not assigned that stronger bound.

In particular,

$$
\boxed{\mathcal Z_v\ne\varnothing
\quad\text{for every occupied vector field}.}
\tag{3}
$$

This excludes the regular sole-vector branch. Every occupied vector has an elliptic zero curve, and its twist has the already established torsion restriction on each formal uniformizing zero curve. The assertion concerns the full stack coefficient scheme; the right side of (1) is not replaced by sections on its reduction.

If two independent vectors occupy the same actual Weil degree, they moreover vanish together along an elliptic curve. The resulting rank-two foliation is noncanonical along that curve on a smooth uniformizing chart. The conormal of the curve has torsion Jordan–Hölder factors.

## Scalar input and the determinant of the kernel

The [actual-Weil scalar theorem](weil-boundary-acyclicity-and-collar-obstruction.md) gives, by exact coarse pushforward,

$$
H^i(\mathcal Y,\mathcal L)=
H^i(\mathcal Y,\mathcal L^{-1})=0
\qquad(0\le i\le3).
\tag{4}
$$

Only $H^0(\mathcal L)=H^1(\mathcal L)=H^2(\mathcal L^{-1})=0$ will be used. No vanishing for a differential twist is needed here.

Let $\mathcal K_v$ be the kernel of contraction. There is an exact sequence

$$
0\longrightarrow\mathcal K_v
\longrightarrow\Omega^1_{\mathcal Y}
\xrightarrow{\iota_v}\mathcal I_{\mathcal Z_v}\otimes\mathcal L
\longrightarrow0.
\tag{5}
$$

The sheaf $\mathcal K_v$ is reflexive of rank two. The zero scheme has codimension at least two, so taking determinants in (5) gives

$$
\det\mathcal K_v\simeq\mathcal L^{-1}.
\tag{6}
$$

The exterior-square map factors as

$$
\bigwedge^2\mathcal K_v
\longrightarrow\det\mathcal K_v=\mathcal L^{-1}
\longrightarrow\Omega^2_{\mathcal Y}.
\tag{7}
$$

The second arrow is the two-form obtained from $v$ using the volume form. These identities hold first off the zero scheme and then extend by reflexivity. Local freeness of $\mathcal K_v$ at the zero scheme is not assumed.

## Construction of the divisor map

The sequence

$$
0\longrightarrow\mathcal I_{\mathcal Z_v}\otimes\mathcal L
\longrightarrow\mathcal L
\longrightarrow\mathcal L|_{\mathcal Z_v}
\longrightarrow0
\tag{8}
$$

and (4) give a canonical connecting isomorphism

$$
\partial:
H^0(\mathcal Z_v,\mathcal L|_{\mathcal Z_v})
\xrightarrow{\ \simeq\ }
H^1(\mathcal Y,\mathcal I_{\mathcal Z_v}\otimes\mathcal L).
\tag{9}
$$

For a Cartier divisor $A$ on $Y$, take its Atiyah class $c_1(\pi^*A)$ in $H^1(\mathcal Y,\Omega^1_{\mathcal Y})$, apply contraction in (5), and then $\partial^{-1}$. Define

$$
\Phi_v(A)
=\partial^{-1}\bigl((\iota_v)_*c_1(\pi^*A)\bigr).
\tag{10}
$$

The accepted Picard injection makes numerical equivalence injective on $\operatorname{Pic}(Y)\otimes\mathbf Q$. Its Chern classes identify $N^1(Y)_{\mathbf C}$ with their span in $H^1(\Omega^1_{\mathcal Y})$, giving (1). Equivalently, injectivity of this span follows by restricting a vanishing Atiyah class to complete-intersection curves and applying the ample Hodge index theorem.

There is a useful local interpretation. Write a line bundle for $A$ with transition functions $g_{ij}$. Its contracted Atiyah cocycle is represented by $v(\log g_{ij})$, with the appropriate local frame of $\mathcal L$. Because $H^1(\mathcal L)=0$, these expressions are differences of local holomorphic sections of $\mathcal L$. Their restrictions to the zero scheme glue. The choice is unique because $H^0(\mathcal L)=0$, and the resulting section is (10), up to the convention for the connecting homomorphism. These are coefficients on the actual zero scheme, including any nilpotent structure.

## The kernel has zero pairwise product

Let $A,C\in\ker\Phi_v$. Exactness of the cohomology sequence of (5) gives classes

$$
\widetilde a,\widetilde c\in H^1(\mathcal Y,\mathcal K_v)
$$

mapping to $c_1(\pi^*A)$ and $c_1(\pi^*C)$. Their cup product followed by exterior multiplication factors, by (7), through

$$
H^2(\mathcal Y,\det\mathcal K_v)
=H^2(\mathcal Y,\mathcal L^{-1})=0.
$$

Therefore

$$
c_1(\pi^*A)c_1(\pi^*C)=0
\quad\text{in }H^2(\mathcal Y,\Omega^2_{\mathcal Y}).
\tag{11}
$$

Pairing with any Cartier divisor gives

$$
AC=0\quad\text{in }N_1(Y)_{\mathbf C}.
\tag{12}
$$

If $H$ is ample and $\Phi_v(H)=0$, take $A=C=H$ in (11) and pair with $H$. This gives $H^3=0$, a contradiction. It follows at once that (1) has nonzero target and that the vector cannot be regular.

For the dimension estimate, fix an ample $H$. The form

$$
q_H(A,C)=HAC
$$

is nondegenerate on $N^1(Y)_{\mathbf R}$ with signature $(1,\rho-1)$. By (12), the complex kernel is totally isotropic for its complexification. It is contained in its orthogonal complement, so

$$
2\dim_{\mathbf C}\ker\Phi_v\le\rho.
$$

This proves (2). On the real divisor space the Lorentz signature instead bounds a totally isotropic subspace by dimension one.

The regular-vector contradiction can be read directly from (5): if $\mathcal Z_v$ were empty, $H^1(\mathcal L)=0$ would make every divisor class lift to $H^1(\mathcal K_v)$, while $H^2(\det\mathcal K_v)=0$ would kill every pairwise divisor product. This uses ample divisor classes, rather than only the square of the occupied boundary twist, which is already zero.

## A pencil has a common zero curve

Suppose

$$
v,w\in H^0(\mathcal Y,T_{\mathcal Y}\otimes\mathcal L)
\tag{13}
$$

are independent. The same actual line bundle in (13) is essential. By the accepted finite-section theorem they are generically independent, and

$$
\alpha=\iota_w\iota_v\Omega
\in H^0(\mathcal Y,\Omega^1_{\mathcal Y}\otimes\mathcal L^2)
\tag{14}
$$

is the unique occupied one-form up to scale. Its reduced zero support is a finite disjoint union of elliptic curves.

Every nonzero member $sv+tw$ of the pencil has a nonempty elliptic zero curve by (3). Its zeros lie in the zero set of (14). For a fixed reduced component $C$ of that set, the parameter values $[s:t]\in\mathbf P^1$ for which $(sv+tw)|_C=0$ form either all of $\mathbf P^1$, a single point, or the empty set. Finitely many singletons cannot cover the pencil. Hence one component satisfies

$$
\boxed{v|_C=w|_C=0.}
\tag{15}
$$

This statement can be checked on each finite formal uniformizing curve; vanishing descends and ascends along that cover.

On a smooth uniformizing chart, let $I_C$ be the ideal of the central elliptic curve. Equation (15) puts the coefficients of both vector fields in $I_C$, so the coefficients of (14) lie in $I_C^2$. Blowing up the smooth curve has ambient discrepancy one, while the pulled-back defining one-form vanishes to order at least two on the exceptional divisor. Saturating the pulled-back foliation therefore gives discrepancy at most

$$
1-2=-1.
\tag{16}
$$

Thus the associated codimension-one foliation is noncanonical on this smooth uniformizing chart. The result excludes a canonical rank-two foliation generated by a same-degree vector pencil; it does not identify two merely proportional Weil twists.

## The common curve has torsion conormal factors

There is a further formal constraint on a common zero curve as in (15), valid even if the two independent vectors have different degrees on the occupied ray.

Let $C'$ be its accepted finite étale formal uniformization. Its conormal bundle $V$ is semistable of degree zero with trivial determinant. The twists of both vectors restrict to torsion on $C'$ by the occupied boundary theorem. Suppose, for contradiction, that

$$
V=P\oplus P^{-1}
\quad\text{with }P\in\operatorname{Pic}^0(C')\text{ nontorsion}.
\tag{17}
$$

The [formal weight normalization](elliptic-zero-twist-torsion.md#formal-weight-normalization) uses weights $0,1,-1$ on coordinates $t,x,y$. Since each vector vanishes along $C'$ and has no divisorial zero, that theorem makes its restricted twist trivial. Its formal homogeneous weight is consequently zero. One can normalize the finitely many line-bundle frames simultaneously using the same vanishing of the nonzero-weight first cohomology groups.

A weight-zero vector field vanishing along $C'$ has the form

$$
xy\,f(t,xy)\,\partial_t
+x\,g(t,xy)\,\partial_x
+y\,h(t,xy)\,\partial_y.
\tag{18}
$$

Every coefficient of the wedge of two fields of the form (18) is divisible by $xy$. Their wedge would therefore have a formal divisorial zero. Faithful flatness of completion contradicts the accepted absence of divisorial zeros of the nonzero one-form (14).

Thus (17) is impossible. The degree-zero elliptic classification leaves only torsion Jordan–Hölder factors. After a further finite étale cover, the conormal is

$$
\boxed{V\simeq\mathcal O_{C'}^{\oplus2}\quad\text{or}\quad V\simeq F_2,}
\tag{19}
$$

where $F_2$ is the nontrivial extension of $\mathcal O_{C'}$ by itself.

## A local model retains the nilpotent obstruction

The new conclusion does not make a common zero curve impossible. On a neighbourhood of the zero section in $E\times\mathbf C^2$, with $E$ elliptic and volume form $dt\wedge dx\wedge dy$, consider

$$
v=x\partial_x+y\partial_y,
\qquad
w=x^2\partial_t+y^3\partial_x.
\tag{20}
$$

Both fields vanish along $E\times\{0\}$ and have no divisorial zero. Their wedge gives

$$
\alpha=-y^4dt+x^2y\,dx-x^3dy,
\qquad
I_\alpha=(y^4,x^2y,x^3).
\tag{21}
$$

The transverse quotient has length nine, with basis $1,y,y^2,y^3,x,xy,xy^2,xy^3,x^2$. It is supported on the reduced elliptic curve and has no divisorial component. The normal bundle is trivial, as allowed by (19).

The weighted bracket identity for equal twist exponents is satisfied:

$$
[v,w]=2w,\qquad\operatorname{div}v=2,\qquad
\operatorname{div}w=0,
\qquad
[v,w]-(\operatorname{div}v)w+(\operatorname{div}w)v=0.
$$

Moreover,

$$
d\alpha=4y^3dt\wedge dy-4x^2dx\wedge dy,
\qquad\alpha\wedge d\alpha=0.
\tag{22}
$$

The derivative vanishes on the reduced curve, but it is not holomorphically divisible by $\alpha$. Indeed, if $d\alpha=\alpha\wedge(A\,dt+B\,dx+C\,dy)$, comparison of the $dx\wedge dy$ coefficient gives

$$
x^2yC+x^3B=-4x^2,
\quad\text{hence}\quad yC+xB=-4,
$$

which is impossible at the origin. Thus the full persistent-singularity class remains nonzero despite its reduced vanishing. This is a local neighbourhood model, not a compact projective canonical endpoint or a counterexample to the scalar theorem.

## Remaining issue

Every occupied vector now has a genuine elliptic zero scheme carrying the map (1). A same-degree vector pencil forces a common zero curve with torsion conormal factors and a noncanonical induced rank-two foliation. What remains is to exclude these scheme-theoretic residues globally, or to prove that the necessary occupied form exists on a form-free endpoint. Neither conclusion follows from vanishing on the reduced elliptic support.
