---
type: ExperimentPlan
title: "План CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 и контроль хиральности"
description: "Пре-регистрированный протокол побитово-точных 3D-прогонов ГЦК-автомата для контроля знака топологического заряда (263 vs 7) и инвариантности траектории на кубах 36^3..60^3."
status: stable
tags: [experiment-plan, doe, ce-c-01, ce-c-04, iv263, cosmology, dqm]
domain: cosmology
sort: M
osn_kind: ExperimentPlan
verifies: "claims/23a-iv263-t2-86-vortex-plaquettes.md"
study_design: "controlled_bitexact_ablation"
run_parameters: "IV in {263, 7}, grid in {36^3, 48^3, 54^3, 60^3}, t in [0..512]"
falsification: "Рождение ненулевого топологического заряда из однородного сдвига без стыка K_3, необращение знака sum n при инверсии 263 -> 7 или разрушение горлышка tau_neck = 256."
file: "docs/ru/making-of/vol3-cosmology/ch06.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T20:35:00Z"
---

Протокол задаёт серию контролируемых 3D-прогонов дискретного автомата:

1. **Контроль хиральности:** парный запуск от $\mathrm{IV} = 263$ и инвертированного по старшему биту $\mathrm{IV} = 7$ с подсчётом числа вихревых плакетов на $t = 2$ и знака суммарного заряда $\sum n$.
2. **Масштабная независимость:** сопоставление траекторий до $\tau = 512$ на решётках $36^3, 48^3, 54^3, 60^3$ при фиксированном фазовом классе центра `11`.
