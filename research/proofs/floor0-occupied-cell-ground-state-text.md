---
type: Proof
title: "Вывод основного состояния занятой ячейки (n_E = 0 при b = 1)"
description: "Сочетание бинарной занятости b = 1, топологической устойчивости вихря n = +-1 и обнуления n_E в мёртвой зоне |Delta_phi| < 41."
status: stable
tags: [proof, text-proof, quantum-dynamics, floor0, occupied-cell, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/floor0-occupied-cell-ground-state.md"
file: "docs/ru/making-of/vol2-floors/ch02.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T08:02:00Z"
---

Из устойчивости вихря $n = \pm 1$ ([12b](../claims/12b-a11-vortex-stability.md)) следует наличие ненулевого топологического заряда на контуре и занятость центрального узла ($b = 1$). После релаксации надпороговых возбуждений ([16a](../claims/16a-floor0-energy-ladder-ne.md)) оставшийся фазовый дефект на ядре лежит строго ниже порога $41$ ($|\Delta\varphi|_{\mathrm{core}} < 41$), откуда $n_E = \lfloor |\Phi|/41 \rfloor = 0$ при устойчивой спинорной оси $SU(2)$ ([09c](../claims/09c-a4-spinor-coherence.md)).
