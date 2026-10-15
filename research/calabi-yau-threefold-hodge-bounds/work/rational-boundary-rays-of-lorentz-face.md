# Rational boundary rays of the Lorentz nef face

Research date: 2026-10-16. Status: new arithmetic and geometric consequences of the Lorentz-face theorem, pending separate independent review. Meyer’s theorem produces a nef Cartier class of numerical dimension one when the radical has dimension at least four. This does not establish abundance; the precise section obstruction is retained below.

## Setting

Use the canonical endpoint and notation of [The radical nef face is a Lorentz cone](lorentz-radical-nef-face.md):

$$
g:X\longrightarrow Y,\qquad
R=\operatorname{rad}q_D,\qquad W=\mathbf RD\oplus R,
\qquad r=\dim R.
$$

The rational symmetric form $Q$ on $W$ has signature $(1,r)$ and satisfies

$$
Q(D,D)=1,\qquad
AB=Q(A,B)D^2\quad(A,B\in W),
$$

$$
\mathcal F_D
=\{B\in W:Q(B,B)\ge0,\ Q(D,B)\ge0\}
=\operatorname{Nef}(Y)\cap W.
\tag{1}
$$

Every class in $W$ has zero cube and zero smooth-source second-Chern pairing. No nonzero rational class in $\mathcal F_D$ has an effective positive multiple, since there are no $D^2$-null prime divisors on $Y$. The term “future” below means the component selected by $D$ in (1).

## Meyer’s theorem and a rational numerical-dimension-one class

