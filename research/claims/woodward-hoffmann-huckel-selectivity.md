---
type: Claim
title: "Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512"
description: "Пороговый сдвиг 3*41 = 123 < 128 сохраняет связь, 4*41 = 164 > 128 разрывает её, а кольцевая фаза 128*N_pi + 256 (mod 512) разделяет термический [4+2] и фотохимический [2+2] переходы."
status: stable
tags: [claim, theorem, chemistry, woodward-hoffmann, huckel, pericyclic, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/22d-chemical-bond-saddle-128-and-hess-law.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:30:00Z"
---

На фазовом кольце $\mathbb{Z}_{512}$ с квантом порога $\Delta\varphi_{\mathrm{disc}} = 41$ и седловой точкой $Q_\square = 128$:

1. трёхквантовый тепловой сдвиг $3\Delta\varphi_{\mathrm{disc}} = 123 < 128$ остаётся в связывающей яме ($C(123) = +5 > 0$), тогда как четырёхквантовый сдвиг $4\Delta\varphi_{\mathrm{disc}} = 164 > 128$ перебрасывает фазу за седло в режим разрыва ($C(164) = -36 < 0$);

2. для сопряжённого кольца с числом $\pi$-центров $N_\pi$ суммарная фаза $\Phi_{\mathrm{ring}}(N_\pi) \equiv 128\,N_\pi + 256 \pmod{512}$ даёт связывающий максимум ($C = +128$) при $N_\pi = 4n + 2$ (термически разрешённый переход $[4+2]$ на гексагональном срезе $\{111\}$ кубооктаэдра) и антисвязывающий полюс ($C = -128$) при $N_\pi = 4n$ (запрещённый термически переход $[2+2]$ на квадратной грани $\square$).
