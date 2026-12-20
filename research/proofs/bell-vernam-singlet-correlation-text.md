---
type: Proof
title: "Вывод синглетной корреляции Белла–Вернама на Z/512Z"
description: "Алгебраическое сокращение ключа phi_key и тождество C(256 + delta) = -C(delta) на Z/512Z."
status: stable
tags: [proof, text-proof, quantum-dynamics, bell-correlation, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/bell-vernam-singlet-correlation.md"
file: "lean/MtCarrier/ChemicalBonding.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:59:00Z"
---

1. Прямое вычитание фаз двух узлов синглетной пары с общим ключом $\varphi_{\mathrm{key}}$ и полупериодом $\Phi_{\mathrm{Pauli}} = 256$ тождественно сокращает $\varphi_{\mathrm{key}}$: $(\varphi_{\mathrm{key}} + 256 - \theta_B) - (\varphi_{\mathrm{key}} - \theta_A) = 256 + (\theta_A - \theta_B)$.
2. На кольце $\mathbb{Z}/512\mathbb{Z}$ сдвиг аргумента кусочно-линейного косинуса $C(\delta)$ на полупериод $256$ инвертирует его знак во всех $512$ точках: $C(256 + \delta) = -C(\delta)$.
