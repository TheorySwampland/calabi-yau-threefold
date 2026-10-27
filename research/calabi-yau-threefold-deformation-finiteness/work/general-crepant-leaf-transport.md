# Logarithmic transport across a plane leaf

Date: 2026-10-27. Status: new deductions for an actual exceptional tree, subject to independent mathematical review. The argument proves logarithmic extension on the whole tree, excludes conic plane leaves, and transports the resulting connection through a line-leaf contraction. It does not assume birational ascent of cotangent MCM, a tilting object, or positivity of an orbifold Chern coefficient.

## Result

Let \((X,x)\) be an isolated locally algebraic Gorenstein canonical complex threefold germ, and let

\[
f:Y\longrightarrow X,
\qquad E=f^{-1}(x)_{\mathrm{red}}
\tag{LT1}
\]

be a smooth projective crepant resolution. Assume that \(\Omega_X^{[1]}\) is MCM, that \(E\) is a simple normal crossing divisor with no triple points, and that

\[
T_U\text{ has an algebraic connection},
\qquad U=Y\setminus E.
\tag{LT2}
\]

Then the following statements hold.

* Every connection in (LT2) extends uniquely to a logarithmic connection on
  \[
  F=T_Y(-\log E).
  \tag{LT3}
  \]
* Every nonroot plane leaf meets its neighbor in a line. A smooth conic attaching curve is impossible.
* Contracting such a line leaf to its scalar \(\mu_3\) point transports the connection to the logarithmic tangent bundle of the canonical smooth stack of the intermediate source. The remaining boundary is smooth on the quotient chart at the new point.

