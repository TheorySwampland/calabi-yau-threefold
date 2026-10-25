# A simple free zero at a vertical conductor point

Date: 2026-10-25. Status: new local analytic deduction, pending separate mathematical review. At the stated rank-one conic degeneration with a squarefree transverse cubic, a simple zero of the free deformation coefficient smooths the target. The conclusion holds for every integration of that tangent direction. It supplies a local continuation mechanism after a vertical double curve appears; the required global tangent remains a separate input.

## Local theorem

Let $(Z,p)$ be a complex hypersurface germ with smooth reduced singular curve

$$
C=\{x=y=z=0\}
\tag{1}
$$

and curve parameter $t$. Suppose analytic coordinates give an equation

$$
F(x,y,z,t)=x^2+t^2Q_2(y,z,t)+G(y,z,t),
\qquad G\in(y,z)^3,
\tag{2}
$$

where $Q_2$ is homogeneous of degree two in $y,z$, with holomorphic coefficients in $t$. Assume the degree-three part of $G(y,z,0)$ is a squarefree binary cubic:

$$
G(y,z,0)=g_3(y,z)+O((y,z)^4),
\qquad g_3=\ell_1\ell_2\ell_3,
\tag{3}
$$

with the three linear factors pairwise nonproportional. In particular a transverse surface slice has a $D_4$ singularity. For the smoothing conclusion, no nondegeneracy assumption on $Q_2(y,z,0)$ is needed.

Consider any actual analytic one-parameter deformation with local equation

$$
\Phi(x,y,z,t,\epsilon)
=F(x,y,z,t)+\epsilon h(x,y,z,t)
+\epsilon^2A(x,y,z,t,\epsilon)=0.
\tag{4}
$$

Assume its free coefficient has a simple zero at $p$:

$$
h(0,0,0,t)=a t+O(t^2),\qquad a\ne0.
\tag{5}
$$

Then every sufficiently small nonzero fibre of (4) is smooth on a neighbourhood of $p$. This is independent of the higher-order function $A$ and of the components of $h$ vanishing on $C$.

