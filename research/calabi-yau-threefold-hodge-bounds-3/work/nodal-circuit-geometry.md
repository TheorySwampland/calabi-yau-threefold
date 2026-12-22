# Nodal attachment and a rigid circuit target

Date: 2026-11-01. Third-batch continuation from `358bd80`. Status: new geometric deductions in the explicit scopes below; pending independent mathematical review. No uniform bound for nodal circuit excess is proved.

A smooth elliptic degree-one witness with an actual odd-index lc residual section cannot meet any nodal exceptional curve of its small ample contraction, provided the inherited cubic embedding is available. The proof combines that embedding with an explicit normal-jet restriction in an Atiyah small resolution. Thus, in this sector, the elliptic source-recovery locus and the nodal circuit locus are disjoint. Separately, the full projective resolution chamber structure and the analytic deformation germ of an actual complete nodal circuit show that changing only the same target cannot shorten the circuit. A useful next operation must involve additional contracted curves or a different global degeneration.

## Actual geometric setup

Let $X$ be a smooth strict projective Calabi–Yau threefold and let

$$
f:X\longrightarrow Z,\qquad H=f^*A,
$$

be an actual projective small crepant contraction to a normal projective terminal Gorenstein threefold, with $A$ ample Cartier. Assume $3A$ is very ample. This assumption is available in the finite-base selector branch by the pinned [cubic normality theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0002-calabi-yau-threefold-hodge-bound/attempt/20261028-source-recovery-threshold/work/cubic-normality-symbolic-defects.md), §2. Its no-Francia predecessor and precise provenance are recorded there. No universal cubic-embedding assertion for arbitrary $A$ is made.

Let $C\subset X$ be a supplied smooth elliptic witness with

$$
HC=1,\qquad H|_C=\mathcal O_C(p),
$$

where $p$ is a reduced base point and the complete base of $|H|$ is finite. Retain the actual all-order witness statement from [elliptic-torsion.md](elliptic-torsion.md): a section $s\in W_j=H^0(X,H I^{j+1})$ vanishes to order at least $j$ along $C$, with normal term

$$
\operatorname{in}_C^j(s)=\sigma F_j,
\qquad F_j\in H^0(C,\operatorname{Sym}^jN_{C/X}^*),
\tag{1}
$$

where $\sigma$ vanishes precisely at $p$.

For the main application, take an odd integer $j>2$ and an actual residual boundary that is lc near the strict transform of $C$ on the ordinary graph. The inherited odd-index theorem gives

$$
N_{C/X}=P\oplus P^{-1},
\qquad 3\le\operatorname{ord}(P)\le j,
\qquad\operatorname{ord}(P)\text{ odd},
\tag{2}
$$

and a nonzero $F_j$. After the finite étale cover trivializing $P$, its coefficients are constant and its projective roots have multiplicity at most $j/2$. The last statement follows from adjunction on the blowup of $C$: the exceptional divisor has coefficient one and a root of multiplicity $m$ has boundary coefficient $2m/j$, which must not exceed one. Constant coefficients make the same multiplicity restriction valid at every point of $C$.

For $j=3$, this is the familiar actual squarefree invariant cubic $\alpha x^3+\beta y^3$ with $\alpha\beta\ne0$ from [elliptic-obstruction-geometry.md](elliptic-obstruction-geometry.md). The theorem below can equally be used with the explicit normal-form assumptions (1)–(2) and the root-multiplicity condition, without asserting global log canonicity elsewhere.

## The cubic embedding forces an immersed witness

**Lemma.** Under the preceding embedding hypothesis, $f|_C:C\to Z$ is a closed immersion. In particular, if $C$ meets the exceptional curve $R$ over a node of $Z$, their tangent lines in $X$ are distinct.

**Proof.** Compose $f|_C$ with the embedding given by $3A$. The pulled-back line bundle has degree three. The composition is generically one-to-one, because $f$ is an isomorphism off its finite exceptional curve locus and $C$ is not contracted. The span of the image has dimension at most two, since

$$
h^0(C,3H|_C)=h^0(C,\mathcal O_C(3p))=3.
$$

The image cannot be a line: generic degree one would then give pulled-back degree one rather than three. Thus it is an integral plane cubic, whose normalization is the elliptic curve $C$. Its arithmetic and geometric genera are both one, so the cubic is smooth and the map from $C$ is an isomorphism onto it. This proves the closed-immersion statement.

At a point $q\in R$, the differential of $f$ annihilates $T_qR$. Its restriction to $T_qC$ is injective because $f|_C$ is an immersion. Therefore the two tangent lines are distinct. $\square$

