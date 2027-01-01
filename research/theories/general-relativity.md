---
type: Theory
title: "Общая теория относительности (уравнения Эйнштейна)"
description: "Макроскопический предел упругой деформации кубооктаэдрического океана по шаблону Редже в сорте T с gamma_PPN = 1 и двумя поперечными поляризациями гравитационных волн."
status: stable
tags: [theory, general-relativity, einstein, gravity, continuum, hoare-triple, dqm]
domain: gravity
sort: T
osn_kind: Theory
wikidata: "Q11452"
hoare_pre: "Длинноволновое осреднение B_N упругой деформации |eps_e| << 1, плотность ниже потолка mu < K_P = 64"
hoare_post: "Уравнения Эйнштейна G_mu_nu = 8 pi l_P^2 T_mu_nu, gamma_PPN = 1, две поперечные поляризации (+, x) и горизонтная кривизна Lambda_bubble"
depends_on:
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/20b-gravity-ppn-gamma-1-light-deflection.md
  - claims/20c-gravitational-waves-two-polarizations.md
  - claims/vacuum-curvature-cancellation-lambda-m.md
  - claims/causal-bubble-horizon-lambda.md
  - claims/nonsingular-pauli-black-hole-core.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:30:00Z"
---

Общая теория относительности в матрёшке теорий возникает как континуальный длинноволновый предел упругой деформации решётки $\Lambda_{\mathrm{FCC}}$ по шаблону Редже:

- **Где работает:** при малых деформациях и плотности ниже потолка $K_P = 64$ воспроизводятся уравнения Эйнштейна ($20a$), параметр $\gamma_{\mathrm{PPN}} = 1$ ($20b$) и две поперечные поляризации гравитационных волн ($20c$).
- **Где ломается (границы $\mathcal{M}$):** отсутствует вакуумная катастрофа ($\Lambda_{\mathcal{M}} \equiv 0$, наблюдаемая $\Lambda_{\mathrm{bubble}}$ задана конечным радиусом пузыря), а в пределе сжатия ($\mu = 64, \Delta\varphi = 256$) сингулярность чёрной дыры заменяется паулиевским полом $D_{\min} = 8192 > 0$.
- **Связь с В. А. Фоком (1955):** в *«Теории пространства, времени и тяготения»* (§ 61, с. 278–279) Фок подчёркивает строго **локальный** характер эквивалентности ускорения и тяготения и невозможность абсолютно твёрдого каркаса (в $\mathcal{M}$ ускорение передаётся через упругую деформацию связей $O_2(3)$), а в § 93 (с. 441–444) сводит выбор координат к **гармоническим условиям** $\partial_\mu(\sqrt{-g}\,g^{\mu\nu}) = 0$ ($\square\psi = g^{\mu\nu}\partial_\mu\partial_\nu\psi$ без первых производных), единственным до преобразования Лоренца на галилеевом фоне. См. [разбор Фока (1955) и открытый тест гармоничности](../next-steps/fock-1955-harmonic-coordinates-and-wavefront.md).
