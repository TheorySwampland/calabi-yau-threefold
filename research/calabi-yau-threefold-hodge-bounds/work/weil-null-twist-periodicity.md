# Periodicity for a Weil null twist

Batch-thirty-nine advance: [the Weil-form boundary theorem](weil-form-boundary-twist.md) extends differential periodicity and proves that every occupied null Weil form lies on a nonzero numerical-dimension-one boundary ray. Local cyclic covers, full-scheme Koszul and elliptic torsion remove the interior nilpotent-residue obstacle. At zero radical the non-Cartier determinant gap in tangent stability and tensor conversion is closed; form-free existence and boundary twists remain open.

Date: 2026-10-16. Status: new exploration argument, pending separate independent review. The main theorem extends scalar acyclicity to the actual non-Cartier divisorial sheaves on the canonical endpoint. Its proof retains the singular Riemann–Roch contribution and also covers nonquotient isolated singularities. A further consequence excludes a regular rank-one foliation on the canonical stack, when that stack is smooth. An explicit crepant quotient germ identifies why the existing isolated-point argument for Cartier forms does not extend to Weil twists.

## Result

Keep the accepted canonical endpoint: a projective crepant morphism $g:X\to Y$ from a smooth projective Calabi–Yau threefold, with $Y$ normal, $\mathbf Q$-factorial and canonical, and $K_Y\simeq\mathcal O_Y$. Let $D$ be nef Cartier with

$$
\nu(D)=2,\qquad c_2(X)g^*D=0,
\qquad H^0(Y,\mathcal O_Y(kD))=0\quad(k>0).
\tag{1}
$$

