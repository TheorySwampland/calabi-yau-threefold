# Del Pezzo section flop and Weierstrass transition

Research date: 2026-10-14. This note adds an explicit operation to the deformation and forward-small-transition closure studied in [schoen-forward-small-closure.md](schoen-forward-small-closure.md): first flop a product-anticanonical threefold along a $(-1)$-curve ray. The resulting regular section gives a new small transition to a smooth Weierstrass threefold. This is an existence result for a larger closure, not a classification of that closure. The deduction is pending independent review; no priority claim is made.

## Result

Let $S$ and $T$ be smooth del Pezzo surfaces of degrees

\[
a=K_S^2,\qquad b=K_T^2,
\qquad 2\leq a\leq8,\quad 2\leq b\leq9,
\]

and suppose $S$ contains a $(-1)$-curve $E$. Thus for $a=8$ take $S=\mathbb F_1$. Choose a sufficiently general smooth anticanonical member

\[
Y\in|-K_{S\times T}|.
\]

There is a diagram

\[
Y\dashrightarrow Y^+\longrightarrow W\rightsquigarrow W_{
\mathrm{gen}},
\tag{1}
\]

where the first map is the simultaneous flop of $b$ disjoint $(-1,-1)$-curves, the second map is a nontrivial projective small contraction, and the last map is a projective smoothing. The smoothing is a smooth Weierstrass Calabi–Yau threefold over $T$, with

\[
\boxed{
(h^{1,1}(W_{\mathrm{gen}}),h^{2,1}(W_{\mathrm{gen}}))
=(11-b,11+29b).
}
\tag{2}
\]

The contraction in (1) has relative Picard rank $9-a$, and the transition's total defect parameter is

\[
\delta=\frac{e(Y^+)-e(W_{\mathrm{gen}})}2=(30-a)b.
\tag{3}
\]

Here $\delta$ does not assert that every singularity is an ordinary node. For the concrete source $S=\mathbb F_1$, $T=\mathbf P^2$, this gives

\[
(3,75)\xrightarrow{\mathrm{flop}}(3,75)
\xrightarrow{\mathrm{small\ transition}}(2,272),
\qquad \delta=198.
\tag{4}
\]

Consequently, the bound $130$ for the previously specified closure does not persist after allowing flops between transitions. Formula (2) gives Hodge sum $22+28b$, reaching $274$ at $b=9$; it is not an upper bound for every construction in the larger closure.

## Rational section and its flop

Write $B=-K_T$. On $E\times T$, the equation of $Y$ has the form

\[
u f(t)+v g(t)=0,
\qquad f,g\in H^0(T,B).
\tag{5}
\]

For general $Y$, the pencil base scheme $\{f=g=0\}$ consists of $b$ distinct transverse points $t_1,\ldots,t_b$. To see that the restricted pair is general, the restriction $H^0(S,-K_S)\to H^0(E,\mathcal O_E(1))$ is surjective: the anticanonical morphism does not contract $E$, whose anticanonical degree is one. Tensor with $H^0(T,B)$.

The surface

\[
R=Y\cap(E\times T)
\]

is the incidence resolution of this pencil, hence

\[
R\cong\operatorname{Bl}_{\{t_1,\ldots,t_b\}}T.
\tag{6}
\]

Its exceptional curves are $C_i=E\times\{t_i\}$. Their normal bundles in $Y$ are $\mathcal O_{\mathbf P^1}(-1)^{\oplus2}$; this follows either from the transverse local equation in (5), or from the ordinary node of the blowdown image. Blowing down $E$ in $S$ induces a projective small contraction of exactly these curves, so their simultaneous flop $Y\dashrightarrow Y^+$ is projective.

The projection $Y\to T$ contracts every $C_i$, so it factors through the small-contraction target and persists as a morphism

\[
p:Y^+\longrightarrow T.
\tag{7}
\]

Inside $R$, the flop contracts its exceptional $(-1)$-curves. Thus its strict transform is

\[
S_0=R^+\cong T,
\qquad p|_{S_0}=\operatorname{id}_T.
\tag{8}
\]

The original rational section has become a regular section. Adjunction gives

\[
N_{S_0/Y^+}\cong K_T.
\tag{9}
\]

The morphism $Y^+\to S'$ also persists, where $S\to S'$ blows down $E$, but $S_0$ maps to the single point which is the image of $E$. It is a section for (7), not for the morphism to $S'$.

This is different from a conic-bundle ray: in that case projection is generically quadratic, and its deck involution realizes the associated flop when the Stein contraction is small. No such quadratic deck description is used here.

## Finiteness of reducible fiber

The original projection $Y\to T$ is flat for general $Y$. Indeed, $h^0(S,-K_S)=a+1\geq3$. Its equation is a tuple of $a+1$ general sections of the globally generated bundle $B$ on the surface $T$, and these sections have no common zero. Every fiber is therefore an anticanonical Cartier curve on $S$; equidimensionality and the Cohen–Macaulay criterion give flatness. General fibers are smooth curves of genus one.

