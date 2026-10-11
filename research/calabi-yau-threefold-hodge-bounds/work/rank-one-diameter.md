# Diameter escape in Picard rank one

Research date: 2026-10-12. This gives a concrete limitation of the metric hypothesis in [near-flat-topology.md](near-flat-topology.md). It is an application of established degeneration results, with elementary invariant calculations; it is not a new unbounded-Hodge construction.

**Proposition.** There is a smooth polarized family of simply connected strict projective Calabi–Yau threefolds with

\[
\operatorname{Pic}(X_t)=\mathbb Z H_t,\qquad H_t\text{ primitive and very ample},
\qquad H_t^3=5,\qquad c_2(X_t)H_t=50,
\qquad(h^{1,1},h^{2,1})=(1,101),
\]

whose volume-one Ricci-flat diameters tend to infinity. More precisely, along its large-complex-structure degeneration,

\[
\boxed{\operatorname{diam}(X_t,g_t^{\mathrm{vol}=1})
\asymp\sqrt{\log(1/|t|)}.}
\tag{1}
\]

None of the smooth fibers admits a nontrivial morphism with connected positive-dimensional fibers onto a positive-dimensional projective base. Thus simple connectedness, Picard rank one, absence of an algebraic fibration, and fixed primitive very ample numerical data do not imply a diameter bound for all members of a family.

## Family and invariant

Take

\[
X_t=\left\{x_0x_1x_2x_3x_4+t\sum_{i=0}^4x_i^5=0\right\}
\subset\mathbb P^4,
\qquad 0<|t|<\frac15,
\tag{2}
\]

and let $H_t=\mathcal O_{X_t}(1)$. A singular point cannot have a zero coordinate: differentiation in any nonzero coordinate would then give $5t x_i^4\ne0$. If all coordinates are nonzero, multiplying the five derivative equations by the corresponding coordinates gives

\[
P+5t x_i^5=0\quad(0\le i\le4),\qquad P=\prod_i x_i.
\]

Their product implies $(-5t)^5=1$, impossible in the stated punctured disk. The family is therefore smooth there, and its hypersurface model over the whole disk is projective and flat. Relative adjunction supplies the required trivial relative canonical bundle over the punctured disk.

The integral Lefschetz theorem gives $\pi_1(X_t)=0$ and $H^2(X_t,\mathbb Z)=\mathbb Z H_t$. The hypersurface exact sequence gives $H^1(\mathcal O_{X_t})=H^2(\mathcal O_{X_t})=0$, and adjunction gives $K_{X_t}\sim0$. Consequently $\operatorname{Pic}(X_t)=\mathbb Z H_t$, including primitivity of the displayed polarization.

The normal sequence computes

\[
c(TX_t)=\frac{(1+H_t)^5}{1+5H_t}
=1+10H_t^2-40H_t^3.
\]

Thus $H_t^3=5$, $c_2H_t=50$ and $e(X_t)=-200$. Since $h^{1,1}=1$, the strict Calabi–Yau Euler formula gives $h^{2,1}=101$.

For the fibration assertion, the pullback $D$ of an ample divisor from a base of dimension one or two would be a nonzero nef divisor with $D^3=0$. Every nonzero nef divisor on a rank-one smooth fiber is a positive real multiple of $H_t$, whose cube is positive. This is a contradiction. The assertion concerns algebraic fibrations, and makes no claim about real Lagrangian fibrations in collapsing metrics.

## Diameter calculation

With $t=e^{-s}$, (2) is exactly the dimension-three Fermat family studied by [Yang Li, *SYZ conjecture for Calabi–Yau hypersurfaces in the Fermat family*, equation (1) and §1](https://arxiv.org/abs/1912.02360). Its degeneration at $t=0$ is a large complex structure limit. Equivalently, the essential skeleton has dimension three; in particular its dimension is positive.

[Li–Tosatti, *Diameter bounds for degenerating Calabi–Yau metrics*, Theorem 1.1](https://arxiv.org/html/2006.13068v2) applies to this polarized family. If $\widetilde\omega_t$ is the Ricci-flat form in

\[
[\widetilde\omega_t]=\frac{H_t}{\log(1/|t|)},
\]

its diameter is bounded above and below by positive constants independent of small $t$. Uniqueness of the Ricci-flat representative shows that the form $\omega_t$ in class $H_t$ is exactly

\[
\omega_t=\log(1/|t|)\,\widetilde\omega_t.
\]

Distances therefore acquire the factor $\sqrt{\log(1/|t|)}$. Since $\int_{X_t}\omega_t^3/6=5/6$ is fixed, volume normalization introduces only the constant metric factor $(6/5)^{1/3}$. This proves (1). The proof uses the established diameter theorem and does not require a classification of the collapsed limit or a global SYZ fibration.

## Energy and the remaining choice

Write $g_t=g_t^{\mathrm{vol}=1}$ and $D_t=\operatorname{diam}(X_t,g_t)$. Chern–Weil gives a fixed positive number

\[
\mathcal E(g_t)=\int_{X_t}|\operatorname{Rm}(g_t)|^2\,dV_{g_t}
=A_3\,50\left(\frac65\right)^{1/3},
\]

where $A_3>0$ depends only on the curvature convention. If instead $\widehat g_t=D_t^{-2}g_t$ has diameter one, real dimension six gives

\[
\operatorname{Vol}(\widehat g_t)=D_t^{-6}\asymp(\log(1/|t|))^{-3},
\qquad
\mathcal E(\widehat g_t)=D_t^{-2}\mathcal E(g_t)
\asymp(\log(1/|t|))^{-1}.
\tag{3}
\]

The diameter-one sequence has energy tending to zero and volume tending to zero. It therefore does not meet the noncollapse hypothesis of the near-flat topological theorem. No Hodge numbers grow in this example.

There are two distinct choices left in a possible metric approach. A bound valid for every polarized member is ruled out by this family. A theorem selecting, in each smooth deformation class, some representative and polarization with uniformly bounded Chern pairing and normalized diameter is not ruled out. Hodge numbers are invariant under smooth deformation, so such a selection theorem would suffice by [near-flat-topology.md](near-flat-topology.md). No such uniform selection theorem is proved here.
