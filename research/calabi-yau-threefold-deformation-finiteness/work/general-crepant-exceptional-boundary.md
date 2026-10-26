# Crepant exceptional boundary

Date: 2026-10-27. Status: a new one-component theorem, a conditional extension criterion for a simple normal crossing exceptional fiber, and two residue constraints. The deductions await independent mathematical review. The general reducible or singular partial-extraction case remains open.

This continues the [actual logarithmic connection argument](general-crepant-logarithmic-connection.md). The one-component theorem below now uses only cotangent depth. All connections in the subsequent pole argument are algebraic. The geometric application concerns isolated complex Gorenstein canonical threefold germs admitting a smooth projective crepant resolution.

## Result

Let \(f:Y\to(X,x)\) be such a resolution of a singular germ, and put \(U=X\setminus\{x\}\). Suppose that

\[
\Omega_X^{[1]}\text{ is MCM}.
\tag{EB1}
\]

If \(f\) has exactly one exceptional prime divisor, then its reduced exceptional fiber is smooth and

\[
\boxed{
(X,x)\simeq(\mathbf C^3/\mu_3,0),
\qquad
\zeta(u,v,w)=(\zeta u,\zeta v,\zeta w).
}
\tag{EB2}
\]

The isomorphism is analytic and also identifies the completed local rings. Smoothness or normality of the exceptional divisor is not assumed. Possible additional curve components of the fiber are excluded in the proof.

Consequently, any nonquotient germ with MCM reflexive cotangent module and a smooth projective crepant resolution has at least two exceptional prime divisors. With no exceptional prime, the Q-factorial pushforward argument below would make every line bundle on the resolution torsion over the local base, contradicting relative ampleness. Neither a tangent connection nor vanishing of a higher tensor defect is needed for this conclusion.

For a reduced simple normal crossing exceptional fiber \(E=\sum_iD_i\), the second result is conditional. Write

\[
F=T_Y(-\log E),\qquad A_i=F|_{D_i},\qquad B_i=(E-D_i)|_{D_i}.
\tag{EB3}
\]

If each \(D_i\) has an ample polarization \(H_i\) for which

\[
d_i:=(-E|_{D_i})\cdot H_i>0,
\qquad
\mu_{\max,H_i}(A_i)-2\mu_{\min,H_i}(A_i)<d_i,
\tag{EB4}
\]

then every connection on \(T_{Y\setminus E}\) extends uniquely to a logarithmic connection on \(F\). A sufficient condition for (EB4) is that every \(T_{D_i}(-\log B_i)\) be generically ample for some \(H_i\). This positivity has not been established for arbitrary crepant fibers.

## Integral exceptional fiber

We first reduce (EB1) with one exceptional prime to the ordinary blow-up of the singular point.

The [cotangent-depth theorem](general-cotangent-picard.md) makes \((X,x)\) analytically Q-factorial, hence also Q-factorial over its algebraic local ring. Work over that local ring. Every line bundle on \(Y\), represented by a Cartier divisor, has a positive multiple linearly equivalent to an exceptional divisor: push the divisor down to \(X\), make a multiple Cartier, and use that a Cartier divisor over a local base is principal. With one exceptional prime \(D\), this gives

\[
\operatorname{Pic}(Y)\otimes\mathbf Q=\mathbf Q[D].
\tag{EB5}
\]

An effective exceptional divisor cannot be relatively nef, by the negativity lemma. A relatively ample line bundle in (EB5) therefore has negative coefficient of \(D\). Thus \(-D\) is \(f\)-ample. A contracted curve not contained in \(D\) would have nonnegative intersection with the effective Cartier divisor \(D\), contradicting this ampleness. Hence

\[
f^{-1}(x)_{\mathrm{red}}=D,
\qquad -D\text{ is }f\text{-ample}.
\tag{EB6}
\]

Every crepant divisorial valuation over \(X\) already occurs as a divisor on \(Y\): a divisor exceptional over the smooth variety \(Y\) has strictly positive discrepancy, which is unchanged over \(X\). There is therefore exactly one crepant divisorial valuation over \(x\).

