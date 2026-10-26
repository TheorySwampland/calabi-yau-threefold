# Contained contact on the ordinary normal cone

Date: 2026-10-25. Status: a compensation theorem for all reduced divisors homogeneous in the normal directions of an ordinary flop, with arbitrary reduced curve on the exceptional quadric; a reversal argument covers every one-sided support case. An actual SNC divisor has zero cost despite residue contact on both sides. Higher normal-order perturbations remain unresolved. These deductions await independent mathematical review; no unrestricted canonical-selector or deformation-finiteness theorem is claimed.

## Result

Consider an ordinary Atiyah flop, and use the notation
\[
a=\operatorname{mult}_C E,
\qquad b=\operatorname{mult}_{C^+}E^+,
\qquad k=EC=b-a,
\qquad PC=-\delta<0.
\tag{CC1}
\]
Write
\[
Z_E=z_-[C]+Z_{\mathrm{rem}},
\qquad
Z_{E^+}=z_+[C^+]+Z_{\mathrm{rem}}^{\mathrm{str}},
\qquad
m=Q\widetilde Z_{\mathrm{rem}}.
\]
The ordinary transport identity is
\[
\Theta_EP-\Theta_{E^+}P^+
=\delta\kappa,
\qquad
\kappa=2-\frac23(b-a)^2+z_-+z_+-m.
\tag{CC2}
\]
The central terms and noncentral contact are both retained.

If \(\min\{a,b\}=0\), then \(\kappa\ge0\) without any restriction on the old residue contact. This follows from the [normal-translation theorem](general-normal-translation-compensation.md), using the reverse flop when \(b=0\).

For \(a,b\ge1\), suppose \(E\) is homogeneous in the normal directions. Equivalently, on the common blow-up its strict transform is the inverse image of an arbitrary reduced divisor
\[
D\subset Q\simeq\mathbb P^1\times\mathbb P^1,
\qquad D\in|\mathcal O_Q(b,a)|,
\tag{CC3}
\]
under the line-bundle projection near the zero section of \(\mathcal O_Q(-1,-1)\). No restriction is imposed on the singularities or irreducible components of \(D\).

Let \(A=\operatorname{Der}_Q(-\log D)\). Write its generic ruling splittings as
\[
A|_{F_v}\simeq\mathcal O(-p)\oplus\mathcal O(-q),
\qquad
A|_{F_h}\simeq\mathcal O(-r)\oplus\mathcal O(-s),
\tag{CC4}
\]
with \(p\le q\), \(r\le s\). Then
\[
\boxed{
\kappa\ge\frac{(a-b)^2}{12}
+\frac{\bigl((q-p)-(s-r)\bigr)^2}{4}\ge0.
}
\tag{CC5}
\]
This is a theorem for an arbitrary reduced curve on the quadric, rather than a list of divisor singularity types. It includes centers contained in \(E\) that meet noncentral residue components.

## Reversing a one-sided center

If \(a=0\), the normal-translation theorem applies directly. If \(b=0\), apply that theorem to the reverse flop and the divisor class \(-P^+\). Its degree on the reverse center is \(-\delta<0\), and its transform is \(-P\). Therefore
\[
\Theta_{E^+}(-P^+)\ge\Theta_E(-P),
\]
which is the desired inequality. No nefness condition on the auxiliary class is used in that local theorem.

Thus the still-unrestricted ordinary problem is confined to centers contained in the support on both sides. Formula (CC2) follows from the same common-blow-up calculation as the [transverse debt identity](general-transverse-residue-transport.md#the-old-residue-debt): the old central cycle pairs to \(-\delta z_-\), the new one to \(\delta z_+\), and the strict noncentral cycle loses \(\delta m\).

## An actual divisor on the flop neighborhood

On the standard neighborhood \(\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-1)^{\oplus2})\), a section homogeneous of normal degree \(a\) can be written
\[
f(t,x,y)=\sum_{i=0}^a c_i(t)x^iy^{a-i},
\qquad \deg c_i\le b.
\tag{CC6}
\]
The coefficient vector is understood homogeneously in the old base coordinate, so it defines (CC3). This is a section of \(\mathcal O(b-a)\). Indeed, with \(r_0=1/t\), \(x_\infty=tx\), \(y_\infty=ty\), its other local equation is
\[
t^{-(b-a)}f(t,x_\infty/t,y_\infty/t)
=\sum_i t^{-b}c_i(t)x_\infty^iy_\infty^{a-i},
\tag{CC7}
\]
which is holomorphic at infinity. Reducedness of \(D\) makes this an actual reduced divisor. Its multiplicities on the two sides are exactly \(a\) and \(b\), and its strict transform is the cone over \(D\).

