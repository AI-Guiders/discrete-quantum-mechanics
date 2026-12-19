---
type: Claim
title: "09. Теоремы A5, A3, A4: вакуумный пол, унитарность и спинорная когерентность"
description: "Порог видимости кольца (A5: mu >= 1) и действие одного 9-битного слова Phi в Z_512 доказывают сохранение квадратичной нормы (A3) и спинорной пропорции с фазовой когерентностью (A4)."
status: stable
tags: [claim, theorem, a3, a4, a5, unitarity, spinor, vacuum-floor, dqm]
domain: quantum-dynamics
osn_kind: Theorem
depends_on:
  - claims/04-z512-phase-ring.md
  - claims/06-cuboctahedron-o2-3.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T14:00:00Z"
---

# 09. Теоремы $A_5, A_3, A_4$: вакуумный пол, унитарность и спинор

## Утверждение

Из структуры 9-битного кольца $\mathbb{Z}_{512}$ и грани кубооктаэдра следуют третье начало / вакуумный пол ($A_5$), унитарность ($A_3$) и $U(1) \times SU(2)$ спинорная когерентность ($A_4$).

## Доказательство (`TextProof`)

1. **Вакуумный пол ($A_5$, `a5_vacuum_floor_from_ring_visibility_and_iv263`):** на квадратной грани со стороной квадранта $Q_\square = 128$ выполняется $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$. Поэтому норма вектора грани $\mu\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\mu$ строго положительна (512 фаз не схлопываются в ноль) тогда и только тогда, когда:

    $$
    \mu \ge 1.
    $$

2. **Унитарность ($A_3$) и спинорная когерентность ($A_4$, `a3_a4_from_single_9bit_catalan_word_action`):** по замку Каталана $1 + 2^3 = 3^2 = 9$ динамический канал ячейки за один такт переносит одно 9-битное слово $\Phi \in \mathbb{Z}_{512}$. Действие одного группового элемента $\Phi \in \mathbb{Z}_{512}$ на состояние ячейки автоматически сохраняет квадратичную норму ($A_3$) и спинорную пропорцию с разностью фаз ($A_4$):

    $$
    \mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2, \qquad \mu_0' \mu_1 = \mu_1' \mu_0, \qquad \varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}.
    $$

    Обратно, в $\mathbb{Z}^4$ при $\mu_c, \mu_c' \ge 1$ эта система однозначно фиксирует полярный шаг без амплитудного дрейфа ($\mu_0'=\mu_0,\ \mu_1'=\mu_1,\ \Delta\varphi_0 \equiv \Delta\varphi_1 \equiv \Phi \pmod{512}$).