Every curve component of $\operatorname{Sing}Y$ is $D$-null. These are accepted endpoint inputs; their proofs are not reopened here. In particular, [Cartier scalar acyclicity](ade-curve-twist-torsion.md#scalar-cohomology-and-riemannroch) gives

$$
\chi(Y,\mathcal O_Y(kD))=0\qquad(k\in\mathbf Z).
\tag{2}
$$

Let $B$ be an integral $\mathbf Q$-Cartier Weil divisor satisfying an equality of Weil divisor classes

$$
rB\sim tD,
\qquad r,t\in\mathbf Z_{>0}.
\tag{3}
$$

Write $F_m=\mathcal O_Y(mB)$ for the rank-one reflexive divisorial sheaf. Then

$$
\boxed{H^i(Y,F_m)=0\quad\text{for every }m\ne0\text{ and }0\le i\le3.}
\tag{4}
$$

The proof does not assume $B$ Cartier, a global cyclic cover trivializing $B$, quotient singularities at the isolated points, or a correction-free smooth Riemann–Roch formula for $F_m$. Cohomological $1$-ampleness is not needed for this scalar theorem.

## Singular Riemann–Roch with its supported term

Put $A=tD$ and $a=c_1(\mathcal O_Y(A))$. Equation (3) identifies $\mathcal O_Y(rB)$ with the genuine line bundle $\mathcal O_Y(A)$. For the Baum–Fulton–MacPherson transformation, write

$$
\tau_Y:G_0(Y)\longrightarrow A_*(Y)_{\mathbf Q}.
$$

We use its proper covariance, compatibility with tensoring by a vector bundle, and smooth normalization. In particular, degree of the zero-dimensional part gives Euler characteristic. These properties and the extension to quasi-projective varieties are in [Baum–Fulton–MacPherson, *Riemann–Roch for singular varieties*, pp. 102–105](https://www.numdam.org/article/PMIHES_1975__45__101_0.pdf#page=3). Restriction to an open subset is compatible with the construction.

The polynomial

$$
P(u)=\deg\left[\exp(ua)\cap\tau_Y(\mathcal O_Y)\right]_0
\tag{5}
$$

vanishes identically: for every integer $k$, its value is $\chi(Y,\mathcal O_Y(kA))=0$ by (2). This uses the already established Cartier Euler identity, rather than substituting an orbifold Chern class for $c_2(X)$.

For every integer $s$, define the actual difference class

$$
\Delta_s
=\tau_Y(F_s)
-\exp\left(\frac{s}{r}a\right)\cap\tau_Y(\mathcal O_Y).
\tag{6}
$$

Let $U=Y_{\mathrm{reg}}$. On $U$, the sheaf $F_s$ is a line bundle and has rational first Chern class $(s/r)a|_U$. Smooth Riemann–Roch therefore gives $\Delta_s|_U=0$. Chow localization places $\Delta_s$ in the image of

$$
A_*(\operatorname{Sing}Y)_{\mathbf Q}
\longrightarrow A_*(Y)_{\mathbf Q}.
\tag{7}
$$

Since $Y$ is normal of dimension three, this supported class has only dimensions one and zero. Its one-dimensional part can be represented by a rational linear combination of the singular curve components. Consequently

$$
\deg\bigl(a\cap(\Delta_s)_1\bigr)=0,
\tag{8}
$$

because $A=tD$ has degree zero on each such component. The zero-dimensional part in (6) is retained without any assumed sign or vanishing.

The equality of actual sheaves

$$
F_{s+kr}\simeq F_s\otimes\mathcal O_Y(kA)
\qquad(k\in\mathbf Z)
\tag{9}
$$

now gives

$$
\begin{aligned}
\chi(Y,F_{s+kr})
&=P\left(k+\frac{s}{r}\right)
 +\deg\left[\exp(ka)\cap\Delta_s\right]_0\\
&=\deg(\Delta_s)_0
 +k\deg\bigl(a\cap(\Delta_s)_1\bigr)\\
&=\deg(\Delta_s)_0
=\chi(Y,F_s).
\end{aligned}
\tag{10}
$$

Thus the Euler characteristic of these Weil powers is periodic:

$$
\boxed{\chi(Y,F_{m+r})=\chi(Y,F_m)\qquad(m\in\mathbf Z).}
\tag{11}
$$

Equation (10) is the precise handling of the singular correction. The correction can depend on the residue class $s$; its invariance under the Cartier translation follows from its support and the null degree of the singular curves. Isolated points, including nonquotient points, remain in $(\Delta_s)_0$. No assertion that an individual local correction is zero has been used.

## Weil vanishing and odd duality

A $\mathbf Q$-Cartier divisorial sheaf on a klt variety is Cohen–Macaulay. Also, Kawamata–Viehweg vanishing holds for an integral $\mathbf Q$-Cartier Weil divisor with the usual nef and big difference. The negative form says that $H^i(V,\mathcal O_V(-N))=0$ for $i<\dim V$ when $V$ is projective klt and $N$ is a nef and big $\mathbf Q$-Cartier Weil divisor. These statements and the requisite Cohen–Macaulay duality are given in [Fujino, *On general Kodaira vanishing theorem*, Theorems 1.1–1.2 and proof, Steps 2–3](https://www.math.kyoto-u.ac.jp/~fujino/memo-on-kv.pdf).

Fix $m>0$ and take a sufficiently general very ample Cartier surface $S\subset Y$. Bertini gives a normal klt surface. Since $F_{-m}$ is Cohen–Macaulay, its restriction to $S$ is Cohen–Macaulay of rank one and agrees in codimension one with $\mathcal O_S(-mB|_S)$; hence it is that reflexive divisorial sheaf. We have the ordinary exact sequence

$$
0\longrightarrow F_{-m}(-S)
\longrightarrow F_{-m}
\longrightarrow\mathcal O_S(-mB|_S)
\longrightarrow0.
\tag{12}
$$

The divisor $mB+S$ is nef and big on $Y$. The restriction $mB|_S$ is nef and big on $S$, since

$$
(mB|_S)^2=m^2\left(\frac tr\right)^2D^2S>0.
$$

Apply the negative vanishing theorem to both ends of (12). The resulting long exact sequence gives

$$
H^1(Y,F_{-m})=0.
\tag{13}
$$

Because $K_Y\simeq\mathcal O_Y$, Cohen–Macaulay Serre duality reads

$$
H^i(Y,F_m)^*\simeq H^{3-i}(Y,F_{-m}).
\tag{14}
$$

Here $\mathcal Hom(F_m,\mathcal O_Y)=F_{-m}$, and higher sheaf Ext terms vanish by maximal Cohen–Macaulay duality over the Gorenstein local rings of $Y$. In particular (13) implies $H^2(Y,F_m)=0$.

Neither $F_m$ nor $F_{-m}$ has a nonzero global section. A section would have a nonzero reflexive $r$th power in $\mathcal O_Y(mtD)$ or $\mathcal O_Y(-mtD)$. The positive case contradicts (1); the negative case contradicts positive ample degree of the nonzero nef class $D$. Thus $H^3(Y,F_m)=0$ by (14), and

$$
\chi(Y,F_m)=-h^1(Y,F_m)\le0
\qquad(m>0).
\tag{15}
$$

Duality also gives the exact oddness relation

$$
\chi(Y,F_{-m})=-\chi(Y,F_m).
\tag{16}
$$

Given $m>0$, choose $n>0$ with $n\equiv-m\pmod r$. Periodicity and oddness give $\chi(Y,F_n)=-\chi(Y,F_m)$. Both sides arise from nonpositive Euler characteristics in (15), so both are zero. Hence $H^1(Y,F_m)=0$ for every $m>0$. Equations (13)–(14) finish (4) in both signs.

The vanishing concerns the sum of the actual singular contributions in each residue class. It does not make each local contribution vanish separately or make $B$ Cartier.

## Consequence on a smooth canonical stack

Assume additionally that all singularities of $Y$ are quotient singularities. Let $\pi:\mathcal Y\to Y$ be its smooth canonical Deligne–Mumford stack and let $\mathcal L=\mathcal O_{\mathcal Y}(B)$. The correspondence $\operatorname{Cl}(Y)\simeq\operatorname{Pic}(\mathcal Y)$ and its local quotient description are recorded in [Geraschenko–Satriano, *Torus quotients as global quotients by finite groups*, §3.1, especially Remark 3.4](https://www.math.uwaterloo.ca/~msatrian/papers/torus-quotients.pdf#page=11).

This correspondence preserves the given global twist:

$$
\mathcal L^r\simeq\pi^*\mathcal O_Y(tD),
\qquad
\pi_*\mathcal L^m=F_m.
\tag{17}
$$

Finite stabilizer averaging makes coarse pushforward exact in characteristic zero. Thus (4) gives

$$
H^2(\mathcal Y,\mathcal L^{-1})=0.
\tag{18}
$$

Also $K_{\mathcal Y}\simeq\mathcal O_{\mathcal Y}$: the canonical stack is unchanged in codimension one and the canonical trivialization extends across its codimension-two complement.

Suppose $v\in H^0(\mathcal Y,T_{\mathcal Y}\otimes\mathcal L)$ is nonzero and has no divisorial zero. It defines an anchor

$$
\mathcal F=\mathcal L^{-1}\xrightarrow{\ a\ }T_{\mathcal Y}.
$$

Let $\mathcal I_a$ be its coefficient ideal and $Z=V(\mathcal I_a)$. The ordinary image sequence is

$$
0\longrightarrow\mathcal K
\longrightarrow\Omega^1_{\mathcal Y}
\longrightarrow\mathcal I_a\mathcal F^*
\longrightarrow0.
\tag{19}
$$

Its kernel is reflexive of rank two. In codimension one the anchor is a subbundle, so

$$
(\textstyle\bigwedge^2\mathcal K)^{**}\simeq\mathcal F,
\qquad
\bigwedge^2\mathcal K\longrightarrow\mathcal F
\xrightarrow{\ \iota_a\Omega\ }\Omega^2_{\mathcal Y}.
\tag{20}
$$

These identities use a fixed volume form $\Omega$. They can be checked on étale smooth charts and extended reflexively.

For local frames $v_i=a(e_i)$ of the anchored line, set $d_i=\operatorname{div}_{\Omega}(v_i)$. If $e_j=g_{ij}e_i$, then

$$
d_j=g_{ij}d_i+v_i(g_{ij}),
\qquad v_i(g_{ij})\in\mathcal I_a.
$$

Therefore their residues give a well-defined global section

$$
\delta_a\in H^0\left(Z,\mathcal F^*|_Z\right).
\tag{21}
$$

If $\delta_a=0$, the local divergence forms lift through the image in (19). The same Čech partial-connection construction as in [the Atiyah-square argument](regular-foliation-atiyah-square-obstruction.md#the-partial-atiyah-lift) then lifts $c_1(\mathcal F)$ to $\gamma\in H^1(\mathcal Y,\mathcal K)$. By (20), its square maps through

$$
H^2(\mathcal Y,\mathcal F)
=H^2(\mathcal Y,\mathcal L^{-1})=0.
$$

Hence $c_1(\mathcal F)^2=0$ in $H^2(\mathcal Y,\Omega^2_{\mathcal Y})$. Cup product with the first Chern class of an ample Cartier divisor $H$ on $Y$, followed by the trace, contradicts

$$
c_1(\mathcal F)^2\cdot\pi^*H
=\left(\frac tr\right)^2D^2H>0.
\tag{22}
$$

Intersection numbers agree because $\pi$ has generic degree one and (17) identifies an actual power with a coarse Cartier line bundle. Thus

$$
\boxed{\delta_a\ne0.}
\tag{23}
$$

In particular, a nowhere-zero such vector field on the canonical stack is impossible. More generally, any proposed Weil-twisted vector field must have a zero scheme carrying a nonzero divergence residue. Vanishing of the divergence merely on the reduced zero set would not suffice: (21) uses its full scheme structure.

The scalar theorem holds without the quotient hypothesis. The stack argument does not: no smooth canonical stack over an arbitrary nonquotient isolated canonical point is assumed here.

## A realized local obstruction

Take the isolated quotient germ

$$
V=\mathbf A^3/\mu_3,
\qquad
\zeta\cdot(x,y,z)=(\zeta x,\zeta y,\zeta z).
\tag{24}
$$

Its canonical stack is $[\mathbf A^3/\mu_3]$. The determinant of the tangent representation is one. This is a $\mathbf Q$-factorial Gorenstein canonical singularity admitting a projective crepant resolution: it is the affine cone over $(\mathbf P^2,\mathcal O(3))$, and contracting the zero section of $\operatorname{Tot}\mathcal O_{\mathbf P^2}(-3)$ resolves the cone. The canonical bundle of this total space is the pullback of $K_{\mathbf P^2}\otimes\mathcal O(3)$ and is trivial. The nontrivial characters give non-Cartier Weil classes of index three; the character description of the class group is also [Geraschenko–Satriano, Proposition 5.8](https://www.math.uwaterloo.ca/~msatrian/papers/torus-quotients.pdf#page=21).

First let $\mathcal L$ have fiber character $\zeta^{-1}$. The constant tensor $\partial_x\otimes\ell$ is invariant in $T\otimes\mathcal L$. Likewise $dx\otimes\ell^{-1}$ is invariant in $\Omega^1\otimes\mathcal L^{-1}$, and their pairing is $1$. Taking invariants gives a local pairing of the corresponding reflexive Weil-twisted sheaves on $V$ whose value is a unit at the isolated singular point.

Thus the local statement that every vector–one-form pairing vanishes at an isolated klt point, used for [Cartier occupied forms](null-form-koszul-isolated-defect.md#pairing-at-an-isolated-klt-point), is false after opposite non-Cartier twists are allowed. Local trivialization of the twist was essential to that argument. This example has a regular anchored line on the stack and an isolated singular point on its coarse space.

There is also a local model for the nonzero residue in (23). Give $\mathcal L$ fiber character $\zeta$ and take

$$
v=(x^2\partial_x+y^2\partial_y+z^2\partial_z)\otimes\ell.
\tag{25}
$$

Its coefficient functions transform by $\zeta^2$, matching the fiber action on $T\otimes\mathcal L$, so it is equivariant. Its stack zero ideal is $(x^2,y^2,z^2)$ and its divergence residue is

$$
\delta_v=2(x+y+z)\ell
\pmod{(x^2,y^2,z^2)}\ne0.
\tag{26}
$$

This residue vanishes on the reduced origin but not on the zero scheme. The vector field has no divisorial zero. It therefore realizes the local scheme-theoretic defect that the scalar vanishing theorem cannot remove by itself.

These are local models, not global examples of the endpoint (1). They disprove the attempted local extension and exhibit the surviving defect; they do not construct a global Weil-twisted form.

## Remaining determinant gap

The [null tensor conversion criterion](null-tensor-form-conversion.md) can produce a saturated tangent flag whose determinant is only a Weil class. The new theorem removes the scalar cohomology obstruction for every such twist that satisfies the positive-ray relation (3). For quotient endpoints it also excludes the possibility that its anchored line is regular on the canonical stack, and forces the explicit nonzero section (21) in the remaining case.

It does not yet make the determinant Cartier, eliminate a nonzero divergence residue, or establish the required Koszul acyclicity for the Weil-twisted differential terms. The local example (24) shows why isolated-point exclusion cannot be recovered merely by reusing the Cartier pairing lemma. A numerically trivial torsion Weil determinant, which need not give an untwisted differential form on $Y$, also lies outside the positive-ray hypothesis (3).

Consequently the non-Cartier bridge in the form-free endpoint remains incomplete. The new completed step is (4), with all singular correction terms accounted for; the remaining quotient-stack obstruction is the actual section (21), whose nontrivial local behavior is realized by (25)–(26).
