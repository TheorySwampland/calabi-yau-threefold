# Fractional balancing on an exceptional point fiber

Date: 2026-10-27. Status: new deduction, subject to independent mathematical review. The simultaneous balancing theorem below is proved for a smooth SNC exceptional divisor whose induced polarizations are nef and big on every component. The extension across a component with square-zero polarization remains open.

## Result

The full logarithmic cotangent bundle need not have nonnegative determinant-normalized charge on a point fiber. The existing [relative initial-defect obstruction](general-relative-initial-defect-obstruction.md) realizes a smooth crepant resolution of the isolated quotient germ \(\frac15(1,1,3)\), with exceptional surfaces \(S\simeq\mathbb F_3\) and \(T\simeq\mathbf P^2\). Its actual relatively anti-nef negative part \(N=S+2T\) satisfies

\[
\left(c_2(X)+\frac23(S^2+T^2)+\frac13ST\right)N=-1.
\tag{PF1}
\]

Consequently the fixed full-boundary bundle does not supply a general positivity certificate. The new positive result allows actual reflexive extensions to change by elementary transformations on a root stack.

Let \(X\) be a smooth complex threefold, and let \(E=\sum_{i=1}^sE_i\) be an SNC divisor with smooth projective components. Let

\[
N=\sum_i n_iE_i,\qquad n_i\in\mathbf Q_{>0},
\qquad H_i=-N|_{E_i},
\tag{PF2}
\]

where \(N\) is nonpositive on every curve contained in \(E\). Assume each \(H_i\) is big. Set

\[
h_i=H_i^2>0,\qquad d_i=NE_i^2,\qquad
C_N=\frac38\sum_i\frac{n_i d_i^2}{h_i}.
\tag{PF3}
\]

For a rank-three reflexive sheaf \(B\), write

\[
\Theta(B)=-\operatorname{ch}_2(B)+\frac16c_1(B)^2
          =c_2(B)-\frac13c_1(B)^2.
\tag{PF4}
\]

No assumption on \(K_X\) is needed for the balancing theorem.

<a id="simultaneous-fractional-balancing"></a>

**Simultaneous fractional balancing theorem.** For every positive integer \(R\), let \(p_R:\mathcal X_R\to X\) be the root stack of order \(R\) along every \(E_i\). Starting from \((p_R^*B)^{**}\), finitely many elementary transformations along its root divisors produce a rank-three reflexive sheaf \(B_R\) such that

\[
B_R|_{\mathcal X_R\setminus p_R^{-1}E}
\simeq p_R^*B|_{\mathcal X_R\setminus p_R^{-1}E},
\qquad
\Gamma_N(B_R):=\int_{\mathcal X_R}\Theta(B_R)p_R^*N
\ge-\frac{C_N}{R^2}.
\tag{PF5}
\]

Each transformation strictly increases \(\Gamma_N\). In particular,

\[
\sup_{R,\ B_R}\Gamma_N(B_R)\ge0.
\tag{PF6}
\]

The supremum is over the actual extensions obtained in (PF5). The theorem does not assert that one finite root order achieves a nonnegative value, or that its restrictions are simultaneously semistable.

## Surface estimate

We use ordinary orbifold slope, defined by the rational first Chern class and the pullback of a coarse polarization. A root divisor \(\mathcal E_i\subset\mathcal X_R\) has generic stabilizer \(\mu_R\). To compare with \(E_i\), normalize its surface integrals by

\[
\int_{E_i}^{\mathrm{nor}}\alpha
:=R\int_{\mathcal E_i}\alpha.
\tag{PF7}
\]

Then \(\int_{E_i}^{\mathrm{nor}}p_R^*H_i^2=h_i\), and
\(\Gamma_N(B_R)=\sum_i n_i\int_{E_i}^{\mathrm{nor}}\Theta(B_R|_{\mathcal E_i})\).
The root structures along intersections with other components are retained.