Every singular point of \(D\) gives one noncentral residue curve, the radial line over that point. Away from the zero section the divisor is the product of the plane-curve germ of \(D\) with that radial line. Its residue coefficient is therefore the plane Tjurina length. The radial line meets \(Q\) once, so
\[
m=\tau(D):=\sum_{w\in\operatorname{Sing}D}\tau_w(D).
\tag{CC8}
\]
This calculation uses the full ambient Jacobian; the radial derivative is zero in these product coordinates.

## Central residue and a rank-two bundle

The logarithmic tangent sheaf \(A\) is locally free of rank two. To see this without a smoothness assumption on \(D\), use the kernel of the differential map \(T_Q\to\mathcal O_D(D)\). Its image is torsion-free on the reduced curve \(D\), hence has depth one at a singular point. The kernel has depth two on the smooth surface and is therefore locally free.

Its determinant gives
\[
p+q=a-2,\qquad r+s=b-2.
\tag{CC9}
\]
The exact differential sequence, including its Tjurina cokernel, gives
\[
c_2(A)=4-2a-2b+2ab-\tau(D).
\tag{CC10}
\]
For example, this follows by taking Chern characters in
\[
0\longrightarrow A\longrightarrow T_Q
\longrightarrow\mathcal O_D(D)
\longrightarrow\mathcal T_D^1\longrightarrow0.
\]

At a generic old base point the equation (CC6) is a homogeneous binary form of degree \(a\). The absolute Jacobian ideal is generated by
\[
f_x,\quad f_y,\quad f_t;
\]
the equation \(f\) itself lies in the ideal by Euler's identity. The degrees of these generators in the normal variables are \(a-1,a-1,a\).

The kernel of
\[
\mathcal O(1)^{\oplus2}\oplus\mathcal O
\xrightarrow{(f_x,f_y,f_t)}\mathcal O(a)
\]
on the generic normal-direction \(\mathbb P^1\) is \(A|_{F_v}\). Indeed, quotienting the first two summands by the Euler vector gives the tangent bundle of that \(\mathbb P^1\); the Euler vector maps isomorphically onto the multiples of \(f\). Thus (CC4) supplies the two graded syzygy degrees \(a+p,a+q\). The finite-colength Hilbert series gives
\[
z_-=\frac{(a+p)^2+(a+q)^2-2(a-1)^2-a^2}{2}
=(a-1)^2-pq.
\tag{CC11}
\]
The same argument on the other ruling gives
\[
z_+=(b-1)^2-rs.
\tag{CC12}
\]
These formulas also hold for \(a=1\) or \(b=1\): the corresponding splitting is \((p,q)=(-1,0)\) or \((r,s)=(-1,0)\), and the residue length is zero. The curve-direction derivative has been retained throughout.

Substituting (CC8), (CC10)–(CC12) into (CC2) gives the useful exact expression
\[
\kappa=c_2(A)+\frac{(a-b)^2}{3}-pq-rs.
\tag{CC13}
\]

## A ruling bound for the second Chern class

For any rank-two bundle with the generic splittings (CC4),
\[
\boxed{c_2(A)\ge ps+qr.}
\tag{CC14}
\]
Here is an elementary proof. Choose a maximal-degree line in the generic vertical splitting and extend it by saturation. It gives a line subbundle away from finitely many points of the form \(\mathcal O_Q(-d,-p)\), with exact sequence
\[
0\longrightarrow\mathcal O_Q(-d,-p)
\longrightarrow A
\longrightarrow\mathcal I_Z\otimes
\mathcal O_Q(-(r+s-d),-q)\longrightarrow0,
\tag{CC15}
\]
where \(Z\) is zero-dimensional. When the vertical splitting is balanced, choose any one of its generic line summands. Saturation preserves its generic ruling degree. Restriction to a generic horizontal fiber gives \(d\ge r\). Hence
\[
c_2(A)=p(r+s)+(q-p)d+\operatorname{length}Z
\ge p(r+s)+(q-p)r=ps+qr.
\]

Set \(u=q-p\), \(v=s-r\). Then (CC9) and (CC14) give
\[
c_2(A)\ge\frac{(a-2)(b-2)-uv}{2}.
\]
Using this in (CC13), together with
\[
pq=\frac{(a-2)^2-u^2}{4},
\qquad rs=\frac{(b-2)^2-v^2}{4},
\]
proves (CC5). No positivity theorem for the singular curve \(D\) is being assumed.

## A zero-cost SNC contact

Take \(D\) to be two distinct fibers of each ruling. The actual local divisor is
\[
E=\{xy(t-t_1)(t-t_2)=0\},
\qquad t_1\ne t_2.
\tag{CC16}
\]
Equation (CC7) verifies its extension over the old zero section. The divisor is reduced and SNC: at each \(t=t_i\), its three local branches have equations \(x,y,t-t_i\). The data are
\[
a=b=2,\quad k=0,\quad z_-=z_+=1,
\quad m=4,
\quad\kappa=2+1+1-4=0.
\tag{CC17}
\]
Thus contained centers with noncentral contact cannot be given a blanket strictly positive local cost, even for SNC support on both sides. This is a local divisor example on the actual ordinary flop; no compact Calabi–Yau realization with a prescribed negative part is claimed.