The reducible locus inside $|-K_S|$ has codimension at least two. For $a\geq3$, use the anticanonical embedding: the discriminant is the irreducible dual hypersurface, whose general member has exactly one ordinary node, as in a Lefschetz pencil. Such a member is irreducible. Indeed, for a decomposition $-K_S=A+C$ into two nonzero effective divisors without common components, adjunction makes $A\cdot C=A\cdot(-K_S-A)$ even; connectedness makes it positive, hence at least two. A reduced reducible curve with only one ordinary node cannot satisfy this. Thus reducibility is a proper closed condition inside the discriminant. For $a=2$, the anticanonical map is a double plane branched over a smooth quartic, and reducible pullbacks of lines are the finitely many bitangent lines, including a possible hyperflex.

Here is why a general coefficient tuple on $T$ meets the reducible locus only finitely, without requiring its induced map to be an arbitrary morphism to projective space. At each point $t\in T$, evaluation of the coefficient space onto $H^0(S,-K_S)\otimes B_t$ is surjective. The universal incidence of a reducible fiber consequently has codimension at least two in the parameter space times $T$. The dimension-of-fiber theorem then gives a zero-dimensional or empty fiber over a general parameter.

Thus $Y\to T$ has reducible fibers over only finitely many points. Its flop modifies only finitely many fibers. The morphism (7) stays equidimensional: any two-dimensional fiber would contain a divisor, whose strict transform on $Y$ would be a two-dimensional fiber there. It is flat again by the Cohen–Macaulay criterion. It likewise has reducible fibers over only finitely many points.

The last assertion excludes divisorial fiber components over curves in the base. It does not claim that all special fibers have the same Kodaira type.

## Projective small Weierstrass contraction

