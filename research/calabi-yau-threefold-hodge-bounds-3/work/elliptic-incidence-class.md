# The global incidence class and a persistent rational surface

Date: 2026-11-01. Sixth-batch continuation from `bdfb79b`. Status: new deductions in the supplied elliptic/rational contact setup, pending independent mathematical review. The incidence class is identified by a unique dual residue lift and an explicit meromorphic Gysin pairing. A concrete rational-surface mechanism forces persistent incidence and, when that surface is actually present, gives a projective crepant divisorial program after at most nine flopped curves. No implication from vanishing incidence to existence of such a surface is asserted.

## Setup

Retain [elliptic-wall-deformation.md](elliptic-wall-deformation.md). Thus $X$ is a smooth strict projective CY threefold, $C$ is a smooth elliptic degree-one witness, and $D\simeq\mathbf P^1$ is an actual degree-one curve with normal bundle $\mathcal O(-1)^{\oplus2}$. They meet transversely once at $p$. Both normal bundles are acyclic. Write

$$
Q_p=T_pX/(T_pC+T_pD),\qquad
\tau:H^1(X,T_X)\longrightarrow Q_p.
$$

The preceding note proves that $\tau$ is the differential of the actual Serre restriction determinant defining nearby curve incidence. Fix a nowhere-zero volume form $\Omega$ to identify $K_X$ with $\mathcal O_X$.

Put

$$
V=i_*N_{C/X}\oplus j_*N_{D/X},\qquad
J=\operatorname{im}(T_X\to V).
$$

The exact sequence is

$$
0\to J\to V\to(Q_p)_p\to0.
\tag{1}
$$

## A unique global residue lift

**Theorem.** For each $\lambda\in Q_p^*$ there is a unique class

$$
\eta_\lambda\in\operatorname{Ext}^2_X(J,\mathcal O_X)
$$

mapping to $\lambda$ under the residue boundary

$$
\operatorname{Ext}^2_X(J,\mathcal O_X)
\longrightarrow\operatorname{Ext}^3_X((Q_p)_p,\mathcal O_X)
\simeq Q_p^*.
$$

The incidence class is exactly

$$
\boxed{\alpha_\lambda
=(T_X\to J)^*\eta_\lambda
\in\operatorname{Ext}^2_X(T_X,\mathcal O_X)
=H^2(X,\Omega_X^1),
\qquad \alpha_\lambda=\tau^*(\lambda).}
\tag{2}
$$

**Proof.** For a regular codimension-two embedding and a bundle $N$ on its curve, the Koszul duality calculation is

$$
R\mathcal Hom_X(i_*N,\mathcal O_X)
\simeq i_*(N^*\otimes\det N_{C/X})[-2].
$$

For $N=N_{C/X}$, the rank-two identity $N^*\otimes\det N\simeq N$ identifies the bundle on the right with $N$ itself. The same holds for $D$. Both bundles have zero cohomology, so the global derived Hom from $V$ to $\mathcal O_X$ is acyclic. At a point, the length-three Koszul calculation and $\Omega$ give $\operatorname{Ext}^3((Q_p)_p,\mathcal O_X)=Q_p^*$ and zero in other degrees. Dualizing (1) therefore makes its displayed residue boundary an isomorphism.

The pullback in (2) is dual, by Serre duality, to $H^1(T_X)\to H^1(J)\simeq Q_p$. This is precisely the already established incidence differential. $\square$

This construction specifies a particular global class, rather than only naming its Hodge group. Its residue is prescribed at the intersection; the acyclicity of the two actual normal bundles makes its lift unique before the final map to ambient cohomology. Vanishing occurs only at that last global map.

## An explicit meromorphic Gysin formula

The class has a more concrete representative as a functional on ambient Kodaira–Spencer classes. Regard $\lambda$ as the ambient covector at $p$ annihilating $T_pC+T_pD$, and let $\lambda_C\in N_{C/X,p}^*$ and $\lambda_D\in N_{D/X,p}^*$ be its restrictions.

There are unique meromorphic conormal-valued one-forms

$$
\omega_C\in H^0\bigl(C,N_{C/X}^*\otimes\omega_C^{\rm can}(p)\bigr),
\qquad
\omega_D\in H^0\bigl(D,N_{D/X}^*\otimes\omega_D^{\rm can}(p)\bigr)
\tag{3}
$$

