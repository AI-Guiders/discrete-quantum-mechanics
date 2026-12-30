---
type: Claim
title: "Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули"
description: "Поскольку в обратимом шаге Верле (polar_step_core / dqm_verlet_step) один и тот же импульс gate прибавляется одинаково к обеим фазам φ₀ и φ₁, он сокращается тождественно: относительная фаза Δφ(t) движется баллистически по закону Δφ(t) ≡ Δφ(0) + t·v₀ (mod 512). При v₀ = 0 (старт past = curr) Δφ(t) и предикат срабатывания Паули в каждой ячейке строго инвариантны на всех тактах."
status: stable
tags: [claim, theorem, invariant, spinor, pauli-gate, verlet, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/10-symplectic-verlet-a13.md
  - claims/11b-a6-pauli-ceiling-mixing.md
  - definitions/pauli-density-threshold.md
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2026-12-30T15:30:00Z"
---

# Инвариант относительной спинорной фазы $\Delta\varphi = \varphi_1 - \varphi_0$

## Утверждение

В текущем двухканальном обратимом шаге Верле (`c-physics/src/dqm.c`: `dqm_verlet_step`; `python-physics/mt_ca/carrier_core.py`: `polar_step_core`), где один и тот же скалярный импульс `gate` прибавляется к обеим фазам $(\varphi_0, \varphi_1)$:

1. **Точное сокращение `gate`:**
   $$
   \Delta\varphi(t+1) = 2\,\Delta\varphi(t) - \Delta\varphi(t-1), \qquad \Delta\varphi(t) := \varphi_1(t) - \varphi_0(t).
   $$
2. **Сохранение относительной фазовой скорости $v(t) := \Delta\varphi(t) - \Delta\varphi(t-1)$:**
   $$
   v(t+1) = v(t) \equiv v_0 \quad\text{при любой последовательности импульсов } g(t).
   $$
3. **Замкнутый баллистический закон на $\mathbb{Z}_{512}$:**
   $$
   \Delta\varphi(t) \equiv \Delta\varphi(0) + t \cdot v_0 \pmod{512}.
   $$
4. **Заморозка затвора Паули при $v_0 = 0$ (в т. ч. при старте `past = curr`):**
   поскольку $\mu_0, \mu_1$ также сохраняются шагом Верле, предикат срабатывания Паули в каждой отдельной ячейке (а значит, и полное число `pauli_cells`) строго инвариантен на всех тактах $t \in \mathbb{N}$.

## Следствие для кинетики и критерия Лоусона

Чтобы `pauli_cells` изменялся во времени (давал «дышащую» кинетику рождения/гашения активных ячеек), необходимо либо ненулевое $v_0 \ne 0$ (тогда ячейки периодически проходят через 81-состояние окна Паули с периодом, делящим `512`), либо несимметричная связь между спинорными каналами `p0` и `p1` (добавление разных `g0, g1`).