The condition in (5) is intrinsic to the free quotient of the hypersurface deformation sheaf when the generic transverse singularity is $A_1$. The quotient records $h|_C$, as proved in [the unit-section lemma](unit-free-section-smoothing.md#the-free-quotient-is-the-coefficient-on-the-curve). Changing its local frame preserves simple vanishing.

## The total-space singularity is isolated

Rescale the deformation parameter so that $a=1$, and write the linear part of $h$ as

$$
h_1=t+b x+c y+d z.
\tag{6}
$$

The quadratic part of the total equation is

$$
\Phi_2=x^2+\epsilon(t+b x+c y+d z)+a_0\epsilon^2,
\qquad a_0=A(0).
\tag{7}
$$

Set $u=t+c y+d z$. The restriction of (7) to the three variables $x,u,\epsilon$ is nondegenerate: its symmetric matrix has determinant $-1/4$, independently of $b$ and $a_0$. Its critical section over the remaining variables $y,z$ has

$$
x=\epsilon=u=0,
\qquad t=-c y-d z
\tag{8}
$$

to first order.

The implicit function theorem gives a unique analytic critical section for the three variables $x,u,\epsilon$ over $y,z$. These three critical-section functions have no linear terms. Let $H(y,z)$ be the restriction of $\Phi$ to this section. The chain rule identifies critical points of $\Phi$ with critical points of $H$. Equivalently, the holomorphic Morse lemma with parameters gives analytic coordinates in which

$$
\Phi=U_1^2+U_2^2+U_3^2+H(y,z).
\tag{9}
$$

This is the analytic splitting lemma; see [Greuel–Lossen–Shustin, Theorem 2.47](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/greuel.pdf#page=160). The implicit-function and chain-rule formulation alone suffices below. The next jet calculation is needed because the original central hypersurface has a one-dimensional singular locus.

The degree-three term of the residual function is exactly

$$
H_3(y,z)=g_3(y,z).
\tag{10}
$$

Indeed, the cubic residual is obtained by restricting the cubic part of $\Phi$ to the critical section of its quadratic part. Every cubic term arising from $\epsilon h$ or $\epsilon^2A$ contains $\epsilon$, so vanishes on (8). Equation (2) has no term $tq_2(y,z)$: its binary quadratic part is divisible by $t^2$. Its cubic term remaining after $x=0$ is therefore precisely $g_3(y,z)$, independent of $t$. Substituting (8) proves (10). Corrections to the critical section start in degree two and alter the residual only in degree four or higher.

Since $g_3$ is squarefree, its two partial derivatives have no common nonzero zero. Otherwise Euler's identity would put that point on $g_3=0$ with a multiple projective root. Thus

$$
H(y,z)=g_3(y,z)+O((y,z)^4)
\tag{11}
$$

has an isolated critical point at the origin. One can see this directly by taking lowest orders along a hypothetical analytic curve of critical points: its leading nonzero direction would annihilate both derivatives of $g_3$. Consequently the total hypersurface (4) has an isolated singularity at its central point and is smooth elsewhere in a sufficiently small representative.

## An isolated central total-space singularity suffices

Let $\pi:\{\Phi=0\}\to\mathbf C_\epsilon$ be the parameter map. Its nonzero fibres lie in the smooth locus of the total space. The critical locus of $\pi$ there is described, together with the possible singular point of the total space, by the analytic equations

$$
\Phi=\Phi_x=\Phi_y=\Phi_z=\Phi_t=0.
\tag{12}
$$

Take its reduced analytic germ at the origin. Each irreducible component has a dense smooth open part in the smooth locus of the total space, unless it is the single central point. On that open part, $d\pi=0$, so $\epsilon$ is constant on the component. Its closure contains the origin; that constant is therefore zero. After shrinking the germ, all critical points and the sole total-space singular point lie over $\epsilon=0$.

Hence every sufficiently small nonzero fibre is smooth. This proves the local theorem for all integrations in (4). The argument is the isolated-total-space extension of the critical-value reasoning in [the unit-section lemma](unit-free-section-smoothing.md#a-unit-perturbation-has-only-the-central-critical-value).

## Recognition on an actual conic blowup

The hypotheses above can be read from an actual reduced-centre blowup, even when that blowup is a singular partial model. Assume $Q_2(y,z,0)$ is nondegenerate and consider the blowup of $(x,y,z)$ in (2). Its exceptional conic has, over $t=0$, the doubled line $x^2=0$. The exceptional conic surface is nonnormal along that line because the binary quadratic term starts at order $t^2$.

In the chart $x=yv_1$, $z=yv_2$, the strict-transform equation is

$$
v_1^2+t^2Q_2(1,v_2,t)
+y\,g_3(1,v_2)+\text{higher terms}=0.
\tag{13}
$$

Along the doubled exceptional line $y=t=v_1=0$, the singular points of the threefold blowup occur exactly at the zeros of $g_3(1,v_2)$, with the corresponding statement in the other chart. A zero is an ordinary node exactly when it is simple and $Q_2(1,v_2,0)\ne0$. For a simple root $v_2=r$, the quadratic part contains

$$
v_1^2+Q_2(1,r,0)t^2
+g_3'(1,r)y(v_2-r),
\tag{14}
$$

possibly with additional $y^2$ and $yt$ terms, which do not change nondegeneracy when both displayed coefficients are nonzero. A multiple root leaves the $v_2$ direction in the Hessian kernel. If $Q_2(1,r,0)=0$, the $t,v_2$ directions pair with at most the single $y$ direction, so the Hessian is again degenerate.

Thus an actual partial blowup whose singularities along the doubled line are all ordinary nodes has three distinct such nodes; it supplies the squarefree cubic in (3). Their positions avoid the two zeros of $Q_2(y,z,0)$, which are the pinch-point branch positions on the exceptional conic surface. This is a criterion on the actual blowup equation. It does not assert that every exceptional divisor produced by an internal flop already admits this partial-model presentation.

## Conditional global continuation

Let $Z$ be a proper hypersurface threefold whose reduced singular locus is a smooth curve $C$, generically of transverse type $A_1$. Let $D$ be a finite reduced subset of dissident points satisfying (2)–(3). Suppose an actual global deformation tangent has free image $s$ such that

* $s$ has a simple zero at each point of $D$;
* $s$ is nonzero at every remaining dissident point;
* every other zero of $s$ is simple.

Every actual integration of that tangent smooths a neighbourhood of $C$: use the theorem above at $D$, the unit-section lemma at the other dissident points, and its ordinary-$A_1$ simple-zero argument elsewhere. Compactness gives one common punctured parameter disk. If the central target is smooth away from $C$, properness then gives a full smoothing.

In particular, suppose $C\simeq\mathbf P^1$, the free quotient is $\mathscr L\simeq\mathcal O_C(4-d)$, and the global tangent image contains

$$
H^0(C,\mathscr L(-D))\subset H^0(C,\mathscr L).
\tag{15}
$$

If

$$
d\le4-|D|,
\tag{16}
$$

then $\mathscr L(-D)$ is generated by its sections. A general section is nonzero in its own frame at all marked points and has only simple zeros away from them. Viewed in $\mathscr L$, it has exactly simple zeros at $D$ and can be chosen nonzero at the other dissident points. Thus (15), an integration of its tangent, and the stated local hypotheses give an actual full smoothing. For one vertical conductor point, the numerical threshold in this conditional statement is $d\le3$.

No surjectivity onto (15) is proved here. In particular, the new local theorem does not by itself extend the global lifting argument of [the normal-conic theorem](normal-conic-free-smoothing.md) to a nonnormal exceptional surface. Its torsion differentials and any extra small exceptional curves still enter that global problem. No Hodge-cost formula or null-prime decrease is asserted in this note.

## Why the cubic hypothesis matters

The arbitrary-integration conclusion is false for a general dissident point. For example, the germ

$$
F=x^2+y^2+z^4+tz^2
\tag{17}
$$

has reduced singular locus $\{x=y=z=0\}$ and generic transverse type $A_1$. Its free tangent $h=t$ has a simple zero at the origin. Nevertheless the integration

$$
F+\epsilon t-\epsilon^2=0
\tag{18}
$$

has two singular points on every sufficiently small nonzero fibre, given by $x=y=0$, $z^2=-\epsilon$, $t=2\epsilon$. Its transverse slice is $A_3$, and the residual quartic can be cancelled by the second-order deformation term. In (2)–(3), the squarefree residual cubic survives every such correction, which is the precise additional mechanism used above.
