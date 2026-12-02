# **Model-Theoretic Termination of the Physical Approximation Chain $T \to \{M_n\}$, Bilateral Closure $\langle\mathcal{M},\mathcal{T}\rangle$, and the Gödel–Tarski Necessity of Experimental Arbitration in Lean 4**

!!! abstract "Аннотация / Abstract"

    Historically, theoretical physics has evolved as an open-ended sequence of increasingly refined mathematical models $T \to M_1 \to M_2 \to \dots$ approximating the continuum of observable trajectories and fields $\mathcal{T}$. Whenever a unified framework reproduces known constants and dynamical laws across multiple scales, it faces a legitimate epistemological objection: why should any particular model $M_*$ be a terminal limit rather than merely another transient step in an infinite regression? In this paper, we resolve this question rigorously using A. I. Mal’cev’s theory of two-sorted algebraic systems $\langle\mathcal{M},\mathcal{T}\rangle$, F. W. Lawvere’s fixed-point theorem, and the Gödel–Tarski incompleteness and undefinability theorems. First, we prove that in the absence of external memory, the requirement of self-closed $d$-dimensional Boolean and matrix representation ($1 + 2^d = d^2 \implies d = 3,\ \mathcal{M} = \mathbb{Z}_{512}$ on the cuboctahedral shell $O_2(3)$) makes $\mathcal{M}$ a strict terminal object ($\lim_{n\to\infty} M_n = \mathcal{M}$): once a model achieves $1:1$ bit-level isomorphism with the carrier register $\mathcal{M}$, no “more accurate” model $M_{*+1}$ can exist because any sub-tick refinement either violates $\mathrm{SL}_2(\mathbb{Z})$ integrality or identically annihilates in the cochain kernel $d_1\circ d_0 \equiv 0$. Second, we establish the constructive bilateral closure $\mathcal{M} \rightleftarrows \mathcal{T}$ (`0 Classical.choice`): Archimedean cuboctahedral shells $S_k(3) = 10k^2 + 2$ and piecewise-linear rotator trajectories converge to Riemann integrals and Continuous Quantum Mechanics (CQM) on $\mathcal{T} = [0,1]\cong\mathbb{R}$, while Weierstrass stereographic lifting embeds all Diophantine triples $A+B=C\in\mathbb{Z}^3$ back into Quadrant I $[0,128]\subset\mathbb{Z}_{512}$ with invariant $C\Delta_{\mathrm{rot}} - w I_{\mathrm{rot}} \equiv 128$. Third, we prove a sharp complementarity between constructive consistency and Gödelian incompleteness: while exhibiting the explicit finite carrier $\mathcal{M}$ makes internal mathematical contradictions impossible, Post functional completeness (`thm4`) implies by Gödel’s Second Incompleteness Theorem and Tarski’s Undefinability Theorem that $\langle\mathcal{M},\mathcal{T}\rangle$ cannot syntactically certify its own semantic identity with physical nature. Therefore, at the limit $\lim M_n = \mathcal{M}$, direct laboratory experiment becomes not an ad hoc supplement, but the unique Gödel–Tarski semantic oracle capable of arbitrating physical truth.

## Introduction: Why the Chain of Physical Models $T \to \{M_n\}$ Must Have a Limit {#sec:intro}

Across the history of natural science, empirical observations on the continuum sort $\mathcal{T}$ (trajectories, spectra, currents, and thermodynamic fluxes) have been modeled by a hierarchy of successive theoretical frameworks:

<a id="eq:model-chain"></a>

$$
\begin{aligned}
 \mathcal{T} &\;\longrightarrow\; M_1 \text{ (Newtonian mechanics)} \;\longrightarrow\; M_2 \text{ (Maxwell electrodynamics)} \\
 &\;\longrightarrow\; M_3 \text{ (CQM / QED)} \;\longrightarrow\; M_4 \text{ (Standard Model)} \;\longrightarrow\; \dots \;\longrightarrow\; \mathcal{M} \text{ (DQM)}.
 \end{aligned} \tag{1}
$$

Here we denote standard Schrödinger–Dirac quantum mechanics on the continuous space-time manifold by **Continuous Quantum Mechanics (CQM)**, to emphasize that although it describes discrete quanta, its differential operators and wavefunctions $\psi\in L^2(\mathbb{R}^3,\mathbb{C})$ reside entirely on the continuous sort $\mathcal{T}$.

