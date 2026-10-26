-- Exact supplement to general-first-jet-residue-control.md.
-- Run: M2 --script <path-to-this-file>
-- All examples have a=b, so kappa=2+zMinus+zPlus-contact.
-- The all-n and all-N arguments are proved in the accompanying note.

-- Polynomials are represented before quotienting by uz-vw. Each substitution
-- below factors through the node and is a standard small-resolution chart.
Node = QQ[u,v,w,z];
Chart = QQ[t,x,y];
oldChart = map(Chart,Node,{Chart_1,Chart_0*Chart_1,Chart_2,Chart_0*Chart_2});
oldInfinity = map(Chart,Node,{Chart_0*Chart_1,Chart_1,Chart_0*Chart_2,Chart_2});
newChart = map(Chart,Node,{Chart_1,Chart_2,Chart_0*Chart_1,Chart_0*Chart_2});

-- Differentiate in the center coordinate BEFORE extending scalars to QQ(t).
-- Omitting this derivative would compute a relative Tjurina number instead.
jacIdeal = f -> ideal(f,diff(Chart_0,f),diff(Chart_1,f),diff(Chart_2,f));

centralLength = f -> (
    Base := QQ[T];
    K := frac Base;
    Normal := K[X,Y];
    phi := map(Normal,Chart,{sub(Base_0,Normal),Normal_0,Normal_1});
    I := phi jacIdeal f;
    if dim I > 0 then error "generic Jacobian support is not finite";
    -- Saturation removes the component supported at the generic origin.
    -- The difference extracts its full primary length, ignoring other points.
    degree I - degree saturate(I,ideal(Normal_0,Normal_1))
    );

chartContact = (f,flip,part) -> (
    Blowup := QQ[T,S,R];
    phi := if flip then map(Blowup,Chart,{Blowup_0,Blowup_2*Blowup_1,Blowup_2})
                  else map(Blowup,Chart,{Blowup_0,Blowup_2,Blowup_2*Blowup_1});
    -- Away from R=0 this pulled-back absolute Jacobian equals that of the
    -- strict equation. Saturation removes exceptional components/embedded
    -- points; only then is its R=0 section the full noncentral cycle contact.
    I := saturate(phi jacIdeal f,ideal(Blowup_2)) + ideal(Blowup_2);
    if dim I > 0 then error "contact is not finite on the quadric chart";
    if part == 0 then degree I else (
        boundary := if part == 1 then ideal(Blowup_1) else
                    if part == 2 then ideal(Blowup_0) else
                    ideal(Blowup_0,Blowup_1);
        -- Extract whole primary components supported on the chosen boundary.
        -- Adding its ideal would incorrectly truncate their local lengths.
        degree I - degree saturate(I,boundary)
        )
    );

contactLength = f -> (
    finite := oldChart f;
    infinity := oldInfinity f;
    -- Four disjoint support strata cover Q=P1 x P1 exactly once:
    -- finite old base / finite normal direction: the entire first chart;
    -- finite old base / missing normal direction: S=0 in the flipped chart;
    -- old base infinity / finite direction: T=0 in the infinity chart;
    -- old base infinity / missing direction: T=S=0 in its flipped chart.
    chartContact(finite,false,0) + chartContact(finite,true,1) +
    chartContact(infinity,false,2) + chartContact(infinity,true,3)
    );

checkCase = (label,f,expected) -> (
    zMinus := centralLength oldChart f;
    zPlus := centralLength newChart f;
    contact := contactLength f;
    result := {zMinus,zPlus,contact,2+zMinus+zPlus-contact};
    print(label | ": " | toString result);
    assert(result == expected);
    );

checkCase("smooth cone n=2",u^5+v^5+w^5+2*z^5,{16,16,0,34});
checkCase("perturbed smooth cone n=2",u^5+v^5+w^5+2*z^5+(u*z)^3,{15,15,0,32});
checkCase("smooth cone n=3",u^7+v^7+w^7+2*z^7,{36,36,0,74});
checkCase("perturbed smooth cone n=3",u^7+v^7+w^7+2*z^7+(u*z)^4,{32,32,0,66});
checkCase("four-fiber cone",v*w,{1,1,4,0});
checkCase("four-fiber perturbation N=1",v*w+u^3+v^3+w^3+z^3,{1,1,0,4});
checkCase("four-fiber perturbation N=4",v*w+u^6+v^6+w^6+z^6,{1,1,0,4});
print "All seven exact residue-contact assertions passed.";
