# Quotient detection from a good exceptional tree

Date: 2026-10-27. Status: a proposed theorem with a complete geometric reduction and local uniformization argument, pending independent mathematical review. The theorem uses an actual algebraic tangent connection and a specified good crepant resolution. It does not replace either hypothesis by formal tensor symmetry or assume that cotangent MCM ascends through a birational contraction.

The [leaf theorem](general-crepant-leaf-transport.md#result) supplies logarithmic extension and excludes a conic plane leaf. The [weighted-root theorem](general-crepant-stack-root.md#result) supplies the uniformization of a final stack root. This note connects those results by actual contractions, including the passage through weighted stack leaves and the extension of a finite root cover to the threefold germ.

## Result

Let \((X,x)\) be an isolated locally algebraic Gorenstein canonical complex threefold germ. Suppose that

\[
f:Y\longrightarrow X
\tag{TQ1}
\]

is a smooth projective crepant resolution, and that its entire reduced exceptional fiber

\[
E=f^{-1}(x)_{\mathrm{red}}
\tag{TQ2}
\]

is a simple normal crossing divisor with no triple points. Assume

\[
\Omega_X^{[1]}\text{ is MCM},
\qquad
T_{X\setminus\{x\}}\text{ has an actual algebraic connection}.
\tag{TQ3}
\]

Then

\[
\boxed{(X,x)\simeq(\mathbf C^3/G,0)}
\tag{TQ4}
\]

for a finite group \(G\subset\mathrm{SL}_3(\mathbf C)\) acting freely off the origin.

The [connection-defect construction](general-schur-defect-connection.md#local-connection) supplies the second condition in (TQ3) from \(d_{2,1}=0\). Thus, under the geometric hypotheses (TQ1)–(TQ2), the two conditions

\[
d_{1,0}=d_{2,1}=0
\tag{TQ5}
\]

already force a quotient. In particular the all-Schur-MCM quotient criterion holds for every germ admitting this good exceptional tree.

The existence of the resolution in (TQ1)–(TQ2) is an explicit premise. A resolution obtained by additional blowups to make a boundary SNC need not remain crepant. The argument does not address a crepant exceptional divisor with triple intersections, singular components, or a germ lacking a smooth projective crepant resolution.

## Ordinary component and chain arm

We use the [exceptional-tree theorem](general-cotangent-exceptional-rigidity.md#exceptional-tree). It follows from the first condition in (TQ3) that every component is rational, every double curve is a smooth rational curve, and the dual graph is a tree with a unique root. Each nonroot component \(S\) has a unique positive boundary curve \(C\), directed toward its parent. Its negative boundary curves \(C_1,\ldots,C_m\) are disjoint from \(C\) and from one another, with

\[
C^2=a>0,
\qquad C_j^2\leq-3,
\qquad m=\rho(S)-1.
\tag{TQ6}
\]

The following consequence removes possible branching away from the root.

**Surface lemma.** A nonroot component is either \(\mathbf P^2\), with \(C\) a line or a smooth conic and no child, or a Hirzebruch surface \(\mathbb F_a\), with one child. In the latter case the two boundary curves are its disjoint negative and positive sections.

To prove the lemma, the sequence

\[
0\longrightarrow\mathcal O_S
\longrightarrow\mathcal O_S(C)
\longrightarrow\mathcal O_C(a)
\longrightarrow0
\tag{TQ7}
\]

and \(H^1(S,\mathcal O_S)=0\) show that \(|C|\) is basepoint-free and has \(a+2\) independent sections. The associated map

\[
\phi:S\longrightarrow\mathbf P^{a+1}
\tag{TQ8}
\]

has two-dimensional image, since \(C^2>0\). Its image is nondegenerate, and

\[
a=C^2=\deg(\phi)\deg(\phi(S))
\geq\deg(\phi)\,a.
\tag{TQ9}
\]

Here a nondegenerate surface in \(\mathbf P^{a+1}\) has degree at least its codimension plus one, namely \(a\). Thus \(\phi\) is birational and its image is a surface of minimal degree.

The curves contracted by \(\phi\) are exactly the \(C_j\). Indeed, these disjoint negative classes already span \(C^\perp\). If another irreducible curve \(D\) satisfied \(C\cdot D=0\), write \([D]=\sum_jq_j[C_j]\) numerically. Since \(D\ne C_j\), one has \(D\cdot C_j\geq0\), and therefore \(q_j\leq0\). Intersection with an ample divisor would then give \(H\cdot D\leq0\), a contradiction.

The classification of surfaces of minimal degree says that the image is a smooth rational normal scroll, the Veronese plane, a plane, or a cone over a rational normal curve. One precise reference is [De Concini–Eisenbud–Procesi, Theorem 13.1](https://www.numdam.org/item/AST_1982__91__1_0.pdf#page=55). These images are normal. A birational morphism between smooth surfaces that is not an isomorphism has a contracted \((-1)\)-curve; none of the curves in (TQ6) has that self-intersection. A smooth-scroll image would therefore make \(S\) the scroll itself with no contracted curve, contrary to \(m=\rho(S)-1\). A plane or Veronese-plane image gives \(S\simeq\mathbf P^2\), with \(C\) respectively a line or conic.

The remaining image is the rational normal cone of degree \(a\), whose coarse space is \(\mathbf P(1,1,a)\) and whose minimal resolution is \(\mathbb F_a\). Any further resolution would again contain a contracted \((-1)\)-curve. Thus \(S=\mathbb F_a\), with exactly its negative section contracted. The curve \(C\), disjoint from that section, is a positive section. This proves the surface lemma.

By the [conic-leaf obstruction](general-crepant-leaf-transport.md#conic-leaf-obstruction), the plane at the end of each arm carries a line. The crepant double-curve identity

\[
(C_i^2)_{E_i}+(C_i^2)_{E_{i+1}}=-2
\tag{TQ10}
\]

then fixes the arm, from its outer end toward the root, as

\[
\mathbf P^2\;\text{—}\;\mathbb F_3\;\text{—}\;
\mathbb F_5\;\text{—}\;\cdots.
\tag{TQ11}
\]

Branching can occur only at the root. No classification of the root is used at this stage.

## A weighted leaf contraction

We now prove the induction step that replaces an ordinary plane leaf by its later stack counterparts. For a positive odd integer \(a\), write

\[
\mathcal P_a=\mathbf P(1,1,a),
\qquad
C_a=\{z=0\},
\qquad
K_{\mathcal P_a}=\mathcal O(-a-2).
\tag{TQ12}
\]

The notation \(\mathcal P_a\) denotes the smooth weighted projective stack. Its coarse space has one quotient point of type \(\frac1a(1,1)\) when \(a>1\), and \(C_a\) is a smooth \(\mathbf P^1\) disjoint from that point. Its divisor class is \(\mathcal O(a)\). For \(a=1\), it is an ordinary plane with a line.

Suppose a current intermediate model \(Z\to X\) has only isolated quotient singularities, is projective and crepant, and its canonical smooth stack \(\mathcal Z\) has a leaf \(\mathcal D\) with

\[
(\mathcal D,\mathcal D\cap\mathcal T)
\simeq(\mathcal P_a,C_a),
\qquad
N_{\mathcal D/\mathcal Z}=K_{\mathcal D}.
\tag{TQ13}
\]

Here \(\mathcal T\) is its unique neighboring boundary component; the pair is logarithmically smooth on \(\mathcal Z\). Then \(D\) contracts projectively over \(X\) to a point with analytic pair

\[
\boxed{
\left(\mathbf C^3/\tfrac1{a+2}(1,1,a),
\quad\{z=0\}/\tfrac1{a+2}(1,1,a)\right).
}
\tag{TQ14}
\]

In particular the remaining boundary is a smooth plane on the quotient cover, and the new threefold point is isolated and Gorenstein.

### Projective contraction

Let \(P\) be a relatively ample Cartier divisor on \(Z\). On the coarse leaf, write \(P|_D\equiv pH\), where \(H\) is the class of \(\mathcal O_{\mathcal P_a}(1)\) and \(p>0\). Adjunction gives \(D|_D=K_D\equiv-(a+2)H\). The rational divisor

\[
L=P+\frac{p}{a+2}D
\tag{TQ15}
\]

has degree zero on every curve in \(D\) and positive degree on every contracted curve not contained in \(D\). The latter assertion follows because an effective \(\mathbf Q\)-Cartier divisor has nonnegative intersection with a curve not contained in its support. Thus \(L\) is relatively nef and big. The relative base-point-free theorem for the klt pair \((Z,0)\), with \(K_Z\sim_X0\), supplies a contraction

\[
h:Z\longrightarrow Z'
\tag{TQ16}
\]

that contracts exactly \(D\) to a point and is an isomorphism elsewhere. The same [Fujino theorem](https://www.math.kyoto-u.ac.jp/~fujino/bpf-re07.pdf#page=5) used for the ordinary plane contraction applies here to the quotient source.

### Formal pair and analytic germ

The formal neighborhood of the pair in (TQ13) is unique. The weighted logarithmic Euler sequence gives

\[
T_{\mathcal P_a}(-\log C_a)\simeq\mathcal O(1)^{\oplus2}.
\tag{TQ17}
\]

Indeed its middle term is \(\mathcal O(1)^2\oplus\mathcal O\), and the weighted Euler injection has nonzero constant third component \(a\). The cohomology of the weighted projective stack satisfies

\[
H^1(\mathcal P_a,\mathcal O(t))=0
\quad\text{for every integer }t.
\tag{TQ18}
\]

This follows directly from the graded Čech complex of the polynomial ring in three variables, or its depth three. Put \(N=\mathcal O(-a-2)\). Equations (TQ17)–(TQ18) give, for every \(m\geq1\),

\[
H^1\bigl(T_{\mathcal P_a}(-\log C_a)\otimes N^{-m}\bigr)=0,
\qquad
H^1(N^{1-m})=0.
\tag{TQ19}
\]

These are the two graded pieces of the coordinate-change sheaf

\[
T_{\mathcal Z}(-\log\mathcal T)|_{\mathcal D}\otimes N^{-m}.
\tag{TQ20}
\]

The first piece changes tangential coordinates preserving \(C_a\), and the second changes the normal coordinate. Local formal coordinates exist on smooth stack charts. At each successive order their difference is a Čech cocycle in (TQ20); (TQ19) makes that cocycle a coboundary. Induction therefore identifies the completed pair with the completion of

\[
\bigl(\operatorname{Tot}K_{\mathcal P_a},
\quad\text{the inverse image of }C_a\bigr)
\tag{TQ21}
\]

along its zero section.

Formal functions for the proper contraction now identify the completed local ring at \(h(D)\) with

\[
\prod_{n\geq0}
H^0\bigl(\mathcal P_a,\mathcal O(n(a+2))\bigr)
\simeq
\mathbf C[[x,y,z]]^{\mu_{a+2}},
\tag{TQ22}
\]

where the weights are \((1,1,a)\). Completion along the reduced exceptional divisor and along the maximal ideal give cofinal filtrations. The marked neighbor in (TQ21) gives the invariant ideal of the plane \(z=0\). Thus (TQ22) is an isomorphism of completed pairs.

The formal equivalence is an analytic equivalence of germs. One can apply [Artin's analytic approximation theorem](https://link.springer.com/article/10.1007/BF01389777) to the equations expressing the formal change of ambient coordinates and the membership of the two marked ideals. Approximation preserving the invertible linear term gives a convergent change of coordinates; including the inverse ideal containments preserves the pair. This proves (TQ14), rather than only a formal neighborhood assertion.

Since \(a\) is odd, \(\gcd(a,a+2)=1\), so the group in (TQ14) acts freely away from the origin. Its weight sum is \(a+2\), giving the Gorenstein volume form. The contraction is crepant; equivalently, the local model (TQ21) has normal bundle equal to the canonical bundle of its zero section.

### Connection transport

An actual logarithmic connection on the current logarithmic tangent bundle transports through the isomorphism away from the new point. On the smooth cover of (TQ14), the remaining boundary is \(z=0\). Both its logarithmic tangent bundle and its connection-coefficient bundle are locally free on the whole \(\mathbf C^3\) chart. Subtract a local logarithmic connection and extend the coefficient tensor across the missing origin by Hartogs. Uniqueness makes the extension equivariant under \(\mu_{a+2}\).

This proves actual transport to \(T_{\mathcal Z'}(-\log\mathcal E')\). The group need not act by scalars on all three coordinates; the smooth boundary plane is what makes the same extension argument work. No MCM property on \(Z'\) is inferred from an MCM property on \(X\).

## Reduction to one stack root

The [whole-tree extension theorem](general-crepant-leaf-transport.md#logarithmic-extension-on-the-tree) first turns the connection in (TQ3) into an actual logarithmic connection on \(T_Y(-\log E)\).

Begin at the plane end of an arm (TQ11). The weighted contraction lemma with \(a=1\) contracts it to \(\frac13(1,1,1)\). On the adjacent \(\mathbb F_3\), this contracts the negative section and leaves the stack pair

\[
(\mathbf P(1,1,3),\{z=0\}).
\tag{TQ23}
\]

The remaining positive section is disjoint from the new quotient point. It is a divisor in \(|\mathcal O(3)|\), and a weighted coordinate change identifies it with \(z=0\). Adjunction in the crepant stack gives its normal bundle \(\mathcal O(-5)\).

The lemma with \(a=3\) contracts this leaf to \(\frac15(1,1,3)\), replacing the next \(\mathbb F_5\) by \(\mathbf P(1,1,5)\). Repeating the argument removes the entire arm. Every step is a projective crepant contraction with an explicit quotient chart and actual connection transport. Distinct arms are disjoint away from the root, so the process removes all nonroot components.

We reach a projective crepant model

\[
g:Z\longrightarrow X
\tag{TQ24}
\]

with only isolated quotient singularities and exactly one reduced exceptional component. Its canonical smooth stack \(\mathcal Z\) contains a smooth divisor \(\mathcal S\), with

\[
K_{\mathcal Z}\simeq\mathcal O,
\qquad
N_{\mathcal S/\mathcal Z}=K_{\mathcal S},
\qquad
T_{\mathcal Z}(-\log\mathcal S)
\text{ carrying an actual logarithmic connection}.
\tag{TQ25}
\]

The coarse surface \(S\) is log del Pezzo. To see this directly, let \(S_{\mathrm{old}}\) be the original ordinary root and let its boundary curves satisfy \(C_j^2=-n_j\). The contraction to \(S\) has

\[
K_{S_{\mathrm{old}}}
+\sum_j\left(1-\frac2{n_j}\right)C_j
=\pi^*K_S.
\tag{TQ26}
\]

The curves are disjoint and span a codimension-one negative subspace. The actual antiample weighted exceptional restriction on the old root makes the class in (TQ26) a negative multiple of the nef and big class orthogonal to all the \(C_j\), exactly as in the [root slope proof](general-crepant-leaf-transport.md#root-component). Thus \(-K_S\) is ample, and its quotient points are klt. Its Picard number is one. If there was no arm, the same statement follows from the one-component argument.

This establishes the actual geometric input for the weighted-root theorem. It does not postulate that an arbitrary stack surface inherits the slope proof for ordinary components.

## Weighted uniformization of the root

Put

\[
A=T_{\mathcal Z}(-\log\mathcal S)|_{\mathcal S},
\qquad \kappa=c_1(K_{\mathcal S}).
\tag{TQ27}
\]

The normal Euler sequence and the restricted logarithmic connection give

\[
0\to\mathcal O_{\mathcal S}\to A\to T_{\mathcal S}\to0,
\qquad
a(A)=\kappa\otimes B
\tag{TQ28}
\]

for a global endomorphism \(B\). The second identity follows from the connecting map of the logarithmic residue sequence; it is a consequence of the actual connection in (TQ25).

The [weighted-root theorem](general-crepant-stack-root.md#result) therefore supplies a connected finite representable étale cover

\[
\pi:\mathcal W=\mathbf P(a_1,a_2,a_3)
\longrightarrow\mathcal S,
\qquad a_i>0.
\tag{TQ29}
\]

For clarity, the exact role of its line-bundle and differential arguments is recorded here. Covering very free rational curves first make the endomorphism \(B\) semisimple with negative rational eigenvalues. The scalar Atiyah class on each eigenblock gives a principal projective connection. Restriction of its curvature as a section of \(K\otimes\operatorname{ad}\), not merely as a two-form on a curve, makes it flat. The finite orbifold fundamental group of a log del Pezzo then kills projective monodromy on a finite étale cover. The three resulting line summands have rationally proportional Atiyah classes. A Bézout combination gives a common line bundle \(L\); their discrepancies from powers of \(L\) have zero Atiyah class, hence finite flat monodromy, and another finite étale cover trivializes them. On the resulting cover,

\[
A=\bigoplus_{i=1}^3L^{a_i},
\qquad L^{a_1+a_2+a_3}=K^{-1}.
\tag{TQ30}
\]

This is where the common positive line root is obtained. It is not assumed from Picard rank alone.

The injection \(\mathcal O\to A\), with components \(s_i\), has no common zero and defines the weighted-projective morphism using sections \(s_i/a_i\). Its pulled-back weighted Euler injection is then precisely \((s_1,s_2,s_3)\). The Euler sequence identifies the tangent bundles as abstract bundles. It does not automatically identify this isomorphism with the differential. The actual differential has determinant

\[
\det(dh)\in H^0\bigl(K\otimes h^*K_{\mathcal W}^{-1}\bigr)
=H^0(\mathcal O).
\tag{TQ31}
\]

The map is representable by faithful tangent inertia, and is finite because \(L\) is ample. Its determinant is generically nonzero in characteristic zero, so on the proper connected source it is a nonzero constant. Thus the map is étale. A weighted projective stack has no nontrivial connected finite étale cover, giving (TQ29). These steps are proved in detail in the companion theorem.

## Extension of the root cover to the germ

The cover in (TQ29) is now extended through the actual threefold neighborhood. This is a geometric step, not an assumption about formal covers.

Choose an invariant Hermitian metric on the smooth analytic orbifold \(\mathcal Z\). The normal exponential map gives an orbifold tubular neighborhood of the compact smooth divisor \(\mathcal S\). Its underlying orbifold retracts onto \(\mathcal S\). Thus the finite orbifold covering (TQ29) extends to a finite topological orbifold cover of this neighborhood. Local covering charts give it a unique complex structure for which the map is holomorphic and étale.

The contraction \(g\) is proper and its full reduced fiber is \(S\). After shrinking \((X,x)\), its whole inverse image lies in that tubular neighborhood: the closed image of the complement of any fixed neighborhood of the compact fiber avoids \(x\). We therefore obtain an actual finite representable étale stack cover

\[
\widetilde{\mathcal Z}\longrightarrow\mathcal Z
\tag{TQ32}
\]

over the shrunken germ, with reduced exceptional divisor \(\mathcal W\). The cover is connected because its restriction to the deformation retract is connected. Passing to coarse spaces and taking the Stein factorization of the resulting proper map gives

\[
\widetilde Z\longrightarrow(X',x')
\xrightarrow{q}(X,x),
\tag{TQ33}
\]

where \(q\) is finite and is étale away from the marked point. On that puncture all the stacks are ordinary smooth spaces. The source \(X'\) is normal, since it is the Stein contraction of a normal space. Its exceptional fiber has the single coarse weighted plane \(W\).

Put \(d=a_1+a_2+a_3\). Étaleness and adjunction give

\[
N_{\mathcal W/\widetilde{\mathcal Z}}
=K_{\mathcal W}=\mathcal O_{\mathcal W}(-d).
\tag{TQ34}
\]

As before, weighted-projective line bundles have no first cohomology. The weighted Euler sequence also gives

\[
H^1\bigl(\mathcal W,T_{\mathcal W}(md)\bigr)=0,
\qquad
H^1\bigl(\mathcal W,\mathcal O((m-1)d)\bigr)=0
\quad(m\geq1).
\tag{TQ35}
\]

For the first vanishing, twist \(0\to\mathcal O\to\bigoplus_i\mathcal O(a_i)\to T\to0\) by \(md\). The remaining possible term is \(H^2(\mathcal O(md))\), which vanishes by weighted Serre duality and positivity. The same successive coordinate-change argument as in (TQ19) now identifies the formal neighborhood of \(\mathcal W\) with that of the zero section in its canonical line bundle.

Formal functions for (TQ33) therefore give

\[
\widehat{\mathcal O}_{X',x'}
\simeq\prod_{n\geq0}
H^0(\mathcal W,\mathcal O(nd))
\simeq\mathbf C[[u_1,u_2,u_3]]^{\mu_d},
\tag{TQ36}
\]

where \(\mu_d\) acts with weights \((a_1,a_2,a_3)\). The stack and coarse-space calculations of functions agree because finite stabilizers in characteristic zero are linearly reductive. Artin approximation, as used in (TQ22), promotes the formal equivalence to

\[
(X',x')\simeq
\bigl(\mathbf C^3/\tfrac1d(a_1,a_2,a_3),0\bigr).
\tag{TQ37}
\]

Composing its smooth quotient cover with \(q\) produces a finite cover of \((X,x)\) by a smooth threefold germ, étale on the puncture. To see that the first map is also étale on the puncture, one may use the local inertia in (TQ34): every stabilizer of \(\mathcal W\) acts faithfully on its normal line because the original threefold stack has only isolated quotient points and no stabilizer on the complement. Equivalently the cyclic quotient in (TQ37) has no nontrivial stabilizer at a nonzero point. This also follows from the smoothness of \(X'\setminus\{x'\}\) together with the small quotient presentation.

The punctured smooth threefold germ is simply connected. The composite is therefore the universal punctured cover, with a finite deck group \(G\). Normality extends the deck transformations and the quotient identification across the origin. Finite-group linearization makes the action linear. The Gorenstein canonical generator pulls back to a nonvanishing invariant volume form, so \(G\subset\mathrm{SL}_3\). This proves (TQ4).

## Why the weighted conclusion is necessary

The quotient

\[
X=\mathbf C^3/\tfrac15(1,1,3)
\tag{TQ38}
\]

provides a concrete check on the target of the root theorem. Start with \(\operatorname{Tot}K_{\mathbf P(1,1,3)}\). Its coarse space has one scalar \(\mu_3\) point on the zero section. Resolving that point crepantly gives the good exceptional chain

\[
\mathbf P^2\;\text{—}\;\mathbb F_3,
\tag{TQ39}
\]

with a line on the plane. Its anticanonical section ring contracts the root to (TQ38). Conversely, contracting the plane leaf returns the root stack \(\mathbf P(1,1,3)\).

The standard flat connection on the smooth cover of (TQ38) yields the actual logarithmic root connection. Its normal residue has eigenvalues

\[
\frac15,\quad\frac15,\quad\frac35,
\tag{TQ40}
\]

on the weighted Euler summands \(\mathcal O(1),\mathcal O(1),\mathcal O(3)\). The corresponding Atiyah endomorphism has their negatives under the convention in (TQ28). The orbifold Chern numbers are

\[
K^2=\frac{25}{3},
\qquad c_2^{\mathrm{orb}}=\frac73,
\qquad c_2^{\mathrm{orb}}-\frac13K^2=-\frac49.
\tag{TQ41}
\]

Thus a scalar-residue or discriminant-equality claim would fail even for this genuine quotient example. The weighted stack is simply connected and has a nontrivial stabilizer, so it has no finite étale cover by \(\mathbf P^2\). The weighted-plane cover in (TQ29), not an ordinary-plane cover, is the correct uniformization statement.

## Remaining scope

The theorem closes the quotient-detection step for the stated good-tree geometry. Its proof uses an actual logarithmic tangent connection at every contraction, actual quotient charts for every stack leaf, and an actual finite cover of a neighborhood of the final root. No MCM ascent or identification of birational tensor categories occurs.

The original global finiteness problem remains unresolved. This theorem also leaves open the local all-Schur criterion when there are triple points or singular crepant components, or when a smooth projective crepant resolution does not exist. The [hypersurface-cover detector](general-cotangent-hypersurface-detector.md) separately handles germs admitting an isolated hypersurface cover, including terminal threefolds.

## Further consequence in the thirty-ninth batch

Date: 2026-10-27. The [quotient 1/7(1,2,4)](general-cotangent-unavoidable-triple.md) has all-Schur MCM but a unique smooth projective crepant resolution containing a triple point. Thus the no-triple-point premise of this theorem cannot be obtained merely by changing smooth crepant models. The [conductor detector](general-cotangent-conductor-detector.md) nevertheless proves rationality and odd-cohomology restrictions for arbitrary crepant boundaries. The [general orbifold-root theorem](general-crepant-triple-connection.md) permits divisorial stabilizers and proves the quotient conclusion for an actual one-root crepant contraction with the required logarithmic connection. Constructing and transporting such a root from a general fiber remains open.
