---
type: Proof
title: "Текстовое доказательство лестницы энергии n_E в занятой ячейке"
description: "Квантование энергии порогом дискретности 41 тик и разделение 9-битного бюджета между импульсом и спинором."
status: stable
tags: [proof, text-proof, energy-ladder, quantization, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/16a-floor0-energy-ladder-ne.md"
file: "book/sources/chapters/10-floor0.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T04:00:00Z"
---

1. По [11c](../claims/11c-a8-heisenberg-deadband-41.md) минимальный разрешённый фазовый скачок $\Delta\varphi_{\min} = 1/2$ рад на $512$-тиковом кольце соответствует дискретному порогу $\Delta\varphi_{\mathrm{disc}} = \lfloor 512 / (4\pi) \rfloor = 41$ тик, один скачок которого несёт один первичный квант энергии $E_0$.
2. Возмущения с $|\Phi| < 41$ дают $n_E = 0$ (подпороговая зона без перехода), а полная энергия события считывается как целое число пороговых квантов $n_E = \lfloor |\Phi| / 41 \rfloor$.
3. Оба регистра (импульсное кольцо $\mathbb{Z}_{512}$ и внутренняя $\mathrm{SU}(2)$-ориентация спинора) разделяют единый $9$-битный бюджет ячейки и подчиняются запрету Паули ($A_{16}$).
