# The actual generated endpoint and its canonical obstruction

Date: 2026-10-28. Continuation from batch b151f8f.

The retained generated system of the actual birational conductor model cannot produce a different terminal E3/E4/E5 endpoint satisfying the nef target-adjoint condition. Its relatively canonical endpoint is the original smooth model itself. At every nontrivial conductor fibre, a terminal model also necessarily retains a positive-dimensional fibre, so no multiple of the same polarization generates the selected point ideal.

The explicit charge-one Francia construction exhibits both failures on one curve. Its proposed point repair has numerical cube $V-1$, but complete section ring $R(X,H)$ and volume $V$. These are proved obstructions to applying the preceding [generated point-repair theorem](positive-charge-repair.md), rather than new conditional applications of it. No smaller admissible class is produced in this note.

## The retained conductor model

Retain the exact degree-one smooth line-conductor hypotheses of [birational-conductor-production.md](birational-conductor-production.md#actual-source-and-divisor). In particular, $X$ is a smooth strict Calabi–Yau threefold, $H$ is the ample free minimum in the stated Picard-one, one-generator source sector, and $V=H^3\ge730$. Write

$$
\pi:W=\operatorname{Bl}_{D_0}X\longrightarrow X,
\qquad R=\operatorname{Exc}(\pi),
\qquad M=\pi^*H-R,
\qquad K_W=R.
\tag{1}
$$

The actual $M$ is generated and big. Its Stein morphism is small and birational:

$$
f:W\longrightarrow Z,\qquad M=f^*P,
\tag{2}
$$

where $Z$ is normal and $P$ is ample generated Cartier. The inherited exact identities are

$$
M^3=V-6,\qquad K_W+M=\pi^*H.
\tag{3}
$$

For every contracted curve $C$,

$$
K_WC=RC=(\pi^*H)C>0.
\tag{4}
$$

The source Picard number is two, and the small contraction has relative Picard number one. Thus $K_W$ is $f$-ample.

Every point $z$ with a nontrivial fibre is outside the rationally Gorenstein locus of $Z$. Indeed, if $K_Z$ were rational Cartier near $z$, smallness would give $K_W=f^*K_Z$ there. Equation (4) would then be zero on a contracted curve.

## Uniqueness of the nef target-adjoint endpoint

**Theorem.** Let $g:Y\to Z$ be a projective birational morphism with $Y$ terminal, and retain the actual polarization

$$
M_Y=g^*P.
$$

If $K_Y+kM_Y$ is nef over $Z$ for any positive integer $k$, then

$$
\boxed{Y\simeq W\quad\text{over }Z.}
\tag{5}
$$

In particular a different E3/E4/E5 target over the unchanged generated section ring cannot satisfy the nef target-adjoint requirement of the point repair. Global nefness would imply the relative nefness used here.

**Proof.** Since $M_Y$ is pulled back from $Z$, the hypothesis says that $K_Y$ is $g$-nef. Choose a positive integer $r$ for which $rK_Y$ is Cartier. For a sufficiently large positive constant $a$,

$$
a(rK_Y)-K_Y=(ar-1)K_Y
$$

is $g$-nef and $g$-big. Relative bigness is automatic for a divisor under a birational morphism: its restriction to the generic zero-dimensional fibre is big. The terminal pair is klt, so there are no additional log-centre conditions. [Fujino's relative base-point-free theorem, Theorem 1.3](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1), makes a multiple of $K_Y$ generated over $Z$.

On a common smooth resolution $U$ of $Y$ and $W$, canonical singularities give, for sufficiently divisible $n$,

$$
q_*\mathcal O_U(nK_U)=\mathcal O_Y(nK_Y),
\qquad
p_*\mathcal O_U(nK_U)=\mathcal O_W(nK_W).
\tag{6}
$$

Using the same rational volume form identifies these sheaves inside the common function field. Composing with the maps to $Z$ proves equality of the relative pluricanonical algebras after taking a common Veronese. Since $K_W$ is $f$-ample,

$$
\operatorname{Proj}_Z\!
\bigoplus_{n\ge0}f_*\mathcal O_W(nK_W)=W.
\tag{7}
$$

The semiample canonical morphism of $Y$ therefore gives a projective birational morphism $h:Y\to W$ over $Z$, and $K_Y$ is numerically the pullback of $K_W$ over $W$.

If $h$ had an exceptional divisor, the discrepancy formula over the smooth target would give

$$
K_Y-h^*K_W=E_h,
$$

where every exceptional coefficient is positive. The divisor $E_h$ is exceptional and numerically trivial over $W$. Negativity forces $E_h=0$, a contradiction. Hence $h$ is small. A projective small birational morphism to the smooth factorial variety $W$ is an isomorphism. This proves (5). $\square$

The theorem permits divisorial changes of the intermediate source. It is stronger than the earlier obstruction to a small smooth modification with a nef canonical difference: it identifies every terminal nef positive-adjoint endpoint over the fixed generated ring.

The ring condition is concrete. If a proposed model carries a generated integral divisor with the same full graded section ring as the actual $M$, identified in the same function field, its Stein morphism is to $Z$ and that divisor is the pullback of $P$. Such a proposal is covered by (5). A construction that changes this section ring or the polarization is a different operation and must supply its own comparison.

## A finite fibre cannot appear over the defective point

**Theorem.** Let $z\in Z$ be a nontrivial conductor-fibre point. For any projective birational $g:Y\to Z$ that is rationally Gorenstein at a point $y\in g^{-1}(z)$, $g$ is not quasi-finite at $y$.

If $g$ were quasi-finite at $y$, the proper birational map to the normal target would be an isomorphism over a neighbourhood of $z$. This is [Stacks Project, Lemma 33.17.3, part (4)](https://stacks.math.columbia.edu/tag/0BFP). It would make $K_Z$ rational Cartier near $z$, contradicting (4).

Consequently, for every terminal model over $Z$, every point above $z$ lies on a positive-dimensional fibre. Choose an integral curve $C_y$ in that fibre through $y$. Since $M_Y=g^*P$,

$$
M_Y|_{C_y}\simeq\mathcal O_{C_y}.
$$

A section of $I_y(kM_Y)$ restricts to a constant section on this proper integral curve and vanishes at $y$. It vanishes on the whole curve. Therefore

$$
\boxed{
I_y(kM_Y)\text{ is not globally generated for any }k\ge1.
}
\tag{8}
$$

Thus both the finite-fibre condition and the unscaled point-ideal condition fail on the actual unchanged conductor ring. Replacing $M_Y$ by a larger multiple does not repair them.

## The charge-one Francia cycle

The following calculation makes the obstruction explicit whenever the actual charge-one operation is available.

Let $C\subset W$ be a smooth $M$-null curve with

$$
K_WC=1,\qquad
N_{C/W}=\mathcal O_{\mathbf P^1}(-1)\oplus
\mathcal O_{\mathbf P^1}(-2).
\tag{9}
$$

This is one of the normal types supplied by the established reduced-base-ideal conductor repair. Its actual projective flop is available after all prescribed disjoint base centres in that repair have been blown up. Other required centres must be retained. The one-centre formulas below describe the case of one charge-one centre; they also describe the local operation within the full disjoint repair. A normal-bundle calculation alone is not used to assert global projectivity.

Blow up $C$, with $b:T\to W$ and exceptional $F\simeq\mathbb F_1$. Put

$$
M_T=b^*M,\qquad R_T=b^*R,\qquad K_T=R_T+F.
$$

Here $C$ is not contained in $R$, so $b^*R$ has no $F$ component. If $\sigma$ is the negative section of $F$, then

$$
M_T\sigma=K_T\sigma=0,\qquad
F\sigma=-1,\qquad R_T\sigma=1,
\qquad
N_{\sigma/T}=\mathcal O(-1)^{\oplus2}.
\tag{10}
$$

Perform the ordinary projective flop. On $T^+$ let $\ell$ be the new curve, $E$ the transformed plane, $R^+$ the transform of $R_T$, and $\widetilde M$ the transformed polarization. The standard Francia geometry gives

$$
E\simeq\mathbf P^2,\quad N_{E/T^+}=\mathcal O(-2),
\quad K_{T^+}=R^++E,
$$

$$
\boxed{
\widetilde M\ell=K_{T^+}\ell=0,\qquad
E\ell=1,\qquad R^+\ell=-1.
}
\tag{11}
$$

The plane operation is described in [Clemens–Kollár–Mori, *Higher dimensional complex geometry*, pp. 33–34](https://www.numdam.org/issue/AST_1988__166__1_0.pdf#page=36). The intersection rule follows on the common blowup from $B^+\ell=-B\sigma$.

The polarization stays generated with cube $V-6$, because its degree on the flopping curve is zero. Contract $E$ by $h:T^+\to Y$. Then

$$
K_{T^+}=h^*K_Y+\tfrac12E,
\qquad
\widetilde M=h^*M_Y
$$

with $M_Y$ generated Cartier. The external curve $C'=h(\ell)$ passes through the index-two point and satisfies

$$
\boxed{M_YC'=0,\qquad K_YC'=-\tfrac12.}
\tag{12}
$$

It simultaneously defeats every positive-adjoint test $K_Y+kM_Y$ and every point ideal $I_p(kM_Y)$. The local negative Francia flip returns the original smooth neighbourhood of $C$ and its transported polarization. Additional disjoint repairs, if present, remain outside this local cycle.

## The cube and the complete volume are different

For the unscaled proposed point repair define

$$
P_{\rm try}=\widetilde M-E,\qquad
L_{\rm try}=K_{T^+}+P_{\rm try}=\widetilde M+R^+.
\tag{13}
$$

The second divisor is the strict transform of $b^*\pi^*H$. Pullback and the ordinary flop preserve all section spaces, so

$$
\boxed{
R(T^+,L_{\rm try})=R(X,H),\qquad
\operatorname{vol}(L_{\rm try})=V.
}
\tag{14}
$$

Its numerical cube nevertheless equals $V-1$. On the common blowup of an ordinary flop, with exceptional quadric $Q$ and $d=B\sigma$,

$$
v^*B^+=u^*B+dQ,\qquad
(u^*B)^2Q=0,\quad u^*B\,Q^2=-d,\quad Q^3=2.
$$

Expansion gives $(B^+)^3=B^3-d^3$. Here $d=1$, so

$$
\boxed{
L_{\rm try}^3=V-1,\quad
P_{\rm try}^3=V-10,\quad
L_{\rm try}\ell=P_{\rm try}\ell=-1.
}
\tag{15}
$$

The apparent cube decrease is exactly a nonnef flop correction. It is not a decrease of complete volume and produces no admissible pair.

The comparison with the minimum must also remain explicit. The source volume $V$ is the retained minimum on Calabi–Yau models. The generated conductor class has cube $V-6$. Only when the actual base-ideal repair supplies an admissible pair with that class does one obtain

$$
\mu_{\rm adj}(X)\le V-6.
\tag{16}
$$

Equality is not known. The failed point repair has volume $V$, so it improves neither the source minimum nor (16).

## What the index-two Cartier correction really does

On the one-point E5 target the natural Cartier correction is

$$
B=M_Y-2K_Y.
\tag{17}
$$

It has $BC'=1$, so it corrects the specific zero-degree curve locally. But its pullback and the point subtraction give exactly

$$
h^*B=\widetilde M-2K_{T^+}+E,
$$

$$
\boxed{
P_B=h^*B-E=\widetilde M-2K_{T^+},
\qquad
L_B=K_{T^+}+P_B=\widetilde M-K_{T^+}.
}
\tag{18}
$$

The operation is therefore a second canonical subtraction. In the one-charge-one-centre case its exact cubes are

$$
L_B^3=V-24,\qquad P_B^3=V-54.
\tag{19}
$$

For the calculation, before the flop the class $M_T-jK_T$ is

$$
b^*(\pi^*H-(j+1)R)-jF.
$$

Its downstairs cube is $V-6(j+1)^2$, its degree on $C$ is $-j$, and $\deg N_{C/W}=-3$. The curve-blowup correction is $-3j^2(-j)+j^3(-3)=0$. The flop changes no cube of a combination of $M_T$ and $K_T$, since both are $\sigma$-trivial. This proves (19).

The known admissible conductor repair makes $L_B$ nef-big. It does not make $P_B$ nef. Positive cube at $V\ge730$ is insufficient to fill that gap, and no global generation statement for (17) has been produced. Every displayed class still has source trace $H$; the divisors being changed are exceptional over $X$. Even an eventual admissible class of cube $V-24$ would have to be compared with the actual $\mu_{\rm adj}$, not assumed to contradict it.

## Connection with the actual adjoint wall

The companion [adjoint continuation](adjoint-continuation-production.md) and [null-incidence calculation](adjoint-null-incidence.md) close the analogous point-repair attempt for the retained low-degree pencil. Under their explicit large-cube hypotheses, smooth continuation preserves the integral moving class and its two-section pencil. At the first E3/E4/E5 endpoint, the pushed pencil forces an external $M$-null base curve $C$ meeting the exceptional divisor $E$. Hence

$$
(kM-tE)C<0\qquad(k>0,\ t>0).
\tag{20}
$$

This is an actual failure for every scaling of the retained class. It does not assert that the valid isolated point-repair theorem has a defect; the actual wall never supplies its finite-fibre input.

## Remaining operation

For the actual conductor ring, terminal positive-adjoint endpoint production returns $W$, and terminal finite-fibre production over a defective point is impossible. The concrete Francia construction explains how the retained null curve and the unchanged complete volume enforce those conclusions.

A direct divisorial resolution of the anti-canonical base ideal remains a different operation. It may keep the pullback of $M$ while changing $K_T$ so that $M-K_T$ becomes nef; it is not a terminal $K$-nef endpoint over $Z$. Producing that actual global ideal, or a different integral class with a verified comparison to $\mu_{\rm adj}$, is still required. The current bridge does not establish a smaller admissible minimum or an unrestricted Hodge bound.
