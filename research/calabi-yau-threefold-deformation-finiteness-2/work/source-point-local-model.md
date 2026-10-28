# Point objects do not determine a marked nodal order

Date: 2026-10-28. Status: exact categorical models and explicit local geometry, awaiting independent review. This note tests what follows from the full unmarked point-object algebra. It does not construct a counterexample to the retained common-point nodal ideal-kernel sector.

## Result

There are genuine geometric equivalences carrying entire orthogonal families of point objects, with their full derived endomorphism algebras and Calabi–Yau traces, alongside marked nodal families of arbitrarily high discriminant order.

* On a **fixed smooth projective strict Calabi–Yau threefold**, the diagonal ideal kernel gives an autoequivalence carrying points to their rank-one ideal sheaves. These objects and their full categorical structure remain literally unchanged while a separate formal nodal marking has order \(n\), for arbitrary \(n\).
* The explicit pagoda small resolution admits a **nontrivial flop equivalence** carrying actual skyscrapers to orthogonal transported point objects. A marked curve family on the smooth resolution has local equation \(x\lambda=-t^n\). The same integer also occurs in the actual embedded deformation obstruction of its exceptional curve.

The first model has an ideal kernel but zero-dimensional incidence fibers. The second has a structure-sheaf correspondence kernel and nonproper threefolds. In neither model is the marked nodal family the one-dimensional incidence of the equivalence kernel. Thus the models rule out recovering the marked order from the unmarked point algebra alone; they leave open a bound using the **specific marked ideal-kernel bimodule and its complete projective nodal family**.

## A fixed projective Calabi–Yau and an actual ideal equivalence

Fix any smooth projective threefold \(V\) with

\[
K_V\simeq\mathcal O_V,
\qquad H^1(\mathcal O_V)=H^2(\mathcal O_V)=0.
\tag{L1}
\]

The object \(\mathcal O_V\) is 3-spherical. By [Seidel–Thomas, Theorem 1.2][st], its spherical twist is an autoequivalence. Its kernel is the cone of the restriction map

\[
\mathcal O_{V\times V}\longrightarrow\mathcal O_\Delta,
\]

which is \(I_\Delta[1]\). Consequently

\[
\boxed{\Phi_{I_\Delta}=T_{\mathcal O_V}[-1]
\text{ is an autoequivalence},
\qquad \Phi_{I_\Delta}(\mathcal O_p)=I_p.}
\tag{L2}
\]

This is a genuine ideal-kernel equivalence, not an inference from an Ext-dimension count. Full faithfulness gives

\[
R\operatorname{Hom}(I_p,I_q)=0\quad(p\ne q),
\qquad
R\operatorname{Hom}(I_p,I_p)
\simeq R\operatorname{Hom}(\mathcal O_p,\mathcal O_p)
\tag{L3}
\]

as derived endomorphism algebras. The latter has the exterior point model \(\Lambda^*T_pV\), with its nonzero degree-three trace. The dg/Fourier–Mukai equivalence retains the full compositions and higher structure, rather than only the dimensions \((1,3,3,1)\).

Choose one point \(p\) and regular formal coordinates \((r,s,t)\) at it. For every \(n\ge2\), mark the local flat nodal family

\[
rs=t^n,
\qquad\text{over }\operatorname{Spec}\mathbf C[[t]].
\tag{L4}
\]

Equivalently, use an étale coordinate neighborhood and take the germ of that equation. The miniversal smoothing parameter of the node is pulled back to \(t^n\), so its order is exactly \(n\). The threefold \(V\), its polarization, the kernel \(I_\Delta\), the point \(I_p\), and its cyclic derived endomorphism structure are all the same for every \(n\). Only the extra marking (L4) changes.

The precise failure of the retained-sector hypothesis is visible: the fibers of \(\Delta\to V\) are points. The germ (L4) is not supplied by \(\Delta\), and it is not asserted to extend to a proper everywhere-nodal curve family over \(V\). Thus (L2) does not allow a high-order marking to be inserted into the retained incidence without further proof.

