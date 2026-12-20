---
type: Claim
title: "Эйлеровы инварианты трёх клеточных комплексов {2, 0, 41} и аналитический правый обратный компилятор"
description: "Безветвевой оператор клеточных комплексов на O_2(3) порождает три поверхностные эйлеровы характеристики chi_2D in {2, 0, 41} (причём chi_2D = 0 для трубки любой целой длины R и (V, E, chi_2D) = (42, 147, 41) для 6-слойного комплекса), а обратный оператор compilePhenotypeInEnvOp точно восстанавливает целевой инвариант во всех трёх окнах m_env in {-1, 0, +1}."
tags:
  - claim
  - theorem
  - lattice-geometry
  - euler-characteristic
  - cellular-complex
  - inverse-compiler
  - dqm
status: stable
domain: lattice-geometry
sort: M
osn_kind: Theorem
depends_on:
  - claims/03-catalan-equation.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md
language: ru-RU
---

Для безветвевого оператора клеточных комплексов `ontogenyGenesisInEnvOp(3, m_genome, sigma_axis, sigma_Ig, m_env, Phi_env, R)` с эйлеровой характеристикой $\chi_{2\mathrm{D}}(V, E, F_{2\mathrm{D}}, N_{K_4}) = V - E + F_{2\mathrm{D}}$ при $d = 3$ ([03](03-catalan-equation.md)) выполняются точные соотношения:

1. **Покоящееся состояние при закрытых затворах:** при $m_{\mathrm{genome}} \ne m_{\mathrm{env}}$ либо $|\Phi_{\mathrm{env}}| < \Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) оператор возвращает $(1, 0, 0, 0)$.
2. **Три инварианта $\chi_{2\mathrm{D}} \in \{2, 0, 41\}$ при открытых затворах ($m_{\mathrm{genome}} = m_{\mathrm{env}}$, $|\Phi_{\mathrm{env}}| \ge 41$):**
   - $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) = (0, 0)$: оболочечный комплекс $(V, E, F_{2\mathrm{D}}, N_{K_4}) = (12, 24, 14, 0)$ с $\chi_{2\mathrm{D}} = 2 = (c_0/c)^2$;
   - $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) = (1, 0)$: трубчатый комплекс $(6R,\; 16R - 10,\; 10(R - 1),\; 0)$ с $\chi_{2\mathrm{D}} \equiv 0$ тождественно для любого $R \in \mathbb{Z}$;
   - $(\sigma_{\mathrm{axis}}, \sigma_{\mathrm{Ig}}) = (1, 1)$: $6$-слойный комплекс $(42, 147, 146, 30)$ с $V = S_2(3) = 42$ ([07b](07b-cuboctahedron-spheres-and-surface.md)), $E = B_3(3) = 147$ ([шар $147$](cuboctahedron-ball-147-and-shell-parity-mismatch.md)) и

    $$
    \chi_{2\mathrm{D}} = 42 - 147 + 146 = 41 = 147 - 42 - 64 = \Delta\varphi_{\mathrm{disc}}(3).
    $$

3. **Точная правая обратимость компилятора:** индикаторные отображения $\sigma_{\mathrm{axis}} = 1 - \delta(\chi_{\mathrm{target}}, 2)$, $\sigma_{\mathrm{Ig}} = \delta(\chi_{\mathrm{target}}, 41)$ в `compilePhenotypeInEnvOp` восстанавливают $\chi_{2\mathrm{D}} = \chi_{\mathrm{target}}$ для всех $\chi_{\mathrm{target}} \in \{2, 0, 41\}$, всех окон $m_{\mathrm{env}} \in \{-1, 0, +1\}$ и всех $R \in \mathbb{Z}$.
