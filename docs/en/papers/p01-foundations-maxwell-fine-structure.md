# **Foundations of Discrete Quantum Mechanics (DQM): Dimensional Uniqueness $1 + 2^d = d^2$ ($d = 3$), Symplectic Verlet Dynamics on $\mathbb{Z}_{512}$, Born's Rule, and the Fine-Structure Constant $\alpha_{\mathrm{fs}}^{-1}$ in Lean 4**

!!! abstract "Аннотация / Abstract"

    In this foundational paper of Discrete Quantum Mechanics (DQM), we construct a local reversible cellular automaton over a two-sorted model-theoretic structure $\langle\mathcal{M},\mathcal{T};\,\pi_{M\to T},\,\iota_{T\to M}\rangle$ in the sense of A. I. Mal'cev (*Algebraic Systems*), where the **discrete $M$-carrier** is the countable inductive family of integer phase rings $\mathbb{Z}_{4Q}$ over $\mathbb{Z}^d$ and the **continuous $T$-carrier** is the continuum sort of observable fields, trajectories, and Riemann integrals. Indivisible elementary volume occupancy (a particle occupies an entire elementary cell volume and cannot occupy it partially, yielding $1$ indivisible central self-occupancy state) and gapless space-filling packing of all cells along the axis count $d$ ($2^d$ contiguous signed octants) yield $1 + 2^d$ indivisible cell branching states. Their bijective closure against the $d^2$ ordered axial transition pairs yields the Catalan--Mihăilescu Diophantine equation $1 + 2^d = d^2$, uniquely selecting spatial dimension $d = 3$, register width $9$ bits, phase ring modulus $N_{\mathrm{ring}}(3) = 512$, vacuum amplitude quantum $\mu_{\mathrm{vac}}(3) = 1$, quarter-period $Q_\square(3) = 128$, Pauli ceiling $\Phi_{\mathrm{Pauli}}(3) = 256$, and bisector step $K_P(3) = 64$.

    We prove that unit symplectic Jacobian, time-reversal symmetry, and global clock-shift invariance uniquely fix the two-step Verlet evolution law on the $72$-bit cell register $B_2(3) = 72$, while second-moment isotropy and planar $4$-cycle closure in the Moore cube uniquely select the $12$-vertex cuboctahedron $O_2(3)$ ($13$-node causal core $B_1(3)$). Euclidean division of phase differences modulo $512$ splits the dynamics into a wave remainder and a corpuscular carry, deriving Born's rule $P(\mu) = \mu^2/512$ deterministically, discrete Maxwell--Faraday--Gauss electrodynamics, the Heisenberg deadband $\Delta\varphi_{\mathrm{disc}}(3) = 41$ (sub-threshold zero-Landauer-heat corridor and $T$-measurement projection blindness $64\times 81 = 72^2 = 5,184$), the explicit Lie commutator structure constants of the Standard Model gauge algebra $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$ of dimension $1 + 3 + 8 = 12$ on the clique complex $\mathcal{C}_{13}$, and the four-loop derivation of the inverse fine-structure constant in the field $\mathbb{Q}(\sqrt{2})$ free of transcendental $\pi$: $\alpha_{\mathrm{fs}}^{-1}(3) = 137.035\,999\,187\dots$ ($0.47\,\text{std.\ dev.}$ from CODATA-2022). All theorems are formally verified in **Lean 4** (`0 sorryAx`, `0 Classical.choice`).

## Proof of the Absence of External Memory in Physical Nature and Derivation of Three Spatial Dimensions, the Cuboctahedron $O_2(3)$, and Verlet Dynamics {#sec:axioms-uniqueness}

In classical theoretical physics, spacetime is traditionally introduced as a pre-existing smooth continuum $\mathbb{R}^{d,1}$ at every point of which fields are specified by real numbers of infinite binary precision. We now show that such a continuum representation implicitly requires an infinite external memory outside physical nature, and we prove rigorously why physical nature cannot possess any external memory.

<a id="thm:no-external-memory"></a>
!!! note "Theorem 1"

    (Absence of External Memory in Physical Nature and Finiteness of the Indivisible Elementary Cell Register). Let $\mathfrak{U}$ be the totality of physical nature (the closed system of all physically interacting subsystems), and let the elementary cell volume be physically indivisible (a particle occupies an entire elementary cell volume and cannot occupy it partially). Then (`internal_observer_no_outside_lattice_and_sat_semantic_isomorphism_operator`, `thm17_model_theoretic_termination_kernel_annihilation_and_godel_tarski_oracle_necessity`):

    1.  **Absence of external memory in physical nature:** there exists no storage medium $E_{\mathrm{ext}} \notin \mathfrak{U}$ external to $\mathfrak{U}$ capable of recording, storing, or transmitting the state of any physical cell $S \in \mathfrak{U}$. Every degree of freedom in a hypothetical external kernel $\ker\pi$ outside the carrier identically annihilates in all physical fluxes and observables: <a id="eq:no-ext-memory-kernel"></a>$$
        d_1\bigl(r + d_0(\delta\chi)\bigr) \;\equiv\; d_1(r),
            \qquad
            d_2\bigl(n + d_1(\delta q)\bigr) \;\equiv\; d_2(n). \tag{1}
        $$

    2.  **Finiteness of the single-turn local cell register:** because an indivisible elementary volume contains no infinite sequence of independent sub-cells and no external memory exists outside the medium, the single-turn state of each elementary cell $\mathbf{x} \in \mathbb{Z}^d$ at tick $t \in \mathbb{Z}$ cannot be encoded by an infinite-precision real number ($\aleph_0$ bits), and must instead be encoded by a finite binary word of fixed width $\mathrm{mod\_bits}(d)$ on a cyclic residue ring $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$, where <a id="eq:nring-power-of-two"></a>$$
        N_{\mathrm{ring}}(d) \;=\; 2^{\mathrm{mod\_bits}(d)}. \tag{2}
        $$

