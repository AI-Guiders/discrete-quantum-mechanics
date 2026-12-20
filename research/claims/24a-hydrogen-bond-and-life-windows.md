---
type: Claim
title: "Делитель водородной связи N_HB = 63 и три планетарных окна жизни (7 : 2 : 1)"
description: "Делитель водородной связи N_HB = K_P - mu_vac = 63 задаёт три планетарных фотонных окна в отношении 7 : 2 : 1 (441, 126, 63) и оптическое окно фотосинтеза [126/13, 63/4]."
status: draft
tags: [claim, hypothesis, biology, hydrogen-bond, life-windows, photosynthesis, dqm]
domain: biology
sort: M->T
osn_kind: Hypothesis
depends_on:
  - claims/04b-vacuum-quantum-mu-vac.md
  - claims/11a-a7-density-ceiling.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:45:00Z"
---

1. Делитель водородной связи задаётся разностью потолка амплитуды $K_P = 64$ ([11a](11a-a7-density-ceiling.md)) и вакуумного пола $\mu_{\mathrm{vac}} = 1$ ([04b](04b-vacuum-quantum-mu-vac.md)):

    $$
    N_{\mathrm{HB}} = K_P - \mu_{\mathrm{vac}} = 63 = (2^3 - 1)\cdot d^2 = 7 \cdot 9.
    $$

2. Для трёх допустимых режимов среды $m_{\mathrm{env}} \in \{-1, 0, +1\}$ безразмерный приведённый шаг мягкого фотона $\widehat{\Lambda}_{\mathrm{soft}}^{(m)}$ кратен $N_{\mathrm{HB}} = 63$ с коэффициентами $\{d_{\mathrm{out}}(V), (c_0/c)^2, \mu_{\mathrm{vac}}\} = \{7, 2, 1\}$:

    $$
    \widehat{\Lambda}_{\mathrm{soft}}^{(-1, 0, +1)} = (441, 126, 63) = 63 \cdot (7, 2, 1),
    $$

    а оптическое окно земного фотосинтеза ($m_{\mathrm{env}} = 0$, от $|\triangle| = 8$ до $N_\varphi = 13$ квантов) лежит в диапазоне $\bigl[\frac{126}{13},\, \frac{63}{4}\bigr]$ (пики $\approx 441{,}61\text{ нм}$ и $717{,}62\text{ нм}$ при ридберговском масштабе $2\pi a_0 \alpha_{\mathrm{fs}}^{-1} \approx 45{,}563\text{ нм}$).

## Открытый шаг (причина статуса `draft`)

Требуется вывести энергию водородной связи $E_{\mathrm{HB}} = \mathrm{BE}_{\mathrm{H}} / 63$ напрямую из двухцентрового димерного потенциала $\mathrm{O\text{--}H\cdots O}$ на решётке $O_2(3)$ (без постулирования делителя $K_P - \mu_{\mathrm{vac}} = 63$) и получить полосы поглощения хлорофилла из спектра $\pi$-сопряжённого тетрапиррольного кольца.
