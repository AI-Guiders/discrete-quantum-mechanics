---
type: Theory
title: "Классическая электродинамика (уравнения Максвелла)"
description: "Макроскопический предел электромагнитного сектора DQM при усреднении B_N (N >> 1) без разрешения одиночных вихревых квантов и скачков ветви."
status: stable
tags: [theory, electrodynamics, maxwell, continuum, hoare-triple, dqm]
domain: electrodynamics
sort: T
osn_kind: Theory
wikidata: "Q377930"
hoare_pre: "Макроосреднение B_N (N >> 1), отсутствие перебросов ветви (q_e = 0 на макромасштабе), амплитуды rho_q << 4096"
hoare_post: "Непрерывные уравнения Максвелла (div B = 0, curl E = -d_t B, уравнения Ампера–Гаусса) и закон сохранения заряда"
depends_on:
  - claims/12d-a12-macro-isotropy.md
  - claims/12e-discrete-faraday-law.md
  - claims/12f-discrete-ampere-gauss-electric.md
  - claims/12g-discrete-charge-conservation.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T10:30:00Z"
---

В матрёшке теорий классическая электродинамика Максвелла является предельным сектором [единой дискретной теории (DQM)](dqm.md) в сорте $\mathcal{T}$ при макроскопическом осреднении $\mathcal{B}_N$ ($N \gg 1$):

- **Где работает:** изотропный длинноволновый предел ($12d$), где дискретный комплекс де Рама со сдвинутым делением на $512$ переходит в непрерывные уравнения Фарадея ($12e$), Ампера–Гаусса ($12f$) и тождественное сохранение заряда ($12g$).
- **Где ломается (границы $\mathcal{M}$):** при единичном вихревом кванте $B_f = 512\,n_f$ ($12a$), на пороге дискретности $|\Phi| < 41$ и в пределе решёточной константы $\alpha_{\mathrm{fs}} \in \mathbb{Q}(\sqrt{2})$ ($15b$).