The Bogomolov inequality for ample orbifold slope on these smooth root surfaces follows from [Jiang–Kundu, Theorem 1.1 and its characteristic-zero application](https://arxiv.org/pdf/2104.10614). Their choice of generating sheaf makes the modified slope equivalent to ordinary orbifold slope. For schemes, [Langer, Theorem 3.13 and Lemma 2.1](https://ems.press/content/serial-article-files/26645) give the nef-polarized inequality and the required Hodge statement.

The generic gerbe causes no extra Bogomolov assumption. Decompose a sheaf into the characters of the generic \(\mu_R\), and twist each piece by a power of the tautological root line so that it descends to the effective root surface. The discriminant is unchanged by this line twist. For a semistable direct sum, the original character pieces have equal slope, so Hodge and the discriminant identity combine their inequalities. All intersection degrees are normalized as in (PF7).

Here is the relevant extension to a rational nef polarization on a root surface. If a torsion-free sheaf is stable for a nonzero rational nef class \(H\), its proper subsheaves have a positive discrete gap in \(H\)-slope. Their slopes for a fixed ample class \(A\) are bounded above. It follows that the sheaf remains stable for \(H+\epsilon A\) when \(\epsilon>0\) is sufficiently small. Apply ample orbifold Bogomolov. For a semistable sheaf, use a saturated Jordan–Hölder filtration: its factors have the same \(H\)-slope, and their determinant differences have nonpositive square by Hodge. The usual discriminant identity then proves

\[
\int^{\mathrm{nor}}\left(
 -\operatorname{ch}_2(F)+\frac{c_1(F)^2}{2\operatorname{rk}F}
\right)\ge0
\quad\text{if \(F\) is \(H\)-semistable.}
\tag{PF8}
\]

All slope gaps and upper bounds used here are on a fixed root stack. They follow from the finite stabilizer orders and the existence of the Harder–Narasimhan filtration for an ample class. This argument also gives (PF8) for nonzero nef \(H\) with \(H^2=0\); the quantitative estimate below requires \(H^2>0\).

Let \(F\) have rank three on such a surface, let \(H^2=h>0\), and let its Harder–Narasimhan factors have ranks \(r_a\), slopes \(\mu_a\), and normalized first Chern classes \(D_a=c_1(F_a)/r_a\). Put

\[
w_H(F)=\mu_{\max,H}(F)-\mu_{\min,H}(F).
\tag{PF9}
\]

Additivity of the Chern character gives

\[
\Theta(F)
=\sum_a\left(-\operatorname{ch}_2(F_a)
             +\frac{c_1(F_a)^2}{2r_a}\right)
 -\frac16\sum_{a<b}r_ar_b(D_a-D_b)^2.
\tag{PF10}
\]

By (PF8), Hodge, and the variance bound for numbers in an interval,

\[
\begin{aligned}
\int^{\mathrm{nor}}\Theta(F)
&\ge-\frac1{6h}\sum_{a<b}r_ar_b(\mu_a-\mu_b)^2\\
&=-\frac1{2h}\sum_a r_a(\mu_a-\overline\mu)^2\\
&\ge-\frac{3}{8h}\,w_H(F)^2,
\qquad
\overline\mu=\frac13\sum_a r_a\mu_a.
\end{aligned}
\tag{PF11}
\]

The constant \(3/8\) is sufficient; no sharp constant is needed.

## Actual elementary transformation

Write \(\mathcal D=\mathcal E_i\), so its divisor class is \(p_R^*E_i/R\). A reflexive sheaf on a smooth threefold restricts to a torsion-free sheaf on a smooth divisor. Indeed it is locally free away from finitely many points, and its depth at those points is at least two. Restriction by a local equation leaves depth at least one. These statements hold on smooth stack charts.

For a torsion-free quotient \(Q\) of \(F=B_R|_{\mathcal D}\), of rank \(q\in\{1,2\}\), form the actual kernel

\[
0\longrightarrow B_R'
\longrightarrow B_R
\longrightarrow i_*Q
\longrightarrow0.
\tag{PF12}
\]

The kernel is reflexive by the depth lemma. No reflexive hull that discards a curve quotient is inserted after this transformation. The standard restriction sequence is

\[
0\longrightarrow Q\otimes\mathcal O_{\mathcal D}(-\mathcal D)
\longrightarrow B_R'|_{\mathcal D}
\longrightarrow\ker(F\to Q)
\longrightarrow0.
\tag{PF13}
\]

For reference, these are the elementary transformations of [Chen–Sun, Lemma 2.4 and Proposition 2.6](https://arxiv.org/pdf/1808.02172). Their proposition has the conormal twist, as in (PF13).

The degree-two closed-immersion Riemann–Roch formula gives

\[
\Theta(B_R')-\Theta(B_R)
=i_*c_1(Q)-\frac q3c_1(B_R)\mathcal D
-\frac{q(3-q)}6\mathcal D^2.
\tag{PF14}
\]

This identity remains valid when \(B_R\) is nonfree at finitely many points: the divisor equation is a nonzerodivisor on \(B_R\), and those points do not change the degree-two Chern identity.

With \(t=1/R\), \(H_i=-N|_{E_i}\), and the normalized slopes from (PF7), (PF14) becomes

\[
\Gamma_N(B_R')-\Gamma_N(B_R)
=tq\bigl(\mu_{H_i}(F)-\mu_{H_i}(Q)\bigr)
 -\frac{t^2q(3-q)}6\,d_i.
\tag{PF15}
\]

The coefficients \(d_i\) are positive under the theorem's hypotheses. In fact, distinct components meet in effective curves, so \(NE_iE_j\le0\) for \(i\ne j\), and

\[
h_i=N^2E_i=n_i d_i+\sum_{j\ne i}n_jNE_iE_j
\le n_i d_i.
\tag{PF16}
\]

## Finite simultaneous improvement

Suppose \(\Gamma_N(B_R)<-C_Nt^2\). By (PF11) and the decomposition following (PF7), some component has

\[
w_i:=w_{H_i}(B_R|_{\mathcal E_i})>t d_i.
\tag{PF17}
\]

Take the final Harder–Narasimhan quotient \(Q\) on that component. If its rank is \(q\), then \(q\le2\), and at least one rank unit occurs at the maximal slope. Therefore

\[
\mu_{H_i}(F)-\mu_{H_i}(Q)\ge\frac{w_i}{3}.
\tag{PF18}
\]

Combining (PF15), (PF17), and (PF18) proves that the elementary transformation strictly increases \(\Gamma_N\).

To obtain finite termination, choose a positive integer \(b\) with \(bN\) integral. On a threefold root stack of common order \(R\), stabilizer orders divide \(R^3\). Integral zero-cycles therefore have degrees in \(R^{-3}\mathbf Z\). Since \(\Theta=c_2-c_1^2/3\), in particular every value under consideration belongs to

\[
\Gamma_N(B_R)\in\frac1{6bR^3}\mathbf Z.
\tag{PF19}
\]

Thus a strictly increasing sequence of such values cannot remain below the fixed threshold \(-C_N/R^2\). Repeatedly apply (PF12) while below that threshold. The resulting finite sequence proves (PF5).

This proof permits a later transformation on one component to destabilize another. The single global functional, its fixed rational lattice, and the estimate (PF11) control the whole sequence.

## One-component optimal extension

The same calculation explains how the optimal-extension construction improves after taking roots. Suppose there is one smooth projective divisor \(E\), choose a rational ample or nef-and-big class \(H\) on \(E\), and assume

\[
\delta=-\frac{E|_E\cdot H}{R}>0.
\tag{PF20}
\]

On the root divisor, the conormal twist in (PF13) adds \(\delta\) to every quotient slope. Let the distinct Harder–Narasimhan slopes of \(F\) be \(\mu_1>\cdots>\mu_\ell\), and transform using the quotient by the first Harder–Narasimhan subsheaf. Its new width satisfies

\[
w_H(F')
\le
\max\{\mu_2-\mu_\ell,\,
       w_H(F)-\delta,\,
       \mu_2-\mu_1+\delta,\,
       0\}.
\tag{PF21}
\]

If \(w_H(F)\ge\delta\), every entry on the right is strictly smaller than \(w_H(F)\). Slopes lie in a discrete rational set for fixed \(R\), so finitely many such transformations give width \(<\delta\). This is the existence argument underlying [Chen–Sun, Theorem 1.4(I) and Lemma 3.2](https://arxiv.org/pdf/1808.02172), with the slope of the conormal bundle replacing their unit increment.

For \(H=-E|_E\) nef and big, it yields

\[
w_H(F_R)<\frac{H^2}{R},
\qquad
\int_E^{\mathrm{nor}}\Theta(F_R)>-\frac{3H^2}{8R^2}.
\tag{PF22}
\]

Only the positivity in (PF20) is needed for this existence argument. The uniqueness assertions in the source are separate and are not used here.

## Square-zero obstruction

The condition \(h_i>0\) has a precise role: it converts a negative discriminant into a lower bound for slope width. Bogomolov itself still holds for a nonzero nef polarization of square zero, by (PF8).

There is no corresponding quantitative bound depending only on width and total determinant. Let \(S=\mathbf P^1\times\mathbf P^1\), let \(u,v\) be its ruling classes, and take the root stack of order \(R\) along a smooth divisor in class \(u\). For \(k>0\), the rational class

\[
A_{R,k}=\frac{u}{R}+kv
\tag{PF23}
\]

is the first Chern class of an actual line bundle on that stack. Set \(H=v\) and
\(F_{R,k}=\mathcal O(A_{R,k})\oplus\mathcal O(-A_{R,k})\oplus\mathcal O\).
Since \(u^2=v^2=0\) and \(uv=1\),

\[
c_1(F_{R,k})=0,\qquad
w_H(F_{R,k})=\frac2R,\qquad
\int\Theta(F_{R,k})=-A_{R,k}^2=-\frac{2k}{R}.
\tag{PF24}
\]

This is an actual surface bundle example. It shows why determinant normalization and width \(O(R^{-1})\) alone cannot replace (PF11) on a component with \(H^2=0\). It is not an example of the cotangent extension of a canonical germ, and it is not a counterexample to a coupled theorem for an entire exceptional fiber.

For the point-fiber problem, the matrix \((NE_iE_j)\) may be positive definite even when some \(h_i=0\). That matrix controls exceptional divisor coefficients of a global determinant. The classes of the Harder–Narasimhan factors on individual \(E_i\) need not be restrictions of such global divisors, so this control alone does not rule out the phenomenon in (PF24).

## Descent question

For a rational anti-nef point-fiber divisor \(N\), relative semiampleness of \(-N\) suggests contracting its null direction:

\[
q:X\longrightarrow Z,\qquad N=q^*N_Z,
\qquad -N_Z\text{ relatively ample}.
\tag{PF25}
\]

A surface \(E_i\) has \(N^2E_i=0\) exactly when its image under this contraction has dimension at most one. The surviving exceptional surfaces carry big polarizations. If \(q\) is crepant, its generic curve singularities are quotient/ADE and may be approached using the existing universal-cluster transform. Changes supported over isolated points of \(Z\) have zero pairing with \(q^*N_Z\).

This does not prove a reduction to (PF5). The surviving surfaces on \(Z\) can be singular or nonnormal, and a new resolution reintroduces components with square-zero polarization. A valid descent theorem must preserve actual reflexive lattices and account for conductor and curve terms in surface restriction and elementary transformation. Neither an automatic descent statement nor a sign for those terms is asserted here.

The concrete output is therefore the simultaneous nef-and-big theorem (PF5), together with the explicit quantitative obstruction (PF24) to extending its proof by slope width alone.