This already shows that even a genuine ideal kernel, proper Calabi–Yau geometry, point orthogonality, and a fixed bounded target do not bound **arbitrary added markings**. A proposed order bound must retain how the marking is produced by the kernel.

## An explicit nontrivial flop model

For \(n\ge1\), put

\[
B_n=\operatorname{Spec}
\frac{\mathbf C[x,y,z,t]}{(xy-z^2+t^{2n})}.
\tag{L5}
\]

Define \(Y_n\subset B_n\times\mathbf P^1_{[\alpha:\beta]}\) by

\[
x\alpha=(z-t^n)\beta,
\qquad (z+t^n)\alpha=y\beta.
\tag{L6}
\]

On the chart \(\beta=1\), with \(\lambda=\alpha\), the coordinates \((x,\lambda,t)\) are free and

\[
z=x\lambda+t^n,
\qquad y=x\lambda^2+2\lambda t^n.
\tag{L7}
\]

On \(\alpha=1\), with \(\mu=\beta\), the coordinates \((y,\mu,t)\) are free and

\[
z=y\mu-t^n,
\qquad x=y\mu^2-2\mu t^n.
\tag{L8}
\]

The transition is

\[
\mu=\lambda^{-1},
\qquad y=\lambda^2x+2\lambda t^n.
\tag{L9}
\]

Thus \(Y_n\) is a smooth quasi-projective threefold. Its map \(f_n:Y_n\to B_n\) is projective, is an isomorphism off the origin, and has exceptional curve \(E_n\simeq\mathbf P^1\). In these charts the exceptional ideals are \((x,t)\) and \((y,t)\). The volume forms satisfy

\[
dy\wedge d\mu\wedge dt=-dx\wedge d\lambda\wedge dt,
\tag{L10}
\]

so the canonical line is trivial. The small resolution is crepant: the hypersurface canonical form pulls back without any divisorial zero or pole, and the exceptional set has codimension two. In particular the isolated hypersurface singularity of \(B_n\) is canonical; it has multiplicity two.

Interchanging the factors \(z-t^n\) and \(z+t^n\) in (L6) gives the opposite small resolution \(Y_n^+\to B_n\). The two choices give the usual pagoda flop. Each exceptional fiber has dimension one, and both small resolutions are smooth and crepant.

Set

\[
W_n=Y_n\times_{B_n}Y_n^+,
\qquad p:W_n\to Y_n,
\qquad q:W_n\to Y_n^+.
\]

The flop-functor theorem applies with affine hypersurface base, Gorenstein threefolds, small exceptional locus, and fibers of dimension at most one. Specifically, [Bodzenta–Bondal, assumptions (a), Theorem 4.22 and Corollary 4.23][bb] give the equivalence

\[
\boxed{\Phi_n=Rq_*Lp^*:D^b(Y_n)\xrightarrow{\sim}D^b(Y_n^+),
\qquad\text{kernel }\mathcal O_{W_n}.}
\tag{L11}
\]

The cited theorem identifies the functor at the bimodule level. Hence the transported objects

\[
P_{a,n}=\Phi_n(\mathcal O_a),\qquad a\in Y_n,
\tag{L12}
\]

form an actual orthogonal point family, and their complete derived endomorphism algebras are those of smooth threefold points. For a point on \(E_n\), its image is supported on the proper exceptional fiber of \(Y_n^+\). Local duality supplies the three-dimensional Calabi–Yau trace, which can be transported through the equivalence. Arbitrary \(n\) is therefore compatible with genuine transported point objects and full orthogonality, not only a smooth three-dimensional critical chart.

## The marked nodal order on the smooth resolution

Consider the pullback of the Cartier equation \(z=0\), together with the function \(t\). Near the smooth point \(x=\lambda=t=0\) of \(Y_n\), equation (L7) gives

\[
\boxed{x\lambda=-t^n.}
\tag{L13}
\]

As a curve family over the \(t\)-line, it is flat, smooth away from \(t=0\), and has an ordinary node at \(t=0\). Its node discriminant has order \(n\). For \(n>2\) the quadratic parameter discriminant vanishes, although the source node quadratic form is nondegenerate.