This argument does not presume surjectivity of the cubic restriction map to $C$; it derives the required complete plane-cubic image from degree and generic injectivity.

## A normal-jet restriction at a node

**Lemma.** Let $R\simeq\mathbf P^1$ be the exceptional curve of a small resolution of an ordinary double point, and let $C$ be a smooth curve meeting $R$ at $q$ with distinct tangent lines. Let $s$ be the pullback of a local Cartier section on the node. Suppose $s$ vanishes along $C$ to order at least $j$, and its degree-$j$ normal term is nonzero at $q$. Then that binary normal form has a projective root of multiplicity at least

$$
\boxed{\left\lceil\frac j2\right\rceil.}
\tag{3}
$$

**Proof.** Use the standard small-resolution chart with coordinates $(x,y,z)$, exceptional curve $R=(x=y=0)$, and node coordinates

$$
(x,y,xz,yz).
$$

Translate $z$ so that $q$ is the origin. A linear change of the two normal coordinates and a rescaling give

$$
T_qC=\{y=0,\ z=ax\}
$$

for some $a\in\mathbf C$.

A local function pulled back from the node is a convergent or formal series in $x,y,xz,yz$. Each of its monomials $x^u y^v z^w$ satisfies

$$
w\le u+v.
$$

Consequently its ordinary homogeneous degree-$j$ term belongs to

$$
(x,y)^{\lceil j/2\rceil}.
\tag{4}
$$

The condition $s\in I_C^j$ says that all lower ordinary Taylor terms vanish and that the degree-$j$ term is a binary form

$$
F(y,z-ax)
$$

on the normal space to $T_qC$. Set $x=0$ in (4). It follows that

$$
F(y,z)\text{ is divisible by }y^{\lceil j/2\rceil}.
$$

This proves (3). A different local frame of the descended line bundle multiplies the initial form by a nonzero scalar and does not affect the multiplicity. $\square$

For $j=3$, the conclusion is particularly concrete: the normal cubic is of the form $y^2(by+cz)$ and is never squarefree. For even $j$, the lower bound is exactly $j/2$, so this argument alone does not contradict the lc root bound.

## No nodal attachment to an odd-index witness

**Theorem.** In the actual setup above, the elliptic witness $C$ is disjoint from every exceptional curve lying over an ordinary double point of $Z$.

**Proof.** Suppose $q\in C\cap R$ for such a nodal exceptional curve. First, $q\ne p$. Indeed, $H|_R$ is trivial. If one point of $R$ belonged to the complete base of $|H|$, every complete section would vanish on all of $R$, contradicting finiteness of that base.

The preceding immersion lemma makes $C$ transverse to $R$ in the stated tangent-line sense. Every section of $H=f^*A$ descends to a section of $A$, since $f_*\mathcal O_X=\mathcal O_Z$. Thus the chosen actual $s$ satisfies the node lemma. Its degree-$j$ normal term at $q$ is the nonzero scalar $\sigma(q)$ times the parallel form $F_j$.

Equation (3) forces a root of multiplicity at least $(j+1)/2$, since $j$ is odd. This contradicts the global invariant-form root bound $m\le j/2$ supplied by the actual lc residual. Therefore no intersection exists. $\square$

In the cubic case the contradiction is simply between a squarefree invariant cubic and the forced repeated factor. The proof uses an actual source section and the local ring of the actual nodal contraction; it does not infer geometry from the dimension of a formal jet space.

If $Z$ has only nodes, $f$ is therefore an isomorphism on a neighborhood of each witness curve in this sector. In particular, when every base point has such an odd-index witness, none of the nodal exceptional curves can be a rational attachment to one of those curves in the ordinary first-image fibre. Nonordinary terminal fibres, even residual index, and witnesses without an actual lc residual remain outside the exclusion.

This separation has a limitation relevant to the direct Hodge budget. It gives no upper bound for nodes away from the witnesses. Their rational small-resolution fibres contribute no $R^1f_*\mathcal O_X$, so the bound of at most $\Delta$ quadratic even-ring generators cannot be reinterpreted as a bound for these remote circuit ranks by counting the elliptic defect points alone.

## Projective geometry over a complete circuit target

There is a separate exact description of the fixed-target alternatives. Suppose a projective nodal threefold $Y$ has a smooth strict CY small resolution $X$, and that its **complete** exceptional configuration consists of $N\ge3$ curves forming one circuit:

$$
\sum_{i=1}^N\lambda_i[C_i]=0,
\qquad \lambda_i\in\mathbf Q\setminus\{0\},
$$

with every proper subset independent. The coefficient vector has both signs, by pairing with an ample divisor.

