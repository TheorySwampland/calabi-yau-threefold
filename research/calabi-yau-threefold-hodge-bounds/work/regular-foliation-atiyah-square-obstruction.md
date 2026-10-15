# Atiyah square obstruction to the remaining regular foliation

Batch-thirty-six extension: [the ADE curve torsion theorem](ade-curve-twist-torsion.md) excludes every ambient singular curve in an occupied zero-radical branch. Together with the isolated-point exclusion, this reduces that branch to the smooth theorem below. Thus R=0 leaves only the form-free pattern even when the original endpoint has ADE curves; no automatic singular Atiyah lift is assumed.

Date: 2026-10-16. Status: new exploration theorem, pending separate independent review. This closes the occupied-form branch on the smooth endpoint with zero Hessian radical, using the accepted regularity reduction. It does not treat an ADE ambient singular curve or the form-free endpoint.

## Theorem

Let $Y$ be a smooth projective threefold with $K_Y\simeq\mathcal O_Y$. Let $B$ be a Cartier divisor satisfying

$$
B\text{ nef},\qquad \nu(B)=2,
\qquad c_2(Y)B=0,
\qquad H^0(Y,\mathcal O_Y(B))=0.
\tag{1}
$$

Then there is no regular rank-one foliation

$$
\mathcal F\subset T_Y,
\qquad \mathcal F\simeq\mathcal O_Y(-B).
\tag{2}
$$

Here regular means that $\mathcal F$ is a line subbundle and $Q=T_Y/\mathcal F$ is a rank-two vector bundle. Simple connectedness, a leaf-closure condition, a cohomological ampleness assumption and the existence of a null elliptic curve are not needed for this theorem.

The argument has two parts:

$$
\begin{aligned}
\text{nefness, numerical dimension two and (1)}
&\Longrightarrow H^2(Y,\mathcal O_Y(-B))=0,\\
\text{regularity and the volume-form partial connection}
&\Longrightarrow c_1(\mathcal F)^2
\in\operatorname{im}\bigl[H^2(Y,\mathcal O_Y(-B))
\longrightarrow H^2(Y,\Omega_Y^2)\bigr].
\end{aligned}
\tag{3}
$$

Consequently $B^2=0$, contradicting $B^2H>0$ for an ample $H$.

## Negative-twist vanishing

First, on any smooth projective threefold, a nef Cartier divisor $B$ with $B^2H>0$ for an ample divisor $H$ satisfies

$$
H^1(Y,\mathcal O_Y(-B))=0.
\tag{4}
$$

Choose a smooth ample surface $S$ in a sufficiently large multiple of $H$. The divisor $B|_S$ is nef and big, because its square is $B^2S>0$. The surface Kawamata–Viehweg theorem and surface Serre duality give

$$
H^1(S,\mathcal O_S(-B))
\simeq H^1(S,\mathcal O_S(K_S+B))^*=0.
\tag{5}
$$

The divisor $B+S$ on $Y$ is ample, since it is the sum of a nef divisor and an ample divisor. Kodaira vanishing and threefold Serre duality give

$$
H^1(Y,\mathcal O_Y(-B-S))
\simeq H^2(Y,\mathcal O_Y(K_Y+B+S))^*=0.
\tag{6}
$$

The cohomology sequence of

$$
0\longrightarrow\mathcal O_Y(-B-S)
\longrightarrow\mathcal O_Y(-B)
\longrightarrow\mathcal O_S(-B)
\longrightarrow0
$$

