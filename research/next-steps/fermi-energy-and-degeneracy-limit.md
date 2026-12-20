---
type: Claim
title: "Высокоплотностной предел вырождения и переход Чандрасекара на потолке A7"
description: "Открытый шаг: сшивка макроконцентрации фермионов n с локальной амплитудой ячейки mu -> 46, 64, переход к релятивистскому пределу P ~ n^(4/3) и насыщение на полупороге P_Pauli(3) = 2048."
status: draft
tags: [next-steps, hypothesis, degeneracy-pressure, chandrasekhar, pauli-exclusion, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Hypothesis
depends_on:
  - claims/fermi-energy-and-degeneracy-pressure.md
  - claims/11a-a7-density-ceiling.md
  - claims/nonsingular-pauli-black-hole-core.md
  - definitions/pauli-density-threshold.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T00:30:00Z"
---

## Что уже выведено

В длинноволновом пределе ($n\,\Delta x^3 \ll 1$) энергия Ферми $E_F = \frac{\hbar^2}{2m_{\mathrm{eff}}}(3\pi^2 n)^{2/3}$ и нерелятивистское давление вырождения $P_{\mathrm{deg}} = \frac{2}{5}n E_F$ уже выведены ([теорема об энергии Ферми](../claims/fermi-energy-and-degeneracy-pressure.md)).

## Открытый шаг (высокая плотность)

1. Связать макроскопическую концентрацию фермионов $n = N_f / V$ в макроприборе $\mathcal{B}_N$ со средним и пиковым значением локальной амплитуды ячейки $\mu \in [1, 64]$.
2. Вывести из динамики $g$ точный переход от релятивистского давления вырождения $P \propto n^{4/3}$ (шкала предела Чандрасекара) к переключению на [полупороге плотности Паули](../definitions/pauli-density-threshold.md) $P_{\mathrm{Pauli}}(3) = 2048$ ($\mu \ge 46$) и к несингулярному паулиевскому полу $D_{\min} = \varepsilon(3) = 8192$ при $\mu \to K_P = 64$ ([ядро чёрной дыры](../claims/nonsingular-pauli-black-hole-core.md)).