The Weierstrass construction is a genuine morphism here. [Cattaneo, *Crepant resolutions of Weierstrass threefolds and non-Kodaira fibres*, Proposition 2.4](https://arxiv.org/pdf/1307.7997), citing Nakayama's Theorem 2.1, gives the relative morphism defined by $|3S_0|$. Remark 2.5 identifies its contracted curves as the components of reducible fibers disjoint from the section. Remark 2.7 gives its dualizing bundle.

In the present case the fundamental line bundle is $N_{S_0/Y^+}^{-1}=B$, so the image has the global presentation

\[
W:
y^2z=x^3+f_4xz^2+g_6z^3
\subset\mathbf P_T(\mathcal O_T\oplus B^2\oplus B^3),
\tag{10}
\]

where

\[
f_4\in H^0(T,B^4),\qquad g_6\in H^0(T,B^6).
\]

The canonical formula gives

\[
\omega_W\cong p_W^*(K_T\otimes B)\cong\mathcal O_W.
\tag{11}
\]

There is also a direct semiampleness argument: $S_0$ is relatively nef, because no fiber component is contained in a section; its degree on a general elliptic fiber is one, so it is relatively big. Relative base-point-freeness applies since $K_{Y^+}=0$. Adding a sufficiently positive pullback from $T$ realizes the relative morphism by a globally generated line bundle, making its projectivity explicit.

By the previous section, the exceptional locus of $Y^+\to W$ is supported in finitely many one-dimensional fibers. Hence this morphism is small. The target is Gorenstein by (10), and the small resolution by a smooth Calabi–Yau threefold makes it terminal and crepant. Nontriviality also follows from the Hodge-number difference below, since $9-a>0$.

## Smoothing and Hodge number

Vary $f_4$ and $g_6$ in their full spaces in (10). This produces an actual projective family in the fixed projective bundle. Its fibers are Cartier hypersurfaces of the same class, so it is flat. A general member is smooth: on the affine chart $z=1$, variation of $g_6$ is base-point-free and gives Bertini smoothness for $y^2=x^3+f_4x+g_6$; along $z=0$, the only point of each cubic is the section $(x:y:z)=(0:1:0)$, where the derivative with respect to $z$ is nonzero. Thus a line through the original coefficients and general coefficients supplies the projective smoothing in (1).

The smooth fibers have trivial canonical bundle by (11). Their $H^1(\mathcal O)$ and $H^2(\mathcal O)$ vanish; for example, use $p_{W*}\mathcal O_W=\mathcal O_T$, $R^1p_{W*}\mathcal O_W=K_T$, and Serre duality on the rational surface $T$.

[Cattaneo–Fullwood, *On a Lefschetz-type phenomenon for elliptic Calabi–Yaus*, Theorem 4.5](https://arxiv.org/pdf/1901.10146) gives, for a generic smooth Weierstrass threefold over a rational surface,

\[
h^{1,1}(W_{\mathrm{gen}})=h^{1,1}(T)+1=11-b.
\tag{12}
\]

The extra Fano-toric hypothesis in that theorem concerns fourfolds, and is not needed here.

For the Euler characteristic one can calculate directly. Use additive notation $B=c_1(B)$, and let $H=c_1(\mathcal O(1))$ on the projective bundle in (10). The coordinate classes are $H,H+2B,H+3B$, so

\[
H(H+2B)(H+3B)=0,
\quad
p_*H^2=1,\quad p_*H^3=-5B,\quad p_*H^4=19B^2.
\]

The hypersurface class is $3H+6B=c_1(\text{ambient})$. Adjunction and the relative Euler sequence give

\[
\begin{aligned}
e(W_{\mathrm{gen}})
&=\int\left((3H+6B)c_3(\text{ambient})
 -(3H+6B)^2c_2(\text{ambient})\right)\\
&=\int\left(-27H^4-216H^3B-627H^2B^2\right)\\
&=-60\int_TB^2=-60b.
\end{aligned}
\tag{13}
\]

Equations (12)–(13) yield (2). The source has $h^{1,1}(Y)=20-a-b$ and $e(Y)=-2ab$, and flops preserve both. The standard small-transition formulas therefore give relative Picard rank $9-a$ and (3).

This also proves that the Weierstrass contraction is not an isomorphism: otherwise its smooth coefficient deformation would preserve $h^{1,1}$, contradicting (12).

## New adjacent small ray

The section also gives actual new rays on $Y^+$; this is useful independently of the Weierstrass transition. Let $\eta$ denote the numerical class of an original flopped curve $E\times\{t_i\}$, with the flop identification of divisor and dual curve spaces. For a divisor with original class $(D_S,D_T)$, restriction to $S_0$ is

\[
D^+|_{S_0}=D_T+(D_S\cdot E)B.
\tag{14}
\]

Indeed, on $R\cong\operatorname{Bl}_{\{t_i\}}T$, the map to $E\cong\mathbf P^1$ is the pencil of class $\beta^*B-\sum e_i$; contracting the $e_i$ under the flop gives (14). Hence a curve $F\subset T\cong S_0$ has class

\[
[F]_{S_0}=[F]_T+(B\cdot F)\eta.
\tag{15}
\]

To see that the section cone is an exposed face, put $\zeta=S_0+p^*B$. It is nef: its restriction to $S_0$ is zero, while for a curve outside the effective divisor $S_0$ both intersection terms are nonnegative. Add the pullback of an ample class from $S'$. The sum is nef and big, and its null curves are exactly the curves in $S_0$: a null curve outside $S_0$ would have to be contracted by both maps to $T$ and $S'$, hence by $Y^+\to W_0\subset S'\times T$, where $W_0$ is the original nodal anticanonical blowdown image. Its only such curves are the flopped curves, each meeting $S_0$ positively.

Now let $F$ be a $(-1)$-curve of $T$. Add a nef base class which contracts exactly $F$ to the preceding nef big supporting class. The resulting contraction of $Y^+$ has exceptional locus precisely $F\subset S_0$. Moreover,

\[
N_{F/Y^+}\cong\mathcal O_{\mathbf P^1}(-1)^{\oplus2},
\]

because both $N_{F/S_0}$ and $N_{S_0/Y^+}|_F$ are $\mathcal O(-1)$ and their extension splits. Thus (15) gives a primitive small ray of class $[F]_T+\eta$. The old ray $[F]_T$ is no longer extremal, since

\[
[F]_T=([F]_T+\eta)+(-\eta)
\]

is a sum of two effective, nonproportional classes on $Y^+$. These single-curve contractions are floppable; this statement does not assert their smoothability.

## Limit of the presentation

The argument constructs a regular elliptic presentation and one further small transition. It does not identify the entire nef cone of $Y^+$ or classify every subsequent flop.

In fact, the Shioda–Tate–Wazir formula, in the form of [Cattaneo–Fullwood, Proposition 2.35](https://arxiv.org/pdf/1901.10146), gives

\[
\operatorname{rank}\operatorname{MW}(Y^+/T)
=\rho(Y^+)-\rho(T)-1=9-a>0,
\]

because there are no reducible fibers over divisors. Translations yield infinitely many marked nef chambers: they move the zero section through distinct divisor classes, whereas the integral stabilizer of the original rational polyhedral nef cone is finite. The divisor $S_0$ is rigid because its normal bundle is $K_T$; its birational transforms remain rigid, since a birational map between these minimal threefolds is an isomorphism in codimension one and preserves the spaces of sections of corresponding divisors. Distinct translated sections therefore have distinct divisor classes. This does not imply infinitely many abstract isomorphism classes of minimal models.

Thus allowing arbitrary flops introduces substantial birational geometry even in this explicit bounded family. The value $274$ is attained by the route (1), while a bound for its full closure under interspersed flops and small transitions remains to be proved.
