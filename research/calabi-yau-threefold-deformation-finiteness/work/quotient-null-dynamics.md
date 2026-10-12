# Fibration and dynamics in the null residual

Date: 2026-10-12. Status: proved reduction, conditional only on the residual hypotheses already established in this research unit.

The existence of any regular fibration to a curve removes the corresponding free quotients from the unresolved class: the cubic makes that fibration unique and invariant under every automorphism. Separately, Oguiso's theorem excludes regular surface fibrations preserved by a positive-entropy automorphism with a biregular base action. Neither conclusion asserts rational primitivity.

## Setting

Let \(Y\) be a smooth projective simply connected Calabi–Yau threefold in the Euler-zero rank-four Lorentz residual. In the rational coordinates supplied by completing the square, write

\[
N^1(Y)_{\mathbf R}=\mathbf R e\oplus W,\qquad
t(e)=1,\quad W=\ker t,\qquad
F(t,w)=t\bigl(q(w)+\delta t^2\bigr),
\]

where \(F(x)=x^3\), \(q\) is nondegenerate of signature \((1,2)\), \(\delta\in\mathbf Q\), and

\[
c_2(Y)\cdot x=\kappa t(x),\qquad \kappa>0.
\]

Assume the conclusion of [the null nonvanishing reduction](quotient-null-nonvanishing.md): there is no nonzero effective divisor with zero \(c_2\)-pairing. In the non-virtually-cyclic branch of that note, this conclusion holds on every deformation member and the actual nef cone is constant under parallel transport.

The curve argument below does not require non-virtual-cyclicity independently of its use in establishing this hypothesis.

## The square-zero ray

**Lemma.** If \(L\) is a nonzero nef integral divisor with an effective positive multiple and \(L^2\equiv0\), then \(\delta=0\) and \(L\in\mathbf R_{>0}e\). In particular there is at most one such ray.

**Proof.** Nefness gives \(c_2(Y)\cdot L\ge0\). The effective multiple and the hypothesis exclude equality, so write \(L=(t,w)\) with \(t>0\). Let \(B\) denote the bilinear polarization of \(q\). Since \(L^2\equiv0\), the differential \(dF_L\) is zero. Its restriction to \(W\) is

\[
(dF_L)(0,z)=2tB(w,z).
\]

Nondegeneracy of \(B\) gives \(w=0\). Its value on \(e\) is then \(3\delta t^2\), so \(\delta=0\). The conclusion follows. \(\square\)

When \(\delta=0\), the quadratic factor \(Q(t,w)=q(w)\) has radical \(\mathbf R e\). Every automorphism fixes \(t\) and \(F\), hence also \(Q=F/t\), and fixes \(e\). The lemma does not assert that \(e\) is nef or effective without the stated divisor.

## The unique curve fibration

**Proposition.** If \(Y\) has a nonconstant morphism to a projective curve, then after Stein factorization it is a K3 fibration

\[
f:Y\longrightarrow\mathbf P^1.
\]

It is unique up to isomorphism of its base and is preserved by all of \(\operatorname{Aut}(Y)\). Necessarily \(\delta=0\).

**Proof.** Stein factorization gives a normal, hence smooth, base curve \(C\) and connected fibers. The injection \(H^1(C,\mathcal O_C)\hookrightarrow H^1(Y,\mathcal O_Y)=0\) gives \(C\simeq\mathbf P^1\). Set \(L=f^*\mathcal O_{\mathbf P^1}(1)\). It is nonzero, nef, effective and satisfies \(L^2=0\), so the lemma applies.

A smooth general fiber \(S\) has trivial canonical bundle by adjunction and trivial normal bundle. It is a K3 or abelian surface. The tangent sequence along \(S\) gives

\[
c_2(Y)\cdot L=\int_Sc_2(S).
\]

An abelian fiber would make this zero, contrary to the hypothesis. Thus \(S\) is K3 and \(c_2(Y)\cdot L=24\).

For every \(g\in\operatorname{Aut}(Y)\), the class \(g^*L\) is on the same ray and has the same \(c_2\)-pairing, so \(g^*L=L\) numerically. In this simply connected setting \(\operatorname{Pic}(Y)\cong H^2(Y,\mathbf Z)\) is torsion free, and numerical equality of these integral classes is linear equivalence. Therefore \(g\) preserves the line bundle \(L\).

Because \(f_*\mathcal O_Y=\mathcal O_{\mathbf P^1}\),

\[
H^0(Y,L)=H^0(\mathbf P^1,\mathcal O_{\mathbf P^1}(1)),
\]

so the complete linear system \(|L|\) is exactly \(f\). It follows that \(g\) induces \(g_{\mathbf P^1}\in\operatorname{Aut}(\mathbf P^1)\) and \(f\circ g=g_{\mathbf P^1}\circ f\). Two curve fibrations have fiber classes on this ray, both with \(c_2\)-pairing 24, hence the same line bundle and complete linear system. This proves uniqueness. \(\square\)

No primitivity of the integral fiber class was assumed. The value 24 fixes its scale.

The preservation argument also works with finite Picard torsion: after replacing \(L\) by a common torsion-killing power, every automorphism preserves \(|L^{\otimes N}|\), whose Stein factorization is still \(f\). Thus this part of the argument does not intrinsically require simple connectedness.

## Descent to a free quotient

**Corollary.** Let \(G\subset\operatorname{Aut}(Y)\) be finite and free, and suppose the quotient \(X=Y/G\) has trivial canonical bundle. If \(Y\) has a morphism to a curve, then \(X\) admits a regular fibration to \(\mathbf P^1\). All such \(X\) are algebraically bounded.

**Proof.** Let \(\overline G\subset\operatorname{Aut}(\mathbf P^1)\) be the induced finite group. The invariant morphism

