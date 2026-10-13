# Rational normalization of a strong Kupka separatrix

## Result

The algebraic closure of a strong separatrix along an everywhere Kupka saddle-node elliptic curve cannot have rational normalization and numerically trivial restricted foliation normal bundle under the assumptions below. The argument includes a potentially nonnormal algebraic closure and a possible returning weak branch. It uses ordinary adjunction, the effective cofactor divisor, and extension of the normal Bott connection; it does not require a formal normal form or a classification of rational anticanonical surfaces.

This is a completed local-to-global deduction within the present research exploration. It does not resolve the case of a singular closure with nonzero nef restriction, or the case of an irrational ruled normalization. The case of a smooth rational closure with positive restriction is also outside the scope of this note.

Update, 2026-10-13: [the genus-one pencil note](kupka-genus-one-pencil.md) proves restricted semiampleness and verticality in the positive rational case, isolates a transverse normal-extension obstruction, and restricts the irrational case to an elliptic ruling. It does not exclude these remaining branches.

## Assumption

Work over the complex numbers. Assume:

* \(X\) is a smooth projective threefold with \(K_X\simeq\mathcal O_X\).
* \(\mathcal F\) is a codimension-one nondicritical foliation on \(X\), with normal line bundle \(N_{\mathcal F}\).
* \(C\subset X\) is a smooth compact elliptic curve, and every point of \(C\) is a Kupka singularity of \(\mathcal F\) whose transverse type is a saddle-node. In particular, its two transverse eigenvalues are zero and nonzero.
* The strong semiglobal separatrix along \(C\) is contained in an invariant prime algebraic surface \(A\subset X\). Along \(C\), the normalization of \(A\) has a distinguished smooth strong branch. Its distinguished lift maps isomorphically to \(C\). Algebraization is a separate input; see the companion [strong-separatrix note](kupka-strong-separatrix.md).
* If \(\nu:\overline A\to A\) is the normalization, \(\rho:T\to\overline A\) its minimal resolution, and \(g=\nu\rho:T\to A\subset X\), then \(T\) is rational and \(L=g^*N_{\mathcal F}\equiv0\).

These assumptions are incompatible. In the application \(N_{\mathcal F}=kD\), the last numerical condition is the case \(g^*D\equiv0\). Nefness of \(D\), simple connectedness of \(X\), and torsion of the strong normal direction are not needed for this particular exclusion once the stated inputs are available.

Write \(C_s\subset T\) for the distinguished strong lift. The normalization is smooth near this lift, so the minimal resolution is an isomorphism there and \(C_s\simeq C\).

## Ordinary adjunction

Set \(M=g^*\mathcal O_X(A)\). Since \(A\) is a Cartier hypersurface and \(K_X\simeq\mathcal O_X\), its dualizing sheaf is

\[
\omega_A\simeq\mathcal O_X(A)|_A.
\]

Normalization adjunction gives

\[
K_{\overline A}+B=\nu^*K_A,
\]

where \(B\ge0\) is the conductor divisor on the normalization. On the minimal resolution this becomes

\[
M\simeq\mathcal O_T(K_T+\Gamma),\qquad
\Gamma=B_T+E_{\mathrm{exc}},
\]

where \(B_T\) is the strict transform of \(B\) and \(E_{\mathrm{exc}}\) is exceptional. Both are effective. Here is the effectivity argument for the exceptional part, which avoids any assumption that \(\overline A\) is \(\mathbb Q\)-Gorenstein. The displayed equality defines \(E_{\mathrm{exc}}\), since \(K_{\overline A}+B\) is Cartier. For every exceptional irreducible curve \(E_i\),

\[
E_{\mathrm{exc}}\cdot E_i
=-K_T\cdot E_i-B_T\cdot E_i\le0.
\]

Indeed \(K_T\) is relatively nef for the minimal resolution of a normal surface, and \(B_T\cdot E_i\ge0\). The negative definiteness of the exceptional intersection matrix, equivalently the surface negativity lemma, gives \(E_{\mathrm{exc}}\ge0\).

Thus

\[
\Gamma\ge0.
\tag{1}
\]

## Cofactor divisor

For a local reduced equation \(f=0\) of \(A\) and a local defining one-form \(\omega\) of the foliation, invariance gives a rational cofactor \(h\) on the normalization characterized by

\[
\omega|_{\overline A}=h\,df|_{\overline A}.
\]

The cofactors patch to a rational section of

\[
\nu^*\bigl(N_{\mathcal F}\otimes\mathcal O_X(-A)\bigr).
\]

For a nondicritical foliation on a smooth threefold this section is regular. This is the cofactor effectivity lemma proved in [the singular invariant surface note](singular-invariant-surface.md). Its valuation calculation is as follows. At the generic point of a divisorial locus on the normalization, take a transverse plane and write the reduced local invariant curve as \(B_1\cup\cdots\cup B_r\). Along a chosen normalized branch \(B_i\),

\[
\operatorname{ord}_{B_i}(h)
=\operatorname{GSV}(\mathcal F_{\mathrm{plane}},B_i)
-\sum_{j\ne i}I(B_i,B_j)\ge0.
\tag{2}
\]

