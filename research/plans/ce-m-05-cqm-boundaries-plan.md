---
type: ExperimentPlan
title: "План CE-M-05: проверка расхождений DQM и CQM на границах регистра"
description: "Пре-регистрированный протокол серии вычислительных опытов на сиде VACUUM_BOIL для проверки мёртвой зоны Гейзенберга (эффекта Зенона), порогового правила Борна и логарифмического туннелирования."
status: stable
tags: [experiment-plan, doe, ce-m-05, cqm, dqm]
domain: model-theory
sort: M->T
osn_kind: ExperimentPlan
verifies: "claims/25a-cqm-applicability-hoare-triple.md"
study_design: "computational_factorial_sweep"
run_parameters: "seed=VACUUM_BOIL, |Phi| in [0..256], rho_q <= 4096, u in [0.01..100]"
falsification: "Сохранение линейного правила Борна |Psi|^2 без порога A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение закона ВКБ sqrt(2u) при u >> 1."
file: "docs/ru/making-of/vol1-construction/ch14.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T20:35:00Z"
---

Протокол предусматривает три независимых вычислительных теста на масштабно-инвариантном автомате $O_2(3) \times \mathbb{Z}_{512}$:

1. **Подпороговый транспорт:** подача импульсов $|\Phi| \in [0, 40]$ и фиксация числа срабатываний детектора $n_E$.
2. **Кривая отклика детектора (`VACUUM_BOIL`):** варьирование амплитуды $A$ от порога $A_0$ до потолка $\rho_q = 4096$ с проверкой квадратичного участка $(A - A_0)^2$ и верхнего насыщения.
3. **Барьерное затухание:** измерение коэффициента прохождения $\tau^N$ при $u \gg 1$ для различения $\ln(2u)$ и $\sqrt{2u}$.