with at most a simple pole at $p$ and residues $\lambda_C,\lambda_D$. Here $\omega_C^{\rm can}$ and $\omega_D^{\rm can}$ denote canonical line bundles, to distinguish them from the displayed meromorphic sections. Existence and uniqueness follow from the residue sequences: the kernel bundles are Serre dual to the acyclic normal bundles and have zero $H^0$ and $H^1$.

For the supplied split elliptic normal bundle, the two components of (3) lie in $P(p)$ and $P^{-1}(p)$, each with a one-dimensional section space. On the rational curve, the bundle in (3) is $\mathcal O_D^{\oplus2}$. Thus these forms are fixed by explicit principal-part data on the actual curves.

Represent $\kappa\in H^1(T_X)$ by a Dolbeault cocycle and let $\kappa_C,\kappa_D$ be its normal restrictions. With a fixed residue convention,

$$
\boxed{
\langle\alpha_\lambda,\kappa\rangle
=\frac1{2\pi i}
\left(\int_C\omega_C\wedge\kappa_C
-\int_D\omega_D\wedge\kappa_D\right).
}
\tag{4}
$$

The integrals are interpreted by the usual simple-pole residue current; no arbitrary choice of meromorphic extension is involved.

To prove (4), solve $\bar\partial u_C=\kappa_C$ and $\bar\partial u_D=\kappa_D$ using normal acyclicity. Their solutions are unique. The residue form of Stokes' theorem identifies the two integrals with $\lambda_Cu_C(p)$ and $\lambda_Du_D(p)$. Their difference is exactly the normal displacement defining $\lambda(\tau(\kappa))$.

The expression is invariant under replacing $\kappa$ by $\kappa+\bar\partial v$: its change is $\lambda_Cv_C(p)-\lambda_Dv_D(p)=0$, since these are restrictions of the same ambient covector on the same ambient vector. This cancellation is the Gysin/local-residue content of (2). It also shows where global source information enters: one must evaluate the restrictions of actual ambient deformation classes against these prescribed meromorphic forms.

Ordinary curve homology does not perform this calculation. In Picard rank one, $HC=HD=1$ implies $[C]=[D]$ over $\mathbf Q$, but the two terms in (4) are conormal-valued simple-pole pairings, not integrals of one closed differential form over those ordinary cycle classes. The homology equality supplies no equality of the two restricted forms or a primitive for (2). No nonvanishing assertion is inferred from this observation either.

## What the nodal union adds

Let $E=C\cup D$, a nodal lci curve, and put

$$
L_p=T_pC\otimes T_pD.
$$

The CY form identifies $Q_p\simeq L_p^*$. Node-preserving normal deformations are $J$: locally $E=(z,xy)$, and preserving the node means that the variation of $xy$ vanishes at $p$. The normal sequence for its node-smoothing parameter gives

$$
0\to J\to N_{E/X}\to(L_p)_p\to0.
$$

Consequently there is a specific connecting map $\epsilon:L_p\to Q_p$ and an exact sequence

$$
\boxed{0\to H^0(N_{E/X})\to L_p
\xrightarrow{\epsilon}Q_p\to H^1(N_{E/X})\to0.}
\tag{5}
$$

