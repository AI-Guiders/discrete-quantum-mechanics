---
type: Theory
title: "Теория измерений (двусортная: прибор B_N в M и классический предел в T)"
description: "Единая двусортная теория измерений: дискретное сжимающее ядро B_N = K^(2N) в сорте M (точная коммутативность с d_k, сохранение секторов Ходжа, ядро ker K, проективная инволюция, вронскиан потери по N, счёт прообразов 5184^(N^3)) переходит при N >> 1 в классическую теорию измерений сорта T (гауссова апертура, вероятности, шум и регуляризованная деконволюция)."
status: stable
tags: [theory, measurement, instrument, bn, projective, hodge, continuum, hoare-triple, dqm]
domain: model-theory
sort: M->T
osn_kind: Theory
hoare_pre: "Конечная целочисленная решётка O_2(3), самосопряжённое ядро B_N = K^(2N) (N >= 1) в сорте M; переход к T при N >> 1"
hoare_post: "Точная коммутативность с d_0, d_1, d_2, Delta_t, сохранение секторов Ходжа, инвариантное ядро ker K и монотонность потери по апертуре N"
depends_on:
  - operators/measurement-operator-bn.md
  - claims/14-measurement-commutativity-bn.md
  - claims/14b-measurement-bn-inverse-decomposition.md
  - claims/projective-measurement-inverse.md
  - claims/discrete-hodge.md
  - claims/finite-ergodic-cesaro.md
  - claims/fmt-linear-dynamics-and-projection-irreversibility.md
  - definitions/circumferential-infinity-q.md
  - definitions/axial-infinity-t.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T19:00:00Z"
---

**Теория измерений** в двусортной системе Мальцева — это **одна** теория с двумя сортами: классическая теория измерений сорта $\mathcal{T}$ возникает как макроскопический предел ($N \gg 1$) точного дискретного оператора $\mathcal{B}_N = \mathcal{K}^{2N}$ сорта $\mathcal{M}$.

- **Сорт $\mathcal{M}$ (точный дискретный прибор, без вероятностей и без $\mathbb{R}$):**
  - $\mathcal{B}_N$ — самосопряжённое неотрицательное сжатие с рациональными весами на $O_2(3)$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md)), точно коммутирующее с $d_0, d_1, d_2, \Delta_t$ ([14](../claims/14-measurement-commutativity-bn.md)) и сохраняющее все три сектора Ходжа ([дискретный Ходж](../claims/discrete-hodge.md));
  - инвариантное ядро $\ker \mathcal{B}_N = \ker \mathcal{K}$ не зависит от $N \ge 1$ ([14b](../claims/14b-measurement-bn-inverse-decomposition.md)), в $\mathbb{P}^1(\mathbb{Z})$ инволюция $\iota([w:d]) = [d:w]$ отправляет ядро в полюс $[1:0]$, а вронскиан потери $-W(L, D)(n) \ge 0$ монотонен по апертуре ([проективная теория обращения](../claims/projective-measurement-inverse.md));
  - временное усреднение подчиняется конечной оценке Чезаро $O(1/T)$ ([конечные средние Чезаро](../claims/finite-ergodic-cesaro.md)), а число неразличимых микросостояний в кубе $N^3$ равно $\ge 5184^{N^3}$ ([необратимость проекции](../claims/fmt-linear-dynamics-and-projection-irreversibility.md)).
- **Сорт $\mathcal{T}$ (классическая теория измерений, предел $N \gg 1$):**
  - гауссово ядро апертуры $\exp(-2N|k|^2/3)$ с погрешностью $O(N^{-1})$, непрерывные производные, вероятностное прочтение детерминированного счёта состояний (например, $81/512$) и некорректная обратная задача деконволюции (устойчивое обращение через Тихонова / Винера вместо усиления шума $9^N$).
