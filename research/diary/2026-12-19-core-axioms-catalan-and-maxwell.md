---
type: Note
title: "2026-12-19: От требований физики к уравнению Каталана и дискретному Максвеллу"
description: "Ретроспектива построения ядра DQM: спуск от ограничений физики к d = 3, Z_512, O_2(3), расщеплению голономии и формализации в Lean 4."
status: stable
tags: [diary, research-diary, foundations, catalan, maxwell, dqm]
osn_kind: Observation
depends_on:
  - claims/01-no-external-observer.md
  - claims/03-catalan-equation.md
  - claims/08c-a15-iv263-seed.md
  - claims/12a-a10-flux-quantization.md
book_ref: "book/sources/chapters/00-axiom-rationale.tex"
lean_ref: "lean/MtCarrier/HolonomyMaxwell.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:20:00Z"
---

# От требований физики к уравнению Каталана и дискретному Максвеллу

1. **Спуск от непрерывной физики к узлам:** исходя из требований конечной скорости света, квантования действия и предела Бекенштейна (`00-axiom-rationale.tex`, `f12_making_of_historical_series.tex`), отбросили бесконечную вещественную разрядность в пользу конечного локального регистра и обратимого двухтактового шага ([01](../claims/01-no-external-observer.md)).
2. **Фиксация размерности и решётки:** требование плотного заполнения и осевых переходов дало уравнение Каталана $1 + 2^d = d^2 \implies d = 3$ ([03](../claims/03-catalan-equation.md)), $9$-битное фазовое кольцо $\mathbb{Z}_{512}$ и ГЦК-оболочку $O_2(3)$ из $12$ соседей (отсекающую антикубооктаэдр отсутствием центральной симметрии).
3. **Квантование и уравнения поля без вещественных чисел:** сдвинутое деление на $512$ расщепило $(d_0 \varphi)_e$ на связность $A_e$ и частное ветви $k_e$, откуда автоматически вышли квантование потока $B_f = 512\,n_f$ и дискретный закон Гаусса ([12a](../claims/12a-a10-flux-quantization.md)). Расчёт из начального вектора $\mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md)) и все $71$ теорема ядра были выверены в Lean 4 (`lean/MtCarrier/`) без аксиомы выбора и `sorry`.
