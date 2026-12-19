---
type: Note
title: "2026-12-19: Путь к точной алгебраической формуле α_fs ∈ Q(√2)"
description: "Как отбиралась геометрия постоянной тонкой структуры: отказ от полиномов от pi и вычета 1/(4pi), перепись каналов M_hat = 97, поправка d_soft = 7 и сверка младших знаков."
status: stable
tags: [diary, research-diary, alpha, fine-structure-constant, dqm]
osn_kind: Observation
depends_on:
  - claims/15a-coulomb-force-channels-m97.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
book_ref: "book/sources/chapters/07-alpha.tex"
lean_ref: "lean/MtCarrier/ContinuumPhysics.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:20:00Z"
---

# Путь к точной алгебраической формуле $\alpha_{\mathrm{fs}} \in \mathbb{Q}(\sqrt{2})$

1. **Отсечение ложных совпадений:** при поиске $\alpha_{\mathrm{fs}}$ отбросили как фазовый вычет одного такта $r = 1/(4\pi)$ (отвечающий за нормировку окна и поправку Швингера, но не за кулоновское сцепление), так и эмпирические аппроксимации $4\pi^3 + \pi^2 + \pi \approx 137{,}0363$ и $12 \cdot 13 - 8 - 12 + 1 = 137$ (`07-alpha.tex`, замечание `rem:pi-tower`), не следующие из баланса импульса на решётке.
2. **Геометрический счёт каналов и поправка гранёности:** из одного бита ядра и $8$ иерархических битов по $12$ связям $O_2(3)$ сложилась полная перепись $\hat M = 1 + z/\kappa^6 = 97$ ([15a](../claims/15a-coulomb-force-channels-m97.md)), давшая сферический масштаб $\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$. Учёт $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6 = 7$ внешних связей вершины привёл к точной алгебраической формуле в поле $\mathbb{Q}(\sqrt{2})$ ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md)) со значением $\alpha_{\mathrm{fs}}^{-1} = 137{,}03599918685\ldots$
3. **Урок верификации:** при переносе записи в код и текст была поймана ошибка в младших знаках (`137.035999074` вместо `137.035999187` из-за неэквивалентной перестановки), после чего каноническая форма была зафиксирована без чисел — только через $(\hat M, \kappa, d_{\mathrm{soft}})$ — и проверена в Lean 4 (`alpha_fs_exact_z_sqrt2_canonical_form_and_floor_137`).
