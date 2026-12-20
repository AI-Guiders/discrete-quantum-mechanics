---
type: Proof
title: "Вывод куперовского 2e-ротатора на фазовом кольце Z/512Z"
description: "Удвоение фазового аргумента на Z/512Z при dphi = 0, 128, 256."
status: stable
tags: [proof, text-proof, condensed-matter, superconductivity, cooper-pair, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: "claims/cooper-pair-2e-rotator.md"
file: "lean/MtCarrier/SuperconductorBioCad.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
---

Для $2e$-пары фазовый сдвиг удваивается ($2\,d\varphi$), поэтому $C_{2e}(d\varphi) = C(2\,d\varphi)$ и $S_{2e}(d\varphi) = S(2\,d\varphi)$: при $d\varphi = 0$ аргумент равен $0$ ($C=+128$), при $d\varphi = 128$ аргумент равен $256$ ($C=-128, S=0$), а при $d\varphi = 256$ аргумент равен $512 \equiv 0 \pmod{512}$ ($C=+128, S=0$).
