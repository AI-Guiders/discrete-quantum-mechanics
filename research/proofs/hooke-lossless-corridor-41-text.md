---
type: Proof
title: "Вывод бездиссипативного коридора Гука ниже порога 41"
description: "Поскольку 0 <= dphi < 41 лежит строго ниже порога дискретности Delta_phi_disc = 41, внутреннее трение и сдвиг ветви равны нулю."
status: stable
tags: [proof, text-proof, condensed-matter, elasticity, hooke, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: "claims/hooke-lossless-corridor-41.md"
file: "lean/MtCarrier/MechanicsElasticity.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:23:00Z"
---

Для любого $d\varphi \in [0, 40]$ выполняется $d\varphi < \Delta\varphi_{\mathrm{disc}} = 41 < Q_\square = 128$, откуда $S(d\varphi) = d\varphi$, $|\mathrm{wrap}_{512}(d\varphi)| = d\varphi$, частное ветви $\lfloor(d\varphi + 256)/512\rfloor = 0$, а пороговый оператор трения обнуляется, что даёт нулевое циклическое накопление повреждений.