The inequality is the branchwise nondicritical inequality in the proof of Brunella's Proposition 6; generic transverse nondicriticality is supplied by the strong-nondicriticality result used in the cited unit note. Nonnegative valuations extend the section over the normal surface. Its zero divisor is therefore an effective Cartier divisor \(G\ge0\), and

\[
\nu^*\bigl(N_{\mathcal F}\otimes\mathcal O_X(-A)\bigr)
\simeq\mathcal O_{\overline A}(G).
\]

Combining this with (1) gives

\[
L\simeq\mathcal O_T(K_T+\Theta),\qquad
\Theta=\Gamma+\rho^*G\ge0.
\tag{3}
\]

The divisor \(\Theta\) is the total adjunction contribution. It is necessary to keep its conductor and cofactor summands together near a returning branch.

## Strong coefficient and returning weak branch

Kupka product coordinates reduce the local question along \(C\) to the transverse saddle-node. A saddle-node has the unique smooth strong separatrix and at most one additional analytic separatrix, namely its smooth weak separatrix when that separatrix converges. The strong and weak branches have distinct transverse tangent lines and meet transversely. Invariant surface branches are products with the Kupka curve direction.

First suppose the germ of \(A\) along \(C\) has only its strong branch. In product coordinates the strong branch is \(y=0\), and

\[
\omega=y\,a(x,y)\,dx+b(x,y)\,dy,\qquad
b(x,0)=x\,u(x),\qquad u(0)\ne0.
\tag{4}
\]

The cofactor for \(f=y\) has a simple zero at \(x=0\). The conductor is zero on this smooth branch. Thus the coefficient of \(C_s\) in \(\Theta\) is one.

Now suppose the algebraic closure returns along the weak branch. The reduced local equation of the surface is, up to a unit, \(f=xy\), after straightening both separatrices. Let \(m\ge2\) be the weak multiplicity of the saddle-node. On the strong branch the cofactor has order zero, while the conductor has coefficient one. On the weak branch the cofactor has order \(m-1\), while the conductor again has coefficient one. Consequently the two normalized lifts contribute

\[
\operatorname{coeff}_{C_s}(\Theta)=1,\qquad
\operatorname{coeff}_{C_w}(\Theta)=m\ge2.
\tag{5}
\]

For example, these orders can be read from the model

\[
\omega=y^m\,dx-x\,u(x,y)\,dy,
\qquad u(0,0)\ne0,
\]

using \(df=x\,dy+y\,dx\); the orders are intrinsic and do not require an analytic normal-form theorem. The two lifts cannot be exchanged by continuation, because their tangent directions are the distinct zero and nonzero eigendirections. Thus \(C_w\ne C_s\), even when the global algebraic surface \(A\) is prime.

In either case (3) has the form

\[
L\simeq\mathcal O_T(K_T+C_s+E),\qquad E\ge0.
\tag{6}
\]

## Rationality forces equality

Since \(T\) is rational and \(C_s\) is a smooth elliptic curve, the residue exact sequence

\[
0\longrightarrow\mathcal O_T(K_T)
\longrightarrow\mathcal O_T(K_T+C_s)
\longrightarrow\mathcal O_{C_s}(K_{C_s})
\longrightarrow0
\]

has \(H^0(T,K_T)=H^1(T,K_T)=0\) and \(h^0(C_s,K_{C_s})=1\). Hence

\[
h^0(T,K_T+C_s)=1.
\]

Let \(Z\ge0\) be the zero divisor of a nonzero section. From \(L\equiv0\) and (6),

\[
Z+E\equiv0.
\]

An ample divisor has positive intersection with every nonzero effective divisor, so

\[
Z=E=0,\qquad K_T+C_s\sim0,\qquad\Theta=C_s.
\tag{7}
\]

## Elimination of the conductor

Because each summand of \(\Theta=\Gamma+\rho^*G\) is effective, (7) kills every exceptional contribution and every strict-transform conductor component other than a possible \(C_s\). That remaining possibility must also be excluded; the coefficient-one statement alone does not exclude it.

If conductor occurs along \(C_s\), the local surface germ has another branch along \(C\): its already specified strong branch is embedded and smooth, and a reduced hypersurface germ with only that branch is smooth. The only possible additional invariant branch is the convergent weak separatrix. By (5), it gives the distinct positive component \(mC_w\) of \(\Theta\), contradicting \(\Theta=C_s\). Therefore no conductor component remains.

Thus \(B=0\) in codimension one. The Cartier surface \(A\) is \(S_2\), and trivial normalization conductor at every codimension-one point means it is normal there, hence regular there. Serre's criterion now shows that \(A\) is normal everywhere. In particular, a hidden nonnormal locus supported only at isolated points cannot survive the \(S_2\) condition.

The minimal resolution is an isomorphism near \(C\), the exceptional adjunction term is zero, and (3) and (7) give

\[
\Gamma=0,\qquad
M\simeq\mathcal O_T(K_T),\qquad
\rho^*G=C_s.
\tag{8}
\]

