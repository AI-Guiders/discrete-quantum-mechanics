---
type: Theory
title: "Теория возмущений (квантовая механика)"
description: "Асимптотические ряды теории возмущений в CQM как аппроксимация конечного дискретного спектра энергии (n_max = 6) и нильпотентного обращения (N_pert^3 = 0) на носителе M."
status: stable
tags: [theory, perturbation-theory, quantum-dynamics, nilpotent, hoare-triple, dqm]
domain: quantum-dynamics
sort: T
osn_kind: Theory
wikidata: "Q911364"
hoare_pre: "Малые возмущения выше порога 41, однородный режим без смены топологической ветви (q_e = 0)"
hoare_post: "Разложение по степеням малого параметра; на дискретном носителе M ряд обрывается на 2-м порядке (N_pert^3 = 0) при n_max <= 6"
depends_on:
  - theories/cqm.md
  - claims/energy-operator-spectrum-0-to-6-squares.md
  - claims/26g-de-rham-cohomology-and-nilpotent-inversion.md
  - claims/11c-a8-heisenberg-deadband-41.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:30:00Z"
---

В континуальной [CQM](cqm.md) теория возмущений строит бесконечные (часто асимптотические и расходящиеся) ряды. В [DQM](dqm.md) соответствующие разложения строго конечны:

- подпороговые возмущения ($|\Phi| < 41$) дают нуль квантов ($11c$);
- энергетический порядок на ячейке ограничен сверху $n_{\max} = \lfloor 256/41 \rfloor = 6 = |\square(3)|$;
- для иерархического оператора наводки по $d = 3$ слоям ($N_{\mathrm{pert}}^3 = 0$) ряд Неймана обрывается точно на втором порядке: $(I + N_{\mathrm{pert}})^{-1} = I - N_{\mathrm{pert}} + N_{\mathrm{pert}}^2$ ($26g$).
