---
type: Theory
title: "Discrete Quantum Mechanics (DQM): Единое естествознание"
description: "Единая дискретная модель <M, T> на решётке O_2(3) x Z_512 с тройкой Хоара {P} T {Q}; все домены естествознания выводятся из одного Claim Graph."
tags:
  - theory
  - osn
  - dqm
  - unified-natural-science
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:15:00Z"
status: stable
osn_kind: Theory
sort: "M|T"
abbr:
  DQM: Discrete Quantum Mechanics (дискретная квантовая механика)
  ДКМ: Дискретная квантовая механика
  OKF: Open Knowledge Format
  OSN: Open Science Network
  DAG: Ориентированный ациклический граф (Directed Acyclic Graph)
hoare_pre: U замкнута по взаимодействиям (нет внешнего наблюдателя и внешней памяти); элементарный объём ячейки S_cell неделим
hoare_post: "d = 3 (1 + 2^d = d^2), конечный 9-битный регистр Z_512, решётка O_2(3) (12 соседей), обратимая двухтактовая локальная эволюция"
depends_on:
  - claims/01-no-external-observer.md
  - claims/02a-no-external-memory.md
  - claims/02b-finite-cell-register.md
  - claims/02c-reversible-two-step-evolution.md
  - claims/03-catalan-equation.md
  - claims/04d-cell-register-bitwidth.md
  - claims/04a-z512-phase-ring.md
  - claims/04b-vacuum-quantum-mu-vac.md
  - claims/04c-square-face-l1-identity.md
  - claims/05-nearest-edge-step.md
  - claims/06-cuboctahedron-so3-dimension.md
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/08a-a1-causality.md
  - claims/08b-a2-locality.md
  - claims/08c-a15-iv263-seed.md
  - claims/09a-a5-vacuum-floor.md
  - claims/09b-a3-unitarity.md
  - claims/09c-a4-spinor-coherence.md
  - claims/10-symplectic-verlet-a13.md
  - claims/11a-a7-density-ceiling.md
  - claims/11b-a6-pauli-ceiling-mixing.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/11d-a14-u1-cpt-symmetry.md
  - claims/11e-a16-pauli-exclusion.md
  - claims/12a-a10-flux-quantization.md
  - claims/12b-a11-vortex-stability.md
  - claims/12c-a9-discrete-cauchy-riemann.md
  - claims/12d-a12-macro-isotropy.md
  - claims/12e-discrete-faraday-law.md
  - claims/12f-discrete-ampere-gauss-electric.md
  - claims/12g-discrete-charge-conservation.md
  - claims/13-bijection-and-poincare-recurrence.md
  - claims/14-measurement-commutativity-bn.md
  - claims/15a-coulomb-force-channels-m97.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/16-zigzag-mass-mechanism.md
  - claims/16a-floor0-energy-ladder-ne.md
  - claims/16b-floor1-dressing-radius-and-cloud.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/17b-electron-rotor-1-1-4-7.md
  - claims/17c-baryon-clique-k3-and-ckm.md
  - claims/17d-electroweak-and-strong-couplings.md
  - claims/17e-weak-decay-channels-without-pi3.md
  - claims/17f-pmns-and-koide-from-c13.md
  - claims/18a-natural-units-ladder.md
  - claims/18b-planck-si-bridge.md
  - claims/18c-two-speeds-c0-and-c.md
  - claims/rydberg-clock-ticks-without-g.md
  - claims/19-bohm-pressure-lemma.md
  - claims/navier-stokes-hydrodynamic-limit.md
  - claims/vortex-singularity-regularization.md
  - claims/19b-ginzburg-landau-and-nlse.md
  - claims/lattice-tunneling-arccosh.md
  - claims/threshold-born-rule.md
  - claims/20-incompressible-traceless-wave-lemma.md
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/20b-gravity-ppn-gamma-1-light-deflection.md
  - claims/20c-gravitational-waves-two-polarizations.md
  - claims/vacuum-curvature-cancellation-lambda-m.md
  - claims/causal-bubble-horizon-lambda.md
  - claims/20e-transverse-wave-momentum-lemma.md
  - claims/20f-symmetric-strain-tensor-dof-lemma.md
  - claims/21a-conservation-of-energy.md
  - claims/21b-conservation-of-momentum.md
  - claims/21c-conservation-of-angular-momentum.md
  - claims/21d-discrete-noether-theorem.md
  - claims/21e-second-and-third-laws-of-thermodynamics.md
  - claims/atomic-subshells-spdf.md
  - claims/noble-gas-atomic-numbers.md
  - claims/nuclear-magic-numbers.md
  - claims/shell-compression-gauss-flux-and-pauli-rebound.md
  - claims/chemical-bond-l1-and-saddle-128.md
  - claims/discrete-hess-law-cycle.md
  - claims/22e-coherent-barrier-collapse-139.md
  - claims/23a-iv263-t2-86-vortex-plaquettes.md
  - claims/iv263-two-epoch-pauli-bottleneck.md
  - claims/no-sterile-dark-matter-particles.md
  - claims/nonsingular-pauli-black-hole-core.md
  - claims/relativistic-degeneracy-and-chandrasekhar-limit.md
  - claims/markov-blanket-environment-homomorphism.md
  - claims/25a-cqm-applicability-hoare-triple.md
  - claims/25b-tsirelson-bound-2sqrt2-from-kappa.md
  - claims/double-slit-interference-threshold.md
  - claims/para-positronium-two-photon-lifetime-and-dipole-bridge.md
  - claims/hydrogen-21cm-hyperfine-splitting-from-mass-ladder.md
  - claims/balanced-ternary-4trit-subthreshold-codec-and-shield-833.md
  - claims/four-causal-cone-inversion-barriers-laplace-demon.md
  - claims/rotator-electrical-load-line-and-graetz-rectifier.md
  - claims/chiral-floor-phase-ratchet-and-plaquette-accumulator.md
  - claims/four-channel-nilpotent-holonomy-tomography.md
  - claims/pauli-singlet-syndrome-teleportation-and-pll-jitter-cancellation.md
  - claims/26a-constant-wronskian-and-newton-leibniz.md
  - claims/26b-weierstrass-circle-and-division-free-fields.md
  - claims/26c-quotient-derivative-tower.md
  - claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md
  - claims/26e-discrete-fresnel-gauss-sums-and-parseval.md
  - claims/26f-simpson-cubature-on-o2d.md
  - claims/26g-de-rham-cohomology-and-nilpotent-inversion.md
  - claims/27a-sl2z-isotropic-cone-and-jordan-triptych.md
  - claims/27b-pade-tower-monoid-and-hadamard-diagonalization.md
  - claims/27c-root-free-cubic-pade-and-adjacent-escape.md
  - claims/28a-planetary-frame-f3-and-hankel-vandermonde.md
  - claims/28b-integer-mason-stothers-cubic-wronskian.md
  - claims/28c-vandermonde-lagrange-projectors-and-rotator-embedding.md
  - claims/29a-multiscrew-monoid-and-extremal-drift-envelope.md
  - claims/two-arc-pillai-wronskian-and-dual-core-drift-splice.md
  - claims/cayley-weierstrass-counterwave-holonomy-and-parseval-minimum.md
  - claims/29b-counterwave-dichotomy-and-model-independence.md
  - claims/29c-constructive-reals-stern-brocot-and-malcev.md
  - claims/z4-rumer-synonymy-14-of-16.md
  - claims/kraft-mcmillan-variable-step-codon-surgery.md
  - claims/codon-stem-hbond-stability-and-rumer-threshold.md
  - claims/cuboctahedron-bipartite-holonomy-transfer-and-ceiling-6.md
  - claims/rumer-21-classes-second-shell-catalan-equivalence.md
  - claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md
  - claims/z4-groove-barcode-bijection-and-frame-protection.md
  - claims/cellular-complex-euler-invariants-and-inverse-compiler.md
  - claims/z4-threshold-mutation-regimes-and-counterphase-current-cancellation.md
file: lean/MtCarrier/Spec.lean
language: ru-RU
---

# Discrete Quantum Mechanics (DQM): Единое естествознание

Одна теория с двусортной математической моделью $\langle\mathcal{M}, \mathcal{T}\rangle$ на решётке $O_2(3) \times \mathbb{Z}_{512}$: утверждения, зависимости (`depends_on`) и порядок вывода задаются единым графом в метаданных.