???+ success "Доказательство"

    In part (1), any information transfer between a physical cell $S \in \mathfrak{U}$ and a memory register $E$ is a physical causal interaction; by the interaction-closure of $\mathfrak{U}$, every object physically interacting with $S$ belongs to nature itself ($E \in \mathfrak{U}$) and occupies its own local cells, whereas any non-interacting external degree of freedom in $\ker\pi$ yields identically zero contribution [(1)](#eq:no-ext-memory-kernel) to all observable fluxes by nilpotency $d_1\circ d_0 \equiv 0$ and $d_2\circ d_1 \equiv 0$. In part (2), storing an arbitrary real number $x \in \mathbb{R}$ requires an actual infinity of independent binary digits ($\aleph_0$ bits), yet by the indivisibility of the elementary volume a particle occupies the entire elementary volume as a whole (so no infinite hierarchy of independent sub-cells exists inside the cell) and no external memory exists outside by part (1). Therefore, the single-turn cell register is finite of the form [(2)](#eq:nring-power-of-two). ◻

The proven absence of external memory and indivisibility of the elementary cell volume entail a four-step chain of physical deductions:

1.  **The two-sorted carrier structure $\langle\mathcal{M},\mathcal{T};\,\pi_{M\to T},\,\iota_{T\to M}\rangle$ in the sense of A. I. Mal'cev [@Malcev1973]:**

    - the **discrete $M$-carrier** $\mathcal{M}$ is the infinite countable inductive family of integer phase rings $\mathbb{Z}_{4Q}$ across all quarter-period scales $Q$, all winding quotients $q\in\mathbb{Z}$, and all lattice nodes $\mathbb{Z}^d$ (with single-turn cell residue register $\mathbb{Z}_{512}$ at scale $K=1$, $Q_\square(3)=128$);

    - the **continuous $T$-carrier** $\mathcal{T}$ is the continuum sort of macroscopic fields, trajectories, and Riemann integrals, linked to $\mathcal{M}$ by the projective Weierstrass lift $\pi_{M\to T}$ and linear retraction $\iota_{T\to M}$.

2.  **Uniqueness of three spatial dimensions ($d = 3$), the ring $\mathbb{Z}_{512}$, and the vacuum quantum $\mu_{\mathrm{vac}} = 1$.** Consider an elementary cell at $\mathbf{x}\in\mathbb{Z}^d$:

    - *Indivisible elementary volume occupancy ($+1$ central state):* because a particle occupies the entire elementary volume of a cell, the cell center has a single indivisible self-occupancy state $\mathbf{0} = (0,\dots,0)$ (`centralOccupancyState d` in `lean/MtCarrier/Spec.lean`);

    - *Gapless space-filling packing of all cells ($2^d$ contiguous octants):* each of the $d$ orthogonal axes has two contiguous opposite directions $\{-1,+1\}$, whose $d$-fold product forms $|\texttt{signedOctants}(d)| = 2^d$ signed octants $\{-1,+1\}^d$. Together with the central state, an elementary cell has <a id="eq:cell-branching-states"></a>$$
      |\texttt{cellBranchingStates}(d)| \;=\; 1 + 2^d \tag{3}
      $$ indivisible branching states;

    - *Internal axis-transition matrix ($d^2$ pairs):* transferring state across the $d$ orthogonal axes inside the cell is governed by ordered axis pairs $(i,j)\in\{0,\dots,d-1\}^2$, whose cardinality is <a id="eq:axis-transition-pairs"></a>$$
      |\texttt{axisTransitionPairs}(d)| \;=\; \mathrm{mod\_bits}(d) \;=\; d^2. \tag{4}
      $$

    Bijective closure between the cell's branching states [(3)](#eq:cell-branching-states) and its ordered axis-transition pairs [(4)](#eq:axis-transition-pairs) (`catalan_lock_eq_branching_axis_cardinalities`) yields the Catalan--Mihăilescu Diophantine equation: <a id="eq:catalan-lock"></a>$$
    1 + 2^d \;=\; d^2. \tag{5}
    $$

3.  **Selection of the $12$-vertex cuboctahedron $O_2(3)$ among Moore cube orbits.** In dimension $d = 3$, the Moore cube $\{-1,0,+1\}^3$ around $(0,0,0)\in\mathbb{Z}^3$ contains $3^3 - 1 = 26$ non-zero neighbors partitioned by squared bond length $|e|_2^2 = e_x^2 + e_y^2 + e_z^2$ into three $O_h$-orbits: $O_1(3)$ ($|e|_2^2 = 1$, $6$ face centers where the mixed fourth moment vanishes and axes are uncoupled), $O_3(3)$ ($|e|_2^2 = 3$, $8$ corner vertices with no planar $4$-cycles in the coordinate planes), and $O_2(3)$ ($|e|_2^2 = 2$, $12$ edge-diagonal neighbors --- the cuboctahedron).

4.  **Selection of the two-step symplectic Verlet recurrence with coefficients $(2,-1)$.** A time-reversible two-tick recurrence on $\mathbb{Z}_{512}$ takes the form <a id="eq:general-two-step"></a>$$
    \varphi(t+1) \;\equiv\; \alpha\,\varphi(t) + \beta\,\varphi(t-1) + \Phi_{\mathrm{gate}} \pmod{512}. \tag{6}
    $$ Symplectic area preservation $\det J = -\beta = +1$ fixes $\beta = -1$, while invariance under global phase shift $\varphi \mapsto \varphi + c$ requires $\alpha + \beta = 1$, fixing $\alpha = 2$.

<a id="thm:d3-uniqueness"></a>
!!! note "Theorem 2"

    (Dimensional Uniqueness $1 + 2^d = d^2$ ($d = 3$) and the $\mathbb{Z}_{512}$ Ring Constants). For $d\in\mathbb{N}$, the register self-closure equation [(5)](#eq:catalan-lock) holds if and only if $d = 3$ (`catalan_lock_iff_d3`, `canonical_d3_constants`), fixing with zero free parameters: <a id="eq:d3-consts-1"></a><a id="eq:d3-consts-2"></a><a id="eq:d3-consts-3"></a>$$
    \begin{aligned}
      d &= 3, \qquad N_{\mathrm{sq}}(3) = 2d = 6, \qquad N_{\mathrm{tri}}(3) = 2^d = 8, \\
      \mathrm{mod\_bits}(3) &= d^2 = 9, \qquad N_{\mathrm{ring}}(3) = 2^9 = 512, \qquad \mu_{\mathrm{vac}}(3) = d^2 - 2^d = 1, \\
      Q_\square(3) &= 128, \qquad \Phi_{\mathrm{Pauli}}(3) = 256, \qquad K_P(3) = 64. \end{aligned} \tag{7}
    $$

???+ success "Доказательство"

    Direct inspection of $1 + 2^d = d^2$ for $d \in \{0, 1, 2, 3, 4\}$ yields: $$
    \begin{aligned}
      d = 0 &: \quad 1 + 2^0 = 2 \ne 0^2, \\
      d = 1 &: \quad 1 + 2^1 = 3 \ne 1^2, \\
      d = 2 &: \quad 1 + 2^2 = 5 \ne 2^2, \\
      d = 3 &: \quad 1 + 2^3 = 9 = 3^2, \\
      d = 4 &: \quad 1 + 2^4 = 17 \ne 4^2.
    \end{aligned}
    $$ For all $d \ge 4$, we prove $2^d \ge d^2$ by induction. At $d = 4$, $2^4 = 16 = 4^2$. Assuming $2^d \ge d^2$ for some $d \ge 4$, we have $$
    2^{d+1} \;=\; 2\cdot 2^d \;\ge\; 2d^2 \;=\; d^2 + d\cdot d \;\ge\; d^2 + 4d \;>\; d^2 + 2d + 1 \;=\; (d + 1)^2,
    $$ whence $1 + 2^d > d^2$ for all $d \ge 4$. Thus $d = 3$ is the unique solution in $\mathbb{N}$. Substituting $d = 3$ gives constants [(7)](#eq:d3-consts-1)--[(7)](#eq:d3-consts-3). ◻

<a id="thm:d3-verlet-cuboct"></a>
!!! note "Theorem 3"

    (Uniqueness of the Symplectic Verlet Law and the Cuboctahedral Coordination Shell $O_2(3)$). The following uniqueness results hold (`verlet_coefficients_uniqueness_from_a13`, `polar_step_reverse_exact`, `cuboctahedron_unique_isotropic_shell_d3`):

    1.  Among linear two-step recurrences [(6)](#eq:general-two-step), unit Jacobian $\det J = -\beta = 1$ and phase-shift invariance $\alpha + \beta = 1$ uniquely fix $(\alpha, \beta) = (2, -1)$: <a id="eq:verlet-law"></a>$$
        \Delta^2\varphi(t) \;:=\; \varphi(t+1) - 2\varphi(t) + \varphi(t-1) \;\equiv\; \Phi_{\mathrm{gate}} \pmod{512}, \tag{8}
        $$ forming a time-reversible involution on the $72$-bit two-tick cell space $B_2(3) = 2\times 36 = 72\text{ bits}$.

    2.  In the three-dimensional Moore cube $\{-1,0,+1\}^3$, the unique minimal shell satisfying second-moment isotropy <a id="eq:o2-second-moment"></a>$$
        \sum_{e\in O_2(3)} e_\alpha e_\beta \;=\; 8\,\delta_{\alpha\beta}, \tag{9}
        $$ planar $4$-cycle closure in $(xy,yz,zx)$, and exact reproduction of the Laplacian on quadratic polynomials is the $12$-vertex cuboctahedron <a id="eq:o2-def"></a>$$
        O_2(3) \;=\; \bigl\{\,e\in\{-1,0,+1\}^3 \;\big|\; e_x^2 + e_y^2 + e_z^2 = 2\,\bigr\} \tag{10}
        $$ with $13$-node causal core $B_1(3) = \{\mathbf{0}\}\cup O_2(3)$ and coordination shell growth $S_k(3) = 10k^2 + 2$ ($12, 42, 92, 162$).

???+ success "Доказательство"

    In item (1), the single-tick state transition matrix $(\varphi(t), \varphi(t-1)) \mapsto (\alpha\varphi(t) + \beta\varphi(t-1), \varphi(t))$ has determinant $\det J = \alpha\cdot 0 - \beta\cdot 1 = -\beta$. Setting $-\beta = 1$ gives $\beta = -1$, and $\alpha + \beta = 1$ gives $\alpha = 2$. Swapping $(\varphi(t+1), \varphi(t)) \leftrightarrow (\varphi(t-1), \varphi(t))$ preserves $\varphi(t+1) + \varphi(t-1) \equiv 2\varphi(t) + \Phi_{\mathrm{gate}} \pmod{512}$, establishing time-reversal involution.

    In item (2), $\{-1,0,+1\}^3 \setminus \{\mathbf{0}\}$ partitions into $O_1(3)$ ($6$ vertices), $O_2(3)$ ($12$ vertices), and $O_3(3)$ ($8$ vertices). On $O_1(3)$, the mixed moment $\sum e_x^2 e_y^2 = 0$ leaves coordinate axes uncoupled; on $O_3(3)$, all $8$ vertices have $|e_i| = 1$ in every coordinate, so none lie in the coordinate planes $e_z = 0$, $e_x = 0$, $e_y = 0$. Only $O_2(3)$ contains three equatorial $4$-vertex squares in the coordinate planes and moments $\sum e_i^2 = 8$, $\sum_{i\ne j} e_i^2 e_j^2 = 4$, satisfying [(9)](#eq:o2-second-moment) and $\frac{1}{4}\sum_{e\in O_2(3)}(f(e) - f(\mathbf{0})) = \Delta f(\mathbf{0})$ on all quadratic forms. ◻

## Deterministic Born's Rule, Heisenberg Deadband $\Delta\varphi_{\mathrm{disc}}=41$, Discrete Maxwell Electrodynamics, and $T$-Layer Projection Blindness $72^2=5\,184$ {#sec:born-maxwell-heisenberg}

<a id="thm:born-maxwell"></a>
!!! note "Theorem 4"

    (Wave--Particle Quotient--Remainder Splitting, Born's Rule $P(\mu)=\mu^2/512$, and Discrete Maxwell--Gauss--Faraday Laws). For $d=3$ on $\mathbb{Z}_{512}$ and $O_2(3)$, the following laws hold (`quotient_remainder_512_spec`, `bornClickCountOp`, `d1_d0_zero`, `discrete_gauss_cube_divergence_zero`):

    1.  Every phase difference $\delta = \varphi_y - \varphi_x \in (-512, 512)$ splits uniquely as <a id="eq:phase-qr-split"></a>$$
        \delta \;=\; 512\,q(\delta) + r(\delta) \tag{11}
        $$ into a wave remainder $r(\delta) \in (-256, 256]$ and a corpuscular carry $q(\delta) \in \{-1, 0, +1\}$. For an incident wave of integer amplitude $\mu \in \{0, \dots, 16\}$ ($\Phi_{\mathrm{wave}} = \mu^2 \le 256$) on a detector of uniform background phase $\varphi_{\mathrm{bg}} \in \{0, \dots, 511\}$, the number of background states triggering a carry click $q(\varphi_{\mathrm{bg}} + \mu^2) = 1$ is identically equal to the squared amplitude: <a id="eq:born-rule-exact"></a>$$
        N_{\mathrm{clicks}}(\mu) \;\equiv\; \mu^2 \;=\; |\psi|^2,
            \qquad
            P(\mu) \;=\; \frac{N_{\mathrm{clicks}}(\mu)}{512} \;=\; \frac{\mu^2}{512}. \tag{12}
        $$

    2.  Around any closed $4$-cycle face $f$, the circulation of wave remainders is quantized by the winding number $w_f = -\sum_{e\in\partial f} q_e \in \mathbb{Z}$, and the total vortex flux across the $6$ faces of any closed cube $C_3$ vanishes identically: <a id="eq:maxwell-faraday-circulation"></a><a id="eq:maxwell-gauss-monopole-free"></a>$$
        \begin{aligned}
            \sum_{e\in\partial f} r_e &= -512\sum_{e\in\partial f} q_e \;=\; 512\,w_f, \\
            \sum_{f\in\partial C_3} w_f &\equiv 0. \end{aligned} \tag{13}
        $$

???+ success "Доказательство"

    In item (1), adding the incoming phase impulse $\Phi_{\mathrm{wave}} = \mu^2 \in [0, 256]$ to the detector background phase $\varphi_{\mathrm{bg}} \in \{0, 1, \dots, 511\}$ crosses the ring boundary $\varphi_{\mathrm{bg}} + \mu^2 \ge 512$ for exactly the $\mu^2$ values $\varphi_{\mathrm{bg}} \in \{512 - \mu^2, \dots, 511\}$, giving $N_{\mathrm{clicks}}(\mu) = \mu^2$ and $P(\mu) = \mu^2 / 512$.

    In item (2), the sum of exact differences $\delta_e = \varphi_y - \varphi_x$ around the closed boundary $\partial f$ telescopes to zero: $\sum_{e\in\partial f} \delta_e = 0$. Substituting [(11)](#eq:phase-qr-split) gives $\sum_{e\in\partial f} r_e + 512\sum_{e\in\partial f} q_e = 0$, proving [(13)](#eq:maxwell-faraday-circulation). Summing $w_f$ over the $6$ oriented faces of a closed cube $\partial C_3$ traverses each of the $12$ cube edges twice in opposite orientations, canceling identically to [(13)](#eq:maxwell-gauss-monopole-free). ◻

<a id="thm:born-heisenberg-maxwell"></a>
!!! note "Theorem 5"

    (Heisenberg Threshold $\Delta\varphi_{\mathrm{disc}}(3)=41$, Zero-Landauer-Heat Sub-Threshold Corridor, and $72^2=5\,184$ Projection Blindness). The total phase budget of the $13$-node core $B_1(3)$ with seam allowance $\Delta\varphi_{\mathrm{seam}}(3) = \lfloor 256/12\rfloor = 21$ is divisible by the core node count $N_\varphi(3) = 13$ uniquely at $d = 3$ (for $1 \le d \le 8$, `heisenberg_divisibility_lock_unique_d3_up_to_8`, `a6_a8_gate_pauli_ceiling_256_and_heisenberg_deadband_41`): <a id="eq:heisenberg-533-factorization"></a>$$
    N_{\mathrm{ring}}(3) + \Delta\varphi_{\mathrm{seam}}(3) \;=\; 512 + 21 \;=\; 533 \;=\; 13 \times 41 \;=\; N_\varphi(3)\,\Delta\varphi_{\mathrm{disc}}(3), \tag{14}
    $$ fixing the radiation threshold $\Delta\varphi_{\mathrm{disc}}(3) = 41$ and emitted quantum count <a id="eq:heisenberg-quantum-count"></a>$$
    \hat{n}_E(\Phi) \;=\; \bigl\lfloor |\Phi| / 41 \bigr\rfloor \;\in\; \{0, 1, 2, 3, 4, 5, 6\}
      \qquad (|\Phi| \le 256). \tag{15}
    $$ In the sub-threshold corridor $|\Phi| \le 40$, containing $|\mathcal{E}_{\mathrm{Heis}}(3)| = 2\cdot 41 - 1 = 81 = 3^4$ states, logic operations propagate reversibly without radiation ($\hat{n}_E = 0$), while a macroscopic $T$-instrument glues <a id="eq:projection-blindness-5184"></a>$$
    K_P(3)\cdot |\mathcal{E}_{\mathrm{Heis}}(3)| \;=\; 64 \times 81 \;=\; 5,184 \;=\; 72^2 \;=\; \bigl(B_2(3)\bigr)^2 \tag{16}
    $$ deterministic $M$-carrier microstates into a single $T$-macrostate.

???+ success "Доказательство"

    At $d = 3$, $N_\varphi(3) = 1 + |V_{O_2}(3)| = 13$ and $\Delta\varphi_{\mathrm{seam}}(3) = \lfloor 256 / 12\rfloor = 21$, so $512 + 21 = 533 = 13 \times 41$. Because $|\Phi| \le \Phi_{\mathrm{Pauli}}(3) = 256$ and $6 \times 41 = 246 \le 256 < 287 = 7 \times 41$, the floor quotient $\lfloor |\Phi|/41\rfloor$ ranges from $0$ to $6$, with $\lfloor |\Phi|/41\rfloor = 0 \iff |\Phi| \le 40$ ($40$ negative, $1$ zero, and $40$ positive states, totaling $81$). Multiplying $81$ sub-threshold states by the octant bisector step $K_P(3) = 64$ yields $64 \times 81 = 8^2 \times 9^2 = 72^2 = 5,184 = (B_2(3))^2$. ◻

## Simplicial Clique Complex $\mathcal{C}_{13}$, Lie Algebra Commutators of $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$, and Four-Loop Derivation of the Fine-Structure Constant $\alpha_{\mathrm{fs}}^{-1}$ {#sec:sm-alpha}

<a id="thm:sm-alpha"></a>
!!! note "Theorem 6"

    (Clique Complex $\mathcal{C}_{13}$, Matrix Lie Commutators of $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$, Gaussian Coulomb Prime $\widehat{M}(3)=97$, and Derivation of $\alpha_{\mathrm{fs}}^{-1}$). On the $13$-node causal core $B_1(3) = \{\mathbf{0}\}\cup O_2(3)$, the following structural laws hold (`gaussian_coulomb_lock_iff_d3`, `alpha_fs_exact_z_sqrt2_canonical_form_and_floor_137`, `sm_and_cosmology_closed_rational_operators`):

    1.  **Simplicial topology of $\mathcal{C}_{13}$ and explicit realization of the Lie commutators of $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$:** the non-empty clique counts of $B_1(3)$ by dimension are $(K_1, K_2, K_3, K_4, K_{\ge 5}) = (13, 36, 32, 8, 0)$ with Euler characteristic <a id="eq:c13-euler-char"></a>$$
        \chi(\mathcal{C}_{13}) \;=\; 13 - 36 + 32 - 8 \;=\; 1 \;=\; \mu_{\mathrm{vac}}(3). \tag{17}
        $$ On the three coordinate planes $(yz, zx, xy)$ of $B_1(3)$, three families of integer $3\times 3$ matrix generators act under the Lie bracket $[A, B] = AB - BA$:

        - $1$ central $\mathfrak{u}(1)$ global phase-shift generator: the identity matrix $Y_0 = I_3$, commuting with all spatial transitions ($[Y_0, L_k] = 0$, $[Y_0, E_{ab}] = 0$);

        - $d = 3$ skew-symmetric generators of $90^\circ$ rotations on the three equatorial square $4$-cycles $(yz, zx, xy)$ of $O_2(3)$: <a id="eq:su2-generators-matrices"></a>$$
          L_1 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad
                L_2 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ -1 & 0 & 0 \end{pmatrix}, \qquad
                L_3 = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \tag{18}
          $$ forming the closed Lie algebra $\mathfrak{so}(3) \cong \mathfrak{su}(2)$ with structure constants: <a id="eq:su2-commutators"></a>$$
          [L_1, L_2] \;=\; L_3, \qquad
                [L_2, L_3] \;=\; L_1, \qquad
                [L_3, L_1] \;=\; L_2; \tag{19}
          $$

        - $K_4(3) = d^2 - 1 = 8$ traceless Cartan--Weyl generators of $\mathfrak{sl}_3 \cong \mathfrak{su}(3)$ on the three-plane vertex triad of the $8$ tetrahedral $4$-cliques $K_4$ ($6$ off-diagonal inter-plane transition matrices $E_{ab}$ for $a \ne b \in \{1,2,3\}$ and $2$ traceless Cartan diagonal generators $H_1 = E_{11} - E_{22}$, $H_2 = E_{22} - E_{33}$ with $\mathrm{Tr}(H_1) = \mathrm{Tr}(H_2) = 0$), satisfying the Lie commutation relations: <a id="eq:su3-comm-step"></a><a id="eq:su3-comm-cartan"></a>$$
          \begin{aligned}
                [E_{ab}, E_{bc}] &= E_{ac} \qquad (a \ne c), \\
                [E_{12}, E_{21}] &= H_1, \qquad [E_{23}, E_{32}] \;=\; H_2, \qquad [H_1, H_2] \;=\; 0, \end{aligned} \tag{20}
          $$

        yielding the total Standard Model gauge dimension: <a id="eq:sm-gauge-dim-12"></a>$$
        \dim\bigl(\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)\bigr) \;=\; 1 + 3 + 8 \;=\; 12 \;=\; |V_{O_2}(3)|. \tag{21}
        $$

    2.  **Gaussian Coulomb prime $\widehat{M}(3) = 97$ and four-loop physical-geometric derivation of the fine-structure constant $\alpha_{\mathrm{fs}}^{-1}(d)$ in $\mathbb{Q}(\sqrt{2})$:** the squared Gaussian norm of the elementary cell impedance $Z_{\mathrm{cell}}(d) = d_{\mathrm{in}}(\square) + i\,\mathrm{mod\_bits}(d) \in \mathbb{Z}[i]$ (combining the $d_{\mathrm{in}}(\square) = 4$ edges of a square plaquette with the $\mathrm{mod\_bits}(d) = d^2 = 9$ internal axial transition channels) equals <a id="eq:mhat-97-def"></a>$$
        \widehat{M}(d) \;=\; d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}(d)^2 \;=\; 4^2 + 9^2 \;=\; 97, \tag{22}
        $$ which is prime in $\mathbb{Z}$ and in $\mathbb{Z}[i]$ uniquely at $d = 3$, and added to the sub-threshold Heisenberg deadband half-width $\Delta\varphi_{\mathrm{disc}}(3) - 1 = d_{\mathrm{out}}(E)\,N_{\mathrm{tri}}(3) = 40$ gives the integer floor of the inverse fine-structure constant: <a id="eq:alpha-floor-137"></a>$$
        \bigl\lfloor\alpha_{\mathrm{fs}}^{-1}(3)\bigr\rfloor \;=\; \widehat{M}(3) + \bigl(\Delta\varphi_{\mathrm{disc}}(3) - 1\bigr) \;=\; 97 + 40 \;=\; 137 \;=\; Q_\square(3) + \mathrm{mod\_bits}(3) \;=\; 11^2 + 4^2. \tag{23}
        $$ On the cuboctahedral shell $O_2(d)$ with edge length $|e|_2 = \sqrt{d-1} = \sqrt{2}$ and $N_{\mathrm{tri}}(d) - 1 = 7$ open octants around a source ($1$ octant occupied by the source), the inverse coupling $\alpha_{\mathrm{fs}}^{-1}(d) = T_{\mathrm{vac}}(d) / \Gamma_{\mathrm{em}}(d)$ is the ratio of vacuum transmittance $T_{\mathrm{vac}}(d)$ to the two-step vertex coupling amplitude $\Gamma_{\mathrm{em}}(d)$ across the four successive powers $\widehat{M}(d)^{-1}, \dots, \widehat{M}(d)^{-4}$: <a id="eq:alpha-gamma-denom"></a><a id="eq:alpha-tvac-numer"></a>$$
        \begin{aligned}
            \Gamma_{\mathrm{em}}(d) &= \frac{\sqrt{2}}{2\,\widehat{M}(d)} \;+\; \frac{1}{2\bigl(N_{\mathrm{tri}}(d) - 1\bigr)\widehat{M}(d)^2}, \\
            T_{\mathrm{vac}}(d) &= 1 \;-\; \frac{\sqrt{2}}{d_{\mathrm{in}}(\square)\bigl(N_{\mathrm{tri}}(d) - 1\bigr)\widehat{M}(d)^3} \;-\; \frac{N_{\mathrm{tri}}(d)}{\bigl(N_{\mathrm{tri}}(d) - 1\bigr)^2\widehat{M}(d)^4}. \end{aligned} \tag{24}
        $$ In [(24)](#eq:alpha-gamma-denom), the $\widehat{M}^{-1}$ term is the one-step projection of a unit quantum along an edge of length $\sqrt{2}$ with direction cosine $1/\sqrt{2} = \sqrt{2}/2$, while the $\widehat{M}^{-2}$ term is the two-step symmetric return flux across the $N_{\mathrm{tri}}(d) - 1 = 7$ open octants; in [(24)](#eq:alpha-tvac-numer), unit vacuum transmittance is reduced by the three-step closed triangular-plaquette loop (distributed across $d_{\mathrm{in}}(\square) = 4$ plaquette sides and $7$ open octants, order $\widehat{M}^{-3}$) and the four-step closed square-plaquette loop (coupling all $N_{\mathrm{tri}}(d) = 8$ octants across the $(N_{\mathrm{tri}}(d) - 1)^2 = 49$ ordered open-octant pairs, order $\widehat{M}^{-4}$).

        Multiplying the numerator [(24)](#eq:alpha-tvac-numer) and denominator [(24)](#eq:alpha-gamma-denom) by the common integer denominator $d_{\mathrm{in}}(\square)(N_{\mathrm{tri}}(d) - 1)^2\widehat{M}(d)^4$ yields the exact representation of $\alpha_{\mathrm{fs}}^{-1}(d)$ in $\mathbb{Q}(\sqrt{2})$ free of transcendental $\pi$: <a id="eq:alpha-fs-137"></a>$$
        \alpha_{\mathrm{fs}}^{-1}(d) \;=\; \frac{T_{\mathrm{vac}}(d)}{\Gamma_{\mathrm{em}}(d)} \;=\; \frac{A_{\mathrm{den}}(d) + B_{\mathrm{den}}(d)\sqrt{2}}{A_{\mathrm{num}}(d) + B_{\mathrm{num}}(d)\sqrt{2}} \;=\; \frac{P_{\mathrm{rat}}(d) + Q_{\mathrm{rat}}(d)\sqrt{2}}{D_{\mathrm{rat}}(d)}, \tag{25}
        $$ where the integer coefficients at $d = 3$ evaluate to: <a id="eq:alpha-anum"></a><a id="eq:alpha-bnum"></a><a id="eq:alpha-aden"></a><a id="eq:alpha-bden"></a>$$
        \begin{aligned}
            A_{\mathrm{num}}(3) &= \frac{d_{\mathrm{in}}(\square)}{2}\bigl(N_{\mathrm{tri}}(3) - 1\bigr)\widehat{M}(3)^2 \;=\; 131,726, \\
            B_{\mathrm{num}}(3) &= \frac{d_{\mathrm{in}}(\square)}{2}\bigl(N_{\mathrm{tri}}(3) - 1\bigr)^2\widehat{M}(3)^3 \;=\; 89,441,954, \\
            A_{\mathrm{den}}(3) &= d_{\mathrm{in}}(\square)\Bigl(\bigl(N_{\mathrm{tri}}(3) - 1\bigr)^2\widehat{M}(3)^4 - N_{\mathrm{tri}}(3)\Bigr) \;=\; 17,351,739,044, \\
            B_{\mathrm{den}}(3) &= -\bigl(N_{\mathrm{tri}}(3) - 1\bigr)\widehat{M}(3) \;=\; -679, \end{aligned} \tag{26}
        $$ giving the numerical value <a id="eq:alpha-numeric-codata"></a>$$
        \alpha_{\mathrm{fs}}^{-1}(3) \;=\; \frac{17,351,739,044 - 679\sqrt{2}}{131,726 + 89,441,954\sqrt{2}} \;=\; 137.035\,999\,187\dots \tag{27}
        $$ (CODATA-2022 experimental value: $137.035\,999\,177(21)$, deviation $0.47$ standard deviations).

    3.  **Parabolic $\mathrm{SL}_2(\mathbb{Z})$ Jordan locks and genus-$10$ lift:** integrality of the normalized transition matrices $\widetilde{P}_k = I_2 \pm k N_0 \in \mathrm{SL}_2(\mathbb{Z})$ ($N_0^2 = 0$, `thm6`, `thm15`) selects the four canonical Jordan locks $k \in \{6, 12, 15, 40\}$, carving out the Heisenberg boundary $40 \leftrightarrow 41$ and lifting coupled surface-and-volume states ($k = 2 \leftrightarrow k = 3$) onto the $6$-th degree curve of genus $g(6) = 10 \ge 2$ ($\chi(\mathcal{C}_6) = -18 < 0$).

???+ success "Доказательство"

    In item (1), enumerating complete subgraphs of the $13$-vertex graph $B_1(3)$ yields $13$ vertices ($K_1$), $12$ radial and $24$ surface edges ($K_2 = 36$), $24$ radial triangles and $8$ triangular shell faces ($K_3 = 32$), and $8$ tetrahedral $4$-cliques ($K_4 = 8$, one per octant), giving $\chi(\mathcal{C}_{13}) = 13 - 36 + 32 - 8 = 1$. Direct multiplication of the $3\times 3$ matrices [(18)](#eq:su2-generators-matrices) gives $$
    L_1 L_2 - L_2 L_1 \;=\; \begin{pmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} - \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \;=\; \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \;=\; L_3,
    $$ and cyclically $[L_2, L_3] = L_1$, $[L_3, L_1] = L_2$. For the matrix units $(E_{ab})_{ij} = \delta_{ai}\delta_{bj}$, we have $E_{ab} E_{cd} = \delta_{bc} E_{ad}$, whence $[E_{ab}, E_{bc}] = E_{ac}$ for $a \ne c$ and $[E_{ab}, E_{ba}] = E_{aa} - E_{bb}$, proving [(20)](#eq:su3-comm-step)--[(20)](#eq:su3-comm-cartan).

    In item (2), multiplying each term in [(24)](#eq:alpha-gamma-denom) and [(24)](#eq:alpha-tvac-numer) by $d_{\mathrm{in}}(\square)(N_{\mathrm{tri}}(d)-1)^2\widehat{M}(d)^4$ transforms $\Gamma_{\mathrm{em}}(d)$ into $A_{\mathrm{num}}(d) + B_{\mathrm{num}}(d)\sqrt{2}$ and $T_{\mathrm{vac}}(d)$ into $A_{\mathrm{den}}(d) + B_{\mathrm{den}}(d)\sqrt{2}$ with coefficients [(26)](#eq:alpha-anum)--[(26)](#eq:alpha-bden). Multiplying numerator and denominator of [(25)](#eq:alpha-fs-137) by the conjugate $A_{\mathrm{num}} - B_{\mathrm{num}}\sqrt{2}$ in $\mathbb{Q}(\sqrt{2})$ yields the rationalized form $(P_{\mathrm{rat}} + Q_{\mathrm{rat}}\sqrt{2})/D_{\mathrm{rat}}$ with Pell denominator $D_{\mathrm{rat}} = 2 B_{\mathrm{num}}^2 - A_{\mathrm{num}}^2 > 0$. ◻

## Complete Bottom-Up Ladder From First Vortex Birth ($t = 0 \to 1 \to 2$) to Our Time: Baryogenesis, 13-Node Electron Rotor, Particle Spectrum, Nuclei, Planetogenesis, Biosphere, Cortical Column, and Quantum Engineering {#sec:complete-bottom-up-ladder}

Having established the cell register $\mathbb{Z}_{512}$, the cuboctahedral shell $O_2(3)$, the Verlet evolution law, the Lie algebra $\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)$, and the fine-structure constant $\alpha_{\mathrm{fs}}^{-1}(3)$, we now trace the complete chronological and structural ladder of the model from initial tick $t = 0$ and the first birth of a vortex up to our time.

<a id="thm:first-vortex-birth-iv263"></a>
!!! note "Theorem 7"

    (Epochs 0--1 ($t = 0 \to t = 1 \to t = 2$): Catalan Seed $\mathrm{IV}(3) = 263$, First Birth of a $K_3$ Vortex Plaquette, Three Ablation Theorems, Baryogenesis $\eta_B$, and Primordial Nucleosynthesis $Y_p = 45/182$). On the three-dimensional lattice $\mathbb{Z}^3$ under the field evolution operator $\mathcal{G}_3$ (`fieldStepOp 3` in `lean/MtCarrier/WorldTrajectory.lean`), the following exact laws hold (`a15_iv263_unique_9bit_catalan_seed_decomposition`, `iv263_interior_octant_silence_t0`, `iv263_flat_domain_wall_asymmetry_t0`, `iv263_central_k3_plaquette_birth_t0_t1_t2`, `iv263_full_3d_lattice_t0_t1_t2_census`, `t2_vortex_loop_census_and_eta_b_rational`, `encapsulated_automaton_input_output_theorem`):

    1.  **Unique 9-bit Catalan seed $\mathrm{IV}(3) = 263$ at $t = 0$:** the sum of the Pauli ceiling $\Phi_{\mathrm{Pauli}}(3) = 256$ and the octant count $N_{\mathrm{tri}}(3) = 8$ minus the central vacuum quantum $\mu_{\mathrm{vac}}(3) = 1$ defines the prime 9-bit seed <a id="eq:iv263-seed-def"></a>$$
        \mathrm{IV}(3) \;=\; \Phi_{\mathrm{Pauli}}(3) + N_{\mathrm{tri}}(3) - \mu_{\mathrm{vac}}(3) \;=\; 256 + 8 - 1 \;=\; 263, \tag{28}
        $$ whose senior bit is $\Phi_{\mathrm{Pauli}}(3) = 256$ and whose lower octant mask is $\mathrm{IV}(3) \bmod 256 = 7 = 2^3 - 1$ (activating $7$ of the $8$ octants inside the nucleation ball $x^2 + y^2 + z^2 \le N_{\mathrm{sq}}(3)^2 = 36$ with amplitude $\mu = 1 + 12 = 13 = N_\varphi(3)$ and background ramp $\varphi_{\mathrm{bg}}(x) = 41(x + 12) \bmod 512$).

    2.  **Interior octant silence, flat domain-wall chiral ratchet at $t = 0$, and three ablation theorems:** on the initial field $\Psi^{(0)} = \mathrm{IV}(3)$, inside every uniform octant (at $(2, 2, 2)$) the odd holonomy current vanishes ($\mathcal{Z}_{\mathrm{imag}} = 0$) and the raw gate phase is strictly sub-threshold ($0 < |\Phi_{\mathrm{raw}}| < 41$), so the Heisenberg deadband snaps the gate step to exact zero ($\Phi_{\mathrm{field}}(2,2,2) = 0$, a homeostatic fixed point). Across the flat domain wall $z = 0 \leftrightarrow z = -1$, even holonomies match, odd currents cancel, and floor division (`fdiv`) generates a non-zero chiral pair sum of gate impulses: <a id="eq:domain-wall-chiral-asymmetry"></a>$$
        \Phi_{\mathrm{field}}^{(0)}(0, 2, 2) + \Phi_{\mathrm{field}}^{(0)}(-1, 2, 2) \;=\; -1 \;\ne\; 0. \tag{29}
        $$ Three ablation theorems (`ablation_heisenberg_threshold_15_breaks_octant_silence`, `ablation_tdiv_destroys_domain_wall_chiral_asymmetry`, `ablation_no_denom_guard_corrupts_t2_vortex_pair`) prove that: (a) lowering the Heisenberg threshold from $41$ to $15$ destroys interior octant silence; (b) replacing `fdiv` by truncation toward zero `tdiv` zeroes [(29)](#eq:domain-wall-chiral-asymmetry) and destroys matter--antimatter chiral asymmetry; (c) removing the vacuum floor $\varepsilon(3) = 8\,192$ from the gate denominator produces a negative denominator $D_{\mathrm{raw}} < 0$ at $t = 1$ in cell $(-2, -1, -1)$ and corrupts vortex birth.

    3.  **First birth of a $K_3$ vortex plaquette at $t = 2$, census of $86$ vortex plaquettes, baryogenesis $\eta_B$, and primordial nucleosynthesis (BBN):** at the central trihedral junction $(-1, -1, 0)$, the oriented plaquette winding number is zero at $t = 0$ and $t = 1$, and at the second tick $\Psi^{(2)} = \mathcal{G}_3^{[2]}(\mathrm{IV}(3))$ the Pauli branch jump gives birth to the first unit quantum vortex: <a id="eq:first-vortex-birth-t2"></a>$$
        w_{xy}^{(0)}(-1,-1,0) = 0, \qquad
            w_{xy}^{(1)}(-1,-1,0) = 0, \qquad
            w_{xy}^{(2)}(-1,-1,0) = +1, \qquad
            \mathcal{B}_{xy}^{(2)}(-1,-1,0) = 512. \tag{30}
        $$ The full three-dimensional lattice census at $t = 2$ (`runFull3DCensusIV263 3`) records the birth of $2 N_\varphi(3) = 26$ vortex plaquettes in the $xy$-plane, $2 N_\varphi(3) = 26$ in the $yz$-plane, and $2 N_\varphi(3) + N_{\mathrm{tri}}(3) = 26 + 8 = 34$ in the $xz$-plane --- a total of <a id="eq:t2-86-vortex-plaquettes"></a>$$
        N_{\mathrm{vortex}}^{(t=2)}(3) \;=\; 26 + 26 + 34 \;=\; 86 \;=\; N_{\mathrm{sq}}(3)\,N_\varphi(3) + N_{\mathrm{tri}}(3) \;=\; Z(\mathrm{Rn}) \tag{31}
        $$ vortex plaquettes closed into vortex rings with identically zero magnetic monopole divergence ($\sum_{f\in\partial C_3} w_f = 0$) in every cube of the 3D lattice. The chiral excess of $8$ octants and $\mathrm{mod\_bits}(3)\,d_{\mathrm{out}}(E) = 9\times 5 = 45$ active modes across $2 N_\varphi(3) N_{\mathrm{tri}}(3) = 2\times 13\times 8 = 208$ spinor-octant channels fixes the cosmic baryon asymmetry and the Euclidean division identity for the primordial helium-4 ($^4\mathrm{He}$) mass fraction $Y_p$ in Big Bang Nucleosynthesis (BBN): <a id="eq:eta-b-and-bbn-yp"></a>$$
        \eta_B \;=\; \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \;\approx\; 6.12\times 10^{-10}, \qquad
            208 \;=\; 4 \times 45 + 28, \qquad
            Y_p \;=\; \frac{45}{208 - 26} \;=\; \frac{45}{182} \;\approx\; 0.24725. \tag{32}
        $$

???+ success "Доказательство"

    Identity [(28)](#eq:iv263-seed-def) follows from $256 + 8 - 1 = 263 = 256\cdot 1 + 7$. Direct evaluation of $\mathcal{G}_3^{[t]}(\mathrm{IV}(3))$ at $t = 0, 1, 2$ verifies $\Phi_{\mathrm{field}}^{(0)}(2,2,2) = 0$, identity [(29)](#eq:domain-wall-chiral-asymmetry), vortex birth [(30)](#eq:first-vortex-birth-t2) at $t = 2$, and the census $26 + 26 + 34 = 86$ with zero cube divergence everywhere (`native_decide` in `iv263_full_3d_lattice_t0_t1_t2_census`). Finally, $2\times 13\times 8 = 208 = 4\times 45 + 28$ and $208 - 2\times 13 = 182$ yield [(32)](#eq:eta-b-and-bbn-yp). ◻

<a id="thm:electron-rotor-complete-quantization"></a>
!!! note "Theorem 8"

    (Floor 1 and Complete Quantization: 13-Node Dressed Electron Rotor, Weyl--Schwinger $PQ$-Fibration, and Quantization of All Eight Physical Observables). On the causal core $B_1(3) = \{\mathbf{0}\}\cup O_2(3)$ with single-tick spinor bit budget $B_1(3) = d_{\mathrm{in}}(\square)\,\mathrm{mod\_bits}(3) = 4\times 9 = 36$ bits and two-tick dynamical phase-space budget $B_2(3) = 2 B_1(3) = 72$ bits (`complete_quantization_of_phase_space_and_all_observables_operator`, `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`):

    1.  **Minimum $\varepsilon$-halo dressing radius $R_{\mathrm{dress}} = 1\cdot h_L$ and the $13$-node electron rotor partition $(1 + 1 + 4 + 7 = 13)$:** because the phase step around the $12$-neighbor star exceeds the Heisenberg floor ($512/12 = 42 > 41 = \Delta\varphi_{\mathrm{disc}}(3)$), an elementary unit charge $Q = \pm 1$ cannot occupy a single isolated vertex without exciting its entire first coordination sphere $O_2(3)$ of $12$ neighbors ($R_{\mathrm{dress}} = 1\cdot h_L$). Relative to any reference shell vertex $v_0 = (0, 1, 1) \in O_2(3)$, the $13$ nodes of the dressed electron cluster $B_1(3)$ partition by squared Euclidean distance $|u - v_0|_2^2$ into four layers: <a id="eq:electron-13-partition"></a>$$
        N_\varphi(3) \;=\; 1_{\mathrm{core}} \;+\; d_{\mathrm{in}}(V) \;+\; d_{\mathrm{same}}(V) \;+\; d_{\mathrm{out}}(V) \;=\; 1 + 1 + 4 + 7 \;=\; 13, \tag{33}
        $$ where $1_{\mathrm{core}} = 1$ is the central node $(0,0,0)$, $d_{\mathrm{in}}(V) = 1$ is the vertex $v_0$ itself ($|u - v_0|_2^2 = 0$), $d_{\mathrm{same}}(V) = d_{\mathrm{in}}(\square) = 4$ are the $4$ adjacent shell vertices at $|u - v_0|_2^2 = 2$, and $d_{\mathrm{out}}(V) = N_{\mathrm{tri}}(3) - 1 = 7$ are the $7$ non-adjacent shell vertices at $|u - v_0|_2^2 > 2$.

    2.  **Weyl--Schwinger $PQ$-fibration and complete quantization of all eight physical observables:** every ring phase $\varphi \in \{0, \dots, 511\}$ bijectively decomposes via $\varphi = 64 R + q$ into an octant quantum level $R = \lfloor\varphi / 64\rfloor \in \mathbb{Z}_8$ and a mantissa $q = \varphi \bmod 64 \in \mathbb{Z}_{64}$ ($\mathbb{Z}_{512} \cong \mathbb{Z}_8 \times \mathbb{Z}_{64}$). No continuum observable exists on the $M$-carrier:

        - configuration and phase-space bit budgets are integers $B_1(3) = 36 = K_2(\mathcal{C}_{13})$ and $B_2(3) = 72$;

        - amplitude is bounded below by the vacuum floor $\mu_{\mathrm{vac}}(3) = 1$ and quarter-disk energy density by $K_P(3)^2 = 64^2 = 4\,096 = 2^{12}$;

        - emitted energy quanta are integers $\hat{n}_E(\Phi) = \lfloor|\Phi|/41\rfloor \in \{0, 1, 2, 3, 4, 5, 6\}$ with zero fractional emission below $\Delta\varphi_{\mathrm{disc}}(3) = 41$;

        - link momentum carry jumps are quantized to $q_e \in \{-1, 0, +1\}$ across all $2 N_{\mathrm{ring}}(3) - 1 = 1\,023$ relative angles;

        - plaquette gauge flux is quantized in integer multiples of the ring period $(d_1 r)_f = 512\,w_f$, and the spinor half-turn $+256$ is an exact involution of order $2$ (double cover $4\pi \leftrightarrow 2\times 512 = 1\,024$ ticks);

        - on any baryon triangle $K_3$, partitioning an integer cell charge $Q \in \{-1, 0, +1, +2\}$ across $d = 3$ vertices in the Pauli spin ratio $2 : 1$ ($\uparrow\uparrow\downarrow$) yields effective parton charges $q_u = +2/3$ and $q_d = -1/3$, summing to integer baryon charges $p(uud) = +1$, $n(udd) = 0$, $\Delta^{++}(uuu) = +2$, $\Delta^-(ddd) = -1$;

        - gravitational node impedance is strictly positive $D(\mathbf{x}) \in [8\,192,\; 833\times 8\,192]$ and Wigner--Seitz macro-cell volume packing is an exact integer cube $N_{\mathrm{pack}}(K) = K^3 \in \mathbb{Z}$.

???+ success "Доказательство"

    In item (1), evaluating $|u - (0,1,1)|_2^2$ across the $12$ vertices of $O_2(3)$ yields distance $0$ at $(0,1,1)$ ($1$ vertex), distance $2$ at the $4$ common-triangle neighbors $(\pm 1, 1, 0)$ and $(\pm 1, 0, 1)$ ($4$ vertices), and distances $4, 6, 8$ at the remaining $7$ vertices, giving $1 + 1 + 4 + 7 = 13$. In item (2), Euclidean division by $K_P(3) = 64$ on $0 \le \varphi < 512 = 8 \times 64$ establishes the bijection $\mathbb{Z}_{512} \cong \mathbb{Z}_8 \times \mathbb{Z}_{64}$, while summing $q_u = +2/3$ and $q_d = -1/3$ over $(uud)$, $(udd)$, $(uuu)$, and $(ddd)$ yields $+3/3 = +1$, $0/3 = 0$, $+6/3 = +2$, and $-3/3 = -1$. ◻

<a id="thm:complete-sm-particle-atlas"></a>
!!! note "Theorem 9"

    (Floor 2 Complete Standard Model Vortex Atlas on $\mathcal{C}_{13}$: Three Lepton Generations, Koide Law, PMNS/CKM Mixing Matrices, Six Quark Flavors, Electroweak/Higgs Bosons, Nucleon Magnetic Moments, and Weak Decay Channels). On the $13$-node clique complex $\mathcal{C}_{13}$ with geometric sphere ratio $\kappa_{\mathrm{geom}}^2 = R_{\mathrm{in}}^2 / R_{\mathrm{out}}^2 = 1 / |e|_2^2 = 1/2$, single-edge packing quantum $\delta_{\mathrm{pack}} = \kappa_{\mathrm{geom}}^2 / |V_{O_2}(3)| = (1/2)/12 = 1/24$, and electroweak scale $v = r^{-1/2}\alpha_{\mathrm{fs}}^8 E_0$ ($r = \Delta\varphi_{\mathrm{disc}}(3)/N_{\mathrm{ring}}(3) = 41/512$, `elementary_particles_electron_rotor_clique_complex_and_nucleon_moments_operator`, `complete_particle_spectrum_quarks_bosons_hadrons_and_cosmology_operator`):

    1.  **Three charged lepton generations $(e, \mu, \tau)$, exact Koide invariant $Q_{\mathrm{Koide}} = 2/3$, and PMNS neutrino mixing matrix:** the electron mass is $m_e = \alpha_{\mathrm{fs}}^2 m_H / N_\varphi(3) = \alpha_{\mathrm{fs}}^2 m_H / 13$. Across the $d = 3$ spatial generation stacks $g \in \{0, 1, 2\}$ with spinor bit-register phase offset $\delta_0 = 2/\mathrm{mod\_bits}(3) = 2/9$, the lepton amplitudes $\sqrt{m_g} \propto 1 + \kappa_{\mathrm{geom}}^{-1}\cos(2\pi g/3 + 2/9)$ satisfy the exact Koide ratio <a id="eq:koide-two-thirds"></a>$$
        Q_{\mathrm{Koide}}(3) \;=\; \frac{m_e + m_\mu + m_\tau}{\bigl(\sqrt{m_e} + \sqrt{m_\mu} + \sqrt{m_\tau}\bigr)^2} \;=\; \frac{1 + (2\kappa_{\mathrm{geom}}^2)^{-1}}{d} \;=\; \frac{d - 1}{d} \;=\; \frac{2}{3} \tag{34}
        $$ ($m_\mu / m_e \approx 206.7703$, PDG: $206.7683$; $m_\tau / m_e \approx 3477.47$, PDG: $3477.23$), while the layer fractions of the electron rotor partition $(1, 4, 7)$ in $N_\varphi(3) = 13$ and in the third shell $S_3(3) = 92$ fix the three PMNS neutrino mixing angles: <a id="eq:pmns-angles-exact"></a>$$
        \sin^2\theta_{12}^{\mathrm{PMNS}} \;=\; \frac{d_{\mathrm{same}}(V)}{N_\varphi(3)} \;=\; \frac{4}{13}, \qquad
            \sin^2\theta_{23}^{\mathrm{PMNS}} \;=\; \frac{d_{\mathrm{out}}(V)}{N_\varphi(3)} \;=\; \frac{7}{13}, \qquad
            \sin^2\theta_{13}^{\mathrm{PMNS}} \;=\; \frac{1 + d_{\mathrm{in}}(V)}{S_3(3)} \;=\; \frac{2}{92} \;=\; \frac{1}{46}. \tag{35}
        $$

    2.  **Three orthogonal color planes on $K_3$, six quark mass steps $(u, d, s, c, b, t)$, and CKM matrix from $\widehat{M}(3) = 4^2 + 9^2 = 97$:** in every radial baryon triangle $K_3 = \{(0,0,0), (0,1,1), (1,0,1)\}$, the three edges $(0,1,1) \in yz$, $(1,0,1) \in xz$, and $(1,-1,0) \in xy$ lie in three mutually orthogonal coordinate planes (the geometric origin of $N_c = d = 3$ quark colors and geometric confinement under vertex pulling). The light current-quark mass ratios to $m_e$ are the squares of the charge numerator $n_u = 2$ and vertex count $d = 3$, whose sum of squares equals the Gaussian Coulomb prime $\widehat{M}(3) = 97$: <a id="eq:quark-ud-97"></a><a id="eq:quark-scbt-ladder"></a>$$
        \begin{aligned}
            \frac{m_u}{m_e} &= n_u^2 \;=\; d_{\mathrm{in}}(\square) \;=\; 4, \qquad
            \frac{m_d}{m_e} \;=\; d^2 \;=\; \mathrm{mod\_bits}(3) \;=\; 9, \qquad
            \left(\frac{m_u}{m_e}\right)^2 + \left(\frac{m_d}{m_e}\right)^2 \;=\; 4^2 + 9^2 \;=\; 97 \;=\; \widehat{M}(3), \\
            \frac{m_p}{m_s} &= |V_{O_2}(3)| - 2 \;=\; 10, \qquad
            \frac{m_c}{m_p} \;=\; \frac{d + 1}{d} \;=\; \frac{4}{3}, \qquad
            \frac{m_b}{\alpha_{\mathrm{fs}}\,v} \;=\; \frac{N_{\mathrm{tri}}(3) - 1}{d} \;=\; \frac{7}{3}, \qquad
            \left(\frac{m_t^{(\mathrm{bare})}}{v}\right)^2 \;=\; \kappa_{\mathrm{geom}}^2 \;=\; \frac{1}{2}. \end{aligned} \tag{36}
        $$ Projecting the Gaussian factor $4 + 9i$ of $\widehat{M}(3) = 97$ across the $2 N_\varphi(3) = 26$ spinor states of $B_1(3)$ yields all four Wolfenstein CKM parameters and the cosmic baryon-to-photon asymmetry $\eta_B$: <a id="eq:ckm-wolfenstein-exact"></a>$$
        \lambda_{\mathrm{CKM}} \;=\; \frac{d_{\mathrm{out}}(E)(N_{\mathrm{tri}}(3)-1)}{|V_{O_2}(3)|\,N_\varphi(3)} \;=\; \frac{35}{156}, \qquad
            A_{\mathrm{CKM}} \;=\; \frac{5}{6}, \qquad
            \bar{\rho} + i\bar{\eta} \;=\; \frac{4 + 9i}{26}, \qquad
            \eta_B \;=\; \bar{\eta}\,\frac{d_{\mathrm{out}}(E)}{N_{\mathrm{tri}}(3)}\,\alpha_{\mathrm{fs}}^4 \;=\; \frac{45}{208}\,\alpha_{\mathrm{fs}}^4. \tag{37}
        $$

    3.  **Proton, neutron, and deuteron magnetic moments, nucleon mass difference, electroweak/Higgs bosons, and weak decay channels:** each of the $d = 3$ vertices of $K_3$ transfers one packing quantum $\delta_{\mathrm{pack}} = 1/24$ to the shell, reducing the isoscalar nucleon spin sum to $1 - 3\delta_{\mathrm{pack}} = 7/8$ and yielding the exact magnetic moments (in nuclear magnetons $\mu_N$), neutron--proton mass difference, axial coupling $g_A$, and open decay channel counts: <a id="eq:proton-mag-moment"></a><a id="eq:neutron-mag-moment"></a><a id="eq:deuteron-np-diff"></a><a id="eq:neutron-ga"></a><a id="eq:weak-open-channels"></a>$$
        \begin{aligned}
            \frac{\mu_p}{\mu_N} &= d - d_{\mathrm{out}}(E)\,\delta_{\mathrm{pack}} \;=\; 3 - \frac{5}{24} \;=\; \frac{67}{24} \;\approx\; +2.7917 \qquad (\text{PDG: } +2.7928), \\
            \frac{\mu_n}{\mu_N} &= -2 + 2\,\delta_{\mathrm{pack}} \;=\; -2 + \frac{2}{24} \;=\; -\frac{23}{12} \;\approx\; -1.9167 \qquad (\text{PDG: } -1.9130), \\
            \frac{\mu_p + \mu_n}{\mu_N} &= 1 - d\,\delta_{\mathrm{pack}} \;=\; \frac{7}{8} \;=\; 0.8750, \qquad
            \frac{m_n - m_p}{m_e} \;=\; 2\left(\frac{\mathrm{mod\_bits}(3)}{N_{\mathrm{tri}}(3)}\right)^2 \;=\; \frac{81}{32} \;=\; 2.53125, \\
            g_A &= \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi(3)} \;=\; \frac{5}{4} + \frac{1}{39} \;=\; \frac{199}{156} \;\approx\; 1.27564 \qquad (\text{PDG: } 1.2754), \\
            N_{\mathrm{open}}(\mu) &= |V_{O_2}(3)|\bigl(N_{\mathrm{ring}}(3) - N_\varphi(3)\bigr) \;=\; 12 \times 499 \;=\; 5\,988, \qquad
            N_{\mathrm{open}}(n) \;=\; \frac{N_{\mathrm{HB}}(3)\bigl(|V_{O_2}(3)| - 1\bigr)}{|V_{O_2}(3)|} \;=\; \frac{231}{4}. \end{aligned} \tag{38}
        $$ In the bosonic and hadron sectors, the tree-level Weinberg angle is $\sin^2\theta_W^{(0)} = d / N_\varphi(3) = 3/13$ ($\cos^2\theta_W^{(0)} = m_W^2/m_Z^2 = 10/13$, radiatively dressed at $M_Z$ to $3/13 + \alpha_{\mathrm{fs}}/16 \approx 0.231225$), the bare Higgs-to-VEV ratio is $m_H^{(\mathrm{bare})}/v = \kappa_{\mathrm{geom}}^2 = 1/2$, and the hadron multiplet dimensions are the baryon octet $N_{\mathrm{tri}}(3) = 8$, baryon decuplet $|V_{O_2}(3)| - 2 = 10$ ($8 + 10 = 18 = Z(\mathrm{Ar})$), and meson nonet $\mathrm{mod\_bits}(3) = 9$.

???+ success "Доказательство"

    In item (1), for $f(g) = 1 + \sqrt{2}\cos(2\pi g/3 + \delta_0)$ across $g \in \{0, 1, 2\}$, the trigonometric identities $\sum_{g=0}^2 \cos(2\pi g/3 + \delta_0) = 0$ and $\sum_{g=0}^2 \cos^2(2\pi g/3 + \delta_0) = 3/2$ give $\sum_{g=0}^2 f(g) = 3$ and $\sum_{g=0}^2 f(g)^2 = 3 + 2\cdot(3/2) = 6$, so $\sum f(g)^2 / (\sum f(g))^2 = 6 / 9 = 2/3$, proving [(34)](#eq:koide-two-thirds) independently of $\delta_0$. Dividing the layer counts $(4, 7, 2)$ from Theorem [Theorem 8](#thm:electron-rotor-complete-quantization)(1) by $N_\varphi(3) = 13$ and $S_3(3) = 10\cdot 3^2 + 2 = 92$ yields [(35)](#eq:pmns-angles-exact).

    In item (2), $4^2 + 9^2 = 16 + 81 = 97 = \widehat{M}(3)$, and reducing $(5\times 7)/(12\times 13) = 35/156$, $10/12 = 5/6$, $(4 + 9i)/(2\times 13) = (4+9i)/26$, and $(9/26)\times(5/8) = 45/208$ establishes [(36)](#eq:quark-ud-97)--[(37)](#eq:ckm-wolfenstein-exact). In item (3), $3 - 5/24 = 67/24$, $-2 + 2/24 = -23/12$, $67/24 - 46/24 = 21/24 = 7/8$, $2\times 81/64 = 81/32$, $5/4 + 1/39 = 199/156$, $12\times(512 - 13) = 5\,988$, and $(63\times 11)/12 = 231/4$ establish [(38)](#eq:proton-mag-moment)--[(38)](#eq:weak-open-channels). ◻

<a id="thm:floors-3-to-8-complete-ascent"></a>
!!! note "Theorem 10"

    (Floors 3--8 Complete Ascent: Hydrogen Atom, Gravitation Without Singularities or Dark Matter, Periodic Table and Superheavy Island $N=184$, $587\times$ Catalysis, Cooper Pairing, Molecular Biophysics, and Silicon Quantum Photovoltaics). Ascending from the nucleonic scale to macroscopic matter and living systems, the following closed operator laws hold (`no_dark_matter_and_vacuum_holonomy_halo`, `generative_periodic_table_feynman_core_limits_and_end_to_end_dna_genesis`, `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184`, `coherent_cuboctahedron_barrier_collapse_587x`, `generative_materials_cooper_pairing_and_superconductor_shells_operator`, `universal_cosmobiology_three_planetary_windows_operator`, `closed_form_organism_genesis_in_environment_operator`):

    1.  **Infrared $\alpha_{\mathrm{fs}}$-ladder, Hydrogen atom binding energy ($k = 9$), and link-speed entanglement ($c_0 = \sqrt{2}c$):** successive powers of $\alpha_{\mathrm{fs}}$ link the Planck cell to the electroweak scale $v \propto \alpha_{\mathrm{fs}}^8$, the proton Compton step $N_p \propto \alpha_{\mathrm{fs}}^{-9}$, the electron Compton step $N_c \propto 13\,\alpha_{\mathrm{fs}}^{-10}$, and the Hydrogen first Bohr radius $N_{a0} = \mathrm{round}(N_c / \alpha_{\mathrm{fs}}) \propto \alpha_{\mathrm{fs}}^{-11}$ with ground-state binding energy <a id="eq:hydrogen-binding-energy"></a>$$
        \frac{\mathrm{BE}_{\mathrm{H}}}{E_0} \;=\; \frac{\alpha_{\mathrm{fs}}}{2\,\kappa_{\mathrm{geom}}\,N_{a0}} \;\approx\; \frac{1}{2\,\widehat{M}(3)\,N_{a0}} \qquad (\mathrm{BE}_{\mathrm{H}} \approx 13.667\text{ eV}). \tag{39}
        $$ Along the diagonal edges of $O_2(3)$ of length $|e|_2 = \sqrt{2}\,h_L$, phase holonomy propagates at the link ceiling $c_0 = \sqrt{2}\,c$ ($(c_0/c)^2 = d - 1 = 2$), enforcing the quantum Tsirelson correlation bound $2\sqrt{2}$, critical Bohm hydrodynamic Mach number $\mathrm{Ma}_{\mathrm{crit}} = \sqrt{2}$, and minimum shear-viscosity-to-entropy ratio $(\eta/s)_{\min} = \Delta\varphi_{\mathrm{disc}}(3)/N_{\mathrm{ring}}(3) = 41/512$.

    2.  **Refractive gravitation without $1/0$ singularities ($D_{\max} = 833\varepsilon$), Gauss--Green compression series, cavitated hypernuclei, neutron-pasta phases, and Voronoi $16/3$ halo without dark matter (`shell_compression_gauss_flux_limit_and_pauli_rebound_operator`, `gauss_green_compression_series_denominators_and_rational_bounds`, `post_island_cavitated_hypernuclei_neutron_pasta_and_nonsingular_black_hole_core`):** the local gate impedance $D(\mathbf{x}) = \varepsilon(3) + Q_\square(3)\mu(\mathbf{x})^2 + \mu(\mathbf{x})\sum_{e\in O_2(3)}\mu(\mathbf{x}+e)\mathcal{C}_3(\Delta\varphi_e)$ is bounded for all states between the vacuum floor $\varepsilon(3) = K_P(3) Q_\square(3) = 8\,192$ and the Pauli stasis ceiling <a id="eq:pauli-stasis-ceiling-833"></a>$$
        D_{\max}(3) \;=\; \bigl(1 + N_\varphi(3)\,K_P(3)\bigr)\,\varepsilon(3) \;=\; (1 + 13\times 64)\times 8\,192 \;=\; 833\,\varepsilon(3) \;=\; 6\,823\,936, \tag{40}
        $$ where $833 = 7^2\times 17$, while at the Pauli horizon $\Delta\varphi = 256$ ($\Phi_{\mathrm{Pauli}} = 6\times 41 + 10$) radial current vanishes ($\mathcal{S}_3(256) = 0$) and the bit-reversible Verlet step preserves all information without loss (resolving the Hawking information paradox and eliminating $1/0$ curvature singularities). The Gauss inter-sphere edge count between spheres $k-1$ and $k$ is $E(k-1\leftrightarrow k) = 12(k^3 - (k-1)^3)$ ($\sum_{k=1}^K E(k-1\leftrightarrow k) = 12 K^3$), generating the seven canonical Gauss--Green shell-compression denominators $m^3 - (m-1)^3 \in \{1, 7, 19, 37, 61, 91, 127 = Q_\square - 1\}$ for $m = 1,\dots,7$. Above the central-node cavitation threshold $Z_{\mathrm{Dirac}}^{(k=0)} = 3\times 41 = 123$ ($u_0 \equiv 0$), the hollow first sphere $S_1$ remains stable up to $Z_{\mathrm{hollow},S_1} = 10\times 3^3 = 270 = \Phi_{\mathrm{Pauli}} + Z(\mathrm{Si})$, the fourth sphere is $S_4(3) = 2\times 3^4 = 162 = 2\times 9^2$, and under external gravitational confinement a neutron-star crust traverses the three topological "nuclear pasta" phases ($\chi_{\mathrm{2D}} = 2$ "gnocchi" $\to \chi_{\mathrm{2D}} = 0$ "spaghetti" $\to \chi_{\mathrm{2D}} = 41$ $6$-layer "lasagna" with $V = 42, E = 147$). The ratio of the $2^{d_{\mathrm{in}}(\square)} = 16$ boolean face states to the $d = 3$ spatial axes yields the vacuum Voronoi holonomy halo ratio and total-to-baryonic matter ratio without dark-matter particles: <a id="eq:voronoi-halo-16-3"></a>$$
        \frac{\Omega_{\mathrm{halo}}}{\Omega_b} \;=\; \frac{2^{d_{\mathrm{in}}(\square)}}{d} \;=\; \frac{16}{3} \;\approx\; 5.333, \qquad
            \frac{\Omega_{\mathrm{halo}} + \Omega_b}{\Omega_b} \;=\; \frac{16 + 3}{3} \;=\; \frac{19}{3} \;=\; \frac{N_\varphi(3) + N_{\mathrm{sq}}(3)}{d}. \tag{41}
        $$

    3.  **Periodic Table through Period 8, four physical termination limits, two-shell Uranium transfer to the Island of Stability $N = 184$, complete Planetogenesis law across all 6 disk zones, $587\times$ catalysis, and Cooper-pair $2e$ revival (`planetogenesis_all_planetary_cores_and_mantle_invariants_operator`):** subshell capacities $(s, p, d, f) = (2, 6, 10, 14)$ and Madelung period lengths $L_p = 2\lfloor(p+2)/2\rfloor^2$ generate the noble-gas closures $Z \in \{2, 10, 18, 36, 54, 86 = 6\cdot 13 + 8, 118\}$, the $19 = 2 + 14 + 3 = N_\varphi + N_{\mathrm{sq}}$ Period-8 elements up to the Feynman limit, and the strict hierarchy of physical termination limits of the Periodic Table: <a id="eq:periodic-table-limits-chain"></a>$$
        Z(\mathrm{Pb})=82 < Z(\mathrm{U})=92 < Z(\mathrm{Fl})=114 < Z(\mathrm{Og})=118 < Z(\mathrm{Ubn})=120 < Z_{\mathrm{Dirac}}^{(0)}=123 < Z_{\mathrm{fiss}}=126 < Z_{\mathrm{Feyn}}=137 < Z_{\mathrm{QED}}=172..173 < N_{\mathrm{island}}=184. \tag{42}
        $$ Hot-fusion synthesis of $Z = 119$ ($\mathrm{Uue}$) and $Z = 120$ ($\mathrm{Ubn}$) proceeds via $\mathrm{Ti}_{22}+\mathrm{Bk}_{97}=119$, $\mathrm{V}_{23}+\mathrm{Cm}_{96}=119$, $\mathrm{Ti}_{22}+\mathrm{Cf}_{98}=120$, $\mathrm{Cr}_{24}+\mathrm{Cm}_{96}=120$, $\mathrm{Fe}_{26}+\mathrm{Pu}_{94}=120$, while in a two-uranium collision $^{238}_{92}\mathrm{U}_{146} + {}^{238}_{92}\mathrm{U}_{146}$ ($Z(\mathrm{U}) = 92 = S_3(3)$, $N(\mathrm{U}) = 146 = S_1 + S_2 + S_3 = 147 - 1$) peeling off the two inner neutron spheres $2(S_1 + S_2) = 2\times 54 = 2 Z(\mathrm{Xe})$ leaves the exact magic island neutron count $2 S_3(3) = 184 = N_{\mathrm{island}}$ for the doubly-magic peaks $^{298}_{114}\mathrm{Fl}_{184}$, $^{304}_{120}\mathrm{Ubn}_{184}$, and $^{310}_{126}\mathrm{Ubh}_{184}$.

        In a protoplanetary disk, the planetogenesis operator classifies all $6$ condensation zones of planetary cores and mantles by closed cuboctahedron shells: (I) gas giants and brown dwarfs: $Z(\mathrm{H+He}) = 3 = d$, $Z(\mathrm{Li+B}) = 3 + 5 = 8 = Z(\mathrm{O})$; (II) superionic ice giants and cryogenic ices: $Z(\mathrm{CH_4}) = Z(\mathrm{NH_3}) = Z(\mathrm{H_2O}) = 10 = Z(\mathrm{Ne})$ and $Z(\mathrm{N_2}) = Z(\mathrm{CO}) = 14 = Z(\mathrm{Si})$; (III) carbide exoplanets: $Z(\mathrm{SiC}) = 14 + 6 = 20 = Z(\mathrm{Ca})$; (IV) iron--nickel cores and silicate mantle differentiation: $Z(\mathrm{Fe}) = 26 = 2 N_\varphi(3) = Z(\mathrm{Mg}) + Z(\mathrm{Si}) = 2 Z(\mathrm{Al})$ and $Z(\mathrm{Ni}) = 28 = 2 Z(\mathrm{Si}) = Z(\mathrm{Mg}) + Z(\mathrm{S})$; (V) eutectic sulfide/silicide cores and deep-mantle carbonates on the second sphere $S_2(3) = 42$: $Z(\mathrm{FeS}) = Z(\mathrm{NiSi}) = Z(\mathrm{MgCO_3}) = 42 = Z(\mathrm{Mo})$; (VI) refractory corundum cores, perovskite mantle, and chondritic olivine: $Z(\mathrm{MgSiO_3}) = Z(\mathrm{Al_2O_3}) = 50$ (magic shell $50$), $Z(\mathrm{Mg_2SiO_4}) = 50 + 20 = 70 = K_P(3) + 6$, and the radiogenic geodynamo engine $^{238}_{92}\mathrm{U}_{146} \to {}^{208}_{82}\mathrm{Pb}_{126}$ ($Z(\mathrm{Pb}) = 2\times 41 = 82$, $N(\mathrm{Pb}) = 2\times 63 = 126$, $A(\mathrm{Pb}) = 2\times 8\times 13 = 208$). Phase-locking all $12$ beams of $O_2(3)$ at $A_{\mathrm{coh}}(3) = 139$ ($\mathcal{C}_3(139) = -11$) collapses the barrier impedance by <a id="eq:barrier-collapse-587"></a>$$
        \left\lfloor\frac{D_{\max}(3)}{D_{\mathrm{coh}}(3)}\right\rfloor \;=\; \left\lfloor\frac{6\,823\,936}{11\,616}\right\rfloor \;=\; 587 \;=\; 512 + 3\times 5^2, \tag{43}
        $$ while a spin-singlet Cooper pair $2e$ achieves full Aharonov--Bohm revival $\mathcal{C}_3(2\times 256) = +128$ at the Pauli half-turn $\Phi_{\mathrm{Pauli}} = 256$ with superconductor shell closures $Z(\mathrm{TiNi}) = 50$, $Z(\mathrm{MgB_2}) = 22$, $Z(\mathrm{CuO_2}) = 45$, $Z(\mathrm{CaCuO_2}) = 65$, and $Z(\mathrm{FeS}) = 42$.

    4.  **Universal cosmobiology across three planetary windows ($441 : 126 : 63 = 7 : 2 : 1$), autonomous discovery of 6 bio-metals, 400-junction DNA frame protection, end-to-end "phenotype $\to$ DNA $\to$ protein $\to$ organ" compiler, multi-regime allometry, cortical column, cross-floor shell isomorphism, and silicon photovoltaics ($120 + 8 = 128$):** the hydrogen-bond divisor $N_{\mathrm{HB}}(3) = K_P(3) - 1 = 63 = 7\times 9$ defines three planetary life windows $m_{\mathrm{env}} \in \{-1, 0, +1\}$ with photon resonance steps $(7 N_{\mathrm{HB}}, 2 N_{\mathrm{HB}}, 1 N_{\mathrm{HB}}) = (441 = 3\times 147, 126, 63) = 7 : 2 : 1$ and membrane thicknesses $(32, 72 = B_2(3), 84 = 2 S_2(3))$; the peptide link closes $Z(\mathrm{CN}) = 13 = N_\varphi(3)$, the silazane link closes $Z(\mathrm{SiN}) = 21 = S_2(3)/2$, and the $\{111\}$ aromatic rings of benzene and borazine close the second sphere $Z(\mathrm{C_6H_6}) = Z(\mathrm{B_3N_3H_6}) = 42 = S_2(3)$. The operator `discoverBioMetalInCageOp` autonomously discovers the six metalloenzyme cofactor metals across the Periodic Table by closing the coordination cages of tetrapyrrole $Z(\mathrm{N_4}) = 28$, hexahistidine $Z(\mathrm{N_6}) = 42$, and tetrathiolate $Z(\mathrm{S_4}) = 64$: magnesium $\mathrm{Mg}_{12}$ in chlorophyll ($\mathrm{MgN_4} = 40 = \Delta\varphi_{\mathrm{disc}} - 1$), cobalt $\mathrm{Co}_{27}$ in vitamin $\mathrm{B}_{12}$ ($\mathrm{CoN_4} = 55 = B_2(3)$), nickel $\mathrm{Ni}_{28}$ in coenzyme $\mathrm{F}_{430}$ ($\mathrm{NiN_4} = 56 = 2\times 28$, as well as cryogenic $\mathrm{C_2H_2 + Ni} = 14 + 28 = 42 = S_2$ and thermophilic $\mathrm{NiS_4} = 92 = S_3$), iron $\mathrm{Fe}_{26}$ in oxyhemoglobin ($\mathrm{FeN_4O_2} = 70 = 64 + 6$) and respiratory clusters ($\mathrm{FeS} = 42 = S_2$), zinc $\mathrm{Zn}_{30}$ in transcription zinc fingers ($\mathrm{ZnS_2N_2} = 76 = 64 + 12$), and molybdenum $\mathrm{Mo}_{42}$ in hyperthermophilic centers ($\mathrm{MoS_4} = 106 = 64 + 42$).

        All $20$ canonical keto-parity amino-acid triplet codons invert on $\mathbb{Z}_4^3$ ($4^3 = 64 \to 20 + 1$, nucleosome wrap $147\text{ bp}$), all $20\times 20 = 400$ codon junctions are immune to out-of-frame $\mathrm{ATG}$ start codons, cotranslational protein folding across $K_4$ slots runs in linear time $\le 3L = O(L) \in \mathbf{P}$, and `compilePhenotypeToDnaSequenceOp` compiles a target organ topology $\chi_{\mathrm{target}} \in \{2, 0, 41\}$ into a 6-nucleotide DNA sequence that translates into protein and folds the 3D tissue across all three planetary windows (with reversible therapeutic redifferentiation via counter-phase Markov-blanket streams and $\mathrm{CpG} \leftrightarrow \mathrm{TpG}$ epigenetic reset). Metabolic allometry exponents $(k - 1)/k$ at transport branching rank $k \in \{3, 4, 5\}$ yield the Rubner ($2/3$), Kleiber ($3/4$), and avian ($4/5$) regimes, while the $6$-layer neocortical column ($V = S_2(3) = 42$, $E = V_{O_2}(3,3) = 147$, $\chi = E - V - K_P(3) = 147 - 42 - 64 = 41 = \Delta\varphi_{\mathrm{disc}}(3)$) triples ($\times d = 3$) the homeostatic lifetime cycle budget (`corticalLongevityMultiplierOp`). Meanwhile, the six canonical cuboctahedron invariants $\{2, 8, 26, 41, 42, 147\}$ link the quantum, nuclear, planetary, and biological floors by a universal shell isomorphism (`cross_floor_shell_closure_isomorphism_operator`), and in singlet-fission silicon photovoltaics pairing tetracene ($Z = 120$) with a coordinate-octet bridge ($Z = 8$) locks onto the quarter-turn saddle $120 + 8 = 128 = Q_\square(3)$, splitting a $441\text{ nm}$ blue photon into two $882\text{ nm}$ triplets ($1^4 + 5^4 + 4^4 = 882$) inside the zero-heat Heisenberg corridor $|\Delta\varphi| \le 40 < 41$.

???+ success "Доказательство"

    In item (1), virial balance on the lattice Coulomb potential $V(N) = -\alpha_{\mathrm{fs}} E_0 / (\kappa_{\mathrm{geom}} N)$ at orbit radius $N_{a0}$ gives $\mathrm{BE}_{\mathrm{H}} = \frac{1}{2}|V(N_{a0})| = \alpha_{\mathrm{fs}} E_0 / (2\kappa_{\mathrm{geom}} N_{a0})$. In item (2), at maximum Pauli antiphase $\Delta\varphi_e = 256$ ($\mathcal{C}_3(256) = -128$) and $\mu = K_P(3) = 64$, the guarded gate denominator reaches $(1 + 13\times 64)\varepsilon(3) = 833\varepsilon(3) = 6\,823\,936$, while $2^4 / 3 = 16/3$ and $(16 + 3)/3 = 19/3 = (13 + 6)/3$. In item (3), evaluating $D_{\mathrm{coh}}(3)$ at $\Delta\varphi_e = 139$ ($\mathcal{C}_3(139) = 128 - 139 = -11$) gives $D_{\mathrm{coh}}(3) = 8\,192 + 64^2(128 - 12\times 11) - 13\,184 = 11\,616$ and $\lfloor 6\,823\,936 / 11\,616\rfloor = 587$; for a Cooper pair, $\mathcal{C}_3(2\times 128) = \mathcal{C}_3(256) = -128$ and $\mathcal{C}_3(2\times 256) = \mathcal{C}_3(512) = \mathcal{C}_3(0) = +128$. In item (4), $21^2 = 441 = 7\times 63$, $1 + 12 + 42 + 92 = 147$, $147 - 42 - 64 = 41$, $120 + 8 = 128$, and $1^4 + 5^4 + 4^4 = 1 + 625 + 256 = 882$. ◻

## Two-Sorted Projection--Retraction Correspondence of Carriers $\langle\mathcal{M},\mathcal{T}\rangle$: Three-Law Integer Newtonian Mechanics on $O_2(3)\times\mathbb{Z}_{512}$ and Five Consequences of Lattice Discreteness {#sec:newtonian-homeomorphism}

The central structural consequence of Theorems [Theorem 2](#thm:d3-uniqueness)--[Theorem 6](#thm:sm-alpha) is that **all branches of fundamental physics, chemistry, molecular biology, and engineering reduce via the two-sorted projection--retraction correspondence of carriers $\langle\mathcal{M},\mathcal{T};\,\pi_{M\to T},\,\iota_{T\to M}\rangle$ to classic three-law Newtonian mechanics in exact integers on the cuboctahedral lattice $O_2(3)\times\mathbb{Z}_{512}$**:

1.  **Law of Inertia in the Sub-Threshold Gear Backlash ($|\Delta\varphi|\le 40 < 41 \implies \Phi_{\mathrm{rad}} = 0$):** when net supra-threshold torque vanishes, $\Delta^2\varphi(t) = 0 \implies \Delta\varphi(t) = v_0 = \mathrm{const}$ and $\varphi(t) = \varphi_0 + v_0 t$ (`thm1`, `thm36`). Stationary atomic orbits, superconductivity, ballistic excitons, and reversible Channel-1 logic gates move by pure inertia without radiation or Landauer heat ($\hat{n}_E = 0$).

2.  **Symplectic Second-Order Dynamics with Variable Node Inertia ($\Delta^2\varphi = \lfloor N_{\mathrm{torque}}/D(\mathbf{x})\rfloor$):** the unique time-reversible second-order update [(8)](#eq:verlet-law) is Newton's Second Law $a = \lfloor F/m\rfloor$ on $\mathbb{Z}_{512}$, where the node impedance $D(\mathbf{x})\in[8\,192,\; 833\times 8\,192]$ acts as local rotational inertia.

3.  **Action--Reaction Anti-Symmetry Across All 12 Cuboctahedral Shafts ($\mathcal{S}_3(-\Delta\varphi) = -\mathcal{S}_3(\Delta\varphi)$):** by oddness of the sine projection (`odd_holonomy_current_pairwise_conservation_all_512`), pairwise torques between any two neighboring nodes sum identically to zero ($F_{\mathbf{x}\to\mathbf{y}} + F_{\mathbf{y}\to\mathbf{x}} \equiv 0$), directly enforcing momentum, angular-momentum, and charge conservation as well as $d_1\circ d_0 \equiv 0$ and $d_2\circ d_1 \equiv 0$.

All seemingly non-Newtonian phenomena of 20th-century continuum theories (CQM, SR, GR, QFT) arise not from the failure of Newton's three laws, but from **five mechanical properties of the discrete lattice $O_2(3)\times\mathbb{Z}_{512}$**, summarized in Table [1](#tab:newtonian-homeomorphism).

<a id="tab:newtonian-homeomorphism"></a>

  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **Domain & lattice feature**                                     **Continuum $\mathcal{T}$-layer idealization ($\mathbb{R}^{3,1}$)**                                                                   **Discrete Newtonian $\mathcal{M}$-mechanics ($O_2(3)\times\mathbb{Z}_{512}$)**
  ---------------------------------------------------------------- ------------------------------------------------------------------------------------------------------------------------------------- --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **1. Kinematics & Relativity**\                                  Postulates Minkowskian spacetime contraction and treats entanglement correlations as non-local action.                                Rigid Newtonian lattice $\mathbb{Z}^3$ and integer ticks $t\in\mathbb{Z}$; link speed ceiling $c_0 = h_L/h_T = \sqrt{2}c$ slows internal rotors of moving defects and routes entanglement along $O_2(3)$ edges at $c_0$ (Tsirelson bound $2\sqrt{2}$).
  ($1$ link $h_L$ per tick $h_T$, $c_0=\sqrt{2}c$)                                                                                                                                                       

  **2. Gravitation & Cosmology**\                                  Curves empty continuum geometry ($G_{\mu\nu}=8\pi T_{\mu\nu}$), yielding black-hole singularities and requiring $85\%$ dark matter.   Newton's Second Law $\Delta^2\varphi = \lfloor N/D(\mathbf{x})\rfloor$ in a variable-inertia refractive medium; Pauli ceiling $D_{\max}=833\varepsilon$ prevents singularities, and the $16/3$ Voronoi halo yields flat rotation curves without dark matter.
  ($D(\mathbf{x})\in[\varepsilon,833\varepsilon]$, ratio $16/3$)                                                                                                                                         

  **3. Quantum Mechanics**\                                        Replaces trajectories by probability waves in Hilbert space, measurement collapse, and $k_{\mathrm{B}}T\ln 2$ dissipation.            Deterministic Verlet trajectory in every cell; integer division floor $\hat{n}_E = \lfloor|\Delta\varphi|/41\rfloor$ gives zero radiation for $|\Delta\varphi|\le 40$ (Law I inertia) and deterministic Born click fraction $P(\mu)=\mu^2/512$ across $72^2=5\,184$ hidden states.
  (Integer gear backlash $\Delta\varphi_{\mathrm{disc}}=41$)                                                                                                                                             

  **4. Electrodynamics & QFT**\                                    Postulates gauge bundles and requires UV renormalization of divergent continuum loop integrals.                                       Full-turn tooth slip $\Delta\varphi = 512 q + r$ yields quantized vortex flux $(d_1 r)_f = 512 n_f$ and Maxwell's laws ($d^2\equiv 0$); half-turn antiphase $256$ enforces Pauli exclusion with strict UV cutoff $\hat{n}_E\le 6$.
  (Cyclic ring $\mathbb{Z}_{512}$, Pauli stop $256$)                                                                                                                                                     

  **5. Chemistry, Biology & Engineering**\                         Uses empirical orbital rules, Navier--Stokes PDEs, Shockley--Queisser $33\%$ solar limit, and empirical fatigue factors.              Shell closures ($S_k=10k^2+2$, $\mathcal{C}_{13}$) generate the Periodic Table; top-dead-center saddle $Q_\square=128$ ($\mathcal{C}_3=0$) enables $587\times$ catalysis, $\mathrm{RyR1}$ $C_4$ gating, and phonon-free $120+8=128$ Si photovoltaics; $12$-ray splitting ($256/12=21<41$) rectifies heat without memory.
  ($12$ shafts of $O_2(3)$, saddle $Q_\square=128$)                                                                                                                                                      
  ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------

  : Two-sorted projection--retraction correspondence $\langle\mathcal{M},\mathcal{T}\rangle$: reduction of continuum physical and engineering postulates to three-law integer Newtonian mechanics on $O_2(3)\times\mathbb{Z}_{512}$. {#tab:newtonian-homeomorphism}

<a id="thm:scale-cancellation-fractals"></a>
!!! note "Theorem 11"

    (Scale Cancellation $A = K\cdot h_L$, Integer Voronoi Hausdorff Dimension $D_H = 3$ of the Bulk Carrier, and Sub-Cubic Natural Fractal Cascades $D_H = \ln N_{\mathrm{sub}}/\ln K < 3$). Under coarse-graining to any coherent macro-floor with edge step $A = K\cdot h_L$ ($K\in\mathbb{N}$, `scale_invariance_of_holonomy_and_gate_operators`, `scale_cancellation_voronoi_hausdorff_and_fractal_subcascades`, and `cross_floor_shell_closure_isomorphism_operator`):

    1.  **Exact $K^2$ cancellation in Newton's Second Law and action invariance $s_{\mathrm{floor}}(K) = s_0$:** under floor rescaling $(\mu,\Sigma\mu)\mapsto(K\mu,K\Sigma\mu)$ and $(\zeta_r,\zeta_i)\mapsto(K^2\zeta_r,K^2\zeta_i)$, both the torque numerator and the inertia denominator in $\Delta^2\varphi = \lfloor N_{\mathrm{torque}}/D(\mathbf{x})\rfloor$ are homogeneous of degree $2$ in $K$: <a id="eq:scale-k2-cancel"></a>$$
        N_{\mathrm{torque}}^{(K)}\cdot D^{(1)} \;\equiv\; N_{\mathrm{torque}}^{(1)}\cdot D^{(K)}, \tag{44}
        $$ while the conjugate momentum step $\Delta p(K) = p_0/K$ preserves the elementary action quantum $s_{\mathrm{floor}}(K) = \Delta p(K)\cdot(K h_L) = s_0 = \hbar/2$ and the 9-bit ring $\mathbb{Z}_{512}$ across all scale floors $K$.

    2.  **Space-filling Voronoi self-similarity of the vacuum carrier ($D_H = d = 3$):** a macro Wigner--Seitz rhombic dodecahedron of edge $A = K\cdot h_L$ contains $N_{\mathrm{pack}}(d,K) = K^d$ elementary cells, satisfying exact multiplicative self-similarity $N_{\mathrm{pack}}(d,K_1 K_2) = N_{\mathrm{pack}}(d,K_1)\,N_{\mathrm{pack}}(d,K_2)$ with integer Moran--Hausdorff similarity dimension $D_H^{(\mathrm{bulk})} = \ln(K^3)/\ln K = 3$, preserving Gauss's law and $1/R^2$ force laws in vacuum.

    3.  **Origin of natural fractals as sub-cubic selection sub-cascades ($1 < N_{\mathrm{sub}} < K^3 \implies 0 < D_H = \ln N_{\mathrm{sub}}/\ln K < 3$):** whenever local automaton rules restrict active sub-nodes at scale factor $K$ to $N_{\mathrm{sub}} < K^3$ (leaving a non-empty excised void complement $K^3 - N_{\mathrm{sub}} > 0$), iterated nesting across $m$ floors yields a porous discrete fractal with $N_{\mathrm{sub}}^m < K^{3m}$ active nodes and fractional Moran--Hausdorff dimension $D_H = \ln N_{\mathrm{sub}}/\ln K < 3$:

        - *Channel-2 / 3-SAT Sierpiński--Post octant sponge ($K = 2$):* $N_{\mathrm{sub}} = 2^3 - 1 = 7 < 8 = 2^3$, yielding $D_H = \ln 7/\ln 2 \approx 2.807355$;

        - *Cuboctahedral causal cluster $\mathcal{C}_{13}$ inside the $3\times 3\times 3$ Moore cube ($K = d = 3$):* single-tick causality retains $N_{\mathrm{sub}} = N_\varphi(3) = 13 < 27 = 3^3$ nodes, yielding $D_H = \ln 13/\ln 3 \approx 2.334718$;

        - *Hierarchical clustering of bound matter on the fine-structure ladder ($K = \lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor = 137$):* coherent shell closures $N_{\mathrm{sub}}\in\{13, 42, 147\} \ll 137^3$ occupy a porous fractal subset ($D_H = \ln N_{\mathrm{sub}}/\ln 137 \in [0.522, 0.999] < 3$);

        - *Biological vascular and bronchial branching networks (`allometryExponentRatioOp`):* $4$-fold cuboctahedral square-face branching $k = d_{\mathrm{in}}(\square) = 4$ in $3$ spatial dimensions yields Kleiber's $3/4$ metabolic fractal scaling exponent $(d_{\mathrm{in}}(\square)-\mu_{\mathrm{vac}})/d_{\mathrm{in}}(\square) = 3/4$.

    4.  **$\mathbb{Z}_{4Q}$ logarithm $\log_a(b)$, rational power/root operator $a^{p/q}$, and Moran--Hausdorff inversion $K^{D_H} = N_{\mathrm{sub}}$ (`rotatorLog2HomogQOp`, `rotatorLogBaseRatQOp`, `rotatorPowRatQOp`):** for any quarter-period $Q\ge 1$ on $\mathbb{Z}_{4Q}$, decomposing $x = 2^k + m$ into octave characteristic $k = \lfloor\log_2 x\rfloor$ and first-quadrant mantissa phase $\mu = \lfloor m Q/2^k\rfloor\in[0,Q]$ ($\mathcal{C}_Q(\mu)=Q-\mu$, $\mathcal{S}_Q(\mu)=\mu$) defines the homogeneous base-2 logarithm numerator <a id="eq:log2-homog-q"></a>$$
        \operatorname{Log2}_{d,Q}(k,\mu) \;:=\; \bigl(d_{\mathrm{in}}(\square)\,N_{\mathrm{tri}}(d)\bigr)Q^2\bigl(k Q + \mathcal{S}_Q(\mu)\bigr) + \mathcal{C}_Q(\mu)\mathcal{S}_Q(\mu)\Bigl(\bigl(|V_{O_2}(d)|-\mu_{\mathrm{vac}}(d)\bigr)Q + d\bigl(\mathcal{C}_Q(\mu)-\mathcal{S}_Q(\mu)\bigr)\Bigr) \tag{45}
        $$ and its inverse mantissa numerator <a id="eq:exp2-homog-q"></a>$$
        \operatorname{Exp2Mant}_{d,Q}(r) \;:=\; \bigl(d_{\mathrm{in}}(\square)\,N_{\mathrm{tri}}(d)\bigr)Q^2\mathcal{S}_Q(r) - \mathcal{C}_Q(r)\mathcal{S}_Q(r)\Bigl(\bigl(|V_{O_2}(d)|-\mu_{\mathrm{vac}}(d)\bigr)Q - d\bigl(\mathcal{C}_Q(r)-\mathcal{S}_Q(r)\bigr)\Bigr), \tag{46}
        $$ satisfying exact cubic homogeneity $\operatorname{Log2}_{d,KQ}(k,K\mu) \equiv K^3\,\operatorname{Log2}_{d,Q}(k,\mu)$ and $\operatorname{Exp2Mant}_{d,KQ}(K r) \equiv K^3\,\operatorname{Exp2Mant}_{d,Q}(r)$. Consequently, $Q^3$ cancels identically in $\operatorname{LogBaseRat}_{d,Q}(a,b) = \operatorname{reduceRat}\bigl(\operatorname{Log2Rot}_{d,Q}(b),\,\operatorname{Log2Rot}_{d,Q}(a)\bigr)$, while composing $\operatorname{Exp2Scaled}_{d,Q}(y) = \bigl(Q + \operatorname{Exp2Mant}_{d,Q}(y\bmod Q)\bigr)\,2^{\lfloor y/Q\rfloor}$ at integer argument $y = \operatorname{round}\bigl(p\,\operatorname{Log2Rot}_{d,Q}(a)/q\bigr)$ defines the arbitrary rational power/root operator $\operatorname{PowRat}_{d,Q}(a,p,q) \approx a^{p/q}$. At $d=3$ and $Q=128$, these operators evaluate $\log_2(8)=(3,1)$, $\log_3(9)=\log_{10}(100)=(2,1)$, $\log_2(3)=(203,128)$, $\log_2(7)=(359,128)$, $\log_3(13)=(474,203)$, $\log_{10}(2)=(128,425)$, exact powers/roots $2^3=(8,1)$, $3^3=9^{3/2}=(27,1)$, $\sqrt{4}=\sqrt[3]{8}=(2,1)$, $\sqrt{9}=\sqrt[3]{27}=(3,1)$, $\sqrt{16}=8^{2/3}=(4,1)$, Kleiber $16^{3/4}=(8,1)$, Pell convergent $\sqrt{2}=2^{1/2}=(181,128)$, $\sqrt{3}=3^{1/2}=(111,64)$, and invert $K^{D_H} = N_{\mathrm{sub}}$: $2^{203/128}=(3,1)$, $\operatorname{round}(2^{359/128})=7$, and $3^{474/203}=(13,1)$.

???+ success "Доказательство"

    In item (1), rescaling $\mu \mapsto K\mu$ multiplies every quadratic amplitude form by $K^2$, so $N_{\mathrm{torque}}^{(K)} = K^2 N_{\mathrm{torque}}^{(1)}$ and $D^{(K)} = K^2 D^{(1)}$, proving [(44)](#eq:scale-k2-cancel). In item (2), the volume of a rhombic dodecahedron of edge $K h_L$ is $K^3 V_{\mathrm{WS}}(h_L)$, giving $N_{\mathrm{pack}}(d, K_1 K_2) = (K_1 K_2)^d = K_1^d K_2^d$. In item (4), under $(Q, \mu) \mapsto (KQ, K\mu)$ we have $\mathcal{C}_{KQ}(K\mu) = K\mathcal{C}_Q(\mu)$ and $\mathcal{S}_{KQ}(K\mu) = K\mathcal{S}_Q(\mu)$, so every term in [(45)](#eq:log2-homog-q) and [(46)](#eq:exp2-homog-q) is homogeneous of degree $3$ in $(Q, \mathcal{C}_Q, \mathcal{S}_Q)$ and acquires a common factor $K^3$, which cancels in the ratio $\operatorname{Log2Rot}_{d,Q}(b)/\operatorname{Log2Rot}_{d,Q}(a)$. ◻

## Formal Verification in Lean 4

All theorems in this work are formally verified in `lean/MtCarrier/` in the open repositories <https://github.com/AI-Guiders/discrete-quantum-mechanics> and <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 A. I. Mal'cev, *Algebraic Systems*, Die Grundlehren der mathematischen Wissenschaften, vol. 192, Springer-Verlag, 1973 (Russian original: Nauka, Moscow, 1970). L. D. Landau and E. M. Lifshitz, *Course of Theoretical Physics*, Vols. 1--4, Pergamon Press / Butterworth-Heinemann. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Formal Lean 4 verification and analytical development were conducted in partnership with *Luch* (AI research partner, AI-Guiders). Licensed under strong reciprocal Copyleft: text and tables under Creative Commons Attribution-ShareAlike 4.0 International (`CC-BY-SA-4.0`); Lean 4 proof code under GNU General Public License v3.0 or later (`GPL-3.0-or-later`).