The normal surface \(A\) is smooth near \(C\); any remaining surface singularity is isolated and lies away from \(C\). The divisor \(G\) has no support away from \(C\).

## Extension of the normal Bott connection

The relevant line bundle is the hypersurface normal bundle

\[
N_{A/X}=\mathcal O_X(A)|_A,
\]

not the foliation normal bundle \(N_{\mathcal F}|_A\). The two differ by the cofactor divisor. On the smooth leaf locus of \(A\), the first bundle carries the usual flat Bott connection.

### Point away from the Kupka curve

Take any point of \(A\setminus C\), including an isolated normal surface singularity. Since \(G\) has no support there, the local cofactor \(h\) is a regular unit on the normal surface \(A\). There is no additional zero confined to a point: a nonzero nonunit in a normal local domain has a codimension-one zero.

The quotient map \(\mathcal O_X\to\mathcal O_A\) lifts \(h\) to an ambient holomorphic function \(H\), which is a unit after shrinking. The equality

\[
\omega|_A=h\,df|_A
\]

holds as an equality in the locally free sheaf \(\Omega_X^1|_A\): it holds generically by construction, and therefore everywhere since \(A\) is reduced and irreducible. Consequently

\[
\omega=H\,df+f\eta
\tag{9}
\]

for a holomorphic ambient one-form \(\eta\). The normal Bott connection on the smooth part of \(A\) has local connection form

\[
\alpha=\left.\frac{\eta}{H}\right|_A
\tag{10}
\]

with a compatible choice of normal frame. Indeed, division of (9) by \(H\) gives the first-order normal equation \(df+f\alpha=0\). A different overall convention replaces the connection form by its negative and makes no difference to extension or flatness.

Expression (10) is a regular Kähler one-form on \(A\), obtained by restricting a holomorphic ambient form. Its pullback to \(T\) is holomorphic, including along every exceptional curve over an isolated singularity of \(A\).

### Point on the strong Kupka curve

Use the exact holomorphic product expression (4), with the third coordinate \(z\) running along \(C\). There is no \(dz\) term after choosing the Kupka product trivialization. The nonzero eigenvalue is in the strong \(x\)-direction. The weak eigenvalue is zero, so

\[
a(0,0)=0.
\]

On \(A=\{y=0\}\), the normal variational equation gives the connection form

\[
\alpha_s=\frac{a(x,0)}{b(x,0)}\,dx
=\frac{a(x,0)}{x\,u(x)}\,dx.
\tag{11}
\]

The holomorphic function \(a(x,0)\) vanishes at \(x=0\), so the apparent pole in (11) is removable. This proves holomorphic extension across \(C_s\). Only the vanishing weak eigenvalue and the simple strong zero are used; convergence of a formal saddle-node normal form is unnecessary.

### Gluing and flatness

The local extensions agree with the same normal Bott connection on their common dense smooth leaf locus. Therefore their connection transition identities extend everywhere. Equivalently, frame changes add holomorphic logarithmic differentials of units. They define a global holomorphic connection on

\[
g^*N_{A/X}=M.
\]

Integrability of the foliation makes the Bott connection flat on the dense smooth leaf locus. The curvature of the extended connection is holomorphic, so it vanishes identically on \(T\). Thus \(M\) has a holomorphic flat connection and

\[
c_1(M)=0\quad\text{in }H^2(T,\mathbb C).
\tag{12}
\]

## Contradiction

Equations (7), (8), and (12) give

\[
0=c_1(M)=c_1(K_T)=-[C_s].
\]

But \(C_s\ne0\) is an effective curve, and for every ample divisor \(H_T\) on \(T\),

\[
H_T\cdot C_s>0.
\]

This contradiction excludes rational normalization with \(g^*N_{\mathcal F}\equiv0\).

## Source and dependency

* The global cofactor and ordinary-adjunction framework is established in [the singular invariant surface note](singular-invariant-surface.md).
* The strong semiglobal separatrix and its algebraization are a separate input recorded in [the strong-separatrix note](kupka-strong-separatrix.md). The present proof does not assume that its algebraic closure is initially smooth or normal along \(C\).
* Marco Brunella, [Some remarks on indices of holomorphic vector fields](https://dmle.icmat.es/pdf/PUBLICACIONSMATEMATIQUES_1997_41_02_17.pdf), *Publicacions Matemàtiques* **41** (1997), 527–544, especially the branchwise calculation in the proof of Proposition 6, supplies the plane cofactor inequality underlying (2).
* Paolo Cascini and Calum Spicer, [MMP for co-rank one foliations on threefolds](https://link.springer.com/article/10.1007/s00222-021-01037-1), Remark 2.13 and Lemma 2.14, supply the strong-nondicriticality input used to apply that plane calculation.
* Jorge Vitório Pereira, [Closed meromorphic 1-forms](https://arxiv.org/abs/2206.09745), Section 3, records the Bott connection and the distinction between foliation normal bundle and hypersurface normal bundle. The extension formulas (9)–(11) above are explicit local calculations for the present argument.

No claim is made here for a merely generically Kupka curve with exceptional non-Kupka points. Such points require additional local analysis. No singular positive-restriction case is removed by this note.