More generally, \(a\) distinct horizontal fibers and \(b\) distinct vertical fibers give
\[
\kappa=
\frac{(a-2)^2+(a-2)(b-2)+(b-2)^2}{3}\ge0.
\]
The case \(a=b=2\) illustrates equality in the general bundle mechanism, rather than supplying its proof.

## Exact equality on the homogeneous cone

The bundle argument also characterizes equality in this class:

\[
\boxed{
\kappa=0
\iff
 a=b\text{ and }
 A\simeq\mathcal O_Q(-p,-p)\oplus\mathcal O_Q(-q,-q),
\quad 0\le p\le q,\quad p+q=a-2.
}
\tag{CC18}
\]

Indeed, equality in (CC5) forces \(a=b\) and \(q-p=s-r\). With (CC9), this gives \(p=r\), \(q=s\). Equality must also hold in (CC14). If \(q>p\), (CC15) then has \(d=p\) and \(Z=\varnothing\). If \(q=p\), equality gives \(Z=\varnothing\). Twist by \(\mathcal O(p,p)\): both generic ruling splittings are trivial and \(c_2=0\). Sequence (CC15) becomes an extension of \(\mathcal O(d-p,0)\) by \(\mathcal O(p-d,0)\). Its extension group is pulled back from the first factor, so the bundle itself is pulled back from that factor. Its generic horizontal restriction is trivial; hence the bundle is trivial. In the unbalanced case the extension splits because
\[
\operatorname{Ext}^1\bigl(\mathcal O(-q,-q),\mathcal O(-p,-p)\bigr)
=H^1\bigl(Q,\mathcal O(q-p,q-p)\bigr)=0.
\]
The inclusion \(A\subset T_Q\) excludes a negative \(p\): a diagonal line bundle \(\mathcal O(-p,-p)\) with \(p<0\) has no nonzero map to either \(\mathcal O(2,0)\) or \(\mathcal O(0,2)\). The converse follows immediately from (CC13).

Equality occurs with arbitrarily large central multiplicity. Let \(T_0\) be the four coordinate fibers on \(Q\), and let \(B_k\) be the union of \(k\) distinct curves \(x=c_i y\), with distinct nonzero \(c_i\), in torus coordinates. Their closures have bidegree \((1,1)\). Then
\[
D_k=T_0+B_k\in|\mathcal O_Q(k+2,k+2)|
\]
is reduced. The toric logarithmic tangent bundle is \(\operatorname{Der}_Q(-\log T_0)=\mathcal O_Q^{\oplus2}\), with generators \(x\partial_x,y\partial_y\). A logarithmic vector field is tangent to every component of \(B_k\) exactly when the difference of its two coefficients vanishes on \(B_k\). Consequently
\[
\operatorname{Der}_Q(-\log D_k)
\simeq\mathcal O_Q\oplus\mathcal O_Q(-k,-k).
\tag{CC19}
\]
Formula (CC18) gives zero cost for every \(k\ge0\). The exact values are
\[
a=b=k+2,\qquad z_-=z_+=(k+1)^2,
\qquad m=2(k+1)^2+2,
\qquad\kappa=0.
\tag{CC20}
\]
These are actual homogeneous divisors on the ordinary flop neighborhood. Only \(k=0\) is the SNC grid above; no compact realization with the required global fixed weights is asserted. Thus increasing generic multiplicity does not restore strictness when arbitrary noncentral debt is allowed.

## Remaining implication

The theorem pays arbitrary noncentral residue contact for homogeneous normal-cone divisors, while reversal removes every one-sided support case. The subsequent [reflexive surface-charge theorem](general-reflexive-flop-discriminant.md) now proves nonnegativity for every reduced divisor across an ordinary flop, including both positive multiplicities, arbitrary higher normal terms, and a nonreduced divisor on the exceptional quadric.

Degenerating such an arbitrary divisor to its normal cone cannot supply a general comparison in either direction. The [first-jet note](general-first-jet-residue-control.md) gives actual divisors with an unbounded decrease in cost from a smooth normal cone, and other divisors with an increase caused by arbitrarily late contact removal. The surface-charge proof controls the actual sheaf directly. The [plane-germ calculation](general-plane-germ-compensation.md) also gives exact zero-cost examples with nonreduced normal cones and higher normal terms.

The zero-cost examples remain valid local configurations. Their global role is refined by the [exact contained-history obstruction](general-toroidal-zero-history.md) and the [choice of logarithmic invariant](general-initial-log-defect-selection.md): strictness is needed for steps escaping the fixed support, rather than for every contained step.
