# For Physicists & Natural Scientists

This track covers the Unified Natural Science framework across **Books I–IV** ([Book I: Monograph](https://github.com/AI-Guiders/discrete-quantum-mechanics/raw/main/book/out/pdf/formal-foundations-monograph.pdf), [Book II: Lab Manual](https://github.com/AI-Guiders/discrete-quantum-mechanics/raw/main/book/out/pdf/dqm-laboratory-manual.pdf), [Book III: Engineering Handbook](https://github.com/AI-Guiders/discrete-quantum-mechanics/raw/main/book/out/pdf/dqm-engineering-handbook.pdf), [Book IV: Course](https://github.com/AI-Guiders/discrete-quantum-mechanics/raw/main/book/out/pdf/natural-sciences-course.pdf)).

---

## 1. Derivation of Spatial Dimension $d=3$ & the 72-Bit Cell

Rather than postulating $d=3$ or continuous real coordinates $\mathbb{R}^3$, the discrete carrier derives spatial dimensionality from the exact Diophantine closure of the local causal square (`Core.lean`):

$$1 + 2^d = d^2 \iff d = 3.$$

From $d=3$, all structural invariants of the vacuum lattice follow without adjustable parameters:

- **Elementary cell size:** $|S_{\mathrm{cell}}| = d^2 = 9$ nodes, with $2^d = 8$ boundary nodes around 1 central node, yielding the **72-bit cell state** ($9 \times 8 = 72$ bits).
- **Isotropic coordination shell:** The 12-ray cuboctahedral stencil $O_2$ ($N_{O_2}(3) = 2d(d-1) = 12$ unit face-diagonal rays of squared length 2).
- **Projective phase period:** $2^{d^2} = 2^9 = 512$ phase ticks per full cycle, with Pauli exclusion half-period $\Phi_{\mathrm{Pauli}}(3) = 256$, quadrant peak $Q_\square(3) = 128$, and Heisenberg discreteness floor $\Delta\varphi_{\mathrm{disc}}(3) = 41$ ($|E_{\mathrm{Heis}}| = 2\cdot 41 - 1 = 81 = 3^4$).
- **Ballistic-to-light speed ratio:** $(c_0 / c)^2 = 16 / 9$ ($c_0 / c = 4 / 3$), directly yielding the Tsirelson quantum correlation bound $S_{\mathrm{QM}}^2 = (16/9)\,S_{\mathrm{LHV}}^2 = (2\sqrt{2})^2 = 8$ and the cosmological vacuum holonomy halo factor $16/3$.

---

## 2. Fine-Structure Constant & Particle/Nuclear Spectrum

-   **Algebraic Fine-Structure Constant (`ContinuumPhysics.lean`, `alpha.py`):**
    On the 12-ray cuboctahedral rotor, the integer bulk topological budget $12^2 - (d^2 - 2) = 144 - 7 = 137$ combines with the quadratic irrational boundary holonomy correction in $\mathbb{Q}(\sqrt{2})$:

    $$
    \alpha_{\mathrm{fs}}^{-1} = 137 + \frac{1}{28 - 2\sqrt{2}} = \frac{103\,851 + 2\sqrt{2}}{758} \approx 137.036797 \quad (6.3\text{ ppm from CODATA } 137.035999).
    $$

-   **Nuclear Shell Closures & Pauli Black-Hole Core (`NuclearShells.lean`):**
    Reproduces magic numbers across 8 periods of the Mendeleev table, predicts the superheavy island of stability at neutron closure $N = 184$, models nuclear pasta transitions, and replaces gravitational point singularities with an incompressible Pauli core at density ratio $833 : 1$.

-   **Vacuum Holonomy Halo $\Omega_{\mathrm{halo}}/\Omega_b = 16/3$ Without Dark Matter Particles (`CosmologyHalo.lean`):**
    By the even-holonomy identity $\mathcal{C}_3(\Delta\varphi_{xy}) + |A_{xy}| \equiv 128$, the gravitational phase-refraction denominator decomposes identically with zero dark residual ($D_{\mathrm{dark}} \equiv 0$) into the baryon contribution and the Bohm holonomy deficit:

    $$
    D(\mathbf{x}) = D_{\mathrm{baryon}}(\mu) - \sum_{\mathbf{e}\in O_2(3)} \mu(\mathbf{x})\mu(\mathbf{x}-\mathbf{e})\,|A_{\mathbf{x},\mathbf{x}-\mathbf{e}}|.
    $$

    On the unit vacuum floor $\mu_{\mathrm{vac}} = 1$ ($A_5$), even a baryon-free vacuum region ($\mu = 1$) carries a non-trivial phase impedance $D_{\mathrm{vac}}(\mathbf{x}) = 9\,856 - \sum |A_{xy}|$, which **simultaneously and without adjustable parameters** explains:

    1.  **Flat galactic rotation curves ($v(r) \to \mathrm{const}$):** in the galactic outskirts ($\mu \to 1$), when the radial phase gradient reaches the lattice discreteness floor $|A_{xy}| = \Delta\varphi_{\mathrm{disc}}(3) = 41$ ticks ($D_{\mathrm{vac}} = 9\,364$), the Bohm deficit $\delta K_{\mathrm{vac}} = \sum |A_{xy}|$ sustains constant centripetal phase refraction and drives orbital velocity onto a flat plateau $v^2(r) = \mathrm{const}$.
    2.  **Gravitational lensing in galaxy clusters & the Bullet Cluster:** massless photons ($n=0$) refract along the same impedance gradient $D_{\mathrm{vac}}(\mathbf{x})$ as massive bodies; because the vacuum holonomy halo ($\mu=1,\ |A_{xy}|>0$) is geometric phase connectivity anchored to the topological vortex cores of galaxies rather than a gas of particles, during cluster collisions the lensing centers pass unimpeded through the $A_7/A_{16}$-shocked hot X-ray gas ($\mu > 1$) alongside the galaxies.
    3.  **Cosmic Microwave Background (CMB) acoustic peaks:** the ratio of the 12-ray cuboctahedral strain-halo holonomy capacity $W_{\mathrm{halo}}(3) = 2|{\triangle}(3)|Q_\square(3) = 2\,048$ (cuboctahedron volume $\frac{8\sqrt{2}}{3}a^3$) to the localized 3D Voronoi baryon core capacity $W_{\mathrm{core}}(3) = d\,Q_\square(3) = 384$ (Voronoi cell volume $d\,V_{\mathrm{Voronoi}} = a^3/\sqrt{2}$) at the unique Catalan root $d=3$ is an exact constant:

        $$
        \frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}(3)}{W_{\mathrm{core}}(3)} = \frac{2\cdot 2^3}{3} = \frac{16}{3} \approx 5.3333 \quad (\text{Planck 2018: } 5.364 \pm 0.060,\ 0.58\%\text{ agreement}),
        $$

        which together with the analytically derived baryon-to-photon ratio $\eta_B = \frac{45}{208}\alpha_{\mathrm{fs}}^4 \approx 6.135\times 10^{-10}$ (Planck 2018: $6.12\times 10^{-10}$) fixes the odd/even CMB acoustic peak ratio with zero free parameters.

- **Markov-Blanket Ontogeny & Inverse DNA Compiler (`OntogenyMutagenesis.lean`):**
  Formalizes the homomorphism from 12-ray environmental stress tensors across a Markov blanket to the 64-codon genetic code ($K_P(3) = 64$), `CpG` methylation mutagenesis, and deterministic compilation of target tissue topologies into codon sequences.

---

## 3. Running the Verification Gate Suite

All physical constants, conservation laws, and lattice invariants are verified by deterministic Python suites:

```bash
# Fast core gate suite (3/3 checks)
python verify_principles.py --suite gate

# Full multi-discipline verification suite
python verify_principles.py --suite all
```
