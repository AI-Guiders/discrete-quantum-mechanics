# **Post Functional Completeness, 3-SAT Phase-Polynomial Reduction, Constructive de Rham Cohomology, and Finite-State Adversary Barriers on [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} in Lean 4**

!!! abstract "Аннотация / Abstract"

    In Part II of this series, we establish the Boolean logic, algebraic complexity, cochain cohomology, and measure-theoretic foundations of the cuboctahedral rotator calculus on [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} ([symb:auto:m2f7179d4]{acronym-label="symb:auto:m2f7179d4" acronym-form="singular+short"}, [symb:auto:m5f8f5706]{acronym-label="symb:auto:m5f8f5706" acronym-form="singular+short"}, [symb:auto:m6b631a91]{acronym-label="symb:auto:m6b631a91" acronym-form="singular+short"}) and the 12-vertex cuboctahedral complex [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"}. We prove that on the antipodal pole subgroup [symb:auto:m2848d786]{acronym-label="symb:auto:m2848d786" acronym-form="singular+short"}, pre-rotator phase addition (Channel 1, Post’s linear class [symb:L]{acronym-label="symb:L" acronym-form="singular+short"}: [symb:auto:mdb843f12]{acronym-label="symb:auto:mdb843f12" acronym-form="singular+short"}) and post-rotator projection summation with integer division by 512 (Channel 2, non-linear threshold class: [symb:auto:mf90b42fe]{acronym-label="symb:auto:mf90b42fe" acronym-form="singular+short"}) form a functionally complete Boolean system by Post’s theorem, reducing [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-clause 3-SAT satisfiability to [symb:auto:m3276a32b]{acronym-label="symb:auto:m3276a32b" acronym-form="singular+short"}. We prove the [symb:auto:m0be1f643]{acronym-label="symb:auto:m0be1f643" acronym-form="singular+short"} remainder-gluing law of forward verification, identical annihilation of the Channel 2 linear gradient on balanced 4-clause Channel 1 parity loops ([symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"}), and [symb:auto:m026f1653]{acronym-label="symb:auto:m026f1653" acronym-form="singular+short"} ray-preimage branching across the depth-[symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} cuboctahedral coordination ball [symb:auto:md4696cc6]{acronym-label="symb:auto:md4696cc6" acronym-form="singular+short"}.

    Crucially, we analyze why cryptographic security against any *realizable* adversary depends not on an abstract external Turing machine with an infinite tape outside the system, but on finite-state observers embedded *inside* the state-transition graph:

    1.  any embedded sub-automaton obeys four formal information-capacity and causal-horizon barriers (Dirichlet self-inclusion capacity, [symb:auto:m8cd59e26]{acronym-label="symb:auto:m8cd59e26" acronym-form="singular+short"} projection blindness from the internal [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-carrier to the external [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-observable, cone-crossing latency, and coboundary back-action); and

    2.  because external [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-layer observation extracts only a 1-bit sign from the 72-bit four-channel [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} Verlet state cell while leaving 71 internal phase bits algebraically unobservable without breaking the [symb:auto:mabf58490]{acronym-label="symb:auto:mabf58490" acronym-form="singular+short"}-quantized plaquette holonomy, the [symb:auto:m16eb9e93]{acronym-label="symb:auto:m16eb9e93" acronym-form="singular+short"} channel embeds a native Shannon one-time pad (Vernam cipher, [symb:auto:m87f20051]{acronym-label="symb:auto:m87f20051" acronym-form="singular+short"}) that is information-theoretically immune to complexity assumptions ([symb:auto:m511993d3]{acronym-label="symb:auto:m511993d3" acronym-form="singular+short"} vs. [symb:auto:m530a957c]{acronym-label="symb:auto:m530a957c" acronym-form="singular+short"}).

    Finally, we prove the constructive de Rham, Stokes, Gauss, and Chern cochain identities ([symb:auto:ma59c7bfb]{acronym-label="symb:auto:ma59c7bfb" acronym-form="singular+short"}, [symb:auto:m02f9d3c3]{acronym-label="symb:auto:m02f9d3c3" acronym-form="singular+short"}), division-free Neumann nilpotent inversion ([symb:auto:m77e738f6]{acronym-label="symb:auto:m77e738f6" acronym-form="singular+short"}), and Banach–Tarski-free finite measure additivity in pure **Lean 4** (`thm4`, `thm5`, `0 sorryAx`, `0 Classical.choice`).

    **Keywords:** Post functional completeness, 3-SAT reduction, internal observer barriers, Shannon Vernam one-time pad, discrete de Rham cohomology, nilpotent jets, constructive measure, Lean 4.

    **MSC 2020:** 03B05, 68Q17, 94A60, 55N35, 28A05, 68V20.

## Post Functional Completeness, Branchless 3-SAT Representation on [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}, and Algebraic Asymmetry of Verification vs. Inversion {#sec:boolean-3sat}

On the antipodal poles [symb:auto:me2495473]{acronym-label="symb:auto:me2495473" acronym-form="singular+short"} ([symb:auto:m681295fc]{acronym-label="symb:auto:m681295fc" acronym-form="singular+short"} encoding truth 1, [symb:auto:m1e620f55]{acronym-label="symb:auto:m1e620f55" acronym-form="singular+short"} encoding falsity 0), the piecewise-linear rotator induces two canonical algebraic channels on triangular faces [symb:auto:meba2d278]{acronym-label="symb:auto:meba2d278" acronym-form="singular+short"}:

1.  **Channel 1 (Post's affine linear class [symb:L]{acronym-label="symb:L" acronym-form="singular+short"} --- pre-rotator phase addition):** the half-turn shift [symb:auto:m482192ec]{acronym-label="symb:auto:m482192ec" acronym-form="singular+short"} negates the projection ([symb:auto:m6521a517]{acronym-label="symb:auto:m6521a517" acronym-form="singular+short"}), while phase addition yields three-input parity [symb:auto:mc74408ad]{acronym-label="symb:auto:mc74408ad" acronym-form="singular+short"}:

    <a id="eq:pre-rotator-xor"></a>

    $$
    Q_\square(d)^2\,\mathcal{C}_d(\psi_1+\psi_2+\psi_3) \;\equiv\; \mathcal{C}_d(\psi_1)\,\mathcal{C}_d(\psi_2)\,\mathcal{C}_d(\psi_3), \tag{1}
    $$

    where the pole subgroup [symb:auto:m52e7ecc7]{acronym-label="symb:auto:m52e7ecc7" acronym-form="singular+short"} ([symb:auto:m4e711a5c]{acronym-label="symb:auto:m4e711a5c" acronym-form="singular+short"}).

2.  **Channel 2 (Non-linear threshold class --- post-rotator projection sum with integer division by [symb:auto:mc604f1f8]{acronym-label="symb:auto:mc604f1f8" acronym-form="singular+short"}):** set [symb:auto:m2ce814a1]{acronym-label="symb:auto:m2ce814a1" acronym-form="singular+short"}. Since [symb:auto:m907a6f02]{acronym-label="symb:auto:m907a6f02" acronym-form="singular+short"} at [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"}, truncated integer division by [symb:auto:m0563bdb1]{acronym-label="symb:auto:m0563bdb1" acronym-form="singular+short"} defines branchless disjunction and conjunction:

    <a id="eq:post-rotator-or-and"></a>

    $$
    q_{\mathrm{OR}}(\psi_1,\psi_2,\psi_3):= \mathrm{tdiv}\bigl(\Delta_{\mathrm{3SAT}}(\psi_1,\psi_2,\psi_3),\,N_{\mathrm{ring}}(d)\bigr)\in\{0,1\},\qquad
     q_{\mathrm{AND}}(\psi_1,\psi_2,\psi_3):= \mathrm{tdiv}\Bigl(Q_\square(d)+\sum_{k=1}^3\mathcal{C}_d(\psi_k),\,N_{\mathrm{ring}}(d)\Bigr)\in\{0,1\}. \tag{2}
    $$

<a id="thm:main-4"></a>
!!! note "Theorem 1 (Post Functional Completeness, 3-SAT Representation, and [symb:auto:m0be1f643]{acronym-label='symb:auto:m0be1f643' acronym-form='singular+short'} Quotient-Remainder Gluing)"

    For all [symb:auto:m66ea2f7d]{acronym-label="symb:auto:m66ea2f7d" acronym-form="singular+short"} and all [symb:auto:m0a4f748d]{acronym-label="symb:auto:m0a4f748d" acronym-form="singular+short"}, the defect [symb:auto:m3ea47540]{acronym-label="symb:auto:m3ea47540" acronym-form="singular+short"} decomposes identically as:

    $$
    \Delta_{\mathrm{3SAT}}(d;p_1,p_2,p_3) \;=\; N_{\mathrm{ring}}(d)\,q_{\mathrm{OR}}(d;p_1,p_2,p_3) \;+\; r_{\mathrm{drop}}(d;p_1,p_2,p_3).
    $$

    At [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} across the [symb:auto:m2175f174]{acronym-label="symb:auto:m2175f174" acronym-form="singular+short"} pole octants [symb:auto:mdb1bf621]{acronym-label="symb:auto:mdb1bf621" acronym-form="singular+short"}:

    1.  the multiplicative parity identity [(1)](#eq:pre-rotator-xor) holds, [symb:auto:mf5efaff6]{acronym-label="symb:auto:mf5efaff6" acronym-form="singular+short"} equals 1 uniquely at [symb:auto:me8eeeacb]{acronym-label="symb:auto:me8eeeacb" acronym-form="singular+short"}, and [symb:auto:mbed62aa6]{acronym-label="symb:auto:mbed62aa6" acronym-form="singular+short"} equals 0 on all 7 satisfying octants of a 3-SAT clause and equals 1 uniquely on [symb:auto:mea7d3f52]{acronym-label="symb:auto:mea7d3f52" acronym-form="singular+short"}, so an [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-clause 3-SAT formula is satisfiable if and only if [symb:auto:m3276a32b]{acronym-label="symb:auto:m3276a32b" acronym-form="singular+short"};

    2.  forward verification discards [symb:auto:mec3db1ae]{acronym-label="symb:auto:mec3db1ae" acronym-form="singular+short"} and glues [symb:auto:m8fe94a90]{acronym-label="symb:auto:m8fe94a90" acronym-form="singular+short"} satisfying octants onto [symb:auto:m64976fbb]{acronym-label="symb:auto:m64976fbb" acronym-form="singular+short"} ([symb:auto:me2c92a6d]{acronym-label="symb:auto:me2c92a6d" acronym-form="singular+short"} preimage branching per clause).

<a id="thm:main-4b"></a>
!!! note "Theorem 2 (Channel Non-Commutativity, Backward-Cone Cubic Volume Recurrence)"

    For all [symb:auto:mc8b2f020]{acronym-label="symb:auto:mc8b2f020" acronym-form="singular+short"}:

    1.  **Channel 1 / Channel 2 non-commutativity and parity gradient annihilation:** across the four 3-SAT clauses encoding [symb:auto:m7271e8c8]{acronym-label="symb:auto:m7271e8c8" acronym-form="singular+short"}, the linear projection sum vanishes identically ([symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"}), while [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} and [symb:auto:mf5efaff6]{acronym-label="symb:auto:mf5efaff6" acronym-form="singular+short"} are non-distributive over Channel 1 phase addition;

    2.  **Backward-cone cubic recurrence:** adding the [symb:auto:me7ba7a22]{acronym-label="symb:auto:me7ba7a22" acronym-form="singular+short"}-th cuboctahedral shell [symb:auto:m7e0231e8]{acronym-label="symb:auto:m7e0231e8" acronym-form="singular+short"} to [symb:auto:mbb595cb7]{acronym-label="symb:auto:mbb595cb7" acronym-form="singular+short"} satisfies

        $$
        (10T^3+15T^2+11T+3) + 3\bigl(10(T+1)^2+2\bigr) \;=\; 10(T+1)^3 + 15(T+1)^2 + 11(T+1) + 3,
        $$

        with ray preimage branching [symb:auto:ma44baf87]{acronym-label="symb:auto:ma44baf87" acronym-form="singular+short"} at [symb:auto:mf64a50a9]{acronym-label="symb:auto:mf64a50a9" acronym-form="singular+short"};

    3.  **Multi-hop blind singlet-swapping identity ([symb:auto:m32310671]{acronym-label="symb:auto:m32310671" acronym-form="singular+short"}):** for antipodal link partners [symb:auto:m20f6c213]{acronym-label="symb:auto:m20f6c213" acronym-form="singular+short"}, [symb:auto:m99ebb450]{acronym-label="symb:auto:m99ebb450" acronym-form="singular+short"}, [symb:auto:m6d140928]{acronym-label="symb:auto:m6d140928" acronym-form="singular+short"} and blind syndromes [symb:auto:mb0f4448a]{acronym-label="symb:auto:mb0f4448a" acronym-form="singular+short"}, [symb:auto:mc3a900dc]{acronym-label="symb:auto:mc3a900dc" acronym-form="singular+short"}, [symb:auto:m9fc65b9a]{acronym-label="symb:auto:m9fc65b9a" acronym-form="singular+short"}, the endpoint sum cancels all intermediate keys identically:

        $$
        b + \sigma_{R_2} + \sigma_{R_1} + \sigma_A \;=\; \psi.
        $$

## Embedded Finite-State Adversaries vs. External Turing Machines and the Built-In Shannon Vernam Cipher on [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} {#sec:embedded-adversary-vernam}

In the model-theoretic framework of A. I. Mal'cev (*Algebraic Systems* \[Malcev1973\]), the calculus is a two-sorted algebraic structure [symb:auto:meeb9a6e5]{acronym-label="symb:auto:meeb9a6e5" acronym-form="singular+short"}, where the *carrier* (*носитель*) of a sort is its underlying domain set: the **discrete [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-carrier** [symb:auto:ma59a3855]{acronym-label="symb:auto:ma59a3855" acronym-form="singular+short"} (internal modular phase states on the cuboctahedral lattice) and the **continuous [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-carrier** [symb:Tcal]{acronym-label="symb:Tcal" acronym-form="singular+short"} (externally observable Euclidean/threshold invariants).

Classical complexity-based cryptography models an adversary as an abstract Turing machine placed *outside* the state space with an unbounded external tape and zero signal-propagation cost, leading to the fear that either a polynomial-time 3-SAT algorithm ([symb:auto:mc76d0a61]{acronym-label="symb:auto:mc76d0a61" acronym-form="singular+short"}) or quantum speedup could collapse cryptographic security. Theorem [Theorem 1](#thm:main-4) and Theorem [Theorem 3](#thm:main-5) expose two structural facts that decouple realizable channel security from abstract external-tape assumptions:

1.  **Any realizable adversary is an embedded finite sub-automaton subject to four formal inversion barriers:** an actual cryptanalytic solver is not an oracle outside the universe, but a finite sub-complex occupying [symb:auto:md2cfda71]{acronym-label="symb:auto:md2cfda71" acronym-form="singular+short"} nodes within the same causal cone. Consequently, any embedded solver is bounded by:

    -   *Barrier I (Dirichlet self-inclusion register bound):* a sub-complex of [symb:auto:m8731f99d]{acronym-label="symb:auto:m8731f99d" acronym-form="singular+short"} cells cannot store the [symb:auto:ma93767af]{acronym-label="symb:auto:ma93767af" acronym-form="singular+short"} state bits of a strictly larger causal cone ([symb:auto:m90346420]{acronym-label="symb:auto:m90346420" acronym-form="singular+short"}, where [symb:auto:m91d53f34]{acronym-label="symb:auto:m91d53f34" acronym-form="singular+short"} bits per four-channel symplectic cell);

    -   *Barrier II (Projection blindness square law [symb:auto:mf768a7d8]{acronym-label="symb:auto:mf768a7d8" acronym-form="singular+short"}):* a single coarse [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-layer threshold observation extracts only 1 bit ([symb:auto:m59ce694f]{acronym-label="symb:auto:m59ce694f" acronym-form="singular+short"}) out of the 72 internal phase and momentum bits of the [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-carrier cell, leaving [symb:auto:m0be1f643]{acronym-label="symb:auto:m0be1f643" acronym-form="singular+short"} octant gluing per clause and [symb:auto:m026f1653]{acronym-label="symb:auto:m026f1653" acronym-form="singular+short"} ray-preimage branching at depth [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"};

    -   *Barrier III (Cone-horizon propagation latency):* gathering boundary data across radius [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} requires at least [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} steps, by which time the causal horizon has expanded to [symb:auto:m0a6c4bd1]{acronym-label="symb:auto:m0a6c4bd1" acronym-form="singular+short"};

    -   *Barrier IV (Coboundary back-action):* writing an inferred state into the solver's own registers alters the local 1-cochain connection [symb:auto:m5ade9322]{acronym-label="symb:auto:m5ade9322" acronym-form="singular+short"} and shifts the [symb:auto:m238483b2]{acronym-label="symb:auto:m238483b2" acronym-form="singular+short"} plaquette coboundary.

2.  **Built-in information-theoretic Vernam one-time pad on the discrete [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-carrier [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}:** because external [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-layer observation accesses only the coarse 1-bit quotient while the remaining 71 internal phase bits per cell (and the [symb:auto:m811b51f8]{acronym-label="symb:auto:m811b51f8" acronym-form="singular+short"} remainder across zero-gradient parity kernels [symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"}) remain algebraically orthogonal to the [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-layer projection and topologically protected by the integer Chern coboundary [symb:auto:mf713a6bc]{acronym-label="symb:auto:mf713a6bc" acronym-form="singular+short"}, phase-locked transmission on the [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-carrier acts as a native Shannon Vernam one-time pad ([symb:auto:mc953f07c]{acronym-label="symb:auto:mc953f07c" acronym-form="singular+short"}). By Shannon's perfect-secrecy theorem, an information-theoretic Vernam pad cannot be broken by any computational power whatsoever---even if [symb:auto:mc76d0a61]{acronym-label="symb:auto:mc76d0a61" acronym-form="singular+short"} held for abstract external Turing machines.

## Constructive de Rham, Stokes, Gauss, and Chern Cohomology, Division-Free Linear Algebra, and Choice-Free Measure Additivity {#sec:constructive-foundations}

<a id="thm:main-5"></a>
!!! note "Theorem 3 (Euclidean Connection Splitting and Constructive de Rham, Stokes, Gauss)"

    For all [symb:auto:m66ea2f7d]{acronym-label="symb:auto:m66ea2f7d" acronym-form="singular+short"}, all phase differences [symb:auto:m190cab22]{acronym-label="symb:auto:m190cab22" acronym-form="singular+short"}, all 0-cochains [symb:auto:mb07519e5]{acronym-label="symb:auto:mb07519e5" acronym-form="singular+short"}, and all 1-cochains [symb:auto:mad704a14]{acronym-label="symb:auto:mad704a14" acronym-form="singular+short"} on the 12 edges of a cube:

    1.  **Euclidean quotient-remainder splitting:** [symb:auto:m4cd5df67]{acronym-label="symb:auto:m4cd5df67" acronym-form="singular+short"} and [symb:auto:maebaf3e8]{acronym-label="symb:auto:maebaf3e8" acronym-form="singular+short"} satisfy [symb:auto:mc01e5bba]{acronym-label="symb:auto:mc01e5bba" acronym-form="singular+short"};

    2.  **Stokes theorem ([symb:auto:ma59c7bfb]{acronym-label="symb:auto:ma59c7bfb" acronym-form="singular+short"}) and integer Chern class quantization:** around every closed 4-cycle face [symb:auto:m4a0a1921]{acronym-label="symb:auto:m4a0a1921" acronym-form="singular+short"}, [symb:auto:m57e2d7d6]{acronym-label="symb:auto:m57e2d7d6" acronym-form="singular+short"}, and the connection circulation is an integer multiple of [symb:auto:m0563bdb1]{acronym-label="symb:auto:m0563bdb1" acronym-form="singular+short"}:

        $$
        (d_1 r)_f \;=\; N_{\mathrm{ring}}(d)\,n_f \;\in\; N_{\mathrm{ring}}(d)\,\mathbb{Z},\qquad
         n_f:= -\sum_{e\in\partial f} q_e \in \mathbb{Z};
        $$

    3.  **Gauss–Ostrogradsky divergence theorem ([symb:auto:m02f9d3c3]{acronym-label="symb:auto:m02f9d3c3" acronym-form="singular+short"} on [symb:auto:m6c63e81b]{acronym-label="symb:auto:m6c63e81b" acronym-form="singular+short"}):** the sum of oriented face fluxes [symb:auto:md331aa73]{acronym-label="symb:auto:md331aa73" acronym-form="singular+short"} over all 6 boundary faces of the cube vanishes identically ([symb:auto:m5cdd4566]{acronym-label="symb:auto:m5cdd4566" acronym-form="singular+short"}).

<a id="thm:main-5b"></a>
!!! note "Theorem 4 (Division-Free Nilpotent Neumann Inversion and [symb:SL2Z]{acronym-label='symb:SL2Z' acronym-form='singular+short'} Symplectic Verlet Inversion)"

    For all [symb:auto:m3c28a97d]{acronym-label="symb:auto:m3c28a97d" acronym-form="singular+short"} and all [symb:auto:mc1cf5d54]{acronym-label="symb:auto:mc1cf5d54" acronym-form="singular+short"}:

    1.  the 4D nilpotent operator [symb:auto:m125f2fb5]{acronym-label="symb:auto:m125f2fb5" acronym-form="singular+short"} ([symb:auto:mcda953b4]{acronym-label="symb:auto:mcda953b4" acronym-form="singular+short"}, [symb:auto:m8b94a9e5]{acronym-label="symb:auto:m8b94a9e5" acronym-form="singular+short"}) is inverted identically by the 3-term Neumann polynomial [symb:auto:m194b88fb]{acronym-label="symb:auto:m194b88fb" acronym-form="singular+short"};

    2.  the symplectic Verlet step [symb:auto:m12d7c209]{acronym-label="symb:auto:m12d7c209" acronym-form="singular+short"} ([symb:auto:m3192f0a5]{acronym-label="symb:auto:m3192f0a5" acronym-form="singular+short"}) is inverted identically in place by [symb:auto:m55382b3b]{acronym-label="symb:auto:m55382b3b" acronym-form="singular+short"}.

<a id="thm:main-5c"></a>
!!! note "Theorem 5 (Variational [symb:L1]{acronym-label='symb:L1' acronym-form='singular+short'} Saddle Optimization, Choice-Free Measure Additivity)"

    For all [symb:auto:m2001bccd]{acronym-label="symb:auto:m2001bccd" acronym-form="singular+short"}:

    1.  the conjugate projections [symb:auto:m910621bc]{acronym-label="symb:auto:m910621bc" acronym-form="singular+short"} and [symb:auto:mb66458b4]{acronym-label="symb:auto:mb66458b4" acronym-form="singular+short"} satisfy [symb:auto:me4d33cbc]{acronym-label="symb:auto:me4d33cbc" acronym-form="singular+short"}, and [symb:auto:m54e471f3]{acronym-label="symb:auto:m54e471f3" acronym-form="singular+short"} attains its unique maximum [symb:auto:ma7cbea8a]{acronym-label="symb:auto:ma7cbea8a" acronym-form="singular+short"} at [symb:auto:m6b81f6b0]{acronym-label="symb:auto:m6b81f6b0" acronym-form="singular+short"};

    2.  partitioning the cuboctahedral ball [symb:auto:maded9b01]{acronym-label="symb:auto:maded9b01" acronym-form="singular+short"} into the origin and disjoint shells [symb:auto:ma7dc23ce]{acronym-label="symb:auto:ma7dc23ce" acronym-form="singular+short"} preserves integer measure [symb:auto:m0dac86de]{acronym-label="symb:auto:m0dac86de" acronym-form="singular+short"} without the Axiom of Choice, while on [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} reactive power vanishes ([symb:auto:m6a4a3d39]{acronym-label="symb:auto:m6a4a3d39" acronym-form="singular+short"}), half-wave rectification equals [symb:auto:m4efc4b70]{acronym-label="symb:auto:m4efc4b70" acronym-form="singular+short"}, full-wave Graetz rectification equals [symb:auto:m27ef1b8f]{acronym-label="symb:auto:m27ef1b8f" acronym-form="singular+short"}, and antiphase LC currents cancel identically ([symb:auto:ma871ef28]{acronym-label="symb:auto:ma871ef28" acronym-form="singular+short"}, [symb:auto:m55faa229]{acronym-label="symb:auto:m55faa229" acronym-form="singular+short"}).

## Formal Verification in Lean 4 {#sec:lean4}

The formalization of Theorems [Theorem 1](#thm:main-4) and [Theorem 3](#thm:main-5) ( and ) resides in in <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

### Литература / References

1.  A. I. Mal'cev, *Algebraic Systems*, Die Grundlehren der mathematischen Wissenschaften, vol. 192, Springer-Verlag, Berlin--Heidelberg--New York, 1973 (Russian original: *Алгебраические системы*, Nauka, Moscow, 1970).
2.  E. L. Post, *The Two-Valued Iterative Systems of Mathematical Logic*, Annals of Mathematics Studies, no. 5, Princeton University Press, 1941.
3.  C. E. Shannon, "Communication theory of secrecy systems," *Bell System Technical Journal* **28**(4) (1949), 656--715.
4.  L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Formal Lean 4 verification and analytical development were conducted in partnership with *Luch* (AI research partner, AI-Guiders).
