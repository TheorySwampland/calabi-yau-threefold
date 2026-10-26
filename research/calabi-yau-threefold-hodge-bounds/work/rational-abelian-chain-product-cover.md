# Product interface cover for a rational abelian chain

Date: 2026-10-27. Status: new actual-cover reduction, pending separate mathematical review. The two rational Albanese endpoints can be put over a product abelian interface with the two projection maps, by a finite étale cover extending over the given smoothing. The degree need not be bounded. This removes an isogeny ambiguity but does not bound the normal defect or the Hodge numbers.

## Result

Work with a projective algebraic semistable degeneration with smooth total space and strict projective Calabi–Yau threefold smooth fibers, under the smooth-component SNC log Calabi–Yau hypotheses of [the abelian-interface theorem](abelian-interface-albanese-constraint.md#result). Suppose both endpoints are the $k=1$ type of [the endpoint dichotomy](abelian-endpoint-fibre-dichotomy.md#result): their general Albanese fibers are rational surfaces and the boundary Albanese homomorphisms have connected kernels.

Identify all double surfaces along the path with an abelian surface $A$. Write

$$
\alpha_-:A\longrightarrow E_-,\qquad
\alpha_+:A\longrightarrow E_+,
\qquad
C_-:=\ker\alpha_-,\quad C_+:=\ker\alpha_+.
\tag{1}
$$

The kernels are connected elliptic curves. By the endpoint complementarity theorem their tangent spaces are complementary. Let

$$
A':=C_-\times C_+,
\qquad
\mu:A'\longrightarrow A,
\qquad (c_-,c_+)\longmapsto c_-+c_+.
\tag{2}
$$

Then $\mu$ is an isogeny. After an étale change of the base curve near the central point, there is a connected finite étale cover of the given smoothing whose central fiber is again a path and whose interfaces are $A'$. The two endpoint boundary Albanese maps become precisely

$$
\boxed{A'=C_-\times C_+\longrightarrow C_+,
\qquad
A'=C_-\times C_+\longrightarrow C_-.}
\tag{3}
$$

The smooth covering threefolds are still strict projective Calabi–Yau threefolds. Thus any Hodge bound proved for this product-interface case bounds the original rational-endpoint branch by injectivity of Hodge pullback along the finite étale cover.

## The common isogeny is pulled back from both endpoints

Let $T=C_-\cap C_+$ be the finite subgroup scheme of their intersection. The kernel of $\mu$ is

$$
\{(t,-t):t\in T\},
\qquad \deg\mu=|T|.
\tag{4}
$$

No bound on $|T|$ is assumed. The restrictions

$$
\psi_-:=\alpha_-|_{C_+}:C_+\longrightarrow E_-,
\qquad
\psi_+:=\alpha_+|_{C_-}:C_-\longrightarrow E_+
\tag{5}
$$

are étale isogenies of degree $|T|$. There are actual Cartesian identifications

$$
\boxed{A\times_{E_-}C_+\simeq C_-\times C_+,
\qquad
A\times_{E_+}C_-\simeq C_-\times C_+.}
\tag{6}
$$

For the first, send $(c_-,c_+)$ to $(c_-+c_+,c_+)$. Its inverse sends $(a,c_+)$ to $(a-c_+,c_+)$; the equality $\alpha_-(a)=\psi_-(c_+)$ puts $a-c_+$ in the connected kernel $C_-$. Both maps are morphisms of abelian varieties. The second is identical with the factors exchanged.

Let $f_\pm:V_\pm\to E_\pm$ be the endpoint Albanese maps. Use the covers

$$
V'_-:=V_-\times_{E_-}C_+,
\qquad
V'_+:=V_+\times_{E_+}C_-.
\tag{7}
$$

They are finite étale of degree $|T|$, smooth and projective. The maps $f_\pm$ are contractions by the log Calabi–Yau Albanese theorem cited in the endpoint note. Flat base change gives connected fibers for the covered maps, so both $V'_\pm$ are connected. Equation (6) identifies their full boundary preimages with the single connected abelian surface $A'$, not a disjoint union. Their general fibers remain rational surfaces.

## Covered endpoint cohomology

The finite étale base change in (7) does not introduce additional irregularity. A direct argument avoids asserting invariance of irregularity under arbitrary covers.

Let $f':V'\to E'$ be either covered endpoint map. A holomorphic one-form on $V'$ restricts to zero on the general rational fiber. Over the smooth locus of $f'$ it is therefore horizontal. Locally on that base, divide by a nonvanishing base differential. The resulting holomorphic function is constant on each proper connected fiber, so the form descends to a one-form on the base open set.

Since the original form is algebraic, its descended form is rational on the smooth projective curve $E'$. It has no pole at a missing base point: the covered Albanese fibers are reduced, so at a generic smooth point of any fiber component a base parameter has order one. A pole in the base differential would pull back to a pole there. Consequently

$$
H^0(V',\Omega_{V'}^1)=f'^*H^0(E',\Omega_{E'}^1),
\qquad q(V')=1.
\tag{8}
$$

The boundary $A'\subset V'$ is smooth and anticanonical. The general identity $q(V')=1+h^2(V',\mathcal O_{V'})$, proved by its anticanonical exact sequence in the interface note, gives

$$
H^2(V',\mathcal O_{V'})=0.
\tag{9}
$$

The map $f'$ has connected fibers and is onto the elliptic curve $E'$. Since its Albanese variety also has dimension one, its factorization through the Albanese variety can involve no isogeny of degree greater than one: such an isogeny would make its fibers disconnected. Hence $E'$ is the actual Albanese elliptic curve of $V'$. Equation (6) now proves the projection identifications in (3).

## Internal cover and gluing

For every internal component $V_i$, birational linking identifies its Albanese variety with the common abelian surface $A$, and its Albanese morphism

$$
a_i:V_i\longrightarrow A
\tag{10}
$$

restricts isomorphically to both boundaries after the transported identifications. This is an actual morphism. One may obtain it from the rational ruling by resolving and descending to the abelian base, since exceptional fibers of the smooth blowups are rationally chain connected and any map from them to an abelian variety is constant.

Its generic fiber is $\mathbf P^1$. Stein factorization therefore has a finite birational morphism to the normal variety $A$, which is an isomorphism. Thus $a_i$ has connected fibers. Form

$$
V'_i=V_i\times_A A'.
\tag{11}
$$

These are connected smooth finite étale covers of degree $|T|$, with two boundary copies of $A'$. Along every double surface, (6) and (11) give the same finite étale cover $\mu:A'\to A$. Glue the component algebras by those identifications.

The finite-algebra equalizer construction in [the étale unfolding note](abelian-chain-etale-unfolding.md#constructing-the-central-cover) applies with rank $|T|$ in place of rank two. Strict henselian locally at a double point, it is the direct sum of $|T|$ copies of the ordinary normalization equalizer. It therefore gives an actual finite étale cover

$$
X'_0\longrightarrow X_0
\tag{12}
$$

of degree $|T|$. Each component and each double surface upstairs is connected, so the incidence graph remains the same path and $X'_0$ is connected.

## Extension and strictness

Proper henselian extension of finite étale covers, [Stacks Project, Lemma 58.9.1](https://stacks.math.columbia.edu/tag/0BQC), extends (12) over the henselized given family. Finite-presentation descent gives an étale neighborhood of the original base over which it is algebraic. The full extension argument is recorded in [the preceding cover note](abelian-chain-etale-unfolding.md#extension-over-the-given-smoothing); it applies in every finite degree.

The covered central path has endpoint $h^2(\mathcal O)=0$ by (9). Its two endpoint restriction lines are the two distinct projection lines of the product $A'$, by (3). The exact central cohomology formula of the interface theorem therefore gives

$$
H^1(X'_0,\mathcal O_{X'_0})
=H^2(X'_0,\mathcal O_{X'_0})=0.
\tag{13}
$$

Du Bois cohomology and base change, in the same precise semistable setting as the preceding note, preserve these vanishings on the nearby smooth covering fibers $X'_t$. They are connected, projective, and have trivial canonical bundle by étale pullback. Thus they remain in the strict class of the original question.

Finally, finite étale trace splits Hodge pullback, so

$$
\boxed{h^{p,q}(X_t)\le h^{p,q}(X'_t)\quad\text{for every }p,q.}
\tag{14}
$$

The cover degree can therefore be discarded when seeking an upper bound by reduction to the product-interface branch.

## Remaining polarization problem

Under the covers, endpoint normals and internal effective defect divisors pull back to their actual classes on $A'$. A global ample polarization likewise pulls back. No equality of its two restrictions through an internal link is asserted: it agrees across each actual double surface, but the birational identification between the two ends of a link need not preserve that class.

Even with the endpoint maps equal to the product projections, a normal divisor can have a component outside the span of the two fiber classes. The bound $N_\pm\cdot C_\pm\le9$ controls only one intersection at each end. The present reduction does not remove such cross terms, bound boundary blowup curves, trivialize the rational-surface families, or prove that an arbitrary relative Mori model is a split product.

The remaining target is consequently a geometric restriction on those cross terms and on the effective defect compatible with an actual ample class. The reduction makes that target a product-interface question without replacing the original smoothing by hypothetical gluing data.