The other chart gives \(y\mu=t^n\) at the other end of the exceptional curve. Globally over this affine base, the central marked curve consists of the exceptional projective line and two affine branches. It is not the proper one-dimensional kernel incidence required in the retained setting.

The integer also occurs in an actual deformation problem on the resolution. For \(n\ge2\), the linear part of (L9) along \(E_n\) gives

\[
N_{E_n/Y_n}\simeq\mathcal O_{\mathbf P^1}(-2)\oplus\mathcal O_{\mathbf P^1}.
\tag{L14}
\]

The trivial normal direction is represented by the global function \(t\). On the Artin base \(\mathbf C[\tau]/(\tau^n)\), setting \(t=\tau\) and \(x=y=0\) on the two charts gives an embedded deformation of \(E_n\). At order \(\tau^n\), extending it would require regular functions on the two projective-line charts satisfying

\[
y_n(\lambda^{-1})-\lambda^2x_n(\lambda)=2\lambda.
\tag{L15}
\]

The left side is a sum of Laurent powers at most zero and at least two; it cannot contain the power \(\lambda^1\). Thus the deformation does not lift to \(\mathbf C[\tau]/(\tau^{n+1})\). This gives an explicit obstruction appearing first at order \(n\). It concerns the marked exceptional curve, not the endomorphism algebra of a single point. No equality of those two deformation problems is being assumed.

## Why the correspondence ideal is not a substitute

In (L11) the kernel is \(\mathcal O_{W_n}\), not \(I_{W_n}\). Replacing it by the latter does not preserve the equivalence.

Indeed, take \(a\) outside the exceptional curve and let \(a^+\) be the corresponding point of \(Y_n^+\). The point transform by the correspondence ideal is well-defined and equals \(I_{a^+}\): near this source point the correspondence is a graph, so derived restriction has no extra Tor term. But multiplication gives an injection

\[
H^0(Y_n^+,\mathcal O_{Y_n^+})\hookrightarrow
\operatorname{End}(I_{a^+}).
\tag{L16}
\]

There are infinitely many linearly independent functions pulled back from the affine base \(B_n\). The ideal has rank one on an integral threefold, so their action is faithful. Thus \(\operatorname{End}(I_{a^+})\ne\mathbf C\), whereas \(\operatorname{End}(\mathcal O_a)=\mathbf C\). The correspondence ideal fails full faithfulness already on these ordinary points. In addition, its full support in the product is not proper over the factors, so it is not automatically a bounded-coherent Fourier–Mukai kernel on all objects.

The same elementary obstruction explains why an arbitrary affine ideal-sheaf family cannot serve as a local fully faithful replacement for the retained projective ideal family: a positive-rank ideal on an integral affine variety has all regular functions acting on it. Restricting a globally simple projective ideal object to an affine chart does not preserve its global simplicity. Local incidence calculations must therefore keep their global categorical claim separate.

## The marked datum that survives these examples

The full point algebra, its exterior Yoneda product, its nonzero triple trace, and all higher self operations describe the point as an object. They do not select a function such as \(z=x\lambda+t^n\), a base coordinate \(t\), or the original ideal-evaluation triangle.

In the flop model, the functions \(z\) and \(t\), the Cartier object cut out by \(z\), or the exceptional curve can be transported through the same equivalence. Their morphisms and mixed compositions remain available in the resulting marked category. The order has not disappeared from the geometry; it is absent only from the **unmarked one-object algebra**.

The fixed-projective model makes the same distinction without changing the target or the point object at all. A theorem for the retained source problem must therefore use the marked kernel realization, for example a probe object together with its evaluation or ideal map and the corresponding module or two-object \(A_\infty\) structure. The examples neither disprove a bound from that richer datum nor provide a retained-sector counterexample. Their precise obstruction is to deriving such a bound from diagonal point algebras and cyclic traces alone.

[st]: https://arxiv.org/pdf/math/0001043
[bb]: https://arxiv.org/pdf/1511.00665
