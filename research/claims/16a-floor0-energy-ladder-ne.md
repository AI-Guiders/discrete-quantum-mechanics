---
type: Claim
title: "16a. Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)"
description: "У одиночной занятой ячейки (b = 1) действуют два связанных регистра (фазовое кольцо Z_512 и спинор SU(2)), а энергия возбуждения квантуется лестницей n_E = floor(|Phi| / 41) * E_0."
status: stable
tags: [claim, theorem, binary-occupancy, energy-ladder, quantization, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - definitions/binary-occupancy.md
  - definitions/spinor-m.md
  - claims/11c-a8-heisenberg-deadband-41.md
book_ref: "book/sources/chapters/10-floor0.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:15:00Z"
---

# 16a. Два внутренних регистра занятой ячейки ($b = 1$) и лестница энергии $n_E$

## Утверждение

В одиночной [занятой ячейке](../definitions/binary-occupancy.md) ($b = 1$) состояние задаётся двумя связанными внутренними регистрами — $9$-битным фазовым кольцом $\Phi \in \mathbb{Z}_{512}$ и [спинором ($\mathcal{M}$)](../definitions/spinor-m.md) — а энергия возбуждения квантуется дискретной лестницей $E = n_E\,E_0$:

$$
n_E = \left\lfloor \frac{|\Phi|}{\Delta\varphi_{\mathrm{disc}}} \right\rfloor \in \mathbb{Z}_{\ge 0}, \qquad \Delta\varphi_{\mathrm{disc}} = 41.
$$

## Доказательство (`TextProof`)

1. По [11c](11c-a8-heisenberg-deadband-41.md) минимальный разрешённый фазовый скачок $\Delta\varphi_{\min} = 1/2$ рад на $512$-тиковом кольце соответствует дискретному порогу $\Delta\varphi_{\mathrm{disc}} = \lfloor 512 / (4\pi) \rfloor = 41$ тик, один скачок которого несёт один первичный квант энергии $E_0$.
2. Возмущения с $|\Phi| < 41$ дают $n_E = 0$ (подпороговая зона без перехода), а полная энергия события считывается как целое число пороговых квантов $n_E = \lfloor |\Phi| / 41 \rfloor$.
3. Оба регистра (импульсное кольцо $\mathbb{Z}_{512}$ и внутренняя $\mathrm{SU}(2)$-ориентация спинора) разделяют единый $9$-битный бюджет ячейки и подчиняются запрету Паули ($A_{16}$).