Under the common codimension-one Picard identification, changing the local ruling at node $i$ reverses the sign of its curve class. A ruling choice $\varepsilon\in\{\pm1\}^N$ gives a projective small resolution exactly when $\{\varepsilon_i\lambda_i\}$ has both signs. Thus there are

$$
\boxed{2^N-2}
\tag{5}
$$

projective small resolutions over the marked target. This is a count of actual models, not a count of hypothetical curve classes.

Necessity follows by pairing the reoriented relation with an ample divisor. For sufficiency, choose positive rational numbers $a_i$ with $\sum\varepsilon_i\lambda_i a_i=0$. Since $H^2(X,\mathcal O_X)=0$, the rational divisor-degree map onto the span of the curve classes has image exactly the hyperplane defined by the one relation. A rational Cartier divisor therefore realizes the signed degrees $\varepsilon_i a_i$. Clear denominators and take the relative section-ring Proj over $Y$. Locally at a node, the nonzero divisor-class sign selects one of its two Atiyah small resolutions; a positive multiple selects the same model. The algebra is locally finitely generated in these node charts, so this produces a projective small resolution over $Y$. An ample pullback twist provides an absolute polarization.

The same argument permits zero coordinates, which leave the corresponding nodes unresolved. Projective partial small resolutions correspond to sign vectors in $\{-1,0,1\}^N$ whose nonzero $\lambda_i s_i$ contain both signs, together with the all-zero vector giving $Y$. Their number is

$$
3^N-2^{N+1}+2.
$$

The single-node projective flop graph is the $N$-cube with two opposite forbidden vertices deleted, and is connected for $N\ge3$. Every full resolution retains the same circuit support and absolute relation coefficients. Every proper unresolved node subset in a partial model is independent in the corresponding smooth source. The inherited exact smoothing criterion then makes those unresolved nodes persistent coloops. A chamber change over this target does not split the long circuit into shorter smoothable circuits.

The relative-Proj construction is the same actual divisor-detector mechanism used in the inherited [node activation theorem](../../calabi-yau-threefold-hodge-bounds-2/work/node-circuit-production.md), now applied to all ruling signs. It supplies no uniform bound for the ample twist or the circuit size.

## The deformation germ cannot partially smooth the circuit

The fixed circuit also has an analytic restriction that is stronger than its first-order tangent-space obstruction. In a smoothing of $Y$, the vanishing three-cycles span dimension one, because their rank is $N-(N-1)=1$. Each is nonzero: the unique curve relation has full support. After rational normalization write

$$
\delta_i=m_i\delta,\qquad m_i\in\mathbf Q\setminus\{0\}.
$$

Take a small analytic deformation neighborhood of $Y$ and local node parameters $t_i$. The vanishing period of its relative volume form has the form

$$
z_i=\int_{\delta_i}\Omega=t_i u_i,
\tag{6}
$$

where $u_i$ is a holomorphic unit. This is the three-dimensional ordinary-double-point residue calculation; its first-order period interpretation is described in [Rollenske–Thomas, *Smoothing nodal Calabi–Yau n-folds*, arXiv:0810.0141v3, §1](https://arxiv.org/pdf/0810.0141v3). The parameterized Morse normal form gives the unit refinement in (6).

On the common smooth locus, the cycle relation gives $z_i=m_i z$ for one vanishing period $z$. These periods extend holomorphically over the germ by (6), so the identities extend there as well. Hence

$$
\boxed{t_i=a_i z\quad\text{with every }a_i\text{ a holomorphic unit}.}
\tag{7}
$$

Nodal unobstructedness and the full-support first-order smoothing direction make $dz\ne0$ at the origin. Thus all node discriminants are the same smooth hypersurface. Every sufficiently small deformation of this fixed target either retains all $N$ nodes or smooths all $N$; higher-order terms do not create a partial smoothing.

This assertion is local at the given nodal target. A deformation leaving this neighborhood, a different contraction with additional exceptional curves, or a degeneration with nonordinary singularities is not excluded.

## Remaining geometric operation

The new attachment theorem rules out a concrete way of placing long nodal circuits inside the odd-index elliptic source defect. The fixed-target analysis rules out shortening them solely by changing node rulings or by a higher-order partial smoothing of that same target.

The direct Hodge route still needs an actual operation involving additional geometric support: for example a further small contraction whose fibre joins old nodal curves into a nonordinary fibre, which the inherited local Milnor budget then pays, or a different global degeneration producing additional independent relation directions. Neither operation has been constructed universally here. Remote nodes and the Picard-one endpoint remain separate gaps, and no unrestricted Hodge bound or unbounded-Hodge family is asserted.