Meyer’s theorem states that an indefinite rational quadratic form in at least five variables has a nonzero rational isotropic vector. An original reference is A. Meyer, *Mathematische Mittheilungen*, Vierteljahrsschrift der Naturforschenden Gesellschaft in Zürich **29** (1884), 209–222, Part II, “Ueber die Auflösung der Gleichung $ax^2+by^2+cz^2+du^2+ev^2=0$ in ganzen Zahlen,” 220–222. The general symmetric-form statement appears in the final paragraph of [printed p.222, original scan](https://upload.wikimedia.org/wikipedia/commons/8/86/Vierteljahrsschrift_der_Naturforschenden_Gesellschaft_in_Z%C3%BCrich_%28IA_vierteljahrsschr29natu%29.pdf#page=230). Clearing denominators passes from rational coefficients to the integral formulation there.

Thus $r\ge4$ supplies a nonzero rational $e\in W$ with $Q(e,e)=0$. Choose its sign so that $Q(D,e)>0$. Equation (1) makes $e$ nef. After clearing denominators, it is represented by a nonzero Cartier divisor $L$ with

$$
\boxed{
L^2=0,\qquad \nu(L)=1,\qquad c_2(X)g^*L=0,
\qquad H^0(Y,\mathcal O_Y(mL))=0\quad(m>0).}
\tag{2}
$$

Its numerical dimension is exactly one because a nonzero nef class has positive intersection with the square of an ample class. Pullback gives a nef nonsemiample numerical-dimension-one class on the same smooth strict Calabi–Yau source $X$.

There is no $L$-trivial prime divisor downstairs. Indeed, for every prime $S$,

$$
LDS=Q(L,D)D^2S>0,
\tag{3}
$$

so $L|_S$ cannot be numerically trivial. This is stronger than merely producing an abstract numerical-dimension-one class: it lies on the existing model, with no further prime-support elimination required.

The arithmetic implication is conditional in the needed direction. If one could exclude nonsemiample numerical-dimension-one classes in this configuration, then (2) would give $r\le3$. Meyer’s theorem alone does not exclude them and therefore does not yet give that rank bound.

## One rational ray gives a rational parametrization

Assume there is any nonzero rational future isotropic vector $e$, whether supplied by Meyer’s theorem or by a lower-dimensional rational form. Put

$$
a=\frac{Q(D,D)}{2Q(D,e)}=\frac1{2Q(D,e)}>0,
\qquad f=D-ae.
$$

Then

$$
Q(f,f)=0,\qquad Q(D,f)=\frac12>0,
\qquad\boxed{D=ae+f.}
\tag{4}
$$

Thus $D$ is a positive rational combination of two distinct rational nef numerical-dimension-one rays. Both summands have zero Chern pairing and no effective positive multiple.

For the parametrization, rescale $f$ by a positive rational number so that $Q(e,f)=1$, and let

$$
K=\langle e,f\rangle^\perp.
$$

The space $K$ is rational and negative definite. For every $z\in K$,

$$
v(z)=e+z-\frac{Q(z,z)}2f
\tag{5}
$$

is future isotropic and satisfies $Q(v(z),f)=1$. Conversely, after positive rescaling, every future isotropic ray other than $\mathbf R_{\ge0}f$ has this form. Rational $z$ give rational rays. Therefore the rational boundary rays are dense in the projectivized real boundary of $\mathcal F_D$.

They also span $W$: the rays of $e,f$ supply their hyperbolic plane, and $v(z)-v(-z)=2z$ supplies $K$. When $r=1$ the boundary consists of the two rational rays already displayed. When $r\ge2$ there are infinitely many rational boundary rays.

The real Witt index remains one, independently of $r$. In particular, this density does not give a two-dimensional totally isotropic plane; two distinct future isotropic rays have strictly positive mutual pairing.

## Surface positivity extends to the entire pseudoeffective cone

The [numerical-dimension-one surface-positivity theorem](chern-null-surface-positivity.md#numerical-dimension-one-and-the-movable-cone) applies to both summands in (4). For arbitrary pseudoeffective real divisor classes $B_1,B_2$ on $Y$, it gives

$$
eB_1B_2\ge0,\qquad fB_1B_2\ge0.
$$

Taking the positive combination (4) yields

$$
\boxed{DB_1B_2\ge0
\quad\text{for all }B_1,B_2\in
\overline{\operatorname{Eff}}^1(Y).}
\tag{6}
$$

In particular, $DB^2\ge0$ now holds for every pseudoeffective divisor class $B$, without the earlier condition $D^2B=0$. The same cited theorem gives $eB$ and $fB$ in the closed movable curve cone; hence

$$
\boxed{D\cdot B\in\overline{\operatorname{Mov}}_1(Y)
\quad\text{for every }B\in\overline{\operatorname{Eff}}^1(Y).}
\tag{7}
$$

There is a useful equivalent Lorentz interpretation. Modulo $\operatorname{rad}q_D$, the pseudoeffective divisor cone lies in the closed future cone for $q_D$, since (6) gives nonnegative square and nefness gives nonnegative pairing with an ample class. Thus reverse Cauchy gives

$$
DB_1B_2\ge
\sqrt{(DB_1^2)(DB_2^2)}
\tag{8}
$$

for pseudoeffective $B_1,B_2$. These are additional geometric restrictions, but the closure in (7) still does not produce an actual covering family of null curves.

## The rational boundary loses cohomological one-ampleness

Every nonzero rational boundary class $L$ in (2) is not cohomologically $1$-ample. Suppose otherwise and choose an ample Cartier divisor $H$. Rational singularities and smooth-source Riemann–Roch give

$$
\chi\bigl(Y,\mathcal O_Y(mL-H)\bigr)
=\frac m2LH^2+\chi\bigl(Y,\mathcal O_Y(-H)\bigr),
\tag{9}
$$

because $L^2=0$ and $c_2(X)g^*L=0$. The leading coefficient is strictly positive. Cohomological $1$-ampleness would kill degrees at least two for large $m$, and consequently

$$
h^0(Y,mL-H)=\chi(Y,mL-H)+h^1(Y,mL-H)>0.
$$

This makes $mL$ the sum of an ample divisor and an effective divisor, hence big, contradicting $\nu(L)=1$.

The rational density above and openness of the real $1$-ample cone then exclude every nonzero real boundary point as well. Combined with the interior result in [the Lorentz-face theorem](lorentz-radical-nef-face.md#no-timelike-boundary-remains-including-an-irrational-one), this identifies exactly

$$
\boxed{
\mathcal F_D\cap\operatorname{Amp}_1(Y)
=\operatorname{relint}\mathcal F_D
}
\tag{10}
$$

whenever a rational isotropic ray exists. Here the relative interior excludes the vertex. In particular, the $1$-ampleness used for interior classes cannot be carried to $L$ by taking a boundary limit.

## Why the form-section trigger is still unavailable

Replace $L$ by a positive Cartier multiple so that $L=aD+M$ with $a\in\mathbf Z_{>0}$ and $M$ an integral radical class. The accepted [reflexive cotangent duality theorem](reflexive-cotangent-duality-defect.md) gives

$$
\chi\bigl(Y,\Omega_Y^{[p]}(kL)\bigr)=0
\qquad(p=1,2,\ k\in\mathbf Z).
\tag{11}
$$

The endpoint finite-section theorem also gives $H^0(Y,\Omega_Y^{[p]}(kL))=0$ for sufficiently large $|k|$. In fact, its finite total support over all null twists proves more: all but finitely many rational boundary rays satisfy

$$
H^0\bigl(Y,\Omega_Y^{[p]}(kL)\bigr)=0
\qquad(p=1,2,\ k\ne0)
\tag{12}
$$

for every Cartier class $L$ on that ray. At most three boundary rays can contain any such occupied degree, by the total dimension bound $n_1+n_2\le3$.

Maximal Cohen–Macaulay duality gives the corresponding $H^3$ vanishing. Consequently (11) says only

$$
h^1\bigl(Y,\Omega_Y^{[p]}(kL)\bigr)
=h^2\bigl(Y,\Omega_Y^{[p]}(kL)\bigr)
\qquad(|k|\gg0).
\tag{13}
$$

On every ray outside the finite exceptional list, the equality in (13) holds for every $k\ne0$. Neither version forces a differential section. The uniform interior acyclicity bounds have the form $|m|\ge A\|M'\|+B$ for twists $mD+M'$. Along $kL=kaD+kM$, both terms grow linearly, so those bounds do not automatically include this boundary ray. Independently, (9) proves that general-sheaf $1$-ampleness genuinely fails there.

On the smooth source, the [numerical-dimension-one restrictions](nef-dimension-one.md) make $N=g^*L$ have maximal nef dimension three if it remains nonsemiample. They also give scalar acyclicity and the twisted-cotangent Euler relation

$$
h^2\bigl(X,\Omega_X^1(kN)\bigr)
-h^1\bigl(X,\Omega_X^1(kN)\bigr)
=-\frac{e(X)}2
\qquad(|k|\gg0).
$$

The zero Euler characteristic in (11) is downstairs; it does not assert $e(X)=0$.

The [differential tensor trigger](tensor-section-trigger.md) would give semiampleness from sufficiently many twisted tensor sections, or from an individual section with a suitable nonzero invariant. A hypothetical one-form has additional integrability and canonical-foliation restrictions, but its existence is not supplied by (11)–(13), by the density of rational rays, or by surface positivity. The arithmetic step therefore reduces a large radical to a tightly constrained numerical-dimension-one configuration; obtaining the required section, effective decomposition, or covering family remains a separate geometric step.