now places $H^1(Y,\mathcal O_Y(-B))$ between the zero groups in (6) and (5), proving (4). Thus (4) is an ordinary projective vanishing argument, with no effective multiple of $B$ assumed. For a broader analytic statement, see [Demailly–Peternell, *A Kawamata–Viehweg Vanishing Theorem on compact Kähler manifolds*, Theorem 0.1](https://arxiv.org/pdf/math/0208021#page=1).

## The exact scalar acyclicity needed here

Return to (1), and abbreviate $\mathcal O_Y(B)$ to $\mathcal O(B)$. Serre duality and $K_Y\simeq\mathcal O_Y$ turn (4) into

$$
H^2(Y,\mathcal O(B))=0.
\tag{7}
$$

Also $H^0(Y,\mathcal O(-B))=0$. Indeed, $BH^2>0$ for an ample $H$, whereas an effective divisor linearly equivalent to $-B$ would have negative intersection with $H^2$. Thus

$$
H^3(Y,\mathcal O(B))
\simeq H^0(Y,\mathcal O(-B))^*=0.
\tag{8}
$$

Riemann–Roch on the threefold with trivial canonical bundle reads

$$
\chi(Y,\mathcal O(B))
=\frac{B^3}{6}+\frac{c_2(Y)B}{12}=0.
\tag{9}
$$

Here $B^3=0$ follows from $\nu(B)=2$, and the second term vanishes by (1). The constant term is zero by Serre duality in odd dimension. Using $H^0(Y,\mathcal O(B))=0$ from (1), together with (7)–(9), yields

$$
H^1(Y,\mathcal O(B))=0.
\tag{10}
$$

Duality again gives the decisive group

$$
\boxed{H^2(Y,\mathcal O(-B))
\simeq H^1(Y,\mathcal O(B))^*=0.}
\tag{11}
$$

In fact the calculation proves

$$
H^i(Y,\mathcal O(B))=H^i(Y,\mathcal O(-B))=0
\qquad(0\le i\le3).
\tag{12}
$$

Only noneffectivity in degree $B$ is needed for (12). If every positive multiple of $B$ is noneffective, the same argument applies separately to every nonzero power, since nefness, numerical dimension two and the vanishing Chern pairing persist under a positive multiple. No eventual-vanishing threshold is used.

## The partial Atiyah lift

Suppose (2) exists. A fixed nowhere-vanishing volume form $\Omega$ gives the partial connection from [the dense-leaf theorem](regular-null-foliation-dense-leaf.md): for local tangent sections $u,v$ of $\mathcal F$,

$$
\nabla_u v=\operatorname{div}_{\Omega}(v)\,u,
\qquad
\mathcal L_v\Omega=\operatorname{div}_{\Omega}(v)\Omega.
\tag{13}
$$

The identity $\operatorname{div}_{\Omega}(fv)=v(f)+f\operatorname{div}_{\Omega}(v)$ proves the connection rule; the equality $v(f)u=u(f)v$ uses that $u,v$ belong to the same line. This connection differentiates only along $\mathcal F$. The standard foliated affine construction is also recorded in [Deroin–Guillot, Lemma 2.9 and Corollary 2.10 of the preprint](https://arxiv.org/pdf/2104.04878#page=9).

Because the foliation is regular, dualizing its tangent sequence gives a short exact sequence of vector bundles

$$
0\longrightarrow Q^*
\longrightarrow\Omega_Y^1
\longrightarrow\mathcal F^*
\longrightarrow0.
\tag{14}
$$

The partial connection makes the image of the Atiyah class $c_1(\mathcal F)$ in $H^1(Y,\mathcal F^*)$ zero. Therefore (14) supplies a lift

$$
\gamma\in H^1(Y,Q^*),
\qquad
\gamma\longmapsto c_1(\mathcal F)
\in H^1(Y,\Omega_Y^1).
\tag{15}
$$

Here and below the harmless nonzero normalization factor in the holomorphic representative of the first Chern class is suppressed. One can see (15) directly, without interpreting an abstract Atiyah sequence. Let $v_i$ be local frames of $\mathcal F$, with $v_j=g_{ij}v_i$, and let $\beta_i\in\mathcal F^*$ be the local connection form, so $\beta_i(v_i)=\operatorname{div}_{\Omega}(v_i)$. Equation (13) gives

$$
\beta_j-\beta_i=(d\log g_{ij})|_{\mathcal F}.
$$

Locally lift $\beta_i$ to a holomorphic one-form $\alpha_i$ using the surjection in (14). Then

$$
\eta_{ij}=d\log g_{ij}-(\alpha_j-\alpha_i)
\tag{16}
$$

is a Čech one-cocycle valued in $Q^*$, and its image in $\Omega_Y^1$ represents $c_1(\mathcal F)$. Its class is a choice of $\gamma$.

The local forms $\alpha_i$ need not glue. Thus this construction neither supplies nor assumes an ambient holomorphic connection on $\mathcal F$.

## The square factors through the conormal determinant

Taking determinants of

$$
0\longrightarrow\mathcal F\longrightarrow T_Y\longrightarrow Q\longrightarrow0
$$

and using $\det T_Y\simeq\mathcal O_Y$ gives

$$
\det Q\simeq\mathcal F^{-1}\simeq\mathcal O(B),
\qquad
\boxed{\bigwedge^2Q^*=\det Q^*\simeq\mathcal F\simeq\mathcal O(-B).}
\tag{17}
$$

The cup product of $\gamma$ with itself, followed by exterior multiplication, is a class

$$
\gamma\wedge\gamma\in
H^2\bigl(Y,\bigwedge^2Q^*\bigr)
=H^2(Y,\mathcal O(-B)).
\tag{18}
$$

Its image under the map induced by $\bigwedge^2Q^*\hookrightarrow\Omega_Y^2$ is exactly $c_1(\mathcal F)^2$, by functoriality of cup and exterior products applied to (15). Equation (11) makes (18) zero, hence

$$
c_1(\mathcal F)^2=0\quad\text{in }H^2(Y,\Omega_Y^2).
\tag{19}
$$

On a smooth projective variety this is the $(2,2)$ cohomology class of $B^2$. Pairing with an ample divisor gives $B^2H=0$, contrary to $\nu(B)=2$. This proves the theorem.

For comparison, the rank-two conormal bundle in (17) is crucial: its exterior square is the negative foliation-canonical line. The vanishing in (11) supplies the extra step beyond the usual degree-three Bott obstruction on a threefold.

## A necessary cohomology jump without the Chern-null assumption

The factorization (18) also gives a useful standalone consequence. If a regular rank-one foliation on a smooth projective threefold with trivial canonical bundle has nef canonical divisor $B$ with $\nu(B)=2$, then $B^2H>0$ forces

$$
h^2(Y,\mathcal O(-B))=h^1(Y,\mathcal O(B))\ge1.
\tag{20}
$$

The negative-twist vanishing (4) remains valid without the Chern-null assumption. Hence $h^2(B)=h^3(B)=0$, and Riemann–Roch gives

$$
\boxed{
h^0(Y,\mathcal O(B))
=h^1(Y,\mathcal O(B))+\frac{c_2(Y)B}{12}
\ge1+\frac{c_2(Y)B}{12}.
}
\tag{21}
$$

In particular, when $c_2(Y)B=0$, regularity itself forces a section of the actual line bundle $\mathcal O(B)$, not merely of an unspecified multiple. This is a nonvanishing consequence of the Atiyah-square calculation; it is not an application of foliated abundance.

## Endpoint consequence and scope

The accepted [elliptic zero-twist theorem](elliptic-zero-twist-torsion.md) reduced the smooth endpoint with $R=0$ to the patterns $(n_1,n_2)=(0,0)$ and $(0,1)$. In the second pattern its nonzero twisted vector field is everywhere nonvanishing, so (2) holds. Its degree $B$ is a positive rational multiple of $D$, and the established Picard injection gives $aB\sim bD$ for positive integers $a,b$. Thus $B$ is nef of numerical dimension two, $c_2(Y)B=0$, and $H^0(Y,\mathcal O(B))=0$. All hypotheses of (1) hold.

The theorem therefore excludes $(0,1)$ and yields

$$
\boxed{Y\text{ smooth},\ R=0
\quad\Longrightarrow\quad(n_1,n_2)=(0,0).}
\tag{22}
$$

The earlier dense-leaf and transverse-normal-splitting results remain valid conditional consequences of that now-excluded branch; they need not be revisited to apply this proof. Completeness, parabolicity and global holonomy play no role in the contradiction.

The form-free smooth endpoint remains open. On an endpoint with ADE ambient singular curves, the vector-bundle sequence (14) and determinant inclusion used above are not automatically available across the singular locus, and ordinary smooth threefold Riemann–Roch must not be silently substituted for its singular counterpart. No extension to that setting is asserted. This note closes the specified occupied-form branch and gives no absolute Hodge-number bound by itself.
