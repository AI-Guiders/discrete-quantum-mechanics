---
type: Proof
title: "CE-M-05: проверяемые расхождения DQM и CQM на границах регистра"
description: "Эксперименты на сиде VACUUM_BOIL: мёртвая зона Гейзенберга (эффект Зенона) |Phi| <= 40, пороговая активация Борна (R^2 ≈ 0.98) с насыщением Бекенштейна и логарифмическое туннелирование ln(2u)."
status: stable
tags: [proof, experimental, critical-experiment, ce-m-05, cqm, born-rule, tunneling, dqm]
domain: model-theory
sort: M->T
osn_kind: Proof
kind: Computational
proves: "claims/25a-cqm-applicability-hoare-triple.md"
plan: "plans/ce-m-05-cqm-boundaries-plan.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
seed: "VACUUM_BOIL"
run_parameters: "|Phi| in [0..256], rho_q <= 4096, u in [0.01..100]"
falsification: "Сохранение линейного правила Борна |Psi|^2 без порога отсечки A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение корневого закона ВКБ sqrt(2u) при u >> 1."
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T20:00:00Z"
---

1. **Мёртвая зона ($|\Phi| \le 40$):** импульсы ниже порога $41$ проходят без срабатывания детектора ($n_E = 0$).
2. **Пороговое правило Борна (`VACUUM_BOIL`):** вероятность срабатывания суперъячейки имеет нижний порог $A_0$ и верхнее насыщение при $\rho_q \to 4096$, выходя на параболу $(A - A_0)^2$ ($R^2 \approx 0{,}98$) на рабочем участке.
3. **Высокий барьер ($u \gg 1$):** декремент на шаге следует $\operatorname{arccosh}(1 + u) \simeq \ln(2u)$ вместо $\sqrt{2u}$.