The [first-defect identity](general-canonical-defect-cost.md#the-first-defect-is-the-deformation-dimension) gives \(T^1_X=0\). A singular isolated complete intersection has \(T^1_X\ne0\), since its minimal Jacobian presentation has all entries in the maximal ideal. Thus \(X\) is not a complete intersection. In particular it is not a hypersurface.

The ordinary blow-up

\[
g:Z=\operatorname{Bl}_xX\longrightarrow X
\tag{EB7}
\]

is crepant and Gorenstein canonical for a non-hypersurface Gorenstein canonical threefold germ; see [Liu, Theorem 2.19, citing Kollár–Mori, Theorems 5.34–5.35](https://arxiv.org/pdf/2512.05429). Its exceptional Cartier divisor has the sole valuation \(\operatorname{ord}_D\), so it equals \(aD_Z\) for an integer \(a>0\). The line bundle \(\mathcal O_Z(-aD_Z)\) is relatively ample.

For a positive integer \(m\), normality identifies both pushforwards with the same valuation ideal:

\[
\begin{aligned}
g_*\mathcal O_Z(-maD_Z)
&=\{h\in\mathcal O_X:\operatorname{ord}_D(h)\ge ma\}\\
&=f_*\mathcal O_Y(-maD).
\end{aligned}
\tag{EB8}
\]

The pole-free condition at nonexceptional divisors is the same on both models. Taking relative Proj of the common graded algebra in (EB8), using the two relatively ample line bundles, gives

\[
\boxed{Y\simeq\operatorname{Bl}_xX.}
\tag{EB9}
\]

The Cartier exceptional scheme of this ordinary blow-up is in fact reduced. Relative Kawamata–Viehweg vanishing gives

\[
R^1f_*\mathcal O_Y(-2D)=0,
\qquad
H^{>0}(D,\mathcal O_D)=0.
\tag{EB9a}
\]

The second assertion follows from the sequence for \(D\), relative vanishing for \(\mathcal O_Y(-D)\), and rationality of \(X\). Connectedness gives \(\chi(\mathcal O_D)=1\). Adjunction identifies \(\mathcal O_D(-D)=\omega_D^{-1}\), and surface Riemann–Roch for this Cartier divisor in a smooth threefold gives

\[
\chi(\omega_D^{-1})=1+K_D^2=1+D^3>0.
\tag{EB9b}
\]

Since \(H^2(D,\omega_D^{-1})=H^0(D,\omega_D^2)^*=0\), there is a nonzero section of \(\omega_D^{-1}\). The exact sequence

\[
0\longrightarrow\mathcal O_Y(-2D)
\longrightarrow\mathcal O_Y(-D)
\longrightarrow\mathcal O_D(-D)\longrightarrow0
\tag{EB9c}
\]

and (EB9a) lift it to a function with valuation exactly one along \(D\). This function lies in \(\mathfrak m_x\), so \(a=\operatorname{ord}_D(\mathfrak m_x)=1\). Hence the exceptional Cartier scheme is the integral surface \(D\) itself.

This conclusion uses smoothness of the given resolution. Extracting one divisor from a resolution with several crepant divisors produces a different situation, discussed below.

## Local deformation bound

Here is the local input concerning integral exceptional surfaces. In the non-complete-intersection case, the proof of [Gross, Theorem 5.2 and Lemma 5.6](https://arxiv.org/pdf/alg-geom/9506022) applies to a smooth ordinary blow-up with integral exceptional divisor \(D\). It gives a rational normal del Pezzo surface or a nonnormal del Pezzo surface of degree seven, and

\[
H^2(D,T_D\otimes\omega_D^{-n})
=H^2(D,\Omega_D^1\otimes\omega_D^{-n})=0
\quad(n\ge0).
\tag{EB10}
\]

Such \(D\) is smoothable. Its Jacobian singular scheme is either finite, or generically a reduced rational double curve with only zero-dimensional additional structure. These are local inputs from the cited proof. The nonnormal degree computation also localizes: Riemann–Roch with support on the proper Cartier divisor gives

\[
\chi(\mathcal O_D)=\frac{D^3}{6}+\frac{c_2(Y)D}{12}=1.
\tag{EB11}
\]

Relative vanishing gives \(H^{>0}(D,\mathcal O_D)=0\). Thus the compact ambient Calabi–Yau assumed in Gross's global smoothing theorem is unnecessary for this calculation. We use the local surface and cohomology statements here.

We derive the useful bound

\[
\boxed{\dim T^1_X\ge \dim\operatorname{Ext}^1_D(\Omega_D^1,\mathcal O_D).}
\tag{EB12}
\]

Let \(J\subset D\) be the Jacobian singular scheme and put \(N=\mathcal O_D(D)=\omega_D\). The tangent sequence has the exact form

\[
0\longrightarrow T_D\longrightarrow T_Y|_D
\longrightarrow\mathcal I_J\otimes\omega_D\longrightarrow0.
\tag{EB13}
\]

The Jacobian ideal in (EB13) matters when \(D\) is singular. For every \(n\ge0\),

\[
H^1(D,\mathcal O_J\otimes\omega_D^{-n})=0.
\tag{EB14}
\]

For a normal \(D\), the support is finite. In the nonnormal case there is a surjection \(\mathcal O_J\to\mathcal O_\ell\), with zero-dimensional kernel, where \(\ell\simeq\mathbf P^1\) is the double curve. The restriction of \(\omega_D^{-1}\) to \(\ell\) has positive degree, so (EB14) follows from \(H^1(\mathbf P^1,\mathcal O(b))=0\) for \(b\ge0\).

Serre duality and anti-ampleness give \(H^2(D,\omega_D^{-n})=0\). Applying this and (EB14) to the Jacobian ideal sequence gives

\[
H^2(D,\mathcal I_J\otimes\omega_D^{-n})=0.
\tag{EB15}
\]

Twist (EB13) by \(\omega_D^{-(n+1)}\) and use (EB10). We obtain

\[
H^2\bigl(D,T_Y|_D\otimes\omega_D^{-(n+1)}\bigr)=0
\quad(n\ge0).
\tag{EB16}
\]

The powers of \(\mathcal I_D\) and of the pullback of the maximal ideal of \(x\) are cofinal. The successive quotients of the first filtration are \(\omega_D^{-n}\). Formal functions, followed by coherence over the local base, therefore gives

\[
H^2(Y,T_Y(-D))=0.
\tag{EB17}
\]

We also have the conormal sequence

\[
0\longrightarrow\omega_D^{-1}
\longrightarrow\Omega_Y^1|_D
\longrightarrow\Omega_D^1\longrightarrow0.
\tag{EB18}
\]

It is left exact because \(D\) is integral and generically smooth. Twisting by \(\omega_D^{-n}\), using (EB10), and passing to formal thickenings gives

\[
H^2(\widehat Y_D,\Omega_Y^1)=0.
\tag{EB19}
\]

Formal local duality on the smooth threefold, with \(K_Y\simeq\mathcal O_Y\) near the fiber, now yields

\[
H^1_D(Y,T_Y)=0.
\tag{EB20}
\]

Consequently the restriction map

\[
H^1(Y,T_Y)\hookrightarrow H^1(U,T_U)=T^1_X
\tag{EB21}
\]

is injective. Meanwhile (EB17) makes

\[
H^1(Y,T_Y)\longrightarrow H^1(D,T_Y|_D)
\tag{EB22}
\]

surjective. Dualizing (EB18) in the derived sense and using

\[
H^0(D,N)=H^1(D,N)=0
\tag{EB23}
\]

identifies

\[
\operatorname{Ext}^1_D(\Omega_D^1,\mathcal O_D)
\simeq H^1(D,T_Y|_D).
\tag{EB24}
\]

Equations (EB21)–(EB24) prove (EB12).

Under (EB1), \(T^1_X=0\), hence the abstract deformation space of \(D\) has zero tangent space. Since \(D\) is smoothable, it must already be smooth. It is a rational surface with normal bundle \(K_D\).

## Picard rank

The first cotangent module also determines this smooth surface. Let \(L\) be the link of \(x\). For a good resolution of an isolated rational threefold singularity, [Friedman–Laza, Proposition 3.1(v) and Remark 3.2](https://arxiv.org/pdf/2203.11738) give the link sequence and its dimension formula. Our resolution is good now that its sole reduced exceptional divisor is smooth. Thus

\[
0\longrightarrow\mathbf Q[D]
\longrightarrow H^2(Y,\mathbf Q)
\longrightarrow H^2(L,\mathbf Q)
\longrightarrow0,
\qquad
b_2(L)=b_2(D)-1.
\tag{EB24a}
\]

We spell out why the last group vanishes, using the full punctured Picard conclusion already proved in the [cotangent-depth theorem](general-cotangent-picard.md#result). On the inverse image of a sufficiently small Stein representative, rationality gives \(H^1(Y,\mathcal O_Y)=H^2(Y,\mathcal O_Y)=0\). The exponential sequence therefore identifies

\[
\operatorname{Pic}_{\mathrm{hol}}(Y)\simeq H^2(Y,\mathbf Z).
\tag{EB24b}
\]

Every rational class on the link is the restriction of a rational Chern class from \(Y\), by (EB24a). The corresponding line bundle restricts to a torsion holomorphic line bundle on a sufficiently small punctured neighborhood, by cotangent depth. Its rational Chern class is zero. Hence

\[
H^2(L,\mathbf Q)=0,
\qquad b_2(D)=1.
\tag{EB24c}
\]

A smooth projective rational surface of Picard rank one is \(\mathbf P^2\). Its normal bundle here is \(\mathcal O_{\mathbf P^2}(-3)\). The [formal-neighborhood and contraction argument](general-crepant-logarithmic-connection.md#quotient-germ) identifies the analytic and completed germs with the scalar quotient in (EB2). That argument starts from the plane and its normal bundle, so no connection assumption enters this last step. This proves the strengthened one-component theorem.

## Pole control along a crossing boundary

Assume now that \(Y\) is smooth, \(K_Y\) is trivial near a compact reduced simple normal crossing divisor \(E=\sum_iD_i\), and use (EB3). Restriction of the logarithmic tangent sequence gives

\[
0\longrightarrow\mathcal O_{D_i}
\longrightarrow A_i
\longrightarrow T_{D_i}(-\log B_i)
\longrightarrow0,
\qquad
\det A_i\simeq\mathcal O_{D_i}(-E).
\tag{EB25}
\]

The extension class is the logarithmic first Chern class of \(N_{D_i/Y}\). It can vanish even when the ordinary first Chern class does not.

Put

\[
G=\Omega_Y^1(\log E)\otimes\operatorname{End}F.
\tag{EB26}
\]

The quotient for the uniform pole filtration is

\[
G(kE)/G((k-1)E)
\simeq G|_E\otimes\mathcal O_E(kE).
\tag{EB27}
\]

Its restriction to \(D_i\) is

\[
A_i^*\otimes\operatorname{End}A_i
\otimes\mathcal O_{D_i}(kE).
\tag{EB28}
\]

In characteristic zero its maximal \(H_i\)-slope is

\[
\mu_{\max,H_i}(A_i)-2\mu_{\min,H_i}(A_i)-kd_i<0
\quad(k\ge1)
\tag{EB29}
\]

by (EB4). It therefore has no nonzero section. A section of the locally free sheaf in (EB27) on the reduced divisor \(E\) is determined by its restrictions to the components. Thus (EB27) has no global sections for any \(k\ge1\).

Induction and the algebraic filtered limit give

\[
H^0(Y,G(*E)/G)=0,
\qquad
H^1(Y,G)\hookrightarrow H^1(Y\setminus E,G).
\tag{EB30}
\]

The first group controls the difference of two connections, and the second controls the logarithmic Atiyah obstruction. Hence every given punctured connection extends uniquely. Uniform multiples \(kE\) are cofinal among all effective pole divisors supported on \(E\), so this also controls unequal pole orders on the components.

For the stated sufficient condition, set \(Q_i=T_{D_i}(-\log B_i)\). If \(\mu_{\min}(Q_i)>0\), the extension (EB25) gives

\[
\mu_{\min}(A_i)\ge0,
\qquad
\mu_{\max}(A_i)\le\mu_{\max}(Q_i)<\deg_{H_i}Q_i=d_i.
\tag{EB31}
\]

Here the strict inequality uses the fact that \(Q_i\) has rank two and both Harder–Narasimhan slopes are positive. Thus (EB4) follows. Strict positivity of \(\mu_{\min}(A_i)\) is unnecessary and need not hold.

For example, on \((\mathbf P^2,L)\) with one line, the ordinary normal Chern class becomes zero in \(H^1(\Omega_{\mathbf P^2}^1(\log L))\); the logarithmic extension may split. More generally, log Fano positivity alone does not imply the sufficient condition: \(T_{\mathbf P^2}(-\log(L_1+L_2))\simeq\mathcal O\oplus\mathcal O(1)\) for two transverse lines.

## Residue compatibility

Suppose that the extended logarithmic connection is torsion-free on \(F\) and preserves the ordinary nowhere-zero volume form on \(Y\setminus E\). Both properties extend as identities of logarithmic tensors from the dense open set. Let

\[
R_i=\operatorname{Res}_{D_i}(\nabla)\in H^0(D_i,\operatorname{End}A_i).
\tag{EB32}
\]

The logarithmic normal direction gives a canonical section \(e_i\) of \(A_i\). In local coordinates with \(D_i=(x_i=0)\), it is represented by \(x_i\partial_{x_i}\).

On a double stratum \(C=D_i\cap D_j\), the vectors \(e_i,e_j\) are independent. Evaluating zero torsion on the commuting logarithmic coordinate fields gives

\[
\boxed{R_i(e_j)=R_j(e_i)\quad\text{on }C.}
\tag{EB33}
\]

Volume preservation also gives

\[
\boxed{\operatorname{tr}R_i=1.}
\tag{EB34}
\]

Indeed, the determinant of a logarithmic coordinate frame is \(\prod x_i\) times an ordinary tangent determinant frame. Its determinant connection therefore has residue one along each component. This is the sign convention for the actual connection residue; the endomorphism used to absorb a sign in an Atiyah-class formula need not have the same sign.

If both \(R_i|_C\) and \(R_j|_C\) are scalar, (EB34) makes them \(\frac13I\). Equation (EB33) then contradicts independence of \(e_i,e_j\). Consequently

\[
\boxed{\text{Two components with scalar residues cannot meet.}}
\tag{EB35}
\]

If all residues are scalar and the exceptional fiber is connected, it has one component. The general connection construction does not yet imply scalar residues; (EB35) records the precise additional condition needed for this step.

## A rational-curve residue lemma

Let \(S\) be smooth, \(V\) a vector bundle, \(N\) a line bundle, and \(B\in H^0(S,\operatorname{End}V)\) an endomorphism with constant characteristic polynomial. Suppose the normalized ordinary Atiyah class satisfies

\[
a(V)=c_1(N)\otimes B.
\tag{EB36}
\]

Assume that a covering family of complete rational curves \(h:\mathbf P^1\to S\) satisfies \(n_h=\deg h^*N\ne0\). Then \(B\) is semisimple. On each eigenbundle \(V_\lambda\),

\[
B|_{V_\lambda}=\lambda I,
\qquad
h^*V_\lambda\simeq
\mathcal O_{\mathbf P^1}(\lambda n_h)^{\oplus\operatorname{rk}V_\lambda}.
\tag{EB37}
\]

To prove this, first take the generalized eigenbundle \(V_\lambda\), and split its pullback as \(\bigoplus_j\mathcal O(d_j)\). A bundle endomorphism is triangular with respect to increasing degree; its diagonal block for a fixed degree \(d\) is a constant matrix. Pulling back (EB36) and projecting to that block yields

\[
dI=n_h B_{dd}.
\tag{EB38}
\]

Every eigenvalue of this block is \(\lambda\), so every occurring degree is \(d=\lambda n_h\). All summands therefore have the same degree. Equation (EB38) now applies to the entire pulled-back endomorphism and makes it exactly \(\lambda I\). The nilpotent part vanishes on a covering family and hence on \(S\).

This removes nilpotent residue terms without assuming constant rank for their kernels or images. The lemma also applies on a smooth locus covered by complete rational curves when all the stated data and the ordinary Atiyah identity exist there. A logarithmic identity along an additional curve boundary does not automatically satisfy (EB36). Establishing an orbifold replacement is a separate task.

## Remaining extraction issue

A single crepant divisor can always be extracted alone over a klt germ with \(-D\) relatively ample; [Liu, Proposition 2.17](https://arxiv.org/pdf/2512.05429) records this consequence of the extraction theorem. When other crepant divisors exist, however, the resulting ambient model retains canonical singularities along the extracted divisor. It need not be smooth, and the pair with the divisor need not be plt. Thus (EB9) and the smooth ambient cohomology proof cannot be applied to that partial model merely because its visible exceptional fiber is irreducible.

The remaining alternatives are therefore concrete: extend the residue argument across singular partial models with an adjunction different, or prove the slope and residue conditions needed on a smooth model with a reducible fiber. Neither ordinary log Fano positivity nor finite orbifold fundamental group currently supplies those conditions.

Continuation on 2026-10-27, thirty-seventh batch: The [crepant-model rigidity theorem](general-crepant-partial-extraction.md) now applies to any number of exceptional primes: cotangent MCM forces H¹(T_Y)=0. Its [good-SNC consequence](general-cotangent-exceptional-rigidity.md) gives rational components, an integral incidence description and actual plane-leaf contractions, but does not yet force a general multiprime germ to be a quotient.