If $\epsilon=0$, the two normal cohomology groups are one-dimensional. The ambient obstruction map for the reduced union is then precisely $\tau$. Its Serre dual is the codimension-two infinitesimal Gysin/Abel–Jacobi map applied to the unique first-order node-smoothing normal section. This is the lci form of the construction described by [Buchweitz–Flenner, *A Semiregularity Map for Modules and Applications to Deformations*, §8.1–8.2](https://arxiv.org/pdf/math/9912245).

If $\epsilon\ne0$, the union normal bundle is acyclic. The reduced union itself then has a unique embedded lift over every small ambient deformation, even when the two individually lifted components separate. Its node-smoothing parameter has differential $\epsilon^{-1}\tau$, up to sign. Thus, if also $\tau\ne0$, an actual nearby deformation replaces the union by a smooth connected elliptic curve of degree two while the individual $C_t,D_t$ are disjoint.

This degree-two curve carries the complete restricted $H_t$-pencil. Centrally, $H^0(E,H)$ has dimension two and $H^1(E,H)=0$. The two branch restriction functionals are independent because reducedness of the complete base makes the first derivatives of $H$ span $T_p^*X$, while the two branch tangents are distinct. Therefore the actual source restriction is onto, and remains so nearby. A complete degree-two line bundle on a smooth elliptic curve is basepoint-free, so the new curve avoids the complete base of $|H_t|$.

Neither scalar $\epsilon$ nor the global map $\tau$ has been evaluated universally. In particular the ordinary codimension-two obstruction semiregularity target is $H^3(\Omega_X^1)=H^{1,3}(X)=0$; it gives no injectivity or incidence conclusion in this strict CY class. The residue class in $H^2(\Omega_X^1)$ is a different, first-order object.

## A global divisor that forces persistent incidence

There is a concrete sufficient mechanism for $\delta\equiv0$, stronger than first-order vanishing.

**Proposition.** Suppose an actual smooth surface $S\subset X$ contains $C$ and $D$ and satisfies

$$
H^1(S,N_{S/X})=0,\qquad
H^1(C,N_{C/S})=H^1(D,N_{D/S})=0.
\tag{6}
$$

Then the two unique ambient curve lifts meet in every sufficiently small deformation of $X$; in particular $\delta\equiv0$ and $\tau=0$.

**Proof.** The first vanishing makes the relative surface Hilbert map smooth over the ambient deformation base, so choose a local lifting family of $S$. The other two vanishings lift $C,D$ inside it. These inside-surface lifts agree with the unique ambient curve lifts. Their intersection product on the smooth surface family remains $C_tD_t=CD=1$, so they cannot become disjoint. $\square$

This does not assert that every zero incidence class comes from a surface satisfying (6).

## A rational anticanonical surface supplies the criterion

Suppose more specifically that the actual $S$ is smooth rational and

$$
K_S^2=0,\qquad C\in|-K_S|\text{ is smooth},\qquad
P:=\mathcal O_C(C)\ne\mathcal O_C,
$$

and that $D\subset S$ is a $(-1)$-curve. Then $CD=1$. Adjunction in $X$ gives $N_{S/X}=K_S$, and

$$
H^1(K_S)=0,\qquad N_{C/S}=P,\qquad N_{D/S}=\mathcal O_D(-1).
$$

The degree-zero nontrivial line bundle $P$ is acyclic, so (6) holds. If $P^2\ne\mathcal O_C$, the normal extension

$$
0\to P\to N_{C/X}\to P^{-1}\to0
$$

splits because $H^1(P^2)=0$. Likewise $N_{D/X}=\mathcal O(-1)^{\oplus2}$. Thus this actual surface configuration supplies precisely the acyclic normal data of the wall problem and forces persistent incidence. Nontrivial torsion normal bundles of order greater than two are included; nontorsion normal bundles are included as well. When $P$ is nontrivial two-torsion, splitting of the displayed extension is a separate condition if the original split-normal setup is required.

There is no identification of $C$ with a reduced elliptic-pencil fibre: $h^0(S,\mathcal O_S(C))=1$, since $P$ has no section. The related class $C+D$ does, however, have a genuine pencil. Its restriction to the nodal union has one section, nonzero at the attaching point, and $H^1(\mathcal O_S)=0$ lifts it. Hence $h^0(S,\mathcal O_S(C+D))=2$. Its square is one, its arithmetic genus is one, and the pencil smooths the node. A general member is a smooth elliptic curve of $H$-degree two, sweeping $S$ rather than $X$.

This mechanism requires Picard rank at least two. Indeed $S C=K_SC=0$, whereas in Picard rank one every nonzero effective divisor is a positive numerical multiple of the ample class $H$, giving positive intersection with $C$.

## A bounded projective program for that actual surface

Persistent incidence in this rational-surface sector produces a genuine global operation.

**Theorem.** Under the actual rational-surface hypotheses above, there is a chain of projective smooth CY flops followed by a primitive crepant divisorial contraction

$$
X\dashrightarrow X'\xrightarrow{\phi}Y
$$

whose exceptional divisor is the smooth rational transform $S'$. At most nine individual rational curves are flopped in the chain. The target is normal projective canonical Gorenstein with trivial canonical bundle. No smoothing of $Y$ is asserted.

**Proof.** Fix $0<\varepsilon<1$ and choose negative extremal operations for the klt pair $(X,\varepsilon S)$. They are projectively available by the accepted MMP input. The divisor $S$ has negative intersection with the supplied $D$, so an initial negative extremal ray exists. We do not assume that the ray of $D$ itself is extremal.

Every curve on a negative extremal ray lies in $S$: a curve not contained in an effective Cartier divisor has nonnegative intersection with it, and $K_X=0$. A fibre-type contraction is impossible, since its contracted curves would cover points outside $S$. If a divisorial contraction occurs, its exceptional divisor must be $S$, for the same reason.

Suppose instead that the chosen contraction is small. Its restriction to $S$ is birational onto a surface. The intersection matrix of its exceptional curves on the smooth surface is negative definite; this also follows from the surface Hodge index theorem applied to a pulled-back ample divisor on the normalization of the image. Thus every contracted integral curve $R$ has $R^2<0$, while

$$
K_SR=SR<0.
$$

Adjunction gives $2p_a(R)-2=R^2+K_SR$. Both intersection terms are negative integers, so nonnegativity of arithmetic genus forces

$$
R^2=K_SR=-1,\qquad p_a(R)=0.
$$

Hence each $R$ is a smooth $(-1)$-curve. Any two such contracted curves are disjoint: a $2\times2$ principal submatrix with diagonal entries $-1$ and a positive intersection off the diagonal would not be negative definite. The normal sequence gives $N_{R/X}=\mathcal O(-1)^{\oplus2}$. The projective flop of this actual small contraction is therefore a simultaneous ordinary flop of disjoint curves, and on $S$ it is their ordinary surface blowdown.

The transformed $S$ stays smooth and rational. Its anticanonical curve stays smooth: each flopped curve meets $C=-K_S$ transversely once. The transformed anticanonical curve is nef, since it is irreducible and has nonnegative self-intersection. If $t$ curves have been flopped so far, then

$$
K_{S_t}^2=t,\qquad \rho(S_t)=10-t.
\tag{7}
$$

Here $\rho(S)=10$ follows from rationality and $K_S^2=0$. Each subsequent small negative operation removes at least one further $(-1)$-curve, and total $t$ cannot exceed nine.

The process cannot end with $S_t$ nef on $X_t$: restriction would make $K_{S_t}=S_t|_{S_t}$ nef on a smooth rational surface, which is impossible. Consequently, before any tenth curve could be flopped, a negative extremal operation must be divisorial and contract $S_t$. This proves the bounded program without assuming that arbitrary individual surface $(-1)$-curves are projectively contractible in $X$.

Every small step is a smooth crepant flop. At the final contraction the source canonical bundle is trivial; its nowhere-zero rational volume form descends with zero Weil canonical divisor on the normal target. The contraction is crepant, so the target is canonical with Cartier trivial canonical divisor and hence Gorenstein. $\square$

If the final surface maps to a point, $-S'|_{S'}=-K_{S'}$ is ample and $S'$ is a smooth del Pezzo surface of degree at most nine. If it maps to a curve, the normalized Stein base is $\mathbf P^1$, since $S'$ is rational, and the generic fibre is rational by adjunction. This is a rational conic-bundle sector; no stronger smoothability or fibre-classification assertion is needed.

The source Hodge cost is exact. The final contraction has relative Cartier Picard rank one and one rational exceptional prime. The inherited [middle-Hodge inventory](../../calabi-yau-threefold-hodge-bounds-2/work/global-hodge-inventory.md) gives

$$
\boxed{h^{2,1}(X)=ih^{2,1}(Y),\qquad
h^{1,1}(X)=\rho(Y)+1.}
\tag{8}
$$

Flops preserve the source Hodge numbers. Thus this concrete persistence mechanism leads to a canonical endpoint with cost one, independently of the ambient source volume. An endpoint Hodge bound or a suitable smoothing remains additional work.

## Remaining global alternative

The residue construction (2)–(4) supplies the exact class to evaluate, and the union-normal sequence separates the actual node-smoothing alternatives. The rational-surface criterion proves one genuine all-order vanishing mechanism and turns that mechanism into the bounded projective program (7)–(8).

The missing implication is still substantial: vanishing of $\alpha_\lambda$ or of all higher incidence jets has not been shown to produce such a surface, a fibration, or another bounded-cost operation. Conversely, no general nonzero residue pairing has been proved in the remaining Picard-one sector. Ordinary homology relations and rigidity of the Serre bundle on a fixed source do not supply either conclusion. The original Hodge-bound proposition remains unresolved.
