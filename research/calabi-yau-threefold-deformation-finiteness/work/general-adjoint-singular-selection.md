# Adjoint selection with a controlled singular locus

Date: 2026-10-25. Status: a complete proposed argument extending rational Chern-null selection beyond terminal targets and small resolutions, including a negative-Euler theorem with singular curves. The new deduction awaits independent review. It does not prove unrestricted deformation finiteness.

Continuation: [dual-ideal selection](general-dual-ideal-singular-selection.md) transfers the fixed adjoint vanishing to an actual sheaf with a positive point correction. Under the same ample-section hypothesis, it covers every nonempty isolated hypersurface target at any virtual Euler number, isolated complete-intersection targets of embedding dimension at most five with nonpositive virtual Euler number, and the zero-Euler curve case within that embedding-dimension bound when a point has embedding dimension exactly five.

Further continuation: [reflexive duality](general-reflexive-duality-selection.md) proves higher-cohomology vanishing without complete-intersection or embedding-dimension assumptions and replaces the virtual-Euler sign by a nonnegative local Ext defect in a paired Euler identity. The [local symmetric-defect criterion](general-local-symmetric-defect-selection.md) supplies cubic normalized growth for suitable surface cones and records an actual elliptic curve with identically zero dual-ideal correction.

## Result

Let \(Y\) be a normal projective Gorenstein Calabi–Yau threefold with locally complete intersection singularities and a smooth strict projective crepant resolution

\[
f:X\longrightarrow Y.
\]

The resolution may have exceptional divisors. In particular, \(Y\) is canonical, and its singular set has dimension at most one. Put

\[
c_Y(D)=c_2(X)f^*D,\qquad
\eta_Y=\int_Yc_3^{\rm vir}(Y).
\tag{1}
\]

Let \(\beta\) be a nef class of numerical dimension two with \(c_Y(\beta)=0\), let \(W\) be its minimal rational linear envelope, and assume that \(\beta|_S\) is ample for a general sufficiently ample Cartier surface \(S\). This surface avoids the finitely many exceptional singular strata and meets the singular curves transversely; it may have Du Val singularities.

**Theorem.** Rational nef Chern-zero classes span \(W\) in either of the following cases:

* The singular set is finite, every singularity is a hypersurface singularity, and \(\eta_Y\ne0\).
* Every singularity has embedding dimension at most five and \(\eta_Y<0\).

All selected classes annihilate every \(\beta\)-null curve and retain the equations from any preceding smooth null-flop history. If \(\beta^2W=0\), a nonzero selected class gives a fibration under the accepted numerical-semiampleness input, and this fibration transports through that history.

No log-canonicity hypothesis is imposed on a cotangent projectivization or Grassmannian. No deformation to nodes or smoothing of \(Y\) is required. The second case allows singular curves, monodromy of their transverse ADE fibers, and isolated codimension-two complete-intersection germs, subject to the embedding-dimension bound. In particular, the result applies to nonterminal canonical targets with crepant exceptional divisors under the stated sign and ample-section conditions.

The mechanism is a fixed adjoint ideal on an actual five-dimensional auxiliary space. Its quotient is supported over the singular locus and has dimension at most four. The existing singular-curve annihilation makes its Euler characteristic independent of the twisting classes in \(W\), and its symmetric-degree growth is lower order than the third-Chern term. The [exact normalized nodal argument](general-nodal-grassmann-selection.md) remains stronger when \(\eta_Y=0\); the error estimate here does not replace its positive normalization calculation.

## An adjoint ideal with controlled support

Let \(\pi:V\to Y\) be an integral projective Gorenstein fivefold with a relatively ample line bundle \(\mathcal O_V(\theta)\), satisfying

\[
\omega_V\simeq\mathcal O_V(-3\theta).
\tag{2}
\]