The [connection-defect construction](general-schur-defect-connection.md#local-connection) supplies (LT2) from \(d_{2,1}=0\). Consequently a conic plane leaf, under the other hypotheses of (LT1), forces

\[
\boxed{d_{2,1}>0.}
\tag{LT4}
\]

In particular the all-Schur-MCM hypothesis excludes the conic branch. Only the first cotangent MCM condition and this one connection input are used.

## Geometric input

The [exceptional-tree theorem](general-cotangent-exceptional-rigidity.md#exceptional-tree) supplies the following facts from cotangent MCM. Every component \(S\) of \(E\) is a rational surface. Every double curve is a smooth rational curve. The dual graph is a rooted tree, oriented from the positive self-intersection side of each edge to its negative side. Distinct boundary curves on \(S\) are disjoint.

Write

\[
B_S=(E-S)|_S,
\qquad Q_S=T_S(-\log B_S).
\tag{LT5}
\]

A nonroot component has exactly one positive boundary curve \(C\), its outgoing edge. Its other boundary curves are negative. The root has only negative boundary curves. If these negative curves are \(C_1,\ldots,C_m\), then

\[
C_j^2=-n_j,\quad n_j\geq3,
\qquad m=\rho(S)-1.
\tag{LT6}
\]

There is also an actual effective exceptional divisor \(Z=\sum_S z_SS\), with every \(z_S>0\), such that \(-Z\) is \(f\)-ample. At the root this says that

\[
z_SK_S+\sum_{j=1}^m z_jC_j
\quad\text{is antiample on }S.
\tag{LT7}
\]

These are inputs from the existing tree theorem; no further surface classification is needed below.

## Positive minimum slope

We prove that, for every component \(S\), there is an ample rational polarization \(H_S\) such that

\[
\boxed{\mu_{\min,H_S}(Q_S)>0.}
\tag{LT8}
\]

We will use one elementary slope observation. Suppose a covering family \(v_t:\mathbf P^1\to S\), of fixed numerical class \(\beta\), has \(v_t^*Q_S\) ample for general \(t\). For every torsion-free quotient \(Q_S\twoheadrightarrow V\), a general member avoids the finite nonfree locus of \(V\), so \(v_t^*V\) is an ample quotient. Its splitting on \(\mathbf P^1\) gives

\[
\frac{c_1(V)\cdot\beta}{\operatorname{rk}V}\geq1.
\tag{LT9}
\]

The movable class \(\beta\) is nef. Fix any ample divisor \(H\), and put \(c=\mu_{\min,H}(Q_S)\). For sufficiently small positive rational \(\epsilon\), the ample class \(H_S=\beta+\epsilon H\) satisfies

\[
\mu_{H_S}(V)\geq1+\epsilon c>0
\tag{LT10}
\]

for every torsion-free quotient. This proves (LT8). This argument avoids assuming continuity of a Harder–Narasimhan filtration at a nef boundary class.

### Nonroot component

Let \(C\) be the outgoing boundary curve and put \(a=C^2>0\). The other boundary curves are disjoint from \(C\). The logarithmic tangent restriction therefore has the exact sequence

\[
0\longrightarrow\mathcal O_C
\longrightarrow Q_S|_C
\longrightarrow T_C\longrightarrow0.
\tag{LT11}
\]

Its class, up to sign, is \(c_1(N_{C/S})\). Since \(C\simeq\mathbf P^1\), \(T_C=\mathcal O(2)\), and \(\deg N_{C/S}=a\ne0\), the sequence is the nonzero extension and hence

\[
Q_S|_C\simeq\mathcal O_{\mathbf P^1}(1)^{\oplus2}.
\tag{LT12}
\]

The curve moves in a covering family. Indeed, \(H^1(S,\mathcal O_S)=0\), so

\[
0\to\mathcal O_S\to\mathcal O_S(C)\to\mathcal O_C(a)\to0
\tag{LT13}
\]

makes restriction on global sections surjective. Thus \(|C|\) is basepoint-free. Because \(C^2>0\), its general member is a smooth irreducible rational curve and the family covers \(S\). Ampleness of the restriction of a vector bundle is open in a proper family of curves. By (LT12), a nonempty open set of these members has ample \(Q_S\)-restriction. Applying (LT9)–(LT10) proves (LT8) for a nonroot component.

### Root component

Here \(B_S=\sum_jC_j\) consists entirely of the curves in (LT6). Choose an ample divisor \(H\) and set

\[
P=H+\sum_j\frac{H\cdot C_j}{n_j}C_j,
\qquad
\Delta=\sum_j\left(1-\frac2{n_j}\right)C_j.
\tag{LT14}
\]

The divisor \(P\) is nef and big, is orthogonal to every \(C_j\), and has positive degree on every other irreducible curve. The disjoint negative classes span a codimension-one subspace. Adjunction gives \((K_S+\Delta)\cdot C_j=0\), so

\[
K_S+\Delta\equiv\lambda P.
\tag{LT15}
\]

Equation (LT7), intersected with \(P\), gives \(K_S\cdot P<0\). Thus \(\lambda<0\). The pair \((S,\Delta)\) is klt, and \(-(K_S+\Delta)\) is nef and big. The base-point-free theorem, applied to a Cartier multiple of this divisor, contracts exactly the \(C_j\):

\[
\pi:S\longrightarrow S_0,
\qquad
K_S+\Delta=\pi^*K_{S_0}.
\tag{LT16}
\]

For the base-point-free input see [Fujino, Theorem 2.1](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re07.pdf#page=5). The pullback identity follows by pushing the defining semiample divisor to the normal target: \(\Delta\) is exceptional, so a multiple of \(K_{S_0}\) is Cartier. The discrepancies in (LT16) are greater than \(-1\); hence \(S_0\) is klt and \(-K_{S_0}\) is ample. Its Picard number is one.

Each contracted fiber is a single curve of square at most \(-3\), so its image is singular. Consequently \(S\setminus B_S\simeq(S_0)_{\mathrm{reg}}\). [Xu, Theorem 1.4](https://arxiv.org/pdf/0810.2597#page=2) makes this smooth locus strongly rationally connected. A covering family of very free rational curves in it pulls back to curves disjoint from \(B_S\), with ample pullback of \(Q_S\). Equations (LT9)–(LT10) prove (LT8) at the root as well. When the tree has a single vertex, the same argument has empty \(\Delta\) and no contraction.

## Logarithmic extension on the tree

Put \(A_S=F|_S\). Crepancy and logarithmic adjunction give

\[
0\longrightarrow\mathcal O_S\longrightarrow A_S
\longrightarrow Q_S\longrightarrow0,
\qquad
\det A_S=\mathcal O_S(-K_S-B_S).
\tag{LT17}
\]

Fix the polarization from (LT8), and write \(d_S=c_1(Q_S)\cdot H_S\). Its two Harder–Narasimhan slopes are positive. Hence

\[
d_S>0,
\quad \mu_{\min}(A_S)\geq0,
\quad \mu_{\max}(A_S)\leq\mu_{\max}(Q_S)<d_S.
\tag{LT18}
\]

For the connection-coefficient bundle

\[
G=\Omega_Y^1(\log E)\otimes\operatorname{End}(F),
\tag{LT19}
\]

we have \(G|_S=A_S^*\otimes\operatorname{End}(A_S)\) and \(E|_S=K_S+B_S\). The characteristic-zero slope rule for tensor products therefore gives, for every \(k\geq1\),

\[
\begin{aligned}
\mu_{\max}\bigl(G|_S\otimes\mathcal O_S(kE)\bigr)
&=\mu_{\max}(A_S)-2\mu_{\min}(A_S)-kd_S\\
&<(1-k)d_S\leq0.
\end{aligned}
\tag{LT20}
\]

Thus these bundles have no global sections. A section on the reduced divisor \(E\) injects into the direct sum of its restrictions to the components. The successive polar quotients

\[
G(kE)/G((k-1)E)
\simeq G|_E\otimes\mathcal O_E(kE)
\tag{LT21}
\]

also have no global sections. Their filtration gives

\[
H^0\bigl(Y,G(*E)/G\bigr)=0.
\tag{LT22}
\]

The logarithmic Atiyah obstruction of \(F\) lies in \(H^1(Y,G)\). Equation (LT22) makes its restriction map to \(H^1(U,G|_U)\) injective. The given connection kills the restricted obstruction, so a logarithmic extension exists. The same vanishing says that the difference between the given connection and any extension extends regularly and uniquely. This proves the first assertion of the result.

This is exactly the algebraic pole-filtration mechanism of the [SNC criterion](general-crepant-exceptional-boundary.md#pole-control-along-a-crossing-boundary), now with its slope premise proved for every component of the exceptional tree. It does not treat an arbitrary holomorphic connection with possible essential singularities as a meromorphic connection.

## Conic leaf obstruction

Suppose a plane leaf \(D\simeq\mathbf P^2\) meets its neighbor in a smooth conic \(C\). Put \(Q=T_D(-\log C)\). The residue sequence gives

\[
H^1(D,\Omega_D^1(\log C))=0:
\tag{LT23}
\]

indeed, \(H^0(C,\mathcal O_C)\to H^1(D,\Omega_D^1)\) sends \(1\) to \(2c_1(\mathcal O_D(1))\) and is an isomorphism. Therefore (LT17) splits on \(D\):

\[
A_D\simeq\mathcal O_D\oplus Q,
\qquad Q\simeq T_{\mathbf P^2}(-1).
\tag{LT24}
\]

For the second identification, choose a nondegenerate quadratic equation \(q\) for \(C\). Its three infinitesimal rotations give a map \(\mathcal O^3\to Q\) with the Euler line \(\mathcal O(-1)\) in its kernel. The induced map from \(T_{\mathbf P^2}(-1)\) is generically an isomorphism. Both determinants are \(\mathcal O(1)\), so its determinant is a nonzero constant and it is an isomorphism everywhere.

Restrict the logarithmic connection on \(F\) to \(D\). It takes values in \(A_D^*\). A splitting of (LT24) gives a projection \(A_D^*\to\Omega_D^1(\log C)\), hence a logarithmic connection on \(A_D\). Projection to its direct summand \(Q\) gives a logarithmic connection

\[
\nabla_Q:Q\longrightarrow Q\otimes\Omega_D^1(\log C).
\tag{LT25}
\]

It must be flat. Its curvature lies in

\[
H^0\bigl(D,\operatorname{End}(Q)\otimes\Omega_D^2(\log C)\bigr)
=H^0\bigl(\mathbf P^2,\operatorname{End}(T_{\mathbf P^2}(-1))(-1)\bigr)=0.
\tag{LT26}
\]

The last vanishing follows directly from the Euler sequence: tensoring \(0\to\mathcal O(-1)\to\mathcal O^3\to Q\to0\) with \(Q^*(-1)=\Omega^1_{\mathbf P^2}\) reduces it to \(H^0(\Omega^1_{\mathbf P^2})=H^1(\Omega^1_{\mathbf P^2}(-1))=0\).

On \(C\simeq\mathbf P^1\), the pulled-back Euler sequence gives

\[
Q|_C\simeq\mathcal O_{\mathbf P^1}(1)^{\oplus2},
\qquad N_{C/D}\simeq\mathcal O_{\mathbf P^1}(4).
\tag{LT27}
\]

For example, the dual Euler map on the conic is \(\mathcal O^3\xrightarrow{(s^2,st,t^2)}\mathcal O(2)\), whose kernel is \(\mathcal O(-1)^2\).

Let \(R\) be the residue of (LT25) along \(C\), with convention \(\nabla=d+\Gamma\). Restricting the logarithmic cotangent sequence to \(C\) gives the usual Atiyah identity

\[
a(Q|_C)=-c_1(N_{C/D})\otimes R.
\tag{LT28}
\]

This can also be read directly from \(d\log u_i=d\log u_j+d\log g_{ij}\) for transition equations \(u_i=g_{ij}u_j\) of \(C\). Since \(\operatorname{End}(Q|_C)\simeq\mathcal O_C^4\), the residue is a constant matrix in the splitting (LT27). If \(\eta=c_1(\mathcal O_{\mathbf P^1}(1))\), equation (LT28) becomes

\[
\eta I_2=-4\eta R,
\qquad R=-\frac14I_2.
\tag{LT29}
\]

The flat logarithmic connection therefore has local monodromy eigenvalues \(i,i\) around \(C\), using \(\exp(-2\pi iR)\). The residue–monodromy relation is the standard regular-singular calculation; see [Deligne, Chapter II](https://publications.ias.edu/sites/default/files/Number9.pdf). Reversing a residue convention changes \(i\) to \(-i\), with the same contradiction below.

On the other hand,

\[
\pi_1(\mathbf P^2\setminus C)\simeq\mathbf Z/2.
\tag{LT30}
\]

An explicit simply connected double cover is \(\{z_1^2+z_2^2+z_3^2=1\}\to\mathbf P^2\setminus C\), with deck transformation \(z\mapsto-z\). Writing \(z=a+ib\) identifies that affine quadric with the real tangent bundle of \(S^2\): \(a\cdot b=0\) and \(|a|^2=1+|b|^2\). Thus the cover retracts onto \(S^2\). Every monodromy matrix of a flat bundle on the complement has square one, contradicting (LT29). This excludes the conic leaf.

## Transport through a line leaf

The [actual relative leaf contraction](general-cotangent-exceptional-rigidity.md#relative-leaf-contraction) now has the form

\[
Y\xrightarrow{h}Z\longrightarrow X,
\tag{LT31}
\]

where \(h\) contracts a plane leaf meeting its neighbor in a line, and its image \(p\in Z\) is the scalar \(\mu_3\) quotient. Let \(\mathcal Z\) be the canonical smooth stack, and let \(\mathcal E\) be the reduced remaining boundary. Near \(p\), its smooth cover is the pair

\[
(\mathbf C^3,\{z_1=0\}),
\tag{LT32}
\]

with the scalar \(\mu_3\)-action. In particular \((\mathcal Z,\mathcal E)\) is logarithmically smooth there.

Away from \(p\), the isomorphism induced by \(h\) transports the logarithmic connection on \(F\) to the logarithmic tangent bundle of \((\mathcal Z,\mathcal E)\). Pull it back to the punctured quotient chart in (LT32). The logarithmic tangent bundle and

\[
\Omega_{\mathbf C^3}^1(\log\{z_1=0\})
\otimes\operatorname{End}\bigl(T_{\mathbf C^3}(-\log\{z_1=0\})\bigr)
\tag{LT33}
\]

are locally free on the full chart. Subtract a trivial logarithmic connection in a local logarithmic frame. Hartogs extension across the missing origin extends the coefficient tensor uniquely. Uniqueness makes the extension \(\mu_3\)-equivariant, so it descends to a logarithmic connection on \(T_{\mathcal Z}(-\log\mathcal E)\).

This is actual connection transport. It does not identify the cotangent tensor categories on \(X\), \(Y\), and \(Z\), and it uses no MCM ascent statement. The extension is compatible with the given connection on \(U\), and preserves tensor identities that hold there by extension from the dense open set.

## Pole order and remaining induction

There is a useful estimate before the full-tree vanishing is imposed. For a plane leaf with an attaching curve of degree \(d=1\) or \(2\), one has

\[
A_D\simeq
\begin{cases}
\mathcal O\oplus\mathcal O(1)^2,&d=1,\\
\mathcal O\oplus T_{\mathbf P^2}(-1),&d=2.
\end{cases}
\tag{LT34}
\]

If a meromorphic logarithmic connection coefficient has positive pole order \(k\) on \(D\) and pole order at most \(n\) on its unique neighbor, its leading coefficient is a nonzero section of

\[
A_D^*\otimes\operatorname{End}(A_D)
\otimes\mathcal O_{\mathbf P^2}(-3k+dn).
\tag{LT35}
\]

The maximal slopes of the untwisted coefficient bundle are \(1\) and \(1/2\), respectively. Therefore

\[
n\geq3k-1\quad(d=1),
\qquad
n\geq\left\lceil\frac{3k}{2}\right\rceil\quad(d=2).
\tag{LT36}
\]

In either case the neighbor has strictly larger pole order. A maximal positive pole cannot sit on a plane leaf. The proof above strengthens this local observation to the disappearance of every positive pole by controlling the root as well.

After a line-leaf contraction, new boundary components may be smooth stack surfaces with quotient points rather than smooth ordinary surfaces. The ordinary-surface slope and residue proof above is not automatically an induction theorem for those new leaves. What has been preserved is a concrete logarithmically smooth stack pair and its actual logarithmic tangent connection. Extending the surface argument to that stack setting, or proving a root uniformization theorem, remains the next step. Configurations with triple points are also outside the present tree theorem.