As long as physical models assume that an elementary volume of space stores real numbers $x\in\mathbb{R}$ of infinite bit depth (requiring an idealized external memory tape outside the universe), the chain [(1)](#eq:model-chain) cannot terminate: every finite model $M_n$ has lower informational capacity than the postulated continuum, permitting an endless succession of refinements $M_{n+1}$ with additional free parameters and renormalization cutoffs.

Conversely, if the universe possesses no external memory tape, any elementary causal cell can hold only a finite number of internal states. A fundamental model-theoretic question then arises:

> *Under what necessary and sufficient conditions does the approximation chain $T \to \{M_n\}$ converge to a strict terminal limit $\lim_{n\to\infty} M_n = \mathcal{M}$, and what is the epistemological status of formal proof versus laboratory experiment once that limit is reached?*

## Terminal Isomorphism $\lim_{n\to\infty} M_n = \mathcal{M}$ and the Impossibility of Sub-Carrier Refinement {#sec:terminal-limit}

Following A. I. Mal’cev \[[Malcev1973](#bib:Malcev1973)\], let $\langle\mathcal{M},\mathcal{T};\,\pi_{M\to T},\,\iota_{T\to M}\rangle$ be a two-sorted algebraic system in which the discrete sort $\mathcal{M}$ is the countable inductive tower of stage carriers $\mathbb{Z}_{4Q}$ ($Q = K\cdot Q_\square(3)$ across all scale factors $K\ge 1$ and winding quotients $q\in\mathbb{Z}$ on the causal lattice $\mathbb{Z}^d$, whose elementary single-turn cell at $K=1$ is the 9-bit local quotient register $\mathbb{Z}_{512}$ on $O_2(3)$), and the continuous sort $\mathcal{T}$ is the carrier of Euclidean circle/line trajectories and integral observables, linked across every scale $Q\in\mathbb{Z}_{\ge 1}$ by the bilateral Weierstrass stereographic equivalence $\pi_{M\to T} \leftrightarrow \iota_{T\to M}$ ($X^2+Y^2=R^2,\ R+Y=Q^2,\ Q^2\pm X = 2Q(\mathcal{C}_Q,\mathcal{S}_Q)$).

<a id="thm:model-chain-termination"></a>
!!! note "Theorem 1 (Termination of the model chain $\lim_{n\to\infty} M_n = \mathcal{M}$ and impossibility of)"

    Let $\{M_n\}_{n\ge 1}$ be a sequence of finite-state physical models approximating the causal dynamics of an autonomous $d$-dimensional medium without external memory. Then:

    1.  **Unique self-closed carrier register ($d=3,\ \mathcal{M}=\mathbb{Z}_{512},\ O_2(3)$):** the requirement that the local register accommodate all $2^d$ Boolean corner modes of the elementary $d$-cube plus 1 parity/carry bit within the $d\times d$ spatial coupling matrix without overflow imposes the Catalan register equation

        <a id="eq:catalan-closure"></a>

        $$
        1 + 2^d \;=\; d^2, \tag{2}
        $$

        whose unique non-trivial solution is $d = 3$, yielding $\mathrm{mod\_bits}(3) = 9$, the finite ring $\mathcal{M} = \mathbb{Z}_{512}$ ($|\mathcal{M}| = 2^9 = 512$), and the unique isotropic integer coordination shell $O_2(3) = \{e\in\{-1,0,1\}^3: \|e\|_2^2 = 2\}$ of $|O_2(3)| = 12$ rays ($\sum_{e\in O_2(3)} e_i e_j = 4\delta_{ij}$);

    2.  **Fixed-point closure of the modeling observer ($\mathcal{M} \to \text{Observer} \to \mathcal{T} \to \mathcal{M}$):** by Post’s functional completeness theorem on the rotator gates (`thm4` in ), the carrier $\mathcal{M} = (\mathbb{Z}_{512}, O_2(3))$ is computationally universal for all finite-state automata. Consequently, any finite observer or formal verification engine situated inside the universe is itself an internal sub-configuration of $\mathcal{M}$;

    3.  **Impossibility of a strictly finer model $M_{*+1}$ once $M_* \cong \mathcal{M}$:** suppose a model $M_*$ achieves $1:1$ bit-level isomorphism with the carrier $\mathcal{M} = (\mathbb{Z}_{512}, O_2(3))$. Any hypothetical “more accurate” model $M_{*+1}$ attempting to subdivide a single phase tick $\delta\varphi = 1\in\mathbb{Z}_{512}$ via a surjective homomorphism $\pi: M_{*+1} \twoheadrightarrow \mathcal{M}$ with non-trivial kernel $\ker\pi \ne \{0\}$ produces zero observable refinement on $\mathcal{T}$:

        -   any sub-integer perturbation of the cross-stage transition matrices $\widetilde{P}_k = I_2 \pm k N_0$ ($N_0^2 = 0$) violates $\mathrm{SL}_2(\mathbb{Z})$ lattice integrality (`thm6`);

        -   any internal gauge or sub-threshold phase fluctuation $\delta\chi \in \operatorname{im} d_0$ ($\text{rank } d_0 = 12$, 71 hidden internal phase bits per cuboctahedral cluster) is identically annihilated by the coboundary operator $d_1\circ d_0 \equiv 0$ (`thm5`), yielding zero field flux and zero Born detector clicks ($\hat{n}_E(\Phi) = \lfloor|\Phi|/41\rfloor = 0$ for all $|\Phi|\le 40 < 41$).

        Thus $\ker\pi$ is physically unobservable, and $\lim_{n\to\infty} M_n = \mathcal{M}$ terminates at the $1:1$ carrier isomorphism: *one cannot model a discrete reality more accurately than the elementary register of reality itself*.

## Bilateral Closure $\mathcal{M} \rightleftarrows \mathcal{T}$ and Constructive Impossibility of Contradiction {#sec:bilateral-closure}

<a id="thm:bilateral-closure"></a>
!!! note "Theorem 2 (Bilateral model-theoretic closure $\mathcal{M} \rightleftarrows \mathcal{T}$ and constructive)"

    In the two-sorted structure $\langle\mathcal{M},\mathcal{T}\rangle$ verified in (`thm1`–`thm16`):

    1.  **Forward continuum projection $\mathcal{M} \to \mathcal{T}$ (`thm1`–`thm3`):** the Gray-coded piecewise-linear rotator $(\mathcal{C}_3,\mathcal{S}_3): \mathbb{Z}_{512}\to[-128,128]^2$ possesses a constant discrete Wronskian $\mathcal{W}_3(\varphi) \equiv 128 = Q_\square(3)$ and exact integer Fresnel, Jacobi, Dirichlet, Parseval, and Bessel integrals. Under the rational Weierstrass lift $(\cos\theta,\sin\theta) = \bigl(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\bigr)$ ($W\equiv 2$) and Archimedean cuboctahedral layer summation $S_k(3) = 10k^2 + 2$, discrete sums on $\mathcal{M}$ converge at rate $O(1/N^2)$ to continuum Riemann integrals and the differential equations of CQM and Maxwell electrodynamics on $\mathcal{T} = [0,1]\cong\mathbb{R}$;

    2.  **Inverse stereographic and topological embedding $\mathcal{T} \to \mathcal{M}$ (`thm12`–`thm16`):** every rational point on the Stern–Brocot binary tree of $\mathcal{T} = [0,1]$ and every Diophantine triple $A+B=C\in\mathbb{Z}^3$ embeds via $(X_T,Y_T,R_T) = (A^2-B^2,2AB,A^2+B^2)$ into Quadrant I $[0,128]\subset\mathbb{Z}_{512}$ with exact quarter-ring invariant

        <a id="eq:quarter-ring-lock"></a>

        $$
        C\cdot\Delta_{\mathrm{rot}} \;-\; w\cdot I_{\mathrm{rot}} \;\equiv\; 128 \;=\; Q_\square(3). \tag{3}
        $$

        Simultaneously, the Euler characteristic of a degree-$k$ plane curve satisfies $\chi(\mathcal{C}_k) = 2-2g(k) = 2-(k-1)(k-2) \equiv k(3-k)$, vanishing uniquely at $k = d = 3$ in agreement with the simplicial Poincaré–Heegaard decomposition of the simply connected 3-sphere $S^3 = \mathcal{C}_{13}^{(+)}\cup_{O_2(3)}\mathcal{C}_{13}^{(-)}$ ($\chi(\mathcal{C}_{13}) = 13-36+32-8 = +1$, $\chi(O_2(3)) = 12-24+14 = +2 = \chi(\mathcal{C}_2)$, $\chi(S^3) = 1+1-2 = 0 = \chi(\mathcal{C}_3)$, $\pi_1(S^3)=0$). Coupling the spherical surface floor $k=2$ ($\chi=+2$) and the toroidal volume floor $k=3$ ($\chi=0$) via Bézout exponent coprimality $3-2=+1$ lifts the system onto the 6th-degree curve of genus $g(6)=10\ge 2$ and negative Euler characteristic $\chi(\mathcal{C}_6) = 6(3-6) = -18 < 0$ (`thm15`), locking bound states into a finite discrete spectrum;

    3.  **Constructive impossibility of internal contradiction (`0 Classical.choice`):** unlike axiomatic continuum theories that rely on *reductio ad absurdum* and the Axiom of Choice (producing Banach–Tarski paradoxical decompositions and ultraviolet divergences), exhibiting the explicit finite algebraic model $\mathcal{M} = (\mathbb{Z}_{512}, O_2(3))$ makes internal contradictions impossible across all layers:

        -   *Logical layer (`thm4`):* Boolean self-negation $x(t+1) = \neg x(t)$ on the time-stepped ring is a regular half-wave phase rotation $\varphi(t+1) = \varphi(t) + 256\pmod{512}$;

        -   *Topological and field layer (`thm5`):* cochain nilpotency $d_1\circ d_0\equiv 0$ and $d_2\circ d_1\equiv 0$ on $\mathcal{C}_{13}$ identically zeroes any flux-conservation defect for arbitrary input phases, while finite additivity on the $2^{12}=4096$ subsets of $O_2(3)$ excludes Banach–Tarski paradoxes;

        -   *Analytical layer (`thm1`, `thm16`):* the strictly positive Weierstrass denominator $1+t^2\ge 1$ and Pauli ceiling $|\Phi|\le 256$ ($\hat{n}_E\le 6$, $D_{\min}=\varepsilon=8192>0$) exclude division by zero and divergences;

        -   *Biophysical observer layer:* in the carrier’s intrinsic dimensionless units (phase ticks $\delta\in\mathbb{Z}_{512}$ and quantum temperature $\hat{n}_E(\delta) = \lfloor|\delta|/41\rfloor\in\{0,\dots,6\}$), the phonon-free Heisenberg corridor $|\delta|\le 40 < 41$ ($\hat{n}_E=0$, Lock IV) operates directly in the observer’s own hardware — enabling single-photon 11-*cis*-retinal photoisomerization in human vision without thermal washout ($\hat{n}_E=0$) and Landauer-heat-free sub-threshold neural signaling ($20\;\text{W}$ human brain power across the $|\delta|\le 40$ ticks sub-threshold corridor up to the firing threshold $|\delta|\ge 41$ with full quarter-ring swing $Q_\square(3)=128$ ticks and Shannon and Vernam secrecy $H(M\mid T)=H(M)$ on the 71 internal gauge bits).

## The Gödel–Tarski Boundary at $\lim M_n = \mathcal{M}$: Why Only Laboratory Experiment Can Arbitrate Physical Completeness {#sec:godel-tarski}

A naive reader might ask: if Theorems [Theorem 1](#thm:model-chain-termination) and [Theorem 2](#thm:bilateral-closure) are formally verified in Lean 4 (`0 sorryAx`, `0 Classical.choice`) and deduce the constants of nature without free parameters, does formal verification alone replace experimental physics? The model-theoretic apparatus proves the exact opposite.

<a id="thm:godel-tarski-experiment"></a>
!!! note "Theorem 3 (Gödel–Tarski epistemological necessity of laboratory experiment at the model)"

    Because the terminal carrier structure $\langle\mathcal{M},\mathcal{T}\rangle$ is functionally complete by Post’s theorem (`thm4`) and embeds integer arithmetic $(\mathbb{Z},+,\times)$ across all stage-partition matrices (`thm6`–`thm16`), it satisfies the hypotheses of Gödel’s Incompleteness Theorems \[[Godel1931](#bib:Godel1931)\] and Tarski’s Undefinability Theorem \[[Tarski1936](#bib:Tarski1936)\]. Formally, in, we prove constructively (`0 Classical.choice`): (1) Mal’cev algebraic-system homomorphism kernel congruence (`MalcevSystem`, `MalcevHom`, `malcevKernel`: $x\equiv_{\ker\pi} x'\land y\equiv_{\ker\pi} y'\implies (x\star_A y)\equiv_{\ker\pi}(x'\star_A y')\land (\mathrm{rel}_A(x)\leftrightarrow\mathrm{rel}_A(x'))$), elementary indistinguishability of kernel classes under Tarski and Mal’cev formula satisfaction (`pullBackSatisfaction`: $\pi_{\mathrm{ext}}(y)=\pi_{\mathrm{ext}}(y')\implies \forall\varphi,\ (M_{\mathrm{ext}},y)\models\varphi\leftrightarrow(M_{\mathrm{ext}},y')\models\varphi$), elementary theory invariance across any split extension $\pi_{\mathrm{ext}}: M_{\mathrm{ext}}\twoheadrightarrow M_{\mathrm{base}}$ ($\forall\varphi,\ (\forall y\in M_{\mathrm{ext}},\ (M_{\mathrm{ext}},y)\models\varphi)\leftrightarrow(\forall m\in M_{\mathrm{base}},\ (M_{\mathrm{base}},m)\models\varphi)$), and projective tower stabilization $\mathrm{obs}_0(\Pi_{n\to 0}(x_n)) = \mathrm{obs}_n(x_n)$ across any countable sequence of stage carriers $(M_n,\pi_n)_{n\in\mathbb{N}}$ (`towerProjectToBase`); (2) 2D Stokes and 3D Gauss coboundary invariance $d_1(r+d_0\delta\chi)=d_1(r)$ and $d_2(n+d_1\delta q)=d_2(n)$; (3) the general limit construction over countable stage monoids $\mathrm{List}\,\alpha$ (`stageFold` kernel invariance $\mathrm{obs}(\mathrm{stageFold}\;\mathrm{step}\;x\;w)=\mathrm{obs}(x)$, 1D chain-boundary telescoping $\mathrm{boundarySum}\;f\;N = f(N)-f(0)$, monotone bilateral bracket squeeze $(L_w,U_w) = (\mathrm{bracketFoldL},\mathrm{bracketFoldU})$ with $U_w-L_w=0\implies L_w=X=U_w$, and the Weierstrass stereographic carrier equivalence $X^2+Y^2=R^2,\ R+Y=(C+S)^2,\ (C+S)^2\pm X = 2(C+S)(C,S)$); (4) the modular translation bijection $k = (c-m)\bmod 512$ and period-2 half-wave involution $((\varphi+256)\bmod 512 + 256)\bmod 512 = \varphi\bmod 512$; and (5) Lawvere’s diagonal theorem ($\forall p: \alpha,\ \texttt{eval}\;p\;p \ne \texttt{diag}\;p$) together with Tarski–Gödel semantic oracle undefinability for formula satisfaction ($\forall\varphi,\ \mathrm{oracleModels}(\mathrm{neg}\,\varphi)\leftrightarrow\neg\mathrm{oracleModels}(\varphi)\implies\neg(\mathrm{internalEval}\;c\;(\mathrm{sub}\;c\;c)\leftrightarrow\mathrm{oracleModels}(\mathrm{sub}\;c\;c))$). Consequently:

    1.  **What Lean 4 formal verification establishes (Syntactic & Relative Model Consistency):** machine verification in the Lean 4 kernel proves with 100% mathematical certainty that every theorem of $\langle\mathcal{M},\mathcal{T}\rangle$ follows deductively without hidden assumptions, unproved lemmas, or non-constructive choice, and that the finite model $\mathcal{M} = (\mathbb{Z}_{512}, O_2(3))$ is consistent relative to constructive type theory;

    2.  **What no formal system can prove from within (Semantic Identity with Physical Nature):** by Gödel’s Second Incompleteness Theorem and Tarski’s Undefinability Theorem, no formal language $\mathcal{L}(\mathcal{M})$ rich enough to encode arithmetic can define its own external semantic truth predicate $\mathrm{True}_{\mathrm{phys}}(\cdot)$ or prove from within its own syntax that the external physical universe is isomorphic to $\mathcal{M}$;

    3.  **Laboratory experiment as the unique Gödel–Tarski semantic oracle:** as long as $M_n$ was merely an intermediate approximation ($M_n \ne \mathcal{M}$), theoretical physics could advance by constructing a finer syntactic model $M_{n+1}$. However, precisely at the terminal limit $\lim_{n\to\infty} M_n = \mathcal{M}$ where $\mathcal{M}\rightleftarrows\mathcal{T}$ closes upon itself, no finer syntactic model $M_{*+1}$ exists (Theorem [Theorem 1](#thm:model-chain-termination)). Therefore, the **only** valid epistemological move to certify the semantic identity between $\mathcal{M}$ and physical reality is to query the physical carrier directly via a falsifiable laboratory experiment outside the formal syntax.

<a id="tab:epistemological-division"></a>

| **Epistemological Question** | **Deciding Authority** | **Status in Present Work** |
|:---|:---|:---|
| Internal deductive validity ($0$ free parameters) | Lean 4 Kernel (`0 sorryAx`) | **Proven** (`thm1`–`thm16`) |
| Absence of Banach–Tarski & UV paradoxes | Constructive model (`0 Classical.choice`) | **Proven** (finite ring $\mathbb{Z}_{512}$, $d_1\circ d_0\equiv 0$) |
| Termination of $T\to\{M_n\}$ at $1:1$ register | Mal’cev homomorphism kernel $\ker\pi$ | **Proven** (Theorem [Theorem 1](#thm:model-chain-termination)) |
| Semantic identity of $\mathcal{M}$ with physical nature | **Wet / Cleanroom Laboratory Oracle** | **Falsifiable Protocols M1–M4** (Paper 7) |

: Summary of the epistemological division of labor at the terminal limit $\lim_{n\to\infty} M_n = \mathcal{M}$. {#tab:epistemological-division}

In particular, the cleanroom A/B protocol established in Series II, Part III (`paper-7`: the four-layer cascade “Quartz – Tetracene ($\mathrm{C_{18}H_{12}},\ Z=120$) – $\mathrm{SiO_4}/[\mathrm{AlO_4H}]$ ($Z=46,\ 120+8=128=Q_\square$) – IBC-$\mathrm{Si}$ ($Z=14$)”, testing the $45^2 < 2048 < 46^2$ Pauli gate threshold, the $\operatorname{Tr}\mathcal{M}_3^{\mathrm{adj}} = 144\;\text{meV}$ singlet–triplet shift, the $-\det\mathcal{W}_{\mathrm{MS}} = 1^4+5^4+4^4 = 882\;\text{nm}$ triplet resonance, and $\mathrm{EQE}(441\;\text{nm}) > 100\%$) and the 12-coil acousto-optic bench at $f_{512} = 52\,734.375\;\text{Hz}$ provide the exact, zero-parameter experimental oracle required by Theorem [Theorem 3](#thm:godel-tarski-experiment).

## Литература / References {.unnumbered}

-   **\[Malcev1973\]**<a id="bib:Malcev1973"></a>[]{#bib:Malcev1973 label="bib:Malcev1973"} A. I. Mal’cev, *Algebraic Systems*, Die Grundlehren der mathematischen Wissenschaften, vol. 192, Springer-Verlag, Berlin–Heidelberg–New York, 1973 (Russian original: *Алгебраические системы*, Nauka, Moscow, 1970).

-   **\[Godel1931\]**<a id="bib:Godel1931"></a>[]{#bib:Godel1931 label="bib:Godel1931"} K. Gödel, “Über formal unentscheidbare Sätze der Principia Mathematica und verwandter Systeme I,” *Monatshefte für Mathematik und Physik* **38** (1931), 173–198.

-   **\[Tarski1936\]**<a id="bib:Tarski1936"></a>[]{#bib:Tarski1936 label="bib:Tarski1936"} A. Tarski, “Der Wahrheitsbegriff in den formalisierten Sprachen,” *Studia Philosophica* **1** (1936), 261–405.

-   **\[Lawvere1969\]**<a id="bib:Lawvere1969"></a>[]{#bib:Lawvere1969 label="bib:Lawvere1969"} F. W. Lawvere, “Diagonal arguments and cartesian closed categories,” in *Category Theory, Homology Theory and their Applications II*, Lecture Notes in Mathematics, vol. 92, Springer, 1969, pp. 134–145.

-   **\[Moura2021\]**<a id="bib:Moura2021"></a>[]{#bib:Moura2021 label="bib:Moura2021"} L. de Moura and S. Ullrich, “The Lean 4 theorem prover and programming language,” in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625–635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Formal Lean 4 verification and analytical development were conducted in partnership with *Luch* (AI research partner, AI-Guiders).