Assume that \(V\) is smooth over \(Y_{\rm reg}\). Take a projective resolution \(q:Z\to V\) which is an isomorphism there. Proper duality gives a trace map \(q_*\omega_Z\to\omega_V\); it is the identity on the common smooth open set and is injective because its source is torsion-free. See the construction of this trace in [Stacks Project, Section 48.7](https://stacks.math.columbia.edu/tag/0AWG). Thus

\[
q_*\omega_Z=\mathcal J_V\otimes\omega_V
\quad\text{for a coherent ideal}\quad
0\ne\mathcal J_V\subseteq\mathcal O_V.
\tag{3}
\]

This description also applies when \(V\) is not normal. The resolution factors through its finite normalization, and the trace into its invertible dualizing sheaf remains injective. The ideal equals \(\mathcal O_V\) over \(Y_{\rm reg}\), so

\[
\operatorname{Supp}(\mathcal O_V/\mathcal J_V)
\subseteq\pi^{-1}(\operatorname{Sing}Y).
\tag{4}
\]

Grauert–Riemenschneider vanishing gives \(R^iq_*\omega_Z=0\) for \(i>0\); the case of zero boundary in [Fujino, Proposition 1.11](https://www.math.kyoto-u.ac.jp/~fujino/Higher.pdf#page=6) is precisely this statement. Combining it with (2), the projection formula gives

\[
Rq_*\mathcal O_Z\bigl(K_Z+(m+3)q^*\theta\bigr)
=\mathcal J_V(m\theta).
\tag{5}
\]

For \(m\ge0\), smooth Kawamata–Viehweg vanishing implies

\[
R^i\pi_*\mathcal J_V(m\theta)=0\qquad(i>0).
\tag{6}
\]

For completeness, add \(k\pi^*H\) with \(H\) ample on \(Y\) and \(k\) sufficiently large. The divisor \((m+3)\theta+k\pi^*H\) is ample on \(V\), so its pullback to \(Z\) is nef and big. Kawamata–Viehweg vanishing on \(Z\), (5), and Serre vanishing on \(Y\) prove (6). This argument requires no singularity classification for \(V\).

Suppose that the whole inverse image in (4) has dimension at most \(d\). The Euler characteristic

\[
P_V(m)=\chi\bigl(V,(\mathcal O_V/\mathcal J_V)(m\theta)\bigr)
\tag{7}
\]

is a polynomial of degree at most \(d\). This is the Euler polynomial of a fixed coherent sheaf of support dimension at most \(d\), valid even if \(\theta\) is only relatively ample. For an isolated bad locus, twisting by any \(\pi^*L\) leaves (7) unchanged because \(L\) is trivial near each singular point. More generally, suppose the bad locus maps into finitely many curves and points, and \(LC_i=0\) for every such curve. Riemann–Roch and the projection formula then give the same independence: after pushing to \(Y\), the difference produced by \(e^{c_1(L)}-1\) pairs \(L\) only with a one-cycle supported on those curves. Higher powers of \(c_1(L)\) do not contribute on that support. This also handles infinitesimal thickenings. Consequently

\[
P_V(m)=O(m^d),
\tag{8}
\]

uniformly in every twisting class \(L\) annihilating those curves. The ideal and its support are fixed before \(m\) varies.

## The cotangent space

Suppose every singularity of \(Y\) has embedding dimension at most five. Set

\[
V_-=\mathbb P_Y(\Omega_Y^1),\qquad
\theta=\mathcal O_{V_-}(1).
\tag{9}
\]

Locally write the cotangent presentation as \([M\to V_0]\), where \(M\) has rank \(c\le2\) and \(V_0\) has rank \(3+c\). Inside \(\mathbb P_Y(V_0)\), the space (9) is cut out by the \(c\) tautological equations induced by \(M\). Away from the singular set it is a smooth \(\mathbb P^2\)-bundle. At a singular point its fiber is \(\mathbb P^{e_p-1}\), where \(e_p\le5\) is the embedding dimension. At a general point of each singular curve the germ is transversely Du Val, hence has embedding dimension four. Therefore the inverse image of each singular curve has dimension four, and the fibers over the finitely many remaining points have dimension at most four. The entire bad inverse image has dimension at most four.

The ambient space is Cohen–Macaulay, and a component of the zero scheme must have dimension at least five. Since the whole bad inverse image has dimension at most four, every component meets the smooth \(\mathbb P^2\)-bundle locus. That locus is irreducible. The defining equations therefore have the expected codimension, form a regular sequence, and give an integral locally complete intersection fivefold. Adjunction yields

\[
\omega_{V_-}
\simeq\pi^*\bigl(\omega_Y\otimes\det\Omega_Y^{\rm vir}\bigr)
\otimes\mathcal O_{V_-}(-3\theta)
\simeq\mathcal O_{V_-}(-3\theta).
\tag{10}
\]

The relative Koszul sequence has terms

\[
\bigwedge^i M\otimes\mathcal O(m-i),\qquad0\le i\le c.
\]

They have no positive relative cohomology for \(m\ge0\), because \(c\le2\). It follows that

\[
M_m^-:=\pi_*\mathcal O_{V_-}(m\theta)
=\operatorname{Sym}^m\Omega_Y^1,
\qquad R^i\pi_*\mathcal O_{V_-}(m\theta)=0\quad(i>0).
\tag{11}
\]

Pushing the Koszul complex also gives a finite locally free resolution of \(M_m^-\). Its perfect class is \(\operatorname{Sym}^m[\Omega_Y^{\rm vir}]\). Define the actual adjoint subsheaf

\[
A_m^-:=\pi_*\mathcal J_{V_-}(m\theta)\subseteq M_m^-.
\tag{12}
\]

Equations (6), (8), and (11) show that its Euler characteristic differs from the virtual symmetric-cotangent Euler characteristic by \(O(m^4)\), for twisting classes annihilating the singular curves. If the singular set is finite and all singularities are hypersurfaces, the bad inverse image has dimension at most three, improving this to \(O(m^3)\).

## The rank-two quotient space

Now suppose that the singular set is finite and every singularity is a hypersurface singularity. Set

\[
V_+=\operatorname{Gr}_Y(\Omega_Y^1,2),
\qquad \theta=\det Q.
\tag{13}
\]

In a local presentation \([M\to V_0]\) of ranks one and four, this is the zero scheme of the rank-two bundle \(Q\otimes M^*\) on \(\operatorname{Gr}_Y(V_0,2)\). Its fiber over a singular point is \(\operatorname{Gr}(2,4)\), of dimension four. The same dimension argument as above proves that it is integral and locally a complete intersection of the expected dimension five. It need not be normal or semi-log-canonical. Adjunction nevertheless gives

\[
\omega_{V_+}
\simeq\pi^*\bigl(\omega_Y\otimes(\det\Omega_Y^{\rm vir})^2\bigr)
\otimes\mathcal O_{V_+}(-3\theta)
\simeq\mathcal O_{V_+}(-3\theta).
\tag{14}
\]

For \(m\ge1\), the acyclic relative Grassmannian Koszul terms give

\[
M_m^+:=\pi_*\mathcal O_{V_+}(m\theta),\qquad
R^i\pi_*\mathcal O_{V_+}(m\theta)=0\quad(i>0),
\tag{15}
\]

and the local free resolution

\[
0\to\mathbb S_{(m-1,m-1)}V_0\otimes M^2
\to\mathbb S_{(m,m-1)}V_0\otimes M
\to\mathbb S_{(m,m)}V_0\to M_m^+\to0.
\tag{16}
\]

Its perfect class is \(\mathbb S_{(m,m)}[\Omega_Y^{\rm vir}]\), and its restriction to \(Y_{\rm reg}\) is \(\operatorname{Sym}^mT_Y\), using the trivial canonical bundle. Put

\[
A_m^+:=\pi_*\mathcal J_{V_+}(m\theta)\subseteq M_m^+.
\tag{17}
\]

The quotient correction in its Euler characteristic is \(O(m^4)\), again independent of \(L\). This sheaf is different from the full normalized pushforward used for the nodal Euler-zero theorem. In particular, replacing that sheaf by (17) need not preserve the positive node correction.

## Virtual Euler estimate

The virtual second-Chern functional agrees with the crepant one:

\[
c_2^{\rm vir}(Y)D=c_2(X)f^*D
\qquad(D\text{ Cartier}).
\tag{18}
\]

Indeed, rationality of canonical singularities and the projection formula identify \(\chi(Y,\mathcal O_Y(D))\) with \(\chi(X,\mathcal O_X(f^*D))\). Locally complete intersection Riemann–Roch on \(Y\), with trivial virtual determinant, gives \(D^3/6+c_2^{\rm vir}(Y)D/12\); smooth Riemann–Roch on \(X\) gives the same expression with \(c_2(X)f^*D\). This proves (18), including when singular curves are present. In particular, the virtual functional vanishes on \(W\).

The established [positive singular-curve correction](general-canonical-null-selection.md#the-singular-curve-correction) also gives

\[
c_Y(\beta)=0\quad\Longrightarrow\quad
\beta C_i=0\text{ for every singular curve }C_i.
\tag{18a}
\]

Each curve equation is rational, so every class in \(W\) annihilates all these curves. Thus the twisting-independence required in (8) holds on the entire rational envelope, without an additional hypothesis.

Let

\[
r_m=\binom{m+2}{2},\qquad
B_m=\frac{m(m+3)(2m+3)}{120}.
\]

The rank-three character formulas and locally complete intersection Riemann–Roch give

\[
\frac{\chi(Y,M_m^{\pm}\otimes L)}{r_m}
=\frac{L^3}{6}
+\frac{1-m(m+3)}{12}c_2^{\rm vir}(Y)L
\mathbin{\pm} B_m\eta_Y.
\tag{19}
\]

Here the minus sign refers to (11), and the plus sign to (16). For the latter, the universal rank-three Schur character through degree six is the character of the symmetric dual with trivial determinant, as in the [nodal Grassmannian calculation](general-nodal-grassmann-selection.md#exact-euler-characteristic). Applying (8) and dividing by \(r_m\) now gives, for \(L\in W\),

\[
\boxed{
\frac{\chi(Y,A_m^{\pm}\otimes L)}{r_m}
=\frac{L^3}{6}\mathbin{\pm}B_m\eta_Y+O(m^2).
}
\tag{20}
\]

For the cotangent construction on an isolated hypersurface target the error improves to \(O(m)\). No sign is imposed on the error in (20); only its degree matters.

For isolated hypersurface targets, the local Milnor and exceptional-fiber calculation already used in the [cotangent note](general-nodal-cotangent-selection.md#the-general-cotangent-criterion) gives

\[
\eta_Y=c_3(X)-\sum_{p\in\operatorname{Sing}Y}
\bigl(\mu_p+e(f^{-1}(p))-1\bigr).
\tag{21}
\]

This requires no global smoothing. In particular, if \(c_3(X)=0\), the singular set is nonempty and each exceptional fiber has Euler characteristic at least one, then \(\eta_Y<0\). The theorem itself uses the intrinsic definition (1), so it does not assume any exceptional-fiber classification.

## Vanishing near the real class

Take Cartier classes

\[
L_j=t_j\beta+\delta_j,\qquad
t_j\to\infty,\qquad \delta_j\text{ bounded},
\qquad m_j=o(t_j).
\tag{22}
\]

For either available auxiliary space, let \(H=[S]\). Choose fixed positive integers \(a,b\) such that \(\theta+a\pi^*H\) and every \(\delta_j+bH\) are ample, and set \(g_j=a(m_j+3)+b\). On its resolution, the relevant adjoint difference is the pullback of

\[
(m_j+3)\theta+\pi^*(L_j+g_jH)
=(m_j+3)(\theta+a\pi^*H)+\pi^*(L_j+bH).
\tag{23}
\]

This is ample on the auxiliary space, hence nef and big after pullback. Equations (5)–(6) and smooth Kawamata–Viehweg vanishing give

\[
H^q(Y,A_{m_j}^{\pm}(L_j+g_jH))=0\qquad(q>0).
\tag{24}
\]

The restriction argument also works when \(S\) meets singular curves. Let \(V_S=\pi^{-1}S\) and \(Z_S=q^{-1}V_S\). Choose \(S\) general for the fixed resolution. Bertini makes \(Z_S\) smooth. No exceptional divisor maps into this chosen section, and the same bad-fiber dimension argument makes \(V_S\) integral of dimension four. Thus \(q_S:Z_S\to V_S\) is a resolution. Pushing

\[
0\to\omega_Z\to\omega_Z(Z_S)\to\omega_{Z_S}\to0
\]

and using Grauert–Riemenschneider vanishing and adjunction shows that

\[
\mathcal J_V|_{V_S}=\mathcal J_{V_S},\qquad
\omega_{V_S}=\mathcal O_{V_S}(-3\theta+\pi_S^*H|_S).
\tag{24a}
\]

The relative vanishing (6), also after twists from \(Y\), identifies the restriction of \(A_m^{\pm}\) to \(S\) with \((\pi_S)_*\mathcal J_{V_S}(m\theta)\). Consequently the successive layers on \(g_jS\) are this fixed adjoint pushforward, twisted by \((L_j+kH)|_S\), \(1\le k\le g_j\). On \(Z_S\), their adjoint difference is the pullback of

\[
(m_j+3)\theta+\pi_S^*(L_j+(k-1)H)|_S.
\]

After subtracting the ample block \((m_j+3)(\theta+a\pi_S^*H)\), the worst remaining base term is

\[
(L_j-a(m_j+3)H)|_S,
\]

which is ample for large \(j\), because \(\beta|_S\) is ample and \(m_j=o(t_j)\). Its total pullback is nef and big, so smooth Kawamata–Viehweg vanishing on \(Z_S\), followed by Grauert–Riemenschneider vanishing, kills positive cohomology of all layers. This does not require the possibly singular surface \(S\) or its cotangent auxiliary space to be smooth. The thickening exact sequence consequently yields

\[
H^q(Y,A_{m_j}^{\pm}\otimes L_j)=0
\qquad(q\ge2,\ j\gg0).
\tag{25}
\]

## Section obstruction without smallness

A nonzero section of \(A_m^{\pm}\otimes L\) restricts to a nonzero symmetric tangent or cotangent tensor on \(Y_{\rm reg}\). Pull it to \(X\). Some effective integral exceptional divisor \(E_m\) clears all divisorial poles. The [tensor-determinant argument](general-orbifold-euler-selection.md#a-tensor-section-forces-pseudoeffectivity-downstairs), using \(T_X\simeq\Omega_X^2\) and Campana–Păun positivity for quotient cotangent tensors, shows that

\[
f^*L+E_m\text{ is pseudoeffective on }X.
\tag{26}
\]

One must descend (26) without assuming \(Y\) is \(\mathbb Q\)-factorial. The following elementary argument does so for the Cartier class \(L\).

Choose ample Cartier classes \(H\) on \(Y\) and \(A\) on \(X\). Since \(f^*H\) is big, for some integer \(c>0\) there is an effective rational divisor \(G\) with

\[
cf^*H\sim_{\mathbb Q}A+G.
\]

For every positive rational \(\epsilon\), (26) implies that

\[
f^*(L+\epsilon cH)+E_m
=(f^*L+E_m+\epsilon A)+\epsilon G
\]

is big. Normality gives \(f_*\mathcal O_X(kE_m)=\mathcal O_Y\) for every integer \(k\ge0\): a rational function with poles only along exceptional divisors has no divisorial pole on \(Y\), and therefore extends. Sections of sufficiently divisible multiples of the displayed divisor are consequently exactly the sections of the corresponding multiples of \(L+\epsilon cH\) on \(Y\). Thus \(L+\epsilon cH\) is big. Letting \(\epsilon\downarrow0\) proves that \(L\) is pseudoeffective.

Therefore, for every nonpseudoeffective Cartier class,

\[
H^0(Y,A_m^{\pm}\otimes L)=0.
\tag{27}
\]

This proof does not use numerical pushforward of arbitrary Weil divisor classes on the singular target.

## Rational selection

Let \(W_0\) be the rational span of the rational pseudoeffective classes in \(W\). If \(W_0\ne W\), then \(\beta\notin W_0\) by minimality. Bounded-error lattice rounding in \(W\) supplies (22) with \(L_j\notin W_0\) for large \(j\); these classes are not pseudoeffective.

Choose the sign in (20) so that its virtual Euler term is positive, and put \(m_j=\lfloor t_j^{3/4}\rfloor\). This is available for either nonzero sign in the hypersurface case and for negative \(\eta_Y\) in the embedding-dimension-five case. Equations (25) and (27) give \(\chi(Y,A_{m_j}^{\pm}\otimes L_j)\le0\). But (20) says

\[
\frac{\chi(Y,A_{m_j}^{\pm}\otimes L_j)}{r_{m_j}}
=O(t_j^2)+B_{m_j}|\eta_Y|+O(t_j^{3/2})>0
\tag{28}
\]

for large \(j\), since the middle term has order \(t_j^{9/4}\). This is a contradiction. Rational pseudoeffective classes span \(W\).

Pull the spanning classes to \(X\). Equation (18) makes their Chern degrees zero, and their span is the minimal rational envelope of \(f^*\beta\). The established [integral small-fixed-part selection](general-rank-two-null-selection.md#small-fixed-part-for-a-pseudoeffective-integral-class) gives a rational nef span there. Every selected class remains in \(f^*W\), so it descends nef to \(Y\). Every original null-curve equation is rational and vanishes on \(\beta\), hence on \(W\). Tangency and the existing [retained-constraint transport](general-orbifold-euler-selection.md#smooth-selection-and-retained-null-constraint) prove the rest of the theorem.

## Remaining boundary

The construction replaces a singularity-type requirement on the auxiliary space by a bound on the dimension of the fixed bad-fiber support. It covers nonterminal isolated hypersurfaces at either nonzero virtual-Euler sign, and the negative-Euler part of the stated complete-intersection class even with singular curves. The use of an adjoint subsheaf loses the exact sign information needed at \(\eta_Y=0\).

At embedding dimension at least six, the cotangent fiber can already have dimension at least five, and the expected fivefold may acquire a vertical component. For the rank-two quotient construction, embedding dimension five gives a Grassmannian fiber of dimension six; even a hypersurface singular curve gives a five-dimensional vertical locus. The dimension and regular-sequence arguments used for that positive-sign construction no longer apply in those ranges. Singular-curve annihilation does remove the twisting dependence for the negative-sign construction, but it does not remove these higher-dimensional components. None of the excluded cases is included by an asymptotic error assertion here.

The ample-section condition, actual nef attainment, remaining canonical-target selection, uniform primitive volume and finiteness of ordinary smooth birational models remain open. The actual virtual-Euler-zero obstruction to universal deformation of small contractions is recorded separately in [the small-contraction deformation note](general-small-contraction-deformation.md).
