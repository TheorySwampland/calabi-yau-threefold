# Residual correction on a passive support component

Date: 2026-10-28. Status: new passive-coefficient theorem from the global node discriminant, awaiting independent review. Earlier tangent-support notes remain unchanged. No residual-degree bound is assumed in the main theorem.

## Result and retained data

Use the actual common-point ideal-kernel sector of [source-singular-tangent.md](source-singular-tangent.md). The parameter pairs \((Y,H)\) are bounded, the ordinary transposed curves have class \(\gamma\), and

\[
d=H\gamma\le K,\qquad 1\le b\le49.
\tag{R1}
\]

The all-genus ordinary-chain theorem gives

\[
H^2N\le18d^2(N\gamma)
\quad\text{for every nef real divisor }N.
\tag{R2}
\]

At a noncommon source point the actual torsion sequence is

\[
0\longrightarrow i_*T\longrightarrow M_x
\longrightarrow I_C(-S)\longrightarrow0,
\qquad
T=\mathcal O_S(S)\otimes\lambda^{-1},
\tag{R3}
\]

with \(S\) the full effective Cartier divisorial fiber and \(C\) the residual locally complete-intersection curve. A reduced prime component \(P\) is called passive here if the whole first-order source determinant system restricts to zero on \(P\).

The [passive-component theorem](source-singular-tangent.md#a-component-with-zero-tangent-system-consists-of-fixed-nodes) gives

\[
P\gamma=0
\tag{R4}
\]

and a bounded family containing the reduced passive prime supports. Its [residual-intersection calculation](source-singular-tangent.md#the-residual-intersection-of-a-passive-component) gives an effective Cartier divisor, possibly empty,

\[
D_P=C\cap P,\qquad
\mathcal M_P:=\mathcal O_P(S+D_P)
\text{ globally generated}.
\tag{R5}
\]

The scheme intersection in (R5) has no extra isolated points. In particular, if no residual component lies in \(P\), then \(D_P=\varnothing\).

**Conditional coefficient theorem.** Write

\[
S=P_{\mathrm{pass}}+B,
\tag{R6}
\]

where \(P_{\mathrm{pass}}\) contains the full coefficients of the chosen passive primes, and suppose the remaining divisors \(B\) form a bounded family. If

\[
HD_P\le c
\tag{R7}
\]

uniformly for these passive primes, then the full divisors \(S\) have bounded \(H\)-degree, including every passive multiplicity.

A uniform bound for \(HC\) is sufficient for (R7), but is stronger than needed. This first transfer theorem does not establish either degree bound. Its two ingredients are a boundedness lemma for Cartier line bundles on possibly nonnormal surfaces and a nef shift of \(P_{\mathrm{pass}}\).

There is also a further necessary node constraint:

\[
\boxed{\mathcal M_P^2=0.}
\tag{R8}
\]

Thus the three source-gradient sections define a constant map or a pencil on each passive prime. This numerical restriction retains the residual correction; it does not bound \(HD_P\) by itself.

**Main theorem.** The matrix
\[
Q_{ij}=HP_iP_j
\]
of all distinct passive primes occurring in one actual divisorial fiber is negative definite. Consequently, if the nonpassive part \(B\) in (R6) is bounded, then the full \(S\) and all passive coefficients are bounded, without (R7) and without a regular first-order tangent section. After that bound, \(HC\) and every \(HD_P\) are bounded as consequences.

The proof uses the first nonzero normal term of the intrinsic node discriminant on the formal neighborhood of the entire passive union. It is given below after the independent transfer lemma. The new discriminant argument supplies the global input that the numerical node pencil alone lacked.

## Bounded degree gives bounded Cartier line bundles

**Lemma.** Let \(\mathscr P\to T\) be a projective finite-type family over \(\mathbf C\) whose geometric fibers are integral surfaces, and let \(\mathscr H\) be relatively ample. For a fixed integer \(c\), the line bundles

\[
\mathcal O_{P_t}(D),\qquad
D\text{ effective Cartier},\qquad
H_tD\le c,
\tag{R9}
\]

form a bounded family. The surfaces need not be normal. In particular there is a uniform integer \(a\) for which
\(\mathcal O_{P_t}(aH_t-D)\) is globally generated for every bundle in (R9).

**Proof.** Flatten the family and divide its base into finitely many strata as needed. There are three steps.

### Normalize the family after stratification

Over an integral stratum, normalize the total space and shrink the base. Normalization is finite because the schemes are of finite type over \(\mathbf C\). Its generic fiber is the normalization of the integral generic surface. After shrinking, its fibers are geometrically normal and integral, the source is flat, and the finite map is birational on every fiber: the generic isomorphism locus can be spread to an open meeting each fiber densely.

Repeating over the smaller-dimensional complement gives finitely many finite-type families

\[
\nu:\overline{\mathscr P}\longrightarrow\mathscr P
\tag{R10}
\]

whose fiber maps are the normalizations. The pullback \(\nu_t^*D\) is effective Cartier. Projection formula gives

\[
(\nu_t^*H_t)(\nu_t^*D)=H_tD\le c.
\tag{R11}
\]

A fixed power of \(\nu^*\mathscr H\) is relatively very ample on each of the finitely many families, so (R11) is a uniform projective cycle-degree bound upstairs.

### Retain the divisorial ideal on the normal surface

Bounded-degree effective Weil divisors upstairs are parameterized by finitely many relative Chow spaces. To pass from their cycles to their sheaves, use normality explicitly.

Take an integral stratum of such a Chow space. Its generic cycle has a unique reflexive rank-one divisorial ideal
\(\mathcal O_{\overline P_\eta}(-\overline D_\eta)\).
Extend that coherent ideal over the stratum. After shrinking, the ideal and its quotient are flat, and its fiber ideals are torsion-free and satisfy \(S_2\). This uses generic flatness and openness of the fiberwise Cohen–Macaulay condition; on a normal surface, a reflexive rank-one sheaf is Cohen–Macaulay.

These fiber ideals are reflexive. Their associated cycles agree with the specified Chow cycles: the Hilbert–Chow map of the flat quotient and the given Chow parameter agree generically, hence agree after shrinking on this integral base. A reflexive ideal on a normal surface is uniquely determined by its codimension-one valuations. The fibers are therefore exactly the divisorial ideals of the specified cycles.

Noetherian induction on the closed complement produces finitely many coherent families covering all these divisorial ideals. Restricting to the locus where the fiber ideal is invertible, and dualizing there, bounds the line bundles

\[
\mathcal O_{\overline P_t}(\nu_t^*D).
\tag{R12}
\]

This argument is why the cycle parameter alone is not silently substituted for a bounded family of possibly nonnormal Cartier subschemes downstairs.

### Descend the bounded family of line bundles

For the finite surjection (R10), Grothendieck's relative Picard theorem states that, after shrinking an integral base, the induced map

\[
\operatorname{Pic}_{\mathscr P/T}
\longrightarrow\operatorname{Pic}_{\overline{\mathscr P}/T}
\tag{R13}
\]

is representable by quasi-affine maps of finite type. The precise formulation is [Kleiman, *The Picard scheme*, Theorem 4.18.5, printed p. 35][picard]; its hypotheses are a surjective map of proper schemes over an integral base. Apply it here and repeat on the complement.

The preimage under (R13) of the bounded family (R12) is consequently of finite type. It contains every line bundle in (R9). Taking finitely many fppf charts carrying representatives gives a bounded family of actual invertible sheaves. Thus conductor gluing does not create an unbounded family of line bundles over a bounded pullback family.

Finally, relative Serre generation for the inverses of these bounded line bundles gives the uniform integer \(a\). This proves the lemma. \(\square\)

The normality in the middle step and the finite-type descent theorem in the last step are both used. On a nonnormal surface, the Weil cycle of a Cartier divisor need not determine its scheme or line bundle directly.

## A nef shift bounds all passive coefficients

Apply the lemma to the bounded passive-prime family and the Cartier divisors \(D_P\) in (R7). The line bundles \(\mathcal O_P(D_P)\) form a bounded family. The restrictions \(\mathcal O_P(B)\) are also bounded because \(B\), \(P\), and their original ambient pairs are bounded.

Choose a uniform positive integer \(q\) such that

\[
\mathcal O_P(qH-B-D_P)
\quad\text{is globally generated for every chosen passive }P.
\tag{R14}
\]

Set \(N=P_{\mathrm{pass}}+qH\). If an integral curve \(\Gamma\) lies in \(P_{\mathrm{pass}}\), it lies in a reduced passive prime \(P\), and

\[
N|_P
=\mathcal O_P(S+D_P)\otimes
\mathcal O_P(qH-B-D_P).
\tag{R15}
\]

Both factors are globally generated by (R5) and (R14); hence \(N\Gamma\ge0\). If \(\Gamma\) is not contained in \(P_{\mathrm{pass}}\), effectivity gives \(P_{\mathrm{pass}}\Gamma\ge0\), so \(N\Gamma>0\). Thus \(N\) is nef on the original \(Y\).

Every chosen passive prime has zero \(\gamma\)-degree, so

\[
N\gamma=qd.
\]

Applying (R2) gives

\[
\boxed{H^2P_{\mathrm{pass}}+qH^3\le18qd^3
\le18qK^3.}
\tag{R16}
\]

This bounds \(H^2P_{\mathrm{pass}}\), and hence each full coefficient of its prime components. Together with boundedness of \(B\), it bounds \(S\). The proof is independent of a regular tangent section on the full \(S\).

If \(HC\le c\), then (R7) follows because
\(\mathcal O_C\twoheadrightarrow\mathcal O_{D_P}\).
At the generic point of every one-dimensional component, lengths in a quotient cannot increase; hence

\[
[D_P]_1\le[C]_1,\qquad HD_P\le HC.
\tag{R17}
\]

If no residual component is contained in a passive \(P\), (R5) forces \(D_P=\varnothing\). Then one can take \(c=0\), recovering the coefficient theorem already proved in the preceding note.

## The actual node pencil has square zero

On a passive \(P\), the source gradient has rank exactly one everywhere. Write its image line as \(G\subset\mathcal O_P^{\oplus3}\), so \(G^{-1}=\mathcal M_P\). Dualizing gives a rank-two tangent-plane subbundle

\[
0\longrightarrow F\longrightarrow
T_xX\otimes\mathcal O_P
\longrightarrow\mathcal M_P\longrightarrow0.
\tag{R18}
\]

Every original \(C_y\), \(y\in P\), has an ordinary node at \(x\). Its nondegenerate node Hessian gives the finite étale double cover that orders its two tangent branches. Normalize and resolve any component of that cover dominating \(P\). Denote the resulting generically finite morphism by \(\rho:\widetilde P\to P\).

The ordered branch lines are two distinct line subbundles \(U_1,U_2\subset\rho^*F\). They span each fiber, so

\[
\rho^*F\simeq U_1\oplus U_2,\qquad
\rho^*\mathcal M_P\simeq L_1\otimes L_2,
\quad L_i=U_i^{-1}.
\tag{R19}
\]

Each \(L_i\) is the hyperplane pullback of a morphism
\(u_i:\widetilde P\to\mathbf P(T_xX)\simeq\mathbf P^2\).
Their joint image avoids the diagonal. With \(a_i=c_1(L_i)\), the diagonal class gives

\[
a_1^2+a_1a_2+a_2^2=0.
\]

The \(a_i\) are nef, so all three terms are zero. Hence

\[
(\rho^*\mathcal M_P)^2=(a_1+a_2)^2=0.
\]

Dividing by the positive generic degree of \(\rho\) proves (R8), including singular or nonnormal \(P\). Since \(\mathcal M_P\) is globally generated, its gradient morphism has image of dimension at most one.

The resulting exact conditions on the residual correction are

\[
\boxed{\mathcal M_P=\mathcal O_P(S+D_P)\text{ nef and generated},
\qquad\mathcal M_P^2=0.}
\tag{R20}
\]

In particular, if \(S=mP+B\), with \(B\) containing no \(P\), then adjunction gives

\[
\mathcal M_P=mK_P+B|_P+D_P,
\qquad
mK_P\mathcal M_P+B|_P\mathcal M_P+D_P\mathcal M_P=0.
\tag{R21}
\]

The last two terms are nonnegative: \(B|_P\) and \(D_P\) are effective Cartier divisors and \(\mathcal M_P\) is nef. Thus \(K_P\mathcal M_P\le0\). These constraints use the actual source node branches, but provide no upper bound for the degree of the generated pencil or for the compensating effective \(D_P\).

## The contained residual part has zero node charge

Let \(\lambda_C=s_C^*\omega_{\mathcal Z/Y}\) be the relative dualizing line on the actual residual curve. The [residual adjunction identity](source-excess-fiber.md#the-euler-identity-survives) is

\[
\lambda_C\simeq\omega_C\otimes\mathcal O_C(2S).
\tag{R22}
\]

Every integral residual component contained in a passive prime parametrizes original curves with a node at \(x\). The same node Hessian makes the restriction of \(\lambda_C^{\otimes2}\) to its reduction trivial. Its contribution to the degree of \(\lambda_C\), with its residual multiplicity, is therefore zero.

There is a useful exact identity even without a nonzero regular tangent section. Taking Euler characteristics in (R3), using surface duality on the full Gorenstein \(S\), and using \(\chi(\mathcal O_Y)=0\), gives

\[
\boxed{b=
\chi(S,\lambda)-\chi(\mathcal O_S)
+SC-\chi(\mathcal O_C).}
\tag{R23}
\]

Here

\[
SC-\chi(\mathcal O_C)=\tfrac12\deg\lambda_C
\tag{R24}
\]

by (R22) and curve duality. If every reduced component of \(S\) is passive, \(\lambda\) is numerically trivial on the full surface cycle. Its line-bundle Riemann–Roch difference is zero, so (R23) becomes

\[
\deg\lambda_C=2b.
\tag{R25}
\]

Even in this special case, the contained passive residual components consume none of the degree in (R25). Thus the positive integer \(b\) controls the dualizing-line charge, not the ample degree of these zero-charge residual components.

The actual extension constraint must also be kept in its full-support form. With
\(R=H^0(\mathcal O_S)\),
\(E=\operatorname{Ext}^1_Y(I_C(-S),i_*T)\),
and actual extension class \(e\), the [multiple-support theorem](source-multiple-tangent.md#the-function-algebra-acts-faithfully-on-the-extension) gives

\[
Re\simeq R,\qquad
0\le\dim E-\dim R\le1.
\tag{R26}
\]

For nonreduced \(S\), this cannot be replaced by \(\dim E\le2\). Neither (R23) nor (R26) alone supplies the needed degree bound: the former is insensitive to the contained component's zero node charge, while the latter retains the possibly large function algebra of the full support. The next section uses the global discriminant of the original family.

## The intrinsic formal node discriminant

Write the reduced passive union as \(U=\bigcup_iP_i\), and complete \(Y\) along \(U\). The entire original family \(e:\mathcal Z\to Y\), not only its first-order source gradient, is used in this section.

The relative singular locus \(\operatorname{Sing}(e)\to Y\) is unramified for a nodal family; this is [Stacks, Lemma 53.20.1][nodal]. It is finite because \(e\) is proper and its nodal fibers have only finitely many singular points. The fixed source point defines a section

\[
U\longrightarrow\operatorname{Sing}(e)\times_Y U,
\qquad y\longmapsto(x,y).
\tag{R27}
\]

This section is an open and closed component of the finite unramified scheme over \(U\). The fact that it is a section as a scheme, including at intersections of passive primes, follows also from the rank-one source gradient on the reduced union \(U\): its rank-two minors vanish on every prime, hence on their reduced scheme union.

Idempotents lift uniquely in an adically complete finite algebra. Thus (R27) selects an open and closed formal component \(\widehat\Delta\) of the completed relative singular locus. Locally, if \(\widehat A\) is the base completion and \(\widehat B\) is the selected finite algebra, then
\(\widehat B/I_U\widehat B=A/I_U\).
Nakayama applied to the cokernel makes \(\widehat A\to\widehat B\) surjective. The selected component is therefore a closed immersion into \(\widehat Y_U\).

The local normal form of a node is

\[
uv=t
\tag{R28}
\]

over a completed base; see [Stacks, Lemma 53.20.11][nodal]. Its relative singular locus has ideal \((u,v)\) and is the base divisor \((t)\). Hence \(\widehat\Delta\) is a formal effective Cartier divisor. The equation \(t\) is nonzero: a zero equation on a formal neighborhood would, by faithful completion, make the corresponding node persist over a nonempty open of \(Y\), contrary to the assumed smooth general original curve.

Let \(\mathscr L=\mathcal O_{\widehat Y_U}(\widehat\Delta)\). There is an intrinsic identification

\[
\mathscr L|_U\simeq\mathcal T^1_{\mathrm{node}}.
\tag{R29}
\]

One can check its transition functions directly. Replacing the remaining node equation by a unit multiple multiplies both its discriminant equation \(t\) and its conormal generator by that unit. The dual conormal generator and the frame \(1/t\) of \(\mathscr L\) therefore transform by the same inverse unit. Changes of the eliminated linear equation do not affect this identification: both sides are defined by the relative singular scheme and the relative cotangent complex.

In the embedded description, the cotangent complex at the node has the rank-one gradient
\(E_U\to T_x^*X\otimes\mathcal O_U\).
If its kernel is \(L_0\), dualizing shows that
\[
\mathcal T^1_{\mathrm{node}}
=\operatorname{coker}
\bigl(T_xX\otimes\mathcal O_U\to E_U^\vee\bigr)
=L_0^\vee.
\]
Using the line identity in (R5), its restriction to each passive prime is

\[
\boxed{\mathscr L|_{P_i}
\simeq\lambda_i\otimes\mathcal M_i^{-1},}
\qquad
\lambda_i=\lambda|_{P_i},\quad
\mathcal M_i=\mathcal M_{P_i}.
\tag{R30}
\]

Here \(\lambda_i^{\otimes2}\simeq\mathcal O_{P_i}\) by the original node Hessian. No global choice of a critical point away from \(U\), or of coordinates for (R28), is being made.

## The leading normal term glues across passive intersections

Let \(r_i\ge1\) be the generic order of the canonical discriminant section along \(P_i\), and put

\[
R=\sum_i r_iP_i.
\tag{R31}
\]

Every \(r_i\) is finite by the nonzero local equation in (R28). The discriminant section is divisible by the canonical section of \(\mathcal O_Y(R)\) on the full formal neighborhood, including points where passive primes meet.

Here is the divisibility argument. The finite thickening \(r_iP_i\) lies in a finite thickening of \(U\), since \(I_U^{r_i}\subset I_{P_i}^{r_i}\). Completion along \(U\) therefore changes neither this scheme nor a line bundle restricted to it. The discriminant section vanishes on \(r_iP_i\) at its generic point by definition of \(r_i\). Since this Cartier thickening in smooth \(Y\) is Cohen–Macaulay with its sole associated prime \(P_i\), a section of an invertible sheaf on it that vanishes generically is zero everywhere. Thus the formal equation is divisible by the equation of \(P_i^{r_i}\) at every point.

In the regular local rings of \(Y\), the intersection of these distinct prime principal powers is their product. Flatness of completion preserves this finite intersection. The simultaneous divisibility is consequently divisibility by the full \(R\), rather than merely by one component at a time.

Divide the formal discriminant section by this product and restrict to \(P_i\). It is generically nonzero there because \(r_i\) was the exact generic order. Equations (R30)–(R31) give a nonzero section of the algebraic line bundle

\[
\lambda_i\otimes\mathcal M_i^{-1}
\otimes\mathcal O_{P_i}(-R).
\tag{R32}
\]

Its zero scheme is an effective Cartier divisor \(Z_i\) on the integral \(P_i\), possibly empty. Therefore

\[
\boxed{\mathcal O_{P_i}(R)
\simeq\lambda_i\otimes\mathcal M_i^{-1}
\otimes\mathcal O_{P_i}(-Z_i).}
\tag{R33}
\]

Taking \(H\)-degree, using the torsion \(\lambda_i\), the generated \(\mathcal M_i\), and effective \(Z_i\), yields

\[
\sum_j(HP_iP_j)r_j
=HRP_i=-H\mathcal M_i-HZ_i\le0.
\tag{R34}
\]

The divisor \(R\) in this statement records smoothing orders of the global original nodal family. It is not the full transposed support \(S\), and no comparison between their coefficients is assumed.

## The passive intersection matrix is negative definite

Set \(Q_{ij}=HP_iP_j\). This is a symmetric integral matrix. Its off-diagonal entries are nonnegative, since two distinct prime divisors in smooth \(Y\) meet in an effective curve cycle. Equation (R34) gives

\[
Qr\le0,\qquad r_i>0.
\tag{R35}
\]

For a real vector \(z\), write \(z_i=r_iv_i\). Direct expansion gives

\[
z^{\mathsf T}Qz
=\sum_i r_i(Qr)_i v_i^2
-\sum_{i<j}Q_{ij}r_ir_j(v_i-v_j)^2.
\tag{R36}
\]

Thus \(Q\) is negative semidefinite. Partition its indices by the graph whose edges have \(Q_{ij}>0\). On a connected block, a nonzero kernel vector in (R36) forces every \(v_i\) to be the same nonzero constant and every row \((Qr)_i\) to vanish.

Suppose such a zero block existed. Equality in (R34) gives \(H\mathcal M_i=HZ_i=0\) for all its indices. Ampleness of \(H|_{P_i}\) makes \(Z_i\) empty. A generated line bundle of zero ample degree is trivial: any nonzero section has an effective Cartier zero divisor of degree zero and hence has no zero. Thus \(\mathcal M_i\simeq\mathcal O_{P_i}\).

Let \(R_0\) be the part of \(R\) on this block. Divisors in different blocks are disjoint: a nonempty intersection of distinct prime divisors in a smooth threefold has an effective curve of positive \(H\)-degree. Equation (R33) consequently gives

\[
\mathcal O_{P_i}(R_0)\simeq\lambda_i
\quad\text{on every prime in the block}.
\tag{R37}
\]

These restrictions are numerically trivial. Hence the effective divisor \(R_0\) is nef: curves contained in its support have degree zero, while effectivity gives nonnegative degree on every other integral curve. But \(R_0\gamma=0\) by (R4), whereas \(H^2R_0>0\). This contradicts (R2). There is no zero block, proving

\[
\boxed{Q\text{ is negative definite}.}
\tag{R38}
\]

The proof uses neither normality of the \(P_i\) nor the existence of a regular tangent section. The global original family enters through the common formal discriminant and its leading terms at all intersections.

## The Chern identity bounds the full coefficients

The reduced passive-prime union belongs to the bounded family already obtained from the ordinary-chain failure locus. Its number of components is uniformly bounded. Finite-type ordered divisor families therefore produce only finitely many matrices \(Q\): their integral triple-intersection entries are locally constant after finite stratification. All matrices that occur are negative definite by (R38). Thus one constant \(\varepsilon>0\) satisfies

\[
-m^{\mathsf T}Qm\ge\varepsilon\|m\|^2
\tag{R39}
\]

for every occurring matrix and real vector \(m\).

Write
\[
S=\sum_i m_iP_i+B,\qquad
c_i=HBP_i,\qquad \beta=HB^2.
\]
Boundedness of \(B\) and of the prime families bounds \(\|c\|\), \(|\beta|\), and \(H^2B\). No bound on the positive integers \(m_i\) has yet been inserted.

The actual Chern-character identity from (R3) is

\[
\gamma=i_*c_1(\lambda)-S^2+[C].
\tag{R40}
\]

The line \(\lambda\) is nef on the full Cartier support and \(C\) is effective. Intersecting (R40) with \(H\) gives

\[
HS^2=H\,i_*c_1(\lambda)+HC-d\ge-d.
\tag{R41}
\]

This requires no tangent section and remains valid for contained residual components. Substituting the decomposition of \(S\),

\[
m^{\mathsf T}Qm+2c^{\mathsf T}m+\beta\ge-d.
\]

If \(\|c\|\le C_0\) and \(|\beta|\le B_0\), equations (R39)–(R41) imply

\[
\varepsilon\|m\|^2-2C_0\|m\|\le B_0+K.
\tag{R42}
\]

Hence, for example,

\[
\boxed{\|m\|\le
\frac{C_0+\sqrt{C_0^2+\varepsilon(B_0+K)}}{\varepsilon}.}
\tag{R43}
\]

All passive coefficients are uniformly bounded. Since the primes and \(B\) are bounded, the full effective Cartier divisors \(S\) are bounded in the original ambient family.

Now (R40) and nefness give

\[
HC\le d+HS^2.
\tag{R44}
\]

The right side is bounded after the support bound, so the full residual degree is bounded as a consequence. Equation (R17) then bounds every \(HD_P\). The independent Cartier-line-bundle lemma can therefore be applied to these actual corrections as well.

This proves the main theorem. It closes the passive-contained coefficient issue conditional only on boundedness of the remaining nonpassive part \(B\). The source object is still the actual transposed point object throughout; no arbitrary impure sheaf is substituted.

## Scope

The main implication is

\[
\boxed{\text{bounded nonpassive part }B
\ \Longrightarrow\
\text{bounded full support }S\text{ and residual degree }HC.}
\tag{R45}
\]

It permits singular or nonnormal passive primes, arbitrary full multiplicities, and contained residual curves. The discriminant orders \(r_i\) themselves need not be bounded; their role is to certify the negative definite matrix, after which finite-type support bounds make the matrix estimate uniform.

The earlier bounded-degree Cartier transfer remains an independent result and explains how a residual-degree bound controls the correction line bundles. The global node-discriminant argument now supplies that degree bound after bounding the nonpassive part. Its conclusion uses the proper nodal original family, its smooth general fiber, and the retained all-genus ordinary-chain estimate.

Nonpassive components with a low-dimensional tangent image still require their own degree argument. The existence of the actual kernel on an arbitrary strict Calabi–Yau threefold and unrestricted deformation finiteness are not established here.

[picard]: https://arxiv.org/pdf/math/0504020
[nodal]: https://stacks.math.columbia.edu/tag/0C58