\[
Y\xrightarrow{f}\mathbf P^1\longrightarrow\mathbf P^1/\overline G
\]

descends through the finite quotient to a surjective morphism

\[
h:X\longrightarrow\mathbf P^1/\overline G\simeq\mathbf P^1.
\]

It has connected fibers. Indeed, if \(\pi:\mathbf P^1\to\mathbf P^1/\overline G\) is the quotient map, taking invariants gives

\[
h_*\mathcal O_X
=\bigl((\pi\circ f)_*\mathcal O_Y\bigr)^G
=\bigl(\pi_*\mathcal O_{\mathbf P^1}\bigr)^{\overline G}
=\mathcal O_{\mathbf P^1/\overline G}.
\]

The quotient is smooth and projective, and its intermediate holomorphic forms vanish by pullback to \(Y\). It therefore satisfies the Calabi–Yau convention in [Engel–Filipazzi–Greer–Mauri–Svaldi, Definition 2.1](https://arxiv.org/html/2507.00973v1#S2.SS1). Their [Corollary 8.3](https://arxiv.org/html/2507.00973v1#S8) bounds all Calabi–Yau threefolds admitting a fibration; it does not require simple connectedness. \(\square\)

In fact \(G\to\overline G\) is injective here. An element acting trivially on the base acts symplectically on a smooth K3 fiber, because it preserves the descended three-form on \(Y\). If a nontrivial cyclic subgroup acted freely on that fiber, its quotient would again have trivial canonical bundle, irregularity zero and \(\chi(\mathcal O)=2\). Multiplicativity of \(\chi(\mathcal O)\) under the finite étale cover would force the cyclic subgroup to have order one. Thus the general fiber of \(h\) is also K3.

## The regular surface-fibration exclusion

Oguiso's relevant convention for a Calabi–Yau threefold includes simple connectedness. His current theorem applies to a regular elliptic fibration \(f:Y\to B\), with connected fibers, and \(g\in\operatorname{Aut}(Y)\) satisfying

\[
f\circ g=g_B\circ f,\qquad g_B\in\operatorname{Aut}(B),\qquad d_1(g)>1.
\]

It supplies a birational **morphism** \(\tau:B\to B'\) such that \(\tau\circ f:Y\to B'\) is a \(c_2\)-contraction on the same \(Y\). No section is required, and the base action may have infinite order. [Oguiso, *Fibered Calabi–Yau threefolds with relative automorphisms of positive entropy and \(c_2\)-contractions*, version 2, Theorem 1.5(2)](https://arxiv.org/html/2401.04298v2#S1).

Choose a sufficiently ample effective Cartier divisor \(H'\) on \(B'\). Then

\[
0\ne D=(\tau\circ f)^*H'\ge0,\qquad c_2(Y)\cdot D=0,
\]

contradicting the residual hypothesis. Consequently no such \(g\)-equivariant regular surface fibration exists on \(Y\). The original \(f\) need not itself be a \(c_2\)-contraction before contracting the base.

For a morphism to a normal surface, the general fiber is automatically elliptic: generic smoothness and adjunction give a smooth connected curve with trivial canonical bundle. Thus the exclusion covers every regular surface fibration equivariant in the displayed biregular sense.

### The fibration stabilizer

**Corollary.** For every regular surface fibration \(f:Y\to B\), the group

\[
\operatorname{Aut}(f)=
\{g\in\operatorname{Aut}(Y):f\circ g=g_B\circ f
\text{ for some }g_B\in\operatorname{Aut}(B)\}
\]

is virtually cyclic. If \(\operatorname{Aut}(Y)\) is not virtually cyclic, the orbit of \(f\), with fibrations identified up to isomorphism of the base, is infinite.

**Proof.** The preceding exclusion makes every element of \(\operatorname{Aut}(f)\) have zero entropy. Its integral image in \(O(W,q)\) is discrete, has finite kernel, and contains no hyperbolic element. Here a hyperbolic Lorentz element has spectral radius greater than one on \(W\), hence also on \(N^1(Y)\).

Pass to a finite-index orientation-preserving torsion-free congruence subgroup of this image. Each nonidentity element is then parabolic. Two parabolics with distinct boundary fixed points have powers whose product is hyperbolic, so all nonidentity elements share a fixed point. After putting it at infinity in the upper half-plane, this subgroup consists of translations. A discrete subgroup of the translation group is cyclic. Restoring the finite index and the finite kernel proves virtual cyclicity.

If the orbit of \(f\) were finite, its stabilizer \(\operatorname{Aut}(f)\) would have finite index in \(\operatorname{Aut}(Y)\), making the latter virtually cyclic as well. \(\square\)

## The precise remaining dynamics

After removing the bounded curve-fibration branch, a remaining \(Y\) has no regular morphism to a curve. A positive-entropy automorphism of it cannot preserve a regular morphism to a surface with a biregular induced base action.

These statements do not prove rational primitivity. A rational fibration need not become a morphism on the given \(Y\). Even when \(f\) is regular, an induced base map known only to be birational falls under Theorem 1.5(1), which may replace \(Y\) by another smooth birational model. Its \(c_2\)-null divisor does not automatically transfer to one on \(Y\), because the \(c_2\)-pairing can change under flops. The same-model conclusion used above is specifically part (2).

The broader classification proposed in [Oguiso, *Automorphisms of Calabi–Yau threefolds from algebraic dynamics and the second Chern class*, Proposition 0.11](https://arxiv.org/html/2407.17297v1) remains conditional on rational nef null-class existence and nef semiampleness. The residual null face already supplies rational classes; their semiampleness remains the unresolved hypothesis. No classification of all positive-entropy automorphisms, or rational primitivity criterion for the present residual, follows from that proposition unconditionally.
