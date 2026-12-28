---
type: Claim
title: "Расщепление масс нуклонов: древесное m_n = m_p + 2 m_e и одетое (m_n - m_p)/m_e = 81/32"
description: "Разность масс нейтрона и протона квантуется электронным квантом: древесный канальный шаг k = 2 (порог бета-распада под гору) даёт m_n = m_p + 2 m_e ≈ 936,33 МэВ, а одетый регистровый уровень — (m_n - m_p)/m_e = 2 (mod_bits/N_hier)^2 = 81/32 = 2,53125 (CODATA-2022: 2,53099; +0,0103%)."
status: stable
tags: [claim, theorem, neutron, proton, nucleon, mass-splitting, particle-spectrum, dqm]
domain: quantum-dynamics
sort: "M->T"
osn_kind: Theorem
wikidata: "Q2348"
depends_on:
  - claims/proton-and-electron-mass-ladder.md
  - claims/04d-cell-register-bitwidth.md
  - claims/04e-cell-register-bekenstein-check.md
  - definitions/planck-pressure-modulus-kp.md
  - claims/18c-two-speeds-c0-and-c.md
file: "lean/MtCarrier/ParticleSpectrum.lean"
language: ru-RU
generated:
  by: opencode/ofox-qwen3.8-max
  at: "2026-12-29T09:00:00Z"
---

# Расщепление масс нуклонов: древесное $2m_e$, одетое $81/32$

## Утверждение

Разность масс нейтрона и протона квантуется электронным квантом $m_e$ ([лестница масс протона и электрона](proton-and-electron-mass-ladder.md)) на двух уровнях:

1. **Древесный (канальный) шаг $k = 2$:**

    $$
    m_n = m_p + k\,m_e, \qquad k = 2 = \min\{\,k \in \mathbb{Z} : m_n > m_p + m_e\,\}
    $$

    — минимальный целый шаг, открывающий порог $\beta$-канала: распад $n \to p + e + \bar\nu_e$ идёт под гору ($Q = \Delta m - m_e = m_e > 0$). Численно $m_n \approx 935{,}30 + 2 \times 0{,}5133 \approx 936{,}33$ МэВ; древесное расщепление $\Delta m = 2 m_e \approx 1{,}027$ МэВ против экспериментального $1{,}293$ МэВ (отклонение $-20{,}6\%$; таблица отклонений зафиксирована в MODEL `08-masses.md`).

2. **Одетое расщепление (бекенштейновский фактор регистра):**

    $$
    \frac{m_n - m_p}{m_e} = 2\left(\frac{\lfloor B_V \rfloor}{N_{\mathrm{hier}}}\right)^{2} = 2\left(\frac{9}{8}\right)^{2} = 2 \cdot \frac{81}{64} = \frac{81}{32} = 2{,}53125
    $$

    (CODATA-2022: $2{,}53099$; отклонение $+0{,}0103\%$). Три эквивалентные записи одного инварианта: код — $q_{np} = 2\,(\mathrm{mod\_bits}/N_{\mathrm{hier}})^2$ (`si_sm_rows.py`, `neutron_mass_row`); Lean — `nucleonMassDiffOverMeRatOp d = (modBits^2,\ K_P/(c_0/c)^2) = (81,\ 32)`, где $\mathrm{mod\_bits} = 9$ ([04d](04d-cell-register-bitwidth.md)), $\lfloor B_V \rfloor = 9$ ([04e](04e-cell-register-bekenstein-check.md)), $K_P = 64$ ([планковская постоянная упругости](../definitions/planck-pressure-modulus-kp.md)), $(c_0/c)^2 = 2$ ([18c](18c-two-speeds-c0-and-c.md)); книга — $2|\mathcal{E}_{\mathrm{Heis}}|/K_P = 162/64$ (`course/04-stage4-particles-cosmos.tex`, строка 72).

## Проверка

- **Lean 4:** `nucleonMassDiffOverMeRatOp` и теорема в `MtCarrier/ParticleSpectrum.lean` (строки 118, 163, 228; пакет под `AxiomGuard`, 0 `sorryAx`).
- **CI:** `check_neutron_mass` (`verify_checks/sm.py`, ship-набор `sm`).
- **T-сверка:** одетое отношение $+0{,}0103\%$ (CODATA-2022); абсолютная масса наследует отклонение протонной ступени лестницы ($m_p \approx 935{,}30$ МэВ, $-0{,}32\%$ относительно $938{,}272$ МэВ).
